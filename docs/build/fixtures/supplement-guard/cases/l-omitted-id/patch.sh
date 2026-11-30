#!/usr/bin/env bash
# Drop one Appendix A id from the Round-8 register → [omitted-id].
set -euo pipefail
python3 - "$1" <<'PY'
import sys, json
p = f"{sys.argv[1]}/docs/build/planning/2026-11-30_round8-coverage.json"
d = json.load(open(p))
n = len(d["candidates"])
d["candidates"] = [c for c in d["candidates"] if c["id"] != "REQ-LE-001"]
assert len(d["candidates"]) == n - 1
json.dump(d, open(p, "w"), indent=1)
PY
