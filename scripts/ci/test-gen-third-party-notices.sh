#!/usr/bin/env bash
# test-gen-third-party-notices.sh — self-test for the non-Cargo data leg of
# scripts/gen-third-party-notices.sh (REQ-LE-011; ADR-0457). Drives the
# generator's --check against mutated copies of the committed
# data-admissions input (HH_THIRD_PARTY_DATA) and asserts: the committed
# notices are in sync; removing the TB 2.1 row is a drift failure; a stale
# glob, an unknown member and a missing field each refuse. Needs cargo
# (the generator reads `cargo metadata`).
set -euo pipefail

ROOT=$(git rev-parse --show-toplevel)
cd "$ROOT"
GEN="scripts/gen-third-party-notices.sh"
DATA="scripts/third-party-data.json"
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
fails=0
say() { echo "test-gen-third-party-notices: $*"; }
bad() { echo "test-gen-third-party-notices: FAIL — $*" >&2; fails=$((fails + 1)); }

mutate() { # $1 out $2 python expression over `d` (the parsed input)
  python3 -I - "$DATA" "$1" "$2" <<'PY'
import json, sys
src, out, expr = sys.argv[1:4]
d = json.load(open(src))
exec(expr)
json.dump(d, open(out, "w"), indent=2)
PY
}

expect_fail() { # $1 label $2 stderr-substring $3 data-file
  if HH_THIRD_PARTY_DATA="$3" bash "$GEN" --check >"$TMP/out" 2>"$TMP/err"; then
    bad "$1 — --check passed"
  elif ! grep -qF -- "$2" "$TMP/err"; then
    bad "$1 — wrong failure: $(head -2 "$TMP/err")"
  fi
}

# 1. the committed notices are generated from the committed input.
bash "$GEN" --check >/dev/null || bad "committed THIRD_PARTY_NOTICES.md drifted"
grep -q '^### Terminal-Bench 2.1 benchmark task files — Apache-2.0$' THIRD_PARTY_NOTICES.md \
  || bad "TB 2.1 attribution entry absent from THIRD_PARTY_NOTICES.md"

# 2. mutation: removing the input row is a drift failure (never a silent omission).
mutate "$TMP/no-row.json" 'd["entries"] = [e for e in d["entries"] if e["id"] != "tb21-task-files"]'
expect_fail "row removed" "drifted" "$TMP/no-row.json"

# 3. a glob that matches no tracked file refuses.
mutate "$TMP/stale.json" 'd["entries"][0]["paths"].append("no-such-dir/*")'
expect_fail "stale glob" "matches no tracked file" "$TMP/stale.json"

# 3b. the cargo-free data leg (run on every head) refuses the same glob.
if HH_THIRD_PARTY_DATA="$TMP/stale.json" bash "$GEN" --check-data >/dev/null 2>"$TMP/err"; then
  bad "--check-data passed a stale glob"
fi
bash "$GEN" --check-data >/dev/null || bad "--check-data refused the committed input"

# 4. the input is closed: an unknown member, or an empty field, refuses.
mutate "$TMP/extra.json" 'd["entries"][0]["extra"] = "x"'
expect_fail "unknown member" "must carry exactly" "$TMP/extra.json"
mutate "$TMP/empty.json" 'd["entries"][0]["canary_notice"] = ""'
expect_fail "empty canary notice" "empty field" "$TMP/empty.json"

# the checkout is left clean (the generator's temp file is removed).
[ ! -e THIRD_PARTY_NOTICES.md.check-tmp ] || bad "check-tmp left behind"

if [ "$fails" -eq 0 ]; then say "OK (7 legs)"; else exit 1; fi
