"""project — fold the named phase-1 packets into hh-site-data/1 bodies.

Every value carries ``src{path, sha256, ptr}`` pointing at the exact
packet member it copied; every copied string is hygiene-checked; every
numeric leaf is an integer (counts, micro-USD, ppm). The only transforms
are the registered derivations D-1…D-8 — this module contains no
arithmetic (the code audit scans it).

Files emitted (design/39 F8; REQ-XF-120):
  manifest.json  — the packet set, its digest, the generated file list
                   (no publication state — REQ-LB-329);
  phase1.json    — bounds verbatim, tranche counts, cross-check,
                   estimator outcomes, dispositions, costs;
  spend.json     — inference vs compute, per-packet cost rows;
  method.json    — the §9.2 hub sections with values or typed absents;
  claims.json    — labels, bounds and refusals for /limits/;
  changelog.json — publication-record-derived entries (none exist).
"""
import re

from . import derive, unitdata
from .packets import field
from .values import Refusal, absent, derived, text, value

VERIFIED_LABEL = "descriptive, no margin registered"
COMPUTE_ABSENT = {"awaits": "hh-compute-cost/1",
                  "reason": "unrecorded{pre_schema}",
                  "state": "not_yet_available"}


def _v(inp, ptr, unit, **kw):
    """Copy an integer field into a value object."""
    raw, src = field(inp, ptr)
    if not isinstance(raw, int) or isinstance(raw, bool):
        raise Refusal("value %s#%s is not an integer field" % (inp.path, ptr))
    return value(raw, unit, src, **kw)


def _t(inp, ptr, **kw):
    """Copy a string field into a text object."""
    raw, src = field(inp, ptr)
    if not isinstance(raw, str):
        raise Refusal("text %s#%s is not a string field" % (inp.path, ptr))
    return text(raw, src, **kw)


def _flag(inp, ptr):
    raw, src = field(inp, ptr)
    if not isinstance(raw, bool):
        raise Refusal("flag %s#%s is not a boolean field" % (inp.path, ptr))
    return value(raw, "flag", src)


def _micros(inp, ptr):
    """A packet dollar field → integer micro-USD (D-1 conversion lives
    in the registry; a non-integral micro value refuses, never rounds)."""
    raw, src = field(inp, ptr)
    try:
        micros = derive.DERIVATIONS["D-1"]["to_micros"](raw)
    except ValueError:
        raise Refusal("cost %s#%s is not integral in micro-USD"
                      % (inp.path, ptr))
    return value(micros, "micros_usd", src)


def _maybe(inp, ptr, builder):
    """A view whose estimator/field is absent from its packet is a typed
    absent — 'not computed (<reason>)', never a gap (REQ-XF-118)."""
    try:
        return builder(inp, ptr)
    except Refusal:
        return absent("not_computed",
                      reason="estimator absent from packet: %s" % ptr)


def _counts_tree(inp, ptr):
    """Walk a packet counts object into the same shape with value-object
    leaves carrying per-member pointers."""
    raw, src = field(inp, ptr)
    if isinstance(raw, dict):
        return {k: _counts_tree(inp, "%s/%s" % (ptr, k)) for k in raw}
    if isinstance(raw, list):
        return [_counts_tree(inp, "%s/%d" % (ptr, n))
                for n in range(len(raw))]
    if isinstance(raw, int) and not isinstance(raw, bool):
        return value(raw, tree_unit(ptr), src)
    return text(str(raw), src)


def _by_id(inputs):
    return {i.id: i for i in inputs}


def bounds_list(record):
    """The thirteen honest bounds verbatim, each with its /bounds/<i>
    pointer into the record (REQ-XF-141: copied, never re-authored)."""
    out = []
    for i, b in enumerate(record.doc["bounds"]):
        src = {"path": record.path, "ptr": "/bounds/%d" % i,
               "sha256": record.sha256}
        out.append({"i": i, "text": text(b, src)})
    return out


# ── manifest.json ──────────────────────────────────────────────────────
# The two files emitted beside the FILES projections (build.emit_bodies).
DERIVED_FILES = ("changelog.json", "manifest.json")


def site_files():
    """REQ-LB-329 (R8.9; note 49 F7): the site-data file list derives
    from ``FILES`` — never a hand-kept literal."""
    return sorted(set(FILES) | set(DERIVED_FILES))


def manifest(inputs, inputs_digest):
    """The packet set and the generated file list. REQ-LB-329: no
    publication-state literal — what is published is the records'
    business (hh-site-publication/1), never restated in site-data."""
    return {
        "inputs_digest": inputs_digest,
        "packet_count": len(inputs),
        "packet_set": [{"id": i.id, "path": i.path, "phase": i.phase,
                        "schema": i.schema, "sha256": i.sha256}
                       for i in inputs],
        "site_files": site_files(),
    }


# ── phase1.json ────────────────────────────────────────────────────────
def _basis(xcheck, name):
    b = {}
    for k in ("tasks", "agree", "discordant", "records",
              "discordant_records"):
        got = _maybe(xcheck, "/bases/%s/%s" % (name, k),
                     lambda i, p: _v(i, p, "count"))
        if isinstance(got, dict) and got.get("state"):
            continue
        b[k] = got
    rule = _maybe(xcheck, "/bases/%s/rule" % name, _t)
    if not (isinstance(rule, dict) and rule.get("state")):
        b["rule"] = rule
    tasks = _maybe(xcheck, "/bases/%s/discordant_tasks" % name, _t)
    if not (isinstance(tasks, dict) and tasks.get("state")):
        raw, src = field(xcheck, "/bases/%s/discordant_tasks" % name)
        b["discordant_tasks"] = text(", ".join(raw), src)
    per_task = _counts_tree(xcheck, "/bases/%s/per_task" % name) \
        if _present(xcheck, "/bases/%s/per_task" % name) else None
    if per_task is not None:
        b["per_task"] = per_task
    return b


def _present(inp, ptr):
    try:
        inp.resolve(ptr)
        return True
    except Refusal:
        return False


def phase1(inputs):
    i = _by_id(inputs)
    parity, xcheck, est = i["parity-t3"], i["xcheck"], i["estimators"]
    repairs, study, dev = i["s4-repairs"], i["study-r559"], i["deviations"]
    record = i["record"]

    def t3count(name):
        return _v(parity, "/counts/%s" % name, "count")

    confounds = []
    for n, c in enumerate(xcheck.resolve("/confounds")):
        confounds.append({
            "disposition": _t(xcheck, "/confounds/%d/disposition" % n),
            "kind": _t(xcheck, "/confounds/%d/kind" % n),
            # R8.8 (REQ-LB-010; note 46 F15): two confounds of one task
            # differ by slot — the home tile shows which
            "slot_ref": _t(xcheck, "/confounds/%d/slot_ref" % n)
            if _present(xcheck, "/confounds/%d/slot_ref" % n)
            else absent("not_computed", reason="no slot_ref in packet"),
            "task_id": _t(xcheck, "/confounds/%d/task_id" % n),
        })

    admissions = _maybe(est, "/parity_admission", lambda i_, p: [
        {"display": _t(i_, "%s/%d/display" % (p, n)),
         "rung": _t(i_, "%s/%d/rung" % (p, n)),
         "variant": _t(i_, "%s/%d/variant" % (p, n))}
        for n, a in enumerate(i_.resolve(p))])

    kl = _maybe(est, "/kl_equivalence", lambda i_, p: {
        "margins_source": _t(i_, "%s/margins_source" % p),
        "outcome": {
            "display": _t(i_, "%s/outcome/display" % p),
            "rung": _t(i_, "%s/outcome/rung" % p),
            "variant": _t(i_, "%s/outcome/variant" % p),
        },
    })

    ladders = _maybe(est, "/descriptive_bounds", lambda i_, p: [
        {"bounds": [_bound_row(i_, "%s/%d/bounds/%d" % (p, n, m))
                    for m in range(len(e["bounds"]))],
         "estimator": _t(i_, "%s/%d/estimator" % (p, n)),
         "inference": _t(i_, "%s/%d/inference" % (p, n)),
         "label": _t(i_, "%s/%d/label" % (p, n)),
         "n": _v(i_, "%s/%d/n" % (p, n), "count")}
        for n, e in enumerate(i_.resolve(p))])

    discordances = []
    for n, d in enumerate(xcheck.resolve("/discordances")):
        discordances.append({
            "o_build_stage": derived(
                "D-7",
                [{"path": xcheck.path, "ptr": "/o_build_stage",
                  "sha256": xcheck.sha256}],
                derive.DERIVATIONS["D-7"]["member"](
                    xcheck.resolve("/o_build_stage"), d["task_id"])),
            "task_id": _t(xcheck, "/discordances/%d/task_id" % n),
        })

    departures = []
    for n, d in enumerate(dev.resolve("/departures")):
        departures.append({
            "counts": _counts_tree(dev, "/departures/%d/counts" % n),
            "detail": _t(dev, "/departures/%d/detail" % n),
            "id": _t(dev, "/departures/%d/id" % n),
        })

    repairs_reg = []
    for n, r in enumerate(dev.resolve("/repairs")):
        repairs_reg.append({
            "affected_slots": [
                _t(dev, "/repairs/%d/affected_slots/%d" % (n, m))
                for m in range(len(r["affected_slots"]))],
            "class": _t(dev, "/repairs/%d/class" % n),
            "code": {"commit": _t(dev, "/repairs/%d/code/commit" % n),
                     "path": _t(dev, "/repairs/%d/code/path" % n)},
            "repair": _t(dev, "/repairs/%d/repair" % n),
        })

    disposition_counts = derived(
        "D-4", [{"path": repairs.path, "ptr": "/slots",
                 "sha256": repairs.sha256}],
        derive.DERIVATIONS["D-4"]["counts"](
            repairs.resolve("/slots"), "disposition"))

    # ── the /phase-1/tasks/ grid (R6.21; REQ-XF-131) ──────────────────
    # 30 tasks × {tb O t3, reference runner H t3 (labelled "not HH" on
    # the page), HH cells attempt-1 basis A, HH cells final fold basis B}.
    # Verdict text is copied verbatim; the HH columns carry only packet
    # flags (D-7 membership reads) — basis A's packet counts are the
    # aggregate 14/16 and its per-task roster is not carried, so an
    # unflagged attempt-1 cell is honestly "no per-task record".
    d7 = derive.DERIVATIONS["D-7"]["member"]
    disc_a = set(xcheck.resolve("/bases/A/discordant_tasks"))
    disc_b = set(xcheck.resolve("/bases/B/discordant_tasks"))
    o_stage = set(xcheck.resolve("/o_build_stage"))
    conf_tasks = {c["task_id"] for c in xcheck.resolve("/confounds")}
    repair_by_task = repairs.resolve("/repairs")
    o_slots, h_slots = {}, {}
    for n, s in enumerate(parity.resolve("/manifest/schedule")):
        if not s.get("first"):
            continue
        key = s["task_id"]
        if s["arm_id"].startswith("arm:o-"):
            o_slots[key] = ("/manifest/schedule/%d/slot_ref" % n,
                            s["slot_ref"])
        else:
            h_slots[key] = ("/manifest/schedule/%d/slot_ref" % n,
                            s["slot_ref"])

    def _xsrc(ptr):
        return {"path": xcheck.path, "sha256": xcheck.sha256, "ptr": ptr}

    grid = []
    for n, pr in enumerate(parity.resolve("/pairs")):
        tid = pr["task_id"]
        b = "/pairs/%d" % n
        rep = repair_by_task.get(tid)
        a_mark, a_note = "unrostered", "no per-task record in the packet"
        if tid in conf_tasks:
            a_mark, a_note = "inconclusive", "inconclusive_with_receipt"
        elif tid in disc_a:
            a_mark, a_note = "discordant", "discordant{h_internal}"
        if tid in conf_tasks:
            b_mark = "inconclusive"
        elif tid in disc_b:
            b_mark = "discordant"
        else:
            b_mark = "agree"
        cell = {
            "task_id": _t(parity, "%s/task_id" % b),
            "stratum": _t(parity, "%s/stratum" % b),
            "o_verdict": _t(parity, "%s/o_verdict" % b),
            "h_verdict": _t(parity, "%s/h_verdict" % b),
            "hh_a": {
                "mark": derived(
                    "D-7", [_xsrc("/bases/A/discordant_tasks"),
                            _xsrc("/confounds")], a_mark),
                "note": a_note},
            "hh_b": {
                "mark": derived(
                    "D-7", [_xsrc("/bases/B/discordant_tasks"),
                            _xsrc("/confounds")], b_mark)},
            "confound": derived("D-7", [_xsrc("/confounds")],
                                tid in conf_tasks),
            "o_build_stage": derived("D-7", [_xsrc("/o_build_stage")],
                                     tid in o_stage),
            "repair": ({"class": _t(repairs, "/repairs/%s/repair_class"
                                  % tid)}
                       if rep else absent(
                           "not_computed", reason="no repair recorded")),
            "trial": {
                "slug": tid,
                "o_slot": _t(parity, o_slots[tid][0])
                if tid in o_slots else absent(
                    "not_computed", reason="no first slot recorded"),
                "h_slot": _t(parity, h_slots[tid][0])
                if tid in h_slots else absent(
                    "not_computed", reason="no first slot recorded"),
            },
        }
        grid.append(cell)

    wall_raw, wall_src = field(repairs, "/costs/wall_ms")
    composite = _counts_tree(dev, "/composite")

    return {
        "bounds": bounds_list(record),
        "composite": composite,
        "confounds": confounds,
        "costs": {
            "inference_usd": _micros(parity, "/cost_usd"),
            "repairs_exposure_micros": _v(repairs, "/costs/exposure_micros",
                                         "micros_usd"),
            "repairs_usd": _micros(repairs, "/costs/usd"),
            "repairs_wall": {
                "formatted": derive.DERIVATIONS["D-8"]["fmt_time"](wall_raw),
                "src": wall_src, "v": wall_raw},
        },
        "crosscheck": {
            "basis_A": _basis(xcheck, "A"),
            "basis_B": _basis(xcheck, "B"),
            "basis_C": _basis(xcheck, "C"),
            "o_build_stage": [text(t, {"path": xcheck.path,
                                      "ptr": "/o_build_stage/%d" % n,
                                      "sha256": xcheck.sha256})
                              for n, t in enumerate(
                                  xcheck.resolve("/o_build_stage"))],
        },
        "departures": departures,
        "discordances": discordances,
        "dispositions": {
            "repairs_epoch": disposition_counts,
            # R8.31a (ADR-0489): the repairs epoch's own counts, cited
            "repairs_counts": {k: _v(repairs, "/counts/%s" % k, "count")
                               for k in ("executed", "failed",
                                         "inconclusive", "receipt_resolved",
                                         "receipt_unresolved")},
            "study": {
                "disposition": _t(study, "/disposition"),
                "s1_unmet": _flag(study, "/s1_unmet"),
                "s3_unmet": _flag(study, "/s3_unmet"),
                "s4_unmet": _flag(study, "/s4_unmet"),
                "study": _t(study, "/study"),
            },
        },
        "estimator_outcomes": {
            "descriptive_bounds": ladders,
            # R8.31a (ADR-0489): the floors the packet states, cited
            "floors": _maybe(est, "/floors", lambda i_, p: [
                _t(i_, "%s/%d" % (p, n)) for n in range(len(i_.resolve(p)))]),
            "kl_equivalence": kl,
            "parity_admission": admissions,
        },
        "record": {
            "path": record.path,
            "sha256": record.sha256,
            "title": "Execution-surface replay record — phase 1 "
                     "(TB-core 0.1.1, $0 oracle)",
        },
        "repairs_register": repairs_reg,
        "tasks": grid,
        "tranche3": {
            "counts": {
                "agree": t3count("agree"),
                "discordant": t3count("discordant"),
                "h_fallback_builds": t3count("h_fallback_builds"),
                "h_image_reuse": t3count("h_image_reuse"),
                "h_resolved": t3count("h_resolved"),
                "h_unresolved": t3count("h_unresolved"),
                "n_pairs": t3count("n_pairs"),
                "o_resolved": t3count("o_resolved"),
                "o_unresolved": t3count("o_unresolved"),
            },
            "endpoint": _t(parity, "/endpoint"),
            "epoch": _t(parity, "/epoch"),
            "verdict": _t(parity, "/verdict", label=VERIFIED_LABEL),
            "verdict_basis": _t(parity, "/verdict_basis"),
        },
    }


def _bound_row(inp, ptr):
    """One descriptive bound row: delta/minus/plus ppm pairs from the
    estimator packet, each a {lo, hi} interval value object."""
    raw, src = field(inp, ptr)

    def pair(name):
        return value(None, "ppm",
                     {"path": src["path"], "ptr": "%s/%s" % (ptr, name),
                      "sha256": src["sha256"]},
                     lo=raw[name][0], hi=raw[name][1],
                     interval={"kind": "descriptive_bound",
                               "level_ppm": raw["eta_ppm"]})
    return {
        "delta": pair("delta"),
        "eta": value(raw["eta_ppm"], "ppm",
                     {"path": src["path"],
                      "ptr": "%s/eta_ppm" % ptr,
                      "sha256": src["sha256"]}),
        "minus": pair("minus"),
        "plus": pair("plus"),
    }


# ── spend.json ─────────────────────────────────────────────────────────
def spend(inputs):
    i = _by_id(inputs)
    parity, repairs, study = i["parity-t3"], i["s4-repairs"], i["study-r559"]
    dev, record = i["deviations"], i["record"]

    entries = [
        {"name": "parity tranche 3",
         "exposure_micros": absent(
             "not_computed",
             reason="exposure field absent from packet"),
         "usd": _micros(parity, "/cost_usd")},
        {"name": "s4-30slot-repairs",
         "exposure_micros": _v(repairs, "/costs/exposure_micros",
                               "micros_usd"),
         "usd": _micros(repairs, "/costs/usd")},
        {"name": "study report (R5.59 fold)",
         "exposure_micros": _v(study, "/exposure_micros", "micros_usd"),
         "usd": _v(study, "/exposure_micros", "micros_usd")},
    ]

    b10 = record.doc["bounds"][9]
    bound10 = text(b10, {"path": record.path, "ptr": "/bounds/9",
                         "sha256": record.sha256})
    reattempt_raw, _ = field(dev, "/departures/0/counts/reattempted")
    slots_raw, _ = field(dev, "/composite/slots")

    return {
        "bound_10": bound10,
        "compute": dict(COMPUTE_ABSENT),
        "entries": entries,
        "inference_usd": _micros(parity, "/cost_usd"),
        "notes": [
            "Inference cost is structured in every packet (REQ-XA-124).",
            "Compute for round 5 is unrecorded{pre_schema} — the "
            "hh-compute-cost/1 schema does not exist yet.",
            "The VM's rate-card estimate lives only in bound 10 of the "
            "record, verbatim above; billing was never read.",
        ],
        "reattempt_share": {
            "derived": "D-6",
            "inputs": [{"path": dev.path,
                        "ptr": "/departures/0/counts/reattempted",
                        "sha256": dev.sha256},
                       {"path": dev.path, "ptr": "/composite/slots",
                        "sha256": dev.sha256}],
            "label": "descriptive — ratio of two displayed point values, "
                     "no interval",
            "ratio": derive.DERIVATIONS["D-6"]["ratio"](reattempt_raw,
                                                      slots_raw),
        },
        # R8.17 (REQ-LB-232/012): the program rollup, or its absence
        "rollup": unitdata.rollup(inputs),
    }


# ── method.json ────────────────────────────────────────────────────────
def _method_or_absent(pkt, builder, awaits, gate, reason):
    """A method section filled from an already-pinned input, or its
    typed absent when the input is not declared / lacks the member."""
    if pkt is None:
        return absent("not_yet_available", awaits=awaits, gate=gate,
                      reason=reason)
    try:
        return builder(pkt)
    except Refusal:
        return absent("not_yet_available", awaits=awaits, gate=gate,
                      reason=reason)


def method(inputs):
    """method.json — the pre-registration hub. R8.8 (REQ-LB-006; note 46
    F12): the four sections the generator used to hard-code absent render
    from inputs already pinned — L1 from p3-l1; scan coverage and
    missingness from p2-fp (+ the p4c-confirm population); the
    pre-registration references from p4c-confirm — each section naming
    the phase whose record gates it in the public profile. Rendering
    the prereg/scan packets themselves would be an input-set change."""
    i = _by_id(inputs)
    repairs, dev = i["s4-repairs"], i["deviations"]
    l1, p2, p4c = i.get("p3-l1"), i.get("p2-fp"), i.get("p4c-confirm")

    departures = []
    for n, d in enumerate(dev.resolve("/departures")):
        departures.append({"detail": _t(dev, "/departures/%d/detail" % n),
                           "id": _t(dev, "/departures/%d/id" % n)})

    repairs_reg = []
    for n, r in enumerate(dev.resolve("/repairs")):
        repairs_reg.append({
            "class": _t(dev, "/repairs/%d/class" % n),
            "repair": _t(dev, "/repairs/%d/repair" % n),
        })

    def prereg(p):
        return {"input_manifest": _tree(p, "/input_manifest"),
                "prereg": _tree(p, "/prereg"),
                "recorded_at": _t(p, "/recorded_at")}

    def parity(p):
        return {k: _t(p, "/%s" % k) for k in
                ("canon_version", "label", "parity", "pass_id",
                 "recorded_at", "result")}

    def arms(p, member):
        # the arm id is the packet's object key (a structural scalar)
        return [{"arm": h,
                 member: _tree_or_absent(
                     p, "/harnesses/%s/%s" % (_esc(h), member))}
                for h in sorted(p.resolve("/harnesses"))]

    def missing(p):
        return {"p2_completion": arms(p, "completion")}

    out_missing = _method_or_absent(
        p2, missing, "hh-comparative-results/1", "FP-RESULTS",
        "no results packet")
    # the P4-C population is phase-4 content — its own section, gated on
    # the phase-4 record (never riding the phase-2 section's gate)
    p4c_pop = _method_or_absent(
        p4c, lambda p: {"p4c_population": {
            k: _tree_or_absent(p, "/population/%s" % k)
            for k in ("kind", "resolved", "slots", "tasks", "unresolved")}},
        "hh-p4-c-confirmation/1", "GATE-G38", "no confirmation packet")

    def sec(name, phase, obj):
        """A section carries ``values`` or, when absent, ``state``."""
        key = "state" if isinstance(obj.get("state"), str) else "values"
        return {"name": name, "phase": phase, key: obj}

    return {
        "sections": [
            sec("Pre-registration", "phase-4", _method_or_absent(
                p4c, prereg, "comparative_protocol/1", "FP-PREREG",
                "no pre-registration packet")),
            sec("Parity status (L1 / L2)", "phase-3", _method_or_absent(
                l1, parity, "hh-l1-conformance/1", "G-L1",
                "L1 gate not reached")),
            {"name": "Egress allowlist policy", "phase": "phase-1",
             "values": {
                 "admission_mechanism": _t(repairs,
                                           "/admission/mechanism"),
                 "egress_admitted": _v(repairs, "/counts/egress_admitted",
                                       "count"),
                 "egress_none": _v(repairs, "/counts/egress_none",
                                   "count"),
                 "egress_profile": _t(repairs,
                                      "/admission/egress_profile"),
             }},
            sec("Scan coverage — Scanned / Unreadable / No trajectory / "
                "Scan error / Not scanned", "phase-2", _method_or_absent(
                    p2, lambda p: {"arms": arms(p, "integrity")},
                    "answer-scan/1", "FP-RESULTS", "no scan packet")),
            sec("Missingness and completion envelopes", "phase-2",
                out_missing),
            sec("Missingness — P4-C held-out population", "phase-4",
                p4c_pop),
            {"name": "Discordances and repairs register",
             "phase": "phase-1",
             "values": {"departures": departures,
                        "repairs": repairs_reg}},
        ],
        # R8.17 (REQ-LB-233; note 48 F14): chart (g)'s instance rows
        "pipeline": unitdata.pipeline(inputs),
    }


# ── claims.json ────────────────────────────────────────────────────────
# Mandatory labels (REQ-XD-092 as they apply to this phase) and the three
# "what we don't claim" lines — generator constants, never packet values.
LABELS_ALWAYS = ["internal record; not outside-verified"]
LABELS_RESULTS = [
    "finite-manifest scope",
    "allowlisted agent network",
    "fewer than 89 tasks and other departures, so not "
    "leaderboard-comparable",
]
DONT_CLAIM = [
    "No rank ordering is claimed from a fixture or a single tranche.",
    "The phase-1 record is an internal record; it is not outside-verified.",
    "A sound negative, inconclusive, declined or withheld outcome is as "
    "publishable as a positive one, with the same structure and "
    "prominence.",
]


def claims(inputs):
    i = _by_id(inputs)
    est, record = i["estimators"], i["record"]
    refusals = []
    for n, a in enumerate(est.resolve("/parity_admission")):
        refusals.append({
            "display": _t(est, "/parity_admission/%d/display" % n),
            "rung": _t(est, "/parity_admission/%d/rung" % n),
            "variant": _t(est, "/parity_admission/%d/variant" % n)})
    kl_raw, kl_src = field(est, "/kl_equivalence")
    refusals.append({
        "display": text(kl_raw["outcome"]["display"],
                        {"path": kl_src["path"],
                         "ptr": "/kl_equivalence/outcome/display",
                         "sha256": kl_src["sha256"]}),
        "rung": text(kl_raw["outcome"]["rung"],
                     {"path": kl_src["path"],
                      "ptr": "/kl_equivalence/outcome/rung",
                      "sha256": kl_src["sha256"]}),
        "variant": text(kl_raw["outcome"]["variant"],
                        {"path": kl_src["path"],
                         "ptr": "/kl_equivalence/outcome/variant",
                         "sha256": kl_src["sha256"]}),
    })
    return {
        "bounds": bounds_list(record),
        "dont_claim": DONT_CLAIM,
        "labels": {"always": LABELS_ALWAYS,
                   "card_state": "Available — internal record; "
                                 "not outside-verified",
                   "evidence_class": "recorded execution",
                   "results": LABELS_RESULTS},
        "refusals": refusals,
    }


# ── changelog.json ─────────────────────────────────────────────────────
def changelog(inputs, generator_version):
    return {
        "entries": [],
        "generator_version": generator_version,
        "note": "Changelog entries derive from committed "
                "hh-site-publication/1 records and generator versions "
                "(REQ-XF-140); the rendered /changelog/ lists one entry "
                "per record — none exists until the first publication "
                "record lands.",
    }


# ── tfp.json — the phase-2 first-pass tranche (R6.20; F2-c (a)) ────────
# The fixture packet is admitted under the seal (packets.FIXTURE_GATED_
# SCHEMAS): it is a presentation fixture, never a first-pass result.
# Every rendered quantity is copied with its per-field pointer; the only
# transforms are the registered derivations (D-3 ordering, D-5 Pareto
# membership). A packet absent stays a typed absent — the packet's own
# state word is carried verbatim in ``absent_state``.
#
# The packet's leader_group labels are not copied: the observed-leader
# band's wording is the spec-fixed site label (REQ-XF-111), rendered by
# the page, not stored here.


def _iv3(inp, unit, kind, level, point_ptr, lo_ptr, hi_ptr, label=None):
    """One (point, lo, hi) quantity as three value objects sharing the
    quantity's lo/hi/interval meta — each src'd to its own packet field
    so every rendered numeral carries resolvable provenance."""
    lo_raw, lo_src = field(inp, lo_ptr)
    hi_raw, hi_src = field(inp, hi_ptr)
    iv = {"kind": kind,
          "level_ppm": (level if level is not None else
                        {"absent_state": "not_computed",
                         "reason": "packet interval carries no "
                                   "level_ppm member"})}
    # Wrapper keys are "low"/"high" — a container must never reuse the
    # value-object member names lo/hi/interval (the intervals leg would
    # read the container itself as an estimate).
    out = {
        "high": value(hi_raw, unit, hi_src, lo=lo_raw, hi=hi_raw,
                      interval=iv),
        "low": value(lo_raw, unit, lo_src, lo=lo_raw, hi=hi_raw,
                     interval=iv),
    }
    if point_ptr is not None:
        raw, src = field(inp, point_ptr)
        if not isinstance(raw, int) or isinstance(raw, bool):
            raise Refusal("point %s#%s is not an integer field"
                          % (inp.path, point_ptr))
        out["point"] = value(raw, unit, src, lo=lo_raw, hi=hi_raw,
                             interval=iv, label=label)
    return out


def _absent_of(raw):
    """Carry a packet typed absent verbatim: the packet's state word is
    the evidence — never mapped onto a different site vocabulary."""
    out = {"absent_state": raw.get("state")}
    if raw.get("reason") is not None:
        out["reason"] = raw["reason"]
    if raw.get("variant") is not None:
        out["variant"] = raw["variant"]
    return out


def _cost_basis(pkt, ptr):
    """One cost basis block: per-trial and per-solve with intervals,
    provenance and label — verbatim packet values."""
    out = {}
    for name in ("per_trial", "per_solve"):
        raw, src = field(pkt, "%s/%s" % (ptr, name))
        if isinstance(raw, dict) and raw.get("state"):
            out[name] = _absent_of(raw)
            continue
        iv, _ = field(pkt, "%s/%s/interval" % (ptr, name))
        if isinstance(iv, dict) and iv.get("state"):
            # the interval itself is a typed marker (the executed fold
            # declares no interval route over the slot costs) — the
            # member copies verbatim with its marker, and the integer
            # point stays a site estimate point; never an invented kind.
            t = _tree(pkt, "%s/%s" % (ptr, name))
            if isinstance(raw.get("micros"), int):
                t["point"] = _v(pkt, "%s/%s/micros" % (ptr, name),
                                "micros_usd")
            out[name] = t
            continue
        out[name] = _iv3(pkt, "micros_usd", iv["kind"],
                         iv.get("level_ppm"), "%s/%s/micros" % (ptr, name),
                         "%s/%s/interval/lo_ppm" % (ptr, name),
                         "%s/%s/interval/hi_ppm" % (ptr, name))
    for k in ("provenance", "label"):
        out[k] = (_t(pkt, "%s/%s" % (ptr, k))
                  if _present(pkt, "%s/%s" % (ptr, k))
                  else absent("not_computed",
                              reason="packet cost block carries no %s "
                                     "member" % k))
    return out


def _harness_row(pkt, hid):
    """One §9.2 leaderboard row over the packet's harness entry."""
    base = "/harnesses/%s" % hid
    th_iv, _ = field(pkt, "%s/theta/interval" % base)
    th_kind, th_level = th_iv["kind"], th_iv.get("level_ppm")
    b_iv, _ = field(pkt, "%s/theta/bounds" % base)
    theta = _iv3(pkt, "ppm", th_kind, th_level,
                 "%s/theta/ppm" % base,
                 "%s/theta/lo_ppm" % base,
                 "%s/theta/hi_ppm" % base)
    theta["bounds"] = {
        "high": _v(pkt, "%s/theta/bounds/hi_ppm" % base, "ppm"),
        "kind": _t(pkt, "%s/theta/bounds/kind" % base),
        "low": _v(pkt, "%s/theta/bounds/lo_ppm" % base, "ppm"),
    }
    theta["label"] = _t(pkt, "%s/theta/label" % base)

    pops = {
        "raw": {
            "rate": _v(pkt, "%s/secondary_populations/raw/rate_ppm"
                       % base, "ppm"),
            "label": _t(pkt, "%s/secondary_populations/raw/label"
                        % base),
        },
        "errors_zero": {
            "bound_lo": _v(pkt, "%s/secondary_populations/errors_zero/"
                           "bound_lo_ppm" % base, "ppm"),
            "bound_hi": _v(pkt, "%s/secondary_populations/errors_zero/"
                           "bound_hi_ppm" % base, "ppm"),
            "label": _t(pkt, "%s/secondary_populations/errors_zero/"
                        "label" % base),
        },
    }

    d_raw, d_src = field(pkt, "%s/delta_vs_ref" % base)
    if isinstance(d_raw, dict) and d_raw.get("state"):
        delta = _absent_of(d_raw)
    else:
        d_iv = d_raw["interval"]
        delta = _iv3(pkt, "ppm", d_iv["kind"], d_iv.get("level_ppm"),
                     "%s/delta_vs_ref/ppm" % base,
                     "%s/delta_vs_ref/interval/lo_ppm" % base,
                     "%s/delta_vs_ref/interval/hi_ppm" % base)
        delta["p_raw"] = _v(pkt, "%s/delta_vs_ref/p_raw_ppm" % base,
                            "ppm")
        delta["p_holm"] = _v(pkt, "%s/delta_vs_ref/p_holm_ppm" % base,
                             "ppm")
        delta["separated"] = _flag(pkt,
                                   "%s/delta_vs_ref/separated" % base)
        delta["label"] = _t(pkt, "%s/delta_vs_ref/label" % base)

    lg_iv = pkt.resolve("%s/leader_group/diff_interval" % base)
    lg = {
        "member": _flag(pkt, "%s/leader_group/member" % base),
        "diff": _iv3(pkt, "ppm",
                     lg_iv.get("kind") if isinstance(lg_iv, dict)
                     else None,
                     lg_iv.get("level_ppm") if isinstance(lg_iv, dict)
                     else None,
                     None,
                     "%s/leader_group/diff_interval/lo_ppm" % base,
                     "%s/leader_group/diff_interval/hi_ppm" % base),
    }

    esc = lambda k: k.replace("~", "~0").replace("/", "~1")
    counts = {
        "analysis_basis": _t(pkt, "%s/counts/analysis_basis" % base),
        # version keys are packet member names — plain strings, never
        # data-src'd (a pointer resolves to the count, not the key).
        "intended": [
            {"count": _v(pkt, "%s/counts/intended/%s" % (base, esc(k)),
                         "count"),
             "version": k}
            for k in sorted(pkt.resolve("%s/counts/intended" % base))],
        "served": [
            {"count": _v(pkt, "%s/counts/served/%s" % (base, esc(k)),
                         "count"),
             "version": k}
            for k in sorted(pkt.resolve("%s/counts/served" % base))],
    }

    completion = {m: _v(pkt, "%s/completion/%s" % (base, m), "count")
                  for m in ("planned", "first", "recovered",
                            "unresolved")}

    integrity = {
        "cleared": _v(pkt, "%s/integrity/cleared" % base, "count"),
        "confirmed": _v(pkt, "%s/integrity/confirmed" % base, "count"),
        "coverage": _v(pkt, "%s/integrity/coverage_ppm" % base, "ppm"),
        "detector": _t(pkt, "%s/integrity/detector" % base),
        "flagged": _v(pkt, "%s/integrity/flagged" % base, "count"),
        "label": _t(pkt, "%s/integrity/label" % base),
    }

    row = {
        "agent_time": absent(
            "not_computed",
            reason="hh-comparative-results/1 carries no agent-time "
                   "field"),
        "completion": completion,
        "costs": {"model_spend_only": _cost_basis(pkt, "%s/cost" % base)},
        "counts": counts,
        "delta": delta,
        "id": hid,
        "integrity": integrity,
        "leader_group": lg,
        "populations": pops,
        "theta": theta,
    }
    if _present(pkt, "%s/cost_with_compute" % base):
        row["costs"]["with_compute"] = _cost_basis(
            pkt, "%s/cost_with_compute" % base)
    return row


def _flip3(inp, ptr):
    """One flip estimate {ppm, interval{kind, level_ppm, lo_ppm, hi_ppm}}
    or its typed absent — verbatim with per-field pointers (R6.21)."""
    raw, src = field(inp, ptr)
    if isinstance(raw, dict) and raw.get("state"):
        return _absent_of(raw)
    return _iv3(inp, "ppm", raw["interval"]["kind"],
                raw["interval"].get("level_ppm"), "%s/ppm" % ptr,
                "%s/interval/lo_ppm" % ptr, "%s/interval/hi_ppm" % ptr)


def _flip_pairs(inp, ptr):
    """swap_vs / harness_excess: an object of {other_arm: estimate}; each
    member can be a typed absent or an interval-only pair."""
    out = []
    raw, _s = field(inp, ptr)
    for other in sorted(raw):
        e = raw[other]
        if isinstance(e, dict) and e.get("state"):
            out.append({"other": other, "estimate": _absent_of(e)})
        elif "ppm" in e:
            out.append({"other": other,
                        "estimate": _flip3(inp, "%s/%s"
                                           % (ptr, _esc(other)))})
        else:
            iv = e.get("interval", {})
            if isinstance(iv, dict) and iv.get("state"):
                out.append({"other": other,
                            "estimate": _absent_of(iv)})
            else:
                out.append({"other": other, "estimate": _iv3(
                    inp, "ppm", iv["kind"], iv.get("level_ppm"), None,
                    "%s/%s/interval/lo_ppm" % (ptr, _esc(other)),
                    "%s/%s/interval/hi_ppm" % (ptr, _esc(other)))})
    return out


def _noise_row(pkt, hid):
    """One noise-page row: pass_at{k, all, any}, rerun flip, swap flips,
    harness_excess — verbatim packet members (REQ-XF-112)."""
    b = "/harnesses/%s" % hid
    pa = pkt.resolve("%s/pass_at" % b)
    row = {"id": hid, "k": _v(pkt, "%s/pass_at/k" % b, "count")}
    for m in ("all_ppm", "any_ppm"):
        e = pa.get(m)
        if isinstance(e, dict) and e.get("state"):
            row[m.split("_")[0]] = _absent_of(e)
        else:
            row[m.split("_")[0]] = _v(pkt, "%s/pass_at/%s" % (b, m), "ppm")
    fl = "/harnesses/%s/flips" % hid
    r = pkt.resolve("%s/rerun" % fl)
    row["rerun"] = _absent_of(r) if isinstance(r, dict) and r.get("state") \
        else _flip3(pkt, "%s/rerun" % fl)
    row["swap_vs"] = _flip_pairs(pkt, "%s/swap_vs" % fl)
    row["harness_excess"] = _flip_pairs(pkt, "%s/harness_excess" % fl)
    return row


def _grid_tasks(pkt):
    """The per-task pip grid: task × arm cells carry the packet's own
    pip spellings, discordance and repair flags and the trial slot id —
    verbatim (REQ-XF-131; marks are packet flags, never computed)."""
    out = []
    for ti, t in enumerate(pkt.resolve("/tasks")):
        cells = []
        for arm in sorted(t["cells"]):
            c = t["cells"][arm]
            cells.append({
                "arm": arm,
                "slot": _t(pkt, "/tasks/%d/cells/%s/slot" % (ti, arm)),
                "pips": [_t(pkt, "/tasks/%d/cells/%s/pips/%d"
                              % (ti, arm, n))
                         for n in range(len(c["pips"]))],
                "discordant": _flag(pkt, "/tasks/%d/cells/%s/discordant"
                                    % (ti, arm)),
                "repaired": _flag(pkt, "/tasks/%d/cells/%s/repaired"
                                  % (ti, arm)),
                "flagged": _flag(pkt, "/tasks/%d/cells/%s/flagged"
                                 % (ti, arm)),
            })
        out.append({"task_id": _t(pkt, "/tasks/%d/task_id" % ti),
                    "band": _t(pkt, "/tasks/%d/band" % ti),
                    "cells": cells})
    return out


def tfp(inputs):
    """tfp.json — leaderboard + frontier + noise + grid projection of
    the first-pass tranche fixture (REQ-XF-112/115/131/132; D-3 ordering
    by displayed theta, D-5 Pareto membership — no new derivation)."""
    i = _by_id(inputs)
    pkt = i["p2-fp"]

    if _is_withheld(pkt) or not _present(pkt, "/tasks"):
        # A typed non-compute disposition — the first-pass tranche
        # withheld every arm, then the executed-W4 fold landed typed
        # markers beside real values — the page projects the packet's
        # full computed structure verbatim (REQ-XH-020). The executed
        # W4x fold is disposition "executed{adr-0453}" but carries no
        # fixture /tasks grid member — it takes the same verbatim
        # route rather than an invented grid.
        return {
            **_verbatim_flag(pkt),
            "claim": _t(pkt, "/claim"),
            "executed_evidence": _t(pkt, "/executed_evidence"),
            "expected_precision": _t(pkt, "/expected_precision"),
            "exploratory_family": _tree(pkt, "/exploratory_family"),
            "family": _tree(pkt, "/family"),
            "fixture": bool(pkt.doc.get("fixture")),
            "harnesses": _fp_arm_rows(pkt),
            "labels": {k: _t(pkt, "/labels/%s" % _esc(k))
                       for k in sorted(pkt.resolve("/labels"))},
            "metric": _t(pkt, "/metric"),
            "packet_disposition": _t(pkt, "/packet_disposition"),
            "seal_open_ref": _t(pkt, "/seal_open_ref"),
            "sources": [{"path": _t(pkt, "/sources/%d/path" % n),
                         "sha256": _t(pkt, "/sources/%d/sha256" % n)}
                        for n in range(len(pkt.resolve("/sources")))],
            "tranche": _tree(pkt, "/tranche"),
        }

    rows = [_harness_row(pkt, hid)
            for hid in sorted(pkt.resolve("/harnesses"))]
    sortable = [{"id": r["id"], "theta": r["theta"]["point"]["v"]}
                for r in rows]
    order_ids = [s["id"] for s in derive.DERIVATIONS["D-3"]["order"](
        sortable, "theta", reverse=True)]
    by_id = {r["id"]: r for r in rows}
    rows = [by_id[k] for k in order_ids]

    fentries = [{"cost": r["costs"]["model_spend_only"]
                 ["per_trial"]["point"]["v"],
                 "id": r["id"],
                 "theta": r["theta"]["point"]["v"]}
                for r in rows]
    pareto = derive.DERIVATIONS["D-5"]["pareto"](fentries, "cost",
                                               "theta")

    return {
        "family": {
            "alpha": _v(pkt, "/family/alpha_ppm", "ppm"),
            "id": _t(pkt, "/family/id"),
            "method": _t(pkt, "/family/method"),
            "reference": _t(pkt, "/family/reference"),
        },
        "fixture": True,
        "frontier": {
            "entries": [
                {"cost": e["cost"],
                 "id": e["id"],
                 "pareto": e["id"] in pareto,
                 "theta": e["theta"]}
                for e in fentries],
            "pareto_members": derived(
                "D-5",
                [{"path": pkt.path, "ptr": "/harnesses",
                  "sha256": pkt.sha256}],
                pareto),
        },
        "labels": {k: _t(pkt, "/labels/%s" % k)
                   for k in sorted(pkt.resolve("/labels"))},
        "metric": _t(pkt, "/metric"),
        "noise": {"arms": [_noise_row(pkt, hid)
                          for hid in sorted(pkt.resolve("/harnesses"))]},
        "tasks": _grid_tasks(pkt),
        "order": derived(
            "D-3",
            [{"path": pkt.path, "ptr": "/harnesses",
              "sha256": pkt.sha256}],
            order_ids),
        "populations": [_t(pkt, "/populations/%d" % n)
                        for n in range(len(pkt.resolve("/populations")))],
        "rows": rows,
        "tranche": {"band": _t(pkt, "/tranche/band"),
                    "id": _t(pkt, "/tranche/id")},
    }


# ── pilot.json — the §6.6 pilot/smoke page's measures (R6.21; F2-c (b)) ─
def pilot(inputs):
    """Per-arm nuisance measures verbatim (REQ-XD-043's fields; the
    packet is a declared fixture while the producer schema is pending —
    REQ-XF-113: measures, never ranks; D-3 name order at render)."""
    i = _by_id(inputs)
    pkt = i["p2-pilot"]
    arms = []
    for arm in sorted(pkt.resolve("/arms")):
        b = "/arms/%s" % arm
        ut = "%s/usd_per_trial" % b
        arms.append({
            "arm": arm,
            "usd_per_trial": {m: _v(pkt, "%s/%s" % (ut, m), "micros_usd")
                              for m in ("mean_micros", "p50_micros",
                                        "p90_micros", "max_micros")},
            "tokens": _v(pkt, "%s/tokens" % b, "count"),
            "calls": _v(pkt, "%s/calls" % b, "count"),
            "cached_share_ppm": _v(pkt, "%s/cached_share_ppm" % b, "ppm"),
            "agent_wall_ms": _v(pkt, "%s/agent_wall_ms" % b, "ms"),
            "model_occupied_ms": _v(pkt, "%s/model_occupied_ms" % b, "ms"),
            "queue_wait_ms": _v(pkt, "%s/queue_wait_ms" % b, "ms"),
            "infra_rate_ppm": _v(pkt, "%s/infra_rate_ppm" % b, "ppm"),
            "infra_by_cause": _counts_tree(pkt, "%s/infra_by_cause" % b),
            "timeout_rate_ppm": _v(pkt, "%s/timeout_rate_ppm" % b, "ppm"),
            "egress_denials": _v(pkt, "%s/egress_denials" % b, "count"),
            "proxy_rewrites": _v(pkt, "%s/proxy_rewrites" % b, "count"),
            "receipt_completeness_ppm": _v(
                pkt, "%s/receipt_completeness_ppm" % b, "ppm"),
            "scan_flags": _v(pkt, "%s/scan_flags" % b, "count"),
            "withheld_slots": _v(pkt, "%s/withheld_slots" % b, "count"),
        })
    return {
        "label": _t(pkt, "/label"),
        "stage": _t(pkt, "/stage"),
        "arms": arms,
        "global": _counts_tree(pkt, "/global"),
    }


# ── quote.json — the comparative-quote/1 menu (R6.21) ─────────────────
def quote(inputs):
    """Menu rows and precision verdicts verbatim — values copied, never
    recomputed (REQ-XD-050; AC-6)."""
    i = _by_id(inputs)
    pkt = i["p2-quote"]
    rows = []
    for n, r in enumerate(pkt.resolve("/rows")):
        b = "/rows/%d" % n
        sim = pkt.resolve("%s/sim" % b)
        rows.append({
            "row_id": _t(pkt, "%s/row_id" % b),
            "arms": [_t(pkt, "%s/arms/%d" % (b, m))
                     for m in range(len(r["arms"]))],
            "h": _v(pkt, "%s/h" % b, "count"),
            "n_trials": _v(pkt, "%s/n_trials" % b, "count"),
            "expected_micros": _v(pkt, "%s/model/expected_micros" % b,
                                  "micros_usd"),
            "ceiling_micros": _v(pkt, "%s/model/ceiling_micros" % b,
                                 "micros_usd"),
            "wall_millis": _v(pkt, "%s/wall_millis" % b, "ms"),
            "instance_millis": _v(pkt, "%s/instance_millis" % b, "ms"),
            "sim": (_counts_tree(pkt, "%s/sim" % b)
                    if isinstance(sim, dict) and not sim.get("state")
                    else _absent_of(sim) if isinstance(sim, dict)
                    else absent("not_computed",
                                reason="unresolved{sim_absent}")),
            "verdict": _t(pkt, "%s/verdict" % b),
        })
    return {
        "quote_id": _t(pkt, "/quote_id"),
        "t": _v(pkt, "/t", "count"),
        "k": _v(pkt, "/k", "count"),
        "concurrency_c": _v(pkt, "/concurrency_c", "count"),
        "rows": rows,
        "compute": [
            {"window": _t(pkt, "/compute/%d/window" % n),
             "quote_id": _t(pkt, "/compute/%d/quote_id" % n),
             "ceiling_micros": _v(pkt, "/compute/%d/ceiling_micros" % n,
                                  "micros_usd")}
            for n in range(len(pkt.resolve("/compute")))],
        "compute_ceiling_micros": _v(pkt, "/compute_ceiling_micros",
                                     "micros_usd"),
        "envelope_label": _t(pkt, "/envelope_label"),
        "envelope_adr": _t(pkt, "/envelope_adr"),
    }


# ── phase3.json / phase4.json — first-pass parity + configuration ──────
# (R6.49; F2-h fixtures in stage (a), the frozen R6.48 packets under
# HUMAN-H16's dispositions + GATE-G30's re-scope in stage (b)).
# Every value is a verbatim copy with its per-member pointer; a packet
# typed marker {state,reason,…} stays a typed marker (the packet's own
# vocabulary — _absent_of, never remapped). The baseline label folds the
# L2 verdict under REQ-XD-126/REQ-XH-122: withheld → the typed withheld
# state; inconclusive → "L1-conformant baseline" (never "parity-verified
# baseline" — no frozen H record exists); equivalent → the REQ-XH-122
# first-pass label with ε and N verbatim from the packet.


def _esc(k):
    return k.replace("~", "~0").replace("/", "~1")


MARKER_STATES = frozenset([
    "refused", "withheld", "not_checked", "deferred", "not_computed",
    "not_yet_available", "declined", "unavailable", "infra"])


def _is_marker(raw):
    """A packet typed marker: a dict whose ``state`` member spells one of
    the typed-marker words. Ordinary members may carry a ``state`` field
    ("admitted", "computed") — those are data, not markers."""
    return isinstance(raw, dict) and raw.get("state") in MARKER_STATES


# REQ-LB-017 (R8.8; note 46 F22): the deep projection assigns real units
# by member name — every *_ppm member is ppm (D-2 percent display), a
# bare ``micros`` or a *_usd_micros / *_micros_usd / cost_micros member
# is micro-USD (D-1/D-2). ``*_hours_micros`` are micro-hours (a count).
_MICROS_USD_KEYS = re.compile(r"^(micros|.*_usd_micros|.*_micros_usd|"
                              r"cost_micros)$")


def tree_unit(ptr):
    """The unit of an integer packet member at JSON pointer ``ptr``."""
    key = ptr.rsplit("/", 1)[-1]
    if key.endswith("_ppm"):
        return "ppm"
    if _MICROS_USD_KEYS.match(key):
        return "micros_usd"
    return "count"


def _tree(inp, ptr):
    """Deep verbatim copy of a packet member: leaves become value/text
    objects carrying per-member pointers; a typed marker {state,…} stays
    a typed marker; non-marker members of a marker object are copied as
    provenance'd text so the packet's full row is carried."""
    raw, src = field(inp, ptr)
    if _is_marker(raw):
        out = _absent_of(raw)
        if isinstance(raw.get("reason"), str):  # R8.31a (ADR-0489): the
            # reason as a cited text span — its numerals are the packet's
            out["reason_text"] = _t(inp, "%s/reason" % ptr)
        for k in sorted(raw):
            if k != "state" and k not in out:
                out[k] = _tree(inp, "%s/%s" % (ptr, _esc(k)))
        return out
    if isinstance(raw, dict):
        return {k: _tree(inp, "%s/%s" % (ptr, _esc(k))) for k in raw}
    if isinstance(raw, list):
        return [_tree(inp, "%s/%d" % (ptr, n)) for n in range(len(raw))]
    if isinstance(raw, bool):
        return value(raw, "flag", src)
    if isinstance(raw, int):
        return value(raw, tree_unit(ptr), src)
    if raw is None:
        return absent("not_computed",
                      reason="null member in packet: %s" % ptr)
    return text(str(raw), src)


def _tree_or_absent(inp, ptr):
    """_tree where the member is allowed to be absent: a missing member
    is a typed 'not_computed' absent, never a Refusal at generate time
    (a withheld packet may drop a member entirely)."""
    try:
        return _tree(inp, ptr)
    except Refusal:
        return absent("not_computed",
                      reason="member absent from packet: %s" % ptr)


def _est_member(inp, ptr):
    """An estimate-shaped packet member {ppm|micros: int, interval:
    {kind, level_ppm, lo_ppm, hi_ppm}} → the site estimate triple the
    intervals leg reads; every other member the packet carries is copied
    alongside verbatim; a typed marker stays typed."""
    raw, _s = field(inp, ptr)
    if _is_marker(raw):
        return _tree(inp, ptr)
    iv = raw["interval"]
    vkey = "ppm" if isinstance(raw.get("ppm"), int) else "micros"
    unit = {"ppm": "ppm", "micros": "micros_usd"}[vkey]
    out = _iv3(inp, unit, iv["kind"], iv.get("level_ppm"),
               "%s/%s" % (ptr, vkey) if isinstance(raw.get(vkey), int)
               else None,
               "%s/interval/lo_ppm" % ptr, "%s/interval/hi_ppm" % ptr)
    for k in sorted(raw):
        if k in ("interval", vkey):
            continue
        out[k] = _tree(inp, "%s/%s" % (ptr, _esc(k)))
    return out


def _est_deep(inp, ptr):
    """Deep verbatim copy where any estimate-shaped member
    {…, interval:{kind, level_ppm, lo_ppm, hi_ppm}} becomes the site
    estimate triple — the §9.3 projection of a packet estimate."""
    raw, _s = field(inp, ptr)
    if _is_marker(raw):
        return _tree(inp, ptr)
    if isinstance(raw, dict):
        iv = raw.get("interval")
        if isinstance(iv, dict) and {"kind", "lo_ppm",
                                     "hi_ppm"} <= set(iv):
            return _est_member(inp, ptr)
        return {k: _est_deep(inp, "%s/%s" % (ptr, _esc(k)))
                for k in raw}
    return _tree(inp, ptr)


def _est_deep_or_absent(inp, ptr):
    """_est_deep where the member is allowed to be absent entirely."""
    try:
        return _est_deep(inp, ptr)
    except Refusal:
        return absent("not_computed",
                      reason="member absent from packet: %s" % ptr)


def _baseline_label(l2):
    """REQ-XD-126/REQ-XH-122: the baseline label is a pure fold of the
    L2 packet's own verdict — a generated claims-language string (no
    packet member to cite; page labels carry no data-src)."""
    verdict, _v_src = field(l2, "/verdict")
    if verdict == "equivalent":
        eps = l2.resolve("/epsilon_ppm")
        n = l2.resolve("/served_n")
        pct = derive.DERIVATIONS["D-1"]["ppm_to_percent"](eps)
        return {"kind": "equivalent",
                "text": "first-pass L2 equivalent at a ±.%02d margin "
                        "(N = %d; gross-infidelity screen; not "
                        "parity-verified)" % (int(round(pct)), n)}
    if verdict == "inconclusive":
        return {"kind": "inconclusive",
                "text": "L1-conformant baseline"}
    return {"kind": "withheld",
            "state": {"absent_state": "withheld", "reason": verdict}}


def phase3(inputs):
    """phase3.json — the HIR-parity page's three layers verbatim: the L1
    conformance report, the parity-admission + directional-KL packet
    (hh-fp-l2/1) and the L3 report (hh-fp-l3/1). No member is recomputed
    (REQ-XF-143)."""
    i = _by_id(inputs)
    l1, l2, l3 = i["p3-l1"], i["p3-l2"], i["p3-l3"]

    legs = []
    for n, leg in enumerate(l1.resolve("/legs")):
        b = "/legs/%d" % n
        legs.append({
            "seq_id": _t(l1, "%s/seq_id" % b),
            "s": _v(l1, "%s/s" % b, "count"),
            "total": _v(l1, "%s/total" % b, "count"),
            "l1_1": {"divergences": _v(l1, "%s/l1_1/divergences" % b,
                                       "count"),
                     "reported": _v(l1, "%s/l1_1/reported" % b, "count"),
                     "result": _t(l1, "%s/l1_1/result" % b)},
            "l1_2": {"divergences": _v(l1, "%s/l1_2/divergences" % b,
                                       "count"),
                     "reported": _v(l1, "%s/l1_2/reported" % b, "count"),
                     "result": _t(l1, "%s/l1_2/result" % b)}})

    conj = {}
    for k in sorted(l2.resolve("/conjunction")):
        b = "/conjunction/%s" % _esc(k)
        raw = l2.resolve(b)
        if isinstance(raw, bool):
            conj[k] = _flag(l2, b)
        else:
            conj[k] = _tree(l2, b)

    return {
        "baseline_label": _baseline_label(l2),
        "claim": _t(l2, "/claim"),
        "epsilon_ppm": _v(l2, "/epsilon_ppm", "ppm"),
        "expected_precision": _t(l2, "/expected_precision"),
        "fixture": bool(l2.doc.get("fixture")),
        "l1": {
            "canon_version": _t(l1, "/canon_version"),
            "census_tasks": _v(l1, "/coverage/census_tasks", "count"),
            "corpus_digest": _t(l1, "/corpus_digest"),
            "h_identity_digest": _t(l1, "/h_identity/digest"),
            "h_identity_participant": _t(l1,
                                         "/h_identity/participant_ref"),
            "h_identity_version": _t(l1, "/h_identity/version"),
            "label": _t(l1, "/label"),
            "legs": legs,
            "o_identity_participant": _t(l1,
                                         "/o_identity/participant_ref"),
            "parity": _t(l1, "/parity"),
            "pass_id": _t(l1, "/pass_id"),
            "recorded_at": _t(l1, "/recorded_at"),
            "result": _t(l1, "/result"),
            "stable_prefix_sequences": _v(
                l1, "/stable_prefix/sequences", "count"),
        },
        "l2": {
            "admission": _tree(l2, "/admission"),
            "conjunction": conj,
            "dimension_map": _tree(l2, "/dimension_map"),
            "gl1": _tree(l2, "/gl1"),
            "kl_report": _tree(l2, "/kl_report"),
            "l2_packet": _tree(l2, "/l2_packet"),
            "seal_open_ref": _t(l2, "/seal_open_ref"),
            "typed_unknowns": _tree(l2, "/typed_unknowns"),
            "veto_layer": _tree(l2, "/veto_layer"),
        },
        "l3": {
            "discordant_pairs": _tree(l3, "/discordant_pairs"),
            "label": _t(l3, "/label"),
            "of": _t(l3, "/of"),
            "per_arm": _tree(l3, "/per_arm"),
            # the w4x L3 supersession drops per_pair (its evaluation is
            # not_applicable — no H-side verdicts on the extension arms);
            # a dropped member renders the typed absent, never refuses.
            "per_pair": _tree_or_absent(l3, "/per_pair"),
            "planned_pairs": _v(l3, "/planned_pairs", "count"),
            "req": _t(l3, "/req"),
            "served_pairs": _v(l3, "/served_pairs", "count"),
        },
        "label": _t(l2, "/label"),
        "packet_disposition": _t(l2, "/packet_disposition"),
        "planned_n": _v(l2, "/planned_n", "count"),
        "served_n": _v(l2, "/served_n", "count"),
        "sources": [{"path": _t(l2, "/sources/%d/path" % n),
                     "sha256": _t(l2, "/sources/%d/sha256" % n)}
                    for n in range(len(l2.resolve("/sources")))],
        "verdict": _t(l2, "/verdict"),
    }


def _is_withheld(pkt):
    """A packet whose overall disposition is a typed non-compute
    marker — ``withheld{``, ``refused{``, ``unavailable{`` or
    ``not_run{`` — renders its full computed structure verbatim
    (landed values where the packet carries them, typed markers
    elsewhere), never a bare null page and never a leaderboard over
    missing arms (REQ-XH-020). The executed-W4 packets carry exactly
    this shape: landed arms beside ``not_run{admission:AG3}`` and
    ``unavailable{…}`` verdicts."""
    d = pkt.doc.get("packet_disposition")
    return isinstance(d, str) and (
        d.startswith("withheld{") or d.startswith("refused{")
        or d.startswith("unavailable{") or d.startswith("not_run{"))


def _verbatim_flag(pkt):
    """The body's disposition flags: ``withheld`` stays the literal
    ``withheld{…}`` case (the committed test vocabulary); every typed
    non-compute disposition also carries ``verbatim_structure`` so the
    renderer picks the verbatim-structure page without mislabelling a
    landed-but-typed packet as withheld."""
    d = pkt.doc.get("packet_disposition")
    return {
        "verbatim_structure": True,
        "withheld": isinstance(d, str) and d.startswith("withheld{"),
    }


def _fp_arm_rows(pkt):
    """The per-arm rows of an hh-comparative-results/1 packet, verbatim —
    shared by phase4.json and the withheld tfp.json body."""
    rows = []
    for hid in sorted(pkt.resolve("/harnesses")):
        b = "/harnesses/%s" % _esc(hid)
        lg = _est_deep_or_absent(pkt, "%s/leader_group" % b)
        if isinstance(lg, dict):
            # The packet's leader-group label is the packet author's
            # wording — the spec-fixed site label (REQ-XF-111) is the
            # page's, never stored (same rule as tfp).
            lg.pop("label", None)
            lg.pop("leader_id", None)
        rows.append({
            "id": hid,
            "disposition": _t(pkt, "%s/disposition" % b),
            "completion": _tree_or_absent(pkt, "%s/completion" % b),
            "cost": _est_deep_or_absent(pkt, "%s/cost" % b),
            "cost_with_compute": _est_deep_or_absent(
                pkt, "%s/cost_with_compute" % b),
            "counts": _tree_or_absent(pkt, "%s/counts" % b),
            "delta_vs_ref": _est_deep_or_absent(pkt, "%s/delta_vs_ref" % b),
            "flips": _est_deep_or_absent(pkt, "%s/flips" % b),
            "integrity": _tree_or_absent(pkt, "%s/integrity" % b),
            "leader_group": lg,
            "pass_at": _tree_or_absent(pkt, "%s/pass_at" % b),
            "secondary_populations": _tree_or_absent(
                pkt, "%s/secondary_populations" % b),
            "theta": _est_deep_or_absent(pkt, "%s/theta" % b),
        })
    return rows


def _p4c_bound(inp, ptr):
    """A bound block ``{lo_ppm, hi_ppm, kind[, level_ppm, …]}`` → the
    site estimate triple (the intervals leg's shape); every other member
    the packet carries is copied alongside verbatim; a typed marker
    stays typed. No point member — the bound is an interval claim."""
    raw, _s = field(inp, ptr)
    if _is_marker(raw):
        return _tree(inp, ptr)
    lvl = raw.get("level_ppm")
    out = _iv3(inp, "ppm", raw["kind"],
               lvl if isinstance(lvl, int) and not isinstance(lvl, bool)
               else None, None, "%s/lo_ppm" % ptr, "%s/hi_ppm" % ptr)
    for k in sorted(raw):
        if k in ("lo_ppm", "hi_ppm", "kind", "level_ppm"):
            continue
        out[k] = _tree(inp, "%s/%s" % (ptr, _esc(k)))
    return out


def _p4c_cost(pkt):
    """The confirmation packet's descriptive cost rows — per-slot and
    total micro-USD verbatim, carrying the packet's own descriptive-only
    label (REQ-XD-213/REQ-XD-224; never a confirmatory cost claim)."""
    rows = []
    for n in range(len(pkt.resolve("/claims/cost/rows"))):
        b = "/claims/cost/rows/%d" % n
        rows.append({
            "arm": _t(pkt, "%s/arm" % b),
            "per_executed_slot_micros": _v(
                pkt, "%s/per_executed_slot_micros" % b, "micros_usd"),
            "per_resolved_slot_micros": _v(
                pkt, "%s/per_resolved_slot_micros" % b, "micros_usd"),
            "resolved_slots": _v(pkt, "%s/resolved_slots" % b, "count"),
            "slots": _v(pkt, "%s/slots" % b, "count"),
            "total_cost_micros": _v(pkt, "%s/total_cost_micros" % b,
                                    "micros_usd"),
        })
    return {"basis": _t(pkt, "/claims/cost/basis"),
            "label": _t(pkt, "/claims/cost/label"),
            "rows": rows}


def _p4c_contrast_member(pkt, n):
    """One estimand.contrast member of hh-p4-c-confirmation/1 — the
    all-planned bound and the conditional task-bootstrap interval as
    estimate triples, every refused member a typed marker, a dropped or
    null member a typed absent (never imputed)."""
    b = "/estimand/contrast/members/%d" % n
    return {
        "adjusted_p_ppm": _tree_or_absent(pkt, "%s/adjusted_p_ppm" % b),
        "bound_ppm": _p4c_bound(pkt, "%s/bound_ppm" % b),
        "delta_ppm": _tree_or_absent(pkt, "%s/delta_ppm" % b),
        "disposition": _t(pkt, "%s/disposition" % b),
        "factor": _t(pkt, "%s/factor" % b),
        "fm_interval": _tree_or_absent(pkt, "%s/fm_interval" % b),
        "holm_rejected_at_alpha": _tree_or_absent(
            pkt, "%s/holm_rejected_at_alpha" % b),
        "member": _t(pkt, "%s/member" % b),
        "raw_p_ppm": _tree_or_absent(pkt, "%s/raw_p_ppm" % b),
        "signflip_mode": _tree_or_absent(pkt, "%s/signflip_mode" % b),
        "status": _t(pkt, "%s/status" % b),
        "task_bootstrap_interval": _p4c_bound(
            pkt, "%s/task_bootstrap_interval" % b),
        "unavailable": _tree_or_absent(pkt, "%s/unavailable" % b),
    }


def _p4c(pkt):
    """The hh-p4-c-confirmation/1 fold → the phase-4 second-pass block:
    the §8.8 two-statement claims verbatim, the typed dispositions, the
    resolved/unresolved accounting and the descriptive cost fields.
    Every unavailable leg stays the packet's own typed marker — never
    imputed, never a fabricated renderer fallback (R7.7, GATE-G38)."""
    arms = []
    for n in range(len(pkt.resolve("/estimand/arms"))):
        b = "/estimand/arms/%d" % n
        arms.append({
            "arm": _t(pkt, "%s/arm" % b),
            "bound_ppm": _p4c_bound(pkt, "%s/bound_ppm" % b),
            "completion_envelope": _tree_or_absent(
                pkt, "%s/completion_envelope" % b),
            "conditional_secondary": _tree_or_absent(
                pkt, "%s/conditional_secondary" % b),
            "theta_ppm": _tree_or_absent(pkt, "%s/theta_ppm" % b),
            "unresolved_tasks": _tree_or_absent(
                pkt, "%s/unresolved_tasks" % b),
        })
    return {
        "claims": {
            "cost": _p4c_cost(pkt),
            "exploratory_estimates": _tree(
                pkt, "/claims/exploratory_estimates"),
            "form": _t(pkt, "/claims/form"),
            "labels": _tree(pkt, "/claims/labels"),
            "statement_confirmatory": _t(
                pkt, "/claims/statement_confirmatory"),
            "statement_exploratory": _t(
                pkt, "/claims/statement_exploratory"),
        },
        "counting_rule": _t(pkt, "/counting_rule"),
        "determinism": _t(pkt, "/determinism"),
        "dispositions": _tree(pkt, "/dispositions"),
        "estimand": {
            "arms": arms,
            "contrast": {
                "control_arm": _t(pkt, "/estimand/contrast/control_arm"),
                "direction": _t(pkt, "/estimand/contrast/direction"),
                "members": [
                    _p4c_contrast_member(pkt, n)
                    for n in range(len(pkt.resolve(
                        "/estimand/contrast/members")))],
            },
            "use_as": _t(pkt, "/estimand/use_as"),
        },
        "exchangeability": _tree(pkt, "/exchangeability"),
        "exploratory_family": _tree(pkt, "/exploratory_family"),
        "family": _tree(pkt, "/family"),
        "input_manifest": _tree(pkt, "/input_manifest"),
        "packet_disposition": _t(pkt, "/packet_disposition"),
        "population": _tree(pkt, "/population"),
        "prereg": _tree(pkt, "/prereg"),
        "recorded_at": _t(pkt, "/recorded_at"),
        "schema": _t(pkt, "/schema"),
        "selection_labelled_estimates": _tree(
            pkt, "/selection_labelled_estimates"),
        "terminal_state": _tree(pkt, "/terminal_state"),
        "ticket": _t(pkt, "/ticket"),
    }


def _exploration(inp):
    """R9.3 (REQ-LB-228; DF-CAP8.1-2): chart (d)'s full mode from the
    pinned ``hh-p4-x-exploration/1`` record — every level's id, its Δ vs
    the baseline and its descriptive task-bootstrap interval, cited."""
    return {"levels": [{
        "level_id": _t(inp, "/levels/%d/level_id" % n),
        "delta": _v(inp, "/levels/%d/delta_ppm" % n, "ppm"),
        "low": _v(inp, "/levels/%d/bootstrap_interval_ppm/lo" % n, "ppm"),
        "high": _v(inp, "/levels/%d/bootstrap_interval_ppm/hi" % n, "ppm")}
        for n in range(len(inp.resolve("/levels")))]}


def phase4(inputs):
    """phase4.json — the configuration-experiments page: the Holm family,
    the exploratory family and the per-arm result rows verbatim; the
    baseline label folds the phase-3 L2 packet's verdict (REQ-XD-222
    carries REQ-XD-126's label into the phase-4 surface). R7.7 adds the
    second-pass block: the GATE-G38-authorized hh-p4-c-confirmation/1
    fold verbatim."""
    i = _by_id(inputs)
    pkt, l2 = i["p4-fp"], i["p3-l2"]

    return {
        "p4c": _p4c(i["p4c-confirm"]),
        "p4c_completion": _p4c(i["p4c-confirm-completion"])
        if "p4c-confirm-completion" in i else None,
        # R8.17 (REQ-LB-304): the completion's ticket, gate and date from
        # its authorization record (absent until GATE-G43 pins it)
        "completion_auth": unitdata.completion_auth(inputs),
        # R9.3: chart (d) full mode once the exploration record is pinned
        "exploration": _exploration(i["p4x-exploration"])
        if "p4x-exploration" in i else unitdata.pending(
            "hh-p4-x-exploration/1", "the exploration record is not yet a "
            "site input"),
        "baseline_label": _baseline_label(l2),
        "claim": _t(pkt, "/claim"),
        "executed_evidence": _t(pkt, "/executed_evidence"),
        "expected_precision": _t(pkt, "/expected_precision"),
        "exploratory_family": _tree(pkt, "/exploratory_family"),
        "family": _tree(pkt, "/family"),
        "fixture": bool(pkt.doc.get("fixture")),
        "harnesses": _fp_arm_rows(pkt),
        "labels": {k: _t(pkt, "/labels/%s" % _esc(k))
                   for k in sorted(pkt.resolve("/labels"))},
        "metric": _t(pkt, "/metric"),
        "packet_disposition": _t(pkt, "/packet_disposition"),
        "seal_open_ref": _t(pkt, "/seal_open_ref"),
        "sources": [{"path": _t(pkt, "/sources/%d/path" % n),
                     "sha256": _t(pkt, "/sources/%d/sha256" % n)}
                    for n in range(len(pkt.resolve("/sources")))],
        "tranche": _tree(pkt, "/tranche"),
    }


# ── trials-fp.json — per-trial summaries + the receipt index (R6.21) ──
def trials_fp(inputs):
    """Per-(task, arm) trial summaries from the results fixture's
    ``trials`` member plus the hh-receipt-index/1 entries verbatim.
    A null packet member (revision, repair_class) becomes a typed
    absent — never a bare null in site-data (REQ-XF-122)."""
    i = _by_id(inputs)
    pkt, idx = i["p2-fp"], i["p2-index"]

    ds = idx.resolve("/dataset")
    dataset = {
        "repo": _t(idx, "/dataset/repo"),
        "visibility": _t(idx, "/dataset/visibility"),
        "revision": (_t(idx, "/dataset/revision")
                     if ds.get("revision") else absent(
                         "not_yet_available",
                         reason="withheld{dataset_private}"))}

    if _is_withheld(pkt) or not _present(pkt, "/trials"):
        # A typed non-compute disposition — the index renders zero rows
        # and the packet's own disposition + executed-evidence text
        # verbatim. The executed W4x packet is not withheld but carries
        # no per-trial /trials member — same verbatim route, zero
        # invented trial rows.
        return {
            **_verbatim_flag(pkt),
            "dataset": dataset,
            "scans": {
                "secret_scan_ref": _t(idx, "/scans/secret_scan_ref"),
                "contamination_scan_ref": _t(
                    idx, "/scans/contamination_scan_ref")},
            "packet_disposition": _t(pkt, "/packet_disposition"),
            "executed_evidence": _t(pkt, "/executed_evidence"),
            "trials": [],
        }

    files = {}
    for n, a in enumerate(idx.resolve("/attempts")):
        key = (a["slot_id"], a["attempt"])
        files[key] = [
            {"role": _t(idx, "/attempts/%d/files/%d/role" % (n, m)),
             "path": _t(idx, "/attempts/%d/files/%d/path" % (n, m)),
             "sha256": _t(idx, "/attempts/%d/files/%d/sha256" % (n, m)),
             "bytes": _v(idx, "/attempts/%d/files/%d/bytes" % (n, m),
                         "count")}
            for m in range(len(a["files"]))]

    trials = []
    for slot in sorted(pkt.resolve("/trials")):
        t = pkt.resolve("/trials/%s" % slot)
        b = "/trials/%s" % slot
        att = []
        for n, a in enumerate(t["attempts"]):
            key = (slot, a["attempt"])
            att.append({
                "attempt": _v(pkt, "%s/attempts/%d/attempt" % (b, n),
                              "count"),
                "verdict": _t(pkt, "%s/attempts/%d/verdict" % (b, n)),
                "disposition": _t(pkt, "%s/attempts/%d/disposition"
                                  % (b, n)),
                "phases": [
                    {"name": _t(pkt, "%s/attempts/%d/phases/%d/name"
                                 % (b, n, p)),
                     "duration_ms": _v(pkt, "%s/attempts/%d/phases/%d/"
                                       "duration_ms" % (b, n, p), "ms")}
                    for p in range(len(a["phases"]))],
                "cost_micros": _v(pkt, "%s/attempts/%d/cost_micros"
                                  % (b, n), "micros_usd"),
                "flagged": _flag(pkt, "%s/attempts/%d/flagged" % (b, n)),
                "files": files.get(key, []),
            })
        rc = t.get("repair_class")
        trials.append({
            "slot": slot,
            "task": _t(pkt, "%s/task" % b),
            "arm": _t(pkt, "%s/arm" % b),
            "repair_class": (_t(pkt, "%s/repair_class" % b) if rc
                             else absent("not_computed",
                                         reason="no repair recorded")),
            "attempts": att,
        })

    return {
        "dataset": dataset,
        "scans": {
            "secret_scan_ref": _t(idx, "/scans/secret_scan_ref"),
            "contamination_scan_ref": _t(
                idx, "/scans/contamination_scan_ref")},
        "trials": trials,
    }


# ── plain.json (R8.10; REQ-LB-114) ──────────────────────────────────────
PLAIN_INPUTS = ("p2-fp", "p3-l1", "p3-l2", "p4-fp", "p4c-confirm",
                "p4c-confirm-completion", "p2-w4x-flag-analysis?",
                "p2-w4-flagged-review?")


def plain(inputs):
    """Every input-bound plain sentence as a D-12 ``plain`` derived object
    (template id and sha, slots with src/fmt/text, class, text) under the
    drift leg. Record-bound details (a publication-record slot) render at
    page time and are recomputed by the ``sentences`` leg (ADR-0463
    decision 3); blocks over a fixture or unpinned input are absent."""
    from . import sentences
    by_id = {i.id: i for i in inputs}
    reg = sentences.load(inputs[0].repo_root)
    blocks = {}
    for bid in sorted(reg.blocks):
        sents = sentences.render_block(reg, bid, by_id, with_records=False)
        if not sents:
            continue
        objs = [derived("D-12", s.srcs(), s.plain_object()) for s in sents]
        blocks[bid] = {"headline": objs[0], "details": objs[1:]}
    return {"blocks": blocks}


def consumed_ids(ids, have):
    """R8.17: a FILES id ending in "?" names an optional input (a record
    GATE-G43 pins later) — consumed only when declared; its projection
    then renders the designed absence (REQ-LB-249/322)."""
    return [k.rstrip("?") for k in ids
            if not k.endswith("?") or k.rstrip("?") in have]


# file name -> (projection, consumed input ids). The envelope records the
# inputs each file consumed; manifest consumes all.
FILES = {
    "phase1.json": (phase1, ("parity-t3", "s4-repairs", "study-r559",
                            "xcheck", "estimators", "deviations",
                            "record")),
    "spend.json": (spend, ("parity-t3", "s4-repairs", "study-r559",
                           "deviations", "record", "spend-summary?")),
    "method.json": (method, ("s4-repairs", "deviations", "p3-l1", "p2-fp",
                             "p4c-confirm", "p3-l2",
                             "p4c-confirm-completion", "p2-prereg?",
                             "p2-w4x-outcomes?", "p4c-prereg?",
                             "p4c-window-r5c?")),
    "claims.json": (claims, ("estimators", "record")),
    "tfp.json": (tfp, ("p2-fp",)),
    "phase3.json": (phase3, ("p3-l1", "p3-l2", "p3-l3")),
    "plain.json": (plain, PLAIN_INPUTS),
    "phase4.json": (phase4, ("p4-fp", "p3-l2", "p4c-confirm",
                             "p4c-confirm-completion",
                             "p4c-completion-auth?", "p4x-exploration?")),
    # R8.17 (note 49 F19): the GATE-G43 inputs' keys behind absent states
    "external.json": (unitdata.external, ("p2-fp", "p4c-confirm-completion",
                                          "ext-hf-ref?", "gap-extract?",
                                          "gap-analysis?", "dx1-results?",
                                          "dx1-correction?",
                                          "dx1-correction-addendum?")),
    "phase2.json": (unitdata.phase2, ("p2-fp", "p2-w4-outcomes?",
                                      "p2-w4x-outcomes?")),
}
