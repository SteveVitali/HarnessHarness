#!/usr/bin/env bash
# F-03 / AC-4: an id appended through the amendments record (and remapped by
# a landed insert's ## Plan extensions line) leaves the Round-8 register legs
# (check_coverage8) silent — the launch spec and the Round-8 register are
# untouched, so the REQ-L counts and digests stay as frozen.
set -euo pipefail
python3 "$(dirname "$0")/../../amend.py" "$1" '[{"date": "2026-12-24T08:00:00Z", "authority": {"gate": "GATE-G50", "decided": "2026-12-24T07:43:11Z"}, "change": {"op": "append-id", "id": "REQ-LA-230", "owner": "R9.8"}}, {"date": "2026-12-24T09:00:00Z", "authority": {"insert": "R9.8", "plan_extension": "2026-12-24"}, "change": {"op": "remap", "id": "REQ-LA-230", "owner": "R9.10"}, "plan_extension_line": "- 2026-12-24T08:30:00Z · **fleshed** (fixture) `412_R9.8__dx1-rerun-machinery.md` (id `R9.8`)"}]'
