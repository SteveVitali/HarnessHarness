"""charts.envelope — the two-render pair (one 600 px media query shows
one; the other is display:none), SVG roots with role="img" and
aria-labelledby → <title> + <desc data-desc="table">, the legend
(aria-hidden keys), the figure envelope v2 (REQ-XF-109) and the heatmap
scroll region (note 48 F7 rules 2, 9, 10; REQ-LB-211/219/220).
"""
from ..components import ESC, GuardError, esc, receipt_rail
from . import geom, kernel, marks



def desc_text(rows):
    """The generated value sentence: every data-table row, in order."""
    return "; ".join("%s: %s" % (label, ", ".join(t for t, _ in cells
                                                  if t))
                     for label, cells in rows) + "."


def svg(fid, render, title, rows, size, body, kind="row"):
    """One render's SVG root around a kernel body (REQ-LB-220)."""
    tid, did = "%s-%s-t" % (fid, render[0]), "%s-%s-d" % (fid, render[0])
    return ('<svg class="ck ck-%s" viewBox="0 0 %s %s" role="img" '
            'aria-labelledby="%s %s" data-chart="%s"><title id="%s">%s'
            '</title><desc id="%s" data-desc="table">%s</desc>%s</svg>'
            % (render, geom.px(size[0]), geom.px(size[1]), tid, did, kind,
               tid, ESC(title),
               did, ESC(desc_text(rows)), body))


def pair(fid, title, spec, cells=None):
    """Both renders of one row chart plus its table rows; ``cells`` (spec,
    rows) → rows retypes a figure's own padded cells (R8.21c), so the
    table and the desc read the same cells."""
    rows = kernel.table_rows(spec)
    if cells is not None:
        rows = cells(spec, rows)
    out = []
    for render in ("wide", "compact"):
        w, h, body = kernel.row_chart(spec, render)
        out.append(svg(fid, render, title, rows, (w, h), body))
    return '<div class="ck-pair">%s</div>' % "".join(out), rows


def panels(fid, title, specs):
    """R8.14 (F12): side-by-side panels sharing one row set — each panel a
    wide + compact pair; one merged data table (cells in panel order)."""
    tabs = [kernel.table_rows(s) for _pid, _cap, s in specs]
    if any([l for l, _ in tb] != [l for l, _ in tabs[0]] for tb in tabs):
        raise GuardError("panels of %s do not share their rows" % fid)
    rows = [(lbl, [c for tb in tabs for c in tb[i][1]])
            for i, (lbl, _c) in enumerate(tabs[0])]
    out = []
    for pid, cap, s in specs:
        pair_ = []
        for render in ("wide", "compact"):
            w, h, body = kernel.row_chart(s, render)
            pair_.append(svg(pid, render, title, rows, (w, h), body))
        out.append('<div class="ck-panel"><p class="ck-cap">%s</p><div '
                   'class="ck-pair">%s</div></div>' % (ESC(cap),
                                                      "".join(pair_)))
    return '<div class="ck-panels">%s</div>' % "".join(out), rows


def legend(names):
    """Legend items: a decorative key (aria-hidden) + the meaning; an item
    may be (mark, meaning) when a figure's reading differs from the kit's
    default (R8.14); a meaning may be a cited ``Markup`` span (R9.3: A2's
    label as the external record states it)."""
    items = [n if isinstance(n, tuple) else (n, marks.MARKS[n])
             for n in names]
    for n, _m in items:
        if n not in marks.MARKS:
            raise GuardError("legend mark %r is not in the vocabulary" % n)
    return '<ul class="ck-legend">%s</ul>' % "".join(
        '<li>%s%s</li>' % (marks.legend_icon(n), esc(m)) for n, m in items)


def table(rows, head=("arm", "value", "interval")):
    """The always-present data table: every value with provenance."""
    return ('<table class="data ck-table"><thead><tr>%s</tr></thead>'
            '<tbody>%s</tbody></table>'
            % ("".join('<th scope="col">%s</th>' % ESC(h) for h in head),
               "".join('<tr><td class="name">%s</td>%s</tr>'
                       % (ESC(label), "".join('<td class="num">%s</td>' % c
                                              for _, c in cells))
                       for label, cells in rows)))


def figure(fid, title, subtitle, spec, howto, receipt, legend_names=(),
           head=("arm", "value", "interval"), prefix="", after="",
           cells=None):
    """The figure envelope v2 around one row chart, or around panels
    (``spec`` a list of (panel id, caption, spec)); ``after`` is
    numberless or cited HTML placed under the chart (captions, notes);
    ``cells`` — see ``pair``."""
    chart, rows = panels(fid, title, spec) if isinstance(spec, list) \
        else pair(fid, title, spec, cells)
    chart = "".join((chart, after))
    dl = "".join('<div><dt>%s</dt><dd>%s</dd></div>' % (ESC(k), esc(v))
                 for k, v in howto)
    return ('<figure class="fig ck-fig" id="%s"><h3>%s</h3>'
            '<p class="subtitle">%s</p><div class="figure-row">'
            '<div class="figure-body">%s%s<details class="howto"><summary>'
            'How to read this</summary><dl>%s</dl></details>'
            '<div class="table-wrap">%s</div></div>%s</div></figure>'
            % (ESC(fid), ESC(title), ESC(subtitle), chart,
               legend(legend_names) if legend_names else "", dl,
               table(rows, head), receipt_rail(receipt, prefix)))


def mini(fid, title, spec, howto, legend_names=(), head=("arm", "value",
                                                       "interval"),
         after=""):
    """R8.15 (note 48 F6): a findings card's mini-chart — the page chart's
    spec in the same pair (the card shows the compact render at every
    width), its legend, and "How to read this" holding the data table.
    The card's own h3 is the title; the receipt sits in the card foot."""
    chart, rows = pair(fid, title, spec)
    dl = "".join('<div><dt>%s</dt><dd>%s</dd></div>' % (ESC(k), esc(v))
                 for k, v in howto)
    return ('<figure class="fig ck-fig ck-mini" id="%s">%s%s%s'
            '<details class="howto"><summary>How to read this</summary>'
            '<dl>%s</dl><div class="table-wrap">%s</div></details></figure>'
            % (ESC(fid), chart, legend(legend_names) if legend_names else "",
               after, dl, table(rows, head)))


def scroll_region(label, inner):
    """The heatmap's labelled, focusable scroll region (REQ-LB-211)."""
    return ('<div class="ck-scroll" role="region" tabindex="0" '
            'aria-label="%s">%s</div>' % (ESC(label), inner))
