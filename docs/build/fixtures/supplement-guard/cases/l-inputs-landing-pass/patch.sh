#!/usr/bin/env bash
# AC-13 pass half: the R8.23 landing row may change the input set.
set -euo pipefail
bash "$(dirname "$0")/../../git-scratch.sh" "$1" "R8.23: LP1 landing commit (fixture)"
