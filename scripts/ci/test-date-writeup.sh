#!/usr/bin/env bash
# test-date-writeup.sh — R8.28 self-test for scripts/launch/date-writeup.sh
# (REQ-LC-230 alias hook; split review SR-05; ADR-0486), registered in
# ci.yml's "CI scripts self-test" step. Over a fixture tree: --dry-run
# changes nothing; the dating renames the write-up, sets its dateline and
# rewrites the inbound links it discovers (inline, reference, bare URL,
# href) while a plain mention and a protected record stay; --check passes
# on that and fails when an unrelated line, another write-up line or a
# missed link is mutated; bad dates and a second dating refuse; a commit
# that left edits unstaged fails --rev. Then a --dry-run on the real tree
# leaves the working tree unchanged and rewrites documentation only. The
# draft's name is spelled in two pieces here, so the real-tree recipe
# never sees this file as an inbound link.
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
TOOL="$ROOT/scripts/launch/date-writeup.sh"
FAIL=0
say() { printf 'test-date-writeup: %s\n' "$*"; }
fail() { printf 'test-date-writeup: FAIL — %s\n' "$*" >&2; FAIL=1; }
TMP="$(mktemp -d "${TMPDIR:-/tmp}/date-writeup-fix.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT
D=2026-12-20
N="YYYY-MM-DD"-first-results.md
DRAFT=docs/results/$N
DATED="docs/results/$D-first-results.md"
LINE='*Dateline: not yet dated. This is a living draft until the launch signature; it takes that date and is historical from then on.*'

w() { printf '%s\n' "${2//@N@/$N}" > "$1"; } # w <file> <text with @N@>
seed() { # seed <dir>: a committed fixture tree
  local r="$1"
  rm -rf "$r"; mkdir -p "$r/docs/results" "$r/docs/launch" "$r/docs/build/runs"
  w "$r/$DRAFT" "# First results

$LINE

Body line.

[top](#first-results) · [this page](@N@)"
  w "$r/docs/results/README.md" "# Results

- [The write-up](@N@) is the long form.
- Unrelated line."
  # the mode map (scripts/docmap.py's grammar) the recipe protects by (R9.5):
  # only `living` entries are rewritten; build/ is append-only
  w "$r/docs/README.md" "| Mode | Meaning |
|---|---|
| living | kept current |
| append-only | appended, never rewritten |

| Entry | Mode |
|---|---|
| [write-up](results/@N@#summary) | living |
| [this map](README.md) | living |
| [results](results/) | living |
| [launch](launch/) | living |
| [other](other.md) | living |
| [runs](build/) | append-only |"
  w "$r/docs/launch/x-thread.md" "Final slot: https://github.com/o/r/blob/main/docs/results/@N@"
  w "$r/docs/launch/hn-brief.md" "See [the write-up][wu] and [the long form](<../results/@N@>).

[wu]: ../results/@N@
<a href=\"../results/@N@\">long form</a>"
  w "$r/docs/other.md" "The draft lives at \`docs/results/@N@\` until dated."
  w "$r/docs/build/runs/X.md" "Run record: [draft](../../results/@N@)"
  w "$r/docs/unmapped.md" "Not in the map: [draft](results/@N@)"
  w "$r/docs/launch/courtesy-note.md" "Elsewhere: [not ours](../elsewhere/@N@)"
  git -C "$r" init -q && git -C "$r" add -A &&
    git -C "$r" -c user.name=t -c user.email=t@example.invalid commit -qm seed
}
run() { local rc=0; OUT="$(bash "$TOOL" "$@" 2>&1)" || rc=$?; RC=$rc; }
expect() { # expect <want-rc> <label> [output token]
  if [ "$RC" -ne "$1" ]; then fail "$2: rc=$RC (want $1): $OUT"
  elif [ -n "${3:-}" ] && ! printf '%s\n' "$OUT" | grep -qF -- "$3"; then fail "$2: no '$3': $OUT"
  else say "ok  $2"; fi
}
tree_sum() { (cd "$1" && git status --porcelain && find . -path ./.git -prune -o -type f -print0 | sort -z | xargs -0 shasum -a 256); }

R="$TMP/r"; seed "$R"
before="$(tree_sum "$R")"
run --root "$R" --dry-run "$D"
expect 0 "dry run prints the dating diff" "+$(printf '%s' '*Dateline: 2026-12-20')"
printf '%s\n' "$OUT" | grep -qF "rename $DRAFT → $DATED" || fail "dry run: no rename line"
[ "$before" = "$(tree_sum "$R")" ] && say "ok  dry run leaves the fixture tree unchanged" || fail "dry run changed the fixture tree"

run --root "$R" "$D"
expect 0 "apply renames, dates and rewrites" "4 inbound-link file(s) rewritten"
printf '%s\n' "$OUT" | grep -qF "kept (protected record) docs/build/runs/X.md:1" || fail "the protected link was not reported as kept"
printf '%s\n' "$OUT" | grep -qF "kept (protected record) docs/unmapped.md:1" && say "ok  a file the mode map does not cover keeps its link (docmap, fail closed; R9.5)" || fail "an unmapped file's link was rewritten (protection must come from docmap)"
[ ! -e "$R/$DRAFT" ] && [ -f "$R/$DATED" ] || fail "rename not done"
grep -qF "*Dateline: $D, the date of the launch signature." "$R/$DATED" || fail "dateline not set"
grep -qF "[this page]($D-first-results.md)" "$R/$DATED" || fail "the draft's link to itself not rewritten"
grep -qF "(<../results/$D-first-results.md>)" "$R/docs/launch/hn-brief.md" || fail "angle-bracket link not rewritten"
[ -z "$(git -C "$R" diff --name-only)" ] && say "ok  apply stages every change it makes" || fail "apply left unstaged changes: $(git -C "$R" diff --name-only)"
grep -qF "[The write-up]($D-first-results.md)" "$R/docs/results/README.md" || fail "inline link not rewritten"
grep -qF "(results/$D-first-results.md#summary)" "$R/docs/README.md" || fail "fragment link not rewritten"
grep -qF "docs/results/$D-first-results.md" "$R/docs/launch/x-thread.md" || fail "bare URL not rewritten"
grep -qF "[wu]: ../results/$D-first-results.md" "$R/docs/launch/hn-brief.md" || fail "reference link not rewritten"
grep -qF "href=\"../results/$D-first-results.md\"" "$R/docs/launch/hn-brief.md" || fail "href not rewritten"
grep -qF "\`docs/results/$N\`" "$R/docs/other.md" || fail "a plain mention was rewritten"
grep -qF "(../../results/$N)" "$R/docs/build/runs/X.md" || fail "a protected record was rewritten"
grep -qF "(../elsewhere/$N)" "$R/docs/launch/courtesy-note.md" || fail "a link to another path was rewritten"
run --root "$R" --check "$D"
expect 0 "check passes the dating change"

run --root "$R" "$D"
expect 2 "a second dating refuses" "no draft"
run --root "$R" --check 2026-13-01
expect 2 "an impossible date refuses" "not a YYYY-MM-DD date"
run --root "$R" 20261220
expect 2 "a malformed date refuses" "not a YYYY-MM-DD date"
run --root "$R" --dry-run 2026-02-30
expect 2 "a day the month lacks refuses" "not a YYYY-MM-DD date"
seed "$R"; : > "$R/$DATED"
run --root "$R" "$D"
expect 2 "an existing dated file refuses" "already exists"
seed "$R"; printf '%s\n' "$LINE" >> "$R/$DRAFT"
run --root "$R" --dry-run "$D"
expect 2 "two datelines refuse" "exactly one undated dateline"

mutate() { # mutate <label> <file> <sed expr> [token]
  seed "$R"; bash "$TOOL" --root "$R" "$D" >/dev/null
  sed -i.bak "$3" "$R/$2" && rm -f "$R/$2.bak"
  run --root "$R" --check "$D"
  expect 1 "check fails: $1" "${4:-not a dating change}"
}
mutate "an unrelated line edited" docs/results/README.md 's/Unrelated line/Edited line/'
mutate "another write-up line edited" "$DATED" 's/Body line/Edited body/'
mutate "an inbound link missed" docs/results/README.md "s/$D-first-results.md/YYYY-MM-DD-first-results.md/" "still names the draft"
mutate "a protected record edited" docs/build/runs/X.md 's/Run record/Record/' "protected record changed"
mutate "the dateline undone" "$DATED" "s/^\*Dateline: .*/$(printf '%s' "$LINE" | sed 's/[*.]/\\&/g')/" "the dateline is not set"
seed "$R"; bash "$TOOL" --root "$R" "$D" >/dev/null
cp "$R/$DATED" "$R/$DRAFT"
run --root "$R" --check "$D"
expect 1 "check fails: the draft left in place" "the draft is still present"
seed "$R"; bash "$TOOL" --root "$R" "$D" >/dev/null
git -C "$R" rm -q --cached docs/launch/courtesy-note.md && rm "$R/docs/launch/courtesy-note.md"
run --root "$R" --check "$D"
expect 1 "check fails: a file deleted" "courtesy-note.md: deleted"
seed "$R"; bash "$TOOL" --root "$R" "$D" >/dev/null
printf 'new\n' > "$R/docs/stray.md"
run --root "$R" --check "$D"
expect 1 "check fails: a file added" "docs/stray.md: added"
seed "$R"; bash "$TOOL" --root "$R" "$D" >/dev/null
git -C "$R" add -A && git -C "$R" -c user.name=t -c user.email=t@example.invalid commit -qm date
run --root "$R" --check "$D" --base HEAD~1 --rev HEAD
expect 0 "check passes the committed dating against its parent"
# an incomplete commit: only the rename committed, the edits left unstaged
seed "$R"; bash "$TOOL" --root "$R" "$D" >/dev/null
git -C "$R" reset -q && git -C "$R" add -A "$DRAFT" "$DATED"
git -C "$R" -c user.name=t -c user.email=t@example.invalid commit -qm partial
run --root "$R" --check "$D" --base HEAD~1 --rev HEAD
expect 1 "check fails a commit that left the link rewrites out" "still names the draft"
run --root "$R" --check "$D" --base HEAD~1
expect 2 "a work-tree check against an older base refuses while dirty" "uncommitted changes"

# the real tree (AC-4): a dry run leaves the working tree unchanged
if git -C "$ROOT" cat-file -e "HEAD:$DRAFT" 2>/dev/null && [ -f "$ROOT/$DRAFT" ]; then
  before="$(git -C "$ROOT" status --porcelain; shasum -a 256 "$ROOT/$DRAFT")"
  run --root "$ROOT" --dry-run "$D"
  expect 0 "real tree: dry run" "would rename $DRAFT"
  printf '%s\n' "$OUT" | grep -q '^+++ b/docs/results/README.md' || fail "real tree: the results index does not link the write-up"
  printf '%s\n' "$OUT" | grep -q '^+++ b/docs/README.md' || fail "real tree: the mode map does not link the write-up"
  odd="$(printf '%s\n' "$OUT" | sed -n 's#^+++ b/##p' | grep -Ev '^(docs/|README\.md$)' || true)"
  [ -z "$odd" ] && say "ok  real tree: the dry run rewrites documentation only" || fail "real tree: the dry run would rewrite $odd"
  [ "$before" = "$(git -C "$ROOT" status --porcelain; shasum -a 256 "$ROOT/$DRAFT")" ] \
    && say "ok  real tree: dry run leaves the working tree unchanged" \
    || fail "real tree: the dry run changed the working tree"
else
  say "real tree: no draft at $DRAFT (already dated) — dry-run leg not applicable"
fi
[ "$FAIL" -eq 0 ] && say "ok — dry run, dating, check and refusals behave"
exit "$FAIL"
