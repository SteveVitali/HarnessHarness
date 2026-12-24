#!/usr/bin/env bash
# Review § 3 item 7: a Round-9 marker's `> "…"` criterion quote must appear in
# its authority (the GATE DECISIONS rows its section cites by timestamp, or
# the launch spec). GATE-G50's worker quote is altered.
set -euo pipefail
python3 - "$1" <<'PY'
import sys
p = f"{sys.argv[1]}/docs/tickets/402_GATE-G50__registration.md"
t = open(p).read()
old = '> "the tickets will be done with opus 5.5 1M on high.'
assert old in t
open(p, "w").write(t.replace(old, '> "the tickets will be done with opus 5.5 1M on low.', 1))
PY
