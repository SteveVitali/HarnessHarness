#!/usr/bin/env bash
# GATE-G49 joins SPEND_GATES (R8.36a): its contract carries the REQ-XH-004 fields.
set -euo pipefail
python3 - "$1" <<'PY'
import sys, re
p = f"{sys.argv[1]}/docs/tickets/393b_GATE-G49__dx1-second-window-spend.md"
t = open(p).read()
t2 = re.sub(r"(?i)hard-?cap formula", "cap", t)
assert t2 != t
open(p, "w").write(t2)
PY
