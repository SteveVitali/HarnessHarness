"""charts.audit — the static chart checks check-site files under its
provenance, a11y-static, no-third-party (CSP) and logos legs (REQ-LB-215/
216/219/220; REQ-LA-001 for chart numerals; ADR-0466 decision 8)."""
import json
import re
from html.parser import HTMLParser
from pathlib import Path

from .. import derive
from . import axes, envelope, kernel, marks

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
    return bad
