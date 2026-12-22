#!/usr/bin/env python3
"""gap_analysis_v2.py — the second hh-gap-analysis/1 producer (R8.37;
launch spec §2.4 REQ-LA-227/229, §3.4 REQ-LB-323; note 45 F12).

A new dated, write-once version of the 2026-12-02 record. ``gap_analysis``
is reused by import and never edited (the prior record pins it by sha256),
so every member it derives is recomputed from the same pinned inputs. This
version differs only in:

  * ``diagnostic`` — the frozen GAP-DX1 results record (hh-gap-dx-results/1)
    pinned by sha256, with its outcome class and reasons verbatim, its
    freeze, its all-planned bounds, the manipulation check per arm, the
    unresolved cells from its own per-task rows (each with the end class
    the sealed window record gives those slots) and its disclosure ids. The
    cause it bears on (``agent_network_restriction``) keeps the status the
    first version gave it: a diagnostic class never promotes a cause here;
  * one dated note; version metadata ``recorded_at``, ``ticket``,
    ``producer`` and ``supersedes`` (the prior version by path and sha256).

  gap_analysis_v2.py --emit | --check

Exit 0 clean, 1 drift, 2 refusal.
"""
import argparse
import collections
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extlib as X  # noqa: E402
import gap_analysis as G  # noqa: E402
from extlib import Refusal, records  # noqa: E402

NAME = "gap_analysis_v2"
PRODUCER = "scripts/external/gap_analysis_v2.py"
PRIOR = G.OUT
OUT = X.REPORTS + "2026-12-22-gap-analysis.json"
RECORDED_AT = "2026-12-22"  # date -u at authoring (R8.37); never re-read
TICKET = "394_R8.37"
DX1 = X.REPORTS + "2026-12-22-gap-dx1-g49-results-disclosed.json"
DX1_SHA = "c125122e26f5bf2cc11ed1f30d241b0e1c29ea3491a25543572f41b576953fba"
WINDOW = X.REPORTS + "2026-12-22-gap-dx1-g49-window.json"
WINDOW_SHA = "9e3a2167c054fab95bbc5e073ac83defaa6de96599b1fb712997678a27261eaa"
CAUSE = "agent_network_restriction"
LABEL = ("pre-registered diagnostic (note 45 F12) on three tasks, one "
         "harness, one route; its class and reasons are verbatim from the "
         "frozen results record; the cause it bears on keeps its candidate "
         "status unless the outcome is separated")


def diagnostic(dx, window):
    """The ``diagnostic`` member, every value read from the two records."""
    if dx.get("schema") != "hh-gap-dx-results/1" or \
            (dx.get("freeze") or {}).get("state") != "frozen":
        raise Refusal("refused{dx1_results_not_frozen}")
    ends = collections.Counter()
    for f in window["finals"]:
        if f.get("pass") is None:
            stop = (f.get("doc") or {}).get("stop_facts") or {}
            ends[(f["task"], f["arm"], stop.get("class") or "unrecorded")] += 1
    unresolved = []
    for t in dx["per_task"]:
        for arm in ("A", "B"):
            n = t[arm]["unresolved"]
            if n:
                end = sorted("%s x%d" % (c, k) for (task, a, c), k
                             in ends.items() if (task, a) == (t["task"], arm))
                unresolved.append({"task": t["task"], "set": t["set"],
                                   "arm": arm, "slots": n, "end": end})
    return {"id": "GAP-DX1", "cause": CAUSE,
            "record": {"path": DX1, "sha256": DX1_SHA},
            "outcome": dx["outcome"], "reasons": dx["reasons"],
            "freeze": dx["freeze"],
            "all_planned_bounds": dx["all_planned_bounds"],
            "manipulation_check": {a: dx["manipulation_check"][a]["holds"]
                                   for a in ("A", "B")},
            "unresolved": unresolved,
            "disclosures": [d["id"] for d in dx.get("disclosures", [])],
            "label": LABEL}


def build(inp):
    prior = inp.read(PRIOR)
    dx = inp.doc(DX1, DX1_SHA)
    window = inp.doc(WINDOW, WINDOW_SHA)
    inp.read(G.PRODUCER)
    rec = G.build(inp)  # reads the prior inputs; its refs include ours
    diag = diagnostic(dx, window)
    cells = "; ".join("arm %s %s: %d unresolved (%s)" % (
        u["arm"], u["task"], u["slots"], ", ".join(u["end"]))
        for u in diag["unresolved"]) or "none"
    rec.update({
        "recorded_at": RECORDED_AT, "ticket": TICKET,
        "producer": records.producer_ref(X.ROOT, PRODUCER),
        "supersedes": {"path": PRIOR, "sha256": records.sha256_hex(prior)},
        "diagnostic": diag,
        "dated_notes": rec["dated_notes"] + [{
            "at": RECORDED_AT, "text":
            "GAP-DX1 (the note 45 F12 diagnostic) reported %s. Unresolved "
            "cells: %s. The cause %s keeps its candidate status; the "
            "diagnostic's disclosures are %s."
            % (diag["outcome"], cells, CAUSE,
               ", ".join(diag["disclosures"]) or "none")}],
    })
    return rec


def main(argv=None):
    ap = argparse.ArgumentParser(prog="gap_analysis_v2.py")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--emit", action="store_true")
    g.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)

    def go():
        rec = build(X.Inputs(record=X.committed(OUT) if a.check else None))
        errs = records.validate_gap_analysis(rec)
        if errs:
            raise Refusal("codec: %s" % "; ".join(errs[:4]))
        if a.check:
            return X.drift(NAME, OUT, rec)
        print("%s: wrote %s (sha256 %s)" % (NAME, OUT, X.emit(OUT, rec)))
        return 0
    return X.run(NAME, go)


if __name__ == "__main__":
    sys.exit(main())
