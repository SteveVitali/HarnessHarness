#!/usr/bin/env bash
# clone-timing.sh — R8.29 (REQ-LE-128, REQ-LE-129, REQ-LD-011; note 56 F8):
# the clean-clone timing protocol on macOS and a local Linux container —
# release, full and code-only paths, three sequential samples per cell —
# and its hh-clone-timing/1 record. The logic and its documentation live
# in scripts/launch/clonetiming.py.
#
#   clone-timing.sh run [--platform macos|linux]… [--path release|full|code-only]…
#                       [--samples 3] [--ci-run ID] [--out REL] [--work DIR]
#   clone-timing.sh check RECORD       validate a record (CI runs this)
#   clone-timing.sh run-block README   the quickstart lines the run phase executes
#
# Exit 0 ok, 1 a failed sample or an invalid record, 2 usage or refusal.
set -euo pipefail
exec python3 "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/clonetiming.py" "$@"
