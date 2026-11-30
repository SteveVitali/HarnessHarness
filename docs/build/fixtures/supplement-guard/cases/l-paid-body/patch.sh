#!/usr/bin/env bash
# Flesh the GAP-DX1 window body while GATE-G46 is not recorded PASSED.
set -euo pipefail
python3 - "$1" <<'PY'
import sys
p = f"{sys.argv[1]}/docs/tickets/00_MANIFEST.md"
t = open(p).read()
old = "| `392_R8.36__dx1-window.md` | Round 8 | skeleton |"
assert old in t
open(p, "w").write(t.replace(old, "| `392_R8.36__dx1-window.md` | Round 8 | ticket |", 1))
PY
