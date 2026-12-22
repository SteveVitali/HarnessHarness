#!/usr/bin/env bash
# check-gap-dx1.sh — the committed GAP-DX1 records without a build (R8.35; REQ-LA-216/217/224,
# REQ-LB-309). `cargo test -p hharness-runner --test r8_35` recomputes them through the emitter.
set -euo pipefail
cd "$(dirname "$0")/.."
Q=docs/build/reports/2026-12-16-gap-dx1-quote.json D=scripts/gce-backend/declarations/gap-dx1.json
diff <(python3 -I scripts/gce-backend/receipt_lib.py quote $D .) "${Q/quote/compute-quote}"
# GATE-G46's stamped sibling (R8.36 review, coordinator ruling 2026-12-21): the frozen
# declaration stays byte-for-byte; the sibling must price the same quote and validate.
G=scripts/gce-backend/declarations/gap-dx1-g46.json
if [ -f "$G" ]; then
  python3 -I scripts/gce-backend/validate_decl.py "$G" >/dev/null
  diff <(python3 -I scripts/gce-backend/receipt_lib.py quote "$G" .) "${Q/quote/compute-quote}"
fi
python3 -I - "$Q" <<'PY'
import glob, hashlib, json, sys
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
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
for p in glob.glob("docs/build/reports/*gap-dx1-authorization.json"):
    assert sha(quote) in open(p).read(), f"{p} does not pin the quote"
# The sibling differs from the frozen declaration only in the GATE-G46 stamp, the
# authorized model line and the runner commit the window stages.
G = "scripts/gce-backend/declarations/gap-dx1-g46.json"
if glob.glob(G):
    frozen, sib = load("scripts/gce-backend/declarations/gap-dx1.json"), load(G)
    signed = "908268c866e8505ca4b42dd4fe934219735b248c3573e675a6c23cb88036c2f5"
    assert f"verbatim_sha256 `{signed}`" in open("docs/build/readouts/GATE-G46.md").read()
    assert sib["authorization"]["verbatim_sha256"] == signed, "sibling: not the GATE-G46 stamp"
    assert sib["model_line"] == sib["authorization"]["model_line"] == "authorized"
    for d in (frozen, sib):
        d["authorization"].pop("verbatim_sha256"); d["authorization"].pop("model_line")
        d.pop("model_line"); d["runner"].pop("commit")
    assert frozen == sib, "sibling differs from the frozen declaration beyond the stamp"
print(f"check-gap-dx1: {len(pins)} pins, the quote and the selection hold")
PY
