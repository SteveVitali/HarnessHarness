"""records — the one codec home for Python-produced record schemas.

REQ-LB-305 (CC1/CC10): a closed ``SCHEMAS = {schema: validate_fn}`` map.
Producers validate through it before writing; ``packets.Input`` calls it
at load, so a malformed record refuses the build (exit 2). Rust-produced
schemas keep their codec in ``hh-runner``. Registered: ``hh-spend-
summary/1`` (R8.2), ``hh-terms-record/1`` (R8.3; REQ-LE-017),
``hh-site-deploy-verify/1`` (R8.9; REQ-LB-336); R8.16 and R8.21 add their
four schemas here, never as a second codec (split review SR-03).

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


# ── REQ-LH-009 producer records (R8.8 contributor; CAP8.1 owns) ───────
# Producer records — the external reference, the gap extract/analysis,
# the spend rollup, the dataset scans and the corrections note — land as
# build records under docs/build/reports/ before their publication batch
# and are not site inputs until the landing commit (R8.23/R8.38) adds
# them to inputs.json together with the publication record that pins
# them (split review SR-07). R8.16/R8.21 append their schemas here.
PRODUCER_ROOT = "docs/build/reports/"
PRODUCER_SCHEMAS = frozenset({SPEND_SCHEMA})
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
