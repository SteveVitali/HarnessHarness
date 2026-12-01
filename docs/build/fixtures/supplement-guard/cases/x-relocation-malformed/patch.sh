#!/usr/bin/env bash
# R8.6 (REQ-LC-106/008; ADR-0460): a truncated map line fails closed before any read
set -euo pipefail
python3 docs/build/fixtures/supplement-guard/relocate.py "$1" malformed docs/evidence-and-adoption-spec.md
