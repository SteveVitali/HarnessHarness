#!/usr/bin/env bash
# test-check-kit.sh — R8.29 self-test for scripts/launch/check-kit.sh and
# `scripts/launch/kit-images.py validate` (REQ-LE-101…110, 143, 145;
# ADR-0487), registered in ci.yml's "CI scripts self-test" step. The real
# kit passes; then, over a copy of the kit and the records it reads, each
# mutation fails with its finding: a missing file or mode-map row, a claim
# table that is not the register's K table, a reordered Show HN body list,
# a thread outside 8–10 slots or with the HF relationship after S4 or a
# chart that is not its image record's, an answer note whose FAQ anchor
# does not exist, a courtesy note without a pinned hash, a changed target,
# a missing protocol step and a broken correction-record fixture. The kit
# image record validates, and fails when a slot, the device scale, a
# recapture or the deploy record's hash is wrong. No browser, no network.
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
CHK="$ROOT/scripts/launch/check-kit.sh"
IMG="$ROOT/scripts/launch/kit-images.py"
REC=docs/build/reports/launch/2026-12-09-kit-images.json
FAIL=0
say() { printf 'test-check-kit: %s\n' "$*"; }
bad() { printf 'test-check-kit: FAIL — %s\n' "$*" >&2; FAIL=1; }
TMP="$(mktemp -d "${TMPDIR:-/tmp}/check-kit-fix.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT
export PYTHONDONTWRITEBYTECODE=1

out=$(bash "$CHK" --root "$ROOT" 2>&1) && say "ok  the committed kit passes" \
  || bad "committed kit: $out"

seed() {  # seed <name>: a copy of the kit and the records check-kit reads
  local d="$TMP/$1"
  mkdir -p "$d/docs/build/reports/launch" "$d/scripts/claims"
  cp -R "$ROOT/docs/launch" "$d/docs/"
  cp "$ROOT/docs/README.md" "$ROOT/docs/faq.md" "$d/docs/"
  cp "$ROOT/scripts/claims/register.json" "$d/scripts/claims/"
  cp "$ROOT/docs/build/reports/2026-12-05-hf-external-reference.json" \
    "$d/docs/build/reports/"
  cp "$ROOT/$REC" "$d/$REC"
  # every other file or directory a kit link names: an empty stand-in
  python3 - "$ROOT" "$d" <<'PY'
import re, sys
from pathlib import Path
root, d = Path(sys.argv[1]), Path(sys.argv[2])
for f in (root / "docs/launch").rglob("*.md"):
    for link in re.findall(r"\]\(([^)\s]+)\)", f.read_text()):
        if re.match(r"[a-z]+:", link) or link.startswith("#"):
            continue
        src = (f.parent / link.split("#")[0]).resolve()
        dst = d / src.relative_to(root)
        if src.is_dir():
            dst.mkdir(parents=True, exist_ok=True)
        elif not dst.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.touch()
PY
  printf '%s' "$d"
}

edit() {  # edit <file> <python expression over s; must change it>
  python3 -c 'import re, sys; p, e = sys.argv[1:]; s = open(p, encoding="utf-8").read()
t = eval(e); assert t != s, "no-op"; open(p, "w", encoding="utf-8").write(t)' "$1" "$2"
}

expect() {  # expect <label> <seed> <finding substring>
  local label="$1" d="$2" want="$3" out rc=0
  out=$(bash "$CHK" --root "$d" 2>&1) || rc=$?
  if [ "$rc" -ne 1 ]; then bad "$label: expected rc 1, got $rc"; return; fi
  grep -qF -- "$want" <<<"$out" && say "ok  $label" \
    || bad "$label: '$want' absent: $(grep FAIL <<<"$out" | head -3)"
}

D=$(seed good)
out=$(bash "$CHK" --root "$D" 2>&1) && say "ok  the seed copy passes" || bad "seed: $out"

M=$(seed nofile); rm "$M/docs/launch/triage.md"
expect "missing triage.md" "$M" "missing triage.md"
M=$(seed nomap); edit "$M/docs/README.md" 's.replace("](launch/x-thread.md)", "](launch/x.md)")'
expect "mode map without x-thread.md" "$M" "mode map lacks launch/x-thread.md"
M=$(seed k13); edit "$M/docs/launch/hn-brief.md" 're.sub(r"(?m)^\| K13 \|.*\n", "", s)'
expect "claim table without K13" "$M" "are not the register's"
M=$(seed tpl); edit "$M/docs/launch/hn-brief.md" 's.replace("| CL-15 | `p4c.cost@1` |", "| CL-15 | `p4c.exploration@1` |")'
expect "K11 citing another claim's template" "$M" "K11 cites p4c.exploration@1"
M=$(seed cav); edit "$M/docs/launch/hn-brief.md" 's.replace("| `near-zero power` |", "| a power caveat |")'
expect "K4 without its caveat" "$M" "K4 caveat cell lacks"
M=$(seed order); edit "$M/docs/launch/hn-brief.md" 's.replace("1. What HarnessHarness is, and that it is not a leaderboard (K1).\n", "").replace("3. How the runs", "2. What HarnessHarness is, and that it is not a leaderboard (K1).\n3. How the runs")'
expect "body item 1 moved after item 2" "$M" "body item 1 lacks"
M=$(seed agents); edit "$M/docs/launch/hn-brief.md" 's.replace("coding agents built", "we built")'
expect "body without the agent-built disclosure" "$M" "lacks 'coding agents'"
M=$(seed sub); edit "$M/docs/launch/hn-brief.md" 's.replace("- **URL:** the repository,\n  <https://github.com/SteveVitali/HarnessHarness>", "- **URL:** the write-up")'
expect "submission URL not the repository" "$M" "not the repository"
M=$(seed slots); edit "$M/docs/launch/x-thread.md" 're.sub(r"(?m)^\| S[89] \|.*\n", "", s)'
expect "a seven-slot thread" "$M" "7 slots, not 8 to 10"
M=$(seed hf); edit "$M/docs/launch/x-thread.md" 's.replace("| K5, K6 |", "| K6 |").replace("| K7 |", "| K5, K7 |")'
expect "HF relationship moved to S5" "$M" "not stated by S4"
M=$(seed sel); edit "$M/docs/launch/x-thread.md" 's.replace("`#fig-sh-p4c`", "`#fig-ca-p4c`", 1)'
expect "S6 chart not its image record's" "$M" "S6 chart cell"
M=$(seed imgcell); edit "$M/docs/launch/x-thread.md" 's.replace("| S3 |\n", "| S4 |\n")'
expect "S3 pointing at S4's image" "$M" "S3 image record cell"
M=$(seed s1); edit "$M/docs/launch/x-thread.md" 's.replace("What HarnessHarness is; not a leaderboard;", "What HarnessHarness is;")'
expect "S1 without 'not a leaderboard'" "$M" "S1 does not say"
M=$(seed recslots); python3 - "$M/$REC" <<'PY'
import json, sys
p = sys.argv[1]; r = json.load(open(p)); r["images"] = r["images"][:-1]
open(p, "w").write(json.dumps(r))
PY
expect "image record one slot short" "$M" "image record slots"
M=$(seed anchor); edit "$M/docs/launch/answer-notes.md" 's.replace("faq.md#does-it-run-on-windows", "faq.md#windows")'
expect "A13 linking a missing FAQ anchor" "$M" "A13 FAQ cell"
M=$(seed a13); edit "$M/docs/launch/answer-notes.md" 're.sub(r"(?m)^\| A13 \|.*\n", "", s)'
expect "answer notes without A13" "$M" "not A1..A13"
M=$(seed paste); edit "$M/docs/launch/answer-notes.md" 's + "\n> Thanks for asking! Our numbers are lower because\n"'
expect "a paste-ready reply" "$M" "quoted or fenced reply"
M=$(seed hash); edit "$M/docs/launch/courtesy-note.md" 's.replace("e98689741f075417", "e98689741f075418")'
expect "courtesy note with a wrong sha256" "$M" "lacks results/mini-swe-agent/GLM-5.3-Flash_high"
M=$(seed target); edit "$M/docs/launch/triage.md" 's.replace("within `24` hours", "within `48` hours")'
expect "a changed response target" "$M" "targets lack 'within \`24\` hours'"
M=$(seed label); edit "$M/docs/launch/triage.md" 's.replace("| `needs-triage` |", "| `triage` |")'
expect "a missing label" "$M" "labels lack needs-triage"
M=$(seed step); edit "$M/docs/launch/triage.md" 's.replace("4. **Reply where it was said.**", "4. **Reply if asked.**")'
expect "protocol step 4 dropped" "$M" "protocol step 4"
M=$(seed fxkey); edit "$M/docs/launch/triage.md" 're.sub(r"(?m)^  \"addendum\".*\n", "", s).replace("\"replies\": [{\"url\": \"<the operator'"'"'s correction reply>\", \"posted_at\": \"YYYY-MM-DDTHH:MM:SSZ\"}],", "\"replies\": [{\"url\": \"<the operator'"'"'s correction reply>\", \"posted_at\": \"YYYY-MM-DDTHH:MM:SSZ\"}]")'
expect "fixture without addendum" "$M" "fixture lacks addendum"
M=$(seed fxjson); edit "$M/docs/launch/triage.md" 's.replace("\"schema\": \"hh-launch-correction/1\",", "\"schema\": \"hh-launch-correction/1\"")'
expect "fixture that is not JSON" "$M" "fixture is not JSON"
M=$(seed links); edit "$M/docs/launch/hn-brief.md" 's.replace("| Reproducing the results | [docs/reproduce-results.md](https://github.com/SteveVitali/HarnessHarness/blob/main/docs/reproduce-results.md) |", "| Reproducing the results | (later) |")'
expect "fact sheet links without the reproduce guide" "$M" "links lack docs/reproduce-results.md"
M=$(seed release); edit "$M/docs/launch/courtesy-note.md" 's.replace("release v0.1.12 of 2026-11-28", "the current release")'
expect "courtesy note without the release date" "$M" "lacks release fact 2026-11-28"
M=$(seed lead); edit "$M/docs/launch/courtesy-note.md" 's.replace("at least `72`\n  hours before", "well before")'
expect "courtesy note without the 72-hour lead" "$M" "72-hour lead"
M=$(seed heading); edit "$M/docs/launch/triage.md" 's.replace("## From feedback to work", "## Feedback")'
expect "triage without its routing section" "$M" "no 'From feedback to work' section"
M=$(seed sec); edit "$M/docs/launch/triage.md" 's.replace("with acknowledgement within `72` hours in the first week", "as it says")'
expect "security target dropped" "$M" "for 'Security reports'"
M=$(seed xtpl); edit "$M/docs/launch/x-thread.md" 's.replace("| K11, K12 | `p4c.cost@1` (short form) |", "| K11, K12 | `p4c.exploration@1` |")'
expect "a slot citing another claim's template" "$M" "S7 cites p4c.exploration@1"
M=$(seed ak); edit "$M/docs/launch/answer-notes.md" 's.replace("| K5, K6, K7 |", "| K5, K6, K14 |")'
expect "an answer note citing an unknown K id" "$M" "A1 cites unknown K14"
M=$(seed nr); edit "$M/docs/launch/hn-brief.md" 's.replace("row NR-10)", "row NR-99)")'
expect "a fact sheet naming an unknown NR row" "$M" "names NR-99"
M=$(seed dead); edit "$M/docs/launch/README.md" 's.replace("](../faq.md)", "](../faq-old.md)")'
expect "a kit link that does not resolve" "$M" "link ../faq-old.md does not resolve"
M=$(seed cells); edit "$M/docs/launch/hn-brief.md" 're.sub(r"(?m)^(\| K2 \|.*?) \| [^|]*\|$", r"\1 |", s)'
expect "a claim row with a missing cell" "$M" "K2 has 4 cells"
M=$(seed noimg); python3 - "$M/$REC" <<'PY'
import json, sys
p = sys.argv[1]; r = json.load(open(p)); r["images"] = []
open(p, "w").write(json.dumps(r))
PY
expect "an image record with no images" "$M" "has no images"

# kit-images validate: every committed record, then mutations of one
for r in "$ROOT"/docs/build/reports/launch/*-kit-images.json; do
  out=$(python3 "$IMG" validate "$r" 2>&1) && say "ok  ${r#"$ROOT"/} validates" \
    || bad "${r#"$ROOT"/}: $out"
done
img_expect() {  # img_expect <label> <python over r> <finding substring>
  local f="$TMP/img-$RANDOM.json" out rc=0
  python3 -c 'import json, sys; r = json.load(open(sys.argv[1])); exec(sys.argv[2])
open(sys.argv[3], "w").write(json.dumps(r))' "$ROOT/$REC" "$2" "$f"
  out=$(python3 "$IMG" validate "$f" 2>&1) || rc=$?
  [ "$rc" -eq 1 ] && grep -qF -- "$3" <<<"$out" && say "ok  kit-images: $1" \
    || bad "kit-images $1: rc $rc: $out"
}
img_expect "seven images" 'r["images"] = r["images"][:7]' "slots 1…n"
img_expect "device scale 1" 'r["capture"]["device_scale"] = 1' "device scale"
img_expect "a recapture that differed" 'r["recapture"]["reproduced"][3] = False' "did not reproduce"
img_expect "a deploy record hash that differs" 'r["deploy_verify"]["sha256"] = "0" * 64' "is not committed"
img_expect "a page that printed another commit" 'r["images"][2]["source_commit"] = "deadbeef0123"' "did not print the verified commit"
img_expect "an image off the deployed base" 'r["images"][0]["url"] = "http://127.0.0.1:8000/method/"' "not under the deployed base"

[ "$FAIL" -eq 0 ] && say "PASS" || { say "FAILED"; exit 1; }
