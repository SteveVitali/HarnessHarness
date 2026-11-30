#!/usr/bin/env bash
# Launch spec §0.6 / RI-14: a marker alias (GATE-LP1 = GATE-G43) never becomes
# a chain id.
set -euo pipefail
python3 - "$1" <<'PY'
import sys
ROOT = sys.argv[1]
p = f"{ROOT}/docs/tickets/00_MANIFEST.md"
t = open(p).read()
old = "| 370 | `370_GATE-G43__lp1-publication.md` | Round 8 | gate |"
assert old in t
t = t.replace(old, "| 370 | `370_GATE-LP1__lp1-publication.md` | Round 8 | gate |", 1)
open(p, "w").write(t)
import shutil
shutil.copy(f"{ROOT}/docs/tickets/370_GATE-G43__lp1-publication.md",
            f"{ROOT}/docs/tickets/370_GATE-LP1__lp1-publication.md")
PY
