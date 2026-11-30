#!/usr/bin/env bash
# The DX1 reconcile entry (HUMAN-H28) must follow its window body (R8.36).
set -euo pipefail
python3 - "$1" <<'PY'
import sys, re
p = f"{sys.argv[1]}/docs/tickets/00_MANIFEST.md"
t = open(p).read()
h = re.search(r"^\| 397 \| `397_HUMAN-H28[^\n]*\n", t, re.M)
b = re.search(r"^\| 392 \| `392_R8.36[^\n]*\n", t, re.M)
assert h and b
t = t.replace(h.group(0), "", 1)
t = t.replace(b.group(0), h.group(0) + b.group(0), 1)
open(p, "w").write(t)
PY
