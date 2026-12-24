#!/usr/bin/env python3
"""test_reader.py — R8.15 (launch spec §3.3 REQ-LB-201…209/238/243…245/248,
§3.1 REQ-LB-014/015/025/129, §6.1 REQ-LE-008/010; note 48 F4–F6, F16,
F18; ADR-0468): home, IA, reader pages, metadata and disclosures.

Legs over a real internal and public build:
  url-map    the F4 page map: §9.2 + /external/, /how-to-read/, /glossary/,
             /404.html; Appendix F F-01's manifest line
  nav        six-item primary nav, footer, aria-current; no "HF … board"
  strip      a phase strip with four stamps on every phase page only
  home       hero, three findings cards (registered sentence, mini-chart,
             block link, receipt), strip, experiments list, teaser
  copy       the copy table lints; each REQ-LB-208/209 mutation refuses
  reader     /how-to-read/ specimen (R8.21c, ADR-0476: chart (a) of the
             published phase-2 record, cited; callouts at their instances),
             absences, stamps; /glossary/ families
  public-specimen  the same specimen in public; nothing of the retired
             fixture specimen (marks, names, values, citations) in any
             public file; the public scan and the leak check each refuse a
             forced leak; an uncited specimen numeral is named
  about      terms entries, Claude Code disclosure, names; /404.html
  meta       head set, sitemap, robots, OG card and touch icon
  template   F5 order on every results page; History last
  css-js     ≤ 600 px nav row, the mini render, #open=all, CSP unchanged
  r818       the review run-1 fixes (R8.18): wrap, table scroll, stamps,
             axis ink, pipeline rail, grid tracks, glyph title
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

from hhsite import meta, pages, raster, reader, sitepages, tokparse  # noqa
from hhsite.values import Refusal  # noqa: E402
import build  # noqa: E402

fails = 0


def expect(name, cond, msg):
    global fails
    if cond:
        print("test_reader: ok [%s] %s" % (name, msg))
    else:
        fails += 1
        print("test_reader: FAIL [%s] %s" % (name, msg), file=sys.stderr)


def render(tmp, profile):
    inputs, digest, bodies = build.emit_bodies()
    out = Path(tmp) / profile
    sitepages.build(out, inputs, digest, bodies, profile=profile,
                    publications=build.load_publications(inputs))
    return out, {str(p.relative_to(out)): p.read_text()
                 for p in out.rglob("*.html")}


def leg_url_map(t):
    paths = [u for u, _t, _a, _s in pages.URL_MAP]
    for need in ("external/", "how-to-read/", "glossary/"):
        expect("url-map", need in paths and need + "index.html" in t,
               "%s in URL_MAP and built" % need)
    expect("url-map", pages.NOT_FOUND_PATH == "404.html" and "404.html" in t,
           "/404.html built beside the URL map")
    man = (ROOT / "docs/tickets/00_MANIFEST.md").read_text()
    expect("url-map", re.search(r"F-01.*REQ-XF-114", man) is not None,
           "Appendix F F-01 (REQ-XF-114 amendment) line in the manifest")


def leg_nav(t):
    expect("nav", [n for n, _h in pages.NAV] == [
        "Findings", "Experiments", "External reference", "Method", "Spend",
        "Data"], "primary nav: Findings · Experiments · External reference "
           "· Method · Spend · Data")
    expect("nav", [n for n, _h in pages.FOOTER] == [
        "How to read", "Glossary", "Limits", "Changelog", "About"],
        "footer: How to read · Glossary · Limits · Changelog · About")
    nav = lambda h: re.search(r'<nav class="site-nav".*?</nav>', h).group(0)
    expect("nav", 'href="./" aria-current="page">Findings' in nav(
        t["index.html"]) and 'aria-current="true">Experiments' in nav(
        t["phase-2/index.html"]) and 'aria-current="page"' not in nav(
        t["phase-2/index.html"]), "Findings is the page on home; a phase "
        "page sits inside Experiments (aria-current=true)")
    expect("nav", not any(re.search(r"(?i)\bhf\b.*board", n)
                          for n, _h in pages.NAV + pages.FOOTER),
           "no nav label names the HF board")
    expect("nav", all('<nav class="foot-nav"' in h and 'how-to-read/">How '
                      'to read' in h for h in t.values()),
           "every page's footer links the reader pages")


def leg_strip(t):
    for rel, h in t.items():
        has = '<nav class="phase-strip"' in h
        if rel.startswith("phase-") and "/trial/" not in rel:
            m = re.search(r'<nav class="phase-strip".*?</nav>', h, re.S)
            cur = "page" if rel.count("/") == 1 else "true"
            ok_ = m and len(re.findall(r'class="stamp ', m.group(0))) == 4 \
                and 'href="%s%s/" aria-current="%s">P%s' % (
                    pages._prefix(rel[:-10]), rel.split("/")[0], cur,
                    rel[6]) in m.group(0) \
                and m.group(0).count("aria-current") == 1 \
                and h.find("</header>") < m.start() < h.find('class="banner"')
            if not ok_:
                expect("strip", False, "%s: strip with four stamps, its "
                       "phase current, between header and banner" % rel)
                return
        elif has:
            expect("strip", False, "%s: a strip off a phase page" % rel)
            return
    expect("strip", True, "every phase page carries P1–P4 with stamps; no "
           "other page (trial records included) does")


def leg_home(t, tp):
    h = t["index.html"]
    cp = meta.load()
    expect("home", "<h1 class=\"display-1\">%s</h1>" % cp["hero"]["title"]
           in h and cp["hero"]["eyebrow"] in h, "the F6 hero from the copy "
           "table")
    expect("home", sitepages.EXTERNAL_LABEL in h.split("</div>", 30)[0] or
           h.find(sitepages.EXTERNAL_LABEL) - h.find("the HF board →") < 200,
           "the HF-board CTA is followed by A2's external label")
    cards = re.findall(r'<article class="card finding"(.*?)</article>', h,
                       re.S)
    expect("home", len(cards) == 3, "three findings cards")
    for c, spec in zip(cards, cp["findings"]["cards"]):
        good = (spec["kicker"] in c and spec["title"] in c and
                'data-pick="%s"' % spec["pick"] in c and
                '<figure class="fig ck-fig ck-mini"' in c and
                'href="%s#result-%s"' % (spec["href"], spec["block"]) in c
                and 'class="receipt"' in c)
        tgt = t[spec["href"] + "index.html"]
        expect("home", good and 'id="result-%s"' % spec["block"] in tgt,
               "card %s: kicker, title, %s sentence, mini, block link "
               "(target id present), receipt" % (spec["id"], spec["pick"]))
    order = [h.find(x) for x in ('id="findings"', 'class="strip steps"',
                                 'id="experiments"', 'data-unit="external"',
                                 'class="dont-claim"')]
    expect("home", -1 not in order and order == sorted(order),
           "order: findings, how we work, experiments, external teaser, "
           "don't-claim")
    expect("home", "Channels" not in h and "<h2>Readings" not in h and
           len(re.findall(r'<section class="card span-3 tile"><h3>P\d', h))
           == 4, "the experiments list replaces Channels/Readings")
    expect("home", '<ul class="readings">' in h and "slot " in h,
           "each published phase's readings inside its experiment")
    pub = tp["index.html"]
    expect("home", pub.count('<article class="card finding"') == 3,
           "public: the three cards render (live or typed absent)")
    # R9.3 (REQ-LB-207; DF-R8.15-2): card 1's mini draws chart (a)'s spec,
    # so with the external unit live it carries the HF markers, A2's
    # fixed label beside them, and no absence line
    for which, page in (("internal", h), ("public", pub)):
        mini = re.search(r'<figure class="fig ck-fig ck-mini" id="mini-p2">'
                         r'.*?</figure>', page, re.S)
        m = mini.group(0) if mini else ""
        expect("home", m.count('class="ck-ext-row"') == 2 * len(
            re.findall(r'<td class="name">[^<]* high \(external\)</td>', m))
            > 0 and 'class="m-ext-pt"' in m and 'class="m-ext-int"' in m
            and html.escape(sitepages.EXTERNAL_LABEL) in m and
            'data-absent="external"' not in m,
            "%s: card 1's mini carries the HF markers (m-ext-pt, m-ext-int) "
            "in '(external)' rows with A2's fixed label, no absence line"
            % which)
    # R8.31b (ADR-0490): the spend total inside the experiments section
    # (before the external teaser), only through spend.total@1, with
    # CL-17's register caveat and the /spend/ link in its paragraph
    reg_rows = json.loads((ROOT / "scripts/claims/register.json")
                          .read_text())["claims"]
    cl17 = next(r for r in reg_rows if r["id"] == "CL-17")
    for which, page in (("internal", h), ("public", pub)):
        sm = sitepages.SPEND_RE.findall(page)
        at = page.find('data-unit="spend"')
        expect("home", len(sm) == 1 and page.find('id="experiments"') < at
               < page.find('data-unit="external"') and
               sm[0][2] == sitepages.SPEND_TPL == cl17["templates"][0] and
               all(c in sm[0][5] for c in cl17["caveat"]) and
               sitepages.SPEND_CAVEAT in cl17["caveat"],
               "%s: the spend total in the experiments section, through "
               "%s, with CL-17's caveat and the /spend/ link"
               % (which, sitepages.SPEND_TPL))
    gl = json.loads((ROOT / "scripts/glossary.json").read_text())["entries"]
    terms = re.search(r'<dl class="terms">(.*?)</dl>', pub, re.S)
    expect("home", terms is not None and all(
        '<dd id="gl-%s">%s</dd>' % (e["id"], html.escape(e["short"]))
        in terms.group(1) for e in gl if e["id"] in sitepages.HOME_TERMS)
        and {"withheld", "unavailable", "refused"} <= set(sitepages.HOME_TERMS)
        and '<dt>withheld{…}</dt><dd id="gl-withheld">' in terms.group(1),
        "the home's term list defines withheld{…}, unavailable{…} and "
        "refused{…} from the glossary source")
    # R8.24 (REQ-LC-208; ADR-0482): the README findings block is the public
    # home's cards — each title and sentence equal, in card order
    readme = (ROOT / "README.md").read_text()
    blk = readme.split("<!-- findings:begin -->")[1] \
        .split("<!-- findings:end -->")[0]
    groups = [g.strip().split("\n") for g in blk.strip().split("\n\n")]
    cards = re.findall(r'<article class="card finding".*?</article>', pub,
                       re.S)
    caption = json.loads((ROOT / meta.COPY_REL).read_text())["findings"][
        "caption"]
    same = len(cards) == len(groups) - 1 == 3 and groups[-1] == [caption]
    for c, g in zip(cards, groups):
        h3 = re.search(r"<h3[^>]*>(.*?)</h3>", c, re.S)
        s = re.search(r'<p class="plain"[^>]*>(.*?)</p>', c, re.S)
        m = re.match(r"^-\s+(.*?)\s+<!--", g[-1])
        same = same and len(g) == 2 and h3 and s and m and \
            html.unescape(re.sub("<[^>]+>", "", h3.group(1))) == \
            g[0].strip("*") and \
            html.unescape(re.sub("<[^>]+>", "", s.group(1))) == m.group(1)
    expect("home", bool(same), "the README findings titles and sentences "
           "equal the public home's cards, in order, then the registered caption")


def leg_copy():
    lex = json.loads((ROOT / meta.LEXICON_REL).read_text())
    doc = json.loads((ROOT / meta.COPY_REL).read_text())
    expect("copy", meta.lint(doc, lex) == [], "the committed copy lints")
    muts = (("every call receipted", "the REQ-LB-208 hero wording"),
            ("results that replicated", "a replicat* form"),
            ("did not hold up, the best arm", "a plain_banned word"),
            ("guaranteed recompute", "a banned word"),
            ("an HF board comparison", "an HF board without its label"),
            ("Try it in five minutes, 5 steps", "a numeral in copy"))
    for text, what in muts:
        bad = json.loads(json.dumps(doc))
        bad["strip"]["steps"][0]["text"] = text
        expect("copy", meta.lint(bad, lex) != [], "mutation refuses: %s"
               % what)
    bad = json.loads(json.dumps(doc))
    bad["meta"]["pages"]["phase-1/"][0] = "x" * 61
    expect("copy", meta.lint(bad, lex) != [], "mutation refuses: a title "
           "over sixty characters")
    bad = json.loads(json.dumps(doc))
    bad["meta"]["pages"]["phase-1/"][1] = bad["meta"]["pages"]["data/"][1]
    expect("copy", meta.lint(bad, lex) != [], "mutation refuses: a shared "
           "description")
    # R8.31b (ADR-0490): the Phase 2 caveat pin — the card over
    # p2-fp/headline carries the registered sentence's own clause
    reg = json.loads((ROOT / meta.SENTENCES_REL).read_text())
    clause = meta.caveat_clause(reg)
    expect("copy", clause == "does not show that they perform alike",
           "the pin reads the registered sentence's trailing clause")
    bad = json.loads(json.dumps(doc))
    card = next(c for c in bad["findings"]["cards"]
                if (c["block"], c["pick"]) == meta.CAVEAT_CARD)
    card["title"] = card["title"].replace(", which " + clause, "")
    errs = meta.lint(bad, lex, reg)
    expect("copy", len(errs) == 1 and "Phase 2 caveat" in errs[0],
           "mutation refuses: the Phase 2 title without the caveat (%s)"
           % errs)
    reg2 = json.loads(json.dumps(reg))
    for x in reg2["templates"]:
        if x["id"] == meta.CAVEAT_TPL:
            x["string"] = x["string"].split("; this does not show")[0] + "."
    expect("copy", meta.caveat_clause(reg2) is None and
           meta.lint(doc, lex, reg2) != [], "mutation refuses: a registry "
           "whose sentence lost its caveat clause")


def _specimen(h):
    m = reader.SPECIMEN_RE.search(h)
    return (m.group(1), m.group(2), m.group(3)) if m else (None, "", "")


def leg_reader(t):
    """R8.21c (REQ-LB-238 as amended, ADR-0476): the internal page holds
    the published-figure specimen — chart (a) of the phase-2 record, every
    value a cited span of that record — and no fixture."""
    h = t["how-to-read/index.html"]
    inputs, _d, bodies = build.emit_bodies()
    p2 = next(i for i in inputs if i.id == "p2-fp")
    tfp = json.loads(bodies["tfp.json"])["body"]
    ph, region, notes = _specimen(h)
    srcs = re.findall(r'data-src="([^"#]+)#', region)
    expect("reader", ph == reader.SPECIMEN_PHASE and 'id="%s"'
           % reader.SPECIMEN_FIG in region and html.escape(
               reader.PUBLISHED_LABEL) in region and srcs.count(p2.path) > 0 and set(srcs) <= {
               p2.path, "docs/results/publication/" + re.search(
                   r"<code>([^<]+)</code></span></p>", region).group(1)},
           "the specimen is chart (a) of the published phase-2 record: "
           "every value cites p2-fp (%d spans), the kicker its head "
           "record" % srcs.count(p2.path))
    expect("reader", reader.specimen_uncited(h) == [] and
           reader.SPECIMEN_REL not in h and "fixture" not in
           h.split("<main", 1)[1].split("</main>", 1)[0].lower(),
           "no uncited specimen numeral; no fixture path, label or word")
    rows = sitepages.phasefigs.rates_p2(tfp)["rows"]
    want = {"needle": True, "int": any(r["kind"] == "int" for r in rows),
            "int-open": any(r["kind"] == "int-open" for r in rows),
            "ext": False, "rail": True, "table": True, "stamp": True,
            "absent": False}
    got = dict(re.findall(r'<li data-callout="([a-z-]+)" '
                          r'data-instance="(figure|guide)">', notes))
    expect("reader", [k for k, _n, _m in reader.CALLOUTS] == list(got) and
           all(got[k] == ("figure" if v else "guide")
               for k, v in want.items()),
           "eight numbered callouts, each at its instance in the figure or "
           "a guide line where the figure has none (%s)"
           % ", ".join("%s=%s" % kv for kv in got.items()))
    expect("reader", 'href="#typed-absences"' in notes and
           '<h2 id="typed-absences">' in h, "the typed-absence callout "
           "points at the typed-absence table")
    no_fig = reader.specimen_section(prefix="../")
    expect("reader", "<figure" not in no_fig and "data-src" not in no_fig
           and '<code class="tok">not_yet_available</code>' in no_fig and
           no_fig.count('data-instance="figure"') == 1 and
           'data-callout="absent" data-instance="figure"' in no_fig,
           "a build whose phase is not live holds the typed absence: no "
           "figure, no citation; the token is the only instance")
    # the gate (review finding): a live phase with no publication record
    # (internal), and a packet with no per-arm members, each hold their
    # own typed absence — never a "published record" label over a figure
    pk = {"p2-fp": {"path": p2.path, "sha256": "0" * 64,
                    "schema": "hh-comparative-results/1"}}
    shape = dict(bodies, **{"tfp.json": json.dumps({"body": dict(
        tfp, harnesses=None)})})
    head = ("docs/results/publication/x.json", {})
    unrec = sitepages.specimen_html(bodies, pk, "0" * 40, True, None, "")
    noarm = sitepages.specimen_html(shape, pk, "0" * 40, True, head, "")
    expect("reader", "<figure" not in unrec + noarm and
           '<code class="tok">not_yet_available</code>' in unrec and
           '<code class="tok">not_computed</code>' in noarm,
           "no record heading the phase → not_yet_available; no per-arm "
           "members → not_computed; neither draws a figure")
    absent = json.loads((SITE / "config/sentences.json").read_text())[
        "absent_phrases"]
    expect("reader", all(">%s</code>" % k in h for k in absent),
           "the typed-absence table covers every absent phrase")
    expect("reader", len(re.findall(r'class="stamp ', h.split(
        "Stamps legend")[1])) == 8 and "Reading a result" in h,
           "the reading guide and all eight stamps")
    g = t["glossary/index.html"]
    entries = json.loads((ROOT / "scripts/glossary.json").read_text())[
        "entries"]
    expect("reader", all('id="g-%s"' % e["id"] in g for e in entries) and
           'aria-label="Glossary families"' in g and
           all('id="family-%s"' % e["family"] in g for e in entries) and
           g.count('data-src="scripts/glossary.json#/entries/') ==
           len(entries), "/glossary/: family index, every entry under "
           "#g-<id>, each definition cited")


def leg_public_specimen(out, t):
    """R8.21c (ADR-0476): the public page holds the same published-figure
    specimen while a record publishes phase 2; nothing of the retired
    fixture specimen (marks, names, values, citations) reaches any public
    file, and REQ-XF-142's refusals still catch a forced leak."""
    files = {str(p.relative_to(out)): p.read_text(errors="replace")
             for p in out.rglob("*") if p.is_file()}
    expect("public-specimen", reader.specimen_leaks(files) == [],
           "no retired-specimen mark, name, citation or value in %d public "
           "files" % len(files))
    h = files["how-to-read/index.html"]
    from hhsite import publication
    recs, _e = publication.load_dir(ROOT)
    pub = _specimen(h)
    expect("public-specimen", pub[0] == reader.SPECIMEN_PHASE and (
        ('id="%s"' % reader.SPECIMEN_FIG in pub[1]) == any(
            d["phase"] == reader.SPECIMEN_PHASE for _r, d in recs)) and
        pub == _specimen(t["how-to-read/index.html"]),
        "public /how-to-read/ holds the specimen figure iff a record "
        "publishes its phase, byte-equal to the internal one (no profile "
        "fork)")
    expect("public-specimen", "fixture" not in h.split("<main", 1)[1].split(
        "</main>", 1)[0].lower() and reader.specimen_uncited(h) == [] and
        all(x in h for x in ("Typed absences", "Reading a result",
                             "Stamps legend")),
        "public /how-to-read/: no fixture word, no uncited specimen "
        "numeral; the absence table, guide and legend")
    leak = h.replace('<p class="specimen-label">', '<p class="specimen-label">'
                     '%s ' % reader.SPECIMEN_LABEL, 1)
    try:
        sitepages._public_scan(leak, "how-to-read/")
        refused = False
    except Refusal:
        refused = True
    expect("public-specimen", refused and reader.specimen_leaks(dict(
        files, **{"how-to-read/index.html": leak})) != [],
        "a forced leak of the fixture label: the REQ-XF-142 scan refuses "
        "it, the leak check names it")
    for what, rel, text in (
            ("a fixture row name", "how-to-read/index.html", h.replace(
                "MS mini-swe-agent", "SB specimen arm B, separated", 1)),
            ("the fixture path", "how-to-read/index.html", h.replace(
                "</main>", "<code>%s</code></main>" % reader.SPECIMEN_REL)),
            ("the fixture region mark", "how-to-read/index.html", h.replace(
                'data-specimen="published"', 'data-specimen="fixture"')),
            ("a value in text on another page", "404.html", "82% (71% to "
             "92%)"), ("a value split by markup", "404.html",
             "<b>82</b>&#37;"),
            ("a value in an attribute", "how-to-read/index.html",
                       '<p title="51%">x</p>'),
            ("a raw value in data", "site-data/x.json", "[510000]")):
        expect("public-specimen", reader.specimen_leaks({rel: text}) != [],
               "caught: %s" % what)
    uncited = h.replace("In this figure: the tick", "In this figure: at "
                        "58%, the tick", 1)
    expect("public-specimen", reader.specimen_uncited(uncited) != [] and
           reader.specimen_uncited(h.replace(
               "</ol>", "<li><span data-src=\"x#/y\">58%</span></li></ol>",
               1)) == [], "an uncited numeral in a callout is named; a cited "
           "span is not")


def leg_fixes(t):
    """Behaviours the two reviews asked to be guarded by a test."""
    inputs, _d, bodies = build.emit_bodies()
    card = meta.load()["findings"]["cards"][0]
    live = {"phase-2": True}
    expect("fixes", "data-absent=\"external\"" in sitepages._mini(
        card, bodies, live) and "data-absent=\"external\"" not in
        sitepages._mini(card, bodies, live, ext_live=True),
        "card 1's absence line shows only while the external unit is not "
        "live")
    expect("fixes", "m-ext-" not in sitepages._mini(card, bodies, live),
           "card 1 draws no HF marker while the external unit is not live")
    spec_fig = re.search(r'<figure class="fig ck-fig" id="%s">.*?</figure>'
                         % reader.SPECIMEN_FIG, t["how-to-read/index.html"],
                         re.S)
    expect("fixes", spec_fig is not None and "not pinned" not in
           spec_fig.group(0) and 'data-absent="external"' not in
           spec_fig.group(0) and "m-ext-" not in spec_fig.group(0),
           "the HH-only specimen states no false external absence (R9.3)")
    h = t["how-to-read/index.html"]
    absent = json.loads((SITE / "config/sentences.json").read_text())[
        "absent_phrases"]
    expect("fixes", all(re.search(r'<a class="gloss"[^>]*><code class="tok">'
                                  r'%s</code></a>' % re.escape(k), h)
                        for k in absent), "every typed-absence token links "
           "to its glossary entry")


def leg_about(t):
    a = t["about/index.html"]
    terms = json.loads((ROOT / reader.TERMS_REL).read_text())["terms"]
    expect("about", all('href="%s"' % x["url"] in a and x["date_text"] in a
                        for x in terms), "every terms-record entry by URL "
           "with its date (DF-R8.3-1)")
    adm = json.loads((ROOT / reader.ADMISSION_REL).read_text())
    cc = a[a.find('id="claude-code"'):]
    expect("about", adm["harness"]["version"] in cc and reader.UNMODIFIED
           in cc and html.escape(adm["harness"]["legal"]["qx26"][
               "disclosure"]) in cc
           and "not affiliated with, endorsed by or partnered with "
           "Anthropic" in cc and "llm-gateway.md" in cc,
           "#claude-code: version, run unmodified, statement verbatim, "
           "non-affiliation, URL and retrieval date")
    expect("about", 'id="claude-code"' in t["method/index.html"],
           "Method carries the disclosure too (REQ-LE-008)")
    expect("about", "<img" not in a and not re.search(
        r'(?:class|id|src|alt)="[^"]*logo', a, re.I),
           "no logo or wordmark image")
    nf = t["404.html"]
    expect("about", all(u.startswith(("https://", "#")) for u in re.findall(
        r'(?<![-\w])(?:href|src)="([^"]+)"', nf)),
        "/404.html links only absolutely (served at any depth)")


def leg_meta(out, t, tmp):
    origin = meta.site_origin()
    h = t["phase-2/index.html"]
    for tag in ('<link rel="canonical" href="%sphase-2/">' % origin,
                '<meta property="og:url" content="%sphase-2/">' % origin,
                '<meta property="og:image" content="%sassets/og.png">'
                % origin, 'twitter:card" content="summary_large_image"',
                'media="(prefers-color-scheme: dark)"', "apple-touch-icon"):
        expect("meta", tag in h, "head carries %s" % tag[:48])
    sm = (out / "sitemap.xml").read_text()
    locs = set(re.findall(r"<loc>%s([^<]*)</loc>" % re.escape(origin), sm))
    want = {(r[:-10] if r.endswith("index.html") else r)
            for r, x in t.items() if r != "404.html"
            and 'content="noindex"' not in x}
    expect("meta", locs == want and not any("/trial/" in u for u in locs),
           "sitemap = the indexable pages (%d), no trial page" % len(want))
    rob = (out / "robots.txt").read_text().splitlines()
    expect("meta", "Sitemap: %ssitemap.xml" % origin in rob and
           "Disallow: /*/trial/" in rob, "robots: sitemap line, trial "
           "disallow")
    og = (out / "assets/og.png").read_bytes()
    tok = tokparse.parse((SITE / "assets/tokens.css").read_text())
    again = raster.og_png(tok, lines=(sitepages.og_tagline(),
                                      origin.split("://")[1].rstrip("/")))
    expect("meta", og == again and og[16:24] == (1200).to_bytes(4, "big") +
           (630).to_bytes(4, "big"), "og.png 1200×630, byte-stable")
    try:
        raster.og_png(tok, lines=(["Keep the 58 receipts."], "x"))
        digit = False
    except ValueError:
        digit = True
    expect("meta", digit, "the OG font has no digit: a numeral refuses")
    ti = (out / "assets/apple-touch-icon.png").read_bytes()
    expect("meta", ti[16:24] == (180).to_bytes(4, "big") * 2,
           "apple-touch-icon 180×180")
    head = meta.head("phase-2/", "x", "../")
    mut = head.replace("%sassets/og.png" % origin, "assets/og.png")
    expect("meta", 'og:image" content="https://' in head and
           'og:image" content="https' not in mut, "the relative og:image "
           "mutation is visible to the meta leg (absolute required)")


def leg_template(t):
    for rel, h in t.items():
        if 'class="scope"' not in h:
            continue
        marks = [h.find('class="site-head"'), h.find('<details class="scope"'),
                 h.find("<h1"), h.find('<footer class="calib"')]
        if -1 in marks or marks != sorted(marks):
            expect("template", False, "%s: F5 order" % rel)
            return
    h2 = re.findall(r"<h2[^>]*>(.*?)</h2>", sitepages.strip_unit_fragments(
        t["phase-4/index.html"]))
    expect("template", h2[-1].startswith("History"), "F5 order on every "
           "results page; /phase-4/'s History band is last")


def leg_kicker(t):
    from hhsite import publication
    recs, _e = publication.load_dir(ROOT)
    heads = publication.chain_heads(recs)
    good = True
    for n in (1, 2, 3, 4):
        h = t["phase-%d/index.html" % n]
        k = re.search(r'<p class="page-kicker">(.*?)</p><h1', h, re.S)
        st = re.search(r'</h1><p class="page-stamps"><span data-src="([^"#]+)'
                       r'#[^"]*"[^>]*><span class="stamp ', h)
        good = good and st is not None
        rel, doc = heads["phase-%d" % n]
        good = good and k is not None and all(
            'data-src="%s#/%s"' % (rel, m) in k.group(1) and
            html.escape(str(doc[m])) in k.group(1)
            for m in ("recorded_at", "gate_row"))
    expect("kicker", good, "each phase overview's kicker cites its head "
           "publication record's date and gate, above the h1; a cited "
           "disposition stamp under it")
    strip = re.search(r'<nav class="phase-strip".*?</nav>',
                      t["phase-4/index.html"], re.S).group(0)
    expect("kicker", strip.count('data-src="') == 4 and
           "not confirmed; interval includes 0" in strip,
           "the strip's stamps are the phases' cited dispositions")


def leg_css_js():
    css = (SITE / "assets/site.css").read_text()
    kit = (SITE / "assets/kit.css").read_text()
    expect("css-js", re.search(r"@media \(max-width: 600px\) \{ \.site-nav "
                               r"\{[^}]*nowrap[^}]*overflow-x: auto", css)
           and ".ck-mini .ck-compact { display: block; }" in kit,
           "≤ 600 px: one scrollable nav row; minis show the compact render")
    js = (SITE / "assets/site.js").read_text()
    expect("css-js", "open=all" in js and "hashchange" in js and
           "d.open = true" in js, "site.js opens every <details> on "
           "#open=all")
    expect("css-js", pages.CSP.startswith("default-src 'self'; script-src "
                                          "'self' 'sha256-%s'") and
           pages.THEME_INIT.count(";") == 3, "CSP and the one hashed inline "
           "script unchanged")


def leg_review_fixes(t):
    """R8.18: the defects review run 1's probe found stay fixed (the
    rendered proof is scripts/site/review/shoot.py, outside CI)."""
    css = (SITE / "assets/site.css").read_text()
    kit = (SITE / "assets/kit.css").read_text()
    expect("r818", "main { overflow-wrap: break-word; }\n.calib, .banner, :not(td) > "
           ".stamp > .stamp-text { overflow-wrap: anywhere; }" in css
           and "table.data td" not in css.split("overflow-wrap: anywhere")[0]
           .rsplit("\n", 1)[-1] and ".figure-body { flex: 1; min-width: 0; "
           "overflow-x: auto; }" in css and
           "@media (max-width: 1079px) { :not(.table-wrap) > table.data { "
           "display: block; overflow-x: auto; } }" in css and
           "background: var(--panel); max-width: 100%; }" in css and
           ".stamp {" in css and "nowrap" not in css.split(".stamp {")[1]
           .split("}")[0] and ".needle-fig { display: inline-block; max-width: 100%; height: auto; }"
           in css, "A1/A2: tokens wrap, bare data tables scroll below "
           "1080 px, stamps and needle figures fit their box")
    expect("r818", ".subsec .kv { padding: var(--sp-1) 0;" in kit and "margin-left: "
           ".5em; }" in css.split(".calib dd {")[1].split("\n")[0]
           and "\ndiv.absent { border" in css and "\n.absent {" not in css,
           "polish: packet member tables read as rows; calibration labels "
           "and values never run together; an absent stamp is not drawn "
           "as an absent block")
    expect("r818", ".needle-fig .axis-label { fill: var(--ink-2); }" in css,
           "A5: needle-figure axis labels are inked in both themes")
    rail = "@media (max-width: 767px) { .pipeline { grid-template-columns: 1fr"
    expect("r818", kit.find(rail) > kit.find(".pipeline { list-style") > 0
           and kit.count("grid-template-columns: repeat(3, minmax(0, 1fr))")
           == 1, "L: the pipeline's phone rail follows its base rule; "
           "findings-grid tracks shrink (reflow at 320)")
    expect("r818", all("<title>HarnessHarness glyph</title>" in h
                       for h in t.values()),
           "A6: every page's brand glyph carries a <title>")
    expect("r818", ".card > .ck-fig, .specimen > .ck-fig { margin-inline: "
           "calc(-1 * var(--sp-4)); }" in kit, "A7: a chart in a padded card "
           "or the specimen renders 1:1 at 768 px")
    page = ('<link rel="stylesheet" href="../assets/site.css"></head>'
            '<main></main>')
    got = sitepages.with_fragment(page, '<svg class="ck ck-wide"></svg>')
    expect("r818", '<link rel="stylesheet" href="../assets/kit.css">' in got
           and sitepages.with_fragment(page, "<p></p>").count("kit.css")
           == 0, "A8: a spliced chart fragment links kit.css (the /spend/ "
           "rollup's chart (f)); a plain fragment does not")


def main():
    with tempfile.TemporaryDirectory(prefix="hh-reader-test.") as tmp:
        out, t = render(tmp, "internal")
        pub, tp = render(tmp, "public")
        leg_url_map(t)
        leg_nav(t)
        leg_strip(t)
        leg_home(t, tp)
        leg_copy()
        leg_reader(t)
        leg_public_specimen(pub, t)
        leg_fixes(t)
        leg_about(t)
        leg_meta(out, t, tmp)
        leg_template(t)
        leg_kicker(t)
        leg_css_js()
        leg_review_fixes(t)
    print("test_reader: %s" % ("FAIL" if fails else "OK"))
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
