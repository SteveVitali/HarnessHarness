#!/usr/bin/env bash
# run-fixtures.sh — negative-fixture battery for hh-supplement-guard/1 (R5.1).
#
# Each cases/<name>/patch.sh mutates a scratch copy of the guard's real inputs;
# cases/<name>/expected.txt names the fatal diagnostic code the guard MUST emit
# (and exit 1). The guard reads existing records and never writes build state:
# mutations happen only under mktemp sandboxes. The stock checker input is the
# committed stand-in checker-green.json — a fixture, not a live validation run.
#
# 2026-11-30 (R8.1, REQ-LH-005): the runner copies every input guard 1.2.0
# reads (incl. docs/launch-spec.md and the Round-8 register) and applies a
# per-case ERA synthesis (era.py) so earlier-round cases replay their recorded
# boundary at any later chain position: `x-*`/`round6-*` → era 6, `g39-*` →
# era 7, `l-*` → era 8 (Round-8 cases); other (Round-5) cases pin their own
# round in patch.sh. A case dir may also hold `route.txt` — a substring the
# printed `route:` line must contain (route expectations, e.g. HOLD). A patch
# that fails its own assertion is reported as that case's failure and the
# battery continues (it no longer aborts the run). Matches read here-strings,
# never `printf | grep -q`: under pipefail an early grep exit can SIGPIPE the
# printf and fail a matching case (observed on large outputs).

set -euo pipefail
cd "$(dirname "$0")/../../../.."

GUARD=docs/build/tools/supplement_guard.py
FIXDIR=docs/build/fixtures/supplement-guard
GREEN="$FIXDIR/checker-green.json"

fail=0; pass=0
for case_dir in "$FIXDIR"/cases/*; do
  name=$(basename "$case_dir")
  expected=$(head -1 "$case_dir/expected.txt" | tr -d '[:space:]')
  root=$(mktemp -d "${TMPDIR:-/tmp}/supguard-${name}.XXXXXX")
  mkdir -p "$root/docs/build/planning" "$root/docs/build/readouts" "$root/docs/tickets" \
         "$root/docs/research" "$root/docs/design"
  cp docs/evidence-and-adoption-spec.md docs/experiments-spec.md docs/launch-spec.md \
     "$root/docs/"
  cp docs/tickets/*.md "$root/docs/tickets/"
  cp docs/research/*.md "$root/docs/research/" 2>/dev/null || true
  cp docs/design/*.md "$root/docs/design/" 2>/dev/null || true
  cp docs/build/LEDGER.md docs/build/BUILD_INDEX.md "$root/docs/build/"
  cp docs/build/planning/2026-10-30_evidence-coverage.md \
     docs/build/planning/2026-10-30_evidence-coverage.json \
     docs/build/planning/2026-10-30_evidence-legacy-baseline.json \
     docs/build/planning/2026-11-07_round6-coverage.md \
     docs/build/planning/2026-11-07_round6-coverage.json \
     docs/build/planning/2026-11-07_round6-decomposition.md \
     docs/build/planning/2026-11-30_round8-coverage.md \
     docs/build/planning/2026-11-30_round8-coverage.json \
     "$root/docs/build/planning/"
  cp docs/build/readouts/*.md "$root/docs/build/readouts/"
  # 2026-12-01 (R8.6, REQ-LC-106/107; ADR-0460): copy the relocation map and
  # every moved record to its new path (the old paths above then hold stubs);
  # register values and digest keys stay logical (relocation.py, CC1).
  python3 docs/build/tools/relocation.py copy-moved . "$root"
  case "$name" in
    x-*|round6-*) python3 "$FIXDIR/era.py" "$root" 6 ;;
    g39-*) python3 "$FIXDIR/era.py" "$root" 7 ;;
    l-*) python3 "$FIXDIR/era.py" "$root" 8 ;;
  esac
  checker="$GREEN"
  [ -f "$case_dir/checker.json" ] && checker="$case_dir/checker.json"
  if ! perr=$(bash "$case_dir/patch.sh" "$root" 2>&1); then
    echo "  ✗ $name — patch.sh failed: $(printf '%s' "$perr" | tail -1)" >&2
    fail=$((fail + 1)); rm -rf "$root"; continue
  fi
  out=$(python3 "$GUARD" --root "$root" --checker-json "$checker" 2>&1) && rc=0 || rc=$?
  if [ -f "$case_dir/route.txt" ] && \
     ! grep -qF "route: $(head -1 "$case_dir/route.txt")" <<< "$out"; then
    echo "  ✗ $name — route line lacks '$(head -1 "$case_dir/route.txt")'" >&2
    printf '%s\n' "$out" | grep -F 'route:' >&2 || true
    fail=$((fail + 1))
  elif [ "$expected" = "PASS" ]; then
    # positive case: the mutated scratch tree must still pass (exit 0)
    if [ "$rc" -eq 0 ]; then
      echo "  ✓ $name — accepted (verdict PASS)"
      pass=$((pass + 1))
    else
      echo "  ✗ $name — expected exit 0 PASS, got rc=$rc" >&2
      printf '%s\n' "$out" | tail -15 >&2
      fail=$((fail + 1))
    fi
  # grep -F: the bracketed code is a literal, never a regex character class
  # (R5.2 repair — "\[$expected\]" matched any listed char, so a wrong
  # diagnostic could satisfy a case).
  elif [ "$rc" -eq 1 ] && grep -qF "[$expected]" <<< "$out"; then
    echo "  ✓ $name — rejected with [$expected]"
    pass=$((pass + 1))
  else
    echo "  ✗ $name — expected exit 1 + [$expected], got rc=$rc" >&2
    printf '%s\n' "$out" | tail -15 >&2
    fail=$((fail + 1))
  fi
  rm -rf "$root"
done
echo "run-fixtures: $pass accepted/rejected as expected, $fail failures"
[ "$fail" -eq 0 ]
