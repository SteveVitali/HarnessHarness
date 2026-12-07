"""reader — the reader pages and the shared chrome R8.15 adds (launch spec
§3.3 REQ-LB-201/202/238/248, §6.1 REQ-LE-008/010; note 48 F4, F16; note 55
F8, F14; ADR-0468): the phase strip, ``/how-to-read/`` with its annotated
specimen, ``/404.html``, and the About page's three disclosure blocks —
the terms record, the Claude Code disclosure and the non-affiliation
statement.

Every number these pages show is a cited span: the specimen is chart (a)
drawn from the published phase-2 record, its values cited to the packet
like any published value (R8.21c, ADR-0476, amending REQ-LB-238; the
retired presentation fixture ``fixtures/specimen.json`` feeds no page, and
check-site refuses its marks, names, citation and values in a public
build), the terms dates cite the terms record, and the Claude Code
version and the quoted statement cite the admission record. No logo or wordmark of any
vendor appears; names are plain text (REQ-LE-010).
"""
import hashlib
import html
import html.parser as html_parser
import json
import re
from pathlib import Path

from .charts import audit, kernel
from .components import ESC, prov_attrs, stamp

ROOT = Path(__file__).resolve().parents[3]
# R8.21c (ADR-0476): the retired fixture specimen — no page reads it; the
# leak check below refuses its marks, names, path and values in public
SPECIMEN_REL = "scripts/site/fixtures/specimen.json"
TERMS_REL = "docs/results/terms-record.json"
ADMISSION_REL = "crates/hh-runner/tests/fixtures/r6_22/claude-code.json"
# the admission record's members the disclosure renders (REQ-LE-008)
CC_VERSION = "/harness/version"
CC_STATEMENT = "/harness/legal/qx26/disclosure"
CC_UNMODIFIED = "/harness/legal/qx26/unmodified_pinned_binary"
GATEWAY_TERM = "claude-code-llm-gateway"  # its terms-record entry
UNMODIFIED = "run unmodified as published by Anthropic"
# the retired specimen's label: the plain words the REQ-XF-142 public
# scans refuse
SPECIMEN_LABEL = "specimen — fixture-labelled values, not a result"
# R8.21c (REQ-LB-238 as amended by ADR-0476): the specimen annotates chart
# (a) of the published phase-2 record; its region names that phase
SPECIMEN_PHASE = "phase-2"
SPECIMEN_FIG = "fig-anatomy"
PUBLISHED_LABEL = ("specimen — a figure from a published record, annotated: "
                   "every value is the record's own, cited")


_SHAS = {}


def _sha(rel):
    if rel not in _SHAS:
        _SHAS[rel] = hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()
    return _SHAS[rel]


def _src(rel, ptr, sha):
    return {"path": rel, "ptr": ptr, "sha256": sha}


def cite(rel, ptr, text, sha=None, cls=""):
    """A span displaying a record member verbatim, with its pointer."""
    return '<span%s%s>%s</span>' % (
        ' class="%s"' % cls if cls else "",
        prov_attrs(_src(rel, ptr, sha or _sha(rel))), ESC(str(text)))


# ── the phase strip (REQ-LB-202; note 48 F4) ───────────────────────────
def phase_strip(path, states, prefix):
    """P1 · P2 · P3 · P4 under the header of every phase page, each with
    its disposition stamp (glyph + verbatim text) — the same states the
    home experiments list shows — and aria-current on the page's phase."""
    items = []
    for n in (1, 2, 3, 4):
        ph = "phase-%d" % n
        cur = "" if not path.startswith(ph + "/") else (
            ' aria-current="page"' if path == ph + "/" else
            ' aria-current="true"')  # a sub-page sits inside the phase
        items.append('<li><a href="%s%s/"%s>P%d</a>%s</li>'
                     % (prefix, ph, cur, n, states[ph]))
    return ('<nav class="phase-strip" aria-label="Phases"><div class="shell">'
            '<ol>%s</ol></div></nav>' % "".join(items))


def kicker(n, head):
    """REQ-LB-206 (note 48 F5): a phase page's head kicker — the phase,
    then the date and gate of the head publication record as spans citing
    that record (never packet-inherited metadata); a typed line when no
    record publishes the phase."""
    if head is None:
        return ('<p class="page-kicker">Phase %d · internal — no publication '
                'record</p>' % n)
    rel, doc = head
    sha = _sha(rel)
    # R8.17 (DF-R8.15-4): the date is the head record's recorded_at —
    # when that record was written (a restore or a supersession can
    # postdate the first publication), so the lead word says so
    # R8.21c (DF-G41-1 item 1): the four items read as separate lines on
    # a phone (kit.css .ki/.sep); the text is unchanged
    return ('<p class="page-kicker"><span class="ki">Phase %d</span>'
            '<span class="sep"> · </span><span class="ki">current '
            'publication record, recorded %s</span><span class="sep"> · '
            '</span><span class="ki">gate %s</span><span class="sep"> · '
            '</span><span class="ki"><code>%s</code></span></p>'
            % (n, cite(rel, "/recorded_at", doc["recorded_at"], sha),
               cite(rel, "/gate_row", doc["gate_row"], sha),
               ESC(rel.rsplit("/", 1)[-1])))


def with_kicker(html, kick, stamp_html):
    """F5's page head: the kicker above the h1, the phase's disposition
    stamp right under it (never inside the disclosure)."""
    head, rest = html.split("<h1", 1)
    h1, tail = rest.split("</h1>", 1)
    return "".join((head, kick, "<h1", h1, '</h1><p class="page-stamps">%s'
                    '</p>' % stamp_html, tail))


def with_strip(html, strip, prefix):
    """The strip sits between the site header and the banner (F5 order:
    header → phase strip → Scope & caveats); its rules live in kit.css,
    which the page then links (pages that do not show it never carry
    the bytes — REQ-LB-025)."""
    if 'assets/kit.css"' not in html:
        html = html.replace("</head>", '<link rel="stylesheet" href="%s'
                            'assets/kit.css"></head>' % prefix, 1)
    return html.replace("</header>", "</header>" + strip, 1)


# ── /how-to-read/ (REQ-LB-238; note 48 F16) ────────────────────────────
def specimen_spec():
    """The retired fixture specimen's row spec (R8.15): read only by
    ``specimen_leaks``, so the public build is checked against every
    mark, name and value it once carried — it renders nowhere."""
    doc = json.loads((ROOT / SPECIMEN_REL).read_text())
    sha = _sha(SPECIMEN_REL)
    rows = []
    for i, r in enumerate(doc["rows"]):
        row = {"mono": r["mono"], "name": r["name"]}
        for k in ("point", "low", "high"):
            if k in r:  # a typed absence carries no src (F19 shape)
                row[k] = dict(r[k], src=_src(SPECIMEN_REL, "/rows/%d/%s"
                                             % (i, k), sha)) \
                    if "v" in r[k] else dict(r[k])
        for k in ("kind", "point_mark"):
            if k in r:
                row[k] = r[k]
        rows.append(row)
    return {"axis": "rate", "rows": rows}, {
        "sha256": "…" + sha[-8:], "schema": doc["schema"], "date": "",
        "href": None}


CALLOUTS = (
    ("needle", "Needle", "the point estimate."),
    ("int", "Solid interval", "the recorded test separated this arm from "
     "the reference."),
    ("int-open", "Outline interval", "the recorded test did not separate "
     "it; an outline is never a claim."),
    ("ext", "Hollow diamond and dashed whisker", "an external reference "
     "(the HF board), drawn in the outline register: a different serving "
     "setup, never an HH measurement."),
    ("rail", "Receipt rail", "the packet's short sha256, schema and date, "
     "linking to the record at the source commit."),
    ("table", "How to read this, and the data table", "the estimand, "
     "interval and source in words, and every value as text."),
    ("stamp", "Disposition stamp", "a glyph and the record's verbatim "
     "text, never colour alone."),
    ("absent", "Typed absence", "a dotted ring and its token stand where a "
     "value is missing, with the reason it is missing."))

READING = (
    ("“not confirmed” is not “confirmed”",
     "A held-out test that does not confirm says so; its interval shows "
     "how far the data could go either way, a difference of zero "
     "included."),
    ("“the test separated none” is not “they perform alike”",
     "Not separating arms means the data cannot tell them apart at the "
     "registered level, not that they were shown to match."),
    ("Exploratory is not confirmatory",
     "An exploration estimate was selected from the same data that "
     "produced it; only a pre-registered held-out test confirms."),
    ("A post-hoc completion is labelled as one",
     "When a fold was completed after its window, the page says so and "
     "keeps the executed fold as history."))

STAMP_WORDS = (
    ("verified", "a recorded check passed as registered"),
    ("inconclusive", "the record does not settle the question"),
    ("withheld", "the value exists in a record but is not shown here"),
    ("failed", "a registered check failed"),
    ("infra", "an infrastructure fault, excluded from scoring"),
    ("unresolved", "an outcome without a disposition yet"),
    ("absent", "no record exists yet; the gate it awaits is named"),
    ("flagged", "an integrity flag awaiting or after review"))


# the retired region mark in any quoting (R8.21c review)
_FIXTURE_MARK = re.compile(r"data-specimen\s*=\s*[\"']?fixture")


def specimen_leaks(files):
    """Findings over {name: text} of a public build — the retired fixture
    specimen's marks, row names, path, and every displayed or raw fixture
    value, in text, attributes or data (one rule for check-site and the
    battery). The fixture's values appear nowhere in a public build; the
    published-figure specimen (ADR-0476) carries none of its marks."""
    spec, _receipt = specimen_spec()
    marks = [SPECIMEN_REL, "fig-specimen", SPECIMEN_LABEL]
    marks.extend(r["name"] for r in spec["rows"])
    shown, raw = set(), set()
    for r in spec["rows"]:
        raw.update(str(r[k]["v"]) for k in ("point", "low", "high")
                   if "v" in r.get(k, {}))
    for _label, cells in kernel.table_rows(spec):
        for text, _html in cells:
            shown.update(re.findall(r"\d+", text))
    pats = [re.compile(r"(?<![\w.])%s(?:\.0+)?(?=\s?(?:%%|percent)|[–-]\d+"
                       r"\s?%%|\s?to\s\d+\s?%%)" % n) for n in sorted(shown)]
    pats.extend(re.compile(r"(?<![0-9a-fA-F])%s(?![0-9a-fA-F])" % n)
                for n in sorted(raw))
    out = []
    for name, text in sorted(files.items()):
        out.extend("%s: specimen content %r" % (name, m)
                   for m in marks if m in text)
        out.extend("%s: specimen content %r" % (name, m.group(0))
                   for m in _FIXTURE_MARK.finditer(text))
        out.extend("%s: specimen value %r" % (name, m.group(0))
                   for m in (p.search(text) or p.search(html.unescape(
                       re.sub(r"<[^>]+>", "", text))) for p in pats) if m)
    return out


def _names(rows):
    """'MS mini-swe-agent, CC Claude Code and PI Pi' — the rows' labels."""
    names = ["%s %s" % (r["mono"], r["name"]) for r in rows]
    return " and ".join((", ".join(names[:-1]), names[-1])) \
        if len(names) > 1 else "".join(names)


def _where(key, spec, stamp_html, prefix):
    """(instance?, html): where callout ``key`` points in the annotated
    figure, or — when the figure has no instance of the mark — a reading-
    guide line naming where it appears; never an invented value."""
    if spec is None:  # no figure in this build: only the token is here
        return (key == "absent", "Here: the token in place of the figure "
                "above." if key == "absent" else "Not in this build: the "
                "figure it would point at is absent (the token above says "
                "why).")
    rows = spec.get("rows", [])
    valued = [r for r in rows if not kernel.absence(r)]
    picks = {"needle": valued,
             "int": [r for r in valued if r.get("kind") == "int"],
             "int-open": [r for r in valued if r.get("kind") == "int-open"],
             "ext": [r for r in rows if r.get("kind") == "ext-int"
                     or r.get("point_mark") == "ext-pt"],
             "absent": [r for r in rows if kernel.absence(r)]}
    lines = {"needle": "the tick on the row of %s.",
             "int": "the filled bar on the row of %s.",
             "int-open": "the outlined bar on the row of %s.",
             "ext": "the row of %s, labelled (external).",
             "absent": "the row of %s."}
    if picks.get(key):
        return True, "In this figure: " + ESC(lines[key] % _names(picks[key]))
    if key == "rail":
        return True, ("In this figure: the receipt column beside the chart "
                      "(under its table on a phone) — the packet’s short "
                      "sha256, its schema and a link to it.")
    if key == "table":
        return True, ("In this figure: the “How to read this” line under "
                      "the chart, and the table under that.")
    if key == "stamp" and 'data-stamp="' in stamp_html:
        return True, ("In this figure: the stamp above the chart — the "
                      "phase’s recorded disposition, quoted from its "
                      "packet.")
    return False, {
        "needle": "Not in this figure: no arm here has a value.",
        "int": "Not in this figure: the recorded test separated no arm "
               "here, so no interval is drawn solid; where one is, the "
               "figure’s legend lists the solid key.",
        "int-open": "Not in this figure: every interval here is drawn "
                    "solid.",
        "ext": "Not in this figure: chart (a) is drawn from HH’s own "
               "record, and the line under it names the external "
               "reference’s absence. The <a href=\"%sexternal/\">external "
               "reference page</a> draws its rows this way, labelled "
               "(external), once a publication record pins them." % prefix,
        "stamp": "Not in this figure: the phase carries no recorded "
                 "disposition here.",
        "absent": "Not in this figure: every arm here has a value. The "
                  "<a href=\"#typed-absences\">typed-absence table</a> "
                  "below lists each token and what it means."}[key]


SPECIMEN_ABSENT = {  # why the region holds no figure: (token, reason)
    "unpublished": ("not_yet_available", "the figure this section annotates "
                    "is drawn from a published record, and no publication "
                    "record pins its phase in this build"),
    "shape": ("not_computed", "the figure this section annotates is drawn "
              "per arm, and its phase's packet in this build records no "
              "per-arm members")}


def specimen_section(fig=None, spec=None, stamp_html="", source_html="",
                     prefix="", absent="unpublished"):
    """The annotated specimen (REQ-LB-238 as amended by ADR-0476; GATE
    DECISIONS 2026-12-03T17:27:22Z "Real published figure"): ``fig`` is
    chart (a) rendered from the published phase-2 record (``spec`` its row
    spec), under that record's kicker (``source_html``) and the phase's
    cited disposition stamp — one implementation in both profiles. With no
    figure the region holds a typed absence with its reason (``absent``,
    a ``SPECIMEN_ABSENT`` key). Each numbered callout points at its
    instance in the figure, or reads as a guide line naming where the
    mark appears; the figure itself carries no numbered markers (the
    callouts name the marks in words)."""
    if fig is None:
        tok, why = SPECIMEN_ABSENT[absent]
        body = ('<p class="specimen-absent"><code class="tok">%s</code> — '
                '%s.</p>' % (tok, why))
    else:
        body = '%s<p class="specimen-stamp">%s</p>%s' % (
            source_html, stamp_html, fig)
    items = []
    for key, name, meaning in CALLOUTS:
        inst, where = _where(key, None if fig is None else spec,
                             stamp_html, prefix)
        items.append('<li data-callout="%s" data-instance="%s"><b>%s</b> — '
                     '%s <span class="callout-where">%s</span></li>'
                     % (key, "figure" if inst else "guide", ESC(name),
                        ESC(meaning), where))
    return "".join((
        '<h2>Anatomy of a figure</h2>',
        '<p class="prose">The figure below is chart (a) as its results page '
        'renders it, from the published record. The numbered notes after '
        'it point at each mark it draws, and say where to find the marks '
        'it does not draw.</p>',
        '<div class="specimen" data-specimen="published" data-phase="%s">'
        '<p class="specimen-label">%s</p>%s</div>'
        % (SPECIMEN_PHASE, ESC(PUBLISHED_LABEL), body),
        '<ol class="anatomy">%s</ol>' % "".join(items)))


_GENERATED = ("data-src", "data-inputs", "data-tpl", "data-slot",
              "data-label-srcs", "data-axis", "data-desc", "data-count")


_VOID = frozenset(("area", "base", "br", "col", "embed", "hr", "img",
                   "input", "link", "meta", "source", "track", "wbr"))


class _FreeText(html_parser.HTMLParser):
    """Visible text of one region outside cited or generated elements —
    the claims trace's own reading of a page (``scripts/claims/trace.py``
    ``SiteText.GENERATED``): a cited span is the provenance leg's, an axis
    or a desc the chart audit's."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.free = [], []

    def handle_starttag(self, tag, attrs):
        if tag in _VOID:  # never on the stack: it has no end tag
            return
        a = dict(attrs)
        gen = any(k in a for k in _GENERATED) or tag in ("script", "style")
        self.stack.append((tag, gen or bool(self.stack and
                                            self.stack[-1][1])))

    def handle_endtag(self, tag):
        while self.stack and self.stack.pop()[0] != tag:
            continue

    def handle_data(self, d):
        if not (self.stack and self.stack[-1][1]):
            self.free.append(d)


SPECIMEN_RE = re.compile(r'<div class="specimen" data-specimen="published" '
                         r'data-phase="([a-z0-9-]+)">(.*?)<ol class='
                         r'"anatomy">(.*?)</ol>', re.S)


def specimen_uncited(page):
    """R8.21c (ADR-0476): numerals in the specimen region and its callouts
    outside every cited or generated element — an uncited specimen value
    (R8.12's one tokenizer; one rule for check-site and the battery)."""
    m = SPECIMEN_RE.search(page)
    if m is None:
        return []
    p = _FreeText()
    p.feed("".join(m.group(2, 3)))
    return ["specimen value %r outside a cited span" % n.raw
            for n in audit._numerals(" ".join(p.free))]


def how_to_read_body(absent_phrases, prefix="", specimen=""):
    """``specimen`` — the annotated-figure section (``specimen_section``),
    the same in both profiles; the typed-absence table, the reading guide
    and the stamps legend follow it."""
    absent_rows = "".join(  # code.tok: the glossary links each token
        '<tr><td><code class="tok">%s</code></td><td>%s</td></tr>'
        % (ESC(tok), ESC(words)) for tok, words in sorted(
            absent_phrases.items()))
    return "".join((
        '<h1 class="display-2">How to read this site</h1>',
        '<h2>Every number has a receipt</h2><p class="prose">Each value on '
        'these pages is rendered from a committed, hash-pinned record and '
        'carries a pointer to the member it came from. The calibration '
        'block at the foot of every page names the source commit, the '
        'packet-set digest and the command that recomputes the site. Add '
        '<code>#open=all</code> to a page address to open every collapsed '
        'section at once.</p>',
        specimen,
        '<h2 id="typed-absences">Typed absences</h2><p class="prose">A '
        'missing value is never '
        'a blank or a zero: a token names why it is missing, and each '
        'token links to its glossary entry.</p><div class="table-wrap">'
        '<table class="data"><thead><tr><th>token</th><th>in plain words, '
        'the value …</th></tr></thead><tbody>%s</tbody></table></div>'
        % absent_rows,
        '<h2>Reading a result</h2><dl class="reading-guide">%s</dl>' % "".join(
            '<div><dt>%s</dt><dd>%s</dd></div>' % (ESC(a), ESC(b))
            for a, b in READING),
        '<h2>Scope &amp; caveats</h2><p class="prose">Each results page '
        'opens with one collapsed disclosure holding every label that '
        'scopes its results: the evidence class shows while it is closed, '
        'and the full record keeps each label verbatim. It is collapsed so '
        'the result leads, and it prints expanded.</p>',
        '<h2>Stamps legend</h2><dl class="stamps">%s</dl>' % "".join(
            '<div><dt>%s</dt><dd>%s</dd></div>' % (stamp(k, k), ESC(w))
            for k, w in STAMP_WORDS)))


# ── /404.html (REQ-LB-201/244) ─────────────────────────────────────────
def not_found_body(copy, base):
    nf = copy["not_found"]
    return ('<h1 class="display-2">%s</h1><p class="prose">%s</p><ul>%s</ul>'
            % (ESC(nf["title"]), ESC(nf["text"]), "".join(
                '<li><a href="%s%s">%s</a></li>' % (base, href, ESC(name))
                for name, href in nf["links"])))


# ── About: terms, Claude Code, non-affiliation (REQ-LE-008/010/017) ────
def terms_section(doc):
    """Every terms-record entry by URL with its date (DF-R8.3-1; REQ-LE-
    017): each cell cites the record member it displays."""
    sha = _sha(TERMS_REL)
    rows = []
    for i, t in enumerate(doc["terms"]):
        j, last = list(enumerate(t["retrievals"]))[-1]  # the latest read
        rows.append(
            '<tr data-term="%s"><td>%s</td><td><a href="%s">%s ↗</a></td>'
            '<td>%s</td><td>%s</td></tr>'
            % (ESC(t["id"]), cite(TERMS_REL, "/terms/%d/party" % i,
                                  t["party"], sha),
               ESC(t["url"]), cite(TERMS_REL, "/terms/%d/document" % i,
                                   t["document"], sha),
               cite(TERMS_REL, "/terms/%d/date_text" % i, t["date_text"],
                    sha),
               cite(TERMS_REL, "/terms/%d/retrievals/%d/to" % (i, j),
                    last["to"], sha)))
    return ('<h2 id="terms">Terms we read</h2><p class="prose">%s</p>'
            '<div class="table-wrap"><table class="data"><thead><tr>'
            '<th>party</th><th>document</th><th>date</th><th>last read</th>'
            '</tr></thead><tbody>%s</tbody></table></div>'
            '<p class="small">From the terms record %s.</p>'
            % (cite(TERMS_REL, "/disclaimer", doc["disclaimer"], sha),
               "".join(rows), '<code>%s</code>' % TERMS_REL))


def claude_code_section(terms_doc, heading="h2"):
    """The Claude Code disclosure (REQ-LE-008, Q-L17; note 55 F8): plain-
    text name and version, run unmodified (only while the admission
    record attests it), non-affiliation and non-endorsement, and the
    statement verbatim with its URL and latest retrieval date — the
    statement and version from the admission record, the URL and date
    from the terms record."""
    adm = json.loads((ROOT / ADMISSION_REL).read_text())
    q = adm["harness"]["legal"]["qx26"]
    sha = _sha(ADMISSION_REL)
    i, t = next((i, t) for i, t in enumerate(terms_doc["terms"])
                if t["id"] == GATEWAY_TERM)
    j, last = list(enumerate(t["retrievals"]))[-1]  # the latest read
    tsha = _sha(TERMS_REL)
    ran = ("%s%s" % (UNMODIFIED, ": the pinned binary, no Claude account, "
                     "a black-box arm only" if all(q.get(k) is True for k in (
                         "no_claude_account", "black_box_arm_only")) else "")
           if q.get("unmodified_pinned_binary") is True else
           "run as its admission record describes")
    return (
        '<%s id="claude-code">Claude Code</%s>'
        '<p class="prose">Claude Code %s was %s. HarnessHarness is not '
        'affiliated with, endorsed by or partnered with Anthropic; Claude '
        'Code is named here in plain text only, to identify what we ran. '
        'HarnessHarness does not ship, host or offer Claude Code: anyone '
        'who runs it supplies and credentials it themselves.</p>'
        '<p class="prose">The phase 2 experiments ran Claude Code against a '
        'non-Claude model through the HarnessHarness model proxy, a use '
        'Anthropic does not support; their results are kept as '
        'recorded. The admission record states, from Anthropic\'s page '
        'cited below:</p>'
        '<blockquote class="disclosure">%s</blockquote>'
        '<p class="small">Source: <a href="%s">%s ↗</a>, retrieved %s '
        '(the terms record).</p>'
        % (heading, heading, cite(ADMISSION_REL, CC_VERSION,
                                  adm["harness"]["version"], sha), ran,
           cite(ADMISSION_REL, CC_STATEMENT, q["disclosure"], sha),
           ESC(t["url"]), cite(TERMS_REL, "/terms/%d/url" % i, t["url"],
                               tsha),
           cite(TERMS_REL, "/terms/%d/retrievals/%d/to" % (i, j),
                last["to"], tsha)))


def non_affiliation(copy):
    """One sentence naming every vendor and project referenced (REQ-LE-
    010; note 55 F14), from the copy table."""
    return ('<h2 id="non-affiliation">Names and marks</h2><p class="prose">'
            '%s</p>' % ESC(copy["about"]["non_affiliation"]))
