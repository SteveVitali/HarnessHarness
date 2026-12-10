#!/usr/bin/env bash
# check-mode-map.sh — R8.31 / DOCS-7 (launch spec §4.3 REQ-LC-232, alias
# REQ-LC-023; ADR-0488): docs/README.md's mode map is complete. Legs
# vocabulary, resolve, complete and required — each described in
# scripts/docmap.py, which holds the logic. No build, no network.
#
#   check-mode-map.sh [ROOT]         working-tree check (default: toplevel)
#   check-mode-map.sh --head [ROOT]  committed-HEAD check in a clean clone
#                                    (uncommitted edits are never the tested HEAD)
# Exit 0 = green; 1 = a leg failed; 2 = usage.
set -euo pipefail

MODE=work
ROOT_ARG=""
for a in "$@"; do
  case "$a" in
    --head) MODE=head ;;
    --work) MODE=work ;;
    -*) echo "check-mode-map: usage: check-mode-map.sh [--head] [ROOT]" >&2; exit 2 ;;
    *) ROOT_ARG="$a" ;;
  esac
done

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [ "$MODE" = head ]; then
  SRC="${ROOT_ARG:-$(git rev-parse --show-toplevel)}"
  SHA="$(git -C "$SRC" rev-parse HEAD)"
  TMP="$(mktemp -d "${TMPDIR:-/tmp}/hh-mode-map-head.XXXXXX")"
  trap 'rm -rf "$TMP"' EXIT
  { git clone --quiet --no-hardlinks "$SRC" "$TMP/repo" &&
    git -C "$TMP/repo" checkout --quiet "$SHA"; } \
    || { echo "check-mode-map: FAIL — clone/checkout of $SHA failed" >&2; exit 1; }
  ROOT="$TMP/repo"
  LABEL="committed HEAD ${SHA:0:8} (clean clone — working-tree edits are not tested)"
else
  ROOT="${ROOT_ARG:-$(git rev-parse --show-toplevel)}"
  LABEL="working tree $ROOT"
fi
PYTHONDONTWRITEBYTECODE=1 python3 "$HERE/docmap.py" mode-map "$ROOT" "$LABEL"
