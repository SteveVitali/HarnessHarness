#!/usr/bin/env bash
# check-changelog.sh — R8.5 (REQ-LD-134's checker; note 54 F15 step 4).
# Validates the CHANGELOG `## [<version>] — YYYY-MM-DD` section against the
# committed build memory at a ref: exact header form; every bullet cites at
# least one ticket id; every cited id is a manifest row that is not a
# skeleton/superseded/dropped row and that landed at the ref (its
# docs/build/runs/<id>.md or docs/build/readouts/<id>.md exists there; a
# GATE-… id must have passed: readout Status PASSED or SIGNED, or, when the
# readout has no Status line or there is none, a GATE DECISIONS row naming
# the gate that records PASSED and is not a pre-authorization — DF-R8.25-1).
#
#   check-changelog.sh [--root DIR] [--ref REF] [--changelog FILE] <version>
#
# REF defaults to HEAD (the release commit at tag time); --changelog reads a
# working-tree file instead of CHANGELOG.md at REF (drafting). The section
# content is R8.25's; the release runbook runs this before the tag.
# One parser home: the logic lives in scripts/changelog-candidates.py
# (--check mode), shared with the candidates join. Exit 0 ok · 1 violations
# · 2 usage/IO. Self-test: scripts/ci/test-check-changelog.sh.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/.." && pwd)"
ARGS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --root) ROOT="${2:?--root needs a directory}"; shift 2 ;;
    *) ARGS+=("$1"); shift ;;
  esac
done
command -v python3 >/dev/null || { echo "check-changelog: python3 absent" >&2; exit 2; }
exec python3 "$HERE/changelog-candidates.py" --check --root "$ROOT" ${ARGS[@]+"${ARGS[@]}"}
