#!/usr/bin/env python3
"""test_units.py — R8.9 battery: publication units, unit gating, the
inputs overlay, the manifest literals and the declared reference links
(launch spec §3.4; note 49 F1, F7, F14, F19).

Legs:
  url-map    REQ-LH-021: /external/ (unit `external`) is labelled
             "External reference" in the navigation and its heading
  units      REQ-LB-311: unit liveness — declared input set, plus a unit
             record in public; the changelog/archive render unit records
  pages      REQ-LB-312: /phase-2/, /phase-4/ (external panel) and
             /spend/ (rollup) carry data-unit fragments; both states
             (absent ↔ live) in both profiles; /external/ renders only
             when live (public: only with a record)
  labels     REQ-LB-340: a live external surface carries A2's label —
             the renderer's copy equals the claims lexicon's
  overlay    REQ-LB-320: the three refusals; an overlay preview carries
             the INTERNAL PREVIEW marker that the public scan refuses;
             a previewed input-set change renders without the pin
             refusal a committed change hits (F1)
  manifest   REQ-LB-329: site_files derives from FILES; no publication-
             state literal in the projection or the committed file
  origins    REQ-LB-337/021: reference_links validate; a declared link
             passes and an undeclared dataset-host URL fails the public
             scan; dataset_origins stays empty
Exit 0 green, 1 a leg failed.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
ROOT = SITE.parent.parent
sys.path.insert(0, str(SITE))

import build  # noqa: E402
from hhsite import origins, pages, project, publication, sitepages  # noqa: E402
from hhsite.values import Refusal  # noqa: E402

fails = 0


def ok(name, msg=""):
    print("test_units: ok [%s]%s" % (name, (" " + msg) if msg else ""))


def fail(name, msg):
    global fails
    fails += 1
    print("test_units: FAIL [%s] %s" % (name, msg), file=sys.stderr)


def expect(name, cond, msg):
    (ok if cond else fail)(name, msg)


# R8.22b (ADR-0481): a unit bound to an input no config declares is not
# live — the units' stage 0 in either landing state
UNDECLARED = {"no-such-input"}


def render(tmp, tag, profile="internal", live_ids=None, extra_pubs=()):
    """Build the site; ``live_ids`` rebinds both units' input sets to
    declared ids (a unit made live by its declared inputs; UNDECLARED
    keeps it off), ``extra_pubs`` appends synthetic unit records to the
    committed ones. A rebound build carries no committed unit record, so
    each leg means the same tree before and after the LP1 landing."""
    saved = dict(sitepages.UNIT_INPUT_SETS)
    try:
        if live_ids is not None:
            for u in sitepages.UNIT_INPUT_SETS:
                sitepages.UNIT_INPUT_SETS[u] = frozenset(live_ids)
        inputs, digest, bodies = build.emit_bodies()
        pubs = [r for r in build.load_publications(inputs)
                if live_ids is None or r[1]["phase"] not in saved] + \
            list(extra_pubs)
        out = Path(tmp) / tag
        sitepages.build(out, inputs, digest, bodies, profile=profile,
                        publications=pubs)
    finally:
        sitepages.UNIT_INPUT_SETS.clear()
        sitepages.UNIT_INPUT_SETS.update(saved)
    return {str(p.relative_to(out)): p.read_text()
            for p in out.rglob("*.html")}


def frags(html):
    return [(m.group(1), m.group(2))
            for m in sitepages.UNIT_FRAGMENT_RE.finditer(html)]


def unit_record(unit):
    return ("docs/results/publication/%s-2026-12-02.json" % unit,
            {"phase": unit, "recorded_at": "2026-12-02",
             "gate_row": "370 GATE-G43 (370_GATE-G43__lp1-publication.md)",
             "inputs": [{"path": "docs/build/reports/x.json",
                         "sha256": "0" * 64}]})


def leg_url_map(tmp):
    entry = [e for e in pages.URL_MAP if e[0] == "external/"]
    expect("url-map", len(entry) == 1 and entry[0][1] == "External reference"
           and entry[0][3] == "external" and entry[0][2][1:] ==
           ("hh-external-reference/1", "GATE-G43"),
           "URL_MAP external/ → 'External reference', unit external, "
           "awaits hh-external-reference/1 at GATE-G43")
    expect("url-map", ("External reference", "external/") in pages.NAV,
           "navigation labels /external/ 'External reference'")
    for profile in ("internal", "public"):
        t = render(tmp, "u-" + profile, profile)
        h = t.get("external/index.html", "")
        expect("url-map", '<h1 class="display-2">External reference</h1>'
               in h and '>External reference</a>' in t["index.html"],
               "%s: /external/ heading and nav link" % profile)


def leg_units():
    class I:  # a declared input
        def __init__(self, i):
            self.id = i
    ins = [I("ext-hf-ref"), I("gap-extract"), I("gap-analysis"),
           I("spend-summary")]
    expect("units", sitepages.units_live(ins, [], False) ==
           {"external": True, "spend": True},
           "internal: a unit whose input set is declared renders live")
    expect("units", sitepages.units_live(ins[:2], [], False) ==
           {"external": False, "spend": False},
           "internal: a partial input set is not live")
    expect("units", sitepages.units_live(ins, [], True) ==
           {"external": False, "spend": False},
           "public: no unit record → not live")
    expect("units", sitepages.units_live(ins, [unit_record("external")],
                                         True)["external"],
           "public: the unit record → live")
    expect("units", set(publication.UNITS) == set(sitepages.UNIT_INPUT_SETS)
           and all(u in publication.PHASES for u in publication.UNITS),
           "validator units == renderer units")
    entries, _sup = sitepages.changelog_entries([unit_record("spend")])
    expect("units", "spend published 2026-12-02" in entries[0],
           "changelog renders a unit record by its unit name")


def leg_pages(tmp):
    for profile in ("internal", "public"):
        t = render(tmp, "p0-" + profile, profile, live_ids=UNDECLARED)
        for rel, unit in (("phase-2/index.html", "external"),
                          ("phase-4/index.html", "external"),
                          ("spend/index.html", "spend")):
            fs = frags(t.get(rel, ""))
            want = sitepages.PUB_ABSENT if profile == "public" \
                else "not_yet_available"
            expect("pages", len(fs) == 1 and fs[0][0] == unit
                   and 'class="absent"' in fs[0][1] and want in fs[0][1],
                   "%s %s: one data-unit=%s fragment, absent (%s)"
                   % (profile, rel, unit, want))
        expect("pages", 'class="absent"' in t["external/index.html"],
               "%s: /external/ absent while not live" % profile)
    # live: the units' input sets declared (p2-fp stands in), internal
    t = render(tmp, "p1-internal", "internal", live_ids={"p2-fp"})
    for rel, unit in (("phase-2/index.html", "external"),
                      ("phase-4/index.html", "external"),
                      ("spend/index.html", "spend")):
        fs = frags(t[rel])
        expect("pages", len(fs) == 1 and fs[0][0] == unit
               and 'class="absent"' not in fs[0][1],
               "internal live %s: the %s fragment renders" % (rel, unit))
    expect("pages", 'class="absent"' not in t["external/index.html"]
           and sitepages.ESC(sitepages.EXTERNAL_LABEL)
           in t["external/index.html"],
           "internal live: /external/ renders with A2's label")
    # public: declared inputs alone never publish a unit — a record does
    t = render(tmp, "p1-public", "public", live_ids={"p2-fp"})
    expect("pages", sitepages.PUB_ABSENT in t["external/index.html"]
           and all('class="absent"' in f[1]
                   for f in frags(t["phase-2/index.html"])),
           "public, no unit record: /external/ and the panel gate-pending")
    t = render(tmp, "p2-public", "public", live_ids={"p2-fp"},
               extra_pubs=[unit_record("external")])
    h = t["external/index.html"]
    expect("pages", 'class="absent"' not in h
           and "external-2026-12-02.json" in h
           and not any('class="absent"' in f[1] for f in
                       frags(t["phase-4/index.html"]) if f[0] == "external"),
           "public with an external record: /external/ and the panels live")
    expect("pages", any('class="absent"' in f[1] for f in
                        frags(t["spend/index.html"])),
           "public with only an external record: the spend rollup stays "
           "gate-pending")


def leg_labels():
    lex = json.loads((ROOT / "scripts" / "claims-lexicon.json").read_text())
    ent = [e for e in lex["site_required"]["entries"]
           if e["name"] == "external_reference"]
    expect("labels", len(ent) == 1
           and ent[0]["label"] == sitepages.EXTERNAL_LABEL
           and ent[0]["pages"] == ["external/"]
           and ent[0]["units"] == ["external"],
           "lexicon external_reference == A2's label (REQ-LA-110); binds "
           "/external/ and every live external fragment")


def run_build(*args):
    r = subprocess.run([sys.executable, str(SITE / "build.py"), *args],
                       capture_output=True, text=True, cwd=str(ROOT))
    return r.returncode, r.stderr


def leg_overlay(tmp):
    ov = Path(tmp) / "overlay.json"
    spend_rel = "docs/build/reports/spend/2026-11-30-spend-summary.json"
    # R8.22b (ADR-0481): before the landing commit the overlay previews the
    # spend input added; once LP1 has declared it (packets.plan_state) the
    # preview starts from the derived pre-state — the input removed, then
    # added — so the previewed change is the same either way
    from hhsite import packets
    pre = {"remove": ["spend-summary"]} \
        if packets.plan_state(ROOT) == packets.LANDED else {}
    ov.write_text(json.dumps(dict({
        "schema": "hh-site-inputs-overlay/1",
        "add": [{"id": "spend-summary", "path": spend_rel,
                 "phase": "spend", "schema": "hh-spend-summary/1"}]},
        **pre)))
    rc, err = run_build("--inputs-overlay", str(ov), "--out",
                        str(Path(tmp) / "ov-pub"), "--profile", "public")
    expect("overlay", rc == 2 and "--profile public" in err,
           "refused with --profile public (rc %d)" % rc)
    rc, err = run_build("--inputs-overlay", str(ov), "--emit")
    expect("overlay", rc == 2 and "committed site-data" in err,
           "refused with --emit into the committed directory (rc %d)" % rc)
    rc, err = run_build("--inputs-overlay", str(ov), "--emit",
                        "--site-data", "docs/results/site-data/")
    expect("overlay", rc == 2, "refused with --emit spelled as the "
           "committed directory (rc %d)" % rc)
    rc, err = run_build("--inputs-overlay", str(ov), "--emit",
                        "--site-data", "docs/results/site-data/preview")
    expect("overlay", rc == 2 and "committed site-data" in err,
           "refused with --emit inside the committed directory (rc %d)" % rc)
    for out_dir in ("docs/results/site-data", "docs/results"):
        rc, err = run_build("--inputs-overlay", str(ov), "--out", out_dir)
        expect("overlay", rc == 2 and "--out" in err,
               "refused with --out %s (at/above the committed directory; "
               "rc %d)" % (out_dir, rc))
    rc, err = run_build("--inputs-overlay", str(ov), "--check")
    expect("overlay", rc == 2 and "--check" in err,
           "refused with --check (rc %d)" % rc)
    out = Path(tmp) / "ov-int"
    rc, err = run_build("--inputs-overlay", str(ov), "--out", str(out))
    expect("overlay", rc == 0, "internal preview builds (rc %d %s)"
           % (rc, err.strip()[-200:]))
    htmls = {str(p.relative_to(out)): p.read_text()
             for p in out.rglob("*.html")} if out.is_dir() else {}
    marked = [r for r, h in htmls.items() if sitepages.PREVIEW_MARK not in h]
    expect("overlay", htmls and not marked,
           "every preview page carries the INTERNAL PREVIEW marker "
           "(%d pages)" % len(htmls))
    try:
        sitepages._public_scan(htmls.get("index.html", ""), "index.html")
        fail("overlay", "the public scan accepted a preview page")
    except Refusal:
        ok("overlay", "the public scan refuses the preview marker")
    fs = frags(htmls.get("spend/index.html", ""))
    expect("overlay", fs and 'class="absent"' not in fs[0][1],
           "the previewed spend input renders the spend fragment live")
    sd = Path(tmp) / "ov-sd"
    rc, _err = run_build("--inputs-overlay", str(ov), "--emit",
                         "--site-data", str(sd))
    expect("overlay", rc == 0 and (sd / build.PREVIEW_FILE).is_file()
           and sitepages.PREVIEW_MARK in (sd / build.PREVIEW_FILE).read_text(),
           "an overlay --emit to a scratch dir carries the marker file")
    try:
        sitepages.build(Path(tmp) / "x", *build.emit_bodies(),
                        profile="public", preview="p")
        fail("overlay", "renderer accepted a public preview")
    except Refusal:
        ok("overlay", "the renderer refuses a public preview")
    bad = Path(tmp) / "bad.json"
    for doc, why in (({"schema": "x"}, "schema"),
                     ({"schema": "hh-site-inputs-overlay/1", "drop": []},
                      "unknown member"),
                     ({"schema": "hh-site-inputs-overlay/1",
                       "remove": ["no-such-id"]}, "unknown id"),
                     ({"schema": "hh-site-inputs-overlay/1",
                       "add": [{"id": "p2-fp"}]}, "existing id")):
        bad.write_text(json.dumps(doc))
        rc, err = run_build("--inputs-overlay", str(bad), "--out",
                            str(Path(tmp) / "bad"))
        expect("overlay", rc == 2 and why in err,
               "malformed overlay refused: %s" % why)
    # F1: the same kind of input-set change through a config the records
    # do not pin refuses even the internal build (the head pin check) —
    # the overlay is the preview. An extra phase-1 input no projection
    # consumes projects fine, so only the pin refusal can stop it.
    cfg = json.loads((SITE / "config" / "inputs.json").read_text())
    cfg["inputs"].append({
        "id": "spend-probe", "phase": "phase-1",
        "path": "docs/build/reports/spend/2026-11-30-spend-summary.json",
        "schema": "hh-spend-summary/1"})
    cp = Path(tmp) / "inputs-changed.json"
    cp.write_text(json.dumps(cfg))
    inputs = build.emit_bodies(cfg_path=cp)[0]
    try:
        build.load_publications(inputs)
        fail("overlay", "a changed committed input set did not refuse")
    except Refusal as e:
        expect("overlay", "does not pin the current input set" in e.reason,
               "a committed input-set change refuses on the pin check (F1)")
    expect("overlay", len(build.load_publications(inputs, preview=True)) > 0,
           "the same input set loads the records under a preview")


def leg_manifest():
    want = sorted(set(project.FILES) | {"changelog.json", "manifest.json"})
    expect("manifest", project.site_files() == want,
           "site_files derives from FILES (%d files)" % len(want))
    saved = dict(project.FILES)
    try:
        project.FILES["zz-probe.json"] = saved["spend.json"]
        expect("manifest", "zz-probe.json" in project.site_files(),
               "a new FILES entry reaches site_files (no literal list)")
    finally:
        project.FILES.clear()
        project.FILES.update(saved)
    body = json.loads((ROOT / "docs/results/site-data/manifest.json")
                      .read_text())["body"]
    text = json.dumps(body)
    expect("manifest", "phases" not in body and "hh-site-publication"
           not in text and "published" not in text
           and body["site_files"] == want,
           "committed manifest.json: no publication-state literal; "
           "site_files == FILES-derived")


def leg_origins():
    doc = origins.load(ROOT)
    expect("origins", origins.validate(doc) == [] and
           doc["dataset_origins"] == [] and doc["reference_links"],
           "origins.json valid: reference_links declared, dataset_origins "
           "empty")
    for mut, why in ((dict(doc, dataset_origins=["https://huggingface.co"]),
                      "dataset_origins must stay empty"),
                     (dict(doc, reference_links=["http://huggingface.co/x"]),
                      "not an https URL prefix"),
                     (dict(doc, reference_links=["https://example.org/x"]),
                      "not on a declared dataset host")):
        errs = origins.validate(mut)
        expect("origins", any(why in e for e in errs),
               "mutation refused: %s" % why)
    page = ('<main><a href="%s">board</a></main>'
            % doc["reference_links"][0])
    try:
        sitepages._public_scan(page, "x", doc)
        ok("origins", "a declared reference link passes the public scan")
    except Refusal as e:
        fail("origins", "declared link refused: %s" % e)
    for u in ("https://huggingface.co/datasets/SteveVitali/other",
              "https://huggingface.co/spaces/joelniklaus/harness-leaderboardX",
              "huggingface.co/x",
              "https://huggingface.co/spaces/joelniklaus/harness-leaderboard"
              "/../../datasets/SteveVitali/private-x",
              "https://huggingface.co/spaces/joelniklaus/harness-leaderboard"
              "/%2e%2e/x",
              "huggingface.co/datasets/other/x?u=https://huggingface.co/"
              "spaces/joelniklaus/harness-leaderboard",
              "https://a.huggingface.co/spaces/joelniklaus/"
              "harness-leaderboard",
              "https://hf.co/datasets/SteveVitali/private"):
        try:
            sitepages._public_scan('<p>%s</p>' % u, "x", doc)
            fail("origins", "undeclared %s accepted" % u)
        except Refusal:
            ok("origins", "undeclared %s refused" % u)


def main():
    if len(sys.argv) > 1:
        print("test_units: usage: test_units.py", file=sys.stderr)
        return 2
    with tempfile.TemporaryDirectory(prefix="hh-units.") as tmp:
        leg_url_map(tmp)
        leg_units()
        leg_pages(tmp)
        leg_labels()
        leg_overlay(tmp)
        leg_manifest()
        leg_origins()
    print("test_units: %s" % ("FAIL" if fails else "OK"))
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
