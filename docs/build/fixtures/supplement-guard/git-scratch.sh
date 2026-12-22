#!/usr/bin/env bash
# git-scratch.sh <root> <subject> — fixture-only (R8.1, AC-13): turn a scratch
# guard root into a git repository with three commits:
#   1. pre-round history — the tree WITHOUT the active round's manifest banner
#      (banner lines dropped; a mid-line mention such as `### Round 8 scope`
#      in a dated manifest line is masked, or `git log -S` would date the
#      round from this commit — R8.36a, 2026-12-22),
#      plus a scripts/site/config/inputs.json change by a pre-round row (it
#      must fall outside the round's range: the guard ignores it);
#   2. the banner commit — the manifest as copied (introduces `### Round 8 `);
#   3. a change to inputs.json committed with <subject>.
# The LEDGER's chainTip and buildBranchBase are created as branches at HEAD and
# pinnedBaseSha is rewritten to the first commit, so the ancestry legs run on
# real refs.
set -euo pipefail
root=$1 subject=$2
export GIT_AUTHOR_NAME=fixture GIT_AUTHOR_EMAIL=fixture@local
export GIT_COMMITTER_NAME=fixture GIT_COMMITTER_EMAIL=fixture@local
man="$root/docs/tickets/00_MANIFEST.md"
round=$(sed -n 's/^round:[[:space:]]*\([0-9][0-9]*\).*/\1/p' "$root/docs/build/LEDGER.md" | head -1)
cp "$man" "$root/.manifest.keep"
grep -v "^### Round $round " "$root/.manifest.keep" | sed "s/### Round $round /### Round-$round /g" > "$man"
mkdir -p "$root/scripts/site/config"
printf '{"fixture": "pre-round"}\n' > "$root/scripts/site/config/inputs.json"
git -C "$root" init -q
git -C "$root" add -A -- . ':!.manifest.keep'
git -C "$root" commit -qm "R7.10: pre-round input set (fixture)"
base=$(git -C "$root" rev-parse HEAD)
mv "$root/.manifest.keep" "$man"
git -C "$root" add -A
git -C "$root" commit -qm "Round $round registered (fixture)"
printf '{"fixture": "in-round"}\n' > "$root/scripts/site/config/inputs.json"
git -C "$root" add scripts/site/config/inputs.json
git -C "$root" commit -qm "$subject"
python3 - "$root" "$base" <<'PY'
import re, subprocess, sys
root, base = sys.argv[1], sys.argv[2]
p = f"{root}/docs/build/LEDGER.md"
t = open(p).read()
t, n = re.subn(r"(?m)^(pinnedBaseSha:\s+)[0-9a-f]{40}", rf"\g<1>{base}", t, count=1)
assert n == 1, "pinnedBaseSha absent"
open(p, "w").write(t)
for key in ("chainTip", "buildBranchBase"):
    ref = re.search(rf"(?m)^{key}:\s+(\S+)", t).group(1)
    subprocess.run(["git", "-C", root, "branch", "-f", ref], check=True)
PY
