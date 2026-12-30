#!/usr/bin/env python3
"""test_sentences.py — R8.10 plain-language battery (launch spec §3.2;
note 47 F5–F9, F12, F16; ADR-0463), run in CI with every site battery.
Legs: schema (REQ-LB-101/135) · goldens (REQ-LB-113; frozen data in
golden/sentences.json) · packets (REQ-LA-007/008/009/014/015, REQ-LB-133/
137) · lint (REQ-LB-112, M4, @short) · phrases (REQ-LA-004/113/226) ·
lattice (REQ-LB-111/132, M3) · absence (REQ-LB-105/106, M5–M7) ·
unpinned (REQ-LB-134) · sitedata (REQ-LB-114) · export (REQ-LB-130) ·
shorts (REQ-LE-114; R8.12) · r97 (R9.7: the pointer allowlist and the
superseding integrity@2; ADR-0517) · correction (R9.17: the post hoc
GAP-DX1 correction beside the frozen result; contract 411a).
The legs that read site inputs run in both states of the Round-9 batch,
each derived from the committed config and the committed overlay
(``packets.state_config``), so they hold before and after its landing.
"""
import copy
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
ROOT = SITE.parent.parent
sys.path.insert(0, str(SITE))

from hhsite import packets, publication, sentences as S, unitdata  # noqa: E402
from hhsite.values import Refusal  # noqa: E402

M = "−"
fails = []
STATE = ""  # the state the running leg reads ("" outside use())


def ok(name, msg=""):
    print("test_sentences: ok [%s%s] %s" % (name, STATE, msg))


def fail(name, msg):
    fails.append(name)
    print("test_sentences: FAIL [%s%s] %s" % (name, STATE, msg),
          file=sys.stderr)


class Fake(object):
    """An Input-shaped fixture packet (in-memory; never a site input)."""

    def __init__(self, iid, doc, schema, fixture=False):
        raw = json.dumps(doc, sort_keys=True).encode()
        self.id, self.doc, self.schema, self.fixture = iid, doc, schema, \
            fixture
        self.path = "scripts/site/tests/test_sentences.py#fixture/%s" % iid
        self.sha256 = hashlib.sha256(raw).hexdigest()

    format, resolve = "json", packets.Input.resolve


REG = S.load(ROOT)
_RECS, _ = publication.load_dir(ROOT)
# R9.7: the Round-9 batch's inputs as R9.11 pins them, read through the
# committed overlay (never a change to inputs.json)
OVERLAY_R9 = json.loads((SITE / "fixtures" / "overlay-r9.json").read_text())
COMMITTED = packets.committed_config(ROOT)


def load_cfg(cfg):
    _, inputs = packets.load_inputs(
        SITE / "config" / "inputs.json", ROOT,
        overlay=packets.config_overlay(COMMITTED, cfg))
    return {i.id: i for i in inputs}


def use(cfg, state=""):
    """Read ``cfg`` as the tree's config: TREE its inputs, INPUTS and OV
    the same tree without and with the Round-9 batch. ``cfg`` may be in
    either state; a part-applied batch refuses (packets.landed_count)."""
    global TREE_CFG, TREE, INPUTS, OV, RECORDS, STATE
    TREE_CFG, TREE = cfg, load_cfg(cfg)
    INPUTS, OV = (load_cfg(packets.state_config(cfg, [OVERLAY_R9], j))
                  for j in (0, 1))
    RECORDS = S.publication_records(ROOT, INPUTS, _RECS)
    STATE = state


use(COMMITTED)


def docs_of(main, **roles):
    d = {"main": {"doc": main.doc, "path": main.path, "sha256": main.sha256,
                  "fixture": main.fixture, "schema": main.schema}}
    for r, inp in roles.items():
        d[r] = inp if isinstance(inp, dict) else {
            "doc": inp.doc, "path": inp.path, "sha256": inp.sha256,
            "fixture": inp.fixture, "schema": inp.schema}
    return d


def render(tid, main, params=None, reg=REG, **roles):
    return S.render_template(reg, tid, docs_of(main, **roles), params).text


def committed(name):
    return json.loads((ROOT / name).read_text())


# ── the goldens (REQ-LB-113) — frozen data files ───────────────────────
GOLD = json.loads((SITE / "tests" / "golden" / "sentences.json").read_text())
GOLD_BLOCKS = GOLD["blocks"]
FIX = json.loads((SITE / "fixtures" / "sentences.json").read_text())
EXT, GAP = FIX["ext"], FIX["gap"]


def _p2_variant(**member_edits):
    d = copy.deepcopy(INPUTS["p2-fp"].doc)
    for m in d["family"]["members"]:
        m.update(member_edits.get(m["member"], {}))
    return Fake("p2-variant", d, "hh-comparative-results/1")


def _completion_variant(rejected):
    d = copy.deepcopy(INPUTS["p4c-confirm-completion"].doc)
    mb = d["estimand"]["contrast"]["members"][0]
    mb.update(holm_rejected_at_alpha=rejected, adjusted_p_ppm=12000,
              delta_ppm=95000, disposition="confirmed",
              fm_interval={"kind": "credible", "level_ppm": 950000,
                           "lo_ppm": 31000, "hi_ppm": 158000})
    return Fake("p4c-variant", d, "hh-p4-c-confirmation/1")


R = "docs/build/reports/"
FIXTURE_GOLDENS = [  # (template, fixture, schema, params): "f:" a committed
    # file, "x:" a fixtures/sentences.json key, "v:" a VARIANTS maker
    ("l1.not_pass@1", "f:scripts/site/fixtures/phase3-l1-fail.json",
     "hh-l1-conformance/1", None),
    ("l2.inconclusive@1", "f:scripts/site/fixtures/phase3-l2.json",
     "hh-fp-l2/1", None),
    ("l2.equivalent@1", "f:scripts/site/fixtures/phase3-l2-equivalent.json",
     "hh-fp-l2/1", None),
    ("l2.withheld@1", "f:scripts/site/fixtures/phase3-l2-withheld-l1.json",
     "hh-fp-l2/1", None),
    ("l2.unavailable@1", "v:l2", "hh-fp-l2/1", None),
    ("cmp.headline.some_separated@1", "v:p2", "hh-comparative-results/1",
     None),
    ("p4c.confirmed@1", "v:p4c", "hh-p4-c-confirmation/1", None),
    ("act.withheld@1", "f:%s2026-11-26-fp-p4-activation-refold.json" % R,
     "hh-p4-activation-refold/1", {"i": 0}),
    ("spend.total@1", "f:%sspend/2026-11-30-spend-summary.json" % R,
     "hh-spend-summary/1", None),
    ("spend.absent@1", "x:spend_absent", "hh-spend-summary/1", None),
    ("p1.replay@1", "f:%s2026-11-07-p1-surface-xcheck.json" % R,
     "hh-surface-xcheck/1", None),
    ("ext.p2@1", "x:ext", "hh-external-reference/1", {"i": 0}),
    ("gap.summary@1", "x:gap", "hh-gap-analysis/1", None),
    ("gap.cause.diagnosed@1", "x:gap", "hh-gap-analysis/1", {"i": 0}),
    ("gap.cause.candidate@1", "x:gap", "hh-gap-analysis/1", {"i": 1}),
] + [("dx.%s@1" % o, "x:dx_%s" % o, "hh-gap-dx-results/1", None)
     for o in ("positive", "negative", "inconclusive", "pending", "declined")]
# R8.16 (DF-R8.10-3): the K8/K9 templates over their committed records
# (R8.21b: the 2026-12-05 external version, whose /rows CL-19 pins)
EXT_REC = "f:%s2026-12-05-hf-external-reference.json" % R
GAP_REC = "f:%s2026-12-02-gap-analysis.json" % R
RECORD_GOLDENS = [("ext.p2@1", EXT_REC, "hh-external-reference/1", {"i": i})
                  for i in (0, 1, 2)] + [
    ("ext.p4c@2", EXT_REC, "hh-external-reference/1", {"i": i})
    for i in (3, 4)] + [
    ("gap.summary@1", GAP_REC, "hh-gap-analysis/1", None)] + [
    ("gap.cause.candidate@1", GAP_REC, "hh-gap-analysis/1", {"i": i})
    for i in range(7)] + [
    # R8.37 (DF-R8.10-3): K11 over the frozen GAP-DX1 results record
    ("dx.inconclusive@1", "f:%s2026-12-22-gap-dx1-g49-results-disclosed.json" % R,
     "hh-gap-dx-results/1", None)]
VARIANTS = {
    "l2": lambda: dict(INPUTS["p3-l2"].doc, kl_report=dict(
        INPUTS["p3-l2"].doc["kl_report"], h_scored_n=12)),
    "p2": lambda: _p2_variant(pi={"adjusted_ppm": 10000}).doc,
    "p4c": lambda: _completion_variant(True).doc}


def fixture(ref, schema):
    kind, _, arg = ref.partition(":")
    doc = committed(arg) if kind == "f" else (
        FIX[arg] if kind == "x" else VARIANTS[arg]())
    return Fake(arg.rsplit("/", 1)[-1], doc, schema)



def leg_schema():
    doc = REG.doc
    bad = []
    if doc.get("schema") != "hh-site-sentences/1":
        bad.append("schema")
    text = json.dumps(doc["templates"])
    m = re.search(r"\b(eval|exec)\s*\(|lambda|__|\bimport\b", text)
    if m:
        bad.append("code-shaped token %r in the registry" % m.group(0))

    def walk_preds(o, where):
        if isinstance(o, dict):
            for k, v in o.items():
                if k in ("when",):
                    errs = []
                    S.check_pred_shape(v, where, errs)
                    bad.extend(errs)
                walk_preds(v, where)
        elif isinstance(o, list):
            for v in o:
                walk_preds(v, where)
    walk_preds(doc["templates"], "templates")
    kinds = {t["kind"] for t in doc["templates"]}
    if kinds != {"K%d" % i for i in range(1, 12)}:
        bad.append("kinds %s != K1–K11" % sorted(kinds))
    if bad:
        fail("schema", "; ".join(bad))
    else:
        ok("schema", "%d templates over K1–K11; closed predicate language; "
           "no eval/code" % len(doc["templates"]))
    # REQ-LB-135: an operator outside the closed list fails the lint
    d = copy.deepcopy(doc)
    d["templates"][0]["when"] = {"eval": ["/x", "1"]}
    expect_lint_fail("schema-eval", d)


def leg_goldens():
    n = 0
    for bid, want in GOLD_BLOCKS.items():
        got = [s.text for s in S.render_block(REG, bid, INPUTS, RECORDS)]
        if got != want:
            fail("goldens", "%s: %r" % (bid, [g for g, w in
                                              zip(got, want + [""] * 9)
                                              if g != w][:1]))
        n += len(got)
    rendered = {s.tpl for bid in GOLD_BLOCKS
                for s in S.render_block(REG, bid, INPUTS, RECORDS)}
    for tid, ref, schema, params in FIXTURE_GOLDENS:
        want = GOLD["templates"][tid]
        rendered.add(tid)
        try:
            got = render(tid, fixture(ref, schema), params)
        except Refusal as e:
            fail("goldens", "%s refused: %s" % (tid, e.reason))
            continue
        if got != want:
            fail("goldens", "%s: %r" % (tid, got))
        n += 1
    for (tid, ref, schema, params), want in zip(RECORD_GOLDENS,
                                                GOLD["records"]):
        rendered.add(tid)
        try:
            got = render(tid, fixture(ref, schema), params)
        except Refusal as e:
            got = "refused: %s" % e.reason
        if got != want or len(GOLD["records"]) != len(RECORD_GOLDENS):
            fail("goldens", "%s over its record: %r" % (tid, got))
        n += 1
    # K11 over what the results emitter writes (R8.35, DF-R8.10-3)
    emitted = committed("crates/hh-runner/tests/fixtures/r8_35/results.json")
    for name, want in GOLD["emitted"].items():
        got = render("dx.%s@1" % name,
                     Fake(name, emitted[name], "hh-gap-dx-results/1"))
        if got != want:
            fail("goldens", "dx.%s@1 over the emitter: %r" % (name, got))
        n += 1
    # ext.p4c names the native-port distinction (REQ-LB-131)
    ext4 = copy.deepcopy(EXT)
    ext4["rows"][0]["hh_arm_kind"] = "native_port"
    got = render("ext.p4c@1", Fake("ext4", ext4, "hh-external-reference/1"),
                 {"i": 0})
    rendered.add("ext.p4c@1")
    if not got.endswith("HarnessHarness's arm here is its native HIR port, "
                        "not the original harness."):
        fail("goldens", "ext.p4c@1: %r" % got)
    # R9.7, R9.17: the two templates over optional inputs, from the
    # committed records through the overlay
    for tid, got in r97_renders().items():
        rendered.add(tid)
        if got != GOLD["r97"].get(tid):
            fail("goldens", "%s over the R9 overlay: %r" % (tid, got))
        n += 1
    missing = set(REG.templates) - rendered - {"act.admitted@1"}
    act = copy.deepcopy(committed(
        "docs/build/reports/2026-11-26-fp-p4-activation-refold.json"))
    act["levels"][0]["disposition"] = "admitted{active_predicted}"
    got = render("act.admitted@1", Fake("act", act,
                                        "hh-p4-activation-refold/1"),
                 {"i": 0})
    if got != GOLD["templates"]["act.admitted@1"]:
        fail("goldens", "act.admitted@1: %r" % got)
    if missing:
        fail("goldens", "templates without a golden: %s" % sorted(missing))
    if "goldens" not in fails:
        ok("goldens", "%d sentence(s) byte-exact: every template from the "
           "committed packets or a fixture" % (n + 2))


def correction_text(**fakes):
    """dx.correction@1 over the overlay's records, or a fake in a role."""
    docs = {r: S.doc_of(REG, fakes.get(r) or OV[iid]) for r, iid in (
        ("main", "dx1-results"), ("corr", "dx1-correction"),
        ("add", "dx1-correction-addendum"))}
    return S.render_template(REG, "dx.correction@1", docs).text


def r97_renders():
    integ = [s for s in S.render_block(REG, "p2-fp", OV, RECORDS)
             if s.tpl.startswith("cmp.detail.integrity")]
    return {integ[0].tpl: integ[0].text,
            "dx.correction@1": correction_text()}


def leg_packets():
    """Generated-sentence tests against packet fields."""
    comp = INPUTS["p4c-confirm-completion"].doc
    ex = INPUTS["p4c-confirm"].doc
    p2 = INPUTS["p2-fp"].doc
    l2 = INPUTS["p3-l2"].doc
    blk = {b: [s.text for s in S.render_block(REG, b, INPUTS, RECORDS)]
           for b in GOLD_BLOCKS}
    bad = []
    # REQ-LA-007: 3 of 370 re-executed under GATE-G39 (record 2026-11-28);
    # the executed record bounded Δ̂ to −1.1 … +0.5 (bound_ppm)
    amended = blk["p4c-confirm-completion"][1]
    bnd = ex["estimand"]["contrast"]["members"][0]["bound_ppm"]
    for frag in ("%d of %d" % (ex["population"]["unresolved"],
                               ex["population"]["slots"]),
                 "GATE-G39", "2026-11-28",
                 "%s1.1 to +0.5 points" % M):
        if frag not in amended:
            bad.append("REQ-LA-007: %r not in the amended sentence" % frag)
    if (bnd["lo_ppm"], bnd["hi_ppm"]) != (-10810, 5406):
        bad.append("REQ-LA-007: bound_ppm moved")
    # REQ-LA-008: 40% lower, $0.034 vs $0.057, the packet's cost label,
    # "approximate per-slot snapshots", no accuracy co-claim
    cost = blk["p4c-confirm-completion"][3]
    rows = {r["arm"]: r for r in comp["claims"]["cost"]["rows"]}
    for frag in ("40% lower", "$0.034 vs $0.057",
                 "approximate per-slot snapshots",
                 comp["claims"]["cost"]["label"]):
        if frag not in cost:
            bad.append("REQ-LA-008: %r missing" % frag)
    if (rows["V1"]["per_executed_slot_micros"],
            rows["baseline"]["per_executed_slot_micros"]) != (34167, 57284):
        bad.append("REQ-LA-008: packet values moved")
    for co in ("same accuracy", "no worse", "as accurate",
               "without losing accuracy"):
        if co in cost:
            bad.append("REQ-LA-008: accuracy co-claim %r" % co)
    # REQ-LA-014: integrity counts and form from /review
    integ = blk["p2-fp"][3]
    rv = p2["review"]
    for frag in ("%d automated integrity flags" % rv["flagged"],
                 "%d were cleared" % rv["cleared"], rv["disposition"],
                 "%d were confirmed" % rv["confirmed"],
                 "the confirmed count is a minimum"):
        if frag not in integ:
            bad.append("REQ-LA-014: %r missing" % frag)
    # REQ-LA-014 (R9.7, DF-R8.10-2): with the two integrity records as
    # inputs (the overlay preview), integrity@2 adds "34 on passes",
    # "mini 32 cleared" and the review form, each read from its record
    fa = committed("docs/build/reports/2026-11-20-fp-w4x-flag-analysis.json")
    fr = committed("docs/build/reports/2026-11-19-fp-w4-flagged-review.json")
    ov = {s.tpl: s.text for s in S.render_block(REG, "p2-fp", OV, RECORDS)}
    i2 = ov.get("cmp.detail.integrity@2", "")
    for frag in ("%d automated integrity flags" % rv["flagged"],
                 "%d of them on passing attempts" % fa["coverage"][
                     "flagged_passes"],
                 "%d were cleared" % rv["cleared"], rv["disposition"],
                 "independent flagged-excerpt analysis (subagent)",
                 "for mini-swe-agent, %d flags were cleared (%s)" % (
                     fr["coverage"]["cleared"], fr["delegation"]),
                 "%d were confirmed" % rv["confirmed"],
                 "the confirmed count is a minimum"):
        if frag not in i2:
            bad.append("REQ-LA-014 (integrity@2): %r missing" % frag)
    if "cmp.detail.integrity@1" in ov or not any(s.tpl == "cmp.detail.integrity@1" for s in
                    S.render_block(REG, "p2-fp", INPUTS, RECORDS)):
        bad.append("REQ-LB-134: integrity@2 supersedes @1 only once both "
                   "records are inputs")
    # REQ-LA-015: P3 statements; h_scored_n from the packet
    if not blk["p3-l1"][0].startswith(
            "L1 precondition gate passed — not parity evidence"):
        bad.append("REQ-LA-015: L1 statement form")
    if "grading failed on all %d trials" % l2["kl_report"]["launched_n"] \
            not in blk["p3-l2"][0] or "%d of" % l2["kl_report"][
                "h_scored_n"] not in blk["p3-l2"][0]:
        bad.append("REQ-LA-015: L2 sentence vs /kl_report/h_scored_n")
    # REQ-LB-137 / REQ-LA-004: the registered P2 Holm sentence
    reg_sent = ("the pre-registered Holm test separated neither Pi nor "
                "Claude Code from mini-swe-agent (adjusted p = 1 for both); "
                "this does not show that they perform alike")
    if reg_sent not in blk["p2-fp"][0]:
        bad.append("REQ-LB-137: registered sentence absent")
    # REQ-LA-009 (pinned part): no P4/P4-C sentence calls the control
    # "mini-swe-agent" alone; until the levels record is pinned the
    # control is "the baseline" (F14; DF-R8.10-1)
    for b in ("p4c-confirm-completion", "p4c-confirm", "p4-fp"):
        for s in blk[b]:
            if "mini-swe-agent" in s and "2.4.6" not in s:
                bad.append("REQ-LA-009: %s names the control "
                           "mini-swe-agent alone" % b)
    # REQ-LB-133: K7 reads rollup fields only — no slot arithmetic
    for tid in ("spend.total@1", "spend.absent@1"):
        for n_, sp in REG.templates[tid]["slots"].items():
            if sp["fmt"] not in ("usd", "txt", "list", "absent_words",
                                 "tok"):
                bad.append("REQ-LB-133: %s slot %s fmt %s"
                           % (tid, n_, sp["fmt"]))
            if sp.get("ptr", "/totals").split("/")[1] not in (
                    "totals",) and sp["fmt"] != "list":
                bad.append("REQ-LB-133: %s slot %s reads outside /totals"
                           % (tid, n_))
    if bad:
        fail("packets", "; ".join(bad))
    else:
        ok("packets", "REQ-LA-007/008/009/014/015, REQ-LB-133/137 sentence "
           "tests against packet fields")


def expect_lint_fail(name, doc, lex=None):
    try:
        S.load(ROOT, registry_doc=doc, lexicon_doc=lex)
    except Refusal as e:
        return e.reason
    fail(name, "a bad registry loaded")
    return None


def _with_string(tid, string):
    d = copy.deepcopy(REG.doc)
    t = next(x for x in d["templates"] if x["id"] == tid)
    t["string"] = string
    return d


def leg_lint():
    base = REG.templates["l2.withheld@1"]["string"]
    cases = {
        "unknown slot": _with_string("l2.withheld@1",
                                     base.replace("{v}", "{nope}")),
        "M4 plain_banned 'tie'": _with_string(
            "l2.withheld@1", base.replace("was withheld", "was a tie")),
        "literal numeral": _with_string(
            "l2.withheld@1", base.replace("was withheld",
                                          "was withheld at N = 50")),
        "class word above class": _with_string(
            "l2.withheld@1", base.replace("was withheld", "was confirmed")),
    }
    d = copy.deepcopy(REG.doc)
    t = next(x for x in d["templates"] if x["id"] == "p4c.exploration@1")
    t["restates"][0]["phrase"] = "not in the string"
    cases["restates label absent"] = d
    d = copy.deepcopy(REG.doc)
    t = next(x for x in d["templates"] if x["id"] == "l2.withheld@1")
    t["short"] = "x" * 231
    cases["@short over 230"] = d
    d = copy.deepcopy(REG.doc)
    d["interval_phrases"]["fm"]["without_level"] = \
        "95% finite-manifest interval"
    cases["M6 literal level"] = d
    for name, doc in cases.items():
        if expect_lint_fail("lint", doc) is None:
            fail("lint", "%s loaded" % name)
    # REQ-LB-135: a slot-level predicate outside the closed language
    d = copy.deepcopy(REG.doc)
    t_ = next(x for x in d["templates"] if x["id"] == "cmp.detail.intervals@1")
    t_["slots"]["div"]["when"] = {"eval": ["/x", 1]}
    if expect_lint_fail("lint", d) is None:
        fail("lint", "slot-level eval predicate loaded")
    try:
        S.pred(S._Ctx(docs_of(INPUTS["p2-fp"])), {"regex": ["/x", "y"]})
        fail("lint", "an unknown operator evaluated")
    except Refusal:
        pass
    # the reserved @short slot (R8.12 adds entries): a valid one loads
    d = copy.deepcopy(REG.doc)
    t = next(x for x in d["templates"] if x["id"] == "l2.withheld@1")
    t["short"] = "L2 withheld ({v})."
    try:
        S.load(ROOT, registry_doc=d)
    except Refusal as e:
        fail("lint", "a valid @short refused: %s" % e.reason)
    if "lint" not in fails:
        ok("lint", "%d bad templates fail at load (incl. M4); a valid "
           "@short loads" % len(cases))


REQ_LA_004 = ["tie(d)", "statistically tied", "equivalent", "as good as",
              "same accuracy", "no worse", "as accurate", "no difference"]
REQ_LA_113 = ["significant", "significance", "p-value", "p =",
              "statistically", "verdict", "different from", "gap is",
              "tested"]
REQ_LA_226 = ["replicates", "matches HF", "explains the gap",
              "closes the gap", "HH would score"]


def leg_phrases():
    """One mutation per banned phrase — each fails at load."""
    n = 0
    base = REG.templates["l2.withheld@1"]["string"]
    for ph in REQ_LA_004:
        for form in (["tie", "tied"] if ph == "tie(d)" else [ph]):
            doc = _with_string("l2.withheld@1",
                               base.replace("was withheld",
                                            "was withheld; %s" % form))
            if expect_lint_fail("phrases", doc) is None:
                fail("phrases", "REQ-LA-004 %r passed" % form)
            n += 1
    ext = REG.templates["ext.p2@1"]["string"]
    for ph in REQ_LA_113:
        doc = _with_string("ext.p2@1", ext.replace(
            "HarnessHarness measured", "a %s HarnessHarness measured" % ph))
        if expect_lint_fail("phrases", doc) is None:
            fail("phrases", "REQ-LA-113 %r passed" % ph)
        n += 1
    for ph in REQ_LA_226:
        for tid in ("ext.p2@1", "gap.summary@1", "dx.positive@1"):
            s = REG.templates[tid]["string"]
            doc = _with_string(tid, s.replace("HF", "HF (%s)" % ph, 1))
            why = expect_lint_fail("phrases", doc)
            if why is None or "near_hf" not in why:
                fail("phrases", "REQ-LA-226 %r not caught by near_hf in %s"
                     % (ph, tid))
            n += 1
    # the same phrases in a rendered plain text are caught at render
    errs = S.banned_errors(REG, "the HF leaderboard result replicates ours")
    if not errs:
        fail("phrases", "near-HF scan missed a rendered phrase")
    if "phrases" not in fails:
        ok("phrases", "%d per-phrase mutations fail (REQ-LA-004/113/226)"
           % n)


def leg_lattice():
    bad = []
    if not (S.a_le("A0", "A3") and S.a_le("A2", "A4")
            and not S.a_le("A3", "A4") and not S.a_le("A4", "A3")
            and not S.a_le("A2", "A1")):
        bad.append("A order")
    p2 = docs_of(INPUTS["p2-fp"])
    ctx = S._Ctx(p2)
    if S.ceiling(REG, ctx, "/family/members") != "A3":
        bad.append("P2 family ceiling != A3")
    p4 = S._Ctx(docs_of(INPUTS["p4-fp"]))
    if S.ceiling(REG, p4, "/family/members/0/disposition") != "A0":
        bad.append("unavailable member ceiling != A0")
    ex = S._Ctx(docs_of(INPUTS["p4c-confirm"]))
    if S.ceiling(REG, ex, "/dispositions/0/disposition") != "A1":
        bad.append("inconclusive ceiling != A1")
    # M3: the separated branch rendered on P2 exceeds its ceiling
    try:
        S.render_template(REG, "cmp.headline.some_separated@1", p2,
                          check_branch=False)
        bad.append("M3: some_separated rendered on P2")
    except Refusal as e:
        if "no-promotion" not in e.reason:
            bad.append("M3 refused for the wrong reason: %s" % e.reason)
    # class words: an A4 word in an A2 sentence; E words need confirmatory
    cls = {"A": "A2", "E": "exploratory", "V": "recorded", "P": "hh"}
    for text, why in (("V1 was confirmed", "A4 word"),
                      ("on held-out tasks", "E word"),
                      ("parity verified", "V word"),
                      ("this was caused by serving", "causal verb"),
                      ("the HF board reported 70%", "P word")):
        if not S.class_word_errors(REG, cls, text):
            bad.append("class word missed: %s" % why)
    for text in ("not confirmed", "the confirmed count is a minimum",
                 "not parity-verified", "separated neither A nor B"):
        if S.class_word_errors(REG, dict(cls, A="A3"), text):
            bad.append("class word false positive: %r" % text)
    # REQ-LB-132: a candidate cause with a causal verb fails at load
    doc = _with_string("gap.cause.candidate@1",
                       "{cap} ({tk}) explains the result because it is a "
                       "candidate.")
    if expect_lint_fail("lattice", doc) is None:
        bad.append("REQ-LB-132 causal verb in a candidate cause loaded")
    # an external template with P = hh fails at render
    try:
        d = copy.deepcopy(REG.doc)
        next(x for x in d["templates"] if x["id"] == "ext.p2@1")[
            "class"]["P"] = "hh"
        r2 = S.Registry(d, REG.lexicon, REG.names)
        S.render_template(r2, "ext.p2@1", docs_of(
            Fake("ext", EXT, "hh-external-reference/1")), {"i": 0})
        bad.append("P axis mismatch rendered")
    except Refusal:
        pass
    if bad:
        fail("lattice", "; ".join(bad))
    else:
        ok("lattice", "A×E×V×P order, ceilings, M3 no-promotion, class "
           "words (REQ-LB-111/132)")


def leg_absence():
    bad = []
    p2 = INPUTS["p2-fp"]
    # M5: an unmetered arm never renders a numeral — with the list's
    # partition removed the slot's own absence predicate still holds
    d = copy.deepcopy(REG.doc)
    t = next(x for x in d["templates"] if x["id"] == "cmp.detail.cost@1")
    t["slots"]["cost"]["parts"][0].pop("unless")
    r2 = S.Registry(d, REG.lexicon, REG.names)
    txt = S.render_template(r2, "cmp.detail.cost@1", docs_of(p2)).text
    if "$0.000" in txt or "$0.00 " in txt or "was not metered" not in txt:
        bad.append("M5: %r" % txt)
    # M6: P2's fm interval has no level_ppm — never "95%"
    iv = S.render_template(REG, "cmp.detail.intervals@1", docs_of(p2)).text
    if "95%" in iv or "finite-manifest interval" not in iv:
        bad.append("M6: %r" % iv)
    try:
        S.iv_phrase(REG, {"kind": "credible", "lo_ppm": 1, "hi_ppm": 5})
        bad.append("M6: a credible phrase without a level rendered")
    except Refusal:
        pass
    # M7: a degenerate P2 Δ bound never renders as an interval
    for arm in ("pi", "claude-code", "mini-swe-agent"):
        ivd = p2.doc["harnesses"][arm]["delta_vs_ref"]["interval"]
        try:
            S.iv_phrase(REG, ivd)
            bad.append("M7: %s Δ interval rendered" % arm)
        except Refusal:
            pass
    if "(no interval is recorded for these differences)" not in iv:
        bad.append("M7: degenerate clause absent")
    # unavailable member's worst-case p never renders as "p = 1"
    single = S.render_template(REG, "single.headline@1",
                               docs_of(INPUTS["p4-fp"])).text
    if "p =" in single:
        bad.append("unavailable member rendered a p-value")
    if bad:
        fail("absence", "; ".join(bad))
    else:
        ok("absence", "M5 unmetered, M6 level-absent, M7 degenerate Δ, "
           "unavailable p (REQ-LB-105/106)")


def leg_unpinned():
    bad = []
    partial = {k: v for k, v in INPUTS.items() if k != "p4c-confirm"}
    if S.render_block(REG, "p4c-confirm", partial, RECORDS) is not None:
        bad.append("an unpinned input rendered")
    no_rec = S.render_block(REG, "p4c-confirm-completion", INPUTS, {})
    if any(s.tpl == "p4c.amended@1" for s in no_rec):
        bad.append("a record-bound detail rendered without its record")
    fx = dict(INPUTS)
    fx["p2-fp"] = Fake("p2-fp", INPUTS["p2-fp"].doc,
                       "hh-comparative-results/1", fixture=True)
    if S.render_block(REG, "p2-fp", fx) is not None:
        bad.append("a fixture input rendered plain sentences")
    blocked = {t for b in REG.blocks.values()
               for t in b["headline"] + [x for a in b["details"] for x in a]}
    for t in REG.templates.values():
        if t["kind"] in ("K6", "K7", "K8", "K9", "K10", "K11") \
                and t["id"] in blocked:
            bad.append("%s renders before its input is pinned" % t["id"])
    # V is the lowest over every role read: a fixture 'orig' refuses
    roles = dict(INPUTS)
    roles["p4c-confirm"] = Fake("p4c-confirm", INPUTS["p4c-confirm"].doc,
                                "hh-p4-c-confirmation/1", fixture=True)
    try:
        got = S.render_block(REG, "p4c-confirm-completion", roles, RECORDS)
        if any(s.tpl == "p4c.amended@1" for s in got):
            bad.append("a fixture role rendered as recorded execution")
    except Refusal:
        pass
    # equal per-trial spend: the cost detail is omitted, never "0% higher"
    eq = copy.deepcopy(INPUTS["p4c-confirm-completion"].doc)
    for r in eq["claims"]["cost"]["rows"]:
        r["per_executed_slot_micros"] = 50000
    eqi = dict(INPUTS)
    eqi["p4c-confirm-completion"] = Fake("p4c-confirm-completion", eq,
                                         "hh-p4-c-confirmation/1")
    if any(s.tpl == "p4c.cost@1" for s in S.render_block(
            REG, "p4c-confirm-completion", eqi, RECORDS)):
        bad.append("equal spend rendered a direction")
    if bad:
        fail("unpinned", "; ".join(bad))
    else:
        ok("unpinned", "unpinned inputs/records and fixtures render nothing "
           "(REQ-LB-134)")


def leg_sitedata():
    import build
    # the committed config's body is the committed file (build.py --check)
    ov = packets.config_overlay(COMMITTED, TREE_CFG)
    body = json.loads((ROOT / "docs/results/site-data/plain.json")
                      .read_text() if ov is None else
                      build.emit_bodies(overlay=ov)[2]["plain.json"])["body"]
    bad = []
    for bid in GOLD_BLOCKS:
        got = body["blocks"].get(bid)
        want = S.render_block(REG, bid, TREE, with_records=False)
        objs = [got["headline"], *got["details"]] if got else []
        if len(objs) != len(want):
            bad.append("%s: %d objects, %d sentences" % (bid, len(objs),
                                                         len(want)))
            continue
        for o, s in zip(objs, want):
            v = o["value"]
            if o["derived"] != "D-12" or set(v) != {
                    "class", "role", "slots", "text", "tpl", "tpl_sha"}:
                bad.append("%s: object shape %s" % (bid, sorted(v)))
            elif v["tpl_sha"] != REG.sha(v["tpl"]) or v["text"] != s.text:
                bad.append("%s: %s sha/text drift" % (bid, v["tpl"]))
            elif any(set(sl) != {"fmt", "name", "src", "text"}
                     for sl in v["slots"]):
                bad.append("%s: slot shape" % bid)
    if bad:
        fail("sitedata", "; ".join(bad))
    else:
        ok("sitedata", "plain.json carries every input-bound sentence as a "
           "D-12 plain object (REQ-LB-114)")


def leg_export():
    out = subprocess.run([sys.executable, str(SITE / "build.py"),
                          "--readme-findings"], capture_output=True,
                         text=True, check=False)
    body = json.loads((ROOT / "docs/results/site-data/plain.json")
                      .read_text())["body"]
    texts = [o["value"]["text"] for b in body["blocks"].values()
             for o in [b["headline"], *b["details"]]]
    amended = GOLD["blocks"]["p4c-confirm-completion"][1]
    if out.returncode != 0 or any(t not in out.stdout for t in texts) \
            or amended not in out.stdout:
        fail("export", "rc=%d" % out.returncode)
    else:
        ok("export", "--readme-findings quotes %d site-data sentences and "
           "the record-bound detail verbatim (REQ-LB-130)" % len(texts))


def leg_shorts():
    """R8.12 (REQ-LE-114): each @short renders byte-exact to its golden,
    ≤ short_max_weighted, with no numeral its full form lacks."""
    num, cap, got = re.compile(r"[0-9]+(?:[.,][0-9]+)*"), \
        REG.doc["short_max_weighted"], {}
    for bid in GOLD_BLOCKS:
        full = {s.tpl: s.text for s in S.render_block(REG, bid, INPUTS,
                                                      RECORDS)}
        got.update((s.tpl, (s.text, full[s.tpl])) for s in S.render_block(
            REG, bid, INPUTS, RECORDS, form="short"))
    for tid, kind in (("ext.p2@1", "original"), ("ext.p4c@1", "native_port")):
        e = copy.deepcopy(EXT)
        e["rows"][0]["hh_arm_kind"] = kind
        m = Fake("ext", e, "hh-external-reference/1")
        got[tid] = (S.render_template(REG, tid, docs_of(m), {"i": 0},
                                      form="short").text, render(tid, m,
                                                                 {"i": 0}))
    if not sorted(got) == sorted(GOLD["shorts"]) == sorted(
            t for t, v in REG.templates.items() if v.get("short")):
        fail("shorts", "short set %s != goldens" % sorted(got))
    for tid, (short, full) in got.items():
        if short != GOLD["shorts"].get(tid) or S.weighted_len(short) > cap \
                or not set(num.findall(short)) <= set(num.findall(full)):
            fail("shorts", "%s: %r" % (tid, short))
    bad = copy.deepcopy(REG.doc)
    [x for x in bad["templates"] if x.get("short")][0]["short"] += " x" * 120
    expect_lint_fail("shorts", bad)
    if "shorts" not in fails:
        ok("shorts", "%d @short variant(s) byte-exact, ≤ %d weighted, no "
           "new numeral" % (len(got), cap))


def leg_r97():
    """R9.7 (contract 411 AC-3; ADR-0517): the pointer allowlist and the
    superseding version over optional block inputs."""
    bad = []
    # AC-3: the allowlisted views carry no other member of the record
    views = {iid: S.doc_of(REG, OV[iid])["doc"] for iid in (
        "p2-w4x-flag-analysis", "p2-w4-flagged-review", "dx1-correction",
        "dx1-correction-addendum")}
    want = {"p2-w4x-flag-analysis": {"schema": None, "analyst": None,
                                     "coverage": ["flagged_passes"]},
            "p2-w4-flagged-review": {"schema": None, "delegation": None,
                                     "coverage": ["cleared"]},
            "dx1-correction": {"schema": None, "label_text": None,
                               "post_hoc_result": ["value"],
                               "result_of_record": ["outcome",
                                                    "statement"]},
            "dx1-correction-addendum": {
                "schema": None, "post_hoc_basis": None,
                "post_hoc_result": ["reasons", "value"]}}
    for iid, w in want.items():
        v = views[iid]
        if sorted(v) != sorted(w) or any(
                sorted(v[k]) != kids for k, kids in w.items() if kids):
            bad.append("%s: allowlisted view %s" % (iid, sorted(v)))
    # AC-3: a slot, restates or predicate reading any other pointer fails
    # the registry at load (resolution, flags[*].excerpts, records[*])
    muts = (
        ("resolution", "fa#/coverage/flagged_passes", "fa#/resolution"),
        ("excerpts", "fa#/coverage/flagged_passes",
         "fa#/flags/0/excerpts"),
        ("unique_excerpts", "fa#/coverage/flagged_passes",
         "fa#/flags/0/unique_excerpts"),
        ("records", "fr#/delegation", "fr#/records/0"),
        ("restates", "fa#/analyst", "fa#/resolution"),
        ("predicate", '"eq": ["fr#/coverage/cleared"',
         '"eq": ["fr#/records/0/text"'),
        # R9.17: the correction records' other members
        ("fold_output", "add#/post_hoc_result/value",
         "add#/post_hoc_result/fold_output"),
        ("archive", "corr#/post_hoc_result/value",
         "corr#/pins/harvest/archive"),
        ("corrections", "corr#/post_hoc_result/value", "corr#/corrections"))
    n = len(muts)
    for name, old, new in muts:
        d = json.loads(json.dumps(REG.doc).replace(old, new, 1))
        if json.dumps(d) == json.dumps(REG.doc):
            bad.append("allowlist mutation %s found no target" % name)
        try:
            S.load(ROOT, registry_doc=d)
            bad.append("allowlist mutation %s loaded" % name)
        except Refusal as e:
            if "pointer allowlist" not in e.reason:
                bad.append("allowlist mutation %s: %s" % (name, e.reason))
    # the registry refuses a 'wants' role its block does not declare
    # optional, and a 'supersedes' outside the template's alternatives
    for name, edit in (
            ("optional undeclared", lambda d: [b.pop("optional") for b in
                                               d["blocks"]
                                               if b["id"] == "p2-fp"]),
            ("supersedes elsewhere", lambda d: [b.update(details=[
                ["cmp.detail.intervals@1"], ["cmp.detail.cost@1",
                                             "cmp.detail.integrity@1"],
                ["cmp.detail.integrity@2"]]) for b in d["blocks"]
                if b["id"] == "p2-fp"])):
        d = copy.deepcopy(REG.doc)
        edit(d)
        n += 1
        try:
            S.load(ROOT, registry_doc=d)
            bad.append("registry mutation %s loaded" % name)
        except Refusal:
            pass
    # one optional input alone leaves @1 in place
    one = {k: v for k, v in OV.items() if k != "p2-w4-flagged-review"}
    if not any(s.tpl == "cmp.detail.integrity@1"
               for s in S.render_block(REG, "p2-fp", one, RECORDS)):
        bad.append("integrity@2 rendered without both of its inputs")
    if bad:
        fail("r97", "; ".join(bad))
    else:
        ok("r97", "allowlisted views; %d pointer and block mutations "
           "refused at load; integrity@2 only with both of its inputs" % n)


# the members the site may read of each correction record (contract 411a
# rule 6), stated here so a widened reader or allowlist fails
RULE6 = {"hh-gap-dx-correction/1": (unitdata.CORR_READ, [
            "/label_text", "/post_hoc_result/value",
            "/result_of_record/outcome", "/result_of_record/statement"]),
         "hh-gap-dx-correction-addendum/1": (unitdata.ADD_READ, [
             "/post_hoc_basis", "/post_hoc_result/reasons",
             "/post_hoc_result/value"])}


def leg_correction():
    """R9.17 (contract 411a rules 1–8; REQ-LA-227, RI-01): the
    post hoc correction beside the frozen GAP-DX1 result."""
    bad = []
    corr, add = (committed(OV[i].path) for i in (
        "dx1-correction", "dx1-correction-addendum"))

    def fake(schema, doc, path, val):
        d = copy.deepcopy(doc)
        *up, last = path.split("/")
        node = d
        for k in up:
            node = node[k]
        node[last] = val
        return Fake("fake", d, schema)

    def fcorr(path, val):
        return fake("hh-gap-dx-correction/1", corr, path, val)

    def fadd(path, val):
        return fake("hh-gap-dx-correction-addendum/1", add, path, val)

    def refuses(what, reason, fn, *a, **k):
        try:
            fn(*a, **k)
            bad.append("%s did not refuse" % what)
        except Refusal as e:
            if reason not in e.reason:
                bad.append("%s: refused as %r" % (what, e.reason))

    # rule 6: one member list per schema, the readers' and the registry's
    for schema, (reader, want) in RULE6.items():
        if sorted(reader.values()) != want or sorted(
                REG.doc["pointer_allowlist"][schema]) != want:
            bad.append("%s: read outside its rule-6 members" % schema)
    # rule 3: a dropped label or a confirmatory class fails at load
    for what, reason, edit in (
            ("the addendum's label dropped", "restates 'post hoc' not in",
             lambda t: t.update(string=t["string"].replace(
                 "a post hoc result", "a result"))),
            ("the post_hoc_basis binding dropped", "addendum's post hoc",
             lambda t: t.update(restates=[
                 r for r in t["restates"] if r != {
                     "phrase": "post hoc", "ptr": "add#/post_hoc_basis"}])),
            ("the correction's label_text dropped", "(label_text) is not",
             lambda t: (t.update(string=t["string"].replace(
                 " labelled “{lbl}”", "")), t["slots"].pop("lbl"))),
            ("class confirmatory", "never confirmatory",
             lambda t: t["class"].update(E="confirmatory"))):
        d = copy.deepcopy(REG.doc)
        edit([t for t in d["templates"] if t["id"] == "dx.correction@1"][0])
        refuses(what, reason, S.load, ROOT, registry_doc=d)
    # rules 1 and 7: the frozen headline is unmoved, and the correction is
    # there only with both records
    got, frozen = unitdata.diagnostic(OV), unitdata.diagnostic(INPUTS)
    c = got.pop("correction", None)
    if got != frozen or frozen["headline"]["value"]["tpl"] != \
            "dx.inconclusive@1":
        bad.append("the result of record moved")
    for gone in ("dx1-correction", "dx1-correction-addendum"):
        if "correction" in unitdata.diagnostic(
                {k: v for k, v in OV.items() if k != gone}):
            bad.append("the correction renders without %s" % gone)
    # rules 2–5: the records' words, no numeral, no banned phrase
    txt = c["sentence"]["value"]["text"] if c else ""
    for frag in (corr["label_text"], "stays the result of record",
                 " as %s, a post hoc result;" % add["post_hoc_result"][
                     "value"],
                 "was refused and gives no result (%s)" % corr[
                     "post_hoc_result"]["value"]):
        if frag not in txt:
            bad.append("the sentence lacks %r" % frag)
    if re.search(r"[0-9]", txt) or S.banned_errors(REG, txt, True):
        bad.append("a numeral or a banned phrase: %r" % txt)
    if not c or c["basis"]["text"] != add["post_hoc_basis"]:
        bad.append("the basis note is not the addendum's, verbatim")
    # rule 5: a typed value renders verbatim with no number; rule 2:
    # reasons render with the value
    for v in ("n/a{no_fold}", "not_computed{fold_refused}"):
        t = correction_text(add=fadd("post_hoc_result/value", v))
        if " as %s, a post hoc result;" % v not in t or \
                re.search(r"[0-9]", t):
            bad.append("typed value %s: %r" % (v, t))
    t = correction_text(add=fadd("post_hoc_result/reasons",
                                 ["one reason", "another"]))
    if "a post hoc result (one reason and another);" not in t:
        bad.append("reasons: %r" % t)
    # rule 8: a correction of another outcome is refused, and says why
    refuses("a correction of another outcome",
            "corrects a result of record 'separated', not this results "
            "record's outcome 'inconclusive{unresolved_cell}'",
            unitdata.diagnostic, dict(OV, **{"dx1-correction": fcorr(
                "result_of_record/outcome", "separated")}))
    # the readers refuse a record of another shape or without its label
    for what, reason, fn, rec in (
            ("reasons not a list", "not a list of strings",
             unitdata.read_addendum, fadd("post_hoc_result/reasons", "x")),
            ("value not a string", "not a string",
             unitdata.read_addendum, fadd("post_hoc_result/value", 1)),
            ("basis without its label", "does not say post hoc",
             unitdata.read_addendum, fadd("post_hoc_basis", "x")),
            ("label without its label", "does not say post hoc",
             unitdata.read_correction, fcorr("label_text", "x")),
            ("another schema", "not hh-gap-dx-correction/1",
             unitdata.read_correction, OV["dx1-correction-addendum"])):
        refuses(what, reason, fn, rec)
    if bad:
        fail("correction", "; ".join(bad))
    else:
        ok("correction", "post hoc and beside the unmoved result of record, "
           "from rule 6's members only; dropped labels, another outcome "
           "and malformed records refused")


def main():
    leg_schema()
    leg_lint()
    leg_phrases()
    leg_lattice()
    leg_absence()
    leg_export()
    # one of the two states is the committed tree's own, at every commit
    for j, state in enumerate((packets.PRE_LANDING, packets.LANDED)):
        cfg = packets.state_config(COMMITTED, [OVERLAY_R9], j)
        if packets.overlay_state(cfg, OVERLAY_R9) != state:
            fail("states", "state %d is not %s" % (j, state))
        use(cfg, " · R9 %s" % state)
        leg_goldens()
        leg_packets()
        leg_unpinned()
        leg_sitedata()
        leg_shorts()
        leg_r97()
        leg_correction()
    print("test_sentences: %s" % ("FAIL" if fails else "OK"))
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
