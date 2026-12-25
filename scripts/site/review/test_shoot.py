#!/usr/bin/env python3
"""test_shoot.py — R8.18 battery for the review tool (REQ-LB-246/247).

Pure legs (no browser): Chrome discovery and the ``skipped(chrome_absent)``
exit, the A9 budgets parse, the A10 console filter, the profile plan, the
profiles' builds (R9.3: internal-profile mode builds, DF-R8.29-2), the
rubric (F19 baselines; = 2 on the last five), the verdict, the record
(``hh-site-review/1`` through ``records.validate``) and the ≤ 4 PNG rule.
The fixture leg (``self_test``; also ``shoot.py self-test``) drives Chrome
over ``fixtures/clean.html`` — every criterion holds at 390/768/1440 ×
light/dark × collapsed/expanded, the 390 layout is a true 390 (F2) and
each chart is an image named title + desc in Chrome's accessibility tree
— and ``fixtures/defects.html``, where every criterion the probe owns
fails. Runs outside CI (the tool is not a CI dependency); without Chrome
the fixture leg prints ``skipped(chrome_absent)``, never a pass.
Exit 0 green, 1 a leg failed.
"""
import contextlib
import copy
import io
import os
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

import shoot  # noqa: E402
from hhsite import records  # noqa: E402
from hhsite.values import Refusal  # noqa: E402

fails = 0


def expect(name, cond, msg):
    global fails
    if cond:
        print("test_shoot: ok [%s] %s" % (name, msg))
    else:
        fails += 1
        print("test_shoot: FAIL [%s] %s" % (name, msg), file=sys.stderr)


def refused(fn, *a):
    try:
        fn(*a)
    except Refusal:
        return True
    return False


def scores(**over):
    rows = [{"dimension": d, "score": 2, "basis": "fixture"}
            for d, _, _, _ in shoot.RUBRIC]
    for n, s in over.items():
        rows[int(n[1:])]["score"] = s
    return {"scorer": "test", "rows": rows}


def leg_chrome():
    old = os.environ.get("HH_CHROME")
    os.environ["HH_CHROME"] = "/nonexistent/chrome"
    try:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = shoot.main(["self-test"])
        expect("chrome", shoot.find_chrome() is None and rc == 3 and
               "skipped(chrome_absent)" in out.getvalue(),
               "no browser → skipped(chrome_absent), exit 3, never a pass")
    finally:
        if old is None:
            del os.environ["HH_CHROME"]
        else:
            os.environ["HH_CHROME"] = old


def leg_budgets():
    ok = ["check-site: ok   [budgets] page class / CSS / JS inside budgets",
          "check-site: OK — 21 leg(s) green"]
    v, pages, site = shoot.parse_budgets(ok)
    expect("a9", v.startswith("OK") and not pages and not site,
           "a green budgets leg yields no A9 finding")
    bad = ["check-site: FAIL [budgets] a/index.html: page class over budget "
           "(70000 gz > 61440)", "check-site: FAIL [budgets] site JS 9 > 1",
           "check-site: FAIL — 1 leg(s) failed"]
    v, pages, site = shoot.parse_budgets(bad)
    expect("a9", pages == {"a/index.html": [
        "page class over budget (70000 gz > 61440)"]} and
        site == ["site JS 9 > 1"] and v.startswith("FAIL"),
        "a page finding binds to its page, a site finding to every page")
    v, _, _ = shoot.parse_budgets(ok[:1] + [
        "check-site: OK — 21 leg(s) green [working tree /home/u/r, "
        "public profile]"])
    expect("a9", v == "OK — 21 leg(s) green [reviewed tree, public profile]",
           "the verdict line records no local path")
    _, _, site = shoot.parse_budgets(["check-site: OK"])
    expect("a9", site == ["check-site printed no budgets leg"],
           "a missing budgets leg is a finding, not a pass")


def leg_console():
    ev = [{"method": "Log.entryAdded", "params": {"entry": {
        "text": "Refused to execute inline script because it violates the "
                "following Content Security Policy directive"}}},
          {"method": "Runtime.consoleAPICalled", "params": {"args": [
              {"value": "unrelated"}]}}]
    expect("a10", len(shoot.csp_messages(ev)) == 1 and
           not shoot.csp_messages(ev[1:]),
           "only Content Security Policy messages count")


def leg_plan():
    with tempfile.TemporaryDirectory() as t:
        a, b = Path(t) / "public", Path(t) / "internal"
        for d, x in ((a, "same"), (b, "same")):
            (d / "p").mkdir(parents=True)
            (d / "index.html").write_text(x)
            (d / "p" / "index.html").write_text(d.name)
        got = shoot.plan({"public": a, "internal": b})
    expect("plan", got == [("public", "index.html"),
                           ("public", "p/index.html"),
                           ("internal", "p/index.html")],
           "every public page; a later profile only where bytes differ")
    expect("plan", shoot.shot_id("public", "index.html", 390, "dark",
                                 "expanded") == "public:/@390/dark/expanded",
           "shot ids name profile, page, width, theme and state")


def leg_profiles():
    """R9.3 (DF-R8.29-2): ``shoot`` without ``--at-deploy`` builds every
    profile it reviews — the retired overlay preview refused at build."""
    with tempfile.TemporaryDirectory() as t:
        got = []
        for prof in shoot.PROFILES:
            try:
                shoot.build(prof, Path(t) / prof)
                got.append(prof if (Path(t) / prof / "index.html").is_file()
                           else "%s (no index)" % prof)
            except Refusal as e:
                got.append("%s refused: %s" % (prof, e.reason[:120]))
    expect("profiles", got == list(shoot.PROFILES) == ["public", "internal"],
           "internal-profile mode builds every profile it reviews (%s)"
           % ", ".join(got))


def leg_rubric():
    rows, ok = shoot.rubric_rows(scores())
    expect("rubric", ok and len(rows) == 14, "all twos pass")
    _, ok = shoot.rubric_rows(scores(r2=1))
    expect("rubric", ok, "separation at the HF baseline (1) passes")
    _, ok = shoot.rubric_rows(scores(r0=1))
    expect("rubric", not ok, "below an HF baseline of 2 fails")
    _, ok = shoot.rubric_rows(scores(r9=1))
    expect("rubric", not ok, "phone layout below 2 fails (last five = 2)")
    _, ok = shoot.rubric_rows(scores(r13=1))
    expect("rubric", not ok, "accessibility below 2 fails")
    bad = scores()
    bad["rows"] = bad["rows"][1:]
    expect("rubric", refused(shoot.rubric_rows, bad),
           "a missing dimension refuses")
    bad = scores()
    bad["rows"][3]["basis"] = " "
    expect("rubric", refused(shoot.rubric_rows, bad), "a score needs a basis")


def run_doc():
    """A whole one-page run: the page's 12 shots (shots[0] is 390/light/
    collapsed)."""
    shots = [{"id": shoot.shot_id("public", "index.html", w, t, st),
              "fail": {}, "png": "%d-%s-%s.png" % (w, t, st),
              "m": {"a5_min": 5.1, "a7_min": 12.4}, "png_sha256": "0" * 64,
              "size": [w, 900], "page_h": 900}
             for w in shoot.WIDTHS for t in shoot.THEMES
             for st in shoot.STATES]
    return {"browser": "Chrome/0", "started_at": "2026-01-01T00:00:00Z",
            "finished_at": "2026-01-01T00:01:00Z", "partial": False,
            "check_site": {"public": "OK"}, "trees": {"public": "1" * 64},
            "pages": {"public": 1}, "shots": shots,
            "reflow": [{"id": "public:/@320/light/collapsed", "fail": {}}]}


def leg_record():
    out = shoot.OUT_DIR_REL + "/2026-01-01-review.json"
    rec = shoot.make_record(run_doc(), scores(), [run_doc()["shots"][0]["id"]],
                            "a" * 40, out)
    short = copy.deepcopy(rec)
    del short["shots"][5]
    expect("record", any("12" in e for e in records.validate(short)),
           "a page missing one of its 12 shots refuses")
    expect("record", records.validate(rec) == [] and rec["verdict"] ==
           "green" and rec["pngs"][0]["sha256"] == "0" * 64,
           "a green run validates through hh-site-review/1")
    run = run_doc()
    run["shots"][0]["fail"] = {"A5": ["p 3.1"]}
    rec = shoot.make_record(run, scores(r9=1), [], "a" * 40, out)
    expect("record", rec["verdict"] == "red{A5,rubric}" and
           records.validate(rec) == [],
           "a failing shot or rubric is red, named, and still a record")
    lie = copy.deepcopy(rec)
    lie["verdict"] = "green"
    expect("record", any("verdict" in e for e in records.validate(lie)),
           "the codec refuses green over a failing shot")
    expect("record", refused(shoot.make_record, run_doc(), scores(),
                             ["x"] * 5, "a" * 40, out),
           "more than four PNGs (Q-L40) or an unknown shot refuses")
    for over, why, msg in (
            ({"site_clean": False}, "clean checkout",
             "shots of a dirty or other commit never become a record"),
            ({"commit": "b" * 40, "site_clean": True}, "clean checkout",
             "shots of another commit never become a record"),
            ({"partial": True, "site_clean": True}, "part of the site",
             "a --page/--profile run never becomes the review")):
        with tempfile.TemporaryDirectory() as t:
            run = run_doc()
            run.update(dict({"commit": "a" * 40}, **over))
            (Path(t) / "run.json").write_text(shoot.json.dumps(run))
            (Path(t) / "r.json").write_text(shoot.json.dumps(scores()))
            err = io.StringIO()
            with contextlib.redirect_stdout(io.StringIO()), \
                    contextlib.redirect_stderr(err):
                rc = shoot.main(["record", "--work", t, "--rubric",
                                 str(Path(t) / "r.json")])
        expect("record", rc == 2 and why in err.getvalue(),
               "%s (exit 2)" % msg)
    # R8.29 (S-8 run 2; ADR-0487): a deployment run is numbered, names its
    # verified deploy record, and its public tree is the deployed tree
    expect("record", refused(shoot.make_record, run_doc(), scores(), [],
                             "a" * 40, out, 2),
           "run 2 without a deploy record refuses")
    run = run_doc()
    run["deploy_verify"] = {"commit": "a" * 40, "verdict": "verified",
                            "path": "docs/build/reports/site/x.json",
                            "sha256": "d" * 64, "tree_sha256": "1" * 64,
                            "fetched_at": "2026-01-01T00:00:00Z"}
    rec = shoot.make_record(run, scores(), [], "a" * 40, out, 2)
    expect("record", rec["run"] == 2 and rec["deploy_verify"] ==
           run["deploy_verify"] and records.validate(rec) == [],
           "a deployment run 2 validates through hh-site-review/1")
    run["deploy_verify"]["tree_sha256"] = "2" * 64
    rec = shoot.make_record(run, scores(), [], "a" * 40, out, 2)
    expect("record", any("deploy_verify" in e for e in records.validate(rec)),
           "a deploy record of another tree refuses")
    with tempfile.TemporaryDirectory() as t:
        (Path(t) / "d.json").write_text(shoot.json.dumps(
            {"schema": "hh-site-deploy-verify/1", "mode": "local",
             "verdict": "verified"}))
        expect("record", refused(shoot.read_deploy, str(Path(t) / "d.json")),
               "--at-deploy refuses a record that is not a verified deploy")


def self_test(exe):
    """The fixture leg: real Chrome over the two fixture pages."""
    with tempfile.TemporaryDirectory(prefix="hh-review-st.") as work:
        run = shoot.run_shots(
            exe, {"fixture": HERE / "fixtures"}, work,
            only=("clean.html", "defects.html"),
            weigh=lambda p, t: ("n/a — fixture", {}, []),
            served={"assets": shoot.SITE / "assets"}, log=lambda *a: None)
        clean = [s for s in run["shots"] if "/clean.html@" in s["id"]]
        bad = [s for s in run["shots"] if "/defects.html@" in s["id"]]
        expect("fixture", len(clean) == len(bad) == 12,
               "12 shots per page (3 widths × 2 themes × 2 states)")
        expect("fixture", all(not s["fail"] for s in clean),
               "clean: every criterion holds on every shot %s"
               % [(s["id"], s["fail"]) for s in clean if s["fail"]][:2])
        expect("fixture", all(s["size"][0] == int(s["id"].split("@")[1]
                                                  .split("/")[0])
                              for s in clean + bad),
               "each PNG is exactly the review width (390 is a true 390)")
        expect("fixture", all(s["m"].get("ax_charts") == 2 for s in clean),
               "clean: each visible chart (the figure's, the mini's) is an "
               "image named title + desc in Chrome's accessibility tree")
        expect("fixture", all(s["m"].get("keys") == 1 for s in clean) and
               all(any("legend key" in x for x in s["fail"].get("A7", []))
                   for s in bad), "a legend key drawing outside its viewBox "
               "fails A7; a fitted key holds (DF-R8.13-2, rendered)")
        def found(key, needle, width=None):
            return any(needle in x for s in bad for x in s["fail"].get(key, [])
                       if width is None or "@%d/" % width in s["id"])
        expect("fixture", all((
            found("A5", "A5 faded"), found("A7", "A7 needle"),
            found("A2", "A2 clipped"),
            found("A8", "heatmap region"),
            found("A12", "lacks awaits schema, gate"),
            found("L", "pipeline", 390), found("L", "pipeline", 1440),
            found("L", "strip"), found("L", "span-6", 1440))),
            "defects: opacity, needle-figure type, the heatmap region, "
            "exact absent labels and the pipeline/strip/span-6 legs each fail")
        got = set().union(*(s["fail"] for s in bad))
        want = {"A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8", "A10",
                "A11", "A12", "L"}
        expect("fixture", want <= got,
               "defects: every probe criterion fails (missing %s)"
               % sorted(want - got))
        rf = {}
        for s in run["reflow"]:
            rf.setdefault(s["id"].split(":")[1].split("@")[0],
                          set()).update(s["fail"])
        expect("fixture", not rf["/clean.html"] and "A1" in
               rf["/defects.html"], "320 px reflow: clean holds, "
               "defects overflows")
    return 1 if fails else 0


def main():
    leg_chrome()
    leg_budgets()
    leg_console()
    leg_plan()
    leg_profiles()
    leg_rubric()
    leg_record()
    exe = shoot.find_chrome()
    if exe is None:
        print("test_shoot: fixture leg skipped(chrome_absent)")
    else:
        self_test(exe)
    print("test_shoot: %s" % ("%d failure(s)" % fails if fails
                              else "all legs green"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
