#!/usr/bin/env bash
# check-claims-trace.sh — R8.12: the claims-traceability audit (launch
# spec §6.3 REQ-LE-115…124; ADR-0465); logic in scripts/claims/trace.py.
#   check-claims-trace.sh [--head] [--surface [KIND=]PATH]… [--render [KIND=]PATH]
#                         [--verify-record RECORD] [--no-default] [--no-site] [ROOT]
# --head audits committed HEAD in a clean clone (the check-site.sh
# precedent); the record still lands in the caller's docs/build/reports/
# launch/, or at a caller's --out (R8.24a). Exit 0 pass, 1 a leg failed or
# the record is invalid, 2 usage.
set -euo pipefail

MODE=work
ARGS=()
ROOT_ARG=""
HAS_OUT=0
while [ $# -gt 0 ]; do
  case "$1" in
    --head) MODE=head ;;
    --surface|--render|--verify-record|--out)
      [ $# -ge 2 ] || { echo "check-claims-trace: $1 needs a value" >&2; exit 2; }
      p="${2#*=}"; v="$2"  # a path is read from where the caller gave it
      [ -e "$p" ] && v="${2%"$p"}$(cd "$(dirname "$p")" && pwd)/$(basename "$p")"
      [ "$1" = --out ] && HAS_OUT=1
      ARGS+=("$1" "$v"); shift ;;
    --no-default|--no-site) ARGS+=("$1") ;;
    -*) sed -n '4,5p' "$0" | sed 's/^# */usage: /' >&2; exit 2 ;;
    *) ROOT_ARG="$1" ;;
  esac
  shift
done

SRC="${ROOT_ARG:-$(git rev-parse --show-toplevel)}"
SRC="$(cd "$SRC" && pwd)"
ROOT="$SRC"
OUT=()
if [ "$MODE" = head ]; then
  SHA="$(git -C "$SRC" rev-parse HEAD)"
  TMP="$(mktemp -d "${TMPDIR:-/tmp}/hh-claims-head.XXXXXX")"
  trap 'rm -rf "$TMP"' EXIT
  { git clone --quiet --no-hardlinks "$SRC" "$TMP/repo" &&
    git -C "$TMP/repo" checkout --quiet "$SHA"; } \
    || { echo "check-claims-trace: FAIL — clone/checkout of $SHA" >&2; exit 1; }
  ROOT="$TMP/repo"
  [ "$HAS_OUT" -eq 1 ] || OUT=(--out "$SRC/docs/build/reports/launch")
  echo "check-claims-trace: committed HEAD ${SHA:0:8} (clean clone — working-tree edits are not audited)"
fi
PY=(python3 "$ROOT/scripts/claims/trace.py" ${ARGS[@]+"${ARGS[@]}"} ${OUT[@]+"${OUT[@]}"} "$ROOT")
[ "$MODE" = head ] || exec "${PY[@]}"
rc=0; "${PY[@]}" || rc=$?  # --head: no exec, so the EXIT trap removes the clone
exit "$rc"
