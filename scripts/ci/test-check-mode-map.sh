#!/usr/bin/env bash
# test-check-mode-map.sh — the fails-without self-test for
# scripts/check-mode-map.sh (R8.31; REQ-LC-232, alias REQ-LC-023; ADR-0488).
# A synthetic fixture repository (scratch only) carries a mode table, a
# claims-register surfaces list, reader pages, test inputs and one relocated
# record; the green fixture passes in both modes, then each leg is mutated and
# must be refused with its own leg id.
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/hh-mode-map-self.XXXXXX")"
trap 'rm -rf "$SCRATCH"' EXIT
pass=0; failn=0
say() { printf '%s\n' "test-check-mode-map: $*"; }
ok() { say "ok   — $*"; pass=$((pass + 1)); }
bad() { say "FAIL — $*"; failn=$((failn + 1)); }
export GIT_AUTHOR_NAME=fixture GIT_AUTHOR_EMAIL=fixture@local
export GIT_COMMITTER_NAME=fixture GIT_COMMITTER_EMAIL=fixture@local
CHECK="$ROOT/scripts/check-mode-map.sh"

F="$SCRATCH/base"
mkdir -p "$F/docs/assets/generated" "$F/docs/results" "$F/docs/notes" "$F/docs/program" \
  "$F/scripts/claims" "$F/crates/c/tests/fixtures" "$F/scripts/ci/fixtures"
printf '# Fixture\n' > "$F/README.md"
for p in guide style notes/n1 results/draft-first-results; do
  printf '# %s\n\nText.\n' "$p" > "$F/docs/$p.md"
done
printf '<svg/>\n' > "$F/docs/assets/a.svg"
printf '<svg/>\n' > "$F/docs/assets/generated/b.svg"
printf '# test input\n' > "$F/crates/c/tests/fixtures/input.md"
printf '# test input\n' > "$F/scripts/ci/fixtures/kit.md"
cat > "$F/scripts/claims/register.json" <<'EOF'
{"surfaces": {"readme": ["README.md"], "reader": ["docs/README.md", "docs/guide.md", "docs/style.md"],
 "write_up": ["docs/results/*-first-results.md"], "site": ["public"]}}
EOF
cat > "$F/docs/README.md" <<'EOF'
# Documentation

| Task | Document |
|---|---|
| Read the guide | [Guide](guide.md) — not a mode row |

| Mode | Meaning | How it changes |
|---|---|---|
| generated | Derived by a script | Regenerate |
| historical | A record | A dated entry |
| living | Current guidance | Edit in place |
| redirect | A generated stub at a moved path | Regenerate |

| Entry | Mode | Purpose |
|---|---|---|
| [guide.md](guide.md) | living | The guide |
| [style.md](style.md) · [README.md](README.md) | living | Style guide and this map |
| [assets/](assets/) | living | Figures |
| [assets/generated/](assets/generated/) | generated | Exported figures |
| [results/draft-first-results.md](results/draft-first-results.md) | living, then historical | The write-up |
| [notes/](notes/) | historical | Notes |
| [program/](program/) | historical | Moved records |
| The old path of every map entry | redirect | Stubs |
| [../README.md](../README.md) | living | Introduction |
EOF
printf '# moved record\n' > "$F/docs/program/old.md"
printf '<!-- hh-redirect/1 stub -->\n' > "$F/docs/old.md"
python3 - "$F" <<'PY'
import hashlib, json, sys
F = sys.argv[1]
raw = open(f"{F}/docs/program/old.md", "rb").read()
row = {"schema": "hh-docs-relocation/1", "from": "docs/old.md", "to": "docs/program/old.md",
       "sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw), "mode": "historical",
       "moved": "2026-12-01", "record": "ADR-0001", "permalink_commit": "abcdef1"}
open(f"{F}/docs/program/relocations.jsonl", "w").write(json.dumps(row, sort_keys=True) + "\n")
PY
git -C "$F" init -q
git -C "$F" add -A && git -C "$F" commit -qm base

if out=$(bash "$CHECK" "$F" 2>&1) && bash "$CHECK" --head "$F" >/dev/null 2>&1 \
   && grep -qF '8 human-facing Markdown files mapped, 5 reader pages' <<< "$out"; then
  ok "fixture green (working tree + --head; test inputs, a stub and a transition mode accepted)"
else bad "fixture not green: $(grep -E 'FAIL|OK' <<< "$out" | head -3)"; fi

# mut <name> <leg> <python mutation over $1; rw(rel, fn) rewrites a file>
mut() {
  local name="$1" leg="$2" code="$3" d="$SCRATCH/$1"
  cp -R "$F" "$d"
  python3 - "$d" <<PY
import os, sys
d = sys.argv[1]
def rw(rel, fn):
    p = os.path.join(d, rel); s = open(p).read(); open(p, "w").write(fn(s))
def add(rel, text="# new\n"):
    os.makedirs(os.path.dirname(os.path.join(d, rel)), exist_ok=True)
    open(os.path.join(d, rel), "w").write(text)
$code
PY
  git -C "$d" add -A
  local out
  if out=$(bash "$CHECK" "$d" 2>&1); then
    bad "mutation $name passed the checker"
  elif grep -qF "FAIL [$leg]" <<< "$out"; then
    ok "mutation $name refused with [$leg]"
  else
    bad "mutation $name refused, but not with [$leg]: $(grep FAIL <<< "$out" | head -2)"
  fi
}
mut unmapped-page complete 'add("docs/extra.md")'
mut unmapped-elsewhere complete 'add("tools/HOWTO.md")'
mut stub-without-redirect-row complete 'rw("docs/README.md", lambda s: s.replace("| The old path of every map entry | redirect | Stubs |\n", ""))'
mut unknown-mode vocabulary 'rw("docs/README.md", lambda s: s.replace("| [guide.md](guide.md) | living |", "| [guide.md](guide.md) | current |"))'
mut compound-label vocabulary 'rw("docs/README.md", lambda s: s.replace("| [notes/](notes/) | historical |", "| [notes/](notes/) | historical / frozen |"))'
mut transition-to-undocumented vocabulary 'rw("docs/README.md", lambda s: s.replace("living, then historical", "living, then archived"))'
mut transition-to-itself vocabulary 'rw("docs/README.md", lambda s: s.replace("living, then historical", "living, then living"))'
mut no-vocabulary-table vocabulary 'rw("docs/README.md", lambda s: s.replace("| Mode | Meaning |", "| Kind | Meaning |"))'
mut missing-target resolve 'rw("docs/README.md", lambda s: s + "| [gone.md](gone.md) | living | Missing |\n")'
mut reader-page-only-by-directory required 'rw("docs/README.md", lambda s: s.replace("| [guide.md](guide.md) | living | The guide |", "| [./](./) | living | Everything |"))'
mut write-up-without-row required 'rw("docs/README.md", lambda s: s.replace("| [results/draft-first-results.md](results/draft-first-results.md) | living, then historical | The write-up |", "| [results/](results/) | living | Results |"))'
mut generated-figures-living required 'rw("docs/README.md", lambda s: s.replace("| [assets/generated/](assets/generated/) | generated |", "| [assets/generated/](assets/generated/) | living |"))'
mut assets-row-missing required 'rw("docs/README.md", lambda s: s.replace("| [assets/](assets/) | living | Figures |\n", ""))'
mut register-unreadable required 'rw("scripts/claims/register.json", lambda s: "{")'

# --head reads committed HEAD: a fix left in the working tree is not tested
H="$SCRATCH/head"
cp -R "$F" "$H"
printf '# extra\n' > "$H/docs/extra.md"
git -C "$H" add -A && git -C "$H" commit -qm "unmapped page"
printf '| [extra.md](extra.md) | living | Extra |\n' >> "$H/docs/README.md"
if bash "$CHECK" "$H" >/dev/null 2>&1 && ! bash "$CHECK" --head "$H" >/dev/null 2>&1; then
  ok "--head tests committed HEAD, not the uncommitted fix"
else bad "--head did not test committed HEAD"; fi

if bash "$CHECK" --nope >/dev/null 2>&1; then bad "unknown option accepted"
else ok "unknown option refused (usage)"; fi

say "$pass passed, $failn failed"
[ "$failn" -eq 0 ]
