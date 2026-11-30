#!/usr/bin/env bash
# AC-13 (REQ-LH-008 contributor leg): a Round-8 commit outside the landing rows
# that touches scripts/site/config/inputs.json fails the inputs leg.
set -euo pipefail
bash "$(dirname "$0")/../../git-scratch.sh" "$1" "R8.5: release tooling (fixture)"
