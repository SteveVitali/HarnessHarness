#!/usr/bin/env bash
# A verify leg's anchor must exist in its row's contract (R8.2 carries
# REQ-LC-028's verify leg).
set -euo pipefail
python3 - "$1" <<'PY'
import sys
p = f"{sys.argv[1]}/docs/tickets/347_R8.2__record-corrections.md"
t = open(p).read()
a = '<a id="ac-r8-2-verify-req-lc-028">'
assert a in t
open(p, "w").write(t.replace(a, "", 1))
PY
