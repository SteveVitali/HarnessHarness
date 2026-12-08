#!/usr/bin/env bash
# branch-select.sh — R8.25: the BR-M selection rule and TSV recipe (launch
# spec REQ-LD-153, adopting REQ-LD-043; note 54 F18; ADR-0484). Read-only:
# it never pushes, deletes or fetches into an existing clone.
#
#   branch-select.sh --out DIR [--remote URL] [--open-prs FILE | --gh-repo R]
#                    [--worktrees CLONE]… [--ledger LEDGER.md] [--exclude NAME]…
#                    [--batch-size N] [--emit-acts TSV-PATH]
#
# At gate time T it takes one snapshot of the remote's heads from a scratch
# bare clone (commit objects only), so the shared repository's
# remote-tracking refs stay unchanged. A head is a candidate when its name
# is not `main` and its SHA is an ancestor of main's SHA in that snapshot.
# Excluded, with the reason recorded: heads and bases of open PRs (--open-prs
# reads `gh pr list --state open --json headRefName,baseRefName` output;
# --gh-repo runs that read itself), every branch checked out in a worktree of
# each --worktrees clone, the LEDGER chainTip (--ledger), each --exclude name,
# and gh-pages. Writes DIR/heads.tsv (every head), DIR/merged.tsv (the BR-M
# list, `name<TAB>sha`, sorted), DIR/excluded.tsv and DIR/unmerged.tsv, then
# prints the merged list's row count and sha256 — the values the readout pins.
# --emit-acts prints one guard-grammar act-frozen line per batch of at most
# --batch-size (default and maximum 50) rows: a leased atomic push over that
# slice of TSV-PATH (the committed copy of merged.tsv), so a branch that moved
# since T is refused rather than deleted. The emitted commands read TSV-PATH
# relative to the directory they run in (the repository root, by the
# readout's recipe). Exit 0 ok, 1 refused, 2 usage.
set -euo pipefail
REMOTE="https://github.com/SteveVitali/HarnessHarness"
OUT="" OPEN_PRS="" GH_REPO="" LEDGER="" EMIT="" BATCH=50
WORKTREES=() EXCLUDES=()
die() { echo "branch-select: $*" >&2; exit "${2:-1}"; }
while [ $# -gt 0 ]; do
  [ $# -ge 2 ] || die "$1 needs a value" 2
  case "$1" in
    --out) OUT="$2" ;;          --remote) REMOTE="$2" ;;
    --open-prs) OPEN_PRS="$2" ;; --gh-repo) GH_REPO="$2" ;;
    --worktrees) WORKTREES+=("$2") ;; --ledger) LEDGER="$2" ;;
    --exclude) EXCLUDES+=("$2") ;; --emit-acts) EMIT="$2" ;;
    --batch-size) BATCH="$2" ;;
    *) die "unknown option $1" 2 ;;
  esac
  shift 2
done
[ -n "$OUT" ] || die "--out DIR is required" 2
case "$BATCH" in ''|*[!0-9]*) die "--batch-size must be 1..50" 2 ;; esac
[ "$BATCH" -ge 1 ] && [ "$BATCH" -le 50 ] || die "--batch-size must be 1..50" 2
[ -z "$OPEN_PRS" ] || [ -z "$GH_REPO" ] || die "--open-prs and --gh-repo are exclusive" 2
case "$EMIT" in *[!A-Za-z0-9._/-]*) die "--emit-acts path must use only [A-Za-z0-9._/-] (it is pasted into the frozen command)" 2 ;; esac
mkdir -p "$OUT"
TMP="$(mktemp -d "${TMPDIR:-/tmp}/hh-branch-select.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT
export LC_ALL=C

git clone --quiet --bare --filter=tree:0 "$REMOTE" "$TMP/snap" \
  || die "scratch clone of $REMOTE failed"
git -C "$TMP/snap" for-each-ref --format='%(refname:strip=2)%09%(objectname)' refs/heads \
  | sort > "$OUT/heads.tsv"
MAIN="$(awk -F'\t' '$1 == "main" {print $2}' "$OUT/heads.tsv")"
[ -n "$MAIN" ] || die "the remote has no main head"

# exclusions: name<TAB>reason
: > "$TMP/excl"
if [ -n "$GH_REPO" ]; then
  gh pr list -R "$GH_REPO" --state open --limit 1000 \
    --json headRefName,baseRefName > "$TMP/prs.json" || die "gh pr list failed"
  OPEN_PRS="$TMP/prs.json"
fi
if [ -n "$OPEN_PRS" ]; then
  python3 -c 'import json,sys
for p in json.load(open(sys.argv[1])):
    print(p["headRefName"] + "\topen-pr-head"); print(p["baseRefName"] + "\topen-pr-base")' \
    "$OPEN_PRS" >> "$TMP/excl" || die "cannot read $OPEN_PRS"
fi
for c in ${WORKTREES[@]+"${WORKTREES[@]}"}; do
  git -C "$c" worktree list --porcelain >/dev/null 2>&1 || die "not a git clone: $c"
  git -C "$c" worktree list --porcelain | sed -n 's#^branch refs/heads/##p' \
    | awk '{print $0 "\tworktree"}' >> "$TMP/excl"
done
if [ -n "$LEDGER" ]; then
  tip="$(sed -n 's/^chainTip:[[:space:]]*//p' "$LEDGER" | head -1)"
  [ -n "$tip" ] || die "no chainTip in $LEDGER"
  printf '%s\tchain-tip\n' "$tip" >> "$TMP/excl"
fi
for e in ${EXCLUDES[@]+"${EXCLUDES[@]}"}; do printf '%s\texclude\n' "$e" >> "$TMP/excl"; done
printf 'gh-pages\tgh-pages\n' >> "$TMP/excl"

: > "$OUT/merged.tsv"; : > "$OUT/excluded.tsv"; : > "$OUT/unmerged.tsv"
while IFS=$'\t' read -r name sha; do
  [ "$name" = main ] && continue
  if ! git -C "$TMP/snap" merge-base --is-ancestor "$sha" "$MAIN"; then
    printf '%s\t%s\n' "$name" "$sha" >> "$OUT/unmerged.tsv"; continue
  fi
  why="$(awk -F'\t' -v n="$name" '$1 == n {print $2}' "$TMP/excl" | sort -u | paste -sd, -)"
  if [ -n "$why" ]; then printf '%s\t%s\t%s\n' "$name" "$sha" "$why" >> "$OUT/excluded.tsv"
  else printf '%s\t%s\n' "$name" "$sha" >> "$OUT/merged.tsv"; fi
done < "$OUT/heads.tsv"

rows="$(wc -l < "$OUT/merged.tsv" | tr -d ' ')"
digest="$(python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$OUT/merged.tsv")"
echo "branch-select: main $MAIN · heads $(wc -l < "$OUT/heads.tsv" | tr -d ' ') · merged $rows · excluded $(wc -l < "$OUT/excluded.tsv" | tr -d ' ') · unmerged $(wc -l < "$OUT/unmerged.tsv" | tr -d ' ')"
echo "branch-select: merged.tsv rows $rows sha256 $digest"

if [ -n "$EMIT" ]; then
  n=0 k=0
  while [ "$n" -lt "$rows" ]; do
    k=$((k + 1)); a=$((n + 1)); b=$((n + BATCH)); [ "$b" -le "$rows" ] || b="$rows"
    s="sed -n '${a},${b}p' $EMIT"
    printf -- "- **act-frozen** act: BR-M-%02d · command: \`git push --atomic origin \$(%s | awk '{printf \"--force-with-lease=refs/heads/%%s:%%s \", \$1, \$2}') \$(%s | awk '{printf \":refs/heads/%%s \", \$1}')\`\n" \
      "$k" "$s" "$s"
    n="$b"
  done
fi
