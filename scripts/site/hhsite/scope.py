"""scope — the single "Scope & caveats" disclosure (R8.11; REQ-LB-009,
115…120, REQ-LA-016; note 47 F10/F11; ADR-0464). A results page's label
sources (the ``labels`` map of sentences.json) are split by D-10 and
merged by D-11 at display time — packets keep their bytes (REQ-LB-119);
the ``labels-once`` leg recomputes the same entries from the inputs."""

import html
import re

from . import derive
from .values import Refusal

ESC = html.escape
BANNER_RE = re.compile(r'<div class="banner"><div class="shell">(.*?)'
                       r'</div></div>', re.S)
MICRO_RE = re.compile(r'<span class="micro">[^<]*</span>')
ABSENT_PAGE_RE = re.compile(r'<main class="shell"><h1 class="display-2">'
                            r'[^<]*</h1><div class="absent"')


def suffixes(lexicon):
    """REQ-LB-117: the registered suffix set — the lexicon's first-pass
    site_required label (one source; a test pins it to FIRST_PASS_LABEL
    and hh-runner's FP_CLAIM_LABEL)."""
    return [e["label"] for e in lexicon["site_required"]["entries"]
            if e["name"] == "first_pass"]


def page_groups(lmap, path):
    """The map's groups for a site path (exact key, else the longest
    ``*`` prefix), or None — not a results page."""
    if path in lmap["pages"]:
        return lmap["pages"][path]
    pre = [k for k in lmap["pages"]
           if k.endswith("*") and path.startswith(k.rstrip("*"))]
    return lmap["pages"][max(pre, key=len)] if pre else None


def is_absent_page(page_html):
    """A designed absent state (``_absent_page``/``_pub_absent_page``)
    shows no results, so it keeps the plain label banner."""
    return bool(ABSENT_PAGE_RE.search(page_html))


def _walk(node, ptr):
    try:
        for tok in [t for t in ptr.split("/") if t]:
            node = node[int(tok)] if isinstance(node, list) else node[tok]
    except (KeyError, IndexError, ValueError, TypeError):
        raise Refusal("label source claims#%s misses" % ptr)
    return node


def resolve(ref, inputs, claims, consts):
    """One map source → [(text, ref, src)]: a list or object expands to
    its items (object keys sorted); ``src`` is the packet pointer a
    rendered span cites, None for claims/constants. An undeclared input
    contributes nothing (it is not pinned)."""
    if ref.startswith("const:"):
        name = ref.split(":", 1)[1]
        if not name.endswith("_LABEL") or \
                not isinstance(consts.get(name), str):
            raise Refusal("label source %s is not a registered label "
                          "constant" % ref)
        return [(consts[name], ref, None)]
    head, _s, ptr = ref.partition("#")
    if head == "claims":
        node, inp = _walk(claims, ptr), None
    else:
        inp = inputs.get(head)
        if inp is None:
            return []
        node = inp.resolve(ptr)
    if isinstance(node, str):
        keys = [None]
    elif isinstance(node, dict):
        keys = sorted(node)
    else:
        keys = list(range(len(node)))
    out = []
    for k in keys:
        p = ptr if k is None else "%s/%s" % (ptr, k)
        v = node if k is None else node[k]
        if not isinstance(v, str):
            raise Refusal("label source %s#%s is not a string" % (head, p))
        src = None if inp is None else {"path": inp.path, "ptr": p,
                                        "sha256": inp.sha256}
        out.append((v, "%s#%s" % (head, p), src))
    return out


def sources(lmap, path, inputs, claims, consts):
    """The page's ordered label items [(text, ref, src, group)]."""
    out = []
    for g in page_groups(lmap, path) or []:
        for ref in lmap["groups"][g]["src"]:
            out.extend((t, r, s, g) for t, r, s in
                       resolve(ref, inputs, claims, consts))
    return out


def entries(lmap, items, sfx):
    """D-10 split + D-11 merge (note 47 F10), annotated: the first
    source's pointer and transform, the result blocks it applies to,
    its registered caption and whether it shows in the summary."""
    merged = derive.DERIVATIONS["D-11"]["label_merge"](
        [(t, r) for t, r, _s, _g in items], sfx)
    by_ref = {r: (s, g) for _t, r, s, g in items}
    out = []
    for e in merged:
        groups = []
        for r in e["sources"]:
            g = lmap["groups"][by_ref[r][1]]
            if g["applies"] not in [x["applies"] for x in groups]:
                groups.append(g)
        first = e["sources"][0]
        out.append({
            "text": e["text"], "sources": e["sources"], "xform": e["xform"],
            "src": by_ref[first][0],
            "applies": [g["applies"] for g in groups],
            # a visible "applies to" tag only for a block-scoped entry
            "tags": [] if "page" in [g["applies"] for g in groups] else
                    [g["tag"] for g in groups if g.get("tag")],
            "caption": lmap.get("captions", {}).get(first),
            "summary": any(r in lmap.get("summary", ())
                           for r in e["sources"])})
    rank = lambda e: 0 if e["sources"][0].startswith("claims#") else (  # noqa: E731
        1 if e["xform"] == "D-10:suffix" else 2)
    return sorted(out, key=rank)


def _prov(src):
    return "" if src is None else (
        ' data-src="%s#%s" data-sha="%s"'
        % (ESC(src["path"]), ESC(src["ptr"]), ESC(src["sha256"])))


def _entry(e):
    cap = '<span class="cap">%s</span> ' % ESC(e["caption"]) \
        if e["caption"] else ""
    tag = ' <span class="applies">(applies to %s)</span>' % ESC(
        ", ".join(e["tags"])) if e["tags"] else ""
    return ('%s<span class="scope-entry" data-label-srcs="%s" '
            'data-xform="%s" data-applies="%s"%s>%s</span>%s'
            % (cap, ESC(" ".join(e["sources"])), ESC(e["xform"]),
               ESC(" ".join(e["applies"])), _prov(e["src"]),
               ESC(e["text"]), tag))


def disclosure(ents, items, terms=""):
    """``details.scope``: collapsed, the summary showing the evidence
    class and card state (REQ-LB-115); every other entry once; the
    page's term list; the verbatim label strings as a Full record."""
    head = [e for e in ents if e["summary"]]
    rest = [e for e in ents if not e["summary"]]
    record = "".join('<li><span data-label-srcs="%s"%s>%s</span></li>'
                     % (ESC(r), _prov(s), ESC(t)) for t, r, s, _g in items)
    # R8.15 (REQ-LA-001; DF-R8.12-1): the count is a generated region the
    # labels-once leg recomputes from the list below
    return ('<details class="scope" id="scope"><summary>Scope &amp; '
            'caveats · %s · <span class="num" data-count="scope-list">%d'
            '</span> more note%s</summary><ul class="scope-list">'
            '%s</ul>%s<details class="record" data-region="record">'
            '<summary>Full record — every label verbatim</summary><ul>%s'
            '</ul></details></details>'
            % (" · ".join(_entry(e) for e in head), len(rest),
               "" if len(rest) == 1 else "s",
               "".join("<li>%s</li>" % _entry(e) for e in rest), terms,
               record))


def apply(page_html, path, lmap, sfx, inputs, claims, consts, terms=""):
    """Replace a live results page's banner labels with its disclosure;
    stamps (e.g. the fixture stamp) stay beside it, outside the
    collapsed content (REQ-LB-120). Other pages are returned as-is."""
    if page_groups(lmap, path) is None or is_absent_page(page_html):
        return page_html
    m = BANNER_RE.search(page_html)
    if m is None:
        raise Refusal("scope: results page %r lacks its label banner"
                      % path)
    items = sources(lmap, path, inputs, claims, consts)
    box = disclosure(entries(lmap, items, sfx), items, terms)
    keep = MICRO_RE.sub("", m.group(1))
    return "".join((page_html[:m.start(1)], box, keep,
                    page_html[m.end(1):]))


def bounded_count(text, visible):
    """Occurrences of ``text`` in ``visible`` at a line or clause
    boundary — D-11's containment boundary (F10 step 4) over the page's
    visible text, so a label inside a longer clause is not a repeat."""
    pat = (r"(?:^|(?<=; )|(?<= — )|(?<=: ))%s(?=$|;| —|,|\.)"
           % re.escape(text))
    return len(re.findall(pat, visible, re.M))
