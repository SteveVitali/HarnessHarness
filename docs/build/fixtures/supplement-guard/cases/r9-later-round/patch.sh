#!/usr/bin/env bash
# A Round-10 id may appear in Round 9 only as a skeleton (LATER_ROUND_ID9).
set -euo pipefail
python3 - "$1" <<'PY'
import sys, re
ROOT = sys.argv[1]
p = f"{ROOT}/docs/tickets/00_MANIFEST.md"
t = open(p).read()
m = re.search(r"^\| 425 \| `425_DOC9.1__docs.md` \|[^\n]*$", t, re.M)
assert m
t = t.replace(m.group(0), m.group(0) +
    "\n| 425z | `425z_R10.1__next-round.md` | Round 9 | ticket | next round | — |", 1)
open(p, "w").write(t)
open(f"{ROOT}/docs/tickets/425z_R10.1__next-round.md", "w").write(
    "# R10.1\n- **Depends on:** DOC9.1\n- **Run:** `implement-spec`\n")
PY
