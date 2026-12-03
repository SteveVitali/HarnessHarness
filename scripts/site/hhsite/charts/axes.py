"""charts.axes — the closed axis-kind registry (F7 rule 3): constant
gridlines and D-2 tick labels (REQ-LB-221). The group carries
data-axis; check-site's chart audit recomputes its ticks from here.
"""
from .. import derive
from ..components import GuardError
from . import geom

_D2 = derive.DERIVATIONS["D-2"]


def _ticks(values, fmt):
    return tuple((v, fmt(v)) for v in values)


# kind -> {scale, lo, hi, unit, ticks: ((value, label), …)}
AXES = {
    "rate": {"scale": "lin", "lo": 0, "hi": 1000000, "unit": "ppm",
             "ticks": _ticks((0, 250000, 500000, 750000, 1000000),
                             lambda v: _D2["pct"](v, 0))},
    "flip-share": {"scale": "lin", "lo": 0, "hi": 500000, "unit": "ppm",
                   "ticks": _ticks((0, 100000, 200000, 300000, 400000,
                                    500000), lambda v: _D2["pct"](v, 0))},
    "points": {"scale": "lin", "lo": -300000, "hi": 300000, "unit": "ppm",
               "ticks": _ticks(range(-300000, 300001, 100000),
                               lambda v: _D2["pts"](v, 0))},
    "usd-log": {"scale": "log", "lo": 1000, "hi": 10000000, "unit":
                "micros_usd", "ticks": _ticks((1000, 10000, 100000, 1000000,
                                               10000000), _D2["usd"])},
    # R8.17 (REQ-LB-235; note 48 F15 (i)): the gap ledger's HH − HF
    # points, wide enough for its two-stage intervals (to +52 points)
    "gap-points": {"scale": "lin", "lo": -200000, "hi": 600000,
                   "unit": "ppm", "ticks": _ticks(range(-200000, 600001,
                                                        200000),
                                                  lambda v: _D2["pts"](v, 0))},
    # R8.17 (REQ-LB-232; note 48 F13): chart (f)'s cumulative spend,
    # $1…$200 log; decade ticks (1–2–5 labels collide at 390 px)
    "usd-cum": {"scale": "log", "lo": 1000000, "hi": 200000000, "unit":
                "micros_usd", "ticks": _ticks((1000000, 10000000,
                                               100000000), _D2["usd"])},
}


def labels(kind):
    """The registered tick label sequence of an axis kind."""
    return [t for _, t in AXES[kind]["ticks"]]


def position(kind, v, x0, x1):
    """Tenths position of integer ``v`` on the axis's track [x0, x1]; a
    value outside the domain refuses (never a silent clamp)."""
    a = AXES[kind]
    if not a["lo"] <= v <= a["hi"]:
        raise GuardError("%r is outside the %s axis" % (v, kind))
    f = geom.log_pos if a["scale"] == "log" else geom.lin
    return f(v, a["lo"], a["hi"], x0, x1)


def axis_svg(kind, x0, x1, y_top, y_base, size):
    """Gridlines over [y_top, y_base] plus tick labels under y_base
    (tenths), in one ``g.ck-axis[data-axis]``; inner labels are centred,
    the end labels anchor inward (``lo``/``hi``) so none leaves the
    viewBox."""
    out = ['<g class="ck-axis" data-axis="%s">' % kind]
    ticks = AXES[kind]["ticks"]
    boxes = []  # label boxes: the ends anchor inward, the rest centre
    for i, (v, label) in enumerate(ticks):
        x, w = position(kind, v, x0, x1), geom.text_width(label, size)
        lo = x if i == 0 else (x - w if i == len(ticks) - 1 else x - w // 2)
        boxes.append((lo, lo + w))
    if any(b[0] < a[1] + 40 for a, b in zip(boxes, boxes[1:])):
        raise GuardError("%s tick labels collide on this track" % kind)
    for i, (v, label) in enumerate(ticks):
        x = geom.px(position(kind, v, x0, x1))
        end = " lo" if i == 0 else (" hi" if i == len(ticks) - 1 else "")
        out.append('<line class="ck-grid" x1="%s" y1="%s" x2="%s" y2="%s"/>'
                   % (x, geom.px(y_top), x, geom.px(y_base)))
        out.append('<text class="ck-tick%s" x="%s" y="%s">%s</text>'
                   % (end, x, geom.px(y_base + size * 10 + 30), label))
    out.append('<line class="ck-base" x1="%s" y1="%s" x2="%s" y2="%s"/>'
               % (geom.px(x0), geom.px(y_base), geom.px(x1),
                  geom.px(y_base)))
    return "".join(out) + "</g>"
