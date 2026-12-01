#!/usr/bin/env python3
"""relocate.py — fixture-only relocation synthesis for the guard batteries
(R8.6, REQ-LC-106/107/008; ADR-0460). Never touches the real tree.

  relocate.py ROOT MODE LOGICAL...

Moves each LOGICAL frozen record of the scratch ROOT to its note-51 F1 path
under docs/program/, leaves a stand-in `hh-redirect/1` stub at the old path
(capture_kind: stand-in — not generator output), then edits the scratch map:
  none       no map entry (the guard hashes the stub → frozen-source)
  entries    one correct hh-docs-relocation/1 entry per record (→ PASS)
  wrong      entries whose `to` names a sibling frozen record (→ frozen-source)
  malformed  entries, then a truncated JSON line (→ relocation-map)
"""
import hashlib
import json
import os
import sys

NEW = {
    "docs/evidence-and-adoption-spec.md":
        "docs/program/evidence-adoption/evidence-and-adoption-spec.md",
    "docs/experiments-spec.md": "docs/program/experiments/experiments-spec.md",
}
WRONG = "docs/launch-spec.md"   # an existing sibling frozen record, wrong bytes
MAP = "docs/program/relocations.jsonl"

root, mode, logicals = sys.argv[1], sys.argv[2], sys.argv[3:]
assert mode in ("none", "entries", "wrong", "malformed") and logicals, sys.argv
lines = []
for rel in logicals:
    new = NEW[rel]
    raw = open(os.path.join(root, rel), "rb").read()
    os.makedirs(os.path.join(root, os.path.dirname(new)), exist_ok=True)
    os.replace(os.path.join(root, rel), os.path.join(root, new))
    with open(os.path.join(root, rel), "w", encoding="utf-8") as f:
        f.write(f'<!-- hh-redirect/1 to="{new}" sha256="{hashlib.sha256(raw).hexdigest()}" '
                'moved="2026-12-01" by="ADR-0460" permalink="844f199d" -->\n'
                "# Moved: stand-in stub (fixture)\n")
    lines.append(json.dumps({
        "schema": "hh-docs-relocation/1", "from": rel,
        "to": WRONG if mode == "wrong" else new,
        "sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw), "mode": "frozen",
        "moved": "2026-12-01", "record": "ADR-0460", "permalink_commit": "844f199d"},
        sort_keys=True))
if mode == "malformed":
    lines.append('{"schema": "hh-docs-relocation/1", "from": ')
os.makedirs(os.path.join(root, "docs/program"), exist_ok=True)
with open(os.path.join(root, MAP), "a", encoding="utf-8") as f:
    f.write("".join(line + "\n" for line in lines) if mode != "none" else "")
