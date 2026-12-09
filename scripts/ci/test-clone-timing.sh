#!/usr/bin/env bash
# test-clone-timing.sh — R8.29 self-test for scripts/launch/clone-timing.sh
# (REQ-LE-128, REQ-LE-129; note 56 F8; ADR-0487), registered in ci.yml's
# "CI scripts self-test" step. No clone, build or network: a synthetic
# record built from HHT sample lines through the tool's own parser
# validates, and each mutation fails it (a missing cell, too few samples,
# a failed sample, a missing asserted output, an unrecorded load, a total
# that is not its phases, an edited summary, a stated range that no longer
# brackets the medians); summarize recomputes the derived fields and
# leaves the samples alone; the release-under-five-minutes flag needs both
# platforms; the tool's run-block extraction and the sample script's awk
# extraction give the same README lines, with no build line; and every
# committed clone-timing record passes `check`.
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
TOOL="$ROOT/scripts/launch/clone-timing.sh"
FAIL=0
say() { printf 'test-clone-timing: %s\n' "$*"; }
bad() { printf 'test-clone-timing: FAIL — %s\n' "$*" >&2; FAIL=1; }
TMP="$(mktemp -d "${TMPDIR:-/tmp}/clone-timing-fix.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT
export PYTHONDONTWRITEBYTECODE=1

python3 - "$ROOT/scripts/launch" "$TMP" <<'PY' || FAIL=1
import copy, json, sys
sys.path.insert(0, sys.argv[1])
import clonetiming as C

def hht(path, base, i):
    """HHT lines of one sample whose phases add up to known values."""
    t, out = 1000.0, ["HHT info uname Test", "HHT info cpus 4"]
    for k in C.PHASES[path]:
        d = base[k] + i
        out.append("HHT phase %s %.3f %.3f 0" % (k, t, t + d))
        t += d
    for j, n in enumerate(C.NEEDLES[path], 1):
        out.append("HHT assert %d 1 xx %s yy" % (j, n))
    if path == "release":
        out.append("HHT size archive 14336")
    else:
        out += ["HHT size git %d" % (26624 if path == "code-only" else 2048000),
                "HHT size checkout 106496", "HHT info commit " + "c" * 40]
    return "\n".join(out)

BASE = {"release": dict(download=1, verify=0.2, extract=0.3, run=0.5),
        "full": dict(clone=30, toolchain=5, build=100, run=2),
        "code-only": dict(clone=5, toolchain=5, build=95, run=2)}
cells = []
for plat in C.PLATFORMS:
    for path in C.PATHS:
        ss = [C.sample_doc(path, C.parse_sample(hht(path, BASE[path], i)), 0,
                           "2026-12-09T00:00:00Z", 2.0 + i, 3.0 + i)
              for i in range(3)]
        cells.append({"platform": plat, "path": path, "samples": ss,
                      "summary": C.cell_summary(path, ss)})
rec = {"schema": C.SCHEMA, "protocol": {"samples_per_cell": 3},
       "cells": cells, "hosts": {"linux": {"digest": "rust@sha256:" + "a" * 64}},
       "ci": {"run_id": 1, "duration_s": 90, "conclusion": "success"}}
rec["summary"] = {"docs": C.docs_values(cells), "failed_samples": 0}
fails = 0
def expect(label, errs, want=None):
    global fails
    ok = (not errs) if want is None else any(want in e for e in errs)
    print("test-clone-timing: %s  %s" % ("ok " if ok else "FAIL —", label))
    if not ok:
        print("test-clone-timing:   got %s" % errs[:3], file=sys.stderr)
        fails += 1
expect("a synthetic six-cell record validates", C.validate(rec))
d = rec["summary"]["docs"]
expect("docs range 1 to 3 minutes, release under five minutes",
       [] if (d["source_low_min"], d["source_high_min"],
              d["release_under_five_min"]) == (1, 3, True) else [str(d)])
expect("the docs table: one row per cell, integers only (the trace binds "
       "no float)", [] if len(d["table"]) == 6 and all(
           isinstance(v, int) for r in d["table"] for k, v in r.items()
           if k not in ("platform", "path")) else [str(d["table"][:1])])
json.dump(rec, open(sys.argv[2] + "/good.json", "w"))

def mut(label, f, want):
    r = copy.deepcopy(rec)
    f(r)
    expect(label, C.validate(r), want)
mut("a missing cell", lambda r: r["cells"].pop(), "every platform")
mut("two samples per cell", lambda r: r["protocol"].update(
    samples_per_cell=2), "< 3")
mut("a failed sample", lambda r: r["cells"][1]["samples"][0].update(rc=1),
    "exit 1")
mut("a missing asserted output", lambda r: r["cells"][2]["samples"][1][
    "asserted"][3].update(found=False), "asserted output")
mut("an unrecorded load", lambda r: r["cells"][0]["samples"][2][
    "load_1m"].pop("after"), "host load")
mut("a total that is not its phases", lambda r: r["cells"][4][
    "samples"][0].update(total_s=1.0), "!= its phases")
mut("an edited cell median", lambda r: r["cells"][5]["summary"].update(
    median_s=1.0), "does not recompute")
mut("an edited stated range", lambda r: r["summary"]["docs"].update(
    source_high_min=2), "does not recompute")
mut("no CI x86-64 citation", lambda r: r.update(ci=None), "ci:")
mut("no container digest", lambda r: r["hosts"]["linux"].pop("digest"),
    "digest")
mut("source samples of two commits", lambda r: r["cells"][1]["samples"][0][
    "info"].update(commit="d" * 40), "commit(s)")
mut("summary.docs null", lambda r: r["summary"].update(docs=None),
    "does not recompute")
# a failed sample: no crash, no figure, and the record says why
bad_s = C.sample_doc("full", C.parse_sample(
    "HHT phase clone 1.0 2.0 0\nHHT phase toolchain 2.0 3.0 0\n"
    "HHT phase build 3.0 9.0 101\nHHT tail build error[E0425]"), 1,
    "2026-12-09T00:00:00Z", 2.0, 2.0)
r = copy.deepcopy(rec)
r["cells"][1]["samples"][0] = bad_s
r["cells"][1]["summary"] = C.cell_summary("full", r["cells"][1]["samples"])
expect("a failed sample gives its cell no summary and the run no docs values",
       [] if r["cells"][1]["summary"] is None and
       C.docs_values(r["cells"]) is None else ["figures stated"])
r["summary"]["docs"] = C.docs_values(r["cells"])
expect("a record with a failed sample is invalid, not a crash",
       C.validate(r), "exit 1")
r = copy.deepcopy(rec)
r["cells"] = [c for c in r["cells"]
              if not (c["platform"] == "linux" and c["path"] == "release")]
expect("one platform's release cannot claim under five minutes",
       [] if C.docs_values(r["cells"])["release_under_five_min"] is False
       else ["flag set"])
r = copy.deepcopy(rec)
r["cells"] = [c for c in r["cells"] if c["path"] != "release"]
expect("a run without a release cell states nothing",
       [] if C.docs_values(r["cells"]) is None else ["values stated"])
sys.exit(1 if fails else 0)
PY

out=$(bash "$TOOL" check "$TMP/good.json" 2>&1) && say "ok  check passes the synthetic record" \
  || bad "check on the synthetic record: $out"
python3 -c 'import json, sys; r = json.load(open(sys.argv[1])); r["cells"][0]["samples"][0]["rc"] = 2
json.dump(r, open(sys.argv[2], "w"))' "$TMP/good.json" "$TMP/bad.json"
rc=0; bash "$TOOL" check "$TMP/bad.json" >/dev/null 2>&1 || rc=$?
[ "$rc" -eq 1 ] && say "ok  check fails a record with a failed sample" \
  || bad "check on a failed sample: rc $rc"

# summarize recomputes the derived fields and leaves the samples alone
python3 -c 'import json, sys; r = json.load(open(sys.argv[1])); r["cells"][3]["summary"]["median_s"] = 1.0
r["summary"]["docs"]["source_high_min"] = 9; json.dump(r, open(sys.argv[2], "w"))' "$TMP/good.json" "$TMP/sum.json"
if bash "$TOOL" summarize "$TMP/sum.json" >/dev/null 2>&1 && python3 -c 'import json, sys
a, b = (json.load(open(x)) for x in sys.argv[1:])
assert [c["samples"] for c in a["cells"]] == [c["samples"] for c in b["cells"]]
assert a["summary"]["docs"] == b["summary"]["docs"] and "summarized" in b["summary"]' "$TMP/good.json" "$TMP/sum.json"; then
  say "ok  summarize recomputes the derived fields from unchanged samples"
else
  bad "summarize"
fi

# the tool's extraction and the sample script's awk agree on the README
bash "$TOOL" run-block "$ROOT/README.md" > "$TMP/py.sh"
# (the awk is taken from the sample script itself, so a change to it is tested)
python3 -c 'import re, sys; sys.path.insert(0, sys.argv[1]); import clonetiming as C
m = re.search(r"^  (awk .*?> \"\$W/block\.sh\")$", C.SAMPLE_SH, re.S | re.M)
print(m.group(1).replace("\"$W/block.sh\"", "\"$OUT\"").replace("README.md", "\"$README\""))' \
  "$ROOT/scripts/launch" > "$TMP/extract.sh"
OUT="$TMP/awk.sh" README="$ROOT/README.md" bash "$TMP/extract.sh"
# (blank lines aside: the tool trims the block's leading and trailing ones)
if [ -s "$TMP/py.sh" ] && diff -q <(grep -v '^[[:space:]]*$' "$TMP/py.sh") \
    <(grep -v '^[[:space:]]*$' "$TMP/awk.sh") >/dev/null \
    && ! grep -q 'cargo build' "$TMP/py.sh" && grep -q 'hh' "$TMP/py.sh"; then
  say "ok  run-block and the sample script extract the same quickstart lines"
else
  bad "run-block extraction: $(diff "$TMP/py.sh" "$TMP/awk.sh" | head -5)"
fi

n=0
for rec in "$ROOT"/docs/build/reports/launch/*-clone-timing.json; do
  [ -e "$rec" ] || continue
  n=$((n + 1))
  out=$(bash "$TOOL" check "$rec" 2>&1) && say "ok  committed ${rec#"$ROOT"/} is valid" \
    || bad "committed ${rec#"$ROOT"/}: $out"
done
[ "$n" -gt 0 ] || bad "no committed clone-timing record"

[ "$FAIL" -eq 0 ] && say "PASS" || { say "FAILED"; exit 1; }
