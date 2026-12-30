"""publication — hh-site-publication/1 records (REQ-XF-128/129, REQ-XH-018).

A publication record is a committed, append-only JSON file at
``docs/results/publication/<unit>-<YYYY-MM-DD>.json`` (design/39 F10):

  schema          "hh-site-publication/1"
  phase           the publication unit whose pages the record pins —
                  "phase-1" … "phase-4", or the R8.9 units "external"
                  and "spend" (REQ-LB-311; "phase" includes the two
                  units, ADR-0462 / Appendix F F-02)
  pages[]         the URL prefixes the record publishes
  inputs[]        [{path, sha256}] — the phase's exact input set
  inputs_digest   "sha256:" + sha256 over the canonical inputs list
  gate_row        the manifest gate row id whose readout carries the
                  operator's verbatim decision (referenced, never copied)
  readout         repo-relative path of that gate readout
  labels          {evidence_class, outside_verified: false}
  dataset         {visibility, revision, secret_scan_ref,
                   contamination_scan_ref}
  recorded_at     ISO date, matching the filename
  supersedes      optional repo-relative path of the earlier record for
                  the same phase (append-only supersede by reference)

The validator checks well-formedness; it never verifies a packet's
current bytes (that is the public build's pin check — an input-set
mismatch is refused there, never laundered through the record). R8.9
adds the *strict* legs (REQ-LB-314…316, REQ-LB-330; note 49 F14 (3)) for
the head of every unit's chain and every record minted under a launch
gate: ``strict_errors``.
"""
import hashlib
import json
import re
from pathlib import Path

from . import publication_relocations

SCHEMA = "hh-site-publication/1"
PUB_DIR_REL = "docs/results/publication"
CHECKLIST_REL = "docs/results/publication/CHECKLIST.md"
MANIFEST_REL = "docs/tickets/00_MANIFEST.md"

# Each publishing phase and the manifest gate rows that authorize its
# records (AC-9.6-6: a phase without a manifest gate cannot publish).
# GATE-G31's signed readout decided the first pass for the phase-3/4
# pages only — its verbatim scope was "phase-3/4 first-pass pages", so
# the same manifest row authorizes those two records and nothing else
# (R6.50). GATE-G38's signed readout (2026-11-26) authorizes the
# phase-4 *second-pass* record — the {p4-fp, p4c-confirm} input set —
# so phase-4 records may name either gate; the readout a record cites
# must name the gate the record cites.
PHASE_GATES = {
    "phase-1": ("GATE-G22",),
    # phase-2's publication gate is GATE-G31 (README: "phase-2 first-pass"),
    # extended to the publish decision by ADR-0453's verbatim operator ruling
    # "Publish — same terms as G31" (2026-11-19).
    #
    # R8.9 (REQ-LB-311, REQ-LH-034; note 49 F14 (1)/(2)): the launch
    # publication gates GATE-G43 (batch 1, alias LP1) and GATE-G47 (batch
    # 2, alias LP2) enter only after token gate matching landed (the
    # previous commit). Batch 1 re-mints phases 2–4; phase-1 is never
    # re-minted (REQ-LB-318); the units `external` and `spend` publish
    # only under launch gates. R9.18 (ADR-0519) binds GATE-G54, Round 9's
    # publication gate, to its two units, `external` and phase-2 — not to
    # `spend`: Round 9 bills nothing.
    "phase-2": ("GATE-G31", "GATE-G43", "GATE-G54"),
    "phase-3": ("GATE-G31", "GATE-G43"),
    "phase-4": ("GATE-G31", "GATE-G38", "GATE-G39", "GATE-G43"),
    "external": ("GATE-G43", "GATE-G47", "GATE-G54"),
    "spend": ("GATE-G43", "GATE-G47"),
}
PHASES = tuple(sorted(PHASE_GATES))
# the non-phase publication units (Q-L20); every other name is "phase-<n>"
UNITS = ("external", "spend")
# Launch gates: a record naming one is strict (REQ-LB-316) and its
# readout must be PASSED and list the record with its file sha256.
LAUNCH_GATES = ("GATE-G43", "GATE-G47", "GATE-G54")

# Manifest rows an agent can never perform (REQ-XF-130): enabling Pages,
# the per-phase publication decisions, and the dataset visibility flip.
MANIFEST_HUMAN_ROWS = ("HUMAN-H12", "GATE-G22", "GATE-G31", "HUMAN-H17")

EVIDENCE_CLASSES = frozenset([
    "recorded execution", "fixture-verified", "live-executed",
    "foreign-run-verified", "environment-pending"])

# Record naming 2026-11-19 (DF-CAP6.1-5 / CAP6.2): the HUMAN-H17 dataset-flip
# records are named <phase>-<YYYY-MM-DD>-flip.json — the -flip suffix marks the
# superseding visibility-flip record minted by the HUMAN act (R6.50). The
# suffix is optional and the record must then carry `supersedes`.
_FILENAME_RE = re.compile(
    r"^(phase-[0-9]+|external|spend)-(\d{4}-\d{2}-\d{2})(-flip)?\.json$")
_SHA_RE = re.compile(r"^[0-9a-f]{64}$")


def gate_token_re(gate):
    """REQ-LB-313 (R8.9; note 49 F2): a gate id matched as a *token*, not
    a substring — ``GATE-G4`` never matches inside ``GATE-G40``,
    ``GATE-G4X`` or ``GATE-G4.1``, and ``GATE-G3`` never inside
    ``GATE-G3X``. Separators that may abut a token: anything but a
    letter, digit or hyphen before it; anything but a letter, digit or a
    ``.<digit>`` suffix after it (``_GATE-G39__`` in a manifest file
    name is a token)."""
    return re.compile(r"(?<![A-Za-z0-9-])%s(?![A-Za-z0-9]|\.[0-9])"
                      % re.escape(gate))


def names_gate(text, gate):
    """True iff ``text`` names ``gate`` as a token (REQ-LB-313)."""
    return isinstance(text, str) and \
        gate_token_re(gate).search(text) is not None


def record_digest(inputs):
    """sha256 over the canonical inputs list — the same construction as
    packets.inputs_digest (sorted keys, compact separators)."""
    rows = [{"path": i["path"], "sha256": i["sha256"]} for i in inputs]
    return "sha256:" + hashlib.sha256(
        json.dumps(rows, sort_keys=True,
                   separators=(",", ":")).encode()).hexdigest()


def version_of(path):
    """The archive/changelog version id: the record's filename stem."""
    return Path(path).stem


def validate(doc, path, repo_root):
    """Well-formedness of one hh-site-publication/1 record. Returns a
    list of error strings; empty means the record is well-formed.
    ``path`` is the record's repo-relative path; ``repo_root`` resolves
    referenced files (readout, superseded record)."""
    errs = []
    repo_root = Path(repo_root)

    def need(cond, msg):
        if not cond:
            errs.append(msg)

    if not isinstance(doc, dict):
        return ["record is not a JSON object"]
    need(doc.get("schema") == SCHEMA,
         "schema %r != %s" % (doc.get("schema"), SCHEMA))

    m = _FILENAME_RE.match(Path(path).name)
    need(m is not None,
         "filename %r is not <unit>-<YYYY-MM-DD>[-flip].json" % Path(path).name)

    phase = doc.get("phase")
    need(phase in PHASES, "phase %r not a known publication unit %s"
         % (phase, PHASES))
    if m and phase is not None:
        need(m.group(1) == phase,
             "filename unit %r != record unit %r" % (m.group(1), phase))
        if m.group(3):
            # -flip record: recorded_at opens with the filename date and may
            # carry the flip-act annotation ("… (HUMAN-H17 flip 04:23Z)").
            ra = doc.get("recorded_at")
            need(isinstance(ra, str) and ra.startswith(m.group(2)),
                 "recorded_at %r does not open with filename date %r"
                 % (doc.get("recorded_at"), m.group(2)))
            need(isinstance(doc.get("supersedes"), str)
                 and bool(doc["supersedes"]),
                 "-flip record lacks a supersedes reference")
        else:
            need(doc.get("recorded_at") == m.group(2),
                 "recorded_at %r != filename date %r"
                 % (doc.get("recorded_at"), m.group(2)))

    gates = PHASE_GATES.get(phase)
    need(gates is not None,
         "phase %r has no publication gate in the manifest" % phase)
    gate_row = doc.get("gate_row")
    named = [g for g in (gates or ())
             if isinstance(gate_row, str) and names_gate(gate_row, g)]
    need(bool(named),
         "gate_row %r does not name a %s gate %s"
         % (gate_row, phase, gates))

    readout = doc.get("readout")
    need(isinstance(readout, str) and readout.startswith("docs/build/"),
         "readout %r is not a docs/build/ path" % readout)
    if isinstance(readout, str):
        rf = repo_root / readout
        need(rf.is_file(), "gate readout %s absent" % readout)
        if rf.is_file():
            text = rf.read_text(encoding="utf-8", errors="replace")
            for g in named:
                need(names_gate(text, g),
                     "readout %s does not name %s" % (readout, g))

    pages = doc.get("pages")
    need(isinstance(pages, list) and pages
         and all(isinstance(p, str) and p.startswith("/") for p in pages),
         "pages[] must be non-empty URL prefixes")
    if isinstance(pages, list):
        pref = "/" + phase + "/"
        need(any(p == "/" or p.startswith(pref) for p in pages),
             "pages[] does not cover the phase prefix %s" % pref)

    inputs = doc.get("inputs")
    need(isinstance(inputs, list) and inputs,
         "inputs[] must be a non-empty list")
    if isinstance(inputs, list):
        for n, i in enumerate(inputs):
            if not isinstance(i, dict):
                errs.append("inputs[%d] is not an object" % n)
                continue
            need(isinstance(i.get("path"), str) and i["path"]
                 and not i["path"].startswith("/")
                 and "*" not in i["path"] and "?" not in i["path"],
                 "inputs[%d].path %r is not a repo-relative path"
                 % (n, i.get("path")))
            need(isinstance(i.get("sha256"), str)
                 and _SHA_RE.match(i["sha256"] or "") is not None,
                 "inputs[%d].sha256 is not 64-hex" % n)
        good = [i for i in inputs
                if isinstance(i, dict) and isinstance(i.get("path"), str)
                and _SHA_RE.match(i.get("sha256") or "")]
        if good:
            want = record_digest(inputs)
            need(doc.get("inputs_digest") == want,
                 "inputs_digest %r != recomputed %r"
                 % (doc.get("inputs_digest"), want))

    labels = doc.get("labels")
    need(isinstance(labels, dict), "labels must be an object")
    if isinstance(labels, dict):
        need(labels.get("outside_verified") is False,
             "labels.outside_verified must be false until a graduation "
             "record exists")
        need(labels.get("evidence_class") in EVIDENCE_CLASSES,
             "labels.evidence_class %r not in the evidence vocabulary"
             % labels.get("evidence_class"))

    ds = doc.get("dataset")
    need(isinstance(ds, dict), "dataset must be an object")
    if isinstance(ds, dict):
        vis = ds.get("visibility")
        need(vis in ("private", "public"),
             "dataset.visibility %r not in {private, public}" % vis)
        for k in ("revision", "secret_scan_ref", "contamination_scan_ref"):
            need(k in ds, "dataset.%s absent" % k)
        if vis == "public":
            for k in ("revision", "secret_scan_ref",
                      "contamination_scan_ref"):
                need(isinstance(ds.get(k), str) and ds[k],
                     "dataset.%s required while visibility is public" % k)

    sup = doc.get("supersedes")
    if sup is not None:
        # supersedes may be a repo-relative docs/results/publication path or a
        # bare basename resolved inside the publication dir (the committed
        # -flip records use the basename form; repaired 2026-11-19).
        sup_rel = sup if isinstance(sup, str) and "/" in sup else (
            "%s/%s" % (PUB_DIR_REL, sup) if isinstance(sup, str) else sup)
        need(isinstance(sup_rel, str) and sup_rel.startswith(PUB_DIR_REL + "/"),
             "supersedes %r is not a docs/results/publication path" % sup)
        if isinstance(sup_rel, str):
            sp = repo_root / sup_rel
            need(sp.is_file(), "superseded record %s absent" % sup_rel)
            if sp.is_file():
                try:
                    old = json.loads(sp.read_text())
                    need(old.get("phase") == phase,
                         "superseded record is for phase %r, not %r"
                         % (old.get("phase"), phase))
                    need(old.get("recorded_at", "") <= doc.get(
                        "recorded_at", ""), "supersedes a newer record")
                except (OSError, ValueError):
                    errs.append("superseded record %s is not JSON" % sup)
    return errs


def load_dir(repo_root):
    """Load and validate every committed record under
    docs/results/publication/. Returns (records, errors): records are
    (repo_rel_path, doc) pairs sorted by (recorded_at, name); errors are
    "path: error" strings across all files — a malformed record fails
    closed, never silently skipped."""
    d = Path(repo_root) / PUB_DIR_REL
    records, errors = [], []
    try:
        relocations = publication_relocations.load(repo_root)
    except (OSError, ValueError, TypeError) as e:
        return [], [str(e)]
    if d.is_dir():
        for f in sorted(d.glob("*.json")):
            rel = "%s/%s" % (PUB_DIR_REL, f.name)
            try:
                raw = f.read_bytes()
                doc = json.loads(raw)
            except (OSError, ValueError) as e:
                errors.append("%s: not JSON: %s" % (rel, e))
                continue
            if not isinstance(doc, dict):
                errors.extend("%s: %s" % (rel, e)
                              for e in validate(doc, rel, repo_root))
                continue
            if rel in relocations:
                try:
                    publication_relocations.verify_record(raw, relocations[rel])
                    if record_digest(doc["inputs"]) != doc.get("inputs_digest"):
                        raise ValueError("original input digest mismatch")
                    publication_relocations.relocated_inputs(
                        doc, relocations[rel], repo_root)
                except (OSError, ValueError, TypeError, KeyError) as e:
                    errors.append("%s: %s" % (rel, e))
                    continue
            for e in validate(doc, rel, repo_root):
                errors.append("%s: %s" % (rel, e))
            # The owner-supported basename form names the same predecessor.
            # Use its canonical identity in the archive/supersession graph.
            if isinstance(doc.get("supersedes"), str) and "/" not in doc["supersedes"]:
                doc["supersedes"] = "%s/%s" % (PUB_DIR_REL, doc["supersedes"])
            records.append((rel, doc))
    records.sort(key=lambda r: (r[1].get("recorded_at", ""), r[0]))
    return records, errors


def pin_errors(record, current_inputs):
    """Does the record pin the phase's *current* input set? Returns a
    list of mismatch strings. current_inputs are the named generator
    inputs ({id, path, schema, phase, sha256}); the record's inputs must
    equal the phase's exact current set — a mismatch is a refusal
    upstream (REQ-XF-129), never a partial publish."""
    errors = []
    phase = record["phase"]
    cur = {i.path: i.sha256 for i in current_inputs if i.phase == phase}
    rec = {i["path"]: i["sha256"] for i in record["inputs"]}
    for p, sha in rec.items():
        if p not in cur:
            errors.append("pinned input %s is not a current %s input"
                          % (p, phase))
        elif cur[p] != sha:
            errors.append("pinned input %s sha256 %s != current %s"
                          % (p, sha[:12], cur[p][:12]))
    for p in cur:
        if p not in rec:
            errors.append("current %s input %s is not pinned" % (phase, p))
    return errors


def checked_pin_errors(rel, record, current_inputs, repo_root):
    """Apply a verified relocation for comparison only; retain archived pins."""
    try:
        entry = publication_relocations.load(repo_root).get(rel)
        if entry is None:
            return pin_errors(record, current_inputs)
        raw_bytes = (Path(repo_root) / rel).read_bytes()
        publication_relocations.verify_record(raw_bytes, entry)
        raw = json.loads(raw_bytes)
        view = dict(raw)
        if isinstance(view.get("supersedes"), str) and "/" not in view["supersedes"]:
            view["supersedes"] = "%s/%s" % (PUB_DIR_REL, view["supersedes"])
        if view != record:
            return ["record view differs from the immutable record"]
        if record_digest(raw["inputs"]) != raw.get("inputs_digest"):
            return ["original input digest mismatch"]
        comparison = dict(record)
        comparison["inputs"] = publication_relocations.relocated_inputs(raw, entry, repo_root)
        return pin_errors(comparison, current_inputs)
    except (OSError, ValueError, TypeError, KeyError) as e:
        return [str(e)]


def superseded_rels(records):
    """The repo-relative paths a record's ``supersedes`` names — the
    append-only history behind each phase's head (one definition: the
    build gate, the renderer's dating and the batteries read it)."""
    out = set()
    for _rel, doc in records:
        sup = doc.get("supersedes")
        if isinstance(sup, str):
            out.add(sup if "/" in sup else "%s/%s" % (PUB_DIR_REL, sup))
    return out


def landing_rels(plan):
    """The publication paths a launch batch's landing commit writes: one
    ``<unit>-<recorded_at>.json`` per unit of its ``hh-site-mint-plan/1``."""
    return {"%s/%s-%s.json" % (PUB_DIR_REL, u, plan["recorded_at"])
            for u in plan["units"]}


def records_without(records, plans):
    """``records`` less every path the given batches' landing commits write
    — the records as they stood before the first of them landed (one
    reading: the mint's heads, the batteries' per-state builds)."""
    gone = set().union(*(landing_rels(plan) for plan in plans))
    return [r for r in records if r[0] not in gone]


def chain_heads(records):
    """{phase: (rel, doc)} — the head of each phase's supersession chain
    (the operative record; R8.8 REQ-LB-007 dates the phase-4 completion
    fold from it). Ties on an unsuperseded pair keep the later
    ``recorded_at`` (check-publication refuses a second unsuperseding
    record, so a well-formed directory has exactly one head)."""
    gone = superseded_rels(records)
    heads = {}
    for rel, doc in records:
        if rel in gone:
            continue
        cur = heads.get(doc["phase"])
        if cur is None or str(doc.get("recorded_at", "")) >= \
                str(cur[1].get("recorded_at", "")):
            heads[doc["phase"]] = (rel, doc)
    return heads


def published_phases(records, current_inputs, repo_root):
    """The phases a public build may render: those pinned by a valid
    record whose input set matches exactly. A record for a phase whose
    pins mismatch is a caller-side refusal (never a silent skip)."""
    out = set()
    for _rel, doc in records:
        if not checked_pin_errors(_rel, doc, current_inputs, repo_root):
            out.add(doc["phase"])
    return out


def manifest_row_errors(repo_root):
    """REQ-XF-130/REQ-XH-018: the manifest carries (a) Pages enablement
    (HUMAN-H12), (b) a publication decision per phase (GATE-G22,
    GATE-G31) and (c) the dataset-visibility flip (HUMAN-H17) — none
    performed by an agent — and the publication-gate checklist exists."""
    errors = []
    mf = Path(repo_root) / MANIFEST_REL
    if not mf.is_file():
        return ["manifest %s absent" % MANIFEST_REL]
    text = mf.read_text()
    for row in MANIFEST_HUMAN_ROWS:
        if row not in text:
            errors.append("manifest lacks the %s row" % row)
    for gates in PHASE_GATES.values():
        for gate in gates:
            if not re.search(r"\d+_%s__" % re.escape(gate), text):
                errors.append("manifest carries no ticket row for %s"
                              % gate)
    if not (Path(repo_root) / CHECKLIST_REL).is_file():
        errors.append("publication-gate checklist %s absent"
                      % CHECKLIST_REL)
    return errors


# ── strict legs (R8.9; REQ-LB-314…316, REQ-LB-330; note 49 F14 (3)) ───
# Strict records = the head of every unit's supersession chain plus every
# record minted under a launch gate. Superseded historical records are
# exempt by construction: their defects are dated corrections (F16), never
# edits. Legs, by name (the battery and the operator read them):
#   shape      every member named sha256 or ending _sha256 is 64
#              lowercase hex (REQ-LB-314; the RC-1 120-hex value fails)
#   scan-ref   public records: secret_scan_ref and contamination_scan_ref
#              resolve to a committed hh-dataset-scan/1 at the record's
#              dataset.revision (REQ-LB-315)
#   pin        scan_refs[] and supersession.review exist and hash to
#              their pins (REQ-LB-315)
#   card-ref   dataset_card_ref exists and hashes to its pin (REQ-LB-315)
#   sidecar    launch-gated: <record>.sha256 is the repository-root form
#              "<sha>  docs/results/publication/<name>" and matches the
#              record bytes (REQ-LB-316, REQ-LB-330)
#   readout    launch-gated: the readout's Status: line is PASSED and a
#              line of it lists the record path with its exact file
#              sha256 — the bytes the operator decided (REQ-LB-316)
SCAN_SCHEMA = "hh-dataset-scan/1"
STRICT_LEGS = ("shape", "scan-ref", "pin", "card-ref", "sidecar", "readout")
# A pre-launch head's disclosed defect (a dated corrections-note entry
# naming the record's exact bytes and the pointer) is reported, not
# failed, until a launch-gated record supersedes the head. A launch-gated
# record is never exempt, and sidecar/readout are never disclosable.
DISCLOSABLE_LEGS = ("shape", "scan-ref", "pin", "card-ref")
CORRECTIONS_DIR_REL = "docs/build/reports"
CORRECTIONS_SUFFIX = "-launch-record-corrections.md"
_CORR_BEGIN, _CORR_END = "<!-- corrections:begin -->", "<!-- corrections:end -->"
_REV_RE = re.compile(r"^[0-9a-f]{40}$")


def launch_gated(doc):
    """True iff the record's gate_row names a launch gate (token match)."""
    gr = doc.get("gate_row") if isinstance(doc, dict) else None
    return any(names_gate(gr, g) for g in LAUNCH_GATES)


def strict_rels(records):
    """The repo-relative paths the strict legs bind: every chain head and
    every launch-gated record (note 49 F14 (3))."""
    heads = {rel for rel, _doc in chain_heads(records).values()}
    return sorted(rel for rel, doc in records
                  if rel in heads or launch_gated(doc))


def _sha_members(o, ptr=""):
    """(pointer, value) for every member named sha256 or ending _sha256,
    at any depth (JSON-pointer spelled)."""
    if isinstance(o, dict):
        for k in sorted(o):
            p = "%s/%s" % (ptr, k.replace("~", "~0").replace("/", "~1"))
            if k == "sha256" or k.endswith("_sha256"):
                yield p, o[k]
            yield from _sha_members(o[k], p)
    elif isinstance(o, list):
        for n, v in enumerate(o):
            yield from _sha_members(v, "%s/%d" % (ptr, n))


def _repo_file(repo_root, rel):
    """(path, None) for an existing repo-relative file, else (None, why)."""
    if not isinstance(rel, str) or not rel or rel.startswith("/") \
            or ".." in rel.split("/"):
        return None, "%r is not a repo-relative path" % (rel,)
    f = Path(repo_root) / rel
    if not f.is_file():
        return None, "%s absent" % rel
    return f, None


def file_sha256(repo_root, rel):
    f, _why = _repo_file(repo_root, rel)
    return hashlib.sha256(f.read_bytes()).hexdigest() if f else None


def _pin_errs(repo_root, ref, ptr, leg, path_key="path"):
    """A {<path_key>, sha256} pin: the file exists and hashes to the pin.
    ``supersession.review`` spells its path ``record`` (the committed
    R6.57 shape: {readout, record, sha256})."""
    if not isinstance(ref, dict) or path_key not in ref \
            or "sha256" not in ref:
        return [(leg, ptr, "%s is not a {%s, sha256} pin" % (ptr, path_key))]
    f, why = _repo_file(repo_root, ref[path_key])
    if f is None:
        return [(leg, ptr + "/sha256", "%s: %s" % (ptr, why))]
    got = hashlib.sha256(f.read_bytes()).hexdigest()
    if got != ref["sha256"]:
        return [(leg, ptr + "/sha256", "%s: %s hashes to %s…, pinned %s…"
                 % (ptr, ref[path_key], got[:12], str(ref["sha256"])[:12]))]
    return []


def _scan_errs(repo_root, ds):
    out = []
    rev = ds.get("revision")
    for k in ("secret_scan_ref", "contamination_scan_ref"):
        ptr = "/dataset/%s" % k
        f, why = _repo_file(repo_root, ds.get(k))
        if f is None:
            out.append(("scan-ref", ptr, "%s: %s" % (ptr, why)))
            continue
        try:
            scan = json.loads(f.read_bytes())
        except ValueError:
            out.append(("scan-ref", ptr, "%s: %s is not JSON" % (ptr, ds[k])))
            continue
        schema = scan.get("schema") if isinstance(scan, dict) else None
        if schema != SCAN_SCHEMA:
            out.append(("scan-ref", ptr, "%s: %s has schema %r, not %s"
                        % (ptr, ds[k], schema, SCAN_SCHEMA)))
            continue
        sds = scan.get("dataset")
        srev = sds.get("revision") if isinstance(sds, dict) else None
        if not (isinstance(rev, str) and _REV_RE.match(rev)) \
                or srev != rev:
            out.append(("scan-ref", ptr, "%s: %s scans revision %r, the "
                        "record pins %r" % (ptr, ds[k], srev, rev)))
            continue
        # the codec home owns the scan's full shape once R8.21 registers
        # it (CC1 — never a second codec here)
        from . import records as _records
        if SCAN_SCHEMA in _records.SCHEMAS:
            for e in _records.validate(scan)[:3]:
                out.append(("scan-ref", ptr, "%s: %s fails its codec: %s"
                            % (ptr, ds[k], e)))
    return out


_GATE_STATUS = []


def gate_status():
    """The one readout-Status reader, docs/build/tools/gate_status.py
    (R9.5, ADR-0512; CC1), loaded by path like the relocation resolver."""
    if _GATE_STATUS:
        return _GATE_STATUS[0]
    import importlib.util
    f = Path(__file__).resolve().parents[3] / "docs/build/tools/gate_status.py"
    spec = importlib.util.spec_from_file_location("gate_status", f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    _GATE_STATUS.append(mod)
    return mod


def readout_status(text):
    """The first ``Status:`` token of a gate readout (raw), or None. The
    readout leg accepts exactly ``PASSED`` (ADR-0512)."""
    return gate_status().readout_status(text)


def readout_lists(text, rel, sha):
    """True when a records-table row of the readout ``text`` names the
    record ``rel`` with its file ``sha`` — the readout leg's table reading
    (one reading: the strict leg and the landing rehearsal use it, CC1)."""
    return bool(sha) and any(ln.lstrip().startswith("|")
                             and rel in ln and sha in ln
                             for ln in text.splitlines())


def strict_errors(rel, doc, repo_root):
    """The strict legs over one record: a list of (leg, pointer, message).
    ``rel`` is its repo-relative path. Callers decide strictness
    (``strict_rels``) and disclosure (``disclosed``)."""
    from . import records as _records
    out = []
    for ptr, v in _sha_members(doc):
        if not (isinstance(v, str) and _SHA_RE.match(v)):
            out.append(("shape", ptr, "%s is not 64 lowercase hex (%s)"
                        % (ptr, "%d chars" % len(v) if isinstance(v, str)
                           else type(v).__name__)))
    for n, ref in enumerate(doc.get("scan_refs") or ()):
        out.extend(_pin_errs(repo_root, ref, "/scan_refs/%d" % n, "pin"))
    sup = doc.get("supersession")
    if isinstance(sup, dict) and "review" in sup:
        rv = sup["review"]
        out.extend(_pin_errs(repo_root, rv, "/supersession/review", "pin",
                             "record" if isinstance(rv, dict)
                             and "path" not in rv else "path"))
    if "dataset_card_ref" in doc:
        out.extend(_pin_errs(repo_root, doc["dataset_card_ref"],
                             "/dataset_card_ref", "card-ref"))
    ds = doc.get("dataset")
    if isinstance(ds, dict) and ds.get("visibility") == "public":
        out.extend(_scan_errs(repo_root, ds))
    if launch_gated(doc):
        sha = file_sha256(repo_root, rel)
        side, why = _repo_file(repo_root, rel + ".sha256")
        want = _records.sidecar_text(sha, rel) if sha else None
        if side is None:
            out.append(("sidecar", "", "sidecar %s.sha256 absent" % rel))
        elif side.read_text(encoding="utf-8", errors="replace") != want:
            out.append(("sidecar", "", "sidecar %s.sha256 is not the "
                        "repository-root form naming the record's bytes "
                        "(%s)" % (rel, (sha or "?")[:12] + "…")))
        ro, why = _repo_file(repo_root, doc.get("readout"))
        if ro is not None:
            text = ro.read_text(encoding="utf-8", errors="replace")
            st = readout_status(text)
            if st != "PASSED":
                out.append(("readout", "", "readout %s Status is %r, not "
                            "PASSED" % (doc["readout"], st)))
            if not readout_lists(text, rel, sha):
                out.append(("readout", "", "readout %s records table "
                            "does not list %s "
                            "with its file sha256 %s" % (
                                doc["readout"], rel,
                                (sha or "?")[:12] + "…")))
    return out


def disclosures(repo_root):
    """{(rel, sha256): [(correction id, pointer)]} from the machine block
    of every committed ``*-launch-record-corrections.md`` (REQ-LB-326):
    the dated, forward-only disclosure of a frozen record's defect. A
    pointer ``<…>#/ptr`` (the note's placeholder form) binds every frozen
    record the entry lists. Malformed lines refuse (ValueError)."""
    out = {}
    d = Path(repo_root) / CORRECTIONS_DIR_REL
    for note in sorted(d.glob("*" + CORRECTIONS_SUFFIX)) if d.is_dir() \
            else ():
        text = note.read_text(encoding="utf-8")
        if _CORR_BEGIN not in text:
            continue
        block = text.split(_CORR_BEGIN, 1)[1].split(_CORR_END, 1)[0]
        for line in block.splitlines():
            line = line.strip()
            if not line.startswith("{"):
                continue
            entry = json.loads(line)
            if not isinstance(entry, dict) or \
                    entry.get("kind") != "correction":
                continue
            correct = entry.get("correct")
            for r in entry.get("records") or ():
                if not isinstance(r, dict) or r.get("class") != "frozen":
                    continue
                for p in entry.get("pointers") or ():
                    if not isinstance(p, str) or "#" not in p:
                        continue
                    head, ptr = p.split("#", 1)
                    if head == r["path"] or head.startswith("<"):
                        out.setdefault((r["path"], r["sha256"]), []).append(
                            (entry["id"], ptr, correct))
    return out


def disclosed(rel, doc, err, repo_root, table):
    """The correction id that discloses this strict violation, or None.
    Only a non-launch-gated record's shape/scan-ref/pin/card-ref
    violation at a pointer its exact bytes are listed for. A `pin` or
    `card-ref` violation is disclosed only while the pinned file still
    hashes to the entry's `correct` value — the disclosed defect is the
    wrong pin, never a later change to the pinned file."""
    leg, ptr, _msg = err
    if launch_gated(doc) or leg not in DISCLOSABLE_LEGS:
        return None
    for cid, p, correct in table.get((rel, file_sha256(repo_root, rel)), ()):
        if p != ptr:
            continue
        if leg in ("pin", "card-ref") and _pinned_sha(
                repo_root, doc, ptr) != correct:
            continue
        return cid
    return None


def _pinned_sha(repo_root, doc, ptr):
    """The current sha256 of the file the pin at ``ptr`` (…/sha256)
    names, or None."""
    node = doc
    for tok in ptr.strip("/").split("/")[:-1]:
        if isinstance(node, list) and tok.isdigit() and \
                int(tok) < len(node):
            node = node[int(tok)]
        elif isinstance(node, dict) and tok in node:
            node = node[tok]
        else:
            return None
    if not isinstance(node, dict):
        return None
    return file_sha256(repo_root, node.get("path", node.get("record")))


# ── REQ-LB-317 (R8.9; note 49 F17): only record-named dataset state ────
# The site never renders a dataset revision, card or scan that no
# publication record names. A revision is a 7–40 hex token carrying a
# digit within 80 characters after the word "revision" (markup between
# them allowed) or in an HF dataset URL's /tree|/blob|/resolve segment; a
# card or a dataset scan by its committed path (`dataset-scan`,
# `dataset-card`, `docs/results/dataset/`). The hygiene leg applies this
# to the raw and the visible text of every built page and to every
# site-data file.
_REV_WORD_RE = re.compile(r"(?i)\brevision\b(?=([\s\S]{0,80}))")
_HEXTOK_RE = re.compile(r"(?<![0-9A-Za-z])([0-9a-f]{7,40})(?![0-9A-Za-z])")
_REV_URL_RE = re.compile(r"(?i)huggingface\.co/datasets/[^\s\"'<>]*?"
                         r"/(?:tree|blob|resolve)/([0-9a-f]{7,40})\b")
_DS_PATH_RE = re.compile(
    r"docs/(?:results/dataset/[^\s\"'<>)]+|build/reports/[^\s\"'<>)]*"
    r"(?:dataset-scan|dataset-card)[^\s\"'<>)]*\.(?:json|md))")


def named_dataset_refs(records):
    """(revisions, paths): every dataset revision and every card / scan
    path a committed record names."""
    revs, paths = set(), set()
    for _rel, doc in records:
        ds = doc.get("dataset") if isinstance(doc, dict) else None
        if isinstance(ds, dict):
            if isinstance(ds.get("revision"), str) and ds["revision"]:
                revs.add(ds["revision"])
            for k in ("secret_scan_ref", "contamination_scan_ref"):
                if isinstance(ds.get(k), str) and ds[k]:
                    paths.add(ds[k])
        refs = list(doc.get("scan_refs") or ())
        if isinstance(doc.get("dataset_card_ref"), dict):
            refs.append(doc["dataset_card_ref"])
        for r in refs:
            if isinstance(r, dict) and isinstance(r.get("path"), str):
                paths.add(r["path"])
    return revs, paths


def unnamed_dataset_refs(text, named):
    """The dataset revisions, cards and scans ``text`` shows that no
    record names (``named`` = ``named_dataset_refs(records)``)."""
    revs, paths = named
    out = []
    cands = [m.group(1) for m in _REV_URL_RE.finditer(text)]
    for w in _REV_WORD_RE.finditer(text):
        window = w.group(1)
        cands.extend(h for h in _HEXTOK_RE.findall(window)
                     if any(c.isdigit() for c in h))
    for h in cands:
        if not any(r.startswith(h) for r in revs):
            out.append("revision %s" % h)
    for m in _DS_PATH_RE.finditer(text):
        if m.group(0) not in paths:
            out.append(m.group(0))
    return out
