#!/usr/bin/env bash
# Round 9 at its registration boundary (R9.2): with GATE-G50 not yet recorded
# PASSED (its decision and pre-authorization rows and the R9.1/R9.2 landings
# removed) the guard passes and routes HOLD on GATE-G50.
set -euo pipefail
python3 - "$1" <<'PY'
import re, sys
root = sys.argv[1]
drop = {"GATE-G50", "R9.1", "R9.2"}
cells = lambda ln: [c.strip() for c in ln.strip().strip("|").split("|")]
lp = f"{root}/docs/build/LEDGER.md"
t = open(lp).read()
for key, val in (("nextTicket", "GATE-G50"), ("lastCompleted", "DOC8.1")):
    t, n = re.subn(rf"(?m)^({key}:\s+)\S.*$", rf"\g<1>{val}", t, count=1)
    assert n == 1, key
t = "\n".join(ln for ln in t.split("\n")
              if not (ln.startswith("|") and len(cells(ln)) > 1 and cells(ln)[1] in drop))
open(lp, "w").write(t)
ip = f"{root}/docs/build/BUILD_INDEX.md"
rows = [ln for ln in open(ip) if not (ln.startswith("|") and len(cells(ln)) > 1
                                      and cells(ln)[1] in drop)]
open(ip, "w").writelines(rows)
PY
