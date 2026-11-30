#!/usr/bin/env bash
# GATE-G46 joins SPEND_GATES: its contract carries the REQ-XH-004 fields.
set -euo pipefail
python3 - "$1" <<'PY'
import sys, re
p = f"{sys.argv[1]}/docs/tickets/391_GATE-G46__dx1-spend.md"
t = open(p).read()
t2 = re.sub(r"(?i)hard-?cap formula", "cap", t)
assert t2 != t
open(p, "w").write(t2)
PY
