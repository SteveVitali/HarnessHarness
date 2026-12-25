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
#     unlanded id, an uncited bullet, a header without its date;
#   gates (DF-R8.25-1): a cited gate passes only with a PASSED (or SIGNED)
#     readout Status or, when its readout has no Status line, a GATE
#     DECISIONS row recording PASSED; a PENDING readout fails even beside a
#     decision row, and neither a pre-authorization row nor a legacy row
#     reading PENDING passes a gate.
#   HUMAN rows (DF-R8.26-1, R9.5): a cited HUMAN id lands on a readout whose
#     first Status word is DONE or DECLINED (Round 8 on; earlier rounds also
#     their resolved states, e.g. PASSED) or, without a Status line, on a
#     GATE DECISIONS row; a WITHHELD readout never lands, beside a row or not.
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
| 17 | `17_GATE-G7__pending.md` | Round 8 | gate | A pending gate | STOP |
| 18 | `18_GATE-G5__legacy.md` | Round 6 | gate | An early gate, no Status line | STOP |
| 19 | `19_GATE-G4__undecided.md` | Round 6 | gate | No Status line, no decision | STOP |
| 20 | `20_GATE-G3__pending-decided.md` | Round 8 | gate | PENDING beside a decision row | STOP |
| 21 | `21_GATE-G2__preauth.md` | Round 8 | gate | Only a pre-authorization row | STOP |
| 22 | `22_GATE-G1__legacy-pending.md` | Round 6 | gate | Only a PENDING legacy row | STOP |
| 23 | `23_GATE-ACCEPT__signed.md` | Round 8 | gate | A signed acceptance gate | STOP |
| 24 | `24_HUMAN-H9__withheld.md` | Round 6 | human | A withheld checkpoint | STOP |
| 25 | `25_HUMAN-H31__done.md` | Round 8 | human | A done act | STOP |
| 26 | `26_HUMAN-H32__declined.md` | Round 8 | human | A declined act | STOP |
| 27 | `27_HUMAN-H21__early.md` | Round 7 | human | An early signed readout | STOP |
| 28 | `28_HUMAN-H40__r8-passed.md` | Round 8 | human | Round 8 PASSED, not DONE | STOP |
| 29 | `29_HUMAN-H3__row.md` | Round 6 | human | No readout, a decision row | STOP |
| 30 | `30_HUMAN-H2__preauth.md` | Round 6 | human | No readout, a pre-authorization row | STOP |
| 31 | `31_HUMAN-H41__withheld-row.md` | Round 6 | human | WITHHELD beside a decision row | STOP |
| 32 | `32_HUMAN-H33__bold.md` | Round 8 | human | A bolded DONE | STOP |
EOF
cat > "$R/docs/build/BUILD_INDEX.md" <<'EOF'
| seq | ticket | kind | branch | PR | base | landed | ADRs | deferrals opened → closed | live verification | evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| 11 | R6.1 | ticket | b1 | [#12](u) | main | 2026-01-01 | — | (none) | fixture-only | runs/R6.1.md |
| 12 | R8.2 | ticket | b2 | [#13](u) | b1 | 2026-01-02 | — | a \| b | engineered | runs/R8.2.md |
EOF
for t in R6.1 R8.2 R8.3 R8.4; do echo "# $t" > "$R/docs/build/runs/$t.md"; done
printf '# GATE-G9\nStatus: PASSED   <!-- the ONLY line that may change -->\n' > "$R/docs/build/readouts/GATE-G9.md"
printf '# GATE-G7\nStatus: PENDING\n' > "$R/docs/build/readouts/GATE-G7.md"
printf '# GATE-G3\nStatus: PENDING\n' > "$R/docs/build/readouts/GATE-G3.md"
printf '# GATE-ACCEPT\nStatus: SIGNED   <!-- recorded at signature -->\n' > "$R/docs/build/readouts/GATE-ACCEPT.md"
for h in H9:WITHHELD H31:DONE H32:DECLINED H21:PASSED H40:PASSED H41:WITHHELD 'H33:**DONE**'; do
  printf '# HUMAN-%s\nStatus: %s   <!-- the ONLY line that may change -->\n' "${h%%:*}" "${h#*:}" > "$R/docs/build/readouts/HUMAN-${h%%:*}.md"
done
for g in GATE-G5 GATE-G4 GATE-G2 GATE-G1; do printf '# %s readout\n\nAppend-only.\n' "$g" > "$R/docs/build/readouts/$g.md"; done
cat > "$R/docs/build/LEDGER.md" <<'EOF'
# Build ledger

## GATE DECISIONS
| 2026-01-01 | GATE-G5 | early gate | disposition | "approved" (operator verbatim) | **PASSED** — released |
| 2026-01-01 | GATE-G1 | early gate | disposition | PENDING — insert a gap-closure ticket first | gate stays STOPPED |
| 2026-01-02T00:00:00Z | GATE-G3 | one act | item | "yes" (operator verbatim) | act confirmed; gate still PENDING | decision |
| 2026-01-03T00:00:00Z | GATE-G2 | dispatch | items | "go" (operator verbatim) | the gate may be recorded PASSED later · expires: R8.9 | pre-authorization |
| 2026-01-03T01:00:00Z | HUMAN-H3 | act | item | "done" (operator verbatim) | recorded | decision |
| 2026-01-03T02:00:00Z | HUMAN-H2 | act | item | "go" (operator verbatim) | may run later | pre-authorization |
| 2026-01-03T03:00:00Z | HUMAN-H41 | act | item | "later" (operator verbatim) | withheld | decision |

## RETURN PASS
| 2026-01-04T00:00:00Z | GATE-G4 | not a decision table | x | **PASSED** | z | decision |
EOF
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
for row in $'GATE-G7\t8\tgate\tA pending gate\t-\tno' $'GATE-G5\t6\tgate\tAn early gate, no Status line\t-\tyes' \
           $'GATE-G4\t6\tgate\tNo Status line, no decision\t-\tno' $'GATE-G3\t8\tgate\tPENDING beside a decision row\t-\tno' \
           $'GATE-G2\t8\tgate\tOnly a pre-authorization row\t-\tno' $'GATE-G1\t6\tgate\tOnly a PENDING legacy row\t-\tno' \
           $'GATE-ACCEPT\t8\tgate\tA signed acceptance gate\t-\tyes' \
           $'HUMAN-H9\t6\thuman\tA withheld checkpoint\t-\tno' $'HUMAN-H31\t8\thuman\tA done act\t-\tyes'; do
  printf '%s\n' "$out" | grep -qF "$row"$'\t' || fail "gate candidate row wrong (want '${row//$'\t'/ | }'): $out"
done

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
# gates (DF-R8.25-1): each case cites one more gate beside GATE-G9
gate_case() { # gate_case ok|fail <label> <gate> [token]
  sed "s/gated by GATE-G9\./gated by GATE-G9 and $3./" "$TMP/clean.md" > "$TMP/gate-$3.md"
  expect "$1" "$2" "$TMP/gate-$3.md" "${4:-}"
}
gate_case ok "gate without a Status line, with a GATE DECISIONS row" GATE-G5
gate_case ok "signed acceptance gate" GATE-ACCEPT
gate_case fail "PENDING gate cited" GATE-G7 "GATE-G7: cited but the gate has not passed at HEAD (readout Status PENDING; the readout's Status must be PASSED)"
gate_case fail "PENDING gate beside a decision row" GATE-G3 "GATE-G3: cited but the gate has not passed at HEAD (readout Status PENDING"
gate_case fail "no Status line and no GATE DECISIONS row" GATE-G4 "GATE-G4: cited but the gate has not passed at HEAD (readout without a Status line and no GATE DECISIONS row recording PASSED)"
gate_case fail "legacy row reading PENDING" GATE-G1 "GATE-G1: cited but the gate has not passed"
gate_case fail "only a pre-authorization row" GATE-G2 "GATE-G2: cited but the gate has not passed"
# HUMAN rows (DF-R8.26-1): the same injection, one HUMAN id per case
gate_case fail "WITHHELD HUMAN row cited" HUMAN-H9 "HUMAN-H9: cited but the HUMAN row has not landed at HEAD (readout Status WITHHELD"
gate_case ok "Round-8 HUMAN row at DONE" HUMAN-H31
gate_case ok "Round-8 HUMAN row at DECLINED" HUMAN-H32
gate_case ok "early HUMAN row at PASSED" HUMAN-H21
gate_case fail "Round-8 HUMAN row at PASSED" HUMAN-H40 "HUMAN-H40: cited but the HUMAN row has not landed at HEAD (readout Status PASSED"
gate_case ok "HUMAN row without a readout, with a decision row" HUMAN-H3
gate_case fail "HUMAN row with only a pre-authorization row" HUMAN-H2 "HUMAN-H2: cited but the HUMAN row has not landed at HEAD (no readout and no GATE DECISIONS row)"
gate_case fail "WITHHELD HUMAN readout beside a decision row" HUMAN-H41 "HUMAN-H41: cited but the HUMAN row has not landed at HEAD (readout Status WITHHELD"
gate_case ok "Round-8 HUMAN row at a bolded DONE" HUMAN-H33
out="$(bash "$CHECK" 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 2 ] && say "ok  no arguments → usage (exit 2)" || fail "no-argument run not a usage error (rc=$rc): $out"
out="$(bash "$CHECK" --root "$R" --changelog "$TMP/clean.md" 9.9.9 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 1 ] && printf '%s\n' "$out" | grep -q 'no `## \[9.9.9\]` section' \
  && say "ok  absent section (rejected)" || fail "absent section not refused: rc=$rc $out"

if [ "$FAIL" -eq 0 ]; then say "ok — join, landed/merged tests and every check mutation behave"; fi
exit "$FAIL"
