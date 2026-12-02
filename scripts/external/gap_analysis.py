#!/usr/bin/env python3
"""gap_analysis.py — the hh-gap-analysis/1 producer (R8.16; launch spec
§2.3, REQ-LA-202…215, REQ-LB-306/341; note 45 F2–F11 stage G).

A deterministic, $0 decomposition of the HH–HF differences on the matched
tasks from committed inputs only, each pinned by sha256: every share is
descriptive; not causal. HF figures come only from hh-external-reference/1
and retained evidence only from hh-gap-extract/1. A measure the extract
could not pin stays typed unavailable — nothing is imputed.

  gap_analysis.py --emit | --check

Exit 0 clean, 1 drift, 2 refusal.
"""
import argparse
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extlib as X  # noqa: E402
from extlib import Refusal, records  # noqa: E402

NAME = "gap_analysis"
PRODUCER = "scripts/external/gap_analysis.py"
R = X.REPORTS
OUT = R + "2026-12-02-gap-analysis.json"
RECORDED_AT = "2026-12-02"  # date -u at authoring (R8.16); never re-read
EXT, EXTRACT = R + "2026-12-02-hf-external-reference.json", \
    R + "2026-12-02-gap-extract.json"
P2, R5C = R + "2026-11-20-fp-w4x-results-p2-fp-frozen.json", \
    R + "2026-11-28-fp-p4c-window-r5c.json"
W4O, W4XO = R + "2026-11-19-fp-w4-outcomes.json", \
    R + "2026-11-20-fp-w4x-outcomes.json"
COMPLETION = R + "2026-11-28-fp-p4c-confirmation-completion.json"
PREREG, P2PRE = R + "2026-11-24-fp-p4c-prereg.json", \
    R + "2026-11-10-fp-prereg.json"
R4, G39 = R + "2026-11-26-fp-p4c-window-r4.json", \
    R + "2026-11-28-fp-p4c-completion-authorization.json"
EPOCH5 = R + "2026-11-16-fp-egress-allowlist-freeze-epoch-5.json"
DRIVER = "scripts/gce-backend/p4c-main-driver.py"
R75 = "docs/build/runs/R7.5.md"
NOTES = R + "2026-11-30-launch-record-corrections.md"
PINS = {
    P2: "1b011728dc7954a4a104a19e7a504dccb57ee2f6c28466258b1273e8f54c4eb3",
    W4O: "55e5fa6eb8f940bc7afffe9651364ca584ec8116b2316c95d128ce2097ab982f",
    W4XO: "5a05748a6e100a7ae1c1d7c66e170491097e31809fb3b474dd106121da2bfc91",
    R5C: "e071c7b226bafddf96ff263459285fc25c3d8786060feb8b3c67d051dfbefb36",
    COMPLETION: "5eb05b37abe1c1d72d04dc70b0477bb6911c12a3331c8be51391dc3335"
                "e7bf9f",
    PREREG: "1d55d48a803c00848c9306c8d2bec4552f98031e52ec80eafa3d8c47ae7e72"
            "2d",
    P2PRE: "2e36bf81d3af55491af00608c63bedf3ed035e0193cc0ce4cd0f3b609e450201",
    EPOCH5: "a73b81af88c9102ae12b1e85acc063c20e1b88373cb02f1caf8c2be1212512"
            "c7",
    DRIVER: "8c4b6030957cc974a9680ae2d540eeff40523d97f2ded9961f7b5f26c3a2ba"
            "2f",
    NOTES: "29bb19e484610e32ab8947499864cf3330b526b288b79c540fdc4d90398a1095",
    R4: "5d1fc5c001287e9792752f25ba833a22cfd4ca4596a9e3ba76d12182c9ace497",
    G39: "87e61b3d9ca69503d57699feaf53a0e06a470dca9ddaddc8979ca9a90aa3ac78",
    R + "2026-11-19-fp-w4-window.json":
    "4f26fed3fde78a524bf86b5f821c74538877db0b89704d5eea8d5d0ccf954128",
    R + "2026-11-20-fp-w4x-window.json":
    "afcfb7de7eae0982799f3f9425814850efa3c3a8a85907098ade59738e1f6078",
}
PAIRS = [  # (id, set, window, HH arm, HF harness, HF effort)
    ("mini-swe-agent vs HF mini-swe-agent high", "P2-10", "w4",
     "mini-swe-agent", "mini-swe-agent", "high"),
    ("pi vs HF pi high", "P2-10", "w4x", "pi", "pi", "high"),
    ("claude-code vs HF claude-code high", "P2-10", "w4x", "claude-code",
     "claude-code", "high"),
    ("baseline vs HF mini-swe-agent high", "P4-C-37", "p4c-r5c", "baseline",
     "mini-swe-agent", "high"),
    ("V1 vs HF mini-swe-agent low", "P4-C-37", "p4c-r5c", "V1",
     "mini-swe-agent", "low")]
DRAWS = {"P2-10": 10000, "P4-C-37": 4000}
INTERNAL_SHARE, INTERNAL_TASKS, TASK_FLAG = 90, 5, 3
NO_PIN = "unavailable{manifest_entry_absent}"
# R7.5's seven window-1 coordinator SIGTERMs (the driver had no deadline
# fence yet); every other rc −15 slot is the driver's slot-deadline fence
COORDINATOR = ("baseline-gpt2-codegolf-r1", "V1-kv-store-grpc-r1",
               "V1-merge-diff-arc-agi-task-r1",
               "baseline-configure-git-webserver-r2",
               "baseline-headless-terminal-r2", "V1-git-multibranch-r2",
               "baseline-kv-store-grpc-r2")
SLOT_DEADLINE_MS = 3738000
F3 = ("no-network posture: PARTIALLY VERIFIED (note 45 F3) — the helper's "
      "code default is no network and the observed tool outputs fail name "
      "resolution; the P4-C helper argv was not read")


def load(inp):
    """Every input, each refused when its sha256 differs from its pin."""
    for path, sha in PINS.items():
        inp.read(path, sha)
    docs = {p: inp.doc(p) for p in PINS if p.endswith(".json")}
    docs[EXT] = inp.doc(EXT)
    docs[EXTRACT] = inp.doc(EXTRACT, None, "operator-archive")
    for p in (EXT, EXTRACT):
        records.check(docs[p], p)
    if "default=%d" % (SLOT_DEADLINE_MS // 1000) not in inp.read(
            DRIVER).decode():
        raise Refusal("refused{driver_slot_deadline_changed}")
    r75 = " ".join(inp.read(R75, append_only=True).decode().split())
    for s in COORDINATOR:
        if "`%s`" % s not in r75:
            raise Refusal("refused{coordinator_slot_not_in_record:%s}" % s)
    if "### N-5 " not in inp.read(NOTES).decode():
        raise Refusal("refused{dated_note_missing:N-5}")
    return docs


def hh_outcomes(docs):
    """{(window, arm, task): [pass, …]} from the committed outcomes."""
    out = {}
    for window, path, key in (("w4", W4O, None), ("w4x", W4XO, "w4x")):
        for r in docs[path]["slots"].values():
            if (window, r["arm"]) in {(p[2], p[3]) for p in PAIRS} and r.get(
                    "window") == key:
                if not isinstance(r["pass"], bool):
                    raise Refusal("refused{unscored_slot:%s}" % r["slot_id"])
                out.setdefault((window, r["arm"], r["task"]), []).append(
                    r["pass"])
    for r in docs[R5C]["slot_results"].values():
        out.setdefault(("p4c-r5c", r["arm"], r["task"]), []).append(
            r["verifier"]["reward_file"] == "1")
    return out


def internal_hosts(slots):
    """REQ-LA-205: per arm, the hosts denied in ≥ 90 % of its slots across
    ≥ 5 tasks."""
    hits, out = [], {}
    for arm in sorted({s["arm"] for s in slots}):
        mine = [s for s in slots if s["arm"] == arm]
        seen = {}
        for s in mine:
            for h in s["egress"]["agent_phase_denied_hosts"]:
                seen.setdefault(h["host"], []).append(s["task"])
        for host in sorted(seen):
            n, tasks = len(seen[host]), len(set(seen[host]))
            if n * 100 >= INTERNAL_SHARE * len(mine) and \
                    tasks >= INTERNAL_TASKS:
                hits.append({"arm": arm, "host": host, "slots": n,
                             "of": len(mine), "tasks": tasks})
                out.setdefault(arm, set()).add(host)
    return hits, out


def two_stage(rows, seed, draws):
    """Two-stage bootstrap of the HF − HH equal-task difference: resample
    tasks, then each side's attempts from its own pass share (note 45 F7)."""
    rng, n = random.Random(seed), len(rows)
    den = math.lcm(*(v for r in rows for v in (r[1], r[3])))
    out = []
    for _ in range(draws):
        tot = 0
        for _ in range(n):
            k, m, hk, hm = rows[rng.randrange(n)]
            tot += sum(rng.randrange(hm) < hk for _ in range(hm)) * (
                den // hm) - sum(rng.randrange(m) < k
                                 for _ in range(m)) * (den // m)
        out.append(tot)
    return dict(X.ci95(out, den * n), kind="two_stage_bootstrap",
                level_ppm=950000, draws=draws, seed=seed,
                quantile_rule=X.QUANTILE_RULE)


class Analysis(object):
    def __init__(self, docs):
        self.docs = docs
        self.slots = docs[EXTRACT]["slots"]
        p2 = [s for s in self.slots if s["window"] != "p4c-r5c"]
        self.hits, self.internal = internal_hosts(p2)
        self.out = hh_outcomes(docs)
        self.rows, self.by = [], {}
        for p in PAIRS:
            self.by[p[0]] = self.pair(p)
            self.rows += self.by[p[0]]
        self.cross_check()

    def cell(self, h, e, set_id):
        c = [c for c in self.docs[EXT]["cells"]
             if (c["harness"], c["effort"]) == (h, e)][0]
        return c, [s for s in c["sets"] if s["set"] == set_id][0]

    def hh(self, window, arm, task):
        ps = self.out[window, arm, task]
        mine = [s for s in self.slots if (s["window"], s["arm"], s["task"])
                == (window, arm, task)]
        if len(mine) != len(ps):
            raise Refusal("refused{slot_unmatched:%s/%s}" % (arm, task))
        if window == "p4c-r5c":
            pinned = [s["net_failure"] for s in mine
                      if isinstance(s["net_failure"], dict)]
            stop = [s["slot_id"][4:] in COORDINATOR for s in mine
                    if s["agent_end_cause"] == "drive_rc{-15}"]
            return {"k": sum(ps), "n": len(ps),
                    "timeouts": {"coordinator_stops": sum(stop),
                                 "slot_deadline_stops": len(stop)
                                 - sum(stop)},
                    "deny_slots": "not_applicable{no_mediator}",
                    "net_failure_slots": {
                        "matched": sum(x["matched"] for x in pinned),
                        "pinned": len(pinned), "of": len(ps)},
                    "crash_slots": "unavailable{no_agent_stderr}"}
        skip = self.internal.get(arm, set())
        return {"k": sum(ps), "n": len(ps),
                "timeouts": sum(s["agent_end_cause"] == "agent_timeout"
                                for s in mine),
                "deny_slots": sum(any(
                    h["host"] not in skip for h in
                    s["egress"]["agent_phase_denied_hosts"]) for s in mine),
                "net_failure_slots": "not_applicable{mediated_cell}",
                "crash_slots": sum(isinstance(s["crash"], dict)
                                   and s["crash"]["marker_matched"]
                                   for s in mine)}

    def pair(self, p):
        pid, set_id, window, arm, hf, eff = p
        per = {r["task"]: r for r in self.cell(hf, eff, set_id)[1][
            "per_task"]}
        rows = []
        for t in sorted(per):
            hh, r = self.hh(window, arm, t), per[t]
            num = r["passes"] * hh["n"] - hh["k"] * r["scored"]
            den = r["scored"] * hh["n"]
            rows.append({
                "set": set_id, "pair": pid, "task": t, "hh": hh,
                "hf": {"k": r["passes"], "scored": r["scored"],
                       "infra_excluded": r["infra_excluded"],
                       "agent_limit_hits": r["agent_limit_hits"]},
                "diff_ppm": X.ppm(num, den),
                "contribution_ppm": X.ppm(num, den * len(per))})
        return rows

    def cross_check(self):
        """The joined counts reproduce the published HH rates."""
        want = {h: v["theta"]["ppm"] for h, v in self.docs[P2][
            "harnesses"].items()}
        for a in self.docs[COMPLETION]["estimand"]["arms"]:
            want[a["arm"]] = a["theta_ppm"]
        for p in PAIRS:
            rows = self.by[p[0]]
            got = X.ppm(sum(r["hh"]["k"] for r in rows), sum(
                r["hh"]["n"] for r in rows))
            if got != want[p[3]]:
                raise Refusal("refused{hh_rate_mismatch:%s}" % p[3])

    def gap(self, pid, drop=(), tag=""):
        rows = [r for r in self.by[pid] if r["task"] not in drop]
        set_id = rows[0]["set"]
        num = [(r["hh"]["k"], r["hh"]["n"], r["hf"]["k"], r["hf"]["scored"])
               for r in rows]
        total = sum(r["diff_ppm"] for r in rows) if drop else sum(
            r["contribution_ppm"] for r in rows)
        return {"set": set_id, "pair": pid,
                "gap_ppm": X.ppm(total, 1000000 * len(rows)) if drop
                else total,
                "interval": two_stage(num, "hh-gap:%s:%s%s" % (
                    set_id, pid.split(" vs ")[0], tag), DRAWS[set_id])}

    def denied(self, pid):
        return [r["task"] for r in self.by[pid]
                if r["hh"]["deny_slots"] >= TASK_FLAG]

    def share(self, pid, tasks):
        return sum(r["contribution_ppm"] for r in self.by[pid]
                   if r["task"] in tasks)


def covers(iv):
    if 0 in (iv["lo_ppm"], iv["hi_ppm"]):
        return "boundary (an endpoint is 0)"
    return "yes" if iv["lo_ppm"] < 0 < iv["hi_ppm"] else "no"


def m(name, derivation, **kw):
    return dict(kw, name=name, derivation=derivation)


def timeouts(an, p):
    """Both sides' limit hits with the measurement difference named."""
    pid, set_id, window, arm, hf, eff = p
    st = an.cell(hf, eff, set_id)[1]
    out = {"set": set_id, "pair": pid, "hf": {
        "limit_hits": st["agent_limit_hits"], "scored": st["scored"],
        "passes_at_limit": st["agent_limit_passes"]},
        "measurement_difference": "HH counts the runner's agent end cause "
        "(agent_timeout at the task-declared 900 s); HF counts scored trials "
        "with agent_s >= 895, a lower bound on 900 s limits"}
    if window == "p4c-r5c":
        ts = [r["hh"]["timeouts"] for r in an.by[pid]]
        out["hh"] = [{"end_cause": k, "slots": sum(t[k] for t in ts)}
                     for k in ("slot_deadline_stops", "coordinator_stops")]
        out["measurement_difference"] = (
            "HH counts drives stopped at the window's 3738 s slot deadline, "
            "or by a recorded coordinator SIGTERM; the declared 900 s agent "
            "limit was not applied. HF counts scored trials with agent_s >= "
            "895")
        return out
    ends = {}
    for s in an.slots:
        if (s["window"], s["arm"]) == (window, arm):
            won = an.docs[W4O if window == "w4" else W4XO]["slots"][
                ("" if window == "w4" else "w4x:") + s["slot_id"]]["pass"]
            e = ends.setdefault(s["agent_end_cause"], [0, 0])
            e[0] += 1
            e[1] += won
    out["hh"] = [{"end_cause": k, "slots": v[0], "passes": v[1]}
                 for k, v in sorted(ends.items())]
    return out


def causes(an, gaps):
    docs, r5c = an.docs, an.docs[R5C]["slot_results"]
    p2 = [p for p in PAIRS if p[1] == "P2-10"]
    p4 = [p for p in PAIRS if p[1] == "P4-C-37"]
    gap_of = {g["pair"]: g for g in gaps}
    pinned = [s for s in an.slots if isinstance(s["net_failure"], dict)]
    neg = [r for r in r5c.values() if r["rc"] == -15]
    coord = [r for r in neg if r["slot_id"][4:] in COORDINATOR]
    fence = [r for r in neg if r["slot_id"][4:] not in COORDINATOR]
    if any(r["wall_ms"] < SLOT_DEADLINE_MS for r in fence) or any(
            r["verifier"]["returncode"] != 0 for r in neg):
        raise Refusal("refused{rc_minus_15_census}")
    arms = {a["arm"]: a for a in docs[EXTRACT]["arms"]}
    med_hf = {h: an.cell(h, "high", "P2-10")[0]["trial_medians"]
              for h in ("mini-swe-agent", "pi", "claude-code")}

    def c(cid, rank, caption, scope, ev, status, can, cannot, settle,
          measures, residual="not_defined"):
        token = {"candidate": "candidate{%s}" % ev,
                 "ruled out": "ruled_out{record_level}",
                 "external": "external{hf_corrections}"}[status]
        return {"id": cid, "rank": rank, "caption": caption, "scope": scope,
                "evidence_class": ev, "status_class": status,
                "status_token": token, "can_establish": can,
                "cannot_establish": cannot, "settling_experiment": settle,
                "measures": measures, "residual_gap": residual}

    oom = [r for r in an.by[p2[1][0]] if r["hh"]["crash_slots"]]
    return [
        c("agent_network_restriction", 1, "Agent-phase network restriction",
          "P2 (allowlist) and P4-C (no network)", "mechanism_observed",
          "candidate", "which hosts were refused, on which P2 tasks and "
          "slots; in P4-C, that the verifier ran on a bridge network and "
          "which pinned stores match the network-failure pattern. " + F3,
          "that success would follow with network; any P4-C share or "
          "residual (220 of 370 slot stores have no committed manifest "
          "entry)", "GAP-DX1 (open versus allowlisted agent network, "
          "original mini-swe-agent)",
          [m("egress share: %s" % p[0], "sum of contribution_ppm over tasks "
             "with >= 3 of 5 task-network-denied slots, after the harness-"
             "internal rule", value_ppm=an.share(p[0], an.denied(p[0])),
             label="tasks: " + ", ".join(an.denied(p[0]))) for p in p2]
          + [m("network share: %s" % p[0], "tasks with >= 3 of 5 net-failure "
               "slots", state=NO_PIN, label="post_hoc{p4c_net_failure_flag}; "
               "outcome-correlated; never an effect") for p in p4]
          + [m("P4-C pinned stores matching net-failure/1", "extract slots "
               "with a pinned store", count=sum(
                   s["net_failure"]["matched"] for s in pinned),
               of=len(pinned), label="post_hoc{p4c_net_failure_flag}; "
               "outcome-correlated; pinned stores only"),
             m("P4-C verifiers on a bridge network", "r5c verifier.verify_"
               "egress", count=sum(r["verifier"]["verify_egress"] == "bridge"
                                   for r in r5c.values()), of=len(r5c))],
          [dict(an.gap(p[0], an.denied(p[0]), ":without-denied"),
                label="descriptive; gap over the tasks outside the flag, "
                      "never an effect") for p in p2]
          + [{"pair": p[0], "state": NO_PIN,
              "label": "post_hoc{p4c_net_failure_flag}; outcome-correlated; "
                       "residual not computed"} for p in p4]),
        c("harness_crash_scored_fail", 2, "Harness process crash (Node heap "
          "out of memory) scored as a fail", "P2 Pi, write-compressor",
          "mechanism_observed", "candidate", "the exit-134 aborts, their V8 "
          "marker and that they were graded as fails", "whether Pi 1.2.0 or "
          "a larger heap would pass; the experiments-spec §6.8 "
          "classification intent (dated note N-2, no re-fold)",
          "a later-pass hosting fix (not launch)",
          [m("crash share: %s" % p2[1][0], "sum of contribution_ppm over "
             "tasks with crash slots", value_ppm=sum(
                 r["contribution_ppm"] for r in oom), label="tasks: "
             + ", ".join(r["task"] for r in oom)),
           m("crash slots", "extract crash marker v8-heap-oom/1", count=sum(
               r["hh"]["crash_slots"] for r in oom), of=sum(
                   r["hh"]["n"] for r in oom))]),
        c("small_sample_uncertainty", 3, "Small-sample uncertainty", "P2",
          "computation", "candidate", "the interval width at ten tasks with "
          "3 HF and 5 HH attempts", "the level of either side",
          "more tasks (not launch)",
          [m("interval covers 0: %s" % p[0], "two-stage bootstrap",
             state=covers(gap_of[p[0]]["interval"])) for p in p2]),
        c("agent_time_limit", 4, "Reaching the agent time limit "
          "more often", "P2", "association", "candidate", "counts per arm "
          "and task on both sides; recorded per-call model latency and zero "
          "queue wait", "why HH cells reach the limit more often (cell CPU, "
          "agent loops)", "a $0 trajectory timing split; a later-pass "
          "concurrency arm",
          [m("overfull-hbox contribution: %s" % p2[0][0], "contribution_ppm",
             value_ppm=an.share(p2[0][0], ["overfull-hbox"]))]
          + [m("HH per-call latency median, %s (ms)" % a, "extract arms; "
               "proxy-measured end to end", count=arms[a]["latency_ms_median"
                                                          ]) for a in arms]
          + [m("HF model time per call median, %s high (ms)" % h,
               "hh-external-reference/1 trial_medians; HF's own meter",
               count=med_hf[h]["model_ms_per_call"]) for h in med_hf]),
        c("hh_native_port", 5, "HH-native port", "P4-C", "facts_only",
          "candidate", "that the P4-C arm is the HH-native port of "
          "mini-swe-agent", "parity with the original harness (P3 L2 "
          "unavailable) or a residual outside network tasks",
          "P3 L2 (later pass)",
          [m("residual outside network tasks: %s" % p[0], "requires the "
             "network flag", state=NO_PIN) for p in p4],
          [{"pair": p[0], "state": NO_PIN} for p in p4]),
        c("serving_route", 6, "Serving route (Ollama Cloud versus Z.ai via "
          "the HF router)", "all", "facts_only", "candidate", "P2: effort high "
          "applied on every recorded call; served model recorded only on "
          "metered calls; catalog identity reported, not fingerprinted",
          "served-weight identity, quantization or template effects",
          "a provider-route arm (out of scope, Q-L58)",
          [m("calls with effort high applied, %s" % a, "extract arms",
             count=sum(x["calls"] for x in arms[a]["effort_applied"]
                       if x["value"] == "high"), of=arms[a]["n"],
             label="set via " + arms[a]["effort_set_via"][0]["value"])
           for a in arms]
          + [m("mini-swe-agent completion tokens per call, twice the median",
               "extract arms", count=arms["mini-swe-agent"][
                   "completion_tokens_per_call_median_x2"])]),
        c("harness_version", 7, "A harness-version difference", "P2 Pi and Claude Code",
          "facts_only", "candidate", "the versions (Pi 0.52.3 and 1.2.0; "
          "Claude Code 2.1.50 and 2.1.300; mini-swe-agent 2.4.6 on both)",
          "their effect", "a version arm (later pass)", []),
        c("verifier_timeouts", "unranked", "Verifier timeouts and verifier "
          "deadlines", "all", "ruled_out", "ruled out", "verdict "
          "availability: P2 graded on one verify attempt with no verify-"
          "phase denial; P4-C verifiers returned 0 under task-declared "
          "deadlines", "the P2 verifier deadline value (not recorded)",
          "none needed",
          [m("P2 slots graded on one verify attempt", "extract verify_"
             "attempts", count=sum(s["verify_attempts"] == 1
                                   for s in an.slots), of=150),
           m("P2 slots with a verify-phase denial", "extract egress",
             count=sum(bool(s["egress"]["verify_phase_denied_hosts"])
                       for s in an.slots if isinstance(s["egress"], dict)),
             of=150),
           m("P4-C verifiers with return code 0 and a task_toml deadline",
             "r5c verifier", count=sum(
                 r["verifier"]["returncode"] == 0 and
                 r["verifier"]["deadline_source"] == "task_toml"
                 for r in r5c.values()), of=len(r5c)),
           m("P4-C rc -15 slots: the native drive stopped at the window's "
             "3738 s slot deadline, the workspace still graded", "r5c rc and "
             "wall_ms; p4c-main-driver.py fence", count=len(fence),
             of=len(neg)),
           m("P4-C rc -15 slots: the native drive stopped by a recorded "
             "coordinator SIGTERM in window 1, the workspace still graded",
             "runs/R7.5.md", count=len(coord), of=len(neg))]),
        c("attempt_counts", "unranked", "Attempt counts (5 versus 3)", "all",
          "ruled_out", "ruled out", "that the equal-task mean has the same "
          "expectation for any attempt count; only its variance changes",
          "a level difference", "none", []),
        c("hf_side_corrections", "unranked", "HF-side corrections (late "
          "agents, context limits)", "HF", "facts_only", "external",
          "HF's own statements (note 44 F5, F14)", "per-trial settings on "
          "re-run trials; the direction is unknown", "none (external)", []),
    ]


def build(inp):
    docs = load(inp)
    an = Analysis(docs)
    gaps = [an.gap(p[0]) for p in PAIRS]
    drawn = sorted({r["task"] for r in an.by[PAIRS[0][0]]})
    arms = docs[EXTRACT]["arms"]
    return {
        "schema": records.GAP_ANALYSIS_SCHEMA, "recorded_at": RECORDED_AT,
        "ticket": "361_R8.16", "label": records.GAP_LABELS[0],
        "labels": list(records.GAP_LABELS),
        "sets": [{"id": s, "pairs": [p[0] for p in PAIRS if p[1] == s],
                  "tasks": sorted({r["task"] for r in an.rows
                                   if r["set"] == s})}
                 for s in ("P2-10", "P4-C-37")],
        "per_task": an.rows, "gap": gaps, "causes": causes(an, gaps),
        "time_limits": [timeouts(an, p) for p in PAIRS],
        "classification_rules": {
            "harness_internal_deny": "a host denied in >= 90 % of an arm's "
            "slots across >= 5 tasks", "harness_internal_hits": an.hits,
            "task_network_flag": ">= 3 of 5 slots in the arm"},
        "absences": [
            {"id": "not_recorded{p2_verifier_deadline}", "facts":
             "P2 slot records carry no verifier deadline field"},
            {"id": "unmetered{pi,claude-code:tokens}", "facts":
             "streaming responses carried no usage; never counted as zero"},
            {"id": "untested{serving_route}", "facts":
             "P2: effort applied on every recorded call; served model recorded "
             "only on metered calls (%s); catalog identity reported, not "
             "fingerprinted" % ", ".join(
                 a["arm"] for a in arms if isinstance(a["served_model"],
                                                      list))},
            {"id": "untested{harness_version}", "facts":
             "Pi 0.52.3 and 1.2.0, Claude Code 2.1.50 and 2.1.300 recorded; "
             "mini-swe-agent 2.4.6 is the only version-matched harness"},
            {"id": "external{hf_corrections}", "facts":
             "HF mixes original and re-run trials under changed settings; "
             "direction unknown"},
            {"id": "post_hoc{p4c_net_failure_flag}", "facts":
             "outcome-correlated (failing agents probe the network more); "
             "evaluated on pinned stores only; the share and residual are "
             + NO_PIN}],
        "disclosures": [
            {"id": "N-5", "source": NOTES, "executed_tasks": drawn, "text":
             "Drawn versus frozen: P2 and W4 ran the R6.33 walk's ten drawn "
             "tasks (including build-cython-ext), not the ten Wcs1-frozen "
             "members (pypi-server admitted). Operator ruling 2026-11-30: "
             "disclose, no re-fold; published P2 numbers stand."},
            {"id": "N-2", "source": NOTES, "text":
             "Pi caveat: five write-compressor slots ended with exit 134 "
             "after a Node heap out-of-memory abort and were graded as "
             "fails; under experiments-spec §6.8 they would read "
             "infrastructure_failure. No re-fold (Q-L56)."},
            {"id": "rc-15", "source": R75, "text":
             "The P4-C rc -15 census is not one mechanism: most slots are "
             "the driver's 3738 s slot-deadline fence; the window-1 slots "
             "were coordinator SIGTERMs recorded in runs/R7.5.md before the "
             "fence existed. In r5c all 21 were graded. The executed window "
             "(%s) had %d, of which two got no verdict (verifier_timeout); "
             "they and one rc 0 slot were re-executed under GATE-G39 (%s)."
             % (R4, sum(r["rc"] == -15 for r in docs[R4][
                 "slot_results"].values()), G39)},
            {"id": "operator-archive", "source": EXTRACT, "text":
             "P2 egress and timeout evidence is operator-archive-verified; "
             "the W4/W4x archive stays private (Q-L57)."}],
        "dated_notes": [{"at": RECORDED_AT, "text":
                         "Note 45 F7 gives Pi's gap interval as [+0.7, "
                         "+52.0] pp under another seed. Its script was not "
                         "retained; under this record's seed the lower "
                         "endpoint is 0, so whether Pi's interval covers 0 "
                         "is at the boundary and depends on the seed."},
                        {"at": RECORDED_AT, "text":
                         "Note 45 F1's \"lists every slot file\" holds for "
                         "148 P4-C slots only, so note 45 F3's network share "
                         "and residuals are not computed here. Operator "
                         "ruling relayed by the coordinator, 2026-12-02; "
                         "GATE DECISIONS rows pending."}],
        "producer": records.producer_ref(X.ROOT, PRODUCER),
        "inputs": inp.refs()}


def main(argv=None):
    ap = argparse.ArgumentParser(prog="gap_analysis.py")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--emit", action="store_true")
    g.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)

    def go():
        rec = build(X.Inputs(record=X.committed(OUT) if a.check else None))
        if a.check:
            return X.drift(NAME, OUT, rec)
        print("%s: wrote %s (sha256 %s)" % (NAME, OUT, X.emit(OUT, rec)))
        return 0
    return X.run(NAME, go)


if __name__ == "__main__":
    sys.exit(main())
