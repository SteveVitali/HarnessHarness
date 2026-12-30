#!/usr/bin/env bash
# test-check-claims-trace.sh — R8.12 (REQ-LE-121…123; note 56 F6 item 8): a
# clean seed passes and writes a record that any input change invalidates;
# one mutation per leg fails on its named leg; exit codes 0/1/2 hold.
set -euo pipefail

ROOT=$(git rev-parse --show-toplevel)
CHK="$ROOT/scripts/check-claims-trace.sh"
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
fails=0
say() { echo "test-check-claims-trace: $*"; }
bad() { echo "test-check-claims-trace: FAIL — $*" >&2; fails=$((fails + 1)); }

seed() {  # $1 = dir name → a committed seed with a clean kit fixture
  local d="$TMP/$1"
  mkdir -p "$d/docs/build/reports" "$d/docs/launch"
  cp -R "$ROOT/scripts" "$d/"
  find "$d/scripts" -name __pycache__ -prune -exec rm -rf {} +
  cp -R "$ROOT/docs/results" "$ROOT/docs/program" "$d/docs/"
  cp -R "$ROOT/docs/build/readouts" "$d/docs/build/"
  # the one Status reader the trace's `until` gates read through (R9.5)
  mkdir -p "$d/docs/build/tools" && cp "$ROOT/docs/build/tools/gate_status.py" "$d/docs/build/tools/"
  python3 - "$ROOT" "$d" <<'PY'
import json, shutil, sys
from pathlib import Path
root, d = Path(sys.argv[1]), Path(sys.argv[2])
sys.path.insert(0, str(root / "scripts/claims"))
from histpin import HIST as hist
for rel, top in (("docs/status.md", "# Status\n\n## History\n\n"),
                 ("docs/results/README.md", "# Results\n\n")):  # R8.21d:
    (d / rel).write_text(top + "\n\n".join(  # history regions only
        hist.findall((root / rel).read_text())) + "\n")
paths = {i["path"] for i in json.loads(
    (root / "scripts/site/config/inputs.json").read_text())["inputs"]}
reg = json.loads((root / "scripts/claims/register.json").read_text())
paths |= {s["path"] for r in reg["claims"] for s in r["sources"]}
paths |= {r["record"] for r in reg["nr"]}
for f in (root / "docs/results/publication").glob("*.json"):
    paths |= {i["path"] for i in json.loads(f.read_text()).get("inputs", [])}
for p in sorted(paths):
    if "*" not in p and (root / p).is_file():
        (d / p).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(root / p, d / p)
PY
  local fx fb
  fx=$(python3 "$d/scripts/site/build.py" --readme-findings)
  # R8.24 (REQ-LC-208; ADR-0482): the findings block is the home's cards —
  # registered title, picked export line — then the registered caption
  fb=$(python3 -c 'import json, sys; sys.path.insert(0, sys.argv[1] + "/scripts/site")
from hhsite import docblocks as B
g, p = B.findings_groups(sys.stdin.read(), json.load(open(sys.argv[1] + "/" + B.COPY_REL)))
assert not p, p
print("\n\n".join("\n".join(x) for x in g))' "$d" <<<"$fx")
  { printf '# Readme fixture\n\n<!-- findings:begin -->\n%s\n<!-- findings:end -->\n\n' "$fb"
    printf '<!-- result:p3-l1:begin -->\n%s\n<!-- result:p3-l1:end -->\n' \
      "$(grep -F '<!-- p3-l1 · ' <<<"$fx")"; } > "$d/README.md"
  cp "$ROOT/scripts/ci/fixtures/claims-trace/kit.md" "$d/docs/launch/"
  cp "$ROOT/scripts/ci/fixtures/claims-trace/"*.txt "$d/"
  git -C "$d" init -q >/dev/null
  git -C "$d" config user.email t@t; git -C "$d" config user.name t
  git -C "$d" add -A >/dev/null 2>&1
  git -C "$d" commit -qm seed >/dev/null 2>&1
  printf '%s' "$d"
}

run() {  # $1 = seed; rest = extra args
  local d="$1"; shift
  bash "$CHK" --no-site --surface "hn-title=$d/title.txt" \
    --surface "x=$d/thread.txt" ${@+"$@"} "$d"
}

expect_leg() {  # $1 = leg, $2 = label, $3 = seed, rest = extra args
  local leg="$1" label="$2" d="$3"; shift 3
  local out rc=0
  out=$(run "$d" ${@+"$@"} 2>&1) || rc=$?
  if [ "$rc" -ne 1 ]; then bad "$label: expected rc 1 [$leg], got $rc: $(tail -3 <<<"$out")"; return; fi
  grep -q "FAIL \[$leg\]" <<<"$out" && say "ok  $label → $leg" \
    || bad "$label: leg $leg absent: $(grep FAIL <<<"$out" | head -3)"
}

edit() {  # $1 = file, $2 = a python expression over s (must change it)
  python3 -c 'import sys; p, e = sys.argv[1:]; s = open(p, encoding="utf-8").read()
t = eval(e); assert t != s, "no-op"; open(p, "w", encoding="utf-8").write(t)' "$1" "$2"
}

D=$(seed good)
out=$(run "$D" 2>&1) && say "ok  clean seed passes" || bad "clean seed: $out"
grep -q "claims-trace: OK" <<<"$out" || bad "clean seed summary: $(tail -2 <<<"$out")"
REC=$(ls "$D"/docs/build/reports/launch/*-claims-trace-*.json 2>/dev/null | head -1)
python3 - "$REC" <<'PY' && say "ok  record schema (hh-claims-trace/1)" || bad "record schema"
import json, re, sys
r = json.loads(open(sys.argv[1]).read())
assert r["schema"] == "hh-claims-trace/1" and r["verdict"] == "pass" and \
    re.match(r"^[0-9a-f]{40}$", r["commit"]) and r["complete"] is False
assert len(r["legs"]) == 11 and not any(r["legs"].values())
assert {s["kind"] for s in r["surfaces"]} >= {"kit", "readme", "x"} and all(
    re.match(r"^[0-9a-f]{64}$", s["sha256"]) for s in r["surfaces"])
assert r["rows"] and all(x["verdict"] == "ok" for x in r["rows"]) and {
    "surface", "paragraph", "token", "bound", "sources"} <= set(r["rows"][0])
assert sys.argv[1].endswith("-claims-trace-%s.json" % r["commit"][:8])
ex = {s["path"]: s.get("exempted") for s in r["surfaces"]}  # R8.21d
assert [e["pin"] for e in ex["docs/status.md"]] == ["844f199d:docs/status.md"]
assert ex["docs/results/README.md"] == [] and ex["docs/launch/kit.md"] == []
PY
out=$(bash "$CHK" --head --no-site --surface "hn-title=$D/title.txt" --surface "x=$D/thread.txt" "$D" 2>&1) \
  && say "ok  clean seed passes --head" || bad "--head: $out"
# R8.24a (ADR-0483): --head removes its clone on a pass and on a failing
# leg (no exec past the EXIT trap), observed from outside in a private
# TMPDIR; a caller's --out is honoured in --head mode, and without it the
# record still lands in the seed's docs/build/reports/launch/
. "$ROOT/scripts/ci/lib-temp-hygiene.sh"; TH_BASE="$TMP"
recs() { ls "$1"/*-claims-trace-*.json 2>/dev/null || true; }
H=$(seed headtmp); L="$H/docs/build/reports/launch"
temp_hygiene_observe "--head pass" run "$H" --head >"$TMP/h.out" 2>&1
[ "$TH_RC" -eq 0 ] && [ -z "$TH_LEFT" ] && [ -n "$(recs "$L")" ] \
  && say "ok  --head pass (rc 0) leaves nothing in TMPDIR; record at the default path" \
  || bad "--head pass: rc=$TH_RC, left [$TH_LEFT], records [$(recs "$L")]: $(tail -2 "$TMP/h.out")"
rm -f $(recs "$L")
temp_hygiene_observe "--head --out" run "$H" --head --out "$TMP/h-out" >"$TMP/h.out" 2>&1
[ "$TH_RC" -eq 0 ] && [ -z "$TH_LEFT" ] && [ -n "$(recs "$TMP/h-out")" ] && [ -z "$(recs "$L")" ] \
  && say "ok  --head honours a caller's --out (rc 0, nothing left)" \
  || bad "--head --out: rc=$TH_RC, left [$TH_LEFT], out [$(recs "$TMP/h-out")], default [$(recs "$L")]"
H=$(seed headtmp-fail); edit "$H/docs/launch/kit.md" 's + "\nWe ran 150 trials.\n"'
git -C "$H" commit -qam mutation
temp_hygiene_observe "--head fail" run "$H" --head >"$TMP/h.out" 2>&1
[ "$TH_RC" -eq 1 ] && [ -z "$TH_LEFT" ] && grep -q "FAIL \[untraced\]" "$TMP/h.out" \
  && say "ok  --head failing leg (rc 1) leaves nothing in TMPDIR" \
  || bad "--head fail: rc=$TH_RC, left [$TH_LEFT]: $(grep FAIL "$TMP/h.out" | head -2)"
out=$(bash "$CHK" --render "x=$D/thread.txt" 2>&1)
! grep -q "cl:" <<<"$out" && grep -q "render #1 — 156 characters, 156 weighted" \
  <<<"$out" && say "ok  --render strips markers and counts" || bad "--render: $out"
rc=0; bash "$CHK" --bogus >/dev/null 2>&1 || rc=$?
[ "$rc" -eq 2 ] && say "ok  usage → 2" || bad "usage rc=$rc"

# REQ-LE-123: the record is invalidated by a later change to each input class
bash "$CHK" --verify-record "$REC" "$D" >/dev/null && say "ok  record verifies valid" \
  || bad "fresh record reads invalid"
for f in docs/launch/kit.md README.md scripts/claims-lexicon.json \
         docs/build/reports/2026-11-20-fp-w4x-results-p2-fp-frozen.json \
         docs/results/publication/phase-4-2026-11-28.json \
         scripts/site/config/sentences.json scripts/claims/register.json \
         +docs/launch/new.md +docs/results/publication/phase-1-2026-11-10.json; do
  printf ' ' >> "$D/${f#+}"
  rc=0; bash "$CHK" --verify-record "$REC" "$D" >/dev/null 2>&1 || rc=$?
  [ "$rc" -eq 1 ] && say "ok  record invalid after changing $f" \
    || bad "record still valid after changing $f (rc=$rc)"
  if [ "${f#+}" = "$f" ]; then git -C "$D" checkout -q -- "$f"; else rm "$D/${f#+}"; fi
done

# one mutation per leg (F6 item 8), each on its named leg
M=$(seed untraced); edit "$M/docs/launch/kit.md" 's + "\nWe ran 150 trials.\n"'
expect_leg untraced "unmarked numeral" "$M"
M=$(seed nr); rm "$M/docs/build/reports/launch/"*-line-census.json
expect_leg untraced "NR numeral without its record (REQ-LE-111)" "$M"
M=$(seed recompute); edit "$M/docs/launch/kit.md" 's.replace("1,262 files", "1,263 files")'
expect_leg recompute "NR value off by one" "$M"
C=docs/results/dataset/2026-12-07-dataset-card.md  # R8.22a (ADR-0480): the card's NR rows
M=$(seed cardcount); edit "$M/$C" 's.replace("the 362 removed", "the 363 removed")'
expect_leg recompute "card count off by one (NR-09, count derivation)" "$M"
M=$(seed cardmark); edit "$M/$C" 's.replace(" <!-- cl:NR-07,NR-08,NR-09 -->", "")'
expect_leg untraced "card counts without their marker" "$M"
M=$(seed wrong); edit "$M/docs/launch/kit.md" 's.replace("unchanged. <!-- cl:CL-15 -->", "unchanged. <!-- cl:CL-13 -->")'
expect_leg recompute "40% bound to the wrong claim (REQ-LE-119)" "$M"
M=$(seed head); edit "$M/docs/launch/kit.md" 's.replace("The Rust sources span", "# The Rust sources span")'
expect_leg may-state "line census as a headline (Q-L64)" "$M"
M=$(seed kitcl); edit "$M/docs/launch/kit.md" 's + "\n" + open(p.replace("docs/launch/kit.md", "README.md")).read().split("<!-- result:p3-l1:begin -->")[1].split("  <!--")[0].lstrip("\n- ") + " <!-- cl:CL-10 -->\n"'
expect_leg may-state "CL-10 (no K row) in the kit" "$M"
# R8.24 (ADR-0482): the README findings block now carries only the home's
# kit-stateable cards, so the non-kit generated block is the p3-l1 one
M=$(seed gen); edit "$M/docs/launch/kit.md" 's + "\n<!-- result:p3-l1:begin -->" + open(p.replace("docs/launch/kit.md", "README.md")).read().split("<!-- result:p3-l1:begin -->")[1].split("<!-- result:p3-l1:end -->")[0] + "<!-- result:p3-l1:end -->\n"'
expect_leg may-state "generated block carrying non-kit claims in the kit" "$M"
M=$(seed may); edit "$M/docs/launch/kit.md" 's + "\nTwo knobs were withheld before spending. <!-- cl:CL-16 -->\n"'
expect_leg may-state "CL-16 cited before its pin" "$M"
M=$(seed unpinned); edit "$M/scripts/claims/register.json" 's.replace("5eb05b37abe1c1d72d04dc70b0477bb6911c12a3331c8be51391dc3335e7bf9f", "0" * 64)'
expect_leg unpinned "register pin != the head-record pin" "$M"
# R8.23 (BM-TEST-01): the source is a superseded publication record with its
# true sha256 — never a head and never a head's input, before or after a
# landing (LP1 pins the activation refold this case used to point at)
M=$(seed pin2); edit "$M/scripts/claims/register.json" 's.replace("docs/build/reports/2026-11-28-fp-p4c-confirmation-completion.json\", \"pointer\": \"/estimand/arms/*/theta_ppm\", \"sha256\": \"5eb05b37abe1c1d72d04dc70b0477bb6911c12a3331c8be51391dc3335e7bf9f", "docs/results/publication/phase-2-2026-11-19.json\", \"pointer\": \"/estimand/arms/*/theta_ppm\", \"sha256\": \"5f7adae7acb6d167f5d8e8197c02022c35975e0da7dfc7de6b0c35dd90cbd1d3")'
expect_leg unpinned "source not pinned by any head record (REQ-LA-013)" "$M"
M=$(seed caveat); edit "$M/docs/launch/kit.md" 's.replace("A small first pass, planned with\nnear-zero power; ", "")'
expect_leg caveat "short caveat missing" "$M"
M=$(seed cc); edit "$M/docs/launch/kit.md" 's.replace("[the about page](/about/#claude-code)", "the about page")'
expect_leg caveat "Claude Code without its disclosure (REQ-LE-112)" "$M"
M=$(seed ext); edit "$M/docs/launch/kit.md" 's + "\nThe HF board reported 70% for mini-swe-agent. <!-- cl:CL-19 -->\n"'
expect_leg external-label "HF figure without its label" "$M"
M=$(seed lex); edit "$M/docs/launch/kit.md" 's + "\nThe three harnesses are statistically tied.\n"'
expect_leg lexicon "inserted 'statistically tied'" "$M"
M=$(seed hf); edit "$M/docs/launch/kit.md" 's + "\nA planted hf_ fixture token was leaked in a log.\n"'
expect_leg lexicon "'leaked' near hf_ (REQ-LE-113)" "$M"
M=$(seed curse); edit "$M/docs/launch/kit.md" 's + "\nThe winner\x27s curse struck again.\n"'
expect_leg lexicon "the winner's curse" "$M"
M=$(seed cap); edit "$M/README.md" 's + "\nThe 900 s verifier cap explains part of it.\n"'
expect_leg lexicon "R8.16: gap_language on a README (REQ-LA-209)" "$M"
M=$(seed net); edit "$M/README.md" 's + "\nP4-C sits below the HF leaderboard.\n"'
expect_leg lexicon "R8.16: a P4-C to HF statement without no-network (REQ-LA-208)" "$M"
M=$(seed better); edit "$M/docs/launch/kit.md" 's.replace("unchanged. <!-- cl:CL-15 -->", "unchanged; V1 is better. <!-- cl:CL-15 -->")'
expect_leg lexicon "plain_banned 'better' in a marked sentence" "$M"
M=$(seed tail); edit "$M/docs/launch/kit.md" 's.replace("unchanged. <!-- cl:CL-15 -->", "unchanged. In short, V1 costs less. <!-- cl:CL-15 -->")'
expect_leg quote "appended paraphrase inside a marked span" "$M"
M=$(seed quote); edit "$M/docs/launch/kit.md" 's.replace("this does not show that they\nperform alike", "so they perform about the same")'
expect_leg quote "paraphrased registered sentence (REQ-LB-130)" "$M"
M=$(seed title); printf '%081d\n' 0 | tr 0 a > "$M/title.txt"
expect_leg length "81-character HN title" "$M"
# R8.29 (REQ-LE-103; ADR-0487): a Show HN title that calls the work a
# replication of the HF board fails the kit lexicon (kit_banned 'replicat'
# near HF), at a length the length leg accepts
M=$(seed replicate); printf 'Show HN: HarnessHarness - we tried to replicate the HF harness leaderboard\n' > "$M/title.txt"
expect_leg lexicon "'replicate' HN title near HF (REQ-LE-103)" "$M"
M=$(seed body); python3 -c "print('word ' * 301)" > "$M/thread.txt"
expect_leg length "301-word HN body" "$M" --surface "hn-body=$M/thread.txt"
M=$(seed cmt); printf 'Runs are recorded. <!-- 99%% better -->\n' > "$M/thread.txt"
expect_leg marker "hidden comment in an operator text" "$M"
M=$(seed orphan); edit "$M/docs/launch/kit.md" 's + "\n<!-- cl:CL-13 -->\n"'
expect_leg marker "orphan marker" "$M"
M=$(seed post); python3 -c "print('a' * 281)" > "$M/thread.txt"
expect_leg length "281-weighted-character X post" "$M"
M=$(seed marker); edit "$M/docs/launch/kit.md" 's.replace("<!-- cl:CL-13 -->", "<!-- cl:CL-99 -->")'
expect_leg marker "marker naming CL-99" "$M"
M=$(seed drift); edit "$M/README.md" 's.replace("success rates were 58%", "success rates were 59%", 1)'
expect_leg drift "edited generated findings block" "$M"
# R8.24 (REQ-LC-208; ADR-0482): the card titles and caption are registered
# copy — an edited title or caption drifts, a banned word in one is caught
M=$(seed tdrift); edit "$M/README.md" 's.replace("**Low effort: less recorded", "**Low effort: much less recorded", 1)'
expect_leg drift "edited findings card title" "$M"
M=$(seed cdrift); edit "$M/README.md" 's.replace("is the same configuration at reasoning effort low.", "is the same configuration at reasoning effort low, which beats it.", 1)'
expect_leg lexicon "a banned word in the findings caption" "$M"
M=$(seed rdrift); edit "$M/README.md" 's.replace("<!-- result:p3-l1:end -->", "- extra line\n<!-- result:p3-l1:end -->")'
expect_leg drift "edited generated result block" "$M"
M=$(seed p95); edit "$M/docs/launch/kit.md" 's.replace("(adjusted p = 1 for both)", "(adjusted p = 1 for both; 95% interval)")'
expect_leg recompute "'95%' on a P2 claim" "$M"

# R8.21d (ADR-0477): the status History is skipped only while its pin holds
M=$(seed hpara); edit "$M/docs/status.md" 's.replace("is public and the", "is public, and the", 1)'
expect_leg untraced "(a) an edited pinned paragraph: its numerals read again" "$M"
expect_leg lexicon "(a) an edited pinned paragraph: 'parity verified' reads again" "$M"
M=$(seed hadd); edit "$M/docs/status.md" 's.replace("(superseded 2026-10-28)\n", "(superseded 2026-10-28)\n\nA new paragraph.\n", 1)'
expect_leg untraced "(b) a paragraph added to the pinned region" "$M"
M=$(seed hhead); edit "$M/docs/status.md" 's.replace("### 2026-10-27", "### Availability, 2026-10-27", 1)'
expect_leg untraced "(b) an undated heading in the pinned region" "$M"
M=$(seed hnew); edit "$M/docs/status.md" 's + "\n<!-- history:begin -->\nWe ran 150 trials.\n<!-- history:end -->\n"'
expect_leg untraced "(c) an unpinned history region with an unmarked numeral" "$M"
M=$(seed hcmt); edit "$M/docs/status.md" 's.replace("<!-- history:begin -->", "<!-- history:begin --> We ran 150 trials.", 1)'
expect_leg untraced "text on the pinned region's begin line" "$M"
M=$(seed hcl); edit "$M/docs/status.md" 's + "\nOutcome: 367/370 slots resolved, inconclusive{unresolved_cell}. <!-- cl:CL-22 -->\n"'
expect_leg may-state "a history-only CL row bound in current text" "$M"
M=$(seed hnr); edit "$M/docs/results/site-data/phase1.json" 's.replace("$0 oracle", "$1 oracle")'
expect_leg unpinned "(d) an NR row's record value changed" "$M"

# R8.31a (ADR-0489): every NR row the reader docs gained — NR-12…NR-31 —
# binds its numerals: on a seed carrying the real reader docs, a changed
# numeral fails recompute and a missing record fails untraced, row by row
R8=(docs/status.md docs/results/README.md docs/getting-started.md
    docs/how-experiments-work.md docs/glossary.md docs/style.md)
r831a_seed() {
  local d; d=$(seed "$1")
  for f in "${R8[@]}"; do cp "$ROOT/$f" "$d/$f"; done
  git -C "$d" add -A >/dev/null 2>&1; git -C "$d" commit -qm docs >/dev/null 2>&1
  printf '%s' "$d"
}
M=$(r831a_seed r831a-clean)
out=$(run "$M" 2>&1) && say "ok  R8.31a: the real reader docs pass on the seed" \
  || bad "R8.31a clean seed: $(grep FAIL <<<"$out" | head -3)"
M=$(r831a_seed r831a-recompute)
python3 - "$M" <<'PY'
import sys
from pathlib import Path
d = Path(sys.argv[1])
def sub(rel, old, new, n=1):
    p = d / rel; s = p.read_text()
    assert s.count(old) == n, (rel, old); p.write_text(s.replace(old, new))
sub("docs/status.md", "The 50 crates of the v0.2.0", "The 51 crates of the v0.2.0", 2)
sub("docs/getting-started.md", "The 50 crates", "The 51 crates")
sub("docs/how-experiments-work.md", "on 37 held-out", "on 38 held-out")
sub("docs/how-experiments-work.md", "(+0.0455,", "(+0.0456,")
sub("docs/glossary.md", "here .05,", "here .01,")
sub("docs/style.md", "within 60 KB", "within 61 KB")
sub("docs/style.md", "ceiling of 25 <!--", "ceiling of 26 <!--")
p = d / "docs/results/README.md"; lines = p.read_text().split("\n")
for i, l in enumerate(lines):
    if "<!-- cl:NR-" in l and l.startswith("| 2026-") and any(
            "cl:NR-%d" % n in l for n in range(18, 32)):
        cells = l.split(" | ")
        cells[1] = "5"
        lines[i] = " | ".join(cells)
p.write_text("\n".join(lines))
PY
out=$(run "$M" 2>&1) || true
# each case: the file, its marked phrase, the changed numeral, the row —
# one recompute line per marked paragraph that states it
for c in "docs/status.md|The 50 crates of the v0.2.0|51|NR-12" \
         "docs/getting-started.md|The 50 crates|51|NR-12" \
         "docs/how-experiments-work.md|on 37 held-out|38|NR-13" \
         "docs/how-experiments-work.md|(+0.0455,|+0.0456|NR-14" \
         "docs/glossary.md|here .05,|.01|NR-15" \
         "docs/style.md|within 60 KB|61|NR-16" \
         "docs/style.md|ceiling of 25 <!--|26|NR-17" \
         $(for n in $(seq 18 31); do echo "docs/results/README.md|cl:NR-$n|5|NR-$n"; done); do
  IFS='|' read -r f pat v id <<<"$c"
  n=$(grep -cF -- "$pat" "$ROOT/$f")
  got=$(grep -F "FAIL [recompute] $f:" <<<"$out" \
        | grep -cF " '$v' does not resolve against $id") || true
  [ "$n" -ge 1 ] && [ "$got" -eq "$n" ] \
    && say "ok  R8.31a $id: $f, $n marked numeral(s) changed to $v → recompute" \
    || bad "R8.31a $id: $f $v refused $got of $n time(s) on recompute"
done
M=$(r831a_seed r831a-untraced)
python3 - "$M" <<'PY'
import json, sys
from pathlib import Path
d = Path(sys.argv[1])
# each row's record path made absent (the completion record is also a
# site input, so the file itself stays)
reg = d / "scripts/claims/register.json"; doc = json.loads(reg.read_text())
for r in doc["nr"]:
    if 12 <= int(r["id"][3:]) <= 31:
        r["record"] += ".absent"
reg.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
PY
out=$(run "$M" 2>&1) || true
for n in $(seq 12 31); do
  grep -qE "FAIL \[untraced\] [^ ]+ NR-$n: record absent" <<<"$out" \
    && say "ok  R8.31a NR-$n: record absent → untraced" \
    || bad "R8.31a NR-$n: a missing record not refused on untraced"
done

# R9.18 (ADR-0519; REQ-LC-258): the frozen-block rule and CL-08's two
# sentence versions, before and after the Round-9 landing
W=docs/results/2026-12-16-first-results.md
block() {  # $1 = file, $2 = old, $3 = new — inside its p2-fp block
  edit "$1" "(lambda a, b: a + b.replace('$2', '$3', 1))(*(lambda i: (s[:i], s[i:]))(s.index('<!-- result:p2-fp:begin -->')))"
}
r918_seed() {  # $1 = dir name, $2 = pre|post
  local d; d=$(seed "$1")
  printf '\n<!-- result:p2-fp:begin -->\n<!-- result:p2-fp:end -->\n' >> "$d/docs/status.md"
  python3 "$ROOT/scripts/ci/landing-state.py" "$d" "$2" >/dev/null || bad "landing-state $1"
  printf '%s' "$d"
}
for state in pre post; do
  M=$(r918_seed "frozen-$state" "$state")
  cmp -s "$M/$W" "$ROOT/$W" || bad "R9.18 $state: the landing changed the write-up"
  out=$(run "$M" 2>&1) && say "ok  R9.18 $state: the signed block and both CL-08 versions trace" \
    || bad "R9.18 $state: $(grep FAIL <<<"$out" | head -3)"
  block "$M/$W" '0 were confirmed' '1 were confirmed'
  expect_leg drift "R9.18 $state: the frozen block edited" "$M"
  expect_leg recompute "R9.18 $state: the edited line is no registered render" "$M"
  cp "$ROOT/$W" "$M/$W"
  edit "$M/$W" 's.replace("on all 8 recorded", "on all 9 recorded")'
  expect_leg drift "R9.18 $state: another block of the write-up edited" "$M"
  cp "$ROOT/$W" "$M/$W"
  block "$M/docs/status.md" 'flags were raised' 'flags were seen'
  expect_leg drift "R9.18 $state: a stale p2-fp block in docs/status.md" "$M"
done
M=$(r918_seed frozen-cl08 post)
edit "$M/scripts/claims/register.json" 's.replace("\"cmp.detail.integrity@1\", \"cmp.detail.integrity@2\"", "\"cmp.detail.integrity@1\"")'
expect_leg untraced "R9.18 post: CL-08 without cmp.detail.integrity@2" "$M"

if [ "$fails" -ne 0 ]; then
  echo "test-check-claims-trace: FAIL ($fails)" >&2
  exit 1
fi
echo "test-check-claims-trace: OK"
