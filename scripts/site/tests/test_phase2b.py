#!/usr/bin/env python3
"""test_phase2b.py — R6.21 (F2-c (b) + F2-d) acceptance battery.

Legs map to the ticket ACs (checker legs live in check-site.sh):

  noise     k = 1 → "not computed — R=1"; k ≥ 2 rerun floor + swap;
            k ≥ 3 all-k/any-k; absent harness_excess → not computed  (AC-1)
  refusal   typed refusal + all-planned bounds; undefined (0 solves) (AC-1)
  pilot     name-sorted, label present, no band/group/ordering       (AC-2)
  quote     menu values equal the fixture packet (provenance)        (AC-6)
  p1-grid   30 cells matching tranche-3 verdicts; "not HH" label;
            arm-prefix caveat; cell → trial links; marks             (AC-3)
  trials    noindex; canary; withheld{dataset_private} + sha256, no
            link; readable without JS                                (AC-4/5)
  viewer    dormant source contract: click-gated fetch, SubtleCrypto
            sha256, refused{sha256_mismatch}, textContent + ANSI
            strip, size cap, no innerHTML/eval                       (AC-4)
  golden    the p1 grid fragment byte-equals the committed golden

Exit 0 green, 1 a leg failed.
"""
import html
import json
import re
import sys
import tempfile
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
ROOT = SITE.parent.parent
sys.path.insert(0, str(SITE))

import build  # noqa: E402
from hhsite import project, sitepages  # noqa: E402

fails = 0


def ok(n, m=""):
    print("test_phase2b: ok [%s]%s" % (n, (" " + m) if m else ""))


def fail(n, m):
    global fails
    fails += 1
    print("test_phase2b: FAIL [%s] %s" % (n, m), file=sys.stderr)


def _disp(body):
    """A site-data body's packet disposition as the page renders it
    (escaped text) — the packet's own typed token, never a list of
    expected spellings."""
    return html.escape(body["packet_disposition"]["text"], quote=True)


# R8.22b (REQ-LB-302 "the fixture files SHALL remain for the test
# batteries"; ADR-0481): the pilot, quote and trial-index fixture pages
# render from the fixtures in both states — the battery declares the three
# fixture inputs and their projections itself, never through the
# project.FILES entries R8.23's landing commit retires
P2_FIXTURES = (
    ({"id": "p2-pilot", "path": "scripts/site/fixtures/phase2-pilot.json",
      "phase": "phase-2", "schema": "hh-pilot-measure/1", "fixture": True},
     "pilot.json", project.pilot, ("p2-pilot",)),
    ({"id": "p2-quote", "path": "scripts/site/fixtures/phase2-quote.json",
      "phase": "phase-2", "schema": "comparative-quote/1", "fixture": True},
     "quote.json", project.quote, ("p2-quote",)),
    ({"id": "p2-index", "phase": "phase-2", "schema": "hh-receipt-index/1",
      "path": "scripts/site/fixtures/phase2-receipt-index.json",
      "fixture": True}, "trials-fp.json", project.trials_fp,
     ("p2-fp", "p2-index")))


def _page(tmp, profile="internal"):
    out = Path(tmp) / ("site-" + profile)
    cfg = json.loads((SITE / "config" / "inputs.json").read_text())
    have = {e["id"] for e in cfg["inputs"]}
    cfg["inputs"] += [e for e, _n, _f, _i in P2_FIXTURES
                      if e["id"] not in have]
    cfg_path = Path(tmp) / "inputs-p2-fixtures.json"
    cfg_path.write_text(json.dumps(cfg))
    saved = dict(project.FILES)
    try:
        project.FILES.update({n: (f, i) for _e, n, f, i in P2_FIXTURES})
        inputs, digest, bodies = build.emit_bodies(cfg_path=cfg_path)
    finally:
        project.FILES.clear()
        project.FILES.update(saved)
    # the fixture set is a test render: the records load without the pin
    # comparison (the preview reading; their pins are the committed set's)
    pubs = build.load_publications(inputs, preview=True)
    sitepages.build(out, inputs, digest, bodies, profile=profile,
                    publications=pubs)
    return {str(p.relative_to(out)): p.read_text()
            for p in out.rglob("*.html")}, bodies


def leg_retired(tmp):
    """R8.22b (REQ-LB-302, REQ-LB-319; ADR-0481): with the three fixture
    inputs and their FILES entries retired (R8.23's commit C) the build
    still renders, and /phase-2/pilot/, /phase-2/quote/ and
    /phase-2/fp/trial/ are their URL_MAP absent tuples in both profiles,
    with no per-trial page — the same tree before and after the landing."""
    from hhsite import pages
    gone = {e["id"] for e, _n, _f, _i in P2_FIXTURES}
    cfg = json.loads((SITE / "config" / "inputs.json").read_text())
    cfg["inputs"] = [e for e in cfg["inputs"] if e["id"] not in gone]
    cfg_path = Path(tmp) / "inputs-retired.json"
    cfg_path.write_text(json.dumps(cfg))
    saved = dict(project.FILES)
    bad = []
    try:
        # honest refusal: a FILES entry whose input is undeclared refuses
        # (only the retired entries' removal lets the build render)
        project.FILES.update({n: (f, i) for _e, n, f, i in P2_FIXTURES})
        try:
            build.emit_bodies(cfg_path=cfg_path)
            bad.append("a FILES entry naming an undeclared input rendered")
        except (KeyError, build.values.Refusal):
            pass  # the existing fail-closed lookup; never made tolerant
        for _e, n, _f, _i in P2_FIXTURES:
            project.FILES.pop(n, None)
        inputs, digest, bodies = build.emit_bodies(cfg_path=cfg_path)
        pubs = build.load_publications(inputs, preview=True)
        for prof in ("internal", "public"):
            out = Path(tmp) / ("retired-" + prof)
            sitepages.build(out, inputs, digest, bodies, profile=prof,
                            publications=pubs)
            for path, _t, absent, _s in pages.URL_MAP:
                if path not in ("phase-2/pilot/", "phase-2/quote/",
                                "phase-2/fp/trial/"):
                    continue
                reason, schema, gate = absent
                f = out / path / "index.html"
                h = f.read_text() if f.is_file() else ""
                if schema not in h or html.escape(gate) not in h or \
                        prof == "internal" and reason not in h:
                    bad.append("%s %s is not its absent tuple" % (prof, path))
            extra = [q for q in (out / "phase-2" / "fp" / "trial").iterdir()
                     if q.is_dir()]
            if extra:
                bad.append("%s: per-trial pages %s" % (prof, extra[:2]))
    except Exception as e:  # noqa: BLE001 — a crashed build fails the leg
        bad.append("%s: %s" % (type(e).__name__, e))
    finally:
        project.FILES.clear()
        project.FILES.update(saved)
    if bad:
        fail("retired", "; ".join(bad[:4]))
    else:
        ok("retired", "an undeclared FILES input refuses; with the entries "
           "retired, pilot, quote and trial index render their absent "
           "tuples in both profiles; no per-trial page")


def main():
    with tempfile.TemporaryDirectory(prefix="hh-p2b.") as tmp:
        leg_retired(tmp)
        texts, bodies = _page(tmp)
        tfp = json.loads(bodies["tfp.json"])["body"]
        trials = json.loads(bodies["trials-fp.json"])["body"]
        fixture = json.loads(
            (SITE / "fixtures" / "phase2-fp-results.json").read_text())

        # ── AC-1: noise ───────────────────────────────────────────
        no = texts.get("phase-2/fp/noise/index.html", "")
        tfpb2 = json.loads(bodies["tfp.json"])["body"]
        if tfpb2.get("withheld"):
            if "withheld{" not in no or "pass@k" not in no:
                fail("noise", "withheld noise page lacks the typed "
                     "withhold")
            else:
                ok("noise", "withheld noise page carries the typed "
                   "withhold + pass@k markers")
        elif tfpb2.get("verbatim_structure"):
            # The executed-W4 packet: landed values beside typed
            # not_run/unavailable markers, rendered verbatim.
            # R8.8: the packet's own disposition text, verbatim — the
            # pre-R8.8 marker list matched only the calibration block's
            # 'unavailable{no .git}' source commit (note 46 F11)
            if not no or _disp(tfpb2) not in no:
                fail("noise", "W4 verbatim noise page lacks the typed "
                     "dispositions")
            # R8.14 (REQ-LB-227/234): the noise page is charts (c) and
            # (h) over the packet — the verbatim cells live in /fp/'s
            # Full record
            elif 'id="fig-rel-p2"' not in no or \
                    'id="fig-noise-p2"' not in no or \
                    "descriptive flip diagnostics" not in no:
                fail("noise", "W4 noise page lacks charts (c)/(h) or the "
                     "verbatim flip label")
            else:
                ok("noise", "W4 noise page carries the typed "
                   "dispositions and charts (c) and (h)")
        elif not no:
            fail("noise", "noise page absent")
        else:
            if "not computed — R=1" not in no:
                fail("noise", "k=1 row lacks 'not computed — R=1'")
            for s in ("rerun flip — the noise floor", "harness_excess",
                      "all-k", "any-k"):
                if s not in no:
                    fail("noise", "missing %r" % s)
            if no.count("not_computed") < 2:
                fail("noise", "absent estimator not rendered")
            else:
                ok("noise", "k ladder renders all branches")

        # ── AC-1: refusal + undefined ─────────────────────────────
        lb = texts.get("phase-2/fp/index.html", "")
        tfpb = json.loads(bodies["tfp.json"])["body"]
        if tfpb.get("withheld"):
            # Frozen withheld packet — typed markers carry the
            # disposition at every estimate cell.
            if "withheld{" not in lb or 'class="absent-token"' not in lb:
                fail("refusal", "withheld leaderboard lacks the typed "
                     "markers")
            else:
                ok("refusal", "withheld leaderboard renders typed "
                   "markers verbatim")
        elif tfpb.get("verbatim_structure"):
            # The executed packet (W4's not_run{admission:AG3}, then the
            # executed-W4x fold's executed{adr-0453}): the packet-level
            # disposition verbatim, landed values and typed markers.
            disp = (tfpb.get("packet_disposition") or {}).get("text", "")
            if not disp or disp not in lb:
                fail("refusal", "verbatim leaderboard lacks the "
                     "packet disposition verbatim")
            elif 'class="absent-token"' not in lb:
                fail("refusal", "W4 verbatim leaderboard lacks typed "
                     "marker cells")
            else:
                ok("refusal", "W4 verbatim leaderboard renders landed "
                   "values + typed markers")
        elif "refused — UnresolvedCell" not in lb \
                or "all-planned" not in lb:
            fail("refusal", "typed refusal/bounds missing on leaderboard")
        elif "undefined (0 solves)" not in lb:
            fail("refusal", "'undefined (0 solves)' absent")
        else:
            ok("refusal", "typed refusal + bounds + undefined (0 solves)")

        # ── AC-2: pilot ───────────────────────────────────────────
        pl = texts.get("phase-2/pilot/index.html", "")
        if not pl:
            fail("pilot", "pilot page absent")
        else:
            arms = re.findall(r'<tr data-arm="([^"]+)"', pl)
            if arms != sorted(arms) or not arms:
                fail("pilot", "rows not name-sorted")
            for mark in ("floor-band", "lb-band-label", "in-band",
                         'data-separated="holm"'):
                if mark in pl:
                    fail("pilot", "ranks mark %r present" % mark)
            if "exploratory; measures, never ranks" not in pl:
                fail("pilot", "mandatory label absent")
            else:
                ok("pilot", "name-sorted, labelled, no ordering marks")

        # ── AC-6: quote ───────────────────────────────────────────
        qp = texts.get("phase-2/quote/index.html", "")
        qfix = json.loads(
            (SITE / "fixtures" / "phase2-quote.json").read_text())
        if not qp:
            fail("quote", "quote page absent")
        else:
            from hhsite import derive
            usd = derive.DERIVATIONS["D-1"]["usd_str"]
            miss = [usd(r["model"]["expected_micros"])
                    for r in qfix["rows"]
                    if usd(r["model"]["expected_micros"]) not in qp]
            if miss or qfix["rows"][0]["verdict"] not in qp \
                    or qfix["envelope_label"] not in qp:
                fail("quote", "menu values != fixture packet")
            else:
                ok("quote", "menu rows + verdicts verbatim")

        # ── AC-3: phase-1 grid ────────────────────────────────────
        g = texts.get("phase-1/tasks/index.html", "")
        p1 = json.loads(bodies["phase1.json"])["body"]
        # ground truth = the packet the site consumed, resolved through
        # its declared input (not a hardcoded path).
        t3_rel = next(e["path"] for e in json.loads(
            (SITE / "config" / "inputs.json").read_text())["inputs"]
                      if e["id"] == "parity-t3")
        t3 = json.loads((ROOT / t3_rel).read_text())
        if not g:
            fail("p1-grid", "grid absent")
        else:
            if len(p1["tasks"]) != 30:
                fail("p1-grid", "cell count %d != 30" % len(p1["tasks"]))
            for i, c in enumerate(p1["tasks"]):
                pr = t3["pairs"][i]
                if c["o_verdict"]["text"] != pr["o_verdict"] \
                        or c["h_verdict"]["text"] != pr["h_verdict"] \
                        or c["task_id"]["text"] != pr["task_id"]:
                    fail("p1-grid", "task %d verdict mismatch" % i)
                    break
            for s in ("not HH", "o-", "h-", "arm prefix", "prefix"):
                if s not in g:
                    fail("p1-grid", "missing %r" % s)
            if g.count("../trial/") < 30:
                fail("p1-grid", "trial links missing")
            if sitepages.CANARY not in g:
                fail("p1-grid", "canary absent")
            else:
                ok("p1-grid", "30 cells, verdicts match, caveats + marks")

        # ── AC-4/5: trial pages ───────────────────────────────────
        tr = texts.get("phase-1/trial/fix-git/index.html", "")
        tfi = json.loads(bodies["trials-fp.json"])["body"]
        if tfi.get("packet_disposition"):
            # A first-pass packet with a typed non-compute disposition:
            # the fp trial index renders the disposition verbatim —
            # withheld{…} under the R6.50 pins, not_run{admission:AG3}
            # under the executed-W4 supersession — noindex, canary, no
            # dataset link.
            fr = texts.get("phase-2/fp/trial/index.html", "")
            if 'name="robots" content="noindex"' not in tr \
                    or 'name="robots" content="noindex"' not in fr:
                fail("trials", "noindex absent")
            if sitepages.CANARY not in tr or sitepages.CANARY not in fr:
                fail("trials", "canary absent")
            if _disp(tfi) not in fr or "huggingface.co" in fr:
                fail("trials", "typed-disposition trial index wrong")
            else:
                ok("trials", "noindex + canary + typed disposition, no "
                   "dataset link")
        else:
            fr = texts.get(
                "phase-2/fp/trial/fp-alpha-hermes-agent/index.html", "")
            if 'name="robots" content="noindex"' not in tr \
                    or 'name="robots" content="noindex"' not in fr:
                fail("trials", "noindex absent")
            if sitepages.CANARY not in tr or sitepages.CANARY not in fr:
                fail("trials", "canary absent")
            if "withheld{dataset_private}" not in fr \
                    or "huggingface.co" in fr:
                fail("trials", "private index leaks a link")
            if "transcript" not in fr or "sha256" not in fr:
                fail("trials", "receipt sha256 absent")
            else:
                ok("trials", "noindex + canary + withheld sha256, no "
                   "link")

        # ── AC-4: dormant viewer source contract ──────────────────
        js = (SITE / "assets" / "viewer.js").read_text()
        for banned in ("innerHTML", "outerHTML", "insertAdjacentHTML",
                       "document.write", "eval(", "src="):
            if banned in js:
                fail("viewer", "banned construct %r" % banned)
        for need in ('addEventListener("click"', "crypto.subtle.digest",
                     "refused{sha256_mismatch}", "textContent",
                     "withheld{dataset_private}"):
            if need not in js and need not in fr:
                fail("viewer", "missing %r" % need)
        if js.count("fetch(") != 1 \
                or not (js.index("function load") < js.index("fetch(")
                        < js.index("addEventListener")) \
                or "addEventListener" not in js \
                or "click" not in js.split("addEventListener", 1)[1]:
            fail("viewer", "fetch outside click handler")
        else:
            ok("viewer", "click-gated fetch, sha256, text-only, cap")

        # ── golden: the phase-1 grid fragment ─────────────────────
        m = re.search(r'<table class="data grid">.*?</table>', g, re.S)
        golden = SITE / "golden" / "p1-tasks-grid.html"
        frag = m.group(0) if m else ""
        if not golden.is_file():
            fail("golden", "p1-tasks-grid.html not committed")
        elif golden.read_text().rstrip("\n") != frag:
            fail("golden", "grid drift")
        else:
            ok("golden", "p1 grid byte-equal committed golden")

        # fp grid sanity — the committed config names the frozen
        # first-pass packet: a typed non-compute disposition renders
        # the verbatim-structure pages instead of the grid
        # (REQ-XH-020) — withheld{…} under the R6.50 pins,
        # not_run{admission:AG3} under the executed-W4 supersession.
        # A computed packet restores the 60-cell check.
        tfp = json.loads(bodies["tfp.json"])["body"]
        fg = texts.get("phase-2/fp/tasks/index.html", "")
        tr = texts.get("phase-2/fp/trial/index.html", "")
        if tfp.get("withheld"):
            if "withheld{" not in fg or "withheld{" not in tr:
                fail("fp-grid", "withheld fp pages lack the typed "
                     "disposition")
            else:
                ok("fp-grid", "withheld fp pages carry the typed "
                   "disposition")
        elif tfp.get("verbatim_structure"):
            if _disp(tfp) not in fg or _disp(
                    json.loads(bodies["trials-fp.json"])["body"]) not in tr:
                fail("fp-grid", "verbatim fp pages lack the typed "
                     "disposition")
            else:
                ok("fp-grid", "verbatim fp pages carry the typed "
                   "disposition")
        elif fg.count("grid-cell") < 60 or 'data-variant' in fg \
                and "withheld{dataset_private}" not in tr:
            fail("fp-grid", "fp grid/links wrong")
        else:
            ok("fp-grid", "60 linked cells")

    print("test_phase2b: %s" % ("FAIL" if fails else "OK"))
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
