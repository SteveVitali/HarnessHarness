"""charts.place — the deterministic label placer (REQ-LB-214): mono
widths (0.6 em), a 4 px pad, row 0 at the anchor, else row 1, else row 1
after the last label with a leader; work in (anchor, text) order.
"""
from . import geom

PAD = 40  # 4 px, in tenths


def _hits(x, w, boxes):
    return any(x < bx + bw + PAD and bx < x + w + PAD for bx, bw in boxes)


def place(items, size, lo, hi):
    """items: [(anchor_tenths, text)] → [(x, row, leader)] in input
    order (tenths; row 0 or 1; leader True when moved off its anchor)."""
    out = [None] * len(items)
    rows = ([], [])
    for i in sorted(range(len(items)), key=lambda k: (items[k][0],
                                                      items[k][1], k)):
        x, text = items[i]
        w = geom.text_width(text, size)
        x = max(lo, min(x, hi - w))
        if x + w <= hi and not _hits(x, w, rows[0]):
            row, leader = 0, x != items[i][0]
        elif not _hits(x, w, rows[1]):
            row, leader = 1, x != items[i][0]
        else:
            x = max(lo, min(hi - w, max([bx + bw + PAD
                                         for bx, bw in rows[1]] + [lo])))
            row, leader = 1, True
        rows[row].append((x, w))
        out[i] = (x, row, leader)
    return out


def beside(xm, w, x0, x1):
    """x of a ``w``-wide label beside a mark at ``xm`` within [x0, x1]:
    right of it (8 px gap), else left of it, else None — the caller then
    falls back to a second line with a leader."""
    if xm + 80 + w <= x1:
        return xm + 80
    if xm - 80 - w >= x0:
        return xm - 80 - w
    return None
