"""glossary — the single glossary source ``scripts/glossary.json``
(``hh-glossary/1``; R8.11, REQ-LB-123…126, REQ-LH-022; note 47 F13): the
``/glossary/`` page, page term lists, CSP-neutral token tooltips (no
script) and docs/glossary.md's generated block. A bad entry refuses."""

import hashlib
import html
import json
import re
from pathlib import Path

from . import derive
from .values import Refusal

SCHEMA = "hh-glossary/1"
GLOSSARY_REL = "scripts/glossary.json"
DOCS_REL = "docs/glossary.md"
BEGIN, END = "<!-- glossary:begin -->", "<!-- glossary:end -->"
FAMILIES = ("concept", "token", "unit", "interval", "method", "id-prefix",
            "evidence-class", "label")
SHORT_MAX = 200
# REQ-LB-126: the note 47 F13 required entry set
REQUIRED = (
    "withheld", "unavailable", "refused", "inconclusive", "not-computed",
    "not-yet-available", "undefined", "unrecorded", "w4x-unmetered",
    "pending", "not-applicable", "unmeasured", "executed", "admitted",
    "selected", "ppm", "micro-usd", "fm-interval", "credible-interval",
    "task-bootstrap-interval", "all-planned-bound", "holm", "family",
    "alpha", "pass-hat-k", "pass-at-k", "finite-manifest", "first-pass",
    "pipeline-demonstration", "ofat", "post-hoc-completion",
    "internal-record", "fixture", "live-executed", "external-reference",
    "id-gate", "id-human", "id-adr", "id-req", "id-df", "id-bl", "id-qx")
# REQ-LC-228 (R8.20; note 52 §D3.5): the docs entry set — the concepts
# terms (both senses of "slot"), the evidence classes, the remaining id
# prefixes and the readiness card states
REQUIRED_DOCS = (
    "harness", "hir-1", "assembly", "slot-assembly", "slot-experiment",
    "variant", "sealing", "content-identity", "run", "session", "ledger",
    "receipt", "replay", "lab", "cell", "window", "fold", "packet", "quote",
    "pre-registration", "publication-record", "native-participant",
    "hosted-participant", "kernel", "hh-embed-1",
    "engineered", "fixture-verified", "staging-verified", "public",
    "human-completed", "foreign-run-verified", "skipped",
    "environment-pending", "id-ql", "id-ol", "id-cc", "id-k", "id-tiers",
    "state-available", "state-not-yet-available", "state-restricted",
    "state-unsupported")
# REQ-LB-126 / REQ-XH-022: no '#n', no bare G<n>/S<n>
RESERVED = re.compile(r"#\s*\d|(?<![-\w])[GS]\d+\b")
ESC = html.escape
TOK_RE = re.compile(r'<code class="tok"([^>]*)>([^<]*)</code>')
# a leaf span/code element — "tokens elsewhere" get the short as title
LEAF_RE = re.compile(r'<(span|code)((?: [a-z-]+="[^"]*")*)>([^<]+)</\1>')
LEAD_RE = re.compile(r"[a-z_]+")
TERMS_SLOT = "<!--glossary-terms-->"


class Glossary(object):
    def __init__(self, doc, sha256=None):
        self.doc = doc
        self.sha256 = sha256  # of the source file, when read from disk
        self.entries = {e["id"]: e for e in doc.get("entries", [])}

    def lookup(self, token):
        """The entry for a typed token: an exact ``match`` first, else the
        longest ``{prefix}`` family (a prefix ending in '{' also covers
        the bare name). None when nothing matches."""
        if not token:
            return None
        best = None
        for e in self.entries.values():
            m = e.get("match")
            if m == token:
                return e
            if isinstance(m, dict) and (
                    token.startswith(m["prefix"])
                    or token == m["prefix"].rstrip("{")) and (
                    best is None or len(m["prefix"])
                    > len(best["match"]["prefix"])):
                best = e
        return best

    def token_entry(self, text):
        """(token, entry) for rendered text that opens with a typed token:
        D-13's leading token (a brace token or a registered bare one),
        else a leading word a token-family entry names (``withheld``).
        (None, None) when the text opens with plain words."""
        tok = derive.DERIVATIONS["D-13"]["token_head"](text)
        if tok is None:
            m = LEAD_RE.match(text)
            e = self.lookup(m.group(0)) if m else None
            tok = m.group(0) if e and e["family"] == "token" else None
        return tok, self.lookup(tok)


def lint(doc, lexicon=None):
    """Schema, required sets (REQ-LB-126; REQ-LC-228), short rules
    (REQ-LB-126) and — given the claims lexicon — plain_banned on every
    short (REQ-LB-125) and docs_banned on every short and long, which
    docs/glossary.md shows (note 52 §D3.5)."""
    from .sentences import _word_hits  # one plain-lexicon matcher (CC1)
    errs = []
    if doc.get("schema") != SCHEMA:
        errs.append("schema %r != %s" % (doc.get("schema"), SCHEMA))
    ids = [e.get("id") for e in doc.get("entries", [])]
    if len(ids) != len(set(ids)):
        errs.append("duplicate entry id")
    ms = [json.dumps(e.get("match"), sort_keys=True)
          for e in doc.get("entries", [])]
    if len(ms) != len(set(ms)):
        errs.append("duplicate match (the first entry would win silently)")
    for e in doc.get("entries", []):
        w = "entry %s" % e.get("id")
        if not re.match(r"^[a-z0-9-]+$", e.get("id") or ""):
            errs.append("%s: id is not a slug" % w)
        for k in ("term", "short", "long"):
            if not isinstance(e.get(k), str) or not e[k].strip():
                errs.append("%s: %s missing" % (w, k))
        if e.get("family") not in FAMILIES:
            errs.append("%s: family %r" % (w, e.get("family")))
        m = e.get("match")
        if not (isinstance(m, str) and m) and not (
                isinstance(m, dict) and set(m) == {"prefix"}):
            errs.append("%s: match is neither a token nor {prefix}" % w)
        for k in ("see_also", "sources"):
            if not isinstance(e.get(k), list):
                errs.append("%s: %s is not a list" % (w, k))
        for s in e.get("see_also", []):
            if s not in ids:
                errs.append("%s: see_also %r unknown" % (w, s))
        short = e.get("short") or ""
        if len(short) > SHORT_MAX:
            errs.append("%s: short over %d characters" % (w, SHORT_MAX))
        if RESERVED.search(short):
            errs.append("%s: short carries '#n' or a bare G<n>/S<n>" % w)
        if "<" in short or "\n" in short:
            errs.append("%s: short is not plain one-line text" % w)
        lex = lexicon or {}
        for ent in [*lex.get("plain_banned", {}).get("all", []),
                    *lex.get("banned", [])]:
            if _word_hits(ent, short):
                errs.append("%s: short carries banned %r" % (w, ent))
        # plain docs_banned phrases here; a proximity entry (a dict with
        # ``near``) needs the surrounding page, so check-reader-docs.sh's
        # lexicon leg applies it to docs/glossary.md (a reader doc) through
        # the one shared matcher, claims/trace.lexicon_hits (CC1)
        for ent in lex.get("docs_banned", []):
            if isinstance(ent, str) and any(
                    _word_hits(ent, e.get(k) or "") for k in ("short", "long")):
                errs.append("%s: carries docs_banned %r" % (w, ent))
    for r in REQUIRED:
        if r not in ids:
            errs.append("required entry %r missing (REQ-LB-126)" % r)
    for r in REQUIRED_DOCS:
        if r not in ids:
            errs.append("required entry %r missing (REQ-LC-228)" % r)
    return errs


def load(root, doc=None, lexicon=None):
    root = Path(root)
    sha = None
    if doc is None:
        raw = (root / GLOSSARY_REL).read_bytes()
        sha = hashlib.sha256(raw).hexdigest()
        doc = json.loads(raw)
    if lexicon is None:
        lexicon = json.loads((root / "scripts/claims-lexicon.json")
                             .read_text())
    errs = lint(doc, lexicon)
    if errs:
        raise Refusal("glossary lint: " + "; ".join(errs[:6]))
    return Glossary(doc, sha)


# ── site markup (no script, CSP unchanged — REQ-LB-124) ────────────────
def link(gl, page_html, prefix, describe=True):
    """Wrap every plain-region token (``code.tok``) whose entry exists
    in an anchor to its glossary entry, ``title`` = the entry's short
    and (``describe``: the page carries its term list) ``aria-describedby``
    = ``gl-<id>``; give every other leaf element that opens with a typed
    token its ``title``. Returns (html, [used entry ids]). An unresolved
    token is left bare — the ``gloss`` leg names it."""
    used = []

    def anchor(m):
        e = gl.lookup(html.unescape(m.group(2)))
        if e is None:
            return m.group(0)
        if e["id"] not in used:
            used.append(e["id"])
        return ('<a class="gloss" href="%sglossary/#g-%s" title="%s"%s>%s'
                '</a>' % (prefix, e["id"], ESC(e["short"]),
                          ' aria-describedby="gl-%s"' % e["id"]
                          if describe else "", m.group(0)))

    def titled(m):
        tag, attrs, text = m.groups()
        if ' title="' in attrs or 'class="tok"' in attrs:
            return m.group(0)
        _tok, e = gl.token_entry(html.unescape(text))
        if e is None:
            return m.group(0)
        if e["id"] not in used:
            used.append(e["id"])
        return '<%s%s title="%s">%s</%s>' % (tag, attrs, ESC(e["short"]),
                                              text, tag)

    out = TOK_RE.sub(anchor, page_html)
    return LEAF_RE.sub(titled, out), used


def terms_html(gl, ids):
    """The page's term list — the ``aria-describedby`` targets."""
    if not ids:
        return ""
    return '<dl class="terms">%s</dl>' % "".join(
        '<dt>%s</dt><dd id="gl-%s">%s</dd>'
        % (ESC(gl.entries[i]["term"]), i, ESC(gl.entries[i]["short"]))
        for i in ids)


FAMILY_NAMES = {"concept": "Concepts", "token": "Typed tokens", "unit": "Units",
                "interval": "Interval kinds", "method": "Methods",
                "id-prefix": "Identifier prefixes",
                "evidence-class": "Evidence classes", "label": "Labels"}


def page_body(gl):
    """The ``/glossary/`` source (R8.15 layout, REQ-LB-238; note 48 F16):
    a family index, then each family's entries under their ``g-<id>``
    anchors — term, short, long, see-also links and spec sources. Each
    definition cites its entry in the glossary source (``data-src`` at
    the file's sha256), so its text is a generated region; no script —
    the browser's find works because everything is text."""
    fams = [f for f in FAMILIES if any(e["family"] == f
                                       for e in gl.doc["entries"])]
    out = ['<h1 class="display-2">Glossary</h1><p class="prose">Terms, '
           'typed tokens and labels used on these pages, from the one '
           'glossary source <code>%s</code>.</p><nav class="chips" '
           'aria-label="Glossary families">%s</nav>'
           % (GLOSSARY_REL, "".join(
               '<a class="chip" href="#family-%s">%s</a>'
               % (f, ESC(FAMILY_NAMES[f])) for f in fams))]
    index = {e["id"]: n for n, e in enumerate(gl.doc["entries"])}
    for f in fams:
        rows = []
        for e in [x for x in gl.doc["entries"] if x["family"] == f]:
            src = (' data-src="%s#/entries/%d" data-sha="%s"'
                   % (GLOSSARY_REL, index[e["id"]], gl.sha256)
                   if gl.sha256 else "")
            also = " · ".join('<a href="#g-%s">%s</a>'
                              % (a, ESC(gl.entries[a]["term"]))
                              for a in e["see_also"])
            rows.append(
                '<dt id="g-%s"><dfn>%s</dfn></dt><dd%s><p>%s</p><p>%s</p>'
                '<p class="small">%s%s</p></dd>'
                % (e["id"], ESC(e["term"]), src, ESC(e["short"]),
                   ESC(e["long"]), "See also: %s · " % also if also else "",
                   "Sources: %s" % ESC("; ".join(e["sources"]))))
        out.append('<h2 id="family-%s">%s</h2><dl class="glossary">%s</dl>'
                   % (f, ESC(FAMILY_NAMES[f]), "".join(rows)))
    return "".join(out)


# ── docs/glossary.md generated block (REQ-LB-123) ──────────────────────
def docs_block(gl):
    """Grouped by family in the site's order (note 52 §D3.5), each entry
    under the ``g-<id>`` anchor the site's ``/glossary/`` uses."""
    lines = [BEGIN, "<!-- generated from %s by python3 scripts/site/"
             "build.py --glossary-md; do not edit -->" % GLOSSARY_REL, ""]
    for f in FAMILIES:
        fam = [e for e in gl.doc["entries"] if e["family"] == f]
        if not fam:
            continue
        lines.extend(["### %s" % FAMILY_NAMES[f], ""])
        for e in fam:
            lines.append('<a id="g-%s"></a>' % e["id"])
            lines.append("**%s** — %s" % (e["term"], e["short"]))
            lines.append("")
            # R8.31a (ADR-0489): a long that states a record's value
            # carries its claims marker here, in docs/glossary.md only
            lines.append("%s <!-- cl:%s -->" % (e["long"], ",".join(
                e["claims"])) if e.get("claims") else e["long"])
            lines.append("")
    lines.append(END)
    return "\n".join(lines)


def sync_docs(gl, path, check=False):
    """Rewrite only the marked block of ``path``; ``check`` reports drift
    instead. Returns None when current or rewritten, else a reason. A
    missing file is a typed n/a (R8.20 lands docs/glossary.md)."""
    p = Path(path)
    if not p.is_file():
        return "n/a{%s absent}" % p.name
    text = p.read_text()
    if text.count(BEGIN) != 1 or text.count(END) != 1 or \
            text.index(BEGIN) > text.index(END):
        return "%s: one %s … %s block required" % (p.name, BEGIN, END)
    head, rest = text.split(BEGIN, 1)
    new = "".join((head, docs_block(gl), rest.split(END, 1)[1]))
    if new == text:
        return None
    if check:
        return "%s: the glossary block drifted from %s" % (p.name,
                                                           GLOSSARY_REL)
    p.write_text(new)
    return None
