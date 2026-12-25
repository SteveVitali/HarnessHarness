#!/usr/bin/env python3
"""test_phasepages.py — R8.14 phase 2–4 pages and charts (launch spec §3.3
REQ-LB-136/204/223/224/227/228/229/230/234/236, §2.1 REQ-LA-003/005;
note 48 F4, F5, F8, F10–F12, F15; ADR-0467). Run in CI with every site
battery. `--update-goldens` rewrites golden/phase/ (review the diff).

  goldens     every figure (a) (c) (h) (e) (j) (d both modes) + the
              frontier refusal + the docs export, byte-equal
  audit       each figure passes the kit's chart audit
  block-order headline → verbatim → details → figures → Full record in
              every result block of /phase-2/, /phase-3/, /phase-4/
  overview    /phase-2/ has chart (a), the cards, the integrity panel and
              the Holm table, and repeats no /phase-2/fp/ table
  delta       REQ-LA-003: the Δ guard and its mutations
  unmetered   REQ-LA-005: no $0 on a Pi/Claude Code cost; the token cites
              cost/per_trial/basis; the _cost_tree mutation is caught
  noise-typed R8.21c (DF-G41-1 item 4): chart (h)'s table has no blank cell;
              the reference row's two cells read the typed token
  optimism    REQ-LB-229: label-only fixture → verbatim caption, no band;
              code audit (no prose parsing in the builders)
  words       (h) excess never "difference"/"separat…"; (a) external
              absence line, no ext- mark; N-5 caveat on every P2 page
  export      the chart-(d) pair: XML, role/title/desc, no script or
              reference, ≤ 60 KB, colours from tokens.css per theme
  figdrift    REQ-LC-238 (R8.20): the committed docs/assets/generated/
              equals a fresh export; an edited, missing or stray file
              there is drift that build.py --check reports
  external-a  R9.3 (REQ-LB-223/224, ADR-0511): with the pinned external
              record chart (a) draws each arm's HF sub-row (high effort,
              cited to the record, "(external)") under A2's cited label,
              with no "not pinned" text and no absence line on /phase-2/;
              unpinned (no body, or its rates absent) it prints both
"""
import ast
import html
import inspect
import json
import re
import subprocess
import sys
import tempfile
import xml.dom.minidom
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
ROOT = SITE.parent.parent
sys.path.insert(0, str(SITE))

import build  # noqa: E402
from hhsite import phasefigs as F  # noqa: E402
from hhsite import sitepages  # noqa: E402
from hhsite.charts import audit  # noqa: E402

GOLD = SITE / "golden" / "phase"
SD = ROOT / "docs" / "results" / "site-data"
RC = {"sha256": "…golden", "schema": "golden", "date": "", "href": None}
fails = []


def ok(name, msg=""):
    print("test_phasepages: ok [%s] %s" % (name, msg))


def fail(name, msg):
    fails.append(name)
    print("test_phasepages: FAIL [%s] %s" % (name, msg), file=sys.stderr)


def report(name, bad, msg):
    if bad:
        fail(name, "; ".join(str(b) for b in bad[:5]))
    else:
        ok(name, msg)


def _sd(name):
    return json.loads((SD / name).read_text())["body"]


def _explore():
    return json.loads((SITE / "fixtures" / "phase4-exploration.json")
                      .read_text())


def figures():
    tfp, p3, p4 = _sd("tfp.json"), _sd("phase3.json"), _sd("phase4.json")
    out = {"dw-p2-hh-only.html": F.fig_rates_p2(tfp, RC),
           "dw-p2-external.html": F.fig_rates_p2(
               tfp, RC, x=_sd("external.json")),
           "rel-p2.html": F.fig_reliability_p2(tfp, RC),
           "noise-p2.html": F.fig_noise_p2(tfp, RC),
           "cost-p2-strip.html": F.fig_cost_p2(tfp, RC),
           "frontier-refused.html": F.frontier_refusal(tfp),
           "ladder-p3.html": F.ladder_p3(p3, RC),
           "sh-minimal.html": F.fig_shrinkage(p4, RC),
           "sh-full.html": F.fig_shrinkage(p4, RC, exploration=_explore()),
           "ca-p4c.html": F.fig_cost_p4c(p4, RC)}
    out = {k: v + "\n" for k, v in out.items()}
    out.update(F.export_figures(_export_sd()))
    return out


def _export_sd():
    """The committed site-data bodies the docs export reads."""
    return {n: (SD / n).read_text() for n in F.EXPORT_INPUTS}


def leg_goldens(update):
    want = figures()
    if update:
        GOLD.mkdir(parents=True, exist_ok=True)
        for f in GOLD.glob("*"):
            if f.name not in want:
                f.unlink()
        for n, t in want.items():
            (GOLD / n).write_text(t)
        print("test_phasepages: goldens rewritten (%d files) — review the "
              "diff before committing" % len(want))
        return
    have = {f.name for f in GOLD.glob("*")}
    bad = sorted(n for n, t in want.items() if not (GOLD / n).is_file()
                 or (GOLD / n).read_text() != t) + sorted(have - set(want))
    report("goldens", ["drift or stale: " + ", ".join(bad)] if bad else [],
           "%d goldens byte-equal (charts a, c, h, e strip, e paired, j, "
           "d minimal + full, frontier refusal, docs export pair)"
           % len(want))


def _page(h):
    return ('<html lang="en"><body><main><h1>t</h1><h2>b</h2>%s</main>'
            '</body></html>' % h)


def leg_audit():
    bad = []
    for n, h in figures().items():
        if n.endswith(".html"):
            found = {k: v for k, v in audit.audit(_page(h)).items() if v}
            if found:
                bad.append("%s: %r" % (n, found))
            if "<figure" in h and ("<table" not in h or 'class="howto"'
                                   not in h):
                bad.append("%s: figure without table or howto" % n)
    report("audit", bad, "every figure passes the kit audit (provenance, "
           "a11y-static, CSP, logos) and carries its table and howto")


# ── the real build ─────────────────────────────────────────────────────
def build_site(tmp, profile="internal"):
    out = Path(tmp) / ("site-" + profile)
    inputs, digest, bodies = build.emit_bodies()
    sitepages.build(out, inputs, digest, bodies, profile=profile,
                    publications=build.load_publications(inputs))
    return {str(p.relative_to(out)): p.read_text()
            for p in out.rglob("*.html")}


def _sections(h):
    return re.findall(r'<section class="result" data-result="([^"]+)"'
                      r'(?: id="result-[^"]+")?>(.*?)</section>', h, re.S)


def block_order(h):
    """REQ-LB-136 / F5: in every result block the headline, then the §8.8
    verbatim pair, then the details, then the figures, then the Full
    record (last). Returns findings."""
    bad = []
    for bid, s in _sections(h):
        pos = lambda pat: [m.start() for m in re.finditer(pat, s)]  # noqa
        head = pos(r'<p class="plain" data-role="headline"')
        verb = pos(r'<blockquote class="verbatim"')
        det = pos(r'<p class="plain" data-role="detail')
        fig = pos(r"<figure\b|<h2>")
        rec = pos(r'<details class="record"')
        seq = [("headline", head), ("verbatim", verb), ("details", det),
               ("figures", fig), ("record", rec)]
        if len(head) != 1 or (head and s.find("<p") != head[0]):
            bad.append("%s: the plain headline does not lead" % bid)
        last = -1
        for name, ps in seq:
            if ps and min(ps) < last:
                bad.append("%s: %s before an earlier part" % (bid, name))
            last = max(ps + [last])
        if rec and not s.rstrip().endswith("</details>"):
            bad.append("%s: the Full record is not last" % bid)
    return bad


def leg_block_order(texts):
    bad, n = [], 0
    for rel in ("phase-2/index.html", "phase-3/index.html",
                "phase-4/index.html"):
        h = texts.get(rel, "")
        n += len(_sections(h))
        bad.extend("%s: %s" % (rel, b) for b in block_order(h))
    p4 = texts.get("phase-4/index.html", "")
    comp = p4.find('data-result="p4c-confirm-completion"')
    hist = p4.find("History — the executed 11-26")
    if not 0 <= comp < hist:
        bad.append("phase-4: the completion block does not lead the "
                   "history block")
    for fid in ("fig-sh-p4c", "fig-ca-p4c"):
        i = p4.find('id="%s"' % fid)
        if not comp < i < p4.find('<details class="record"', comp):
            bad.append("phase-4: %s is not inside the completion block "
                       "before its Full record" % fid)
    # the mutation: a figure moved ahead of the details is caught
    p2 = texts.get("phase-2/index.html", "")
    fig = re.search(r'<figure class="fig ck-fig" id="fig-dw-p2">.*?'
                    r'</figure>', p2, re.S)
    if fig:
        mut = p2.replace(fig.group(0), "", 1).replace(
            '<p class="plain" data-role="detail',
            fig.group(0) + '<p class="plain" data-role="detail', 1)
        if not block_order(mut):
            bad.append("mutation (figure before the details) not caught")
    if not re.search(r"@media print \{.*?details \{ display: block; \}",
                     (SITE / "assets" / "site.css").read_text(), re.S):
        bad.append("the disclosure does not expand in print")
    report("block-order", bad or ["no result block"] * (not n), "%d result "
           "blocks in order; completion leads history; the figure-first "
           "mutation is caught; disclosures expand in print" % n)


def _tables(h):
    return set(re.findall(r'<table class="data".*?</table>', h, re.S)) | set(
        re.findall(r'<div class="subsec">.*?</div></div>', h, re.S))


def leg_overview(texts):
    ov, fp = texts.get("phase-2/index.html", ""), texts.get(
        "phase-2/fp/index.html", "")
    bad = [w for w in ('id="fig-dw-p2"', "<h2>Integrity</h2>",
                       "<h2>Family</h2>", 'href="fp/noise/#fig-rel-p2"',
                       'href="fp/noise/#fig-noise-p2"', 'href="fp/tasks/"',
                       'href="fp/frontier/"') if w not in ov]
    dup = _tables(ov) & _tables(fp)
    if dup:
        bad.append("/phase-2/ repeats %d /phase-2/fp/ table(s)" % len(dup))
    if "θ (interval)" not in fp or "θ (interval)" in ov:
        bad.append("the arm table is not on /phase-2/fp/ alone")
    report("overview", bad, "chart (a), five cards, integrity panel and "
           "Holm table on /phase-2/; no /phase-2/fp/ table repeated")


def leg_delta(texts):
    tfp = _sd("tfp.json")
    P, S = ("docs/build/reports/2026-11-20-fp-w4x-results-p2-fp-frozen.json",
            "1" * 64)
    clean = [r for r in texts if r.startswith("phase-2/")
             and F.delta_guard(texts[r], tfp)]
    iv = ('<p>Δ <span class="num" data-src="%s#/harnesses/pi/delta_vs_ref/'
          'interval/lo_ppm" data-sha="%s">4%%</span></p>' % (P, S))
    dif = ('<tr><td>difference</td><td><span class="num" data-src="%s#/'
           'harnesses/pi/leader_group/diff_interval/lo_ppm" data-sha="%s">'
           '50%%</span></td></tr>' % (P, S))
    rate = dif.replace("difference", "rate of the arm")
    rec = '<details class="record" data-region="record">%s</details>' % iv
    bad = ["clean page %s flagged" % r for r in clean]
    for name, h, want in (("degenerate Δ interval", iv, 1),
                          ("diff_interval under a difference label", dif, 1),
                          ("diff_interval under a rate label", rate, 0),
                          ("inside the verbatim Full record", rec, 1)):
        got = len(F.delta_guard(h, tfp))
        if got != want:
            bad.append("%s: %d finding(s), want %d" % (name, got, want))
    fp = texts.get("phase-2/fp/index.html", "")
    if re.search(r'#/harnesses/[^/]+/(delta_vs_ref/interval|leader_group/'
                 r'diff_interval)/', fp):
        bad.append("/phase-2/fp/'s record still shows a Δ or diff interval")
    report("delta", bad, "REQ-LA-003: phase-2 pages clean (Full records "
           "included); a degenerate Δ interval and a difference-labelled "
           "diff_interval refused anywhere")


def leg_unmetered(texts):
    pat = re.compile(r'<(span|code|text)\b[^>]*data-src="[^"]*#/harnesses/'
                     r'(pi|claude-code)/cost/[^"]*"[^>]*>([^<]*)<')
    bad, n = [], 0
    for rel, h in texts.items():
        if not rel.startswith("phase-2/"):
            continue
        for _tag, arm, txt in pat.findall(h):
            n += 1
            if re.search(r"\$0(?![.]0*[1-9])|0\.00\b", txt):
                bad.append("%s: %s cost shows %r" % (rel, arm, txt))
    strip = texts.get("phase-2/fp/frontier/index.html", "")
    for arm in ("pi", "claude-code"):
        if not re.search(r'data-src="[^"]*#/harnesses/%s/cost/per_trial/'
                         r'basis"[^>]*data-fmt="token">w4x_unmetered<' % arm,
                         strip):
            bad.append("%s: the cost strip's token does not cite "
                       "cost/per_trial/basis" % arm)
    keep = sitepages._RECORD_SUBS["cost"]
    sitepages._RECORD_SUBS["cost"] = lambda c: c  # mutation: no substitution
    try:
        with tempfile.TemporaryDirectory() as td:
            mut = build_site(td).get("phase-2/fp/index.html", "")
        if not re.search(r'#/harnesses/pi/cost/per_trial/micros"[^>]*>\$0',
                         mut):
            bad.append("mutation (no unmetered substitution) shows no $0")
    finally:
        sitepages._RECORD_SUBS["cost"] = keep
    report("unmetered", bad or ["no Pi/Claude Code cost element"] * (not n),
           "REQ-LA-005: %d Pi/Claude Code cost elements, none $0; tokens "
           "cite cost/per_trial/basis; the mutation shows $0" % n)


def blank_cells(fig):
    """The data-table cells of one figure that render nothing."""
    t = re.search(r'<table class="data ck-table">.*?</table>', fig, re.S)
    return [c for c in re.findall(r'<td class="num">(.*?)</td>',
                                  t.group(0) if t else "", re.S)
            if not re.sub(r"<[^>]+>", "", c).strip()]


def leg_noise_typed():
    """R8.21c (DF-G41-1 item 4; GATE DECISIONS 2026-12-03T17:27:22Z "One
    deferral, fix before G43"): chart (h)'s table has no blank cell — the
    reference arm's rerun-floor and rerun-interval cells carry the typed
    token, in the table and the desc alike; a mutation dropping the typing
    leaves blanks this leg names."""
    tfp = _sd("tfp.json")
    h = F.fig_noise_p2(tfp, RC)
    tok = F.NOISE_REF_TOKEN
    cell = '<code class="tok" data-absent="%s">%s</code>' % (tok, tok)
    desc = re.search(r'<desc [^>]*>(.*?)</desc>', h).group(1)
    bad = ["blank cell %r" % c for c in blank_cells(h)]
    if h.count(cell) != 2 or desc.count(tok) != 2:
        bad.append("the reference row's two cells are not the typed token "
                   "(table %d, desc %d)" % (h.count(cell), desc.count(tok)))
    if tok.split("{")[0] not in json.loads((SITE / "config/sentences.json")
                                           .read_text())["absent_phrases"]:
        bad.append("%s is not in the absent_phrases vocabulary" % tok)
    keep = F.typed_pad
    F.typed_pad = lambda spec, rows: rows  # mutation: the shared padding
    try:
        if len(blank_cells(F.fig_noise_p2(tfp, RC))) != 2:
            bad.append("mutation (no typing) does not leave the two blanks")
    finally:
        F.typed_pad = keep
    report("noise-typed", bad, "chart (h): no blank table cell; the "
           "reference row's rerun floor and interval read %s (table and "
           "desc); without the typing the leg sees two blanks" % tok)


def leg_optimism():
    p4 = _sd("phase4.json")
    st = p4["p4c_completion"]["claims"]["statement_exploratory"]
    h = F.fig_shrinkage(p4, RC)
    cap = re.search(r'<p class="ck-cap" data-optimism="label"><span '
                    r'data-src="([^"]+)"[^>]*>([^<]*)</span>', h)
    bad = []
    if not cap or cap.group(1) != "%s#%s" % (st["src"]["path"],
                                              st["src"]["ptr"]) or \
            cap.group(2) != sitepages.ESC(st["text"]):
        bad.append("the optimism caption is not the verbatim cited label")
    if "m-floor" in h or "optimism" in "".join(re.findall(
            r"<svg .*?</svg>", h, re.S)):
        bad.append("an optimism band or text drawn as geometry")
    # R8.18: the selection box holds its second-line note (the box's
    # bottom edge struck the note's text before)
    boxes = [float(y) + float(hh) for y, hh in re.findall(
        r'<rect class="ck-sel" x="[^"]+" y="([^"]+)" width="[^"]+" '
        r'height="([^"]+)"', h)]
    notes = [float(y) for y in re.findall(
        r'<text class="ck-note" x="[^"]+" y="([^"]+)">no interval', h)]
    if len(boxes) != 2 or len(notes) != 2 or any(
            b < n + 4 for b, n in zip(boxes, notes)):
        bad.append("the selection box edge crosses its note %r %r"
                   % (boxes, notes))
    # label-only fixture: a label carrying a range still renders as text
    lab = dict(p4, p4c_completion=dict(p4["p4c_completion"], claims=dict(
        p4["p4c_completion"]["claims"], statement_exploratory=dict(
            st, text="expected optimism ≈ +.03 to +.10 (label only)"))))
    hl = F.fig_shrinkage(lab, RC)
    if "expected optimism ≈ +.03 to +.10 (label only)" not in hl or \
            re.sub(r'<p class="ck-cap" data-optimism.*?</p>', "", hl) != \
            re.sub(r'<p class="ck-cap" data-optimism.*?</p>', "", h):
        bad.append("label-only fixture changed geometry or lost the text")
    for fn in (F.shrinkage, F.optimism, F.fig_shrinkage, F.rates_p2,
               F.fig_rates_p2, F.reliability_p2, F.fig_reliability_p2,
               F.noise_p2, F.excess_notes, F.fig_noise_p2, F.cost_p2,
               F.fig_cost_p2, F.frontier_refusal, F.ladder_p3, F.cost_p4c,
               F.fig_cost_p4c, F.delta_caption, F.typed_pad):
        for n in ast.walk(ast.parse(inspect.getsource(fn).lstrip())):
            name = getattr(getattr(n, "func", None), "id", None) or getattr(
                getattr(n, "func", None), "attr", None)
            if isinstance(n, ast.Call) and name in (
                    "int", "float", "Decimal", "split", "findall", "search",
                    "match", "sub", "partition"):
                bad.append("%s parses text (%s)" % (fn.__name__, name))
    report("optimism", bad, "REQ-LB-229: the optimism range is the "
           "verbatim cited label; the label-only fixture changes no "
           "geometry; no prose parsing in the builders")


def leg_words(texts):
    bad = []
    notes = F.excess_notes(_sd("tfp.json"))
    if not notes or re.search(r"differ|separat", notes, re.I):
        bad.append("harness excess missing or worded as a difference")
    a = F.fig_rates_p2(_sd("tfp.json"), RC)
    if F.EXT_ABSENT not in a or re.search(r'class="m-ext-', a):
        bad.append("chart (a) is not HH-only with its absence line")
    for rel in ("phase-2/index.html", "phase-2/fp/index.html",
                "phase-2/fp/noise/index.html",
                "phase-2/fp/frontier/index.html",
                "phase-2/fp/tasks/index.html"):
        if 'data-caveat="n5"' not in texts.get(rel, ""):
            bad.append("%s lacks the N-5 caveat" % rel)
    if re.search(r"parity verified", texts.get("phase-3/index.html", ""),
                 re.I) or 'id="fig-ladder-p3"' not in texts.get(
                     "phase-3/index.html", ""):
        bad.append("/phase-3/ lacks the ladder or says parity verified")
    for rel in ("phase-2/fp/tasks/index.html", "phase-3/index.html"):
        if "assets/kit.css" not in texts.get(rel, ""):
            bad.append("%s does not link the kit styles it uses" % rel)
    if "not computed by the packet" not in texts.get("phase-4/index.html",
                                                     ""):
        bad.append("/phase-4/ lacks chart (c)'s P4-C refusal")
    if not re.search(r'data-correction="RC-14">.*?%s' % re.escape(
            sitepages.RC14_NOTE), texts.get("phase-4/index.html", "")):
        bad.append("/phase-4/ does not cite RC-14 (DF-R8.8-1)")
    two = dict(_sd("tfp.json"))
    two["harnesses"] = [dict(h, cost=_sd("tfp.json")["harnesses"][1]["cost"])
                        for h in two["harnesses"]]
    if 'data-refusal="frontier"' not in F.frontier_refusal(
            _sd("tfp.json")) or 'data-refusal="frontier"' in \
            F.frontier_refusal(two):
        bad.append("the frontier refusal does not track the metered count")
    # (e) P4-C carries the Δ caption from cited spans (REQ-LB-230)
    ca = F.fig_cost_p4c(_sd("phase4.json"), RC)
    cap = re.search(r'data-caption="delta">(.*?)</p>', ca)
    if not cap or not re.search(r'#/estimand/contrast/members/0/delta_ppm"'
                                r'[^>]*>−1<', cap.group(1)) or \
            "#/estimand/contrast/members/0/fm_interval/lo_ppm" not in \
            cap.group(1) or "not confirmed" not in cap.group(1):
        bad.append("chart (e) P4-C lacks its cited Δ caption")
    # (c) refuses below k = 3 with the reserved wording, k cited
    lowk = json.loads(json.dumps(_sd("tfp.json")))
    lowk["harnesses"][0]["pass_at"]["k"]["v"] = 2
    rk = re.sub(r"<[^>]+>", "", F.fig_reliability_p2(lowk, RC))
    if "not computed — R=2" not in rk or "data-chart" in \
            F.fig_reliability_p2(lowk, RC):
        bad.append("chart (c) does not refuse below k = 3")
    # (j) the ladder's L2 stamp: unavailable → absent glyph, else verdict
    if 'data-stamp="absent"' not in F.ladder_p3(_sd("phase3.json"), RC):
        bad.append("ladder L2 unavailable is not the absent stamp")
    inc = dict(_sd("phase3.json"), verdict=dict(
        _sd("phase3.json")["verdict"], text="inconclusive"))
    if 'data-stamp="inconclusive"' not in F.ladder_p3(inc, RC):
        bad.append("ladder L2 inconclusive is not the inconclusive stamp")
    # the strip's Pi $0 mutation: without the basis predicate it refuses
    nob = json.loads(json.dumps(_sd("tfp.json")))
    for h in nob["harnesses"]:
        h["cost"]["per_trial"]["basis"]["text"] = "measured"
    try:
        F.fig_cost_p2(nob, RC)
        bad.append("mutation (Pi at $0 on the strip) did not fail")
    except F.GuardError:
        pass
    report("words", bad, "excess text-only; (a) HH-only + absence line; "
           "N-5 caveat on five P2 pages; ladder; P4-C reliability refusal; "
           "/phase-4/ cites RC-14; (e) Δ caption cited; (c) k<3 refusal; "
           "ladder stamps; the strip's $0 mutation refuses; "
           "frontier refuses below two metered entries")


def leg_external_a(texts):
    """R9.3 (REQ-LB-223/224; DF-CAP8.1-2): chart (a)'s HF sub-rows."""
    bad, tfp, x = [], _sd("tfp.json"), _sd("external.json")
    rows = F.rates_p2(tfp, x)["rows"]
    ext = [r for r in rows if r.get("external")]
    want = [r for r in x["rates"] if r["set"]["text"] == "P2-10"
            and r["effort"]["text"] == "high"]
    if len(ext) != len(want) or len(ext) != len(F.arms(tfp)) or any(
            not r["name"].endswith(" high (external)") or
            r["kind"] != "ext-int" or r["point_mark"] != "ext-pt" or
            rows[i - 1].get("external") or rows[i - 1]["mono"] != r["mono"]
            for i, r in enumerate(rows) if r.get("external")):
        bad.append("chart (a): not one HF high-effort sub-row under each "
                   "arm, labelled '(external)'")
    if any(r["point"]["src"]["path"] != x["rates"][0]["hf"]["src"]["path"]
           for r in ext):
        bad.append("chart (a): an HF sub-row not cited to the record")
    h = re.search(r'<figure class="fig ck-fig" id="fig-dw-p2">.*?</figure>',
                  texts.get("phase-2/index.html", ""), re.S)
    h = h.group(0) if h else ""
    lab = x["reference"]["label"]
    if not h or "not pinned" in h or F.EXT_ABSENT in h or \
            'data-absent="external"' in h or "m-ext-pt" not in h or \
            '<span data-src="%s#%s" data-sha="%s">%s</span>' % (
                lab["src"]["path"], lab["src"]["ptr"], lab["src"]["sha256"],
                html.escape(lab["text"])) not in h:
        bad.append("/phase-2/ chart (a): HF marks without A2's cited label, "
                   "or 'not pinned' / the absence line while pinned")
    gone = dict(x, rates={"state": "not_yet_available"})
    for what, body in (("no record", None), ("rates absent", gone)):
        a = F.fig_rates_p2(tfp, RC, x=body)
        if "not pinned" not in a or F.EXT_ABSENT not in a or \
                "m-ext-" in a:
            bad.append("unpinned (%s): chart (a) lacks its 'not pinned' "
                       "entry or absence line, or draws HF marks" % what)
    report("external-a", bad, "chart (a): an HF high-effort sub-row under "
           "each arm, cited, '(external)', A2's cited label; pinned → no "
           "'not pinned', no absence line; unpinned → both")


def leg_export():
    ex = F.export_figures(_export_sd())
    tok = (SITE / "assets" / "tokens.css").read_text()
    # R8.28 (DF-R8.20-1, ADR-0486): one light/dark pair per FIGS entry
    want = sorted("%s-%s.svg" % (s, t) for s, _f, _t in F.FIGS
                  for t in ("dark", "light"))
    bad = [] if sorted(ex) == want and len(want) == 6 else ["file set"]
    if "(external)" not in ex.get("rates-p2-external-light.svg", ""):
        bad.append("rates-p2-external: no external rows")
    sd = _export_sd()
    x = json.loads(sd["external.json"])
    x["body"]["rates"] = {"state": "withheld", "reason": "unpublished"}
    try:
        F.export_figures(dict(sd, **{"external.json": json.dumps(x)}))
        bad.append("an absent external unit was exported")
    except F.GuardError:
        pass
    for name, svg in sorted(ex.items()):
        theme = F._tokens("dark" if "dark" in name else "light")
        try:
            root = xml.dom.minidom.parseString(svg).documentElement
        except Exception as e:  # noqa: BLE001
            bad.append("%s: not XML (%s)" % (name, e))
            continue
        if root.getAttribute("role") != "img" or not root.getElementsByTagName(
                "title") or not root.getElementsByTagName("desc"):
            bad.append("%s: role/title/desc" % name)
        if re.search(r"<script|foreignObject|\son[a-z]+=|href=|url\(", svg):
            bad.append("%s: script or external reference" % name)
        if len(svg.encode()) > 60 * 1024:
            bad.append("%s: over 60 KB" % name)
        cols = set(re.findall(r"#[0-9A-Fa-f]{6}\b", svg))
        if not cols or cols - set(theme.values()) or not cols <= set(
                re.findall(r"#[0-9A-Fa-f]{6}\b", tok)):
            bad.append("%s: colours outside tokens.css for its theme" % name)
    if ex != F.export_figures(_export_sd()):
        bad.append("export is not deterministic")
    report("export", bad, "chart (d), chart (a′) with external rows and "
           "the P4-C spend panel as light/dark pairs: XML, role/title/"
           "desc, no script or reference, under 60 KB, theme token "
           "colours; an absent external unit refuses")


def leg_figdrift():
    import shutil
    bad = []
    real = build.figures_drift()
    if real:
        bad.append("committed export drifted: %s" % real)
    with tempfile.TemporaryDirectory(prefix="hh-r820.") as tmp:
        for name, mutate in (
                ("edited", lambda d: (d / "shrinkage-light.svg").write_text(
                    (d / "shrinkage-light.svg").read_text().replace(
                        "<title", "<title data-x=\"1\"", 1))),
                ("missing", lambda d: (d / "shrinkage-dark.svg").unlink()),
                # R8.28 (DF-R8.20-1): the write-up's two new pairs
                ("edited-external", lambda d: (
                    d / "rates-p2-external-dark.svg").write_text((
                        d / "rates-p2-external-dark.svg").read_text()
                        .replace("(external)", "(hh)", 1))),
                ("missing-spend", lambda d: (
                    d / "spend-p4c-light.svg").unlink()),
                ("stray", lambda d: (d / "hand-drawn-light.svg").write_text(
                    "<svg/>"))):
            d = Path(tmp) / name
            shutil.copytree(build.FIGURES_DIR, d)
            if build.figures_drift(d):
                bad.append("%s: the copy drifted before the mutation" % name)
            mutate(d)
            if not build.figures_drift(d):
                bad.append("mutation (%s file) was not reported" % name)
            # the wiring: `build.py --check` itself fails on the mutation
            cp = subprocess.run(
                [sys.executable, str(Path(build.__file__)), "--check",
                 "--figures-dir", str(d)], capture_output=True, text=True)
            if cp.returncode != 1 or "assets/generated/" not in cp.stdout + cp.stderr:
                bad.append("build.py --check passed the %s mutation (rc %d)"
                           % (name, cp.returncode))
        d = Path(tmp) / "hidden"
        shutil.copytree(build.FIGURES_DIR, d)
        (d / ".DS_Store").write_text("x")
        if build.figures_drift(d):
            bad.append("a hidden file was counted as drift")
        if build.figures_drift(d, Path(tmp) / "no-site-data") == []:
            bad.append("missing site-data was not reported")
    report("figdrift", bad, "docs/assets/generated/ equals the export; "
           "edited, missing and stray files fail build.py --check")


def main(argv):
    if argv not in ([], ["--update-goldens"]):
        print("usage: test_phasepages.py [--update-goldens]", file=sys.stderr)
        return 2
    leg_goldens(bool(argv))
    if argv:
        return 0
    leg_audit()
    leg_noise_typed()
    leg_optimism()
    leg_export()
    leg_figdrift()
    with tempfile.TemporaryDirectory(prefix="hh-r814.") as tmp:
        texts = build_site(tmp)
        leg_block_order(texts)
        leg_overview(texts)
        leg_delta(texts)
        leg_unmetered(texts)
        leg_words(texts)
        leg_external_a(texts)
    if fails:
        print("test_phasepages: FAIL — %s" % ", ".join(fails),
              file=sys.stderr)
        return 1
    print("test_phasepages: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
