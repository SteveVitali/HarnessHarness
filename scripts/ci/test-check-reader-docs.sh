#!/usr/bin/env bash
# test-check-reader-docs.sh — self-test for scripts/check-reader-docs.sh
# (R8.19; launch spec §4.3 REQ-LC-209/218/225/237/240–243/257/258,
# REQ-LH-023; ADR-0472; R8.20: REQ-LC-220 class and glossary-term cases;
# R9.4: REQ-LC-205/003 quickstart byte-identity cases, ADR-0508). Seeds throwaway fixture repos from the real
# checkout's reader set (the docs, the files they link, scripts/, the CLI
# dispatch table, the workspace manifests with test-target placeholders
# and the site inputs) and drives the checker over them: the seeded tree
# passes in both modes; one mutation per leg fails on that leg's id;
# --head tests committed HEAD, never working-tree dirt; no docs_banned
# entry matches a registered sentence; stripping the ci-mode annotation
# fails the step-mode lint.
set -euo pipefail

ROOT=$(git rev-parse --show-toplevel)
CHK="$ROOT/scripts/check-reader-docs.sh"
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
fails=0
say() { echo "test-check-reader-docs: $*"; }
bad() { echo "test-check-reader-docs: FAIL — $*" >&2; fails=$((fails + 1)); }

# the seed file list is computed once from the real checkout
python3 - "$ROOT" > "$TMP/seed.list" <<'PY'
import json, os, re, subprocess, sys
from pathlib import Path
root = Path(sys.argv[1])
sys.path.insert(0, str(root / "scripts"))
sys.path.insert(0, str(root / "scripts/site"))
import readerdocs as R
from hhsite import docblocks
docs, _ = docblocks.reader_set(root)
ls = subprocess.run(["git", "-C", str(root), "ls-files"], capture_output=True,
                    text=True, check=True).stdout.split("\n")
want = set(docs)
want.update(f for f in ls if f.startswith(("scripts/", "docs/results/",
                                           "docs/assets/")))
want.update(["Cargo.toml", "crates/hh-cli/src/cli.rs",
             "crates/hh-ledger/src/classes.rs"])
want.update(i["path"] for i in json.loads(
    (root / "scripts/site/config/inputs.json").read_text())["inputs"])
for rel in docs:
    t = (root / rel).read_text()
    want.update(m.group(1) for m in R.QUOTE.finditer(t))
    for target in R.links(R.blank(t, R.COMMENT)):
        if re.match(r"[a-z][a-z0-9+.-]*:", target):
            continue
        path = target.partition("#")[0]
        if not path:
            continue
        p = os.path.normpath(os.path.join(os.path.dirname(rel), path))
        if (root / p).is_file():
            want.add(p)
        elif (root / p).is_dir():
            print("D\t" + p)
for f in sorted(want):
    if (root / f).is_file():
        print("F\t" + f)
cargo = (root / "Cargo.toml").read_text()
for mem in re.findall(r'"([^"]+)"', re.search(
        r"^members\s*=\s*\[(.*?)\]", cargo, re.S | re.M).group(1)):
    d = root / mem
    if (d / "Cargo.toml").is_file():
        print("F\t" + mem + "/Cargo.toml")
    for t in sorted(d.glob("tests/*.rs")) + sorted(d.glob("tests/*/main.rs")):
        print("P\t" + str(t.relative_to(root)))
PY

# the template is built and committed once; each case copies it whole
TPL="$TMP/.template"
mkdir -p "$TPL"
while IFS=$'\t' read -r kind rel; do
  case "$kind" in
    F) mkdir -p "$TPL/$(dirname "$rel")"; cp "$ROOT/$rel" "$TPL/$rel" ;;
    P) mkdir -p "$TPL/$(dirname "$rel")"; echo "// placeholder" > "$TPL/$rel" ;;
    D) mkdir -p "$TPL/$rel"; echo > "$TPL/$rel/.keep" ;;
  esac
done < "$TMP/seed.list"
git -C "$TPL" init -q >/dev/null
git -C "$TPL" config user.email t@t; git -C "$TPL" config user.name t
git -C "$TPL" add -A >/dev/null 2>&1
git -C "$TPL" commit -qm seed >/dev/null 2>&1

seed() {  # $1 = name — a committed fixture repo carrying the reader set
  cp -R "$TPL" "$TMP/$1"
  printf '%s' "$TMP/$1"
}

expect_ok() {  # $1 = label, $2+ = args
  local label="$1"; shift
  local out rc=0
  out=$(bash "$CHK" "$@" 2>&1) || rc=$?
  [ "$rc" -eq 0 ] && say "ok  $label" \
    || bad "$label: expected pass, got rc=$rc: $(printf '%s\n' "$out" | grep FAIL | head -3)"
}

expect_leg() {  # $1 = leg, $2 = label, $3+ = args — must fail on [leg]
  local leg="$1" label="$2"; shift 2
  local out rc=0
  out=$(bash "$CHK" "$@" 2>&1) || rc=$?
  if [ "$rc" -ne 0 ] && printf '%s\n' "$out" | grep -qF "FAIL [$leg]"; then
    say "ok  $label (rejected by [$leg])"
  else
    bad "$label: expected a [$leg] failure, got rc=$rc: $(printf '%s\n' "$out" | grep FAIL | head -3)"
  fi
}

expect_msg() {  # $1 = leg, $2 = message fragment, $3 = label, $4+ = args
  local leg="$1" frag="$2" label="$3"; shift 3
  local out rc=0
  out=$(bash "$CHK" "$@" 2>&1) || rc=$?
  if [ "$rc" -ne 0 ] && printf '%s\n' "$out" | grep "FAIL \[$leg\]" | grep -qF "$frag"; then
    say "ok  $label (rejected by [$leg]: $frag)"
  else
    bad "$label: expected a [$leg] failure naming '$frag', got rc=$rc: $(printf '%s\n' "$out" | grep FAIL | head -3)"
  fi
}

sub() {  # $1 = file, $2 = old, $3 = new — first occurrence; the old text must exist
  python3 - "$1" "$2" "$3" <<'PY'
import sys
p, old, new = sys.argv[1:4]
t = open(p).read()
assert old in t, "mutation target absent: %r" % old[:60]
open(p, "w").write(t.replace(old, new, 1))
PY
}

region() {  # $1 = file, $2 = begin marker regex, $3 = old, $4 = new — inside the first such region
  python3 - "$1" "$2" "$3" "$4" <<'PY'
import re, sys
p, begin, old, new = sys.argv[1:5]
t = open(p).read()
m = re.search(begin + r".*?<!--\s*[\w:.#/-]*?end\s*-->", t, re.S)
assert m and old in m.group(0), "region or target absent: %r" % old[:60]
open(p, "w").write(t[:m.start()] + m.group(0).replace(old, new, 1) + t[m.end():])
PY
}

# --- the seeded tree passes in both modes ---------------------------------------
D=$(seed good)
expect_ok "seeded tree (working tree)" "$D"
expect_ok "seeded tree (--head)" --head "$D"

# --- scope ----------------------------------------------------------------------
D=$(seed scope)
sub "$D/scripts/claims/register.json" '"docs/README.md",' '"docs/README.md", "CONTRIBUTING.md",'
touch "$D/CONTRIBUTING.md"
expect_leg scope "CONTRIBUTING added to the reader set" "$D"

# --- lexicon: one mutation per list (REQ-LC-022/240/257) --------------------------
D=$(seed lex-banned)
printf '\nThis runtime is production ready.\n' >> "$D/README.md"
expect_leg lexicon "banned phrase appended to the README body" "$D"

D=$(seed lex-record)
printf '\nThe second pass is parity verified.\n' >> "$D/docs/style.md"
expect_leg lexicon "record_banned phrase appended to a new page" "$D"

D=$(seed lex-docs)
printf '\nThe three harnesses were statistically tied.\n' >> "$D/docs/getting-started.md"
expect_leg lexicon "docs_banned equivalence phrase" "$D"

D=$(seed lex-winner)
printf "\nThis is the winner's curse at work.\n" >> "$D/docs/status.md"
expect_leg lexicon "docs_banned 'winner' (REQ-LC-257)" "$D"

D=$(seed lex-hf)
printf '\nWe replicated the Hugging Face board.\n' >> "$D/docs/results/README.md"
expect_leg lexicon "docs_banned HF-replication phrase" "$D"

D=$(seed lex-history)
region "$D/docs/results/README.md" '<!--\s*history:begin\s*-->' \
  'recorded execution — internal record' 'recorded execution, winner — internal record'
expect_ok "a lexicon phrase inside a history region is exempt" "$D"

# --- jargon (REQ-LC-241) ----------------------------------------------------------
D=$(seed jargon-page)
sub "$D/docs/status.md" 'This page is for anyone deciding' 'This page (GATE-G39) is for anyone deciding'
expect_leg jargon "GATE-G39 in a page's first paragraph" "$D"

D=$(seed jargon-readme)
python3 - "$D/README.md" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
i = t.index("\n\n", t.index("# ")) + 2
open(p, "w").write(t[:i] + "Built under R6.57 with a `pass{k}` token.\n\n" + t[i:])
PY
expect_leg jargon "ticket id on the README first screen" "$D"

# --- numbers (REQ-LC-209 / REQ-LE-118) ---------------------------------------------
D=$(seed numbers)
printf '\nPi solved 58%% of the held-out tasks.\n' >> "$D/docs/status.md"
expect_leg numbers "58%% in prose outside a generated block" "$D"

# --- commands (REQ-LC-242) ---------------------------------------------------------
D=$(seed cmd-hh)
printf '\nRun `hh experiment launch` to begin.\n' >> "$D/docs/getting-started.md"
expect_leg commands "hh experiment launch" "$D"

D=$(seed cmd-script)
printf '\nRun `bash scripts/no-such-check.sh` first.\n' >> "$D/docs/getting-started.md"
expect_leg commands "a scripts/ path that does not exist" "$D"

D=$(seed cmd-newline)
printf '\n```sh\n./target/debug/hh doctor\ncargo build -p hharness-cli\n```\n' >> "$D/docs/getting-started.md"
expect_ok "a command line followed by another line is read alone" "$D"

D=$(seed cmd-cargo)
printf '\n```sh\ncargo test -p hharness-embed --test no_such_battery\n```\n' >> "$D/docs/getting-started.md"
expect_leg commands "cargo test names a missing test target" "$D"

# --- anchors (REQ-LC-017/243, REQ-LH-023) --------------------------------------------
D=$(seed anchor-frag)
sub "$D/docs/status.md" '(../MAINTAINING.md#evidence-classes)' '(../MAINTAINING.md#evidence-klasses)'
expect_leg anchors "a link fragment with no anchor" "$D"

D=$(seed anchor-pinned)
sub "$D/docs/getting-started.md" '## How long the first build takes' '## Build time'
expect_msg anchors "lost the pinned anchor #how-long-the-first-build-takes" "a pinned inbound anchor renamed" "$D"

D=$(seed anchor-lh023)
python3 - "$D/docs/README.md" <<'PY'
import re, sys
p = sys.argv[1]; t = open(p).read()
t = t.replace("### How documentation changes", "## How documentation changes", 1)
open(p, "w").write(t)
PY
expect_leg anchors "How documentation changes leaves For maintainers (REQ-LH-023)" "$D"

# --- diagrams (REQ-LC-235/236/237) ---------------------------------------------------
D=$(seed mermaid)
python3 - "$D/docs/architecture.md" <<'PY'
import re, sys
p = sys.argv[1]; t = open(p).read()
open(p, "w").write(re.sub(r"^\s*accTitle:.*\n", "", t, count=1, flags=re.M))
PY
expect_leg diagrams "Mermaid without accTitle" "$D"

D=$(seed mermaid-click)
sub "$D/docs/architecture.md" 'flowchart TD' 'flowchart TD
    click CLI "https://example.com"'
expect_leg diagrams "Mermaid with a click directive" "$D"

svg() {  # $1 = path, $2 = extra body — a minimal rule-abiding SVG plus $2
  cat > "$1" <<EOF
<svg xmlns="http://www.w3.org/2000/svg" role="img" viewBox="0 0 10 10"><title>t</title><desc>d</desc>$2</svg>
EOF
}
D=$(seed svg-ok)
LIGHT=$(python3 -c "import sys; sys.path.insert(0,'$ROOT/scripts'); import readerdocs as R; print(sorted(R.theme_palettes(open('$ROOT/scripts/site/assets/tokens.css').read())['light'])[0])")
DARK=$(python3 -c "import sys; sys.path.insert(0,'$ROOT/scripts'); import readerdocs as R; print(sorted(R.theme_palettes(open('$ROOT/scripts/site/assets/tokens.css').read())['dark'])[0])")
svg "$D/docs/assets/fig-light.svg" "<rect width=\"1\" height=\"1\" fill=\"$LIGHT\"/>"
svg "$D/docs/assets/fig-dark.svg" "<rect width=\"1\" height=\"1\" fill=\"$DARK\"/>"
expect_ok "a rule-abiding SVG pair" "$D"
svg "$D/docs/assets/fig-dark.svg" '<script>alert(1)</script>'
expect_leg diagrams "SVG with a script" "$D"
svg "$D/docs/assets/fig-dark.svg" '<rect width="1" height="1" fill="#ABC123"/>'
expect_leg diagrams "SVG colour outside the theme palette" "$D"
rm "$D/docs/assets/fig-dark.svg"
expect_leg diagrams "SVG without its dark twin" "$D"

# a light SVG may use any light token, including one listed after a token
# whose comment holds a brace (tokens.css --st-verified; R8.20 fix)
D=$(seed svg-late-token)
LATE=$(python3 -c "import re; t=open('$ROOT/scripts/site/assets/tokens.css').read(); print(re.search(r'--st-failed:\s*(#[0-9A-Fa-f]{6})', t).group(1))")
svg "$D/docs/assets/fig-light.svg" "<rect width=\"1\" height=\"1\" fill=\"$LATE\"/>"
svg "$D/docs/assets/fig-dark.svg" "<rect width=\"1\" height=\"1\" fill=\"$DARK\"/>"
expect_ok "a light SVG using --st-failed (palette read past a comment's brace)" "$D"

# R8.20 (REQ-LC-220): a sequence diagram names only registered event classes
D=$(seed seq-class)
sub "$D/docs/concepts.md" 'CD->>L: control.decision' 'CD->>L: control.decided'
expect_msg diagrams "control.decided" "sequence diagram with an unregistered event class" "$D"

# R8.20 (REQ-LC-220): concepts' bold-defined terms are linked glossary entries
D=$(seed term-unknown)
sub "$D/docs/concepts.md" '[**harness**](glossary.md#g-harness)' '[**harness machinery**](glossary.md#g-harness)'
expect_msg anchors "has no glossary entry" "bold-defined term with no glossary entry" "$D"
D=$(seed term-unlinked)
sub "$D/docs/concepts.md" '(glossary.md#g-sealing)' '(architecture.md)'
expect_msg anchors "does not link its glossary entry" "bold-defined term that does not link its entry" "$D"

# --- history (REQ-LC-218) --------------------------------------------------------------
D=$(seed history)
region "$D/docs/status.md" '<!--\s*history:begin\s*-->' 'As checked on' 'As verified on'
expect_leg history "one moved word changed" "$D"

D=$(seed history-head)
region "$D/docs/status.md" '<!--\s*history:begin\s*-->' '### 2026-10-27 — availability check' '### Availability check'
expect_leg history "an undated History heading" "$D"

D=$(seed history-second)
sub "$D/docs/status.md" '## Availability' '<!-- history:begin -->
Pi solved 58% of the tasks.
<!-- history:end -->

## Availability'
expect_msg history "exactly one" "a second history region in status.md" "$D"

# --- quickstart (REQ-LC-205/003 as ADR-0508 amended them; R9.4) --------------------------
D=$(seed qs-byte)
region "$D/README.md" '<!--\s*quickstart:begin\s*-->' '# Build the CLI' '# build the CLI'
expect_msg quickstart "quickstart block differs" "one changed byte in the quickstart block" "$D"

D=$(seed qs-live-byte)
region "$D/README.md" '<!--\s*quickstart-live:begin\s*-->' 'inspect status' 'inspect Status'
expect_msg quickstart "quickstart-live block differs" "one changed byte in the quickstart-live block" "$D"

D=$(seed qs-466afcf0)
region "$D/README.md" '<!--\s*quickstart:begin\s*-->' '{"exit_class":"ok","kind"' '{"kind"'
expect_leg quickstart "the quickstart line back at 844f199d's bytes (a 466afcf0-shaped drift)" "$D"

D=$(seed qs-crlf)
python3 - "$D/README.md" <<'PY'
import re, sys
p = sys.argv[1]; t = open(p, "rb").read()
m = re.search(rb"<!-- quickstart-live:begin -->.*?<!-- quickstart-live:end -->", t, re.S)
open(p, "wb").write(t[:m.start()] + m.group(0).replace(b"\n", b"\r\n") + t[m.end():])
PY
expect_msg quickstart "exactly one quickstart-live block" "the quickstart-live block with CRLF line ends" "$D"

D=$(seed qs-second)
printf '\n<!-- quickstart:begin -->\n```sh\nhh doctor\n```\n<!-- quickstart:end -->\n' >> "$D/README.md"
expect_msg quickstart "exactly one quickstart block" "a second quickstart block" "$D"

D=$(seed qs-prose)
sub "$D/README.md" 'This builds the CLI and kernel,' 'This builds the CLI and the kernel,'
expect_ok "a prose edit outside the quickstart blocks passes" "$D"

D=$(seed qs-head)
region "$D/README.md" '<!--\s*quickstart-live:begin\s*-->' 'inspect status' 'inspect Status'
git -C "$D" add -A && git -C "$D" commit -qm qs-drift >/dev/null 2>&1
expect_leg quickstart "--head fails on a committed quickstart-live drift" --head "$D"

# a pin re-derives from its reference commit's README, or the leg fails
D=$(seed qs-derive)
cp "$D/README.md" "$TMP/qs-readme.md"
region "$D/README.md" '<!--\s*quickstart:begin\s*-->' '# Build the CLI' '# build the CLI'
git -C "$D" add -A && git -C "$D" commit -qm qs-other >/dev/null 2>&1
cp "$TMP/qs-readme.md" "$D/README.md"
if python3 - "$ROOT" "$D" <<'PY'
import hashlib, subprocess, sys
sys.path.insert(0, sys.argv[1] + "/scripts")
import readerdocs as R
root = sys.argv[2]
readme = open(root + "/README.md", "rb").read()
want = hashlib.sha256(R.marked_blocks(readme, "quickstart")[0]).hexdigest()
rev = lambda r: subprocess.run(["git", "-C", root, "rev-parse", r],
                               capture_output=True, text=True).stdout.strip()
ok_errs, ok_n = R.quickstart_errors(root, readme, (("quickstart", rev("HEAD~1"), want),))
bad_errs, _ = R.quickstart_errors(root, readme, (("quickstart", rev("HEAD"), want),))
sys.exit(0 if (not ok_errs and ok_n == 1 and len(bad_errs) == 1
               and "does not derive" in bad_errs[0]) else 1)
PY
then say "ok  a pin that does not derive from its commit's README fails; one that does is counted"
else bad "the quickstart pin derivation did not separate a matching commit from a drifted one"; fi

# --- quotes (REQ-LC-225) ----------------------------------------------------------------
D=$(seed quote-word)
region "$D/docs/results/README.md" '<!--\s*quote:' 'held-out tasks' 'held out tasks'
expect_leg quotes "one word of a quote block changed" "$D"

D=$(seed quote-unmarked)
printf '\nThe outcome: confirmed different from the baseline at Holm α = .05.\n' >> "$D/docs/status.md"
expect_msg quotes "Holm α" "a Holm α statement outside a quote block" "$D"

D=$(seed quote-statement)
python3 - "$D" <<'PY'
import json, sys
d = sys.argv[1]
s = json.load(open(d + "/docs/build/reports/2026-11-26-fp-p4c-confirmation.json"))["claims"]["statement_exploratory"]
assert "Holm" not in s
open(d + "/docs/status.md", "a").write("\n" + s + "\n")
PY
expect_msg quotes "statement outside a quote block" "a packet's §8.8 statement pasted without markers" "$D"

# --- results (REQ-LC-016/258) -----------------------------------------------------------
D=$(seed result-line)
region "$D/docs/status.md" '<!--\s*result:p3-l1:begin\s*-->' 'on all 8 recorded' 'on all 9 recorded'
expect_leg results "a generated result line edited" "$D"
out=$(cd "$D" && python3 scripts/site/build.py --check 2>&1) && bad "build.py --check passed a drifted result block" \
  || { printf '%s\n' "$out" | grep -q 'docs/status.md' && say "ok  build.py --check reports the drifted block" \
       || bad "build.py --check failed without naming docs/status.md: $(printf '%s\n' "$out" | tail -2)"; }

# R9.18 (ADR-0519): the frozen-block rule, before and after the Round-9
# landing. The write-up's p2-fp block is held to its signed bytes and never
# rewritten; its other blocks and docs/status.md keep the export check.
W=docs/results/2026-12-16-first-results.md
# DOC9.1: a page that links a landed record keeps resolving in `pre`: the
# link moves to the superseded record; a unit's first record has none.
mkdir -p "$TMP/links/docs"
python3 - "$ROOT" "$TMP/links" <<'PY' && say "ok  landing-state: links to a removed record go to its predecessor" || bad "landing-state redirect_links"
import importlib.util, sys
from pathlib import Path
spec = importlib.util.spec_from_file_location(
    "landing_state", sys.argv[1] + "/scripts/ci/landing-state.py")
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)
p = Path(sys.argv[2]) / "docs/x.md"
p.write_text("[n](r/p/u-2.json) [f](w-1.json) `u-2.json` [k](r/p/u-1.json)\n")
assert L.redirect_links(Path(sys.argv[2]), {"u-2.json": "u-1.json",
                                            "w-1.json": None}) == ["docs/x.md"]
assert p.read_text() == \
    "[n](r/p/u-1.json) f `u-2.json` [k](r/p/u-1.json)\n", p.read_text()
PY
for state in pre post; do
  D=$(seed "frozen-$state")
  # every record of the newest batch is linked, whatever the page links today
  python3 - "$ROOT" "$D" <<'PY'
import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1] + "/scripts/site")
from hhsite import packets
plan = packets.landing_batches(Path(sys.argv[1]))[-1][1]
with open(sys.argv[2] + "/docs/status.md", "a") as f:
    for u in sorted(plan["units"]):
        f.write("\n[a landed record](results/publication/%s-%s.json)\n"
                % (u, plan["recorded_at"]))
PY
  python3 "$ROOT/scripts/ci/landing-state.py" "$D" "$state" >/dev/null || bad "landing-state $state"
  want=$([ "$state" = pre ] && echo 1 || echo 2)
  grep -q "p2-fp · cmp.detail.integrity@$want " "$D/docs/status.md" \
    && say "ok  $state: docs/status.md shows cmp.detail.integrity@$want" \
    || bad "$state: docs/status.md does not show cmp.detail.integrity@$want"
  expect_ok "$state-landing tree: the signed block passes [results]" "$D"
  (cd "$D" && python3 scripts/site/build.py --check >/dev/null 2>&1) \
    && say "ok  $state: build.py --check passes the signed block" || bad "$state: build.py --check failed"
  (cd "$D" && python3 scripts/site/build.py --result-blocks >/dev/null 2>&1) \
    && cmp -s "$ROOT/$W" "$D/$W" && say "ok  $state: --result-blocks leaves the write-up byte-unchanged" \
    || bad "$state: --result-blocks failed or changed the write-up"
  cp "$D/$W" "$TMP/writeup"; cp "$D/docs/status.md" "$TMP/status"
  region "$D/$W" '<!--\s*result:p2-fp:begin\s*-->' '0 were confirmed' '1 were confirmed'
  expect_msg results "is not its signed text" "$state: the frozen block edited" "$D"
  (cd "$D" && python3 scripts/site/build.py --check >/dev/null 2>&1) \
    && bad "$state: build.py --check passed an edited frozen block" || say "ok  $state: build.py --check refuses an edited frozen block"
  (cd "$D" && python3 scripts/site/build.py --result-blocks >/dev/null 2>&1) \
    && bad "$state: --result-blocks accepted an edited frozen block" || say "ok  $state: --result-blocks refuses an edited frozen block"
  cp "$TMP/writeup" "$D/$W"
  sub "$D/$W" '<!-- result:p2-fp:begin -->' '<!-- was p2-fp -->'
  expect_msg results "found 0 time(s), want 1" "$state: the frozen block's marker removed" "$D"
  cp "$TMP/writeup" "$D/$W"
  region "$D/$W" '<!--\s*result:p3-l1:begin\s*-->' 'on all 8 recorded' 'on all 9 recorded'
  expect_msg results "block result:p3-l1 drifted" "$state: another block of the write-up edited" "$D"
  cp "$TMP/writeup" "$D/$W"
  region "$D/docs/status.md" '<!--\s*result:p2-fp:begin\s*-->' 'integrity flags were raised' 'integrity flags were seen'
  expect_msg results "docs/status.md: block result:p2-fp drifted" "$state: a stale p2-fp block in docs/status.md" "$D"
  cp "$TMP/status" "$D/docs/status.md"
done

# R8.24 (REQ-LC-208; ADR-0482): the README findings block is the home's
# cards over the export — registered title, picked line — then the caption
D=$(seed findings-title)
region "$D/README.md" '<!--\s*findings:begin\s*-->' '**Low effort: less recorded' '**Low effort: much less recorded'
expect_leg results "a findings card title edited" "$D"
out=$(cd "$D" && python3 scripts/site/build.py --check 2>&1) && bad "build.py --check passed a drifted findings block" \
  || { printf '%s\n' "$out" | grep -q 'README.md' && say "ok  build.py --check reports the drifted findings block" \
       || bad "build.py --check failed without naming README.md: $(printf '%s\n' "$out" | tail -2)"; }
# R8.31b (ADR-0490): the Phase 2 caveat removed from the README's title line
D=$(seed findings-caveat)
region "$D/README.md" '<!--\s*findings:begin\s*-->' 'separated none, which does not show that they perform alike**' 'separated none**'
expect_msg results "drifted" "the Phase 2 caveat removed from the README findings title" "$D"
D=$(seed findings-pick)
sub "$D/scripts/site/config/copy.json" '"pick": "p4c.cost@1"' '"pick": "p4c.nonesuch@1"'
expect_msg results "picks 0 export line" "a findings card whose pick matches no export line" "$D"
cp "$D/README.md" "$TMP/readme-before"
if (cd "$D" && python3 scripts/site/build.py --result-blocks >/dev/null 2>&1); then
  bad "--result-blocks wrote with a findings card that picks nothing"
elif cmp -s "$D/README.md" "$TMP/readme-before"; then
  say "ok  --result-blocks refuses a card that picks nothing and leaves README.md unchanged"
else bad "--result-blocks changed README.md although a card picks nothing"; fi
D=$(seed findings-write)  # the written layout: cards one blank line apart, then the caption
cp "$D/README.md" "$TMP/readme-want"
python3 - "$D/README.md" <<'PY'
import re, sys
p = sys.argv[1]; t = open(p).read()
open(p, "w").write(re.sub(r"(<!-- findings:begin -->\n).*?(<!-- findings:end -->)", r"\1\2", t, flags=re.S))
PY
(cd "$D" && python3 scripts/site/build.py --result-blocks >/dev/null 2>&1) \
  && cmp -s "$D/README.md" "$TMP/readme-want" \
  && say "ok  --result-blocks rewrites an emptied findings block byte for byte" \
  || bad "--result-blocks did not restore the findings block byte for byte"
if python3 - "$D" <<'PY'
import sys
sys.path.insert(0, sys.argv[1] + "/scripts/site")
from hhsite import docblocks
_, why = docblocks.sync("<!-- findings:begin -->\n<!-- findings:end -->\n", "")
sys.exit(0 if any("without the copy table" in w for w in why) else 1)
PY
then say "ok  sync without the root refuses a findings block"
else bad "sync without the root did not refuse a findings block"; fi
D=$(seed findings-caption)
python3 - "$D/scripts/site/config/copy.json" <<'PY'
import json, sys
p = sys.argv[1]; d = json.load(open(p)); del d["findings"]["caption"]
open(p, "w").write(json.dumps(d, ensure_ascii=False, indent=2))
PY
expect_msg results "no findings caption" "a copy table without the findings caption" "$D"
D=$(seed findings-extra)
region "$D/README.md" '<!--\s*findings:begin\s*-->' '**Three harnesses' "$(grep -m1 -F '<!-- p3-l1 · ' "$D/docs/status.md")
**Three harnesses"
expect_leg results "an export line the home does not show, added to the findings block" "$D"

D=$(seed table-split)
python3 - "$D/docs/results/README.md" <<'PY'
import re, sys
p = sys.argv[1]; t = open(p).read()
m = re.search(r"^\| 2026-11-19 \| 2 \|", t, re.M)
open(p, "w").write(t[:m.start()] + "\n" + t[m.start():])
PY
expect_leg results "a blank line splits the publication table" "$D"

D=$(seed table-row)
python3 - "$D/docs/results/README.md" <<'PY'
import re, sys
p = sys.argv[1]; t = open(p).read()
open(p, "w").write(re.sub(r"^\| 2026-11-28 \| 4 \(completion\) \| \[phase-4-2026-11-28\.json\].*\n", "", t, count=1, flags=re.M))
PY
expect_leg results "a publication record without its row" "$D"

# --- committed HEAD vs the working tree ---------------------------------------------------
D=$(seed head-dirty)
printf '\nPi solved 58%% of the held-out tasks.\n' >> "$D/docs/status.md"
expect_ok "--head ignores working-tree dirt" --head "$D"
expect_leg numbers "working-tree mode sees the dirt" "$D"
git -C "$D" add -A && git -C "$D" commit -qm dirty >/dev/null 2>&1
expect_leg numbers "--head fails on committed drift" --head "$D"

# --- invariant: no docs_banned entry matches a registered sentence -------------------------
if python3 - "$ROOT" <<'PY'
import json, subprocess, sys
sys.path.insert(0, sys.argv[1] + "/scripts/claims")
sys.path.insert(0, sys.argv[1] + "/scripts/site")
import trace as TR
from hhsite import sentences
lex = json.load(open(sys.argv[1] + "/scripts/claims-lexicon.json"))
exp = subprocess.run([sys.executable, sys.argv[1] + "/scripts/site/build.py",
                      "--readme-findings"], capture_output=True, text=True,
                     check=True).stdout
hits = TR.lexicon_hits(lex, ["docs_banned"], exp, sentences._word_hits)
if hits:
    print(hits)
sys.exit(1 if hits else 0)
PY
then say "ok  no docs_banned entry matches a registered sentence"
else bad "a docs_banned entry matches the --readme-findings export"; fi

# --- missing ci-mode annotation fails the step-mode lint -------------------------------------
sed '/# ci-mode: both — reads committed reader docs/,+2d' \
  "$ROOT/.github/workflows/ci.yml" > "$TMP/noannot.yml"
if grep -q "Reader docs" "$TMP/noannot.yml"; then
  if (cd "$ROOT" && bash scripts/ci/check-ci-gating.sh "$TMP/noannot.yml") >"$TMP/noannot.out" 2>&1; then
    bad "ci.yml minus the annotation passed check-ci-gating"
  else
    grep -q "Reader docs" "$TMP/noannot.out" \
      && say "ok  missing ci-mode annotation rejected" \
      || bad "lint failed but did not name the Reader docs step: $(cat "$TMP/noannot.out")"
  fi
else
  bad "the Reader docs step is not in ci.yml"
fi

# --- the real checkout is green ----------------------------------------------------------------
expect_ok "real checkout (working tree)" "$ROOT"

[ "$fails" -eq 0 ] || { echo "test-check-reader-docs: $fails failure(s)" >&2; exit 1; }
echo "test-check-reader-docs: OK"
