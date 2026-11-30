#!/usr/bin/env bash
# A fleshed paid window body whose PROV gate is not recorded PASSED → [paid-body].
# Re-anchored 2026-11-30 (R8.1, REQ-LH-005): the original patch flipped the
# manifest kind of `290_R6.32__w1-run.md` skeleton → ticket, but that window
# body has since been fleshed to `ticket` under GATE-G26 PASSED, so the stale
# literal aborted the battery. The fixture now keeps the (real) fleshed body
# and removes its PROV gate's decision rows — the same predicate from the
# other side.
set -euo pipefail
python3 - "$1" <<'PY'
import sys, re
ROOT = sys.argv[1]
m = open(f"{ROOT}/docs/tickets/00_MANIFEST.md").read()
assert "| `290_R6.32__w1-run.md` | Round 6 | ticket |" in m, "R6.32 is not a fleshed ticket"
p = f"{ROOT}/docs/build/LEDGER.md"
t = open(p).read()
t2 = re.sub(r"(?m)^\| [^|\n]+ \| GATE-G26 \|[^\n]*\n", "", t)
assert t2 != t, "GATE-G26 decision row absent"
open(p, "w").write(t2)
PY
