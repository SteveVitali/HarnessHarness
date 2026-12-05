#!/usr/bin/env python3
"""hf_reference_v2.py — the second hh-external-reference/1 producer (R8.21b;
launch spec §2.2 REQ-LA-107/115, §3.3 REQ-LB-208/237, §3.4 REQ-LB-307/325;
DF-R8.17-1; ADR-0475).

A new dated, write-once version of the 2026-12-02 record, derived offline
from that record's own facts (same release v0.1.12, per-task counts, seeds
and shared index streams). It differs from the prior version only in:

  * every paired effort difference is computed as low − high, the sign of
    the HH P4-C packet's V1 − baseline contrast (REQ-LA-107, REQ-LB-237) —
    computed from the counts, never by negating a recorded value;
  * two method-differences cells are reworded so the site lexicon admits
    them (REQ-LB-208 ``replicat*``, REQ-LA-004 ``ties``), keeping their
    source meaning (note 44 F4/F7);
  * version metadata: ``recorded_at``, ``ticket``, ``producer`` and the
    ``supersedes`` pointer to the prior version.

``hf_reference.py`` is reused by import and never edited: the prior record
pins it by sha256, so an edit would break that record's own recompute.

  hf_reference_v2.py --write          derive from the prior record's facts
                                      and write this version (write-once)
  hf_reference_v2.py --check-offline  CI: recompute this version byte for
                                      byte and bound its difference from
                                      the prior version

Exit 0 clean, 1 drift, 2 refusal.
"""
import argparse
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extlib as X  # noqa: E402
import hf_reference as HF  # noqa: E402
from extlib import Refusal, records  # noqa: E402

NAME = "hf_reference_v2"
PRODUCER = "scripts/external/hf_reference_v2.py"
PRIOR = HF.OUT
OUT = X.REPORTS + "2026-12-05-hf-external-reference.json"
RECORDED_AT = "2026-12-05"  # date -u at authoring (R8.21b); never re-read
TICKET = "368b_R8.21b"
CONTRAST = "low − high"
# (row, column): (the prior words, the reworded words) — same meaning
REWORD = {
    (1, "hh_p2"): ("5 replicate slots", "5 repeat slots"),
    (13, "hf"): ("equal-task mean; Wilson cell interval; paired bootstrap "
                 "(2,000 resamples) for board ties",
                 "equal-task mean; Wilson cell interval; paired bootstrap "
                 "(2,000 resamples) to decide whether two board entries "
                 "differ"),
}


def streams(sets):
    """The prior producer's shared index streams, one per task set (its
    seed string and draw count; ``hf_reference.derive``)."""
    return {s["id"]: X.index_stream(
        "%s:%s:%d" % (HF.SEED, s["id"].replace("P4-C", "P4C"),
                      len(s["tasks"])), len(s["tasks"]), HF.DRAWS)
            for s in sets}


def low_minus_high(prior):
    """Every paired difference of ``prior`` as low − high, computed by the
    prior producer's own ``paired`` from the per-task counts with the
    operands in that order, over the same shared stream. Each pair of
    ``prior`` (high − low) is recomputed on that stream first and must
    equal it — a guard that this module's copy of the stream seed rule
    (``streams``) is the prior producer's. A refused pair (no counts)
    keeps its refusal and takes the new label only if it carries no
    value."""
    st = streams(prior["task_sets"])
    rows = {(c["harness"], c["effort"], s["set"]): s["per_task"]
            for c in prior["cells"] if c["state"] == "computed"
            for s in c["sets"]}
    out = []
    for p in prior["paired_differences"]:
        hi = rows.get((p["harness"], "high", p["set"]))
        lo = rows.get((p["harness"], "low", p["set"]))
        if not (hi and lo):
            if p.get("state") == "computed" or "diff_ppm" in p:
                raise Refusal("refused{pair_without_counts:%s/%s}"
                              % (p["set"], p["harness"]))
            out.append(dict(p, contrast=CONTRAST))
            continue
        old = dict(HF.paired(hi, lo, st[p["set"]]), set=p["set"],
                   harness=p["harness"], contrast=p["contrast"])
        if old != p:
            raise Refusal("refused{prior_pair_not_recomputed:%s/%s}"
                          % (p["set"], p["harness"]))
        out.append(dict(HF.paired(lo, hi, st[p["set"]]), set=p["set"],
                        harness=p["harness"], contrast=CONTRAST))
    return out


def reworded(method):
    m = copy.deepcopy(method)
    for (i, col), (was, now) in sorted(REWORD.items()):
        if m[i][col] != was:
            raise Refusal("refused{cell_not_the_prior_words:"
                          "/method_differences/%d/%s}" % (i, col))
        m[i][col] = now
    return m


def derive(cells, ingest, inp):
    """This version from ingest facts: the prior producer's derivation,
    then the three permitted differences (module docstring)."""
    rec = HF.derive(cells, ingest, inp)
    rec.update(
        recorded_at=RECORDED_AT, ticket=TICKET,
        paired_differences=low_minus_high(rec),
        method_differences=reworded(rec["method_differences"]),
        producer=records.producer_ref(X.ROOT, PRODUCER),
        supersedes={"path": PRIOR,
                    "sha256": records.file_sha256(X.ROOT, PRIOR)})
    return rec


# JSON pointers this version may differ at from the prior (deliverable 1)
ALLOWED = ("/recorded_at", "/ticket", "/producer/path", "/producer/sha256",
           "/supersedes/path", "/supersedes/sha256",
           "/method_differences/1/hh_p2", "/method_differences/13/hf")
PAIR_MEMBERS = ("contrast", "diff_ppm", "interval/lo_ppm", "interval/hi_ppm")
EMPTY = object()


def leaves(o, ptr=""):
    """(pointer, leaf) pairs; an empty object or list is a leaf of its
    own, so an added empty container is a difference too."""
    if isinstance(o, (dict, list)) and not o:
        yield ptr, ("{}" if isinstance(o, dict) else "[]", EMPTY)
    elif isinstance(o, dict):
        for k in sorted(o):
            yield from leaves(o[k], "%s/%s" % (ptr, k))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from leaves(v, "%s/%d" % (ptr, i))
    else:
        yield ptr, o


def delta(prior, rec):
    """The pointers at which ``rec`` differs from ``prior`` outside the
    permitted set — a non-empty list is a stop (contract § Stop)."""
    a, b = dict(leaves(prior)), dict(leaves(rec))
    pair = tuple("/paired_differences/%d/%s" % (i, m) for i in range(len(
        prior["paired_differences"])) for m in PAIR_MEMBERS)
    return [p for p in sorted(set(a) | set(b)) if a.get(p, a) != b.get(p, b)
            and p not in ALLOWED and p not in pair]


def prior_record():
    prior = X.committed(PRIOR)
    if prior is None:
        raise Refusal("refused{prior_absent:%s}" % PRIOR)
    records.check(prior, PRIOR)
    return prior


def build():
    """Derived offline from the prior record's own facts (``facts_of``);
    the inputs re-read at the prior record's pins."""
    prior = prior_record()
    rec = derive(HF.facts_of(prior), prior["ingest"],
                 X.Inputs(record=prior))
    records.check(rec, OUT)
    if low_minus_high(prior) != rec["paired_differences"]:
        raise Refusal("refused{pairs_not_the_committed_prior}")
    bad = delta(prior, rec)
    if bad:
        raise Refusal("refused{differs_beyond_sign_cells_metadata:%s}"
                      % ",".join(bad[:4]))
    return rec


def check_offline():
    rec = X.committed(OUT)
    if rec is None:
        raise Refusal("refused{record_absent:%s}" % OUT)
    records.check(rec, OUT)
    return X.drift(NAME, OUT, build())


def main(argv=None):
    ap = argparse.ArgumentParser(prog="hf_reference_v2.py")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--write", action="store_true")
    g.add_argument("--check-offline", action="store_true")
    a = ap.parse_args(argv)

    def go():
        if a.check_offline:
            return check_offline()
        sha = X.emit(OUT, build())
        print("%s: wrote %s (sha256 %s)" % (NAME, OUT, sha))
        return 0
    return X.run(NAME, go)


if __name__ == "__main__":
    sys.exit(main())
