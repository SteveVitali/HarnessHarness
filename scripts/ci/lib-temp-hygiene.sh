#!/usr/bin/env bash
# lib-temp-hygiene.sh — R8.24a (ADR-0483): the one private-TMPDIR leftover
# check. ci.yml runs every bash/python3 script command under it, and the
# checker batteries source it for their seeded legs (CC1: one scheme).
#   bash scripts/ci/lib-temp-hygiene.sh run <label> <cmd> [arg]...
#     runs <cmd> with TMPDIR set to a new, empty private directory made
#     under $TMPDIR (or /tmp), lists what <cmd> left there, removes only
#     that private directory, and exits with <cmd>'s code — or 3 when
#     <cmd> passed but left something behind.
#   . scripts/ci/lib-temp-hygiene.sh      (sourced; defines the functions)
#     temp_hygiene_observe <label> <cmd> [arg]...
#       runs <cmd> the same way and returns 0; sets TH_RC (its exit code)
#       and TH_LEFT (the leftover paths, one per line; empty when clean).
#       TH_BASE, when set, is where the private directory is made.
#     temp_hygiene_run <label> <cmd> [arg]...   the `run` rule above.

temp_hygiene_observe() {
  local label="$1"; shift
  local base="${TH_BASE:-${TMPDIR:-/tmp}}" priv
  priv=$(mktemp -d "${base%/}/hh-temp-hygiene.XXXXXX") && TH_PRIV="$priv" || {
    echo "temp-hygiene: $label: cannot make a private TMPDIR under $base" >&2
    TH_RC=2; TH_LEFT=""; return 0; }
  TH_RC=0
  TMPDIR="$priv" "$@" || TH_RC=$?
  TH_LEFT=$(find "$priv" -mindepth 1 -maxdepth 1 | LC_ALL=C sort) || true
  if [ -n "$TH_LEFT" ]; then
    echo "temp-hygiene: $label left $(grep -c . <<<"$TH_LEFT") path(s) in its private TMPDIR:" >&2
    while IFS= read -r p; do
      echo "temp-hygiene:   $(du -sk "$p" 2>/dev/null | cut -f1) KB  ${p##*/}" >&2
    done <<<"$TH_LEFT"
  fi
  rm -rf "$priv"; TH_PRIV=""
  return 0
}

temp_hygiene_run() {
  temp_hygiene_observe "$@"
  [ "$TH_RC" -ne 0 ] && return "$TH_RC"
  [ -z "$TH_LEFT" ] || { echo "temp-hygiene: FAIL — $1 passed but left temp files behind" >&2; return 3; }
}

if [ "${BASH_SOURCE[0]}" = "$0" ]; then
  [ "${1:-}" = run ] && [ $# -ge 3 ] || {
    echo "usage: lib-temp-hygiene.sh run <label> <cmd> [arg]..." >&2; exit 2; }
  shift
  trap '[ -z "${TH_PRIV:-}" ] || rm -rf "$TH_PRIV"' EXIT  # an interrupted run
  temp_hygiene_run "$@"
fi
