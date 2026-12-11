#!/usr/bin/env python3
"""test_charts.py — R8.13 chart-kit battery (launch spec §3.3 REQ-LB-210
…222, 239…241; ADR-0466), run in CI with every site battery; one leg per
requirement group. `--update-goldens` rewrites golden/charts/."""
import ast
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
ROOT = SITE.parent.parent
sys.path.insert(0, str(SITE))
sys.path.insert(0, str(ROOT / "scripts" / "claims"))

from hhsite import derive, sitekeys  # noqa: E402
from hhsite.components import GuardError  # noqa: E402
from hhsite import sentences as S  # noqa: E402
from hhsite.charts import (audit, axes, envelope, geom, kernel,  # noqa: E402
                           place)

GOLD = SITE / "golden" / "charts"
SD = ROOT / "docs" / "results" / "site-data"
fails = []


def ok(name, msg=""):
    print("test_charts: ok [%s] %s" % (name, msg))


def fail(name, msg):
    fails.append(name)
    print("test_charts: FAIL [%s] %s" % (name, msg), file=sys.stderr)


def report(name, bad, msg):
    if bad:
        fail(name, "; ".join(str(b) for b in bad[:5]))
    else:
        ok(name, msg)


def _sd(name):
    return json.loads((SD / name).read_text())["body"]


def specs():
    """{name: spec}: the committed packets (P2 rates and per-trial cost,
    P4-C arm rates) and one fixture per absence variant."""
    cfg = json.loads((SITE / "config" / "harnesses.json").read_text())
    names, arms = cfg["harnesses"], cfg["arms"]
    tfp = derive.DERIVATIONS["D-3"]["order"](_sd("tfp.json")["harnesses"],
                                             "id")
    out = {"p2-rate": {"axis": "rate", "rows": [
        dict(mono=names[h["id"]]["monogram"], name=names[h["id"]]["name"],
             point=h["theta"]["point"], low=h["theta"]["low"],
             high=h["theta"]["high"], kind="int-open") for h in tfp]},
        "p2-cost": {"axis": "usd-log", "rows": [
            dict(mono=names[h["id"]]["monogram"],
                 name=names[h["id"]]["name"], fmt="usd",
                 point=h["cost"]["per_trial"]["micros"],
                 basis=h["cost"]["per_trial"]["basis"]) for h in tfp]}}
    p4 = _sd("phase4.json")["p4c_completion"]["estimand"]
    gov = p4["contrast"]["members"][0]["fm_interval"]
    out["p4c-rate"] = {"axis": "rate", "rows": [
        dict(mono=arms[a["arm"]["text"]]["monogram"],
             name=arms[a["arm"]["text"]]["name"], point=a["theta_ppm"],
             gov=gov) for a in p4["arms"]]}
    fx = json.loads((SITE / "fixtures" / "charts.json").read_text())
    for k, row in sorted(fx["variants"].items()):
        out["absent-" + k] = {"axis": "rate", "rows": [row]}
    return out


def goldens():
    out = {}
    for name, spec in sorted(specs().items()):
        html, _rows = envelope.pair("fig-" + name, "Golden " + name, spec)
        for svg in re.findall(r"<svg .*?</svg>", html, re.S):
            render = re.search(r'class="ck ck-(\w+)"', svg).group(1)
            out["%s.%s.svg" % (name, render)] = svg + "\n"
    out["p2-rate.figure.html"] = envelope.figure(
        "fig-p2", "Resolve rate by harness", "share of trials resolved",
        specs()["p2-rate"], [("estimand", "per-harness resolve rate")],
        {"sha256": "1b011728", "schema": "hh-comparative-results/1",
         "date": "2026-11-20", "href": None},
        ["needle", "int-open"]) + "\n"
    return out


def leg_goldens(update):
    want = goldens()
    if update:
        GOLD.mkdir(parents=True, exist_ok=True)
        for f in GOLD.glob("*"):
            if f.name not in want:
                f.unlink()
        for n, t in want.items():
            (GOLD / n).write_text(t)
        print("test_charts: goldens rewritten (%d files) — review the "
              "diff before committing" % len(want))
        return
    have = {f.name for f in GOLD.glob("*")}
    bad = sorted(n for n, t in want.items() if not (GOLD / n).is_file()
                 or (GOLD / n).read_text() != t) + sorted(have - set(want))
    report("goldens", ["drift or stale (only --update-goldens with a "
                       "reviewed diff): " + ", ".join(bad)] if bad else [],
           "%d goldens byte-equal (wide + compact per chart; committed "
           "packets and 6 absence variants)" % len(want))


def leg_determinism():
    a = hashlib.sha256("".join(goldens().values()).encode()).hexdigest()
    env = dict(os.environ, PYTHONHASHSEED="12345")
    b = subprocess.run([sys.executable, "-c", (
        "import hashlib,sys;sys.path[:0]=%r;import test_charts as t;"
        "print(hashlib.sha256(''.join(t.goldens().values()).encode())"
        ".hexdigest())") % ([str(SITE / "tests"), str(SITE)],)],
        capture_output=True, text=True, env=env).stdout.strip()
    report("determinism", ["renders differ across processes"] * (a != b),
           "two processes, one digest %s" % a[:12])


# Decimal (software) arithmetic, never float: the log positions only.
DECIMAL_FUNCS = frozenset({"log_pos"})


def _float_hits(paths):
    """REQ-LB-213/216 code audit: no true division, float literal,
    float()/round(), %f format, inline style or var() in the kit."""
    hits = []
    for f in paths:
        tree = ast.parse(Path(f).read_text())
        docs = {id(b.body[0].value) for b in ast.walk(tree)
                if isinstance(b, (ast.Module, ast.FunctionDef))
                and b.body and isinstance(b.body[0], ast.Expr)}
        dec = {id(x) for fn in ast.walk(tree) if isinstance(
            fn, ast.FunctionDef) and fn.name in DECIMAL_FUNCS
            for x in ast.walk(fn)}
        for n in ast.walk(tree):
            if id(n) in docs:
                continue
            if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div) \
                    and id(n) not in dec or (
                    isinstance(n, ast.Constant) and isinstance(n.value, float)
            ) or (isinstance(n, ast.Name) and n.id in ("float", "round")) \
                    or (isinstance(n, ast.Constant) and isinstance(
                        n.value, str) and re.search(
                        r"%[-+ 0#]*\d*(\.\d+)?[fFeEgG]|style=|<style|var\(",
                        n.value)):
                hits.append("%s:%d" % (Path(f).name, n.lineno))
    return hits


def leg_code_audit():
    kit = sorted((SITE / "hhsite" / "charts").glob("*.py"))
    hits = _float_hits([p for p in kit if p.name != "audit.py"])
    viol = derive.audit_source(kit)
    report("code-audit", hits + viol, "%d kit modules: integer geometry, "
           "no float format or style/var(); arithmetic only in "
           "LAYOUT_FUNCS" % len(kit))
    with tempfile.TemporaryDirectory() as td:
        m = Path(td) / "evil.py"
        m.write_text("def f(x):\n    return '%.1f' % (x / 2)\n")
        report("code-audit-mutation", ["float mutation not caught"] * (
            len(_float_hits([m])) < 2), "x / 2 and '%.1f' refused")


def leg_geometry():
    checks = [(geom.half_up(5, 2), 3), (geom.half_up(-5, 2), -2),
              (geom.lin(500000, 0, 1000000, 0, 3880), 1940),
              (geom.lin(-5, 0, 10, 0, 100), 0),
              (geom.log_pos(1000000, 1000, 100000000, 0, 1000), 600),
              (geom.log_pos(34167, 1000, 100000000, 0, 10000), 3067),
              (geom.px(1235), "123.5"), (geom.px(1230), "123"),
              (geom.px(-5), "-0.5"), (geom.text_width("abcde", 13), 390),
              (axes.labels("rate"), ["0%", "25%", "50%", "75%", "100%"]),
              (axes.labels("usd-log")[3], "$1.00")]
    bad = [(i, got, want) for i, (got, want) in enumerate(checks)
           if got != want]
    try:
        geom.log_pos(0, 1000, 100000000, 0, 10)
        bad.append(("log0", "no refusal", "ValueError"))
    except ValueError:
        pass
    report("geometry", bad, "half-up tenths, Decimal log10, 0.6 em widths, "
           "registered D-2 tick labels")


def leg_placer():
    s, w, P = 13, geom.text_width("label", 13), place.place
    b = P([(0, "label"), (100, "other"), (200, "third")], s, 0, 5000)
    c = P([(4800, "toolong")], s, 0, 5000)
    bad = [x for x, good in (
        ("same anchor → second row",
         P([(0, "label"), (0, "other")], s, 0, 5000)
         == [(0, 0, False), (0, 1, False)]),
        ("third collision → leader", b == [(0, 0, False), (100, 1, False),
                                           (100 + w + place.PAD, 1, True)]),
        ("overflow clamps inside with a leader", c[0][1] == 0 and c[0][2]
         and c[0][0] + geom.text_width("toolong", s) <= 5000),
        ("wider than the track → second row",
         P([(0, "x" * 200)], s, 0, 5000)[0][1] == 1),
        ("order-independent", sorted(P([(200, "third"), (0, "label"),
                                        (100, "other")], s, 0, 5000))
         == sorted(b))) if not good]
    report("placer", bad, "colliding fixtures → second row, leader, clamp; "
           "order-independent")


def _render(spec):
    return envelope.pair("fig-m", "m", spec)[0]


def leg_absence():
    sp = specs()
    bad = []
    for k in [k for k in sp if k.startswith("absent-")]:
        h, v = _render(sp[k]), k[len("absent-"):]
        note, glyph = kernel.NO_INTERVAL in h, "m-absent" in h
        if (v == "present" and (glyph or note)) or (v.endswith("interval") and (
                not note or "m-int" in h)) or (v[-8:] not in ("interval", "present")
                and (not glyph or re.search(r'class="m-(needle|int)', h))):
            bad.append("%s: wrong absence rendering" % v)
    cost = _render(sp["p2-cost"])
    if cost.count('class="m-absent"') != 4 or "w4x_unmetered" not in cost:
        bad.append("P2 cost: Pi and Claude Code are not absent in both "
                   "renders")
    keep, src = kernel.absence, "unmetered_basis/point"
    kernel.absence = lambda row: None  # mutation: the predicate removed
    try:  # linear axis: a $0 needle appears; log axis: a typed refusal
        h = _render(sp["absent-unmetered_basis"])
        if not re.search(r'class="m-needle" data-src="[^"]*%s' % src, h):
            bad.append("mutation (Pi $0 mark) drew no $0 needle")
        try:
            _render(sp["p2-cost"])
            bad.append("mutation: $0 on the log axis did not refuse")
        except GuardError:
            pass
    finally:
        kernel.absence = keep
    report("absence", bad, "six variants render glyph+token or 'no interval of "
           "its own'; the Pi $0 mutation fails")


def _page(fig):
    return ('<html lang="en"><body><main><h1>t</h1>%s</main></body></html>'
            % fig)


def leg_provenance():
    fig = goldens()["p2-rate.figure.html"]
    found = audit.audit(_page(fig))
    if any(found.values()):
        fail("provenance", "clean figure: %r" % found)
    nums = [(re.search(r'data-src="[^"]+"', a).group(0),
             (re.search(r'data-fmt="([^"]+)"', a) or re.search("", "")
              ).group(1 if "data-fmt" in a else 0), txt)
            for a, txt in re.findall(r'<text class="num"([^>]*)>([^<]+)<',
                                     fig)
            if re.search(r'data-src="[^"]+" data-sha="[0-9a-f]{64}"', a)]
    table = fig[fig.index("<table"):]
    missing = [n for n in nums if 'class="num" %s' % n[0] not in table
               or ">%s<" % n[2] not in table]
    unreg = [n[1] for n in nums if n[1] not in sitekeys.PRESENTATIONS]
    if not nums or missing or unreg:
        fail("provenance", "labels %d, not repeated in table %r, "
             "unregistered %r" % (len(nums), missing[:2], unreg))
    N, C = '<g class="m-needle"', 'class="m-needle"'
    muts = [  # (leg, old, new): one rule broken per mutation
        ("provenance", N + " data-src", N + " data-x"),
        ("provenance", C, 'class="m-bar"'),
        ("provenance", "60%, 49–65%", "60%, 48–65%"),
        ("provenance", ">25%<", ">30%<"),
        ("provenance", "<line class=\"ck-base\"",
         '<text class="ck-note">12 tasks</text><line class="ck-base"'),
        ("no-third-party", N, '<g style="stroke:red" class="m-needle"'),
        ("no-third-party", N, '<g stroke="var(--ink)" class="m-needle"'),
        ("logos", C, 'class="m-needle series-1"'),
        ("a11y-static", ' role="img"', ""),
        ("a11y-static", ">Resolve rate by harness</title>", ">Rates</title>"),
        ("a11y-static", 'class="ck-key" aria-hidden="true"', 'class="ck-key"'),
        ("a11y-static", '<svg class="ck ck-compact"', '<svg class="ck"'),
        ("provenance", ' data-chart="row"', ""),
        ("provenance", '<p class="subtitle">', '<p data-desc="t">47%</p><p>'),
        ("logos", '>MS</text>', '>ZZ</text>'),
        ("provenance", "<line class=\"ck-base\"",
         '<text class="tok">47</text><line class="ck-base"')]
    missed = [o for leg, o, n in muts
              if not audit.audit(_page(fig.replace(o, n, 1)))[leg]]
    region = envelope.scroll_region("per-task grid", "<p>t</p>")
    if any(audit.audit(region).values()) or not audit.audit(region.replace(
            ' tabindex="0"', ""))["a11y-static"]:
        missed.append("heatmap region labelled + focusable")
    if missed:
        fail("provenance", "audit mutations not caught: %s"
             % ", ".join(missed))
    elif not any(found.values()):
        ok("provenance", "%d labels text.num+data-src/sha+registered fmt, "
           "repeated in the table; %d audit mutations each fail their leg"
           % (len(nums), len(muts)))


def leg_numerals():
    """REQ-LB-221: every plain sentence slot of fmt pct/pts/rng/usd is
    re-formatted by the kit (``kernel.label``/``interval_label``) under
    the template's own governing interval — the texts are identical."""
    reg = S.load(ROOT)
    tpls = {t["id"]: t for t in reg.doc["templates"]}
    plain = json.loads((SD / "plain.json").read_text())["body"]
    packets = {}
    n, bad = 0, []
    for blk in plain["blocks"].values():
        for sent in [s["value"] for k in sorted(blk) for s in (
                blk[k] if isinstance(blk[k], list) else [blk[k]])]:
            for sl in sent.get("slots", []):
                f = sl["fmt"].split("@")[0]
                if f not in ("pct", "pts", "rng", "usd") or \
                        len(sl["src"]) != 1:
                    continue
                path, _, ptr = sl["src"][0].partition("#")
                spec = tpls[sent["tpl"]]["slots"][sl["name"]]
                pk = packets.setdefault(path, json.loads(
                    (ROOT / path).read_text()))
                pat = re.sub(r"\\\{(\w+)\\\}", r"(?P<\1>[^/]+)",
                             re.escape(spec["ptr"]))
                m = re.fullmatch(pat, ptr)
                gov_ptr = spec.get("gov")
                gov = None
                if gov_ptr and gov_ptr != "none" and m:
                    gov = _resolve(pk, gov_ptr.format(**m.groupdict()))
                raw = _resolve(pk, ptr)
                if f == "rng":
                    got = kernel.interval_label(
                        raw, "pct" if spec.get("unit", "pct") == "pct"
                        else "pts")[0]
                elif f == "usd":
                    got = kernel.label({"v": raw}, "usd")[0]
                else:
                    got = kernel.label({"v": raw}, f, gov)[0]
                n += 1
                if got != sl["text"]:
                    bad.append("%s %s: chart %r != sentence %r"
                               % (sent["tpl"], sl["name"], got, sl["text"]))
    p2 = {s["name"]: s["text"] for b in (plain["blocks"]["p2-fp"]["headline"],
                                         plain["blocks"]["p2-fp"]["details"][0])
          for s in b["value"]["slots"]}
    for row in specs()["p2-rate"]["rows"]:  # the chart's own label path
        n += 2
        if "%s for %s" % (kernel.label(row["point"], "pct", kernel.gov_of(
                row))[0], row["name"]) not in p2["rates"] or "%s %s" % (
                row["name"], kernel.interval_label(row["low"], "pct")[0]) \
                not in p2["ivs"]:
            bad.append("P2 %s: chart label/interval not in the sentence"
                       % row["name"])
    report("numerals", bad or ["no slot compared"] * (not n), "%d sentence "
           "slots and P2 chart labels identical (governing interval)" % n)


def _resolve(doc, ptr):
    for t in [t for t in ptr.split("/") if t]:
        doc = doc[int(t)] if isinstance(doc, list) else doc[t]
    return doc


def leg_trace():
    import trace as TR
    fig, seen = goldens()["p2-rate.figure.html"], []
    for label, h, want in (
            ("kit figure", fig, 0), ("bare numeral", fig.replace(
                '<p class="subtitle">', '<p class="subtitle">10 tasks; ', 1), 1),
            ("axis unmarked", fig.replace(' data-axis="rate"', "", 2), 10)):
        st = TR.SiteText()
        st.feed(_page(h))
        free = [x.raw for seg in st.free for x in TR.N.numerals(seg)]
        seen.append((label, len(free)))
        if (len(free) == 0) != (want == 0) or len(free) < want:
            return fail("trace", "%s: %d untraced %r" % (label, len(free),
                                                         free[:4]))
    ok("trace", "kit figure adds 0 untraced numerals; a bare numeral and "
       "an unmarked axis are caught (%r)" % seen[1:])


def leg_css():
    css = "".join((SITE / "assets" / f).read_text()
                  for f in ("site.css", "kit.css"))
    tok = (SITE / "assets" / "tokens.css").read_text()
    need = [
        (r"\.ck text \{[^}]*font: 500 13px", "chart text 13 px"),
        (r"\.ck-wide \{[^}]*max-width: 720px", "wide never above 720 px"),
        (r"@media \(max-width: 600px\) \{\s*\.ck-wide \{ display: none; \}"
         r"\s*\.ck-compact \{ display: block; \}", "one 600 px switch"),
        (r"@media \(max-width: 767px\)", "768 breakpoint"),
        (r"@media \(min-width: 1024px\)", "1024 breakpoint"),
        (r"@media \(min-width: 1080px\)", "1080 breakpoint"),
        (r"\.display-0 \{", "display-0"), (r"--sp-5: 20px", "20 px step"),
        (r"--sp-10: 40px", "40 px step"),
        (r"\.card \{[^}]*border-radius: 6px", "6 px card radius")]
    bad = [lbl for pat, lbl in need if not re.search(pat, css)]
    if re.search(r"@font-face|\.woff2?|\.ttf|\.otf", css + tok):
        bad.append("a font file or @font-face")
    trans = re.findall(r"transition:[^;]*", css)
    rm = css.split("prefers-reduced-motion: no-preference", 1)[-1][:200]
    if len(trans) != 1 or "transition" not in rm or re.search(
            r"\d*\.?\d+m?s", trans[0].replace(".12s", "")):
        bad.append("motion beyond the existing 120 ms transitions")
    from hhsite import pages
    if "kit.css" not in pages.shell("t", "x/", goldens()["p2-rate.figure.html"],
                                    []) or "kit.css" in pages.shell(
            "t", "x/", "<p>t</p>", []):
        bad.append("kit.css not linked exactly where a kit chart is drawn")
    if "series-" in "".join(goldens().values()):
        bad.append("a series token in the launch chart set")
    if not {"HB", "V1", "V7", "MS"} <= kernel.monograms():
        bad.append("P4-C arm / level monograms not registered")
    report("css", bad, "13 px chart type, 720 px cap, one 600 px switch, "
           "600/768/1024/1080 breakpoints, display-0, 20/40 px steps, "
           "6 px radius, system fonts, 120 ms motion, no series token")


def _floor_rows(note, name="model"):
    """One below-floor row on the usd-log axis (R8.31a's spend shape)."""
    from hhsite import sitepages
    src = {"path": "scripts/site/fixtures/charts.json", "ptr": "/floor",
           "sha256": "0" * 64}
    return {"axis": "usd-log", "rows": [dict(
        mono=sorted(sitepages.SPEND_MONOS.values())[0], name=name,
        fmt="usd", point={"v": 500, "src": src}, below_floor=True,
        note_text=note)]}


def leg_floor_note():
    """R8.31c (ADR-0492): a below-floor note lies inside the track in both
    renders — one line where it fits, else two broken at "; " — and the
    kernel refuses a note that cannot fit on two lines or would wrap into
    values already on the second line. At the R8.31a kernel the compact
    render's one-line note ends at 345.4 px against a 330 px track end."""
    from hhsite import sitepages
    note, bad = sitepages.SPEND_FLOOR_NOTE, []
    for render in ("wide", "compact"):
        w, _h, body = kernel.row_chart(_floor_rows(note), render)
        lines = re.findall(r'<text class="ck-note" x="([\d.]+)" y="[\d.]+">'
                           r'([^<]*)</text>', body)
        x1 = kernel.RENDERS[render]["track"][1]
        for x, t in lines:
            end = int(float(x) * 10) + geom.text_width(t, kernel.SIZE)
            if end > x1 or end > w:
                bad.append("%s: note line %r ends at %s px, past the track "
                           "end %s px" % (render, t, geom.px(end),
                                          geom.px(x1)))
        want = 1 if render == "wide" else 2
        if len(lines) != want or " ".join(t for _x, t in lines) != note:
            bad.append("%s: %d note line(s) %r, want %d carrying the note's "
                       "words in order" % (render, len(lines),
                                           [t for _x, t in lines], want))
    for why, spec, says in (
            ("a note that cannot fit on two lines",
             _floor_rows(" ".join(["unbreakable-floor-note"] * 3)),
             "does not fit the track on two lines"),
            ("a wrapped note under values already on the second line",
             _floor_rows(note, name="a row name long enough to drop it"),
             "collide with values on the second line")):
        try:
            kernel.row_chart(spec, "compact")
            bad.append("no GuardError for %s" % why)
        except GuardError as e:
            if says not in str(e):
                bad.append("%s: GuardError for another reason: %s" % (why, e))
    report("floor-note", bad, "the below-floor note inside the track in "
           "both renders (two lines at 340); two GuardError refusals")


def leg_keys():
    """R8.17 (DF-R8.13-2): every legend key draws inside its 24 × 12
    viewBox — no primitive point outside and no text; the pre-fix bound
    key (its note at y 18) and a tall needle fail the same check."""
    from hhsite.charts import marks
    bad = []
    for name in marks.MARKS:
        t = audit._Tree()
        t.feed(marks.legend_icon(name))
        key = next(n for n in t.root.all() if "ck-key" in n.cls())
        bad.extend("%s: %s" % (name, f) for f in audit.key_overflow(key))
    old = [('<svg class="ck-key" aria-hidden="true" viewBox="0 0 24 12">'
            '<g class="m-%s">%s</g></svg>' % (n, marks.shape(n, x0, x1, 60)))
           for n, x0, x1 in (("bound", 40, 200), ("needle", 120, 120),
                             ("floor", 40, 200))]
    caught = 0
    for h in old:
        t = audit._Tree()
        t.feed(h)
        caught += bool(audit.key_overflow(next(
            n for n in t.root.all() if "ck-key" in n.cls())))
    if caught != len(old):
        bad.append("the pre-fix bound/needle/floor keys pass key_overflow")
    if not audit.audit(old[0])["a11y-static"]:
        bad.append("the page audit misses an overflowing key")
    report("keys", bad, "%d legend keys inside their viewBox; the pre-fix "
           "bound, needle and floor keys fail" % len(marks.MARKS))


def main(argv):
    if argv not in ([], ["--update-goldens"]):
        print("test_charts: usage: test_charts.py [--update-goldens]",
              file=sys.stderr)
        return 2
    leg_goldens(bool(argv))
    if argv:
        return 0
    for leg in (leg_determinism, leg_code_audit, leg_geometry, leg_placer,
                leg_absence, leg_provenance, leg_numerals, leg_trace,
                leg_css, leg_keys, leg_floor_note):
        leg()
    if fails:
        print("test_charts: FAIL — %s" % ", ".join(fails), file=sys.stderr)
        return 1
    print("test_charts: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
