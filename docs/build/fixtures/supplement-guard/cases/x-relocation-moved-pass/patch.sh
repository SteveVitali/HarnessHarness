#!/usr/bin/env bash
# R8.6 (REQ-LC-106/008; ADR-0460): both specs moved with correct map entries — guard output as before the move
set -euo pipefail
python3 docs/build/fixtures/supplement-guard/relocate.py "$1" entries docs/evidence-and-adoption-spec.md docs/experiments-spec.md
