"""charts.kernel — the row-chart kernel, two fixed renders (wide: viewBox
720, labels left, values right; compact: 340, a label row above each
track), D-2 labels under the sentences' governing-interval rule, and
typed absences in place of marks (note 48 F7 rules 1, 2, 8, 9, 11;
REQ-LB-210/211/218/219/221). A row: {mono, name, point, low?, high?,
kind? (int | int-open | bound | ext-int | floor), point_mark?, fmt? (pct |
pts | usd), gov?, basis?, status?, extra? [(mark, value obj)]}. R8.14
(ADR-0467) adds: low/high as two bare bound objects (each cited apart),
``pair`` (a second value labelled "a → b", ``connect`` draws the rule),
``no_note``, ``bound_only`` (the interval is the value), ``group`` (a
numberless header above the row), ``selected`` (a decorative box), a
ranged ``floor`` extra and an ``arrow`` extra ("arrow", from, to).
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
    return {h["monogram"] for k in ("harnesses", "arms", "specimen", "spend")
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
    if _iv(lo) not in (None, (lo["v"], hi["v"])) or row.get("fmt") == "usd":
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
    if row.get("bound_only"):  # the bound itself is the row's value
        text, key = interval_label(row["low"], row.get("fmt", "pct"))
        return text, "num", '%s data-fmt="%s"' % (
            prov_attrs(row["low"]["src"]), key)
    text, key = label(row["point"], row.get("fmt", "pct"), gov_of(row))
    return text, "num", '%s data-fmt="%s"' % (
        prov_attrs(row["point"]["src"]), key)


def _values(row):
    """[(text, class, attrs)]: the value, then a ``pair`` value as "→ b".
    R8.17 (REQ-LB-250): an ``external`` row's numerals carry ``ext-v``."""
    out = [_value(row)]
    if row.get("pair") is not None and not absence(row):
        text, key = label(row["pair"], row.get("fmt", "pct"), gov_of(row))
        out.append(("→ " + text, "num", '%s data-fmt="%s"' % (
            prov_attrs(row["pair"]["src"]), key)))
    return [(t, c + " ext-v" if row.get("external") and c == "num" else c,
             a) for t, c, a in out]


def bare_interval(row):
    """(text, html) of an interval given as two bare bound objects: each
    end cited apart under its own D-2 key ("−7 to +6")."""
    lo, hi, f = row["low"], row["high"], row.get("fmt", "pct")
    d = D2["plain_decimals"](lo["v"], hi["v"])
    parts = [(sitekeys.PRESENTATIONS["%s@%d" % (f, d)](o), o)
             for o in (lo, hi)]
    return (" to ".join(t for t, _ in parts), " to ".join(
        '<span class="num"%s data-fmt="%s@%d">%s</span>'
        % (prov_attrs(o["src"]), f, d, ESC(t)) for t, o in parts))


SECOND, GROW = 220, 180  # a second line's offset under the track; row growth
NOTE_STEP = 170  # R8.31c: a wrapped note's second line, 17 px under its first


def _note_lines(note, width):
    """R8.31c (ADR-0492): the lines of a fixed note set from the track's
    start within ``width`` tenths — one line when it fits, else two,
    broken at the last clause boundary ("; ") where both lines fit, else
    the last such word boundary. Only the whitespace at the break
    differs from the note; GuardError when no two-line break fits."""
    if geom.text_width(note, SIZE) <= width:
        return [note]
    for sep in ("; ", " "):
        cuts = [i for i in range(len(note)) if note.startswith(sep, i)]
        for i in reversed(cuts):
            head, tail = note[:i + len(sep)].rstrip(), note[i + len(sep):]
            if geom.text_width(head, SIZE) <= width and \
                    geom.text_width(tail, SIZE) <= width:
                return [head, tail]
    raise GuardError("note %r does not fit the track on two lines" % note)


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
    box = ['<rect class="ck-sel" x="%s" y="%s" width="%s" height="%s"/>'
           % (geom.px(cx - 60), geom.px(top + 10), geom.px(r["w"] - cx + 20),
              geom.px(r["row_h"] + g - 20)) for g in (0, GROW)]

    def sel(grown):  # R8.18: the box grows with its row (second-line note)
        return [box[grown]] if row.get("selected") else []
    out = ['<rect class="ck-chip" x="%s" y="%s" width="22" height="16"/>'
            % (geom.px(cx), geom.px(y_lab - 120)),
            _text("mono", cx + 110, y_lab, row["mono"]),
            _text("ck-name", cx + 300, y_lab, row["name"])]
    vals = _values(row)
    gap = geom.text_width(" ", SIZE)
    ws = [geom.text_width(v[0], SIZE) for v in vals]
    w = geom.text_width(" ".join(v[0] for v in vals), SIZE)
    text, cls, attrs = vals[0]
    if absence(row):  # glyph + verbatim token in place of the mark
        out.append(marks.mark("absent", x0 + 60, y_trk, absence(row)[1]))
        if w > x1 - x0 - 180:
            raise GuardError("token %r wider than the track" % text)
        (tx, trow, _l), = place.place([(x0 + 180, text)], SIZE, x0, x1)
        grew = trow == 1
        out.append(_text(cls, x0 if grew else tx,
                         y_trk + (SECOND if grew else 40), text, attrs))
        return "".join(sel(grew) + out), grew
    lo = max(r["value"][0], cx + 300 + geom.text_width(row["name"], SIZE))
    (vx, vrow, _l), = place.place(
        [(r["value"][1] - w if r["align"] == "end" else r["value"][0],
          " ".join(v[0] for v in vals))], SIZE, lo, r["value"][1])
    grew = vrow == 1
    vx, vy = (x0, y_trk + SECOND) if grew else (vx, y_lab)
    for (t, c, a), wi in zip(vals, ws):
        out.append(_text(c, vx, vy, t, a))
        vx = vx + wi + gap
    if row.get("below_floor"):  # R8.31a (ADR-0489): a recorded value
        # under a log axis's floor is stated beside its note, never drawn
        a = axes.AXES[axis]
        if a["scale"] != "log" or row["point"]["v"] >= a["lo"]:
            raise GuardError("below_floor on a value the %s axis draws"
                             % axis)
        # R8.31c (ADR-0492): every line of the note lies inside the
        # track; a second line grows the row, and refuses when the values
        # already fell to the second line it would occupy
        lines = _note_lines(row.get("note_text", NO_INTERVAL), x1 - x0)
        if len(lines) > 1 and grew:
            raise GuardError("a wrapped below-floor note would collide with "
                             "values on the second line")
        for i, line in enumerate(lines):
            out.append(_text("ck-note", x0, y_trk + 40 + i * NOTE_STEP, line))
        grew = grew or len(lines) > 1
        return "".join(sel(grew) + out), grew
    p = row["point"]
    exs = row.get("extra", ())
    for e in [e for e in exs if e[0] in ("floor", "range")]:  # under all
        lo, hi = (e[1], e[2]) if e[0] == "range" else \
            ({"v": _iv(e[1])[0]}, {"v": _iv(e[1])[1]})
        out.append(marks.mark(e[0], pos(lo), y_trk, e[1], pos(hi)))
    if row.get("connect") and row.get("pair") is not None:
        out.append('<line class="ck-conn" x1="%s" y1="%s" x2="%s" y2="%s"/>'
                   % (geom.px(pos(p)), geom.px(y_trk),
                      geom.px(pos(row["pair"])), geom.px(y_trk)))
    if row.get("no_note"):
        pass
    elif no_interval(row):
        note = row.get("note_text", NO_INTERVAL)
        nw = geom.text_width(note, SIZE)
        nx = place.beside(pos(p), nw, x0, x1)
        if nx is None or grew:  # second line, with a leader to the mark
            (nx, _r, _l), = place.place([(pos(p), note)], SIZE,
                                        x0 + (w + 160 if grew else 0), x1)
            out.append('<line class="ck-leader" x1="%s" y1="%s" x2="%s" '
                       'y2="%s"/>' % (geom.px(pos(p)), geom.px(y_trk + 70),
                                      geom.px(pos(p)),
                                      geom.px(y_trk + SECOND - 110)))
            out.append(_text("ck-note", nx, y_trk + SECOND, note))
            grew = True
        else:
            out.append(_text("ck-note", nx, y_trk + 40, note))
    else:
        out.append(marks.mark(row.get("kind", "int"), pos(row["low"]), y_trk,
                              row["low"], pos(row["high"])))
    for e in [e for e in exs if e[0] not in ("floor", "range")]:
        out.append(marks.mark("arrow", pos(e[1]), y_trk - 110, None,
                              pos(e[2])) if e[0] == "arrow" else
                   marks.mark(e[0], pos(e[1]), y_trk, e[1]))
    if row.get("pair") is not None:
        out.append(marks.mark("ring", pos(row["pair"]), y_trk, row["pair"]))
    if not row.get("bound_only"):
        out.append(marks.mark(row.get("point_mark", "needle"), pos(p), y_trk,
                              p))
    return "".join(sel(grew) + out), grew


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
    body, top, steps = [], r["top"], []
    for row in spec["rows"]:
        if row.get("group"):  # a numberless group header (F11)
            if r["chip"] + geom.text_width(row["group"], SIZE) > r["w"]:
                raise GuardError("group label %r wider than the %s render"
                                 % (row["group"], render))
            body.append(_text("ck-group", r["chip"], top + 170,
                              row["group"]))
            top += 240
        svg, grew = _row(row, spec["axis"], r, top, track)
        # R8.17 (REQ-LB-250): an external row is one group the external
        # sub-check finds by its class; its label names "(external)"
        body.append('<g class="ck-ext-row">%s</g>' % svg
                    if row.get("external") else svg)
        if row.get("step") and not absence(row):  # chart (f)'s path
            steps.append((axes.position(spec["axis"], row["point"]["v"],
                                        *track),
                          top + (140 if r["align"] == "start" else 300)))
        top += r["row_h"] + (GROW if grew else 0)
    if len(steps) > 1:  # R8.17 (note 48 F13): a cumulative step line,
        # drawn beneath the rows so no label is struck through (R8.18)
        body.insert(0, '<path class="ck-step" d="M%s %s%s"/>' % (
            geom.px(steps[0][0]), geom.px(steps[0][1]), "".join(
                "V%sH%s" % (geom.px(y), geom.px(x)) for x, y in steps[1:])))
    body.insert(0, axes.axis_svg(spec["axis"], track[0], track[1], r["top"],
                                 top, SIZE))
    return r["w"], top + 300, "".join(body)


def _cell(text, attrs, cls="num"):
    return (text, '<span class="%s"%s>%s</span>' % (cls, attrs, ESC(text)))


def table_rows(spec):
    """The data-table rows of a row chart: [(label text, [(cell text,
    cell html)…])] — each value repeated with its provenance; rows are
    padded to one width."""
    rows = []
    for row in spec["rows"]:
        vals = _values(row)
        tag = "code" if vals[0][1] == "tok" else "span"
        cells = [(" ".join(v[0] for v in vals), " ".join(
            '<%s class="%s"%s>%s</%s>' % (tag if c == "tok" else "span", c,
                                          a, ESC(t), tag if c == "tok"
                                          else "span") for t, c, a in vals))]
        f = row.get("fmt", "pct")
        if absence(row):
            cells.append(("", ""))  # the token stands for the interval too
        elif row.get("bound_only"):
            cells.append((marks.MARKS["bound"], ESC(marks.MARKS["bound"])))
        elif row.get("no_note"):
            pass
        elif no_interval(row):
            note = row.get("note_text", NO_INTERVAL)
            cells.append((note, ESC(note)))
        elif _iv(row["low"]) is None:
            cells.append(bare_interval(row))
        else:
            t, k = interval_label(row["low"], f)
            cells.append(_cell(t, '%s data-fmt="%s"' % (
                prov_attrs(row["low"]["src"]), k)))
        for e in row.get("extra", ()):  # every drawn value
            if e[0] == "arrow":
                continue
            t, k = label(e[1], f, gov_of(row))
            cells.append(_cell(t, '%s data-fmt="%s"' % (prov_attrs(
                e[1]["src"]), k)))
            if e[0] == "range":  # R8.17: two usd ends, each cited apart
                cells[-1] = (" to ".join(D2["usd"](o["v"]) for o in e[1:3]),
                             " to ".join('<span class="num"%s data-fmt="usd">'
                                         '%s</span>' % (prov_attrs(o["src"]),
                                                        D2["usd"](o["v"]))
                                         for o in e[1:3]))
                continue
            if e[0] == "floor":  # the interval cites its low bound (e[2])
                lo = e[2] if len(e) > 2 else e[1]
                t, k = interval_label(lo, f)
                cells.append(_cell(t, '%s data-fmt="%s"' % (prov_attrs(
                    lo["src"]), k)))
        if row.get("external"):  # R8.17 (REQ-LB-250): every cited cell
            cells = [(t, h.replace('class="num"', 'class="num ext-v"'))
                     for t, h in cells]
        rows.append(("%s %s" % (row["mono"], row["name"]), cells))
    n = max([len(c) for _, c in rows], default=0)
    for _lbl, c in rows:
        while len(c) < n:
            c.append(("", ""))
    return rows
