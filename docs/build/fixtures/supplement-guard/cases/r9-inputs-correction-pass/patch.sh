#!/usr/bin/env bash
# OQ-3/OQ-4 read for Round 9: a correction-only insert whose own correction
# gate is recorded PASSED may change the input set.
set -euo pipefail
python3 - "$1" <<'PY'
import sys, re
ROOT = sys.argv[1]
p = f"{ROOT}/docs/tickets/00_MANIFEST.md"
t = open(p).read()
m = re.search(r"^\| 425 \| `425_DOC9.1__docs.md` \|[^\n]*$", t, re.M)
assert m
t = t.replace(m.group(0), m.group(0) +
    "\n| 425y | `425y_GATE-G54a__correction.md` | Round 9 | gate | correction-only publication gate (fixture) | STOP |"
    "\n| 425z | `425z_R9.11a__correction.md` | Round 9 | ticket | correction-only re-mint (fixture) | — |", 1)
open(p, "w").write(t)
open(f"{ROOT}/docs/tickets/425y_GATE-G54a__correction.md", "w").write(
    "# GATE-G54a (fixture)\n- **Depends on:** DOC9.1\n\n## Criterion (verbatim from the authority)\n\n(fixture)\n")
open(f"{ROOT}/docs/tickets/425z_R9.11a__correction.md", "w").write(
    "# R9.11a (fixture)\n- **Depends on:** GATE-G54a\n- **Run:** `implement-spec`\n")
lp = f"{ROOT}/docs/build/LEDGER.md"
lt = open(lp).read()
m = re.search(r"^## GATE DECISIONS\n.*?(?=\n\n## )", lt, re.S | re.M)
row = ('| 2026-01-10T00:00:00Z | GATE-G54a | correction-only gate (fixture) | disposition | '
       '"approve the round-9 correction" (fixture) | **PASSED** | decision |')
open(lp, "w").write(lt[:m.end()] + "\n" + row + lt[m.end():])
PY
bash "$(dirname "$0")/../../git-scratch.sh" "$1" "R9.11a: correction-only re-mint (fixture)"
