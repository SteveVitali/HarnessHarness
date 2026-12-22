#!/usr/bin/env python3
"""test_records.py — R8.2 battery: the one Python codec home
(``hhsite/records.py``, REQ-LB-305), its producer helper (REQ-LB-306)
and the ``hh-spend-summary/1`` producer (REQ-LB-310/328, REQ-LA-010).

Legs: codec (good/bad fixtures + named mutations), registry (one codec
per schema), load-hook (packets.Input refuses; build.py exits 2),
producer (canonical bytes, sidecar, recompute classes, prefix pins,
hygiene), recompute (``--check`` byte-equal; pointers, quotes, totals
re-derived), semantics (each PHASE_SPEND pointer reads its line's row
type and windows), locator (bad quote/figure → exit 2), dispositions
(every spend-validate error row dispositioned), corrections (the dated
note's machine block — REQ-LB-326/LA-011/LE-001; the listed records are
frozen artifacts or append-only prefixes, so asserting them is an
invariant, not a living-record pin). Exit 0 green, 1 a leg failed.
"""
import copy
import importlib.util
import json
import subprocess
import sys
import tempfile
from decimal import Decimal
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
ROOT = SITE.parent.parent
sys.path.insert(0, str(SITE))

import build  # noqa: E402
from hhsite import packets, publication, records, values  # noqa: E402

FIX = SITE / "fixtures" / "records"
RC1_120HEX = ("27100660dcb66f5858959e96c548c75eb3c03de9b8e2be11cbcce65b91c7e201"
              "7d670caae51ca595f89a53d6bc055dc50e5e5e1ad2eb9c26f585f8cd")
PRODUCER = ROOT / "scripts" / "spend" / "spend_summary.py"
fails = 0


def ok(name, msg=""):
    print("test_records: ok [%s]%s" % (name, (" " + msg) if msg else ""))


def fail(name, msg):
    global fails
    fails += 1
    print("test_records: FAIL [%s] %s" % (name, msg), file=sys.stderr)


def expect(name, cond, msg):
    if cond:
        ok(name, msg)
    else:
        fail(name, msg)


def good():
    return json.loads((FIX / "spend-summary-good.json").read_text())


def errs_contain(doc, needle):
    errs = records.validate(doc)
    return any(needle in e for e in errs), errs


DEL = object()
L0, L1 = "/rounds/0/lines/0", "/rounds/0/lines/1"


def _mutate(d, edits):
    """Apply (json-pointer, value | DEL) edits to a copy of the fixture."""
    for ptr, val in edits:
        *parents, leaf = ptr.strip("/").split("/")
        node = d
        for tok in parents:
            node = node[int(tok)] if isinstance(node, list) else node[tok]
        key = int(leaf) if isinstance(node, list) else leaf
        if val is DEL:
            del node[key]
        else:
            node[key] = val
    return d


def leg_codec():
    expect("codec", records.validate(good()) == [], "good fixture validates")
    bad = json.loads((FIX / "spend-summary-bad.json").read_text())
    expect("codec", records.validate(bad) != [], "bad fixture fails")
    labels = [x for x in good()["labels"]
              if x != "never present $68.83 as a round total"]
    banned = [(L0 + "/amount_micros", 68528421),
              (L0 + "/cumulative_micros", 68528421),
              (L0 + "/envelope/cap_micros", DEL),
              (L1 + "/cumulative_micros", 68828421),
              (L1 + "/range_micros", DEL),
              ("/totals/per_round/0/lo_micros", 68828421),
              ("/totals/per_round/0/hi_micros", 68828421),
              ("/totals/program/lo_micros", 68828421),
              ("/totals/program/hi_micros", 68828421)]
    cases = [  # (name, edits, the codec error it must fail by)
        ("label", [("/labels", labels)], "required label"),
        ("over-cap-undisclosed", [(L0 + "/envelope/cap_micros", 1)],
         "no disclosed breach"),
        ("home-path", [(L0 + "/note", "staged under /Users/x/run")],
         "hygiene"),
        ("recorded_at", [("/recorded_at", 5)], "recorded_at"),
        ("absent-state", [(L0 + "/amount_micros", DEL),
                          (L0 + "/absent", {"state": 1, "reason": ""})],
         "absent"),
        ("parent-path", [("/producer/path", "../../etc/x")],
         "repo-relative"),
        ("float", [(L0 + "/amount_micros", 1.5)], "non-negative integer"),
        ("basis", [(L0 + "/basis", "billed")], "basis"),
        ("amount+absent", [(L0 + "/absent", {"state": "not_computed",
                                             "reason": "x"})],
         "exactly one of"),
        ("range", [(L1 + "/range_micros/lo", 400000)],
         "outside range_micros"),
        ("unpinned-source", [("/inputs/1", DEL)], "not pinned in $.inputs"),
        # RC-1: the committed 120-hex value (64 correct + 56 extra hex)
        ("120-hex sha", [("/inputs/0/sha256", RC1_120HEX)],
         "not 64 lowercase hex"),
        ("recompute-class", [("/inputs/0/recompute", "guessed")],
         "recompute"),
        ("program-missing", [("/totals/program/lo_micros", DEL)],
         "$.totals.program"),
        ("round-mismatch", [("/totals/per_round/0/round", "9")],
         "!= $.rounds"),
        ("cumulative-decreasing", [(L1 + "/cumulative_micros", 1)],
         "decreases"),
        ("unknown-member", [(L0 + "/total", 1)], "unknown member"),
        ("banned-total", banned, "68,828,421")]
    for name, edits, needle in cases:
        hit, errs = errs_contain(_mutate(good(), edits), needle)
        expect("codec", hit, "mutation %s fails by %r%s"
               % (name, needle, "" if hit else " — got %r" % errs))


def leg_registry():
    try:
        records.register(records.SPEND_SCHEMA)(lambda d: [])
        fail("registry", "second codec for hh-spend-summary/1 accepted")
    except RuntimeError:
        ok("registry", "a second codec for a registered schema raises")
    hit, _ = errs_contain({"schema": "hh-unknown/1"}, "has no codec")
    expect("registry", hit, "an unregistered schema is a codec error")
    expect("registry", records.SPEND_SCHEMA in records.SCHEMAS,
           "hh-spend-summary/1 registered")


def _cfg_with(tmp, fixture_rel):
    cfg = json.loads((SITE / "config" / "inputs.json").read_text())
    cfg["inputs"].append({"id": "spend-summary-test", "path": fixture_rel,
                          "schema": "hh-spend-summary/1", "phase": "spend"})
    d = Path(tmp) / "config"
    d.mkdir(parents=True, exist_ok=True)
    (d / "inputs.json").write_text(json.dumps(cfg))
    return d / "inputs.json"


def leg_load_hook(tmp):
    rel_bad = "scripts/site/fixtures/records/spend-summary-bad.json"
    rel_good = "scripts/site/fixtures/records/spend-summary-good.json"
    entry = {"id": "s", "schema": "hh-spend-summary/1", "phase": "spend"}
    try:
        packets.Input(dict(entry, path=rel_bad), ROOT)
        fail("load-hook", "packets.Input admitted the malformed record")
    except values.Refusal as e:
        expect("load-hook", "fails its codec" in e.reason,
               "packets.Input refuses the malformed record")
    try:
        inp = packets.Input(dict(entry, path=rel_good), ROOT)
        expect("load-hook", inp.doc["schema"] == records.SPEND_SCHEMA,
               "packets.Input loads the valid record")
    except values.Refusal as e:
        fail("load-hook", "valid record refused: %s" % e.reason)
    # build.py exit 2: point the generator's config at an inputs.json
    # that names the malformed record (SITE is read at call time).
    site_tmp = Path(tmp) / "site-bad"
    _cfg_with(site_tmp, rel_bad)
    saved = build.SITE
    build.SITE = site_tmp
    try:
        rc = build.main(["--check"])
    finally:
        build.SITE = saved
    expect("load-hook", rc == 2, "build.py --check exits %d (want 2) on a "
           "malformed hh-spend-summary/1 input" % rc)


def leg_producer(tmp):
    root = Path(tmp) / "repo"
    (root / "a").mkdir(parents=True)
    (root / "a" / "in.json").write_text("{}\n")
    ref = records.prefix_ref("a/in.json", b"{}\n", "operator-archive")
    expect("producer", ref["recompute"] == "operator-archive" and ref[
        "bytes"] == 3, "prefix_ref carries bytes and a recompute class")
    try:
        records.prefix_ref("a/in.json", b"", "guessed")
        fail("producer", "unknown recompute class accepted")
    except values.Refusal:
        ok("producer", "unknown recompute class refused")
    try:
        records.prefix_ref("/Users/x/a.json", b"")
        fail("producer", "absolute home path accepted as an input")
    except values.Refusal:
        ok("producer", "absolute/home input path refused")
    data = b'{"a":1}\n'
    (root / "a" / "log.jsonl").write_bytes(data)
    pin = records.prefix_ref("a/log.jsonl", data)
    (root / "a" / "log.jsonl").write_bytes(data + b'{"a":2}\n')
    expect("producer", records.read_prefix(root, "a/log.jsonl", pin) == data,
           "an append keeps a prefix pin valid (append-only inputs)")
    (root / "a" / "log.jsonl").write_bytes(b'{"a":9}\n{"a":2}\n')
    try:
        records.read_prefix(root, "a/log.jsonl", pin)
        fail("producer", "a rewritten prefix was accepted")
    except values.Refusal:
        ok("producer", "a rewritten prefix refuses")
    doc = good()
    rel = "out/rec.json"
    sha = records.write_record(root, rel, doc)
    data = (root / rel).read_bytes()
    expect("producer", data == values.canonical(doc).encode()
           and data.endswith(b"\n"), "record bytes are values.canonical")
    expect("producer", (root / (rel + ".sha256")).read_text()
           == "%s  %s\n" % (sha, rel), "sidecar is '<sha>  <repo-path>'")
    expect("producer", records.check_record(root, rel, doc) == [],
           "check_record clean on the written record")
    d2 = good()
    d2["dispositions"][0]["disposition"] = "changed"
    expect("producer", records.check_record(root, rel, d2) != [],
           "check_record reports drift")
    d3 = good()
    d3["rounds"][0]["scope"] = "read from /home/someone/run"
    try:
        records.render(d3)
        fail("producer", "home-directory path rendered")
    except values.Refusal:
        ok("producer", "a home-directory path anywhere refuses render")


def _load_producer():
    spec = importlib.util.spec_from_file_location("spend_summary",
                                                  str(PRODUCER))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _resolve(path, ptr):
    raw = (ROOT / path).read_text()
    if path.endswith(".jsonl"):
        node = [json.loads(x, parse_float=Decimal)
                for x in raw.splitlines() if x.strip()]
    else:
        node = json.loads(raw, parse_float=Decimal)
    for tok in ptr.lstrip("/").split("/"):
        node = node[int(tok)] if isinstance(node, list) else node[tok]
    return node


def leg_v2(mod):
    """R8.37: spend-summary v2 names v1 in supersedes and carries Round 8's
    two GAP-DX1 windows (R8.36's compute; R8.36b's model and compute)."""
    rec = json.loads((ROOT / mod.OUT).read_text())
    v1 = ROOT / mod.V1
    sup = rec.get("supersedes") or {}
    expect("v2", sup.get("path") == mod.V1 and sup.get("sha256") ==
           records.sha256_hex(v1.read_bytes()) and mod.OUT != mod.V1,
           "v2 supersedes the committed v1 by path and sha256")
    r8 = [r for r in rec["rounds"] if r["round"] == "8"]
    ids = [ln["id"] for r in r8 for ln in r["lines"]]
    expect("v2", ids == ["r8-dx1-compute", "r8-dx1b-model",
                         "r8-dx1b-compute"], "Round 8 lines %s" % ids)
    d8 = [d for d in rec["dispositions"] if d["id"] == "D-8"]
    expect("v2", d8 and d8[0]["rows"] == [131, 137],
           "PHASE_SPEND row 137 (dx1 counted twice) is dispositioned")


def leg_recompute(mod):
    r = subprocess.run([sys.executable, "-I", str(PRODUCER), "--check"],
                       capture_output=True, text=True)
    expect("recompute", r.returncode == 0, "spend_summary.py --check exit "
           "%d %s" % (r.returncode, (r.stdout + r.stderr).strip()[-200:]))
    rec = json.loads((ROOT / mod.OUT).read_text())
    expect("recompute", records.validate(rec) == [],
           "committed record passes its codec")
    pinned = {i["path"]: i for i in rec["inputs"]}
    for path, pin in pinned.items():
        try:
            records.read_prefix(ROOT, path, pin)
        except values.Refusal as e:
            fail("recompute", e.reason)
    ok("recompute", "%d inputs re-hash to their pinned prefixes"
       % len(pinned))
    quotes = 0
    specs = {s["id"]: s for r_ in mod.ROUNDS for s in r_["lines"]}
    running = 0
    for rnd in rec["rounds"]:
        lo = hi = 0
        for line in rnd["lines"]:
            spec = specs[line["id"]]
            total = 0
            for d in spec["amount"]:
                if "pointer" in d:
                    v = Decimal(_resolve(d["path"], d["pointer"]))
                    total += int(v * (1000000 if d["unit"] == "usd" else 1))
                else:
                    for fig in d["figures"]:
                        n = Decimal(fig.replace(",", "").replace("$", ""))
                        total += int(n * (1000000 if d["unit"] == "usd"
                                          else 1))
            if total != line["amount_micros"]:
                fail("recompute", "%s: %d != fresh %d"
                     % (line["id"], line["amount_micros"], total))
            for s in line["sources"] + [line["envelope"]["source"]]:
                if "quoted" in s:
                    quotes += 1
                    text = (ROOT / s["path"]).read_text()
                    if s["quoted"] not in text:
                        fail("recompute", "quote absent: %s" % s["path"])
            running += line["amount_micros"]
            if line["cumulative_micros"] != running:
                fail("recompute", "%s cumulative" % line["id"])
            rng = line.get("range_micros")
            lo += rng["lo"] if rng else line["amount_micros"]
            hi += rng["hi"] if rng else line["amount_micros"]
        want = [t for t in rec["totals"]["per_round"]
                if t["round"] == rnd["round"]][0]
        if (want["lo_micros"], want["hi_micros"]) != (lo, hi):
            fail("recompute", "round %s totals" % rnd["round"])
    ok("recompute", "line amounts, %d quoted locators, cumulative and "
       "per-round totals re-derive from the inputs" % quotes)


def leg_semantics(mod):
    """Each PHASE_SPEND pointer means what its line claims: a compute line
    reads `spend`/`compute` rows of its own windows; a model line reads
    `cost_reconciled` rows of its own windows."""
    rec = json.loads((ROOT / mod.OUT).read_text())
    rows = [json.loads(x) for x in (ROOT / mod.PS).read_text().splitlines()
            if x.strip()]
    n = 0
    for rnd in rec["rounds"]:
        for line in rnd["lines"]:
            for s in line["sources"]:
                if s["path"] != mod.PS or "pointer" not in s:
                    continue
                n += 1
                row = rows[int(s["pointer"].split("/")[1])]
                want = ("spend" if line["component"] == "compute"
                        else "cost_reconciled")
                if row.get("type") != want or \
                        row.get("window") not in line["window_set"] or \
                        (want == "spend" and row.get("kind") != "compute"):
                    fail("semantics", "%s: %s is a %s/%s row"
                         % (line["id"], s["pointer"], row.get("type"),
                            row.get("window")))
            env = line["envelope"]
            if "cap_micros" in env and line["amount_micros"] > \
                    env["cap_micros"] and "breach" not in line:
                fail("semantics", "%s over its cap undisclosed" % line["id"])
    ok("semantics", "%d PHASE_SPEND pointers read rows of their own line's "
       "type and windows; every over-cap line discloses its breach" % n)


def leg_locator(mod):
    rd = mod.Reader()
    q = mod.Q(mod.G32, "GATE-G32.md l.24", "Spend: **$4.53", ["$4.53"])
    try:
        rd.value(q)
        fail("locator", "a quote absent from its record was accepted")
    except mod.Refusal:
        ok("locator", "a quote absent from its record refuses")
    q = mod.Q(mod.G32, "GATE-G32.md l.24", "Spend: **$4.52", ["$9.99"])
    try:
        rd.value(q)
        fail("locator", "a figure outside its quote was accepted")
    except mod.Refusal:
        ok("locator", "a figure outside its quote refuses")
    saved = copy.deepcopy(mod.ROUNDS)
    mod.ROUNDS[1]["lines"][0]["amount"][0]["quoted"] = "WAL-authoritative X"
    try:
        rc = mod.main(["--check"])
    finally:
        mod.ROUNDS[:] = saved
    expect("locator", rc == 2, "producer exits %d (want 2) on a mutated "
           "quote" % rc)


def leg_dispositions(mod):
    rec = json.loads((ROOT / mod.OUT).read_text())
    pin = [i for i in rec["inputs"] if i["path"] == mod.PS][0]
    rows, errs, err_rows = mod._validator_error_rows(
        records.read_prefix(ROOT, mod.PS, pin))
    covered = set()
    for d in rec["dispositions"]:
        covered.update(d["rows"])
    expect("dispositions", errs and err_rows <= covered,
           "%d spend-validate error row(s) %s all dispositioned"
           % (len(err_rows), sorted(err_rows)))
    ids = {d["id"] for d in rec["dispositions"]}
    expect("dispositions", {"D-1", "D-2", "D-3", "D-4", "D-5", "D-6",
                            "D-7"} <= ids, "A1 F15 / B4 F5 anomalies each "
           "carry a disposition")
    amounts = [line["amount_micros"] for r in rec["rounds"]
               for line in r["lines"]]
    totals = [t[k] for t in rec["totals"]["per_round"]
              for k in ("lo_micros", "hi_micros")]
    expect("dispositions", 68828421 not in amounts + totals,
           "no line or round total is the 68,828,421 µ$ cumulative")
    expect("dispositions", any(i["path"] == mod.PS for i in rec["inputs"]),
           "PHASE_SPEND.jsonl is an input pinned by sha256 (read, never "
           "written)")


CORR = "docs/build/reports/2026-11-30-launch-record-corrections.md"
CORR_FIELDS = ("disposition", "evidence", "id", "kind", "original_modified",
               "pointers", "recorded", "correct", "records", "source")


def leg_corrections():
    import re
    text = (ROOT / CORR).read_text()
    begin, end = "<!-- corrections:begin -->", "<!-- corrections:end -->"
    if text.count(begin) != 1 or text.count(end) != 1:
        fail("corrections", "machine block markers not found once")
        return
    block = text.split(begin)[1].split(end)[0]
    entries = [json.loads(x) for x in block.splitlines() if x.strip()]
    ids = [e["id"] for e in entries if e["kind"] == "correction"]
    want = ["RC-%d" % i for i in range(1, 13)]
    expect("corrections", ids == want, "block parses; RC-1…RC-12 once each")
    for e in entries:
        need = CORR_FIELDS if e["kind"] == "correction" else (
            "id", "kind", "records", "text", "title")
        missing = [k for k in need if k not in e]
        if missing or e.get("original_modified") is not False:
            fail("corrections", "%s lacks %s" % (e["id"], missing))
    # frozen artifacts keep their exact bytes; append-only records keep
    # their pinned prefix (a dated append is legal, a rewrite is not);
    # living (generated/source) files are not pinned.
    checked, bad = 0, []
    for e in entries:
        for r in e["records"]:
            if r["class"] == "living":
                continue
            checked += 1
            pin = {"bytes": r["bytes"], "sha256": r["sha256"]}
            if r["class"] == "frozen" and \
                    records.file_sha256(ROOT, r["path"]) != r["sha256"]:
                bad.append(r["path"])
            elif r["class"] == "append-only":
                try:
                    records.read_prefix(ROOT, r["path"], pin)
                except values.Refusal:
                    bad.append(r["path"])
    expect("corrections", not bad, "%d listed record(s) unmodified (frozen "
           "bytes / append-only prefix)%s"
           % (checked, (" — changed: %s" % bad) if bad else ""))
    side = (ROOT / (CORR + ".sha256")).read_text()
    expect("corrections", side == records.sidecar_text(
        records.file_sha256(ROOT, CORR), CORR), "sidecar names the note")
    expect("corrections", not re.search(r"hf_[A-Za-z0-9]{20,}", text)
           and values.hygiene_scan(text) is None,
           "no token-shaped value and no home-directory path in the note")


def leg_corrections_successors():
    """R8.9: a later dated ``*-launch-record-corrections.md`` (a successor
    of the R8.2 note — RC-13 onward) keeps the same machine-block form:
    markers once, the correction fields, correction ids unique across
    every note and continuing past RC-12, frozen records' bytes
    unchanged, a root-form sidecar naming the note. The publication
    validator's disclosure reads these blocks (ADR-0462 decision 4)."""
    import re
    from hhsite import publication
    notes = sorted((ROOT / "docs/build/reports").glob(
        "*" + publication.CORRECTIONS_SUFFIX))
    seen, bad = [], []
    for note in notes:
        rel = str(note.relative_to(ROOT))
        text = note.read_text()
        begin, end = "<!-- corrections:begin -->", "<!-- corrections:end -->"
        if text.count(begin) != 1 or text.count(end) != 1:
            bad.append("%s: markers" % rel)
            continue
        block = text.split(begin)[1].split(end)[0]
        for e in (json.loads(x) for x in block.splitlines() if x.strip()):
            if e["kind"] == "correction":
                seen.append(e["id"])
                if any(k not in e for k in CORR_FIELDS) or \
                        e.get("original_modified") is not False:
                    bad.append("%s: %s fields" % (rel, e["id"]))
            for r in e.get("records", ()):
                if r["class"] == "frozen" and records.file_sha256(
                        ROOT, r["path"]) != r["sha256"]:
                    bad.append("%s: %s changed" % (rel, r["path"]))
        side = (ROOT / (rel + ".sha256"))
        if not side.is_file() or side.read_text() != records.sidecar_text(
                records.file_sha256(ROOT, rel), rel):
            bad.append("%s: sidecar" % rel)
        if re.search(r"hf_[A-Za-z0-9]{20,}", text) or \
                values.hygiene_scan(text):
            bad.append("%s: token shape or home path" % rel)
    nums = [int(i.split("-")[1]) for i in seen]
    expect("corrections", len(notes) >= 1 and not bad
           and len(set(seen)) == len(seen) and nums == sorted(nums)
           and nums[:12] == list(range(1, 13)),
           "%d corrections note(s): ids unique and continuing (%s…%s), "
           "frozen records unchanged, sidecars%s"
           % (len(notes), seen[0] if seen else "-",
              seen[-1] if seen else "-", (" — %s" % bad) if bad else ""))
    try:
        publication.disclosures(ROOT)
        ok("corrections", "the publication validator reads every block")
    except (ValueError, KeyError) as e:
        fail("corrections", "disclosure read failed: %s" % e)


TERMS = "docs/results/terms-record.json"


def leg_terms():
    """R8.3 (REQ-LE-017): the committed terms record validates through
    the one codec home, and each named mutation refuses. Asserts the
    codec's invariants (shape, required entries, retrieval order, the
    latest retrieval matching the entry) — never the record's current
    dates."""
    doc = json.loads((ROOT / TERMS).read_text())
    expect("terms", records.validate(doc) == [],
           "committed %s validates (%s)" % (TERMS, records.TERMS_SCHEMA))
    expect("terms", records.TERMS_SCHEMA in records.SCHEMAS,
           "hh-terms-record/1 registered")
    ids = [t["id"] for t in doc["terms"]]
    expect("terms", all(i in ids for i in records.TERMS_REQUIRED_IDS),
           "every REQ-LE-017 entry present")

    def mutated(fn):
        d = copy.deepcopy(doc)
        fn(d)
        return records.validate(d)

    cases = [
        ("drop a required entry", "required entry",
         lambda d: d.update(terms=[t for t in d["terms"] if t["id"]
                                   != records.TERMS_REQUIRED_IDS[0]])),
        ("http url", "https URL",
         lambda d: d["terms"][0].update(url="http://example.test/terms")),
        ("unknown member", "unknown member",
         lambda d: d["terms"][0].update(extra="x")),
        ("no retrievals", "retrievals: empty",
         lambda d: d["terms"][0].update(retrievals=[])),
        ("material update not absorbed", "material update",
         lambda d: d["terms"][0]["retrievals"].append(dict(
             d["terms"][0]["retrievals"][-1], observed="Effective Jan 1, 2027",
             **{"from": "2027-01-02T00:00:00Z", "to": "2027-01-02T00:00:01Z"}))),
        ("retrieval rewritten out of order", "out of order",
         lambda d: d["terms"][0]["retrievals"].insert(0, dict(
             d["terms"][0]["retrievals"][-1],
             **{"from": "2099-01-01T00:00:00Z", "to": "2099-01-01T00:00:01Z"}))),
        ("undated with a date", "null exactly when undated",
         lambda d: d["terms"][0].update(date_kind="undated",
                                        date="2026-01-01")),
        ("bad recorded_at", "UTC timestamp",
         lambda d: d.update(recorded_at="2026-11-30")),
    ]
    for name, needle, fn in cases:
        errs = mutated(fn)
        expect("terms", any(needle in e for e in errs),
               "mutation refused: %s" % name)


def leg_producer_records():
    """REQ-LH-009 producer-record leg (R8.8 contributor; split review
    SR-07): every committed producer record lives under
    docs/build/reports/ and inputs.json names none before its landing
    commit pins it in a publication record. R8.2's records pass
    retroactively; each mutation fails the leg by name."""
    n0 = fails
    out = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-z"],
                         capture_output=True, check=True).stdout
    rels = [r for r in out.decode().split("\0")
            if r.endswith((".json", ".md"))]
    files = [(r, (ROOT / r).read_bytes()) for r in rels
             if (ROOT / r).is_file()]
    cfg = json.loads((ROOT / "scripts/site/config/inputs.json").read_text())
    named = {e["path"] for e in cfg["inputs"]}
    # R8.22b (ADR-0481): ``pinned_paths`` are the input pins of the
    # committed publication records (never the config), so a record named
    # before its landing commit still fails, before and after R8.23
    pinned = {i["path"] for _r, d in publication.load_dir(ROOT)[0]
              for i in d["inputs"]}
    errs, found = records.producer_record_errors(files, named, pinned)
    want = {"docs/build/reports/spend/2026-11-30-spend-summary.json",
            "docs/build/reports/2026-11-30-launch-record-corrections.md"}
    if errs:
        fail("producer-records", "committed tree: %s" % errs[0])
    if not want <= set(found):
        fail("producer-records", "R8.2's records not recognised: %s"
             % sorted(want - set(found)))
    spend = "docs/build/reports/spend/2026-11-30-spend-summary.json"
    body = dict(files)[spend]
    note = dict(files)[
        "docs/build/reports/2026-11-30-launch-record-corrections.md"]
    cases = (
        ("named before landing", files, named | {spend}, pinned - {spend},
         True),
        ("named and pinned (the landing commit)", files, named | {spend},
         pinned | {spend}, False),
        ("record outside docs/build/reports/",
         [("docs/results/spend-summary.json", body)], set(), set(), True),
        ("corrections note outside docs/build/reports/",
         [("docs/2026-12-01-launch-record-corrections.md", note)], set(),
         set(), True),
        ("validator fixture", [("scripts/site/fixtures/records/x.json",
                                body)], set(), set(), False))
    for label, fs, nm, pn, bad in cases:
        e, _f = records.producer_record_errors(fs, nm, pn)
        if bool(e) != bad:
            fail("producer-records", "%s: %s" % (label, e or "accepted"))
    if fails == n0:
        ok("producer-records", "%d producer record(s) under %s; %d "
           "mutation(s) decided" % (len(found), records.PRODUCER_ROOT,
                                     len(cases)))


def leg_review():
    """R8.18: hh-site-review/1 (REQ-LB-247) — good fixture + mutations."""
    good_r = json.loads((FIX / "site-review-good.json").read_text())
    expect("review", records.validate(good_r) == [], "good review validates")
    global DV
    pub = [t["tree_sha256"] for t in good_r["trees"]
           if t["profile"] == "public"]
    DV = {"commit": good_r["commit"], "fetched_at": "2026-12-09T14:35:33Z",
          "path": "docs/build/reports/site/x-deploy-verify.json",
          "sha256": "d" * 64, "tree_sha256": (pub or ["c" * 64])[0],
          "verdict": "verified"}
    run2 = dict(copy.deepcopy(good_r), run=2, deploy_verify=DV)
    expect("review", pub and records.validate(run2) == [],
           "run 2 with the verified deploy record of its public tree "
           "validates (R8.29)")
    fail = {"A5": ["p 3.10"]}
    cases = [
        ("a failing shot under a green verdict", [("/shots/0/fail", fail)],
         "verdict"),
        ("a red verdict that misnames its criteria",
         [("/shots/0/fail", fail), ("/verdict", "red{A1}")], "verdict"),
        ("five PNGs (Q-L40)", [("/pngs", good_r["pngs"] * 5)], "pngs"),
        ("a PNG that is not a shot of the record",
         [("/pngs/0/sha256", "f" * 64)], "pngs"),
        ("an unknown criterion", [("/shots/0/fail", {"A13": ["x"]})],
         "fail"),
        ("a malformed shot id", [("/shots/0/id", "public@390")], "id"),
        ("a rubric pass over a failing row",
         [("/rubric/rows/9/pass", False)], "rubric"),
        ("criteria without L", [("/criteria/L", DEL)], "criteria"),
        ("a page missing one of its 12 shots", [("/shots/11", DEL)],
         "12"),
        ("a phone-layout pass at score 0",
         [("/rubric/rows/9/score", 0)], "rubric"),
        ("a renamed rubric dimension",
         [("/rubric/rows/0/dimension", "x")], "rubric"),
        ("a PNG path leaving the review directory",
         [("/pngs/0/path", "docs/build/reports/site-review/../x.png")],
         "pngs"),
        ("a rubric that is not an object", [("/rubric", [])], "rubric"),
        # R8.29 (S-8 run 2; ADR-0487): a later run reviews a deployment
        ("run 2 without a deploy record", [("/run", 2)], "deploy_verify"),
        ("run 0", [("/run", 0)], "run"),
        ("a deploy record of another tree",
         [("/run", 2), ("/deploy_verify", dict(DV, tree_sha256="e" * 64))],
         "deploy_verify"),
        ("a deploy record of another commit",
         [("/run", 2), ("/deploy_verify", dict(DV, commit="b" * 40))],
         "deploy_verify"),
        ("a deploy record that is not verified",
         [("/run", 2), ("/deploy_verify", dict(DV, verdict="mismatch"))],
         "deploy_verify"),
    ]
    for name, edits, needle in cases:
        hit, errs = errs_contain(_mutate(copy.deepcopy(good_r), edits),
                                 needle)
        expect("review", hit, "%s refuses (%s)" % (name, errs[:1]))


def main():
    with tempfile.TemporaryDirectory(prefix="trec-") as tmp:  # R8.24a: removed on every exit
        return run_legs(tmp)


def run_legs(tmp):
    mod = _load_producer()
    leg_codec()
    leg_registry()
    leg_load_hook(tmp)
    leg_producer(tmp)
    leg_recompute(mod)
    leg_v2(mod)
    leg_semantics(mod)
    leg_locator(mod)
    leg_dispositions(mod)
    leg_corrections()
    leg_corrections_successors()
    leg_terms()
    leg_producer_records()
    leg_review()
    if fails:
        print("test_records: %d failure(s)" % fails, file=sys.stderr)
        return 1
    print("test_records: all legs green")
    return 0


if __name__ == "__main__":
    sys.exit(main())
