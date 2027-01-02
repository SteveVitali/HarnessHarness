#!/usr/bin/env bash
# test-check-relocations.sh — the fails-without self-test for the R8.6 docs
# relocation machinery (REQ-LC-113, REQ-LC-104/105; ADR-0460): the resolver
# docs/build/tools/relocation.py, scripts/gen-redirect-stubs.py and
# scripts/check-relocations.sh. A synthetic fixture repository (scratch only;
# synthetic paths, never a real old path) is moved through the map, then each
# F11 leg is mutated and must be refused. When the external build-memory
# checkout is present (AGENT_SKILLS_ROOT), check-history.sh must flag a
# mutated earlier map line and an edited moved record under the repo's
# history.policy; without it that leg prints skipped(…) and is never a pass.
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
cd "$ROOT"
SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/hh-relocations-self.XXXXXX")"
trap 'rm -rf "$SCRATCH"' EXIT
pass=0; failn=0
say() { printf '%s\n' "test-check-relocations: $*"; }
ok() { say "ok   — $*"; pass=$((pass + 1)); }
bad() { say "FAIL — $*"; failn=$((failn + 1)); }
export GIT_AUTHOR_NAME=fixture GIT_AUTHOR_EMAIL=fixture@local
export GIT_COMMITTER_NAME=fixture GIT_COMMITTER_EMAIL=fixture@local
CHECK="$ROOT/scripts/check-relocations.sh"
GEN="$ROOT/scripts/gen-redirect-stubs.py"

# ---- resolver unit checks (relocation.py) ----
if python3 - "$ROOT/docs/build/tools/relocation.py" "$SCRATCH/unit" <<'PY'
import importlib.util, json, os, sys
spec = importlib.util.spec_from_file_location("relocation", sys.argv[1])
R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
d = sys.argv[2]; os.makedirs(d + "/docs/program")
assert R.load(d) == [] and R.resolve(d, "docs/a.md") == "docs/a.md"   # absent map = empty
e = {"schema": R.SCHEMA, "from": "docs/a.md", "to": "docs/program/x/a.md", "sha256": "0" * 64,
     "bytes": 1, "mode": "frozen", "moved": "2026-12-01", "record": "ADR-0001",
     "permalink_commit": "abcdef1"}
line = lambda **k: json.dumps({**e, **k}) + "\n"
def write(text): open(d + "/" + R.MAP, "w").write(text)
write(line())
assert R.resolve(d, "docs/a.md") == "docs/program/x/a.md"
assert R.resolve(d, "docs/b.md") == "docs/b.md"
bad = {"truncated": '{"schema": ', "no newline": line().rstrip("\n"),
       "duplicate from": line() + line(to="docs/program/x/b.md"),
       "duplicate to": line() + line(**{"from": "docs/b.md"}),
       "chain": line() + line(**{"from": "docs/program/x/a.md", "to": "docs/program/y/a.md"}),
       "non-canonical": line(to="docs/program/../a.md"), "outside docs": line(to="x/a.md"),
       "schema id": line(schema="hh-docs-relocation/2"), "mode": line(mode="redirect"),
       "extra field": json.dumps({**e, "x": 1}) + "\n",
       "duplicate key": '{"schema": "a", ' + line()[1:],
       "bytes type": line(bytes="1")}
for name, text in bad.items():
    write(text)
    try:
        R.load(d)
    except R.RelocationError:
        continue
    raise SystemExit(f"malformed map accepted: {name}")
PY
then ok "resolver: resolve/identity/absent-map + 12 malformed maps rejected"
else bad "resolver unit checks"; fi

# ---- a fixture repository moved through the map ----
F="$SCRATCH/base"
mkdir -p "$F/docs/adr" "$F/scripts"
cat > "$F/Cargo.toml" <<'EOF'
[workspace.package]
repository = "https://github.com/example/fixture"
EOF
printf '# ADR-0001: fixture relocation\n' > "$F/docs/adr/ADR-0001-fixture.md"
cat > "$F/docs/record.md" <<'EOF'
# Fixture record — frozen
<a id="s1"></a>
## 1. First section
Text with a [sibling link](guide.md) and a [deep link](../Cargo.toml).
## `Code` heading & more
```
## not a heading (fenced)
```
EOF
printf '# Fix page\n\nA living page.\n' > "$F/docs/fix.md"
printf '# Guide\n\nRead [the record](program/fix/record.md).\n' > "$F/docs/guide.md"
printf '# Old report\n\nIt cited [the record](record.md).\n' > "$F/docs/old-report.md"
cat > "$F/docs/README.md" <<'EOF'
# Documentation
| Mode | Meaning | Change rule |
|---|---|---|
| redirect | A generated stub at a moved path | Regenerate; never hand-edit |
| [guide.md](guide.md) | living | The guide |
| [old-report.md](old-report.md) | historical | A dated record |
| [program/README.md](program/README.md) | living | Moved records |
EOF
printf '#!/usr/bin/env bash\necho fixture\n' > "$F/scripts/tool.sh"
git -C "$F" init -q
git -C "$F" add -A && git -C "$F" commit -qm base
PERMA=$(git -C "$F" rev-parse HEAD)
mkdir -p "$F/docs/program/fix"
git -C "$F" mv docs/record.md docs/program/fix/record.md
git -C "$F" mv docs/fix.md docs/fixes.md
printf '# Moved records\n' > "$F/docs/program/README.md"
python3 - "$F" "$PERMA" <<'PY'
import hashlib, json, sys
F, perma = sys.argv[1:3]
rows = []
for frm, to, mode in (("docs/record.md", "docs/program/fix/record.md", "frozen"),
                      ("docs/fix.md", "docs/fixes.md", "living")):
    raw = open(f"{F}/{to}", "rb").read()
    rows.append(json.dumps({"schema": "hh-docs-relocation/1", "from": frm, "to": to,
                            "sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw),
                            "mode": mode, "moved": "2026-12-01", "record": "ADR-0001",
                            "permalink_commit": perma}, sort_keys=True))
open(f"{F}/docs/program/relocations.jsonl", "w").write("".join(r + "\n" for r in rows))
PY
python3 "$GEN" "$F" >/dev/null
git -C "$F" add -A && git -C "$F" commit -qm move

if bash "$CHECK" "$F" >/dev/null 2>&1 && bash "$CHECK" --head "$F" >/dev/null 2>&1 \
   && python3 "$GEN" --check "$F" >/dev/null 2>&1; then
  ok "fixture move green (working tree + --head + generator --check)"
else bad "fixture move not green: $(bash "$CHECK" "$F" 2>&1 | grep FAIL | head -3)"; fi

stub="$F/docs/record.md"
if grep -qF '<!-- hh-redirect/1 to="docs/program/fix/record.md"' "$stub" \
   && grep -qF '<a id="s1"></a>[s1 →](program/fix/record.md#s1)' "$stub" \
   && grep -qF '<a id="1-first-section"></a>' "$stub" \
   && grep -qF '<a id="code-heading--more"></a>' "$stub" \
   && ! grep -qF 'not-a-heading' "$stub" \
   && grep -qF "https://github.com/example/fixture/blob/$PERMA/docs/record.md" "$stub" \
   && grep -qF '[`docs/program/fix/`](program/fix/)' "$F/docs/fix.md" \
   && grep -qF 'renamed to [`docs/fixes.md`](fixes.md)' "$F/docs/fix.md"; then
  ok "stubs: marker, <a id> + heading-slug forwarding, permalink, two-target living stub"
else bad "stub content"; sed -n '1,40p' "$stub" "$F/docs/fix.md" >&2; fi

# census --to-prefix (R8.30): one move set's census; a prefix no entry has selects none
RELO="$ROOT/docs/build/tools/relocation.py"
if got=$(python3 "$RELO" census "$F" --to-prefix docs/program/fix/ 2>/dev/null) \
   && grep -qF 'relocation census [working-tree]: 1 files, 2 relative links' <<<"$got" \
   && ! python3 "$RELO" census "$F" --to-prefix docs/program/other/ >/dev/null 2>&1 \
   && { python3 "$RELO" census "$F" --to-prefix x --spec-table docs/program/fix/record.md \
          >/dev/null 2>&1; [ $? -eq 2 ]; }; then
  ok "census --to-prefix selects one move set (a non-matching prefix has no pairs; with --spec-table it is a usage error)"
else bad "census --to-prefix"; fi

# mut <name> <leg> <commit:yes|no|amend> <python mutation over $1> — `amend` folds the
# change into the move commit, so the map still only appends against its parent
mut() {
  local name="$1" leg="$2" commit="$3" code="$4" d="$SCRATCH/$1"
  cp -R "$F" "$d"
  python3 - "$d" <<PY
import json, os, re, sys
d = sys.argv[1]
def rw(rel, fn):
    p = os.path.join(d, rel); s = open(p).read(); open(p, "w").write(fn(s))
$code
PY
  [ "$commit" = yes ] && git -C "$d" commit -qam "$name"
  [ "$commit" = amend ] && git -C "$d" commit -qa --amend --no-edit
  local out
  if out=$(bash "$CHECK" "$d" 2>&1); then
    bad "mutation $name passed the checker"
  elif grep -qF "FAIL [$leg]" <<< "$out"; then
    ok "mutation $name refused with [$leg]"
  else
    bad "mutation $name refused, but not with [$leg]: $(grep FAIL <<< "$out" | head -2)"
  fi
}
mut moved-byte-flip moved no 'rw("docs/program/fix/record.md", lambda s: s.replace("Text", "Test", 1))'
mut stub-target stub no 'rw("docs/record.md", lambda s: s.replace("to=\"docs/program/fix/record.md\"", "to=\"docs/program/fix/other.md\"", 1))'
mut stub-deleted stub no 'os.remove(os.path.join(d, "docs/record.md"))'
mut stub-hand-edit stub no 'rw("docs/record.md", lambda s: s + "\nA hand-written note.\n")'
mut permalink-wrong permalink amend 'rw("docs/program/relocations.jsonl", lambda s: re.sub(r"\"permalink_commit\": \"[0-9a-f]+\"", "\"permalink_commit\": \"0000000\"", s))'
mut living-link-to-stub living no 'rw("docs/guide.md", lambda s: s + "\nAlso [the old path](record.md#s1).\n")'
mut code-literal code no 'rw("scripts/tool.sh", lambda s: s + "cat docs/record.md\n")'
mut map-earlier-line-edited schema no 'rw("docs/program/relocations.jsonl", lambda s: s.replace("2026-12-01", "2026-12-02", 1))'
mut map-malformed schema yes 'rw("docs/program/relocations.jsonl", lambda s: s + "{\"schema\": \n")'
mut map-duplicate-from schema yes 'rw("docs/program/relocations.jsonl", lambda s: s + s.splitlines()[0].replace("docs/program/fix/record.md", "docs/program/fix/r2.md") + "\n")'
mut mode-map-redirect-row mode-map no 'rw("docs/README.md", lambda s: s.replace("| redirect |", "| redirected |"))'
mut moved-carries-marker moved no 'rw("docs/program/fix/record.md", lambda s: "<!-- hh-redirect/1 to=\"x\" -->\n" + s)'
mut permalink-wrong-sha permalink amend 'rw("docs/program/relocations.jsonl", lambda s: re.sub(r"\"sha256\": \"[0-9a-f]+\"", "\"sha256\": \"" + "0" * 64 + "\"", s, count=1))'
mut map-earlier-line-committed schema yes 'rw("docs/program/relocations.jsonl", lambda s: s.replace("2026-12-01", "2026-12-02", 1))'
mut mode-map-program-row mode-map no 'rw("docs/README.md", lambda s: s.replace("(program/README.md)", "(program/INDEX.md)"))'
mut renamed-living-page-links-stub living no 'rw("docs/fixes.md", lambda s: s + "\nSee [the old record](record.md).\n")'
mut code-stale-allow code no 'os.makedirs(os.path.join(d, "scripts/ci")); open(os.path.join(d, "scripts/ci/relocation-literals.allow"), "w").write("scripts/tool.sh\tcat docs/record.md\t# a line that is not there\n")'

# positive controls: an allow-listed literal and a historical record's old link stay green
P="$SCRATCH/allowed"; cp -R "$F" "$P"
printf 'cat docs/record.md  # logical identity\n' >> "$P/scripts/tool.sh"
mkdir -p "$P/scripts/ci"
printf 'scripts/tool.sh\tcat docs/record.md  # logical identity\t# fixture identity literal, never opened\n' \
  > "$P/scripts/ci/relocation-literals.allow"
git -C "$P" add -A && git -C "$P" commit -qm allowed
if bash "$CHECK" "$P" >/dev/null 2>&1; then
  ok "controls: allow-listed literal and historical record link (docs/old-report.md) accepted"
else bad "controls refused: $(bash "$CHECK" "$P" 2>&1 | grep FAIL | head -2)"; fi

H="$SCRATCH/hand"; cp -R "$F" "$H"
printf 'edited\n' >> "$H/docs/record.md"
if python3 "$GEN" --check "$H" >/dev/null 2>&1; then bad "generator --check accepted a hand-edited stub"
else ok "generator --check refuses a hand-edited stub"; fi

# ---- check-history.sh under the repo's history.policy ----
CH="${AGENT_SKILLS_ROOT:-}/skills/build-memory/scripts/check-history.sh"
if [ -n "${AGENT_SKILLS_ROOT:-}" ] && [ -f "$CH" ]; then
  Hh="$SCRATCH/history"; cp -R "$F" "$Hh"
  mkdir -p "$Hh/docs/build/tools/record_policy"
  cp docs/build/README.md "$Hh/docs/build/README.md"
  cp docs/build/tools/record_policy/history.policy "$Hh/docs/build/tools/record_policy/"
  git -C "$Hh" add -A && git -C "$Hh" commit -qm policy
  B=$(git -C "$Hh" rev-parse HEAD)
  hist() {  # hist <name> <expect-rc> <grep> — judge HEAD~1..HEAD, then reset
    local out rc
    # run from inside the fixture: check-history.sh expands policy globs such as
    # docs/program/*/*.md against its working directory (R8.7 finding), so a
    # real checkout that now holds moved records would mask the fixture's path
    out=$(cd "$Hh" && bash "$CH" --repo "$Hh" --range "$B..HEAD" --no-hook --json "$SCRATCH/h.json" 2>&1) && rc=0 || rc=$?
    if [ "$rc" = "$2" ] && { [ -z "$3" ] || grep -qF "$3" <<< "$out"; }; then ok "check-history: $1"
    else bad "check-history: $1 (rc=$rc): $(tail -3 <<< "$out")"; fi
    git -C "$Hh" reset -q --hard "$B"
  }
  sed -n '1p' "$Hh/docs/program/relocations.jsonl" | sed 's/docs\/record.md/docs\/other.md/; s/docs\/program\/fix\/record.md/docs\/program\/fix\/other.md/' \
    >> "$Hh/docs/program/relocations.jsonl"
  git -C "$Hh" commit -qam append
  hist "an appended map line is clean" 0 ""
  python3 - "$Hh/docs/program/relocations.jsonl" <<'PY'
import sys; p = sys.argv[1]; s = open(p).read(); open(p, "w").write(s.replace("2026-12-01", "2026-11-30", 1))
PY
  git -C "$Hh" commit -qam mutate-map
  hist "a mutated earlier map line is flagged" 1 "docs/program/relocations.jsonl"
  python3 - "$Hh/docs/program/fix/record.md" <<'PY'
import sys; p = sys.argv[1]; s = open(p).read(); open(p, "w").write(s.replace("First section", "Opening section", 1))
PY
  git -C "$Hh" commit -qam mutate-record
  hist "an edited moved record is flagged (history.policy append-only)" 1 "docs/program/fix/record.md"
else
  say "skipped(no AGENT_SKILLS_ROOT — check-history.sh legs not run; never counted as a pass)"
fi

# ---- the real repository, both modes ----
if bash "$CHECK" >/dev/null 2>&1; then ok "repository working tree green"
else bad "repository working tree: $(bash "$CHECK" 2>&1 | grep FAIL | head -2)"; fi
if bash "$CHECK" --head >/dev/null 2>&1; then ok "--head checks committed HEAD"
else bad "--head leg: $(bash "$CHECK" --head 2>&1 | grep FAIL | head -2)"; fi

say "$pass passed / $failn failed"
[ "$failn" -eq 0 ]
