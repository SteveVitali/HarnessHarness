#!/usr/bin/env bash
# test-check-docsrs.sh — R8.24a (ADR-0483; ADR-0380 (d)): check-docsrs.sh
# with a `cargo` stub on PATH (`cargo metadata` answers a two-crate
# workspace; `cargo doc -p <crate>` fails for $DOCSRS_FAIL only), observed
# from outside in a private TMPDIR. A green run exits 0 and leaves nothing;
# a failing crate exits 1 and leaves exactly its log, at the path its FAIL
# line prints. No Rust build, no network.
set -euo pipefail

ROOT=$(git rev-parse --show-toplevel)
CHK="$ROOT/scripts/check-docsrs.sh"
TMP=$(mktemp -d "${TMPDIR:-/tmp}/test-docsrs.XXXXXX"); trap 'rm -rf "$TMP"' EXIT
. "$ROOT/scripts/ci/lib-temp-hygiene.sh"; TH_BASE="$TMP"
fails=0
say() { echo "test-check-docsrs: $*"; }
bad() { echo "test-check-docsrs: FAIL — $*" >&2; fails=$((fails + 1)); }

mkdir "$TMP/bin"
cat > "$TMP/bin/cargo" <<'EOF'
#!/usr/bin/env bash
case "$1" in
  metadata) printf '%s\n' '{"workspace_members":["a 0.1.0","b 0.1.0"],"packages":[
{"id":"a 0.1.0","name":"fix-a","publish":null,"targets":[{"kind":["lib"]}],"metadata":null},
{"id":"b 0.1.0","name":"fix-b","publish":null,"targets":[{"kind":["lib"]}],
 "metadata":{"docs":{"rs":{"all-features":true}}}}]}' ;;
  doc) echo "Documenting $3"
       [ "$3" != "${DOCSRS_FAIL:-}" ] || { echo "error: unresolved link"; exit 101; } ;;
  *) echo "cargo stub: unexpected $*" >&2; exit 64 ;;
esac
EOF
chmod +x "$TMP/bin/cargo"

temp_hygiene_observe green env PATH="$TMP/bin:$PATH" bash "$CHK" >"$TMP/out" 2>&1
if [ "$TH_RC" -eq 0 ] && [ -z "$TH_LEFT" ] && grep -q '  ok fix-a (defaults)' "$TMP/out" \
   && grep -q '  ok fix-b (--all-features)' "$TMP/out"; then
  say "ok  green run (rc 0) leaves nothing in TMPDIR"
else
  bad "green run: rc=$TH_RC, left [$TH_LEFT]: $(tail -3 "$TMP/out")"
fi

temp_hygiene_observe failing env DOCSRS_FAIL=fix-b PATH="$TMP/bin:$PATH" bash "$CHK" >"$TMP/out" 2>&1
printed=$(sed -n 's/^check-docsrs: FAIL fix-b (args: --all-features) — see //p' "$TMP/out")
if [ "$TH_RC" -eq 1 ] && [ -n "$printed" ] && [ "$TH_LEFT" = "$printed" ] \
   && grep -q '^check-docsrs: FAIL — fix-b$' "$TMP/out"; then
  say "ok  failing crate (rc 1) leaves only its printed log"
else
  bad "failing crate: rc=$TH_RC, left [$TH_LEFT], printed [$printed]: $(tail -3 "$TMP/out")"
fi

[ "$fails" -eq 0 ] || { echo "test-check-docsrs: $fails failure(s)" >&2; exit 1; }
echo "test-check-docsrs: OK"
