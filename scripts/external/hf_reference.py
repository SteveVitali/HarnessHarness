#!/usr/bin/env python3
"""hf_reference.py — the hh-external-reference/1 producer (R8.16; launch
spec §2.2, REQ-LA-101…109/111/114…116/214, REQ-LB-306/307/325,
REQ-LE-013; note 44).

The HF Harness Leaderboard, release v0.1.12, as a labelled external
reference: derived per-task counts, rates and intervals, pins and an
attribution sentence — never HF's CSV rows (Q-L29). Pins are content
hashes; unpinned bytes are refused, never computed on.

  hf_reference.py --ingest DIR      read the pinned files from DIR (scratch)
                                    and write the record (write-once)
  hf_reference.py --fetch DIR       download the pinned files into DIR (a
                                    scratch directory outside the repository)
  hf_reference.py --check-online    re-fetch, re-verify hashes and counts
  hf_reference.py --check-offline   CI: recompute every aggregate from the
                                    committed per-task counts, byte for byte

Exit 0 clean, 1 drift, 2 refusal, 3 unavailable{pinned_bytes_not_served}.
"""
import argparse
import csv
import json
import math
import statistics
import sys
import tempfile
import urllib.error
import urllib.request
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extlib as X  # noqa: E402
from extlib import Refusal, records  # noqa: E402

NAME = "hf_reference"
PRODUCER = "scripts/external/hf_reference.py"
OUT = X.REPORTS + "2026-12-02-hf-external-reference.json"
RECORDED_AT = "2026-12-02"  # date -u at authoring (R8.16); never re-read
BASE = ("https://huggingface.co/buckets/joelniklaus/harness-leaderboard/"
        "resolve/")
RELEASE = "0.1.12"
INDEX = {"url": BASE + "results/index.json", "bytes": 483155,
         "fetched_at": "2026-11-29T19:14:32Z",
         "sha256": "5242cc6fd92dbd3156ea3d0c232e91deab8df3c6bec4e11ba"
                   "11152432c80d2d2"}
HARNESSES = ("mini-swe-agent", "pi", "claude-code")
EFFORTS = ("high", "low")
DISPLAY = {"mini-swe-agent": "mini-swe-agent", "pi": "Pi",
           "claude-code": "Claude Code"}
HF_VERSION = {"mini-swe-agent": "2.4.6", "pi": "1.2.0",
              "claude-code": "2.1.300"}
# (sha256, bytes) of each pinned trials.csv and HF's published all-87 rate
# (note 44 F2/F4/F8; brief §5)
CELLS = {
    ("mini-swe-agent", "high"): (
        "e98689741f075417b0960762545a0162d402aabe67461c7e995c06cf6e8dfeaf",
        105497, "0.6705"),
    ("mini-swe-agent", "low"): (
        "f93f6fab8d8318eb4b42f2c1056cad36e84dbaada8eb446a632fe723daaed476",
        104950, "0.6398"),
    ("pi", "high"): (
        "256324b0986b455e07bbef1b398153270e55ea4a6b15a47d2e760c953c559a5e",
        117761, "0.7088"),
    ("pi", "low"): (
        "3d4c6117b43711f17fca8e3dbfe0352664f4803cb1d4a64906224a0f4b562ddb",
        111205, "0.6360"),
    ("claude-code", "high"): (
        "64456ca65350400db16c84fe9c8c2edc55ac71b279fb0a848d7c5ffecb211315",
        122156, "0.6513"),
    ("claude-code", "low"): (
        "b088bd32b6d27c84f9c317ccdc50a88c3501823df81d8a5ce2fac83b86d03e8f",
        116611, "0.6475"),
}
COLUMNS = ("model", "effort", "benchmark", "task", "verdict", "model_s",
           "agent_s", "output_tokens", "calls", "provider", "run_id",
           "harness_version")
NOTE44 = "docs/research/44_hf-board-reference.md"
NOTE45 = "docs/design/45_gap-diagnosis-design.md"
PREREG = X.REPORTS + "2026-11-24-fp-p4c-prereg.json"
PREREG_SHA = ("1d55d48a803c00848c9306c8d2bec4552f98031e52ec80eafa3d8c47"
              "ae7e722d")
W4 = X.REPORTS + "2026-11-19-fp-w4-window.json"
W4X = X.REPORTS + "2026-11-20-fp-w4x-window.json"
P2 = X.REPORTS + "2026-11-20-fp-w4x-results-p2-fp-frozen.json"
COMPLETION = X.REPORTS + "2026-11-28-fp-p4c-confirmation-completion.json"
SHA = {W4: "4f26fed3fde78a524bf86b5f821c74538877db0b89704d5eea8d5d0ccf954128",
       W4X: "afcfb7de7eae0982799f3f9425814850efa3c3a8a85907098ade59738e1f6078",
       P2: "1b011728dc7954a4a104a19e7a504dccb57ee2f6c28466258b1273e8f54c4eb3",
       COMPLETION: "5eb05b37abe1c1d72d04dc70b0477bb6911c12a3331c8be51391dc33"
                   "35e7bf9f"}
TALLY = ("passes", "scored", "infra_excluded", "agent_limit_hits",
         "agent_limit_passes", "output_tokens", "calls")
DRAWS = 10000
SEED = "hh-A2:hf-v0.1.12:task-bootstrap"
LIMIT_S = 895
MIXED = ("the cells mix original trials with re-run trials: 2026-10-18 runs "
         "plus November re-runs under changed settings (note 44 F5)")
EFFORT_FRAMING = ("Neither source separates low from high effort on these "
                  "tasks")
LABELS = [records.EXTERNAL_LABEL,
          "HF Harness Leaderboard v0.1.12 (2026-11-28), provider zai-org via "
          "the HF router, efforts low/high, open internet",
          "harness versions differ: Pi 1.2.0 vs HH 0.52.3; Claude Code "
          "2.1.300 vs HH 2.1.50; mini-swe-agent 2.4.6 on both",
          "P4-C's HH arm is the HH-native port of mini-swe-agent, not the "
          "original, and its agent had no network",
          "descriptive; no test between HH and HF", EFFORT_FRAMING]
NR = "not_recorded"
# note 44 F7 with C-23 / note 45 F3 and F6's corrections of the P4-C cells
METHOD = [
    ("task tree", "TB 2.1 d49e28f1 (87 tasks; the two QEMU tasks excluded)",
     "TB 2.1 12b75656, tree identical; 10 band-A held-out tasks",
     "same pin; 37 band-A held-out tasks (a superset of the P2 ten)", "F7"),
    ("attempts per task", "3 scored (infra retried until 3)",
     "5 replicate slots", "5 per arm (185 slots per arm)", "F7"),
    ("model and serving", "zai-org/GLM-5.3-Flash via the HF router, provider "
     "zai-org with a few novita trials per cell", "Ollama Cloud "
     "glm-5.3-flash (catalog identity reported, not fingerprinted)",
     "same Ollama route", "F7"),
    ("effort", "high and low cells; set by harness option and enforced on "
     "every call by an in-sandbox meter", "high, pinned at the HH proxy",
     "baseline high, V1 low, pinned at the HH proxy", "F7"),
    ("harness versions", "mini-swe-agent 2.4.6, Pi 1.2.0, Claude Code 2.1.300",
     "mini-swe-agent 2.4.6, Pi 0.52.3, Claude Code 2.1.50",
     "HH-native HIR port of mini-swe-agent (not the original harness)",
     "F6, F7"),
    ("Claude Code wire", "Anthropic Messages translated in-sandbox to Chat "
     "Completions on the router", "Anthropic messages through the HH proxy",
     "not_applicable{no_claude_code_arm}", "F7"),
    ("network", "open internet for agent and verifier",
     "allowlisted agent egress (package registries only)", "no network",
     "F7; note 45 F3 (PARTIALLY VERIFIED); C-23"),
    ("agent time limit", "benchmark-declared; before 2026-11-19 agents were "
     "not stopped at the limit (affected trials re-run)",
     "task-declared 900 s (band A); a timeout is budget_exhausted and the "
     "grade counts", "the window's 3738 s slot deadline, not the declared "
     "limit; the workspace is still graded", "F7; note 45 F5, F6"),
    ("verifier time limit", "benchmark-declared (no override)", NR,
     "task-declared (task_toml): 900 s for 35 tasks, 360 s overfull-hbox, "
     "1800 s query-optimize", "F7; note 45 F6"),
    ("context and reply limits", "original trials: Claude Code 200k context "
     "and 32k output, Pi 128k and 16,384, mini-swe-agent none; some trials "
     "re-run with the real window", NR, NR, "F5, F7"),
    ("sampling", "no temperature or top_p sent by the three", NR, NR, "F7"),
    ("infra handling", "retry until 3 scored; infra-excluded unscored; "
     "provider exhaustion counts as fail after 6 failures",
     "at most 2 retries per plan; an unresolved cell refuses inference",
     "same; the completion window resolved the last 3 cells (post-hoc, "
     "GATE-G39)", "F7"),
    ("integrity rule", "access to the answer is a fail; trajectories scanned "
     "and flagged passes read", "answer-scan/1; 101 of 101 flags "
     "cleared (mini-swe-agent 32, HUMAN-H19; Pi and Claude Code 69, "
     "HUMAN-H20; dated note N-4)", "answer-scan/1", "F7"),
    ("estimator and interval", "equal-task mean; Wilson cell interval; "
     "paired bootstrap (2,000 resamples) for board ties",
     "finite-manifest equal-task mean; credible interval; Holm",
     "same; Holm family P4-C1", "F4, F7"),
    ("concurrency", "up to 16 trials per provider; one sandbox per trial",
     "window concurrency 4; 3 concurrent upstream requests",
     "window concurrency 4", "F7; the windows' concurrency field"),
    ("execution environment", "HF Sandbox via Harbor",
     "HH cell (podman, hh-runner) on a cloud VM", "HH-native lane "
     "(hh-l1-drive, local container) on a cloud VM", "F7; "
     "p4c-main-driver.py"),
    ("run dates", "2026-10-18 plus re-runs 2026-11-09 to 2026-11-22",
     "2026-11-19 (mini-swe-agent), 2026-11-20 (Pi, Claude Code)",
     "2026-11-24 to 2026-11-26 plus the completion of 2026-11-28",
     "F7; the windows' started_at and ended_at"),
    ("cost basis", "metered tokens at the cheapest checked provider's list "
     "price", "Ollama billing, model spend only; Pi and Claude Code "
     "unmetered", "per-slot recorded model cost", "F7"),
]


def csv_path(h, e):
    return "results/%s/GLM-5.3-Flash_%s/terminal-bench-2.1/trials.csv" % (h,
                                                                          e)


# ── ingest (an agent act over the pinned bytes; scratch only) ─────────

def check_index(raw):
    """The pinned index or a typed refusal (REQ-LA-102)."""
    try:
        doc = json.loads(raw.decode("utf-8"))
        rel = doc["release"]
    except (ValueError, KeyError, TypeError):
        raise Refusal("refused{index_sha256_mismatch}")
    if rel != RELEASE:
        raise Refusal("refused{release_mismatch:%s}" % rel)
    if records.sha256_hex(raw) != INDEX["sha256"]:
        raise Refusal("refused{index_sha256_mismatch}")
    return doc


def check_file(h, e, raw, index=None):
    """A pinned trials.csv: the record's pin and, when the pinned index is
    at hand, the sha256 the index lists."""
    rel = csv_path(h, e)
    got = records.sha256_hex(raw)
    listed = got if index is None else (index.get("files", {}).get(rel)
                                        or {}).get("sha256")
    if got != CELLS[h, e][0] or got != listed:
        raise Refusal("refused{file_sha256_mismatch:%s}" % rel)


def _int(v):
    f = Fraction(v or "0")
    if f.denominator != 1:
        raise Refusal("refused{schema_drift:non_integer}")
    return int(f)


def _med(xs):
    """Median in thousandths (an integer), half-even."""
    return round(statistics.median(xs) * 1000)


def read_cell(h, e, raw):
    """One cell's ingest facts: per-task tallies over every task, the
    all-87 self-check, span, provider mix and trial medians."""
    rows = list(csv.DictReader(raw.decode("utf-8").splitlines()))
    if not rows or any(c not in rows[0] for c in COLUMNS):
        raise Refusal("refused{schema_drift:%s}" % csv_path(h, e))
    tasks, spans, prov, per_call = {}, [], {}, []
    for r in rows:
        if (r["model"], r["effort"], r["benchmark"]) != (
                "zai-org/GLM-5.3-Flash", e, "terminal-bench-2.1") \
                or r["harness_version"] not in (HF_VERSION[h], ""):
            raise Refusal("refused{schema_drift:row %s/%s}" % (h, e))
        t = tasks.setdefault(r["task"], dict.fromkeys(TALLY, 0))
        if r["verdict"] == "infra-excluded":
            t["infra_excluded"] += 1
            continue
        if r["verdict"] not in ("pass", "fail"):
            raise Refusal("refused{schema_drift:verdict %s}" % r["verdict"])
        won = int(r["verdict"] == "pass")
        hit = int(Fraction(r["agent_s"] or "0") >= LIMIT_S)
        t["passes"] += won
        t["scored"] += 1
        t["agent_limit_hits"] += hit
        t["agent_limit_passes"] += hit * won
        t["output_tokens"] += _int(r["output_tokens"])
        t["calls"] += _int(r["calls"])
        spans.append(r["run_id"][:8])
        prov[r["provider"]] = prov.get(r["provider"], 0) + 1
        n = _int(r["calls"])
        if n:
            per_call.append((Fraction(r["model_s"] or "0") / n,
                             Fraction(_int(r["output_tokens"]), n), n))
    scored = [t for t in tasks.values() if t["scored"]]
    rate = sum(Fraction(t["passes"], t["scored"]) for t in scored) / len(
        scored)
    if abs(rate - Fraction(CELLS[h, e][2])) > Fraction(1, 20000):
        raise Refusal("refused{published_rate_mismatch:%s/%s}" % (h, e))
    return {
        "effort": e, "harness": h, "harness_version_hf": HF_VERSION[h],
        "model": "zai-org/GLM-5.3-Flash",
        "all_tasks": {"n_tasks": len(scored), "published_rate": CELLS[h, e][
            2], "rate_ppm": X.ppm(rate.numerator, rate.denominator)},
        "provider_mix": [{"provider": p, "scored_trials": prov[p]}
                         for p in sorted(prov)],
        "run_id_span": {"first": min(spans), "last": max(spans)},
        "trial_medians": {
            "model_ms_per_call": _med([a for a, _b, _c in per_call]),
            "output_tokens_per_call_milli": _med([b for _a, b, _c in
                                                  per_call]),
            "calls_milli": _med([c for _a, _b, c in per_call])},
        "tasks": tasks}


# ── the deterministic derivation (shared by ingest and --check-offline) ─

def task_sets(inp):
    """REQ-LA-108: read from committed records, never hand-typed."""
    p2 = None
    for path in (W4, W4X):
        rows = sorted({r["task"] for r in inp.doc(path, SHA[path])[
            "schedule_rows"]})
        if p2 is not None and rows != p2:
            raise Refusal("refused{task_set_mismatch:P2-10}")
        p2 = rows
    held = inp.doc(PREREG, PREREG_SHA)["held_out"]
    return [{"id": "P2-10", "tasks": p2, "source": {
                "path": W4, "sha256": SHA[W4], "field": "schedule_rows[].task",
                "also": {"path": W4X, "sha256": SHA[W4X]}}},
            {"id": "P4-C-37", "tasks": held, "source": {
                "path": PREREG, "sha256": PREREG_SHA, "field": "held_out"}}]


def set_state(per_task):
    """The typed states that refuse an aggregate (REQ-LA-109)."""
    return [t["state"] for t in per_task if t["state"] != "scored"]


def task_row(task, tallies):
    t = tallies.get(task)
    if t is None:
        t = dict.fromkeys(TALLY, 0)
        state = "unavailable{task_absent_on_hf:%s}" % task
    elif t["scored"] == 0:
        state = "unavailable{task_unscored_on_hf:%s}" % task
    elif t["scored"] < 3:
        state = "partial{attempts_lt_3:%s}" % task
    else:
        state = "scored"
    return dict({k: t[k] for k in TALLY}, task=task, state=state)


def wilson(num, den, n):
    """HF's rule: Wilson on fractional passes over n tasks (scoring.py
    ``wilson``, z = 1.96) — table only (Q-L30). Ten decimal digits of the
    square root, then integer ppm."""
    z2 = Fraction(38416, 10000)
    p = Fraction(num, den) / n
    d, c = 1 + z2 / n, p + z2 / (2 * n)
    rad = z2 * (p * (1 - p) / n + z2 / (4 * n * n))
    scale = 10 ** 24
    h = Fraction(math.isqrt(rad.numerator * scale * scale // rad.denominator),
                 scale)
    lo, hi = max(Fraction(0), (c - h) / d), min(Fraction(1), (c + h) / d)
    return {"lo_ppm": X.ppm(lo.numerator, lo.denominator),
            "hi_ppm": X.ppm(hi.numerator, hi.denominator)}


def aggregate(rows, stream):
    """One cell × set aggregate, or its typed refusal."""
    bad = set_state(rows)
    if bad:
        return {"state": "refused{set_has_unavailable_task}", "causes": bad}
    n, scored = len(rows), [r["scored"] for r in rows]
    den = math.lcm(*scored)
    xs = [r["passes"] * (den // r["scored"]) for r in rows]
    ci = X.ci95([sum(xs[i] for i in d) for d in stream], den * n)
    return {
        "state": "computed", "rate_ppm": X.ppm(sum(xs), den * n),
        "interval": X.interval("task_bootstrap", ci, draws=DRAWS),
        "interval_hf_rule": dict(wilson(sum(xs), den, n),
                                 kind="wilson_fractional_passes",
                                 label="HF's own rule, table only"),
        "scored": sum(scored),
        "infra_excluded": sum(r["infra_excluded"] for r in rows),
        "agent_limit_hits": sum(r["agent_limit_hits"] for r in rows),
        "agent_limit_passes": sum(r["agent_limit_passes"] for r in rows),
        "pass_all3_ppm": X.ppm(sum(r["passes"] == 3 == r["scored"]
                                   for r in rows), n),
        "pass_any3_ppm": X.ppm(sum(r["passes"] >= 1 for r in rows), n),
        "pass_k_display": "context_only"}


def paired(high, low, stream):
    """High − low over the shared index stream (REQ-LA-107)."""
    if set_state(high) or set_state(low):
        return {"state": "refused{set_has_unavailable_task}"}
    den = math.lcm(*(r["scored"] for r in high + low))
    xs = [a["passes"] * (den // a["scored"]) - b["passes"] *
          (den // b["scored"]) for a, b in zip(high, low)]
    ci = X.ci95([sum(xs[i] for i in d) for d in stream], den * len(xs))
    return {"state": "computed", "diff_ppm": X.ppm(sum(xs), den * len(xs)),
            "interval": X.interval("task_bootstrap", ci, draws=DRAWS),
            "label": "descriptive; paired over a shared index stream"}


def hh_rows(inp, agg, sizes):
    """The site's rows (K8 pointers, ADR-0463): HF cell × matched HH arm.
    HH values are copied from the pinned HH packets, never computed."""
    p2, p4 = inp.doc(P2, SHA[P2]), inp.doc(COMPLETION, SHA[COMPLETION])
    contrast = p4["estimand"]["contrast"]["members"][0]
    rows = []
    plan = [("P2-10", h, "high", "original", P2, "/harnesses/%s/theta" % h,
             p2["harnesses"][h]["theta"]["ppm"],
             dict(p2["harnesses"][h]["theta"]["interval"]),
             next(iter(p2["harnesses"][h]["counts"]["served"])).split("@")[1])
            for h in HARNESSES]
    for i, e in ((0, "high"), (1, "low")):
        arm = p4["estimand"]["arms"][i]
        plan.append(("P4-C-37", "mini-swe-agent", e, "native_port",
                     COMPLETION, "/estimand/arms/%d/theta_ppm" % i,
                     arm["theta_ppm"], dict(contrast["fm_interval"],
                                            scope="contrast, V1 − baseline; "
                                            "governs display precision only"),
                     "its native HIR port (no version)"))
    for set_id, h, e, kind, path, ptr, theta, iv, ver in plan:
        a = agg[set_id, h, e]
        if a["state"] != "computed":
            continue
        rows.append({
            "set": set_id, "harness": h, "harness_name": DISPLAY[h],
            "effort": e, "hh_arm_kind": kind, "rate_ppm": a["rate_ppm"],
            "interval": a["interval"], "tasks": sizes[set_id],
            "hf_version": HF_VERSION[h], "hh_version": ver,
            "hh_theta_ppm": theta, "hh_interval": iv,
            "hh_source": {"path": path, "pointer": ptr, "sha256": SHA[path]}})
    return rows


def check_facts(f):
    """The committed ingest facts are consistent (REQ-LA-104/116)."""
    t, n = f["all_tasks"], f["all_tasks"]["n_tasks"]
    if sum(p["scored_trials"] for p in f["provider_mix"]) > 3 * n or not all(
            isinstance(v, int) and v > 0
            for v in f["trial_medians"].values()) or abs(
                t["rate_ppm"] - Fraction(t["published_rate"]) * 1000000) > 50:
        raise Refusal("refused{ingest_facts:%s/%s}" % (f["harness"],
                                                       f["effort"]))


def derive(cells, ingest, inp):
    """Record from ingest facts: ``cells`` is {(h, e): facts with the
    per-task tallies of the sets' tasks}."""
    for f in cells.values():
        check_facts(f)
    sets = task_sets(inp)
    inp.read(NOTE44)
    inp.read(NOTE45)
    agg, rowsof, out_cells, pairs = {}, {}, [], []
    streams = {s["id"]: X.index_stream(
        "%s:%s:%d" % (SEED, s["id"].replace("P4-C", "P4C"),
                      len(s["tasks"])), len(s["tasks"]), DRAWS)
        for s in sets}
    for (h, e) in sorted(CELLS, key=lambda k: (HARNESSES.index(k[0]),
                                               EFFORTS.index(k[1]))):
        f = cells.get((h, e))
        if f is None:
            out_cells.append({"effort": e, "harness": h, "state":
                              "unavailable{cell_absent:%s/GLM-5.3-Flash_%s}"
                              % (h, e)})
            for s in sets:
                agg[s["id"], h, e] = {"state": "refused{cell_absent}"}
                rowsof[s["id"], h, e] = None
            continue
        c = {k: v for k, v in f.items() if k != "tasks"}
        c.update(state="computed", mixed_trials=MIXED, sets=[])
        for s in sets:
            rows = [task_row(t, f["tasks"]) for t in s["tasks"]]
            a = aggregate(rows, streams[s["id"]])
            agg[s["id"], h, e], rowsof[s["id"], h, e] = a, rows
            c["sets"].append(dict(a, set=s["id"], per_task=rows))
        out_cells.append(c)
    for s in sets:
        for h in HARNESSES:
            hi, lo = rowsof[s["id"], h, "high"], rowsof[s["id"], h, "low"]
            d = paired(hi, lo, streams[s["id"]]) if hi and lo else {
                "state": "refused{cell_absent}"}
            pairs.append(dict(d, set=s["id"], harness=h,
                              contrast="high − low"))
    return {
        "schema": records.EXTERNAL_SCHEMA, "recorded_at": RECORDED_AT,
        "ticket": "361_R8.16",
        "label": records.EXTERNAL_LABEL, "labels": LABELS,
        "release": {
            "id": "v" + RELEASE, "date": "2026-11-28", "space_tag": "v0.1.12",
            "space_commit": "ea66bea761dd57ab90c6649290acdd891c92cfdb",
            "board": "joelniklaus/harness-leaderboard",
            "bucket": "joelniklaus/harness-leaderboard"},
        "index": INDEX,
        "files": [{"path": csv_path(h, e), "sha256": CELLS[h, e][0],
                   "bytes": CELLS[h, e][1], "harness": h, "effort": e}
                  for (h, e) in CELLS],
        "ingest": ingest,
        "benchmark": {"name": "terminal-bench-2.1", "hf_commit": "d49e28f1",
                      "hh_commit": "12b75656", "identity_basis":
                      "experiments spec §3.1; note 44 F7"},
        "licence": {"space": "apache-2.0 (README front matter)",
                    "data": "none stated (note 44 F12); derived values only, "
                            "no licence ask (Q-L29)"},
        "attribution": "HF Harness Leaderboard by Joel Niklaus "
                       "(https://huggingface.co/spaces/joelniklaus/"
                       "harness-leaderboard), release v0.1.12, 2026-11-28; "
                       "derived per-task counts computed by HarnessHarness.",
        "task_sets": sets,
        "computation": {
            "estimator": "equal-task mean of passes/scored; infra-excluded "
                         "trials are not scored",
            "interval_primary": {
                "kind": "task_bootstrap", "draws": DRAWS,
                "level_ppm": 950000, "seed": SEED + ":<set>:<T>",
                "quantile_rule": X.QUANTILE_RULE, "drawn_on_charts": True},
            "interval_hf_rule": {"kind": "wilson_fractional_passes",
                                 "z_milli": 1960, "drawn_on_charts": False,
                                 "label": "HF's own rule, table only"},
            "paired": "one shared index stream per task set",
            "agent_limit_rule": "a scored trial with agent_s >= 895 (a lower "
                                "bound on 900 s limit hits; note 44 F11)",
            "recompute": {"derived": "offline",
                          "ingest": "online-while-served"}},
        "cells": out_cells, "paired_differences": pairs,
        "effort_framing": EFFORT_FRAMING,
        "rows": hh_rows(inp, agg, {s["id"]: len(s["tasks"]) for s in sets}),
        "method_differences": [
            {"dimension": d, "hf": hf, "hh_p2": a, "hh_p4c": b,
             "source": s if s.startswith("note") else "note 44 " + s}
            for d, hf, a, b, s in METHOD],
        "producer": records.producer_ref(X.ROOT, PRODUCER),
        "inputs": inp.refs()}


def facts_of(rec):
    """The ingest facts a committed record carries (per-task tallies of
    the 37-task set, a superset of the P2 ten)."""
    cells = {}
    for c in rec["cells"]:
        if c["state"] != "computed":
            continue
        tasks = {}
        for s in c["sets"]:
            for r in s["per_task"]:
                if r["state"].startswith("unavailable{task_absent"):
                    continue
                tasks[r["task"]] = {k: r[k] for k in r
                                    if k not in ("task", "state")}
        cells[c["harness"], c["effort"]] = dict(
            {k: c[k] for k in ("effort", "harness", "harness_version_hf",
                               "model", "all_tasks", "provider_mix",
                               "run_id_span", "trial_medians")}, tasks=tasks)
    return cells


# ── network (agent acts; scratch only) ────────────────────────────────

def _get(rel):
    req = urllib.request.Request(BASE + rel, headers={
        "User-Agent": "python-urllib"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def fetch(dest):
    """Download the pinned files: the index is checked first, then every
    file against the index and the pin."""
    raw = _get("results/index.json")
    index = check_index(raw)
    (dest / "index.json").write_bytes(raw)
    for (h, e) in CELLS:
        data = _get(csv_path(h, e))
        check_file(h, e, data, index)
        (dest / ("%s-%s.csv" % (h, e))).write_bytes(data)


def load_dir(src):
    """Cells from a scratch directory; every file must equal its pin. The
    pinned index is checked when the directory holds it."""
    index = None
    if (src / "index.json").is_file():
        index = check_index((src / "index.json").read_bytes())
    cells = {}
    for (h, e) in CELLS:
        f = src / ("%s-%s.csv" % (h, e))
        if not f.is_file():
            raise Refusal("refused{file_absent:%s}" % csv_path(h, e))
        raw = f.read_bytes()
        check_file(h, e, raw, index)
        cells[h, e] = read_cell(h, e, raw)
    return cells, index is not None


def outside_repo(d):
    p = Path(d).resolve()
    if p == X.ROOT or X.ROOT in p.parents:
        raise Refusal("HF files stay in scratch, never in the repository "
                      "(Q-L29): %s" % p.name)
    return p


def check_online():
    rec = X.committed(OUT)
    with tempfile.TemporaryDirectory(prefix="hh-hf.") as d:
        try:
            fetch(Path(d))
        except (urllib.error.URLError, OSError) as e:
            if getattr(e, "code", None) in (404, 410):
                print("%s: unavailable{pinned_bytes_not_served} (HTTP %d)"
                      % (NAME, e.code), file=sys.stderr)
                return 3
            print("%s: inconclusive{fetch_failed: %s}" % (NAME, type(
                e).__name__), file=sys.stderr)
            return 2
        except Refusal as e:
            # not the pinned bytes: never a pass (REQ-LB-307)
            print("%s: unavailable{pinned_bytes_not_served} (%s)"
                  % (NAME, e.reason), file=sys.stderr)
            return 3
        cells, _ = load_dir(Path(d))
    if derive(cells, rec["ingest"], X.Inputs()) != rec:
        print("%s: DRIFT — re-fetched counts differ" % NAME, file=sys.stderr)
        return 1
    print("%s: online re-ingest equals the committed record" % NAME)
    return 0


def check_offline():
    rec = X.committed(OUT)
    records.check(rec, OUT)
    return X.drift(NAME, OUT, derive(facts_of(rec), rec["ingest"],
                                     X.Inputs(record=rec)))


def main(argv=None):
    ap = argparse.ArgumentParser(prog="hf_reference.py")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--ingest", metavar="DIR")
    g.add_argument("--fetch", metavar="DIR")
    g.add_argument("--check-online", action="store_true")
    g.add_argument("--check-offline", action="store_true")
    ap.add_argument("--ingest-note", metavar="JSON",
                    help="the ingest block: what the agent act observed")
    a = ap.parse_args(argv)

    def go():
        if a.check_offline:
            return check_offline()
        if a.check_online:
            return check_online()
        d = outside_repo(a.ingest or a.fetch)
        if a.fetch:
            fetch(d)
            return 0
        cells, with_index = load_dir(d)
        ingest = json.loads(Path(a.ingest_note).read_text())
        ingest["index_rechecked"] = with_index
        sha = X.emit(OUT, derive(cells, ingest, X.Inputs()))
        print("%s: wrote %s (sha256 %s)" % (NAME, OUT, sha))
        return 0
    return X.run(NAME, go)


if __name__ == "__main__":
    sys.exit(main())
