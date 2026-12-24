#!/usr/bin/env bash
# F-03 / AC-4: an amendment citing an insert with no `## Plan extensions`
# line of that date naming it fails.
set -euo pipefail
python3 "$(dirname "$0")/../../amend.py" "$1" '[{"date": "2026-12-24T08:00:00Z", "authority": {"insert": "R9.8", "plan_extension": "2026-12-24"}, "change": {"op": "append-id", "id": "REQ-LA-230", "owner": "R9.8"}}]'
