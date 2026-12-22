#!/usr/bin/env python3
"""spend_summary.py — the hh-spend-summary/1 producer (R8.2).

REQ-LB-310 / REQ-LA-010 (Q-L13 "per-round + range"): a committed,
records-only, $0 rollup. Each line carries component, integer-µ$ amount,
basis, authorization envelope and its committed sources — a JSON pointer,
or a locator plus an exact quote whose figures must appear inside it.
Every sum, range and running total is computed here, so the site never
adds. REQ-LB-328 (Q-L23): PHASE_SPEND.jsonl is read, never edited; its
``spend-validate`` errors (``cost_lib.spend_validate_rows``, reused —
CC1) must each have a disposition or the producer refuses.

Producer conventions (REQ-LB-306) via ``hhsite.records``: stdlib-only,
no clock read (``RECORDED_AT`` is the landing date), canonical bytes +
``<sha>  <repo-path>`` sidecar, its own ``{path, sha256}``, inputs pinned
by byte prefix with a recompute class — ``--check`` recomputes over the
pinned prefixes, so a dated append to an input stays green and a
rewrite refuses. v2 (R8.37) changed OUT/RECORDED_AT, added Round 8's
GAP-DX1 lines and names v1 in ``supersedes``; v1 stays committed.

  python3 scripts/spend/spend_summary.py --emit | --check

Exit 0 clean, 1 drift, 2 refusal.
"""
import argparse
import importlib.util
import json
import re
import sys
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts" / "site"))

from hhsite import records  # noqa: E402
from hhsite.values import Refusal  # noqa: E402

PRODUCER = "scripts/spend/spend_summary.py"
# v2 (R8.37): Round 8's GAP-DX1 windows added; v1 is named in supersedes.
V1 = "docs/build/reports/spend/2026-11-30-spend-summary.json"
OUT = "docs/build/reports/spend/2026-12-22-spend-summary.json"
RECORDED_AT = "2026-12-22"  # date -u at authoring (R8.37); never re-read

PS = "docs/build/reports/live/PHASE_SPEND.jsonl"
COST_LIB = "scripts/gce-backend/cost_lib.py"
G32 = "docs/build/readouts/GATE-G32.md"
G35 = "docs/build/readouts/GATE-G35.md"
G36 = "docs/build/readouts/GATE-G36.md"
G39 = "docs/build/readouts/GATE-G39.md"
H21 = "docs/build/readouts/HUMAN-H21.md"
ADR452 = "docs/adr/ADR-0452-w4-scope-amendment.md"
ADR453 = "docs/adr/ADR-0453-w4x-extension-unblock-rulings.md"
W4_COST = "docs/build/reports/compute/2026-11-19-fp-w4-cost.json"
W4X_SET = "docs/build/reports/2026-11-20-fp-w4x-settlement-3.json"
W4XV_SET = "docs/build/reports/2026-11-20-fp-w4xv-settlement-2.json"
P4C_SET = "docs/build/reports/2026-11-26-fp-p4c-settlement.json"
PROBE = "docs/build/reports/2026-11-26-r7.9-usage-probe.json"
R5C = "docs/build/reports/2026-11-28-fp-p4c-window-r5c.json"
R710 = "docs/build/runs/R7.10.md"
CDIR = "docs/build/reports/compute/"
X0_COST = CDIR + "2026-11-21-p4-p4x-cost.json"
X1_COST = CDIR + "2026-11-24-p4-p4x1-cost.json"
C1_COST = CDIR + "2026-11-26-p4-p4c-cost.json"
C2_COST = CDIR + "2026-11-26-p4-p4c-r2-cost.json"
G46 = "docs/build/readouts/GATE-G46.md"
G49 = "docs/build/readouts/GATE-G49.md"
DX1_COST = CDIR + "2026-12-21-dx1-dx1-cost.json"
DX1B_COST = CDIR + "2026-12-22-dx1-dx1-cost.json"
DX1B_SET = "docs/build/reports/2026-12-22-gap-dx1-g49-settlement.json"


def P(path, pointer, unit):
    """A JSON-pointer source; ``unit`` is 'usd' or 'micros'."""
    return {"path": path, "pointer": pointer, "unit": unit}


def Q(path, locator, quoted, figures=(), unit="usd"):
    """A quoted-locator source: ``quoted`` must occur verbatim in the
    file and every figure must occur verbatim inside ``quoted``."""
    return {"path": path, "locator": locator, "quoted": quoted,
            "figures": list(figures), "unit": unit}


def PSROW(i, member="cost_usd"):
    return P(PS, "/%d/%s" % (i, member.replace(".", "/")),
             "micros" if member.endswith("micro_units") else "usd")


ENV_FP = {"id": "first pass ≤ $100 (Q-X47; GATE-G32 scope W1…Ws1)",
          "cap": "$100",
          "source": Q(G32, "GATE-G32.md l.26", "= **$31.887214 ≤ $100**",
                      ["$100"])}
ENV_FP_COMPUTE = {"id": "first-pass compute cap $30 (GATE-G32: Σ "
                        "authorized ≤ $90 = the $30 compute cap + model "
                        "envelope)",
                  "cap": "$30",
                  "source": Q(G32, "GATE-G32.md l.27",
                              "(the $30 compute cap + model envelope)",
                              ["$30"])}
ENV_W4 = {"id": "W4 resurrection — ADR-0452 spend bound: the operator's "
                "standing ≤$50/day (a per-day bound, not a window cap)",
          "source": Q(ADR452, "ADR-0452 l.42",
                      "Spend bound: operator's standing ≤$50/day")}
ENV_W4X = {"id": "W4x/W4xv extension — ADR-0453 \"$100 ceiling\"",
           "cap": "$100",
           "source": Q(ADR453, "ADR-0453 ruling 1",
                       "1. **Extension window:** *\"$100 ceiling\"*",
                       ["$100"])}
ENV_X_MODEL = {"id": "GATE-G35 model cap (X0+X1)",
               "cap": "157,760,000",
               "source": Q(G35, "GATE-G35.md l.242",
                           "`cap_h = slots_h × p̂_h` = 157,760,000 µ$",
                           ["157,760,000"], unit="micros")}
ENV_X0_COMPUTE = {"id": "GATE-G35 compute quote pq-59a49747bfa5bdf0 (X0 "
                        "provision cycles)",
                  "cap": "ptr",
                  "source": P(X0_COST, "/quote/ceiling_micros", "micros")}
ENV_X1_COMPUTE = {"id": "GATE-G35 compute quote pq-4263f129db914f88 (X1)",
                  "cap": "ptr",
                  "source": P(X1_COST, "/quote/ceiling_micros", "micros")}
ENV_C_MODEL = {"id": "GATE-G36 model Σ machinery ceiling (P4-C)",
               "cap": "46,353,600",
               "source": Q(G36, "GATE-G36.md l.198",
                           "**Σ ceiling 46,353,600 µ$ ($46.35)**",
                           ["46,353,600"], unit="micros")}
ENV_C1_COMPUTE = {"id": "GATE-G36 compute quote pq-3a4187759b2d8411 "
                        "(P4-C)",
                  "cap": "ptr",
                  "source": P(C1_COST, "/quote/ceiling_micros", "micros")}
ENV_C2_COMPUTE = {"id": "GATE-G36 compute quote pq-4e650fe71f863d22 "
                        "(P4-C r2 resume)",
                  "cap": "ptr",
                  "source": P(C2_COST, "/quote/ceiling_micros", "micros")}
ENV_PROBE = {"id": "R7.9 conditional probe — the $25 pre-authorized bound",
             "cap": "25",
             "source": P(PROBE, "/estimate/bound_usd", "usd")}
ENV_G39 = {"id": "GATE-G39 completion ceiling $2.00",
           "cap": "$2.00",
           "source": Q(G39, "GATE-G39.md l.28", "**Declared ceiling: $2.00**",
                       ["$2.00"])}

ENV_G46_MODEL = {"id": "GATE-G46 model ≤ $14.00 (GAP-DX1, proxy root cap)",
                 "cap": "$14.00",
                 "source": Q(G46, "GATE-G46.md l.46",
                             "model ≤ $14.00 (proxy root cap)", ["$14.00"])}
ENV_G46_COMPUTE = {"id": "GATE-G46 compute ≤ $6.00 (GAP-DX1 window 1)",
                   "cap": "$6.00",
                   "source": Q(G46, "GATE-G46.md l.46",
                               "compute ≤ $6.00 (quote ceiling, 12 h "
                               "dead-man)", ["$6.00"])}
ENV_G49 = {"id": "GATE-G49 second GAP-DX1 window: model ≤ $14.00 less "
                 "R8.36's metered $0.00, compute ≤ $5.18; GAP-DX1 total "
                 "≤ $25.00 across both windows",
           "cap": "$25.00",
           "source": Q(G49, "GATE-G49.md l.55",
                       "GAP-DX1 total ≤ $25.00 across both windows",
                       ["$25.00"])}
ENV_G49_MODEL = dict(ENV_G49, id="GATE-G49 model ≤ $14.00 (window 2)",
                     cap="$14.00",
                     source=Q(G49, "GATE-G49.md l.55",
                              "model ≤ $14.00 (proxy root cap, less R8.36's "
                              "metered $0.00)", ["$14.00"]))
ENV_G49_COMPUTE = dict(ENV_G49, id="GATE-G49 compute ≤ $5.18 (window 2)",
                       cap="$5.18",
                       source=Q(G49, "GATE-G49.md l.55",
                                "compute ≤ $5.18 (quote ceiling $5.05, 12 h "
                                "dead-man)", ["$5.18"]))

ROUNDS = [
    {"round": "6",
     "scope": "Round 6 first pass as executed: W1…Ws1 (GATE-G32 scope) "
              "plus the W4, W4x and W4xv windows run after its signature",
     "lines": [
         {"id": "r6-fp-model", "component": "model",
          "window_set": ["w1", "w1-rerun", "w2", "w3", "wc…wc10", "wcs1",
                         "ws1", "ws1r", "smoke1…smoke5"],
          "basis": "provider_billed", "envelope": ENV_FP,
          "amount": [Q(G32, "GATE-G32.md l.24", "Spend: **$4.52", ["$4.52"])],
          "note": "Ollama included-allowance usage, console and API "
                  "agree (H18)"},
         {"id": "r6-fp-compute", "component": "compute",
          "window_set": ["w1", "w1-rerun", "w2", "w3", "wc…wc10", "wcs1",
                         "ws1", "ws1r", "smoke1…smoke5"],
          "basis": "rate_card_estimate", "envelope": ENV_FP_COMPUTE,
          "amount": [Q(G32, "GATE-G32.md l.25",
                       "**$27,367,214 µ$ compute estimated** (21 committed "
                       "cost", ["27,367,214"], unit="micros")],
          "note": "21 committed cost records as signed at GATE-G32; "
                  "PHASE_SPEND differs by 5,285 µ$ (disposition D-6)"},
         {"id": "r6-w4-model", "component": "model", "window_set": ["w4"],
          "basis": "settled_discrepant", "envelope": ENV_W4,
          "amount": [PSROW(106, "hh.micro_units")],
          "lo": [PSROW(106, "hh.micro_units")],
          "hi": [PSROW(106, "provider.micro_units")],
          "note": "HH-metered; the provider window reading includes "
                  "concurrent-unattributed usage (settled_discrepant)"},
         {"id": "r6-w4-compute", "component": "compute",
          "window_set": ["w4"], "basis": "rate_card_estimate",
          "envelope": ENV_W4,
          "amount": [P(W4_COST, "/estimate/total_micros", "micros")],
          "note": "no PHASE_SPEND row exists for W4 (disposition D-3)"},
         {"id": "r6-w4x-model", "component": "model", "window_set": ["w4x"],
          "basis": "provider_window", "envelope": ENV_W4X,
          "amount": [P(W4X_SET, "/attribution/provider_window_hours_usd",
                       "usd")],
          "lo": [P(W4X_SET, "/attribution/provider_window_hours_usd",
                   "usd")],
          "hi": [Q(W4X_SET, "/attribution/conclusion",
                   "harness-tracked a4 spend 10,930,000",
                   ["10,930,000"], unit="micros")],
          "context": [PSROW(117, "hh.micro_units")],
          "note": "provider window-hours; the settlement keeps the "
                  "harness-tracked 10,930,000 µ$ as the conservative bound "
                  "(range hi); HH metered only the V5 arm (Pi and Claude "
                  "Code unmetered, never $0)"},
         {"id": "r6-w4x-compute", "component": "compute",
          "window_set": ["w4x"], "basis": "rate_card_estimate",
          "envelope": ENV_W4X, "amount": [PSROW(107)]},
         {"id": "r6-w4xv-model", "component": "model",
          "window_set": ["w4xv"], "basis": "hh_metered",
          "envelope": ENV_W4X,
          "amount": [PSROW(123, "hh.micro_units")],
          "lo": [PSROW(123, "hh.micro_units")],
          "hi": [P(W4XV_SET, "/attribution/provider_window_hours_usd",
                   "usd")],
          "note": "HH-metered; provider window-hours as the upper end"},
         {"id": "r6-w4xv-compute", "component": "compute",
          "window_set": ["w4xv"], "basis": "rate_card_estimate",
          "envelope": ENV_W4X, "amount": [PSROW(118)]},
     ]},
    {"round": "7",
     "scope": "Round 7: X0+X1 exploration, P4-C confirmation, the R7.9 "
              "usage probe and the R7.10 completion window",
     "lines": [
         {"id": "r7-x-model", "component": "model",
          "window_set": ["p4x0", "p4x1"], "basis": "wal_authoritative",
          "envelope": ENV_X_MODEL,
          "amount": [Q(H21, "HUMAN-H21.md l.20",
                       "(X0 1,834,017 + X1 19,250,389 µ$ WAL-authoritative)",
                       ["1,834,017", "19,250,389"], unit="micros")],
          "note": "provider window-span days $24.21 are boundary-mixed "
                  "and not attributable to the window alone"},
         {"id": "r7-x0-compute", "component": "compute",
          "window_set": ["p4x"], "basis": "rate_card_estimate",
          "envelope": ENV_X0_COMPUTE,
          "amount": [PSROW(124), PSROW(125), PSROW(126)],
          "context": [Q(G35, "GATE-G35.md l.231-232",
                        "ceiling 13,486,340 µ$ (honest breach, dead-man "
                        "idle)")],
          "breach": "the three p4x provision cycles (distinct spend, "
                    "disposition D-2) together exceed the quote ceiling; "
                    "the third cycle's dead-man idle is the breach "
                    "GATE-G35 records"},
         {"id": "r7-x1-compute", "component": "compute",
          "window_set": ["p4x1"], "basis": "rate_card_estimate",
          "envelope": ENV_X1_COMPUTE, "amount": [PSROW(127)]},
         {"id": "r7-p4c-model", "component": "model", "window_set": ["p4c"],
          "basis": "wal_authoritative", "envelope": ENV_C_MODEL,
          "amount": [P(P4C_SET, "/attribution/wal_attributed_micros",
                       "micros")]},
         {"id": "r7-p4c-compute", "component": "compute",
          "window_set": ["p4c"], "basis": "rate_card_estimate",
          "envelope": ENV_C1_COMPUTE, "amount": [PSROW(128)]},
         {"id": "r7-p4c-r2-compute", "component": "compute",
          "window_set": ["p4c-r2"], "basis": "rate_card_estimate",
          "envelope": ENV_C2_COMPUTE, "amount": [PSROW(129)]},
         {"id": "r7-probe-model", "component": "model",
          "window_set": ["r7.9-probe"], "basis": "hh_metered",
          "envelope": ENV_PROBE,
          "amount": [P(PROBE, "/spend/measured_micro_units", "micros")],
          "note": "no VM; local session (compute not incurred)"},
         {"id": "r7-completion-model", "component": "model",
          "window_set": ["p4c-completion"], "basis": "hh_metered",
          "envelope": ENV_G39,
          "amount": [P(R5C, "/slot_results/%s/cost_micros" % s, "micros")
                     for s in ("p4c-baseline-headless-terminal-r2",
                               "p4c-baseline-kv-store-grpc-r5",
                               "p4c-V1-model-extraction-relu-logits-r4")],
          "note": "the three re-executed slots' cost_micros"},
         {"id": "r7-completion-compute", "component": "compute",
          "window_set": ["p4c-completion"], "basis": "rate_card_estimate",
          "envelope": ENV_G39, "amount": [PSROW(130)],
          "note": "the R7.10 run ledger's \"~USD $1.34\" is unreconciled "
                  "with this cost row (disposition D-5)"},
     ]},
    {"round": "8",
     "scope": "Round 8: the GAP-DX1 diagnostic — window 1 (R8.36, GATE-G46; "
              "stopped at the lane probe, 0 attempts) and window 2 (R8.36b, "
              "GATE-G49; 84 slots)",
     "lines": [
         {"id": "r8-dx1-compute", "component": "compute",
          "window_set": ["dx1"], "basis": "rate_card_estimate",
          "envelope": ENV_G46_COMPUTE,
          "amount": [P(DX1_COST, "/estimate/total_micros", "micros")],
          "note": "window 1 stopped at the lane probe before any subject; "
                  "its proxy metered 0 µ$ (no model line)"},
         {"id": "r8-dx1b-model", "component": "model",
          "window_set": ["dx1-gate-g49"], "basis": "hh_metered",
          "envelope": ENV_G49_MODEL,
          "amount": [P(DX1B_SET, "/model/metered_micros", "micros")],
          "lo": [P(DX1B_SET, "/model/metered_micros", "micros")],
          "hi": [P(DX1B_SET, "/model/provider/balance_drawn_usd", "usd")],
          "note": "HH-metered from the proxy WAL; the provider balance drawn "
                  "as the upper end; settlement pending{clock} and "
                  "boundary_ambiguous at the window's record"},
         {"id": "r8-dx1b-compute", "component": "compute",
          "window_set": ["dx1-gate-g49"], "basis": "rate_card_estimate",
          "envelope": ENV_G49_COMPUTE,
          "amount": [P(DX1B_COST, "/estimate/total_micros", "micros")],
          "note": "GCP billing read pending (HUMAN-H28)"},
     ]},
]

BASIS_NOTE = ("lo sums each line's amount or the low end of its range; hi "
              "the high end where the basis differs (W4 HH-metered vs "
              "provider window; W4x provider window-hours vs the "
              "harness-tracked bound; W4xv HH-metered vs provider "
              "window-hours)")


def _load(path):
    f = ROOT / path
    if not f.is_file():
        raise Refusal("source missing: %s" % path)
    raw = f.read_bytes()
    return raw


def _parse(path, raw):
    if path.endswith(".jsonl"):
        return [json.loads(line, parse_float=Decimal)
                for line in raw.decode("utf-8").splitlines() if line.strip()]
    return json.loads(raw.decode("utf-8"), parse_float=Decimal)


def _resolve(doc, ptr, path):
    node = doc
    for tok in ptr.lstrip("/").split("/"):
        tok = tok.replace("~1", "/").replace("~0", "~")
        try:
            node = node[int(tok)] if isinstance(node, list) else node[tok]
        except (KeyError, IndexError, ValueError, TypeError):
            raise Refusal("%s#%s misses at %r" % (path, ptr, tok))
    return node


def _micros(value, unit, where):
    if isinstance(value, bool) or not isinstance(value, (int, Decimal)):
        raise Refusal("%s: %r is not a number" % (where, value))
    d = Decimal(value) * (Decimal(1000000) if unit == "usd" else 1)
    if d != d.to_integral_value() or d < 0:
        raise Refusal("%s: %r %s is not a whole non-negative µ$" %
                      (where, value, unit))
    return int(d)


def _figure(text, unit, where):
    num = re.sub(r"[$,\s]", "", text)
    try:
        return _micros(Decimal(num), unit, where)
    except Exception:  # noqa: BLE001
        raise Refusal("%s: figure %r is not a number" % (where, text))


class Reader(object):
    """Reads and pins every committed source the rollup consumes."""

    def __init__(self, pins=None):
        self.raw = {}
        self.docs = {}
        self.pins = pins or {}

    def sha(self, path):
        if path not in self.raw:
            # an input pinned by the committed record is read as exactly
            # its pinned prefix, so a dated append to an append-only
            # record (PHASE_SPEND, a readout, a run ledger) keeps the
            # recompute byte-equal; a rewritten prefix refuses.
            self.raw[path] = records.read_prefix(ROOT, path,
                                                 self.pins.get(path))
        return records.sha256_hex(self.raw[path])

    def value(self, src):
        """(record source entry, contributed µ$) for one declaration."""
        path = src["path"]
        sha = self.sha(path)
        if "pointer" in src:
            if path not in self.docs:
                self.docs[path] = _parse(path, self.raw[path])
            v = _resolve(self.docs[path], src["pointer"], path)
            amount = _micros(v, src["unit"], "%s#%s" % (path, src["pointer"]))
            return {"path": path, "pointer": src["pointer"],
                    "sha256": sha}, amount
        text = self.raw[path].decode("utf-8")
        if src["quoted"] not in text:
            raise Refusal("%s (%s): quoted substring not found: %r"
                          % (path, src["locator"], src["quoted"]))
        amount = 0
        for fig in src["figures"]:
            if fig not in src["quoted"]:
                raise Refusal("%s: figure %r not inside the quote" %
                              (path, fig))
            amount += _figure(fig, src["unit"], path)
        return {"locator": src["locator"], "path": path,
                "quoted": src["quoted"], "sha256": sha}, amount


def _envelope(rd, env):
    src, _ = rd.value(env["source"])
    out = {"id": env["id"], "source": src}
    if "cap" in env:
        s = env["source"]
        if "pointer" in s:
            out["cap_micros"] = rd.value(s)[1]
        else:
            if env["cap"] not in s["quoted"]:
                raise Refusal("envelope %r: cap %r not in its quote"
                              % (env["id"], env["cap"]))
            out["cap_micros"] = _figure(env["cap"], s["unit"], env["id"])
    return out


def _sum(rd, decls):
    entries, total = [], 0
    for d in decls:
        e, a = rd.value(d)
        entries.append(e)
        total += a
    return entries, total


def _validator_error_rows(raw):
    """Run the committed PHASE_SPEND validator read-only over the pinned
    rows (CC1: reuse ``cost_lib.spend_validate_rows``, never a second
    validator)."""
    spec = importlib.util.spec_from_file_location("hh_cost_lib",
                                                  str(ROOT / COST_LIB))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    rows = [json.loads(line) for line in
            raw.decode("utf-8").splitlines() if line.strip()]
    errs = mod.spend_validate_rows(rows)
    out = set()
    for e in errs:
        m = re.match(r"row (\d+):", e)
        if not m:
            raise Refusal("PHASE_SPEND validator error with no row: %s" % e)
        out.add(int(m.group(1)))
    return rows, errs, out


def dispositions(rd):
    """The PHASE_SPEND anomalies (A1 F15, B4 F5, RC-4), each verified
    against the pinned rows before it is recorded."""
    rd.sha(PS)
    rows, errs, err_rows = _validator_error_rows(rd.raw[PS])
    spend = {i: r for i, r in enumerate(rows) if r.get("type") == "spend"}
    a, b = spend[74], spend[75]
    cyc = [spend[i] for i in (124, 125, 126)]
    fp = sum(_micros(Decimal(str(r["cost_usd"])), "usd", "fp")
             for i, r in spend.items()
             if r["phase"] == "fp" and i <= 86 and i != 75)
    checks = [
        ("D-1", a["record"] == b["record"] == "2026-11-16-fp-wc9-cost.json"
         and a["cost_usd"] == b["cost_usd"] and a["ts"] == b["ts"]),
        ("D-2", len({r["record"] for r in cyc}) == 3
         and all(r["window"] == "p4x" for r in cyc)),
        ("D-3", not any(r.get("window") == "w4" for r in spend.values())),
        ("D-4", spend[62]["cumulative_usd"] < spend[56]["cumulative_usd"]),
        ("D-6", fp == 27361929),
        ("D-7", Decimal(str(spend[129]["cumulative_usd"]))
         == Decimal("68.828421")),
        ("D-8", spend[131]["window"] == spend[137]["window"] == "dx1"
         and spend[131]["record"] == DX1_COST.rsplit("/", 1)[1]
         and spend[137]["record"] == DX1B_COST.rsplit("/", 1)[1])]
    for did, held in checks:
        if not held:
            raise Refusal("%s: the recorded anomaly does not hold in the "
                          "pinned rows" % did)

    def d(did, rows, anomaly, disposition, source):
        return {"id": did, "rows": rows, "anomaly": anomaly,
                "disposition": disposition, "source": source}

    out = [
        d("D-1", [74, 75], "window wc9 has two spend rows (row_ids %s, %s) "
          "for one cost record; spend-validate: \"row 75: window counted "
          "twice ('fp', 'wc9', 'compute')\"" % (a["row_id"], b["row_id"]),
          "counted once — inside GATE-G32's signed compute figure (line "
          "r6-fp-compute)", _ptr_entry(rd, PS, "/75/row_id")),
        d("D-2", [124, 125, 126], "three p4x spend rows fail spend-validate "
          "(\"row 125\"/\"row 126\": window counted twice ('p4', 'p4x', "
          "'compute')); row 126 carries a manual-append note",
          "three distinct provision cycles with three cost records — each "
          "counted once (line r7-x0-compute)",
          _ptr_entry(rd, PS, "/126/note")),
        d("D-3", [], "no PHASE_SPEND spend row for window w4",
          "W4 compute is taken from its committed cost record (line "
          "r6-w4-compute)", _ptr_entry(rd, W4_COST, "/estimate/total_micros")),
        d("D-4", [56, 62], "cumulative_usd is non-monotone at smoke1 "
          "(%s → %s)" % (spend[56]["cumulative_usd"],
                         spend[62]["cumulative_usd"]),
          "the ledger's cumulative_usd column is not used; this record "
          "computes its own cumulative_micros",
          _ptr_entry(rd, PS, "/62/cumulative_usd")),
        d("D-5", [130], "the R7.10 run ledger states compute \"~USD "
          "$1.34\"; the committed completion cost row records 0.578472",
          "the cost row governs (line r7-completion-compute); the "
          "run-ledger figure is not used",
          rd.value(Q(R710, "R7.10.md l.5", "compute ~USD $1.34"))[0]),
        d("D-6", [], "PHASE_SPEND spend rows through ws1r (wc9 counted "
          "once) sum to 27,361,929 µ$; GATE-G32 signed 27,367,214 µ$ "
          "(5,285 µ$ apart)", "the signed GATE-G32 figure stands for "
          "r6-fp-compute; the difference is disclosed, not resolved",
          rd.value(ROUNDS[0]["lines"][1]["amount"][0])[0]),
        d("D-7", [129], "GATE-G37's \"phase cumulative $68.828421\" is this "
          "row's compute-only running cumulative across Rounds 6 and 7",
          "never a round or program total; no line or total of this "
          "record uses it", _ptr_entry(rd, PS, "/129/cumulative_usd")),
        d("D-8", [131, 137], "window dx1 has two compute rows; spend-validate: "
          "\"row 137: window counted twice ('dx1', 'dx1', 'compute')\"; row "
          "137 is a manual append after spend-append refused it",
          "two distinct GAP-DX1 windows (R8.36 under GATE-G46, R8.36b under "
          "GATE-G49) with two cost records — each counted once (lines "
          "r8-dx1-compute and r8-dx1b-compute)",
          _ptr_entry(rd, PS, "/137/note"))]
    covered = {x for o in out for x in o["rows"]}
    missing = sorted(err_rows - covered)
    if missing:
        raise Refusal("PHASE_SPEND validator rows without a disposition: "
                      "%s (%s)" % (missing, "; ".join(errs)))
    return out


def _ptr_entry(rd, path, pointer):
    sha = rd.sha(path)
    if path not in rd.docs:
        rd.docs[path] = _parse(path, rd.raw[path])
    _resolve(rd.docs[path], pointer, path)
    return {"path": path, "pointer": pointer, "sha256": sha}


def build(pins=None):
    rd = Reader(pins)
    rounds, per_round, running = [], [], 0
    for rnd in ROUNDS:
        lines, lo_t, hi_t = [], 0, 0
        for spec in rnd["lines"]:
            srcs, amount = _sum(rd, spec["amount"])
            line = {"id": spec["id"], "component": spec["component"],
                    "window_set": spec["window_set"], "basis": spec["basis"],
                    "amount_micros": amount,
                    "envelope": _envelope(rd, spec["envelope"])}
            lo = hi = amount
            if "lo" in spec:
                s_lo, lo = _sum(rd, spec["lo"])
                s_hi, hi = _sum(rd, spec["hi"])
                line["range_micros"] = {"lo": lo, "hi": hi}
                srcs += [s for s in s_lo + s_hi if s not in srcs]
            for c in spec.get("context", []):
                e, _ = rd.value(c)
                if e not in srcs:
                    srcs.append(e)
            line["sources"] = srcs
            for k in ("note", "breach"):
                if k in spec:
                    line[k] = spec[k]
            running += amount
            line["cumulative_micros"] = running
            lo_t += lo
            hi_t += hi
            lines.append(line)
        rounds.append({"round": rnd["round"], "scope": rnd["scope"],
                       "lines": lines})
        per_round.append({"round": rnd["round"], "lo_micros": lo_t,
                          "hi_micros": hi_t, "basis_note": BASIS_NOTE})
    disp = dispositions(rd)
    inputs = [records.prefix_ref(p, rd.raw[p]) for p in sorted(rd.raw)]
    record = {
        "schema": records.SPEND_SCHEMA,
        "recorded_at": RECORDED_AT,
        "unit": "usd_micros",
        "producer": records.producer_ref(ROOT, PRODUCER),
        "rounds": rounds,
        "totals": {"per_round": per_round,
                   "program": {"lo_micros": sum(r["lo_micros"]
                                                for r in per_round),
                               "hi_micros": sum(r["hi_micros"]
                                                for r in per_round),
                               "basis_note": "Σ of the per-round lo / hi; "
                                             "model and compute bases "
                                             "differ by line — read with "
                                             "each line's basis"}},
        "dispositions": disp,
        "labels": list(records.SPEND_REQUIRED_LABELS) + [
            "\"≤ $100 for the whole first pass\" holds only for the "
            "GATE-G32 scope (W1…Ws1)",
            "Pi and Claude Code model usage in W4x is unmetered by HH, "
            "never $0",
            "PHASE_SPEND.jsonl is not edited; its anomalies are "
            "dispositioned here and in the dated correction note"],
        "inputs": inputs,
        "supersedes": {"path": V1,
                       "sha256": records.file_sha256(ROOT, V1)},
    }
    return record


def main(argv=None):
    ap = argparse.ArgumentParser(prog="spend_summary.py")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--emit", action="store_true")
    g.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    try:
        pins = None
        if a.check and (ROOT / OUT).is_file():
            committed = json.loads((ROOT / OUT).read_text())
            pins = {i["path"]: i for i in committed.get("inputs", [])
                    if isinstance(i, dict) and "bytes" in i}
        record = build(pins)
        if a.emit:
            sha = records.write_record(ROOT, OUT, record)
            print("spend_summary: wrote %s (sha256 %s)" % (OUT, sha))
            return 0
        drift = records.check_record(ROOT, OUT, record)
        if drift:
            for d in drift:
                print("spend_summary: DRIFT — %s" % d, file=sys.stderr)
            return 1
        print("spend_summary: %s recompute byte-equal" % OUT)
        return 0
    except Refusal as e:
        print("spend_summary: REFUSED — %s" % e.reason, file=sys.stderr)
        return 2
    except Exception as e:  # noqa: BLE001 — never read as drift (exit 1)
        print("spend_summary: REFUSED — unexpected %s: %s"
              % (type(e).__name__, e), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
