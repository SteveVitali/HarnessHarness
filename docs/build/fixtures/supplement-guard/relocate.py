#!/usr/bin/env python3
"""relocate.py — fixture-only relocation synthesis for the guard batteries
(R8.6, REQ-LC-106/107/008; ADR-0460). Never touches the real tree.

  relocate.py ROOT MODE LOGICAL...

Moves each LOGICAL frozen record of the scratch ROOT to its note-51 F1 path
under docs/program/, leaves a stand-in `hh-redirect/1` stub at the old path
(capture_kind: stand-in — not generator output), then edits the scratch map. A
record the real map already moved (the runner copied its stub and moved file)
is not moved again; its existing entry is reused, so the cases keep their
meaning after R8.7:
  none       no map entry, or the copied entry dropped (stub hashed → frozen-source)
  entries    one correct hh-docs-relocation/1 entry per record (→ PASS)
  wrong      the entry's `to` names another existing record (→ frozen-source)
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
WRONG = "docs/tickets/00_MANIFEST.md"   # an existing record that never moves; wrong bytes
MAP = "docs/program/relocations.jsonl"

root, mode, logicals = sys.argv[1], sys.argv[2], sys.argv[3:]
if mode not in ("none", "entries", "wrong", "malformed") or not logicals:
    sys.exit(f"relocate.py: usage: ROOT none|entries|wrong|malformed LOGICAL... ({sys.argv[1:]})")
mp = os.path.join(root, MAP)
rows = [json.loads(x) for x in open(mp, encoding="utf-8").read().splitlines()] \
    if os.path.exists(mp) else []
by_from = {r["from"]: r for r in rows}
for rel in logicals:
    r = by_from.get(rel)
    if r is None:   # not moved yet in the copied tree: move it behind a stand-in stub
        new = NEW[rel]
        raw = open(os.path.join(root, rel), "rb").read()
        os.makedirs(os.path.join(root, os.path.dirname(new)), exist_ok=True)
        os.replace(os.path.join(root, rel), os.path.join(root, new))
        with open(os.path.join(root, rel), "w", encoding="utf-8") as f:
            f.write(f'<!-- hh-redirect/1 to="{new}" sha256="{hashlib.sha256(raw).hexdigest()}" '
                    'moved="2026-12-01" by="ADR-0460" permalink="844f199d" -->\n'
                    "# Moved: stand-in stub (fixture)\n")
        r = {"schema": "hh-docs-relocation/1", "from": rel, "to": new,
             "sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw), "mode": "frozen",
             "moved": "2026-12-01", "record": "ADR-0460", "permalink_commit": "844f199d"}
        rows.append(r)
        by_from[rel] = r
    # already moved by the real map (copied by the runner): reuse its entry
    if mode == "wrong":
        r["to"] = WRONG
    elif mode == "none":
        rows.remove(r)
lines = [json.dumps(r, sort_keys=True) for r in rows]
if mode == "malformed":
    lines.append('{"schema": "hh-docs-relocation/1", "from": ')
os.makedirs(os.path.dirname(mp), exist_ok=True)
with open(mp, "w", encoding="utf-8") as f:   # scratch tree only
    f.write("".join(line + "\n" for line in lines))
