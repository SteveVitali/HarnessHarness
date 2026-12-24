#!/usr/bin/env bash
# The DX1 re-run's reconcile entry (HUMAN-H37) must follow its window body
# (R9.9), which follows its spend gate (GATE-G53).
set -euo pipefail
python3 - "$1" <<'PY'
import sys, re
p = f"{sys.argv[1]}/docs/tickets/00_MANIFEST.md"
t = open(p).read()
h = re.search(r"^\| 420 \| `420_HUMAN-H37[^\n]*\n", t, re.M)
b = re.search(r"^\| 415 \| `415_R9.9[^\n]*\n", t, re.M)
assert h and b
t = t.replace(h.group(0), "", 1)
t = t.replace(b.group(0), h.group(0) + b.group(0), 1)
open(p, "w").write(t)
PY
