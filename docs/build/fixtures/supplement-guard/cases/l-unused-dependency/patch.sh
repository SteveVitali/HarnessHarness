#!/usr/bin/env bash
# AC-7 (REQ-LH-012): R8.2 depends on R8.1; with R8.1 unlanded but its gate cell
# `unused{fixture}`, the dependency counts as dispositioned → R8.2 dispatches.
set -euo pipefail
python3 - "$1" <<'PY'
import sys, re
ROOT = sys.argv[1]
ip = f"{ROOT}/docs/build/BUILD_INDEX.md"
rows = [ln for ln in open(ip) if not re.match(r"^\| \S+ \| R8\.1 \|", ln)]
open(ip, "w").writelines(rows)
p = f"{ROOT}/docs/tickets/00_MANIFEST.md"
t = open(p).read()
old = "| Guard 1.2.0 for Round 8 + GATE-G39 decision restatement + baseline amendments + fixture batteries green | — |"
assert old in t
open(p, "w").write(t.replace(old, old[:-len("| — |")] + "| unused{fixture} |", 1))
PY
