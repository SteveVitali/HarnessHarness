#!/usr/bin/env bash
# test-check-frozen-refs.sh — the fails-without self-test for
# scripts/check-frozen-refs.sh (R8.31; REQ-LH-030, REQ-LC-252; ADR-0488).
# A synthetic fixture repository (scratch only) carries an Appendix H table,
# the two census records at their committed paths, a mode map and an allow
# list; synthetic detector reports are compared against them and each leg is
# mutated. When the external agent-skills checkout is present
# (AGENT_SKILLS_ROOT) the real detector also runs over the fixture end to end;
# without it that leg prints skipped(…) and is never a pass.
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/hh-frozen-refs-self.XXXXXX")"
trap 'rm -rf "$SCRATCH"' EXIT
pass=0; failn=0
say() { printf '%s\n' "test-check-frozen-refs: $*"; }
ok() { say "ok   — $*"; pass=$((pass + 1)); }
bad() { say "FAIL — $*"; failn=$((failn + 1)); }
export GIT_AUTHOR_NAME=fixture GIT_AUTHOR_EMAIL=fixture@local
export GIT_COMMITTER_NAME=fixture GIT_COMMITTER_EMAIL=fixture@local
CHECK="$ROOT/scripts/check-frozen-refs.sh"

F="$SCRATCH/base"
mkdir -p "$F/docs/design" "$F/docs/program/x" "$F/docs/adr" "$F/docs/build/reports" "$F/scripts/ci"
printf '# Note\n\nA draft [link](missing.md) and a [second](other.md#s).\n' > "$F/docs/design/n1.md"
printf '# Moved record\n\nIt cited [b](gone.md#a) and [c](launch-gone.md).\n' > "$F/docs/program/x/rec.md"
printf '# ADR-0001\n\nThe extractor reads `](target)` spans.\n' > "$F/docs/adr/ADR-0001-x.md"
printf '# Guide\n\nRead [the note](design/n1.md).\n' > "$F/docs/guide.md"
cat > "$F/docs/launch-spec.md" <<'EOF'
# Spec

## Appendix H — Frozen-note reference classification

| # | note | line | reference | class | classification | disposition |
|---|---|---|---|---|---|---|
| 1 | `docs/design/n1.md` | 3 | `missing.md` | b | base-shifted | report-only |
| 2 | `docs/design/n1.md` | 3 | `other.md#s` | a | prospective | report-only |

## Appendix I — next

| 1 | `docs/design/n1.md` | 9 | `not-classified.md` | c | outside the section | x |
EOF
python3 - "$F" <<'PY'
import json, sys
F = sys.argv[1]
def census(rel, target):
    json.dump({"schema": "hh-docs-relocation-census/1", "tree": "fixture", "files": 1,
               "census": [{"from": "docs/rec.md", "to": "docs/program/x/rec.md", "mode": "frozen",
                           "links": [{"class": "broken", "line": 3, "target": target},
                                     {"class": "ok", "line": 3, "target": "rec.md"}]}]},
              open(f"{F}/{rel}", "w"))
census("docs/build/reports/2026-12-01-r8.6-relocation-link-census.json", "gone.md#a")
census("docs/build/reports/2026-12-09-r8.30-launch-link-census.json", "<launch-gone.md>")
PY
cat > "$F/docs/README.md" <<'EOF'
# Documentation

| Mode | Meaning | How it changes |
|---|---|---|
| append-only | Entries accumulate | Add entries |
| frozen | A preserved document | Immutable |
| living | Current guidance | Edit in place |

| Entry | Mode | Purpose |
|---|---|---|
| [guide.md](guide.md) · [README.md](README.md) | living | Guide and map |
| [design/](design/) · [program/](program/) · [launch-spec.md](launch-spec.md) | frozen | Notes and records |
| [adr/](adr/) | append-only | Decisions |
EOF
printf '# header\ndocs/adr/ADR-0001-x.md\ttarget\t# misparsed code span\n' > "$F/scripts/ci/doc-refs.allow"
git -C "$F" init -q
git -C "$F" add -A && git -C "$F" commit -qm base

# report <file> <path:ref>... — a synthetic detector report (paths as `find .` prints them)
report() {
  local out="$1"; shift
  python3 - "$out" "$@" <<'PY'
import json, sys
out, hits = sys.argv[1], sys.argv[2:]
flagged = {}
for h in hits:
    p, r = h.split(":", 1)
    flagged.setdefault(p, []).append(r)
json.dump({"scope": ".", "docsScanned": 9, "criticalCount": len(hits), "staleSuspectCount": 0,
           "flagged": [{"path": p, "brokenRefs": rs, "staleSuspect": False, "daysBehind": 0,
                        "newestRef": ""} for p, rs in flagged.items()]}, open(out, "w"))
PY
}
GREEN=(./docs/design/n1.md:missing.md ./docs/design/n1.md:other.md ./docs/program/x/rec.md:gone.md
       ./docs/program/x/rec.md:launch-gone.md ./docs/adr/ADR-0001-x.md:target)
report "$SCRATCH/green.json" "${GREEN[@]}"
if out=$(bash "$CHECK" --detector "$SCRATCH/green.json" --json "$SCRATCH/out.json" "$F" 2>&1) \
   && grep -qF '5 detector hits (a 2, allow 1, b 1, c 1)' <<< "$out" \
   && python3 -c 'import json,sys; d=json.load(open(sys.argv[1])); assert d["counts"]=={"a":2,"allow":1,"b":1,"c":1} and d["sets"]=={"a":2,"b":1,"c":1}' "$SCRATCH/out.json"; then
  ok "classified report green (a, b, c and one allow line; --json counts)"
else bad "classified report not green: $(grep -E 'FAIL|OK' <<< "$out" | head -3)"; fi

# case <name> <leg> <detector hits...> — run against the base fixture
case_() {
  local name="$1" leg="$2" out; shift 2
  report "$SCRATCH/$name.json" "$@"
  if out=$(bash "$CHECK" --detector "$SCRATCH/$name.json" "${FIX:-$F}" 2>&1); then
    bad "case $name passed the checker"
  elif grep -qF "FAIL [$leg]" <<< "$out"; then
    ok "case $name refused with [$leg]"
  else
    bad "case $name refused, but not with [$leg]: $(grep FAIL <<< "$out" | head -2)"
  fi
}
case_ unclassified-frozen-hit classified "${GREEN[@]}" ./docs/design/n1.md:new-broken.md
case_ outside-appendix-section classified "${GREEN[@]}" ./docs/design/n1.md:not-classified.md
case_ living-hit living "${GREEN[@]}" ./docs/guide.md:nowhere.md
case_ unmapped-file-hit living "${GREEN[@]}" ./tools/x.md:nowhere.md
case_ stale-allow-line allow ./docs/design/n1.md:missing.md

# mut <name> <leg> <shell mutation of a copy at $d>
mut() {
  local name="$1" leg="$2" code="$3" d="$SCRATCH/m-$1" out
  cp -R "$F" "$d"
  eval "$code"
  if out=$(bash "$CHECK" --detector "$SCRATCH/green.json" "$d" 2>&1); then
    bad "mutation $name passed the checker"
  elif grep -qF "FAIL [$leg]" <<< "$out"; then
    ok "mutation $name refused with [$leg]"
  else
    bad "mutation $name refused, but not with [$leg]: $(grep FAIL <<< "$out" | head -2)"
  fi
}
mut allow-malformed allow 'printf "docs/adr/ADR-0001-x.md target no-reason\n" >> "$d/scripts/ci/doc-refs.allow"'

# allow_rule <name> <file> — an allow line on a living or frozen file whose hit
# the report does carry (so the line is not stale): only the disposable-mode
# rule can refuse it, and its message is what is matched
allow_rule() {
  local name="$1" rel="$2" d="$SCRATCH/a-$1" out
  cp -R "$F" "$d"
  printf '%s\tx.md\t# no\n' "$rel" >> "$d/scripts/ci/doc-refs.allow"
  report "$SCRATCH/$name.json" "${GREEN[@]}" "./$rel:x.md"
  if out=$(bash "$CHECK" --detector "$SCRATCH/$name.json" "$d" 2>&1); then
    bad "allow rule $name passed the checker"
  elif grep -qF "FAIL [allow]" <<< "$out" && grep -qF "files can be dispositioned" <<< "$out"; then
    ok "allow rule $name refused with [allow] (disposable modes only)"
  else
    bad "allow rule $name refused, but not by the disposable-mode rule: $(grep FAIL <<< "$out" | head -2)"
  fi
}
allow_rule allow-on-living-file docs/guide.md
allow_rule allow-on-frozen-file docs/design/n1.md
mut allow-removed classified 'rm "$d/scripts/ci/doc-refs.allow"'
mut census-wrong-schema input 'sed -i.bak "s/hh-docs-relocation-census\/1/other\/1/" "$d/docs/build/reports/2026-12-09-r8.30-launch-link-census.json"'
mut appendix-h-missing input 'printf "# Spec\n" > "$d/docs/launch-spec.md"'

python3 -c 'import json,sys; d=json.load(open(sys.argv[1])); d["docsScanned"]=0; json.dump(d,open(sys.argv[2],"w"))' "$SCRATCH/green.json" "$SCRATCH/empty.json"
if out=$(bash "$CHECK" --detector "$SCRATCH/empty.json" "$F" 2>&1); then bad "a report that scanned no documents passed"
elif grep -qF 'FAIL [input]' <<< "$out"; then ok "a report that scanned no documents refused with [input]"
else bad "a report that scanned no documents refused without [input]"; fi
printf '{"flagged": 3}' > "$SCRATCH/bad.json"
rc=0; bash "$CHECK" --detector "$SCRATCH/bad.json" "$F" >/dev/null 2>&1 || rc=$?
if [ "$rc" -eq 2 ]; then ok "malformed detector report is a usage error (exit 2)"
else bad "malformed detector report exit $rc, expected 2"; fi
rc=0; env -u AGENT_SKILLS_ROOT bash "$CHECK" "$F" >/dev/null 2>&1 || rc=$?
if [ "$rc" -eq 2 ]; then ok "no detector and no AGENT_SKILLS_ROOT: skipped (exit 2), never a pass"
else bad "no detector: exit $rc, expected 2"; fi

# the real detector over the fixture (external agent-skills checkout)
TOOL="${AGENT_SKILLS_ROOT:-}/skills/refresh-repo-docs/scripts/check-repo-docs-freshness.sh"
if [ -n "${AGENT_SKILLS_ROOT:-}" ] && [ -f "$TOOL" ]; then
  E="$SCRATCH/e2e"
  cp -R "$F" "$E"
  if out=$(bash "$CHECK" "$E" 2>&1) && grep -qF 'OK — 5 detector hits' <<< "$out"; then
    printf '\nAnd [a typo](giude.md).\n' >> "$E/docs/guide.md"
    if out=$(bash "$CHECK" "$E" 2>&1); then bad "real detector: a living broken link passed"
    elif grep -qF 'FAIL [living]' <<< "$out"; then
      ok "real detector over the fixture: green, then a living broken link refused with [living]"
    else bad "real detector: living link refused without [living]"; fi
  else bad "real detector over the fixture not green: $(grep -E 'FAIL|OK' <<< "$out" | head -3)"; fi
else
  say "skipped(no AGENT_SKILLS_ROOT checkout) — the real-detector leg did not run"
fi

say "$pass passed, $failn failed"
[ "$failn" -eq 0 ]
