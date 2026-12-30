"""unitdata — R8.17 (S-6 + S-7 + B4-T7; launch spec §3.4 REQ-LB-303/304/
322/338/339, §3.3 REQ-LB-232/233/235/237/249; note 49 F19, note 48 F9,
F13–F15, F20; ADR-0471): the F19 site-data keys of the inputs GATE-G43
pins — the external reference and gap records, the W4/W4x outcome
records, the spend rollup, the P4-C completion authorization — plus the
method pipeline's instance rows.

Each projection reads only named inputs and copies their members as
value/text objects with ``src`` (``sitekeys``' key shape); an input that
is not declared yields its designed absent object (REQ-LB-249/322), never
a value. Nothing here adds, subtracts or negates a record value: the
spend chart reads the rollup's precomputed ``cumulative_micros``
(REQ-LB-338), chart (k) one sign taken from the records — the HH row
only when the P4-C packet records the external record's sign (REQ-LB-237,
ADR-0475) — and the P2 grid's order-equality guard compares counts, never
derives them.
"""
import json
import re

from .packets import field
from .sentences import ADD_SCHEMA, CORR_SCHEMA
from .values import Refusal, absent, derived, text, value

LP1 = "GATE-G43"
DX1 = "GATE-G46"
EXT_IDS = ("ext-hf-ref", "gap-extract", "gap-analysis")
P2_ARMS = (("mini-swe-agent", "p2-w4-outcomes"),
           ("pi", "p2-w4x-outcomes"), ("claude-code", "p2-w4x-outcomes"))


def _by(inputs):
    return {i.id: i for i in inputs}


def pending(schema, reason=None, gate=LP1):
    """The designed absence of an input GATE-G43 pins (REQ-LB-322)."""
    return absent("not_yet_available", awaits=schema, gate=gate,
                  reason=reason or "not yet a site input")


def leaf(inp, ptr, unit="ppm"):
    """One record member as a key object: an integer → value, a string →
    text (a typed token stays its own text), a missing member → typed
    ``not_computed``."""
    try:
        raw, src = field(inp, ptr)
    except Refusal:
        return absent("not_computed", reason="member absent: %s" % ptr)
    if isinstance(raw, bool):
        return value(raw, "flag", src)
    if isinstance(raw, int):
        return value(raw, unit, src)
    if isinstance(raw, str):
        return text(raw, src)
    raise Refusal("%s#%s is neither a number nor a string" % (inp.path, ptr))


def _keys(inp, base, names, unit="ppm"):
    return {k: leaf(inp, "%s/%s" % (base, k), unit) for k in names}


# ── external.json (note 49 F19) ────────────────────────────────────────
def _hh_point(hh_pkts, ref, row):
    """An HH rate the record pairs with an HF row, read from the HH packet
    the record names (``hh_source``) — never from the external record,
    whose members carry the external register (REQ-LB-250)."""
    src = ref.resolve("/rows/%d/hh_source" % row)
    pkt = hh_pkts.get(src["path"])
    if pkt is None or pkt.sha256 != src["sha256"]:
        return {"point": absent("refused", reason="hh_source %s is not the "
                                "pinned HH packet" % src["path"])}
    ptr = src["pointer"]
    if ptr.endswith("/theta"):
        return {"point": leaf(pkt, ptr + "/ppm"),
                "low": leaf(pkt, ptr + "/lo_ppm"),
                "high": leaf(pkt, ptr + "/hi_ppm")}
    return {"point": leaf(pkt, ptr)}


ARM_PTR = re.compile(r"^/estimand/arms/(\d+)/theta_ppm$")
CONTRAST = "/estimand/contrast"


def _token(state, reason):
    """A packet-style typed token in place of a value (kind ``absent``)."""
    return {"state": state, "reason": reason}


def _arm_of(pkt, ptr):
    """The packet arm name an ``hh_source`` pointer reads, or None."""
    m = ARM_PTR.match(ptr)
    try:
        return pkt.resolve("/estimand/arms/%s/arm" % m.group(1)) if m \
            else None
    except Refusal:
        return None


def hh_sign(pkt, arms):
    """The sign convention of the packet's own contrast, in the record's
    effort words, or None when the packet does not record it: the
    direction ``test_minus_control`` with the control arm the high-effort
    arm and the test member the low-effort arm reads low − high (and the
    converse high − low). ``arms`` maps effort → the packet arm the
    record pairs with that effort's HF row. String comparison only."""
    try:
        c = pkt.resolve(CONTRAST)
        member = c["members"][0]["member"]
    except (Refusal, KeyError, IndexError, TypeError):
        return None
    if c.get("direction") != "test_minus_control" or None in arms.values():
        return None
    if (c.get("control_arm"), member) == (arms.get("high"), arms.get("low")):
        return "low − high"
    if (c.get("control_arm"), member) == (arms.get("low"), arms.get("high")):
        return "high − low"
    return None


def hh_effort(ref, hh_pkts):
    """Chart (k)'s HH row (REQ-LB-237; ADR-0475): the P4-C packet's own
    contrast and its pre-registered credible interval (operator ruling
    GATE DECISIONS 2026-12-04T22:02:21Z, CL-13), projected only when the
    packet records low − high (direction ``test_minus_control``, control
    the high-effort arm) and the external record's one convention is low
    − high too. Anything else — a mismatch, an unrecorded sign, another
    interval kind, an absent member — is a typed token with its reason;
    the site never negates a packet value."""
    rd = ref.doc
    native = [(n, r) for n, r in enumerate(rd["rows"])
              if r["hh_arm_kind"] == "native_port"]
    srcs = {r["effort"]: ref.resolve("/rows/%d/hh_source" % n)
            for n, r in native}
    pkts = {e: hh_pkts.get(s["path"]) for e, s in srcs.items()}
    if not srcs or any(p is None or p.sha256 != srcs[e]["sha256"]
                       for e, p in pkts.items()) \
            or len({p.path for p in pkts.values()}) != 1:
        return {"point": _token("unavailable{hh_contrast_not_pinned}",
                                "the record names no pinned HH packet for "
                                "its native-port rows")}
    pkt = next(iter(pkts.values()))
    hh = hh_sign(pkt, {e: _arm_of(pkt, s["pointer"])
                       for e, s in srcs.items()})
    signs = sorted({p["contrast"] for p in rd["paired_differences"]})
    if hh is None:
        return {"point": _token("unavailable{hh_sign_unrecorded}",
                                "the packet's contrast does not name its "
                                "arms' efforts")}
    if signs != [hh] or hh != "low − high":
        return {"point": _token("unavailable{recorded_%s}" % hh.replace(
            " − ", "_minus_"), "the packet records %s; the external record "
            "carries %s" % (hh, " / ".join(signs)))}
    m = CONTRAST + "/members/0"
    try:
        ok = pkt.resolve(m + "/status") == "computed" and pkt.resolve(
            m + "/fm_interval/kind") == "credible" and all(
                isinstance(pkt.resolve("%s%s" % (m, k)), int) for k in (
                    "/delta_ppm", "/fm_interval/lo_ppm",
                    "/fm_interval/hi_ppm", "/fm_interval/level_ppm")) \
            and isinstance(pkt.resolve(m + "/holm_rejected_at_alpha"), bool)
    except Refusal:
        ok = False
    if not ok:
        return {"point": _token("unavailable{hh_interval_absent}",
                                "the packet's contrast has no computed "
                                "credible interval")}
    return dict(point=leaf(pkt, m + "/delta_ppm"),
                member=leaf(pkt, m + "/member"),
                low=leaf(pkt, m + "/fm_interval/lo_ppm"),
                high=leaf(pkt, m + "/fm_interval/hi_ppm"),
                kind=leaf(pkt, m + "/fm_interval/kind"),
                separated=leaf(pkt, m + "/holm_rejected_at_alpha"),
                level=leaf(pkt, m + "/fm_interval/level_ppm"),
                control=leaf(pkt, CONTRAST + "/control_arm"),
                direction=leaf(pkt, CONTRAST + "/direction"))


DX_ID = "dx1-results"
DX_TEMPLATES = ("dx.positive@1", "dx.negative@1", "dx.inconclusive@1",
                "dx.pending@1", "dx.declined@1")
# R9.17 (GATE-G51 item 5(b); contract 411a): the dated GAP-DX1 correction
# and its addendum. R9.11 pins them after GATE-G54; until then nothing renders.
DX_CORR_ID, DX_ADD_ID = "dx1-correction", "dx1-correction-addendum"
# the only members each reader takes, by site-data key; the registry's
# pointer_allowlist holds a template to the same pointers
CORR_READ = {"label": "/label_text", "refusal": "/post_hoc_result/value",
             "of_record": "/result_of_record/outcome",
             "statement": "/result_of_record/statement"}
ADD_READ = {"value": "/post_hoc_result/value",
            "reasons": "/post_hoc_result/reasons",
            "basis": "/post_hoc_basis"}


def _read(inp, schema, members, label):
    """The named members of one correction record as cited objects (each a
    non-empty string, ``reasons`` a list of them), and nothing else of the
    record. Refuses another schema, a member of another shape, and a
    ``label`` member that does not say "post hoc"."""
    if inp.schema != schema or inp.doc.get("schema") != schema:
        raise Refusal("%s: schema %r, not %s" % (inp.path, inp.schema,
                                                 schema))
    out = {}
    for key, ptr in members.items():
        many = key == "reasons"
        raws = inp.resolve(ptr) if many else [inp.resolve(ptr)]
        if not isinstance(raws, list) or not all(
                isinstance(x, str) and x for x in raws):
            raise Refusal("%s#%s: not %s" % (
                inp.path, ptr, "a list of strings" if many else "a string"))
        # field, not leaf: a member hygiene refuses is a refusal here
        got = [text(*field(inp, p)) for p in (
            ["%s/%d" % (ptr, n) for n in range(len(raws))]
            if many else [ptr])]
        out[key] = got if many else got[0]
    if "post hoc" not in out[label]["text"]:
        raise Refusal("%s#%s does not say post hoc" % (inp.path,
                                                       members[label]))
    return out


def read_correction(inp):
    """The one site reader of ``hh-gap-dx-correction/1`` (R9.15)."""
    return _read(inp, CORR_SCHEMA, CORR_READ, "label")


def read_addendum(inp):
    """The one site reader of ``hh-gap-dx-correction-addendum/1`` (R9.16).
    Its embedded ``fold_output`` is not a results record: never read."""
    return _read(inp, ADD_SCHEMA, ADD_READ, "basis")


def correction(i, dx, reg):
    """The post hoc correction beside the frozen result, which stays of
    record (REQ-LA-227; RI-01): ``dx.correction@1`` and the readers'
    members, or None while either record is not a site input."""
    from . import sentences
    if DX_CORR_ID not in i or DX_ADD_ID not in i:
        return None
    corr, add = i[DX_CORR_ID], i[DX_ADD_ID]
    members = dict(read_correction(corr), **read_addendum(add))
    docs = {"main": sentences.doc_of(reg, dx),
            "corr": sentences.doc_of(reg, corr),
            "add": sentences.doc_of(reg, add)}
    if sentences.select(reg, ["dx.correction@1"], docs) is None:
        raise Refusal("diagnostic: the correction corrects a result of "
                      "record %r, not this results record's outcome %r"
                      % (members["of_record"]["text"],
                         dx.doc.get("outcome")))
    s = sentences.render_template(reg, "dx.correction@1", docs)
    return dict(members,
                sentence=derived("D-12", s.srcs(), s.plain_object()))


def diagnostic(i):
    """REQ-LA-229 (R8.37): the diagnostic renders only from the frozen
    ``hh-gap-dx-results/1`` input — its class verbatim (REQ-LA-227), the
    K11 headline the class selects, the freeze, the all-planned bounds,
    the manipulation check and the integrity counts, each cited. Without
    that input it stays its typed absence."""
    if DX_ID not in i:
        return absent("not_yet_available", awaits="hh-gap-dx-results/1",
                      gate=DX1, reason="pending{operator_spend_gate}")
    from . import sentences
    from .project import _iv3  # the one estimate-triple helper (CC1)
    dx = i[DX_ID]
    docs = {"main": {"doc": dx.doc, "path": dx.path, "sha256": dx.sha256,
                     "fixture": dx.fixture, "schema": dx.schema}}
    reg = sentences.load(dx.repo_root)
    tid = sentences.select(reg, list(DX_TEMPLATES), docs)
    if tid is None:
        raise Refusal("diagnostic: no K11 headline holds for %r"
                      % dx.doc.get("outcome"))
    s = sentences.render_template(reg, tid, docs)
    m = lambda ptr: leaf(dx, ptr)  # noqa: E731
    corr = correction(i, dx, reg)
    # no correction, no key: a site without the records does not name it
    return {**({} if corr is None else {"correction": corr}),
            "outcome": m("/outcome"),
            "headline": derived("D-12", s.srcs(), s.plain_object()),
            "frozen_at": m("/freeze/frozen_at"), "gate": m("/freeze/gate"),
            # R8.37a: the all-planned bounds in the site's estimate shape
            # (check-site leg 3) — wrapper keys low/high, interval kind
            # all_planned_bound, level a typed absence (REQ-XF-122), as
            # P4-C's bound (project._p4c_bound); no point member
            "bounds": _iv3(dx, "ppm", "all_planned_bound", None, None,
                           "/all_planned_bounds/lo_ppm",
                           "/all_planned_bounds/hi_ppm"),
            "manipulation": {a: m("/manipulation_check/%s/holds" % a)
                             for a in ("A", "B")},
            "integrity": {"flagged": leaf(dx, "/integrity/flagged", "count"),
                          "confirmed": leaf(dx, "/integrity/confirmed",
                                            "count"),
                          "label": m("/integrity/label")}}


def external(inputs):
    """``external.json`` — the reference header, chart (a′) rows, the
    per-task counts, chart (k)'s paired differences, the gap ledger, the
    method-differences matrix, the HF reliability context and the
    diagnostic (``diagnostic``: its record, or its typed absence). Absent until the unit's three inputs are
    declared (REQ-LB-322: not_yet_available · awaits · GATE-G43)."""
    i = _by(inputs)
    dx = diagnostic(i)
    if not all(k in i for k in EXT_IDS):
        return {"reference": pending("hh-external-reference/1"),
                "gap": pending("hh-gap-analysis/1"),
                "diagnostic": dx}
    ref, gap, ext = i["ext-hf-ref"], i["gap-analysis"], i["gap-extract"]
    hh = {p.path: p for p in inputs if p.id in ("p2-fp",
                                                "p4c-confirm-completion")}
    rd = ref.doc
    rows = []
    for n, _r in enumerate(rd["rows"]):
        b = "/rows/%d" % n
        rows.append(dict(_keys(ref, b, ("set", "harness", "harness_name",
                                        "effort", "hh_arm_kind",
                                        "hf_version", "hh_version")),
                         hf=leaf(ref, b + "/rate_ppm"),
                         hf_low=leaf(ref, b + "/interval/lo_ppm"),
                         hf_high=leaf(ref, b + "/interval/hi_ppm"),
                         hh=_hh_point(hh, ref, n)))
    paired = [dict(_keys(ref, "/paired_differences/%d" % n,
                         ("set", "harness", "contrast", "label", "diff_ppm",
                          "state")),
                   low=leaf(ref, "/paired_differences/%d/interval/lo_ppm" % n),
                   high=leaf(ref, "/paired_differences/%d/interval/hi_ppm"
                             % n))
              for n in range(len(rd["paired_differences"]))]
    context = [dict(_keys(ref, "/cells/%d" % c, ("harness", "effort")),
                    **_keys(ref, "/cells/%d/sets/%d" % (c, s),
                            ("set", "pass_all3_ppm", "pass_any3_ppm",
                             "pass_k_display")))
               for c, cell in enumerate(rd["cells"])
               for s in range(len(cell["sets"]))]
    gd = gap.doc
    per_task = [dict(_keys(gap, "/per_task/%d" % n, ("set", "pair", "task")),
                     hf=_keys(gap, "/per_task/%d/hf" % n,
                              ("k", "scored", "infra_excluded"), "count"),
                     hh=_keys(gap, "/per_task/%d/hh" % n, ("k", "n"), "count"))
                for n in range(len(gd["per_task"]))]
    gaps = [dict(_keys(gap, "/gap/%d" % n, ("pair", "set", "gap_ppm")),
                 low=leaf(gap, "/gap/%d/interval/lo_ppm" % n),
                 high=leaf(gap, "/gap/%d/interval/hi_ppm" % n),
                 kind=leaf(gap, "/gap/%d/interval/kind" % n),
                 # R8.31a (ADR-0489): the interval level the figure states
                 level=leaf(gap, "/gap/%d/interval/level_ppm" % n))
            for n in range(len(gd["gap"]))]
    causes = []
    for n, c in enumerate(gd["causes"]):
        b = "/causes/%d" % n
        res = c.get("residual_gap")
        causes.append(dict(
            _keys(gap, b, ("rank", "id", "caption", "evidence_class",
                           "status_token", "scope", "can_establish",
                           "cannot_establish", "settling_experiment"),
                  "count"),
            measures=[dict(_keys(gap, "%s/measures/%d" % (b, m),
                                 ("name", "count", "of", "state", "label",
                                  "derivation"), "count"),
                           value_ppm=leaf(gap, "%s/measures/%d/value_ppm"
                                          % (b, m)))
                      for m in range(len(c.get("measures", ())))],
            residual=(leaf(gap, b + "/residual_gap") if isinstance(res, str)
                      else [dict(_keys(gap, "%s/residual_gap/%d" % (b, m),
                                       ("pair", "gap_ppm", "state", "label")),
                                 low=leaf(gap, "%s/residual_gap/%d/interval/"
                                          "lo_ppm" % (b, m)),
                                 high=leaf(gap, "%s/residual_gap/%d/interval/"
                                           "hi_ppm" % (b, m)))
                            for m in range(len(res or ()))])))
    return {
        "reference": dict(
            _keys(ref, "/release", ("id", "date", "space_commit")),
            label=leaf(ref, "/label"), attribution=leaf(ref, "/attribution"),
            recorded_at=leaf(ref, "/recorded_at"),
            index_sha256=leaf(ref, "/index/sha256"),
            ingest_state=leaf(ref, "/ingest/state"),
            licence_data=leaf(ref, "/licence/data"),
            labels=[leaf(ref, "/labels/%d" % n)
                    for n in range(len(rd["labels"]))]),
        "rates": rows, "paired": paired, "hh_effort": hh_effort(ref, hh),
        "context": context,
        "per_task": per_task,
        "method_differences": [
            _keys(ref, "/method_differences/%d" % n,
                  ("dimension", "hf", "hh_p2", "hh_p4c", "source"))
            for n in range(len(rd["method_differences"]))],
        "gap": dict(label=leaf(gap, "/label"),
                    recorded_at=leaf(gap, "/recorded_at"),
                    labels=[leaf(gap, "/labels/%d" % n)
                            for n in range(len(gd["labels"]))],
                    pairs=gaps, causes=causes,
                    absences=[_keys(gap, "/absences/%d" % n, ("id", "facts"))
                              for n in range(len(gd["absences"]))]),
        "extract": dict(recorded_at=leaf(ext, "/recorded_at"),
                        labels=[leaf(ext, "/labels/%d" % n)
                                for n in range(len(ext.doc["labels"]))]),
        "diagnostic": dx,
    }


# ── phase2.json#/per_task (REQ-LB-303; REQ-LA-002) ────────────────────
def _seed_cells(p2fp, arm):
    raw, src = field(p2fp, "/harnesses/%s/theta/seed_material" % arm)
    return json.loads(raw)["cells"], src


def order_guard(slots_by_arm, p2fp, tasks):
    """REQ-LA-002: the grid projected from the outcome records keyed by
    task id equals ``seed_material.cells`` under lexicographic task order
    — the (solved, attempts) pair of every (arm, task). A permuted or
    re-keyed record refuses (exit 2), never renders."""
    for arm, slots in slots_by_arm.items():
        cells, _src = _seed_cells(p2fp, arm)
        got = [[len([s for s in slots if s["task"] == t
                     and s["pass"] is True]),
                len([s for s in slots if s["task"] == t])] for t in tasks]
        if got != cells:
            raise Refusal("P2 grid order guard: %s cells from the outcome "
                          "records %r != p2-fp seed_material %r under "
                          "lexicographic task order" % (arm, got, cells))


def phase2(inputs):
    """``phase2.json`` — the P2 per-task grid keyed by task id: k = 5
    cells in replicate order per arm (F9), each pip a copied ``pass``
    member; absent until the W4/W4x outcome records are declared."""
    i = _by(inputs)
    if not all(k in i for _a, k in P2_ARMS):
        return {"per_task": pending("hh-fp-w4-outcomes/1",
                                    "the per-trial outcome records are not "
                                    "yet site inputs")}
    slots_by_arm, ptr_of = {}, {}
    for arm, iid in P2_ARMS:
        for sid, s in sorted(i[iid].doc["slots"].items()):
            if s["arm"] == arm:
                slots_by_arm.setdefault(arm, []).append(s)
                ptr_of[(iid, sid)] = s
    tasks = sorted({s["task"] for v in slots_by_arm.values() for s in v})
    order_guard(slots_by_arm, i["p2-fp"], tasks)
    rows = []
    for t in tasks:  # byte-lexicographic task rows, never by outcome
        arms, first = {}, None
        for arm, iid in P2_ARMS:
            sl = sorted((s["replicate"], sid) for (j, sid), s in
                        ptr_of.items() if j == iid and s["arm"] == arm
                        and s["task"] == t)
            first = first or (iid, sl[0][1])
            arms[arm] = [dict(replicate=leaf(i[iid], "/slots/%s/replicate"
                                             % sid, "count"),
                              outcome=leaf(i[iid], "/slots/%s/pass" % sid),
                              slot=leaf(i[iid], "/slots/%s/slot_id" % sid))
                         for _r, sid in sl]
        rows.append({"task": leaf(i[first[0]], "/slots/%s/task" % first[1]),
                     "arms": arms})
    return {"per_task": rows}


# ── spend.json#/rollup (REQ-LB-232/012/338) ────────────────────────────
def rollup(inputs):
    """The committed rollup's lines in record order with their
    precomputed ``cumulative_micros`` (the site never sums), per-line
    ranges and envelopes, and the record's totals."""
    i = _by(inputs)
    if "spend-summary" not in i:
        return pending("hh-spend-summary/1", "the spend rollup is not yet "
                       "a site input")
    s = i["spend-summary"]
    lines = []
    for r, rnd in enumerate(s.doc["rounds"]):
        for n, ln in enumerate(rnd["lines"]):
            b = "/rounds/%d/lines/%d" % (r, n)
            env = ln.get("envelope") or {}
            lines.append(dict(
                _keys(s, b, ("id", "component", "basis", "amount_micros",
                             "cumulative_micros"), "micros_usd"),
                round=leaf(s, "/rounds/%d/round" % r),
                range_lo=(leaf(s, b + "/range_micros/lo", "micros_usd")
                          if "range_micros" in ln else
                          absent("undefined", reason="one basis")),
                range_hi=(leaf(s, b + "/range_micros/hi", "micros_usd")
                          if "range_micros" in ln else
                          absent("undefined", reason="one basis")),
                envelope=leaf(s, b + "/envelope/id"),
                cap=(leaf(s, b + "/envelope/cap_micros", "micros_usd")
                     if "cap_micros" in env else
                     absent("undefined", reason="no cap: %s" % env.get(
                         "id", "no envelope")))))
    return {"lines": lines,
            "rounds": [dict(_keys(s, "/totals/per_round/%d" % n,
                                  ("round", "lo_micros", "hi_micros"),
                                  "micros_usd"))
                       for n in range(len(s.doc["totals"]["per_round"]))],
            "program": _keys(s, "/totals/program",
                             ("lo_micros", "hi_micros", "basis_note"),
                             "micros_usd"),
            "labels": [leaf(s, "/labels/%d" % n)
                       for n in range(len(s.doc["labels"]))],
            "recorded_at": leaf(s, "/recorded_at")}


# ── phase4.json#/completion_auth (REQ-LB-304) ──────────────────────────
def completion_auth(inputs):
    """The completion's ticket, gate and date from its authorization
    record — never from the completion packet's inherited fields."""
    i = _by(inputs)
    if "p4c-completion-auth" not in i:
        return pending("hh-fp-authorization/1", "the completion "
                       "authorization record is not yet a site input")
    return _keys(i["p4c-completion-auth"], "", ("gate", "recorded_at",
                                                "window", "quote_id",
                                                "readout_path"))


# ── method.json#/pipeline (REQ-LB-233; note 48 F14) ───────────────────
STATIONS = ("prereg", "quote", "gate", "window", "seal", "fold", "review",
            "publish")
# phase → station → (input id, pointer, awaited schema); "gate" and
# "publish" come from the phase's head publication record at render time
PIPELINE = {
    "phase-2": {"prereg": ("p2-prereg", "/recorded_at", "hh-fp-prereg/1"),
                "window": ("p2-w4x-outcomes", "/recorded_at",
                           "hh-fp-w4x-outcomes/1"),
                "seal": ("p2-fp", "/freeze/fold", None),
                "fold": ("p2-fp", "/recorded_at", None),
                "review": ("p2-fp", "/review/analysis_ref", None)},
    "phase-3": {"seal": ("p3-l2", "/freeze/fold", None),
                "fold": ("p3-l2", "/recorded_at", None),
                "review": ("p3-l2", "/review/analysis_ref", None)},
    "phase-4": {"prereg": ("p4c-prereg", "/recorded_at",
                           "hh-p4-c-prereg/1"),
                "window": ("p4c-window-r5c", "/ended_at", "hh-fp-window/1"),
                # the completion packet's recorded_at is inherited from
                # the R7.6 fold (REQ-LB-304): the fold cites its schema
                "fold": ("p4c-confirm-completion", "/schema", None)},
}


def pipeline(inputs):
    """Instance rows: phase × station → the committed record member that
    instantiates it, or a typed token (never omitted silently)."""
    i = _by(inputs)
    out = {}
    for ph in ("phase-1", "phase-2", "phase-3", "phase-4"):
        row = {}
        for st in STATIONS:
            if st in ("gate", "publish"):
                continue
            iid, ptr, schema = PIPELINE.get(ph, {}).get(st, (None, None, None))
            if iid in i:
                row[st] = leaf(i[iid], ptr)
            elif schema:
                row[st] = pending(schema)
            else:
                row[st] = absent("undefined", reason="no site input")
        out[ph] = row
    return out
