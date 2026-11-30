#!/usr/bin/env bash
# A Round-8 gate's criterion quote must be verbatim in the launch spec.
set -euo pipefail
python3 - "$1" <<'PY'
import sys
p = f"{sys.argv[1]}/docs/tickets/376_GATE-G44__external-acts.md"
t = open(p).read()
old = "> | **GATE-G44** (external acts: release + repository, Q-L8) | One readout"
assert old in t
open(p, "w").write(t.replace(old, "> | **GATE-G44** (external acts: release + repository, Q-L8) | Two readouts", 1))
PY
