"""extpages — R8.17's renders (S-6 + S-7 + B4-T7; launch spec §3.3
REQ-LB-217/225/226/231/232/233/235/237/249/251, §3.4 REQ-LB-303/304/322/
338/339, §2.2 REQ-LA-110/112, §2.4 REQ-LA-230; note 48 F9, F13–F15, F20;
ADR-0471): ``/external/`` (charts (a′), (b) excerpt, (i) gap ledger, (k)
effort, the method-differences matrix, the diagnostic's pending state),
the P2 per-task grid and its external group, chart (f) on ``/spend/``,
chart (g) on ``/method/`` and the P4-C completion's authorization line.

Every builder reads ``unitdata``'s site-data keys only (REQ-LB-338) and
draws through the R8.13 kit; external (HF) values are drawn only in the
outline register, in rows labelled "(external)" (REQ-LB-217/250), never
on a cost axis (REQ-LB-231) and never beside HH pass^5/pass@5
(REQ-LB-339). No arithmetic over a record value happens here
(``derive.audit_source`` scans this module).
"""
import json

from . import meta, phasefigs, reader, sitekeys
from .charts import envelope
from .components import ESC, Markup, prov_attrs

EXT_ROW = phasefigs.EXT_ROW
SETS = (("P2-10", "phase 2's ten held-out tasks"),
        ("P4-C-37", "the P4-C held-out tasks"))


def _sp():
    from . import sitepages  # the page module owns the shared spans
    return sitepages


def _txt(o):
    return o["text"] if isinstance(o, dict) and "text" in o else ""


def _span(o):
    """A cited value/text span, or the typed token of an absent."""
    sp = _sp()
    if not isinstance(o, dict):
        return '<span class="absent-token">not_computed</span>'
    if "src" in o:
        return sp._span(o)
    if o.get("awaits"):  # a pending record: its awaited schema and gate
        return '<span class="absent-token">%s — awaits %s · %s</span>' % (
            ESC(o["state"]), ESC(o["awaits"]), ESC(o.get("gate", "—")))
    return sp._absent_span(o)


def _xs(o):
    """An external value span: the outline register's ``ext-v`` class on
    the cited element itself (REQ-LB-250)."""
    return _span(o).replace('class="num"', 'class="num ext-v"', 1)


def _tok(o, ext=False):
    """A record's typed token (a text member like ``unavailable{…}``),
    cited — the record's own words, never a site value."""
    cls = "tok ext-v" if ext else "tok"
    return '<code class="%s"%s>%s</code>' % (cls, prov_attrs(o["src"]),
                                             ESC(o["text"]))


def absence_line(o, what):
    """A component's typed absence inside a live page — state, reason,
    awaited schema and gate from the projection's absent object, as one
    line (a live page carries no absent block: REQ-LB-002, R8.9's unit
    rule; ADR-0471 decision 2)."""
    return ('<p class="small absence-line" data-absent-inline="%s">%s: '
            '<code>%s</code> — %s · awaits <code>%s</code> · gate <code>%s'
            '</code></p>' % (ESC(what), ESC(what), ESC(o["state"]),
                             ESC(o.get("reason", "—")),
                             ESC(o.get("awaits", "—")),
                             ESC(o.get("gate", "—"))))


def labels_html(ref, lede=True):
    """REQ-LA-110: A2's fixed label as the lede (``lede``; /external/'s
    page head prints it), then the record's labels — the label, release,
    date, provider and effort, the version differences — cited. R8.22b
    (REQ-LB-209 as written, ruling 2026-12-08T02:07:57Z; ADR-0481): a
    record label naming the HF board (the one rule, ``meta.hf_unlabelled``)
    is listed first, so A2's label — the record's own entry — follows it;
    every span stays the record's words."""
    lbs = list(ref["labels"])
    board = [lb for lb in lbs if meta.hf_unlabelled(_txt(lb))]
    own = [lb for lb in lbs if _txt(lb) == _txt(ref["label"])][:1] \
        or [ref["label"]]
    order = [*board, *own, *(lb for lb in lbs
                             if lb not in board and lb not in own)]
    return '%s<ul class="ext-labels">%s</ul>' % (
        '<p class="prose">%s</p>' % _span(ref["label"]) if lede else "",
        "".join("<li>%s</li>" % _span(lb) for lb in order))


def native(ref):
    """REQ-LA-112: the record's own label that P4-C's HH arm is the
    HH-native port (selected by its words, not its position)."""
    hit = [lb for lb in ref["labels"] if "HH-native port" in _txt(lb)]
    return _span(hit[0]) if hit else _span(
        {"state": "not_computed", "reason": "no native-port label"})


def _pts(o, d=1):
    """A ppm value as signed points through the registered D-2 transform."""
    if "src" not in o:
        return _span(o)
    return '<span class="num"%s data-fmt="pts@%d">%s</span>' % (
        prov_attrs(o["src"]), d, ESC(sitekeys.PRESENTATIONS["pts@%d" % d](
            o)))


def _pct(o):
    """A ppm level as a whole percent through the registered ``pct@0``
    presentation (an interval's level, e.g. 950000 → 95%)."""
    if "src" not in o:
        return _span(o)
    return '<span class="num"%s data-fmt="pct@0">%s</span>' % (
        prov_attrs(o["src"]), ESC(sitekeys.PRESENTATIONS["pct@0"](o)))


def _usd(o):
    """A micro-USD value through the kit's D-2 ``usd`` transform — the
    one formatter chart (f) and its ledger share."""
    if "src" not in o:
        return _span(o)
    return '<span class="num"%s data-fmt="usd">%s</span>' % (
        prov_attrs(o["src"]), ESC(sitekeys.PRESENTATIONS["usd"](o)))


def live(o):
    """A site-data body member that is not its designed absence."""
    return not (isinstance(o, dict) and "state" in o and "src" not in o)


# ── chart (a′): success rate, HH arms and HF external sub-rows ─────────
def rates_spec(x, set_id):
    """HH rows from the HH packets the record names; HF rows in the
    outline register under a numberless group (F8; REQ-LB-217)."""
    order = phasefigs.CFG["admission_order"]
    rows = sorted([r for r in x["rates"] if _txt(r["set"]) == set_id],
                  key=lambda r: (order.index(_txt(r["harness"])),
                                 _txt(r["effort"])))
    hh, seen = [], set()
    for r in rows:
        arm = _txt(r["harness"]) if _txt(r["hh_arm_kind"]) == "original" \
            else ("baseline" if _txt(r["effort"]) == "high" else "V1")
        if arm in seen:
            continue
        seen.add(arm)
        mono, name = phasefigs.who(arm)
        p = r["hh"]
        hh.append(dict(mono=mono, name=name, point=p["point"],
                       low=p.get("low"), high=p.get("high"),
                       kind="int-open"))
    ext = []
    for n, r in enumerate(rows):
        row = phasefigs.ext_row(r)
        if not n:
            row["group"] = "external reference rows"
        ext.append(row)
    return {"axis": "rate", "rows": [*hh, *ext]}


def fig_rates(x, set_id, caption, receipt, after=""):
    names = ["needle", "int-open", ("ext-pt", _txt(x["reference"]["label"])),
             "ext-int"]
    fid = "fig-ext-%s" % set_id.lower()
    return envelope.figure(
        fid, "Success rate on %s" % caption,
        "share of attempts that succeeded; HarnessHarness rows, then the "
        "external reference rows, in the outline register, on the same "
        "fixed full-range scale; nothing joins an HH mark to an external "
        "one",
        rates_spec(x, set_id),
        (("HH rows", "the HH packet's own estimate and interval, where it "
          "has one"), ("external rows", "the external record's equal-task "
          "mean with its task-bootstrap interval"),
         ("comparison", "descriptive; no test between HH and HF")),
        receipt, names, ("row", "success rate", "interval"), after=after)


# ── chart (k): effort difference, one sign from the records ────────────
def _sign(x):
    """The external record's one contrast label ("" without pairs)."""
    return _txt(x["paired"][0]["contrast"]) if x["paired"] else ""


def effort_spec(x):
    """Every external row in the record's one contrast; HH's row is the
    P4-C packet's own contrast with its credible interval, which
    ``unitdata.hh_effort`` projects only when the packet records that same
    sign — otherwise its typed token. The site never negates a value
    (REQ-LB-237; ADR-0475)."""
    rows = []
    for set_id, _cap in SETS:
        prs = [r for r in x["paired"] if _txt(r["set"]) == set_id]
        for n, r in enumerate(prs):
            mono, _n = phasefigs.who(_txt(r["harness"]))
            row = dict(mono=mono, name="%s %s" % (_txt(r["harness"]),
                                                  EXT_ROW),
                       point=r["diff_ppm"], low=r["low"], high=r["high"],
                       fmt="pts", kind="ext-int", point_mark="ext-pt",
                       external=True)
            if not n:
                row["group"] = "%s · %s" % (set_id, _txt(r["contrast"]))
            rows.append(row)
    hh = x["hh_effort"]
    row = dict(mono="HB", name="HH-native port, %s" % _sign(x),
               point=hh["point"], fmt="pts", group="HarnessHarness")
    if "src" in hh["point"]:  # the HH register: needle, HH interval mark
        row.update(low=hh["low"], high=hh["high"], kind="int" if hh[
            "separated"].get("v") is True else "int-open")
    rows.append(row)
    return {"axis": "points", "rows": rows}


def fig_effort(x, receipt, prefix):
    """Chart (k). The words follow what is drawn: with the HH row drawn,
    its contrast and credible interval are named from the packet; with
    its token, the token's own state and reason say why (honest
    refusal)."""
    sign, hh = _sign(x), x["hh_effort"]
    drawn = "src" in hh["point"]
    mark = "int-open" if drawn and hh["separated"].get("v") is not True \
        else "int"
    keys = [("ext-pt", _txt(x["reference"]["label"])), "ext-int",
            *([("needle", "HH point estimate, from the P4-C packet"), (
                mark, "HH %s interval, the pre-registered target%s" % (
                    _txt(hh["kind"]), ", not separated" if mark == "int-open"
                    else ""))] if drawn else ["absent"])]
    if drawn:
        contrast = "%s − %s" % (_txt(hh["member"]), _txt(hh["control"]))
        subtitle = ("paired difference between the external reference's "
                    "two efforts with its task-bootstrap interval, and HH's "
                    "P4-C contrast with its credible interval, in one sign "
                    "taken from the records")
        hh_how = ("the P4-C packet's %s contrast with its pre-registered "
                  "%s interval — not a bootstrap interval"
                  % (contrast, _txt(hh["kind"])))
        cap = ('<p class="ck-cap">HH row: the P4-C packet&#x27;s %s − %s '
               'contrast (%s), %s interval at level %s.</p>' % (
                   _span(hh["member"]), _span(hh["control"]),
                   _span(hh["direction"]), _span(hh["kind"]),
                   _pct(hh["level"])))
    else:
        subtitle = ("paired difference between the external reference's "
                    "two efforts, with its task-bootstrap interval, in the "
                    "record's own sign; HH's row is a typed token")
        hh_how = ("%s — %s; HH's contrast is shown on Phase 4 with its own "
                  "sign, and the site never negates a packet value"
                  % (hh["point"]["state"], hh["point"].get("reason", "—")))
        cap = ""
    howto = (("sign", "every drawn row is %s, as the records carry it; "
              "nothing is negated" % sign),
             ("external rows", "the external record's paired difference "
              "with its task-bootstrap interval, in the outline register"),
             ("HH row", hh_how),
             ("comparison", "descriptive; paired over a shared index "
              "stream; no test between HH and HF"))
    return envelope.figure(
        "fig-ext-effort", "Effort difference by harness (%s)" % sign,
        subtitle, effort_spec(x), howto, receipt, keys,
        ("row", "difference", "interval"), "",
        after='%s<p class="small"><a href="%sphase-4/">HH\'s recorded '
              'contrast, V1 − baseline, on Phase 4 →</a></p>' % (cap,
                                                                 prefix))


# ── chart (i): the gap ledger ──────────────────────────────────────────
def gap_spec(x, set_id):
    """One set's pairs (REQ-LB-251: P2's original harnesses and P4-C's
    native port never share a chart); the record's gap is HF − HH."""
    rows = []
    for g in [g for g in x["gap"]["pairs"] if _txt(g["set"]) == set_id]:
        hh_arm, vs = _txt(g["pair"]).split(" vs ", 1)
        mono, _n = phasefigs.who(hh_arm)
        rows.append(dict(mono=mono, name="vs external %s" % _ext_head(
            _txt(g["pair"])), point=g["gap_ppm"],
                         low=g["low"], high=g["high"], fmt="pts",
                         kind="int-open"))
    return {"axis": "gap-points", "rows": rows}


def share_rows(x):
    """Measured shares (needles) where a cause carries one (F15 (i))."""
    rows = []
    for c in x["gap"]["causes"]:
        for m in c["measures"]:
            if "src" not in m["value_ppm"]:
                continue
            what, pair = _txt(m["name"]).split(": ", 1)
            mono, _n = phasefigs.who(pair.split(" vs ", 1)[0])
            rows.append(dict(mono=mono, name=what, point=m["value_ppm"],
                             fmt="pts", no_note=True))
    return {"axis": "points", "rows": rows}


GAP_KEYS = [("needle", "gap, external minus HH — descriptive; not "
                       "causal"),
            ("int-open", "two-stage bootstrap interval of the gap")]


def _level(x, set_id):
    """R8.31a (ADR-0489): the interval level the record states for the
    set's first pair, a cited pct@0 numeral."""
    g = [g for g in x["gap"]["pairs"] if _txt(g["set"]) == set_id][0]
    return '<span class="num"%s data-fmt="pct@0">%s</span>' % (
        prov_attrs(g["level"]["src"]),
        ESC(sitekeys.PRESENTATIONS["pct@0"](g["level"])))


def fig_gap(x, receipt, prefix):
    label = _txt(x["gap"]["label"])
    figs = [envelope.figure(
        "fig-gap-%s" % set_id.lower(),
        "Gap on %s, external minus HH (%s)" % (cap, label),
        "the external reference's rate minus HH's on the same tasks (the "
        "record's per-task differences), with its two-stage bootstrap "
        "interval",
        gap_spec(x, set_id),
        (("estimand", "equal-task mean difference per pair, the external "
          "reference minus HH"),
         ("interval", Markup(
             "two-stage bootstrap (tasks, then attempts), %s"
             % _level(x, set_id))),
         ("reading", label)),
        receipt, GAP_KEYS, ("pair", "gap", "interval"), "",
        after='<p class="ck-cap">%s</p>' % native(x["reference"])
        if set_id == "P4-C-37" else "")
        for set_id, cap in SETS]
    figs.append(envelope.figure(
        "fig-gap-shares", "Measured shares of the gap (%s)" % label,
        "the share of each phase 2 pair's gap carried by the tasks a cause "
        "flags; a needle, never a bar",
        share_rows(x),
        (("share", "sum of per-task contributions over the flagged tasks, "
          "as the record computes it"), ("reading", label)),
        receipt, [("needle", "measured share — descriptive; not causal")],
        ("measure", "share"), ""))
    return "".join(figs)


def cause_table(x):
    """Ranked causes: evidence class, measures (each share labelled),
    residual, what would settle it — the record's words, cited."""
    label = _txt(x["gap"]["label"])
    rows = []
    for c in x["gap"]["causes"]:
        ms = []
        for m in c["measures"]:
            val = ("%s points · %s" % (_pts(m["value_ppm"]), ESC(label))
                   if "src" in m["value_ppm"] else
                   "%s of %s" % (_span(m["count"]), _span(m["of"]))
                   if "src" in m["count"] and "src" in m["of"] else
                   _span(m["count"]) if "src" in m["count"] else
                   _span(m["state"]) if "src" in m["state"] else "")
            ms.append("<li>%s: %s%s</li>" % (
                _span(m["name"]), val, " — %s" % _span(m["label"])
                if "src" in m["label"] else ""))
        res = c["residual"]
        res_html = _span(res) if isinstance(res, dict) else "".join(
            "<li>%s: %s</li>" % (_span(r["pair"]), _tok(r["state"])
                                 if "src" in r["state"] else
                                 "%s points (%s to %s)%s" % (
                                     _pts(r["gap_ppm"]), _pts(r["low"]),
                                     _pts(r["high"]), " — %s" % _span(
                                         r["label"]) if "src" in r["label"]
                                     else ""))
            for r in res)
        rows.append(
            '<tr><td class="num">%s</td><td>%s<br>%s · %s</td><td><ul>%s'
            '</ul></td><td>%s</td><td>%s<br><span class="micro">cannot '
            'establish: %s</span></td></tr>'
            % (_span(c["rank"]), _span(c["caption"]),
               _span(c["evidence_class"]), _tok(c["status_token"]),
               "".join(ms), res_html if isinstance(res, dict) else
               "<ul>%s</ul>" % res_html, _span(c["settling_experiment"]),
               _span(c["cannot_establish"])))
    return ('<div class="table-wrap"><table class="data causes"><thead><tr>'
            '<th>order in the record</th><th>cause · evidence class</th>'
            '<th>measures</th>'
            '<th>residual gap</th><th>what would settle it</th></tr></thead>'
            '<tbody>%s</tbody></table></div>' % "".join(rows))


# ── chart (b): per-task counts beside the HF board (excerpt) ──────────
def _heat(o):
    return "heat-%s" % o["v"] if isinstance(o.get("v"), int) else ""


def _ext_head(pair):
    """The external column of a pair ("… vs HF mini-swe-agent high" →
    "mini-swe-agent high"); the "(external)" suffix names the register."""
    vs = pair.split(" vs ", 1)[1]
    return vs[3:] if vs.startswith("HF ") else vs


def per_task_table(x, set_id):
    """Lexicographic task rows (never by outcome, REQ-LB-226): each task's
    HH row (solved of attempts, heat-tinted), then its own sub-row
    labelled "(external)" with the HF board's scored passes and unscored
    infra-excluded count in the outline register (F9; REQ-LB-217)."""
    rows = sorted([r for r in x["per_task"] if _txt(r["set"]) == set_id],
                  key=lambda r: (_txt(r["task"]), _txt(r["pair"])))
    pairs = sorted({_txt(r["pair"]) for r in rows})
    tasks = sorted({_txt(r["task"]) for r in rows})
    by = {(_txt(r["task"]), _txt(r["pair"])): r for r in rows}
    head = "".join('<th class="num">%s · vs %s</th>' % (
        ESC(p.split(" vs ")[0]), ESC(_ext_head(p))) for p in pairs)
    body = []
    for t in tasks:
        task = _span(by[(t, pairs[0])]["task"])
        body.append('<tr><th scope="row" class="name">%s</th>%s</tr>' % (
            task, "".join('<td class="num %s">%s of %s</td>'
                          % (_heat(by[(t, p)]["hh"]["k"]),
                             _span(by[(t, p)]["hh"]["k"]),
                             _span(by[(t, p)]["hh"]["n"])) for p in pairs)))
        body.append(
            '<tr class="ext-row"><th scope="row" class="name ext-v">%s %s'
            '</th>%s</tr>' % (task, EXT_ROW, "".join(
                '<td class="num ext-v">%s of %s%s</td>'
                % (_xs(by[(t, p)]["hf"]["k"]),
                   _xs(by[(t, p)]["hf"]["scored"]),
                   " (+%s infra-excluded, unscored)"
                   % _xs(by[(t, p)]["hf"]["infra_excluded"])
                   if by[(t, p)]["hf"]["infra_excluded"].get("v") else "")
                for p in pairs)))
    return ('<div class="ck-scroll" role="region" tabindex="0" aria-label='
            '"per-task counts, %s"><table class="data grid ext-grid"><thead>'
            '<tr><th>task</th>%s</tr></thead><tbody>%s</tbody></table></div>'
            % (ESC(set_id), head, "".join(body)))


WITHHELD = "withheld{site_lexicon}"


def lexicon_hits(t):
    """The site's surface word lists a visible string would break: the
    REQ-LB-208 forms (``meta.forbidden_hits``) and REQ-LA-004's
    ``plain_banned.surface`` (the sentences leg's list; one matcher)."""
    from .sentences import _word_hits
    lex = json.loads((meta._ROOT / meta.LEXICON_REL).read_text())
    return [*meta.forbidden_hits(t), *[
        e for e in lex.get("plain_banned", {}).get("surface", [])
        if _word_hits(e, t)]]


def _cell(o, ext=False):
    """A matrix cell verbatim, or — when the record's words break the
    site lexicon — a withheld token naming the record cell it stands for
    (operator ruling 2026-12-03T00:37:26Z, Q3; the cell returns verbatim
    once a reworded record version is pinned)."""
    if "src" in o and "text" in o and lexicon_hits(o["text"]):
        return ('<code class="tok%s">%s</code> <span class="micro" '
                'data-withheld="%s#%s">record cell <code>%s</code></span>'
                % (" ext-v" if ext else "", WITHHELD,
                   ESC(o["src"]["path"]), ESC(o["src"]["ptr"]),
                   ESC(o["src"]["ptr"])))
    return _span(o).replace("<span", '<span class="ext-v"', 1) if ext \
        and "text" in o else _span(o)


def method_matrix(x):
    """A2 F7's matrix from the external record: each dimension's HH row,
    then its "(external)" sub-row with the HF value (REQ-LB-217)."""
    return ('<div class="table-wrap"><table class="data"><thead><tr>'
            '<th>dimension</th><th>HH phase 2</th><th>HH P4-C</th>'
            '<th>source</th></tr></thead><tbody>%s</tbody></table></div>'
            % "".join(
                '<tr><th scope="row">%s</th><td>%s</td><td>%s</td><td>%s'
                '</td></tr><tr class="ext-row"><th scope="row" class="ext-v">'
                '%s %s</th><td colspan="3" class="ext-v">%s</td></tr>'
                % (_cell(m["dimension"]), _cell(m["hh_p2"]),
                   _cell(m["hh_p4c"]), _cell(m["source"]),
                   _cell(m["dimension"]), EXT_ROW, _cell(m["hf"], ext=True))
                for m in x["method_differences"]))


def context_table(x):
    """HF pass_all3 / pass_any3, display ``context_only``: a table of
    their own, never in a figure or sentence with HH pass^5/pass@5
    (REQ-LB-339)."""
    return ('<div class="table-wrap"><table class="data"><thead><tr><th>'
            'HF cell</th><th class="num">all three attempts passed</th>'
            '<th class="num">any attempt passed</th><th>display</th></tr>'
            '</thead><tbody>%s</tbody></table></div>' % "".join(
                '<tr><td class="name">%s %s · %s %s</td><td class="num '
                'ext-v">%s</td><td class="num ext-v">%s</td><td>%s</td>'
                '</tr>' % (ESC(_txt(c["harness"])), ESC(_txt(c["effort"])),
                           ESC(_txt(c["set"])), EXT_ROW,
                           _xs(c["pass_all3_ppm"]),
                           _xs(c["pass_any3_ppm"]),
                           _tok(c["pass_k_display"], ext=True))
                for c in x["context"]))


def gap_labels(x):
    """R9.3 (REQ-LA-215; DF-CAP8.1-2): the gap record's labels list,
    each the record's own cited words in record order — the operator-
    archive disclosure (P2 egress and timeout evidence is operator-
    archive-verified; the W4/W4x archive is private) among them."""
    return '<ul class="gap-labels">%s</ul>' % "".join(
        "<li>%s</li>" % _span(lb) for lb in x["gap"]["labels"])


def external_body(sd, pkts, commit, prefix):
    """The live ``/external/`` body (REQ-LH-021 page; F15 table post-LP1)."""
    sp = _sp()
    x = json.loads(sd["external.json"])["body"]
    ref = x["reference"]
    if not live(ref):  # the unit's gate open without its records: typed
        return absence_line(ref, "external reference")
    rc = sp._receipt(pkts["ext-hf-ref"], commit)
    rg = sp._receipt(pkts["gap-analysis"], commit)
    nat = native(ref)
    return "".join((
        labels_html(ref, lede=False),
        '<p class="small">Release %s (%s) · Space commit <code>%s</code> · '
        'recorded %s · index ingest %s</p>'
        % (_span(ref["id"]), _span(ref["date"]), _span(ref["space_commit"]),
           _span(ref["recorded_at"]), _tok(ref["ingest_state"])),
        "<h2>Success rate on the same tasks</h2>",
        fig_rates(x, "P2-10", SETS[0][1], rc),
        fig_rates(x, "P4-C-37", SETS[1][1], rc,
                  after='<p class="ck-cap">%s</p>' % nat),
        "<h2>Per-task outcomes (excerpt)</h2>",
        '<p class="prose">Tasks in byte-lexicographic order, never by '
        'outcome. HH counts are solved of attempts; the external record '
        'counts scored passes of scored attempts, with infra-excluded '
        'attempts unscored — counts, not attempt order.</p>',
        per_task_table(x, "P2-10"), '<p class="ck-cap">%s</p>' % nat,
        per_task_table(x, "P4-C-37"),
        "<h2>Effort</h2>", fig_effort(x, rc, prefix),
        "<h2>How the two setups differ</h2>", method_matrix(x),
        "<h2>Why our absolute numbers are lower</h2>",
        '<p class="prose">%s · %s</p>' % (_span(x["gap"]["label"]), nat),
        gap_labels(x),
        fig_gap(x, rg, prefix), cause_table(x),
        "<h3>Recorded absences</h3><ul>%s</ul>" % "".join(
            "<li>%s — %s</li>" % (_tok(a["id"]), _span(a["facts"]))
            for a in x["gap"]["absences"]),
        "<h2>HF reliability context</h2>", context_table(x),
        "<h2>Diagnostic (GAP-DX1)</h2>", diagnostic_html(x["diagnostic"]),
        "<h2>Pins and attribution</h2>",
        # R8.22b (REQ-LB-209; ADR-0481): A2's label (the record's span)
        # follows the attribution, which names the HF board
        '<p class="small">Source of the HF figures above — an external '
        'reference from a different serving setup, not an HH measurement: '
        '%s · %s</p><p class="small">Data licence: %s · gap extract '
        'recorded %s</p>' % (_span(ref["attribution"]), _span(ref["label"]),
                             _span(ref["licence_data"]),
                             _span(x["extract"]["recorded_at"]))))


def diagnostic_html(d):
    """REQ-LA-227/229 (R8.37): the diagnostic from its frozen record — the
    K11 headline, then the class verbatim with the freeze, the all-planned
    bounds, the manipulation check and the integrity counts, each cited;
    before the record is pinned, its typed absence."""
    if not live(d):
        return "".join((absence_line(d, "diagnostic"),
                        '<p class="small">Only the gap analysis above, which '
                        'needed no spend, is shown; the diagnostic renders '
                        'from its own record once a publication record pins '
                        'it.</p>'))
    head = d["headline"]["value"]

    def holds(o):  # the record's flag, cited, in words
        if "src" not in o:
            return _span(o)
        return _span(dict(o, text="holds" if o.get("v") else "does not hold"))

    def pts(o):  # a ppm difference as points, the registered pts@0 form
        if "src" not in o:
            return _span(o)
        return '<span class="num"%s data-fmt="pts@0">%s</span>' % (
            prov_attrs(o["src"]), ESC(sitekeys.PRESENTATIONS["pts@0"](o)))
    return "".join((
        '<p class="prose" data-tpl="%s">%s</p>' % (ESC(head["tpl"]),
                                                   ESC(head["text"])),
        '<p class="small">Outcome class %s · frozen %s under %s · '
        'all-planned bounds on Δ_E (arm B minus arm A, each unresolved '
        'slot counted both ways) %s to %s points · manipulation check: arm A %s, '
        'arm B %s · integrity flags %s, confirmed %s (%s)</p>' % (
            _tok(d["outcome"]), _span(d["frozen_at"]), _span(d["gate"]),
            pts(d["bounds"]["low"]), pts(d["bounds"]["high"]),
            holds(d["manipulation"]["A"]), holds(d["manipulation"]["B"]),
            _span(d["integrity"]["flagged"]),
            _span(d["integrity"]["confirmed"]),
            _span(d["integrity"]["label"])),
        correction_html(d.get("correction"))))


def correction_html(c):
    """R9.17 (REQ-LA-227; RI-01): beneath the frozen result, which stays of
    record, the dated correction's registered sentence, then the post hoc
    value, its label and its basis, verbatim and cited. Empty while the
    correction records are not site inputs. The value is a cited text
    span, as in the sentence, not a typed token: a token needs a glossary
    entry (check-site [gloss]) and none defines it (R9.18's rehearsal)."""
    if c is None:
        return ""
    s = c["sentence"]["value"]
    return ('<p class="prose" data-tpl="%s">%s</p><p class="small">Post hoc '
            'value %s (%s). Basis: %s</p>' % (
                ESC(s["tpl"]), ESC(s["text"]), _span(c["value"]),
                _span(c["label"]), _span(c["basis"])))


def external_panel_body(sd, which):
    """The live External-reference panel's record lines on /phase-2/ or
    /phase-4/: the release, and on phase 4 the native-port statement
    (REQ-LA-112) — the record's words, cited."""
    ref = json.loads(sd["external.json"])["body"]["reference"]
    if not live(ref):
        return absence_line(ref, "external reference")
    return '<p class="small">Release %s (%s)</p>%s' % (
        _span(ref["id"]), _span(ref["date"]),
        '<p class="small">%s</p>' % native(ref)
        if which == "phase-4" else "")


# ── the P2 per-task grid (chart (b), REQ-LB-303/225/226) ──────────────
def _pip(o):
    if o.get("v") is True:
        return "resolved", "solved"
    if o.get("v") is False:
        return "unresolved", "not solved"
    return "infra", _txt(o) or "unresolved slot"


def p2_grid(sd, prefix):
    """HH arms in admission order, k = 5 pips in replicate order with a
    redundant heat tint (counted from the pips shown — a presentation of
    the rendered cells, the order guard pins the counts)."""
    rows = json.loads(sd["phase2.json"])["body"]["per_task"]
    arms = [a for a in phasefigs.CFG["admission_order"]
            if rows and a in rows[0]["arms"]]
    head = "".join('<th class="num">%s</th>' % ESC(phasefigs.who(a)[1])
                   for a in arms)
    body = []
    for r in rows:
        cells = []
        for a in arms:
            pips = [(_pip(c["outcome"]), c) for c in r["arms"][a]]
            heat = "heat-%d" % len([1 for (k, _t), _c in pips
                                    if k == "resolved"])
            cells.append('<td class="num %s">%s</td>' % (heat, "".join(
                '<span class="pip p-%s" title="%s" aria-label="%s"%s>'
                '</span>' % (k, ESC("%s: %s" % (_txt(c["slot"]), t)),
                             ESC("%s: %s" % (_txt(c["slot"]), t)),
                             prov_attrs(c["outcome"]["src"]))
                for (k, t), c in pips)))
        body.append('<tr><th scope="row" class="name">%s</th>%s</tr>'
                    % (_span(r["task"]), "".join(cells)))
    return ('<div class="ck-scroll" role="region" tabindex="0" aria-label='
            '"phase 2 per-task grid"><table class="data grid"><thead><tr>'
            '<th>task</th>%s</tr></thead><tbody>%s</tbody></table></div>'
            % (head, "".join(body)))


def p2_external_group(sd):
    """The grid's separated external group: the HF board's counts on the
    same lexicographic task rows (the ``external`` unit's fragment)."""
    x = json.loads(sd["external.json"])["body"]
    return '<h2>External reference · same tasks</h2>%s%s' % (
        labels_html(x["reference"]), per_task_table(x, "P2-10"))


# ── chart (f): cumulative spend (REQ-LB-232/012/338) ──────────────────
ENVELOPES = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def spend_spec(ro):
    """One row per rollup line in record order: the needle at the line's
    precomputed ``cumulative_micros`` and a step through them; the
    program total's range from the record's totals; each envelope's cap
    on rows of its own (a cap bounds its scope, never the running
    total). No value is summed here."""
    rows = [dict(mono=meta_mono(_txt(ln["round"])), name=_txt(ln["id"]),
                 point=ln["cumulative_micros"], fmt="usd", no_note=True,
                 step=True) for ln in ro["lines"]]
    pr = ro["program"]
    rows.append(dict(mono="PT", name="program total, range", fmt="usd",
                     point=pr["lo_micros"], no_note=True,
                     extra=[("range", pr["lo_micros"], pr["hi_micros"])]))
    for n, (env, cap) in enumerate(envelopes(ro)):
        row = dict(mono="EN", name="envelope %s" % ENVELOPES[n], fmt="usd",
                   point=cap, point_mark="cap", no_note=True)
        if not n:
            row["group"] = "envelopes — each caps its own scope"
        rows.append(row)
    return {"axis": "usd-cum", "rows": rows}


def meta_mono(round_text):
    return phasefigs.CFG["spend"][round_text]["monogram"]


def envelopes(ro):
    """Distinct capped envelopes in first-line order: (id text, cap)."""
    out, seen = [], set()
    for ln in ro["lines"]:
        t = _txt(ln["envelope"])
        if "src" in ln["cap"] and t not in seen:
            seen.add(t)
            out.append((ln["envelope"], ln["cap"]))
    return out


def ledger_table(ro):
    """The ledger (the primary view on a phone): line · basis · amount ·
    range · cumulative · envelope — every amount from the rollup."""
    caps = {_txt(e): ENVELOPES[n] for n, (e, _c) in enumerate(envelopes(ro))}
    body = "".join(
        '<tr><td class="name">%s</td><td>%s</td><td>%s</td><td class="num">'
        '%s</td><td class="num">%s</td><td class="num">%s</td><td>%s%s</td>'
        '</tr>' % (_span(ln["id"]), _span(ln["component"]),
                   _span(ln["basis"]), _usd(ln["amount_micros"]),
                   "%s to %s" % (_usd(ln["range_lo"]), _usd(ln["range_hi"]))
                   if "src" in ln["range_lo"] else "—",
                   _usd(ln["cumulative_micros"]),
                   "envelope %s: " % caps[_txt(ln["envelope"])]
                   if _txt(ln["envelope"]) in caps else "",
                   _span(ln["envelope"])) for ln in ro["lines"])
    totals = "".join('<li>Round %s: %s to %s</li>' % (
        _span(t["round"]), _usd(t["lo_micros"]), _usd(t["hi_micros"]))
        for t in ro["rounds"])
    return ('<div class="table-wrap"><table class="data"><thead><tr><th>'
            'line</th><th>component</th><th>basis</th><th class="num">amount'
            '</th><th class="num">range across bases</th><th class="num">'
            'cumulative</th><th>envelope</th></tr></thead><tbody>%s</tbody>'
            '</table></div><h3>Round totals, from the record</h3><ul>%s</ul>'
            '<p class="small">%s</p><ul class="small">%s</ul>'
            % (body, totals, _span(ro["program"]["basis_note"]),
               "".join("<li>%s</li>" % _span(lb) for lb in ro["labels"])))


def spend_body(sd, pkts, commit):
    ro = json.loads(sd["spend.json"])["body"]["rollup"]
    if not live(ro):
        return "<h2>Program spend rollup</h2>%s" % absence_line(
            ro, "spend rollup")
    receipt = _sp()._receipt(pkts["spend-summary"], commit)
    return "".join(("<h2>Program spend rollup</h2>", envelope.figure(
        "fig-spend-steps", "Cumulative recorded spend",
        "the rollup's running total after each line, log scale; the "
        "program total's range across cost bases; each envelope's cap on "
        "a row of its own",
        spend_spec(ro),
        (("estimand", "recorded spend per line, cumulated by the record"),
         ("scale", "log USD; no bar from zero"),
         ("bases", "model and compute bases differ by line — read the "
          "ledger's basis column"),
         ("caps", "an envelope caps its own scope, not the running total")),
        receipt, [("needle", "cumulative recorded spend after the line"),
                  "range", "cap"], ("line", "cumulative", "range"),
        ""), ledger_table(ro)))


# ── chart (g): the method pipeline (REQ-LB-233; note 48 F14) ───────────
PHASES = ("phase-1", "phase-2", "phase-3", "phase-4")


def pipeline_figure(method, heads, live, public, commit, prefix):
    sp = _sp()
    stations = meta.load()["pipeline"]["stations"]
    ol = "".join('<li class="station%s" data-station="%s"><b>%s</b> '
                 '<span class="small">%s</span></li>'
                 % (" gated" if s.get("gated") else "", ESC(s["id"]),
                    ESC(s["name"]), ESC(s["text"])) for s in stations)
    rows = []
    for ph in PHASES:
        if public and ph != "phase-1" and not live.get(ph):
            rows.append('<tr><th scope="row">%s</th><td colspan="8">%s'
                        '</td></tr>' % (ESC(ph), sp._absent_span(
                            {"state": "not_yet_available",
                             "reason": "gated on the %s record" % ph})))
            continue
        head = heads.get(ph)
        cells = []
        for s in stations:
            sid = s["id"]
            if sid in ("gate", "publish"):
                if head is None:
                    cells.append(sp._absent_span({
                        "state": "not_yet_available",
                        "reason": "no publication record"}))
                    continue
                rel, doc = head
                member = "/gate_row" if sid == "gate" else "/recorded_at"
                cells.append(reader.cite(rel, member, doc[member[1:]],
                                         reader._sha(rel)))
                continue
            cells.append(_span(method["pipeline"][ph][sid]))
        rows.append('<tr><th scope="row">%s</th>%s</tr>'
                    % (ESC(ph), "".join("<td>%s</td>" % c for c in cells)))
    table = ('<div class="table-wrap"><table class="data pipeline-instances">'
             '<thead><tr><th>phase</th>%s</tr></thead><tbody>%s</tbody>'
             '</table></div>' % ("".join('<th>%s</th>' % ESC(s["name"])
                                         for s in stations), "".join(rows)))
    return ('<figure class="fig" id="fig-pipeline"><h3>How a number reaches '
            'this site</h3><p class="subtitle">eight stations; a square '
            'marker is an operator decision; the table names the committed '
            'record that instantiates each station per phase, or its typed '
            'absence</p><ol class="pipeline">%s</ol><details class="howto">'
            '<summary>How to read this</summary><dl><div><dt>instance</dt>'
            '<dd>a record member cited at the source commit; a token where '
            'no committed record among the site inputs instantiates the '
            'station</dd></div></dl></details>%s</figure>' % (ol, table))


# ── the P4-C completion's authorization (REQ-LB-304) ──────────────────
def completion_auth_line(p4):
    """Inline in the completion's dating line: the authorization record's
    gate, date, window and quote, or its typed absence (REQ-LB-304)."""
    a = p4.get("completion_auth") or {}
    if not live(a):
        return (' · <span data-auth="completion">authorization record: '
                '<code>%s</code> — awaits <code>%s</code> · gate <code>%s'
                '</code></span>' % (ESC(a.get("state", "not_computed")),
                                    ESC(a.get("awaits", "—")),
                                    ESC(a.get("gate", "—"))))
    return (' · <span data-auth="completion">authorized under %s '
            '(authorization record, recorded %s; window %s, quote %s)'
            '</span>' % (_span(a["gate"]), _span(a["recorded_at"]),
                         _span(a["window"]), _span(a["quote_id"])))
