#!/usr/bin/env bash
# Control for l-unused-dependency: the same unlanded R8.1 without the
# `unused{…}` cell is the first unlanded row → [nextticket].
set -euo pipefail
python3 - "$1" <<'PY'
import sys, re
ROOT = sys.argv[1]
ip = f"{ROOT}/docs/build/BUILD_INDEX.md"
rows = [ln for ln in open(ip) if not re.match(r"^\| \S+ \| R8\.1 \|", ln)]
open(ip, "w").writelines(rows)
PY
