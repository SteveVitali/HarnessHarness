#!/usr/bin/env bash
# The act-readout legs run under round 9: an executed act in a Round-9
# readout must cite a prior per-act confirmation enumerating it.
set -euo pipefail
python3 - "$1" <<'PY'
import sys
p = f"{sys.argv[1]}/docs/build/readouts/GATE-G50.md"
t = open(p).read()
t += ("\n- **act-frozen** act: R9X-1 · command: `echo fixture`\n"
      "- **act-executed** act: R9X-1 · utc: 2026-12-24T08:00:00Z · command: `echo fixture`\n")
open(p, "w").write(t)
PY
