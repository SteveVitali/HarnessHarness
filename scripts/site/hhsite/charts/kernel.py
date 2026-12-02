"""charts.kernel — the row-chart kernel, two fixed renders (wide: viewBox
720, labels left, values right; compact: 340, a label row above each
track), D-2 labels under the sentences' governing-interval rule, and
typed absences in place of marks (note 48 F7 rules 1, 2, 8, 9, 11;
REQ-LB-210/211/218/219/221). A row: {mono, name, point, low?, high?,
kind? (int | int-open | bound | ext-int), point_mark?, fmt? (pct | pts |
usd), gov?, basis?, status?, extra? [(mark, value obj)]}.
"""
from .. import derive, sitekeys
from .. import sentences as S
from ..components import ESC, GuardError, prov_attrs
from . import axes, geom, marks, place

D2 = derive.DERIVATIONS["D-2"]
TOKEN = derive.DERIVATIONS["D-13"]["token_head"]
NO_INTERVAL = "no interval of its own"
SIZE = 13  # font units in both renders (≥ 12 px rendered at 390, F7)
RENDERS = {"wide": {"w": 7200, "chip": 100, "track": (2080, 5960), "top": 80,
                    "value": (6080, 7160), "align": "start", "row_h": 300},
           "compact": {"w": 3400, "chip": 100, "track": (100, 3300), "top": 80,
                       "value": (100, 3300), "align": "end", "row_h": 520}}


def _iv(o):
    """(lo, hi) of a value object or interval key, else None."""
    if not isinstance(o, dict):
        return None
    for a, b in (("lo", "hi"), ("lo_ppm", "hi_ppm")):
        x, y = [m.get("v") if isinstance(m, dict) else m
                for m in (o.get(a), o.get(b))]
        if isinstance(x, int) and isinstance(y, int):
            return x, y
    return None


def decimals(obj, gov=None):
    """sentences._gov_decimals' rule (REQ-LB-104): the governing interval's
    half-width, else whole percent when exact, else one decimal."""
    if gov is None:
        return D2["plain_decimals"](ppm=obj.get("v"))
    return D2["plain_decimals"](*(_iv(gov) or ()))


def gov_of(row):
    """A row's governing interval: ``gov`` ("none" → none), else its own."""
    g = row.get("gov", row.get("low"))
    return None if g == "none" else g


def monograms():
    """Registered identity marks (config/harnesses.json; REQ-LB-215)."""
    import json
    from pathlib import Path
    cfg = json.loads(Path(__file__).resolve().parents[2].joinpath(
        "config", "harnesses.json").read_text())
    return {h["monogram"] for k in ("harnesses", "arms")
            for h in cfg.get(k, {}).values()} | set(cfg.get("levels", ()))


def label(obj, fmt, gov=None):
    """(display text, registered presentation key) of a value label."""
    if fmt == "usd":
        return D2["usd"](obj["v"]), "usd"
    key = "%s@%d" % (fmt, decimals(obj, gov))
    return sitekeys.PRESENTATIONS[key](obj), key


def interval_label(obj, fmt, gov=None):
    """Interval text from an interval-bearing object (own interval governs)."""
    lo, hi = _iv(obj)
    d = decimals(obj, obj if gov is None else gov)
    return (D2["rng"](lo, hi, d, "pct" if fmt == "pct" else "pts"),
            "rng@%d" % d if fmt == "pct" else "rngpts@%d" % d)


def absence(row):
    """(token, source obj | None) when sentences.is_absent holds."""
    p = row.get("point")
    if sitekeys.kind_of(p) == "absent" or p is None:
        tok = (p or {}).get("state") or (p or {}).get("absent_state") \
            or "not_computed"
        return TOKEN(tok) or tok, None
    if sitekeys.kind_of(p) == "text" and S.is_absent(p["text"]):
        return TOKEN(p["text"]) or p["text"], p  # a brace/bare token
    for k in ("basis", "status"):
        o = row.get(k)
        if o and S.is_absent({k: o["text"]}):
            return TOKEN(o["text"]) or o["text"], o
    return None


def no_interval(row):
    lo, hi = row.get("low"), row.get("high")
    if sitekeys.kind_of(lo) != "value" or sitekeys.kind_of(hi) != "value":
        return True
    if _iv(lo) != (lo["v"], hi["v"]) or row.get("fmt") == "usd":
        raise GuardError("interval ends disagree with their lo/hi, or a "
                         "ranged usd row (no D-2 usd range)")
    kind = ((row.get("point") or {}).get("interval") or {}).get("kind")
    return lo["v"] == hi["v"] or kind == "degenerate_reference"


def _text(cls, x, y, body, attrs=""):
    return '<text class="%s" x="%s" y="%s"%s>%s</text>' % (
        cls, geom.px(x), geom.px(y), attrs, ESC(body))


def _value(row):
    """(text, class, attrs): a provenance'd D-2 numeral or a token."""
    ab = absence(row)
    if ab:
        tok, src = ab
        return tok, "tok", ((prov_attrs(src["src"]) + ' data-fmt="token"')
                            if src else ' data-absent="%s"' % ESC(tok))
    text, key = label(row["point"], row.get("fmt", "pct"), gov_of(row))
    return text, "num", '%s data-fmt="%s"' % (
        prov_attrs(row["point"]["src"]), key)


SECOND, GROW = 220, 180  # a second line's offset under the track; row growth


def _row(row, axis, r, top, track):
    """One row (tenths): (svg, grew) — grew when a label fell back to a
    second line under the track (the placer's row 1)."""
    x0, x1 = track
    y_lab, y_trk = (top + 190, top + 140) if r["align"] == "start" else \
        (top + 140, top + 300)
    pos = lambda o: axes.position(axis, o["v"], x0, x1)  # noqa: E731
    cx, grew = r["chip"], False
    if row["mono"] not in monograms():
        raise GuardError("monogram %r is not registered" % row["mono"])
    out = ['<rect class="ck-chip" x="%s" y="%s" width="22" height="16"/>'
           % (geom.px(cx), geom.px(y_lab - 120)),
           _text("mono", cx + 110, y_lab, row["mono"]),
           _text("ck-name", cx + 300, y_lab, row["name"])]
    text, cls, attrs = _value(row)
    w = geom.text_width(text, SIZE)
    if absence(row):  # glyph + verbatim token in place of the mark
        out.append(marks.mark("absent", x0 + 60, y_trk, absence(row)[1]))
        if w > x1 - x0 - 180:
            raise GuardError("token %r wider than the track" % text)
        (tx, trow, _l), = place.place([(x0 + 180, text)], SIZE, x0, x1)
        grew = trow == 1
        out.append(_text(cls, x0 if grew else tx,
                         y_trk + (SECOND if grew else 40), text, attrs))
        return "".join(out), grew
    lo = max(r["value"][0], cx + 300 + geom.text_width(row["name"], SIZE))
    (vx, vrow, _l), = place.place(
        [(r["value"][1] - w if r["align"] == "end" else r["value"][0],
          text)], SIZE, lo, r["value"][1])
    grew = vrow == 1
    out.append(_text(cls, x0 if grew else vx, y_trk + SECOND if grew
                     else y_lab, text, attrs))
    p = row["point"]
    if no_interval(row):
        nw = geom.text_width(NO_INTERVAL, SIZE)
        nx = place.beside(pos(p), nw, x0, x1)
        if nx is None or grew:  # second line, with a leader to the mark
            (nx, _r, _l), = place.place([(pos(p), NO_INTERVAL)], SIZE,
                                        x0 + (w + 160 if grew else 0), x1)
            out.append('<line class="ck-leader" x1="%s" y1="%s" x2="%s" '
                       'y2="%s"/>' % (geom.px(pos(p)), geom.px(y_trk + 70),
                                      geom.px(pos(p)),
                                      geom.px(y_trk + SECOND - 110)))
            out.append(_text("ck-note", nx, y_trk + SECOND, NO_INTERVAL))
            grew = True
        else:
            out.append(_text("ck-note", nx, y_trk + 40, NO_INTERVAL))
    else:
        out.append(marks.mark(row.get("kind", "int"), pos(row["low"]), y_trk,
                              row["low"], pos(row["high"])))
    for name, o in row.get("extra", ()):
        out.append(marks.mark(name, pos(o), y_trk, o))
    out.append(marks.mark(row.get("point_mark", "needle"), pos(p), y_trk, p))
    return "".join(out), grew


def row_chart(spec, render):
    """One render (``wide`` | ``compact``) of a row chart: (width,
    height, SVG body) in tenths; the envelope wraps the body."""
    if render not in RENDERS:
        raise GuardError("render %r is not wide or compact" % render)
    if spec["axis"] not in axes.AXES:
        raise GuardError("axis kind %r is not registered" % spec["axis"])
    r = RENDERS[render]
    track = r["track"]
    if render == "wide":  # the label column grows to the widest name
        track = (max([track[0]] + [r["chip"] + 380 + geom.text_width(
            row["name"], SIZE) for row in spec["rows"]]), track[1])
        if track[1] - track[0] < 2000:
            raise GuardError("a row label leaves the wide track < 200 px")
    elif any(r["chip"] + 300 + geom.text_width(row["name"], SIZE) > track[1]
             for row in spec["rows"]):
        raise GuardError("a row name is wider than the compact render")
    body, top = [], r["top"]
    for row in spec["rows"]:
        svg, grew = _row(row, spec["axis"], r, top, track)
        body.append(svg)
        top += r["row_h"] + (GROW if grew else 0)
    body.insert(0, axes.axis_svg(spec["axis"], track[0], track[1], r["top"],
                                 top, SIZE))
    return r["w"], top + 300, "".join(body)


def table_rows(spec):
    """The data-table rows of a row chart: [(label text, [(cell text,
    cell html)…])] — each value repeated with its provenance."""
    rows = []
    for row in spec["rows"]:
        text, cls, attrs = _value(row)
        tag = "code" if cls == "tok" else "span"
        cells = [(text, '<%s class="%s"%s>%s</%s>'
                  % (tag, cls, attrs, ESC(text), tag))]
        if absence(row):
            cells.append(("", ""))  # the token stands for the interval too
        else:
            f = row.get("fmt", "pct")
            if no_interval(row):
                cells.append((NO_INTERVAL, ESC(NO_INTERVAL)))
            else:
                t, k = interval_label(row["low"], f)
                cells.append((t, '<span class="num"%s data-fmt="%s">%s'
                              '</span>' % (prov_attrs(row["low"]["src"]), k,
                                           ESC(t))))
        for _name, o in row.get("extra", ()):  # every drawn value
            t, k = label(o, row.get("fmt", "pct"), gov_of(row))
            cells.append((t, '<span class="num"%s data-fmt="%s">%s</span>'
                          % (prov_attrs(o["src"]), k, ESC(t))))
        rows.append(("%s %s" % (row["mono"], row["name"]), cells))
    return rows
