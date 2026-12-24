#!/usr/bin/env bash
# F-03 / AC-4: a one-byte change to a frozen Round-9 base file (the coverage
# JSON pinned by the GATE-G50 readout's item 1) fails.
set -euo pipefail
python3 - "$1" <<'PY'
import sys
p = f"{sys.argv[1]}/docs/build/planning/2026-12-24_round9-coverage.json"
t = open(p).read()
assert "registration seed" in t
open(p, "w").write(t.replace("registration seed", "Registration seed", 1))
PY
