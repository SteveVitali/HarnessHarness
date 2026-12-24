#!/usr/bin/env bash
# F-05 pass half: R9.9 fleshed after GATE-G53 is recorded PASSED (a fixture decision row) is accepted.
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
python3 - "$1" <<'PY'
import re, sys
lp = f"{sys.argv[1]}/docs/build/LEDGER.md"
lt = open(lp).read()
m = re.search(r"^## GATE DECISIONS\n.*?(?=\n\n## )", lt, re.S | re.M)
row = ('| 2026-01-10T00:00:00Z | GATE-G53 | re-run spend gate (fixture) | decision | '
       '"authorize the fixture window" (fixture) | **PASSED** | decision |')
open(lp, "w").write(lt[:m.end()] + "\n" + row + lt[m.end():])
PY
