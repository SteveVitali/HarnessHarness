#!/usr/bin/env bash
# R8.6 (REQ-LC-107; ADR-0460): the evidence spec moved behind a stand-in stub
# with a correct map entry — the plan still EMITs and its input_digests stay
# keyed by the logical path (shared fixture helper; the committed envelopes and
# transcripts are untouched).
set -euo pipefail
python3 docs/build/fixtures/supplement-guard/relocate.py "$1" entries \
  docs/evidence-and-adoption-spec.md
