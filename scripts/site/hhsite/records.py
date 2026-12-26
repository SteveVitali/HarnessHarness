"""records — the one codec home for Python-produced record schemas.

REQ-LB-305 (CC1/CC10): a closed ``SCHEMAS = {schema: validate_fn}`` map.
Producers validate through it before writing; ``packets.Input`` calls it
at load, so a malformed record refuses the build (exit 2). Rust-produced
schemas keep their codec in ``hh-runner``. Registered: ``hh-spend-
summary/1`` (R8.2), ``hh-terms-record/1`` (R8.3; REQ-LE-017),
``hh-site-deploy-verify/1`` (R8.9; REQ-LB-336), ``hh-external-reference/1``,
``hh-gap-extract/1`` and ``hh-gap-analysis/1`` (R8.16), ``hh-site-review/1``
(R8.18; REQ-LB-247), ``hh-dataset-scan/1`` (R8.21; REQ-LB-331) and
``hh-dataset-ruling/1`` (R8.22a), never as a second codec (split review
SR-03).

REQ-LB-306 producer conventions (the helper later producers reuse):
``values.canonical`` bytes, a ``<sha>  <repo-path>`` sidecar, the
producer's ``{path, sha256}``, inputs pinned with a recompute class
(``prefix_ref``/``read_prefix`` for append-only inputs), no home path.
"""
import hashlib
import json
import re
from pathlib import Path

from .values import ABSENT_STATES, Refusal, canonical, hygiene_scan

RECOMPUTE_CLASSES = ("committed", "public-archive", "operator-archive")
_HEX64 = re.compile(r"^[0-9a-f]{64}$")


# ── producer conventions (REQ-LB-306) ─────────────────────────────────

def sha256_hex(data):
    return hashlib.sha256(data).hexdigest()


def file_sha256(repo_root, rel):
    """sha256 of a repository file named by its repo-relative path."""
    f = Path(repo_root) / rel
    if not f.is_file():
        raise Refusal("record input missing: %s" % rel)
    return sha256_hex(f.read_bytes())


def _check_rel(rel):
    if not isinstance(rel, str) or not rel or rel.startswith("/") \
            or ".." in rel.split("/"):
        raise Refusal("not a repo-relative path: %r" % (rel,))
    hit = hygiene_scan(rel)
    if hit:
        raise Refusal("hygiene: local/host path %r in %r" % (hit, rel))


def producer_ref(repo_root, rel):
    """The record's own producer: ``{path, sha256}``."""
    _check_rel(rel)
    return {"path": rel, "sha256": file_sha256(repo_root, rel)}


def prefix_ref(rel, data, recompute="committed"):
    """An input pinned by its byte prefix: ``{path, sha256, bytes,
    recompute}`` over exactly ``data`` (the bytes the producer read).
    For an append-only input (PHASE_SPEND, a readout, a run ledger) a
    later dated append keeps the pin valid; a rewrite of the pinned
    prefix does not (``read_prefix``)."""
    _check_rel(rel)
    if recompute not in RECOMPUTE_CLASSES:
        raise Refusal("recompute class %r not in %s"
                      % (recompute, RECOMPUTE_CLASSES))
    return {"bytes": len(data), "path": rel, "recompute": recompute,
            "sha256": sha256_hex(data)}


def read_prefix(repo_root, rel, pin=None):
    """Read an input; with a ``prefix_ref`` pin, return exactly the pinned
    prefix and refuse when the file is shorter or the prefix changed
    (an append-only record was rewritten)."""
    _check_rel(rel)
    f = Path(repo_root) / rel
    if not f.is_file():
        raise Refusal("record input missing: %s" % rel)
    data = f.read_bytes()
    if pin is None:
        return data
    head = data[:pin["bytes"]]
    if len(head) != pin["bytes"] or sha256_hex(head) != pin["sha256"]:
        raise Refusal("%s: the pinned %d-byte prefix changed (sha256 %s) — "
                      "an append-only input was rewritten"
                      % (rel, pin["bytes"], pin["sha256"]))
    return head


def sidecar_text(sha, rel):
    """The one sidecar spelling for new records: ``<sha>  <repo-path>``
    (the repository-root form; note 49 F6)."""
    return "%s  %s\n" % (sha, rel)


def render(record):
    """Validate a record through its codec and return its canonical
    bytes. Refuses an unregistered schema, a codec error or a hygiene
    hit anywhere in the text."""
    check(record, "render")
    text = canonical(record)
    hit = hygiene_scan(text)
    if hit:
        raise Refusal("hygiene: local/host path %r in the record" % hit)
    return text.encode("utf-8")


def write_record(repo_root, rel, record):
    """Write ``rel`` (canonical bytes) and ``rel + '.sha256'``; returns
    the record sha256."""
    _check_rel(rel)
    data = render(record)
    out = Path(repo_root) / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)
    sha = sha256_hex(data)
    Path(str(out) + ".sha256").write_text(sidecar_text(sha, rel))
    return sha


def check_record(repo_root, rel, record):
    """Recompute byte-equality: the committed record equals the
    rebuilt bytes and its sidecar names it. Returns drift messages."""
    _check_rel(rel)
    drift = []
    data = render(record)
    out = Path(repo_root) / rel
    if not out.is_file():
        return ["%s: missing (run the producer)" % rel]
    if out.read_bytes() != data:
        drift.append("%s: committed bytes differ from the recompute" % rel)
    side = Path(str(out) + ".sha256")
    want = sidecar_text(sha256_hex(data), rel)
    if not side.is_file():
        drift.append("%s.sha256: missing" % rel)
    elif side.read_text() != want:
        drift.append("%s.sha256: does not name the recomputed bytes" % rel)
    return drift


# ── codec framework (REQ-LB-305) ──────────────────────────────────────

SCHEMAS = {}


def register(schema):
    def deco(fn):
        if schema in SCHEMAS:
            raise RuntimeError("second codec for %s (CC1)" % schema)
        SCHEMAS[schema] = fn
        return fn
    return deco


def validate(doc):
    """Codec errors for a Python-produced record (``[]`` when valid)."""
    if not isinstance(doc, dict):
        return ["record is not an object"]
    schema = doc.get("schema")
    fn = SCHEMAS.get(schema) if isinstance(schema, str) else None
    if fn is None:
        return ["schema %r has no codec in records.py" % (schema,)]
    errs = fn(doc)
    hit = hygiene_scan(canonical(doc))
    if hit:
        errs.append("hygiene: local/host path %r in the record" % hit)
    return errs


def check(doc, where=""):
    errs = validate(doc)
    if errs:
        raise Refusal("%s%s fails its codec: %s"
                      % (where + ": " if where else "", doc.get("schema")
                         if isinstance(doc, dict) else "record",
                         "; ".join(errs[:8])))


# ── shared field checks ───────────────────────────────────────────────
# The codec checks shape only. It does no arithmetic: the site never sums
# (derive.audit_source scans this module like every generator module);
# sums, ranges and running totals are the producer's registered
# derivation and are proven by its recompute check (``--check``).

def _is_int(v):
    return isinstance(v, int) and not isinstance(v, bool)


def _nonneg(v):
    return _is_int(v) and v >= 0


def _text(v):
    return isinstance(v, str) and v.strip() != ""


def _keys(obj, where, required, optional=()):
    if not isinstance(obj, dict):
        return ["%s: not an object" % where]
    errs = ["%s: missing %r" % (where, k) for k in required if k not in obj]
    errs.extend("%s: unknown member %r" % (where, k) for k in sorted(obj)
                if k not in required and k not in optional)
    return errs


def _ref_errs(ref, where, recompute):
    keys = ("path", "recompute", "sha256") if recompute else ("path",
                                                              "sha256")
    errs = _keys(ref, where, keys, ("bytes",) if recompute else ())
    if errs:
        return errs
    if not _text(ref["path"]) or ref["path"].startswith("/") \
            or ".." in ref["path"].split("/"):
        errs.append("%s.path: not a repo-relative path" % where)
    if "bytes" in ref and not _nonneg(ref["bytes"]):
        errs.append("%s.bytes: not a non-negative integer" % where)
    if not isinstance(ref["sha256"], str) or not _HEX64.match(ref["sha256"]):
        errs.append("%s.sha256: not 64 lowercase hex" % where)
    if recompute and ref["recompute"] not in RECOMPUTE_CLASSES:
        errs.append("%s.recompute: %r not in %s"
                    % (where, ref["recompute"], RECOMPUTE_CLASSES))
    return errs


# ── hh-spend-summary/1 (R8.2; REQ-LB-310 / REQ-LA-010 / REQ-LB-328) ───

SPEND_SCHEMA = "hh-spend-summary/1"
SPEND_COMPONENTS = ("model", "compute")
SPEND_BASES = ("provider_billed", "wal_authoritative", "hh_metered",
               "settled_discrepant", "provider_window", "rate_card_estimate")
SPEND_REQUIRED_LABELS = (
    "compute is a rate-card estimate; GCP billing unavailable",
    "never present $68.83 as a round total",
)
# The PHASE_SPEND compute-only cumulative through p4c-r2 (GATE-G37's
# "phase cumulative") — never a round or program total (A1 F15).
SPEND_BANNED_TOTAL_MICROS = 68828421


def _source_errs(src, where):
    if isinstance(src, dict) and "pointer" in src:
        errs = _keys(src, where, ("path", "pointer", "sha256"))
        if not errs and not (isinstance(src["pointer"], str)
                             and src["pointer"].startswith("/")):
            errs.append("%s.pointer: not a JSON pointer" % where)
    else:
        errs = _keys(src, where, ("locator", "path", "quoted", "sha256"))
        if not errs and not (_text(src["locator"]) and _text(src["quoted"])):
            errs.append("%s: locator/quoted empty" % where)
    if errs:
        return errs
    return _ref_errs({"path": src["path"], "sha256": src["sha256"]},
                     where, False)


def _pinned_errs(src, where, pins):
    if isinstance(src, dict) and pins.get(src.get("path")) != src.get(
            "sha256"):
        return ["%s: source %s not pinned in $.inputs at the same sha256"
                % (where, src.get("path"))]
    return []


def _envelope_errs(env, where, pins):
    errs = _keys(env, where, ("id", "source"), ("cap_micros",))
    if errs:
        return errs
    if not _text(env["id"]):
        errs.append("%s.id: empty" % where)
    if "cap_micros" in env and not _nonneg(env["cap_micros"]):
        errs.append("%s.cap_micros: not a non-negative integer" % where)
    errs.extend(_source_errs(env["source"], where + ".source"))
    errs.extend(_pinned_errs(env["source"], where + ".source", pins))
    return errs


def _line_errs(line, where, pins):
    errs = _keys(line, where,
                 ("basis", "component", "cumulative_micros", "envelope",
                  "id", "sources", "window_set"),
                 ("absent", "amount_micros", "breach", "note",
                  "range_micros"))
    if errs:
        return errs
    if not _text(line["id"]):
        errs.append("%s.id: empty" % where)
    for k in ("note", "breach"):
        if k in line and not _text(line[k]):
            errs.append("%s.%s: empty" % (where, k))
    if line["component"] not in SPEND_COMPONENTS:
        errs.append("%s.component: %r" % (where, line["component"]))
    if line["basis"] not in SPEND_BASES:
        errs.append("%s.basis: %r not in %s"
                    % (where, line["basis"], SPEND_BASES))
    if not (isinstance(line["window_set"], list) and line["window_set"]
            and all(_text(w) for w in line["window_set"])):
        errs.append("%s.window_set: empty" % where)
    has_amount = "amount_micros" in line
    if has_amount == ("absent" in line):
        errs.append("%s: exactly one of amount_micros / absent" % where)
    elif has_amount and not _nonneg(line["amount_micros"]):
        errs.append("%s.amount_micros: not a non-negative integer" % where)
    elif not has_amount:
        a = line["absent"]
        aerrs = _keys(a, where + ".absent", ("reason", "state"))
        if not aerrs and not (a["state"] in ABSENT_STATES
                              and _text(a["reason"])):
            aerrs.append("%s.absent: state not in %s or reason empty"
                         % (where, ABSENT_STATES))
        errs.extend(aerrs)
    if "range_micros" in line:
        r = line["range_micros"]
        rerrs = _keys(r, where + ".range_micros", ("hi", "lo"))
        if not rerrs and not (_nonneg(r["lo"]) and _nonneg(r["hi"])
                              and r["lo"] <= r["hi"]):
            rerrs.append("%s.range_micros: lo/hi not ordered integers"
                         % where)
        if not rerrs and has_amount and not (
                r["lo"] <= line["amount_micros"] <= r["hi"]):
            rerrs.append("%s: amount_micros outside range_micros" % where)
        errs.extend(rerrs)
    if not _nonneg(line["cumulative_micros"]):
        errs.append("%s.cumulative_micros: not an integer" % where)
    if not (isinstance(line["sources"], list) and line["sources"]):
        errs.append("%s.sources: empty" % where)
    else:
        for i, s in enumerate(line["sources"]):
            w = "%s.sources[%d]" % (where, i)
            errs.extend(_source_errs(s, w))
            errs.extend(_pinned_errs(s, w, pins))
    env = line["envelope"]
    errs.extend(_envelope_errs(env, where + ".envelope", pins))
    if has_amount and isinstance(env, dict) and _nonneg(env.get("cap_micros")) \
            and _nonneg(line["amount_micros"]) \
            and line["amount_micros"] > env["cap_micros"] \
            and "breach" not in line:
        errs.append("%s: amount_micros exceeds envelope.cap_micros with no "
                    "disclosed breach" % where)
    return errs


def _total_errs(t, where, required):
    errs = _keys(t, where, required)
    if errs:
        return errs
    if not (_nonneg(t["lo_micros"]) and _nonneg(t["hi_micros"])
            and t["lo_micros"] <= t["hi_micros"]):
        errs.append("%s: lo/hi not ordered integers" % where)
    if SPEND_BANNED_TOTAL_MICROS in (t["lo_micros"], t["hi_micros"]):
        errs.append("%s: equals the PHASE_SPEND compute-only cumulative "
                    "68,828,421 µ$ — never a round or program total" % where)
    return errs


@register(SPEND_SCHEMA)
def validate_spend_summary(doc):
    errs = _keys(doc, "$", ("dispositions", "inputs", "labels", "producer",
                            "recorded_at", "rounds", "schema", "totals",
                            "unit"), ("supersedes",))
    if errs:
        return errs
    if not _text(doc["recorded_at"]):
        errs.append("$.recorded_at: not a date string")
    if not (isinstance(doc["labels"], list)
            and all(_text(x) for x in doc["labels"])):
        errs.append("$.labels: not a list of strings")
    if doc["unit"] != "usd_micros":
        errs.append("$.unit: %r != 'usd_micros'" % doc["unit"])
    errs.extend(_ref_errs(doc["producer"], "$.producer", False))
    inputs = doc["inputs"]
    if not (isinstance(inputs, list) and inputs):
        errs.append("$.inputs: empty")
        return errs
    pins = {}
    for i, ref in enumerate(inputs):
        errs.extend(_ref_errs(ref, "$.inputs[%d]" % i, True))
        if isinstance(ref, dict):
            pins[ref.get("path")] = ref.get("sha256")
    labels = doc["labels"]
    for lab in SPEND_REQUIRED_LABELS:
        if not isinstance(labels, list) or lab not in labels:
            errs.append("$.labels: required label %r missing" % lab)
    rounds = doc["rounds"]
    if not (isinstance(rounds, list) and rounds):
        errs.append("$.rounds: empty")
        return errs
    seen_ids, round_names, last_cum = set(), [], None
    for ri, rnd in enumerate(rounds):
        w = "$.rounds[%d]" % ri
        rerrs = _keys(rnd, w, ("lines", "round", "scope"))
        if not rerrs and not (_text(rnd["round"]) and _text(rnd["scope"])):
            rerrs.append("%s: round/scope not non-empty strings" % w)
        if rerrs:
            errs.extend(rerrs)
            continue
        round_names.append(rnd["round"])
        if not (isinstance(rnd["lines"], list) and rnd["lines"]):
            errs.append("%s.lines: empty" % w)
            continue
        for li, line in enumerate(rnd["lines"]):
            lw = "%s.lines[%d]" % (w, li)
            lerrs = _line_errs(line, lw, pins)
            errs.extend(lerrs)
            if lerrs:
                continue
            if line["id"] in seen_ids:
                errs.append("%s.id: duplicate %r" % (lw, line["id"]))
            seen_ids.add(line["id"])
            if last_cum is not None and line["cumulative_micros"] < last_cum:
                errs.append("%s.cumulative_micros: decreases (running "
                            "totals are non-decreasing)" % lw)
            last_cum = line["cumulative_micros"]
    totals = doc["totals"]
    terrs = _keys(totals, "$.totals", ("per_round", "program"))
    if terrs:
        errs.extend(terrs)
        return errs
    per = totals["per_round"]
    if not isinstance(per, list):
        errs.append("$.totals.per_round: not a list")
    else:
        names = [r.get("round") if isinstance(r, dict) else None for r in per]
        if names != round_names:
            errs.append("$.totals.per_round: rounds %r != $.rounds %r"
                        % (names, round_names))
        for i, r in enumerate(per):
            errs.extend(_total_errs(r, "$.totals.per_round[%d]" % i,
                                    ("basis_note", "hi_micros", "lo_micros",
                                     "round")))
    errs.extend(_total_errs(totals["program"], "$.totals.program",
                            ("basis_note", "hi_micros", "lo_micros")))
    disp = doc["dispositions"]
    if not isinstance(disp, list):
        errs.append("$.dispositions: not a list")
        return errs
    for i, d in enumerate(disp):
        dw = "$.dispositions[%d]" % i
        derrs = _keys(d, dw, ("anomaly", "disposition", "id", "rows",
                              "source"))
        if not derrs:
            if not (isinstance(d["rows"], list)
                    and all(_nonneg(x) for x in d["rows"])):
                derrs.append("%s.rows: not a list of row indices" % dw)
            derrs.extend(_source_errs(d["source"], dw + ".source"))
            derrs.extend(_pinned_errs(d["source"], dw + ".source", pins))
        errs.extend(derrs)
    return errs


# ── hh-terms-record/1 (R8.3; REQ-LE-017) ──────────────────────────────
# The terms record the About page cites (consumer R8.15): one entry per
# published terms document with URL, date and dated retrievals. A
# retrieval whose observed date wording differs from the entry's is a
# material update the record has not absorbed — the codec refuses it, so a
# stale record cannot reach a page.

TERMS_SCHEMA = "hh-terms-record/1"
TERMS_REQUIRED_IDS = ("anthropic-commercial-terms", "anthropic-consumer-terms",
                      "anthropic-aup", "claude-code-legal", "ollama-terms",
                      "hf-terms")
TERMS_DATE_KINDS = ("effective", "last_updated", "undated")
_UTC = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
_TERMS_DATE = re.compile(r"^\d{4}-\d{2}(-\d{2})?$")


@register(TERMS_SCHEMA)
def validate_terms_record(doc):
    errs = _keys(doc, "$", ("disclaimer", "re_read_rule", "recorded_at",
                            "requirement", "schema", "source", "terms"))
    if errs:
        return errs
    for k in ("disclaimer", "re_read_rule", "requirement", "source"):
        if not _text(doc[k]):
            errs.append("$.%s: empty" % k)
    if not (isinstance(doc["recorded_at"], str)
            and _UTC.match(doc["recorded_at"])):
        errs.append("$.recorded_at: not a UTC timestamp")
    terms = doc["terms"]
    if not (isinstance(terms, list) and terms):
        errs.append("$.terms: empty")
        return errs
    seen = []
    for i, t in enumerate(terms):
        w = "$.terms[%d]" % i
        e = _keys(t, w, ("date", "date_kind", "date_text", "document", "id",
                         "party", "reading", "retrievals", "url"))
        if e:
            errs.extend(e)
            continue
        if t["id"] in seen:
            errs.append("%s.id: %r duplicated" % (w, t["id"]))
        seen.append(t["id"])
        for k in ("date_text", "document", "id", "party", "reading"):
            if not _text(t[k]):
                errs.append("%s.%s: empty" % (w, k))
        if not (isinstance(t["url"], str) and t["url"].startswith("https://")):
            errs.append("%s.url: not an https URL" % w)
        if t["date_kind"] not in TERMS_DATE_KINDS:
            errs.append("%s.date_kind: %r not in %s"
                        % (w, t["date_kind"], TERMS_DATE_KINDS))
        elif (t["date_kind"] == "undated") != (t["date"] is None):
            errs.append("%s.date: null exactly when undated" % w)
        elif t["date"] is not None and not (
                isinstance(t["date"], str) and _TERMS_DATE.match(t["date"])):
            errs.append("%s.date: not YYYY-MM[-DD]" % w)
        rets = t["retrievals"]
        if not (isinstance(rets, list) and rets):
            errs.append("%s.retrievals: empty" % w)
            continue
        prev = None
        for j, r in enumerate(rets):
            rw = "%s.retrievals[%d]" % (w, j)
            before, prev = prev, r
            e = _keys(r, rw, ("by", "from", "observed", "to"))
            if e:
                errs.extend(e)
                continue
            if not (_text(r["by"]) and _text(r["observed"])):
                errs.append("%s: by/observed empty" % rw)
            if not all(isinstance(r[k], str) and _UTC.match(r[k])
                       for k in ("from", "to")) or r["from"] > r["to"]:
                errs.append("%s: from/to not ordered UTC timestamps" % rw)
            if isinstance(before, dict) and \
                    str(before.get("to", "")) > str(r["from"]):
                errs.append("%s: retrievals out of order (append-only)" % rw)
        last = rets[-1]
        if isinstance(last, dict) and last.get("observed") != t["date_text"]:
            errs.append("%s: latest retrieval observed %r != date_text %r "
                        "— a material update the record has not absorbed"
                        % (w, last.get("observed"), t["date_text"]))
    for need in TERMS_REQUIRED_IDS:
        if need not in seen:
            errs.append("$.terms: required entry %r missing (REQ-LE-017)"
                        % need)
    return errs


# ── hh-site-deploy-verify/1 (R8.9; REQ-LB-336; note 49 F8/F18) ─────────
# The post-deploy verification record ``scripts/site/verify-deploy.py``
# writes (consumers R8.27 VD-1, R8.32, CAP8.2 VD-2): every file of a
# public build at the merge commit fetched from the Pages origin and
# compared byte for byte, plus both tree sha256s. A mismatch is
# refused{deploy_mismatch:<n>}, never a pass; a transport failure is
# inconclusive{pages_unreachable}. The codec checks shape and the
# verdict's consistency with the counts — it never re-fetches. Only
# ``mode: "deploy"`` attests a deploy, and only with an https base and a
# tree built at the commit; a ``self-test`` record (a supplied tree, a
# file:// or http base, no Pages-run read) never does.

DEPLOY_SCHEMA = "hh-site-deploy-verify/1"
DEPLOY_KINDS = ("differs", "missing", "unreachable")
_HEX40 = re.compile(r"^[0-9a-f]{40}$")
_DEPLOY_REFUSED = re.compile(r"^refused\{deploy_mismatch:([1-9][0-9]*)\}$")


@register(DEPLOY_SCHEMA)
def validate_deploy_verify(doc):
    errs = _keys(doc, "record", (
        "attempts", "base", "commit", "fetched_at", "file_count",
        "local_tree", "local_tree_sha256", "mismatch_count", "mismatches",
        "mode", "pages_run", "producer", "remote_tree_sha256", "schema",
        "verdict"))
    if errs:
        return errs
    if doc["mode"] not in ("deploy", "self-test"):
        errs.append("mode: %r not deploy | self-test" % (doc["mode"],))
    if doc["local_tree"] not in ("built_at_commit", "supplied"):
        errs.append("local_tree: %r not built_at_commit | supplied"
                    % (doc["local_tree"],))
    if doc["mode"] == "deploy" and not (
            isinstance(doc["base"], str)
            and doc["base"].startswith("https://")
            and doc["local_tree"] == "built_at_commit"):
        errs.append("mode deploy needs an https base and a tree built at "
                    "the commit — anything else is a self-test")
    if not (isinstance(doc["commit"], str) and _HEX40.match(doc["commit"])):
        errs.append("commit: not a 40-hex commit")
    if not (_text(doc["base"]) and doc["base"].startswith(
            ("https://", "http://", "file://")) and doc["base"].endswith("/")):
        errs.append("base: not an origin URL ending in /")
    if not (isinstance(doc["fetched_at"], str)
            and _UTC.match(doc["fetched_at"])):
        errs.append("fetched_at: not a date -u timestamp")
    errs.extend(_keys(doc["attempts"], "attempts", ("interval_s", "max")))
    if isinstance(doc["attempts"], dict) and not (
            _is_int(doc["attempts"].get("max"))
            and doc["attempts"]["max"] >= 1
            and _nonneg(doc["attempts"].get("interval_s"))):
        errs.append("attempts: max ≥ 1 and interval_s ≥ 0 integers")
    run = doc["pages_run"]
    if isinstance(run, dict) and "state" in run:
        errs.extend(_keys(run, "pages_run", ("reason", "state")))
        if run.get("state") not in ABSENT_STATES:
            errs.append("pages_run.state: %r not a typed absent state"
                        % run.get("state"))
    else:
        errs.extend(_keys(run, "pages_run", ("conclusion", "id")))
        if isinstance(run, dict) and not (_is_int(run.get("id"))
                                          and _text(run.get("conclusion"))):
            errs.append("pages_run: id integer and conclusion text")
    errs.extend(_ref_errs(doc["producer"], "producer", False))
    if not (_nonneg(doc["file_count"]) and doc["file_count"] >= 1):
        errs.append("file_count: not a positive integer")
    if not (isinstance(doc["local_tree_sha256"], str)
            and _HEX64.match(doc["local_tree_sha256"])):
        errs.append("local_tree_sha256: not 64 lowercase hex")
    rts = doc["remote_tree_sha256"]
    if rts is not None and not (isinstance(rts, str) and _HEX64.match(rts)):
        errs.append("remote_tree_sha256: neither null nor 64 lowercase hex")
    mis = doc["mismatches"]
    if not isinstance(mis, list):
        errs.append("mismatches: not a list")
        return errs
    kinds = []
    for n, m in enumerate(mis):
        w = "mismatches[%d]" % n
        e = _keys(m, w, ("kind", "local_sha256", "path"),
                  ("detail", "remote_sha256"))
        if not e and m["kind"] not in DEPLOY_KINDS:
            e.append("%s.kind: %r not in %s" % (w, m["kind"], DEPLOY_KINDS))
        if not e and not _HEX64.match(str(m["local_sha256"])):
            e.append("%s.local_sha256: not 64 lowercase hex" % w)
        errs.extend(e)
        if not e:
            kinds.append(m["kind"])
    bad = [k for k in kinds if k != "unreachable"]
    if doc["mismatch_count"] != len(bad):
        errs.append("mismatch_count %r != differs+missing entries %d"
                    % (doc["mismatch_count"], len(bad)))
    v = doc["verdict"]
    m = _DEPLOY_REFUSED.match(v) if isinstance(v, str) else None
    if v == "verified":
        if kinds or rts != doc["local_tree_sha256"]:
            errs.append("verdict verified with mismatches or unequal tree "
                        "sha256s")
    elif m:
        if not bad or int(m.group(1)) != len(bad):
            errs.append("verdict %s does not equal the %d mismatch(es)"
                        % (v, len(bad)))
    elif v == "inconclusive{pages_unreachable}":
        if bad or "unreachable" not in kinds:
            errs.append("verdict inconclusive needs only unreachable "
                        "entries")
    else:
        errs.append("verdict %r not verified | refused{deploy_mismatch:<n>}"
                    " | inconclusive{pages_unreachable}" % (v,))
    return errs


def deploy_reference(repo_root, rel, base=None, where="deploy-verify record"):
    """The reference a run carries to a committed, verified deploy record:
    {path, sha256, commit, verdict, fetched_at, tree_sha256}. The record
    must pass this codec, attest a deploy (``mode: "deploy"``) with verdict
    ``verified`` and, when ``base`` is given, name that base. The one
    reader of a deploy record for its consumers (R9.5, DF-CAP8.1-6 item c;
    the screenshot review tool and the launch-kit images); anything else
    refuses, ``where`` naming the caller's flag."""
    p = Path(repo_root) / rel
    try:
        raw = p.read_bytes()
        d = json.loads(raw)
    except (OSError, ValueError) as e:
        raise Refusal("%s %s: %s" % (where, rel, e))
    errs = validate(d) if isinstance(d, dict) and d.get("schema") == \
        DEPLOY_SCHEMA else ["schema is not %s" % DEPLOY_SCHEMA]
    if errs or d["mode"] != "deploy" or d["verdict"] != "verified" or \
            (base is not None and d["base"] != base):
        raise Refusal("%s %s is not a verified deploy record%s (verdict %r, "
                      "mode %r%s)" % (
                          where, rel, "" if base is None else " of " + base,
                          d.get("verdict") if isinstance(d, dict) else None,
                          d.get("mode") if isinstance(d, dict) else None,
                          "; " + errs[0] if errs else ""))
    return {"path": rel, "sha256": sha256_hex(raw), "commit": d["commit"],
            "verdict": d["verdict"], "fetched_at": d["fetched_at"],
            "tree_sha256": d["remote_tree_sha256"]}


# ── hh-site-review/1 (R8.18; REQ-LB-246/247; note 48 F19) ─────────────
# The screenshot review record that scripts/site/review/shoot.py writes:
# the probe findings of every shot (A1–A12, the breakpoint leg L, the
# harness check H) with PNG hashes, the 320 px reflow probes, the
# agent-read HF rubric and at most four committed PNGs (Q-L40). The
# verdict is green only when no shot, reflow probe or rubric row fails.

REVIEW_SCHEMA = "hh-site-review/1"
REVIEW_KEYS = ("A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8", "A9", "A10",
               "A11", "A12", "L")
_FAIL_KEYS = ("A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8", "A9", "A10",
              "A11", "A12", "H", "L")  # the verdict's order
# F19's HF rubric: (dimension, HF baseline, HH target, must score 2 —
# phone layout, typed absences, receipts, weight, accessibility)
REVIEW_RUBRIC = (
    ("First screen answers \"what did it find\"", 2, "2 at 1440 and 390",
     False),
    ("Uncertainty on every estimate", 2, "2", False),
    ("Separation/tie semantics explicit and honest", 1, "2", False),
    ("Per-task drill-down", 2, "2 once pinned", False),
    ("Reliability view", 2, "2", False),
    ("Noise view", 2, "2", False),
    ("Cost view", 2, "2 (refusals where unmetered)", False),
    ("Method transparency", 2, "2", False),
    ("Visual polish", 2, ">= 2 (judged at the mock gate)", False),
    ("Phone layout", 0, "2", True),
    ("Typed absences and negative results at equal prominence", 1, "2", True),
    ("Receipts per figure", 0, "2", True),
    ("Weight and no-JS readability", 1, "2", True),
    ("Accessibility", 0, "2", True),
)
REVIEW_CELLS = frozenset("@%s/%s/%s" % (w, t, st) for w in ("390", "768",
                         "1440") for t in ("light", "dark")
                         for st in ("collapsed", "expanded"))
_SHOT_ID = re.compile(r"^[a-z]+:/\S*@\d+/(light|dark)/(collapsed|expanded)$")


def _fail_errs(f, where):
    if not isinstance(f, dict) or not all(
            k in _FAIL_KEYS and isinstance(v, list) and v
            and all(_text(x) for x in v) for k, v in f.items()):
        return ["%s.fail: not a map of criterion → non-empty findings" % where]
    return []


@register(REVIEW_SCHEMA)
def validate_site_review(doc):
    errs = _keys(doc, "record", (
        "browser", "commit", "criteria", "pngs", "probe", "producer",
        "recipe", "recorded_at", "reflow", "rubric", "run", "schema",
        "shot_window", "shots", "trees", "verdict"), ("deploy_verify",))
    if errs:
        return errs
    if not (isinstance(doc["commit"], str) and _HEX40.match(doc["commit"])):
        errs.append("commit: not a 40-hex commit")
    # R8.29 (S-8 run 2; ADR-0487): a later run reviews a deployment — the
    # verified deploy record of the reviewed commit, whose deployed tree
    # is byte-equal to the reviewed public tree
    run, dv = doc["run"], doc.get("deploy_verify")
    if not (isinstance(run, int) and not isinstance(run, bool) and run >= 1):
        errs.append("run: not a positive integer")
    elif run > 1 and dv is None:
        errs.append("run: a run after the first reviews a deployment "
                    "(deploy_verify)")
    if dv is not None:
        e = _keys(dv, "deploy_verify", ("commit", "fetched_at", "path",
                                        "sha256", "tree_sha256", "verdict"))
        pub = [t.get("tree_sha256") for t in doc["trees"] or []
               if isinstance(t, dict) and t.get("profile") == "public"]
        if not e and not (dv["commit"] == doc["commit"]
                          and dv["verdict"] == "verified"
                          and _HEX64.match(str(dv["sha256"]))
                          and pub == [dv["tree_sha256"]]):
            e.append("deploy_verify: not a verified deploy record of the "
                     "reviewed commit whose deployed tree is the reviewed "
                     "public tree")
        errs.extend(e)
    stamps = list(doc["shot_window"] or [None])
    stamps.append(doc["recorded_at"])
    if not all(isinstance(t, str) and _UTC.match(t) for t in stamps):
        errs.append("recorded_at/shot_window: not date -u timestamps")
    errs.extend(_ref_errs(doc["producer"], "producer", False))
    errs.extend(_ref_errs(doc["probe"], "probe", False))
    if sorted(doc["criteria"]) != sorted(REVIEW_KEYS):
        errs.append("criteria: not A1–A12 and L")
    shas, bad, cells = {}, set(), {}
    for n, s in enumerate(doc["shots"] or [None]):
        w = "shots[%d]" % n
        e = _keys(s, w, ("fail", "id", "m", "page_h", "png_sha256", "size"))
        if not e and not (_SHOT_ID.match(str(s["id"]))
                          and _HEX64.match(str(s["png_sha256"]))):
            e.append("%s: id or png_sha256 malformed" % w)
        e.extend([] if e else _fail_errs(s["fail"], w))
        errs.extend(e)
        if not e:
            shas[s["id"]] = s["png_sha256"]
            bad.update(s["fail"])
            page, cell = s["id"].rsplit("@", 1)
            cells.setdefault(page, set()).add("@" + cell)
    if any(c != REVIEW_CELLS for c in cells.values()):
        errs.append("shots: a page lacks one of its 12 width × theme × "
                    "state shots")
    for n, s in enumerate(doc["reflow"]):
        e = _keys(s, "reflow[%d]" % n, ("fail", "id"))
        e.extend([] if e else _fail_errs(s["fail"], "reflow[%d]" % n))
        errs.extend(e)
        bad.update([] if e else s["fail"])
    rub = doc["rubric"] if isinstance(doc["rubric"], dict) else {}
    errs.extend(_keys(doc["rubric"], "rubric",
                      ("note", "pass", "rows", "scorer")))
    rows = rub.get("rows")
    if not (isinstance(rows, list) and len(rows) == len(REVIEW_RUBRIC)
            and all(not _keys(r, "row", ("basis", "dimension",
                                         "hf_baseline", "hh_target", "pass",
                                         "score"))
                    and [r["dimension"], r["hf_baseline"], r["hh_target"]]
                    == [d, b, t] and r["score"] in (0, 1, 2)
                    and r["pass"] is (r["score"] >= b
                                      and (r["score"] == 2 or not m2))
                    for r, (d, b, t, m2) in zip(rows, REVIEW_RUBRIC))
            and rub.get("pass") is all(r["pass"] for r in rows)):
        errs.append("rubric: 14 scored rows whose pass flags give its pass")
    pngs = doc["pngs"]
    if not isinstance(pngs, list) or len(pngs) > 4 or any(
            _keys(p, "png", ("path", "sha256", "shot"))
            or not isinstance(p["path"], str) or ".." in p["path"]
            or not p["path"].startswith("docs/build/reports/site-review/")
            or not p["path"].endswith(".png")
            or shas.get(p["shot"]) != p["sha256"] for p in pngs):
        errs.append("pngs: at most four (Q-L40), each a shot of this record "
                    "under docs/build/reports/site-review/")
    named = [k for k in _FAIL_KEYS if k in bad]
    if rub.get("pass") is not True:
        named.append("rubric")
    want = "red{%s}" % ",".join(named) if named else "green"
    if doc["verdict"] != want:
        errs.append("verdict %r != %r from the shots and rubric"
                    % (doc["verdict"], want))
    return errs

# ── hh-external-reference/1 (R8.16; REQ-LA-101…116/214; note 44 F13) ──
# The HF board as a labelled external reference. Shape and the typed
# states only; the aggregates are proven by the producer's recompute
# (``hf_reference.py --check-offline``). A record that lacks a pin, a
# method dimension, either interval family or the label refuses.

EXTERNAL_SCHEMA = "hh-external-reference/1"
EXTERNAL_LABEL = ("external reference — different serving setup, 3 "
                  "attempts, HF's harness versions; not an HH measurement")
METHOD_DIMENSIONS = (
    "task tree", "attempts per task", "model and serving", "effort",
    "harness versions", "Claude Code wire", "network", "agent time limit",
    "verifier time limit", "context and reply limits", "sampling",
    "infra handling", "integrity rule", "estimator and interval",
    "concurrency", "execution environment", "run dates", "cost basis")
EXT_STATES = re.compile(
    r"^(computed|scored|unavailable\{(task_absent_on_hf|task_unscored_on_hf|"
    r"cell_absent):[^}]+\}|partial\{attempts_lt_3:[^}]+\}|"
    r"refused\{(set_has_unavailable_task|cell_absent)\})$")
EXT_CELLS = [(h, e) for h in ("mini-swe-agent", "pi", "claude-code")
             for e in ("high", "low")]
# R8.21b (REQ-LB-237, ADR-0475): the paired differences' sign conventions;
# a record carries exactly one (the 2026-12-02 version high − low, later
# versions low − high, the P4-C packet's V1 − baseline sign)
EXT_CONTRASTS = ("high − low", "low − high")
# a later version's optional pointer to the version it supersedes: a dated
# sibling file, earlier than the record's own recorded_at (REQ-LB-325)
_EXT_PRIOR = re.compile(r"^docs/build/reports/(\d{4}-\d{2}-\d{2})"
                        r"-hf-external-reference\.json$")
_DAY = re.compile(r"^\d{8}$")
_TALLY = ("agent_limit_hits", "agent_limit_passes", "calls",
          "infra_excluded", "output_tokens", "passes", "scored")


def _hex_errs(obj, where, *keys):
    return ["%s.%s: not 64 lowercase hex" % (where, k) for k in keys
            if not (isinstance(obj.get(k), str) and _HEX64.match(obj[k]))]


def _texts(obj, where, *keys):
    return ["%s.%s: empty" % (where, k) for k in keys
            if not _text(obj.get(k))]


def _rows(obj, where, required, optional=()):
    """A non-empty list of closed objects: (errors, usable rows)."""
    if not (isinstance(obj, list) and obj):
        return ["%s: empty" % where], []
    errs, good = [], []
    for i, row in enumerate(obj):
        e = _keys(row, "%s[%d]" % (where, i), required, optional)
        errs.extend(e)
        if not e:
            good.append(("%s[%d]" % (where, i), row))
    return errs, good


def _floats(node, where="$"):
    if isinstance(node, float):
        return ["%s: float leaf (integer units only)" % where]
    items = node.items() if isinstance(node, dict) else enumerate(node) \
        if isinstance(node, list) else ()
    return [e for k, v in items for e in _floats(v, "%s/%s" % (where, k))]


def _pins_errs(doc):
    """producer + inputs with recompute classes (REQ-LB-306/LA-215)."""
    errs = _ref_errs(doc["producer"], "$.producer", False)
    if not (isinstance(doc["inputs"], list) and doc["inputs"]):
        return [*errs, "$.inputs: empty"]
    for i, ref in enumerate(doc["inputs"]):
        errs.extend(_ref_errs(ref, "$.inputs[%d]" % i, True))
    return errs


def _iv_errs(iv, where, kind):
    if not isinstance(iv, dict) or iv.get("kind") != kind:
        return ["%s: kind is not %r" % (where, kind)]
    if not (_is_int(iv.get("lo_ppm")) and _is_int(iv.get("hi_ppm"))
            and iv["lo_ppm"] <= iv["hi_ppm"]):
        return ["%s: lo_ppm/hi_ppm not ordered integers" % where]
    if kind == "task_bootstrap" and not (
            _is_int(iv.get("draws")) and iv["draws"] >= 10000):
        return ["%s: fewer than 10,000 draws" % where]
    if kind == "wilson_fractional_passes" and "HF's own rule" not in str(
            iv.get("label")):
        return ["%s: not labelled as HF's own rule" % where]
    return []


def _ext_set_errs(where, st):
    errs, rows = _rows(st.get("per_task"), where + ".per_task",
                       (*_TALLY, "state", "task"))
    bad = []
    for w, r in rows:
        if not all(_nonneg(r[k]) for k in _TALLY):
            errs.append("%s: tallies not non-negative integers" % w)
        elif not (r["passes"] <= r["scored"]
                  and r["agent_limit_passes"] <= r["agent_limit_hits"]
                  <= r["scored"]):
            errs.append("%s: tallies inconsistent" % w)
        if not EXT_STATES.match(str(r["state"])):
            errs.append("%s.state: %r" % (w, r["state"]))
        if r["state"] != "scored":
            bad.append(r["task"])
    if (st.get("state") == "computed") == bool(bad):
        errs.append("%s: aggregate computed iff every task is scored "
                    "(%s)" % (where, bad))
    if st.get("state") == "computed":
        errs.extend(_iv_errs(st.get("interval"), where + ".interval",
                             "task_bootstrap"))
        errs.extend(_iv_errs(st.get("interval_hf_rule"),
                             where + ".interval_hf_rule",
                             "wilson_fractional_passes"))
        if st.get("pass_k_display") != "context_only":
            errs.append("%s: pass_all3/pass_any3 without display "
                        "context_only" % where)
        errs.extend("%s.%s: not an integer" % (where, k) for k in (
            "rate_ppm", "pass_all3_ppm", "pass_any3_ppm", "scored",
            "infra_excluded", "agent_limit_hits") if not _nonneg(st.get(k)))
    return errs


def _ext_version_errs(doc):
    """One sign convention per record (a mixed record refuses) and the
    optional ``supersedes`` pointer's shape (R8.21b; ADR-0475)."""
    errs = []
    pairs = doc["paired_differences"]
    signs = sorted({p.get("contrast") for p in pairs if isinstance(p, dict)}
                   if isinstance(pairs, list) else (), key=str)
    if any(s not in EXT_CONTRASTS for s in signs):
        errs.append("$.paired_differences: contrast %r not one of %s"
                    % (signs, " / ".join(EXT_CONTRASTS)))
    elif len(signs) > 1:
        errs.append("$.paired_differences: mixed contrasts %r — one sign "
                    "convention per record (REQ-LB-237)" % signs)
    if "supersedes" not in doc:
        return errs
    sup = doc["supersedes"]
    e = _keys(sup, "$.supersedes", ("path", "sha256"))
    if e:
        return [*errs, *e]
    errs.extend(_hex_errs(sup, "$.supersedes", "sha256"))
    m = _EXT_PRIOR.match(str(sup["path"]))
    if not m or not m.group(1) < str(doc["recorded_at"]):
        errs.append("$.supersedes.path: not an earlier dated "
                    "hh-external-reference/1 file")
    return errs


@register(EXTERNAL_SCHEMA)
def validate_external_reference(doc):
    errs = _keys(doc, "$", (
        "attribution", "benchmark", "cells", "computation",
        "effort_framing", "files", "index", "ingest", "inputs", "label",
        "labels", "licence", "method_differences", "paired_differences",
        "producer", "recorded_at", "release", "rows", "schema",
        "task_sets", "ticket"), ("supersedes",))
    if errs:
        return errs
    errs = [*_floats(doc), *_pins_errs(doc), *_ext_version_errs(doc)]
    if doc["label"] != EXTERNAL_LABEL or EXTERNAL_LABEL not in doc["labels"]:
        errs.append("$.label: not the fixed external-reference label")
    rel = doc["release"]
    e = _keys(rel, "$.release", ("board", "bucket", "date", "id",
                                 "space_commit", "space_tag"))
    errs.extend(e or _texts(rel, "$.release", *rel))
    if not e and not _HEX40.match(rel["space_commit"]):
        errs.append("$.release.space_commit: not a 40-hex commit")
    idx = doc["index"]
    e = _keys(idx, "$.index", ("bytes", "fetched_at", "sha256", "url"))
    errs.extend(e or _hex_errs(idx, "$.index", "sha256"))
    if not e and not (_nonneg(idx["bytes"]) and _UTC.match(
            str(idx["fetched_at"])) and str(idx["url"]).startswith(
                "https://")):
        errs.append("$.index: bytes/fetched_at/url not pinned")
    e, files = _rows(doc["files"], "$.files", ("bytes", "effort", "harness",
                                               "path", "sha256"))
    errs.extend(e)
    if [(f["harness"], f["effort"]) for _w, f in files] != EXT_CELLS:
        errs.append("$.files: not the six pinned cells")
    for w, f in files:
        errs.extend([*_hex_errs(f, w, "sha256"), *_texts(f, w, "path")])
        if not (_nonneg(f["bytes"]) and f["bytes"] >= 1):
            errs.append("%s.bytes: not a positive integer" % w)
    ing = doc["ingest"]
    errs.extend(_keys(ing, "$.ingest", (
        "bytes_from", "class", "index_rechecked", "index_verification",
        "observed", "state")))
    if isinstance(ing, dict) and (ing.get("class") != "online-while-served"
                                  or not _text(ing.get("state"))):
        errs.append("$.ingest: class/state")
    errs.extend(_texts(doc, "$", "attribution", "effort_framing"))
    errs.extend(_keys(doc["computation"], "$.computation", (
        "agent_limit_rule", "estimator", "interval_hf_rule",
        "interval_primary", "paired", "recompute")))
    prim = doc["computation"].get("interval_primary", {})
    errs.extend(_texts(prim, "$.computation.interval_primary", "seed",
                       "quantile_rule"))
    if [(c.get("harness"), c.get("effort")) for c in doc["cells"]] \
            != EXT_CELLS or len(doc["paired_differences"]) != 6:
        errs.append("$.cells/$.paired_differences: not the six cells and "
                    "pairs")
    e, sets = _rows(doc["task_sets"], "$.task_sets", ("id", "source",
                                                      "tasks"))
    errs.extend(e)
    for w, s in sets:
        src = s["source"]
        if not (isinstance(src, dict) and _text(src.get("path"))
                and _text(src.get("field")) and isinstance(
                    src.get("sha256"), str) and _HEX64.match(src["sha256"])):
            errs.append("%s.source: path, sha256 and field required" % w)
    if not (isinstance(doc["cells"], list) and doc["cells"]):
        errs.append("$.cells: empty")
    for i, c in enumerate(doc["cells"] if isinstance(doc["cells"], list)
                          else ()):
        w = "$.cells[%d]" % i
        if not isinstance(c, dict) or not EXT_STATES.match(
                str(c.get("state"))):
            errs.append("%s: no typed state" % w)
        elif c["state"] == "computed":
            e = _keys(c, w, (
                "all_tasks", "effort", "harness", "harness_version_hf",
                "mixed_trials", "model", "provider_mix", "run_id_span",
                "sets", "state", "trial_medians"))
            errs.extend(e)
            if e:
                continue
            span = c["run_id_span"]
            if not (isinstance(span, dict) and all(_DAY.match(str(
                    span.get(k))) for k in ("first", "last"))
                    and span["first"] <= span["last"]):
                errs.append("%s.run_id_span: not ordered days" % w)
            e, mix = _rows(c["provider_mix"], w + ".provider_mix",
                           ("provider", "scored_trials"))
            errs.extend([*e, *("%s: not positive" % mw for mw, m in mix
                               if not _nonneg(m["scored_trials"]))])
            if [s.get("set") for s in c["sets"]] != [
                    s["id"] for _w, s in sets]:
                errs.append("%s.sets: not the record's task sets" % w)
            errs.extend(_texts(c, w, "mixed_trials", "harness_version_hf"))
            for st in c["sets"]:
                errs.extend(_ext_set_errs("%s/%s" % (w, st.get("set")), st))
    for i, p in enumerate(doc["paired_differences"]):
        w = "$.paired_differences[%d]" % i
        if p.get("state") == "computed" and (
                not str(p.get("label", "")).startswith("descriptive")
                or not _is_int(p.get("diff_ppm"))
                or _iv_errs(p.get("interval"), w, "task_bootstrap")):
            errs.append("%s: not a descriptive paired difference" % w)
    e, rows = _rows(doc["method_differences"], "$.method_differences",
                    ("dimension", "hf", "hh_p2", "hh_p4c", "source"))
    errs.extend(e)
    for w, m in rows:
        errs.extend(_texts(m, w, *m))
        if m["dimension"] == "network" and m["hh_p4c"] != "no network":
            errs.append("%s: the P4-C network cell reads 'no network'" % w)
    errs.extend("$.method_differences: dimension %r missing" % d
                for d in METHOD_DIMENSIONS
                if d not in [m["dimension"] for _w, m in rows])
    errs.extend(_rows(doc["rows"], "$.rows", (
        "effort", "harness", "harness_name", "hf_version", "hh_arm_kind",
        "hh_interval", "hh_source", "hh_theta_ppm", "hh_version",
        "interval", "rate_ppm", "set", "tasks"))[0])
    return errs


# ── hh-gap-extract/1 (R8.16; REQ-LA-201/215, REQ-LB-342; note 45 F11) ──
# Per-slot derived evidence from retained, manifest-pinned files. Labels
# and manifest-relative names only — no retained-root path and no
# transcript text: every object is closed and every string is bounded.

GAP_EXTRACT_SCHEMA = "hh-gap-extract/1"
GAP_FILE_ROLES = ("agent_stderr", "agent_stdout", "cell_report",
                  "mediator_wal", "slot_result", "slot_store_set")
GAP_MANIFESTS = ("p4c", "p4c-completion", "w4", "w4x")
GAP_MAX_STRING = 400
_CALLS = ("completion_tokens_sum", "effort_applied", "effort_requested",
          "latency_ms_median", "n", "queue_wait_ms_max", "served_model")
_END = re.compile(r"^(agent_timeout|exited\{\d+\}|drive_rc\{-?\d+\})$")
_TYPED = re.compile(r"^(not_applicable|unavailable)\{[a-z_]+\}$")
_SLOT_KEYS = ("agent_end_cause", "arm", "crash", "egress", "files",
              "model_calls", "net_failure", "replicate", "slot_id", "task",
              "verify_attempts", "window")


def _long(node):
    if isinstance(node, str):
        return [node[:60]] if len(node) > GAP_MAX_STRING else []
    vals = node.values() if isinstance(node, dict) else node \
        if isinstance(node, list) else ()
    return [x for v in vals for x in _long(v)]


def _typed_or(obj, where, required, optional=()):
    """A typed absence, or a closed object."""
    if isinstance(obj, str) and _TYPED.match(obj):
        return []
    return _keys(obj, where, required, optional)


@register(GAP_EXTRACT_SCHEMA)
def validate_gap_extract(doc):
    errs = _keys(doc, "$", (
        "arms", "dated_notes", "inputs", "labels", "patterns", "producer",
        "recorded_at", "refusal_vocabulary", "schema", "slots", "sources",
        "ticket"))
    if errs:
        return errs
    errs = [*_floats(doc), *_pins_errs(doc)]
    errs.extend("string longer than %d characters (no transcript text): "
                "%r…" % (GAP_MAX_STRING, s) for s in _long(doc))
    e, srcs = _rows(doc["sources"], "$.sources", (
        "manifests", "recompute", "retained_root_label", "slots", "state",
        "window"), ("proxy",))
    errs.extend(e)
    for w, s in srcs:
        if s["recompute"] not in RECOMPUTE_CLASSES:
            errs.append("%s.recompute: %r" % (w, s["recompute"]))
        if "/" in s["retained_root_label"]:
            errs.append("%s: a label, not a path" % w)
        e, mans = _rows(s["manifests"], w + ".manifests",
                        ("chain", "committed", "id", "sha256"))
        errs.extend(e)
        for mw, m in mans:
            errs.extend(_hex_errs(m, mw, "sha256"))
    errs.extend(_rows(doc["arms"], "$.arms", (
        *_CALLS, "arm", "completion_tokens_per_call_median_x2",
        "effort_set_via", "window"))[0])
    ids = [p.get("id") for p in doc["patterns"]]
    e, slots = _rows(doc["slots"], "$.slots", _SLOT_KEYS)
    errs.extend(e)
    seen = {}
    for w, s in slots:
        key = (s["window"], s["slot_id"])
        if key in seen:
            errs.append("%s: duplicate slot" % w)
        seen[key] = True
        e, files = _rows(s["files"], w + ".files", ("manifest", "name", "role", "sha256"), ("members",))
        errs.extend(e)
        for fw, f in files:
            errs.extend(_hex_errs(f, fw, "sha256"))
            if f["role"] not in GAP_FILE_ROLES or not str(
                    f["name"]).startswith("./") or f["manifest"] \
                    not in GAP_MANIFESTS:
                errs.append("%s: role/name/manifest" % fw)
        eg = s["egress"]
        errs.extend(_typed_or(eg, w + ".egress", (
            "agent_phase_denied_hosts", "decided_rows", "deny_rows",
            "phase_basis", "verify_phase_denied_hosts")))
        errs.extend(e for h in (eg.get("agent_phase_denied_hosts", ())
                                if isinstance(eg, dict) else ())
                    for e in _keys(h, w + ".egress", ("host", "rows")))
        errs.extend(_typed_or(s["model_calls"], w + ".model_calls",
                              ("latency_ms_median", "n"), _CALLS))
        if not _END.match(str(s["agent_end_cause"])):
            errs.append("%s.agent_end_cause" % w)
        nf = s["net_failure"]
        if not (isinstance(nf, str) and nf.startswith(
                ("not_applicable{", "unavailable{"))) and not (
                isinstance(nf, dict) and nf.get("regex_id") in ids
                and isinstance(nf.get("matched"), bool)):
            errs.append("%s.net_failure: no pinned pattern or typed state"
                        % w)
        cr = s["crash"]
        if cr != "none" and not (isinstance(cr, str) and cr.startswith(
                "unavailable{")) and not (isinstance(cr, dict) and cr.get(
                    "marker_id") in ids and _is_int(cr.get("exit"))):
            errs.append("%s.crash" % w)
        if isinstance(cr, dict):
            errs.extend(_keys(cr, w + ".crash", (
                "exit", "marker_id", "marker_in", "marker_matched")))
    return errs


# ── hh-gap-analysis/1 (R8.16; REQ-LA-202…215; note 45 F10/F11) ────────

GAP_ANALYSIS_SCHEMA = "hh-gap-analysis/1"
GAP_LABELS = (
    "descriptive; not causal", EXTERNAL_LABEL,
    "P4-C's HH arm is the HH-native port and its agent had no network",
    "post hoc — hypotheses generated from these data",
    "P2 egress and timeout evidence is operator-archive-verified; the "
    "W4/W4x archive is private")
GAP_CAUSES = (
    "agent_network_restriction", "harness_crash_scored_fail",
    "small_sample_uncertainty", "agent_time_limit", "hh_native_port",
    "serving_route", "harness_version", "verifier_timeouts",
    "attempt_counts", "hf_side_corrections")
GAP_EVIDENCE = ("mechanism_observed", "association", "computation",
                "facts_only", "ruled_out")
GAP_ABSENCES = (
    "not_recorded{p2_verifier_deadline}", "unmetered{pi,claude-code:tokens}",
    "untested{serving_route}", "untested{harness_version}",
    "external{hf_corrections}", "post_hoc{p4c_net_failure_flag}")


GAP_FLAG = "post_hoc{p4c_net_failure_flag}"
GAP_DISCLOSURES = ["N-5", "N-2", "rc-15", "operator-archive"]


def _net_errs(cause):
    """REQ-LA-206: a P4-C network figure is typed or a pinned-store count,
    labelled post hoc and outcome-correlated; a residual has its interval
    and says it is never an effect."""
    errs = []
    for m in [*cause["measures"], *cause["residual_gap"]]:
        lab = str(m.get("label"))
        if ("state" in m or "pinned" in str(m.get("name"))) and not (
                GAP_FLAG in lab and "outcome-correlated" in lab):
            errs.append("P4-C network figure not labelled post hoc and "
                        "outcome-correlated")
        if "P4-C" in str(m.get("name")) + str(m.get("set")) \
                or "name" in m and m["name"].startswith("network share"):
            if "value_ppm" in m or "gap_ppm" in m:
                errs.append("P4-C network share carries a value")
        if "name" not in m and "state" not in m and not (
                isinstance(m.get("interval"), dict)
                and "never an effect" in lab):
            errs.append("residual without interval or label")
    return errs


def _gap_v2_errs(doc):
    """R8.37: a later version names the version it supersedes and may carry
    the GAP-DX1 ``diagnostic``: the frozen results record by sha256 with
    its outcome class verbatim (REQ-LA-227); the cause keeps its status."""
    errs = []
    if "supersedes" in doc:
        sup = doc["supersedes"]
        errs.extend(_keys(sup, "$.supersedes", ("path", "sha256")) or
                    _hex_errs(sup, "$.supersedes", "sha256"))
    if "diagnostic" not in doc:
        return errs
    d = doc["diagnostic"]
    e = _keys(d, "$.diagnostic", (
        "all_planned_bounds", "cause", "disclosures", "freeze", "id",
        "label", "manipulation_check", "outcome", "reasons", "record",
        "unresolved"))
    errs.extend(e)
    if e:
        return errs
    errs.extend(_ref_errs(d["record"], "$.diagnostic.record", False))
    if not (_text(d["outcome"]) and isinstance(d["reasons"], list)):
        errs.append("$.diagnostic: the outcome class is not verbatim text")
    if (d["freeze"] or {}).get("state") != "frozen":
        errs.append("$.diagnostic.freeze: not a frozen results record")
    if d["cause"] not in GAP_CAUSES:
        errs.append("$.diagnostic.cause: %r" % d["cause"])
    if not _text(d["label"]):
        errs.append("$.diagnostic.label: empty")
    return errs


@register(GAP_ANALYSIS_SCHEMA)
def validate_gap_analysis(doc):
    errs = _keys(doc, "$", (
        "absences", "causes", "classification_rules", "dated_notes",
        "disclosures", "gap", "inputs", "label", "labels", "per_task",
        "producer", "recorded_at", "schema", "sets", "ticket",
        "time_limits"), ("diagnostic", "supersedes"))
    if errs:
        return errs
    errs = _gap_v2_errs(doc)
    errs.extend([*_floats(doc), *_pins_errs(doc)])
    if doc["label"] != GAP_LABELS[0]:
        errs.append("$.label: not %r" % GAP_LABELS[0])
    errs.extend("$.labels: %r missing" % x for x in GAP_LABELS
                if x not in doc["labels"])
    ids = [a.get("id") for a in doc["absences"]]
    errs.extend("$.absences: %r missing" % a for a in GAP_ABSENCES
                if a not in ids)
    for i, a in enumerate(doc["absences"]):
        errs.extend(_keys(a, "$.absences[%d]" % i, ("facts", "id")))
    net = [a for a in doc["absences"]
           if a.get("id") == "post_hoc{p4c_net_failure_flag}"]
    if net and "outcome-correlated" not in str(net[0].get("facts")):
        errs.append("$.absences: the P4-C flag is not labelled "
                    "outcome-correlated")
    e, causes = _rows(doc["causes"], "$.causes", (
        "can_establish", "cannot_establish", "caption", "evidence_class",
        "id", "measures", "rank", "residual_gap", "scope",
        "settling_experiment", "status_class", "status_token"))
    errs.extend(e)
    for w, c in causes:
        errs.extend(_texts(c, w, "can_establish", "cannot_establish",
                           "caption", "scope", "settling_experiment",
                           "status_class", "status_token"))
        if c["evidence_class"] not in GAP_EVIDENCE:
            errs.append("%s.evidence_class: %r" % (w, c["evidence_class"]))
        if not (_nonneg(c["rank"]) or c["rank"] == "unranked"):
            errs.append("%s.rank" % w)
        for m in c["measures"]:
            errs.extend(_keys(m, w + ".measures", ("derivation", "name"),
                              ("count", "label", "of", "state",
                               "value_ppm")))
        if c["id"] == GAP_CAUSES[0]:
            errs.extend("%s: %s" % (w, x) for x in _net_errs(c))
    if [d.get("id") for d in doc["disclosures"]] != GAP_DISCLOSURES:
        errs.append("$.disclosures: not %s" % GAP_DISCLOSURES)
    for key, n in (("gap", 5), ("time_limits", 5), ("per_task", 104)):
        if len(doc[key]) != n:
            errs.append("$.%s: not %d rows" % (key, n))
    errs.extend(_keys(doc["classification_rules"], "$.classification_rules",
                      ("harness_internal_deny", "harness_internal_hits",
                       "task_network_flag")))
    errs.extend("$.causes: %r missing" % x for x in GAP_CAUSES
                if x not in [c["id"] for _w, c in causes])
    e, rows = _rows(doc["per_task"], "$.per_task", (
        "contribution_ppm", "diff_ppm", "hf", "hh", "pair", "set", "task"))
    errs.extend(e)
    for w, r in rows:
        errs.extend(_keys(r["hf"], w + ".hf", (
            "agent_limit_hits", "infra_excluded", "k", "scored")))
        errs.extend(_keys(r["hh"], w + ".hh", (
            "crash_slots", "deny_slots", "k", "n", "net_failure_slots",
            "timeouts")))
        if not (_is_int(r["diff_ppm"]) and _is_int(r["contribution_ppm"])):
            errs.append("%s: ppm not integers" % w)
    e, gaps = _rows(doc["gap"], "$.gap", ("gap_ppm", "interval", "pair",
                                          "set"))
    errs.extend(e)
    for w, g in gaps:
        iv = g["interval"]
        if not (isinstance(iv, dict) and iv.get("kind")
                == "two_stage_bootstrap" and _text(iv.get("seed"))
                and _text(iv.get("quantile_rule")) and _nonneg(
                    iv.get("draws")) and _is_int(iv.get("lo_ppm"))
                and _is_int(iv.get("hi_ppm"))):
            errs.append("%s.interval: seed, draws and quantile rule "
                        "required" % w)
    return errs


# ── hh-dataset-scan/1 (R8.21; REQ-LB-331 / REQ-LE-005 / REQ-LE-009) ────
# The read-only HF dataset scan (scripts/dataset-scan.py). Shape only:
# the sums, the tree-listing digest and the role path-list digests are
# recomputed by ``dataset-scan.py --check`` (this module never sums).

DATASET_SCAN_SCHEMA = "hh-dataset-scan/1"
SCAN_OUTCOMES = ("scanned", "carried", "fetch_error")
SCAN_KINDS = ("file", "tar", "oci")
SCAN_SURFACES = ("file", "archive_member", "oci_member")
SCAN_CLASSES = ("pem_private_key_header", "pem_non_private_header",
                "pem_non_header_text", "pem_bare_prefix",
                "hf_fixture_prefix", "hf_fixture_case_variant",
                "hf_identifier_shape", "hf_alnum_shape",
                "aws_documented_example", "unclassified")
SCAN_XH105 = re.compile(r"^(pending_ruling|compliant|(deviation|removal)"
                        r"\{[A-Za-z0-9_.:#/ -]+\})$")
_REV40 = re.compile(r"^[0-9a-f]{40}$")
_FX_ROW = re.compile(r"^FX-[A-Z0-9]+-[0-9]+$")
_DETECTOR = re.compile(r"^[a-z_]+(:[a-z0-9_]+)?$")


def _counts(obj, where, pattern):
    if not isinstance(obj, dict):
        return ["%s: not an object" % where]
    return ["%s[%r]: key or count refused" % (where, k) for k, v in
            obj.items() if not (pattern.match(k) and _nonneg(v))]


def _strs(obj, where, nonempty=False):
    if not (isinstance(obj, list) and all(_text(x) for x in obj)) or \
            (nonempty and not obj):
        return ["%s: not a list of strings" % where]
    return []


def _scan_file_errs(f, w):
    errs = _keys(f, w, ("path", "bytes", "oid", "lfs", "sha256", "role",
                        "kind", "outcome", "text_members", "binary_members",
                        "undecoded", "layers", "hits", "dispositions",
                        "unregistered", "classification_mismatch", "canary",
                        "claude_code_members"))
    if errs:
        return errs
    errs.extend([*_hex_errs(f, w, "sha256"), *_texts(f, w, "path", "oid")])
    errs.extend(["%s.%s: not a count" % (w, k) for k in (
        "bytes", "text_members", "binary_members", "undecoded", "layers",
        "classification_mismatch") if not _nonneg(f[k])])
    if not isinstance(f["lfs"], bool):
        errs.append("%s.lfs: not a boolean" % w)
    if f["kind"] not in SCAN_KINDS or f["outcome"] not in SCAN_OUTCOMES:
        errs.append("%s: kind/outcome outside %s/%s" % (w, SCAN_KINDS,
                                                         SCAN_OUTCOMES))
    if f["role"] is not None and not _text(f["role"]):
        errs.append("%s.role: not null or a role" % w)
    errs.extend(_counts(f["hits"], w + ".hits", _DETECTOR))
    errs.extend(_disp_errs(f["dispositions"], w + ".dispositions"))
    for i, u in enumerate(f["unregistered"] if isinstance(
            f["unregistered"], list) else [None]):
        uw = "%s.unregistered[%d]" % (w, i)
        e = _keys(u, uw, ("detector", "class", "count", "samples"))
        if not e and (u["class"] not in SCAN_CLASSES or not _nonneg(
                u["count"]) or not _DETECTOR.match(str(u["detector"]))):
            e.append("%s: detector/class/count refused" % uw)
        errs.extend(e or _strs(u["samples"], uw + ".samples"))
    c = f["canary"]
    e = _keys(c, w + ".canary", ("occurrences", "by_surface"))
    if not e and not (_nonneg(c["occurrences"]) and isinstance(
            c["by_surface"], dict) and all(k in SCAN_SURFACES and _nonneg(v)
                                           for k, v in
                                           c["by_surface"].items())):
        e.append("%s.canary: counts by surface refused" % w)
    return [*errs, *e, *_strs(f["claude_code_members"],
                              w + ".claude_code_members")]


def _disp_errs(rows, where):
    if not isinstance(rows, list):
        return ["%s: not a list" % where]
    errs = []
    for i, d in enumerate(rows):
        dw = "%s[%d]" % (where, i)
        e = _keys(d, dw, ("detector", "registry_row", "count"))
        if not e and not (_DETECTOR.match(str(d["detector"])) and
                          _FX_ROW.match(str(d["registry_row"])) and
                          _is_int(d["count"]) and d["count"] >= 1):
            e.append("%s: detector, FX row id and count >= 1 required" % dw)
        errs.extend(e)
    return errs


@register(DATASET_SCAN_SCHEMA)
def validate_dataset_scan(doc):
    top = ("schema", "dataset", "tree", "base", "delta", "selection",
           "secret", "contamination", "roles", "oci", "claude_code",
           "fetch_errors", "files", "procedure", "scanned_at", "network",
           "verdict", "scratch_deleted")
    errs = _keys(doc, "$", top)
    if errs:
        return errs
    ds = doc["dataset"]
    errs.extend(_keys(ds, "$.dataset",
                      ("repo", "revision", "visibility", "api")))
    if not errs:
        if not (_text(ds["repo"]) and _REV40.match(str(ds["revision"]))
                and ds["visibility"] in ("public", "private")):
            errs.append("$.dataset: repo, 40-hex revision, visibility")
        a = ds["api"]
        e = _keys(a, "$.dataset.api", ("sha", "head_sha", "card_data",
                                       "read_at"))
        if not e and not (a["sha"] == ds["revision"] and _REV40.match(
                str(a["head_sha"])) and a["card_data"] in ("null", "present")
                and _UTC.match(str(a["read_at"]))):
            e.append("$.dataset.api: sha must equal the revision; head_sha, "
                     "card_data null|present, read_at UTC")
        errs.extend(e)
    t = doc["tree"]
    e = _keys(t, "$.tree", ("file_count", "bytes", "listing_sha256",
                            "listing_rule"))
    errs.extend(e or ([*_hex_errs(t, "$.tree", "listing_sha256"), *[
        "$.tree.%s: not a count" % k for k in ("file_count", "bytes")
        if not _nonneg(t[k])]]))
    if (doc["base"] is None) != (doc["delta"] is None):
        errs.append("$.base and $.delta: both null or both present")
    elif doc["base"] is not None:
        b = doc["base"]
        e = _keys(b, "$.base", ("record", "sha256", "revision"))
        errs.extend(e or [
            *_ref_errs({"path": b["record"], "sha256": b["sha256"]},
                       "$.base", False),
            *([] if _REV40.match(str(b["revision"]))
              else ["$.base.revision: not 40 hex"])])
        e = _keys(doc["delta"], "$.delta", ("added", "modified", "deleted"))
        errs.extend(e or [x for k in ("added", "modified", "deleted") for x in
                      _strs(doc["delta"][k], "$.delta." + k)])
    errs.extend(_strs(doc["selection"], "$.selection"))
    s = doc["secret"]
    e = _keys(s, "$.secret", (
        "tool", "registry", "mask_set", "members_scanned", "skipped_binary",
        "undecoded", "hits_by_detector", "dispositions", "registered_hits",
        "unregistered_hits", "unregistered", "classification_mismatch"))
    if not e:
        tool = s["tool"]
        e.extend(_keys(tool, "$.secret.tool", ("name", "git_head",
                                           "binary_sha256", "argv")))
        if not e and not (tool["name"] == "hh-secret-scan" and _REV40.match(
                str(tool["git_head"])) and not _hex_errs(
                    tool, "", "binary_sha256") and not _strs(tool["argv"],
                                                             "", True)):
            e.append("$.secret.tool: hh-secret-scan, git_head, binary sha, "
                     "argv")
        e.extend(_ref_errs(s["registry"], "$.secret.registry", False))
        e.extend(["$.secret.%s: not a count" % k for k in (
            "members_scanned", "skipped_binary", "undecoded",
            "registered_hits", "unregistered_hits",
            "classification_mismatch") if not _nonneg(s[k])])
        e.extend(_counts(s["hits_by_detector"], "$.secret.hits_by_detector",
                     _DETECTOR))
        e.extend(_disp_errs(s["dispositions"], "$.secret.dispositions"))
        for i, u in enumerate(s["unregistered"] if isinstance(
                s["unregistered"], list) else [None]):
            uw = "$.secret.unregistered[%d]" % i
            ue = _keys(u, uw, ("detector", "class", "count", "files"))
            if not ue and not (u["class"] in SCAN_CLASSES and _nonneg(
                    u["count"]) and _nonneg(u["files"])):
                ue.append("%s: class/count/files refused" % uw)
            e.extend(ue)
        if not _text(s["mask_set"]):
            e.append("$.secret.mask_set: empty")
    errs.extend(e)
    cg = doc["contamination"].get("canary_guid") if isinstance(
        doc["contamination"], dict) else None
    e = _keys(doc["contamination"], "$.contamination", ("canary_guid",))
    e.extend([] if e else _keys(cg, "$.contamination.canary_guid",
                                ("guid", "occurrences", "by_surface")))
    if not e and not (_text(cg["guid"]) and _nonneg(cg["occurrences"]) and
                      isinstance(cg["by_surface"], dict) and all(
                          k in SCAN_SURFACES and _nonneg(v)
                          for k, v in cg["by_surface"].items())):
        e.append("$.contamination.canary_guid: guid and counts by surface")
    errs.extend(e)
    r = doc["roles"]
    e = _keys(r, "$.roles", ("vocabulary", "rule", "census", "req_xh_105",
                             "path_lists"), ("ruling",))
    if not e:
        e.extend(_strs(r["vocabulary"], "$.roles.vocabulary", True))
        if "ruling" in r:  # R8.22a: the hh-dataset-ruling/1 source pin
            e.extend(_ref_errs(r["ruling"], "$.roles.ruling", False))
        if not SCAN_XH105.match(str(r["req_xh_105"])):
            e.append("$.roles.req_xh_105: pending_ruling, compliant, "
                     "deviation{…} or removal{…}")
        if not (isinstance(r["census"], dict) and all(
                k in r["vocabulary"] and _nonneg(v)
                for k, v in r["census"].items())):
            e.append("$.roles.census: counts over the vocabulary")
        for role, pl in (r["path_lists"].items() if isinstance(
                r["path_lists"], dict) else [("?", None)]):
            pw = "$.roles.path_lists.%s" % role
            pe = _keys(pl, pw, ("count", "sha256", "paths"))
            e.extend(pe or [
                *_hex_errs(pl, pw, "sha256"),
                *_strs(pl["paths"], pw + ".paths"),
                *([] if _nonneg(pl["count"])
                  else [pw + ".count: not a count"])])
    errs.extend(e)
    o = doc["oci"]
    e = _keys(o, "$.oci", ("total", "scanned", "carried", "unscanned",
                           "layers"))
    errs.extend(e or [
        *["$.oci.%s: not a count" % k for k in (
            "total", "scanned", "carried", "layers") if not _nonneg(o[k])],
        *_strs(o["unscanned"], "$.oci.unscanned")])
    c = doc["claude_code"]
    e = _keys(c, "$.claude_code", ("rule", "tree_hits", "member_hits",
                                   "verdict"))
    if not e:
        e.extend([*_strs(c["rule"], "$.claude_code.rule", True),
                  *_strs(c["tree_hits"], "$.claude_code.tree_hits")])
        if not _nonneg(c["member_hits"]) or c["verdict"] not in (
                "absent", "present"):
            e.append("$.claude_code: member_hits count, verdict "
                     "absent|present")
        elif (c["verdict"] == "absent") != (not c["tree_hits"] and
                                            c["member_hits"] == 0):
            e.append("$.claude_code.verdict: contradicts its hits")
    errs.extend([*e, *_strs(doc["fetch_errors"], "$.fetch_errors")])
    if not isinstance(doc["files"], list):
        errs.append("$.files: not a list")
    else:
        for i, f in enumerate(doc["files"]):
            errs.extend(_scan_file_errs(f, "$.files[%d]" % i))
    errs.extend(_ref_errs(doc["procedure"], "$.procedure", False))
    sa = doc["scanned_at"]
    e = _keys(sa, "$.scanned_at", ("started", "finished"))
    if not e and not (_UTC.match(str(sa["started"])) and
                      _UTC.match(str(sa["finished"]))):
        e.append("$.scanned_at: UTC stamps")
    errs.extend(e)
    n = doc["network"]
    e = _keys(n, "$.network", ("anonymous", "token", "writes", "reads",
                               "hosts"))
    if not e and not (n["anonymous"] is True and n["token"] ==
                      "provided: no" and n["writes"] == 0 and not _strs(
                          n["hosts"], "", True)):
        e.append("$.network: anonymous, token provided: no, writes 0, "
                 "hosts")
    errs.extend(e)
    v = doc["verdict"]
    if not (v == "clean" or re.match(r"^findings\{[a-z_]+:[0-9]+"
                                     r"(,[a-z_]+:[0-9]+)*\}$", str(v))):
        errs.append("$.verdict: clean or findings{kind:n,…}")
    elif v == "clean" and (doc["fetch_errors"] or not isinstance(s, dict)
                           or s.get("unregistered_hits") or not isinstance(
                               c, dict) or c.get("verdict") != "absent"):
        errs.append("$.verdict: clean contradicts the record")
    if doc["scratch_deleted"] is not True:
        errs.append("$.scratch_deleted: must be true")
    return errs


# R8.21 (operator ruling 2026-12-04T17:51:48Z; ADR-0474): the reviewed
# classes of the DS-0 openai_key and PEM private-key-header hits — a
# companion of one hh-dataset-scan/1 record; evidence, never a value.
DATASET_REVIEW_SCHEMA = "hh-dataset-scan-review/1"
REVIEW_CLASSES = ("upstream_format_literal", "upstream_placeholder_key",
                  "upstream_doc_example", "upstream_sample_code",
                  "upstream_model_identifier",
                  "upstream_published_example_key", "needs_operator")


@register(DATASET_REVIEW_SCHEMA)
def validate_dataset_review(doc):
    errs = _keys(doc, "$", (
        "schema", "scan", "targets", "files", "tool", "hits", "totals",
        "values_recorded", "procedure", "reviewed_at", "network",
        "scratch_deleted"))
    if errs:
        return errs
    sc = doc["scan"]
    e = _keys(sc, "$.scan", ("record", "sha256", "revision", "repo"))
    errs.extend(e or [
        *_ref_errs({"path": sc["record"], "sha256": sc["sha256"]},
                   "$.scan", False),
        *([] if _REV40.match(str(sc["revision"])) and _text(sc["repo"])
          else ["$.scan: 40-hex revision and repo"])])
    if not (isinstance(doc["targets"], dict) and doc["targets"] and all(
            _DETECTOR.match(k) and v in SCAN_CLASSES
            for k, v in doc["targets"].items())):
        errs.append("$.targets: detector → census class")
    errs.extend(_strs(doc["files"], "$.files", True))
    t = doc["tool"]
    e = _keys(t, "$.tool", ("name", "binary_sha256", "argv"))
    errs.extend(e or _hex_errs(t, "$.tool", "binary_sha256"))
    classes = set()
    for i, h in enumerate(doc["hits"] if isinstance(doc["hits"], list)
                          else [None]):
        w = "$.hits[%d]" % i
        e = _keys(h, w, ("file", "member", "detector", "census_class",
                         "review_class", "reason", "features", "upstream",
                         "count"))
        if not e:
            if h["review_class"] not in REVIEW_CLASSES or not (
                    _nonneg(h["count"]) and h["count"] > 0) or \
                    doc["targets"].get(h["detector"]) != h["census_class"]:
                e.append("%s: class, count or target refused" % w)
            e.extend(_texts(h, w, "file", "member", "reason"))
            e.extend(_keys(h["upstream"], w + ".upstream",
                           ("package", "version")))
            f = h["features"]
            if not (isinstance(f, dict) and set(f) in (
                    {"token_len", "markers", "setting"},
                    {"label", "key_body"})):
                e.append("%s.features: content-free features only" % w)
            if not e:
                classes.add(h["review_class"])
        errs.extend(e)
    # the sums are dataset-scan.py --check's (records.py does no sums):
    # here totals name exactly the hits' classes, each a positive count
    t = doc["totals"]
    if not (isinstance(t, dict) and set(t) == classes and all(
            _nonneg(v) and v > 0 for v in t.values())):
        errs.append("$.totals: not the hits' classes with positive counts")
    if doc["values_recorded"] is not False:
        errs.append("$.values_recorded: must be false")
    errs.extend(_ref_errs(doc["procedure"], "$.procedure", False))
    ra = doc["reviewed_at"]
    e = _keys(ra, "$.reviewed_at", ("started", "finished"))
    if not e and not (_UTC.match(str(ra["started"])) and
                      _UTC.match(str(ra["finished"]))):
        e.append("$.reviewed_at: UTC stamps")
    n = doc["network"]
    e.extend(_keys(n, "$.network", ("anonymous", "token", "writes", "hosts")))
    if not e and not (n["anonymous"] is True and n["token"] ==
                      "provided: no" and n["writes"] == 0):
        e.append("$.network: anonymous, token provided: no, writes 0")
    errs.extend(e)
    if doc["scratch_deleted"] is not True:
        errs.append("$.scratch_deleted: must be true")
    return errs


# R8.22a (DF-R8.22-1; ADR-0479): the committed source of REQ-XH-105's
# ruled status — the gate, its decision time and readout, the operator's
# verbatim words with their sha256, the ruled roles and, for a removal,
# the act receipt that executed it. Shape only; ``dataset-scan.py``
# recomputes the hashes and derives the status ``<ruling>{<gate> <utc>}``.
DATASET_RULING_SCHEMA = "hh-dataset-ruling/1"
RULINGS = ("removal", "deviation")
_GATE_ID = re.compile(r"^GATE-G[0-9]+$")


@register(DATASET_RULING_SCHEMA)
def validate_dataset_ruling(doc):
    errs = _keys(doc, "$", ("schema", "ruling", "gate", "decided_at",
                            "readout", "verbatim", "verbatim_sha256",
                            "roles"), ("executed_by",))
    if errs:
        return errs
    if doc["ruling"] not in RULINGS:
        errs.append("$.ruling: one of %s" % (RULINGS,))
    if not (_GATE_ID.match(str(doc["gate"])) and
            _UTC.match(str(doc["decided_at"]))):
        errs.append("$.gate and $.decided_at: GATE-G<n> and a UTC stamp")
    ro = doc["readout"]
    if not (_text(ro) and ro.startswith("docs/build/readouts/") and
            ro.endswith(".md") and ".." not in ro.split("/")):
        errs.append("$.readout: a docs/build/readouts/<id>.md path")
    errs.extend([*_texts(doc, "$", "verbatim"),
                 *_hex_errs(doc, "$", "verbatim_sha256"),
                 *_strs(doc["roles"], "$.roles", True)])
    eb = doc.get("executed_by")
    if (eb is None) != (doc["ruling"] != "removal"):
        errs.append("$.executed_by: required for a removal, absent "
                    "otherwise")
    elif eb is not None:
        e = _keys(eb, "$.executed_by", ("path", "sha256",
                                        "path_list_sha256"))
        errs.extend(e or [*_ref_errs({"path": eb["path"],
                                      "sha256": eb["sha256"]},
                                     "$.executed_by", False),
                          *_hex_errs(eb, "$.executed_by",
                                     "path_list_sha256")])
    return errs


# ── REQ-LH-009 producer records (R8.8 contributor; CAP8.1 owns) ───────
# Producer records — the external reference, the gap extract/analysis,
# the spend rollup, the dataset scans and the corrections note — land as
# build records under docs/build/reports/ before their publication batch
# and are not site inputs until the landing commit (R8.23/R8.38) adds
# them to inputs.json together with the publication record that pins
# them (split review SR-07). R8.21 appended hh-dataset-scan/1 and its
# hh-dataset-scan-review/1 companion; R8.22a hh-dataset-ruling/1.
PRODUCER_ROOT = "docs/build/reports/"
PRODUCER_SCHEMAS = frozenset({
    SPEND_SCHEMA, EXTERNAL_SCHEMA, GAP_EXTRACT_SCHEMA, GAP_ANALYSIS_SCHEMA,
    DATASET_SCAN_SCHEMA, DATASET_REVIEW_SCHEMA, DATASET_RULING_SCHEMA})
PRODUCER_NOTE_SUFFIXES = ("-launch-record-corrections.md",)
# validator fixtures carry producer schemas by design — never records
PRODUCER_FIXTURE_ROOTS = ("scripts/site/fixtures/",)
_SCHEMA_KEY = re.compile(rb'"schema"\s*:\s*"([^"]+)"')


def is_producer_record(rel, data):
    """True when the repo file ``rel`` (bytes ``data``) is a producer
    record: a JSON record whose top-level schema is a producer schema, or
    the corrections note by its name."""
    if rel.endswith(PRODUCER_NOTE_SUFFIXES):
        return True
    if not rel.endswith(".json") or not any(
            s.encode() in data for s in PRODUCER_SCHEMAS):
        return False
    try:
        doc = json.loads(data.decode("utf-8"))
    except (UnicodeDecodeError, ValueError):
        return False
    return isinstance(doc, dict) and doc.get("schema") in PRODUCER_SCHEMAS


def producer_record_errors(files, named_paths, pinned_paths):
    """REQ-LH-009's leg. ``files``: (repo-relative path, bytes) of every
    committed file; ``named_paths``: the paths inputs.json names;
    ``pinned_paths``: the paths any publication record pins. Returns
    (violations, producer record paths found)."""
    errs, found = [], []
    for rel, data in files:
        if rel.startswith(PRODUCER_FIXTURE_ROOTS) or \
                not is_producer_record(rel, data):
            continue
        found.append(rel)
        if not rel.startswith(PRODUCER_ROOT):
            errs.append("producer record %s lives outside %s" %
                        (rel, PRODUCER_ROOT))
    for rel in sorted(set(found) & set(named_paths)):
        if rel not in pinned_paths:
            errs.append("inputs.json names producer record %s before its "
                        "landing commit (no publication record pins it)"
                        % rel)
    return errs, sorted(found)
