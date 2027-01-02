#!/usr/bin/env bash
# test-check-site.sh — the §9.4 mutation battery for scripts/check-site.sh
# (R6.6 / REQ-XF-135): seeds a throwaway checkout of the site surface and
# fails each mutation (a)–(w), R8.8's (r88-a)–(r88-g), R8.9's (r89-a)–(r89-f2), R8.10/R8.11's (b2-*) and R8.13's (r813-b)–(r813-g) and R8.14's (r814-a)/(r814-b) and R8.15's (r815-a)…(r815-ae) and R8.21c's (r821c-a)…(r821c-c) and R8.22b's (r822b-a)…(r822b-h) on its named leg, R9.3's (r93) missing-target self-test (every mutation must find its target), R8.31a's provenance table (one case per generated binding); the clean seed and the
# real checkout are green; exit codes 0/1/2 hold. Publication-record
# legs cover AC-9.6-1/2/3/5/6 and AC-9.5-5 alongside.
set -euo pipefail
# R9.3 (DF-R8.21c-1): a failure inside $(…) aborts there (bash >= 4.4; the
# file-based target check below is the portable guarantee)
shopt -s inherit_errexit 2>/dev/null || true

ROOT=$(git rev-parse --show-toplevel)
CHK="$ROOT/scripts/check-site.sh"
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
fails=0
say() { echo "test-check-site: $*"; }
bad() { echo "test-check-site: FAIL — $*" >&2; fails=$((fails + 1)); }
# R9.3 (DF-R8.21c-1): mutate and pmut record a mutation whose target text
# is absent before substitution in $MISS — a file, so a call inside a
# command substitution ($(r815 …)) is seen too — and the next case fails
# naming it, without running check-site on an unmutated tree
MISS="$TMP/missing-targets"
miss() { printf '%s: target %s absent; ' "${1#"$TMP"/}" "$2" >> "$MISS"; }
missed() {  # $1 = case label → 0 (and the case failed) when a target was absent
  [ -s "$MISS" ] || return 1
  bad "$1: mutation target absent — $(cat "$MISS")"
  rm -f "$MISS"
}

# R8.22b (ADR-0481): the publication units' seeds are built from the LP1
# overlay and drafts (frozen gate artifacts), so each seed means the same
# tree before and after R8.23's landing commit
UNIT_DRAFTS="$ROOT/docs/build/reports/lp1/drafts-r8.22a-ds5"
seed() {  # $1 = dir; optional $2 = fp-fixture for fixture-only mutations,
  # pub-real (the committed records), units (pub-real plus the external
  # and spend units declared and their LP1 drafts as records), units-off
  # (both units bound to an undeclared input) or pub-units-off (pub-real,
  # units bound so, no unit record)
  local d="$TMP/$1"
  mkdir -p "$d/scripts" "$d/docs/results/site-data" "$d/docs/results" \
          "$d/docs/build/reports" "$d/docs/build/readouts" \
          "$d/docs/tickets" "$d/docs/results/publication"
  cp -R "$ROOT/scripts/site" "$d/scripts/"
  rm -rf "$d/scripts/site/__pycache__" "$d/scripts/site/hhsite/__pycache__"
  cp "$ROOT/scripts/check-site.sh" "$d/scripts/"
  mkdir -p "$d/scripts/claims"  # R8.13: the chart audit's one tokenizer
  cp "$ROOT/scripts/claims/numerals.py" "$d/scripts/claims/"
  cp "$ROOT/scripts/claims-lexicon.json" "$d/scripts/"
  cp "$ROOT/scripts/glossary.json" "$d/scripts/"
  cp "$ROOT/docs/evidence.md" "$d/docs/"
  cp "$ROOT/docs/results/phase1-execution-surface-replay.md" "$d/docs/results/"
  cp "$ROOT/docs/results/site-data/"*.json "$d/docs/results/site-data/"
  # R8.15: About cites the terms record and the Claude Code admission record
  cp "$ROOT/docs/results/terms-record.json" "$d/docs/results/"
  mkdir -p "$d/crates/hh-runner/tests/fixtures/r6_22"
  cp "$ROOT/crates/hh-runner/tests/fixtures/r6_22/claude-code.json" \
     "$d/crates/hh-runner/tests/fixtures/r6_22/"
  cp "$ROOT/docs/tickets/00_MANIFEST.md" "$d/docs/tickets/"
  # R8.14: /phase-4/ links the dated corrections notes (RC-14)
  cp "$ROOT"/docs/build/reports/*-launch-record-corrections.md "$d/docs/build/reports/"
  python3 - "$ROOT" "$d" "${2:-real}" <<'PY' || miss "$d" "seed ${2:-real}'s config or source edit"
import json, shutil, sys
from pathlib import Path
root, d = Path(sys.argv[1]), Path(sys.argv[2])
cfg = json.loads((root / "scripts/site/config/inputs.json").read_text())
# The ranks, zero-solve and private-viewer mutations exercise fixture
# surfaces absent from the frozen all-withheld first-pass packet.
if sys.argv[3] == "fp-fixture":
    # R8.22b: the pre-LP1 stage either way — the LP1 overlay's entries
    # (p2-w4-outcomes needs the frozen packet's seed_material) left out
    lp1 = {e["id"] for e in json.loads(
        (root / "scripts/site/fixtures/overlay-lp1.json").read_text())["add"]}
    cfg["inputs"] = [i for i in cfg["inputs"] if i["id"] not in lp1]
    # ... and its three phase-2 fixture inputs with their FILES entries,
    # which R8.23's landing commit retires (REQ-LB-302: the fixture files
    # remain for the test batteries)
    have = {i["id"] for i in cfg["inputs"]}
    for rid, name, schema in (
            ("p2-pilot", "phase2-pilot", "hh-pilot-measure/1"),
            ("p2-quote", "phase2-quote", "comparative-quote/1"),
            ("p2-index", "phase2-receipt-index", "hh-receipt-index/1")):
        if rid not in have:
            cfg["inputs"].append({"id": rid, "fixture": True,
                                  "phase": "phase-2", "schema": schema,
                                  "path": "scripts/site/fixtures/%s.json"
                                  % name})
    pf = d / "scripts/site/hhsite/project.py"
    src = pf.read_text()
    if '"trials-fp.json"' not in src:
        assert src.count("\nFILES = {\n") == 1
        pf.write_text(src.replace("\nFILES = {\n", "\nFILES = {\n"
            '    "pilot.json": (pilot, ("p2-pilot",)),\n'
            '    "quote.json": (quote, ("p2-quote",)),\n'
            '    "trials-fp.json": (trials_fp, ("p2-fp", "p2-index")),\n'))
    entries = [i for i in cfg["inputs"] if i["id"] == "p2-fp"]
    assert len(entries) == 1
    entries[0].update(path="scripts/site/fixtures/phase2-fp-results.json",
                      fixture=True)
    entries[0].pop("frozen", None)
    (d / "scripts/site/config/inputs.json").write_text(
        json.dumps(cfg, indent=2) + "\n")
# R8.22b: the units' input sets on or off whatever the committed state —
# on: their overlay inputs declared; off: both units bound to an input no
# config declares (the generator and the checker read one UNIT_INPUT_SETS)
if sys.argv[3] == "units":
    ov = json.loads((root / "scripts/site/fixtures/overlay-lp1.json")
                    .read_text())
    have = {i["id"] for i in cfg["inputs"]}
    cfg["inputs"] += [e for e in ov["add"] if e["phase"] in
                      ("external", "spend") and e["id"] not in have]
    (d / "scripts/site/config/inputs.json").write_text(
        json.dumps(cfg, indent=2, sort_keys=True))
if sys.argv[3] in ("units-off", "pub-units-off"):
    sp = d / "scripts/site/hhsite/sitepages.py"
    src = sp.read_text()
    old = ('    "external": frozenset({"ext-hf-ref", "gap-extract", '
           '"gap-analysis"}),\n    "spend": frozenset({"spend-summary"})}')
    assert src.count(old) == 1
    sp.write_text(src.replace(old, '    "external": frozenset({"no-such-'
                              'input"}),\n    "spend": frozenset({"no-such-'
                              'input"})}'))
for i in cfg["inputs"]:
    dst = d / i["path"]
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(root / i["path"], dst)
# R9.19 (ADR-0520): the fixture's trial pages sat at their size cap, so each
# seeded attempt keeps only its transcript file; the fixture is unchanged
if sys.argv[3] == "fp-fixture":
    idx = d / "scripts/site/fixtures/phase2-receipt-index.json"
    doc = json.loads(idx.read_text())
    for a in doc["attempts"]:
        a["files"] = [f for f in a["files"] if f["role"] == "transcript"]
        assert a["files"]
    idx.write_text(json.dumps(doc, indent=2) + "\n")
PY
  case "${2:-real}" in fp-fixture|units)
    python3 "$d/scripts/site/build.py" --emit >/dev/null ;; esac
  case "${2:-real}" in pub-real|units|pub-units-off)  # R8.8: the records
    mkdir -p "$d/docs/build/readouts"
    cp -R "$ROOT/docs/results/publication/." "$d/docs/results/publication/"
    cp "$ROOT/docs/build/readouts/"*.md "$d/docs/build/readouts/" ;; esac
  if [ "${2:-real}" = units ]; then
    cp "$UNIT_DRAFTS"/external-*.json "$UNIT_DRAFTS"/spend-*.json \
       "$d/docs/results/publication/"
  fi
  if [ "${2:-real}" = pub-units-off ]; then
    rm -f "$d"/docs/results/publication/external-* \
          "$d"/docs/results/publication/spend-*
  fi
  git -C "$d" init -q >/dev/null
  git -C "$d" config user.email t@t; git -C "$d" config user.name t
  # R9.19 (ADR-0520): trial pages print this commit's id, so the same inputs
  # must give the same commit: no bytecode (it stores copy times), fixed dates
  find "$d" -name __pycache__ -type d -prune -exec rm -rf {} +
  git -C "$d" add -A >/dev/null 2>&1
  GIT_AUTHOR_DATE="2026-01-01T00:00:00Z" GIT_COMMITTER_DATE="2026-01-01T00:00:00Z" \
    git -C "$d" commit -qm seed >/dev/null 2>&1
  printf '%s' "$d"
}

expect() {  # $1 = ok|fail, $2 = label, $3+ = check-site.sh args
  local want="$1" label="$2"; shift 2
  local out rc=0
  missed "$label" && return
  out=$(bash "$CHK" "$@" 2>&1) || rc=$?
  EXPECT_OUT="$out"
  if [ "$want" = ok ]; then
    [ "$rc" -eq 0 ] && say "ok  $label" || bad "$label: expected pass, got rc=$rc: $out"
  else
    [ "$rc" -ne 0 ] && say "ok  $label (rejected)" \
      || bad "$label: expected failure, got pass"
  fi
}

expect_leg() {  # $1 = named leg, $2 = label, $3+ = check-site.sh args
  local leg="$1" label="$2"; shift 2
  local out rc=0
  missed "$label" && return
  out=$(bash "$CHK" "$@" 2>&1) || rc=$?
  if [ "$rc" -eq 0 ]; then bad "$label: expected FAIL [$leg], got pass"; return; fi
  grep -q "FAIL \[$leg\]" <<<"$out" \
    && say "ok  $label → $leg" \
    || bad "$label: leg $leg absent from output: $(tail -5 <<<"$out")"
}

mutate() {  # $1 = file, $2 = sed expression; no change = an absent target
  local was; was=$(cksum < "$1")
  sed -i '' "$2" "$1" 2>/dev/null || sed -i "$2" "$1"
  [ "$(cksum < "$1")" != "$was" ] || miss "$1" "$2"
}

D=$(seed good)
expect ok "seeded tree" "$D"
# R8.24a (ADR-0483): check-site.sh removes its scratch tree on a pass and on
# a failing leg, observed from outside in a private TMPDIR
. "$ROOT/scripts/ci/lib-temp-hygiene.sh"; TH_BASE="$TMP"
hyg() {  # $1 = expected rc, $2 = label, $3+ = check-site.sh args
  local want="$1" label="$2"; shift 2
  missed "$label" && return
  temp_hygiene_observe "$label" bash "$CHK" "$@" >/dev/null 2>&1
  [ "$TH_RC" -eq "$want" ] && [ -z "$TH_LEFT" ] \
    && say "ok  $label (rc $want) leaves nothing in TMPDIR" \
    || bad "$label: rc=$TH_RC (want $want), left [$TH_LEFT]"
}
hyg 0 "(r824a) seeded tree" "$D"
F=$(seed good-fp fp-fixture)
expect ok "seeded first-pass fixture tree" "$F"
# R9.19 (DF-CAP9.1-4; ADR-0520): the largest seeded trial page keeps a stated
# margin under its cap. check-site.sh owns the size rule; this reads its line.
TRIAL_MARGIN=128
trial_margin() {  # $1 = check-site's ok [budgets] line; prints the margin in bytes
  local re='; largest trial page [^ ]+ is ([0-9]+) of ([0-9]+) gz$'
  [[ "$1" =~ $re ]] || { echo "no size or cap"; return 1; }
  echo $((BASH_REMATCH[2] - BASH_REMATCH[1]))
  [ $((BASH_REMATCH[2] - BASH_REMATCH[1])) -ge "$TRIAL_MARGIN" ]
}
LINE=$(grep 'ok   \[budgets\]' <<<"$EXPECT_OUT" || true)
M=$(trial_margin "$LINE") \
  && say "ok  (r919) the largest seeded trial page keeps at least $TRIAL_MARGIN bytes" \
  || bad "(r919) seeded trial page margin '$M', want at least $TRIAL_MARGIN: $LINE"
say "(r919) margin $M; ${LINE#*; }; $(python3 -c 'import gzip, inspect, platform, zlib
print("Python", platform.python_version(), "zlib", zlib.ZLIB_RUNTIME_VERSION, "gzip default level",
      inspect.signature(gzip.compress).parameters["compresslevel"].default)')"
B='check-site: ok   [budgets] x; largest trial page p/index.html is'
trial_margin "$B 12160 of 12288 gz" >/dev/null && say "ok  (r919) a margin of 128 bytes passes" \
  || bad "(r919) a margin of 128 bytes was refused"
for l in "12161 of 12288 gz" "12289 of 12288 gz" "of 12288 gz" "12160 of gz"; do
  trial_margin "$B $l" >/dev/null && bad "(r919) '$l' passed the margin test" \
    || say "ok  (r919) '$l' (rejected)"
done
F2=$(seed good-fp-again fp-fixture)
[ "$(git -C "$F" rev-parse HEAD)" = "$(git -C "$F2" rev-parse HEAD)" ] \
  && say "ok  (r919) two first-pass seeds give one commit id" \
  || bad "(r919) two first-pass seeds gave different commit ids"
expect ok "seeded tree (public, zero records → nothing published)" --profile public "$D"

# (a) drop an interval — intervals
D=$(seed mut-a)
python3 - "$D/docs/results/site-data/phase1.json" <<'PY'
import json, sys
p = sys.argv[1]; d = json.loads(open(p).read())
b = d["body"]["estimator_outcomes"]["descriptive_bounds"][0]["bounds"][0]
del b["delta"]["hi"]
open(p, "w").write(json.dumps(d) + "\n")
PY
expect_leg "intervals" "(a) interval dropped" "$D"
hyg 1 "(r824a) (a) interval dropped" "$D"

# (b) a rank in the leader band — ranks (R6.20: seeded on the
# leaderboard fixture's band label)
D=$(seed mut-b fp-fixture)
mutate "$D/scripts/site/hhsite/sitepages.py" 's|("observed-leader group|("#1 observed-leader group|'
expect_leg "ranks" "(b) ordinal in leader band" "$D"

# (c) phase 2 Available with no packet — availability (R8.8: the home
# channels derive from inputs + records, so the mutation removes phase
# 2's declared packet from the renderer gate AND stamps the not-live
# channel 'Available')
D=$(seed mut-c)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
for old, new in (
        ('"phase-2": frozenset({"p2-fp"})',
         '"phase-2": frozenset({"p2-fp", "p2-no-such-packet"})'),
        ('return stamp("absent", "Not yet available"), \\',
         'return stamp("verified", "Available"), \\')):
    assert t.count(old) == 1, old
    t = t.replace(old, new)
open(p, "w").write(t)
PY
expect_leg "availability" "(c) phase 2 stamped Available, no packet" "$D"

# (r88-a) R8.8 REQ-LB-002: the 844f199d /phase-2/ state — a live phase whose
# overview falls back to URL_MAP's generic absent block (no builder) —
# fails the availability leg, not only 'publication gate pending'.
D=$(seed mut-r88a)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = ('        "phase-2/": lambda: with_fragment(\n'
       '            phase2_page(bodies, pkts, commit, ulive["external"]),\n'
       '            external_panel(ulive["external"], public, "../", bodies,\n'
       '                           "phase-2")),\n')
assert t.count(old) == 1
open(p, "w").write(t.replace(old, ""))
PY
expect_leg "availability" "(r88-a) /phase-2/ falls back to the absent tuple while live" "$D"

# (r88-b) R8.8 REQ-LB-005: a blob link whose commit segment is the
# pre-R8.8 'unavailable{no .git}' string fails the links leg.
D=$(seed mut-r88b)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = 'return "%s%s/%s" % (REPO_BLOB, commit, path)'
assert t.count(old) == 1
open(p, "w").write(t.replace(
    old, 'return "%s%s/%s" % (REPO_BLOB, "unavailable{no .git}", path)'))
PY
expect_leg "links" "(r88-b) blob/unavailable{no .git}/ link" "$D"

# (r88-c) R8.8 REQ-LB-011: reinserting the 844f199d spend label — markup
# passed into the spend table's escaping row label — fails the hygiene
# leg. (R8.31a, ADR-0489: the spend table moved from _val_table to the
# chart kit's figure table, whose row labels _spend_names builds; the
# case follows the label to its new escaping site.)
D=$(seed mut-r88c)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = 'return [("%s — %s" % (o, lab.split(" ", 1)[1]), c)'
assert t.count(old) == 1
open(p, "w").write(t.replace(
    old, 'return [("<b>%s</b> — %s" % (o, lab.split(" ", 1)[1]), c)'))
PY
expect_leg "hygiene" "(r88-c) escaped <b> spend label" "$D"

# (r88-d) R8.8 REQ-LB-019: a generator-side paraphrase of the §8.8
# confirmatory statement under its own data-src — two builds agree, so
# determinism stays green; the text-span rule fails provenance.
D=$(seed mut-r88d)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = """ESC(cl["statement_confirmatory"]["text"])),"""
assert t.count(old) == 1  # R8.10: the pair renders as blockquote.verbatim
open(p, "w").write(t.replace(old, """ESC("Confirmed on 37 held-out tasks.")),"""))
PY
expect_leg "provenance" "(r88-d) generator-side §8.8 paraphrase" "$D"

# (r88-e) R8.8 REQ-LB-019: the §8.8 exploratory statement dropped from
# /phase-4/ — the presence pin fails provenance.
D=$(seed mut-r88e)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = """               '<blockquote class="verbatim"%s>%s</blockquote>'
               % (prov_attrs(cl["statement_exploratory"]["src"]),
                  ESC(cl["statement_exploratory"]["text"]))))"""
assert t.count(old) == 1  # R8.10: the pair renders as blockquote.verbatim
open(p, "w").write(t.replace(old, '               ""))'))
PY
expect_leg "provenance" "(r88-e) §8.8 statement dropped" "$D"

# (r88-f) R8.8 REQ-LB-019: an unregistered presentation transform fails
# provenance (the registry is closed).
D=$(seed mut-r88f)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = """fmt = ' data-fmt="probability"'"""
assert t.count(old) == 1
open(p, "w").write(t.replace(old, """fmt = ' data-fmt="rounded"'"""))
PY
expect_leg "provenance" "(r88-f) unregistered data-fmt transform" "$D"

# R8.8 public-profile mutations over the committed publication records
# (the plain seed has none, so it publishes nothing).
D=$(seed pub-r88 pub-real)
expect ok "seeded tree with the committed records (public)" --profile public "$D"
# (r88-g) REQ-LB-001/002: the renderer withholds a record-pinned phase 2
# (the pre-R8.8 hard-coded public gate) — availability, derived from the
# records rather than the renderer's own gate, fails.
D=$(seed mut-r88g pub-real)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = '            ok = ok and ph in published\n'
assert t.count(old) == 1
open(p, "w").write(t.replace(
    old, '            ok = ok and ph in published and ph != "phase-2"\n'))
PY
expect_leg "availability" "(r88-g) record-pinned phase 2 withheld (public)" --profile public "$D"
# (r88-a, public) the 844f199d /phase-2/ absent tuple under a record
D=$(seed mut-r88a-pub pub-real)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = ('        "phase-2/": lambda: with_fragment(\n'
       '            phase2_page(bodies, pkts, commit, ulive["external"]),\n'
       '            external_panel(ulive["external"], public, "../", bodies,\n'
       '                           "phase-2")),\n')
assert t.count(old) == 1
open(p, "w").write(t.replace(old, ""))
PY
expect_leg "availability" "(r88-a, public) /phase-2/ absent tuple under its record" --profile public "$D"
# (r88-d, public) the §8.8 paraphrase on the published /phase-4/
D=$(seed mut-r88d-pub pub-real)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = """ESC(cl["statement_confirmatory"]["text"])),"""
assert t.count(old) == 1  # R8.10: the pair renders as blockquote.verbatim
open(p, "w").write(t.replace(old, """ESC("Confirmed on 37 held-out tasks.")),"""))
PY
expect_leg "provenance" "(r88-d, public) §8.8 paraphrase on the published page" --profile public "$D"

# R8.9 (REQ-LB-312/337/340; note 49 F14 (4), F19): unit fragments and
# the declared reference links.
# (r89-a) the external panel renders content while the unit is not live
D=$(seed mut-r89a units-off)  # R8.22b: not live in either landing state
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = '    if live:\n        inner = render_live()'
assert t.count(old) == 1
open(p, "w").write(t.replace(old, '    if True:\n        inner = render_live()'))
PY
expect_leg "availability" "(r89-a) unpublished external panel renders content" "$D"
D=$(seed mut-r89a-pub pub-units-off)
cp "$TMP/mut-r89a/scripts/site/hhsite/sitepages.py" "$D/scripts/site/hhsite/"
expect_leg "availability" "(r89-a, public) unpublished panel renders content" --profile public "$D"
# (r89-b) the absent fallback dropped from a live /phase-4/
D=$(seed mut-r89b)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = ('            phase4_page(bodies, pkts, commit, publications=publications),\n'
       '            external_panel(ulive["external"], public, "../", bodies,\n'
       '                           "phase-4")),')
assert t.count(old) == 1
open(p, "w").write(t.replace(old, '            phase4_page(bodies, pkts, commit, publications=publications),\n            ""),'))
PY
expect_leg "availability" "(r89-b) /phase-4/ without its external fragment" "$D"
# (r89-c) the external unit live (its input set bound to a declared id):
# with A2's label the tree is green; a live panel without it fails labels
D=$(seed ok-r89c)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = '"external": frozenset({"ext-hf-ref", "gap-extract", "gap-analysis"}),'
assert t.count(old) == 1
open(p, "w").write(t.replace(old, '"external": frozenset({"p2-fp"}),'))
PY
expect ok "(r89-c) external live with A2's label" "$D"
D=$(seed mut-r89c)
cp "$TMP/ok-r89c/scripts/site/hhsite/sitepages.py" "$D/scripts/site/hhsite/"
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = "% (ESC(pages.EXTERNAL_TITLE), ESC(EXTERNAL_LABEL), prefix,"
assert t.count(old) == 1
open(p, "w").write(t.replace(old, '% (ESC(pages.EXTERNAL_TITLE), "context", prefix,'))
PY
expect_leg "labels" "(r89-c) live external panel without A2's label" "$D"
# (r89-d) an undeclared dataset-host URL — hygiene (text) and
# no-third-party (anchor); (r89-e) a declared reference link passes
D=$(seed mut-r89d)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = """'<p class="prose"><a href="https://github.com/SteveVitali/'"""
assert t.count(old) == 1
open(p, "w").write(t.replace(old, """'<p class="small">https://huggingface.co/datasets/SteveVitali/other</p>'\n            """ + old))
PY
expect_leg "hygiene" "(r89-d) undeclared dataset-host URL in text" "$D"
D=$(seed mut-r89d2)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = """'<p class="prose"><a href="https://github.com/SteveVitali/'"""
assert t.count(old) == 1
open(p, "w").write(t.replace(old, """'<p class="small"><a href="https://huggingface.co/spaces/joelniklaus/harness-leaderboard-x">reference</a></p>'\n            """ + old))
PY
expect_leg "no-third-party" "(r89-d) undeclared dataset-host anchor" "$D"
D=$(seed ok-r89e pub-real)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = """'<p class="prose"><a href="https://github.com/SteveVitali/'"""
assert t.count(old) == 1
open(p, "w").write(t.replace(old, """'<p class="small"><a href="https://huggingface.co/spaces/joelniklaus/harness-leaderboard">reference link</a></p>'\n            """ + old))
PY
expect ok "(r89-e) declared reference link (internal)" "$D"
expect ok "(r89-e, public) declared reference link" --profile public "$D"
# (r89-f) REQ-LB-317: a dataset revision no record names fails hygiene;
# the revision the committed records pin passes
D=$(seed mut-r89f pub-real)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = """'<p class="prose"><a href="https://github.com/SteveVitali/'"""
assert t.count(old) == 1
open(p, "w").write(t.replace(old, """'<p class="small">dataset revision 0123456789abcdef0123456789abcdef01234567</p>'\n            """ + old))
PY
expect_leg "hygiene" "(r89-f) a dataset revision no record names" --profile public "$D"
D=$(seed ok-r89f pub-real)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = """'<p class="prose"><a href="https://github.com/SteveVitali/'"""
assert t.count(old) == 1
open(p, "w").write(t.replace(old, """'<p class="small">dataset revision 65d470e56cd30ea7903a3a1304e49a30ec673c4c</p>'\n            """ + old))
PY
expect ok "(r89-f) the record-pinned revision passes" --profile public "$D"
D=$(seed mut-r89f2 pub-real)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = """'<p class="prose"><a href="https://github.com/SteveVitali/'"""
assert t.count(old) == 1
open(p, "w").write(t.replace(old, """'<dl><dt>Dataset revision of the archive</dt><dd><code>0123456789abcdef0123456789abcdef01234567</code></dd></dl>'\n            """ + old))
PY
expect_leg "hygiene" "(r89-f2) an unnamed revision in markup" --profile public "$D"
# (r89-c2) the live /external/ page without A2's label fails labels
D=$(seed mut-r89c2)
cp "$TMP/ok-r89c/scripts/site/hhsite/sitepages.py" "$D/scripts/site/hhsite/"
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = "            % (ESC(pages.EXTERNAL_TITLE), ESC(EXTERNAL_LABEL),\n"
assert t.count(old) == 1
open(p, "w").write(t.replace(old, '            % (ESC(pages.EXTERNAL_TITLE), "context",\n'))
PY
# R8.22b: and every A2 label span the record supplies once the external
# record is a site input (the landed state) — the page then has none
python3 - "$D/scripts/site/hhsite/extpages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
for old, new in (
        ('    lbs = list(ref["labels"])\n',
         '    lbs = [lb for lb in ref["labels"]\n'
         '           if _txt(lb) != _txt(ref["label"])]\n'),
        ('    own = [lb for lb in lbs if _txt(lb) == _txt(ref["label"])][:1] \\\n'
         '        or [ref["label"]]\n', '    own = []\n'),
        ('% _span(ref["label"]) if lede', '% "" if lede'),
        ('(_span(ref["attribution"]), _span(ref["label"]),',
         '(_span(ref["attribution"]), "",')):
    assert t.count(old) == 1, old
    t = t.replace(old, new)
open(p, "w").write(t)
PY
expect_leg "labels" "(r89-c2) live /external/ page without A2's label" "$D"

# (d) a banned entry inserted — lexicon
D=$(seed mut-d)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = '<p class="ctas">%s</p></div>'  # R8.15: the home hero's CTA row
assert old in t
open(p, "w").write(t.replace(old, '<p class="ctas">outperform %s</p></div>', 1))
PY
expect_leg "lexicon" "(d) banned phrase inserted" "$D"

# (e) "statistically tied" — lexicon (site_banned)
D=$(seed mut-e)
mutate "$D/scripts/site/hhsite/sitepages.py" 's|records-in cross-check: |statistically tied records-in cross-check: |'
expect_leg "lexicon" "(e) 'statistically tied'" "$D"

# (f) "significant" outside the Holm form — conditional
D=$(seed mut-f)
mutate "$D/scripts/site/hhsite/sitepages.py" 's|"study report: |"a significant study report: |'
expect_leg "conditional" "(f) 'significant' outside Holm form" "$D"

# (g) a displayed value off by one unit — provenance
D=$(seed mut-g)
python3 - "$D/docs/results/site-data/phase1.json" <<'PY'
import json, sys
p = sys.argv[1]; d = json.loads(open(p).read())
d["body"]["tranche3"]["counts"]["agree"]["v"] += 1
open(p, "w").write(json.dumps(d) + "\n")
PY
expect_leg "provenance" "(g) displayed value off by one" "$D"

# (h) one packet byte altered — provenance
D=$(seed mut-h)
python3 - "$D/docs/build/reports/2026-11-05-parity-tranche-3.json" <<'PY'
import json, sys
p = sys.argv[1]; d = json.loads(open(p).read())
d["counts"]["n_pairs"] += 1
open(p, "w").write(json.dumps(d) + "\n")
PY
expect_leg "provenance" "(h) packet byte altered" "$D"

# (i) the not-outside-verified label removed — labels
D=$(seed mut-i)
python3 - "$D/scripts/site/hhsite/project.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = "not outside-verified"
assert old in t
open(p, "w").write(t.replace(old, "verified"))
PY
expect_leg "labels" "(i) not-outside-verified label removed" "$D"

# (j) an external script — no-third-party
D=$(seed mut-j)
python3 - "$D/scripts/site/hhsite/pages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = 'defer></script>"'
assert old in t
open(p, "w").write(t.replace(
    old, 'defer></script><script src=\\"https://cdn.example/x.js\\">'
         '</script>"', 1))
PY
expect_leg "no-third-party" "(j) external script" "$D"

# (k) a chart's data table deleted — a11y-static
D=$(seed mut-k)
python3 - "$D/scripts/site/hhsite/components.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = "chart, rows, table,"
assert old in t
open(p, "w").write(t.replace(old, 'chart, rows, "",', 1))
PY
expect_leg "a11y-static" "(k) data table deleted" "$D"

# (l) an SVG <title> removed — a11y-static
D=$(seed mut-l)
python3 - "$D/scripts/site/hhsite/components.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = "parts.append('</g><title>%s</title></svg>' % ESC(label or \"interval\"))"
assert old in t
open(p, "w").write(t.replace(old, "parts.append('</g></svg>')", 1))
PY
expect_leg "a11y-static" "(l) svg <title> removed" "$D"

# (m) a token below 4.5:1 — a11y-static
D=$(seed mut-m)
mutate "$D/scripts/site/assets/tokens.css" 's|  --ink-3: #5E6A73;|  --ink-3: #C4CDD4;|'
expect_leg "a11y-static" "(m) token below 4.5:1" "$D"

# (n) $0.00 for $/solve at 0 solves — labels (R6.21: seeded on
# the undefined-solve renderer — a dollar figure in $/solve context is
# the defect the labels leg names)
D=$(seed mut-n fp-fixture)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = '>undefined (0 solves)<'
assert old in t
open(p, "w").write(t.replace(old, '>$/solve $0.00<', 1))

PY
expect_leg "labels" '(n) dollar zero for $/solve at 0 solves' "$D"

# (o) a trajectory link while the index is private — no-third-party
# (R6.21: seeded inside the viewer block — the private index shows the
# sha256 and never a link)
D=$(seed mut-o fp-fixture)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = "'withheld{dataset_private} — no link while private</span>'"
assert old in t
open(p, "w").write(t.replace(
    old, "'withheld{dataset_private} <a href=\"https://huggingface.co/x\">trajectory</a></span>'", 1))
PY
expect_leg "no-third-party" "(o) trajectory link while private" "$D"

# (p) a colour-only stamp — a11y-static
D=$(seed mut-p)
python3 - "$D/scripts/site/hhsite/components.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = '        raise GuardError("stamp without its verbatim text is colour-only")'
assert old in t
t = t.replace(old, '        return  # fixture: colour-only stamps allowed', 1)
old2 = "'<svg class=\"glyph\" role=\"img\" aria-hidden=\"true\">'"
assert old2 in t
t = t.replace(old2, "''", 1)
open(p, "w").write(t)
PY
expect_leg "a11y-static" "(p) colour-only stamp" "$D"

# (q) hand-edited site-data — drift
D=$(seed mut-q)
python3 - "$D/docs/results/site-data/spend.json" <<'PY'
import json, sys
p = sys.argv[1]; d = json.loads(open(p).read())
d["body"]["inference_usd"]["v"] += 1
open(p, "w").write(json.dumps(d, indent=2) + "\n")
PY
expect_leg "drift" "(q) hand-edited site-data" "$D"

# (r) a digit in a skeleton — availability
D=$(seed mut-r)
python3 - "$D/scripts/site/hhsite/components.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = '        if _DIGIT_RE.search(body):'
assert old in t
t = t.replace(old, '        if False and _DIGIT_RE.search(body):', 1)
old2 = "body = \"\".join('<div class=\"bar %s\"></div>' % b for b in bars)"
assert old2 in t
t = t.replace(old2, old2 + " + '<div class=\"bar w-5\"></div>'", 1)
open(p, "w").write(t)
PY
expect_leg "availability" "(r) digit in a skeleton" "$D"

# (s) a fixture value in public — hygiene
D=$(seed mut-s)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = '<p class="ctas">%s</p></div>'  # R8.15: the home hero's CTA row
assert old in t
open(p, "w").write(t.replace(old, '<p class="ctas">fixture · %s</p></div>', 1))
PY
expect_leg "hygiene" "(s) fixture value in public" --profile public "$D"

# (t) a status token and a series token in one chart — a11y-static
D=$(seed mut-t)
mutate "$D/scripts/site/hhsite/components.py" 's|cls = "int-rule" if separated else "int-rule open"|cls = "int-rule st-verified series-3"|'
expect_leg "a11y-static" "(t) status + series token in one chart" "$D"

# (u) a local path in site-data — hygiene
D=$(seed mut-u)
python3 - "$D/docs/results/site-data/method.json" <<'PY'
import json, sys
p = sys.argv[1]; d = json.loads(open(p).read())
d["body"]["note"] = "/Users/example/scratch"
open(p, "w").write(json.dumps(d) + "\n")
PY
expect_leg "hygiene" "(u) local path in site-data" "$D"

# (v) "equivalent" outside the L2 verdict form — conditional
D=$(seed mut-v)
mutate "$D/scripts/site/hhsite/sitepages.py" 's|parity admission + directional-KL bound|equivalent parity admission|'
expect_leg "conditional" "(v) 'equivalent' outside L2 verdict form" "$D"

# --head ignores working-tree dirt; committed drift fails
D=$(seed head-dirty)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = '<p class="ctas">%s</p></div>'  # R8.15: the home hero's CTA row
assert old in t
open(p, "w").write(t.replace(old, '<p class="ctas">outperform %s</p></div>', 1))
PY
expect ok "--head ignores working-tree dirt" --head "$D"
expect_leg "lexicon" "working-tree mode sees the dirt" "$D"

# (w) a third-party logo mark without a recorded permission — logos
D=$(seed mut-w)
python3 - "$D/scripts/site/hhsite/sitepages.py" <<'PY'
import sys
p = sys.argv[1]; t = open(p).read()
old = '<p class="ctas">%s</p></div>'  # R8.15: the home hero's CTA row
assert old in t
open(p, "w").write(t.replace(old, '<p class="ctas"><img src="claude-logo.png" alt="vendor logo">%s</p></div>', 1))
PY
expect_leg "logos" "(w) third-party logo mark" "$D"

# usage / malformed input exits 2
out=$(bash "$CHK" --bogus "$D" 2>&1) && bad "usage: --bogus accepted" \
  || { [ $? -eq 2 ] && say "ok  usage exit 2" || bad "usage exit != 2: $out"; }

# publication fixtures (AC-9.6-1/2/6, AC-9.5-5): a record pinning phase 1
# publishes only phase 1; an input-set mismatch refuses; two records yield
# two changelog entries and a superseded /archive/<v>/.
pub_seed() {  # $1 = seed name, $2 = "one"|"two"|"bad"
  local d=$(seed "pub-$1")
  local sd="$d/docs/results/site-data"
  python3 - "$d" "$2" <<'PY'
import hashlib, json, sys
from pathlib import Path
d = Path(sys.argv[1]); kind = sys.argv[2]
cfg = json.loads((d / "scripts/site/config/inputs.json").read_text())
inputs = [{"path": i["path"],
           "sha256": hashlib.sha256((d / i["path"]).read_bytes()).hexdigest()}
          for i in cfg["inputs"] if i["phase"] == "phase-1"]
dig = "sha256:" + hashlib.sha256(json.dumps(
    inputs, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
rd = d / "docs/build/readouts"; rd.mkdir(parents=True, exist_ok=True)
(rd / "GATE-G22.md").write_text(
    "# GATE-G22 — phase-1 publication\nStatus: PASSED\n")
pub = d / "docs/results/publication"; pub.mkdir(parents=True, exist_ok=True)
rec = {
    "schema": "hh-site-publication/1",
    "phase": "phase-1",
    "pages": ["/", "/phase-1/"],
    "inputs": inputs, "inputs_digest": dig,
    "gate_row": "286_GATE-G22__pub-p1",
    "readout": "docs/build/readouts/GATE-G22.md",
    "labels": {"evidence_class": "recorded execution",
               "outside_verified": False},
    "dataset": {"visibility": "private", "revision": None,
                "secret_scan_ref": None,
                "contamination_scan_ref": None},
    "recorded_at": "2026-11-08",
}
if kind == "bad":
    rec["inputs"][0]["sha256"] = "0" * 64
    rec["inputs_digest"] = "sha256:" + hashlib.sha256(json.dumps(
        rec["inputs"], sort_keys=True,
        separators=(",", ":")).encode()).hexdigest()
(pub / "phase-1-2026-11-08.json").write_text(json.dumps(rec, indent=2))
if kind == "two":
    rec2 = dict(rec, recorded_at="2026-11-09",
                supersedes="docs/results/publication/phase-1-2026-11-08.json")
    (pub / "phase-1-2026-11-09.json").write_text(json.dumps(rec2, indent=2))
PY
  printf '%s' "$d"
}

D=$(pub_seed one one)
expect ok "public profile: phase-1 record publishes phase 1" --profile public "$D"

D=$(pub_seed bad bad)
expect fail "input-set mismatch refused" --profile public "$D"

D=$(pub_seed two two)
out=$(bash "$CHK" --profile public "$D" 2>&1) || bad "two records: check failed: $out"
site_dir=$(python3 - "$D" "$TMP" <<'PY'
import subprocess, sys, tempfile, os
d = sys.argv[1]
out = os.path.join(tempfile.mkdtemp(prefix="hh-pub-", dir=sys.argv[2]), "s")
r = subprocess.run(["python3", os.path.join(d, "scripts/site/build.py"),
                    "--out", out, "--profile", "public"],
                   cwd=d, capture_output=True, text=True)
print(out if r.returncode == 0 else "FAIL:" + r.stderr)
PY
)
if [ -f "$site_dir/archive/phase-1-2026-11-08/index.html" ] \
   && grep -q "superseded by" "$site_dir/archive/phase-1-2026-11-08/index.html" \
   && grep -q "phase-1-2026-11-08" "$site_dir/changelog/index.html" \
   && grep -q "phase-1-2026-11-09" "$site_dir/changelog/index.html"; then
  say "ok  two records → two changelog entries + superseded /archive/<v>/"
else
  bad "changelog/archive fixture wrong (site: $site_dir)"
fi

# R8.10 (REQ-LB-109/112, REQ-LB-101/102/105/106/111; note 47 F9 B2-M1…M12):
# the `sentences` leg and the `verbatim88` sub-check. Page mutations edit
# a caller-built tree (SITE_DIR), so only content legs see them.
plain_site() {  # $1 = seed dir, $2 = name → built tree path
  local s="$TMP/site-$2"
  python3 "$1/scripts/site/build.py" --out "$s" >/dev/null
  printf '%s' "$s"
}
pmut() {  # $1 = file, $2 = old, $3 = new (python literal replace, once);
  # an absent old text is recorded for the next case (R9.3: exit 3)
  local rc=0
  python3 - "$1" "$2" "$3" <<'PY' || rc=$?
import sys
p, old, new = sys.argv[1:4]
t = open(p).read()
if old not in t:
    sys.exit(3)
open(p, "w").write(t.replace(old, new, 1))
PY
  if [ "$rc" -eq 3 ]; then miss "$1" "$2"; return 0; fi
  return "$rc"
}
D=$(seed mut-b2)
S=$(plain_site "$D" clean)
expect ok "(b2) seeded tree, caller-built site" "$D" "$S"
# M1 — a numeral edited inside a plain sentence
S=$(plain_site "$D" m1)
pmut "$S/phase-2/index.html" 'data-pfmt="pct@0">62%' 'data-pfmt="pct@0">64%'
expect_leg "sentences" "(b2-m1) numeral edited in a plain sentence" "$D" "$S"
# M2 — two slot values swapped
S=$(plain_site "$D" m2)
pmut "$S/phase-2/index.html" '>62%</span> for Pi' '>@@%</span> for Pi'
pmut "$S/phase-2/index.html" '>60%</span> for Claude Code' '>62%</span> for Claude Code'
pmut "$S/phase-2/index.html" '>@@%</span> for Pi' '>60%</span> for Pi'
expect_leg "sentences" "(b2-m2) two slot values swapped" "$D" "$S"
# M3 — the separated branch stamped on P2 (no-promotion / branch fidelity)
S=$(plain_site "$D" m3)
SHA=$(python3 -c "import sys; sys.path.insert(0, '$D/scripts/site'); from hhsite import sentences as s; r = s.load('$D'); print(r.sha('cmp.headline.some_separated@1'))")
pmut "$S/phase-2/index.html" 'data-tpl="cmp.headline.none_separated@1" data-tpl-sha="' "data-tpl=\"cmp.headline.some_separated@1\" data-tpl-sha=\"$SHA\" data-was=\""
expect_leg "sentences" "(b2-m3) separated branch on P2" "$D" "$S"
# M5 — "$0.000" rendered for the unmetered Pi arm
S=$(plain_site "$D" m5)
pmut "$S/phase-2/index.html" 'model spend only; ' 'model spend only; $0.000 for '
expect_leg "sentences" "(b2-m5) \$0.000 for an unmetered arm" "$D" "$S"
# M6 — a level rendered on P2's level-less θ interval
S=$(plain_site "$D" m6)
pmut "$S/phase-2/index.html" 'data-pfmt="ivphrase">finite-manifest interval' 'data-pfmt="ivphrase">95% finite-manifest credible interval'
expect_leg "sentences" "(b2-m6) 95% level on P2 θ" "$D" "$S"
# M7 — the degenerate P2 Δ bound rendered as an interval
S=$(plain_site "$D" m7)
pmut "$S/phase-2/index.html" ' (no interval is recorded for these differences)' '; Pi +4 to +4 points (all-planned bound)'
expect_leg "sentences" "(b2-m7) degenerate Δ rendered as an interval" "$D" "$S"
# M12 — free generator text inside a plain region
S=$(plain_site "$D" m12)
pmut "$S/phase-3/index.html" '<div class="plain-region"><p class="plain"' '<div class="plain-region">In short, all good. <p class="plain"'
expect_leg "sentences" "(b2-m12) free text in a plain region" "$D" "$S"
# (d) coverage — a second headline in one result block
S=$(plain_site "$D" cov)
pmut "$S/phase-4/index.html" 'data-role="detail" data-tpl="p4c.exploration@1"' 'data-role="headline" data-tpl="p4c.exploration@1"'
expect_leg "sentences" "(b2-d) two headlines in one result block" "$D" "$S"
# M8 — the §8.8 exploratory statement paraphrased out of its blockquote
S=$(plain_site "$D" m8)
pmut "$S/phase-4/index.html" '<blockquote class="verbatim"' '<blockquote class="paraphrase"'
expect_leg "verbatim88" "(b2-m8) §8.8 statement no longer a verbatim blockquote" "$D" "$S"
# a plain slot's pointer retargeted (REQ-LB-103) — markup-exact compare
S=$(plain_site "$D" ptr)
pmut "$S/phase-2/index.html" 'data-slot="T" data-src="docs/build/reports/2026-11-20-fp-w4x-results-p2-fp-frozen.json#/tranche/tasks"' 'data-slot="T" data-src="docs/build/reports/2026-11-20-fp-w4x-results-p2-fp-frozen.json#/tranche/k"'
expect_leg "sentences" "(b2-ptr) plain slot pointer retargeted" "$D" "$S"
# a plain slot's data-sha altered — provenance resolves it
S=$(plain_site "$D" sha)
pmut "$S/phase-2/index.html" 'data-slot="k" data-src="docs/build/reports/2026-11-20-fp-w4x-results-p2-fp-frozen.json#/tranche/k" data-sha="1b0' 'data-slot="k" data-src="docs/build/reports/2026-11-20-fp-w4x-results-p2-fp-frozen.json#/tranche/k" data-sha="ff0'
expect_leg "provenance" "(b2-sha) plain slot data-sha altered" "$D" "$S"
# (f) the completion block cites the executed fold's §8.8 statement
S=$(plain_site "$D" adj)
pmut "$S/phase-4/index.html" 'class="verbatim" data-src="docs/build/reports/2026-11-28-fp-p4c-confirmation-completion.json#/claims/statement_confirmatory"' 'class="verbatim" data-src="docs/build/reports/2026-11-26-fp-p4c-confirmation.json#/claims/statement_confirmatory"'
expect_leg "sentences" "(b2-f) §8.8 pair of another block" "$D" "$S"
# (g) REQ-LA-004: a no-worse form on a non-plain visible string
S=$(plain_site "$D" surf)
pmut "$S/phase-2/index.html" '<h2>Integrity</h2>' '<h2>Integrity — as good as each other</h2>'
expect_leg "sentences" "(b2-g) REQ-LA-004 form on a page string" "$D" "$S"
# a data-slot outside a plain sentence never escapes the provenance compare
S=$(plain_site "$D" slot)
pmut "$S/phase-2/index.html" '<span class="num" data-src="' '<span class="num" data-slot="x" data-src="'
expect_leg "sentences" "(b2-slot) data-slot on a non-plain value" "$D" "$S"
# REQ-LB-134 — a block rendered over an input the config marks a fixture
D2=$(seed mut-b2-134)
S=$(plain_site "$D2" u134)
python3 - "$D2/scripts/site/config/inputs.json" <<'PY'
import json, sys
p = sys.argv[1]; c = json.load(open(p))
for i in c["inputs"]:
    if i["id"] == "p3-l1":
        i["fixture"] = True
open(p, "w").write(json.dumps(c, indent=2) + "\n")
PY
expect_leg "sentences" "(b2-134) plain block over a fixture/unpinned input" "$D2" "$S"
# M4 — "tie" inserted into a registry template fails the registry at load
D=$(seed mut-b2-m4)
pmut "$D/scripts/site/config/sentences.json" 'was withheld ({v}).' 'was a tie ({v}).'
S="$TMP/site-m4"; cp -R "$(plain_site "$(seed mut-b2-m4src)" m4src)" "$S"
expect_leg "sentences" "(b2-m4) plain_banned 'tie' in a template" "$D" "$S"
# R9.7 (contract 411 AC-3; ADR-0517): a template reading outside the
# pointer allowlist fails the registry at load (the M4 tree's caller-built
# site)
r97() {  # $1 = case, $2 = label, $3 = old, $4 = new
  local d; d=$(seed "mut-r97-$1")
  pmut "$d/scripts/site/config/sentences.json" "$3" "$4"
  expect_leg "sentences" "(r97-$1) $2" "$d" "$S"
}
r97 a "integrity@2 reads the W4x resolution block" \
  '"ptr": "fa#/coverage/flagged_passes"' '"ptr": "fa#/resolution"'
r97 b "integrity@2 reads flags[*].excerpts" \
  '"ptr": "fa#/coverage/flagged_passes"' '"ptr": "fa#/flags/0/excerpts"'
r97 c "integrity@2 reads a W4 review records[*] text" \
  '"ptr": "fr#/delegation"' '"ptr": "fr#/records/0/text"'
# R9.17 (contract 411a AC-3): the GAP-DX1 correction sentence
# without either post hoc label, or classed confirmatory
r97 d "the addendum's post hoc label dropped" \
  'a post hoc result{rs}' 'a result{rs}'
D=$(seed mut-r97-e)  # the label's text and its slot both dropped
pmut "$D/scripts/site/config/sentences.json" ' labelled \u201c{lbl}\u201d reads' ' reads'
pmut "$D/scripts/site/config/sentences.json" '"lbl": {"fmt": "txt", "ptr": "corr#/label_text"}, ' ''
expect_leg "sentences" "(r97-e) the correction's label_text dropped" "$D" "$S"
r97 f "the correction sentence classed confirmatory" \
  '"class": {"A": "A2", "E": "exploratory", "V": "recorded", "P": "hh"},
   "clauses": [{"A": "A2", "src": "add#/post_hoc_result/value"}]' \
  '"class": {"A": "A2", "E": "confirmatory", "V": "recorded", "P": "hh"},
   "clauses": [{"A": "A2", "src": "add#/post_hoc_result/value"}]'
r97 g "the addendum's post_hoc_basis binding dropped" \
  ', {"phrase": "post hoc", "ptr": "add#/post_hoc_basis"}' ''

# R8.11 (REQ-LB-118/120/122/125/128; note 47 F9 B2-M8…M11): the
# `labels-once` and `gloss` legs and the D-10 text-span provenance.
D=$(seed mut-b2-r811)
S=$(plain_site "$D" r811)
expect ok "(b2) R8.11 seeded tree, caller-built site" "$D" "$S"
# M9 — a disclosure entry duplicated
S=$(plain_site "$D" m9)
pmut "$S/phase-4/index.html" '<ul class="scope-list"><li>' '<ul class="scope-list"><li><span class="scope-entry" data-label-srcs="claims#/labels/results/0" data-xform="none" data-applies="page">finite-manifest scope</span></li><li>'
expect_leg "labels-once" "(b2-m9) disclosure entry duplicated" "$D" "$S"
# M10 — a label component dropped from the disclosure
S=$(plain_site "$D" m10)
python3 - "$S/phase-4/index.html" <<'PY'
import re, sys
p = sys.argv[1]; t = open(p).read()
new = re.sub(r'<li><span class="scope-entry" [^>]*>different serving setup</span>.*?</li>', "", t, count=1)
assert new != t
open(p, "w").write(new)
PY
expect_leg "labels-once" "(b2-m10) label component dropped" "$D" "$S"
# a paraphrased entry (its text is no form of its sources)
S=$(plain_site "$D" para)
pmut "$S/phase-2/index.html" 'data-applies="page">allowlisted agent network<' 'data-applies="page">allow-listed network only<'
expect_leg "labels-once" "(b2-para) disclosure entry paraphrased" "$D" "$S"
# REQ-LB-120 — a disposition stamp placed only inside the disclosure
S=$(plain_site "$D" stamp)
pmut "$S/phase-4/index.html" '<ul class="scope-list">' '<ul class="scope-list"><li><span class="stamp inconclusive" data-stamp="inconclusive"><span class="stamp-text">moved verdict</span></span></li>'
expect_leg "labels-once" "(b2-120) stamp only inside the disclosure" "$D" "$S"
# a results page without its disclosure (the plain banner instead)
S=$(plain_site "$D" nobox)
python3 - "$S/phase-3/index.html" <<'PY'
import re, sys
p = sys.argv[1]; t = open(p).read()
new = re.sub(r'<details class="scope".*?</details></details>', '<span class="micro">internal record; not outside-verified</span>', t, count=1, flags=re.S)
assert new != t
open(p, "w").write(new)
PY
expect_leg "labels-once" "(b2-once) results page without its disclosure" "$D" "$S"
# REQ-LB-122 — a D-10 head entry that is not the head of its data-src
S=$(plain_site "$D" xform)
pmut "$S/phase-4/index.html" 'data-xform="D-10:head" data-applies="p4-fp" data-src="docs/build/reports/2026-11-20-fp-w4x-results-p4-fp-frozen.json#/labels/hf_context"' 'data-xform="D-10:suffix" data-applies="p4-fp" data-src="docs/build/reports/2026-11-20-fp-w4x-results-p4-fp-frozen.json#/labels/hf_context"'
expect_leg "provenance" "(b2-xform) D-10 transform misnamed" "$D" "$S"
# M8 (provenance half) — a §8.8 statement paraphrased inside its blockquote
S=$(plain_site "$D" m8p)
python3 - "$S/phase-4/index.html" <<'PY'
import re, sys
p = sys.argv[1]; t = open(p).read()
new = re.sub(r'(<blockquote class="verbatim"[^>]*>)Not confirmed', r'\1Not quite confirmed', t, count=1)
assert new != t
open(p, "w").write(new)
PY
expect_leg "provenance" "(b2-m8p) §8.8 statement paraphrased in place" "$D" "$S"
# a token's aria-describedby target (the page term list) removed
S=$(plain_site "$D" terms)
python3 - "$S/phase-4/index.html" <<'PY'
import re, sys
p = sys.argv[1]; t = open(p).read()
new = re.sub(r'<dl class="terms">.*?</dl>', "", t, count=1, flags=re.S)
assert new != t
open(p, "w").write(new)
PY
expect_leg "gloss" "(b2-terms) aria-describedby without its term list" "$D" "$S"
# M11 — a title that is not the glossary short
S=$(plain_site "$D" m11t)
python3 - "$S/phase-4/index.html" <<'PY'
import re, sys
p = sys.argv[1]; t = open(p).read()
new = re.sub(r'(<a class="gloss" href="[^"]*" title=")[^"]*"', r'\1a looser gloss"', t, count=1)
assert new != t
open(p, "w").write(new)
PY
expect_leg "gloss" "(b2-m11) token title is not its glossary short" "$D" "$S"
# M11 — a rendered token with no glossary entry (the family match lost)
D2=$(seed mut-b2-m11)
pmut "$D2/scripts/glossary.json" '"match": "w4x_unmetered"' '"match": "w4x_metered"'
expect_leg "gloss" "(b2-m11) token without a glossary entry" "$D2"
# REQ-LB-126 — a glossary short over 200 characters, or with a bare G<n>
D2=$(seed mut-b2-126)
pmut "$D2/scripts/glossary.json" '"short": "ADR-: an architecture decision record."' '"short": "ADR-: a decision record, for example the one taken at G7."'
S="$TMP/site-126"; cp -R "$(plain_site "$(seed mut-b2-126src)" 126src)" "$S"
expect_leg "gloss" "(b2-126) glossary short with a bare G<n>" "$D2" "$S"

# validator: a record without a gate readout reference is rejected (AC-9.6-6)
D=$(pub_seed noreadout one)
python3 - "$D" <<'PY'
import json, sys
from pathlib import Path
d = Path(sys.argv[1])
f = d / "docs/results/publication/phase-1-2026-11-08.json"
rec = json.loads(f.read_text())
rec["readout"] = "docs/build/readouts/GATE-G99.md"
f.write_text(json.dumps(rec, indent=2))
PY
expect fail "record without gate readout rejected" --profile public "$D"

D=$(pub_seed badgate one)
python3 - "$D" <<'PY'
import json, sys
from pathlib import Path
d = Path(sys.argv[1])
f = d / "docs/results/publication/phase-1-2026-11-08.json"
rec = json.loads(f.read_text())
rec["gate_row"] = "GATE-G99"
f.write_text(json.dumps(rec, indent=2))
PY
expect fail "record naming wrong gate rejected" --profile public "$D"

# (r813-*) R8.13 (ADR-0466): a kit figure rendered onto /phase-2/ through
# the generator passes; each mutation breaks one kit rule → its named leg.
kit_seed() {  # $1 = name → seed dir with a kit figure on /phase-2/
  local d; d=$(seed "$1")
  python3 - "$d/scripts/site/hhsite/sitepages.py" <<'PY' || miss "$d/scripts/site/hhsite/sitepages.py" "kit_seed's /phase-2/ page-map call"
import sys
p = sys.argv[1]; t = open(p).read()
old = '            phase2_page(bodies, pkts, commit, ulive["external"]),\n'
assert t.count(old) == 1
t = t.replace(old, '            _r813_kit(phase2_page(bodies, pkts, commit, ulive["external"]), bodies),\n')
t += """

def _r813_kit(html, bodies):
    from .charts import envelope
    m = {"claude-code": "CC", "mini-swe-agent": "MS", "pi": "PI"}
    rows = [dict(mono=m[h["id"]], name=h["id"], kind="int-open", **{
        k: h["theta"][k] for k in ("point", "low", "high")})
            for h in json.loads(bodies["tfp.json"])["body"]["harnesses"]]
    fig = envelope.figure("fig-r813", "Resolve rate by harness", "kit",
                          {"axis": "rate", "rows": rows}, [("e", "rate")],
                          {"sha256": "kit", "href": None}, ["needle"])
    return html.replace("</main>", fig + "</main>", 1)
"""
open(p, "w").write(t)
PY
  printf '%s' "$d"
}
K=$(kit_seed r813-a)
expect ok "(r813-a) a kit figure on /phase-2/ passes every leg" "$K"
K=$(kit_seed r813-b)
pmut "$K/scripts/site/hhsite/charts/marks.py" '"" if name in NON_VALUE else prov_attrs(src),' '"",'
expect_leg "provenance" "(r813-b) chart marks without data-src" "$K"
K=$(kit_seed r813-c)
pmut "$K/scripts/site/hhsite/charts/kernel.py" 'sitekeys.PRESENTATIONS[key](obj), key' 'sitekeys.PRESENTATIONS[key](dict(obj, v=obj["v"] + 10000)), key'
expect_leg "provenance" "(r813-c) chart label off its packet value" "$K"
K=$(kit_seed r813-d)
pmut "$K/scripts/site/hhsite/charts/envelope.py" 'ESC(desc_text(rows))' 'ESC(desc_text(rows[1:]))'
expect_leg "provenance" "(r813-d) <desc> not the data-table sentence" "$K"
K=$(kit_seed r813-e)
pmut "$K/scripts/site/hhsite/charts/marks.py" "'<g class=\"m-%s\"%s>%s</g>'" "'<g style=\"opacity:1\" class=\"m-%s\"%s>%s</g>'"
expect_leg "no-third-party" "(r813-e) inline style in a chart (CSP)" "$K"
K=$(kit_seed r813-f)
pmut "$K/scripts/site/hhsite/charts/envelope.py" '%s" role="img" ' '%s" '
expect_leg "a11y-static" "(r813-f) chart without role=img" "$K"
K=$(kit_seed r813-g)
pmut "$K/scripts/site/hhsite/charts/marks.py" "'<g class=\"m-%s\"%s>%s</g>'" "'<g class=\"m-%s series-1\"%s>%s</g>'"
expect_leg "logos" "(r813-g) series token in a chart" "$K"

# (r814-*) R8.14 (REQ-LA-003, ADR-0467): a P2 Δ interval element on
# /phase-2/ without a registered source fails provenance — the degenerate
# all-planned bound, or diff_interval under a difference label.
delta_seed() {  # $1 = name, $2 = injected html → seed dir
  local d; d=$(seed "$1")
  python3 - "$d/scripts/site/hhsite/sitepages.py" "$2" <<'PY' || miss "$d/scripts/site/hhsite/sitepages.py" "delta_seed's /phase-2/ page-map call"
import sys
p, inj = sys.argv[1], sys.argv[2]
t = open(p).read()
old = '            phase2_page(bodies, pkts, commit, ulive["external"]),\n'
assert t.count(old) == 1
t = t.replace(old, '            phase2_page(bodies, pkts, commit, ulive["external"]).replace('
              "'</main>', %r + '</main>', 1),\n" % inj)
open(p, "w").write(t)
PY
  printf '%s' "$d"
}
P2F="docs/build/reports/2026-11-20-fp-w4x-results-p2-fp-frozen.json"
P2S="1b011728dc7954a4a104a19e7a504dccb57ee2f6c28466258b1273e8f54c4eb3"
K=$(delta_seed r814-a "<p>Δ vs mini-swe-agent <span class=\"num\" data-src=\"$P2F#/harnesses/pi/delta_vs_ref/interval/lo_ppm\" data-sha=\"$P2S\">4.0000%</span></p>")
expect_leg "provenance" "(r814-a) a degenerate P2 Δ interval on /phase-2/" "$K"
K=$(delta_seed r814-b "<p>difference interval <span class=\"num\" data-src=\"$P2F#/harnesses/pi/leader_group/diff_interval/lo_ppm\" data-sha=\"$P2S\">49.9415%</span></p>")
expect_leg "provenance" "(r814-b) diff_interval under a difference label" "$K"

# (r815-*) R8.15 (ADR-0468): home, IA, reader pages, metadata and
# disclosures — each mutation fails its named leg.
r815() {  # $1 = name, $2 = file under scripts/site, $3 = old, $4 = new
  local d; d=$(seed "$1")
  pmut "$d/scripts/site/$2" "$3" "$4"
  printf '%s' "$d"
}
# (r93-miss) R9.3 (DF-R8.21c-1): a mutation whose target text is absent
# fails its case by name — through pmut inside $(r815 …), through mutate
# (sed) and through pmut at top level — and check-site never runs on the
# unmutated tree (CHK points nowhere inside the self-test)
ST=$( (fails=0; CHK=/nonexistent/check-site.sh
  K=$(r815 r93-miss-a hhsite/meta.py 'R9.3 absent target' 'x')
  expect_leg "meta" "(r93-a) pmut in \$(r815)" "$K"
  mutate "$K/scripts/site/hhsite/meta.py" 's|R9.3 absent target|x|'
  expect_leg "meta" "(r93-b) mutate (sed)" "$K"
  pmut "$K/scripts/site/hhsite/meta.py" 'R9.3 absent target' 'x'
  hyg 1 "(r93-c) pmut at top level" "$K"
  pmut "$K/scripts/site/hhsite/meta.py" 'img = "%sassets/og.png" % origin' 'img = "assets/og.png"'
  [ ! -s "$MISS" ] || bad "(r93-d) a present target recorded as absent"
  echo "fails=$fails") 2>&1) || true
for lab in '(r93-a) pmut in $(r815)' '(r93-b) mutate (sed)' '(r93-c) pmut at top level'; do
  grep -qF "FAIL — $lab: mutation target absent — " <<<"$ST" \
    && say "ok  $lab: an absent target fails the case by name" \
    || bad "$lab: an absent target was not named: $ST"
done
grep -qx "fails=3" <<<"$ST" && ! grep -q "nonexistent" <<<"$ST" \
  && say "ok  (r93) three absent targets, three named failures; check-site never ran" \
  || bad "(r93) self-test: $ST"
# (r93-e/f) R9.3 (REQ-LB-207/223, RI-12): chart (a)'s HF sub-rows on
# /phase-2/ and home card 1's mini carry A2's fixed label; a legend
# without it fails the labels leg
K=$(r815 r93-e hhsite/phasefigs.py 'ext = [("ext-pt", Markup(_txt(x["reference"]["label"]))), "ext-int"]' 'ext = [("ext-pt", "external point"), "ext-int"]')
expect_leg "labels" "(r93-e) chart (a)'s HF sub-rows without A2's label" "$K"
K=$(r815 r93-f hhsite/sitepages.py 'phasefigs.rates_p2_keys(spec, x, ("needle", "int-open")),' '["needle", "int-open", "ext-pt", "ext-int"],')
expect_leg "labels" "(r93-f) home card 1's HF markers without A2's label" "$K"
K=$(r815 r815-a hhsite/meta.py 'img = "%sassets/og.png" % origin' 'img = "assets/og.png"')
expect_leg "meta" "(r815-a) a relative og:image" "$K"
K=$(r815 r815-b hhsite/meta.py '% esc(desc),' '% esc(desc + " 58%"),')
expect_leg "meta" "(r815-b) a result numeral in a meta description" "$K"
K=$(r815 r815-c hhsite/meta.py 'return rel != NOT_FOUND and ' 'return True or ')
expect_leg "meta" "(r815-c) trial pages in the sitemap" "$K"
K=$(r815 r815-d hhsite/sitepages.py 'calib=calib, noindex=True, base=base)' 'calib=calib, noindex=True)')
expect_leg "meta" "(r815-d) /404.html with relative links" "$K"
K=$(r815 r815-e hhsite/meta.py '<link rel="canonical" href="%s">' '<link rel="canonical" href="https://example.org/%s">')
expect_leg "no-third-party" "(r815-e) a canonical outside the declared origin" "$K"
K=$(r815 r815-f hhsite/reader.py '<p class="prose">Each value on ' '<p class="prose">Every call receipted. Each value on ')
expect_leg "lexicon" "(r815-f) 'every call receipted' on a page" "$K"
K=$(r815 r815-g hhsite/reader.py 'these pages is rendered from a committed' 'these pages replicated from a committed')
expect_leg "lexicon" "(r815-g) a replicat* form on a page" "$K"
# R8.21 (REQ-LE-007): an unscoped dataset-sanitization claim on a page
K=$(r815 r821-a hhsite/reader.py '<p class="prose">Each value on ' '<p class="prose">The archive is a sanitized dataset. Each value on ')
expect_leg "lexicon" "(r821-a) 'sanitized dataset' on a page (REQ-LE-007)" "$K"
K=$(r815 r815-h hhsite/pages.py '(EXTERNAL_TITLE, "external/"), ("Method", "method/"),' '("HF board", "external/"), ("Method", "method/"),')
expect_leg "labels" "(r815-h) a nav label naming the HF board" "$K"
K=$(r815 r815-i hhsite/reader.py 'q["disclosure"], sha),' 'q["disclosure"].replace("support", "endorse"), sha),')
expect_leg "disclosures" "(r815-i) Anthropic's statement paraphrased" "$K"
K=$(r815 r815-j hhsite/reader.py '    for i, t in enumerate(doc["terms"]):' '    for i, t in list(enumerate(doc["terms"]))[1:]:')
expect_leg "disclosures" "(r815-j) a terms-record entry missing from About" "$K"
K=$(r815 r815-k hhsite/reader.py "'%s</p>' % ESC(copy" "'%s<img alt=\"Anthropic logo\" src=\"logo.png\"></p>' % ESC(copy")
expect_leg "logos" "(r815-k) a vendor logo on About" "$K"
K=$(r815 r815-l hhsite/sitepages.py 'ESC(card["block"]), ESC(card["link"]), receipt))' 'ESC(card["block"]) + "x", ESC(card["link"]), receipt))')
expect_leg "sentences" "(r815-l) a findings card not linking its result block" "$K"
K=$(r815 r815-m hhsite/sitepages.py 's.role, ESC(s.tpl), s.sha, s.html, mini,' 's.role, ESC(s.tpl), s.sha, s.html.replace("separated", "split"), mini,')
expect_leg "sentences" "(r815-m) a findings sentence off its registered render" "$K"
# R8.21c (ADR-0476): the specimen region no longer excuses a fixture
K=$(r815 r815-n hhsite/reader.py '% (SPECIMEN_PHASE, ESC(PUBLISHED_LABEL), body),' '% (SPECIMEN_PHASE, ESC(PUBLISHED_LABEL), body + cite(SPECIMEN_REL, "/schema", "hh-chart-fixture/1")),')
expect_leg "provenance" "(r815-n) a fixture cited inside the specimen region" "$K"
K=$(r815 r815-o hhsite/sitepages.py '        second if hist else "",' '        "",')
pmut "$K/scripts/site/hhsite/sitepages.py" '        "" if hist else second,' '        second,'
expect_leg "a11y-static" "(r815-o) /phase-4/ History before the first pass" "$K"
K=$(r815 r815-p hhsite/sitepages.py 'tokens, lines=(og_tagline(), ' 'tokens, lines=(og_tagline()[:1], ')
expect_leg "meta" "(r815-p) og.png not the raster regeneration" "$K"
K=$(r815 r815-q hhsite/scope.py '% (" · ".join(_entry(e) for e in head), len(rest),' '% (" · ".join(_entry(e) for e in head), len(rest) + 1,')
expect_leg "labels-once" "(r815-q) a disclosure count off its entries" "$K"
K=$(seed r815-r)
pmut "$K/scripts/site/assets/site.css" 'flex-wrap: nowrap; overflow-x: auto; white-space: nowrap; margin-left: 0;' 'margin-left: 0;'
expect_leg "a11y-static" "(r815-r) the ≤ 600 px nav wraps" "$K"
K=$(r815 r815-s hhsite/sitepages.py '        if path.startswith("phase-") and "/trial/" not in path:' '        if False:')
expect_leg "a11y-static" "(r815-s) phase pages without the strip" "$K"
K=$(seed r815-t pub-real)  # the committed records: the kicker cites a head
pmut "$K/scripts/site/hhsite/reader.py" 'cite(rel, "/gate_row", doc["gate_row"], sha),' 'ESC(doc["gate_row"]),'
expect_leg "provenance" "(r815-t) a phase kicker's gate not cited to its record" "$K"
K=$(r815 r815-u hhsite/sitepages.py '% (ESC(cp["about"]["intro"]), reader.claude_code_section(terms),' '% (ESC(cp["about"]["intro"]), "",')
expect_leg "disclosures" "(r815-u) About without its Claude Code disclosure" "$K"
K=$(r815 r815-v hhsite/sitepages.py "body = ['<div class=\"hero\"><p class=\"eyebrow\">" "body = ['<div class=\"hero\" style=\"color:red\"><p class=\"eyebrow\">")
expect_leg "no-third-party" "(r815-v) an inline style attribute" "$K"
K=$(r815 r815-w hhsite/reader.py "'<h2 id=\"typed-absences\">Typed absences</h2>" "'<script type=\"module\">void 0</script><h2 id=\"typed-absences\">Typed absences</h2>")
expect_leg "no-third-party" "(r815-w) an unhashed inline script" "$K"

# (r815-x/y) the retired fixture specimen never reaches public
# (REQ-XF-142; R8.21c, ADR-0476): the public scan refuses its label;
# its names and values without the label, the leak check fails hygiene
K=$(r815 r815-x hhsite/reader.py '% (SPECIMEN_PHASE, ESC(PUBLISHED_LABEL), body),' '% (SPECIMEN_PHASE, ESC(SPECIMEN_LABEL), body),')
expect_leg "hygiene" "(r815-x) the fixture specimen's label in a public build" --profile public "$K"
K=$(r815 r815-y hhsite/reader.py '"unpublished": ("not_yet_available", "the figure this section annotates "' '"unpublished": ("not_yet_available", "specimen arm A, not separated: 51% (39% to 63%); the figure this section annotates "')
expect_leg "hygiene" "(r815-y) fixture names and values, unlabelled, in a public build" --profile public "$K"
# (r821c-a/b/c) R8.21c (REQ-LB-238 as amended, ADR-0476): the specimen's
# numerals are cited spans; it draws only a phase live in this profile,
# and in public always draws a published one
D=$(seed mut-r821c-a pub-real)
pmut "$D/scripts/site/hhsite/reader.py" '"needle": "the tick on the row of %s.",' '"needle": "the tick at 58 on the row of %s.",'
expect_leg "provenance" "(r821c-a) an uncited numeral in a specimen callout (public)" --profile public "$D"
K=$(r815 r821c-b hhsite/sitepages.py '    if not live or head is None:  # internal: a live phase, no record' '    if False:')
expect_leg "availability" "(r821c-b) a specimen drawn from an unpublished phase" --profile public "$K"
D=$(seed mut-r821c-c pub-real)
pmut "$D/scripts/site/hhsite/sitepages.py" 'specimen_html(bodies, pkts, commit, fp_live,' 'specimen_html(bodies, pkts, commit, False,'
expect_leg "availability" "(r821c-c) a published phase 2 with no specimen figure (public)" --profile public "$D"

# (r815-z…ad) the second review's guards
K=$(seed r815-z pub-real)
pmut "$K/scripts/site/hhsite/sitepages.py" 'lastmod[path] = str(heads[unit][1].get("recorded_at"))[:10]' 'pass'
expect_leg "meta" "(r815-z) a live phase page without lastmod" "$K"
K=$(seed r815-aa pub-real)
pmut "$K/scripts/site/hhsite/sitepages.py" 'noindex="/trial/" in path or
                       path in P2_FIXTURE_PATHS)' 'noindex="/trial/" in path)'
expect_leg "meta" "(r815-aa) internal-only pages in the public sitemap" --profile public "$K"
K=$(r815 r815-ab hhsite/reader.py 'cite(TERMS_REL, "/disclaimer", doc["disclaimer"], sha),' 'cite(TERMS_REL, "/terms", "a statement", sha),')
expect_leg "provenance" "(r815-ab) a span citing a list member" "$K"
K=$(seed r815-ac pub-real)
pmut "$K/scripts/site/hhsite/sitepages.py" 'disp[path.rstrip("/")])' 're.sub("<span data-src=[^>]*>", "<span>", disp[path.rstrip("/")]))'
expect_leg "a11y-static" "(r815-ac) an uncited page-head stamp" "$K"
K=$(r815 r815-ad hhsite/reader.py 'j, last = list(enumerate(t["retrievals"]))[-1]  # the latest read
        rows' 'j, last = 0, t["retrievals"][0]
        rows')
expect_leg "disclosures" "(r815-ad) a stale terms retrieval" "$K"
K=$(r815 r815-ae hhsite/reader.py '"no_claude_account", "black_box_arm_only")) else "")' '"black_box_arm_only",)) else "")')
pmut "$K/crates/hh-runner/tests/fixtures/r6_22/claude-code.json" '"no_claude_account": true' '"no_claude_account": false'
expect_leg "disclosures" "(r815-ae) 'no Claude account' without the attestation" "$K"

# (r816-a…c) R8.16 (ADR-0470): the HF-comparison language on a page
K=$(r815 r816-a hhsite/reader.py '<p class="prose">Each value on ' '<p class="prose">The 900 s verifier cap did it. Each value on ')
expect_leg "lexicon" "(r816-a) the verifier-cap cause on a page (REQ-LA-209)" "$K"
K=$(r815 r816-b hhsite/reader.py '<p class="prose">Each value on ' '<p class="prose">Slow serving did it. Each value on ')
expect_leg "lexicon" "(r816-b) slow serving as a cause (REQ-LA-212)" "$K"
K=$(r815 r816-c hhsite/reader.py '<p class="prose">Each value on ' '<p class="prose">The result diverges from the HF board. Each value on ')
expect_leg "lexicon" "(r816-c) 'diverges' without an interval (REQ-LA-107)" "$K"

# R8.22b: the /external/ absent tuple renders only while the unit is not
# live — units-off holds that before and after the landing commit
K=$(seed r816-d units-off)
pmut "$K/scripts/site/hhsite/pages.py" '("not_yet_available", "hh-external-reference/1", "GATE-G43"), "external"),' '("not_yet_available", "hh-external-reference/1; P4-C sits below HF", "GATE-G43"), "external"),'
expect_leg "labels" "(r816-d) a P4-C to HF statement without no-network (REQ-LA-208)" "$K"

# (r822b-*) R8.22b (ADR-0481): the publication units live — external and
# spend declared, their LP1 drafts as records — are green in both profiles
# (REQ-LB-209 as written, REQ-LB-002/312, REQ-LB-244, REQ-XF-142); each
# finding's fix, removed, fails its leg
D=$(seed ok-r822b units)
expect ok "(r822b) external and spend live with their records" "$D"
expect ok "(r822b, public) external and spend live; /spend/ keeps phase-1's typed absence" --profile public "$D"
K=$(seed r822b-a units)
pmut "$K/scripts/site/hhsite/extpages.py" '    order = [*board, *own,' '    order = [*own, *board,'
expect_leg "labels" "(r822b-a) the HF board line not followed by A2's label" "$K"
K=$(seed r822b-b units)
pmut "$K/scripts/site/hhsite/extpages.py" '_span(ref["attribution"]), _span(ref["label"]),' '_span(ref["attribution"]), "",'
expect_leg "labels" "(r822b-b, public) the HF attribution without A2's label after it" --profile public "$K"
K=$(seed r822b-c units)
python3 - "$K/docs/results/site-data/external.json" <<'PY'
import json, sys
p = sys.argv[1]; d = json.loads(open(p).read())
lab = d["body"]["reference"]["label"]["text"]
def drop(o):  # every leaf equal to A2's label, wherever the document has it
    if isinstance(o, dict):
        return {k: drop(v) for k, v in o.items()}
    if isinstance(o, list):
        return [drop(v) for v in o]
    return "context" if o == lab else o
open(p, "w").write(json.dumps(drop(d)))
PY
expect_leg "labels" "(r822b-c) site-data showing HF figures without A2's label" "$K"
K=$(r815 r822b-d hhsite/sitepages.py "'<p class=\"prose\"><a href=\"https://github.com/SteveVitali/'" "'<p class=\"small\">HF Harness Leaderboard v0.1.12 (2026-11-28) figures</p>'
            '<p class=\"prose\"><a href=\"https://github.com/SteveVitali/'")
expect_leg "labels" "(r822b-d) a version-dotted HF board string without the label" "$K"
K=$(r815 ok-r822b-d hhsite/sitepages.py "'<p class=\"prose\"><a href=\"https://github.com/SteveVitali/'" "'<p class=\"small\">HF Harness Leaderboard v0.1.12 (2026-11-28) figures, an external prior</p>'
            '<p class=\"prose\"><a href=\"https://github.com/SteveVitali/'")
expect ok "(r822b-d) the label after a version dot still follows its board string" "$K"
K=$(seed r822b-e units)
pmut "$K/scripts/site/hhsite/sitepages.py" 'spend_rollup_fragment(ulive["spend"], public,' 'spend_rollup_fragment(False, public,'
expect_leg "availability" "(r822b-e) a live spend fragment rendering absent" "$K"
expect_leg "availability" "(r822b-e, public) a live spend fragment rendering absent" --profile public "$K"
K=$(seed r822b-f units)
pmut "$K/scripts/site/hhsite/sitepages.py" 'if pg != "/" and ("/" + path).startswith(pg)' 'if pg not in ("/", "/spend/") and ("/" + path).startswith(pg)'
expect_leg "meta" "(r822b-f) live spend/ without its head's lastmod" "$K"
expect_leg "meta" "(r822b-f, public) live spend/ without its head's lastmod" --profile public "$K"
K=$(seed r822b-g pub-units-off)
pmut "$K/scripts/site/hhsite/sitepages.py" '    for rel, doc in publications:  # a record' '    lastmod["spend/"] = "2026-12-07"
    for rel, doc in publications:  # a record'
expect_leg "meta" "(r822b-g) spend/ with a lastmod while spend is not live" "$K"
expect_leg "meta" "(r822b-g, public) spend/ with a lastmod while spend is not live" --profile public "$K"
K=$(seed r822b-h units)
pmut "$K/scripts/site/fixtures/specimen.json" '"point": {"v": 820000,' '"point": {"v": 840000,'
expect_leg "hygiene" "(r822b-h, public) a retired-specimen value equal to a live external value" --profile public "$K"

# R8.31a (ADR-0489; REQ-LA-001): each numeral the claims trace reads as
# generated is recomputed — the built public site passes, and changing one
# displayed value in a copy fails provenance (leg 6 or the chart audit)
# naming that page; at most seven cases per run (the leg prints eight)
R831A=$(python3 - "$ROOT" "$CHK" "$TMP/r831a" <<'PY'
import re, shutil, subprocess, sys
from pathlib import Path
root, chk, base = sys.argv[1], sys.argv[2], Path(sys.argv[3])
subprocess.run([sys.executable, root + "/scripts/site/build.py", "--out",
                str(base / "site"), "--profile", "public"], check=True,
               capture_output=True)
P1, TK, SP = "phase-1/index.html", "phase-1/tasks/index.html", "spend/index.html"
P2, P2T, P4 = "phase-2/fp/index.html", "phase-2/fp/tasks/index.html", "phase-4/index.html"
AR = "archive/phase-2-2026-%s/index.html"
XC, ES = "p1-surface-xcheck.json#/bases/", "p1-estimators.json#/"
T3, RP = "parity-tranche-3.json#/", "phase1-execution-surface-replay.md#/bounds/"
FP2 = "p2-fp-frozen.json#/harnesses/%s/cost/per_trial/interval/reason"
FP4 = "p4-fp-frozen.json#/harnesses/%s"
TICKS = r"fig-spend.*axis ticks"
# One case per numeral the run ledger's disposition table binds by G (its
# row numbers): (rows, page, anchor, nth anchor, old, new). The first
# `old` after the nth `anchor` (a data-src pointer, or a figure id)
# changes. Where one cited span now carries several base numerals, the
# rows share its case.
CASES = [
 ("59", AR % "11-19", "#/gate_row", 0, "ruling 3", "ruling 4"),
 ("60", AR % "11-20", "#/gate_row", 0, "ruling 3", "ruling 4"),
 ("61", AR % "11-20-flip", "#/gate_row", 0, "ruling 3", "ruling 4"),
 ("62", "external/index.html", 'id="fig-gap-p2-10', 0, ">95%<", ">90%<"),
 ("63", "external/index.html", 'id="fig-gap-p4-c-37', 0, ">95%<", ">90%<"),
 ("64", P1, T3 + "endpoint", 0, "N=30", "N=31"),
 ("66,68", P1, ES + "descriptive_bounds/0/bounds/0/plus", 0, "— 0–", "— 1–"),
 ("67,69", P1, ES + "descriptive_bounds/0/bounds/0/plus", 0, "12%<", "13%<"),
 ("70", P1, T3 + "counts/n_pairs", 0, ">30<", ">31<"),
 ("71,72", P1, RP + "1", 0, "(R=1)", "(R=2)"),
 ("73", P1, ES + "descriptive_bounds/0/bounds/0/eta_ppm", 0, ">2.5000%<", ">2.6000%<"),
 ("74", P1, T3 + "counts/n_pairs", 1, ">30<", ">29<"),
 ("75", P1, XC + "A/tasks", 0, ">16<", ">17<"),
 ("76", P1, XC + "B/tasks", 0, ">30<", ">33<"),
 ("77", P1, XC + "C/records", 0, ">300<", ">301<"),
 ("78,79,80", P1, XC + "A/rule", 0, "attempt 1", "attempt 2"),
 ("81", P1, ES + "floors/2", 0, "25000 ppm", "25001 ppm"),
 ("82", P1, ES + "floors/2", 0, "12500 ppm", "12501 ppm"),
 ("83", P1, ES + "floors/1", 0, "R = 1", "R = 2"),
 ("84", P1, ES + "parity_admission/2/rung", 0, "T = 30", "T = 31"),
 ("85", P1, ES + "descriptive_bounds/0/label", 0, "N=30", "N=32"),
 ("86", P1, ES + "descriptive_bounds/0/bounds/0/eta_ppm", 1, ">2.5000%<", ">2.7000%<"),
 ("87", P1, ES + "descriptive_bounds/0/bounds/1/eta_ppm", 0, ">1.2500%<", ">1.3500%<"),
 ("88", P1, ES + "descriptive_bounds/1/label", 0, "4 build", "5 build"),
 ("89", P1, ES + "descriptive_bounds/1/bounds/0/eta_ppm", 0, ">2.5000%<", ">2.8000%<"),
 ("90", P1, ES + "descriptive_bounds/1/bounds/1/eta_ppm", 0, ">1.2500%<", ">1.4500%<"),
 ("91", P1, ES + "descriptive_bounds/2/label", 0, "N=16", "N=15"),
 ("92", P1, ES + "descriptive_bounds/2/bounds/0/eta_ppm", 0, ">2.5000%<", ">2.9000%<"),
 ("93", P1, ES + "descriptive_bounds/2/bounds/1/eta_ppm", 0, ">1.2500%<", ">1.5500%<"),
 ("94", P1, ES + "descriptive_bounds/3/label", 0, "the 26", "the 27"),
 ("95", P1, ES + "descriptive_bounds/3/bounds/0/eta_ppm", 0, ">2.5000%<", ">3.0000%<"),
 ("96", P1, ES + "descriptive_bounds/3/bounds/1/eta_ppm", 0, ">1.2500%<", ">1.6500%<"),
 ("97", P1, RP + "6", 0, "is 0 by", "is 1 by"),
 ("98", P1, "counts/receipt_resolved", 0, ">20<", ">21<"),
 ("99", P1, "counts/receipt_unresolved", 0, ">10<", ">11<"),
 ("100", P1, "counts/inconclusive", 0, ">0<", ">2<"),
 ("101", P1, "counts/failed", 0, ">0<", ">3<"),
 ("102", TK, XC + "A/tasks", 0, ">16<", ">18<"),
 ("103", TK, T3 + "counts/n_pairs", 0, ">30<", ">34<"),
 ("105", TK, T3 + "counts/n_pairs", 1, ">30<", ">32<"),
 ("107", TK, T3 + "counts/n_pairs", 2, ">30<", ">35<"),
 ("108", TK, RP + "1", 0, "(R=1)", "(R=3)"),
 ("109", TK, XC + "A/tasks", 1, ">16<", ">19<"),
 ("110", TK, XC + "B/tasks", 0, ">30<", ">36<"),
 ("141", P2, FP2 % "claude-code", 0, "over 50", "over 51"),
 ("142", P2, FP2 % "mini-swe-agent", 0, "over 50", "over 51"),
 ("143", P2, FP2 % "pi", 0, "over 50", "over 51"),
 ("144", P2T, FP2 % "claude-code", 0, "over 50", "over 51"),
 ("145", P2T, FP2 % "mini-swe-agent", 0, "over 50", "over 51"),
 ("146", P2T, FP2 % "pi", 0, "over 50", "over 51"),
 ("147", P4, "", 0, "carries 5 unresolved", "carries 6 unresolved"),
 ("148", P4, "", 1, "carries 5 unresolved", "carries 6 unresolved"),
 ("149", P4, FP4 % "hh_native/cost/per_trial", 0, "over 50", "over 51"),
 ("150", P4, "", 0, "carries 1 unresolved", "carries 2 unresolved"),
 ("151", P4, "", 1, "carries 1 unresolved", "carries 2 unresolved"),
 ("152", P4, "", 0, "u=1<", "u=2<"),
 ("153", SP, T3 + "cost_usd", 0, ">$0.000<", ">$1.000<"),
 ("156", SP, "s4-30slot-repairs.json#/costs/usd", 0, ">$0.000<", ">$2.000<"),
 ("154", SP, "", 0, ">$0.010<", ">$0.020<"),
 ("155", SP, "", 0, ">$1.00<", ">$2.00<"),
 ("159", SP, "", 0, ">0.47<", ">0.48<"),
]
def run(site):
    r = subprocess.run(["bash", chk, "--profile", "public", root, str(site)],
                       capture_output=True, text=True)
    return r.returncode, [l for l in r.stderr.splitlines() + r.stdout.splitlines()
                          if l.startswith("check-site: FAIL [provenance]")]
rc, _ = run(base / "site")
print("%s r831a clean public build → rc %d" % ("ok " if rc == 0 else "BAD", rc))
plan = []  # (case, position, the FAIL-line key)
for c in CASES:
    rows, page, anchor, nth, old, new = c
    t = (base / "site" / page).read_text()
    i, j = -1, 0
    for _ in range(nth + 1):  # the nth anchor (or the nth `old` alone)
        i = t.find(anchor or old, i + 1)
    j = t.find(old, i) if i >= 0 else -1
    if j < 0:
        print("BAD r831a row %s: %r after anchor %r (%d) not in %s"
              % (rows, old, anchor, nth, page)); continue
    if "$0.0" in old and not anchor or "$1.00" in old:
        key = TICKS
    elif old == ">0.47<":
        key = re.escape(page) + r": displayed '0\.48' is not D-6"
    else:  # the leg names the cited source of the span holding `old`
        k = t.rfind(' data-src="', 0, j)
        key = re.escape(page) + r": .*\(%s\)" % re.escape(
            t[k + 11:t.index('"', k + 11)])
    plan.append((c, j, key))
groups = []  # ≤ 7 per run (the leg prints eight), one case per key
for c, j, key in plan:
    g = next((g for g in groups if len(g) < 7
              and all(k != key for _c, _j, k in g)), None)
    if g is None:
        g = []; groups.append(g)
    g.append((c, j, key))
for n, g in enumerate(groups):
    site = base / ("m%d" % n)
    shutil.copytree(base / "site", site)
    for c, j, key in sorted(g, key=lambda x: -x[1]):  # last first
        f = site / c[1]; t = f.read_text()
        f.write_text(t[:j] + c[5] + t[j + len(c[4]):])
    rc, lines = run(site)
    for (rows, page, _a, _n, old, new), _j, key in g:
        hit = [l for l in lines if re.search(key, l)]
        print("%s r831a (disposition row %s) %s: %r → %r → provenance%s" % (
            "ok " if rc and hit else "BAD", rows, page, old, new,
            "" if hit else " line absent (rc %d): %r" % (rc, lines)))
    shutil.rmtree(site)
PY
)
while IFS= read -r line; do
  case "$line" in
    "ok "*) say "${line#ok }" ;;
    *) bad "$line" ;;
  esac
done <<<"$R831A"

# (r831b-*) R8.31b (ADR-0490): the Phase 2 caveat pin and the home's
# spend total — each mutation of a caller-built home fails its named leg
D=$(seed r831b)
S=$(plain_site "$D" r831b-clean)
expect ok "(r831b) seeded tree, caller-built site" "$D" "$S"
CAV="the test separated none, which does not show that they perform alike"
S=$(plain_site "$D" r831b-a)
pmut "$S/index.html" "<h3>Three harnesses on one model: $CAV</h3>" "<h3>Three harnesses on one model: the test separated none</h3>"
expect_leg "sentences" "(r831b-a) the home's Phase 2 card title without the caveat" "$D" "$S"
S=$(plain_site "$D" r831b-b)
# R8.37a (RI-06): the total the built home displays, read from the page —
# it moves with each spend summary ($129.66 before LP2, $137.08 after) —
# then edited down by $10.00: the pin moves only with its mutation
TOT=$(python3 - "$S/index.html" <<'PY'
import re, sys
p = re.findall(r'<p class="prose spend-total".*?</p>', open(sys.argv[1]).read(),
               re.S)
assert len(p) == 1, p
m = re.findall(r'data-pfmt="usd">\$(\d+)\.(\d\d)</span>', p[0])
assert m, p[0][:200]
d, c = m[0]
print("%s.%s %d.%s" % (d, c, int(d) - 10, c))
PY
)
pmut "$S/index.html" "data-pfmt=\"usd\">\$${TOT% *}</span>" "data-pfmt=\"usd\">\$${TOT#* }</span>"
expect_leg "sentences" "(r831b-b) the home's spend total edited (\$${TOT% *} → \$${TOT#* })" "$D" "$S"
S=$(plain_site "$D" r831b-c)
pmut "$S/index.html" 'Compute is a rate-card estimate, and ' 'Compute is estimated, and '
expect_leg "sentences" "(r831b-c) the home's spend total without CL-17's caveat" "$D" "$S"
S=$(plain_site "$D" r831b-d)
FRAG=$(python3 - "$S/index.html" <<'PY'
import re, sys
m = re.findall(r'<section class="card span-12 unit-fragment" data-unit="spend">'
               r'<p class="prose spend-total".*?</p></section>', open(sys.argv[1]).read())
assert len(m) == 1, m
print(m[0])
PY
)
pmut "$S/spend/index.html" '</main>' "$FRAG</main>"
expect_leg "sentences" "(r831b-d) a spend total off the home" "$D" "$S"
S=$(plain_site "$D" r831b-e)
pmut "$D/scripts/site/config/copy.json" "$CAV" "the test separated none"
expect_leg "lexicon" "(r831b-e) the copy table's Phase 2 title without the caveat" "$D" "$S"
# (r831b-f) copy table and home both without the clause: leg 16's own
# caveat check names it although the two titles agree
D=$(seed r831b-f)
S=$(plain_site "$D" r831b-f)
pmut "$D/scripts/site/config/copy.json" "$CAV" "the test separated none"
pmut "$S/index.html" "<h3>Three harnesses on one model: $CAV</h3>" "<h3>Three harnesses on one model: the test separated none</h3>"
missed "(r831b-f) copy table and home without the caveat" \
|| { out=$(bash "$CHK" "$D" "$S" 2>&1) && bad "(r831b-f) passed without the caveat" \
  || { hits=$(grep "FAIL \[sentences\]" <<<"$out") && grep -q "lacks the caveat" <<<"$hits" \
       && say "ok  (r831b-f) copy table and home agree without the caveat → sentences (caveat)" \
       || bad "(r831b-f) leg sentences did not name the caveat: $(grep FAIL <<<"$out" | head -3)"; }; }

# (r831c) R8.31c (ADR-0492): the chart audit's text-extent check under
# a11y-static — the built public /spend/ passes, and the below-floor note
# put back on one line in the compact render (R8.31a's output, 345.4 px
# in a 340 px viewBox at the 0.6 em estimate) fails it, named
R831C="$TMP/r831c"
python3 "$ROOT/scripts/site/build.py" --out "$R831C" --profile public >/dev/null
expect ok "(r831c) built public site with the wrapped floor note" --profile public "$ROOT" "$R831C"
N=$(python3 - "$R831C/spend/index.html" <<'PY'
import re, sys
p = sys.argv[1]; t = open(p).read()
pair = re.compile(r'(<text class="ck-note" x="[\d.]+" y="[\d.]+">)'
                  r'(under the log axis floor;)</text>'
                  r'<text class="ck-note" x="[\d.]+" y="[\d.]+">'
                  r'(stated, not drawn)</text>')
t, n = pair.subn(lambda m: "%s%s %s</text>" % m.groups(), t)
open(p, "w").write(t)
print(n)
PY
)
[ "$N" -ge 1 ] || bad "(r831c) no wrapped floor note to rejoin on /spend/"
out=$(bash "$CHK" --profile public "$ROOT" "$R831C" 2>&1) \
  && bad "(r831c) the one-line note in the compact render passed" \
  || { hits=$(grep "FAIL \[a11y-static\]" <<<"$out") \
       && grep -q "chart text 'under the log axis floor; stated, not drawn' (estimated 10.0–345.4 px) outside its viewBox 0–340.0" <<<"$hits" \
       && say "ok  (r831c) the one-line floor note in the compact /spend/ render → a11y-static (chart text outside its viewBox)" \
       || bad "(r831c) a11y-static did not name the floor note: $(grep FAIL <<<"$out" | head -3)"; }

# (r837a-*) R8.37a: the GAP-DX1 all-planned bounds in the post-LP2
# external.json (the LP2 overlay's state before R8.38's landing commit, the
# committed one after it: packets.plan_config) are a leg-3 estimate — the
# emitted shape passes [intervals]; the interval member removed, or the
# bounds back in a lo/hi container (R8.37's shape), fails it
D=$(seed r837a)
python3 - "$ROOT" "$D/docs/results/site-data/external.json" <<'PY'
import sys
from pathlib import Path
root = Path(sys.argv[1])
sys.path.insert(0, str(root / "scripts/site"))
import build
from hhsite import packets
rel = "docs/build/reports/lp2/2026-12-22-lp2-mint-plan.json"
cfg = packets.committed_config(root)
ov = packets.config_overlay(cfg, packets.plan_config(root, rel, post=True))
_i, _d, bodies = build.emit_bodies(overlay=ov)
Path(sys.argv[2]).write_text(bodies["external.json"])
PY
r837a() {  # $1 = label, $2 = python edit of the diagnostic's bounds (or
  # ""); sets R to the seeded tree carrying the post-LP2 external.json
  R=$(seed "r837a-$1")
  cp "$D/docs/results/site-data/external.json" "$R/docs/results/site-data/"
  [ -z "$2" ] || python3 - "$R/docs/results/site-data/external.json" "$2" <<'PY' \
    || bad "(r837a-$1) the bounds edit did not apply"
import json, sys
p = sys.argv[1]; doc = json.loads(open(p).read())
b = doc["body"]["diagnostic"]["bounds"]
exec(sys.argv[2])
open(p, "w").write(json.dumps(doc) + "\n")
PY
}
r837a clean ""
out=$(bash "$CHK" "$R" 2>&1) || true
grep -Eq "ok +\[intervals\]" <<<"$out" && ! grep -q "FAIL \[intervals\]" <<<"$out" \
  && say "ok  (r837a) the post-LP2 bounds (low/high, all_planned_bound) pass [intervals]" \
  || bad "(r837a) the post-LP2 bounds fail [intervals]: $(grep 'intervals' <<<"$out" | head -3)"
r837a a 'del b["low"]["interval"]'
expect_leg "intervals" "(r837a-a) the bounds' interval member removed" "$R"
r837a b 'doc["body"]["diagnostic"]["bounds"] = {k: {m: v for m, v in b[w].items() if m not in ("lo", "hi", "interval")} for k, w in (("lo", "low"), ("hi", "high"))}'
expect_leg "intervals" "(r837a-b) the bounds in R8.37's lo/hi container" "$R"

# the real checkout is green
expect ok "real checkout (working tree)" "$ROOT"
[ ! -s "$MISS" ] || bad "a mutation target absent after the last case: $(cat "$MISS")"

[ "$fails" -eq 0 ] || { echo "test-check-site: $fails failure(s)" >&2; exit 1; }
echo "test-check-site: OK"
