#!/usr/bin/env bash
# test-check-publish-metadata.sh — R8.5 mutation self-test for
# scripts/check-publish-metadata.sh (REQ-LD-123/124 checker legs; ADR-0459),
# registered in ci.yml's "CI scripts self-test" step.
# A throwaway fixture workspace with the full metadata set and per-crate
# licence links passes; each mutation must fail naming its leg:
#   [publish-url]  repository → …/MetaHarness · homepage → …/MetaHarness
#   [licence-link] link missing · a copy instead of a symlink · an absolute
#                  symlink · a relative symlink to the wrong file
# plus the pre-existing version leg (a crate off the workspace version).
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
CHECK="$ROOT/scripts/check-publish-metadata.sh"
FAIL=0
say() { printf 'test-check-publish-metadata: %s\n' "$*"; }
fail() { printf 'test-check-publish-metadata: FAIL — %s\n' "$*" >&2; FAIL=1; }
TMP="$(mktemp -d "${TMPDIR:-/tmp}/pubmeta-fix.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT
export HH_PUBLISH_RECORDED_NOPUBLISH="hharness-fixfixture"

mkfix() { # mkfix <dir>
  local F="$1" c
  mkdir -p "$F/crates/a/src" "$F/crates/b/src" "$F/crates/fx/src"
  cat > "$F/Cargo.toml" <<'EOF'
[workspace]
resolver = "2"
members = ["crates/a", "crates/b", "crates/fx"]

[workspace.package]
version = "0.1.0"
edition = "2021"
rust-version = "1.94"
license = "MIT OR Apache-2.0"
repository = "https://github.com/SteveVitali/HarnessHarness"
homepage = "https://stevevitali.github.io/HarnessHarness/"
documentation = "https://docs.rs/hharness"
readme = "README.md"
keywords = ["fixture"]
categories = ["development-tools"]
EOF
  echo 'MIT fixture text' > "$F/LICENSE-MIT"
  echo 'Apache fixture text' > "$F/LICENSE-APACHE"
  echo '# fixture' > "$F/README.md"
  for c in a b fx; do
    cat > "$F/crates/$c/Cargo.toml" <<EOF
[package]
name = "hharness-fix$c"
description = "fixture"
version.workspace = true
edition.workspace = true
rust-version.workspace = true
license.workspace = true
repository.workspace = true
homepage.workspace = true
documentation.workspace = true
readme.workspace = true
keywords.workspace = true
categories.workspace = true
EOF
    echo '//! fixture' > "$F/crates/$c/src/lib.rs"
  done
  printf '\n[dependencies]\nhharness-fixa = { path = "../a", version = "0.1.0" }\n' >> "$F/crates/b/Cargo.toml"
  sed -i.bak 's/^name = "hharness-fixfx"$/name = "hharness-fixfixture"\npublish = false/' "$F/crates/fx/Cargo.toml"
  rm -f "$F/crates/fx/Cargo.toml.bak"
  for c in a b; do
    ln -s ../../LICENSE-MIT "$F/crates/$c/LICENSE-MIT"
    ln -s ../../LICENSE-APACHE "$F/crates/$c/LICENSE-APACHE"
  done
}

expect() { # expect ok|fail <label> <dir> [leg-token]
  local out rc=0
  out="$(bash "$CHECK" --root "$3" 2>&1)" || rc=$?
  if [ "$1" = ok ]; then
    [ "$rc" -eq 0 ] && say "ok  $2" || fail "$2: expected pass, rc=$rc: $out"
  else
    if [ "$rc" -ne 1 ]; then fail "$2: expected exit 1, rc=$rc: $out"
    elif [ -n "${4:-}" ] && ! printf '%s\n' "$out" | grep -qF -- "$4"; then
      fail "$2: rejected without naming '$4': $out"
    else say "ok  $2 (rejected)"; fi
  fi
}
n=0
mut() { n=$((n + 1)); F="$TMP/m$n"; mkfix "$F"; }

F="$TMP/clean"; mkfix "$F"; expect ok "clean fixture" "$F"

mut; sed -i.bak 's#^repository = .*#repository = "https://github.com/SteveVitali/MetaHarness"#' "$F/Cargo.toml"
expect fail "repository names MetaHarness" "$F" "[publish-url] repository"
mut; sed -i.bak 's#^homepage = .*#homepage = "https://github.com/SteveVitali/MetaHarness"#' "$F/Cargo.toml"
expect fail "homepage names MetaHarness" "$F" "[publish-url] homepage"
mut; rm "$F/crates/a/LICENSE-MIT"
expect fail "licence link missing" "$F" "crates/a/LICENSE-MIT is missing"
mut; rm "$F/crates/b/LICENSE-APACHE"; cp "$F/LICENSE-APACHE" "$F/crates/b/LICENSE-APACHE"
expect fail "licence copy, not a symlink" "$F" "crates/b/LICENSE-APACHE is not a symlink"
mut; rm "$F/crates/a/LICENSE-APACHE"; ln -s "$F/LICENSE-APACHE" "$F/crates/a/LICENSE-APACHE"
expect fail "absolute licence symlink" "$F" "absolute symlink"
mut; rm "$F/crates/b/LICENSE-MIT"; ln -s ../../LICENSE-APACHE "$F/crates/b/LICENSE-MIT"
expect fail "licence symlink to the wrong file" "$F" "not the root LICENSE-MIT"
mut; sed -i.bak 's/^version.workspace = true$/version = "0.0.9"/' "$F/crates/a/Cargo.toml"
expect fail "crate off the workspace version" "$F" "version 0.0.9 != workspace 0.1.0"

if [ "$FAIL" -eq 0 ]; then say "ok — clean fixture passes; every leg's mutation is rejected by name"; fi
exit "$FAIL"
