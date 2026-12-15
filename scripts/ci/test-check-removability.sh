#!/usr/bin/env bash
# Self-test for check-removability.sh --edges-only (R8.31d; ADR-0494; the
# 2026-12-14T17:52:44Z ruling's "a test that it still catches any other
# crate's edge"). Seeds mutated copies of `cargo metadata --no-deps` output
# through HH_REMOVABILITY_METADATA (no compile) and expects each case's
# result; a failing case must name the mutated edge, never just exit
# non-zero. HH_REMOVABILITY_SCRIPT selects the script under test (default:
# this tree's; R8.31d runs it against weakened copies).
set -euo pipefail
cd "$(dirname "$0")/../.."

SCRIPT="${HH_REMOVABILITY_SCRIPT:-scripts/check-removability.sh}"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
cargo metadata --format-version 1 --no-deps > "$TMP/real.json"

# mutate <out> <op> <src> <dst> [kind] — write a mutated copy of real.json.
#   add:      <src> gains a normal (or [kind]) required dependency on <dst>
#   required: the <src> -> <dst> edge loses `optional`
#   drop:     the <src> -> <dst> edge is removed
#   move:     <src>'s manifest_path moves (the same name elsewhere)
mutate() {
  python3 - "$TMP/real.json" "$@" <<'PY'
import json, sys
real, out, op, src, dst = sys.argv[1:6]
kind = sys.argv[6] if len(sys.argv) > 6 else None
meta = json.load(open(real))
pkg = next(p for p in meta['packages'] if p['name'] == src)
if op == 'add':
    pkg['dependencies'].append({'name': dst, 'source': None, 'req': '*',
        'kind': kind, 'rename': None, 'optional': False,
        'uses_default_features': True, 'features': [], 'target': None,
        'registry': None})
elif op == 'required':
    next(d for d in pkg['dependencies'] if d['name'] == dst)['optional'] = False
elif op == 'drop':
    pkg['dependencies'] = [d for d in pkg['dependencies'] if d['name'] != dst]
elif op == 'move':
    pkg['manifest_path'] = meta['workspace_root'] + '/crates/elsewhere/Cargo.toml'
json.dump(meta, open(out, 'w'))
PY
}

fails=0
n=0
# expect <pass|fail> <case> <metadata> [needle] — run the edges-only check.
expect() {
  local want=$1 case=$2 meta=$3 needle=${4:-}
  n=$((n + 1))
  local rc=0
  HH_REMOVABILITY_METADATA="$meta" bash "$SCRIPT" --edges-only >"$TMP/out" 2>&1 || rc=$?
  if [ "$want" = pass ] && [ "$rc" -eq 0 ]; then
    echo "test-check-removability: ok [$case] passes"
  elif [ "$want" = fail ] && [ "$rc" -ne 0 ] && grep -qE -- "$needle( |\$)" "$TMP/out"; then
    echo "test-check-removability: ok [$case] fails naming '$needle'"
  else
    fails=$((fails + 1))
    echo "test-check-removability: FAIL [$case] want $want${needle:+ naming '$needle'}, got rc $rc" >&2
    sed 's/^/    /' "$TMP/out" >&2
  fi
}

expect pass real-metadata "$TMP/real.json"

# hharness-ledger — no leg's allowed consumer — gains a required normal edge
# to each guarded crate: ten mutations, one per carved target.
for dst in hharness-hosting hharness-orchestrator hharness-subagent \
    hharness-fleet hharness-fleet-adapter hharness-evolution hharness-debt \
    hharness-mcp-lab hharness-acp hharness-cli; do
  mutate "$TMP/ledger-$dst.json" add hharness-ledger "$dst"
  expect fail "non-facade-edge:$dst" "$TMP/ledger-$dst.json" "hharness-ledger -> $dst"
done

# the facade's C4 edges are admitted only while optional
for dst in hharness-fleet hharness-evolution hharness-debt; do
  mutate "$TMP/req-$dst.json" required hharness "$dst"
  expect fail "c4-required:$dst" "$TMP/req-$dst.json" "hharness -> $dst"
done

# a listed edge the metadata no longer shows is a stale entry
for dst in hharness-hosting hharness-debt; do
  mutate "$TMP/drop-$dst.json" drop hharness "$dst"
  expect fail "stale-entry:$dst" "$TMP/drop-$dst.json" "stale carve-out entry"
  grep -qE "hharness -> $dst( |\$)" "$TMP/out" || { fails=$((fails + 1)); echo "test-check-removability: FAIL [stale-entry:$dst] the edge is not named" >&2; }
done

# the same name with another manifest path is not the facade
mutate "$TMP/moved.json" move hharness -
expect fail moved-manifest "$TMP/moved.json" "hharness -> hharness-hosting"

# a dev-dependency edge does not ship
mutate "$TMP/dev.json" add hharness-ledger hharness-hosting dev
expect pass dev-dependency "$TMP/dev.json"

# BL-49 unchanged: an extension-tier edge from a base crate fails, and the
# facade's one exception is hharness-varhost only
mutate "$TMP/ext.json" add hharness-ledger hharness-varhost
expect fail ext-edge:base "$TMP/ext.json" "hharness-ledger -> hharness-varhost"
mutate "$TMP/ext-facade.json" add hharness hharness-plugin-fixture
expect fail ext-edge:facade "$TMP/ext-facade.json" "hharness -> hharness-plugin-fixture"

if [ "$fails" -ne 0 ]; then
  echo "test-check-removability: $fails of $n case(s) failed" >&2
  exit 1
fi
echo "test-check-removability: OK — $n cases (the facade carve-out admits exactly its declared edges)"
