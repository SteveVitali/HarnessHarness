#!/usr/bin/env bash
# R8.6 (REQ-LC-106/008; ADR-0460): the experiments spec moved with no map entry — the guard hashes the stub at the logical path
set -euo pipefail
python3 docs/build/fixtures/supplement-guard/relocate.py "$1" none docs/experiments-spec.md
