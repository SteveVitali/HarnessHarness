#!/usr/bin/env bash
# check-doc-counts.sh — R8.25 (launch spec REQ-LD-045; note 53 F10/F12): the
# workspace counts that crates/AGENTS.md states — "The <N> workspace members
# (<P> publishable; …" — equal `cargo metadata`: N workspace members, P of
# them without `publish = false`. Counts are derived, never pinned here.
#
#   check-doc-counts.sh [--root DIR] [--metadata FILE]
#
# --metadata reads a saved `cargo metadata --no-deps --format-version 1`
# output instead of running cargo (the self-test's fixture mode).
# Exit 0 ok · 1 mismatch · 2 usage/IO. Self-test: scripts/ci/test-check-doc-counts.sh.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)" META=""
while [ $# -gt 0 ]; do
  [ $# -ge 2 ] || { echo "check-doc-counts: $1 needs a value" >&2; exit 2; }
  case "$1" in
    --root) ROOT="$2" ;; --metadata) META="$2" ;;
    *) echo "check-doc-counts: unknown option $1" >&2; exit 2 ;;
  esac
  shift 2
done
if [ -z "$META" ]; then
  META="$(mktemp "${TMPDIR:-/tmp}/hh-doc-counts.XXXXXX")"
  trap 'rm -f "$META"' EXIT
  cargo metadata --no-deps --format-version 1 --manifest-path "$ROOT/Cargo.toml" > "$META" \
    || { echo "check-doc-counts: cargo metadata failed" >&2; exit 2; }
fi
python3 - "$ROOT/crates/AGENTS.md" "$META" <<'PY'
import json, re, sys
doc, meta = sys.argv[1], sys.argv[2]
try:
    m = json.load(open(meta))
    text = open(doc, encoding="utf-8").read()
except (OSError, ValueError) as e:
    print("check-doc-counts: %s" % e, file=sys.stderr); sys.exit(2)
ws = set(m["workspace_members"])
pk = [p for p in m["packages"] if p["id"] in ws]
members, publishable = len(ws), sum(1 for p in pk if p.get("publish") != [])
hit = re.search(r"The (\d+) workspace members \((\d+) publishable;", text)
if not hit:
    print("check-doc-counts: FAIL — crates/AGENTS.md states no "
          "'The <N> workspace members (<P> publishable;' count", file=sys.stderr); sys.exit(1)
got = (int(hit.group(1)), int(hit.group(2)))
if got != (members, publishable):
    print("check-doc-counts: FAIL — crates/AGENTS.md says %d members / %d publishable; "
          "cargo metadata gives %d / %d" % (got + (members, publishable)), file=sys.stderr)
    sys.exit(1)
print("check-doc-counts: OK — %d workspace members, %d publishable" % (members, publishable))
PY
