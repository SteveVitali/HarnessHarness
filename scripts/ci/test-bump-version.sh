#!/usr/bin/env bash
# test-bump-version.sh — R8.5 self-test for scripts/bump-version.sh
# (REQ-LD-121 build leg), registered in ci.yml's "CI scripts self-test" step.
# Builds a throwaway fixture workspace (workspace-inherited versions; plain,
# optional-first, default-features and dev-only path deps) and drives:
#   a) the happy bump → exit 0, the counts line, every req and the workspace
#      version moved, the path-only dev-dep untouched, Cargo.lock moved only
#      for the workspace entries;
#   b) <old> != the workspace version → exit 2, nothing written;
#   c) a `[dependencies.<n>]` table requirement (not a single-line inline
#      table) → exit 3 count mismatch, nothing written;
#   d) malformed versions → exit 2;
#   e) a Cargo.lock change outside the workspace entries (an orphan registry
#      entry the update drops) → exit 4, the entry named.
# Offline-only: the fixture has no registry dependencies.
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
SCRIPT="$ROOT/scripts/bump-version.sh"
FAIL=0
say() { printf 'test-bump-version: %s\n' "$*"; }
fail() { printf 'test-bump-version: FAIL — %s\n' "$*" >&2; FAIL=1; }
TMP="$(mktemp -d "${TMPDIR:-/tmp}/bump-fix.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT

mkfix() { # mkfix <dir> [table-form]
  local F="$1"
  mkdir -p "$F/crates/a/src" "$F/crates/b/src" "$F/crates/c/src" "$F/crates/d/src"
  cat > "$F/Cargo.toml" <<'EOF'
[workspace]
resolver = "2"
members = ["crates/a", "crates/b", "crates/c", "crates/d"]

[workspace.package]
version = "0.1.0"
edition = "2021"
EOF
  local hdr='version.workspace = true
edition.workspace = true'
  printf '[package]\nname = "fix-a"\n%s\n' "$hdr" > "$F/crates/a/Cargo.toml"
  printf '[package]\nname = "fix-b"\n%s\n\n[dependencies]\nfix-a = { path = "../a", version = "0.1.0" }\n' \
    "$hdr" > "$F/crates/b/Cargo.toml"
  printf '[package]\nname = "fix-c"\n%s\n\n[dependencies]\nfix-a = { path = "../a", optional = true, version = "0.1.0" }\nfix-b = { path = "../b", default-features = false, version = "0.1.0" }\n\n[dev-dependencies]\nfix-d = { path = "../d" }\n' \
    "$hdr" > "$F/crates/c/Cargo.toml"
  if [ "${2:-}" = table-form ]; then
    printf '[package]\nname = "fix-d"\n%s\n\n[dependencies.fix-a]\npath = "../a"\nversion = "0.1.0"\n' \
      "$hdr" > "$F/crates/d/Cargo.toml"
  else
    printf '[package]\nname = "fix-d"\n%s\n' "$hdr" > "$F/crates/d/Cargo.toml"
  fi
  for c in a b c d; do echo '//! fixture' > "$F/crates/$c/src/lib.rs"; done
  (cd "$F" && cargo generate-lockfile --offline -q)
}

# ── a) the happy bump ─────────────────────────────────────────────────────────
F="$TMP/ok"; mkfix "$F"
out="$(bash "$SCRIPT" --root "$F" 0.1.0 0.2.0 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 0 ] || fail "happy bump exited $rc: $out"
printf '%s\n' "$out" | grep -q 'workspace.package + 3 path-dep reqs in 2 manifests' \
  || fail "counts line unexpected: $out"
printf '%s\n' "$out" | grep -q 'Cargo.lock: 4 workspace entries 0.1.0 -> 0.2.0; 0 registry' \
  || fail "lock line unexpected: $out"
grep -rq '"0\.1\.0"' "$F/Cargo.toml" "$F/crates" && fail "a 0.1.0 requirement survived" || true
grep -q '^version = "0.2.0"$' "$F/Cargo.toml" || fail "workspace version not moved"
grep -q '^fix-d = { path = "../d" }$' "$F/crates/c/Cargo.toml" || fail "path-only dev-dep was touched"
[ "$(grep -c 'version = "0.2.0"' "$F/Cargo.lock")" -eq 4 ] || fail "Cargo.lock not moved for 4 entries"

# ── b) <old> is not the workspace version → refused, nothing written ─────────
F="$TMP/wrongold"; mkfix "$F"; cp -R "$F" "$F.orig"
out="$(bash "$SCRIPT" --root "$F" 0.9.0 1.0.0 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 2 ] || fail "wrong <old> did not exit 2 (rc=$rc): $out"
diff -r "$F" "$F.orig" >/dev/null || fail "wrong <old> run modified the tree"

# ── c) a table-form requirement → count mismatch, nothing written ────────────
F="$TMP/table"; mkfix "$F" table-form; cp -R "$F" "$F.orig"
out="$(bash "$SCRIPT" --root "$F" 0.1.0 0.2.0 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 3 ] || fail "table-form requirement did not exit 3 (rc=$rc): $out"
printf '%s\n' "$out" | grep -q 'crates/d/Cargo.toml: cargo metadata counts 1, line edits found 0' \
  || fail "mismatch not named per manifest: $out"
diff -r "$F" "$F.orig" >/dev/null || fail "count-mismatch run modified the tree"

# ── d) malformed versions ─────────────────────────────────────────────────────
F="$TMP/ok"
bash "$SCRIPT" --root "$F" 0.2 0.3.0 >/dev/null 2>&1 && rc=0 || rc=$?
[ "$rc" -eq 2 ] || fail "malformed version did not exit 2 (rc=$rc)"

# ── e) the lock-diff guard: a registry entry changes → refused ──────────────
F="$TMP/orphan"; mkfix "$F"
printf '\n[[package]]\nname = "orphan-crate"\nversion = "1.0.0"\nsource = "registry+https://github.com/rust-lang/crates.io-index"\nchecksum = "%s"\n' \
  "$(printf '0%.0s' $(seq 1 64))" >> "$F/Cargo.lock"
out="$(bash "$SCRIPT" --root "$F" 0.1.0 0.2.0 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 4 ] || fail "a registry lock change did not exit 4 (rc=$rc): $out"
printf '%s\n' "$out" | grep -q -- '- orphan-crate 1.0.0 registry+' || fail "the registry entry was not named: $out"

if [ "$FAIL" -eq 0 ]; then say "ok — bump, refusals and lock-diff guard behave"; fi
exit "$FAIL"
