#!/usr/bin/env bash
# AC-12 (SR-21): give a cross-owned merged-with alias its TARGET's owner — the
# Round-6 "alias inherits the target's owner" rule must not hold in Round 8.
set -euo pipefail
python3 - "$1" <<'PY'
import sys, json
p = f"{sys.argv[1]}/docs/build/planning/2026-11-30_round8-coverage.json"
d = json.load(open(p))
c = next(c for c in d["candidates"] if c["id"] == "REQ-LC-028")
assert c["primary"] == "R8.1" and c["target_primary"] == "GATE-G40"
c["primary"] = c["target_primary"]
c["primary_file"] = "docs/tickets/345_GATE-G40__bootstrap.md"
c["primary_kind"] = "gate"
json.dump(d, open(p, "w"), indent=1)
PY
