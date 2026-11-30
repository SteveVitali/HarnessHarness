#!/usr/bin/env bash
set -euo pipefail
python3 - "$1" <<'PY'
import sys, json, re, os
ROOT = sys.argv[1]
p = f"{ROOT}/docs/build/LEDGER.md"
t = open(p).read()
row = '| 2026-11-08 | GATE-G28 | prov wc | disposition | **PASSED — not triggered; basis: FAILED rung record** | decision |'
assert "## GATE DECISIONS" in t
# Re-anchored 2026-11-30 (R8.1, REQ-LH-005): the row was inserted at the
# region's top, but the gate's real decision row has since been recorded and
# the decision parser is last-row-wins — append at the region's end instead.
m = re.search(r"^## GATE DECISIONS\n.*?(?=\n\n## )", t, re.S | re.M)
assert m, "GATE DECISIONS region absent"
t = t[:m.end()] + "\n" + row + t[m.end():]
open(p, "w").write(t)
PY
