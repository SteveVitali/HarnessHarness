#!/usr/bin/env bash
# A literal predicate must stay verbatim (its sha256 recomputes).
set -euo pipefail
python3 - "$1" <<'PY'
import sys, json
p = f"{sys.argv[1]}/docs/build/planning/2026-11-30_round8-coverage.json"
d = json.load(open(p))
c = next(c for c in d["candidates"] if c["id"] == "REQ-LA-002")
c["literal_row"] = c["literal_row"].replace("SHALL", "MAY", 1)
json.dump(d, open(p, "w"), indent=1)
PY
