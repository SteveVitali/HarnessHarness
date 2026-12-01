#!/usr/bin/env bash
# check-publication.sh — R6.6 (F2-g): validate committed
# hh-site-publication/1 records and the publication-gate checklist
# (REQ-XF-128/129/130, REQ-XH-018, AC-9.6-6).
#
#   check-publication.sh [ROOT]
#
# A record is well-formed iff it names its phase's manifest gate row and
# readout file, pins a sha256 input set, carries the labels/dataset
# fields, and (when present) references a committed superseded record.
# The manifest must carry the HUMAN-H12 / GATE-G22 / GATE-G31 / HUMAN-H17
# rows and the publication-gate checklist. R8.8 adds the REQ-LH-009
# producer-record leg (records.producer_record_errors). R8.9 adds the
# publication units `external`/`spend`, token gate matching and the
# strict legs (publication.strict_errors — shape, scan-ref, pin, card-ref,
# sidecar, readout) over every chain head and every launch-gated record
# (REQ-LB-311, 313…316, 330). A pre-launch head's violation that a dated
# launch-record-corrections note discloses for its exact bytes prints as
# a `note` until a launch-gated record supersedes the head; every other
# strict violation fails. Exit 0 clean (including zero records), 1 a
# violation, 2 usage.
set -euo pipefail

ROOT="${1:-$(git rev-parse --show-toplevel)}"
python3 - "$ROOT" <<'PY'
import sys
from pathlib import Path

root = Path(sys.argv[1])
sys.path.insert(0, str(root / "scripts" / "site"))
from hhsite import publication  # noqa: E402

fails = []

records, errors = publication.load_dir(root)
fails += errors

# append-only: a later record supersedes an earlier one only by the
# `supersedes` field, and never renames/deletes (well-formedness covers
# the reference; git history carries immutability)
by_phase = {}
for rel, doc in records:
    by_phase.setdefault(doc["phase"], []).append((rel, doc))
for phase, recs in by_phase.items():
    recs.sort(key=lambda r: r[1]["recorded_at"])
    for _r, doc in recs[1:]:
        if not doc.get("supersedes"):
            fails.append("%s: second %s record does not supersede the "
                         "earlier one" % (_r, phase))

for e in publication.manifest_row_errors(root):
    fails.append(e)

# R8.9 strict legs (note 49 F14 (3)): heads + launch-gated records
notes = []
try:
    table = publication.disclosures(root)
except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
    table = {}
    fails.append("corrections note machine block unreadable: %s" % e)
docs = dict(records)
strict = publication.strict_rels(records)
for rel in strict:
    for err in publication.strict_errors(rel, docs[rel], root):
        leg, _ptr, msg = err
        cid = publication.disclosed(rel, docs[rel], err, root, table)
        if cid:
            notes.append("%s: strict[%s] %s — disclosed %s; repaired "
                         "forward by a launch-gated supersession"
                         % (rel, leg, msg, cid))
        else:
            fails.append("%s: strict[%s] %s" % (rel, leg, msg))

# REQ-LH-009 producer-record leg (R8.8; split review SR-07): producer
# records live under docs/build/reports/ and inputs.json names none of
# them before the landing commit that also pins it in a publication
# record. Every committed (or new, unignored) file is checked — R8.2's
# records retroactively.
import json  # noqa: E402
import subprocess  # noqa: E402
from hhsite import records as rec  # noqa: E402

try:
    out = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z", "--cached", "--others",
         "--exclude-standard"], capture_output=True, check=True).stdout
    rels = sorted({r for r in out.decode("utf-8").split("\0") if r})
except (OSError, subprocess.CalledProcessError):
    rels = sorted(str(f.relative_to(root)) for d in ("docs", "scripts")
                  for f in (root / d).rglob("*") if f.is_file())
files = ((r, (root / r).read_bytes()) for r in rels
         if r.endswith((".json", ".md")) and (root / r).is_file())
cfg = json.loads((root / "scripts/site/config/inputs.json").read_text())
named = {e["path"] for e in cfg["inputs"]}
pinned = {i["path"] for _r, d in records for i in d.get("inputs", [])
          if isinstance(i, dict) and "path" in i}
perrs, producers = rec.producer_record_errors(files, named, pinned)
fails += perrs

for n_ in notes:
    print("check-publication: note — %s" % n_)
if fails:
    for f in fails:
        print("check-publication: FAIL — %s" % f, file=sys.stderr)
    print("check-publication: %d failure(s)" % len(fails), file=sys.stderr)
    sys.exit(1)
print("check-publication: OK — %d publication record(s) (%d chain "
      "head(s)); %d strict record(s), %d disclosed pre-launch defect(s); "
      "manifest rows and checklist present; %d producer record(s) under "
      "%s, none named in inputs.json before landing"
      % (len(records), len(publication.chain_heads(records)), len(strict),
         len(notes), len(producers), rec.PRODUCER_ROOT))
PY
