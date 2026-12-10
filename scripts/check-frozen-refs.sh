#!/usr/bin/env bash
# check-frozen-refs.sh — R8.31 / DOCS-7 (launch spec §7.10 REQ-LH-030, §4.3
# REQ-LC-252; note 57 C-06; ADR-0488): the refresh-repo-docs detector's broken
# references against the frozen-note classification — the launch spec's
# Appendix H (a), the R8.6 relocation census (b) and the R8.30 launch-set
# census (c). A hit in a living file fails; a hit outside (a)–(c) fails unless
# scripts/ci/doc-refs.allow dispositions it (append-only, historical,
# generated and test-input files only). Logic: scripts/docmap.py frozen-refs.
#
#   check-frozen-refs.sh [--detector REPORT] [--json OUT] [ROOT]
#
# Without --detector the detector runs over ROOT from the external
# agent-skills checkout ($AGENT_SKILLS_ROOT/skills/refresh-repo-docs/scripts/
# check-repo-docs-freshness.sh); without either the check is skipped (exit 2),
# never a pass. Exit 0 = green; 1 = a leg failed; 2 = usage or no detector.
set -euo pipefail

DET=""; JSON=""; ROOT_ARG=""
while [ $# -gt 0 ]; do
  case "$1" in
    --detector) DET="${2:?--detector needs a file}"; shift 2 ;;
    --json) JSON="${2:?--json needs a file}"; shift 2 ;;
    -*) echo "check-frozen-refs: usage: check-frozen-refs.sh [--detector REPORT] [--json OUT] [ROOT]" >&2; exit 2 ;;
    *) ROOT_ARG="$1"; shift ;;
  esac
done
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="${ROOT_ARG:-$(git rev-parse --show-toplevel)}"
if [ -z "$DET" ]; then
  TOOL="${AGENT_SKILLS_ROOT:-}/skills/refresh-repo-docs/scripts/check-repo-docs-freshness.sh"
  if [ -z "${AGENT_SKILLS_ROOT:-}" ] || [ ! -f "$TOOL" ]; then
    echo "check-frozen-refs: skipped(no detector — pass --detector REPORT or set AGENT_SKILLS_ROOT)" >&2
    exit 2
  fi
  TMP="$(mktemp -d "${TMPDIR:-/tmp}/hh-frozen-refs.XXXXXX")"
  trap 'rm -rf "$TMP"' EXIT
  DET="$TMP/repo-docs-freshness.json"
  # the detector exits 1 when it finds any broken reference; the comparison decides
  (cd "$ROOT" && REPO_DOCS_FRESHNESS_OUT="$DET" bash "$TOOL" . >/dev/null) || true
  [ -s "$DET" ] || { echo "check-frozen-refs: the detector wrote no report" >&2; exit 2; }
fi
ARGS=(frozen-refs "$ROOT" "$DET")
[ -n "$JSON" ] && ARGS+=(--json "$JSON")
PYTHONDONTWRITEBYTECODE=1 python3 "$HERE/docmap.py" "${ARGS[@]}"
