#!/usr/bin/env bash
# F-03 / AC-4: an amendment that breaks the prev_sha256 chain fails (the
# second entry cites the base coverage JSON's digest, not the first entry's).
set -euo pipefail
B=$(shasum -a 256 "$1/docs/build/planning/2026-12-24_round9-coverage.json" | cut -d' ' -f1)
python3 "$(dirname "$0")/../../amend.py" "$1" '[{"date": "2026-12-24T08:00:00Z", "authority": {"gate": "GATE-G50", "decided": "2026-12-24T07:43:11Z"}, "change": {"op": "append-id", "id": "REQ-LA-230", "owner": "R9.8"}}, {"date": "2026-12-24T09:00:00Z", "authority": {"gate": "GATE-G50", "decided": "2026-12-24T07:43:11Z"}, "change": {"op": "remap", "id": "REQ-LA-230", "owner": "R9.10"}, "prev_sha256": "'"$B"'"}]'
