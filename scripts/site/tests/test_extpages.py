#!/usr/bin/env python3
"""test_extpages.py — R8.17 battery (launch spec §2.2 REQ-LA-110/112, §2.4
REQ-LA-230, §3.1 REQ-LB-012, §3.3 REQ-LB-217/231/232/233/235/237/249/250/
251, §3.4 REQ-LB-322/338/339; ADR-0471). Builds the committed inputs
(stage 0) in both profiles and the internal-only LP1 register overlay
(fixtures/overlay-lp1.json, the post-LP1 state), then:

  stage0      every F15 surface renders its typed absence; the public build
              cites no record outside its pinned inputs
  live        post-LP1: /external/ carries no absent block, its labels,
              the native-port statement, the diagnostic's pending line,
              the rc −15 split and the typed network share (no spec §2.3
              number)
  styling     the external sub-check passes the overlay pages and fails a
              connector, a stripped ext- class, a dropped "(external)" row,
              a cost axis and pass^3 beside pass^5 (and check-site files
              the connector under provenance)
  sign        chart (k) draws the record's values and sign, HH as a token
  order       per-task rows are byte order whatever the record order
  withheld    the two lexicon-refused matrix cells are withheld, the rest
              verbatim
  spend       chart (f) cites the rollup's cumulative_micros, totals and
              caps; no derivation in the new modules
  keys        the new site-data bodies are in the F19 shape; the renderer
              never reads a packet
  windows     no chart holds an HH-native row beside an original-harness
              row
  pipeline    eight stations, three gated, a 4 × 8 instance table of cited
              records or typed tokens
  markup      DF-R8.15-4: no escaped markup on any internal page; the
              kicker's lead words
  goldens     the figure and absence fragments byte-equal golden/r817/

`--update-goldens` rewrites golden/r817/ (review the diff). Exit 0 green.
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
ROOT = SITE.parent.parent
sys.path.insert(0, str(SITE))

from hhsite import derive, extpages, sitekeys, unitdata  # noqa: E402
from hhsite.charts import audit  # noqa: E402

OVERLAY = SITE / "fixtures" / "overlay-lp1.json"
GOLD = SITE / "golden" / "r817"
EXT = "docs/build/reports/2026-12-02-hf-external-reference.json"
fails = []


def ok(name, msg=""):
    print("test_extpages: ok [%s] %s" % (name, msg))


def fail(name, msg):
    fails.append(name)
    print("test_extpages: FAIL [%s] %s" % (name, msg), file=sys.stderr)


def report(name, bad, msg):
    (fail(name, "; ".join(str(b) for b in bad[:5])) if bad else
     ok(name, msg))


def build(out, *args):
    r = subprocess.run([sys.executable, str(SITE / "build.py"), "--out",
                        str(out), *args], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("build failed: %s" % r.stderr[-400:])
    return {str(p.relative_to(out)): p.read_text()
            for p in Path(out).rglob("*.html")}


def text(h):
    import html
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h)))


GAP = "docs/build/reports/2026-12-02-gap-analysis.json"


def is_ext(path):
    return {EXT: "ext", GAP: "gap"}.get(path)


def fig(h, fid):
    m = re.search(r'<figure class="fig[^"]*" id="%s">.*?</figure>' % fid, h,
                  re.S)
    return m.group(0) if m else ""


def leg_stage0(pages):
    bad = []
    for prof, t in pages.items():
        ext = t["external/index.html"]
        if 'class="absent"' not in ext or "hh-external-reference/1" not in \
                ext or "GATE-G43" not in ext:
            bad.append("%s /external/ is not its absent page" % prof)
        if prof == "public" and "publication gate pending" not in ext:
            bad.append("public /external/ not gate-pending")
        for rel, u in (("phase-2/index.html", "external"),
                       ("phase-4/index.html", "external"),
                       ("spend/index.html", "spend")):
            frag = re.search(r'data-unit="%s">(.*?)</section>' % u, t[rel],
                             re.S)
            if not frag or 'class="absent"' not in frag.group(1):
                bad.append("%s %s: %s fragment not absent" % (prof, rel, u))
        tasks = t["phase-2/fp/tasks/index.html"]
        if 'data-absent-inline="per-task grid"' not in tasks or \
                "hh-fp-w4-outcomes/1" not in tasks or 'class="absent"' in \
                tasks or 'data-unit="external"' in tasks:
            bad.append("%s: the grid's typed absence line is missing" % prof)
        sp = t["spend/index.html"]
        if "Partial: per-arm model spend only" not in sp or \
                "fig-cost-p2" not in sp:
            bad.append("%s /spend/: no partial per-arm cost" % prof)
        meth = t["method/index.html"]
        if meth.count("hh-fp-prereg/1") < 1 or "hh-p4-c-prereg/1" not in meth:
            bad.append("%s /method/: prereg cells not typed pending" % prof)
    pins = {e["path"] for e in json.loads(
        (SITE / "config" / "inputs.json").read_text())["inputs"]}
    batch1 = {e["path"] for e in json.loads(OVERLAY.read_text())["add"]}
    for rel, h in pages["public"].items():
        for p in set(re.findall(r'data-src="([^"#]+)#', h)) & batch1 - pins:
            bad.append("public %s cites unpinned %s" % (rel, p))
    report("stage0", bad, "both profiles: /external/, the panels, /spend/, "
           "the grid line and the prereg cells render typed absences; the "
           "public build cites no unpinned batch-1 record")


def leg_live(t):
    bad = []
    h = t["external/index.html"]
    own = re.sub(r'<section[^>]*data-unit=.*?</section>', "", h, flags=re.S)
    tx = text(h)
    if 'class="absent"' in own:
        bad.append("live /external/ carries an absent block")
    line = re.search(r'data-absent-inline="diagnostic">(.*?)</p>', h, re.S)
    if not line or not all(s in line.group(1) for s in (
            "pending{operator_spend_gate}", "hh-gap-dx-results/1",
            "GATE-G46", "not_yet_available")):
        bad.append("diagnostic pending line missing (REQ-LA-230)")
    lab = ("external reference — different serving setup, 3 attempts, HF's "
           "harness versions; not an HH measurement")
    for rel in ("external/index.html", "phase-2/fp/tasks/index.html"):
        tt = text(t[rel])
        if lab not in tt or "v0.1.12" not in tt or "2026-11-28" not in tt \
                or "Pi 1.2.0 vs HH 0.52.3" not in tt or "zai-org" not in tt \
                or "low/high" not in tt:
            bad.append("%s lacks the REQ-LA-110 label set" % rel)
    native = "HH-native port of mini-swe-agent, not the original, and its " \
        "agent had no network"
    if native not in text(fig(h, "fig-ext-p4-c-37")) or native not in text(
            t["phase-4/index.html"]):
        bad.append("P4-C figure or phase-4 panel lacks REQ-LA-112's "
                   "statement")
    if not re.search(r"3738 s slot deadline[^·]*?15 of 21", tx) or not \
            re.search(r"coordinator SIGTERM[^·]*?6 of 21", tx) or re.search(
                r"(?i)all 21[^.]*deadline", tx):
        bad.append("rc −15 is not split 15 deadline / 6 SIGTERM")
    if not re.search(r"network share: baseline vs HF mini-swe-agent high\s*:"
                     r"\s*unavailable\{manifest_entry_absent\}", tx):
        bad.append("P4-C network share not its typed unavailable state")
    # §2.3's P4-C shares and residuals (its 25.0 / 21.1 are the gaps the
    # record computes too, so they may appear)
    for n in ("20.9", "18.9", "6.4", "23.6", "3.1", "19.2", "10.3",
              "12.3"):
        if re.search(r"(?<![\d.])%s(?![\d])" % re.escape(n), tx):
            bad.append("/external/ shows spec §2.3 number %s" % n)
    report("live", bad, "post-LP1 /external/: no absent block, labels, "
           "native-port statement, pending diagnostic, rc −15 split, typed "
           "network share, no §2.3 number")


def leg_styling(t, tmp):
    bad = []
    for rel, h in t.items():
        bad.extend("%s: %s" % (rel, f) for f in audit.external(h, is_ext))
    h = t["external/index.html"]
    muts = {
        "connector": h.replace('<g class="ck-ext-row">', '<line class='
                               '"ck-conn" x1="1" y1="1" x2="2" y2="2"/><g '
                               'class="ck-ext-row">', 1),
        "ext class": h.replace('class="num ext-v"', 'class="num"', 1),
        "row label": h.replace('<g class="ck-ext-row">', '<g>', 1),
        "cost axis": h.replace('data-axis="rate"', 'data-axis="usd-log"', 1),
        "pass^5": h.replace('<h3>Success rate on phase 2',
                            '<h3>pass^5 beside pass_all3 · Success rate on '
                            'phase 2', 1),
        "step": h.replace('<g class="ck-ext-row">', '<path class="ck-step" '
                          'd="M1 1V2H3"/><g class="ck-ext-row">', 1),
        "hf sub-row": h.replace('<tr class="ext-row"><th scope="row" class='
                                '"name ext-v">', '<tr><th scope="row" class='
                                '"name">', 1).replace(" (external)</th>",
                                                      "</th>", 1)}
    for k, m in muts.items():
        if m == h or not audit.external(m, is_ext):
            bad.append("mutation %r passes the sub-check" % k)
    out = Path(tmp) / "mut"
    build(out, "--inputs-overlay", str(OVERLAY))
    (out / "external" / "index.html").write_text(muts["connector"])
    r = subprocess.run(["bash", str(ROOT / "scripts" / "check-site.sh"),
                        str(ROOT), str(out)], capture_output=True, text=True)
    if not re.search(r"FAIL \[provenance\].*connector", r.stderr):
        bad.append("check-site does not file the connector under "
                   "provenance")
    from hhsite import gaplang
    lang = gaplang.load(ROOT)
    if not gaplang.banned_errors(["HH pass^5 was 40% while all three "
                                  "attempts passed on 60%."], lang):
        bad.append("a pass^5 sentence beside HF's wording passes")
    report("styling", bad, "overlay pages clean; connector, step, ext- "
           "class, row label, HF sub-row, cost axis and pass^3/pass^5 "
           "mutations fail; check-site files the connector under "
           "provenance; the pass-k sentence rule covers the site's wording")


def body(sd_dir, name):
    return json.loads((Path(sd_dir) / name).read_text())["body"]


def leg_sign(x):
    bad = []
    spec = extpages.effort_spec(x)
    rec = json.loads((ROOT / EXT).read_text())["paired_differences"]
    drawn = [r for r in spec["rows"] if r.get("external")]
    for r in drawn:
        n = int(r["point"]["src"]["ptr"].split("/")[2])
        if r["point"]["v"] != rec[n]["diff_ppm"] or \
                r["point"]["src"]["ptr"] != "/paired_differences/%d/diff_ppm" \
                % n:
            bad.append("row %s is not the record's value" % r["name"])
    groups = [r["group"] for r in drawn if r.get("group")]
    if len(drawn) != len(rec) or any("high − low" not in g for g in groups):
        bad.append("not every recorded row drawn in the record's sign")
    hh = [r for r in spec["rows"] if not r.get("external")]
    if len(hh) != 1 or hh[0]["point"].get("state") != \
            "unavailable{recorded_low_minus_high}":
        bad.append("HH row is not the typed token")
    report("sign", bad, "%d HF rows as recorded (high − low), HH row "
           "unavailable{recorded_low_minus_high}" % len(drawn))


def leg_order(x):
    bad = []
    for set_id in ("P2-10", "P4-C-37"):
        want = extpages.per_task_table(x, set_id)
        rev = dict(x, per_task=list(reversed(x["per_task"])))
        if extpages.per_task_table(rev, set_id) != want:
            bad.append("%s row order follows the record order" % set_id)
        rows = re.findall(r'<th scope="row" class="name"><span[^>]*>([^<]+)',
                          want)
        if rows != sorted(rows):
            bad.append("%s rows not byte order" % set_id)
    report("order", bad, "per-task rows byte order, independent of record "
           "order (REQ-LB-226)")


def leg_withheld(x):
    html = extpages.method_matrix(x)
    held = re.findall(r'data-withheld="[^"#]+#([^"]+)"', html)
    bad = [] if held == ["/method_differences/1/hh_p2",
                         "/method_differences/13/hf"] else [
        "withheld cells %r" % held]
    verbatim = len(re.findall(r'data-src="%s#/method_differences/' % EXT,
                              html))
    # five cells per dimension plus the dimension again on its external
    # sub-row, less the two withheld
    if verbatim != 6 * len(x["method_differences"]) - 2:
        bad.append("%d verbatim cells" % verbatim)
    if extpages.lexicon_hits("for board ties") == [] or \
            extpages.lexicon_hits("5 replicate slots") == []:
        bad.append("lexicon_hits misses the refused forms")
    report("withheld", bad, "2 cells withheld{site_lexicon} naming their "
           "record pointers; %d verbatim" % verbatim)


def leg_spend(sd):
    bad = []
    ro = body(sd, "spend.json")["rollup"]
    spec = extpages.spend_spec(ro)
    rec = json.loads((ROOT / "docs/build/reports/spend/2026-11-30-spend-"
                      "summary.json").read_text())
    lines = [ln for r in rec["rounds"] for ln in r["lines"]]
    steps = [r for r in spec["rows"] if r.get("step")]
    if [r["point"]["v"] for r in steps] != \
            [ln["cumulative_micros"] for ln in lines] or not all(
                r["point"]["src"]["ptr"].endswith("/cumulative_micros")
                for r in steps):
        bad.append("steps are not the record's cumulative_micros")
    pt = [r for r in spec["rows"] if r["mono"] == "PT"][0]["extra"][0]
    if [o["v"] for o in pt[1:]] != [rec["totals"]["program"]["lo_micros"],
                                     rec["totals"]["program"]["hi_micros"]]:
        bad.append("program range is not the record's totals")
    caps = [r for r in spec["rows"] if r.get("point_mark") == "cap"]
    if not caps or any(not r["point"]["src"]["ptr"].endswith("/cap_micros")
                       for r in caps):
        bad.append("caps are not the record's envelope caps")
    viol = derive.audit_source([SITE / "hhsite" / "unitdata.py",
                                SITE / "hhsite" / "extpages.py"])
    bad.extend(viol)
    led = extpages.ledger_table(ro)
    for ln in ro["lines"]:  # one formatter: the ledger shows the chart's text
        want = sitekeys.PRESENTATIONS["usd"](ln["cumulative_micros"])
        if '%s#%s" data-sha="%s" data-fmt="usd">%s<' % (
                ln["cumulative_micros"]["src"]["path"],
                ln["cumulative_micros"]["src"]["ptr"],
                ln["cumulative_micros"]["src"]["sha256"], want) not in led:
            bad.append("ledger %s != chart %s" % (ln["id"]["text"], want))
    report("spend", bad, "%d steps at cumulative_micros, the program range "
           "and %d caps from the record; no derivation in unitdata/"
           "extpages" % (len(steps), len(caps)))


def leg_keys(sds):
    bad = []
    for sd in sds:
        for n in ("external.json", "phase2.json", "spend.json",
                  "method.json", "phase4.json"):
            bad.extend(sitekeys.shape_errors(n, body(sd, n))[:2])
    src = (SITE / "hhsite" / "extpages.py").read_text()
    for pat in (r"\.doc\b", r"\.resolve\(", r"\bfield\(",
                r"import packets|packets\."):
        if re.search(pat, src):
            bad.append("extpages reads a packet (%s)" % pat)
    report("keys", bad, "new site-data bodies in the F19 shape (stage 0 and "
           "post-LP1); extpages reads site-data only")


def leg_windows(t):
    """REQ-LB-251 over every figure of every page: no chart holds an
    HH-native row (HB, V1) beside an original-harness HH row."""
    bad, n = [], 0
    native, original = {"HB", "V1"}, {"MS", "CC", "PI"}
    for rel, h in t.items():
        for f in re.findall(r'<figure class="fig[^"]*" id="[^"]+">.*?'
                            r'</figure>', h, re.S):
            hh = {m for m, name in re.findall(
                r'<text class="mono"[^>]*>([A-Z0-9]{2})</text><text class='
                r'"ck-name"[^>]*>([^<]*)', f) if "(external)" not in name
                and "high − low" not in name}
            n += 1
            if hh & native and hh & original:
                bad.append("%s %s mixes %r" % (rel, f[:60], sorted(hh)))
    for fid in ("fig-gap-p2-10", "fig-gap-p4-c-37", "fig-ext-p2-10",
                "fig-ext-p4-c-37"):
        if not fig(t["external/index.html"], fid):
            bad.append("%s missing" % fid)
    report("windows", bad, "%d figures: none holds an HH-native row beside "
           "an original-harness row (REQ-LB-251)" % n)


def leg_gap_sign(x):
    """Chart (i)'s title names the record's sign: gap = HF − HH."""
    rec = json.loads((ROOT / EXT).read_text())["rows"]
    bad = []
    for g in x["gap"]["pairs"]:
        hh_arm, _vs = g["pair"]["text"].split(" vs ", 1)
        r = [r for r in rec if r["set"] == g["set"]["text"] and (
            r["harness"] == hh_arm and r["hh_arm_kind"] == "original" or
            r["hh_arm_kind"] == "native_port" and r["effort"] == (
                "high" if hh_arm == "baseline" else "low"))][0]
        if g["gap_ppm"]["v"] * (r["rate_ppm"] - r["hh_theta_ppm"]) < 0:
            bad.append("%s sign differs from HF − HH" % g["pair"]["text"])
    titles = re.findall(r"Gap on [^,]*, ([a-zA-Z]+ minus [A-Z]+)",
                        extpages.fig_gap(x, {"sha256": "", "schema": "",
                                             "date": "", "href": None}, ""))
    if set(titles) != {"external minus HH"} or len(titles) < 2:
        bad.append("gap titles %r" % titles)
    report("gap-sign", bad, "every pair's gap has the sign of HF − HH; both "
           "gap figures say 'external minus HH'")


def leg_pipeline(t):
    bad = []
    h = t["method/index.html"]
    f = re.search(r'<figure class="fig" id="fig-pipeline">.*?</figure>', h,
                  re.S)
    f = f.group(0) if f else ""
    if f.count('<li class="station') != 8 or f.count("station gated") != 3:
        bad.append("not eight stations with three gated")
    rows = re.findall(r"<tr><th scope=\"row\">(phase-\d)</th>(.*?)</tr>", f)
    if [r[0] for r in rows] != ["phase-1", "phase-2", "phase-3", "phase-4"]:
        bad.append("instance rows %r" % [r[0] for r in rows])
    comp = json.loads((ROOT / "docs/build/reports/2026-11-28-fp-p4c-"
                       "confirmation-completion.json").read_text())
    p4 = dict(rows).get("phase-4", "")
    if "%s#/recorded_at" % "fp-p4c-confirmation-completion.json" in p4 or \
            ">%s<" % comp["recorded_at"] in p4:
        bad.append("phase-4 fold dated by the packet's inherited field")
    for ph, cells in rows:
        tds = re.findall(r"<td>(.*?)</td>", cells)
        if len(tds) != 8 or any("data-src" not in c and "absent-token"
                                not in c for c in tds):
            bad.append("%s cells not cited or typed" % ph)
    report("pipeline", bad, "8 stations (3 gated); 4 × 8 instance cells, "
           "each a cited record member or a typed token")


def leg_markup(t):
    bad = []
    for rel, h in t.items():
        if re.search(r"&lt;/?(span|b|svg|a|code|i|em|strong)\b", h):
            bad.append("%s carries escaped markup" % rel)
    for n in (2, 3):
        k = re.search(r'<p class="page-kicker">(.*?)</p>',
                      t["phase-%d/index.html" % n], re.S)
        if not k or "current publication record, recorded <span" not in \
                k.group(1) or re.search(r"published\s*<span", k.group(1)):
            bad.append("phase-%d kicker lead words" % n)
    if "phase-2/pilot/index.html" not in t:
        bad.append("internal pilot page not rendered")
    report("markup", bad, "no escaped markup on %d internal pages (pilot and "
           "quote included); kickers say 'current publication record, "
           "recorded'" % len(t))


GOLDENS = (("external/index.html", "fig-ext-p2-10"),
           ("external/index.html", "fig-ext-p4-c-37"),
           ("external/index.html", "fig-ext-effort"),
           ("external/index.html", "fig-gap-p2-10"),
           ("external/index.html", "fig-gap-p4-c-37"),
           ("external/index.html", "fig-gap-shares"),
           ("spend/index.html", "fig-spend-steps"),
           ("method/index.html", "fig-pipeline"))


def fragments(live, stage0):
    out = {"%s.html" % fid: fig(live[rel], fid) for rel, fid in GOLDENS}
    out["pipeline-stage0.html"] = fig(stage0["method/index.html"],
                                      "fig-pipeline")
    for name, h, key in (
            ("diagnostic-pending.html", live["external/index.html"],
             "diagnostic"),
            ("grid-absent.html", stage0["phase-2/fp/tasks/index.html"],
             "per-task grid")):
        m = re.search(r'<p class="small absence-line" data-absent-inline='
                      r'"%s">.*?</p>' % key, h, re.S)
        out[name] = m.group(0) if m else ""
    m = re.search(r"<main.*?</main>", stage0["external/index.html"], re.S)
    out["external-absent.html"] = m.group(0) if m else ""
    return out


BLOB = re.compile(r"/blob/[0-9a-f]{7,40}/")


def leg_goldens(live, stage0, update):
    """Fragments compare with the source commit of their receipt links
    normalized — a golden pins the render, not the commit it ran at."""
    bad = []
    frags = fragments(live, stage0)
    for svg in re.findall(r"<svg class=\"ck .*?</svg>",
                          frags["fig-spend-steps.html"], re.S):
        if not -1 < svg.find('class="ck-step"') < svg.find('class="num"'):
            bad.append("fig-spend-steps: the step is not drawn beneath "
                       "its row labels (R8.18)")
    for name, frag in sorted(frags.items()):
        frag = BLOB.sub("/blob/<commit>/", frag)
        f = GOLD / name
        if not frag:
            bad.append("%s: fragment not found" % name)
        elif update:
            GOLD.mkdir(parents=True, exist_ok=True)
            f.write_text(frag + "\n")
        elif not f.is_file() or f.read_text() != frag + "\n":
            bad.append("%s drifted" % name)
    report("goldens", bad, "%d fragments byte-equal golden/r817/"
           % len(GOLDENS))


def main(argv):
    if argv not in ([], ["--update-goldens"]):
        print("usage: test_extpages.py [--update-goldens]", file=sys.stderr)
        return 2
    with tempfile.TemporaryDirectory(prefix="hh-r817.") as tmp:
        stage0 = {p: build(Path(tmp) / p, "--profile", p)
                  for p in ("internal", "public")}
        live = build(Path(tmp) / "ov", "--inputs-overlay", str(OVERLAY))
        sd = Path(tmp) / "sd"
        subprocess.run([sys.executable, str(SITE / "build.py"),
                        "--inputs-overlay", str(OVERLAY), "--emit",
                        "--site-data", str(sd)], check=True,
                       capture_output=True)
        leg_goldens(live, stage0["public"], bool(argv))
        if argv:
            return 0
        x = body(sd, "external.json")
        leg_stage0(stage0)
        leg_live(live)
        leg_styling(live, tmp)
        leg_sign(x)
        leg_order(x)
        leg_withheld(x)
        leg_spend(sd)
        leg_keys([sd, ROOT / "docs" / "results" / "site-data"])
        leg_windows(live)
        leg_gap_sign(x)
        leg_pipeline(live)
        leg_markup(stage0["internal"])
    if fails:
        print("test_extpages: FAIL — %s" % ", ".join(fails), file=sys.stderr)
        return 1
    print("test_extpages: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
