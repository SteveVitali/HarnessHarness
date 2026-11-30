#!/usr/bin/env bash
# A Round-6 window skeleton must never carry a Run line → [skeleton].
# Re-anchored 2026-11-30 (R8.1, REQ-LH-005): every Round-6 window body has
# since been fleshed skeleton → ticket (their contracts now carry Run lines),
# so the case restores R6.32's manifest kind to `skeleton` — a skeleton whose
# contract carries a Run line, the predicate this case was written for.
set -euo pipefail
python3 - "$1" <<'PY'
import sys
p = f"{sys.argv[1]}/docs/tickets/00_MANIFEST.md"
t = open(p).read()
old = "| `290_R6.32__w1-run.md` | Round 6 | ticket |"
assert old in t, "R6.32 is not a fleshed ticket row"
open(p, "w").write(t.replace(old, "| `290_R6.32__w1-run.md` | Round 6 | skeleton |", 1))
c = f"{sys.argv[1]}/docs/tickets/290_R6.32__w1-run.md"
assert "- **Run:**" in open(c).read(), "fleshed R6.32 contract lacks its Run line"
PY
