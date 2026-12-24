#!/usr/bin/env bash
# F-03 / AC-4: an amendment whose authority is not a PASSED gate at that
# GATE DECISIONS timestamp (GATE-G51 has no decision row) fails.
set -euo pipefail
python3 "$(dirname "$0")/../../amend.py" "$1" '[{"date": "2026-12-24T08:00:00Z", "authority": {"gate": "GATE-G51", "decided": "2026-12-24T07:43:11Z"}, "change": {"op": "append-id", "id": "REQ-LA-230", "owner": "R9.8"}}]'
