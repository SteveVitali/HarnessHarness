#!/usr/bin/env bash
# test-check-publication.sh — R8.9 mutation battery for
# scripts/check-publication.sh (REQ-LB-311, REQ-LB-313…317, REQ-LB-330,
# REQ-LH-034; note 49 F2/F3/F4/F6/F14). Seeds a throwaway tree holding the
# validator, the manifest and synthetic hh-site-publication/1 records,
# applies one named mutation per case and expects the validator to pass
# or to fail on the named leg:
#   token   a gate id is a token, never a substring (GATE-G3 vs GATE-G3X,
#           GATE-G4 vs GATE-G40 and back; gate_row and readout)
# The clean seed and the real checkout are green; exit codes 0/1 hold.
set -euo pipefail

ROOT=$(git rev-parse --show-toplevel)
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
fails=0
say() { echo "test-check-publication: $*"; }
bad() { echo "test-check-publication: FAIL — $*" >&2; fails=$((fails + 1)); }

cat > "$TMP/seed.py" <<'PY'
"""Seed one tree and apply one mutation: seed.py ROOT DIR MUTATION."""
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

root, d, mut = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
for sub in ("scripts", "docs/tickets", "docs/build/readouts",
            "docs/results/publication", "docs/build/reports"):
    (d / sub).mkdir(parents=True, exist_ok=True)
shutil.copytree(root / "scripts/site", d / "scripts/site",
                ignore=shutil.ignore_patterns("__pycache__"))
shutil.copy(root / "scripts/check-publication.sh", d / "scripts/")
shutil.copy(root / "docs/tickets/00_MANIFEST.md", d / "docs/tickets/")
shutil.copy(root / "docs/results/publication/CHECKLIST.md",
            d / "docs/results/publication/")
PUB = d / "docs/results/publication"
RO = d / "docs/build/readouts"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def write_json(p, doc):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(doc, indent=2) + "\n")


def digest(inputs):
    return "sha256:" + sha(json.dumps(
        [{"path": i["path"], "sha256": i["sha256"]} for i in inputs],
        sort_keys=True, separators=(",", ":")).encode())


def input_file(rel, body):
    f = d / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(body)
    return {"path": rel, "sha256": sha(f.read_bytes())}


def set_gates(unit, gates):
    """Rewrite one PHASE_GATES entry of the seeded validator."""
    p = d / "scripts/site/hhsite/publication.py"
    t = p.read_text()
    pat = re.compile(r'(\n    "%s": )\([^)]*\),' % re.escape(unit))
    assert len(pat.findall(t)) == 1, unit
    t = pat.sub(lambda m: m.group(1) + "(%s)," % "".join(
        '"%s", ' % g for g in gates), t)
    p.write_text(t)
    with open(d / "docs/tickets/00_MANIFEST.md", "a") as f:
        for g in gates:
            f.write("\n| 999 | `999_%s__fixture.md` | fixture | gate | "
                    "battery-only gate row | STOP |\n" % g)


# ── baseline: one private phase-1 record under GATE-G22 ───────────────
p1_in = [input_file("docs/build/reports/p1-a.json", '{"a": 1}\n')]
(RO / "GATE-G22.md").write_text("# GATE-G22 — phase-1 publication\n"
                                "Status: PASSED\n")
p1 = {"schema": "hh-site-publication/1", "phase": "phase-1",
      "pages": ["/phase-1/"], "inputs": p1_in,
      "inputs_digest": digest(p1_in),
      "gate_row": "286 GATE-G22 (286_GATE-G22__pub-p1.md)",
      "readout": "docs/build/readouts/GATE-G22.md",
      "labels": {"evidence_class": "recorded execution",
                 "outside_verified": False},
      "dataset": {"visibility": "private", "revision": "",
                  "secret_scan_ref": "", "contamination_scan_ref": ""},
      "recorded_at": "2026-11-09"}


def token_case(configured, gate_row, readout_names):
    set_gates("phase-1", (configured,))
    p1["gate_row"] = gate_row
    (RO / "GATE-G22.md").write_text("# %s — fixture readout\n"
                                    "Status: PASSED\n" % readout_names)


if mut.startswith("token:"):
    _t, configured, row, named = mut.split(":")
    token_case(configured, row, named)
elif mut != "clean":
    raise SystemExit("seed.py: unknown mutation %r" % mut)

write_json(PUB / "phase-1-2026-11-09.json", p1)
PY

case_() {  # $1 = ok|fail, $2 = leg pattern (fail only), $3 = label, $4 = mutation
  local want="$1" leg="$2" label="$3" mut="$4"
  local d="$TMP/c$((++n))"
  python3 "$TMP/seed.py" "$ROOT" "$d" "$mut"
  git -C "$d" init -q && git -C "$d" add -A
  local out rc=0
  out=$(bash "$d/scripts/check-publication.sh" "$d" 2>&1) || rc=$?
  if [ "$want" = ok ]; then
    [ "$rc" -eq 0 ] && say "ok  $label" \
      || bad "$label: expected pass, got rc=$rc: $(tail -3 <<<"$out")"
  elif [ "$rc" -eq 0 ]; then
    bad "$label: expected FAIL [$leg], got pass"
  elif [ "$rc" -ne 1 ]; then
    bad "$label: expected exit 1, got rc=$rc: $(tail -3 <<<"$out")"
  else
    grep -qE -- "$leg" <<<"$out" && say "ok  $label → $leg" \
      || bad "$label: leg '$leg' absent from: $(tail -3 <<<"$out")"
  fi
}
n=0

case_ ok "" "clean seed" clean

# token — REQ-LB-313 (GATE-G3 vs GATE-G3X) and REQ-LH-034 (GATE-G4 vs
# GATE-G40, both directions): gate_row and readout are token matches
case_ fail "does not name a phase-1 gate" "(token) GATE-G3X does not satisfy GATE-G3" \
  "token:GATE-G3:GATE-G3X:GATE-G3X"
case_ ok "" "(token) GATE-G3 satisfies GATE-G3" "token:GATE-G3:GATE-G3:GATE-G3"
case_ fail "does not name a phase-1 gate" "(token) GATE-G40 does not satisfy GATE-G4" \
  "token:GATE-G4:GATE-G40:GATE-G40"
case_ fail "does not name a phase-1 gate" "(token) GATE-G4 does not satisfy GATE-G40" \
  "token:GATE-G40:GATE-G4:GATE-G4"
case_ fail "does not name a phase-1 gate" "(token) GATE-G4.1 does not satisfy GATE-G4" \
  "token:GATE-G4:GATE-G4.1:GATE-G4.1"
case_ ok "" "(token) GATE-G40 satisfies GATE-G40" "token:GATE-G40:GATE-G40:GATE-G40"
case_ ok "" "(token) manifest file-name form 999_GATE-G4__ is a token" \
  "token:GATE-G4:999_GATE-G4__fixture.md:GATE-G4"
case_ fail "readout .* does not name GATE-G4" \
  "(token) a readout naming only GATE-G40 does not name GATE-G4" \
  "token:GATE-G4:GATE-G4:GATE-G40"

# the real checkout is green
out=$(bash "$ROOT/scripts/check-publication.sh" "$ROOT" 2>&1) \
  && say "ok  real checkout" || bad "real checkout: $(tail -3 <<<"$out")"

[ "$fails" -eq 0 ] || { echo "test-check-publication: $fails failure(s)" >&2; exit 1; }
echo "test-check-publication: OK"
