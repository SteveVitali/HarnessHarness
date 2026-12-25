"""meta — the generator-copy table and the per-page head set (R8.15;
launch spec §3.3 REQ-LB-207/208/243/244, §3.1 REQ-LB-014; note 48 F6,
F18; ADR-0468).

``scripts/site/config/copy.json`` (``hh-site-copy/1``) is the one table of
generator copy: the home hero, CTAs, card kickers and titles, the
how-we-work strip, the experiments list, the external teaser and every
page's title and description. It is linted at load — a bad table refuses
the build — and check-site's lexicon and labels legs scan it again.

The head set (F18) is built from the table and the declared site origin
(``origins.json`` ``site_origin``): canonical, Open Graph and Twitter
fields with absolute URLs, two ``theme-color`` metas and the icons. Meta
fields carry no numeral at all: they cannot carry ``data-src``, so a
result number there would go stale silently. ``sitemap.xml`` lists the
indexable pages; ``lastmod`` comes only from a publication record.
"""
import json
import re
from pathlib import Path

from . import origins, tokparse
from .values import Refusal

SCHEMA = "hh-site-copy/1"
COPY_REL = "scripts/site/config/copy.json"
LEXICON_REL = "scripts/claims-lexicon.json"
TITLE_MAX, DESC_MAX = 60, 160
TITLE_SUFFIX = " · HarnessHarness results"
OG_SIZE = (1200, 630)
OG_TEXT_WIDTH = 760  # the card's text column at scale 5 (raster.og_png)
TOUCH_ICON = 180
NOT_FOUND = "404.html"
# REQ-LB-208: never on the site — the record does not support either. The
# forms live in the lexicon's `site_forbidden` list (the one banned-phrase
# source, ADR-0468; R9.5 moved them out of this module, ADR-0513).
# REQ-LB-209 / REQ-XC-014 — the one HF label rule (check-site's labels leg
# and the copy lint; CC1). Ruled reading, GATE DECISIONS
# 2026-12-08T02:07:57Z "Keep spec text (Recommended)" (R8.22b, ADR-0481):
# an "HF … board/leaderboard/figure" string is followed within 200
# characters by A2's label or "different serving setup"; its clause ends
# at a real sentence end — terminal punctuation, then whitespace and a
# capital, or the end of the text — never at a version or URL dot
# (v0.1.12, huggingface.co); a mention inside A2's own label text is not
# a new mention.
_HF = re.compile(r"(?i)\b(hf|hugging\s?face)\b")
HF_WINDOW = 200
# the clause after a mention: up to its sentence end, at most 440
# characters (the board word's window and the label's window, 2 × 200, and
# the words themselves) — regex bounds, no position arithmetic (REQ-LB-237)
_HF_CLAUSE = re.compile(r"[\s\S]{0,440}?(?=[.!?](?:\s+[A-Z]|\s*$))"
                        r"|[\s\S]{0,440}")
_HF_BOARD = re.compile(r"(?i)board|figure")
_HF_LABEL = re.compile(r"(?i)[\s\S]{0,200}?(?:external prior|"
                       r"different serving setup)")
_ROOT = Path(__file__).resolve().parents[3]
_CACHE = {}
# R8.31b (ADR-0490): the Phase 2 caveat sits where a reader meets the
# result. The findings card over this block and headline carries, in its
# title, the registered sentence's own trailing clause ("…; this does not
# show that they perform alike."); the README findings block and the
# write-up take the title from here through their generators.
SENTENCES_REL = "scripts/site/config/sentences.json"
CAVEAT_CARD = ("p2-fp", "headline")
CAVEAT_TPL = "cmp.headline.none_separated@1"
_CAVEAT_RE = re.compile(r";\s*this\s+(does not show [^.;]+)\.\s*$")


def caveat_clause(registry):
    """The trailing caveat of ``CAVEAT_TPL`` in a sentences.json document
    ("does not show that they perform alike"), or None."""
    t = next((x for x in registry.get("templates", [])
              if x.get("id") == CAVEAT_TPL), None)
    m = _CAVEAT_RE.search(t.get("string", "")) if t else None
    return m.group(1) if m else None


def caveat_errors(doc, registry):
    """The pin: errors when the Phase 2 card's title lacks the clause."""
    clause = caveat_clause(registry)
    if clause is None:
        return ["copy: %s carries no trailing 'this does not show' caveat"
                % CAVEAT_TPL]
    cards = [(i, c) for i, c in enumerate(doc["findings"]["cards"])
             if (c.get("block"), c.get("pick")) == CAVEAT_CARD]
    if not cards:
        return ["copy: no findings card over %s/%s" % CAVEAT_CARD]
    return ["copy/findings/cards/%d/title: the Phase 2 caveat %r is "
            "missing (R8.31b)" % (i, clause)
            for i, c in cards if clause not in c.get("title", "")]


def _numerals(text):
    """R8.12's one claims tokenizer (REQ-LH-044), loaded on first use."""
    if "numerals" not in _CACHE:
        import importlib.util
        f = _ROOT / "scripts" / "claims" / "numerals.py"
        spec = importlib.util.spec_from_file_location("hh_numerals", f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _CACHE["numerals"] = mod.numerals
    return _CACHE["numerals"](text)


def forbidden_forms(root=None):
    """REQ-LB-208's forms as (phrase, prefix) pairs, read from the
    lexicon's `site_forbidden` (cached per checkout)."""
    root = Path(root or _ROOT)
    key = ("forbidden", str(root))
    if key not in _CACHE:
        lex = json.loads((root / LEXICON_REL).read_text())
        _CACHE[key] = tuple(
            (e, False) if isinstance(e, str)
            else (e["phrase"], bool(e.get("prefix")))
            for e in lex["site_forbidden"])
    return _CACHE[key]


def forbidden_hits(text, root=None):
    """REQ-LB-208's forms on a visible string (prefix-aware)."""
    out = []
    for phrase, prefix in forbidden_forms(root):
        pat = r"(?i)\b%s%s" % (re.escape(phrase), r"\w*" if prefix else r"\b")
        out.extend(m.group(0) for m in re.finditer(pat, text))
    return out


def hf_unlabelled(text):
    """REQ-LB-209 / REQ-XC-014 (the ruled reading above): each HF mention
    whose clause names a board, leaderboard or figure within 200
    characters, and is not followed — inside that clause, within 200
    characters after the board/figure word — by A2's label or "different
    serving setup" (or "external prior"). Returns the offending strings."""
    from .records import EXTERNAL_LABEL
    own = [(m.start(), m.end())
           for m in re.finditer(re.escape(EXTERNAL_LABEL), text)]
    out = []
    for m in _HF.finditer(text):
        if any(a <= m.start() < b for a, b in own):
            continue  # A2's label text names HF; it is not a board mention
        clause = _HF_CLAUSE.match(text, m.end()).group(0)
        board = _HF_BOARD.search(clause, 0, HF_WINDOW)
        if board is None:
            continue
        if _HF_LABEL.match(clause, board.end()) is None:
            out.append("".join((m.group(0), clause[:board.end()]))[:60])
    return out


def strings(doc):
    """Every copy string with its JSON pointer (hrefs excluded)."""
    out = []

    def walk(o, ptr):
        if isinstance(o, str):
            if not ptr.endswith(("/href", "/block", "/pick", "/mini",
                                 "/id", "/kind", "/schema", "/note")) \
                    and not re.search(r"/links/\d+/1$", ptr):
                out.append((ptr, o))
        elif isinstance(o, dict):
            for k in sorted(o):
                walk(o[k], "%s/%s" % (ptr, k))
        elif isinstance(o, list):
            for i, v in enumerate(o):
                walk(v, "%s/%d" % (ptr, i))
    walk(doc, "")
    return out


def lint(doc, lexicon, registry=None):
    """Errors of an hh-site-copy/1 table ([] when clean); ``registry`` is
    the sentences.json document the caveat pin reads (default: this
    checkout's)."""
    from .sentences import _word_hits  # the plain lexicon's matcher
    errs = []
    if doc.get("schema") != SCHEMA:
        return ["copy: schema %r != %s" % (doc.get("schema"), SCHEMA)]
    for k in ("hero", "findings", "strip", "experiments", "teaser",
              "dont_claim", "about", "not_found", "meta"):
        if k not in doc:
            errs.append("copy: missing %r" % k)
    if errs:
        return errs
    pb = lexicon.get("plain_banned", {})
    words = [*lexicon["banned"], *lexicon["record_banned"],
             *lexicon["site_banned"], *pb.get("all", [])]
    for ptr, s in strings(doc):
        for e in words:
            if _word_hits(e, s):
                errs.append("copy%s: banned phrase %r" % (
                    ptr, e if isinstance(e, str) else e["phrase"]))
        for h in forbidden_hits(s):
            errs.append("copy%s: REQ-LB-208 form %r" % (ptr, h))
        for h in hf_unlabelled(s):
            if not ptr.startswith("/hero/ctas/"):
                errs.append("copy%s: HF board without the external label "
                            "(REQ-LB-209): %r" % (ptr, h))
        if _numerals(s):
            errs.append("copy%s: numeral %r — numbers come from records, "
                        "never copy" % (ptr, _numerals(s)[0].raw))
    # the hero title is the OG card's tagline (REQ-LB-245): the bitmap font
    # must carry every character and each sentence must fit the card
    from . import raster
    for line in doc["hero"]["title"].split(". "):
        if any(ch not in raster.FONT for ch in line) or \
                raster.text_width(line, 5) > OG_TEXT_WIDTH:
            errs.append("copy: hero sentence %r has a character the OG font "
                        "lacks or does not fit the card" % line)
    for c in doc["hero"]["ctas"]:
        if hf_unlabelled(c["text"]) and not c.get("external_label"):
            errs.append("copy: CTA %r needs the external label" % c["text"])
    if registry is None:
        registry = json.loads((_ROOT / SENTENCES_REL).read_text())
    errs.extend(caveat_errors(doc, registry))
    pages = doc["meta"]["pages"]
    table = [*pages.items(), *doc["meta"]["families"].items()]
    for path, (title, desc) in table:
        if len(title.replace("{id}", "")) > TITLE_MAX:
            errs.append("copy: title of %r over %d characters"
                        % (path, TITLE_MAX))
        if len(desc.replace("{id}", "")) > DESC_MAX:
            errs.append("copy: description of %r over %d characters"
                        % (path, DESC_MAX))
    for which in (0, 1):
        vals = [v[which] for v in pages.values()]
        dup = sorted({v for v in vals if vals.count(v) > 1})
        if dup:
            errs.append("copy: %s not unique: %r"
                        % (("title", "description")[which], dup[0]))
    return errs


def load(root=None):
    """The linted copy table (cached per checkout); a bad table refuses."""
    root = Path(root or _ROOT)
    key = ("copy", str(root))
    if key not in _CACHE:
        doc = json.loads((root / COPY_REL).read_text())
        lex = json.loads((root / LEXICON_REL).read_text())
        errs = lint(doc, lex, json.loads((root / SENTENCES_REL).read_text()))
        if errs:
            raise Refusal("copy table: %s" % "; ".join(errs[:3]))
        _CACHE[key] = doc
    return _CACHE[key]


def site_origin(root=None):
    """The declared own origin (``origins.json`` ``site_origin``)."""
    root = Path(root or _ROOT)
    key = ("origin", str(root))
    if key not in _CACHE:
        _CACHE[key] = origins.load(root)["site_origin"]
    return _CACHE[key]


def _paper(root):
    key = ("paper", str(root))
    if key not in _CACHE:
        t = tokparse.parse((root / "scripts" / "site" / "assets" /
                            "tokens.css").read_text())
        _CACHE[key] = (t["light"]["paper"], t["dark"]["paper"])
    return _CACHE[key]


def page_meta(path, fallback_title, root=None):
    """(title, description) of a page path: the table entry, else its
    family's pattern filled with the path's own identifier."""
    m = load(root)["meta"]
    if path in m["pages"]:
        return tuple(m["pages"][path])
    for pre, (t, d) in sorted(m["families"].items(), key=lambda x:
                              (len(x[0]), x[0]), reverse=True):
        if path.startswith(pre) and path != pre:
            ident = path[len(pre):].strip("/")
            return t.replace("{id}", ident), d.replace("{id}", ident)
    # a path outside the table (a unit test's ad-hoc page): the caller's
    # title and the site description — the meta leg fails a duplicate
    # description on any built page, so a real page cannot ship this
    return fallback_title, m["pages"][""][1]


def head(path, fallback_title, prefix, root=None):
    """The F18 head set for one page (REQ-LB-243): every URL absolute
    from the declared origin, the icons relative to the page."""
    from html import escape as esc
    root = Path(root or _ROOT)
    origin = site_origin(root)
    title, desc = page_meta(path, fallback_title, root)
    url = "%s%s" % (origin, path)
    img = "%sassets/og.png" % origin
    alt = load(root)["meta"]["image_alt"]
    light, dark = _paper(root)
    tags = [
        "<title>%s%s</title>" % (esc(title), TITLE_SUFFIX),
        '<meta name="description" content="%s">' % esc(desc),
        '<link rel="canonical" href="%s">' % esc(url),
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="%s">'
        % esc(load(root)["meta"]["site_name"]),
        '<meta property="og:title" content="%s">' % esc(title),
        '<meta property="og:description" content="%s">' % esc(desc),
        '<meta property="og:url" content="%s">' % esc(url),
        '<meta property="og:image" content="%s">' % esc(img),
        '<meta property="og:image:width" content="%d">' % OG_SIZE[0],
        '<meta property="og:image:height" content="%d">' % OG_SIZE[1],
        '<meta property="og:image:alt" content="%s">' % esc(alt),
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="twitter:title" content="%s">' % esc(title),
        '<meta name="twitter:description" content="%s">' % esc(desc),
        '<meta name="twitter:image" content="%s">' % esc(img),
        '<meta name="theme-color" media="(prefers-color-scheme: light)" '
        'content="%s">' % light,
        '<meta name="theme-color" media="(prefers-color-scheme: dark)" '
        'content="%s">' % dark,
        '<link rel="apple-touch-icon" href="%sassets/apple-touch-icon.png">'
        % prefix]
    return "".join(tags)


# ── sitemap.xml and robots.txt (REQ-LB-244) ────────────────────────────
def indexable(rel, html):
    """A written page that belongs in the sitemap: not noindex (trial
    pages), not the 404 page."""
    return rel != NOT_FOUND and 'name="robots" content="noindex"' not in html


def sitemap(origin, pages, lastmod):
    """``pages``: page paths ('' for home); ``lastmod``: path → a
    publication record's ``recorded_at`` (absent → no lastmod)."""
    rows = []
    for p in sorted(pages):
        lm = lastmod.get(p)
        rows.append("<url><loc>%s%s</loc>%s</url>"
                    % (origin, p, "<lastmod>%s</lastmod>" % lm if lm else ""))
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://'
            'www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n'
            % "\n".join(rows))


def robots(origin):
    return ("User-agent: *\nAllow: /\nDisallow: /*/trial/\n"
            "Sitemap: %ssitemap.xml\n" % origin)
