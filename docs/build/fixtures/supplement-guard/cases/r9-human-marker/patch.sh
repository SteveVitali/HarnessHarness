#!/usr/bin/env bash
# A Round-9 HUMAN contract carries owner/trigger/exit/withheld markers
# (HUMAN-H35 loses its Owner marker).
set -euo pipefail
python3 - "$1" <<'PY'
import sys
p = f"{sys.argv[1]}/docs/tickets/413_HUMAN-H35__dx1-rerun-accounts.md"
t = open(p).read()
assert "**Owner:**" in t
open(p, "w").write(t.replace("**Owner:**", "**Who:**", 1))
PY
