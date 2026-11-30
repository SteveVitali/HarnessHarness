#!/usr/bin/env bash
# AC-4 control, era 7: remove the restated GATE-G39 decision row and point
# nextTicket at it — the guard routes HOLD on GATE-G39 (the pre-R8.1 state).
set -euo pipefail
python3 - "$1" <<'PY'
import sys, re
p = f"{sys.argv[1]}/docs/build/LEDGER.md"
t = open(p).read()
t2 = re.sub(r"(?m)^\| [^|\n]+ \| GATE-G39 \|[^\n]*\n", "", t)
assert t2 != t, "restated GATE-G39 row absent"
t2, n = re.subn(r"(?m)^(nextTicket:\s+)\S+", r"\g<1>GATE-G39", t2, count=1)
assert n == 1
open(p, "w").write(t2)
PY
