#!/usr/bin/env bash
# F-05: the re-run window R9.9 fleshed (kind ticket, Run line, banner gone) before its spend gate GATE-G53 is recorded PASSED is paid-body — and not skeleton-body.
set -euo pipefail
python3 - "$1" <<'PY'
import re, sys
root = sys.argv[1]
f = "415_R9.9__dx1-rerun-window.md"
mp = f"{root}/docs/tickets/00_MANIFEST.md"
m = open(mp).read()
old = f"| `{f}` | Round 9 | skeleton |"
assert old in m
open(mp, "w").write(m.replace(old, f"| `{f}` | Round 9 | ticket |", 1))
cp = f"{root}/docs/tickets/{f}"
c = open(cp).read()
c2 = c.replace("**Kind:** skeleton", "**Kind:** ticket", 1)
c2 = re.sub(r"(?m)^(- \*\*Depends on:\*\*[^\n]*\n)", r"\1- **Run:** `implement-spec spec=docs/tickets/" + f + "`\n", c2, count=1)
c2 = re.sub(r"(?ms)^> Skeleton only — the body is written after .*?\n\n", "", c2, count=1)
assert c2 != c and "Skeleton only" not in c2 and "**Run:**" in c2
open(cp, "w").write(c2)
PY
