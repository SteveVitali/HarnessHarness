#!/usr/bin/env bash
# Pass half: the Round-9 landing row R9.11 may change the input set.
set -euo pipefail
bash "$(dirname "$0")/../../git-scratch.sh" "$1" "R9.11: landing commit (fixture)"
