#!/usr/bin/env bash
# REQ-LH-043: the GAP-DX1 window stays a skeleton with no Run line.
set -euo pipefail
python3 - "$1" <<'PY'
import sys
p = f"{sys.argv[1]}/docs/tickets/392_R8.36__dx1-window.md"
t = open(p).read()
anchor = "- **Depends on:** GATE-G46"
assert anchor in t and "**Run:**" not in t
t = t.replace(anchor, anchor + "\n- **Run:** `implement-spec spec=docs/tickets/392_R8.36__dx1-window.md`", 1)
open(p, "w").write(t)
PY
