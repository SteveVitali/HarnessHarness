#!/usr/bin/env bash
# test-branch-select.sh — R8.25 self-test for scripts/branch-select.sh (the
# BR-M selection rule and TSV recipe; REQ-LD-153, note 54 F18; ADR-0484),
# registered in ci.yml's "CI scripts self-test" step. A throwaway origin
# carries merged, excluded and unmerged heads:
#   selection: only merged heads outside every exclusion reach merged.tsv
#     (open-PR head and base, worktree, chainTip, --exclude, gh-pages each
#     recorded with its reason); unmerged heads are listed apart; the
#     printed sha256 is merged.tsv's;
#   acts: --emit-acts prints guard-grammar act-frozen lines in batches of
#     --batch-size; running batch 1 deletes exactly its rows from origin;
#     a head moved after selection makes its batch fail and deletes nothing;
#   usage: no --out, a batch size above 50, or an --emit-acts path that would
#     need quoting is exit 2; no temp dir is left.
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
SEL="$ROOT/scripts/branch-select.sh"
FAIL=0
say() { printf 'test-branch-select: %s\n' "$*"; }
fail() { printf 'test-branch-select: FAIL — %s\n' "$*" >&2; FAIL=1; }
TMP="$(mktemp -d "${TMPDIR:-/tmp}/branch-select-fix.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT
g() { git -c user.name=ci -c user.email=ci@localhost -c init.defaultBranch=main "$@"; }

O="$TMP/origin.git" W="$TMP/work" C="$TMP/clone"
g init -q --bare "$O"
g init -q "$W"
c() { echo "$1" > "$W/f"; g -C "$W" add f; g -C "$W" commit -qm "$1"; }
c base
for b in m1 m2 m3 wt prh prb tip ex gh-pages; do g -C "$W" branch "$b"; done
c ahead
g -C "$W" checkout -q -b u1 && c unmerged && g -C "$W" checkout -q main
g -C "$W" remote add origin "$O"
g -C "$W" push -q origin --all
g clone -q "$O" "$C"
g -C "$C" worktree add -q "$TMP/wt-checkout" wt
printf '[{"headRefName":"prh","baseRefName":"prb"}]\n' > "$TMP/prs.json"
printf 'chainTip:        tip\n' > "$TMP/LEDGER.md"

D="$TMP/out"
out="$(bash "$SEL" --out "$D" --remote "file://$O" --open-prs "$TMP/prs.json" \
  --worktrees "$C" --ledger "$TMP/LEDGER.md" --exclude ex --batch-size 2 \
  --emit-acts "$TMP/merged-committed.tsv" 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 0 ] || fail "selection exited $rc: $out"
[ "$(cut -f1 "$D/merged.tsv" | paste -sd' ' -)" = "m1 m2 m3" ] \
  && say "ok  merged.tsv is exactly the merged, unexcluded heads" \
  || fail "merged.tsv: $(cat "$D/merged.tsv")"
for want in $'prb\topen-pr-base' $'prh\topen-pr-head' $'wt\tworktree' $'tip\tchain-tip' \
            $'ex\texclude' $'gh-pages\tgh-pages'; do
  n="${want%%$'\t'*}" r="${want#*$'\t'}"
  awk -F'\t' -v n="$n" -v r="$r" '$1 == n && $3 == r {f=1} END {exit !f}' "$D/excluded.tsv" \
    || fail "excluded.tsv lacks $n ($r): $(cat "$D/excluded.tsv")"
done
[ "$FAIL" -eq 0 ] && say "ok  every exclusion is recorded with its reason"
[ "$(cut -f1 "$D/unmerged.tsv")" = "u1" ] && say "ok  unmerged heads listed apart" \
  || fail "unmerged.tsv: $(cat "$D/unmerged.tsv")"
want="$(python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$D/merged.tsv")"
printf '%s\n' "$out" | grep -qxF "branch-select: merged.tsv rows 3 sha256 $want" \
  && say "ok  printed sha256 is merged.tsv's" || fail "sha256 line wrong: $out"

acts="$(printf '%s\n' "$out" | grep '^- \*\*act-frozen\*\* act: BR-M-')"
[ "$(printf '%s\n' "$acts" | wc -l | tr -d ' ')" -eq 2 ] && say "ok  two batches of at most 2" \
  || fail "batches: $acts"
GRAMMAR='^- \*\*act-frozen\*\* act: BR-M-[0-9]{2} · command: `[^`]+`$'
printf '%s\n' "$acts" | grep -qvE "$GRAMMAR" && fail "an act line is outside the guard grammar" \
  || say "ok  act lines match the guard's act-frozen grammar"
cp "$D/merged.tsv" "$TMP/merged-committed.tsv"
cmd() { printf '%s\n' "$acts" | sed -n "${1}p" | sed 's/^[^`]*`//; s/`$//'; }
heads() { git -C "$O" for-each-ref --format='%(refname:strip=2)' refs/heads | paste -sd' ' -; }
(cd "$W" && bash -c "$(cmd 1)") >/dev/null 2>&1 || fail "batch 1 push failed"
case " $(heads) " in
  *" m1 "*|*" m2 "*) fail "batch 1 left m1/m2: $(heads)" ;;
  *" m3 "*) say "ok  batch 1 deleted exactly its rows" ;;
  *) fail "batch 1 deleted m3 too: $(heads)" ;;
esac
g -C "$W" checkout -q m3 && c moved && g -C "$W" push -q origin m3 && g -C "$W" checkout -q main
if (cd "$W" && bash -c "$(cmd 2)") >/dev/null 2>&1; then fail "moved head deleted (lease ignored)"
else case " $(heads) " in *" m3 "*) say "ok  a head moved since T is refused, not deleted" ;;
  *) fail "m3 gone after a refused batch" ;; esac; fi

bash "$SEL" >/dev/null 2>&1 && rc=0 || rc=$?
[ "$rc" -eq 2 ] && say "ok  no --out → usage (exit 2)" || fail "no --out gave rc=$rc"
bash "$SEL" --out "$TMP/x" --batch-size 51 >/dev/null 2>&1 && rc=0 || rc=$?
[ "$rc" -eq 2 ] && say "ok  batch size above 50 → usage (exit 2)" || fail "batch 51 gave rc=$rc"
bash "$SEL" --out "$TMP/x" --emit-acts "$TMP/a b.tsv" >/dev/null 2>&1 && rc=0 || rc=$?
[ "$rc" -eq 2 ] && say "ok  an --emit-acts path that needs quoting → usage (exit 2)" || fail "spaced emit path gave rc=$rc"
ls -d "${TMPDIR:-/tmp}"/hh-branch-select.* >/dev/null 2>&1 \
  && fail "a hh-branch-select temp dir was left behind" || say "ok  no temp dir left"

[ "$FAIL" -eq 0 ] && say "ok — selection, exclusions, batch acts and the lease behave"
exit "$FAIL"
