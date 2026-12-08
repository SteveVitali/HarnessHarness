#!/usr/bin/env bash
# test-changelog-record.sh — R8.25 (REQ-LC-247/248, REQ-LD-134): checks the
# committed CHANGELOG.md at HEAD, registered in ci.yml's "CI scripts
# self-test" step.
#   1. `check-changelog.sh 0.2.0` passes at HEAD: every [0.2.0] bullet cites
#      a manifest row that landed (an invariant at every commit).
#   2. Two frozen texts stay byte-equal (pins over frozen records, which
#      BM-TEST-01 allows): the [0.1.0] entry ("No word of [0.1.0] SHALL
#      change") and the 2026-10-27/28 availability notes moved verbatim from
#      [Unreleased] under "Post-release availability notes". Both pins are the
#      sha256 of the text as it stood at 694dccd7, before the move.
#   3. The pins catch an edit: one changed word in either text fails.
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
FAIL=0
say() { printf 'test-changelog-record: %s\n' "$*"; }
fail() { printf 'test-changelog-record: FAIL — %s\n' "$*" >&2; FAIL=1; }
TMP="$(mktemp -d "${TMPDIR:-/tmp}/changelog-record.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT
git -C "$ROOT" show HEAD:CHANGELOG.md > "$TMP/CHANGELOG.md"

out="$(bash "$ROOT/scripts/check-changelog.sh" 0.2.0 2>&1)" && say "ok  [0.2.0] citations at HEAD: ${out#check-changelog: }" \
  || fail "check-changelog 0.2.0 at HEAD: $out"

pins() { # pins <file> → exit 0 when both frozen texts match their pins
  python3 - "$1" <<'PY'
import hashlib, sys
PIN_010 = "2a287b575de9019baff0ebd3b8b4825c5693840cb082220e7e7d169f0529b773"
PIN_MOVED = "f826454b46e528d77cb5f352d2d14199a5920cd546d5422fc9651c16b10738e6"
ln = open(sys.argv[1], encoding="utf-8").read().split("\n")
def at(h):
    if h not in ln:
        sys.exit("missing heading %r" % h)
    return ln.index(h)
s, e = at("## [0.1.0] — 2026-10-28"), at("### Post-release availability notes")
m = at("#### Availability note — 2026-10-27")
end = next((i for i in range(m + 1, len(ln)) if ln[i].startswith("## ")), len(ln))
got010 = hashlib.sha256("\n".join(ln[s:e]).rstrip("\n").encode()).hexdigest()
gotmv = hashlib.sha256("\n".join(ln[m + 1:end]).strip("\n").encode()).hexdigest()
bad = [n for n, g, p in (("[0.1.0] entry", got010, PIN_010),
                         ("moved availability notes", gotmv, PIN_MOVED)) if g != p]
sys.exit("changed: " + ", ".join(bad) if bad else 0)
PY
}
out="$(pins "$TMP/CHANGELOG.md" 2>&1)" && say "ok  [0.1.0] entry and moved notes byte-equal to their pins" \
  || fail "frozen CHANGELOG text: $out"
sed 's/^First public release\./First public release!/' "$TMP/CHANGELOG.md" > "$TMP/m1.md"
out="$(pins "$TMP/m1.md" 2>&1)" && fail "an edited [0.1.0] entry passed" \
  || { printf '%s\n' "$out" | grep -q '\[0.1.0\] entry' && say "ok  an edited [0.1.0] entry is refused" \
       || fail "edited [0.1.0] refused for the wrong reason: $out"; }
sed 's/^\*Update 2026-10-28:\* publication is complete/*Update 2026-10-28:* publication is done/' "$TMP/CHANGELOG.md" > "$TMP/m2.md"
out="$(pins "$TMP/m2.md" 2>&1)" && fail "an edited moved note passed" \
  || { printf '%s\n' "$out" | grep -q 'moved availability notes' && say "ok  an edited moved note is refused" \
       || fail "edited note refused for the wrong reason: $out"; }
[ "$FAIL" -eq 0 ] && say "ok — citations, frozen texts and their mutation checks hold"
exit "$FAIL"
