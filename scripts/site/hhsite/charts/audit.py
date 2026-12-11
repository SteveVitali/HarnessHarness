"""charts.audit — the static chart checks check-site files under its
provenance, a11y-static, no-third-party (CSP) and logos legs (REQ-LB-215/
216/219/220; REQ-LA-001 for chart numerals; ADR-0466 decision 8)."""
import json
import re
from html.parser import HTMLParser
from pathlib import Path

from .. import derive
from . import axes, envelope, geom, kernel, marks

VOID = frozenset({"meta", "link", "img", "br", "hr", "input", "source",
                  "wbr", "col", "area", "base", "embed", "track"})
_NUMERALS = []


def _numerals(text):
    """R8.12's one tokenizer (REQ-LH-044), loaded on first use."""
    if not _NUMERALS:
        import importlib.util
        f = Path(__file__).resolve().parents[3] / "claims" / "numerals.py"
        spec = importlib.util.spec_from_file_location("hh_numerals", f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _NUMERALS.append(mod.numerals)
    return _NUMERALS[0](text)


class _Node(object):
    def __init__(self, tag, attrs, parent):
        self.tag, self.a, self.parent, self.kids = tag, dict(attrs), parent, []

    def cls(self):
        return (self.a.get("class") or "").split()

    def all(self):
        yield self
        for k in self.kids:
            if isinstance(k, _Node):
                for n in k.all():
                    yield n

    def up(self, pred):
        n = self
        while n is not None and not pred(n):
            n = n.parent
        return n

    def txt(self):
        return "".join(k if isinstance(k, str) else k.txt()
                       for k in self.kids)


class _Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = self.cur = _Node("#root", (), None)

    def handle_starttag(self, tag, attrs):
        n = _Node(tag, attrs, self.cur)
        self.cur.kids.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        self.cur.kids.append(_Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        n = self.cur.up(lambda x: x.tag == tag)
        if n is not None and n.parent is not None:
            self.cur = n.parent

    def handle_data(self, d):
        self.cur.kids.append(d)


def _chart(s, fig, monos, bad):
    """Every check over one ``svg[data-chart]`` root."""
    w = "chart %s" % (s.a.get("aria-labelledby") or "?")
    kids = {k.tag: k for k in s.kids if isinstance(k, _Node)}
    ids = [kids[k].a.get("id") if k in kids else None
           for k in ("title", "desc")]
    if s.a.get("role") != "img" or ids != s.a.get(
            "aria-labelledby", "").split():
        bad["a11y-static"].append("%s: role=img and aria-labelledby → "
                                  "<title> <desc> required" % w)
    h3 = next((n for n in fig.all() if n.tag == "h3"), None) if fig else None
    if h3 is not None and "title" in kids and kids["title"].txt() != h3.txt():
        bad["a11y-static"].append("%s: <title> is not the figure title" % w)
    if fig is None:
        bad["a11y-static"].append("%s: chart outside a figure" % w)
    elif "desc" in kids and (kids["desc"].a.get("data-desc") != "table"
                             or kids["desc"].txt() != fig.desc):
        bad["provenance"].append("%s: <desc> is not the sentence over the "
                                 "data table" % w)
    for n in s.all():
        c, t = n.cls(), n.txt()
        if n.tag == "style" or "style" in n.a:
            bad["no-third-party"].append("%s: inline style (CSP)" % w)
        if any("var(" in (v or "") for v in n.a.values()):
            bad["no-third-party"].append("%s: var() attribute" % w)
        if any(x.startswith("series-") for x in c):
            bad["logos"].append("%s: series token in a chart" % w)
        for m in [x[2:] for x in c if n.tag == "g" and x.startswith("m-")]:
            if m not in marks.MARKS or (m not in marks.NON_VALUE
                                        and not n.a.get("data-src")):
                bad["provenance"].append("%s: mark m-%s outside the "
                                         "vocabulary or without data-src"
                                         % (w, m))
        if "data-axis" in n.a:
            got = [x.txt() for x in n.all() if "ck-tick" in x.cls()]
            if n.a["data-axis"] not in axes.AXES or \
                    got != axes.labels(n.a["data-axis"]):
                bad["provenance"].append("%s: axis ticks %r are not the "
                                         "registered labels" % (w, got))
        if "mono" in c and t not in monos:
            bad["logos"].append("%s: monogram %r is not registered" % (w, t))
        if n.tag != "text" or not _numerals(t) or (
                "num" in c and n.a.get("data-src")) or (
                "ck-tick" in c and n.up(lambda x: "data-axis" in x.a)) or (
                "tok" in c and derive.DERIVATIONS["D-13"]["token_head"](t) == t
                and (n.a.get("data-src") or n.a.get("data-absent"))) or (
                "mono" in c and t in monos):
            continue
        bad["provenance"].append("%s: numeral %r outside provenance, a "
                                 "registered axis or monogram" % (w, t))


def key_overflow(key):
    """R8.17 (DF-R8.13-2): what a legend key (``svg.ck-key`` node) draws
    outside its viewBox — every primitive's extent, and any text (a key
    is a glyph; its meaning is the legend text beside it)."""
    try:
        _x, _y, w, h = [float(v) for v in key.a.get("viewbox", "").split()]
    except ValueError:
        return ["legend key without a four-number viewBox"]
    out, f = [], lambda n, k: float(n.a.get(k, "0"))  # noqa: E731
    for n in key.all():
        if n.tag == "text":
            out.append("legend key draws text %r" % n.txt())
        boxes = {"line": lambda: [(f(n, "x1"), f(n, "y1")),
                                  (f(n, "x2"), f(n, "y2"))],
                 "circle": lambda: [(f(n, "cx") - f(n, "r"),
                                     f(n, "cy") - f(n, "r")),
                                    (f(n, "cx") + f(n, "r"),
                                     f(n, "cy") + f(n, "r"))],
                 "rect": lambda: [(f(n, "x"), f(n, "y")),
                                  (f(n, "x") + f(n, "width"),
                                   f(n, "y") + f(n, "height"))],
                 "path": lambda: [tuple(float(v) for v in m) for m in
                                  re.findall(r"(-?[\d.]+)[ ,](-?[\d.]+)",
                                             n.a.get("d", ""))],
                 "polygon": lambda: [tuple(float(v) for v in m) for m in
                                     re.findall(r"(-?[\d.]+)[ ,](-?[\d.]+)",
                                                n.a.get("points", ""))],
                 "ellipse": lambda: [(f(n, "cx") - f(n, "rx"),
                                      f(n, "cy") - f(n, "ry")),
                                     (f(n, "cx") + f(n, "rx"),
                                      f(n, "cy") + f(n, "ry"))]}
        boxes["polyline"] = boxes["polygon"]
        for x, y in boxes.get(n.tag, list)():
            if not (0 <= x <= w and 0 <= y <= h):
                out.append("legend key <%s> point (%s, %s) outside its "
                           "viewBox 0 0 %s %s" % (n.tag, x, y, w, h))
    return out


# R8.31c (ADR-0492): the chart text anchors, copied from kit.css l.8-10
# (the one place they are set; a change there changes this table):
# (classes all present, anchor) in order, the first match wins; any other
# chart text keeps SVG's default, start.
TEXT_ANCHORS = ((("ck-tick", "lo"), "start"), (("ck-tick", "hi"), "end"),
                (("ck-tick",), "middle"), (("mono",), "middle"))


def text_overflow(s):
    """R8.31c (ADR-0492): each ``<text>`` of a chart (``svg[data-chart]``
    node) whose estimated extent — REQ-LB-214's 0.6 em at the kit's
    size, anchored as kit.css sets it — leaves the chart's viewBox."""
    try:
        _x, _y, w, _h = [float(v) for v in s.a.get("viewbox", "").split()]
    except ValueError:
        return ["chart without a four-number viewBox"]
    out = []
    for n in [n for n in s.all() if n.tag == "text"]:
        t, c = n.txt(), set(n.cls())
        tw = geom.text_width(t, kernel.SIZE)
        x = float(n.a.get("x", "0")) * 10
        anchor = next((a for need, a in TEXT_ANCHORS if c.issuperset(need)),
                      "start")
        lo = {"start": x, "middle": x - tw / 2, "end": x - tw}[anchor]
        if lo < 0 or lo + tw > w * 10:
            out.append("chart text %r (estimated %s–%s px) outside its "
                       "viewBox 0–%s" % (t, lo / 10, (lo + tw) / 10, w))
    return out


_EXT_CLS = re.compile(r"(?:^|-)ext-")
_P5 = re.compile(r"pass[\^@]5")
_P3 = re.compile(r"pass[\^@]3|pass_(?:all|any)3|all three attempts passed|"
                 r"any attempt passed")


_HF_PTR = re.compile(r"/hf(?:/|$)")


def external(html, is_ext):
    """R8.17's external-styling sub-check (REQ-LB-217/231/250/339). In
    scope: a value element (``num`` or a mark group) citing an
    ``hh-external-reference/1`` record, and any element citing an HF
    member (``/hf``) of that record or of an ``hh-gap-analysis/1`` record
    — ``is_ext(path)`` names the record's kind ("ext", "gap" or None).
    Each carries an ``ext-`` class and sits in a row labelled
    "(external)" (an SVG ``g.ck-ext-row`` or a table row); a chart drawing
    external marks has no connector, step, shading or band and no cost
    axis; no figure holds HF's pass^3 family beside HH's pass^5/pass@5.
    Header text outside tables and figures (the labels, the attribution)
    is the label itself, not a drawn value (ADR-0471 decision 5)."""
    bad = []
    if "data-src" not in html:
        return bad
    tree = _Tree()
    tree.feed(html)
    for n in tree.root.all():
        src = n.a.get("data-src") or ""
        c = n.cls()
        path, _h, ptr = src.partition("#")
        kind = is_ext(path) if src else None
        if not kind or not (kind == "ext" and (
                "num" in c or any(x.startswith("m-") for x in c))
                or _HF_PTR.search(ptr)):
            continue
        what = "%s (%s)" % (src.split("#", 1)[-1], n.tag)
        if not any(_EXT_CLS.search(x) for x in c):
            bad.append("external value %s lacks an ext- class" % what)
        row = n.up(lambda x: "ck-ext-row" in x.cls() or x.tag == "tr")
        label = "" if row is None else (
            row.txt() if row.tag == "g" else next(
                (k.txt() for k in row.kids if isinstance(k, _Node)), ""))
        if "(external)" not in label:
            bad.append("external value %s sits outside a row labelled "
                       "'(external)'" % what)
    for s in [n for n in tree.root.all() if n.tag == "svg"
              and "data-chart" in n.a]:
        kids = list(s.all())
        if not any(x.startswith("m-ext-") for k in kids for x in k.cls()):
            continue
        w = s.a.get("aria-labelledby", "?")
        if any(set(k.cls()) & {"ck-conn", "ck-step", "m-floor", "m-range"}
               for k in kids):
            bad.append("chart %s links external marks by a connector, step "
                       "or shading" % w)
        if any(k.a.get("data-axis", "").startswith("usd") for k in kids):
            bad.append("chart %s draws external values on a cost axis" % w)
    for f in [n for n in tree.root.all() if n.tag == "figure"]:
        t = f.txt()
        if _P5.search(t) and _P3.search(t):
            bad.append("figure %s holds HF's pass^3 family beside HH's "
                       "pass^5/pass@5" % f.a.get("id"))
    return bad


def audit(html, monos=None):
    """{leg: [finding…]} over one rendered page."""
    bad = {k: [] for k in ("provenance", "a11y-static", "no-third-party",
                           "logos")}
    if not re.search(r"data-(chart|axis|desc)=|ck-key|ck-scroll|\"m-", html):
        return bad
    tree = _Tree()
    tree.feed(html)
    nodes = list(tree.root.all())
    for n in nodes:
        if "ck-key" in n.cls() and n.a.get("aria-hidden") != "true":
            bad["a11y-static"].append("legend key without aria-hidden")
        if "ck-key" in n.cls():
            bad["a11y-static"].extend(key_overflow(n))
        if "ck-scroll" in n.cls() and not (
                n.a.get("role") == "region" and n.a.get("tabindex") == "0"
                and n.a.get("aria-label")):
            bad["a11y-static"].append("heatmap region not labelled and "
                                      "focusable")
    for n in nodes:  # generated regions only where the audit recomputes
        if ("data-axis" in n.a or "data-desc" in n.a or (n.tag == "svg" and (
                "ck-key" not in n.cls()) and any(
                x.cls()[0].startswith("m-") or "ck-axis" in x.cls() for x in n.all()
                if x is not n and x.cls()))) and not n.up(
                lambda x: x.tag == "svg" and "data-chart" in x.a and x.up(
                    lambda f: f.tag == "figure")):
            bad["provenance"].append("<%s> carries chart regions outside an "
                                     "svg[data-chart] in a figure" % n.tag)
    for fig in [n for n in nodes if n.tag == "figure"]:
        rows = [[td.txt() for td in tr.all() if td.tag == "td"]
                for tb in fig.all() if "ck-table" in tb.cls()
                for tr in tb.all() if tr.tag == "tr"]
        fig.desc = envelope.desc_text([(r[0], [(x, "") for x in r[1:]])
                                       for r in rows if r])
        flat = [s for s in fig.all() if "data-chart" in s.a and not s.up(
            lambda x: "ck-scroll" in x.cls())]
        renders = sorted(x for s in flat for x in s.cls()
                         if x in ("ck-wide", "ck-compact"))
        if flat and (renders.count("ck-wide") != renders.count(
                "ck-compact") or "ck-wide" not in renders):  # R8.14 panels
            bad["a11y-static"].append("figure %s: wide and compact renders "
                                      "required, got %r"
                                      % (fig.a.get("id"), renders))
    for s in [n for n in nodes if n.tag == "svg" and "data-chart" in n.a]:
        _chart(s, s.up(lambda x: x.tag == "figure"),
               kernel.monograms() if monos is None else monos, bad)
        bad["a11y-static"].extend(  # R8.31c (ADR-0492)
            "chart %s: %s" % (s.a.get("aria-labelledby") or "?", f)
            for f in text_overflow(s))
    return bad
