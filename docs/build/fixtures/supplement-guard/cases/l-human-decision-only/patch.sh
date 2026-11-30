#!/usr/bin/env bash
# REQ-LH-006: a Round-8 HUMAN row lands only by its readout (DONE/DECLINED) —
# a decision row without a readout does not land it.
set -euo pipefail
python3 - "$1" <<'PY'
import sys, re
ROOT = sys.argv[1]
p = f"{ROOT}/docs/build/LEDGER.md"
t = open(p).read()
m = re.search(r"^## GATE DECISIONS\n.*?(?=\n\n## )", t, re.S | re.M)
row = ('| 2026-01-01T00:00:00Z | HUMAN-H22 | merge checkpoint 1 (fixture) | disposition | '
       '"merged" (fixture) | **DONE** | decision |')
t = t[:m.end()] + "\n" + row + t[m.end():]
t, n = re.subn(r"(?m)^(lastCompleted:\s+)\S+", r"\g<1>HUMAN-H22", t, count=1)
assert n == 1
open(p, "w").write(t)
PY
