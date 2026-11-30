#!/usr/bin/env bash
# A Round-9 id may appear in Round 8 only as a skeleton (LATER_ROUND_ID).
set -euo pipefail
python3 - "$1" <<'PY'
import sys, re
ROOT = sys.argv[1]
p = f"{ROOT}/docs/tickets/00_MANIFEST.md"
t = open(p).read()
m = re.search(r"^\| 401 \| `401_DOC8.1__docs.md` \|[^\n]*$", t, re.M)
assert m
t = t.replace(m.group(0), m.group(0) +
    "\n| 401z | `401z_R9.1__next-round.md` | Round 8 | ticket | next round | — |", 1)
open(p, "w").write(t)
open(f"{ROOT}/docs/tickets/401z_R9.1__next-round.md", "w").write(
    "# R9.1\n- **Depends on:** DOC8.1\n- **Run:** `implement-spec`\n")
PY
