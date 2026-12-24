#!/usr/bin/env bash
# F-05: a Run line alone fleshes a skeleton. R9.10 (manifest kind still
# skeleton, banner kept, so the gate comes from the banner: GATE-G53) gains a
# Run line before GATE-G53 is recorded PASSED: skeleton-body, not paid-body
# (its live stage is offline-only, not operator-gated by the spend gate).
set -euo pipefail
python3 - "$1" <<'PY'
import re, sys
p = f"{sys.argv[1]}/docs/tickets/417_R9.10__dx1-rerun-fold.md"
t = open(p).read()
t2 = re.sub(r"(?m)^(- \*\*Depends on:\*\*[^\n]*\n)",
            r"\1- **Run:** `implement-spec spec=docs/tickets/417_R9.10__dx1-rerun-fold.md`\n", t, count=1)
assert t2 != t and "the body is written after **GATE-G53**" in t2
open(p, "w").write(t2)
PY
