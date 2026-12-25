#!/usr/bin/env bash
# check-gap-dx1.sh — the committed GAP-DX1 records without a build (R8.35; REQ-LA-216/217/224,
# REQ-LB-309). `cargo test -p hharness-runner --test r8_35` recomputes them through the emitter.
set -euo pipefail
cd "$(dirname "$0")/.."
Q=docs/build/reports/2026-12-16-gap-dx1-quote.json D=scripts/gce-backend/declarations/gap-dx1.json
diff <(python3 -I scripts/gce-backend/receipt_lib.py quote $D .) "${Q/quote/compute-quote}"
# The stamped siblings, GATE-G46's (R8.36 review, coordinator ruling 2026-12-21) and
# GATE-G49's (R8.36a; written by R8.36b's Stage 0, ADR-0502): the frozen declaration
# stays byte-for-byte; each sibling must price the same quote and validate.
# HH_GAP_DX1_G49_DECL / _READOUT name stand-ins (the R8.36a battery only).
export G49="${HH_GAP_DX1_G49_DECL:-scripts/gce-backend/declarations/gap-dx1-g49.json}"
export R49="${HH_GAP_DX1_G49_READOUT:-docs/build/readouts/GATE-G49.md}"
for G in scripts/gce-backend/declarations/gap-dx1-g46.json "$G49"; do
  [ -f "$G" ] || continue
  python3 -I scripts/gce-backend/validate_decl.py "$G" >/dev/null
  diff <(python3 -I scripts/gce-backend/receipt_lib.py quote "$G" .) "${Q/quote/compute-quote}"
done
python3 -I - "$Q" <<'PY'
import glob, hashlib, importlib.util, json, os, re, sys
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
_spec = importlib.util.spec_from_file_location("gate_status", "docs/build/tools/gate_status.py")
GS = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(GS)  # the one Status reader
load = lambda p: json.load(open(p))
quote = sys.argv[1]
name = lambda n: quote.replace("quote", n)
prereg, inputs, selection = map(load, map(name, ("prereg", "quote-inputs", "selection")))
for p in (quote, name("prereg"), name("quote-inputs"), name("selection")):
    assert open(p.replace(".json", ".sha256")).read() == f"{sha(p)}  {p}\n", p
pins = [*prereg["pins"].values(), *inputs["pins"].values(), *(i["pin"] for i in selection["inputs"])]
for pin in pins:
    assert sha(pin["path"]) == pin["sha256"], f"{pin['path']} changed after it was pinned"
assert prereg["pins"]["quote"]["path"] == quote
assert prereg["design"]["root_cap_micros"] == inputs["envelope"]["model_micros"] == 14_000_000
design = load(prereg["pins"]["design"]["path"])["design"]
assert {k: v for k, v in prereg["design"].items() if k not in ("seed", "arms")} == design
# The instruction texts are those the P2 and P4 cells were given.
given = {tuple(l.split()) for f in glob.glob("docs/build/reports/compute/harvest/*/MANIFEST.sha256")
         for l in open(f) if l.endswith("/instruction.md\n")}
for t in selection["tasks"]:
    seen = {h for h, p in given if f"-{t['task']}" in p}
    assert seen <= {t["instruction_sha256"]}, f"{t['task']}: another instruction text"
# REQ-LB-309: never a site input, and an authorization pins the quote.
assert not [i for i in load("scripts/site/config/inputs.json")["inputs"]
            if "gap-dx1" in i["path"] and "quote" in i["path"]]
for p in glob.glob("docs/build/reports/*gap-dx1-authorization*.json"):
    assert sha(quote) in open(p).read(), f"{p} does not pin the quote"
# A sibling differs from the frozen declaration only in its gate's stamp (GATE-G46, or
# GATE-G49 with its readout and, for a fresh project, the project id), the authorized
# model line and the runner commit the window stages.
signed46 = "908268c866e8505ca4b42dd4fe934219735b248c3573e675a6c23cb88036c2f5"
for G, gate, readout in (("scripts/gce-backend/declarations/gap-dx1-g46.json", "GATE-G46",
                          "docs/build/readouts/GATE-G46.md"),
                         (os.environ["G49"], "GATE-G49", os.environ["R49"])):
    if not glob.glob(G):
        continue
    frozen, sib = load("scripts/gce-backend/declarations/gap-dx1.json"), load(G)
    signed = sib["authorization"]["verbatim_sha256"]
    text = open(readout).read()
    assert gate == "GATE-G49" or signed == signed46, "sibling: not the GATE-G46 stamp"
    assert f"verbatim_sha256 `{signed}`" in text.partition("## Signature")[2], f"{G}: not {gate}'s signature"
    assert GS.readout_status(text) == "PASSED", f"{gate} is not recorded PASSED"
    assert sib["model_line"] == sib["authorization"]["model_line"] == "authorized"
    if gate == "GATE-G49":
        assert (sib["authorization"]["gate"], sib["authorization"]["readout_path"]) == (gate, readout)
        for d in (frozen, sib):
            d["authorization"].pop("gate"); d["authorization"].pop("readout_path"); d.pop("project_id")
    for d in (frozen, sib):
        d["authorization"].pop("verbatim_sha256"); d["authorization"].pop("model_line")
        d.pop("model_line"); d["runner"].pop("commit")
    assert frozen == sib, f"{G} differs from the frozen declaration beyond the stamp"
# R8.36a: a committed GAP-DX1 harvest holds the bytes its latest harvest receipt pins, so
# a later window's copy can never overwrite R8.36's (docs/build/reports/compute/harvest/dx1-dx1).
latest = {}
for p in sorted(glob.glob("docs/build/reports/compute/*-dx1-*-harvest.json")):
    h = load(p)["harvest"]
    latest[os.path.basename(os.path.dirname(h["manifest"]["path"]))] = h
for key, h in latest.items():
    for m, f in (("manifest", "MANIFEST.sha256"), ("journald", "journald.log"), ("serial", "serial.log")):
        c = f"docs/build/reports/compute/harvest/{key}/{f}"
        if os.path.isdir(os.path.dirname(c)):  # a committed copy keeps every pinned member
            assert os.path.exists(c) and sha(c) == h[m]["sha256"], f"{c}: not the bytes its receipt pins"
print(f"check-gap-dx1: {len(pins)} pins, the quote and the selection hold")
PY
# R8.36a self-test of the GATE-G49 sibling leg over stand-ins (R8.36b's Stage 0 writes
# the real sibling): the planned one passes; one wider than its stamp, or one whose gate
# is not recorded PASSED, refuses.
[ -n "${HH_GAP_DX1_SELFTEST:-}" ] && exit 0
S="$(mktemp -d)"; trap 'rm -rf "$S"' EXIT
python3 -I - "$S" <<'PY'
import json, sys
d, s = json.load(open("scripts/gce-backend/declarations/gap-dx1.json")), sys.argv[1]
d["authorization"].update(gate="GATE-G49", readout_path=s + "/GATE-G49.md", verbatim_sha256="6" * 64,
                          model_line="authorized")
d.update(model_line="authorized", project_id="hh-dx1-0a1b2c")
d["runner"]["commit"] = "b" * 40
json.dump(d, open(s + "/ok.json", "w"))
json.dump(dict(d, last_model_call_utc="2026-12-22T03:00:00Z"), open(s + "/wide.json", "w"))
open(s + "/GATE-G49.md", "w").write("Status: PASSED\n## Signature\nverbatim_sha256 `" + "6" * 64 + "`\n")
PY
g49() { HH_GAP_DX1_SELFTEST=1 HH_GAP_DX1_G49_DECL="$S/$1" HH_GAP_DX1_G49_READOUT="$S/GATE-G49.md" \
  bash scripts/check-gap-dx1.sh >/dev/null 2>&1; }
g49 ok.json || { echo "check-gap-dx1: self-test: the planned GATE-G49 sibling refused" >&2; exit 1; }
! g49 wide.json || { echo "check-gap-dx1: self-test: a sibling wider than its stamp passed" >&2; exit 1; }
sed 's/^Status: PASSED/Status: PENDING/' "$S/GATE-G49.md" > "$S/p" && mv "$S/p" "$S/GATE-G49.md"
! g49 ok.json || { echo "check-gap-dx1: self-test: a sibling of an unpassed gate passed" >&2; exit 1; }
echo "check-gap-dx1: the GATE-G49 sibling leg holds over 3 stand-ins"
