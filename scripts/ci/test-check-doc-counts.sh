#!/usr/bin/env bash
# test-check-doc-counts.sh — R8.25 self-test for scripts/check-doc-counts.sh
# (REQ-LD-045), registered in ci.yml's "CI scripts self-test" step. A fixture
# root and a saved metadata file (3 members, one `publish = false`): the true
# counts pass; a wrong member count, a wrong publishable count and a missing
# sentence each fail (exit 1); unreadable metadata is exit 2. No cargo needed.
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
CHECK="$ROOT/scripts/check-doc-counts.sh"
FAIL=0
say() { printf 'test-check-doc-counts: %s\n' "$*"; }
fail() { printf 'test-check-doc-counts: FAIL — %s\n' "$*" >&2; FAIL=1; }
TMP="$(mktemp -d "${TMPDIR:-/tmp}/doc-counts-fix.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$TMP/crates"
cat > "$TMP/meta.json" <<'J'
{"workspace_members": ["a 0.1.0", "b 0.1.0", "c 0.1.0"],
 "packages": [{"id": "a 0.1.0", "publish": null}, {"id": "b 0.1.0", "publish": null},
              {"id": "c 0.1.0", "publish": []}, {"id": "dep 1.0.0", "publish": null}]}
J
case_() { # case_ <want-rc> <label> <AGENTS.md line> [stderr token]
  printf '# x\n\n%s\n' "$3" > "$TMP/crates/AGENTS.md"
  local out rc=0
  out="$(bash "$CHECK" --root "$TMP" --metadata "$TMP/meta.json" 2>&1)" || rc=$?
  if [ "$rc" -ne "$1" ]; then fail "$2: rc=$rc (want $1): $out"
  elif [ -n "${4:-}" ] && ! printf '%s\n' "$out" | grep -qF -- "$4"; then fail "$2: no '$4': $out"
  else say "ok  $2"; fi
}
case_ 0 "true counts pass" "- The 3 workspace members (2 publishable; the other set publish = false) do things."
case_ 1 "wrong member count fails" "- The 4 workspace members (2 publishable; x) do things." "says 4 members / 2 publishable"
case_ 1 "wrong publishable count fails" "- The 3 workspace members (3 publishable; x) do things." "cargo metadata gives 3 / 2"
case_ 1 "missing sentence fails" "- Some members do things." "states no"
printf 'not json' > "$TMP/meta.json"
case_ 2 "unreadable metadata is a usage/IO error" "- The 3 workspace members (2 publishable; x)."
[ "$FAIL" -eq 0 ] && say "ok — derived counts, every mismatch and the IO error behave"
exit "$FAIL"
