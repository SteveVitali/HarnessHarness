#!/usr/bin/env bash
# test-release-steps.sh — R8.5 self-test for scripts/release-steps.sh, the
# steps release.yml runs (REQ-LD-131/132/135 build legs; ADR-0459),
# registered in ci.yml's "CI scripts self-test" step. Offline; stubs stand in
# for objdump and the binaries:
#   tag-guard: v<ws version> passes · another tag fails · a branch run is n/a
#   glibc-floor: 2.35 passes at limit 2.35 · 2.39 fails naming the binary ·
#                2.35 vs 2.4 compares numerically · no references fails
#   notes: the section body verbatim (header out, next section out) · an
#          absent or empty section fails
#   stage: the archive lists exactly the three binaries + the five files
#   smoke: --help + sibling-discovery doctor pass · a doctor without
#          connectivity ok fails · HH_KERNEL_CMD is unset for doctor
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
S="$ROOT/scripts/release-steps.sh"
FAIL=0
say() { printf 'test-release-steps: %s\n' "$*"; }
fail() { printf 'test-release-steps: FAIL — %s\n' "$*" >&2; FAIL=1; }
TMP="$(mktemp -d "${TMPDIR:-/tmp}/release-steps.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT
ok()  { local l="$1"; shift; if "$@" >"$TMP/o" 2>&1; then say "ok  $l"; else fail "$l: expected pass: $(cat "$TMP/o")"; fi; }
no()  { local l="$1" tok="$2"; shift 2
  if "$@" >"$TMP/o" 2>&1; then fail "$l: expected failure, passed: $(cat "$TMP/o")"
  elif ! grep -qF -- "$tok" "$TMP/o"; then fail "$l: failed without '$tok': $(cat "$TMP/o")"
  else say "ok  $l (rejected)"; fi; }

printf '[workspace]\nmembers = []\n\n[workspace.package]\nversion = "0.2.0"\nedition = "2021"\n' > "$TMP/Cargo.toml"
[ "$(bash "$S" version "$TMP/Cargo.toml")" = 0.2.0 ] && say "ok  version" || fail "version not read"
ok "tag-guard v0.2.0" bash "$S" tag-guard tag v0.2.0 "$TMP/Cargo.toml"
no "tag-guard v0.1.9" "tag 'v0.1.9' != v<workspace version> (v0.2.0)" bash "$S" tag-guard tag v0.1.9 "$TMP/Cargo.toml"
no "tag-guard 0.2.0 without v" "!= v<workspace version>" bash "$S" tag-guard tag 0.2.0 "$TMP/Cargo.toml"
ok "tag-guard branch dispatch n/a" bash "$S" tag-guard branch main "$TMP/Cargo.toml"
grep -q 'n/a' "$TMP/o" || fail "branch run did not print n/a"

# glibc-floor with a stub objdump: the binary's content names its max version
cat > "$TMP/objdump" <<'EOF'
#!/usr/bin/env bash
f="${@: -1}"; v="$(cat "$f")"
case "$1" in
  -T) [ "$v" = none ] || printf '0000 w DF *UND* 0000 GLIBC_2.2.5 x\n0000 DF *UND* 0000 GLIBC_%s y\n' "$v" ;;
  -p) [ "$v" = none ] || printf 'Version References:\n  required from libc.so.6:\n    0x0 0x00 03 GLIBC_2.17\n' ;;
esac
EOF
chmod +x "$TMP/objdump"; export HH_RELEASE_OBJDUMP="$TMP/objdump"
echo 2.35 > "$TMP/hh"; echo 2.34 > "$TMP/hh-kernel"; echo 2.39 > "$TMP/hh-new"; echo 2.4 > "$TMP/hh-old"; echo none > "$TMP/hh-static"
ok "glibc floor 2.35 at limit 2.35" bash "$S" glibc-floor 2.35 "$TMP/hh" "$TMP/hh-kernel"
grep -q 'glibc floor GLIBC_2.35 (limit 2.35)' "$TMP/o" || fail "floor line wrong: $(cat "$TMP/o")"
no "glibc 2.39 over the limit" "hh-new(GLIBC_2.39)" bash "$S" glibc-floor 2.35 "$TMP/hh" "$TMP/hh-new"
ok "glibc 2.4 < 2.35 numerically" bash "$S" glibc-floor 2.35 "$TMP/hh-old"
no "no GLIBC references" "no GLIBC_ version references" bash "$S" glibc-floor 2.35 "$TMP/hh-static"
unset HH_RELEASE_OBJDUMP

cat > "$TMP/CHANGELOG.md" <<'EOF'
# Changelog

## [Unreleased]

## [0.2.0] — 2026-12-01

### Added
- New thing (R8.5).

## [0.1.0] — 2026-10-28

- Old thing.
EOF
ok "notes 0.2.0" bash "$S" notes 0.2.0 "$TMP/CHANGELOG.md" "$TMP/notes.md"
printf '\n### Added\n- New thing (R8.5).\n\n' | cmp -s - "$TMP/notes.md" || fail "notes not the verbatim section body: $(cat -A "$TMP/notes.md" 2>/dev/null || cat "$TMP/notes.md")"
no "notes for an absent version" "no non-empty '## [9.9.9]' section" bash "$S" notes 9.9.9 "$TMP/CHANGELOG.md" "$TMP/n2.md"
no "notes for an empty section" "no non-empty '## [Unreleased]' section" bash "$S" notes Unreleased "$TMP/CHANGELOG.md" "$TMP/n3.md"

# stage: run from a fake checkout carrying the five files
mkdir -p "$TMP/co" "$TMP/bin"
for f in LICENSE-MIT LICENSE-APACHE README.md THIRD_PARTY_NOTICES.md CHANGELOG.md; do echo "$f" > "$TMP/co/$f"; done
for b in hh hh-kernel hh-helper hh-cell-relay; do printf '#!/bin/sh\n' > "$TMP/bin/$b"; done
(cd "$TMP/co" && bash "$S" stage x86_64-unknown-linux-gnu 0.2.0 "$TMP/bin" "$TMP/out") > "$TMP/o" 2>&1 \
  && say "ok  stage" || fail "stage failed: $(cat "$TMP/o")"
got="$(tar -tzf "$TMP/out/hharness-0.2.0-x86_64-unknown-linux-gnu.tar.gz" | sed 's#^[^/]*/##' | grep . | LC_ALL=C sort | tr '\n' ' ')"
[ "$got" = "CHANGELOG.md LICENSE-APACHE LICENSE-MIT README.md THIRD_PARTY_NOTICES.md hh hh-helper hh-kernel " ] \
  || fail "archive contents wrong: $got"
grep -qx 'name=hharness-0.2.0-x86_64-unknown-linux-gnu' "$TMP/o" || fail "stage did not print name="
[ -s "$TMP/out/hharness-0.2.0-x86_64-unknown-linux-gnu.sha256" ] || fail "no .sha256 written"
rm "$TMP/co/THIRD_PARTY_NOTICES.md"
(cd "$TMP/co" && no "stage without a licence/notice file" "THIRD_PARTY_NOTICES.md missing" bash "$S" stage t 0.2.0 "$TMP/bin" "$TMP/out2")

# smoke: a stub hh whose doctor reports ok only when HH_KERNEL_CMD is unset
mkdir -p "$TMP/st"
cat > "$TMP/st/hh" <<'EOF'
#!/usr/bin/env bash
case "$1" in
  --help) echo usage; exit 0 ;;
  doctor) if [ -z "${HH_KERNEL_CMD:-}" ] && [ -x ./hh-kernel ]; then echo '{"connectivity":"ok"}'; else echo '{"connectivity":"failed"}'; exit 1; fi ;;
esac
EOF
printf '#!/bin/sh\n' > "$TMP/st/hh-kernel"; chmod +x "$TMP/st/hh" "$TMP/st/hh-kernel"
ok "smoke ok" bash "$S" smoke "$TMP/st"
HH_KERNEL_CMD=/nonexistent ok "smoke unsets HH_KERNEL_CMD for doctor" bash "$S" smoke "$TMP/st"
rm "$TMP/st/hh-kernel"
no "smoke without a sibling kernel" "did not report connectivity ok" bash "$S" smoke "$TMP/st"

if [ "$FAIL" -eq 0 ]; then say "ok — tag guard, glibc floor, notes, staging and smokes behave"; fi
exit "$FAIL"
