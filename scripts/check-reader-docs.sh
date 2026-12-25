#!/usr/bin/env bash
# check-reader-docs.sh — R8.19 (launch spec §4.3; note 52 §D5; ADR-0472):
# the reader-docs checker. Legs scope, lexicon, jargon, numbers, commands,
# anchors, diagrams, history, quickstart, quotes and results — each in
# scripts/readerdocs.py, which holds the logic; the rules a writer follows
# are in docs/style.md. No build, no network.
#
#   check-reader-docs.sh [ROOT]         working-tree check (default: toplevel)
#   check-reader-docs.sh --head [ROOT]  committed-HEAD check in a clean clone
#                                       (the check-position.sh precedent):
#                                       uncommitted edits are never tested
# Exit 0 = green; 1 = a leg failed; 2 = usage.
set -euo pipefail

MODE=work
ROOT_ARG=""
for a in "$@"; do
  case "$a" in
    --head) MODE=head ;;
    --work) MODE=work ;;
    -*) echo "check-reader-docs: usage: check-reader-docs.sh [--head] [ROOT]" >&2; exit 2 ;;
    *) ROOT_ARG="$a" ;;
  esac
done

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [ "$MODE" = head ]; then
  SRC="${ROOT_ARG:-$(git rev-parse --show-toplevel)}"
  SHA="$(git -C "$SRC" rev-parse HEAD)"
  TMP="$(mktemp -d "${TMPDIR:-/tmp}/hh-reader-docs-head.XXXXXX")"
  trap 'rm -rf "$TMP"' EXIT
  { git clone --quiet --no-hardlinks "$SRC" "$TMP/repo" &&
    git -C "$TMP/repo" checkout --quiet "$SHA"; } \
    || { echo "check-reader-docs: FAIL — clone/checkout of $SHA failed" >&2; exit 1; }
  ROOT="$TMP/repo"
  export CHECK_READER_DOCS_LABEL="committed HEAD ${SHA:0:8} (clean clone — working-tree edits are not tested)"
else
  ROOT="${ROOT_ARG:-$(git rev-parse --show-toplevel)}"
  export CHECK_READER_DOCS_LABEL="working tree $ROOT"
fi
PYTHONDONTWRITEBYTECODE=1 python3 "$HERE/readerdocs.py" "$ROOT"
