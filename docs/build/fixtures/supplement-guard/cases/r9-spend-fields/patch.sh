#!/usr/bin/env bash
# GATE-G53 joins SPEND_GATES: its contract carries the REQ-XH-004 readout
# fields (here the quote id is renamed away).
set -euo pipefail
python3 - "$1" <<'PY'
import sys, re
p = f"{sys.argv[1]}/docs/tickets/414_GATE-G53__dx1-rerun-spend.md"
t = open(p).read()
t2 = re.sub(r"(?i)quote id", "quote", t)
assert t2 != t
open(p, "w").write(t2)
PY
