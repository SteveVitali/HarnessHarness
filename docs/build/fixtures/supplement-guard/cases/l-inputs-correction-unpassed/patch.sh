#!/usr/bin/env bash
# AC-13: a correction-only insert whose own gate is NOT recorded PASSED may
# not change the input set.
set -euo pipefail
python3 - "$1" <<'PY'
import sys, re
ROOT = sys.argv[1]
GATED = True
p = f"{ROOT}/docs/tickets/00_MANIFEST.md"
t = open(p).read()
m = re.search(r"^\| 387 \| `387_R8.33__day7-closeout.md` \|[^\n]*$", t, re.M)
assert m
rows = ["| 387y | `387y_GATE-G45a__correction.md` | Round 8 | gate | correction-only publication gate (fixture) | STOP |"] if GATED else []
rows.append("| 387z | `387z_R8.33a__correction.md` | Round 8 | ticket | correction-only re-mint (fixture) | — |")
t = t.replace(m.group(0), m.group(0) + "\n" + "\n".join(rows), 1)
open(p, "w").write(t)
if GATED:
    open(f"{ROOT}/docs/tickets/387y_GATE-G45a__correction.md", "w").write(
        "# GATE-G45a (fixture)\n- **Depends on:** R8.33\n\n## Criterion (verbatim from the spec)\n\n(fixture)\n")
open(f"{ROOT}/docs/tickets/387z_R8.33a__correction.md", "w").write(
    "# R8.33a (fixture)\n- **Depends on:** " + ("GATE-G45a" if GATED else "R8.33") +
    "\n- **Run:** `implement-spec`\n")
if False:  # gate present, no PASSED decision row
    lp = f"{ROOT}/docs/build/LEDGER.md"
    lt = open(lp).read()
    m = re.search(r"^## GATE DECISIONS\n.*?(?=\n\n## )", lt, re.S | re.M)
    row = ('| 2026-01-10T00:00:00Z | GATE-G45a | correction-only gate (fixture) | disposition | '
           '"approve the correction" (fixture) | **PASSED** | decision |')
    open(lp, "w").write(lt[:m.end()] + "\n" + row + lt[m.end():])
PY
bash "$(dirname "$0")/../../git-scratch.sh" "$1" "R8.33a: correction-only re-mint (fixture)"
