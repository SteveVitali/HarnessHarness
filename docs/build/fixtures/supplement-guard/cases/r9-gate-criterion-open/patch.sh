#!/usr/bin/env bash
# A `> "` criterion line whose quote is never closed carries no checkable
# quote and fails rather than passing silently (GATE-G50's worker quote).
set -euo pipefail
python3 - "$1" <<'PY'
import sys
p = f"{sys.argv[1]}/docs/tickets/402_GATE-G50__registration.md"
t = open(p).read()
old = 'which will be on high effort"\n'
assert t.count(old) == 1
open(p, "w").write(t.replace(old, "which will be on high effort\n", 1))
PY
