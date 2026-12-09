#!/usr/bin/env bash
# Any byte change to the frozen launch spec → [frozen-source]. Since R8.30
# the spec lives at its program path; the byte change goes where the guard
# reads it, resolved through the scratch tree's relocation map (ADR-0460).
set -euo pipefail
printf '\n' >> "$1/$(python3 docs/build/tools/relocation.py resolve "$1" docs/launch-spec.md)"
