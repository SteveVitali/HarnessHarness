#!/usr/bin/env bash
# Re-anchored 2026-11-30 (R8.1, REQ-LH-005): the inserted id was `R7.1` at
# seq 325a — both now real chain rows (Round 7's R7.1; the Round-6 addendum's
# 325a), so the case also tripped [chain-id]. A fresh later-round id keeps the
# single intended diagnostic.
set -euo pipefail
python3 - "$1" <<'PY'
import sys, json, re, os
ROOT = sys.argv[1]
p = f"{ROOT}/docs/tickets/00_MANIFEST.md"
t = open(p).read()
m = re.search(r"^\| 325 \| `325_DOC6.1__docs.md` \|[^\n]*$", t, re.M)
assert m
t = t.replace(m.group(0), m.group(0) +
    "\n| 325z | `325z_R7.99__later-tranche.md` | Round 6 | ticket | later tranche | — |", 1)
open(p, "w").write(t)
open(f"{ROOT}/docs/tickets/325z_R7.99__later-tranche.md", "w").write(
    "# R7.99 later\n- **Depends on:** R6.1\n")
PY
