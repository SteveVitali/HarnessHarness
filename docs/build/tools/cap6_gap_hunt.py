#!/usr/bin/env python3
"""cap6_gap_hunt.py — independent whole-round capstone gap hunt (records-in).

One hunter, three round profiles (CC1; contract 398 deliverable 1, split
review SR-20; contract 422 deliverable 1):

  --round 6   CAP6.1's REQ-X hunt (2026-11-19), unchanged in substance.
              Its outputs (docs/build/reports/round6/COVERAGE_MATRIX.csv and
              docs/build/reports/2026-11-19-cap6.1-gap-hunt.json) are frozen
              records: this mode writes only under --out-dir and refuses to
              rewrite them in place.
  --round 8   CAP8.1's REQ-L hunt (2026-12-23): the 522-id launch register,
              docs/build/reports/round8/COVERAGE_MATRIX.csv and
              docs/build/reports/2026-12-23-cap8.1-gap-hunt.json.
              Frozen too: --out-dir is required.
  --round 9   CAP9.1's hunt (2026-12-31): the Round-9 register's frozen base
              plus its append-only amendments record (REQ-L ids, DF rows and
              doc gaps), docs/build/reports/round9/COVERAGE_MATRIX.csv and
              docs/build/reports/2026-12-31-cap9.1-gap-hunt.json.

Parses only committed build records: the coverage register JSON,
BUILD_INDEX, LEDGER (CURRENT STATE + GATE DECISIONS + OPEN FINDINGS),
DEFERRALS.md (through scripts/deferrals-open.sh), readouts, reports,
publication records, .sha256 sidecars, the shared-decision table, landed
tests (git grep) and git history. Never reads docs/build/runs/* — verdicts
are computed records-in; the matrix cites run/pr ledgers only as
landed-evidence anchors whose existence (not prose) is checked.
Round 8 also reads the CAP8.1 reconciliation record (the writer's
reconciliation of the fresh-context checkers' verdicts with this hunter's
draft); its verdicts pass the same mechanical BM-VERDICT-01 checks.
Read-only over build state: writes only its own artifacts.
"""
import csv
import glob
import hashlib
import importlib.util
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))
REG = "docs/build/planning/2026-11-07_round6-coverage.json"
INDEX = "docs/build/BUILD_INDEX.md"
LEDGER = "docs/build/LEDGER.md"
DEFERRALS = "docs/tickets/DEFERRALS.md"
MANIFEST = "docs/tickets/00_MANIFEST.md"
READOUTS = "docs/build/readouts"
REPORTS = "docs/build/reports"
DECOMP = "docs/build/planning/2026-11-07_round6-decomposition.md"
MATRIX_OUT = "docs/build/reports/round6/COVERAGE_MATRIX.csv"
PACKET_OUT = "docs/build/reports/2026-11-19-cap6.1-gap-hunt.json"


def _load_beside(name):
    """A stdlib module beside this file (CC1; works under `python3 -I`)."""
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), name + ".py")
    spec = importlib.util.spec_from_file_location(name, here)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# the one readout-Status / GATE DECISIONS reader (R9.5, ADR-0512; F-04)
gate_status = _load_beside("gate_status")

FINDINGS = []
CHECKS = []


def find(sev, chk, summary, evidence, home):
    FINDINGS.append({"severity": sev, "check": chk, "summary": summary,
                     "evidence": evidence, "owed_home": home})


def check(cid, name, verdict, detail):
    CHECKS.append({"check": cid, "name": name, "verdict": verdict,
                   "detail": detail})


def read(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return f.read()


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------- verdict model ----------------
# required_domain maps the register's acceptance layer to a BM-STATUS-01 rung:
#   D -> engineered, E -> engineered, R -> recorded-execution, P -> public
# achieved ordering: engineered < fixture-verified < recorded-execution
#                    < live-executed(ADR-0363) < public  (human-completed orthog.)
DOMAIN_RANK = {"engineered": 1, "fixture-verified": 2,
               "recorded-execution": 3, "live-executed": 4, "public": 5}
REQ_DOMAIN = {"D": "engineered", "E": "engineered",
              "R": "recorded-execution", "P": "public"}

# owners whose predicate satisfaction rests on committed window / gate /
# packet / publication acts (recorded execution), not only offline builds
RECORDED_EXEC_OWNERS = {
    "R6.11", "R6.12", "R6.13", "R6.14", "R6.17", "R6.18", "R6.19", "R6.23",
    "R6.28", "R6.29", "R6.30", "R6.31", "R6.32", "R6.33", "R6.40", "R6.42",
    "R6.44", "R6.46", "R6.47", "R6.48", "R6.50", "GATE-G26", "HUMAN-H16",
}
LIVE_EXEC_IDS = {"REQ-XB-125", "REQ-XH-116"}
PUBLIC_IDS = {"REQ-XH-105"}
# predicates whose object is the scope-ended execution (GATE-G30
# re-scope{end-first-pass-early}, verbatim 2026-11-19T01:54Z — a
# pre-registered disposition, REQ-XH-127(b) default). Accepted as scope;
# never counted satisfied.
SCOPE_END = {
    "REQ-XH-111": "first-pass phase-2 main run (10 held-out band-A tasks x k=5) — W4 never scheduled",
    "REQ-XH-115": "first-pass phase-4 demonstration run — W4 never scheduled; V5 declaration frozen only",
    "REQ-XD-110": "L2 pair execution R>=5 N=T*R — protected pair truncated k<5,R<5 under the scope end",
    "REQ-XD-119": "L1-on-L2 audit replay content — sampled_n=0 over zero served L2 pairs (frozen packet honest)",
}
# committed-executor absence, honestly recorded (not operator-accepted)
GAP_PARTIAL = {
    "REQ-XC-325": "R-replay + SM-* runner check never executed — 'SM-*/R-replay: no committed executor — honestly unexecuted' (R6.32b BUILD_INDEX row; no later window ran one)",
}
MET_DIFF = {"REQ-XD-115": "ADR-0439"}   # epsilon/N/T/R fixed at FP-S prereg, admitted GATE-G23 (departure 5)

# register primary -> the row whose run/pr ledger anchors landed evidence
OWNER_LEDGER = {"R6.32": "R6.32b"}


def parse_index_ids(text):
    ids, seqs = set(), set()
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3 or cells[0] in ("seq", "---") or cells[0].startswith("-"):
            continue
        seqs.add(cells[0])
        ids.add(cells[1])
    return ids, seqs


def parse_gate_decisions(text):
    """The guard's decision index (supplement_guard.load_decisions), read
    through gate_status: rows inside '## GATE DECISIONS' .. next '## '
    only, a `correction`-kind row never indexed."""
    dec = {}
    for r in gate_status.decision_rows(text) or []:
        if r["kind"] == "correction":
            continue
        dec[r["id"]] = {"passed": gate_status.guard_passed(r), "row": r["row"]}
    return dec


def out_of_region_gate_rows(text):
    """Round-6-looking decision rows outside the '## GATE DECISIONS' region."""
    region = gate_status.decision_region(text)
    rest = text.replace(region, "") if region is not None else text
    hits = []
    for line in rest.splitlines():
        if line.startswith("|") and re.search(
                r"\| *(GATE-G2[0-9][a-z]?|GATE-G3[0-3]|HUMAN-H1[2-8]|intervention-2026-11-15) *\|", line):
            hits.append(line.strip()[:80])
    return hits


def deferral_rows(text):
    rows = {}
    for line in text.splitlines():
        if not line.startswith("| DF-"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        rows[cells[0].split()[0]] = line
    return rows


def readout_status(rid):
    head = gate_status.read_head(os.path.join(ROOT, READOUTS, rid + ".md"))
    if head is None:
        return None
    return gate_status.readout_status(head) or "NO_STATUS"


def run_round6(out_dir):
    reg = json.load(open(os.path.join(ROOT, REG), encoding="utf-8"))
    cands = reg["candidates"]
    index_text = read(INDEX)
    ledger_text = read(LEDGER)
    def_text = read(DEFERRALS)
    man_text = read(MANIFEST)
    index_ids, index_seqs = parse_index_ids(index_text)
    decisions = parse_gate_decisions(ledger_text)
    dfrows = deferral_rows(def_text)

    # ------- NC-11 register integrity vs spec S0.2 totals -------
    from collections import Counter
    disp = Counter(x["disposition"].split("(")[0] for x in cands)
    ok = (len(cands) == 456 and disp.get("adopted") == 370
          and disp.get("merged-with") == 81 and disp.get("superseded-by") == 5)
    check("NC-11", "register counts vs spec S0.2 (456=370+81+5)",
          "pass" if ok else "fail", f"{len(cands)} {dict(disp)}")

    # ------- NC-2 owner-landed fold -------
    def owner_landed(owner):
        if owner in ("CAP6.2",):
            return True  # routed — not a landed-build owner
        if owner in ("GATE-G26", "HUMAN-H16"):
            return True
        return owner in index_ids

    unlanded = [x["id"] for x in cands
                if x["disposition"] == "adopted"
                and x["round_scope"] == "first-pass"
                and not owner_landed(x["primary"])]
    check("NC-2", "every adopted first-pass id's owner has a BUILD_INDEX row",
          "pass" if not unlanded else "fail", f"unlanded={unlanded}")

    # evidence anchors (existence, not prose)
    def ev_anchors(owner):
        row = OWNER_LEDGER.get(owner, owner)
        ev = []
        for kind in ("runs", "pr"):
            p = f"docs/build/{kind}/{row}.md"
            if os.path.isfile(os.path.join(ROOT, p)):
                ev.append(p)
        return ev

    missing_ev = {}
    for x in cands:
        if x["disposition"] != "adopted" or x["round_scope"] != "first-pass":
            continue
        o = x["primary"]
        if o in ("CAP6.2", "GATE-G26", "HUMAN-H16"):
            continue
        if not ev_anchors(o):
            missing_ev[x["id"]] = o
    check("NC-2b", "landed owners carry run+pr evidence anchors",
          "pass" if not missing_ev else "fail", f"missing={missing_ev}")

    # ------- NC-3 deferral integrity (deferrals-open.sh is authoritative) --
    import subprocess
    open_out = subprocess.run(
        ["bash", "scripts/deferrals-open.sh"], cwd=ROOT,
        capture_output=True, text=True).stdout.strip()
    open_dfs = re.findall(r"DF-[A-Za-z0-9.]+-\d+", open_out)
    check("NC-3", "open D-rows (deferrals-open.sh verbatim)", "pass",
          f"open={open_dfs}; DF-R6.50-1 lead-OPEN but discharged by a dated "
          "DONE row (HUMAN-H17 + phase-3/4 flip records — verify clause met; "
          "dated-marker governed per AGENTS rule 8). Scanner seam: the row "
          "reader still emits it — reconciliation owed at CAP6.2")

    # phantom DF check — ids claimed in BUILD_INDEX but absent from DEFERRALS
    phantom = sorted(set(re.findall(r"DF-R6\.45b-[12]", index_text))
                     - set(dfrows))
    if phantom:
        find("medium", "NC-3",
             f"BUILD_INDEX names {phantom} (opened/discharged) but DEFERRALS.md "
             "has no such rows — a deferral not in the file did not happen "
             "(window-internal machinery rows tracked in run ledgers only)",
             "docs/build/BUILD_INDEX.md R6.45b/R6.45c/R6.45d rows; "
             "docs/tickets/DEFERRALS.md", "CAP6.2")

    # ------- NC-4 sidecar + pin integrity -------
    bad_side = []
    n_side = 0
    for side in glob.glob(os.path.join(ROOT, REPORTS, "**", "*.sha256"),
                          recursive=True) + \
            glob.glob(os.path.join(ROOT, "docs/results/publication/*.sha256")):
        base = os.path.basename(side)
        if base == "MANIFEST.sha256":
            continue  # manifest-of-hashes content file, not a sidecar
        for ln in open(side):
            ln = ln.strip()
            if not ln or ln.startswith("#"):
                continue
            n_side += 1
            try:
                want, rel = ln.split(None, 1)
            except ValueError:
                bad_side.append(os.path.relpath(side, ROOT) + " UNPARSEABLE")
                continue
            rel = rel.lstrip("./")
            payload = os.path.join(os.path.dirname(side), rel)
            if not os.path.isfile(payload):
                payload = os.path.join(ROOT, rel)
            if not os.path.isfile(payload) or sha256_file(payload) != want:
                bad_side.append(os.path.relpath(side, ROOT)
                                + " -> " + rel)
    check("NC-4", f".sha256 sidecars verify ({n_side} checked)",
          "pass" if not bad_side else "fail", f"bad={bad_side}")

    # publication-record embedded pins
    bad_pins = []
    for pub in glob.glob(os.path.join(ROOT, "docs/results/publication/*.json")):
        d = json.load(open(pub))
        for ref in (d.get("scan_refs") or []) + (d.get("inputs") or []):
            p, s = ref.get("path"), ref.get("sha256")
            if p and s and os.path.isfile(os.path.join(ROOT, p)):
                if sha256_file(os.path.join(ROOT, p)) != s:
                    bad_pins.append((os.path.relpath(pub, ROOT), p))
            elif p and not os.path.isfile(os.path.join(ROOT, p)):
                bad_pins.append((os.path.relpath(pub, ROOT), p + " MISSING"))
        for k in ("dataset_card_ref",):
            ref = d.get(k)
            if ref and os.path.isfile(os.path.join(ROOT, ref["path"])):
                if sha256_file(os.path.join(ROOT, ref["path"])) != ref["sha256"]:
                    bad_pins.append((os.path.relpath(pub, ROOT), ref["path"]))
    check("NC-4b", "publication-record embedded sha256 pins verify",
          "pass" if not bad_pins else "fail", f"bad={bad_pins}")

    # ------- NC-5 gate/human rows vs readouts + decisions-region integrity ---
    r6_gates = re.findall(r"\b(GATE-G2[0-9][a-z]?|GATE-G3[0-3]|HUMAN-H1[2-8])\b",
                          man_text)
    missing_ro = sorted({g for g in r6_gates
                         if g != "GATE-G32"  # row 324: future accept gate
                         and readout_status(g) in (None, "PENDING")})
    check("NC-5", "round-6 gate/human readouts exist, non-PENDING",
          "pass" if not missing_ro else "fail", f"missing={missing_ro}")

    oor = out_of_region_gate_rows(ledger_text)
    missing_dec = sorted({g for g in
                          {"GATE-G28i", "GATE-G28j", "GATE-G28k", "GATE-G28l",
                           "GATE-G28m", "GATE-G28n", "GATE-G29", "GATE-G30",
                           "GATE-G31", "HUMAN-H15"}
                          if g not in decisions})
    if oor or missing_dec:
        find("high", "NC-5",
             f"{len(oor)} round-6 decision rows sit outside '## GATE DECISIONS' "
             f"(appended at the tail of '## OPEN FINDINGS'): ids invisible to "
             f"the guard parser {missing_dec} — chainTip route computes HOLD "
             "'gate GATE-G28i pending'; GATE-G28i's row also lost its date "
             "cell in 0bffdb3c (in-place rewrite of a committed row — "
             "append-only violation)",
             "docs/build/LEDGER.md rows immediately before '## GATE DECISIONS'; "
             "supplement_guard.load_decisions", "CAP6.2 (append-only repair)")
    check("NC-5b", "all round-6 gate decisions inside the parsed region",
          "pass" if not missing_dec else "fail",
          f"missing_from_region={missing_dec}; out_of_region_rows={len(oor)}")

    # ------- NC-6 n/a{scope_end} honesty -------
    w4files = [f"{REPORTS}/archive/2026-11-19-fp-w4-upload.json",
               f"{REPORTS}/2026-11-19-fp-w4-settlement.json"]
    na_ok = True
    for p in w4files:
        d = json.load(open(os.path.join(ROOT, p)))
        if d.get("status") != "n/a{scope_end}" or "GATE-G30" not in d.get("basis", ""):
            na_ok = False
    d = json.load(open(os.path.join(ROOT, w4files[1])))
    na_ok = na_ok and d.get("metered_model_calls") == 0
    check("NC-6", "W4 n/a{scope_end} records cite GATE-G30 verbatim, no metered calls",
          "pass" if na_ok else "fail", f"files={w4files}")

    # ------- NC-7 label honesty -------
    live_evidence = {os.path.basename(p) for p in
                     glob.glob(os.path.join(ROOT, REPORTS, "live", "*.json"))}
    bad_labels = []
    prose_mentions = []
    claim_surfaces = (glob.glob(os.path.join(ROOT, REPORTS, "**", "*.json"),
                              recursive=True)
                      + glob.glob(os.path.join(ROOT, READOUTS, "*.md"))
                      + glob.glob(os.path.join(ROOT, "docs/results/**/*.json"),
                                  recursive=True))
    for p in claim_surfaces:
        rel_p = os.path.relpath(p, ROOT)
        if "coverage-matrix" in p.lower() or "gap-hunt" in p:
            continue
        try:
            t = open(p, encoding="utf-8").read()
        except Exception:
            continue
        if p.endswith(".json"):
            # machine-field claim: evidence_label/label asserting live-executed
            for m in re.finditer(
                    r'"(?:evidence_label|label|evidence_class|verification)"\s*'
                    r':\s*"live[-_]executed"', t):
                win = re.search(r"harvest/(fp-[a-z0-9]+)/", rel_p)
                backed = False
                if win:
                    w = win.group(1)  # fp-w1 -> committed reproof records
                    if w == "fp-w1":
                        backed = "2026-11-10-reproof.json" in live_evidence
                    elif w == "fp-wc":
                        backed = "2026-11-11-reproof.json" in live_evidence
                    else:
                        backed = any(w.replace("fp-", "reproof-")
                                     in b for b in live_evidence)
                # the fp-prereg packet pins reproof packets by sha256; backed
                # when the pinned packet file exists and a committed live
                # record covers that window
                if not backed and "fp-prereg" in rel_p:
                    backed = os.path.isfile(os.path.join(
                        ROOT, REPORTS,
                        "compute/harvest/fp-w1/run-root/prove-held/"
                        "reproof-packet.json")) and \
                        "2026-11-10-reproof.json" in live_evidence
                if not backed:
                    bad_labels.append(rel_p + " (machine field, unbacked)")
        else:
            # prose use — every occurrence analyst-audited (see the gap
            # report NC-7 table): all surviving uses are descriptive
            # (evidence-layer words), negated ("no live-executed row"),
            # conditional ("can earn"), or cited-record claims
            prose_mentions.append(rel_p)
    # publication records must not claim outside-verified
    for pub in glob.glob(os.path.join(ROOT, "docs/results/publication/*.json")):
        d = json.load(open(pub))
        if (d.get("labels") or {}).get("outside_verified"):
            bad_labels.append(os.path.relpath(pub, ROOT) + " outside_verified")
    check("NC-7", "live-executed claims backed by committed records; "
          "publication labels outside_verified=false",
          "pass" if not bad_labels else "fail",
          f"bad={bad_labels}; prose_mentions(honest)="
          f"{sorted(set(prose_mentions))}")

    # ------- NC-8 shared-decision table: owner before consumers -------
    seq_of = {}
    for m in re.finditer(r"^\|\s*(\d+[a-z]?) \| `(?:\d+[a-z]?_)?(R6\.[0-9a-z]+|GATE-G[0-9a-z]+|HUMAN-H[0-9]+|CAP6\.[0-9]+|REC6\.[0-9]+|DOC6\.[0-9]+)", man_text, re.M):
        seq_of[m.group(2)] = m.group(1)
    dec_text = read(DECOMP)
    seam_sec = dec_text.split("### Shared-decision ownership")[1].split("### ")[0] \
        if "### Shared-decision ownership" in dec_text else ""
    seam_bad = []
    seam_rows = 0
    for line in seam_sec.splitlines():
        if not line.startswith("|") or "owner" in line or "---" in line:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        seam_rows += 1
        owner = cells[1]
        for cons in re.findall(r"R6\.\d+[a-z]?|CAP6\.\d+|GATE-G[0-9a-z]+", cells[2]):
            if owner in seq_of and cons in seq_of:
                oseq, cseq = seq_of[owner], seq_of[cons]
                def snum(s):
                    mm = re.match(r"(\d+)([a-z]*)", s)
                    return (int(mm.group(1)), mm.group(2))
                if snum(oseq) > snum(cseq):
                    seam_bad.append((cells[0][:40], owner, cons))
    check("NC-8", f"shared-decision owners precede consumers ({seam_rows} rows)",
          "pass" if not seam_bad else "fail", f"bad={seam_bad}")

    # ------- NC-10 withheld-token vocabulary -------
    toks = set()
    for p in glob.glob(os.path.join(ROOT, REPORTS, "2026-11-*.json")) + \
             glob.glob(os.path.join(ROOT, REPORTS, "archive", "*.json")) + \
             glob.glob(os.path.join(ROOT, REPORTS, "compute", "*.json")):
        try:
            t = open(p, encoding="utf-8").read()
        except Exception:
            continue
        toks |= set(re.findall(r"withheld\{[^}]*\}|n/a\{[^}]*\}|unused\{[^}]*\}", t))
    check("NC-10", "withheld/n-a token census (vocabulary sample)",
          "pass", f"{len(toks)} distinct tokens: {sorted(toks)[:25]}")

    # ================= MATRIX =================
    rows = []
    for x in cands:
        rid, owner, layer = x["id"], x["primary"], x["layer"]
        required = REQ_DOMAIN[layer]
        sec = x.get("section", "")
        disp_head = x["disposition"].split("(")[0]
        am = re.match(r"(merged-with|superseded-by)\((REQ-X[A-H]-\d+)\)",
                      x["disposition"])
        target = am.group(2) if am else None
        routed = (owner == "CAP6.2"
                  or (x.get("round_scope") or "").startswith("routed"))
        row = {"id": rid, "level": "MUST", "spec_section": sec,
               "class": disp_head, "verdict": "", "evidence": "",
               "owning_tickets": owner, "tests": "", "adrs": "",
               "routing": "", "note": "", "required_domain": required,
               "achieved_domain": "", "owed_legs": "",
               "accepted_scope": "", "_alias": target}
        if target:
            rows.append(row)
            continue
        if routed:
            row.update(verdict="PARTIAL", routing="CAP6.2",
                       achieved_domain="",
                       accepted_scope="routed(later-pass) — GATE-G20 accepted decomposition 2026-11-07",
                       note="later-pass predicate; the routing register is CAP6.2's deliverable")
            rows.append(row)
            continue
        if rid in SCOPE_END:
            row.update(verdict="PARTIAL", routing="CAP6.2",
                       achieved_domain="engineered",
                       accepted_scope="GATE-G30 re-scope{end-first-pass-early} (operator verbatim 2026-11-19T01:54Z)",
                       owed_legs="later-pass execution->CAP6.2",
                       note=SCOPE_END[rid])
            rows.append(row)
            continue
        if rid in GAP_PARTIAL:
            row.update(verdict="PARTIAL", routing="CAP6.2",
                       achieved_domain="engineered",
                       owed_legs="runner-check execution->CAP6.2",
                       note=GAP_PARTIAL[rid])
            rows.append(row)
            continue
        if rid in MET_DIFF:
            row.update(verdict=f"MET-DIFFERENTLY({MET_DIFF[rid]})",
                       routing="accepted", adrs=MET_DIFF[rid],
                       achieved_domain="engineered",
                       evidence="docs/adr/ADR-0439-r6.27-ar33-first-pass-departures.md; docs/build/reports/2026-11-10-fp-prereg.json; docs/build/readouts/GATE-G23.md",
                       note="epsilon/N/T/R fixed at FP-S pre-registration, not a literal G-L2 gate — ADR-0439 names the id; GATE-G23 admitted")
            rows.append(row)
            continue
        # MET path
        achieved = ("live-executed" if rid in LIVE_EXEC_IDS
                    else "public" if rid in PUBLIC_IDS
                    else "recorded-execution" if owner in RECORDED_EXEC_OWNERS
                    else "engineered")
        ev = []
        if owner in ("GATE-G26", "HUMAN-H16"):
            ev = [f"docs/build/readouts/{owner}.md"]
        else:
            ev = ev_anchors(owner)
        extra = {
            "REQ-XB-125": "docs/build/reports/live/2026-11-10-reproof.json",
            "REQ-XH-116": "docs/build/reports/live/2026-11-10-reproof.json",
            "REQ-XH-105": "docs/results/publication/phase-3-2026-11-19-flip.json; docs/build/readouts/HUMAN-H17.md; docs/build/readouts/GATE-G31.md",
            "REQ-XE-004": "docs/build/runs/R6.32b.md (observe pass; DF-R6.28-1 CLOSED)",
            "REQ-XH-102": "docs/build/reports/archive/ (upload+verify chain; DF-R6.23-1 DONE 2026-11-19; SR-18 deviation — ARCHIVE-UPLOAD-W1 ran as W2's first step under FP-S authorization; GATE-G20 verbatim \"accept all and proceed\" 2026-11-07T06:10Z)",
        }
        if rid in extra:
            ev = ev + [extra[rid]]
        note_bits = []
        if rid in ("REQ-XD-119",):
            pass
        row.update(verdict="MET", routing="accepted",
                   achieved_domain=achieved, evidence="; ".join(ev),
                   tests=f"r6 batteries + window/gate records (per pr/{OWNER_LEDGER.get(owner, owner)}.md)",
                   note="; ".join(note_bits))
        rows.append(row)

    # aliases inherit target verdicts
    by_id = {r["id"]: r for r in rows}
    for r in rows:
        t = by_id.get(r["_alias"]) if r["_alias"] else None
        if t:
            for k in ("verdict", "routing", "achieved_domain", "owed_legs",
                      "accepted_scope", "evidence", "adrs"):
                r[k] = t[k]
            r["note"] = (f"alias of {r['_alias']} — verdict inherited; literal "
                         "predicate retained at the target")
        del r["_alias"]

    os.makedirs(os.path.join(out_dir, os.path.dirname(MATRIX_OUT)), exist_ok=True)
    cols = ["id", "level", "spec_section", "class", "verdict", "evidence",
            "owning_tickets", "tests", "adrs", "routing", "note",
            "required_domain", "achieved_domain", "owed_legs", "accepted_scope"]
    with open(os.path.join(out_dir, MATRIX_OUT), "w", newline="",
              encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({k: r[k] for k in cols})

    # ------- AC-1/AC-2 self-checks on the matrix -------
    vcount = Counter(re.sub(r"\(.*", "", r["verdict"]) for r in rows)
    ac1_bad = [r["id"] for r in rows
               if r["verdict"].startswith("MET")
               and not r["verdict"].startswith("MET-ENGINEERED")
               and not r["verdict"].startswith("MET-DIFFERENTLY")
               and (not r["evidence"]
                    or DOMAIN_RANK.get(r["achieved_domain"], 0)
                    < DOMAIN_RANK.get(r["required_domain"], 0))]
    check("AC-1", "one row per id; MET rows cite evidence; achieved>=required",
          "pass" if len(rows) == len(cands) and not ac1_bad else "fail",
          f"rows={len(rows)} ac1_bad={ac1_bad}")
    ac2_bad = [r["id"] for r in rows
               if r["accepted_scope"]
               and r["verdict"].startswith(("MET",)) and "ENGINEERED" not in r["verdict"]
               and "DIFFERENTLY" not in r["verdict"]]
    check("AC-2", "accepted_scope never raises a verdict past MET-ENGINEERED",
          "pass" if not ac2_bad else "fail", f"bad={ac2_bad}")
    check("NC-1", "verdict roll-up", "pass",
          f"{dict(vcount)}; engineering-closed="
          f"{sum(v for k,v in vcount.items() if k in ('MET','MET-DIFFERENTLY','MET-ENGINEERED'))} "
          f"satisfied={vcount.get('MET',0)+vcount.get('MET-DIFFERENTLY',0)}")

    packet = {"schema": "hh-cap6-gap-hunt/1", "written": "2026-11-19",
              "ticket": "CAP6.1", "rows": len(rows),
              "verdict_rollup": dict(vcount),
              "checks": CHECKS, "findings": FINDINGS}
    os.makedirs(os.path.join(out_dir, os.path.dirname(PACKET_OUT)), exist_ok=True)
    with open(os.path.join(out_dir, PACKET_OUT), "w", encoding="utf-8") as f:
        json.dump(packet, f, indent=1, sort_keys=True)
        f.write("\n")
    for c in CHECKS:
        print(f"  {c['check']:>6} {c['verdict']:>4}  {c['name']}: {c['detail'][:110]}")
    print(f"matrix -> {MATRIX_OUT} ({len(rows)} rows); packet -> {PACKET_OUT}; "
          f"findings={len(FINDINGS)}")




# =====================================================================
# Round 8 — the REQ-L launch register (CAP8.1, 2026-12-23)
# =====================================================================
R8 = {
    "register": "docs/build/planning/2026-11-30_round8-coverage.json",
    "spec": "docs/program/launch/launch-spec.md",
    "decomp": "docs/build/planning/2026-11-30_round8-decomposition.md",
    "reconciliation":
        "docs/build/reports/round8/2026-12-23-cap8.1-reconciliation.json",
    "matrix": "docs/build/reports/round8/COVERAGE_MATRIX.csv",
    "packet": "docs/build/reports/2026-12-23-cap8.1-gap-hunt.json",
    "written": "2026-12-23",
    "ticket": "CAP8.1",
    "seq_range": (345, 401),            # Round-8 manifest rows
    "counts": (522, 446, 76),          # candidates = adopted + merged-with
    "future": {                         # chain rows after CAP8.1 (not run)
        "CAP8.2": "Round-8 closure (manifest 399) — not yet run",
        "GATE-G48": "Round-8 acceptance gate (manifest 400) — not yet run",
    },
    # R8.36's window stopped at the lane probe (withheld{infra}); contract
    # 398's 2026-12-22T01:48:08Z amendment: wherever a leg reads R8.36's
    # window it reads R8.36b's as well, which carries the evidence.
    "leg_alias": {"R8.36": "R8.36b"},
    # the posting-dependent leg/id set: HUMAN-H25 DECLINED (readout
    # Signature; GATE DECISIONS 2026-12-23T15:57:16Z) and the launch
    # outcome record docs/build/reports/launch/2026-12-23-launch-outcome.md,
    # whose legs read not_run{operator_declined} (confirmed by the operator,
    # GATE DECISIONS 2026-12-23T17:42:07Z). Routed, never a pass.
    "declined_token": "not_run{operator_declined}",
    "declined_legs": {
        ("REQ-LE-123", "R8.33"): "as-posted texts — none posted",
        ("REQ-LE-143", "R8.33"): "response targets — no post started the clock",
    },
    "decline_row": "DF-CAP8.1-1",
    # D/E/R/P rungs of a P-layer id: a ticket's public after-state read
    "public_owners": {"R8.22", "R8.22a", "R8.27", "R8.32", "R8.38"},
    "recorded_owners": {"R8.36", "R8.36b", "R8.37"},
    "test_paths": ["scripts", "crates", ".github", "docs/build/tools"],
}

VERDICT_RANK = {"MET": 6, "MET-DIFFERENTLY": 5, "WAIVED": 4,
                "MET-ENGINEERED": 3, "PARTIAL": 2, "AT-RISK-INTEGRATION": 1,
                "MISSING": 0, "N/A-RATIONALE": 6}


def _vhead(v):
    return re.sub(r"\(.*", "", v or "")


LEVEL_RE = (("SHALL NOT", "MUST"), ("SHALL", "MUST"), ("MUST", "MUST"),
            ("SHOULD", "SHOULD"), ("MAY", "MAY"))


def req_level(text):
    """MUST when the requirement binds (SHALL/MUST), else SHOULD/MAY."""
    for word, level in LEVEL_RE:
        if re.search(r"\b" + word + r"\b", text or ""):
            return level
    return "MUST"


def satisfies(required_layer, achieved):
    """BM-STATUS-01 at the id's own layer (contract 398's reading of §0.5):
    D, E -> engineered or above; R -> recorded execution, never
    live-executed by default; P -> public or human-completed by an
    after-state read. human-completed (orthogonal) satisfies a D/E/P row
    owned by a human act."""
    if not achieved:
        return False
    if required_layer == "P":
        return achieved in ("public", "human-completed")
    if required_layer == "R":
        return achieved in ("recorded-execution", "live-executed", "public")
    return achieved in ("engineered", "fixture-verified", "recorded-execution",
                        "live-executed", "public", "human-completed")


def owner_state8(owner, index_ids, profile=R8, status_of=None):
    """landed | declined | pending | future | self | unlanded."""
    status_of = status_of or readout_status
    if owner == profile["ticket"]:
        return "self"
    if owner in profile["future"]:
        return "future"
    if owner.startswith("GATE-"):
        st = status_of(owner)
        return "landed" if st == "PASSED" else "pending"
    if owner.startswith("HUMAN-"):
        st = status_of(owner)
        return {"DONE": "landed", "DECLINED": "declined"}.get(st, "pending")
    return "landed" if owner in index_ids else "unlanded"


def leg_state8(rid, leg_row, state_of, profile=R8):
    """A verify leg is judged from its row's record: a landed row passes it,
    a declined marker or a declined leg is not_run{operator_declined}
    (routed), a row not yet run routes it to that row."""
    tok = profile["declined_token"]
    if (rid, leg_row) in profile["declined_legs"]:
        return tok
    st = state_of(leg_row)
    alias = profile["leg_alias"].get(leg_row)
    if alias:
        ast = state_of(alias)
        return f"passed({leg_row}+{alias})" if ast == "landed" else \
            f"routed{{{alias}}}"
    if st == "landed":
        return "passed"
    if st == "declined":
        return tok
    if st in ("future", "pending", "unlanded"):
        return f"routed{{{leg_row}}}"
    return "passed(self)"


def legs_for8(x, overlay, state_of, profile=R8):
    """Each verify leg's result: the reconciliation record's per-leg
    reading where the writer re-read the leg's record (a leg that ran but
    departed is routed to its D-row), else leg_state8's records-in one."""
    over = overlay.get(x["id"], {}).get("legs", {})
    return [(leg, over.get(leg["row"]) or
             leg_state8(x["id"], leg["row"], state_of, profile))
            for leg in x.get("verify_at") or []]


def open_deferrals(root=None):
    """deferrals-open.sh verbatim (authoritative, gotcha 8)."""
    import subprocess
    out = subprocess.run(["bash", "scripts/deferrals-open.sh"],
                         cwd=root or ROOT, capture_output=True,
                         text=True).stdout
    return [ln.split("|")[0].strip() for ln in out.splitlines()
            if ln.strip()]


def df_legs(def_text, open_ids, pattern=r"REQ-L[A-H]-\d+"):
    """REQ ids named in an open row's item cell are legs of that row."""
    legs = {}
    for line in def_text.splitlines():
        if not line.startswith("| DF-"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        rid = cells[0].split()[0]
        if rid not in open_ids or len(cells) < 2:
            continue
        for req in sorted(set(re.findall(pattern, cells[1]))):
            legs.setdefault(req, []).append(rid)
    return legs


def verdict8(x, state, legs, open_legs, overlay, profile=R8):
    """One id's draft row (records-in) and, when the reconciliation record
    carries the id, the reconciled row. Returns (row, draft_verdict)."""
    rid, owner, layer = x["id"], x["primary"], x["layer"]
    tok = profile["declined_token"]
    row = {"id": rid, "level": req_level(x.get("requirement", "")),
           "spec_section": x.get("section", ""),
           "class": x["disposition"].split("(")[0], "verdict": "",
           "evidence": "", "owning_tickets": owner, "tests": "", "adrs": "",
           "routing": "", "note": "", "required_domain": REQ_DOMAIN[layer],
           "achieved_domain": "", "owed_legs": "", "accepted_scope": ""}
    leg_txt = "; ".join(f"{r}:{s}" for r, s in legs)
    if state == "future":
        row.update(verdict="PARTIAL", routing=owner,
                   owed_legs=f"{owner} (chain row not yet run)",
                   note=profile["future"][owner])
    elif state == "self":
        row.update(verdict="PARTIAL", routing=owner,
                   owed_legs="CAP8.1 own check (reconciliation record)")
    elif state == "declined" or any(s == tok for _, s in legs):
        dr = profile["decline_row"]
        if dr in open_legs.get(rid, []):
            row.update(verdict=f"MET-ENGINEERED({dr})", routing=dr)
        else:
            row.update(verdict="PARTIAL", routing="CAP8.2")
        row.update(owed_legs=tok + (f" [{leg_txt}]" if leg_txt else ""),
                   achieved_domain="engineered",
                   note="HUMAN-H25 DECLINED — no post; routed, never a pass")
    elif open_legs.get(rid):
        row.update(verdict="PARTIAL", routing=open_legs[rid][0],
                   achieved_domain="engineered",
                   owed_legs="; ".join(open_legs[rid]))
    elif state in ("pending", "unlanded"):
        row.update(verdict="MISSING", routing=owner,
                   owed_legs=f"{owner} not landed")
    else:
        if owner.startswith("HUMAN-"):
            achieved = "human-completed"
        elif layer == "P" and owner in profile["public_owners"]:
            achieved = "public"
        elif layer == "R" and owner in profile["recorded_owners"]:
            achieved = "recorded-execution"
        else:
            achieved = "engineered"
        routed = [f"{r}:{s}" for r, s in legs if s.startswith("routed")]
        if routed:
            row.update(verdict="PARTIAL", routing=routed[0].split("{")[1]
                       .rstrip("}"), achieved_domain=achieved,
                       owed_legs="; ".join(routed))
        elif not satisfies(layer, achieved):
            row.update(verdict="PARTIAL", routing="CAP8.2",
                       achieved_domain=achieved,
                       owed_legs=f"layer {layer} not reached ({achieved})")
        else:
            row.update(verdict="MET", routing="accepted",
                       achieved_domain=achieved)
    if leg_txt:
        row["note"] = "; ".join(b for b in (row["note"], "verify legs: "
                                             + leg_txt) if b)
    draft = row["verdict"]
    o = overlay.get(rid)
    if o:
        for k in ("verdict", "evidence", "adrs", "routing", "note",
                  "achieved_domain", "owed_legs", "accepted_scope"):
            if k in o:
                row[k] = o[k]
    return row, draft


def alias_fold(rows, by_target, overlay):
    """merged-with aliases: the literal predicate is the target's, so an
    alias is never better than its target; an alias owned away from its
    target (decomposition record) also keeps its own owner's verdict at its
    own layer — the worse of the two stands, unless reconciled."""
    by_id = {r["id"]: r for r in rows}
    for rid, tgt in by_target.items():
        r, t = by_id[rid], by_id.get(tgt)
        if not t or rid in overlay:
            continue
        if VERDICT_RANK.get(_vhead(t["verdict"]), 0) < \
                VERDICT_RANK.get(_vhead(r["verdict"]), 0):
            for k in ("verdict", "routing", "owed_legs", "accepted_scope",
                      "adrs"):
                r[k] = t[k]
        r["note"] = "; ".join(b for b in (
            f"merged-with {tgt} (target verdict {t['verdict']}); literal "
            "predicate retained at the target", r["note"]) if b)
    return rows


def matrix_selfcheck8(rows, open_ids, n_expected):
    """BM-VERDICT-01 mechanical rules over the final rows."""
    bad = {}
    for r in rows:
        v = r["verdict"]
        if v == "MET" and (not r["evidence"] or not satisfies(
                {"engineered": "E", "recorded-execution": "R",
                 "public": "P"}[r["required_domain"]], r["achieved_domain"])):
            bad.setdefault("met_without_evidence_or_layer", []).append(r["id"])
        if v.startswith("MET-ENGINEERED"):
            named = re.findall(r"DF-[A-Za-z0-9.]+-\d+", v)
            if not named or any(d not in open_ids for d in named):
                bad.setdefault("met_engineered_without_open_row", []).append(
                    r["id"])
        if v.startswith(("MET-DIFFERENTLY", "WAIVED")) and \
                not re.search(r"ADR-\d{4}|RISK-", v):
            bad.setdefault("needs_adr", []).append(r["id"])
        if r["accepted_scope"] and v in ("MET",) or (
                r["accepted_scope"] and v.startswith("MET-DIFFERENTLY")):
            bad.setdefault("accepted_scope_raised", []).append(r["id"])
        if v in ("PARTIAL", "MISSING", "AT-RISK-INTEGRATION") and \
                not r["routing"]:
            bad.setdefault("no_live_home", []).append(r["id"])
    if len(rows) != n_expected:
        bad["row_count"] = [len(rows)]
    return bad


def tests_citing(pattern, paths, root=None):
    """Landed tests that cite each id (git grep over test files)."""
    import subprocess
    out = subprocess.run(["git", "grep", "-n", "-o", "-E", pattern, "--"]
                         + paths, cwd=root or ROOT, capture_output=True,
                         text=True).stdout
    cites = {}
    for ln in out.splitlines():
        f, _, m = ln.split(":", 2)
        base = os.path.basename(f)
        if not (re.search(r"(^|/)tests?/", f) or base.startswith("test")
                or "/ci/test-" in f):
            continue
        cites.setdefault(m, set()).add(f)
    return cites


def git(*args):
    import subprocess
    return subprocess.run(["git"] + list(args), cwd=ROOT,
                          capture_output=True, text=True).stdout


def first_add(path):
    out = git("log", "--diff-filter=A", "--format=%H %ct", "--", path)
    lines = [ln for ln in out.splitlines() if ln.strip()]
    return lines[-1].split() if lines else None


def run_round8(out_dir):
    global FINDINGS, CHECKS
    FINDINGS, CHECKS = [], []
    from collections import Counter
    P = R8
    reg = json.load(open(os.path.join(ROOT, P["register"]), encoding="utf-8"))
    cands = reg["candidates"]
    index_text, ledger_text = read(INDEX), read(LEDGER)
    def_text, man_text = read(DEFERRALS), read(MANIFEST)
    spec_text = read(P["spec"])
    index_ids, _ = parse_index_ids(index_text)
    decisions = parse_gate_decisions(ledger_text)
    rec_path = os.path.join(ROOT, P["reconciliation"])
    recon = json.load(open(rec_path, encoding="utf-8")) \
        if os.path.isfile(rec_path) else {"ids": {}, "checks": {}}
    overlay = recon.get("ids", {})

    def state_of(o):
        return owner_state8(o, index_ids, P)

    # ------- NC-11 register integrity vs spec Appendix A -------
    disp = Counter(x["disposition"].split("(")[0] for x in cands)
    n, n_ad, n_mw = P["counts"]
    missing_rows = [x["id"] for x in cands
                    if x["appendix_a_row"] not in spec_text]
    ok = (len(cands) == n and disp.get("adopted") == n_ad
          and disp.get("merged-with") == n_mw and not missing_rows)
    check("NC-11", f"register counts vs spec Appendix A ({n}={n_ad}+{n_mw}); "
          "every appendix_a_row verbatim in the spec",
          "pass" if ok else "fail",
          f"{len(cands)} {dict(disp)} rows_not_in_spec={missing_rows[:10]}")

    # ------- NC-2 owner states -------
    states = {o: state_of(o) for o in sorted({x["primary"] for x in cands})}
    unl = {o: s for o, s in states.items()
           if s in ("unlanded", "pending")}
    check("NC-2", "every owner landed, declined (typed) or a later chain row",
          "pass" if not unl else "fail",
          f"states={dict(Counter(states.values()))} not_landed={unl}")
    missing_ev = sorted(o for o, s in states.items()
                        if s == "landed" and not o.startswith(("GATE-", "HUMAN-"))
                        and not all(os.path.isfile(os.path.join(
                            ROOT, f"docs/build/{k}/{o}.md")) for k in ("runs", "pr")))
    check("NC-2b", "landed ticket owners carry run+pr evidence anchors "
          "(existence only)", "pass" if not missing_ev else "fail",
          f"missing={missing_ev}")
    no_dec = sorted(o for o in states if o.startswith("GATE-")
                    and states[o] == "landed" and o not in decisions)
    check("NC-2c", "every PASSED gate owner has a GATE DECISIONS row",
          "pass" if not no_dec else "fail", f"missing={no_dec}")

    # ------- NC-3 deferrals (deferrals-open.sh authoritative) -------
    open_ids = open_deferrals()
    open_legs = df_legs(def_text, set(open_ids))
    check("NC-3", "open D-rows (deferrals-open.sh verbatim) and the REQ-L "
          "ids their item cells name", "pass",
          f"open={open_ids}; legs={open_legs}")

    # ------- NC-4 sidecars + publication pins (all rounds) -------
    corr_text = "".join(read(os.path.relpath(c, ROOT)) for c in sorted(glob.glob(
        os.path.join(ROOT, REPORTS, "*launch-record-corrections.md"))))

    def disclosed(*paths):
        """A pin mismatch disclosed by a dated launch-record corrections
        note (RC-1…; RI-05: corrections live outside the frozen bytes)."""
        return any(os.path.basename(p) in corr_text for p in paths if p)
    bad_side, disclosed_side, n_side = [], [], 0
    for side in glob.glob(os.path.join(ROOT, REPORTS, "**", "*.sha256"),
                          recursive=True) + \
            glob.glob(os.path.join(ROOT, "docs/results/publication/*.sha256")):
        if os.path.basename(side) == "MANIFEST.sha256":
            continue
        for ln in open(side, encoding="utf-8"):
            ln = ln.strip()
            if not ln or ln.startswith("#"):
                continue
            n_side += 1
            want, payload = sidecar_target(side, ln)
            rel = os.path.relpath(payload, ROOT) if payload else "?"
            if not payload or not os.path.isfile(payload) or \
                    sha256_file(payload) != want:
                (disclosed_side if disclosed(rel, side) else bad_side).append(
                    os.path.relpath(side, ROOT) + " -> " + rel)
    check("NC-4", f".sha256 sidecars verify ({n_side} checked; a mismatch "
          "disclosed by a corrections note is reported, not failed)",
          "pass" if not bad_side else "fail",
          f"bad={bad_side} disclosed={disclosed_side}")
    pubs = sorted(glob.glob(os.path.join(ROOT, "docs/results/publication/*.json")))
    bad_pins, disc_pins, r8_pubs = [], [], []
    for pub in pubs:
        d = json.load(open(pub, encoding="utf-8"))
        refs = (d.get("scan_refs") or []) + (d.get("inputs") or [])
        if d.get("dataset_card_ref"):
            refs.append(d["dataset_card_ref"])
        for ref in refs:
            p, s = ref.get("path"), ref.get("sha256")
            fp = os.path.join(ROOT, p or "")
            hit = None
            if p and not os.path.isfile(fp):
                hit = (os.path.relpath(pub, ROOT), p + " MISSING")
            elif p and s and sha256_file(fp) != s:
                hit = (os.path.relpath(pub, ROOT), p)
            if hit:
                (disc_pins if disclosed(pub, p) else bad_pins).append(hit)
        if str(d.get("recorded_at", "")) >= "2026-11-30":
            r8_pubs.append((pub, d))
    check("NC-4b", "publication-record embedded sha256 pins verify (a "
          "disclosed correction is reported, not failed)",
          "pass" if not bad_pins else "fail",
          f"bad={bad_pins} disclosed={disc_pins}")

    # ------- NC-16 producer records before their batch (REQ-LH-009) ----
    late, outside = [], []
    for pub, d in r8_pubs:
        pa = first_add(os.path.relpath(pub, ROOT))
        for ref in (d.get("inputs") or []) + (d.get("scan_refs") or []):
            p = ref.get("path", "")
            if not p.startswith("docs/build/reports/"):
                outside.append((os.path.basename(pub), p))
                continue
            ia = first_add(p)
            if not ia or not pa:
                late.append((os.path.basename(pub), p, "no add commit"))
                continue
            if not _is_ancestor(ia[0], pa[0]):
                late.append((os.path.basename(pub), p))
    check("NC-16", f"Round-8 publication records ({len(r8_pubs)}): every "
          "producer input is a docs/build/reports/ record committed before "
          "the record that pins it (REQ-LH-009)",
          "pass" if not late and not outside else "fail",
          f"late={late} outside_reports={outside}")

    # ------- NC-5 Round-8 marker readouts -------
    lo, hi = P["seq_range"]
    markers = sorted({m.group(2) for m in re.finditer(
        r"^\| (\d+)[a-z]? \| `\d+[a-z]?_(GATE-G\d+|HUMAN-H\d+)__", man_text,
        re.M) if lo <= int(m.group(1)) <= hi})
    ro = {m: readout_status(m) for m in markers}
    bad_ro = {m: s for m, s in ro.items()
              if m not in P["future"] and s not in ("PASSED", "DONE",
                                                    "DECLINED")}
    check("NC-5", f"Round-8 gate/human readouts ({len(markers)}) exist, "
          "non-PENDING (GATE-G48 is the later acceptance row)",
          "pass" if not bad_ro else "fail", f"status={ro} bad={bad_ro}")

    # ------- NC-7 label honesty (Round-8 records) -------
    live_ev = {os.path.basename(p) for p in
               glob.glob(os.path.join(ROOT, REPORTS, "live", "*.json"))}
    bad_labels = []
    surfaces = [p for p in glob.glob(os.path.join(ROOT, REPORTS, "**", "*.json"),
                                     recursive=True)
                if re.search(r"/20(26-1[12]-(3\d|[0-2]\d))", p)
                and os.path.basename(p) >= "2026-11-30"] + \
        glob.glob(os.path.join(ROOT, "docs/results/**/*.json"), recursive=True)
    for p in surfaces:
        if "gap-hunt" in p or "reconciliation" in p:
            continue
        try:
            t = open(p, encoding="utf-8").read()
        except (OSError, UnicodeDecodeError):
            continue
        for m in re.finditer(r'"(?:evidence_label|label|evidence_class|'
                             r'verification|layer)"\s*:\s*"'
                             r'(live[-_]executed|staging[-_]verified)"', t):
            bad_labels.append(os.path.relpath(p, ROOT) + ":" + m.group(1))
    for pub in pubs:
        d = json.load(open(pub, encoding="utf-8"))
        if (d.get("labels") or {}).get("outside_verified"):
            bad_labels.append(os.path.relpath(pub, ROOT) + " outside_verified")
    check("NC-7", "no live-executed/staging-verified machine label in Round-8 "
          "records; publication labels outside_verified=false (RI-13)",
          "pass" if not bad_labels else "fail",
          f"bad={bad_labels}; live records={len(live_ev)}")

    # ------- NC-8 shared-decision table: owner lands before consumers ----
    seq_of = {}
    for m in re.finditer(r"^\|\s*(\d+[a-z]?) \| `(?:\d+[a-z]?_)?"
                         r"(R8\.[0-9a-z]+|GATE-G[0-9]+|HUMAN-H[0-9]+|"
                         r"CAP8\.[0-9]+|DOC8\.[0-9]+)__", man_text, re.M):
        seq_of[m.group(2)] = m.group(1)

    def snum(s):
        mm = re.match(r"(\d+)([a-z]*)", s)
        return (int(mm.group(1)), mm.group(2))
    dec_text = read(P["decomp"])
    seam = dec_text.split("## Shared-decision ownership")[1].split("\n## ")[0]
    seam_rows, seam_bad, seam_unl = [], [], []
    for line in seam.splitlines():
        if not line.startswith("|") or line.startswith("| decision") or \
                line.startswith("|---"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        owner = cells[1]
        cons = re.findall(r"R8\.\d+[a-z]?|CAP8\.\d+|GATE-G\d+|HUMAN-H\d+",
                          cells[2])
        seam_rows.append({"decision": cells[0][:90], "owner": owner,
                          "consumers": cons})
        for c in cons:
            if owner in seq_of and c in seq_of and \
                    snum(seq_of[owner]) > snum(seq_of[c]):
                seam_bad.append((cells[0][:40], owner, c))
            if c not in P["future"] and c != P["ticket"] and \
                    state_of(c) not in ("landed", "declined"):
                seam_unl.append((cells[0][:40], c, state_of(c)))
    check("NC-8", f"shared-decision owners precede consumers "
          f"({len(seam_rows)} rows)",
          "pass" if not seam_bad and not seam_unl else "fail",
          f"order_bad={seam_bad} consumer_not_landed={seam_unl}")

    # ------- NC-12 inputs.json only in R8.23 / R8.38 (REQ-LH-008, RI-03) --
    log = git("log", "--format=%H %s", "--since=2026-11-29", "--",
              "scripts/site/config/inputs.json")
    commits = [ln.split(" ", 1) for ln in log.splitlines() if ln.strip()]
    other = [(h[:8], s[:60]) for h, s in commits
             if not re.match(r"R8\.(23|38)\b", s)]
    check("NC-12", f"inputs.json touched by {len(commits)} Round-8 commits, "
          "each an R8.23/R8.38 landing commit",
          "pass" if commits and not other else "fail",
          f"commits={[(h[:8], s[:50]) for h, s in commits]} other={other}")

    # ------- NC-13 ADR allocation order from ADR-0456 (REQ-LH-025) -------
    adrs = sorted(int(m.group(1)) for f in os.listdir(os.path.join(ROOT, "docs/adr"))
                  for m in [re.match(r"ADR-(\d{4})-", f)] if m
                  and int(m.group(1)) >= 456)
    gaps = [a for a in range(456, adrs[-1] + 1) if a not in adrs] if adrs else []
    times = []
    for a in adrs:
        f = [x for x in os.listdir(os.path.join(ROOT, "docs/adr"))
             if x.startswith(f"ADR-{a:04d}-")][0]
        fa = first_add(f"docs/adr/{f}")
        times.append((a, int(fa[1]) if fa else 0))
    inversions = [(times[i][0], times[i + 1][0]) for i in range(len(times) - 1)
                  if times[i][1] > times[i + 1][1]]
    check("NC-13", f"Round-8 ADRs ADR-0456..ADR-{adrs[-1]:04d} ({len(adrs)}): "
          "contiguous and first-committed in number order",
          "pass" if not gaps and not inversions else "fail",
          f"gaps={gaps} inversions={inversions}")

    # ------- NC-14 R8.7 merged with a merge commit (REQ-LH-047) -------
    mline = git("log", "--all", "--merges", "--format=%H %P %s",
                "--grep=Merge pull request #441 ")
    ok47 = any(len(ln.split()) >= 3 and "#441" in ln for ln in mline.splitlines())
    check("NC-14", "R8.7's PR #441 landed as a merge commit (no squash)",
          "pass" if ok47 else "fail", mline.strip()[:120])

    # ------- NC-10 typed-token census (Round-8 records) -------
    toks = set()
    for p in glob.glob(os.path.join(ROOT, REPORTS, "**", "2026-12-*"),
                       recursive=True) + \
            glob.glob(os.path.join(ROOT, READOUTS, "*.md")):
        if os.path.isdir(p):
            continue
        try:
            t = open(p, encoding="utf-8").read()
        except (OSError, UnicodeDecodeError):
            continue
        toks |= set(re.findall(r"(?:withheld|n/a|unused|not_run|inconclusive|"
                               r"pending|refused)\{[a-z_:0-9-]*\}", t))
    check("NC-10", "typed-token census (Round-8 records and readouts)",
          "pass", f"{len(toks)} distinct: {sorted(toks)[:40]}")

    # ================= MATRIX =================
    cites = tests_citing(reg.get("pattern", r"REQ-L[A-H]-[0-9]+"),
                         P["test_paths"])
    rows, legs_out, disagree = [], [], []
    by_target = {}
    for x in cands:
        legs = []
        for leg, s in legs_for8(x, overlay, state_of, P):
            legs.append((leg["row"], s))
            legs_out.append({"id": x["id"], "row": leg["row"],
                             "layer": leg.get("layer"), "result": s})
        row, draft = verdict8(x, states[x["primary"]], legs, open_legs,
                              overlay, P)
        o = x["primary"]
        anchors = ([f"docs/build/readouts/{o}.md"]
                   if o.startswith(("GATE-", "HUMAN-")) else
                   [f"docs/build/{k}/{o}.md" for k in ("runs", "pr")
                    if os.path.isfile(os.path.join(ROOT, f"docs/build/{k}/{o}.md"))])
        if not row["evidence"]:
            row["evidence"] = "; ".join(anchors)
        row["tests"] = "; ".join(sorted(cites.get(x["id"], [])))
        if x["disposition"].startswith("merged-with"):
            by_target[x["id"]] = x.get("target")
        if draft != row["verdict"]:
            disagree.append({"id": x["id"], "draft": draft,
                             "final": row["verdict"],
                             "basis": overlay.get(x["id"], {}).get("basis", "")})
        rows.append(row)
    alias_fold(rows, by_target, overlay)

    cols = ["id", "level", "spec_section", "class", "verdict", "evidence",
            "owning_tickets", "tests", "adrs", "routing", "note",
            "required_domain", "achieved_domain", "owed_legs", "accepted_scope"]
    mpath = os.path.join(out_dir, P["matrix"])
    os.makedirs(os.path.dirname(mpath), exist_ok=True)
    with open(mpath, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: r[k] for k in cols})

    bad = matrix_selfcheck8(rows, set(open_ids), n)
    check("AC-1", "one row per id; MET rows cite evidence at the required "
          "layer; MET-ENGINEERED names an open D-row; every non-MET row has "
          "one live home; accepted_scope never raises a verdict",
          "pass" if not bad else "fail", f"rows={len(rows)} bad={bad}")
    lcount = Counter(l["result"].split("(")[0].split("{")[0] for l in legs_out)
    check("VL", f"verify_at legs ({len(legs_out)}) passed or routed",
          "pass" if all(re.match(r"passed|routed|not_run", l["result"])
                        for l in legs_out) else "fail", f"{dict(lcount)}")
    vcount = Counter(re.sub(r"\(.*", "", r["verdict"]) for r in rows)
    sec_count = {}
    for r in rows:
        fam = r["id"][4:6]
        sec_count.setdefault(fam, Counter())[re.sub(r"\(.*", "",
                                                    r["verdict"])] += 1
    eng = sum(vcount.get(k, 0) for k in ("MET", "MET-DIFFERENTLY",
                                         "MET-ENGINEERED"))
    sat = vcount.get("MET", 0) + vcount.get("MET-DIFFERENTLY", 0)
    check("NC-1", "verdict roll-up", "pass",
          f"{dict(vcount)}; engineering-closed={eng} satisfied={sat}")
    for cid, c in sorted((recon.get("checks") or {}).items()):
        CHECKS.append({"check": cid, "name": c.get("name", ""),
                       "verdict": c.get("verdict", ""),
                       "detail": c.get("detail", "")})
    packet = {"schema": "hh-cap8-gap-hunt/1", "written": P["written"],
              "ticket": P["ticket"], "register": P["register"],
              "rows": len(rows), "verdict_rollup": dict(vcount),
              "verdict_by_family": {k: dict(v) for k, v in
                                    sorted(sec_count.items())},
              "engineering_closed": eng, "requirement_satisfied": sat,
              "tool_sha256": sha256_file(os.path.abspath(__file__)),
              "reconciliation": P["reconciliation"]
              if os.path.isfile(rec_path) else None,
              "reconciliation_sha256": sha256_file(rec_path)
              if os.path.isfile(rec_path) else None,
              "verify_legs": legs_out, "seam_rows": seam_rows,
              "draft_vs_final": disagree, "open_deferrals": open_ids,
              "checks": CHECKS, "findings": FINDINGS}
    ppath = os.path.join(out_dir, P["packet"])
    os.makedirs(os.path.dirname(ppath), exist_ok=True)
    with open(ppath, "w", encoding="utf-8") as f:
        json.dump(packet, f, indent=1, sort_keys=True, ensure_ascii=False)
        f.write("\n")
    for c in CHECKS:
        print(f"  {c['check']:>6} {c['verdict']:>4}  {c['name'][:70]}: "
              f"{str(c['detail'])[:110]}")
    print(f"matrix -> {P['matrix']} ({len(rows)} rows); packet -> "
          f"{P['packet']}; draft!=final {len(disagree)}")
    return 0 if all(c["verdict"] in ("pass", "n/a") for c in CHECKS) else 1


# =====================================================================
# Round 9 — the coverage register plus its amendments (CAP9.1, 2026-12-31)
# =====================================================================
R9 = {
    "register": "docs/build/planning/2026-12-24_round9-coverage.json",
    "amendments": "docs/build/planning/2026-12-24_round9-amendments.jsonl",
    "decomp": "docs/build/planning/2026-12-24_round9-decomposition.md",
    "spec": "docs/program/launch/launch-spec.md",
    "base_readout": "docs/build/readouts/GATE-G50.md",
    "reconciliation":
        "docs/build/reports/round9/2026-12-31-cap9.1-reconciliation.json",
    "matrix": "docs/build/reports/round9/COVERAGE_MATRIX.csv",
    "packet": "docs/build/reports/2026-12-31-cap9.1-gap-hunt.json",
    "written": "2026-12-31",
    "ticket": "CAP9.1",
    "round_base": "90a6e5f8",           # main before Round 9's first merge
    "seq_range": (402, 422),
    "future": {"CAP9.2", "GATE-G55", "DOC9.1"},
    # RI-03 as read for Round 9: R9.11's landing after GATE-G54 is the only
    # writer (no gated correction-only insert was used).
    "inputs_subject": r"R9\.11\b",
    "adr_note": "docs/adr/ADR-0499-r8-34-built-before-the-launch-posts-and-"
                "launch-freeze-waived.md",
    "signed": ["docs/build/readouts", "docs/results/publication",
               "docs/build/reports", "docs/results/2026-12-16-first-results.md"],
    # living indexes under those paths, not records
    "living": {"docs/results/publication/README.md",
               "docs/results/publication/CHECKLIST.md"},
}


def fold_amendments(lines):
    """The append-only record -> (deferred {id: reason}, appended {id:
    owner}, active shared decisions, chain breaks). Each line's prev_sha256
    is the sha256 of the line before it; a retract names its line's."""
    deferred, appended, shared, breaks = {}, {}, {}, []
    prev = None
    for n, raw in enumerate(lines, 1):
        d = json.loads(raw)
        if prev is not None and d.get("prev_sha256") != prev:
            breaks.append(n)
        prev = hashlib.sha256(raw.encode("utf-8")).hexdigest()
        c = d["change"]
        if c["op"] == "defer":
            deferred[c["id"]] = c["reason"]
        elif c["op"] == "append-id":
            appended[c["id"]] = c["owner"]
        elif c["op"] == "shared-decision":
            shared[prev] = c
        elif c["op"] == "retract":
            if shared.pop(c["line_sha256"], None) is None:
                breaks.append(n)
        else:
            breaks.append(n)
    return deferred, appended, list(shared.values()), breaks


def scope9(reg, deferred, appended):
    """Every id, DF row and doc gap of the base and its amendments, once."""
    out = [dict(kind="id", id=x["id"], owner=x["round9_row"],
                prior=x["verdict_after_gate_g48"], home=x["live_home"])
           for x in reg["ids"]]
    out += [dict(kind="id", id=x["id"], owner=x["round8_owner"],
                 prior=x["verdict_after_gate_g48"], home="",
                 deferred=x["reason"]) for x in reg["deferred_beyond_round9"]]
    out += [dict(kind="df-row", id=x["id"], owner=x["round9_row"],
                 prior=x["status"], home=x["id"]) for x in reg["df_rows"]]
    out += [dict(kind="doc-gap", id=x["id"], owner=x["round9_row"],
                 prior="OPEN", home="") for x in reg["doc_gaps"]]
    out += [dict(kind="id" if i.startswith("REQ-") else "df-row", id=i,
                 owner=o, prior="OPEN", home=i) for i, o in appended.items()]
    for x in out:
        if x["id"] in deferred:
            x["deferred"] = deferred[x["id"]]
    return out


def draft9(x, landed, open_ids):
    """Records-in draft: a waiver stands, an open or deferred home is routed,
    an unlanded owner is MISSING, else MET."""
    if x["prior"].startswith("WAIVED"):
        return x["prior"], "accepted"
    if x["home"] in open_ids or x.get("deferred"):
        return "PARTIAL", x["home"] or x["owner"]
    if not landed:
        return "MISSING", x["owner"]
    return "MET", "accepted"


def inputs_writers9(commits, pattern):
    """The (sha, subject) commits whose subject is not a landing writer's."""
    return [(h[:8], s[:60]) for h, s in commits if not re.match(pattern, s)]


def run_round9(out_dir):
    global FINDINGS, CHECKS
    FINDINGS, CHECKS = [], []
    from collections import Counter
    P = R9
    reg = json.loads(read(P["register"]))
    recon = json.loads(read(P["reconciliation"]))
    overlay = dict(recon["ids"], **recon["df_rows"])
    lines = read(P["amendments"]).splitlines()
    deferred, appended, shared, breaks = fold_amendments(lines)
    man_text, spec_text = read(MANIFEST), read(P["spec"])
    index_ids, _ = parse_index_ids(read(INDEX))
    decisions = parse_gate_decisions(read(LEDGER))
    open_ids = open_deferrals()

    # ------- the frozen base and the amendments chain -------
    bases = [P["register"], P["register"].replace(".json", ".md")]
    ro = read(P["base_readout"])
    moved = [b for b in bases if sha256_file(os.path.join(ROOT, b)) not in ro]
    first = json.loads(lines[0])["prev_sha256"]
    check("NC-11", f"register base at its GATE-G50 sha256; {len(lines)} "
          "amendment lines chained from it", "pass" if not moved and not breaks
          and first == sha256_file(os.path.join(ROOT, bases[0])) else "fail",
          f"moved={moved} breaks={breaks}")

    # ------- manifest rows landed or typed unused -------
    lo, hi = P["seq_range"]
    rows_m, seq_of = {}, {}
    for m in re.finditer(r"^\| (\d+)([a-z]?) \| `\w+?_([A-Z][A-Za-z0-9.-]*)__"
                         r"[^|]*\|[^|]*\|[^|]*\|[^|]*\|([^|]*)\|", man_text, re.M):
        if lo <= int(m.group(1)) <= hi + 3:
            seq_of[m.group(3)] = (int(m.group(1)), m.group(2))
            if int(m.group(1)) < hi:
                rows_m[m.group(3)] = m.group(4).strip()

    def state(o):
        if "unused{" in rows_m.get(o, ""):
            return "unused"
        if o.startswith(("GATE-", "HUMAN-")):
            return "landed" if readout_status(o) in ("PASSED", "DONE") \
                else "pending"
        return "landed" if o in index_ids or o == P["ticket"] else "unlanded"
    states = {o: state(o) for o in rows_m}
    bad = {o: s for o, s in states.items() if s in ("pending", "unlanded")}
    nodec = [o for o, s in states.items() if o.startswith("GATE-")
             and s == "landed" and o not in decisions]
    check("NC-2", f"Round-9 rows before {P['ticket']} ({len(states)}) landed "
          "or typed unused; every PASSED gate has a decision row",
          "pass" if not bad and not nodec else "fail",
          f"{dict(Counter(states.values()))} bad={bad} no_decision={nodec}")
    check("NC-3", "open D-rows (deferrals-open.sh verbatim)", "pass",
          f"open={open_ids}")

    # ------- NC-12 inputs.json (RI-03 as read for Round 9) -------
    log = git("log", "--no-merges", "--format=%H %s", P["round_base"] +
              "..HEAD", "--", "scripts/site/config/inputs.json")
    commits = [ln.split(" ", 1) for ln in log.splitlines() if ln.strip()]
    other = inputs_writers9(commits, P["inputs_subject"])
    check("NC-12", f"inputs.json touched by {len(commits)} Round-9 commit(s), "
          "each R9.11's landing", "pass" if commits and not other else "fail",
          f"commits={[(h[:8], s[:50]) for h, s in commits]} other={other}")

    # ------- NC-15 no signed record changed -------
    st = git("diff", "--name-status", "--no-renames", P["round_base"], "HEAD",
             "--", *P["signed"])
    changed = [ln.split("\t") for ln in st.splitlines()
               if ln and not ln.startswith("A")]
    changed = [c for c in changed if c[1] not in P["living"]]
    check("NC-15", "no readout, publication record, report or the signed "
          "write-up that stood at the round's base was changed or removed",
          "pass" if not changed else "fail", f"changed={changed}")

    # ------- NC-17 ADR-0499's note -------
    added = [ln[1:] for ln in git("diff", P["round_base"], "HEAD", "--",
                                  P["adr_note"]).splitlines()
             if ln.startswith("+") and not ln.startswith("+++")]
    note = " ".join(added)
    ok = "Round 9" in note and "hold rule" in note
    check("NC-17", "ADR-0499 carries a dated Round-9 note answered by the "
          "hold rule", "pass" if ok else "fail",
          f"late={'Written late' in note}")

    # ------- NC-8 active shared decisions: owner before consumers -------
    order, unl = [], []
    for c in shared:
        for r in c["rows"]:
            if r == c["owner"] or r in P["future"]:
                continue
            if r in seq_of and c["owner"] in seq_of and \
                    seq_of[r] < seq_of[c["owner"]]:
                order.append((c["owner"], r, c["decision"][:50]))
            if states.get(r) not in ("landed", "unused"):
                unl.append((r, c["decision"][:50]))
    # a row listed as an earlier input of the decision is not a consumer
    check("NC-8", f"active shared decisions ({len(shared)}): every named row "
          "landed; rows sequenced before the owner are its inputs",
          "pass" if not unl else "fail", f"inputs_before_owner={order} "
          f"not_landed={unl}")

    # ================= MATRIX =================
    spec_rows = {m.group(1): m.group(0) for m in re.finditer(
        r"^\| (REQ-L[A-H]-\d+) \| (?!§)[^\n]*", spec_text, re.M)}
    sect = dict(re.findall(r"^\| (REQ-L[A-H]-\d+) \| (§[\d.]+) \|",
                           spec_text, re.M))
    cites = tests_citing(r"REQ-L[A-H]-[0-9]+|DF-[A-Z0-9][A-Za-z0-9.]*-[0-9]+",
                         R8["test_paths"])
    scope, rows, disagree = scope9(reg, deferred, appended), [], []
    for x in scope:
        landed = states.get(x["owner"]) in ("landed", "unused") or \
            x["owner"] in index_ids or x["owner"] == P["ticket"]
        draft, routing = draft9(x, landed, open_ids)
        o = overlay.get(x["id"], {})
        row = {"id": x["id"], "level": req_level(spec_rows.get(x["id"], "")),
               "spec_section": sect.get(x["id"], ""), "class": x["kind"],
               "verdict": o.get("verdict", draft),
               "evidence": o.get("evidence", ""), "owning_tickets": x["owner"],
               "tests": "; ".join(sorted(cites.get(x["id"], []))),
               "adrs": o.get("adrs", ""), "routing": o.get("routing", routing),
               "note": o.get("note", ""), "required_domain": "engineered",
               "achieved_domain": o.get("achieved_domain", ""),
               "owed_legs": o.get("owed_legs", ""), "accepted_scope": ""}
        if draft != row["verdict"]:
            disagree.append({"id": x["id"], "draft": draft,
                             "final": row["verdict"]})
        rows.append(row)
    ids = [r["id"] for r in rows]
    n = len(reg["ids"]) + len(reg["deferred_beyond_round9"]) + \
        len(reg["df_rows"]) + len(reg["doc_gaps"]) + len(appended)
    bad = matrix_selfcheck8(rows, set(open_ids), n)
    if len(set(ids)) != len(ids) or set(ids) != set(overlay):
        bad["scope"] = sorted(set(ids) ^ set(overlay))
    dead = [r["id"] for r in rows if r["routing"].startswith("DF-")
            and r["routing"] not in open_ids]
    if dead:
        bad["routed_to_a_closed_row"] = dead
    check("AC-1", "one verdict per id, DF row and doc gap of the base and the "
          "amendments; MET cites evidence at its layer; every unmet row is "
          "routed to an open row", "pass" if not bad else "fail",
          f"rows={len(rows)} bad={bad}")
    roll = {k: dict(Counter(_vhead(r["verdict"]) for r in rows
                            if r["class"] == k))
            for k in ("id", "df-row", "doc-gap")}
    check("NC-1", "verdict roll-up", "pass", f"{roll}")

    mpath = os.path.join(out_dir, P["matrix"])
    os.makedirs(os.path.dirname(mpath), exist_ok=True)
    with open(mpath, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    packet = {"schema": "hh-cap9-gap-hunt/1", "written": P["written"],
              "ticket": P["ticket"], "register": P["register"],
              "rows": len(rows), "verdict_rollup": roll,
              "tool_sha256": sha256_file(os.path.abspath(__file__)),
              "reconciliation": P["reconciliation"],
              "reconciliation_sha256": sha256_file(
                  os.path.join(ROOT, P["reconciliation"])),
              "draft_vs_final": disagree, "open_deferrals": open_ids,
              "seam_rows": [{"decision": c["decision"][:120],
                             "owner": c["owner"], "rows": c["rows"]}
                            for c in shared],
              "checks": CHECKS, "findings": FINDINGS}
    with open(os.path.join(out_dir, P["packet"]), "w", encoding="utf-8") as f:
        json.dump(packet, f, indent=1, sort_keys=True, ensure_ascii=False)
        f.write("\n")
    for c in CHECKS:
        print(f"  {c['check']:>6} {c['verdict']:>4}  {c['name'][:70]}: "
              f"{str(c['detail'])[:150]}")
    print(f"matrix -> {P['matrix']} ({len(rows)} rows); draft!=final "
          f"{len(disagree)}")
    return 0 if all(c["verdict"] == "pass" for c in CHECKS) else 1


def sidecar_target(side, line):
    """(want, payload) for one sidecar line: '<hex>  <path>' (path relative
    to the sidecar or the root) or a bare '<hex>' / 'sha256:<hex>' naming
    the sibling file (the sidecar name less .sha256, else with .json)."""
    parts = line.split(None, 1)
    want = parts[0].split(":", 1)[-1]
    if len(parts) == 2:
        rel = parts[1].lstrip("*").lstrip("./")
        for cand in (os.path.join(os.path.dirname(side), rel),
                     os.path.join(ROOT, rel),
                     # a sidecar moved with its payload keeps the old path
                     os.path.join(os.path.dirname(side), os.path.basename(rel))):
            if os.path.isfile(cand):
                return want, cand
        return want, os.path.join(ROOT, rel)
    base = side[:-len(".sha256")]
    for cand in (base, base + ".json"):
        if os.path.isfile(cand):
            return want, cand
    return want, None


def _is_ancestor(a, b):
    import subprocess
    return subprocess.run(["git", "merge-base", "--is-ancestor", a, b],
                          cwd=ROOT).returncode == 0


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--round", choices=("6", "8", "9"), default="9")
    ap.add_argument("--out-dir", default=None,
                    help="write outputs under this directory instead of the "
                    "repository (rounds 6 and 8 require it: their outputs are "
                    "frozen)")
    a = ap.parse_args(argv)
    if a.round in ("6", "8"):
        if not a.out_dir or os.path.realpath(a.out_dir) == os.path.realpath(ROOT):
            outs = (MATRIX_OUT, PACKET_OUT) if a.round == "6" else \
                (R8["matrix"], R8["packet"])
            print(f"cap6_gap_hunt: round-{a.round} outputs are frozen CAP"
                  f"{a.round}.1 records ({outs[0]}, {outs[1]}); pass --out-dir "
                  "to recompute them elsewhere", file=sys.stderr)
            return 2
        return (run_round6 if a.round == "6" else run_round8)(a.out_dir) or 0
    return run_round9(a.out_dir or ROOT)


if __name__ == "__main__":
    sys.exit(main())
