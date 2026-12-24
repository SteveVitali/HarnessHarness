#!/usr/bin/env python3
"""amend.py <root> <entries.json> — fixture-only (R9.2, 2026-12-24): write the
Round-9 amendments record `hh-round9-amendment/1` into a scratch guard root.
Each entry in the JSON list is an object without `schema` / `prev_sha256`;
this helper adds the schema and chains `prev_sha256` (the base coverage
JSON's sha256 first, then the previous line's) unless the entry sets
`prev_sha256` itself. `"plan_extension_line"` (optional, top level of an
entry) is appended to the scratch manifest's `## Plan extensions` and
dropped from the entry. Never a build record."""
import hashlib
import json
import re
import sys

root, spec = sys.argv[1], json.loads(sys.argv[2])
plan = f"{root}/docs/build/planning"
prev = hashlib.sha256(open(f"{plan}/2026-12-24_round9-coverage.json", "rb").read()).hexdigest()
lines = []
for e in spec:
    ext = e.pop("plan_extension_line", None)
    if ext:
        mp = f"{root}/docs/tickets/00_MANIFEST.md"
        m = open(mp, encoding="utf-8").read()
        sec = re.search(r"^## Plan extensions\n.*?(?=^## |\Z)", m, re.S | re.M)
        assert sec, "Plan extensions absent"
        m = m[:sec.end()].rstrip("\n") + "\n" + ext + "\n\n" + m[sec.end():]
        open(mp, "w", encoding="utf-8").write(m)
    entry = {"schema": "hh-round9-amendment/1", **e}
    entry.setdefault("prev_sha256", prev)
    line = json.dumps(entry, ensure_ascii=False, sort_keys=True)
    lines.append(line)
    prev = hashlib.sha256(line.encode("utf-8")).hexdigest()
open(f"{plan}/2026-12-24_round9-amendments.jsonl", "w", encoding="utf-8").write(
    "".join(ln + "\n" for ln in lines))
