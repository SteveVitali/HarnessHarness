#!/usr/bin/env bash
# REQ-LH-006: a Round-8 HUMAN readout lands at DECLINED (the PARTIAL control's pass half).
set -euo pipefail
python3 - "$1" <<'PY'
import sys, re
ROOT = sys.argv[1]
open(f"{ROOT}/docs/build/readouts/HUMAN-H22.md", "w").write(
    "# HUMAN-H22 readout (fixture)\nStatus: DECLINED\n")
p = f"{ROOT}/docs/build/LEDGER.md"
t, n = re.subn(r"(?m)^(lastCompleted:\s+)\S+", r"\g<1>HUMAN-H22", open(p).read(), count=1)
assert n == 1
open(p, "w").write(t)
PY
