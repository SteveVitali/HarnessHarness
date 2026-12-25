"""phasefigs — the phase 2–4 figures on the R8.13 kit (R8.14, S-2 + S-3;
launch spec §3.3 REQ-LB-204/223/224/227/228/229/230/234/236, §2.1
REQ-LA-003/005; note 48 F8, F10–F12, F15; ADR-0467): chart specs over
site-data objects, the P3 parity ladder, the frontier refusal, the N-5
caveat, the REQ-LA-003 Δ guard and the chart-(d) export for docs.

Builders read site-data value/text objects and the harness config only;
every numeral reaches a page through the kit (D-2 presentations with
data-src) or a cited span — no arithmetic over packet values here
(``derive.audit_source`` scans this module). Prose never becomes
geometry: an optimism range is shown as its verbatim label text.
"""
import json
import re
from html.parser import HTMLParser
from pathlib import Path

from .charts import envelope, kernel
from .components import (ESC, GuardError, Markup, prov_attrs, stamp,
                         verdict_stamp)

SITE = Path(__file__).resolve().parent.parent
CFG = json.loads((SITE / "config" / "harnesses.json").read_text())
EXT_ABSENT = ("External reference not yet available (awaits "
              "hh-external-reference/1)")
EXT_ROW = "(external)"  # an external row's label suffix (REQ-LB-217/250)
CALLOUT = "did not hold up on held-out tasks, as the design warned"
# the docs export set (REQ-LC-238): (file stem, figure id, title); R8.20
# exported chart (d); R8.28 (DF-R8.20-1, ADR-0486) adds chart (a′) with
# the external rows and the P4-C spend panel the dated write-up shows
FIGS = (("shrinkage", "fig-sh-p4c",
         "From exploration to held-out confirmation"),
        ("rates-p2-external", "fig-ext-p2-10",
         "Success rate on phase 2's ten held-out tasks"),
        ("spend-p4c", "fig-ca-p4c-c",
         "Model spend per attempt (log scale)"))
EXPORT_INPUTS = ("phase4.json", "external.json")  # site-data bodies


def _num(o):
    """A cited count/value span (the provenance leg recomputes it)."""
    if not isinstance(o, dict) or "v" not in o:
        return '<span class="absent-token">not_computed</span>'
    return '<span class="num"%s>%s</span>' % (prov_attrs(o.get("src")),
                                             ESC(str(o["v"])))


def _txt(o):
    """A cited text span, byte-for-byte; a missing member is typed."""
    if not isinstance(o, dict) or "text" not in o:
        return '<span class="absent-token">not_computed</span>'
    return '<span%s>%s</span>' % (prov_attrs(o.get("src")), ESC(o["text"]))


def _get(o, *keys):
    for k in keys:
        o = o.get(k) if isinstance(o, dict) else None
    return o


def arms(p):
    """P2 arms in admission order (harnesses.json), never by rate."""
    order = CFG["admission_order"]
    return sorted(p.get("harnesses") or [],
                  key=lambda h: (h["id"] not in order,
                                 order.index(h["id"]) if h["id"] in order
                                 else 0, h["id"]))


def who(hid):
    h = CFG["harnesses"].get(hid) or CFG["arms"].get(hid)
    if h is None:
        raise GuardError("arm %r has no registered monogram" % hid)
    return h["monogram"], h["name"]


def _is_ref(key, ref):
    """A packet pair key ("hh/<harness>@<version>") names the reference."""
    return key == ref or key.startswith("hh/%s@" % ref)


def _ref(p):
    return (_get(p, "family", "reference") or {}).get("text",
                                                     "mini-swe-agent")


# ── (a) per-arm success rate, HF sub-rows once the external record ─────
def _text(o):
    return o["text"] if isinstance(o, dict) and "text" in o else ""


def ext_row(r):
    """One external (HF) row from an ``external.json`` rates row: the
    record's equal-task mean and task-bootstrap interval in the outline
    register, labelled "(external)" (REQ-LB-217/250; charts (a), (a′))."""
    mono, _name = who(_text(r["harness"]))
    return dict(mono=mono, name="%s %s %s" % (
        _text(r["harness_name"]), _text(r["effort"]), EXT_ROW),
        point=r["hf"], low=r["hf_low"], high=r["hf_high"], kind="ext-int",
        point_mark="ext-pt", external=True)


def ext_label(x):
    """A2's fixed label as the external record states it, or "" when
    ``x`` (an ``external.json`` body) draws no rates."""
    return _text(_get(x, "reference", "label")) \
        if isinstance(_get(x, "rates"), list) else ""


def rates_p2(p, x=None):
    """Chart (a) spec (F8; REQ-LB-223/224): admission-order rows, the
    finite-manifest interval outline (not separated) or solid
    (separated by the recorded test), needle at θ, fixed 0–100 %. R9.3
    (ADR-0511): with the pinned external record's body ``x`` (only when
    the ``external`` unit is live), each arm is followed by its HF
    sub-row on the P2 set at high effort (P2's pinned effort)."""
    ext = {_text(r["harness"]): ext_row(r)
           for r in (_get(x, "rates") if ext_label(x) else ())
           if _text(r["set"]) == "P2-10" and _text(r["effort"]) == "high"}
    rows = []
    for h in arms(p):
        th = h["theta"]
        sep = _get(h, "delta_vs_ref", "separated", "v") is True
        mono, name = who(h["id"])
        rows.append(dict(mono=mono, name=name, point=th["point"],
                         low=th["low"], high=th["high"],
                         kind="int" if sep else "int-open"))
        if h["id"] in ext:
            rows.append(ext[h["id"]])
    return {"axis": "rate", "rows": rows}


def rates_p2_keys(spec, x=None, base=("needle", "int-open", "int")):
    """Chart (a)'s legend: the HH marks drawn, then — with HF sub-rows —
    the external point under A2's fixed label (the record's cited span,
    RI-12) and its interval."""
    names = [n for n in base if n != "int" or any(
        r["kind"] == "int" for r in spec["rows"])]
    ext = [("ext-pt", Markup(_txt(x["reference"]["label"]))), "ext-int"] \
        if any(r.get("external") for r in spec["rows"]) else []
    return [*names, *ext]


def fig_rates_p2(p, receipt, prefix="", fid="fig-dw-p2", x=None,
                 ext_note=True):
    """Chart (a)'s figure; ``fid`` names it where a second page renders it
    (R8.21c: the /how-to-read/ specimen, ADR-0476); ``x`` as in
    ``rates_p2``. The absence line and the "not drawn" entry show only
    while no HF sub-row is drawn (REQ-LB-224); ``ext_note=False`` (the
    HH-only specimen, R9.3) states neither, since the record is pinned."""
    spec = rates_p2(p, x)
    names = rates_p2_keys(spec, x)
    drawn = any(r.get("external") for r in spec["rows"])
    quiet = not drawn and not ext_note
    return envelope.figure(
        fid, "Success rate by arm",
        "share of attempts that succeeded, per arm, on a fixed full-range "
        "scale; finite-manifest interval, outline when the Holm test did "
        "not separate the arm%s" % ("; under each arm, the external "
                                    "reference row, in the outline register"
                                    if drawn else ""),
        spec, (("estimand", "per-arm success rate over the joint "
                      "population"),
                     ("interval", "finite-manifest interval; no level is "
                      "recorded"),
                     ("order", "admission order, never rank"),
                     *(() if quiet else (("external", "the external "
                      "record's equal-task mean at high effort with its "
                      "task-bootstrap interval; descriptive, no test "
                      "between HH and HF" if drawn else "not drawn: the "
                      "external record is not pinned"),))),
        receipt, names, ("arm", "success rate", "interval"), prefix,
        after="" if drawn or quiet else '<p class="ck-absence" data-absent='
        '"external">%s</p>' % ESC(EXT_ABSENT))


# ── (c) reliability dumbbell, pass^k → pass@k ──────────────────────────
def reliability_p2(p):
    """Chart (c) spec (F10; REQ-LB-227): a dot at pass^k, a ring at
    pass@k, the rule between, the θ needle ("average attempt")."""
    rows = []
    for h in arms(p):
        pa = h["pass_at"]
        mono, name = who(h["id"])
        rows.append(dict(mono=mono, name=name, point=pa["all_ppm"],
                         point_mark="dot", pair=pa["any_ppm"],
                         connect=True, no_note=True, gov="none",
                         extra=[("needle", h["theta"]["point"])]))
    return {"axis": "rate", "rows": rows}


def fig_reliability_p2(p, receipt, prefix=""):
    low_k = [h["pass_at"]["k"] for h in arms(p)
             if _get(h, "pass_at", "k", "v") is None
             or h["pass_at"]["k"]["v"] < 3]
    if low_k:  # REQ-XF-112's reserved wording, k cited
        k = low_k[0]
        return refusal("pass^k and pass@k are not computed below three "
                       "attempts:", tail='not computed — R=%s' % _num(k))
    return envelope.figure(
        "fig-rel-p2", "Reliability over repeated attempts",
        "pass^k (every attempt solved) to pass@k (any attempt solved) on "
        "a fixed full-range scale; the needle is the average attempt",
        reliability_p2(p),
        (("filled dot", "pass^k: the share of tasks solved on every "
                "attempt"),
               ("ring", "pass@k: the share of tasks solved on any attempt"),
               ("needle", "the average attempt (the success rate)"),
               ("external", "the external board's values use fewer "
                "attempts and are never co-plotted")),
        receipt, ["dot", "ring", "needle"],
        ("arm", "pass^k → pass@k", "average attempt"), prefix)


def refusal(text, tail=""):
    """A typed absence in place of a chart (never an empty chart); ``tail``
    is cited HTML (a reserved string with its cited count)."""
    return ('<div class="refusal">%s <span>%s</span>%s</div>'
            % (stamp("absent", "not computed"), ESC(text),
               (" <span>%s</span>" % tail) if tail else ""))


# ── (h) harness swap vs rerun noise ────────────────────────────────────
def noise_p2(p):
    """Chart (h) spec (F15; REQ-LB-234): each arm's rerun-flip interval
    as a floor band; the swap-flip interval and needle over it (vs the
    reference arm); the reference arm shows its floor only."""
    ref = _ref(p)
    rows = []
    for h in arms(p):
        fl = h["flips"]
        mono, name = who(h["id"])
        swap = [v for k, v in sorted((fl.get("swap_vs") or {}).items())
                if _is_ref(k, ref)]
        if h["id"] == ref or not swap:
            # R8.21c (DF-G41-1 item 4): this row's own point and interval
            # are the rerun values, so its rerun-floor cells are typed
            rows.append(dict(mono=mono, name="%s — rerun" % name,
                             kind="floor", point=fl["rerun"]["point"],
                             low=fl["rerun"]["low"],
                             high=fl["rerun"]["high"],
                             typed_pad=NOISE_REF_TOKEN))
            continue
        s = swap[0]
        rows.append(dict(mono=mono, name="%s — swap" % name,
                         kind="int", point=s["point"], low=s["low"],
                         high=s["high"],
                         extra=[("floor", fl["rerun"]["point"],
                                 fl["rerun"]["low"])]))
    return {"axis": "flip-share", "rows": rows}


NOISE_REF_TOKEN = "not_applicable{reference_arm}"


def typed_pad(spec, rows):
    """R8.21c (DF-G41-1 item 4; GATE DECISIONS 2026-12-03T17:27:22Z): a
    row whose spec names ``typed_pad`` renders that absent_phrases token
    in its padded cells (D-13 reads its head), never a blank — local to
    the figure; ``kernel.table_rows``'s shared padding is unchanged. A row
    whose value is itself an absence keeps its pad: its token stands for
    the interval too."""
    out = []
    for row, (lbl, cs) in zip(spec["rows"], rows):
        tok = None if kernel.absence(row) else row.get("typed_pad")
        out.append((lbl, [(tok, '<code class="tok" data-absent="%s">%s'
                                '</code>' % (ESC(tok), ESC(tok)))
                          if tok and c == ("", "") else c for c in cs]))
    return out


def excess_notes(p):
    """Harness excess as text only — never a difference or separation."""
    ref, out = _ref(p), []
    for h in arms(p):
        for k, v in sorted((_get(h, "flips", "harness_excess") or {})
                           .items()):
            if h["id"] == ref or not _is_ref(k, ref):
                continue
            t, key = kernel.label(v["point"], "pts", v["point"])
            it, ik = kernel.interval_label(v["low"], "pts")
            out.append('<li>%s vs %s — %s <span class="num"%s data-fmt="%s">'
                       '%s</span> points (<span class="num"%s data-fmt="%s">'
                       '%s</span>), descriptive</li>'
                       % (ESC(who(h["id"])[1]), ESC(ref), _txt(v["label"]),
                          prov_attrs(v["point"]["src"]), key, ESC(t),
                          prov_attrs(v["low"]["src"]), ik, ESC(it)))
    return '<ul class="ck-notes">%s</ul>' % "".join(out) if out else ""


def fig_noise_p2(p, receipt, prefix=""):
    lab = _get(arms(p)[0], "flips", "label") if arms(p) else None
    return envelope.figure(
        "fig-noise-p2", "Harness swap vs rerun noise",
        "flip share, a diagnostic on a fixed scale up to one half: the "
        "shaded floor is the arm's rerun-flip interval; the swap-flip "
        "interval and needle (swapped against %s) sit over it" % _ref(p),
        noise_p2(p),
        (("floor", "rerun flips: the same harness run again"),
               ("interval and needle", "swap flips against the reference "
                "arm"),
               ("harness excess", "listed as text under the chart; "
                "descriptive, not a test")),
        receipt, [("floor", "rerun-flip interval, the noise floor"),
                  "needle"],
        ("row", "flip share", "interval", "rerun floor", "rerun interval"),
        prefix, after='<p class="ck-cap">%s</p>%s'
        % (_txt(lab), excess_notes(p)), cells=typed_pad)


# ── (e) cost: the P2 strip and the frontier refusal ────────────────────
def cost_p2(p):
    """The P2 cost strip (F12; REQ-LB-230, REQ-LA-005): model spend per
    attempt on a log axis; an unmetered arm is its basis token, cited to
    ``cost/per_trial/basis`` — never a $0 mark."""
    rows = []
    for h in arms(p):
        pt = h["cost"]["per_trial"]
        mono, name = who(h["id"])
        rows.append(dict(mono=mono, name=name, fmt="usd",
                         point=pt["micros"], basis=pt["basis"]))
    return {"axis": "usd-log", "rows": rows}


def fig_cost_p2(p, receipt, prefix=""):
    return envelope.figure(
        "fig-cost-p2", "Model spend per attempt",
        "model spend only, log scale; an arm that was not metered shows "
        "its typed absence, never a zero",
        cost_p2(p),
        (("needle", "recorded model spend per attempt"),
               ("dotted ring", "not metered: the token stands in place of "
                "the mark"),
               ("basis", "descriptive; no cost claim is pre-registered")),
        receipt, ["needle", "absent"], ("arm", "per attempt", "interval"),
        prefix)


def frontier_refusal(p):
    """The frontier refuses with fewer than two metered entries."""
    rows = cost_p2(p)["rows"]
    metered = [r["name"] for r in rows if not kernel.absence(r)]
    if len(metered) >= 2:
        return ('<p class="small" data-refusal="frontier-not-built">two or '
                'more arms are metered; a frontier view for this packet '
                'shape is not built yet.</p>')
    unm = ", ".join('%s (<code class="tok"%s data-fmt="token">%s</code>)'
                    % (ESC(r["name"]), prov_attrs(r["basis"]["src"]),
                       ESC(kernel.absence(r)[0]))
                    for r in rows if kernel.absence(r))
    return ('<div class="refusal" data-refusal="frontier">%s <span>Pareto '
            'frontier needs at least two complete (metered) entries; '
            'metered: %s; not metered: %s.</span></div>'
            % (stamp("withheld", "refused"),
               ESC(", ".join(metered) or "none"), unm))


# ── (j) the P3 parity ladder ───────────────────────────────────────────
def ladder_p3(p3, receipt, prefix=""):
    """Chart (j) (F15; REQ-LB-236): L1 pass — not parity evidence → L2
    unavailable with scored/planned counts. Never "parity verified"."""
    l1, kl = p3.get("l1", {}), _get(p3, "l2", "kl_report") or {}
    res = _get(l1, "result", "text") or ""
    verdict = _get(p3, "verdict", "text") or ""
    st1 = stamp("verified" if res == "pass" else "failed", res or "absent")
    st2 = stamp("absent", verdict) if verdict.startswith("unavailable") \
        or not verdict else verdict_stamp(verdict)
    rows = [
        ("L1 request-level conformance", st1,
         "%s · %s sequences · %s" % (_txt(l1.get("result")),
                                     _num(l1.get("stable_prefix_sequences")),
                                     _txt(l1.get("label")))),
        ("L2 verdict-level parity", st2,
         "%s · %s of %s scored" % (_txt(p3.get("verdict")),
                                   _num(kl.get("h_scored_n")),
                                   _num(kl.get("planned_n"))))]
    steps = "".join('<li class="station"><span class="station-name">%s'
                    '</span>%s<span class="station-read">%s</span></li>'
                    % (ESC(n), s, r) for n, s, r in rows)
    table = ('<table class="data"><thead><tr><th scope="col">station</th>'
             '<th scope="col">reading</th></tr></thead><tbody>%s</tbody>'
             '</table>' % "".join('<tr><td class="name">%s</td><td>%s</td>'
                                  '</tr>' % (ESC(n), r) for n, _s, r in rows))
    from .components import receipt_rail
    return ('<figure class="fig ladder-fig" id="fig-ladder-p3"><h3>The '
            'parity ladder</h3><p class="subtitle">each station must hold '
            'before the next can say anything; the first is a precondition, '
            'not parity evidence</p><div class="figure-row"><div '
            'class="figure-body"><ol class="ladder">%s</ol><details '
            'class="howto"><summary>How to read this</summary><dl><div><dt>'
            'L1</dt><dd>request-level conformance on recorded sequences: a '
            'precondition gate</dd></div><div><dt>L2</dt><dd>verdict-level '
            'parity on graded trials: the parity measurement</dd></div></dl>'
            '</details><div class="table-wrap">%s</div></div>%s</div>'
            '</figure>' % (steps, table, receipt_rail(receipt, prefix)))


# ── (d) exploration → confirmation shrinkage ───────────────────────────
def shrinkage(p4, exploration=None):
    """Chart (d) spec (F11; REQ-LB-228/229). Minimal mode (pinned now):
    the selected exploration estimate (needle only), the held-out
    confirmation (credible interval + needle) and the executed fold's
    all-planned bound as a bound mark; one reading arrow. Full mode
    (``exploration`` = {levels: [{level_id, delta, low, high}],
    selected}) draws every level in id order with the selected boxed.
    The optimism range stays its verbatim label (``optimism`` below)."""
    c, h = p4["p4c_completion"], p4.get("p4c") or {}
    est = c["claims"]["exploratory_estimates"]["members"][0]
    m = c["estimand"]["contrast"]["members"][0]
    fm = m["fm_interval"]
    sel = est["member"]["text"]
    rows = []
    if exploration:
        # the selected level: the record's own, else the completion
        # packet's exploratory member (the pinned site record, R9.3)
        # (a level id is the record's cited text, or a fixture's string)
        chosen = exploration.get("selected") or sel
        lid = [(x["level_id"] if isinstance(x["level_id"], str) else
                _text(x["level_id"]), x) for x in exploration["levels"]]
        for i, (k, lv) in enumerate(sorted(lid, key=lambda x: (
                len(x[0]), x[0]))):
            rows.append(dict(
                mono=k, name="%s exploration%s" % (
                    k, ", selected" if k == chosen else ""),
                fmt="pts", point=lv["delta"], low=lv["low"],
                high=lv["high"], kind="int-open", selected=k == chosen,
                group="" if i else "Exploration — selected from the same "
                "data"))
        x_from = next((r["point"] for r in rows if r.get("selected")), None)
        if x_from is None:
            raise GuardError("chart (d): the selected level %r is not an "
                             "exploration level" % chosen)
    else:
        rows.append(dict(mono=sel, name="%s exploration, selected" % sel,
                         fmt="pts", point=est["delta_ppm"], gov="none",
                         selected=True, note_text="no interval in a pinned "
                         "record",
                         group="Exploration — selected from the same data"))
        x_from = est["delta_ppm"]
    rows.append(dict(mono=sel, name="%s vs baseline, held out" % sel,
                     fmt="pts", point=m["delta_ppm"], low=fm["lo_ppm"],
                     high=fm["hi_ppm"], kind="int-open", gov=fm,
                     extra=[("arrow", x_from, m["delta_ppm"])],
                     group="Held-out confirmation — pre-registered"))
    b = _get(h, "estimand", "contrast", "members")
    bnd = b[0].get("bound_ppm") if b else None
    if isinstance(bnd, dict) and "low" in bnd:
        rows.append(dict(mono=sel, name="executed fold, all-planned",
                         fmt="pts", point=bnd["low"], low=bnd["low"],
                         high=bnd["high"], kind="bound", bound_only=True,
                         group="History — the executed fold"))
    return {"axis": "points", "rows": rows}


def optimism(p4):
    """REQ-LB-229 (Q-L37): the optimism range is shown as its verbatim
    label text — the completion packet's exploratory statement, a cited
    span — never parsed into numbers or geometry; no companion record."""
    return '<p class="ck-cap" data-optimism="label">%s</p>' % _txt(
        _get(p4, "p4c_completion", "claims", "statement_exploratory"))


def fig_shrinkage(p4, receipt, prefix="", exploration=None):
    full = bool(exploration)
    after = ('<p class="ck-cap">%s</p>%s%s'
             % (ESC(CALLOUT), optimism(p4), "" if full else
                '<p class="ck-cap">other exploration levels are in a record '
                'not yet published</p>'))
    return envelope.figure(
        "fig-sh-p4c", "From exploration to held-out confirmation",
        "difference in success, V1 minus baseline, in points on a fixed "
        "symmetric scale; exploration estimates were selected from the "
        "same data",
        shrinkage(p4, exploration),
        (("exploration", "every level's estimate with its descriptive "
          "task-bootstrap interval, in id order, the selected level boxed; "
          "exploratory" if full else "the estimate that selected the level; "
          "exploratory"),
               ("held-out confirmation", "the pre-registered test on new "
                "tasks, with its credible interval"),
               ("history", "the executed fold's all-planned bound, not an "
                "interval estimate"),
               ("arrow", "the reading path from the selected estimate to "
                "the held-out result, not a quantity")),
        receipt, ["needle", ("int-open", "the interval each row's record "
                             "gives (credible on held-out tasks)"),
                  "bound", "arrow"],
        ("row", "difference", "interval"), prefix, after=after)


# ── (e) P4-C paired success / log-cost readout ─────────────────────────
def cost_p4c(p4):
    """Two panels sharing rows HB and V1 (F12; REQ-LB-230): success
    needles (no interval of their own) | model spend per attempt."""
    c = p4["p4c_completion"]
    fm = c["estimand"]["contrast"]["members"][0]["fm_interval"]
    cost = {r["arm"]["text"]: r for r in c["claims"]["cost"]["rows"]}
    left, right = [], []
    for a in c["estimand"]["arms"]:
        mono, name = who(a["arm"]["text"])[0], a["arm"]["text"]
        left.append(dict(mono=mono, name=name, point=a["theta_ppm"],
                         gov=fm))
        right.append(dict(mono=mono, name=name, fmt="usd", no_note=True,
                          point=(cost.get(a["arm"]["text"]) or {}).get(
                              "per_executed_slot_micros") or {
                              "state": "not_computed"}))
    return [("fig-ca-p4c-s", "Success (fixed full-range scale)",
             {"axis": "rate", "rows": left}),
            ("fig-ca-p4c-c", "Model spend per attempt (log scale)",
             {"axis": "usd-log", "rows": right})]


def delta_caption(p4):
    """F12's Δ caption from cited spans: the difference, its credible
    interval and level, and the member's disposition."""
    m = p4["p4c_completion"]["estimand"]["contrast"]["members"][0]
    fm = m["fm_interval"]
    t, k = kernel.label(m["delta_ppm"], "pts", fm)
    lt, lk = kernel.label(fm["level_ppm"], "pct")
    _it, ih = kernel.bare_interval({"low": fm["lo_ppm"], "high": fm["hi_ppm"],
                                    "fmt": "pts"})
    return ('<p class="ck-cap" data-caption="delta">difference V1 minus '
            'baseline <span class="num"%s data-fmt="%s">%s</span> points '
            '(<span class="num"%s data-fmt="%s">%s</span> credible interval '
            '%s) · %s</p>' % (prov_attrs(m["delta_ppm"]["src"]), k, ESC(t),
                              prov_attrs(fm["level_ppm"]["src"]), lk,
                              ESC(lt), ih, _txt(m.get("disposition"))))


def fig_cost_p4c(p4, receipt, prefix=""):
    c = p4["p4c_completion"]
    return envelope.figure(
        "fig-ca-p4c", "Success and model spend, per arm",
        "the arms share rows; arm rates carry no interval of their own; "
        "the cost difference is descriptive",
        cost_p4c(p4),
        (("left", "success rate per arm; the difference and its "
                "credible interval are in the caption"),
               ("right", "recorded model spend per executed attempt, log "
                "scale"),
               ("claim", "descriptive: no cost claim was pre-registered")),
        receipt, ["needle"],
        ("arm", "success", "interval", "spend per attempt"), prefix,
        after='%s<p class="ck-cap">%s</p>' % (
            delta_caption(p4), _txt(c["claims"]["cost"]["label"])))


# ── the N-5 caveat (operator ruling 2026-11-30T22:53:46Z) ──────────────
N5_CAVEAT = (
    "Task list: this window ran the ten tasks drawn in the pre-registered "
    "walk, including build-cython-ext, not the ten members frozen in the "
    "Wcs1 task-list record, which admits pypi-server in its place. The "
    "published phase 2 numbers stand and are not re-folded (operator "
    "ruling N-5; dated note N-5 of the launch record corrections).")


def n5_caveat():
    return '<p class="caveat" data-caveat="n5">%s</p>' % ESC(N5_CAVEAT)


# ── REQ-LA-003: no P2 Δ interval without a registered source ──────────
_DELTA_IV = re.compile(r"/harnesses/([^/]+)/delta_vs_ref/interval/"
                       r"(lo|hi)_ppm$")
_DIFF = re.compile(r"/leader_group/diff_interval/")
_DIFF_WORDS = re.compile(r"difference|Δ|delta", re.I)


class _Cites(HTMLParser):
    """(ptr, enclosing row/paragraph text, inside a Full record)."""
    BLOCK = ("tr", "li", "p", "div", "figure", "dd")

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.hits, self.record = [], [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "details" and a.get("data-region") == "record":
            self.record.append(tag)
        self.stack.append([tag, a, []])
        src = a.get("data-src") or ""
        if "#" in src:
            self.hits.append((src.split("#", 1)[1], self.stack[:],
                              bool(self.record)))

    def handle_endtag(self, tag):
        while self.stack:
            t, a, _ = self.stack.pop()
            if self.stack:
                self.stack[-1][2].extend(_)
            if t == "details" and a.get("data-region") == "record":
                self.record.pop()
            if t == tag:
                break

    def handle_data(self, d):
        for s in self.stack:
            s[2].append(d)


def _by_ptr(o, out):
    """Every site-data value/text object keyed by its source pointer."""
    if isinstance(o, dict):
        s = o.get("src")
        if isinstance(s, dict) and "ptr" in s:
            out[s["ptr"]] = o
        for v in o.values():
            _by_ptr(v, out)
    elif isinstance(o, list):
        for v in o:
            _by_ptr(v, out)
    return out


def delta_guard(html, tfp):
    """REQ-LA-003's checker leg: findings for a Δ interval element sourced
    from ``delta_vs_ref/interval`` whose bounds are degenerate (lo == hi)
    or not in site-data, and for ``leader_group.diff_interval`` shown
    under a difference label — anywhere on the page, the Full record
    included. Either packet shape (frozen ``harnesses``, fixture
    ``rows``) is read by its source pointers; a declared presentation
    fixture, whose diff_interval is built as a real difference interval,
    is exempt from the diff_interval rule only."""
    idx = _by_ptr(tfp, {})
    p = _Cites()
    p.feed(html)
    p.close()
    bad = []
    for ptr, stack, _in_record in p.hits:
        m = _DELTA_IV.search(ptr)
        if m:
            base = ptr.rsplit("/", 1)[0]
            lo, hi = [_get(idx.get("%s/%s_ppm" % (base, e)), "v")
                      for e in ("lo", "hi")]
            if lo is None or hi is None or lo == hi:
                bad.append("Δ interval from %s: the packet carries only the "
                           "degenerate all-planned bound" % ptr)
        if _DIFF.search(ptr) and tfp.get("fixture") is not True:
            blk = next((s for s in reversed(stack) if s[0] in
                        _Cites.BLOCK), stack[0])
            if _DIFF_WORDS.search("".join(blk[2])):
                bad.append("diff_interval %s under a difference label" % ptr)
    return bad


# ── the chart-(d) figure export for docs (consumer R8.20, REQ-LC-238) ──
_RULE = re.compile(r"([^{}]+)\{([^{}]*)\}")
_MEDIA = re.compile(r"/\*.*?\*/|@media[^{]*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}",
                    re.S)
_CHART_SEL = re.compile(r"^\.(?:ck[ .]|m-|ck-(?:grid|base|leader|chip|sel|"
                        r"conn)\b)")
_TOKEN = re.compile(r"(--[a-z0-9-]+):\s*([^;]+);", re.S)


def _tokens(theme):
    """The theme's custom properties from tokens.css (light = :root;
    dark = the [data-theme="dark"] block)."""
    css = (SITE / "assets" / "tokens.css").read_text()

    def block(head):
        i = css.index(head)
        return dict(_TOKEN.findall(css[i:css.index("}", i)]))
    base = dict(_TOKEN.findall((SITE / "assets" / "site.css").read_text()
                               .split("}", 1)[0]))  # the font stacks
    base.update(block(':root, [data-theme="light"] {'))
    if theme == "dark":
        base.update(block('[data-theme="dark"] {'))
    return base


def export_svg(svg, theme):
    """A standalone, self-styled copy of one kit render: the kit's chart
    rules with every var() resolved to the theme's token values; no
    script, no external reference (REQ-LC-236)."""
    tok = _tokens(theme)
    kit = (SITE / "assets" / "kit.css").read_text()

    def res(v):
        return re.sub(r"var\((--[a-z0-9-]+)\)", lambda m: " ".join(tok[m.group(1)].split()),
                      v)
    rules = "".join("%s{%s}" % (sel.strip(), res(body).strip())
                    for sel, body in _RULE.findall(_MEDIA.sub("", kit))
                    if _CHART_SEL.match(sel.strip()))
    head = ('<svg xmlns="http://www.w3.org/2000/svg" style="background:%s"'
            % tok["--panel"])
    if not svg.startswith("<svg "):
        raise GuardError("not a kit render")
    out = "".join((head, svg[len("<svg"):].replace(
        "</desc>", "</desc><style>%s</style>" % rules, 1)))
    if re.search(r"<script|foreignObject|\son[a-z]+=|href=", out):
        raise GuardError("export carries script or an external reference")
    return "%s\n" % out


def export_specs(sd):
    """{file stem: row-chart spec} of the docs export set over the
    committed site-data bodies ``sd`` (name → JSON text). A body that is
    not live (its designed absence) refuses: the export never writes a
    figure for an unpublished unit (ADR-0473 decision 2)."""
    from . import extpages  # extpages imports this module
    p4 = json.loads(sd["phase4.json"])["body"]
    x = json.loads(sd["external.json"])["body"]
    if not p4.get("p4c_completion") or not extpages.live(x.get("rates")):
        raise GuardError("export: phase-4 completion or external rates "
                         "not live in the site-data")
    return {"shrinkage": shrinkage(p4),
            "rates-p2-external": extpages.rates_spec(x, "P2-10"),
            "spend-p4c": cost_p4c(p4)[1][2]}


def export_figures(sd):
    """{file name: SVG text} — each FIGS chart's wide render as a
    light/dark pair, from the committed site-data bodies ``sd``."""
    specs = export_specs(sd)
    out = {}
    for stem, fid, title in FIGS:
        chart, _rows = envelope.pair(fid, title, specs[stem])
        wide = re.search(r'<svg class="ck ck-wide".*?</svg>', chart, re.S)
        out.update(("%s-%s.svg" % (stem, t), export_svg(wide.group(0), t))
                   for t in ("light", "dark"))
    return out
