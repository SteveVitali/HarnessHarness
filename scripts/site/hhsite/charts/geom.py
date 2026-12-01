"""charts.geom — integer geometry in tenths of a pixel (REQ-LB-213):
half-up integer division, Decimal.log10 log positions quantized to one
tenth, mono label widths; no float reaches the SVG (note 48 F3, F7).
"""
from decimal import ROUND_HALF_UP, Decimal, localcontext

MONO_ADVANCE = (6, 10)  # 0.6 em per mono glyph (F7 rule 4)


def half_up(num, den):
    """num / den rounded half up (toward +inf at .5); den > 0."""
    if den <= 0:
        raise ValueError("half_up needs a positive denominator")
    return (2 * num + den) // (2 * den)


def lin(v, lo, hi, x0, x1):
    """Linear position (tenths) of integer ``v`` on [lo, hi] → [x0, x1];
    values outside the domain clamp to its ends."""
    v = min(max(v, lo), hi)
    return x0 + half_up((v - lo) * (x1 - x0), hi - lo)


def log_pos(v, lo, hi, x0, x1):
    """Log10 position (tenths) of positive integer ``v`` on [lo, hi]:
    Decimal.log10 at 28 digits, quantized half-up to one tenth."""
    if v <= 0 or lo <= 0 or hi <= lo:
        raise ValueError("a log axis needs 0 < lo < hi and v > 0")
    v = min(max(v, lo), hi)
    with localcontext() as ctx:
        ctx.prec = 28
        num = Decimal(v).log10() - Decimal(lo).log10()
        den = Decimal(hi).log10() - Decimal(lo).log10()
        pos = Decimal(x0) + num / den * Decimal(x1 - x0)
        return int(pos.quantize(Decimal(1), rounding=ROUND_HALF_UP))


def px(t):
    """Tenths → the SVG number string ("12", "12.5", "-0.5")."""
    sign = "-" if t < 0 else ""
    t = abs(t)
    whole, frac = t // 10, t % 10
    return "%s%d" % (sign, whole) if not frac else \
        "%s%d.%d" % (sign, whole, frac)


def text_width(text, size):
    """Estimated advance (tenths) of mono ``text`` at ``size`` px:
    len × 0.6 × size (F7 rule 4)."""
    return half_up(len(text) * MONO_ADVANCE[0] * size * 10,
                   MONO_ADVANCE[1])
