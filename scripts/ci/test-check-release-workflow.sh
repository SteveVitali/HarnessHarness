#!/usr/bin/env bash
# test-check-release-workflow.sh — R8.5 mutation self-test for
# scripts/ci/check-release-workflow.sh (GATE DECISIONS 2026-11-30T23:56:16Z;
# REQ-LD-131/132/135; ADR-0459), registered in ci.yml's "CI scripts
# self-test" step. The committed release.yml + release-steps.sh pass against
# the committed ADR-0459 and against a fixture ADR; every leg has at least
# one mutation that must fail naming the leg.
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
LINT="$ROOT/scripts/ci/check-release-workflow.sh"
WF="$ROOT/.github/workflows/release.yml"
STEPS="$ROOT/scripts/release-steps.sh"
FAIL=0
say() { printf 'test-check-release-workflow: %s\n' "$*"; }
fail() { printf 'test-check-release-workflow: FAIL — %s\n' "$*" >&2; FAIL=1; }
TMP="$(mktemp -d "${TMPDIR:-/tmp}/relwf.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT
printf '# fixture\n<!-- release-binaries: hh hh-kernel hh-helper -->\n' > "$TMP/adr.md"

out="$(bash "$LINT" 2>&1)" && say "ok  committed release.yml vs the committed ADR-0459" \
  || fail "committed release.yml rejected: $out"
out="$(bash "$LINT" "$WF" --adr "$TMP/adr.md" 2>&1)" && say "ok  committed release.yml vs a fixture ADR" \
  || fail "committed release.yml rejected vs the fixture ADR: $out"

# R9.3 (DF-R8.34-2): the leg name is matched in the captured output by a
# shell pattern — no pipe into an early-exiting grep under pipefail, so
# no SIGPIPE on large output
names_leg() { case "$2" in *"[$1]"*) return 0 ;; esac; return 1; }
big="[trigger] $(perl -e 'print "y\n" x 2_000_000')"
if names_leg trigger "$big" 2>"$TMP/sigpipe.err" && ! names_leg pins "$big" \
    && [ ! -s "$TMP/sigpipe.err" ]; then
  say "ok  the leg match over yes-sized output (4 MB): found, no broken pipe"
else
  fail "the leg match over yes-sized output: $(cat "$TMP/sigpipe.err")"
fi
body="$(awk '/^mut\(\) \{/,/^}/' "$0")"  # mut()'s own lines, read below it
case "$body" in
  *'elif ! names_leg "$1" "$out"; then'*) say "ok  mut() matches the leg through names_leg (no pipe into grep)" ;;
  *) fail "mut() no longer matches the leg through names_leg" ;;
esac

n=0
mut() { # mut <leg> <label> <perl -0pe expr: first match only, multi-line> [steps|adr]
  n=$((n + 1))
  local wf="$WF" st="$STEPS" adr="$TMP/adr.md" out rc=0
  case "${4:-wf}" in
    wf) wf="$TMP/wf$n.yml"; perl -0pe "$3" "$WF" > "$wf"; cmp -s "$wf" "$WF" && { fail "$2: mutation did not apply"; return; } ;;
    steps) st="$TMP/steps$n.sh"; perl -0pe "$3" "$STEPS" > "$st"; cmp -s "$st" "$STEPS" && { fail "$2: mutation did not apply"; return; } ;;
    adr) adr="$TMP/adr$n.md"; perl -0pe "$3" "$TMP/adr.md" > "$adr" ;;
  esac
  out="$(bash "$LINT" "$wf" --steps "$st" --adr "$adr" 2>&1)" || rc=$?
  if [ "$rc" -ne 1 ]; then fail "$2: expected exit 1, rc=$rc: $out"
  elif ! names_leg "$1" "$out"; then fail "$2: rejected without naming [$1]: $out"
  else say "ok  $2 (rejected [$1])"; fi
}
mut trigger     "push on branches"            's/^    tags: \["v\*"\]$/    branches: [main]/m'
mut trigger     "pull_request trigger"        's/^  workflow_dispatch:$/  workflow_dispatch:\n  pull_request:/m'
mut trigger     "no workflow_dispatch"        's/^  workflow_dispatch:\n//m'
mut permissions "top-level contents: write"   's/^permissions:\n  contents: read$/permissions:\n  contents: write/m'
mut permissions "extra top-level permission"  's/^permissions:\n  contents: read$/permissions:\n  contents: read\n  id-token: write/m'
mut pins        "an action pinned by tag"     's/actions\/checkout@[0-9a-f]{40}/actions\/checkout\@v4/'
mut runners     "ubuntu-latest x86_64 leg"    's/^          - os: ubuntu-22.04$/          - os: ubuntu-latest/m'
mut runners     "ubuntu-24.04-arm leg"        's/^          - os: ubuntu-22.04-arm$/          - os: ubuntu-24.04-arm/m'
mut runners     "a dropped target"            's/^            target: x86_64-apple-darwin\n//m'
mut glibc       "glibc limit 2.39"            's/glibc-floor 2\.35/glibc-floor 2.39/'
mut glibc       "glibc step on every OS"      's/^        if: runner\.os == .Linux.\n//m'
mut tag-guard   "tag guard removed from dist" 's/^        run: bash scripts\/release-steps\.sh tag-guard .*$/        run: echo no-guard/m'
mut tag-guard   "release guard after create"  's/(      - name: Tag guard\n        env:\n.*\n.*\n.*tag-guard.*\n\n)(      - name: Release notes \(CHANGELOG section, verbatim\))/$2/s; s/(\n      - name: Combined SHA256SUMS)/\n      - name: Tag guard late\n        env:\n          REF_TYPE: \${{ github.ref_type }}\n          REF_NAME: \${{ github.ref_name }}\n        run: bash scripts\/release-steps.sh tag-guard "\$REF_TYPE" "\$REF_NAME"\n$1/'
mut tag-guard   "ref interpolated into run"   's/tag-guard "\$REF_TYPE" "\$REF_NAME"/tag-guard "\$REF_TYPE" "\${{ github.ref_name }}"/'
mut jobs        "release job on every push"   "s/^    if: github\.event_name == 'push' && startsWith\(github\.ref, 'refs\/tags\/v'\)\n//m"
mut jobs        "release job without needs"   's/^    needs: dist\n//m'
mut jobs        "smoke disabled by if: false" 's/(      - name: Smoke \(hh --help, sibling-discovery hh doctor\)\n)/$1        if: false\n/'
mut jobs        "title interpolates ref_name" 's/--title "HarnessHarness \$REF_NAME"/--title "HarnessHarness \${{ github.ref_name }}"/'
mut binaries    "a fourth binary built"       's/--bin hh --bin hh-kernel --bin hh-helper/--bin hh --bin hh-kernel --bin hh-helper --bin hh-runner/'
mut binaries    "release-steps set drifts"    's/^RELEASE_BINARIES="hh hh-kernel hh-helper"$/RELEASE_BINARIES="hh hh-kernel"/m' steps
mut binaries    "ADR set drifts"              's/hh hh-kernel hh-helper/hh hh-kernel hh-helper hh-cell-relay/' adr
mut archive     "THIRD_PARTY_NOTICES dropped" 's/ THIRD_PARTY_NOTICES\.md / /' steps
mut archive     "stage step removed"          's/release-steps\.sh stage /cp -R /'
mut notes       "inline --notes string"       's/--notes-file release-notes\.md/--notes "E1 build"/'
mut notes       "a signed claim"              's/- name: Combined SHA256SUMS \+ draft release/- name: Combined SHA256SUMS (signed list) + draft release/'
mut notes       "notes step removed"          's/release-steps\.sh notes /cat /'
mut notes       "dist notes check removed"    's/(      - name: Release notes present \(CHANGELOG section\)\n        run: \|\n.*\n)(\s+)bash scripts\/release-steps\.sh notes [^\n]*\n/$1$2true\n/'
mut draft       "release created public"      's/ --verify-tag --draft / --verify-tag /'
mut draft       "workflow publishes the draft" 's/--notes-file release-notes\.md/--notes-file release-notes.md --latest/'
mut smoke       "smoke step removed"          's/release-steps\.sh smoke /true /'
mut concurrency "no concurrency group"        's/^concurrency:\n.*\n.*\n//m'
out="$(bash "$LINT" "$WF" --steps "$STEPS" --adr "$TMP/nonexistent.md" 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 2 ] && say "ok  missing ADR input (exit 2)" || fail "missing ADR not exit 2 (rc=$rc): $out"

if [ "$FAIL" -eq 0 ]; then say "ok — the committed workflow passes; every leg's mutation is rejected by name"; fi
exit "$FAIL"
