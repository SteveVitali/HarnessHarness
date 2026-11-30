#!/usr/bin/env bash
# REQ-LH-026: the `verify_at` column must be present on every id.
set -euo pipefail
python3 - "$1" <<'PY'
import sys, json
p = f"{sys.argv[1]}/docs/build/planning/2026-11-30_round8-coverage.json"
d = json.load(open(p))
c = next(c for c in d["candidates"] if c["id"] == "REQ-LC-028")
assert c["verify_at"]
del c["verify_at"]
json.dump(d, open(p, "w"), indent=1)
PY
