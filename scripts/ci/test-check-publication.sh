#!/usr/bin/env bash
# test-check-publication.sh — R8.9 mutation battery for
# scripts/check-publication.sh (REQ-LB-311, REQ-LB-313…317, REQ-LB-330,
# REQ-LH-034; note 49 F2/F3/F4/F6/F14). Seeds a throwaway tree holding the
# validator, the manifest and synthetic hh-site-publication/1 records,
# applies one named mutation per case and expects the validator to pass
# or to fail on the named leg:
#   token   a gate id is a token, never a substring (GATE-G3 vs GATE-G3X,
#           GATE-G4 vs GATE-G40 and back; gate_row and readout)
#   units   `external` and `spend` records under GATE-G43/G47 (filename,
#           PHASES, PHASE_GATES, pages prefix); an unknown unit fails
#   strict  heads + launch-gated records: shape (the RC-1 120-hex value),
#           scan-ref (wrong revision / wrong schema), pin (wrong hash,
#           missing review), card-ref, sidecar (missing / basename form /
#           one changed byte), readout (PENDING / record not listed)
#   disclose a pre-launch head's defect passes only while a dated
#           corrections note lists its exact bytes and pointer; a
#           launch-gated record is never exempt; a superseded record is
#           not strict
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
            "docs/results/publication", "docs/build/reports",
            "docs/build/tools"):
    (d / sub).mkdir(parents=True, exist_ok=True)
# the one Status reader publication.readout_status loads (R9.5, ADR-0512)
shutil.copy(root / "docs/build/tools/gate_status.py", d / "docs/build/tools/")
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


# ── units: an `external` and a `spend` record under GATE-G43 ─────────
REV = "65d470e56cd30ea7903a3a1304e49a30ec673c4c"
RC1 = ("27100660dcb66f5858959e96c548c75eb3c03de9b8e2be11cbcce65b91c7e201"
       "7d670caae51ca595f89a53d6bc055dc50e5e5e1ad2eb9c26f585f8cd")
SCAN = "docs/build/reports/archive/2026-12-02-dataset-scan-65d470e5.json"
CARD = "docs/results/dataset/2026-12-02-dataset-card.md"
units = {}
if mut.startswith(("unit", "strict", "disclose")):
    # R8.21: the scan ref is a codec-valid hh-dataset-scan/1 (records.py
    # validates it once registered) — the committed good fixture
    write_json(d / SCAN, json.loads((d / "scripts/site/fixtures/records/"
                                     "dataset-scan-good.json").read_text()))
    card = input_file(CARD, "---\nlicense: apache-2.0\n---\n# card\n")
    review = input_file("docs/build/reports/review.json", '{"r": 1}\n')
    scanref = input_file("docs/build/reports/scan-a.json", '{"s": 1}\n')
    for unit, page in (("external", "/external/"), ("spend", "/spend/")):
        ins = [input_file("docs/build/reports/%s-in.json" % unit,
                          '{"%s": 1}\n' % unit)]
        units[unit] = {
            "schema": "hh-site-publication/1", "phase": unit,
            "pages": [page], "inputs": ins, "inputs_digest": digest(ins),
            "gate_row": "370 GATE-G43 (370_GATE-G43__lp1-publication.md)",
            "readout": "docs/build/readouts/GATE-G43.md",
            "labels": {"evidence_class": "recorded execution",
                       "outside_verified": False},
            "dataset": {"visibility": "public", "revision": REV,
                        "secret_scan_ref": SCAN,
                        "contamination_scan_ref": SCAN},
            "dataset_card_ref": card,
            "scan_refs": [scanref],
            "supersession": {"review": dict(review)},
            "recorded_at": "2026-12-02"}

ext = units.get("external")
status, unlisted, sidecar_form, after = "PASSED", None, "root", None
if mut.startswith("token:"):
    _t, configured, row, named = mut.split(":")
    token_case(configured, row, named)
elif mut == "unit-clean":
    pass
elif mut == "unit-gate-g47":
    ext["gate_row"] = "395 GATE-G47 (395_GATE-G47__lp2-publication.md)"
    ext["readout"] = "docs/build/readouts/GATE-G47.md"
elif mut.startswith("unit-gate-g54"):
    # R9.18 (ADR-0519): GATE-G54 binds external and phase-2, not spend
    g54 = {"gate_row": "418 GATE-G54 (418_GATE-G54__publication.md)",
           "readout": "docs/build/readouts/GATE-G54.md"}
    if mut == "unit-gate-g54-phase-2":
        units["phase-2"] = dict(ext, phase="phase-2", pages=["/phase-2/"],
                                **g54)
    elif mut == "unit-gate-g54-spend":
        units["spend"].update(g54)
    else:
        ext.update(g54)
elif mut == "unit-unknown":
    after = "unknown"
elif mut == "unit-pages":
    ext["pages"] = ["/phase-2/"]
elif mut == "unit-wrong-gate":
    ext["gate_row"] = "286 GATE-G22 (286_GATE-G22__pub-p1.md)"
elif mut == "strict-shape-rc1":
    ext["scan_refs"][0]["sha256"] = RC1
elif mut == "strict-shape-upper":
    ext["dataset_card_ref"]["sha256"] = card["sha256"].upper()
elif mut == "strict-scan-revision":
    ext["dataset"]["revision"] = "f" * 40
elif mut == "strict-scan-codec":
    scan = json.loads((d / SCAN).read_text())
    scan["network"]["writes"] = 1
    write_json(d / SCAN, scan)
elif mut == "strict-scan-schema":
    write_json(d / SCAN, {"schema": "hh-contamination-scan/1",
                          "dataset": {"revision": REV}})
elif mut == "strict-pin-hash":
    ext["scan_refs"][0]["sha256"] = "0" * 64
elif mut == "strict-review-missing":
    ext["supersession"]["review"]["path"] = "docs/build/reports/none.json"
elif mut == "strict-card-hash":
    ext["dataset_card_ref"]["sha256"] = "1" * 64
elif mut == "strict-readout-pending":
    status = "PENDING"
elif mut == "strict-readout-unlisted":
    unlisted = "external"
elif mut == "strict-sidecar-missing":
    sidecar_form = "missing"
elif mut == "strict-sidecar-basename":
    sidecar_form = "basename"
elif mut == "strict-byte":
    after = "byte"
elif mut.startswith("disclose-"):
    pass
elif mut != "clean":
    raise SystemExit("seed.py: unknown mutation %r" % mut)

write_json(PUB / "phase-1-2026-11-09.json", p1)

# write the unit records, their sidecars and the launch readouts (the
# readout lists each record's exact file sha256 — REQ-LB-316)
listing = {}
for unit, doc in units.items():
    rel = "docs/results/publication/%s-2026-12-02.json" % unit
    write_json(d / rel, doc)
    s = sha((d / rel).read_bytes())
    listing.setdefault(doc["readout"], []).append((rel, s))
    if sidecar_form == "root" or unit != "external":
        (d / (rel + ".sha256")).write_text("%s  %s\n" % (s, rel))
    elif sidecar_form == "basename":
        (d / (rel + ".sha256")).write_text(
            "%s  %s\n" % (s, rel.rsplit("/", 1)[1]))
for ro, rows in listing.items():
    gate = Path(ro).stem
    st = "PENDING" if gate == "GATE-G54" and mut.endswith("-pending") \
        else status  # that readout only, so GATE-G54's own leg must bite
    body = "".join("| `%s` | `%s` |\n" % (r, s) for r, s in rows
                   if unlisted is None or unlisted not in r)
    (d / ro).write_text("# %s — fixture readout\nStatus: %s\n\n"
                        "| record | sha256 |\n|---|---|\n%s"
                        % (gate, st, body))
if after == "byte":
    f = PUB / "external-2026-12-02.json"
    f.write_text(f.read_text().replace('"2026-12-02"', '"2026-12-02" '))
elif after == "unknown":
    doc = dict(ext, phase="bogus")
    write_json(PUB / "bogus-2026-12-02.json", doc)

# ── disclose: a phase-4 head carrying the RC-1 value, listed (or not)
# in a dated corrections note — the pre-launch head exemption ──────────
if mut.startswith("disclose-"):
    (RO / "GATE-G39.md").write_text("# GATE-G39\nStatus: PASSED\n")
    ins = [input_file("docs/build/reports/p4.json", '{"p4": 1}\n')]
    gate_row = "343 GATE-G39 (343_GATE-G39__p4c-completion.md)"
    readout = "docs/build/readouts/GATE-G39.md"
    if mut == "disclose-launch-gated":
        gate_row = "370 GATE-G43 (370_GATE-G43__lp1-publication.md)"
        readout = "docs/build/readouts/GATE-G43.md"
    p4 = {"schema": "hh-site-publication/1", "phase": "phase-4",
          "pages": ["/phase-4/"], "inputs": ins,
          "inputs_digest": digest(ins), "gate_row": gate_row,
          "readout": readout,
          "labels": {"evidence_class": "recorded execution",
                     "outside_verified": False},
          "dataset": {"visibility": "private", "revision": "",
                      "secret_scan_ref": "", "contamination_scan_ref": ""},
          "scan_refs": [dict(ins[0], sha256=RC1)],
          "recorded_at": "2026-11-28"}
    rel = "docs/results/publication/phase-4-2026-11-28.json"
    write_json(d / rel, p4)
    s = sha((d / rel).read_bytes())
    if mut == "disclose-launch-gated":
        (d / (rel + ".sha256")).write_text("%s  %s\n" % (s, rel))
        (RO / "GATE-G43.md").write_text("# GATE-G43\nStatus: PASSED\n"
                                        "| `%s` | `%s` |\n" % (rel, s))
    if mut == "disclose-superseded":
        ins2 = [input_file("docs/build/reports/p4b.json", '{"p4": 2}\n')]
        write_json(PUB / "phase-4-2026-11-29.json", dict(
            p4, inputs=ins2, inputs_digest=digest(ins2),
            scan_refs=[], recorded_at="2026-11-29",
            supersedes="phase-4-2026-11-28.json"))
    entry = {"id": "RC-1", "kind": "correction",
             "correct": ins[0]["sha256"],
             "pointers": ["%s#/scan_refs/0/sha256" % rel],
             "records": [{"bytes": 0, "class": "frozen", "path": rel,
                          "sha256": s}]}
    if mut == "disclose-bytes-changed":
        entry["records"][0]["sha256"] = "2" * 64
    if mut == "disclose-pinned-file-changed":
        entry["correct"] = "3" * 64
    if mut == "disclose-other-pointer":
        entry["pointers"] = ["%s#/scan_refs/1/sha256" % rel]
    if mut != "disclose-unlisted":
        (d / "docs/build/reports/2026-11-30-launch-record-corrections.md"
         ).write_text("# fixture\n<!-- corrections:begin -->\n%s\n"
                      "<!-- corrections:end -->\n" % json.dumps(entry))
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

# units — REQ-LB-311: both units validate under the launch gates
case_ ok "" "(units) external + spend records under GATE-G43" unit-clean
case_ ok "" "(units) an external record under GATE-G47" unit-gate-g47
case_ ok "" "(units) an external record under GATE-G54" unit-gate-g54
case_ ok "" "(units) a phase-2 record under GATE-G54" unit-gate-g54-phase-2
case_ fail "does not name a spend gate" "(units) a spend record under GATE-G54 fails" unit-gate-g54-spend
case_ fail "strict\[readout\] .*not PASSED" "(units) a GATE-G54 record is launch-gated: PENDING readout" unit-gate-g54-pending
case_ fail "is not <unit>-<YYYY-MM-DD>" "(units) an unknown unit fails" unit-unknown
case_ fail "does not cover the phase prefix /external/" "(units) pages must cover /external/" unit-pages
case_ fail "does not name a external gate" "(units) external under GATE-G22 fails" unit-wrong-gate

# strict — REQ-LB-314 (shape, by name, with the RC-1 value), REQ-LB-315
# (scan refs at the pinned revision, pins, card), REQ-LB-316/330 (sidecar
# root form, one changed byte, PENDING readout, record not listed)
case_ fail "strict\[shape\] /scan_refs/0/sha256" "(strict) RC-1 120-hex pin" strict-shape-rc1
case_ fail "strict\[shape\] /dataset_card_ref/sha256" "(strict) upper-case hex" strict-shape-upper
case_ fail "strict\[scan-ref\] .*scans revision" "(strict) scan at a different revision" strict-scan-revision
case_ fail "strict\[scan-ref\] .*not hh-dataset-scan/1" "(strict) scan ref of the wrong schema" strict-scan-schema
case_ fail "strict\[scan-ref\] .*fails its codec" "(strict) scan ref failing the hh-dataset-scan/1 codec (R8.21)" strict-scan-codec
case_ fail "strict\[pin\] /scan_refs/0" "(strict) scan_refs[] wrong hash" strict-pin-hash
case_ fail "strict\[pin\] /supersession/review" "(strict) supersession.review absent" strict-review-missing
case_ fail "strict\[card-ref\]" "(strict) dataset_card_ref wrong hash" strict-card-hash
case_ fail "strict\[readout\] .*not PASSED" "(strict) PENDING readout" strict-readout-pending
case_ fail "strict\[readout\] .*does not list" "(strict) readout omits the record" strict-readout-unlisted
case_ fail "strict\[sidecar\] .*absent" "(strict) sidecar missing" strict-sidecar-missing
case_ fail "strict\[sidecar\] .*repository-root form" "(strict) basename sidecar" strict-sidecar-basename
case_ fail "strict\[(sidecar|readout)\]" "(strict) one changed record byte" strict-byte

# disclose — a pre-launch head's RC-listed defect is a note; anything
# else about it fails
case_ ok "" "(disclose) listed head defect is a note" disclose-listed
case_ fail "strict\[shape\]" "(disclose) unlisted head defect fails" disclose-unlisted
case_ fail "strict\[shape\]" "(disclose) listed bytes differ from the record" disclose-bytes-changed
case_ fail "strict\[shape\]" "(disclose) a different pointer is listed" disclose-other-pointer
case_ fail "strict\[pin\] /scan_refs/0" "(disclose) the pinned file no longer hashes to the correct value" disclose-pinned-file-changed
case_ fail "strict\[shape\]" "(disclose) a launch-gated record is never exempt" disclose-launch-gated
case_ ok "" "(disclose) a superseded record is not strict" disclose-superseded

# the real checkout is green
out=$(bash "$ROOT/scripts/check-publication.sh" "$ROOT" 2>&1) \
  && say "ok  real checkout" || bad "real checkout: $(tail -3 <<<"$out")"

[ "$fails" -eq 0 ] || { echo "test-check-publication: $fails failure(s)" >&2; exit 1; }
echo "test-check-publication: OK"
