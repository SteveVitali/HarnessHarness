#!/usr/bin/env bash
# test-check-changelog.sh — R8.5 mutation self-test for scripts/check-changelog.sh
# and scripts/changelog-candidates.py (REQ-LD-134's tooling; note 54 F15),
# registered in ci.yml's "CI scripts self-test" step. A throwaway git repo
# carries a fixture manifest, BUILD_INDEX, run/readout records and CHANGELOG:
#   candidates: ticket-keyed join (BUILD_INDEX seq != manifest #), landed by
#     run/readout presence at the ref, merged by `Merge pull request #N`
#     commits in from..to, live cell verbatim;
#   check: the clean section passes; each mutation fails naming its cause —
#     an injected fake id, a skeleton id, a superseded-by-split id, an
#     unlanded id, an uncited bullet, a header without its date.
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
CAND="$ROOT/scripts/changelog-candidates.py"
CHECK="$ROOT/scripts/check-changelog.sh"
FAIL=0
say() { printf 'test-check-changelog: %s\n' "$*"; }
fail() { printf 'test-check-changelog: FAIL — %s\n' "$*" >&2; FAIL=1; }
TMP="$(mktemp -d "${TMPDIR:-/tmp}/changelog-fix.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT
R="$TMP/repo"; mkdir -p "$R/docs/tickets" "$R/docs/build/runs" "$R/docs/build/readouts"
g() { git -C "$R" -c user.name=ci -c user.email=ci@localhost "$@"; }

cat > "$R/docs/tickets/00_MANIFEST.md" <<'EOF'
| # | file | phase | kind | scope | gate |
|---|---|---|---|---|---|
| 10 | `10_R6.1__alpha.md` | Round 6 | ticket | Alpha feature | — |
| 11 | `11_GATE-G9__gate.md` | Round 6 | gate | A gate | STOP |
| 12 | `12_R8.2__beta.md` | Round 8 | ticket | Beta feature | — |
| 13 | `13_R8.3__skel.md` | Round 8 | skeleton | Later work | — |
| 14 | `14_R8.4__split.md` | Round 8 | ticket | Split work | superseded-by-split |
| 15 | `15_R8.9__pending.md` | Round 8 | ticket | Not yet landed | — |
| 16 | `16_R5.1__old.md` | Round 5 | ticket | Out of the requested rounds | — |
EOF
cat > "$R/docs/build/BUILD_INDEX.md" <<'EOF'
| seq | ticket | kind | branch | PR | base | landed | ADRs | deferrals opened → closed | live verification | evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| 11 | R6.1 | ticket | b1 | [#12](u) | main | 2026-01-01 | — | (none) | fixture-only | runs/R6.1.md |
| 12 | R8.2 | ticket | b2 | [#13](u) | b1 | 2026-01-02 | — | a \| b | engineered | runs/R8.2.md |
EOF
for t in R6.1 R8.2 R8.3 R8.4; do echo "# $t" > "$R/docs/build/runs/$t.md"; done
echo "# GATE-G9" > "$R/docs/build/readouts/GATE-G9.md"
cat > "$R/CHANGELOG.md" <<'EOF'
# Changelog

## [Unreleased]

## [0.2.0] — 2026-12-01

### Added
- Alpha feature (R6.1, #12), gated by GATE-G9.
- Beta feature with a wrapped
  citation (R8.2).
- Gamma, grouped under one citation (R8.2):
  - first nested detail without its own id

  - second nested detail after a blank line

## [0.1.0] — 2026-10-28

- old uncited bullet
EOF
g init -q && g add -A && g commit -qm base && g tag v0.1.0
g checkout -qb feature && echo x >> "$R/docs/build/runs/R6.1.md" && g commit -qam work
g checkout -q - 2>/dev/null || g checkout -q master 2>/dev/null || g checkout -q main
g merge -q --no-ff feature -m "Merge pull request #12 from fixture/feature"

# ── candidates ────────────────────────────────────────────────────────────────
out="$(python3 "$CAND" --root "$R" v0.1.0 HEAD 6,8 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 0 ] || fail "candidates exited $rc: $out"
printf '%s\n' "$out" | grep -qxF $'R6.1\t6\tticket\tAlpha feature\t#12\tyes\t#12\tfixture-only' \
  || fail "R6.1 candidate row wrong: $out"
printf '%s\n' "$out" | grep -qxF $'R8.2\t8\tticket\tBeta feature\t#13\tyes\t-\tengineered' \
  || fail "R8.2 candidate row wrong (escaped in-cell pipe must not shift cells): $out"
printf '%s\n' "$out" | grep -qxF $'R8.9\t8\tticket\tNot yet landed\t-\tno\t-\t-' \
  || fail "unlanded R8.9 row wrong: $out"
printf '%s\n' "$out" | grep -qxF $'GATE-G9\t6\tgate\tA gate\t-\tyes\t-\t-' || fail "gate row not landed by readout: $out"
printf '%s\n' "$out" | grep -q '^R5\.1' && fail "a row outside the requested rounds leaked" || true

# ── check: clean, then one mutation per cause ────────────────────────────────
expect() { # expect ok|fail <label> <changelog-file> [token]
  local out rc=0
  out="$(bash "$CHECK" --root "$R" --changelog "$3" 0.2.0 2>&1)" || rc=$?
  if [ "$1" = ok ]; then
    [ "$rc" -eq 0 ] && say "ok  $2" || fail "$2: expected pass, rc=$rc: $out"
  elif [ "$rc" -ne 1 ]; then fail "$2: expected exit 1, rc=$rc: $out"
  elif ! printf '%s\n' "$out" | grep -qF -- "$4"; then fail "$2: rejected without '$4': $out"
  else say "ok  $2 (rejected)"; fi
}
cp "$R/CHANGELOG.md" "$TMP/clean.md"
out="$(bash "$CHECK" --root "$R" 0.2.0 2>&1)" && say "ok  committed CHANGELOG at HEAD" \
  || fail "committed CHANGELOG at HEAD rejected: $out"
expect ok "clean section (file)" "$TMP/clean.md"
sed 's/(R8\.2)/(R8.2, R9.99)/' "$TMP/clean.md" > "$TMP/fake.md"
expect fail "injected fake id" "$TMP/fake.md" "R9.99: cited but not a manifest row"
sed 's/(R8\.2)/(R8.2; R8.3)/' "$TMP/clean.md" > "$TMP/skel.md"
expect fail "skeleton id" "$TMP/skel.md" "R8.3: cited but the manifest row is skeleton"
sed 's/(R8\.2)/(R8.2; R8.4)/' "$TMP/clean.md" > "$TMP/split.md"
expect fail "superseded-by-split id" "$TMP/split.md" "R8.4: cited but the manifest row"
sed 's/(R8\.2)/(R8.2; R8.9)/' "$TMP/clean.md" > "$TMP/unlanded.md"
expect fail "unlanded id" "$TMP/unlanded.md" "R8.9: cited but not landed"
sed 's/^- Alpha feature (R6\.1, #12), gated by GATE-G9\./- Alpha feature without a citation./' "$TMP/clean.md" > "$TMP/uncited.md"
expect fail "uncited bullet" "$TMP/uncited.md" "bullet cites no ticket id"
sed 's/^## \[0\.2\.0\] — 2026-12-01$/## [0.2.0]/' "$TMP/clean.md" > "$TMP/header.md"
expect fail "header without date" "$TMP/header.md" "is not \`## [0.2.0] — YYYY-MM-DD\`"
out="$(bash "$CHECK" 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 2 ] && say "ok  no arguments → usage (exit 2)" || fail "no-argument run not a usage error (rc=$rc): $out"
out="$(bash "$CHECK" --root "$R" --changelog "$TMP/clean.md" 9.9.9 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 1 ] && printf '%s\n' "$out" | grep -q 'no `## \[9.9.9\]` section' \
  && say "ok  absent section (rejected)" || fail "absent section not refused: rc=$rc $out"

if [ "$FAIL" -eq 0 ]; then say "ok — join, landed/merged tests and every check mutation behave"; fi
exit "$FAIL"
