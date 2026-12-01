#!/usr/bin/env bash
# R8.6 (REQ-LC-106/008; ADR-0460): the evidence spec's map entry names another existing record — digest drift, never a silent pass
set -euo pipefail
python3 docs/build/fixtures/supplement-guard/relocate.py "$1" wrong docs/evidence-and-adoption-spec.md
