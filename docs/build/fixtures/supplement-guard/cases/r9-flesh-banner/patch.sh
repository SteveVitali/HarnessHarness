#!/usr/bin/env bash
# F-05: a Round-9 skeleton's BM-TICKET-03 banner must name the fleshing gate
# the frozen plan's fleshing paragraph gives it (R9.8: GATE-G51).
set -euo pipefail
python3 - "$1" <<'PY'
import sys
p = f"{sys.argv[1]}/docs/tickets/412_R9.8__dx1-rerun-machinery.md"
t = open(p).read()
old = "the body is written after **GATE-G51**"
assert old in t
open(p, "w").write(t.replace(old, "the body is written after **GATE-G52**", 1))
PY
