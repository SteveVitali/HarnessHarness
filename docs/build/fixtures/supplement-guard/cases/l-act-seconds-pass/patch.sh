#!/usr/bin/env bash
# Act-readout leg (REQ-LD-150, REQ-LH-006): UTC stamps compare as times, with or without seconds (10:05Z precedes 10:05:30Z).
set -euo pipefail
python3 - "$1" <<'PY'
import sys, hashlib
ROOT = sys.argv[1]
def conf(acts, utc, words, sha=None):
    sha = sha or hashlib.sha256(words.encode()).hexdigest()
    return (f"- **act-confirmation** acts: {acts} · utc: {utc} · operator: the operator · "
            f"channel: structured-question dialog · verbatim: \"{words}\" · verbatim_sha256: {sha}")
def execd(act, utc, cmd):
    return f"- **act-executed** act: {act} · utc: {utc} · command: `{cmd}` · after-state: read back"
def frozen(act, cmd):
    return f"- **act-frozen** act: {act} · command: `{cmd}`"
def write(*lines):
    open(f"{ROOT}/docs/build/readouts/GATE-G44.md", "w").write(
        "# GATE-G44 readout (fixture)\nStatus: PENDING\n\n" + "\n".join(lines) + "\n")
write(frozen("REL-2", "git push origin v0.2.0"), conf("REL-2", "2026-01-01T10:05Z", "confirm REL-2"), execd("REL-2", "2026-01-01T10:05:30Z", "git push origin v0.2.0"))
PY
