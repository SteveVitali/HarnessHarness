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
#
# 2026-12-24 (R9.2, guard 1.4.0; ADR-0510): the runner also copies the frozen
# Round-9 planning base and, when present, its amendments record; `r9-*` cases
# → era 9 (the R9.3 dispatch boundary). A case dir may also hold `absent.txt`
# — a diagnostic code the output must NOT carry (e.g. `skeleton-body` on a
# `paid-body` case, so the two codes stay distinct).

set -euo pipefail
cd "$(dirname "$0")/../../../.."

GUARD=docs/build/tools/supplement_guard.py
FIXDIR=docs/build/fixtures/supplement-guard
GREEN="$FIXDIR/checker-green.json"

mkroot() {  # $1 = scratch root: a copy of every input the guard reads
  local root="$1"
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
     docs/build/planning/2026-12-24_round9-decomposition.md \
     docs/build/planning/2026-12-24_round9-coverage.md \
     docs/build/planning/2026-12-24_round9-coverage.json \
     docs/build/planning/2026-12-24_round9-review.md \
     "$root/docs/build/planning/"
  if [ -f docs/build/planning/2026-12-24_round9-amendments.jsonl ]; then
    cp docs/build/planning/2026-12-24_round9-amendments.jsonl "$root/docs/build/planning/"
  fi
  cp docs/build/readouts/*.md "$root/docs/build/readouts/"
  # 2026-12-01 (R8.6, REQ-LC-106/107; ADR-0460): copy the relocation map and
  # every moved record to its new path (the old paths above then hold stubs);
  # register values and digest keys stay logical (relocation.py, CC1).
  python3 docs/build/tools/relocation.py copy-moved . "$root"
}

fail=0; pass=0
for case_dir in "$FIXDIR"/cases/*; do
  name=$(basename "$case_dir")
  expected=$(head -1 "$case_dir/expected.txt" | tr -d '[:space:]')
  root=$(mktemp -d "${TMPDIR:-/tmp}/supguard-${name}.XXXXXX")
  mkroot "$root"
  case "$name" in
    x-*|round6-*) python3 "$FIXDIR/era.py" "$root" 6 ;;
    g39-*) python3 "$FIXDIR/era.py" "$root" 7 ;;
    l-*) python3 "$FIXDIR/era.py" "$root" 8 ;;
    r9-*) python3 "$FIXDIR/era.py" "$root" 9 ;;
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
  elif [ -f "$case_dir/absent.txt" ] && \
       grep -qF "[$(head -1 "$case_dir/absent.txt" | tr -d '[:space:]')]" <<< "$out"; then
    echo "  ✗ $name — output carries [$(head -1 "$case_dir/absent.txt" | tr -d '[:space:]')]" >&2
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
# R8.24a (ADR-0483): stock mode leaves nothing in TMPDIR — the guard hands the
# stock checker a --json path in a directory it owns. A stub checker writes
# the committed green report (to --json when given, else to its own mktemp
# default, as the stock checker does); verdict, route and output equal the
# --checker-json run's on the same scratch root.
. scripts/ci/lib-temp-hygiene.sh
root=$(mktemp -d "${TMPDIR:-/tmp}/supguard-stock.XXXXXX"); mkroot "$root"
aux=$(mktemp -d "${TMPDIR:-/tmp}/supguard-aux.XXXXXX")
stub="$aux/stub-checker.sh"
cat > "$stub" <<'EOF'
#!/usr/bin/env bash
json=""; while [ $# -gt 0 ]; do [ "$1" = --json ] && { json="$2"; shift; }; shift; done
[ -n "$json" ] || json=$(mktemp "${TMPDIR:-/tmp}/build-memory-check.XXXXXXXX")
cp "$STUB_GREEN" "$json"; echo "  JSON: $json"
EOF
want=$(python3 "$GUARD" --root "$root" --checker-json "$GREEN" 2>&1) && wrc=0 || wrc=$?
temp_hygiene_observe guard-stock env CHECK_BUILD_MEMORY="$stub" STUB_GREEN="$PWD/$GREEN" \
  python3 "$GUARD" --root "$root" > "$aux/stock.out" 2>&1
if [ "$TH_RC" -eq "$wrc" ] && [ -z "$TH_LEFT" ] && [ "$(cat "$aux/stock.out")" = "$want" ]; then
  echo "  ✓ stock-mode-temp — nothing left in TMPDIR (rc $wrc, output equal)"; pass=$((pass + 1))
else
  echo "  ✗ stock-mode-temp — rc=$TH_RC (want $wrc), left [$TH_LEFT]" >&2
  diff <(printf '%s\n' "$want") "$aux/stock.out" | head -10 >&2 || true
  fail=$((fail + 1))
fi
rm -rf "$root" "$aux"
echo "run-fixtures: $pass accepted/rejected as expected, $fail failures"
[ "$fail" -eq 0 ]
