#!/usr/bin/env bash
# RI-03 as read for Round 9: a Round-9 commit outside R9.11 (and outside a
# gated correction-only insert) that touches scripts/site/config/inputs.json
# fails the inputs leg.
set -euo pipefail
bash "$(dirname "$0")/../../git-scratch.sh" "$1" "R9.3: site renders (fixture)"
