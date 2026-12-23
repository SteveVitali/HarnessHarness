#!/usr/bin/env python3
"""test_external.py — R8.16 battery: the external-reference and gap records
(launch spec §2.2/§2.3, REQ-LA-101…116/201…215, REQ-LB-305/306/307/325/
341/342, REQ-LE-013; ADR-0470). Offline and retained-root free: the
retained files are exercised by a synthetic root, HF's by synthetic CSVs.
R8.21b (ADR-0475): each external-reference version recomputes; the
2026-12-05 version differs from the 2026-12-02 one only in its low − high
sign, two reworded cells and its version metadata (leg ``version``).

Legs: codec · load-hook · recompute · golden · tamper · states · online ·
extract · rules · language · claims · repository. Exit 0 green, 1 failed.
"""
import contextlib
import copy
import io
import json
import re
import subprocess
import sys
import tempfile
import urllib.error
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
ROOT = SITE.parent.parent
sys.path.insert(0, str(SITE))
sys.path.insert(0, str(ROOT / "scripts" / "external"))

import build  # noqa: E402
import extlib as X  # noqa: E402
import gap_analysis as GA  # noqa: E402
import gap_analysis_v2 as GA2  # noqa: E402
import gap_extract as GE  # noqa: E402
import hf_reference as HF  # noqa: E402
import hf_reference_v2 as HF2  # noqa: E402
from hhsite import gaplang, packets, records, values  # noqa: E402
from hhsite.sentences import _word_hits  # noqa: E402
from hhsite.values import Refusal  # noqa: E402

FIX = "scripts/site/fixtures/records/"
KINDS = {"external-reference": records.EXTERNAL_SCHEMA,
         "gap-extract": records.GAP_EXTRACT_SCHEMA,
         "gap-analysis": records.GAP_ANALYSIS_SCHEMA}
OUTS = (HF.OUT, GE.OUT, GA.OUT, HF2.OUT)
EXT, EXTRACT, GAP, EXT2 = (json.loads((ROOT / o).read_text()) for o in OUTS)
CASES = json.loads((ROOT / FIX / "external-cases.json").read_text())
DEL = {"$del": True}
fails = []


def ok(leg, msg=""):
    if leg not in fails:
        print("test_external: ok   [%s] %s" % (leg, msg))


def expect(leg, cond, msg):
    if not cond:
        fails.append(leg)
        print("test_external: FAIL [%s] %s" % (leg, msg), file=sys.stderr)


def refuses(leg, needle, fn, *args):
    try:
        with contextlib.redirect_stderr(io.StringIO()):
            fn(*args)
    except Refusal as e:
        expect(leg, needle in e.reason, "%r not in %r" % (needle, e.reason))
        return
    expect(leg, False, "no refusal (%s)" % needle)


def mutated(doc, ptr, val):
    d = copy.deepcopy(doc)
    *path, leaf = ptr.strip("/").split("/")
    node = d
    for t in path:
        node = node[int(t)] if isinstance(node, list) else node[t]
    leaf = int(leaf) if isinstance(node, list) else leaf
    if val == DEL:
        del node[leaf]
    else:
        node[leaf] = val
    return d


def leg_codec():
    for name, schema in KINDS.items():
        good, bad = (json.loads((ROOT / FIX / ("%s-%s.json" % (
            name, k))).read_text()) for k in ("good", "bad"))
        expect("codec", good["schema"] == schema and records.validate(good)
               == [], "%s good fixture" % name)
        expect("codec", records.validate(bad) != [], "%s bad" % name)
        expect("codec", schema in records.SCHEMAS
               and schema in records.PRODUCER_SCHEMAS, "%s codec" % schema)
    for doc in (EXT, EXTRACT, GAP, EXT2):
        expect("codec", records.validate(doc) == [], doc["schema"])
    docs = {"ext": EXT, "extract": EXTRACT, "gap": GAP, "ext2": EXT2}
    for key, ptr, val, needle in CASES["mutations"]:
        doc = docs[key]
        errs = records.validate(mutated(doc, ptr, val))
        expect("codec", any(needle in e for e in errs),
               "%s %s: %s" % (doc["schema"], ptr, errs[:2]))
    ok("codec", "3 schemas (both external versions), %d mutations refused"
       % len(CASES["mutations"]))


def leg_load_hook(tmp):
    """AC-36: packets.Input and build.py refuse a malformed record."""
    for name, schema in KINDS.items():
        rel = FIX + name + "-%s.json"
        e = {"id": "x", "schema": schema, "phase": "spend"}
        refuses("load-hook", "fails its codec", packets.Input,
                dict(e, path=rel % "bad"), ROOT)
        packets.Input(dict(e, path=rel % "good"), ROOT)
        cfg = json.loads((SITE / "config" / "inputs.json").read_text())
        cfg["inputs"].append(dict(e, path=rel % "bad"))
        d = Path(tmp) / name / "config"
        d.mkdir(parents=True)
        (d / "inputs.json").write_text(json.dumps(cfg))
        saved, build.SITE = build.SITE, d.parent
        try:
            with contextlib.redirect_stderr(io.StringIO()):
                rc = build.main(["--check"])
        finally:
            build.SITE = saved
        expect("load-hook", rc == 2, "%s: build.py exits %d" % (name, rc))
    ok("load-hook", "packets.Input and build.py (exit 2) refuse each schema")


def leg_recompute():
    """REQ-LA-103/106/202/207, REQ-LB-306/307/341: byte-equal recompute;
    canonical bytes, sidecar, no home path; changed input refuses."""
    for script, flag in (("hf_reference", "--check-offline"),
                         ("hf_reference_v2", "--check-offline"),
                         ("gap_extract", "--check-manifests"),
                         ("gap_analysis", "--check")):
        r = subprocess.run([sys.executable, "-I", str(
            ROOT / "scripts/external" / (script + ".py")), flag],
            capture_output=True, text=True)
        expect("recompute", r.returncode == 0, script + r.stderr[-200:])
    for rel in OUTS:
        data = (ROOT / rel).read_bytes()
        doc = json.loads(data)
        expect("recompute", data == values.canonical(doc).encode()
               and (ROOT / (rel + ".sha256")).read_text()
               == records.sidecar_text(records.sha256_hex(data), rel)
               and not re.search(r"/Users/|/home/|hh-retained|~/",
                                 data.decode()), rel)
        expect("recompute", doc["producer"] == records.producer_ref(
            ROOT, doc["producer"]["path"]), rel + " producer")
    moved = mutated(GAP, "/inputs/0/sha256", "0" * 64)
    refuses("recompute", "refused{input_sha256_mismatch", GA.load,
            X.Inputs(record=moved))
    for path in GA.PINS:
        saved, GA.PINS[path] = GA.PINS[path], "1" * 64
        refuses("recompute", "refused{input_sha256_mismatch", GA.load,
                X.Inputs())
        GA.PINS[path] = saved
    saved, HF.PREREG_SHA = HF.PREREG_SHA, "0" * 64  # REQ-LA-108
    refuses("recompute", "refused{input_sha256_mismatch", HF.task_sets,
            X.Inputs())
    HF.PREREG_SHA = saved
    refuses("recompute", "refused{record_exists", X.emit, GA.OUT,
            mutated(GAP, "/ticket", "other"))  # REQ-LA-115/LB-325
    refuses("recompute", "refused{record_exists", X.emit, HF2.OUT,
            mutated(EXT2, "/ticket", "other"))  # write-once, the new version
    ok("recompute", "four records recompute; %d input pins refuse a change"
       % (len(GA.PINS) + 2))


def leg_v2():
    """R8.37 (REQ-LA-227/229, REQ-LB-323): gap-analysis v2 recomputes
    byte-equal; it equals v1 except version metadata, the diagnostic and
    one dated note; the diagnostic's class is the frozen record's verbatim;
    the codec refuses an unfrozen or classless diagnostic."""
    r = subprocess.run([sys.executable, "-I", str(
        ROOT / "scripts/external/gap_analysis_v2.py"), "--check"],
        capture_output=True, text=True)
    expect("v2", r.returncode == 0, "gap_analysis_v2 --check" + r.stderr[-200:])
    v2 = json.loads((ROOT / GA2.OUT).read_text())
    dx = json.loads((ROOT / GA2.DX1).read_text())
    keep = ("diagnostic", "supersedes", "recorded_at", "ticket", "producer",
            "inputs", "dated_notes")
    expect("v2", {k: v for k, v in v2.items() if k not in keep}
           == {k: v for k, v in GAP.items() if k not in keep},
           "v2 differs from v1 beyond its declared members")
    expect("v2", v2["dated_notes"][:-1] == GAP["dated_notes"],
           "v1's dated notes kept, one appended")
    d = v2["diagnostic"]
    expect("v2", (d["outcome"], d["reasons"], d["freeze"]) ==
           (dx["outcome"], dx["reasons"], dx["freeze"])
           and d["record"]["sha256"] == records.sha256_hex(
               (ROOT / GA2.DX1).read_bytes()), "diagnostic not verbatim")
    expect("v2", v2["supersedes"]["sha256"] == records.sha256_hex(
        (ROOT / GA.OUT).read_bytes()), "supersedes v1 by sha256")
    expect("v2", [c for c in v2["causes"]] == GAP["causes"],
           "a diagnostic class never promotes a cause")
    expect("v2", records.validate_gap_analysis(v2) == [], "codec")
    for ptr, val in (("/diagnostic/freeze/state", "unfrozen"),
                     ("/diagnostic/outcome", ""),
                     ("/diagnostic/cause", "network"),
                     ("/supersedes/sha256", "x")):
        expect("v2", records.validate_gap_analysis(mutated(v2, ptr, val)),
               "codec admits %s = %r" % (ptr, val))
    refuses("v2", "refused{dx1_results_not_frozen", GA2.diagnostic,
            mutated(dx, "/freeze/state", "unfrozen"), {"finals": []})
    refuses("v2", "refused{record_exists", X.emit, GA2.OUT,
            mutated(v2, "/ticket", "other"))
    ok("v2", "gap-analysis v2: recompute, declared delta only, verbatim "
       "class, 4 codec mutations refuse, write-once")


def leg_version():
    """R8.21b (REQ-LA-107/115, REQ-LB-237/307/325; DF-R8.17-1): the new
    version is the prior's facts with only the permitted differences."""
    expect("version", EXT["producer"]["path"] == HF.PRODUCER
           and EXT2["producer"]["path"] == HF2.PRODUCER and EXT2[
               "supersedes"] == {"path": HF.OUT, "sha256": records.
                                 file_sha256(ROOT, HF.OUT)}, "pins")
    expect("version", HF2.delta(EXT, EXT2) == [], "delta %s"
           % HF2.delta(EXT, EXT2)[:3])
    for ptr, val in (("/cells/0/sets/0/rate_ppm", 1), ("/labels/0", "x"),
                     ("/rows/0/hh_theta_ppm", 0), ("/inputs/0/sha256",
                                                    "0" * 64),
                     ("/cells/0/extra", {}), ("/supersedesX", "x"),
                     ("/producer/note", "x")):
        expect("version", HF2.delta(EXT, mutated(EXT2, ptr, val)) == [ptr],
               "a difference at %s is not caught" % ptr)
    # every pair low − high, the producer's value equal to the negation of
    # the prior record's (a recorded table; the producer computes it from
    # the counts, the test negates to check it)
    for a, b in zip(EXT["paired_differences"], EXT2["paired_differences"]):
        expect("version", a["contrast"] == "high − low" and b["contrast"] ==
               "low − high" and b["diff_ppm"] == -a["diff_ppm"] and [
                   b["interval"]["lo_ppm"], b["interval"]["hi_ppm"]] == [
                   -a["interval"]["hi_ppm"], -a["interval"]["lo_ppm"]],
               "%s/%s" % (a["set"], a["harness"]))
    for (i, col), (was, now) in HF2.REWORD.items():
        expect("version", EXT["method_differences"][i][col] == was and
               EXT2["method_differences"][i][col] == now, "%d/%s" % (i, col))
    refuses("version", "refused{cell_not_the_prior_words",
            HF2.reworded, EXT2["method_differences"])
    refuses("version", "refused{prior_pair_not_recomputed",
            HF2.low_minus_high, mutated(EXT, "/paired_differences/2/"
                                        "diff_ppm", 7))
    gone = mutated(EXT, "/cells/1/state", "unavailable{cell_absent:x}")
    refuses("version", "refused{pair_without_counts:P2-10/mini-swe-agent",
            HF2.low_minus_high, gone)  # a valued pair never just relabelled
    ok("version", "the 2026-12-05 version differs only in sign, two cells "
       "and metadata; six pairs low − high; a stray difference is caught")


def leg_golden():
    """REQ-LA-105/203: note 44 §Recomputation and note 45 F2 tables."""
    text = (ROOT / HF.NOTE44).read_text()
    cells = 0
    for set_id, head in (("P2-10", "=== P2-10 (T=10) ==="),
                         ("P4-C-37", "=== P4C-37 (T=37) ===")):
        for ln in text[text.index(head):].split("\n")[3:]:
            f = ln.split()
            if len(f) != 7 or not re.match(r"\d/\d", f[1]):
                break
            for want, c in zip(f[1:], EXT["cells"]):
                r = [r for s in c["sets"] if s["set"] == set_id
                     for r in s["per_task"] if r["task"] == f[0]][0]
                got = "%d/%d" % (r["passes"], r["scored"]) + (
                    "[%d]" % r["infra_excluded"] if r["infra_excluded"]
                    else "")
                expect("golden", got == want, "%s %s %s" % (f[0], got, want))
                cells += 1
    expect("golden", cells == 282, "%d cells" % cells)
    # note 45 F2 per-task contributions (points x 10), and the gaps
    want = CASES["golden"]["contributions"]
    for arm, per in want.items():
        got = {r["task"]: round(r["contribution_ppm"] / 1000)
               for r in GAP["per_task"] if r["pair"].startswith(arm + " vs")
               and r["contribution_ppm"]}
        expect("golden", got == per, "%s %s" % (arm, got))
    expect("golden", [round(g["gap_ppm"] / 1000) for g in GAP["gap"]]
           == [153, 247, 133, 250, 211], "gaps (note 44 F10)")
    counts = {}
    for s in EXTRACT["slots"]:
        k = (s["arm"], s["agent_end_cause"])
        counts[k] = counts.get(k, 0) + 1
    expect("golden", [counts[a, "agent_timeout"] for a in (
        "mini-swe-agent", "pi", "claude-code")] == [24, 14, 19]
        and counts["pi", "exited{134}"] == 5, "end causes (note 45 F5)")
    g = CASES["golden"]
    for set_id, per in g["rates"].items():  # note 44 F8, tenths of a percent
        for key, want in per.items():
            c = [c for c in EXT["cells"] if "%s/%s" % (
                c["harness"], c["effort"]) == key][0]
            s = [s for s in c["sets"] if s["set"] == set_id][0]
            iv, wi = s["interval"], s["interval_hf_rule"]
            got = [round(v / 1000) for v in (
                s["rate_ppm"], iv["lo_ppm"], iv["hi_ppm"], wi["lo_ppm"],
                wi["hi_ppm"], s["pass_all3_ppm"], s["pass_any3_ppm"])]
            expect("golden", got == want, "%s %s %s" % (key, got, want))
            hits = g["limit_hits"][set_id][c["harness"]][
                HF.EFFORTS.index(c["effort"])]
            expect("golden", s["agent_limit_hits"] == hits, key + " limits")
    expect("golden", all(r["hh"]["k"] == 0 for r in GAP["per_task"] if r[
        "task"] in g["p4c_zero"] and r["set"] == "P4-C-37"), "0/5 tasks")
    ok("golden", "%d per-task cells, 3 contribution tables, 5 gaps, end "
       "causes" % cells)


HEAD = ("task,attempt,verdict,model_s,agent_s,output_tokens,calls,provider,"
        "run_id,harness_version,model,effort,benchmark")


def synth(h, e, drop=(), short=(), lose=0):
    """A synthetic cell (no HF row): 87 tasks, 3 scored, first 58 pass."""
    held = json.loads((ROOT / HF.PREREG).read_text())["held_out"]
    tasks = (held + ["t%02d" % i for i in range(87)])[:87]
    rows = [HEAD]
    for i, t in enumerate(tasks):
        if t in drop:
            continue
        for a in (1, 2) if t in short else (1, 2, 3):
            won = i < 58 and not (lose and i == 0)
            rows.append(",".join([t, str(a), "pass" if won else "fail",
                                  "20.5", "896.0" if i == 3 else "100.0",
                                  "400", "4", "zai-org", "20261018-x",
                                  HF.HF_VERSION[h], "zai-org/GLM-5.3-Flash",
                                  e, "terminal-bench-2.1"]))
    rows.append("%s,,infra-excluded,0,0,0,0,zai-org,20261018-x,%s,"
                "zai-org/GLM-5.3-Flash,%s,terminal-bench-2.1" % (
                    tasks[0], HF.HF_VERSION[h], e))
    return ("\n".join(rows) + "\n").encode()


@contextlib.contextmanager
def pinned(**kw):
    """The pins moved to synthetic bytes."""
    raw = {k: synth(*k, **kw) for k in HF.CELLS}
    cells, HF.CELLS = HF.CELLS, {
        k: (records.sha256_hex(b), len(b), "0.6667") for k, b in raw.items()}
    try:
        yield raw
    finally:
        HF.CELLS = cells


def leg_tamper(tmp):
    """REQ-LA-102/104: typed refusals on a changed byte, index or release,
    a perturbed row; never in the repository (Q-L29)."""
    d = Path(tmp) / "hf"
    d.mkdir()
    with pinned() as raw:
        index = {"release": "0.1.12", "files": {
            HF.csv_path(*k): {"sha256": records.sha256_hex(b)}
            for k, b in raw.items()}}
        ib = json.dumps(index).encode()
        saved, HF.INDEX = HF.INDEX, dict(HF.INDEX,
                                         sha256=records.sha256_hex(ib))
        (d / "index.json").write_bytes(ib)
        for (h, e), b in raw.items():
            (d / ("%s-%s.csv" % (h, e))).write_bytes(b)
        cells, seen = HF.load_dir(d)
        expect("tamper", seen and len(cells) == 6, "synthetic ingest")
        f = d / "pi-low.csv"
        f.write_bytes(raw["pi", "low"][:-1] + b" ")
        refuses("tamper", "refused{file_sha256_mismatch:", HF.load_dir, d)
        f.unlink()
        refuses("tamper", "refused{file_absent:", HF.load_dir, d)
        refuses("tamper", "refused{release_mismatch:0.1.13}",
                HF.check_index, ib.replace(b"0.1.12", b"0.1.13"))
        refuses("tamper", "refused{index_sha256_mismatch}", HF.check_index,
                ib + b" ")
        listed = copy.deepcopy(index)
        listed["files"][HF.csv_path("pi", "low")]["sha256"] = "0" * 64
        refuses("tamper", "refused{file_sha256_mismatch:", HF.check_file,
                "pi", "low", raw["pi", "low"], listed)
        refuses("tamper", "refused{schema_drift", HF.read_cell, "pi", "low",
                raw["pi", "low"].replace(b"agent_s", b"agent_x", 1))
        HF.INDEX = saved
    with pinned(lose=1) as raw:
        refuses("tamper", "refused{published_rate_mismatch:pi/low}",
                HF.read_cell, "pi", "low", raw["pi", "low"])
    refuses("tamper", "never in the repository", HF.outside_repo,
            ROOT / "docs")
    for ptr, val in (("/provider_mix/0/scored_trials", 999),
                     ("/all_tasks/rate_ppm", 1), ("/trial_medians/calls_milli",
                                                  None)):
        refuses("tamper", "refused{ingest_facts:", HF.check_facts,
                mutated(EXT["cells"][0], ptr, val))
    ok("tamper", "byte, index, release, listing, column and row tampering "
       "refuse")


def leg_states():
    """REQ-LA-109: absent, unscored and short tasks and an absent cell are
    typed and refuse the set aggregate; nothing is re-weighted."""
    for kw, state in (
            (dict(drop=("fix-git",)), "unavailable{task_absent_on_hf:fix-git}"
             ), (dict(short=("fix-git",)), "partial{attempts_lt_3:fix-git}")):
        with pinned(**kw) as raw:
            saved, HF.CELLS = HF.CELLS, {k: (*v[:2], "0.6628" if "drop" in kw
                                             else v[2])
                                         for k, v in HF.CELLS.items()}
            try:
                cells = {k: HF.read_cell(*k, b) for k, b in raw.items()}
            finally:
                HF.CELLS = saved
            rec = HF.derive(cells, EXT["ingest"], X.Inputs())
        p2, p4 = rec["cells"][0]["sets"]
        expect("states", p4["state"] == "refused{set_has_unavailable_task}"
               and p4["causes"] == [state] and "rate_ppm" not in p4
               and p2["state"] == "computed", "%s" % p4.get("causes"))
        expect("states", records.validate(rec) == [], state)
        expect("states", {r["set"] for r in rec["rows"]} == {"P2-10"},
               "no row for a refused set")
    t = dict.fromkeys(HF.TALLY, 0)
    expect("states", HF.task_row("x", {"x": t})["state"]
           == "unavailable{task_unscored_on_hf:x}", "unscored")
    cells = HF.facts_of(EXT)
    del cells["pi", "low"]
    rec = HF.derive(cells, EXT["ingest"], X.Inputs())
    expect("states", rec["cells"][3]["state"] ==
           "unavailable{cell_absent:pi/GLM-5.3-Flash_low}"
           and records.validate(rec) == [], "absent cell")
    ok("states", "absent, short, unscored and absent-cell states typed")


def leg_online():
    """REQ-LB-307: never a pass once the pinned bytes are not served."""
    saved = HF._get
    out = []
    try:
        gone = urllib.error.HTTPError("u", 404, "gone", {}, None)
        for exc, want in ((None, 3), (urllib.error.URLError("x"), 2),
                          (gone, 3)):
            def fake(rel, exc=exc):
                if exc:
                    raise exc
                return b'{"release": "0.1.13"}'
            HF._get = fake
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                rc = HF.check_online()
            out.append((rc, err.getvalue()))
            expect("online", rc == want, "exit %d" % rc)
    finally:
        HF._get = saved
    expect("online", "HTTP 404" in out[2][1], "404 is never a pass")
    expect("online", "unavailable{pinned_bytes_not_served}" in out[0][1]
           and EXT["ingest"]["state"]
           == "unavailable{pinned_bytes_not_served}", out[0][1])
    ok("online", "release change → unavailable{pinned_bytes_not_served}")


def retained(tmp):
    """A synthetic retained root: one W4 slot, its manifest and window."""
    root, files = Path(tmp) / "root", {}
    base = "./w4-main/slots/w4-s-r1/"
    ev = [{"k": "e", "v": {"class": "security.egress.decided", "payload": {
        "decision": "deny", "host_norm": h}}} for h in ("github.com",
                                                        "pypi.org")]
    files[base + "slot-result.json"] = json.dumps(
        {"slot_id": "w4-s-r1", "rc": 0, "wall_ms": 5})
    files[base + "mediator-store/runs/r/events.wal"] = "\n".join(
        json.dumps(x) for x in ev) + '\n{"k":"c","n":1}\n'
    for n, t in files.items():
        (root / n[2:]).parent.mkdir(parents=True, exist_ok=True)
        (root / n[2:]).write_text(t)
    man = GE.Manifest("w4", "".join("%s  %s\n" % (records.sha256_hex(
        t.encode()), n) for n, t in files.items()).encode())
    return root, man, base


def leg_extract(tmp):
    """REQ-LA-201/215, REQ-LB-342: tamper, unmatched and unpinned files."""
    root, man, base = retained(tmp)
    want = {"slot_id": "w4-s-r1", "rc": 0, "wall_ms": 5}
    expect("extract", GE.find_slot(man, root, "w4-s-r1", want) == base,
           "slot match")
    _w, eg = GE.egress(man, root, base, ["pypi.org"])
    expect("extract", [h["host"] for h in eg["agent_phase_denied_hosts"]]
           == ["github.com"] and eg["deny_rows"] == 2, "phase split")
    refuses("extract", "refused{slot_unmatched:w4-s-r1}", GE.find_slot, man,
            root, "w4-s-r1", dict(want, wall_ms=6))
    refuses("extract", "refused{manifest_sha256_mismatch:", man.read, root,
            "./not-listed")
    f = root / base[2:] / "slot-result.json"
    f.write_text(f.read_text().replace("5", "6"))
    refuses("extract", "refused{manifest_sha256_mismatch:", GE.find_slot,
            man, root, "w4-s-r1", want)
    inp = X.Inputs()
    mans, pin = GE.load_manifests(inp)
    (root / "p4c").mkdir()
    (root / "p4c/MANIFEST.sha256").write_text("0" * 64 + "  ./x\n")
    refuses("extract", "refused{manifest_sha256_mismatch:", GE.load_manifests,
            X.Inputs(), root)
    with contextlib.redirect_stderr(io.StringIO()) as err:
        rc = GE.main(["--emit", "--root", str(Path(tmp) / "none")])
    expect("extract", rc == 2 and "unavailable{retained_input_absent:w4}"
           in err.getvalue(), err.getvalue())
    p4c = [s for s in EXTRACT["slots"] if s["window"] == "p4c-r5c"]
    stored = [s for s in p4c if len(s["files"]) == 2]
    expect("extract", len(p4c) == 370 and len(stored) == 150 and all(
        (s["net_failure"] == GE.NO_ENTRY) == (len(s["files"]) == 1)
        for s in p4c), "an unpinned store is unavailable, never imputed")
    expect("extract", all(s["recompute"] in records.RECOMPUTE_CLASSES
                          for s in EXTRACT["sources"])
           and "148" in EXTRACT["dated_notes"][0]["text"], "classes, note")
    ok("extract", "tamper, unmatched, unlisted, chain and absent-root "
       "refuse; 220 unpinned stores unavailable")


def leg_rules():
    """REQ-LA-205/206/209/210/211/212/213."""
    hit = GAP["classification_rules"]["harness_internal_hits"]
    expect("rules", [(h["arm"], h["host"], h["slots"], h["tasks"])
                     for h in hit] == [("claude-code",
                                        "raw.githubusercontent.com", 50, 10)],
           "internal deny: %s" % hit)
    expect("rules", all(r["hh"]["deny_slots"] == (
        5 if r["task"] == "build-cython-ext" else 0) for r in GAP["per_task"]
        if r["set"] == "P2-10"), "task denies only on build-cython-ext")

    def slot(arm, task, host):
        return {"arm": arm, "task": task, "egress": {
            "agent_phase_denied_hosts": [{"host": host, "rows": 1}]
            if host else []}}
    few = [slot("a", "t%d" % (i % 4), "h") for i in range(10)]
    low = [slot("a", "t%d" % i, "h" if i < 8 else None) for i in range(10)]
    expect("rules", GA.internal_hosts(few)[0] == []
           and GA.internal_hosts(low)[0] == [], "thresholds")
    c = {x["id"]: x for x in GAP["causes"]}
    net = c["agent_network_restriction"]
    flag = [m for m in net["measures"] if m["name"].startswith("network")]
    expect("rules", len(flag) == 2 and all(
        m["state"] == GE.NO_ENTRY and "value_ppm" not in m
        and "post_hoc{p4c_net_failure_flag}" in m["label"]
        and "outcome-correlated" in m["label"] for m in flag),
        "P4-C share typed and labelled")
    expect("rules", [r.get("state") for r in net["residual_gap"]][3:]
           == [GE.NO_ENTRY] * 2 and all("never an effect" in r["label"]
                                        for r in net["residual_gap"][:3]),
           "residuals")
    expect("rules", "PARTIALLY VERIFIED" in net["can_establish"], "F3")
    text = json.dumps(GAP, ensure_ascii=False)
    expect("rules", not re.search(r"116/370|\b(20\.9|18\.9|6\.4|3\.1) ?pp",
                                  text), "note 45 F3 figures not stated")
    r5c = json.loads((ROOT / GA.R5C).read_text())["slot_results"].values()
    neg = [r for r in r5c if r["rc"] == -15]
    fence = [r for r in neg if r["replicate"] > 2]
    census = {m["name"]: m for m in c["verifier_timeouts"]["measures"]}
    got = [m["count"] for n, m in census.items() if "rc -15" in n]
    expect("rules", got == [len(fence), len(neg) - len(fence)] == [15, 6]
           and all(r["wall_ms"] >= 3738000 and r["verifier"]["reward_file"]
                   in ("0", "1") for r in fence), "rc -15 census %s" % got)
    expect("rules", "--slot-deadline-s\", type=int, default=3738" in (
        ROOT / GA.DRIVER).read_text() and any(
            "3738 s slot deadline, the workspace still graded" in n
            for n in census), "the sentence against the driver")
    d = {x["id"]: x["text"] for x in GAP["disclosures"]}
    expect("rules", "pypi-server" in d["N-5"] and "no re-fold" in d["N-5"]
           and "exit 134" in d["N-2"], "disclosures")
    for t in GAP["time_limits"]:
        expect("rules", "measurement_difference" in t and "limit_hits"
               in t["hf"], t["pair"])
    ok("rules", "internal-deny rule, P4-C labels, rc -15 census, "
       "disclosures, time limits")


def leg_language():
    lang = gaplang.load(ROOT)
    for req, s in CASES["banned"] + CASES["required"]:
        errs = gaplang.errors([s], lang)
        expect("language", len(errs) >= 1 and req in errs[0], s)
        weak = copy.deepcopy(lang)  # mutation: the rule removed passes
        for k in ("banned", "required"):
            weak[k] = [e for e in weak[k] if e["requirement"] != req]
        expect("language", gaplang.errors([s], weak) == [], "rule for " + s)
    for s in CASES["allowed"]:
        expect("language", gaplang.errors([s], lang) == [], s)
    for doc in (EXT, EXTRACT, GAP, EXT2):
        expect("language", gaplang.errors(gaplang.strings(doc), lang) == [],
               doc["schema"])
    # the reworded cells pass every site list (REQ-LB-208, REQ-LA-004)
    lex = json.loads((ROOT / "scripts" / "claims-lexicon.json").read_text())
    pb = lex["plain_banned"]
    entries = [*pb["all"], *pb["surface"], *pb["external"],
               *pb["near_hf"]["phrases"], *lex["site_banned"],
               *lex["banned"]]
    for (i, col), (was, now) in HF2.REWORD.items():
        hits = [e for e in entries if _word_hits(e, now)]
        expect("language", not hits and any(_word_hits(e, was)
                                            for e in entries),
               "%d/%s: %r" % (i, col, hits))
    expect("language", EXT["effort_framing"] == "Neither source separates "
           "low from high effort on these tasks", "Q-L31 framing")
    ok("language", "%d rules with mutations; four records clean; the "
       "reworded cells pass every site list"
       % len(CASES["banned"] + CASES["required"]))


def leg_claims():
    """REQ-LA-210/211: dated notes and the claims-register rows."""
    reg = json.loads((ROOT / "scripts/claims/register.json").read_text())
    nr = [n for n in reg["nr"] if n["record"] == GA.OUT]
    expect("claims", len(nr) == 1 and "REQ-LA-210" in nr[0]["category"]
           and nr[0]["sha256"] == records.file_sha256(ROOT, GA.OUT)
           and nr[0]["never_headline"], "Pi caveat row")
    cl = [c for c in reg["claims"] if c["id"] == "CL-19"][0]
    # R8.21b: CL-19 pins the 2026-12-05 version (its /rows are unchanged)
    expect("claims", cl["sources"][0]["path"] == HF2.OUT
           and cl["sources"][0]["sha256"] == records.file_sha256(
               ROOT, HF2.OUT) and EXT2["rows"] == EXT["rows"]
           and "ext.p4c@2" in cl["templates"]
           and "ext.p4c@1" not in cl["templates"], "CL-19")
    note = (ROOT / GA.NOTES).read_text()
    expect("claims", "### N-2 " in note and "### N-5 " in note
           and "Deciding record:" in note, "dated notes")
    ok("claims", "NR row, CL-19 binding and dated notes N-2/N-5")


def leg_repository():
    """REQ-LE-013/LA-114: no HF per-trial rows under version control."""
    want = ",".join(("harness", "model", "effort", "benchmark", "task",
                     "attempt", "verdict"))
    out = subprocess.run(["git", "-C", str(ROOT), "grep", "-lI", "-e", want],
                         capture_output=True, text=True).stdout.split()
    names = subprocess.run(
        ["git", "-C", str(ROOT), "ls-files", "--", "*trials.csv*",
         "*-high.csv", "*-low.csv"], capture_output=True,
        text=True).stdout.split()
    expect("repository", not out and not names, "HF rows tracked: %s"
           % (out + names))
    text = json.dumps(EXT)
    expect("repository", "trial_id" not in text and "no licence ask" in text
           and "Joel Niklaus" in EXT["attribution"], "derived values only")
    # R8.37a (DF-R8.22b-1; invariant, no state branch): the external
    # records the committed config names are exactly the ones the external
    # unit's operative publication record pins — read from the committed
    # records, never from an overlay's add list, so it holds before and
    # after each landing commit (LP1 named three; LP2 replaces the gap
    # analysis with its 2026-12-22 version)
    from hhsite import publication
    cfg = (SITE / "config" / "inputs.json").read_text()
    recs = set(OUTS) | {GA2.OUT}
    named = {o for o in recs if o in cfg}
    head = publication.chain_heads(publication.load_dir(ROOT)[0]).get(
        "external")
    want = {i["path"] for i in head[1]["inputs"]} & recs if head else set()
    expect("repository", named == want and (not head or len(want) == 3),
           "site inputs %s == the external head's pins %s"
           % (sorted(named), sorted(want)))
    ok("repository", "no HF CSV rows tracked; the records are site inputs "
       "only as the external unit's operative publication record pins them")


def main():
    with tempfile.TemporaryDirectory(prefix="test-ext.") as tmp:
        leg_codec()
        leg_load_hook(tmp)
        leg_recompute()
        leg_v2()
        leg_version()
        leg_golden()
        leg_tamper(tmp)
        leg_states()
        leg_online()
        leg_extract(tmp)
        leg_rules()
        leg_language()
        leg_claims()
        leg_repository()
    print("test_external: %s" % ("FAIL %s" % sorted(set(fails)) if fails
                                 else "OK"))
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
