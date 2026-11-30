#!/usr/bin/env bash
# The .md register must list every id the .json does.
set -euo pipefail
python3 - "$1" <<'PY'
import sys, re
p = f"{sys.argv[1]}/docs/build/planning/2026-11-30_round8-coverage.md"
t = open(p).read()
t2 = re.sub(r"(?m)^\| REQ-LE-001 \| §[^\n]*\n", "", t, count=1)
assert t2 != t
open(p, "w").write(t2)
PY
