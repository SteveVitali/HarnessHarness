"""charts.marks — the closed mark vocabulary (note 48 F7 rule 6): each
mark is one <g class="m-<name>">, styled by CSS classes only
(REQ-LB-216); a value mark carries its value's data-src/data-sha and
refuses without one (REQ-LB-219).
"""
from ..components import GuardError, prov_attrs
from . import geom

# name -> legend meaning; the set is closed (an unknown name refuses).
MARKS = {
    "needle": "HH point estimate", "int-open": "HH interval, not separated",
    "int": "HH interval, separated by the recorded test",
    "bound": "all-planned bound, not an interval estimate",
    "ext-pt": "external (HF) point", "ext-int": "external (HF) interval",
    "floor": "chance-alone band", "pip-on": "one attempt solved",
    "pip-off": "one attempt not solved", "dot": "pass^k", "ring": "pass@k",
    "ext-pip-on": "one HF scored attempt solved",
    "ext-pip-off": "one HF scored attempt not solved",
    "infra": "infra-excluded, unscored",
    "arrow": "reading path, not a quantity",
    # R8.17 (REQ-LB-232; note 48 F13): chart (f)'s range and envelope cap
    "range": "range across cost bases", "cap": "an envelope's cap",
    "absent": "typed absence: the token stands in place of the mark"}
NON_VALUE = frozenset({"arrow", "absent"})


def _line(x1, y1, x2, y2):
    P = geom.px
    return '<line x1="%s" y1="%s" x2="%s" y2="%s"/>' % (P(x1), P(y1), P(x2),
                                                     P(y2))


def _diamond(x, y, r):
    P = geom.px
    return '<path d="M%s %sL%s %sL%s %sL%s %sZ"/>' % (
        P(x), P(y - r), P(x + r), P(y), P(x), P(y + r), P(x - r), P(y))


def _circle(x, y, r):
    return '<circle cx="%s" cy="%s" r="%s"/>' % (geom.px(x), geom.px(y),
                                                geom.px(r))


def shape(name, x0, x1, y):
    """The primitives of one mark (tenths). Ranged marks span x0…x1."""
    if name == "needle":
        return _line(x0, y - 70, x0, y + 70)
    if name in ("int", "bound", "ext-int"):
        caps = "" if name != "int" else \
            _line(x0, y - 30, x0, y + 30) + _line(x1, y - 30, x1, y + 30)
        note = '<text class="ck-note" x="%s" y="%s">bound</text>' % (
            geom.px(x0), geom.px(y + 120)) if name == "bound" else ""
        return _line(x0, y, x1, y) + caps + note
    if name == "int-open":
        return (_line(x0, y - 20, x1, y - 20) + _line(x0, y + 20, x1, y + 20)
                + _line(x0, y - 30, x0, y + 30) + _line(x1, y - 30, x1, y + 30))
    if name == "cap":
        return _line(x0, y - 90, x0, y + 90)
    if name in ("floor", "range"):
        P = geom.px
        return '<rect x="%s" y="%s" width="%s" height="%s"/>' % (
            P(x0), P(y - 80), P(x1 - x0), P(160))
    if name in ("ext-pt", "ext-pip-on", "ext-pip-off"):
        return _diamond(x0, y, 50)
    if name in ("pip-on", "pip-off", "dot", "ring"):
        return _circle(x0, y, 40)
    if name == "infra":
        P = geom.px
        return ('<rect x="%s" y="%s" width="%s" height="%s"/>'  # tenths
                % (P(x0 - 40), P(y - 40), P(80), P(80)) +
                _line(x0 - 40, y + 40, x0 + 40, y - 40))
    if name == "arrow":  # the head points the way the reading runs
        h = 50 if x1 >= x0 else -50
        return _line(x0, y, x1, y) + _line(x1 - h, y - 30, x1, y) + \
            _line(x1 - h, y + 30, x1, y)
    if name == "absent":
        return _circle(x0, y, 50)
    raise GuardError("mark %r is outside the closed vocabulary" % name)


def mark(name, x0, y, obj=None, x1=None):
    """One mark group; a value mark needs a site-data object with src."""
    if name not in MARKS:
        raise GuardError("mark %r is outside the closed vocabulary" % name)
    src = (obj or {}).get("src")
    if name not in NON_VALUE and not src:
        raise GuardError("value mark %r without data-src" % name)
    return '<g class="m-%s"%s>%s</g>' % (  # R8.14: non-value marks cite none
        name, "" if name in NON_VALUE else prov_attrs(src),
        shape(name, x0, x0 if x1 is None else x1, y))


# R8.17 (DF-R8.13-2): a key draws inside its 24 × 12 viewBox — the
# needle, floor and bound primitives are taller than a key (the bound's
# note fell at y 18), so a key draws these fitted forms; the meaning is
# the legend text beside the key. audit.key_overflow checks every key.
_KEY_FIT = {
    "needle": '<line x1="12" y1="0" x2="12" y2="12"/>',
    "floor": '<rect x="4" y="2" width="16" height="8"/>',
    "bound": '<line x1="4" y1="6" x2="20" y2="6"/>',
    "cap": '<line x1="12" y1="0" x2="12" y2="12"/>',
    "range": '<rect x="4" y="2" width="16" height="8"/>'}


def legend_icon(name):
    """A decorative legend key (aria-hidden, REQ-LB-220)."""
    return ('<svg class="ck-key" aria-hidden="true" viewBox="0 0 24 12">'
            '<g class="m-%s">%s</g></svg>'
            % (name, _KEY_FIT[name] if name in _KEY_FIT else
               shape(name, 40, 200, 60) if name in (
                   "int", "int-open", "ext-int", "arrow")
               else shape(name, 120, 120, 60)))
