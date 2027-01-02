#!/usr/bin/env bash
# check-release-workflow.sh — R8.5 (REQ-LD-131/132/135; ADR-0459): the
# release-workflow static lint. scripts/ci/check-ci-gating.sh is ci.yml's
# step-mode lint (ADR-0362) and cannot pass a tag-triggered workflow, so —
# per the operator ruling of 2026-11-30T23:56:16Z ("Release-specific linter
# (Recommended)") and the pages/live-verify precedent — release.yml is
# checked against its own contract, leg by leg:
#   [trigger]     push on tags ["v*"] and workflow_dispatch only (no
#                 pull_request, no branch push)
#   [permissions] top level contents: read only; contents: write exactly
#                 once (the release job)
#   [pins]        every `uses:` pinned by a 40-hex commit SHA
#   [runners]     the matrix is exactly macos-latest/aarch64-apple-darwin,
#                 macos-latest/x86_64-apple-darwin, ubuntu-22.04/x86_64-
#                 unknown-linux-gnu, ubuntu-22.04-arm/aarch64-unknown-linux-
#                 gnu; no ubuntu-latest or ubuntu-24.04 runner anywhere
#   [glibc]       a Linux-only `release-steps.sh glibc-floor 2.35` step
#   [tag-guard]   `release-steps.sh tag-guard "$REF_TYPE" "$REF_NAME"` in both
#                 jobs (the ref passed through env, never interpolated into a
#                 script), before the build and before `gh release create`
#   [jobs]        the release job runs only on v* tag pushes, after dist; no
#                 guard/floor/notes/stage/smoke step is disabled by an `if:`
#                 (only the glibc step's Linux condition is allowed); no
#                 `${{ github.ref_name }}` inside a run script
#   [binaries]    the build names exactly the ADR set (`--bin` per binary)
#                 and release-steps.sh's RELEASE_BINARIES equals the
#                 ADR-0459 recorded set
#   [archive]     `release-steps.sh stage`, and RELEASE_FILES is exactly
#                 LICENSE-MIT LICENSE-APACHE README.md THIRD_PARTY_NOTICES.md
#                 CHANGELOG.md
#   [notes]       `release-steps.sh notes` in both jobs (the dist check
#                 makes the REL-1 dry run prove the section) + `--notes-file`; no inline
#                 `--notes "…"`; the word "signed" nowhere (no signing
#                 mechanism has an ADR — REQ-LD-135)
#   [draft]       `gh release create … --draft`; never `--draft=false` or
#                 `--latest` (publishing the draft is the separate REL-3 act)
#   [smoke]       `release-steps.sh smoke` (help + sibling-discovery doctor)
#   [concurrency] a concurrency group
#
#   check-release-workflow.sh [workflow] [--steps FILE] [--adr FILE]
# Defaults: .github/workflows/release.yml, scripts/release-steps.sh,
# docs/adr/ADR-0459-*.md (its `<!-- release-binaries: … -->` line).
# Exit 0 clean · 1 contract violation · 2 missing/malformed input.
# Self-test: scripts/ci/test-check-release-workflow.sh (one mutation per leg).
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
WF="" STEPS="$ROOT/scripts/release-steps.sh" ADR=""
while [ $# -gt 0 ]; do
  case "$1" in
    --steps) STEPS="${2:?}"; shift 2 ;;
    --adr) ADR="${2:?}"; shift 2 ;;
    *) WF="$1"; shift ;;
  esac
done
WF="${WF:-$ROOT/.github/workflows/release.yml}"
if [ -z "$ADR" ]; then ADR="$(ls "$ROOT"/docs/adr/ADR-0459-*.md 2>/dev/null | head -1 || true)"; fi
for f in "$WF" "$STEPS" "$ADR"; do
  [ -n "$f" ] && [ -f "$f" ] || { echo "check-release-workflow: FAIL — input missing: ${f:-ADR-0459}" >&2; exit 2; }
done
fails=0
say() { echo "check-release-workflow: $*"; }
bad() { echo "check-release-workflow: FAIL — [$1] $2" >&2; fails=$((fails + 1)); }
Y="$(cat "$WF")"
# code lines only (comments stripped) — prose in comments never satisfies a leg
C="$(sed -E 's/(^|[[:space:]])#.*$//' "$WF")"
has() { grep -qE -e "$1" <<<"$C"; }

# [trigger]
on_block="$(awk '/^on:/{f=1;next} f&&/^[a-z]/{exit} f' <<<"$C")"
grep -qE '^  push:' <<<"$on_block" && grep -qE '^    tags: \["v\*"\]$' <<<"$on_block" \
  || bad trigger 'push must trigger on tags ["v*"]'
grep -qE '^  workflow_dispatch:' <<<"$on_block" || bad trigger "workflow_dispatch (the REL-1 dry mode) absent"
grep -qE '^    branches' <<<"$on_block" && bad trigger "push must not trigger on branches" || true
grep -qE '^  (pull_request|pull_request_target|schedule):' <<<"$on_block" && bad trigger "only tag pushes and workflow_dispatch may trigger a release" || true

# [permissions]
top="$(awk '/^permissions:/{f=1;next} f&&/^[a-z]/{exit} f' <<<"$C" | grep -E '^[[:space:]]+[a-z-]+:' || true)"
[ "$(printf '%s\n' "$top" | sed -E 's/^[[:space:]]+//; s/[[:space:]]+$//')" = "contents: read" ] \
  || bad permissions "top-level permissions must be exactly contents: read (got: $(printf '%s' "$top" | tr '\n' ' '))"
[ "$(grep -cE '^[[:space:]]+contents: write' <<<"$C" || true)" -eq 1 ] \
  || bad permissions "contents: write must appear exactly once (the release job)"

# [pins]
while IFS= read -r u; do
  [ -n "$u" ] || continue
  grep -qE '@[0-9a-f]{40}$' <<<"$u" || bad pins "unpinned action: $u"
done <<<"$(grep -oE 'uses: [^[:space:]]+' <<<"$C" | sed 's/^uses: //')"

# [runners]
pairs="$(awk '/^          - os:/{os=$3} /^            target:/{print os "/" $2}' <<<"$C" | LC_ALL=C sort | tr '\n' ' ')"
want="macos-latest/aarch64-apple-darwin macos-latest/x86_64-apple-darwin ubuntu-22.04-arm/aarch64-unknown-linux-gnu ubuntu-22.04/x86_64-unknown-linux-gnu "
[ "$pairs" = "$want" ] || bad runners "matrix os/target pairs are '$pairs', expected '$want'"
grep -qE 'ubuntu-latest|ubuntu-24\.04' <<<"$C" && bad runners "an ubuntu-latest/ubuntu-24.04 runner appears (glibc 2.39-class builds)" || true

# [glibc]
floor=$(awk '/^      - name: /{n=$0} /release-steps\.sh glibc-floor 2\.35/{print n}' <<<"$C") \
  && grep -q . <<<"$floor" \
  || bad glibc "no 'release-steps.sh glibc-floor 2.35' step"
awk 'BEGIN{RS="\n      - "} /release-steps\.sh glibc-floor/ && /if: runner\.os == .Linux./{f=1} END{exit !f}' <<<"$C" \
  || bad glibc "the glibc-floor step is not conditioned on runner.os == 'Linux'"

# [tag-guard]
[ "$(grep -cE 'release-steps\.sh tag-guard "\$REF_TYPE" "\$REF_NAME"' <<<"$C" || true)" -ge 2 ] \
  || bad tag-guard "tag-guard must run in both jobs with \"\$REF_TYPE\" \"\$REF_NAME\""
[ "$(grep -cE '^[[:space:]]+REF_TYPE: \$\{\{ github\.ref_type \}\}$' <<<"$C" || true)" -ge 2 ] \
  || bad tag-guard "REF_TYPE/REF_NAME must come from github.ref_type/ref_name via env in both jobs"
tg="$(grep -nE 'release-steps\.sh tag-guard' <<<"$C" | head -1 | cut -d: -f1 || true)"
tg2="$(grep -nE 'release-steps\.sh tag-guard' <<<"$C" | sed -n 2p | cut -d: -f1 || true)"
bl="$(grep -nE 'cargo build --release' <<<"$C" | head -1 | cut -d: -f1 || true)"
gr="$(grep -nE 'gh release create' <<<"$C" | head -1 | cut -d: -f1 || true)"
[ -n "$tg" ] && [ -n "$bl" ] && [ "$tg" -lt "$bl" ] || bad tag-guard "the dist tag guard must precede the build"
[ -n "$tg2" ] && [ -n "$gr" ] && [ "$tg2" -lt "$gr" ] || bad tag-guard "the release-job tag guard must precede gh release create"

# [jobs]
rjob="$(awk '/^  release:/{f=1} f' <<<"$C")"
grep -qxF "    if: github.event_name == 'push' && startsWith(github.ref, 'refs/tags/v')" <<<"$rjob" \
  || bad jobs "the release job must run only on v* tag pushes"
grep -qxF '    needs: dist' <<<"$rjob" || bad jobs "the release job must need dist"
awk 'BEGIN{RS="\n      - "} /release-steps\.sh (tag-guard|notes|stage|smoke|glibc-floor)/ {
       n=split($0, L, "\n"); for(i=1;i<=n;i++) if (L[i] ~ /^ *if:/ && L[i] !~ /^ *if: runner\.os == .Linux.$/) {print L[i]; exit 1}
     }' <<<"$C" >/dev/null || bad jobs "a guard/floor/notes/stage/smoke step carries a disabling if:"
bad_ref="$(grep -F '${{ github.ref_name }}' <<<"$C" | grep -vE '^[[:space:]]+REF_NAME: \$\{\{ github\.ref_name \}\}$' || true)"
[ -z "$bad_ref" ] || bad jobs "\${{ github.ref_name }} outside an env REF_NAME: line (script injection surface): $(head -1 <<<"$bad_ref" | sed 's/^ *//')"

# [binaries]
adrset="$(sed -n 's/^<!-- release-binaries: \(.*\) -->$/\1/p' "$ADR" | head -1)"
[ -n "$adrset" ] || { echo "check-release-workflow: FAIL — $ADR has no '<!-- release-binaries: … -->' line" >&2; exit 2; }
norm() { tr ' ' '\n' | { grep . || true; } | LC_ALL=C sort | tr '\n' ' '; }
stepset="$(sed -n 's/^RELEASE_BINARIES="\(.*\)"$/\1/p' "$STEPS")"
[ "$(norm <<<"$stepset")" = "$(norm <<<"$adrset")" ] \
  || bad binaries "release-steps.sh RELEASE_BINARIES '$stepset' != ADR-0459 set '$adrset'"
buildset="$(awk '/cargo build --release/{f=1} f{print} f&&!/\\$/{exit}' <<<"$C" | grep -oE -- '--bin [a-z-]+' | sed 's/--bin //' | norm || true)"
[ "$buildset" = "$(norm <<<"$adrset")" ] || bad binaries "build --bin set '$buildset' != ADR-0459 set '$adrset'"

# [archive]
files="$(sed -n 's/^RELEASE_FILES="\(.*\)"$/\1/p' "$STEPS" | norm)"
[ "$files" = "$(norm <<<"LICENSE-MIT LICENSE-APACHE README.md THIRD_PARTY_NOTICES.md CHANGELOG.md")" ] \
  || bad archive "RELEASE_FILES '$files' is not the five licence/notice/doc files"
has 'release-steps\.sh stage ' || bad archive "no 'release-steps.sh stage' step"

# [notes]
[ "$(grep -cE 'release-steps\.sh notes "\$VER" CHANGELOG\.md' <<<"$C" || true)" -ge 2 ] \
  || bad notes "release-steps.sh notes must run in both jobs (dist proves the section on the REL-1 dry run)"
has '--notes-file release-notes\.md' || bad notes "gh release create must pass --notes-file release-notes.md"
has '--notes "' && bad notes "an inline --notes string (the notes are the CHANGELOG section)" || true
grep -qiE '(^|[^[:alnum:]_])signed([^[:alnum:]_]|$)' <<<"$Y" && bad notes "the word 'signed' appears — no signing mechanism has an ADR (REQ-LD-135)" || true

# [draft]
create=$(awk '/gh release create/{f=1} f{print} f&&!/\\$/{exit}' <<<"$C") \
  && grep -qE -- '--draft( |\\|$)' <<<"$create" \
  || bad draft "gh release create lacks --draft"
has '--draft=false|--latest' && bad draft "the workflow publishes the draft (--draft=false/--latest) — that is the REL-3 act" || true

# [smoke]
has 'release-steps\.sh smoke ' || bad smoke "no 'release-steps.sh smoke' step"

# [concurrency]
grep -qE '^concurrency:' <<<"$C" && grep -qE '^  group: ' <<<"$C" || bad concurrency "no concurrency group"

[ "$fails" -eq 0 ] || { echo "check-release-workflow: $fails violation(s)" >&2; exit 1; }
say "OK — $(basename "$WF"): triggers, permissions, pins, runners, glibc ≤ 2.35, tag guard, jobs, binary set = ADR-0459 ($adrset), archive files, CHANGELOG notes, draft, smokes, concurrency"
