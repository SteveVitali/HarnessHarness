#!/usr/bin/env bash
# A Round-8 HUMAN contract carries owner/trigger/exit/withheld markers.
set -euo pipefail
python3 - "$1" <<'PY'
import sys
p = f"{sys.argv[1]}/docs/tickets/384_HUMAN-H24__pre-launch-acts.md"
t = open(p).read()
assert "**Withheld until done:**" in t
open(p, "w").write(t.replace("**Withheld until done:**", "**Withheld:**", 1))
PY
