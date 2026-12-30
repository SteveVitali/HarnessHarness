#!/usr/bin/env python3
"""test_extpages.py — R8.17 battery (launch spec §2.2 REQ-LA-110/112, §2.4
REQ-LA-230, §3.1 REQ-LB-012, §3.3 REQ-LB-217/231/232/233/235/237/249/250/
251, §3.4 REQ-LB-322/338/339; ADR-0471). Builds stage 0′ (the site without
any launch batch) in both profiles, the post-LP1 state and the post-LP2
state — each derived from the committed config and the committed plans
(``packets.plan_config``; R8.37a, DF-R8.22b-1), so every leg reads the same
tree before and after each landing commit — then:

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
  sign        chart (k) draws the record's values in its one sign and the
              HH row from the P4-C packet's own contrast (credible
              interval) in that sign; a mismatched sign is a typed token;
              a negated value in the site's source is refused (R8.21b)
  order       per-task rows are byte order whatever the record order
  withheld    with the 2026-12-05 record every matrix cell is verbatim; the
              probe still withholds a cell carrying a refused form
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
  goldens     the figure and absence fragments (post-LP1 and stage 0′)
              byte-equal golden/r817/
  lp2         post-LP2: the diagnostic from its frozen record, the spend
              page's Round 8
  correction  R9.17: that state with the Round-9 overlay's inputs: the
              frozen headline, then the post hoc correction and its basis,
              cited; no other member of either correction record emitted
  gap-labels  R9.3 (REQ-LA-215): /external/ lists the gap record's labels in
              record order, cited — the operator-archive disclosure among
              them

`--update-goldens` rewrites golden/r817/ and removes a golden no fragment
produces (review the diff). Exit 0 green.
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

from hhsite import (derive, extpages, packets, sitekeys,  # noqa: E402
                    unitdata)
from hhsite.charts import audit  # noqa: E402
from hhsite.components import ESC  # noqa: E402

LP1_REL, LP2_REL = packets.LANDING_PLANS[:2]
GOLD = SITE / "golden" / "r817"
# the overlay's external record (R8.21b: the 2026-12-05 version, low − high)
EXT = "docs/build/reports/2026-12-05-hf-external-reference.json"
EXT_PRIOR = "docs/build/reports/2026-12-02-hf-external-reference.json"
COMPLETION = ("docs/build/reports/2026-11-28-fp-p4c-confirmation-"
              "completion.json")
fails = []


def ok(name, msg=""):
    print("test_extpages: ok [%s] %s" % (name, msg))


def fail(name, msg):
    fails.append(name)
    print("test_extpages: FAIL [%s] %s" % (name, msg), file=sys.stderr)


def report(name, bad, msg):
    (fail(name, "; ".join(str(b) for b in bad[:5])) if bad else
     ok(name, msg))


BATCHES = packets.landing_batches(ROOT)


def _plans(rels):
    return [p for r, p, _o in BATCHES if r in rels]


def site_build(out, cfg, records, profile):
    """Pages and site-data bodies of ``cfg`` with ``records`` as the
    publication set — the generator's own emit and render (no wall clock,
    the same bytes from any tree that derives the same state)."""
    import build as B
    from hhsite import sitepages
    out = Path(out)
    cfg_path = out.parent / ("%s-inputs.json" % out.name)
    cfg_path.write_text(json.dumps(cfg))
    inputs, digest, bodies = B.emit_bodies(cfg_path=cfg_path)
    sitepages.build(out, inputs, digest, bodies, profile=profile,
                    publications=records)
    return ({str(p.relative_to(out)): p.read_text()
             for p in out.rglob("*.html")}, bodies)


def state_build(out, plan_rel, profile="internal"):
    """A committed batch's post-state (R8.37a): its landing commit's config
    derived from the committed config and plans — applied while pending,
    a later batch undone once landed — and the records less every later
    batch's landing paths. The same tree before and after each landing."""
    from hhsite import publication
    rels = [r for r, _p, _o in BATCHES]
    later = rels[rels.index(plan_rel) + 1:]
    return site_build(out, packets.plan_config(ROOT, plan_rel, post=True),
                      publication.records_without(
                          publication.load_dir(ROOT)[0], _plans(later)),
                      profile)


def stage0_build(out, profile):
    """Stage 0′ — the site without any launch batch, the same tree at every
    commit: the committed config less every id a batch adds, the committed
    records less every batch's landing paths."""
    from hhsite import publication
    adds = {e["id"] for _r, _p, ov in BATCHES for e in ov.get("add", ())}
    cfg = json.loads((SITE / "config" / "inputs.json").read_text())
    cfg["inputs"] = [e for e in cfg["inputs"] if e["id"] not in adds]
    recs = publication.records_without(publication.load_dir(ROOT)[0],
                                       [p for _r, p, _o in BATCHES])
    return site_build(out, cfg, recs, profile)[0]


def write_bodies(sd, bodies):
    Path(sd).mkdir(parents=True, exist_ok=True)
    for name, text in bodies.items():
        (Path(sd) / name).write_text(text)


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
    batched = {e["path"] for _r, _p, ov in BATCHES
               for e in list(ov.get("add", ())) + list(ov.get("replace", ()))}
    for rel, h in pages["public"].items():
        for p in set(re.findall(r'data-src="([^"#]+)#', h)) & batched - pins:
            bad.append("public %s cites unpinned %s" % (rel, p))
    report("stage0", bad, "both profiles: /external/, the panels, /spend/, "
           "the grid line and the prereg cells render typed absences; the "
           "public build cites no unpinned launch-batch record")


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
    state_build(out, LP1_REL)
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


def _inputs(ext=EXT):
    """The external record and the two HH packets as site inputs."""
    cfg = {e["id"]: e for e in json.loads((SITE / "config" / "inputs.json")
                                          .read_text())["inputs"]}
    ref = packets.Input({"id": "ext-hf-ref", "path": ext, "phase":
                         "external", "schema": "hh-external-reference/1"},
                        ROOT)
    hh = {i.path: i for i in (packets.Input(cfg[k], ROOT) for k in (
        "p2-fp", "p4c-confirm-completion"))}
    return ref, hh


def _with(inp, ptr, val):
    """A copy of an input whose document differs at one pointer."""
    import copy
    out = copy.copy(inp)
    out.doc = copy.deepcopy(inp.doc)
    *path, leaf = ptr.strip("/").split("/")
    node = out.doc
    for t in path:
        node = node[int(t)] if isinstance(node, list) else node[t]
    node[int(leaf) if isinstance(node, list) else leaf] = val
    return out


def leg_sign(x, live):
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
    if len(drawn) != len(rec) or len(groups) != 2 or any(
            "low − high" not in g for g in groups):
        bad.append("not every recorded row drawn in the record's sign")
    # the HH row: the packet's own contrast and credible interval, by
    # pointer and value (never a negated or recomputed number)
    pkt = json.loads((ROOT / COMPLETION).read_text())["estimand"]["contrast"]
    m = pkt["members"][0]
    hh = [r for r in spec["rows"] if not r.get("external")]
    base = "/estimand/contrast/members/0/"
    if len(hh) != 1 or pkt["direction"] != "test_minus_control" or [
            (o.get("v"), o.get("src", {}).get("path"),
             o.get("src", {}).get("ptr")) for o in (
                 hh[0]["point"], hh[0].get("low", {}),
                 hh[0].get("high", {}))] != [
            (m["delta_ppm"], COMPLETION, base + "delta_ppm"),
            *((m["fm_interval"][k + "_ppm"], COMPLETION,
               base + "fm_interval/%s_ppm" % k) for k in ("lo", "hi"))]:
        bad.append("HH row is not the packet's V1 − baseline contrast and "
                   "credible interval")
    if hh and (hh[0].get("kind") != "int-open" or "low − high" not in
               hh[0]["name"] or x["hh_effort"]["kind"]["text"] != "credible"):
        bad.append("HH row not in the HH register with its credible "
                   "interval")
    f = fig(live["external/index.html"], "fig-ext-effort")
    if "Effort difference by harness (low − high)" not in f or \
            "HH credible interval, the pre-registered target" not in f or \
            'data-src="%s#%sdelta_ppm"' % (COMPLETION, base) not in f or \
            "unavailable{" in f:
        bad.append("the overlay build's chart (k) is not one low − high "
                   "sign with the HH credible interval drawn")
    # mismatched sign: the 2026-12-02 record (high − low), a packet whose
    # direction or arms differ, a mixed record — each a typed token
    ref, pk = _inputs()
    old, _pk = _inputs(EXT_PRIOR)
    cmp = list(pk)[[p.id for p in pk.values()].index(
        "p4c-confirm-completion")]
    cases = {
        "2026-12-02 record": (old, pk, "unavailable{recorded_low_minus_"
                              "high}"),
        "control_minus_test": (ref, dict(pk, **{cmp: _with(
            pk[cmp], "/estimand/contrast/direction", "control_minus_test")}),
            "unavailable{hh_sign_unrecorded}"),
        "control arm V1": (ref, dict(pk, **{cmp: _with(
            pk[cmp], "/estimand/contrast/control_arm", "V1")}),
            "unavailable{hh_sign_unrecorded}"),
        "test arm baseline, control V1": (ref, dict(pk, **{cmp: _with(_with(
            pk[cmp], "/estimand/contrast/control_arm", "V1"),
            "/estimand/contrast/members/0/member", "baseline")}),
            "unavailable{recorded_high_minus_low}"),
        "both high − low": (old, dict(pk, **{cmp: _with(_with(
            pk[cmp], "/estimand/contrast/control_arm", "V1"),
            "/estimand/contrast/members/0/member", "baseline")}),
            "unavailable{recorded_high_minus_low}"),
        "bootstrap kind": (ref, dict(pk, **{cmp: _with(
            pk[cmp], "/estimand/contrast/members/0/fm_interval/kind",
            "task_bootstrap")}), "unavailable{hh_interval_absent}"),
        "level absent": (ref, dict(pk, **{cmp: _with(
            pk[cmp], "/estimand/contrast/members/0/fm_interval",
            {"kind": "credible", "lo_ppm": 1, "hi_ppm": 2})}),
            "unavailable{hh_interval_absent}"),
        "unpinned packet": (ref, {}, "unavailable{hh_contrast_not_pinned}")}
    for name, (r, p, want) in cases.items():
        got = unitdata.hh_effort(r, p)
        if got.get("point", {}).get("state") != want or set(got) != {
                "point"}:
            bad.append("%s: HH row %r, not %s" % (name, got, want))
        row = extpages.effort_spec(dict(x, hh_effort=got))["rows"][-1]
        if "low" in row or row["point"].get("state") != want:
            bad.append("%s: chart (k) draws HH under a mismatch" % name)
        # the figure's words follow the token, never claim a drawn row
        tf = extpages.fig_effort(dict(x, hh_effort=got), {
            "sha256": "", "schema": "", "date": "", "href": None}, "")
        if "credible interval, in one sign" in tf or "HH credible " \
                "interval" in tf or want not in tf or got["point"][
                    "reason"] not in tf.replace("&#x27;", "'"):
            bad.append("%s: chart (k) text does not follow its token"
                       % name)
    # a negated value in the site's source is refused (REQ-LB-237)
    src = (SITE / "hhsite" / "extpages.py").read_text()
    with tempfile.TemporaryDirectory() as td:
        neg = Path(td) / "hhsite" / "extpages.py"
        neg.parent.mkdir()
        neg.write_text(src.replace('point=r["diff_ppm"]', 'point=dict(r['
                                   '"diff_ppm"], v=-r["diff_ppm"]["v"])', 1))
        if neg.read_text() == src or not any(
                "negated value" in v for v in derive.audit_source([neg])):
            bad.append("a negated chart (k) value passes the source audit")
    viol = derive.audit_source(sorted((SITE / "hhsite").rglob("*.py")))
    bad.extend(v for v in viol if "negated" in v)
    report("sign", bad, "%d HF rows and the HH packet row in one low − high "
           "sign (HH credible interval); %d mismatches typed tokens; a "
           "negation in the source refused" % (len(drawn), len(cases)))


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
    bad = [] if held == [] else ["withheld cells %r" % held]
    verbatim = len(re.findall(r'data-src="%s#/method_differences/' % EXT,
                              html))
    # five cells per dimension plus the dimension again on its external
    # sub-row, every one verbatim (the reworded record, DF-R8.17-1)
    if verbatim != 6 * len(x["method_differences"]):
        bad.append("%d verbatim cells" % verbatim)
    rec = json.loads((ROOT / EXT).read_text())["method_differences"]
    for ptr, (i, col) in (("/method_differences/1/hh_p2", (1, "hh_p2")),
                          ("/method_differences/13/hf", (13, "hf"))):
        if '#%s" data-sha=' % ptr not in html or ESC(rec[i][col]) \
                not in html:
            bad.append("%s not shown verbatim" % ptr)
    if extpages.lexicon_hits("for board ties") == [] or \
            extpages.lexicon_hits("5 replicate slots") == []:
        bad.append("lexicon_hits misses the refused forms")
    # the probe stays: a re-introduced refused form is still withheld
    mut = json.loads(json.dumps(x))
    mut["method_differences"][1]["hh_p2"]["text"] = "5 replicate slots"
    mut["method_differences"][13]["hf"]["text"] += " for board ties"
    held = re.findall(r'data-withheld="[^"#]+#([^"]+)"',
                      extpages.method_matrix(mut))
    if held != ["/method_differences/1/hh_p2", "/method_differences/13/hf"]:
        bad.append("probe does not withhold re-introduced forms: %r" % held)
    report("withheld", bad, "0 cells withheld; %d verbatim incl. the two "
           "reworded cells; the probe withholds a re-introduced form"
           % verbatim)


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


def leg_hf_rule(t):
    """R8.22b finding 1 (REQ-LB-209 as written, ruling
    2026-12-08T02:07:57Z; ADR-0481): the one rule ``meta.hf_unlabelled``
    on its cases, and the page order — every record label naming the HF
    board is listed before A2's label, so the label follows it."""
    from hhsite import meta, records
    lab = "different serving setup"
    cases = (
        ("version dot", "HF leaderboard v0.1.12 lists Pi at 40%% — %s." % lab,
         False),
        ("URL dot", "the huggingface.co board, an %s figure" % "external prior",
         False),
        ("sentence end", "HF board shows 40%%. The %s applies." % lab, True),
        ("label first", "%s: the HF board shows 40%%." % lab, True),
        ("within 200", "HF board %s %s" % ("x" * 150, lab), False),
        ("beyond 200", "HF board %s %s" % ("x" * 201, lab), True),
        ("own label", records.EXTERNAL_LABEL, False),
        ("no board", "HF's harness versions differ.", False))
    bad = ["%s: %s" % (n, "missed" if want else "flagged")
           for n, txt, want in cases if bool(meta.hf_unlabelled(txt)) != want]
    items = re.findall(r"<li>(.*?)</li>", re.search(
        r'<ul class="ext-labels">(.*?)</ul>', t["external/index.html"],
        re.S).group(1), re.S)
    flags = [bool(meta.hf_unlabelled(text(i))) for i in items]
    k = flags.count(True)
    if not k or flags[:k] != [True] * k or \
            records.EXTERNAL_LABEL not in text(items[k]):
        bad.append("/external/ labels: board strings %r not followed by "
                   "A2's label" % flags)
    report("hf-rule", bad, "%d rule cases (version and URL dots, sentence "
           "end, label first, 200 window, own label); /external/ lists %d "
           "board label(s) then A2's label" % (len(cases), k))


def leg_gap_labels(t, x):
    """R9.3 (REQ-LA-215; DF-CAP8.1-2): /external/ renders the gap
    record's labels list in record order, each cited to the record, the
    operator-archive disclosure among them."""
    from hhsite import records
    m = re.search(r'<ul class="gap-labels">(.*?)</ul>',
                  t["external/index.html"], re.S)
    items = re.findall(r"<li>(.*?)</li>", m.group(1), re.S) if m else []
    want = [lb["text"] for lb in x["gap"]["labels"]]
    good = [text(i).strip() for i in items] == want and all(
        'data-src="%s#/labels/%d"' % (x["gap"]["labels"][n]["src"]["path"],
                                      n) in i for n, i in enumerate(items)) \
        and records.GAP_LABELS[-1] in want
    bad = [] if good else [
            "/external/ gap labels %r, want the record's %r" % (
                [text(i).strip() for i in items], want)]
    report("gap-labels", bad, "/external/ lists the gap record's %d labels "
           "in order, cited, the operator-archive disclosure among them"
           % len(want))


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


DX = "docs/build/reports/2026-12-22-gap-dx1-g49-results-disclosed.json"


def leg_lp2(tmp):
    """R8.37 (REQ-LA-227/229): at the post-LP2 state (the LP2 overlay
    applied before R8.38's landing commit, the committed config after it;
    R8.37a) the diagnostic renders only from the frozen results record —
    the K11 headline its class selects and the class verbatim, cited to
    the record — and the spend page carries Round 8; at the post-LP1
    state it stays its typed absence (leg live)."""
    bad = []
    t, bodies = state_build(Path(tmp) / "lp2", LP2_REL)
    rec = json.loads((ROOT / DX).read_text())
    d = json.loads(bodies["external.json"])["body"]["diagnostic"]
    h = t["external/index.html"]
    if 'data-absent-inline="diagnostic"' in h:
        bad.append("the diagnostic still renders its absence")
    if 'data-tpl="dx.inconclusive@1"' not in h or \
            d["headline"]["value"]["tpl"] != "dx.inconclusive@1":
        bad.append("the K11 headline is not the one the class selects")
    if d["outcome"].get("text") != rec["outcome"] or \
            d["outcome"]["src"]["path"] != DX or rec["outcome"] not in text(h):
        bad.append("the class is not the record's, verbatim and cited")
    if "R8" not in text(t["spend/index.html"]):
        bad.append("the spend page does not carry Round 8")
    # R8.37a (check-site leg 3; REQ-XF-122): the all-planned bounds are a
    # site estimate — low/high value objects (never a lo/hi container),
    # interval kind all_planned_bound, level a typed absence — each cited
    # to its record member and drawn on the page from that member
    bd = d.get("bounds", {})
    for k, m in (("low", "lo_ppm"), ("high", "hi_ppm")):
        o = bd.get(k, {})
        iv = o.get("interval") if isinstance(o, dict) else None
        lvl = iv.get("level_ppm") if isinstance(iv, dict) else None
        if sorted(bd) != ["high", "low"] or not isinstance(iv, dict) or \
                iv.get("kind") != "all_planned_bound" or not (
                    isinstance(lvl, dict) and "absent_state" in lvl) or \
                o.get("v") != rec["all_planned_bounds"][m] or \
                o.get("src", {}).get("ptr") != "/all_planned_bounds/" + m or \
                'data-src="%s#/all_planned_bounds/%s"' % (DX, m) not in h:
            bad.append("bounds %s is not the estimate-shaped, kind-labelled "
                       "record member %s" % (k, m))
    report("lp2", bad, "diagnostic from its record (%s); its all-planned "
           "bounds estimate-shaped (low/high, all_planned_bound, typed "
           "level); Round 8 spend" % rec["outcome"])
    return t, bodies


OVERLAY_R9 = json.loads((SITE / "fixtures" / "overlay-r9.json").read_text())
CORR = "docs/build/reports/2026-12-29-gap-dx1-g49-correction.json"
ADD = "docs/build/reports/2026-12-29-gap-dx1-g49-correction-addendum.json"
# contract 411a rule 6, stated here so a widened reader fails
RULE6 = {CORR: {"/label_text", "/post_hoc_result/value",
                "/result_of_record/outcome", "/result_of_record/statement"},
         ADD: {"/post_hoc_result/value", "/post_hoc_result/reasons",
               "/post_hoc_basis"}}


def _strings(node, ptr=""):
    """(pointer, string) of every string leaf of a record."""
    if isinstance(node, str):
        yield ptr, node
    elif isinstance(node, (dict, list)):
        for k, v in (node.items() if isinstance(node, dict)
                     else enumerate(node)):
            yield from _strings(v, "%s/%s" % (ptr, k))


def _refs(node):
    """Every (path, pointer) a site-data body cites, in either form."""
    if isinstance(node, dict):
        if {"path", "ptr"} <= set(node):
            yield node["path"], node["ptr"]
        for v in node.values():
            yield from _refs(v)
    elif isinstance(node, list):
        for v in node:
            yield from _refs(v)
    elif isinstance(node, str) and node.count("#/") == 1:
        yield tuple(node.split("#"))


def leaks(records, env, new, old):
    """Strings of the correction records, outside rule 6's members, that
    ``new`` holds and ``old`` (the same output without the batch) does not.
    The records' own input rows (``env``) are not leaks."""
    leaves = [(p, a, s) for p, doc in records.items()
              for a, s in _strings(doc)]
    fine = "\n".join([env, *[s for p, a, s in leaves if a in RULE6[p]]])
    return ["%s#%s" % (p, a) for p, a, s in leaves
            if a not in RULE6[p] and s not in fine and any(
                f in new and f not in old
                for f in (s, ESC(s), json.dumps(s)[1:-1],
                          json.dumps(s, ensure_ascii=False)[1:-1]))]


def leg_correction(tmp, frozen):
    """R9.17 (contract 411a deliverable 5; REQ-LA-227, RI-01): the panel
    and the leak check with the Round-9 inputs, over the post-LP2 config
    read in either state of the batch. ``frozen`` is the post-LP2 build."""
    from hhsite import publication
    bad = []
    rels = [r for r, _p, _o in BATCHES]
    recs = publication.records_without(
        publication.load_dir(ROOT)[0],
        _plans(rels[rels.index(LP2_REL) + 1:]))
    base = packets.plan_config(ROOT, LP2_REL, post=True)
    docs = {p: json.loads((ROOT / p).read_text()) for p in RULE6}
    old_h, old_x = frozen[0]["external/index.html"], \
        frozen[1]["external.json"]
    if "dx.correction" in old_h or "correction" in \
            json.loads(old_x)["body"]["diagnostic"]:
        bad.append("the correction renders before its inputs land")
    for j, state in enumerate((packets.PRE_LANDING, packets.LANDED)):
        cfg = packets.state_config(base, [OVERLAY_R9], j)
        pre, post = (packets.state_config(cfg, [OVERLAY_R9], k)
                     for k in (0, 1))
        if packets.overlay_state(cfg, OVERLAY_R9) != state or pre != base:
            bad.append("the %s config does not give both states" % state)
        t, bodies = site_build(Path(tmp) / ("r9-%d" % j), post, recs,
                               "internal")
        h, x = t["external/index.html"], bodies["external.json"]
        # the frozen headline, then the correction, then the basis note
        want = ['data-tpl="dx.inconclusive@1"', 'data-tpl="dx.correction@1"',
                *['data-src="%s#%s"' % r for r in (
                    (ADD, "/post_hoc_result/value"), (CORR, "/label_text"),
                    (ADD, "/post_hoc_basis"))],
                ">%s</span>" % ESC(docs[ADD]["post_hoc_basis"])]
        at = [h.find(w) for w in want]
        if -1 in at or at != sorted(at):
            bad.append("the panel lacks or misorders one of %s" % want[:5])
        # check-site's [gloss] rule: every typed token has its entry
        if h.count('<code class="tok"') != len(re.findall(
                r'<a class="gloss"[^>]*><code class="tok"', h)):
            bad.append("a typed token without its glossary anchor")
        cited = {p: set() for p in RULE6}
        for p, ptr in _refs(json.loads(x)["body"]):
            cited.get(p, set()).add(re.sub(r"/reasons/[0-9]+$", "/reasons",
                                           ptr))
        for p, allow in RULE6.items():
            # an empty reasons list has no item to cite
            if cited[p] | {q for q in allow if q.endswith("/reasons")} \
                    != allow:
                bad.append("%s is cited at %s" % (p, sorted(cited[p])))
        env = json.dumps([OVERLAY_R9, json.loads(x)["inputs"]])
        for what, new, old in (("external.json", x, old_x),
                               ("page", h, old_h)):
            bad.extend("%s reached the %s" % (k, what)
                       for k in leaks(docs, env, new, old))
            if "hh-retained" in new:
                bad.append("the archive path reached the %s" % what)
    report("correction", bad, "the frozen headline, then the post hoc "
           "correction and its basis, cited; rule 6's members only; from "
           "either state of the Round-9 batch")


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
    stale = sorted(f.name for f in GOLD.glob("*.html") if f.name not in frags)
    if update:  # a golden no fragment produces is the generator's to retire
        for name in stale:
            (GOLD / name).unlink()
    elif stale:
        bad.append("golden(s) %s produced by no fragment" % stale)
    report("goldens", bad, "%d fragments byte-equal golden/r817/"
           % len(GOLDENS))


def main(argv):
    if argv not in ([], ["--update-goldens"]):
        print("usage: test_extpages.py [--update-goldens]", file=sys.stderr)
        return 2
    with tempfile.TemporaryDirectory(prefix="hh-r817.") as tmp:
        stage0 = {p: stage0_build(Path(tmp) / p, p)
                  for p in ("internal", "public")}
        live, bodies = state_build(Path(tmp) / "ov", LP1_REL)
        sd = Path(tmp) / "sd"
        write_bodies(sd, bodies)
        leg_goldens(live, stage0["public"], bool(argv))
        if argv:
            return 0
        x = body(sd, "external.json")
        leg_stage0(stage0)
        leg_live(live)
        leg_styling(live, tmp)
        leg_sign(x, live)
        leg_order(x)
        leg_withheld(x)
        leg_spend(sd)
        leg_keys([sd, ROOT / "docs" / "results" / "site-data"])
        leg_windows(live)
        leg_gap_sign(x)
        leg_pipeline(live)
        leg_hf_rule(live)
        leg_gap_labels(live, x)
        leg_markup(stage0["internal"])
        leg_correction(tmp, leg_lp2(tmp))
    if fails:
        print("test_extpages: FAIL — %s" % ", ".join(fails), file=sys.stderr)
        return 1
    print("test_extpages: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
