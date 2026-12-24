#!/usr/bin/env bash
# F-03 / AC-4 pass half: an amendment citing a PASSED gate at its GATE
# DECISIONS timestamp, with the prev_sha256 chain intact, passes (a DF row
# moved to the deferred-beyond-Round-9 table).
set -euo pipefail
python3 "$(dirname "$0")/../../amend.py" "$1" '[{"date": "2026-12-24T08:00:00Z", "authority": {"gate": "GATE-G50", "decided": "2026-12-24T07:43:11Z"}, "change": {"op": "defer", "id": "DF-R8.10-2", "reason": "fixture ruling: stay PARTIAL"}}]'
