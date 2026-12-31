#!/usr/bin/env python3
"""cap5_closure.py — CAP5.3 round-5 closure recompute (records-in).

Parses only committed build records (CAP5.1's COVERAGE_MATRIX.csv +
hh-capstone-gap-hunt/1 packet, CAP5.2's hh-cap5-composed/1 packet, the
seventeen disposition-bearing round-5 packets, DEFERRALS.md, LEDGER
GATE DECISIONS / OPEN FINDINGS / CURRENT STATE, readouts, the coverage
register, manifest rows and planning review records). Recomputes
engineering-closed vs requirement-satisfied totals and the highest
evidence/domain ceiling from the matrix; folds the five AC-9-3 layer
verdicts (engineering/research/portability/public/adoption) from
committed packet dispositions — never hand-asserted; verifies per-ID
evidence, unique owed-work homes, withheld-never-promoted posture,
no-old-signature reuse and the build-never-DONE guard; emits the
three-part GATE-G17 signature list and acceptance-prep block.

Round 8 (CAP8.2, added 2026-12-23): `--round 8 [--check]` runs the
Round-8 closure recompute at the end of this file and writes
`docs/build/reports/2026-12-23-cap8.2-closure.json` (`hh-cap8-closure/1`)
plus the generated `round8/ROUTING_REGISTER.md` and `round8/SPEND_TABLE.md`;
`--check` compares them instead of writing. Without `--round 8` the
Round-5 behaviour below is unchanged.

Round 9 (CAP9.2, added 2026-12-31): `--round 9 [--check]` does the same for
Round 9 and writes `docs/build/reports/2026-12-31-cap9.2-closure.json`
(`hh-cap9-closure/1`) plus `round9/ROUTING_REGISTER.md` and
`round9/SPEND_TABLE.md`. The two profiles above are unchanged.

Emits `docs/build/reports/2026-11-04-cap5.3-closure.json`
(`hh-cap5-closure/1`). Read-only over build state: writes only its own
artifact.
"""
import csv
import glob
import hashlib
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
REPORTS = "docs/build/reports"
MATRIX = "docs/build/reports/round5/COVERAGE_MATRIX.csv"
GAP_PACKET = "docs/build/reports/2026-11-04-cap5.1-gap-hunt.json"
COMPOSED = "docs/build/reports/2026-11-04-cap5.2-composed.json"
COVERAGE = "docs/build/planning/2026-10-30_evidence-coverage.md"
DEFERRALS = "docs/tickets/DEFERRALS.md"
LEDGER = "docs/build/LEDGER.md"
MANIFEST = "docs/tickets/00_MANIFEST.md"
G17_TICKET = "docs/tickets/241_GATE-G17__accept.md"
READOUT_TMPL = "docs/build/readouts/_TEMPLATE.md"
G17_READOUT = "docs/build/readouts/GATE-G17.md"
OUT = "docs/build/reports/2026-11-04-cap5.3-closure.json"

VERDICTS = {"MET", "MET-DIFFERENTLY", "MET-ENGINEERED", "PARTIAL",
            "MISSING", "AT-RISK-INTEGRATION", "WAIVED", "N/A-RATIONALE"}
DISPOSITIONS = {"executed", "reported", "withheld", "failed",
                "unselected", "inconclusive"}
PROMOTED = {"met", "passed", "verified", "closed", "complete",
            "satisfied", "done"}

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


def jload(p):
    return json.loads(read(p))


def exists(p):
    return os.path.isfile(os.path.join(ROOT, p))


def sha256_file(p):
    return hashlib.sha256(read(p).encode()).hexdigest()


def walk_leaves(o, key):
    """Yield every value bound to `key` anywhere in a nested record."""
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key:
                yield v
            else:
                yield from walk_leaves(v, key)
    elif isinstance(o, list):
        for v in o:
            yield from walk_leaves(v, key)


def df_rows():
    """DEFERRALS.md rows -> {df-id: {unblocked_by, how_to_verify, status}}."""
    rows = {}
    for line in read(DEFERRALS).splitlines():
        if line.startswith("| DF-"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            rows[cells[0].split()[0]] = {
                "unblocked_by": cells[3], "how_to_verify": cells[4],
                "status": cells[6] if len(cells) > 6 else ""}
    return rows


def size_rulings(ledger):
    """Round-5 PHASE LOG size-ruling entries -> [{ticket, verdict}]."""
    return [{"ticket": m.group(1), "verdict": m.group(2)}
            for m in re.finditer(
                r"\*\*([A-Z][A-Za-z0-9.]*) size ruling[^*]*\*\*[^·]*?"
                r"verdict(?::|[^*]*)?\s*\*\*(AMEND|SPLIT)\*\*", ledger)]


def main():
    base = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
                          capture_output=True, text=True).stdout.strip()
    packets = {os.path.basename(f): json.load(open(f, encoding="utf-8"))
               for f in sorted(glob.glob(os.path.join(
                   ROOT, REPORTS, "2026-11-0[34]-r5.*.json")))}
    composed = jload(COMPOSED)
    rows = list(csv.DictReader(open(os.path.join(ROOT, MATRIX),
                                    encoding="utf-8")))
    deferrals = df_rows()
    ledger = read(LEDGER)
    manifest = read(MANIFEST)

    # ---- CL-1 matrix recompute ---------------------------------------
    hist, dom, achieved, owed_cells = {}, {}, set(), []
    for r in rows:
        v = r["verdict"]
        base_v = "MET-ENGINEERED" if v.startswith("MET-ENGINEERED") else v
        if base_v not in VERDICTS:
            find("high", "CL-1", "verdict outside BM-VERDICT-01",
                 f'{r["id"]} verdict={v}', "cap5_closure/repair")
        hist[base_v] = hist.get(base_v, 0) + 1
        dom[r["required_domain"]] = dom.get(r["required_domain"], 0) + 1
        achieved.add(r["achieved_domain"])
        if r.get("owed_legs"):
            owed_cells.append((r["id"], r["owed_legs"]))
    eng_closed = sum(hist.get(k, 0) for k in
                     ("MET", "MET-DIFFERENTLY", "MET-ENGINEERED"))
    req_sat = hist.get("MET", 0) + hist.get("MET-DIFFERENTLY", 0)
    ceiling = sorted(achieved)[-1] if achieved else "none"
    ok = (len(rows) == 180 and hist.get("MET") == 78
          and hist.get("PARTIAL") == 73 and eng_closed == 107
          and req_sat == 78 and ceiling == "engineered"
          and not hist.get("MISSING")
          and not hist.get("AT-RISK-INTEGRATION"))
    totals = {"matrix_rows": len(rows), "verdict_histogram": hist,
              "required_domain_histogram": dom,
              "engineering_closed": eng_closed,
              "requirement_satisfied": req_sat,
              "highest_achieved_domain": ceiling}
    if len(rows) != 180 or not ok:
        find("high", "CL-1", "matrix recompute diverges from committed "
             "roll-up", json.dumps(totals), "cap5_gap_hunt regenerate")
    check("CL-1", "matrix totals recompute",
          "pass" if ok else "fail",
          f"rows={len(rows)} hist={hist} eng_closed={eng_closed} "
          f"req_satisfied={req_sat} ceiling={ceiling}")

    # ---- CL-2 five-layer fold ----------------------------------------
    stage_bad = [s for s in composed["stages"]
                 if s["verdict"] != "verified"]
    members = {
        "engineering": ["2026-11-04-r5.46-activation-podman.json",
                        "2026-11-04-r5.44-ops-live-second.json"],
        "research": ["2026-11-04-r5.43-s1-useful.json",
                     "2026-11-04-r5.46-activation-podman.json",
                     "2026-11-04-r5.46-pilot-podman.json",
                     "2026-11-04-r5.47-parity-n0.json",
                     "2026-11-04-r5.48-confirm-withheld.json",
                     "2026-11-04-r5.49-study-report.json"],
        "portability": ["2026-11-04-r5.52-outside-withheld.json"],
        "public": ["2026-11-04-r5.54-publication-withheld.json"],
        "adoption": ["2026-11-04-r5.55-value-withheld.json",
                     "2026-11-04-r5.50-plugin-unselected.json",
                     "2026-11-04-r5.51-interchange-unselected.json",
                     "2026-11-04-r5.53-formative-withheld.json"]}
    homes = {"engineering": "(none — layer executed)",
             "research": "GATE-G17", "portability": "DF-H9-1 + GATE-G17",
             "public": "GATE-G17", "adoption": "GATE-G17"}
    sr = packets.get("2026-11-04-r5.49-study-report.json", {})
    study_unmet = all(sr.get("s%d_unmet" % n) is True for n in (1, 3, 4))

    def fold(layer, files):
        ds = [packets[f]["disposition"] if f in packets else "missing"
              for f in files]
        if "missing" in ds:
            return "missing", ds
        if layer == "engineering":
            ok2 = (composed["disposition"] == "executed" and not stage_bad
                   and all(d == "executed" for d in ds))
            return ("executed" if ok2 else "unmet"), ds
        if layer == "research":
            # admitted study completed honestly (reported) carrying
            # unmet predicates -> inconclusive, never a positive claim
            if study_unmet and any(d in ("failed", "withheld")
                                   for d in ds):
                return "inconclusive", ds
            return ("reported" if all(d in ("executed", "reported")
                                      for d in ds) else "unmet"), ds
        if all(d in ("withheld", "unselected") for d in ds):
            return "withheld", ds
        return "unmet", ds

    layer_verdicts, bad_layers = {}, []
    want = {"engineering": "executed", "research": "inconclusive",
            "portability": "withheld", "public": "withheld",
            "adoption": "withheld"}
    for layer, files in members.items():
        v, ds = fold(layer, files)
        ev = [REPORTS + "/" + f for f in files]
        if layer == "engineering":
            ev += [COMPOSED, MATRIX,
                   "docs/build/reports/round5/COMPOSED_E2E_REPORT.md"]
        layer_verdicts[layer] = {
            "verdict": v, "member_dispositions": ds,
            "evidence": [e for e in ev if exists(e)],
            "owed": homes[layer] if v != "executed" else "(none)"}
        if v != want[layer]:
            bad_layers.append(f"{layer}:{v}!={want[layer]}")
        missing = [e for e in ev if not exists(e)]
        if missing:
            find("high", "CL-2", f"{layer} evidence path absent",
                 ",".join(missing), "cap5_closure/repair")
    check("CL-2", "five-layer fold from committed dispositions",
          "pass" if not bad_layers else "fail",
          "; ".join(f"{l}={layer_verdicts[l]['verdict']}" for l in
                    sorted(layer_verdicts)) +
          (f" MISMATCH={bad_layers}" if bad_layers else ""))

    # ---- CL-3 per-ID evidence + owned-target resolution --------------
    cov = read(COVERAGE)
    owned = {}
    for rid in ("REQ-C-005", "REQ-H-009"):
        line = next((l for l in cov.splitlines()
                     if f"#{rid.lower()}" in l and "CAP5.3" in l), "")
        owned[rid] = {"register_row_present": bool(line),
                      "owner": "CAP5.3 AC-3" if "CAP5.3" in line else "?",
                      "contributors": re.findall(r"R5\.\d+", line)}
    for rid, need in {"REQ-C-005": {"R5.49"},
                      "REQ-H-009": {"R5.49", "R5.52", "R5.53", "R5.54",
                                    "R5.55"}}.items():
        if not owned[rid]["register_row_present"] or \
                not need <= set(owned[rid]["contributors"]):
            find("high", "CL-3", f"{rid} register/contributor row broken",
                 json.dumps(owned[rid]), "coverage register repair")
    check("CL-3", "per-ID evidence + owned-target resolution",
          "pass" if not any(f["check"] == "CL-3" for f in FINDINGS)
          else "fail",
          "; ".join(f"{r} contribs="
                    f"{','.join(owned[r]['contributors'])}"
                    for r in owned))

    # ---- CL-4 owed-work unique homes ---------------------------------
    legs = [{"leg": res["claim"], "home": res["home"],
             "disposition": res["disposition"],
             "state": res.get("state", "?")}
            for res in composed.get("residuals", [])
            if res.get("closure") == "pending"]

    def home_ok(h):
        if h.startswith("DF-"):
            row = deferrals.get(h.split()[0].split("→")[0].split("+")[0])
            return bool(row and row["unblocked_by"] and
                        row["how_to_verify"] and "OPEN" in row["status"])
        if h == "GATE-G17":
            return exists(G17_TICKET)
        return h.startswith("landed:")

    bad_home = [l for l in legs if not home_ok(l["home"])]
    dup = sorted({l["leg"] for l in legs
                  if sum(1 for x in legs if x["leg"] == l["leg"]) > 1})
    ambiguous = []
    for rid, cell in owed_cells:
        for leg in cell.split(";"):
            leg = leg.strip()
            if not leg:
                continue
            h = leg.split("->")[-1].strip()
            tgt = "DF-" + h.split("DF-")[-1] if "DF-" in h else h
            if not (tgt in deferrals or "GATE-G17" in h
                    or h.startswith("landed")):
                ambiguous.append(f"{rid}:{leg}")
    if bad_home:
        find("high", "CL-4", "owed leg home unresolvable",
             json.dumps(bad_home), "mint DF row or re-home")
    if dup:
        find("medium", "CL-4", "duplicate owed leg name",
             ",".join(dup), "cap5_closure/repair")
    if ambiguous:
        find("high", "CL-4", "matrix owed_legs cell unrouted",
             ";".join(ambiguous[:10]), "coverage register repair")
    check("CL-4", "owed-work unique resolvable homes",
          "pass" if not (bad_home or dup or ambiguous) else "fail",
          f"{len(legs)} residual legs homes-resolved; "
          f"{len(owed_cells)} matrix owed cells routed; "
          f"bad={len(bad_home)} dup={len(dup)} amb={len(ambiguous)}")

    # ---- CL-5 reconcile old/new findings -----------------------------
    rec = []
    for fid, test, desc in (
            ("F-1", "DF-H9-1" in deferrals and
             deferrals["DF-H9-1"]["unblocked_by"] != "",
             "DF-H9-1 minted row present w/ owner"),
            ("F-2", "Reading 2 PASSED" in ledger
             or "reading-2" in ledger,
             "GATE-G12 reading-2 row in GATE DECISIONS"),
            ("F-3", "timestamp correction" in ledger,
             "G15 decided_at correction row"),
            ("F-4", "DF-CAP5.1-1" in deferrals,
             "DF-CAP5.1-1 minted for failed-S1 residual")):
        rec.append({"finding": fid, "repair_present": bool(test),
                    "what": desc})
        if not test:
            find("high", "CL-5", f"CAP5.1 {fid} repair regressed", desc,
                 "restore append-only repair")
    adjudications = [
        {"finding": "CC4 hygiene nit (S0.3 measurement sheet names "
                    "'cargo' once in prose)",
         "adjudication": "no-action-accepted — CC4 binds contracts, "
                    "data models, criteria and stages; a prose mention "
                    "inside a dated report is none of these; report is a "
                    "historical record, never rewritten",
         "control": "this CAPSTONE_CLOSURE.md findings section"},
        {"finding": "GATE-G1 accepted residuals (DF-S0.3-3 R2 human "
                    "signature; ADR-0226 trigger-5 satisfied-by-analysis)",
         "adjudication": "carried-forward — surfaced verbatim in the "
                    "signature list part 1 for GATE-G17 re-signature",
         "control": "readouts/GATE-G1.md + DEFERRALS.md DF-S0.3-3 + "
                    "docs/adr/ADR-0226-*.md"}]
    check("CL-5", "reconcile old/new findings",
          "pass" if all(r["repair_present"] for r in rec) else "fail",
          f"CAP5.1 repairs verified="
          f"{sum(r['repair_present'] for r in rec)}/4; "
          f"adjudications={len(adjudications)}")

    # ---- CL-6 withheld never promoted --------------------------------
    promoted, claim_awarded = [], []
    for fname, pkt in packets.items():
        top = pkt.get("disposition")
        if top is not None and top not in DISPOSITIONS:
            promoted.append(f"{fname}:{top}")
        if top in ("withheld", "failed", "unselected", "inconclusive"):
            for v in walk_leaves(pkt, "claim_awarded"):
                if v is True or v == "true":
                    claim_awarded.append(fname)
    if composed.get("live_authorization") != "pending{not_claimed}":
        promoted.append("composed.live_authorization!="
                        + str(composed.get("live_authorization")))
    for res in composed.get("residuals", []):
        if res.get("closure") == "closed" or (
                res.get("disposition") in
                ("withheld", "failed", "unselected", "inconclusive")
                and res.get("state") not in ("recorded", "pending")):
            promoted.append(f"residual:{res['claim']}")
    if sr.get("study") != "unmet{efficacy_unavailable;parity_withheld}":
        promoted.append("study-report unmet{} verbatim drifted")
    if promoted or claim_awarded:
        find("high", "CL-6", "withheld/failed promoted or claim awarded",
             json.dumps({"promoted": promoted,
                         "claim_awarded": claim_awarded}),
             "revert inflation append-only")
    check("CL-6", "withheld never promoted",
          "pass" if not (promoted or claim_awarded) else "fail",
          f"scanned {len(packets)} packets + composed residuals; "
          f"promoted={promoted} claim_awarded={claim_awarded}")

    # ---- CL-7 no old signature ---------------------------------------
    sig_bad = []
    if exists(G17_READOUT):
        sig_bad.append("readouts/GATE-G17.md committed pre-gate")
    if "unmet" not in str(sr.get("study", "")):
        sig_bad.append("study unmet{} absent")
    if sig_bad:
        find("high", "CL-7", "old-signature or suppressed-unmet reuse",
             ";".join(sig_bad), "revert")
    check("CL-7", "no old GATE-ACCEPT signature / unmet retained",
          "pass" if not sig_bad else "fail",
          f"GATE-G17 readout absent={not exists(G17_READOUT)}; "
          f"study unmet verbatim retained")

    # ---- CL-8 three-part signature list ------------------------------
    acc_dev = []
    for r in size_rulings(ledger):
        t = r["ticket"]
        rev = sorted(set(os.path.relpath(x, ROOT) for x in
                         glob.glob(os.path.join(
                             ROOT, "docs/build/planning",
                             f"*_{t}-split-review.md"))))
        run = f"docs/build/runs/{t}.md"
        ctl = rev + ([run] if exists(run) else [])
        acc_dev.append({"id": f"{t}-size-trigger",
                        "what": "changed source/test lines exceeded the "
                                f"contract trigger; scoped review verdict "
                                f"{r['verdict']}", "control": ctl})
        if not ctl:
            find("medium", "CL-8", f"{t} ruling control record absent",
                 "no runs/ or planning/ record", "record control")
    acc_dev += [
        {"id": "DF-S0.3-3-residual",
         "what": "R2 cross-camp human signature cell cannot be produced "
                 "by the build (accepted at GATE-G1)",
         "control": ["docs/tickets/DEFERRALS.md DF-S0.3-3",
                     "docs/build/readouts/GATE-G1.md"]},
        {"id": "ADR-0226-trigger5",
         "what": "armed revalidation trigger 5 dispositioned "
                 "satisfied-by-analysis (accepted at GATE-G1)",
         "control": ["docs/adr/ADR-0226-s0.3b-cross-candidate-"
                     "revalidation-disposition.md",
                     "docs/build/readouts/GATE-G1.md"]},
        {"id": "CC4-hygiene-nit",
         "what": "S0.3 measurement sheet names the E1 build tool once "
                 "in report prose",
         "control": ["docs/build/runs/CAP5.3.md findings — "
                     "no-action-accepted adjudication"]}]
    owed_list = [
        {"leg": "ten R5.1-owned targets' contributor evidence "
                "(REQ-C-104/107/108, REQ-H-001/002/003/005/006/007/011)",
         "owner": "GATE-G17",
         "trigger": "fresh round-5 acceptance readout records each "
                "dispatch boundary's guard invocation",
         "home": "DF-R5.1-1"},
        {"leg": "withheld participant/outreach predicate set (HUMAN-H9)",
         "owner": "operator (Steven Vitali, @SteveVitali)",
         "trigger": "actual named participants/reviewer + "
                "consent/scope/access/resources supplied",
         "home": "DF-H9-1"},
        {"leg": "failed S1 useful-task re-execution or scope disposition",
         "owner": "GATE-G17",
         "trigger": "executed hh-s1-useful/1 on the repaired machinery "
                "or verbatim scope disposition",
         "home": "DF-CAP5.1-1"},
        {"leg": "S3 parity (N=0) + S4 confirmation (quote-only) unmet",
         "owner": "GATE-G17",
         "trigger": "explicit scope disposition (G13/G14/G16 records "
                "carried verbatim)", "home": "GATE-G17"},
        {"leg": "publication + value-observation stage predicates "
                "(voided at G16)",
         "owner": "GATE-G17", "trigger": "explicit scope disposition",
         "home": "GATE-G17"},
        {"leg": "all remaining R/P-layer legs (73 PARTIAL + 29 "
                "MET-ENGINEERED targets)",
         "owner": "GATE-G17",
         "trigger": "fresh acceptance + later contributor evidence",
         "home": "GATE-G17"},
        {"leg": "Q-7 human ratification",
         "owner": "operator",
         "trigger": "ratification after O2 disposition — stays open "
                "(AC-9-3)", "home": "GATE-G17"}]
    waiver_req = [
        {"request": "S1 useful-task predicate — the bounded execution "
                "failed (machinery repaired, never re-admitted): waive "
                "round-5 re-execution or name a fresh bounded admission",
         "requires": "operator verbatim words in GATE DECISIONS + "
                "GATE-G17 signature; a durable waiver needs an ADR "
                "quoting those words"},
        {"request": "participant/outreach predicate set — stage voided "
                "at GATE-G15 (operator 'accept, continue' 14:32:29Z): "
                "ratify the round-5 scope or supply HUMAN-H9 inputs",
         "requires": "operator verbatim words; voiding ≠ discharge — "
                "DF-H9-1 stays open until then"},
        {"request": "publication stage — voided at GATE-G16 (operator "
                "'confirm and proceed' 18:53:32Z): ratify or name "
                "specific bounded public acts with expiry",
         "requires": "operator verbatim words + ADR quoting them if "
                "the disposition becomes durable scope"}]
    check("CL-8", "three-part signature list emitted",
          "pass" if not any(f["check"] == "CL-8" for f in FINDINGS)
          else "fail",
          f"accepted_deviations={len(acc_dev)} "
          f"scoped_owed_legs={len(owed_list)} "
          f"waiver_requests={len(waiver_req)}")

    # ---- CL-9 build never DONE ---------------------------------------
    m = re.search(r"projectStatus:\s*(\S+)", ledger)
    status = m.group(1) if m else "?"
    g17_row = "| 241 | `241_GATE-G17__accept.md`" in manifest
    if status == "DONE" or not g17_row:
        find("high", "CL-9", "build marked DONE or seq-241 not GATE-G17",
             f"projectStatus={status} g17_row={g17_row}", "revert")
    check("CL-9", "build never marked DONE",
          "pass" if status != "DONE" and g17_row else "fail",
          f"projectStatus={status}; manifest 241=GATE-G17:{g17_row}")

    # ---- CL-10 GATE-G17 prep ------------------------------------------
    g17 = read(G17_TICKET)
    crit = next((l.strip("> \n") for l in g17.splitlines()
                 if l.strip().startswith("> Closure reports")), "")
    prep = {"criterion_verbatim": crit,
            "read_items": [MATRIX,
                           "docs/build/reports/round5/CAPSTONE_GAP_ANALYSIS.md",
                           GAP_PACKET, COMPOSED,
                           "docs/build/reports/round5/COMPOSED_E2E_REPORT.md",
                           "docs/build/reports/round5/CAPSTONE_CLOSURE.md",
                           OUT, DEFERRALS,
                           "docs/build/LEDGER.md#gate-decisions"],
            "artifact_digests": {
                "coverage_matrix": sha256_file(MATRIX),
                "gap_hunt_packet": sha256_file(GAP_PACKET),
                "composed_packet": sha256_file(COMPOSED)},
            "scoped_items": ["CAP5.1 gap-hunt verdicts + 4 findings",
                             "CAP5.2 composed spine + residual routes",
                             "CAP5.3 layer verdicts + signature list",
                             "DF-R5.1-1 / DF-H9-1 / DF-CAP5.1-1 OPEN rows",
                             "S3/S4 unmet obligations",
                             "Q-7 open until human ratification"],
            "fresh_fields_required": ["operator words verbatim", "UTC",
                                      "channel", "scoped items",
                                      "expiry/void conditions",
                                      "agent-draft sha256 confirmation"],
            "expiry_void": {"expiry": "operator-stated at signature",
                            "voided_by": "operator cancellation or "
                                         "material contract/input change"},
            "old_signature_policy": "no old GATE-ACCEPT/G1 signature "
                                    "satisfies this gate"}
    missing_items = [i.split("#")[0] for i in prep["read_items"]
                     if not exists(i.split("#")[0])
                     and "CAPSTONE_CLOSURE.md" not in i and i != OUT]
    if missing_items or not crit or not exists(READOUT_TMPL):
        find("high", "CL-10", "GATE-G17 prep input absent",
             json.dumps(missing_items), "land artifact first")
    check("CL-10", "GATE-G17 acceptance prep",
          "pass" if not missing_items and crit else "fail",
          f"criterion verbatim captured; read_items="
          f"{len(prep['read_items'])}; digests=3; template present")

    # ---- emit packet ---------------------------------------------------
    n_pass = sum(1 for c in CHECKS if c["verdict"] == "pass")
    packet = {
        "schema": "hh-cap5-closure/1", "version": "1.0.0",
        "generated_by": "docs/build/tools/cap5_closure.py",
        "generated_at": subprocess.run(
            ["date", "-u", "+%FT%TZ"], capture_output=True,
            text=True).stdout.strip(),
        "base": base,
        "scope": "round-5 closure recompute over committed CAP5.1/CAP5.2 "
                 "artifacts + deferrals + gate records",
        "disposition": "reported",
        "checks": CHECKS,
        "layer_verdicts": layer_verdicts,
        "totals": totals,
        "owed_legs": legs,
        "owed_cells_count": len(owed_cells),
        "reconciliation": {"cap5_1_repairs": rec,
                           "adjudications": adjudications},
        "signature_list": {"accepted_deviations": acc_dev,
                           "scoped_owed_legs": owed_list,
                           "waiver_requests": waiver_req},
        "acceptance_prep": prep,
        "findings": FINDINGS,
        "counts": {"checks": len(CHECKS), "passed": n_pass,
                   "findings_open": len(FINDINGS)},
        "build_status": "not_done",
        "live_authorization": "pending{not_claimed}",
        "spend_usd": 0}
    canon = json.dumps(packet, sort_keys=True, separators=(",", ":"))
    packet["packet_id"] = hashlib.sha256(canon.encode()).hexdigest()
    with open(os.path.join(ROOT, OUT), "w", encoding="utf-8") as f:
        json.dump(packet, f, indent=2, sort_keys=True)
        f.write("\n")
    print(f"checks {n_pass}/{len(CHECKS)} pass; findings={len(FINDINGS)}; "
          f"packet {OUT} id={packet['packet_id'][:12]}…")
    for c in CHECKS:
        print(f"  {c['check']} {c['verdict']}: {c['detail'][:110]}")
    return 0 if n_pass == len(CHECKS) and not FINDINGS else 1


# ====================================================================
# Round-8 profile (CAP8.2, manifest 399; added 2026-12-23). The Round-5
# path above is unchanged and stays the default; `--round 8` runs the
# records-in closure recompute below (contract 399 Notes: extend the
# precedent tooling, CC1; split review SR-20). It reads CAP8.1's matrix,
# DEFERRALS.md, the HUMAN-H28 billing-reads record, CAP8.2's live-read
# record, the VD-2 record, readouts and the manifest; it writes only its
# packet and the two generated tables (or, with --check, compares them).
# ====================================================================
import io  # noqa: E402
from decimal import Decimal  # noqa: E402

R8 = {
    "matrix": "docs/build/reports/round8/COVERAGE_MATRIX.csv",
    "deferrals": DEFERRALS,
    "manifest": MANIFEST,
    "billing": "docs/build/reports/2026-12-23-gap-dx1-billing-reads.json",
    "h28": "docs/build/readouts/HUMAN-H28.md",
    "g46": "docs/build/readouts/GATE-G46.md",
    "g49": "docs/build/readouts/GATE-G49.md",
    "g47": "docs/build/readouts/GATE-G47.md",
    "probes": "docs/build/reports/round8/2026-12-23-cap8.2-live-reads.json",
    "vd2": "docs/build/reports/site/2026-12-23-deploy-verify-c1f6aa8d.json",
    "outcome": "docs/build/reports/launch/2026-12-23-launch-outcome.md",
    "out": "docs/build/reports/2026-12-23-cap8.2-closure.json",
    "register": "docs/build/reports/round8/ROUTING_REGISTER.md",
    "spend_md": "docs/build/reports/round8/SPEND_TABLE.md",
}
R8_SATISFIED = ("MET", "MET-DIFFERENTLY")
R8_ENGINEERED = ("MET", "MET-DIFFERENTLY", "MET-ENGINEERED")
# spec §7.5 ceilings (USD); REQ-LH-014
R8_CEILINGS = {"model": Decimal("14.00"), "compute": Decimal("6.00"),
               "total": Decimal("25.00")}
# GATE-G47's two rendered trees at the LP2 landing commit c7cb19ef (R8.38
# run ledger; reproduced by CAP8.2) that the dated note must carry
R8_G47_TREES = ("47611ebcb15a112337087860c77de6099850636475d4fdf4f9698d6e669e5369",
                "63517b034255fec350cf34589540fe377257de9efba3340924cc6c804879101c")
R8_POST_LAUNCH = ("a post-launch hygiene row the operator schedules "
                  "(GATE-G48 decision on the open hygiene rows)")
R8_SITE_ROW = ("the post-launch site row the operator schedules for "
               "DF-CAP8.1-2 (a scoped `decompose-spec mode=extend` insert; "
               "GATE-G48 decision on the site and reader rows)")
# CAP8.2's routing decisions (REQ-LH-037): live home -> (owner, trigger)
R8_ROUTES = {
    "DF-R8.10-1": ("operator", R8_SITE_ROW),
    "DF-R8.10-2": ("operator", R8_SITE_ROW),
    "DF-R8.15-2": ("operator", R8_SITE_ROW),
    "DF-CAP8.1-2": ("operator", R8_SITE_ROW),
    "DF-R8.16-1": ("operator", "an operator-authorized pin of the 220 P4-C "
                   "r5c stores, then a later hh-gap-extract/1 and "
                   "hh-gap-analysis/1 version; due before any surface "
                   "states a P4-C network share"),
    "DF-CAP8.1-1": ("operator", "GATE-G48 (manifest 400): waive the posting "
                    "legs by an ADR that quotes the HUMAN-H25 decline and "
                    "names a revisit trigger, or schedule the posts as later "
                    "work"),
    "DF-CAP8.1-3": ("DOC8.1 (evidence card, FAQ and tutorial lines); "
                    "operator (the quickstart line)",
                    "DOC8.1's run (manifest 401) after GATE-G48; the "
                    "quickstart choice at GATE-G48 (an ADR amending "
                    "REQ-LC-205, or a revert, plus a byte-identity leg)"),
    "DF-CAP8.1-4": ("operator", "GATE-G48: accept ADR-0496, ADR-0491 and "
                    "ADR-0471 decision 7, and record the cold-reader waiver, "
                    "the post-1 image exception and the two gitleaks "
                    "allowlist entries, or leave the ids PARTIAL"),
    "DF-CAP8.1-6": ("operator", R8_POST_LAUNCH),
    "DF-CAP8.1-7": ("operator", "GATE-G48: accept CAP8.1's whole-round RI "
                    "re-check for R8.32f, R8.32g and R8.36a by ADR, or "
                    "direct dated RI addenda to the three run ledgers"),
    "DF-CAP8.2-1": ("operator", "GATE-G48: name REQ-LH-014 in a dated "
                    "ADR-0502 addendum accepting GATE-G49 as the second "
                    "spend authority (then MET-DIFFERENTLY), or leave it "
                    "PARTIAL"),
    "DF-CAP8.2-2": ("operator", "the chain-merge tooling verified against "
                    "auto-deleted head branches; GH-7 then runs from a "
                    "frozen act row with its own confirmation (Q-L52)"),
    "GATE-G48": ("operator", "the GATE-G48 signature (manifest 400), "
                 "REQ-LH-018's acceptance act"),
    "ADR-0499": ("operator", "ADR-0499's revisit trigger (a public-surface "
                 "change merged before the posts, or a new freeze): fired by "
                 "R8.38 and R8.38a and answered by the manifest's hold rule; "
                 "the waiver stands until the operator reopens it"),
    "DF-R8.21a-1": ("operator", R8_POST_LAUNCH),
    "DF-R8.21c-1": ("operator", R8_POST_LAUNCH + "; CAP8.1's proposed fix "
                    "(inherit_errexit, a named-target check, a "
                    "missing-target self-test)"),
    "DF-R8.24a-1": ("operator", "a follow-up row applying R8.24a's cleanup "
                    "pattern, scheduled by the operator"),
    "DF-R8.26-1": ("operator", "a follow-up row the operator schedules, "
                   "before the next CHANGELOG generation"),
    "DF-R8.29-1": ("operator", R8_POST_LAUNCH),
    "DF-R8.29-2": ("operator", R8_POST_LAUNCH),
    "DF-R8.30-1": ("operator", R8_POST_LAUNCH),
    "DF-R8.32-1": ("operator", "a post-launch reader fix the operator "
                   "schedules (the launch freeze is waived, ADR-0499)"),
    "DF-R8.34-2": ("operator", "the next ticket that touches scripts/ci/, "
                   "or a standalone fix the operator approves"),
}
# ids whose CAP8.1 home CAP8.2 itself was: the home CAP8.2 routes them to
R8_HOME_OVERRIDE = {"REQ-LH-014": "DF-CAP8.2-1"}
# CAP8.2's verdict movement over CAP8.1's matrix: (id, from, to, predicate)
R8_MOVES = [
    ("REQ-LH-015", "PARTIAL", "MET", "billing_cited"),
    ("REQ-LH-037", "MISSING", "MET", "register_complete"),
    ("REQ-LB-336", "PARTIAL", "MET", "vd2_verified"),
    ("REQ-LB-343", "PARTIAL", "MET", "g47_trees_noted"),
]
# out-of-chain obligations CAP8.2 verifies or routes (AC-6; REQ-LD-042)
R8_OBLIGATIONS = [
    ("Day-14 triage readout", "REQ-LE-144", "DF-CAP8.1-1"),
    ("Day-21 triage readout", "REQ-LE-144", "DF-CAP8.1-1"),
    ("Day-28 triage readout", "REQ-LE-144", "DF-CAP8.1-1"),
    ("Day-30 triage readout", "REQ-LE-144", "DF-CAP8.1-1"),
    ("Day-14 Round-9 route decision", "REQ-LE-146", "DF-CAP8.1-1"),
    ("GH-7 deleteBranchOnMerge", "REQ-LD-042", "DF-CAP8.2-2"),
]
# the discharge markers of scripts/deferrals-open.sh (gotcha 8), verbatim
R8_DISCHARGE = re.compile(
    r"\*\*DONE\*\*[ —]+20[0-9][0-9]-|\*\*DONE — 20[0-9][0-9]-|"
    r"DONE — (?:progress )?20[0-9][0-9]-|\*\*WONTFIX\*\*")
R8_TOKENS = ("OPEN", "PARTIAL", "DONE", "WONTFIX", "ACCEPTED-SKELETON",
             "CLOSED")


def r8_cells(line):
    """Split a table row on '|' outside backtick code spans (the
    deferrals-open.sh rule)."""
    cells, cur, code = [], "", False
    for ch in line.rstrip("\n"):
        if ch == "`":
            code = not code
        if ch == "|" and not code:
            cells.append(cur.strip())
            cur = ""
        else:
            cur += ch
    return cells[1:]


def r8_df_rows(text):
    """DEFERRALS rows -> {id: {unblocked_by, status, lead, open}}, read as
    scripts/deferrals-open.sh reads them: the status is the rightmost cell
    that leads with a canonical token (inline-pipe fragments to its right
    belong to it); a row is discharged iff that cell carries a dated
    discharge marker or leads with DONE/WONTFIX/CLOSED (gotcha 8)."""
    rows = {}
    for line in text.splitlines():
        if not line.startswith("| DF-"):
            continue
        c = r8_cells(line)
        si = None
        for i in range(len(c) - 1, 0, -1):
            if c[i].split(" ")[0].replace("*", "") in R8_TOKENS:
                si = i
                break
        if si is None:
            continue
        st = "|".join(c[si:]).strip()
        lead = st.split(" ")[0].replace("*", "")
        done = lead in ("DONE", "WONTFIX", "CLOSED") or \
            bool(R8_DISCHARGE.search(st))
        rows[c[0].split()[0]] = {"unblocked_by": c[3] if len(c) > 3 else "",
                                 "status": st, "lead": lead,
                                 "open": not done}
    return rows


def r8_status(text):
    """The readout's first Status token through the one reader (R9.5,
    ADR-0512); "" when it has none. Callers compare it to DONE / PASSED."""
    return _gate_status().readout_status(text) or ""


_GS = []


def _gate_status():
    """gate_status.py beside this file, loaded once by path."""
    if not _GS:
        import importlib.util
        here = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "gate_status.py")
        spec = importlib.util.spec_from_file_location("gate_status", here)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _GS.append(mod)
    return _GS[0]


def r8_base(v):
    return v.split("(")[0]


def verdict_sums(h):
    """The two sums over a verdict histogram (rounds 8 and 9)."""
    return {"engineering_closed": sum(h.get(k, 0) for k in R8_ENGINEERED),
            "requirement_satisfied": sum(h.get(k, 0) for k in R8_SATISFIED),
            "of": sum(h.values())}


def r8_ts(s):
    import datetime as _dt
    return _dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")


def manifest_rows(text, phase):
    """One phase's manifest rows -> [(seq, ticket id, kind, file, state)]."""
    out = []
    for line in text.splitlines():
        c = r8_cells(line)
        if len(c) >= 4 and c[2] == phase and c[1].startswith("`"):
            m = re.match(r"`[0-9]+[a-z]?_([A-Za-z0-9.-]+?)__", c[1])
            if m:
                out.append((c[0], m.group(1), c[3], c[1].strip("`"), c[-1]))
    return out


def r8_manifest_rows(text):
    """Round-8 manifest rows -> [(seq, ticket id, kind)]."""
    return [r[:3] for r in manifest_rows(text, "Round 8")]


class R8Checks:
    def __init__(self):
        self.rows = []

    def add(self, cid, ok, detail):
        self.rows.append({"check": cid, "verdict": "pass" if ok else "fail",
                          "detail": detail})
        return ok

    def ok(self):
        return all(r["verdict"] == "pass" for r in self.rows)


def r8_spend(ck, billing, probes, manifest_rows, h28_tail=""):
    """Spend per kind and per row (REQ-LH-014, REQ-LH-015): GAP-DX1 from
    HUMAN-H28's record (model figures as recorded, never recomputed);
    the GCP compute re-read (probe LR-8/LR-9) settles or keeps
    pending{clock}; every other Round-8 row is $0, basis: no billed act."""
    lr = {p["id"]: p for p in probes["probes"]}
    reread = {r["project"]: r for r in lr["LR-8"]["result"]}
    table_last = r8_ts(lr["LR-9"]["result"][0]["table_last_export"])
    per_ticket, kinds = {}, {"model": Decimal(0), "compute": Decimal(0)}
    settled = True
    for w in billing["windows"]:
        tk = w["window"].split()[0]
        comp = Decimal(w["compute"]["billed_usd"])
        model = Decimal(w["model"]["provider_usd"])
        rr = reread.get(w["project"])
        same = bool(rr) and Decimal(rr["cost_usd"]) == comp and \
            Decimal(rr["credits_usd"]) == Decimal(w["compute"]["credits_usd"])
        aged = (table_last - r8_ts(w["teardown"])).total_seconds() >= 86400
        ck.add("SP-reread-" + tk, same and aged,
               "%s: GCP re-read %s vs HUMAN-H28 %s; table exported %s, "
               "%s after teardown %s" % (
                   w["project"], rr and rr["cost_usd"], comp,
                   lr["LR-9"]["result"][0]["table_last_export"],
                   ">= 24 h" if aged else "< 24 h", w["teardown"]))
        settled = settled and same and aged
        per_ticket[tk] = {"compute_usd": str(comp), "model_usd": str(model),
                          "compute_class": w["compute"]["class"],
                          "model_class": w["model"]["class"],
                          "project": w["project"]}
        kinds["model"] += model
        kinds["compute"] += comp
    total = kinds["model"] + kinds["compute"]
    printed = Decimal(billing["totals"]["gap_dx1_billed_upper_usd"])
    # the sum is of HUMAN-H28's own components; a printed total that
    # differs passes only when a dated note on the readout discloses the
    # component sum (RI-05: the record itself is never edited)
    disclosed = str(total) in h28_tail
    ck.add("SP-total", total == printed or disclosed,
           "model %s + compute %s = %s; HUMAN-H28 printed total %s%s" % (
               kinds["model"], kinds["compute"], total, printed,
               "" if total == printed else
               " (differs by %s; %s)" % (total - printed, "disclosed by a "
                                          "dated note on the readout"
                                          if disclosed else "UNDISCLOSED")))
    ck.add("SP-ceilings", kinds["model"] <= R8_CEILINGS["model"]
           and kinds["compute"] <= R8_CEILINGS["compute"]
           and total <= R8_CEILINGS["total"],
           "model %s <= 14.00, compute %s <= 6.00, total %s <= 25.00" % (
               kinds["model"], kinds["compute"], total))
    others = [p for p in reread if p not in {w["project"]
                                             for w in billing["windows"]}]
    ck.add("SP-no-other-project", not others,
           "hh- projects billed since 2026-11-29 beyond the two windows: %s"
           % (others or "none"))
    rows = []
    for seq, tk, kind in manifest_rows:
        if tk in per_ticket:
            t = per_ticket[tk]
            rows.append({"seq": seq, "row": tk, "kind": kind,
                         "model_usd": t["model_usd"],
                         "compute_usd": t["compute_usd"],
                         "basis": "billed: HUMAN-H28 record (compute %s, "
                                  "model %s)" % (t["compute_class"],
                                                 t["model_class"])})
        else:
            rows.append({"seq": seq, "row": tk, "kind": kind,
                         "model_usd": "0", "compute_usd": "0",
                         "basis": "$0, basis: no billed act"})
    missing = [tk for tk in per_ticket if tk not in
               {r["row"] for r in rows}]
    ck.add("SP-rows", not missing and len(rows) > 0,
           "%d Round-8 rows; billed rows %s; window tickets not in the "
           "manifest: %s" % (len(rows), sorted(per_ticket), missing or
                             "none"))
    return {"by_kind": {"model_usd": str(kinds["model"]),
                        "compute_usd": str(kinds["compute"]),
                        "total_usd": str(total)},
            "compute_settlement": "settled" if settled else
            "pending{clock}",
            "model_settlement": "as recorded by HUMAN-H28 (never "
                                "recomputed)",
            "printed_total_usd": str(printed),
            "per_window": per_ticket, "rows": rows}


def r8_compute(root):
    def rd(key):
        with open(os.path.join(root, R8[key]), encoding="utf-8") as f:
            return f.read()

    def sha(key):
        with open(os.path.join(root, R8[key]), "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()

    ck = R8Checks()
    rows = list(csv.DictReader(io.StringIO(rd("matrix"))))
    dfs = r8_df_rows(rd("deferrals"))
    billing = json.loads(rd("billing"))
    probes = json.loads(rd("probes"))
    vd2 = json.loads(rd("vd2"))
    lr = {p["id"]: p for p in probes["probes"]}

    # ---- P: probe record integrity (AC-4) ---------------------------
    bad = [p["id"] for p in probes["probes"]
           if hashlib.sha256(p["raw"].encode()).hexdigest() != p["sha256"]]
    ck.add("P-sha256", not bad, "every probe's sha256 equals its raw "
           "output (%d probes; bad %s)" % (len(probes["probes"]),
                                            bad or "none"))

    # ---- S: the two sums, CAP8.1's and after CAP8.2's movement -----
    hist = {}
    for r in rows:
        hist[r8_base(r["verdict"])] = hist.get(r8_base(r["verdict"]), 0) + 1
    base = verdict_sums(hist)
    final = {r["id"]: r8_base(r["verdict"]) for r in rows}
    verdict_full = {r["id"]: r["verdict"] for r in rows}
    by_id = {r["id"]: r for r in rows}

    # ---- R: routing register ---------------------------------------
    preds = {}
    preds["billing_cited"] = (
        r8_status(rd("h28")) == "DONE"
        and lr["LR-8"]["result"] and
        all(any(w["project"] == x["project"] for x in lr["LR-8"]["result"])
            for w in billing["windows"]))
    preds["vd2_verified"] = (
        vd2.get("verdict") == "verified" and vd2.get("mismatch_count") == 0
        and vd2.get("mode") == "deploy"
        and vd2.get("commit") == lr["LR-5"]["result"]["main"]
        and vd2.get("pages_run", {}).get("conclusion") == "success")
    g47 = rd("g47")
    tail = g47.split("## Signature", 1)[-1]
    preds["g47_trees_noted"] = "## Dated note" in tail and all(
        t in tail for t in R8_G47_TREES)
    moved = []
    for rid, frm, to, pred in R8_MOVES:
        if pred == "register_complete":
            continue
        ok = final.get(rid) == frm and preds[pred]
        if ck.add("M-" + rid, ok, "%s %s -> %s by %s" % (
                rid, frm, to, pred)):
            final[rid] = to
            verdict_full[rid] = to
            moved.append(rid)
    routed, unrouted = [], []
    for rid in sorted(final):
        if final[rid] in R8_SATISFIED or rid == "REQ-LH-037":
            continue
        r = by_id[rid]
        home = R8_HOME_OVERRIDE.get(rid, r["routing"])
        if home == "accepted":
            m = re.search(r"\((ADR-\d+)\)", r["verdict"])
            home = m.group(1) if m else ""
        owner, trig = R8_ROUTES.get(home, ("", ""))
        live = home in R8_ROUTES and (not home.startswith("DF-")
                                      or dfs.get(home, {}).get("open"))
        if not (owner and trig and live):
            unrouted.append(rid)
        legs = r["owed_legs"] if r["owed_legs"].startswith("not_run") else ""
        routed.append({"id": rid, "verdict": verdict_full[rid],
                       "home": home, "owner": owner, "trigger": trig,
                       "state": "routed — never satisfied" +
                       ("; " + legs if legs else ""),
                       "owner_ticket": r["owning_tickets"]})
    ck.add("R-every-id", not unrouted, "%d unsatisfied ids routed with "
           "owner, trigger and a live home; unrouted %s" % (
               len(routed), unrouted or "none"))
    sat = [x["id"] for x in routed if final[x["id"]] in R8_SATISFIED]
    ck.add("R-never-satisfied", not sat and all(
        x["state"].startswith("routed") for x in routed),
        "no routed id is counted satisfied (REQ-LH-037)")
    opens = sorted(k for k, v in dfs.items() if v["open"] and (
        k.startswith("DF-R8.") or k.startswith("DF-CAP8.")))
    with_id = {x["home"] for x in routed}
    rows_only = [k for k in opens if k not in with_id]
    miss = [k for k in opens if k not in R8_ROUTES]
    ck.add("R-open-rows", not miss, "%d open Round-8 rows, each routed "
           "(owner, trigger); missing %s" % (len(opens), miss or "none"))
    obl = []
    for what, rid, home in R8_OBLIGATIONS:
        owner, trig = R8_ROUTES.get(home, ("", ""))
        state = ("not_run{pending_chain_tooling_verification}"
                 if rid == "REQ-LD-042" else "not_run{operator_declined}")
        obl.append({"obligation": what, "id": rid, "home": home,
                    "owner": owner, "trigger": trig, "state": state})
    gh7 = lr["LR-1"]["result"].get("delete_branch_on_merge") is False
    outcome = rd("outcome")
    ck.add("R-obligations", gh7 and all(
        o["owner"] and dfs.get(o["home"], {}).get("open") for o in obl)
        and all(o["obligation"].split(" readout")[0].split(" Round-9")[0]
                in outcome for o in obl[:5]),
        "post-day-7 obligations cited from the launch outcome record and "
        "routed; GH-7 live after-state delete_branch_on_merge=false (LR-1)")
    decline = "n/a{dx1_ran}" if (r8_status(rd("g46")) == "PASSED" and
                                r8_status(rd("g49")) == "PASSED") \
        else "decline path owed"
    ck.add("R-decline-path", decline == "n/a{dx1_ran}",
           "GATE-G46 %s, GATE-G49 %s -> %s" % (
               r8_status(rd("g46")), r8_status(rd("g49")), decline))
    # REQ-LH-037 moves only once the register itself holds
    reg_ok = ck.ok()
    if ck.add("M-REQ-LH-037", final.get("REQ-LH-037") == "MISSING"
              and reg_ok, "REQ-LH-037 MISSING -> MET by register_complete"):
        final["REQ-LH-037"] = "MET"
        verdict_full["REQ-LH-037"] = "MET"
        moved.append("REQ-LH-037")
    # a moved id whose CAP8.1 home is a DF row needs that row discharged
    stale = [rid for rid in moved if by_id[rid]["routing"].startswith("DF-")
             and dfs.get(by_id[rid]["routing"], {}).get("open")]
    ck.add("M-homes-closed", not stale, "every moved id's DF home is "
           "discharged in DEFERRALS.md; still open: %s" % (stale or "none"))
    fhist = {}
    for v in final.values():
        fhist[v] = fhist.get(v, 0) + 1
    after = verdict_sums(fhist)

    # ---- SP: spend --------------------------------------------------
    spend = r8_spend(ck, billing, probes,
                     r8_manifest_rows(rd("manifest")),
                     rd("h28").split("## Signature", 1)[-1])

    packet = {
        "schema": "hh-cap8-closure/1", "row": "CAP8.2",
        "producer": "docs/build/tools/cap5_closure.py --round 8",
        "inputs": {k: sha(k) for k in ("matrix", "deferrals", "manifest",
                                       "billing", "h28", "g46", "g49",
                                       "g47", "probes", "vd2", "outcome")},
        "sums": {"cap8_1": base, "after_cap8_2": after,
                 "histogram_cap8_1": dict(sorted(hist.items())),
                 "histogram_after": dict(sorted(fhist.items()))},
        "moves": [{"id": rid, "from": frm, "to": to, "by": pred}
                  for rid, frm, to, pred in R8_MOVES if rid in moved],
        "routing": routed, "open_rows": [
            {"id": k, "carries_ids": k in with_id,
             "owner": R8_ROUTES.get(k, ("", ""))[0],
             "trigger": R8_ROUTES.get(k, ("", ""))[1]} for k in opens],
        "obligations": obl, "decline_path": decline, "spend": spend,
        "checks": ck.rows,
        "counts": {"checks": len(ck.rows),
                   "passed": sum(r["verdict"] == "pass" for r in ck.rows),
                   "routed_ids": len(routed), "open_rows": len(opens),
                   "rows_without_ids": len(rows_only),
                   "obligations": len(obl)}}
    canon = json.dumps(packet, sort_keys=True, separators=(",", ":"))
    packet["packet_id"] = hashlib.sha256(canon.encode()).hexdigest()
    return packet, r8_register_md(packet), r8_spend_md(packet), ck.ok()


def r8_esc(s):
    return s.replace("|", "\\|")


def r8_register_md(p):
    L = ["# ROUTING_REGISTER — Round-8 routing register (CAP8.2)", "",
         "<!-- GENERATED by `python3 docs/build/tools/cap5_closure.py "
         "--round 8`; do not hand-edit. `--round 8 --check` fails on "
         "drift. -->", "",
         "REQ-LH-037: every unsatisfied REQ-L id is routed with owner and "
         "trigger. **A routed id is routed, never satisfied.** Basis: "
         "CAP8.1's `COVERAGE_MATRIX.csv` after CAP8.2's movement (packet "
         "`%s`, id `%s`)." % (R8["out"], p["packet_id"][:12]), "",
         "Two sums after CAP8.2: engineering closed **%d/%d**, requirement "
         "satisfied **%d/%d** (CAP8.1: %d and %d)." % (
             p["sums"]["after_cap8_2"]["engineering_closed"],
             p["sums"]["after_cap8_2"]["of"],
             p["sums"]["after_cap8_2"]["requirement_satisfied"],
             p["sums"]["after_cap8_2"]["of"],
             p["sums"]["cap8_1"]["engineering_closed"],
             p["sums"]["cap8_1"]["requirement_satisfied"]), "",
         "## 1. Unsatisfied ids (%d)" % len(p["routing"]), "",
         "| id | verdict | owner row | live home | owner | trigger | state |",
         "|---|---|---|---|---|---|---|"]
    for x in p["routing"]:
        L.append("| %s | %s | %s | %s | %s | %s | %s |" % (
            x["id"], r8_esc(x["verdict"]), x["owner_ticket"], x["home"],
            r8_esc(x["owner"]), r8_esc(x["trigger"]), r8_esc(x["state"])))
    L += ["", "## 2. Open Round-8 DEFERRALS rows (%d)" % len(p["open_rows"]),
          "", "Rows that carry an id above are marked; the others hold no "
          "REQ-L id and are routed here too.", "",
          "| row | carries ids | owner | trigger |", "|---|---|---|---|"]
    for x in p["open_rows"]:
        L.append("| %s | %s | %s | %s |" % (
            x["id"], "yes" if x["carries_ids"] else "no",
            r8_esc(x["owner"]), r8_esc(x["trigger"])))
    L += ["", "## 3. Out-of-chain obligations (%d)" % len(p["obligations"]),
          "", "The post-day-7 schedule of `%s` (AC-6) and GH-7 "
          "(REQ-LD-042). GATE-G46 decline path: `%s`." % (
              R8["outcome"], p["decline_path"]), "",
          "| obligation | id | state | live home | owner | trigger |",
          "|---|---|---|---|---|---|"]
    for o in p["obligations"]:
        L.append("| %s | %s | `%s` | %s | %s | %s |" % (
            o["obligation"], o["id"], o["state"], o["home"],
            r8_esc(o["owner"]), r8_esc(o["trigger"])))
    L.append("")
    return "\n".join(L)


def r8_spend_md(p):
    s = p["spend"]
    L = ["# SPEND_TABLE — Round-8 spend per row (CAP8.2)", "",
         "<!-- GENERATED by `python3 docs/build/tools/cap5_closure.py "
         "--round 8`; do not hand-edit. -->", "",
         "REQ-LH-014 / spec §7.5. GAP-DX1 figures from HUMAN-H28's record "
         "`%s` (model figures as recorded, never recomputed); compute "
         "settlement **%s** (GCP export re-read, probes LR-8 and LR-9). "
         "By kind: model USD %s, compute USD %s, total USD %s (ceilings "
         "14.00, 6.00 and 25.00)." % (
             R8["billing"], s["compute_settlement"],
             s["by_kind"]["model_usd"], s["by_kind"]["compute_usd"],
             s["by_kind"]["total_usd"]), "",
         "| seq | row | kind | model USD | compute USD | basis |",
         "|---|---|---|---|---|---|"]
    for r in s["rows"]:
        L.append("| %s | %s | %s | %s | %s | %s |" % (
            r["seq"], r["row"], r["kind"], r["model_usd"], r["compute_usd"],
            r8_esc(r["basis"])))
    L.append("")
    return "\n".join(L)


def r8_main(argv, root=None):
    return round_main(argv, root or ROOT, 8, R8, r8_compute)


def round_main(argv, root, rnd, paths, compute):
    """Write (or with --check compare) one round's packet and two tables."""
    check_only = "--check" in argv
    packet, reg, spend_md, ok = compute(root)
    blob = json.dumps(packet, indent=2, sort_keys=True,
                      ensure_ascii=False) + "\n"
    outs = ((paths["out"], blob), (paths["register"], reg),
            (paths["spend_md"], spend_md))
    if check_only:
        drift = []
        for rel, want in outs:
            p = os.path.join(root, rel)
            have = None
            if os.path.isfile(p):
                with open(p, encoding="utf-8") as f:
                    have = f.read()
            if have != want:
                drift.append(rel)
        print("cap5_closure --round %d --check: %s" % (
            rnd, "in sync" if not drift else "DRIFT " + ", ".join(drift)))
        return 0 if not drift and ok else 1
    for rel, want in outs:
        with open(os.path.join(root, rel), "w", encoding="utf-8") as f:
            f.write(want)
    c = packet["counts"]
    print("cap5_closure --round %d: checks %d/%d pass; routed %d ids, %d "
          "open rows, %d obligations; packet %s id=%s…" % (
              rnd, c["passed"], c["checks"], c["routed_ids"], c["open_rows"],
              c["obligations"], paths["out"], packet["packet_id"][:12]))
    for r in packet["checks"]:
        if r["verdict"] != "pass":
            print("  FAIL %s: %s" % (r["check"], r["detail"][:160]))
    return 0 if ok else 1


# ====================================================================
# Round-9 profile (CAP9.2, manifest 423; added 2026-12-31). The start is
# recomputed, not asserted: CAP8.1's matrix, plus CAP8.2's moves (R8_MOVES),
# plus the moves the operator ruled at GATE-G48. CAP9.1's matrix then moves
# the ids it verdicts. It reuses the Round-8 readers, checks class and sums.
# ====================================================================
R9 = {
    "matrix8": R8["matrix"],
    "g48": "docs/build/readouts/GATE-G48.md",
    "matrix": "docs/build/reports/round9/COVERAGE_MATRIX.csv",
    "coverage": "docs/build/planning/2026-12-24_round9-coverage.json",
    "amendments": "docs/build/planning/2026-12-24_round9-amendments.jsonl",
    "deferrals": DEFERRALS,
    "manifest": MANIFEST,
    "g51": "docs/build/readouts/GATE-G51.md",
    "h37": "docs/build/readouts/HUMAN-H37.md",
    "probes": "docs/build/reports/round9/2026-12-31-cap9.2-live-reads.json",
    "vd": "docs/build/reports/site/2026-12-31-deploy-verify-7edb7e5a.json",
    "out": "docs/build/reports/2026-12-31-cap9.2-closure.json",
    "register": "docs/build/reports/round9/ROUTING_REGISTER.md",
    "spend_md": "docs/build/reports/round9/SPEND_TABLE.md",
}
R9_INPUTS = ("matrix8", "g48", "matrix", "coverage", "amendments",
             "deferrals", "manifest", "g51", "h37", "probes", "vd")
R9_START_COMMIT = "c1f6aa8d"  # the last deploy CAP8.2 verified (VD-2)
R9_DECLINED = "dx1_rerun_declined"
# GATE-G48's ruled moves: (readout ruling number, from, to, ids)
R9_G48_MOVES = [
    ("1", "MET-ENGINEERED", "WAIVED", (
        "REQ-LC-230", "REQ-LE-107", "REQ-LE-136", "REQ-LE-137", "REQ-LE-142",
        "REQ-LE-143", "REQ-LE-144", "REQ-LE-146", "REQ-LE-147",
        "REQ-LH-031")),
    ("2", "PARTIAL", "MET", (
        "REQ-LB-225", "REQ-LE-015", "REQ-LE-102", "REQ-LE-104", "REQ-LE-105",
        "REQ-LE-123", "REQ-LE-126", "REQ-LE-127")),
    ("5", "PARTIAL", "MET-DIFFERENTLY", ("REQ-LH-028",)),
    ("6", "PARTIAL", "MET-DIFFERENTLY", ("REQ-LH-014",)),
    ("13", "PARTIAL", "MET", ("REQ-LH-018",)),
]
R9_SCHEDULE = ("the operator schedules a hygiene row (GATE-G55 item %d); with "
               "no ruling, ")
# live home -> (owner, trigger, withheld claim). The first four triggers are
# the operator's rulings; the DF-CAP9.1 rows are CAP9.2's proposals.
R9_ROUTES = {
    "DF-R8.10-1": ("operator", "the operator rewords REQ-LA-009, or a pinned "
                   "record states the name part \"verdict-level parity with "
                   "the original untested\" (ruled 2026-12-30T01:24:26Z)",
                   "the full baseline name on `/phase-4/` and in the reader "
                   "docs"),
    "DF-R8.16-1": ("operator", "an operator-authorized pin of the 220 P4-C "
                   "r5c stores (GATE-G52 item 1)",
                   "any P4-C network share or residual on any surface"),
    "DF-CAP8.2-2": ("operator", "the chain-merge tooling verified against "
                    "auto-deleted head branches; GH-7 then runs from a frozen "
                    "act row with its own confirmation (GATE-G52 item 4)",
                    "that `delete_branch_on_merge` is on"),
    "DF-R9.15-1": ("operator", "the operator authorizes a local, sha-checked "
                   "copy of the Wc run-root archive (GATE-G54 item 7)",
                   "that no Wc cell-report classification changed under the "
                   "fix"),
    "DF-CAP9.1-1": ("operator", "the operator schedules a site row, or "
                    "rewords the clause by amendment and ADR (GATE-G55 item "
                    "4); with no ruling, the next ticket that changes chart "
                    "(a) or its table", "that REQ-LB-223 is met"),
    "DF-CAP9.1-2": ("DOC9.1", "DOC9.1's run (manifest 425), after GATE-G55",
                    "that the evidence card states the current dataset pin"),
    "DF-CAP9.1-3": ("operator", R9_SCHEDULE % 5 + "the next ticket that touches "
                    "`scripts/ci/` or `scripts/check-*.sh`, or the next red "
                    "run with a broken pipe",
                    "that no shell check can fail at random on a broken pipe"),
    "DF-CAP9.1-4": ("operator", R9_SCHEDULE % 6 + "the next ticket that touches "
                    "`scripts/ci/test-check-site.sh`, or its next red run at "
                    "the page cap",
                    "that the fixture has a stated margin under the cap"),
    "DF-CAP9.1-5": ("operator", R9_SCHEDULE % 7 + "the next ticket that touches "
                    "one of the 23 test files",
                    "that the Rust tests leave no temporary directory"),
    "ADR-0499": ("operator", "a public-surface change merged before the "
                 "posts, or a new freeze; it fired in Round 9 and the hold "
                 "rule answers it, so the waiver stands until the operator "
                 "reopens it", "that the launch freeze was kept"),
    "ADR-0504": ("operator", "any later operator decision to post",
                 "that any launch post, reply or triage happened"),
}
# GATE-G52's questions and the row each "stay" or "keep off" ruling left
R9_G52 = [("1", "DF-R8.16-1", "stay PARTIAL"),
          ("2 (returned 2026-12-29T23:52:11Z)", "DF-R8.10-1",
           "stay PARTIAL"),
          ("4", "DF-CAP8.2-2", "keep off")]


R9_LATER = ("GATE-G55", "DOC9.1")  # rows that run after this closure


def r9_hist(verdicts):
    h = {}
    for v in verdicts.values():
        h[r8_base(v)] = h.get(r8_base(v), 0) + 1
    return h


def r9_start(ck, rows8, g48):
    """The verdicts after GATE-G48, recomputed from the Round-8 records."""
    cur = {r["id"]: r["verdict"] for r in rows8}
    bad = []
    for rid, frm, to, _ in R8_MOVES:
        if r8_base(cur.get(rid, "")) != frm:
            bad.append(rid)
        cur[rid] = to
    block = g48.split("## Operator rulings", 1)[-1].split("## Signature")[0]
    for num, frm, to, ids in R9_G48_MOVES:
        line = next((x for x in block.splitlines()
                     if x.startswith(num + ". **")), "")
        for rid in ids:
            if r8_base(cur.get(rid, "")) != frm or rid not in line:
                bad.append(rid)
            m = re.search(r"→ %s(\(ADR-\d+\))" % to, line)
            cur[rid] = to + (m.group(1) if m else "")
    s = verdict_sums(r9_hist(cur))
    signed = "%d/%d" % (s["requirement_satisfied"], s["of"])
    ck.add("S-start", not bad and r8_status(g48) == "PASSED" and
           "**Requirement satisfied** (MET + MET-DIFFERENTLY)" in block and
           "= **%s**" % signed in block and
           "= **%d/%d**" % (s["engineering_closed"], s["of"]) in block,
           "GATE-G48's sums recomputed from CAP8.1's matrix, CAP8.2's moves "
           "and the ruled moves: engineering closed %d, satisfied %d of %d; "
           "ids whose move does not match the readout: %s" % (
               s["engineering_closed"], s["requirement_satisfied"], s["of"],
               bad or "none"))
    return cur, s


def r9_spend(ck, root, rows, h37, g51):
    """Every Round-9 manifest row with its basis. No row billed anything:
    the re-run was declined, so its cells are n/a, not a $0 measurement."""
    declined = (r8_status(h37) == "DONE" and r8_status(g51) == "PASSED"
                and "n/a{%s}" % R9_DECLINED in h37
                and "(d) No new window (Recommended)" in g51)
    ck.add("SP-declined", declined, "GATE-G51 PASSED with no new window and "
           "HUMAN-H37 DONE with billing n/a{%s}; no GATE-G53 envelope exists "
           "to compare with" % R9_DECLINED)
    out, bad = [], []
    for seq, tk, kind, fn, state in rows:
        unused = re.fullmatch(r"`unused\{([a-z0-9_]+)\}`", state)
        with open(os.path.join(root, "docs/tickets", fn),
                  encoding="utf-8") as f:
            m = re.search(r"\*\*Spend:\*\* *([^\n·]*)", f.read())
        said = m.group(1).strip() if m else ""
        if unused and unused.group(1) == R9_DECLINED or tk == "HUMAN-H37":
            usd, basis = "n/a", "n/a{%s}" % R9_DECLINED
            if tk == "HUMAN-H37":
                basis += "; the reconciliation row itself made no billed act"
        else:
            usd, basis = "0", "$0, basis: no billed act"
            if tk in R9_LATER:
                basis += " (not run yet; its contract authorizes no spend)"
            if unused:
                basis += " (`unused{%s}`)" % unused.group(1)
            elif not said.startswith(("USD 0", "none")):
                bad.append(tk)
        out.append({"seq": seq, "row": tk, "kind": kind, "model_usd": usd,
                    "compute_usd": usd, "basis": basis})
    na = [r["row"] for r in out if r["model_usd"] == "n/a"]
    ck.add("SP-rows", bool(out) and not bad and declined, "%d Round-9 rows: "
           "%d at $0, %d n/a (%s); rows whose contract does not say USD 0 or "
           "none: %s" % (len(out), len(out) - len(na), len(na),
                         ", ".join(na), bad or "none"))
    return {"by_kind": {"model_usd": "0", "compute_usd": "0",
                        "total_usd": "0"},
            "rerun": "n/a{%s}" % R9_DECLINED, "rows": out}


def r9_adrs(root):
    """ADRs whose own Status bullet leads with Proposed; the Round-9 ones are
    those whose Ticket bullet names an R9 row."""
    prop, r9 = [], []
    for p in sorted(glob.glob(os.path.join(root, "docs/adr/ADR-*.md"))):
        with open(p, encoding="utf-8") as f:
            t = f.read()
        if re.search(r"^- \*\*Status:\*\* Proposed\b", t, re.M):
            prop.append(os.path.basename(p)[:8])
            if re.search(r"^- \*\*Ticket:\*\* R9\.", t, re.M):
                r9.append(prop[-1])
    return {"proposed": prop, "proposed_round9": r9}


def r9_compute(root):
    def rd(key):
        with open(os.path.join(root, R9[key]), encoding="utf-8") as f:
            return f.read()

    ck = R8Checks()
    dfs = r8_df_rows(rd("deferrals"))
    probes = json.loads(rd("probes"))
    lr = {p["id"]: p for p in probes["probes"]}
    vd = json.loads(rd("vd"))
    cov = json.loads(rd("coverage"))
    amend = [json.loads(x)["change"] for x in rd("amendments").splitlines()
             if x.strip()]
    rows9 = list(csv.DictReader(io.StringIO(rd("matrix"))))
    ids9 = {r["id"]: r for r in rows9 if r["class"] == "id"}

    # ---- P: probes (AC-3, BM-TAIL-04) --------------------------------
    bad = [p["id"] for p in probes["probes"]
           if hashlib.sha256(p["raw"].encode()).hexdigest() != p["sha256"]]
    ck.add("P-sha256", not bad, "every probe's sha256 equals its raw output "
           "(%d probes; bad %s)" % (len(lr), bad or "none"))
    close = r8_ts(probes["close_at"])
    old = [i for i, p in lr.items() if not
           0 <= (close - r8_ts(p["read_at"])).total_seconds() <= 86400]
    ck.add("P-fresh", not old, "every probe was read within 24 h before the "
           "close at %s; stale %s" % (probes["close_at"], old or "none"))

    # ---- VD: the deployed site at the merged tip ---------------------
    tip = lr["LR-5"]["result"]["main"]
    runs = lr["LR-6"]["result"]["runs"]
    ck.add("VD-tip", vd.get("verdict") == "verified"
           and vd.get("mismatch_count") == 0 and vd.get("mode") == "deploy"
           and vd.get("commit") == tip
           and vd.get("pages_run", {}).get("conclusion") == "success",
           "deploy verification at main %s: verdict %s, mismatches %s" % (
               tip[:8], vd.get("verdict"), vd.get("mismatch_count")))
    red = [r["sha"][:8] for r in runs if r["conclusion"] != "success"]
    ck.add("VD-deploys", bool(runs) and runs[0]["sha"] == tip and not red
           and not any(r["sha"].startswith(R9_START_COMMIT) for r in runs),
           "%d deploys of main after %s, newest %s; not successful: %s" % (
               len(runs), R9_START_COMMIT, runs and runs[0]["sha"][:8],
               red or "none"))
    gh7 = lr["LR-1"]["result"].get("delete_branch_on_merge") is False
    ck.add("VD-gh7", gh7, "GH-7 is off: delete_branch_on_merge=false (LR-1)")

    # ---- S: the sums -------------------------------------------------
    cur, start = r9_start(ck, list(csv.DictReader(
        io.StringIO(rd("matrix8")))), rd("g48"))
    unsat = {i for i, v in cur.items() if r8_base(v) not in R8_SATISFIED}
    planned = {x["id"] for x in cov["ids"]} | {
        x["id"] for x in cov["deferred_beyond_round9"]}
    ck.add("S-universe", unsat == planned == set(ids9), "the %d ids not "
           "satisfied after GATE-G48 are the register's and CAP9.1's; "
           "differences: %s" % (len(unsat), sorted(
               (unsat ^ planned) | (unsat ^ set(ids9))) or "none"))
    added = [c["id"] for c in amend if c["op"] == "append-id"
             and c["id"].startswith("REQ-L")]
    ck.add("S-denominator", not added, "%d amendment lines append no REQ-L "
           "id, so the denominator stays %d; appended: %s" % (
               len(amend), start["of"], added or "none"))
    home = {x["id"]: x["live_home"] for x in cov["ids"]}
    moves, badm = [], []
    for rid in sorted(ids9):
        r, frm = ids9[rid], cur[rid] if rid in cur else ""
        if r8_base(r["verdict"]) == r8_base(frm):
            continue
        if not r["evidence"] or (r8_base(r["verdict"]) in R8_SATISFIED
                                 and dfs.get(home.get(rid), {}).get("open")):
            badm.append(rid)
        moves.append({"id": rid, "from": frm, "to": r["verdict"],
                      "by": r["owning_tickets"], "home": home.get(rid, ""),
                      "evidence": r["evidence"]})
        cur[rid] = r["verdict"]
    ck.add("S-moves", not badm, "%d moves, each with CAP9.1's evidence and "
           "its Round-8 home discharged; not: %s" % (len(moves),
                                                     badm or "none"))
    hist = r9_hist(cur)
    after = verdict_sums(hist)

    # ---- T: lead tokens (deliverable 5) ------------------------------
    odd = [k for k, v in dfs.items() if not v["open"]
           and v["lead"] not in ("DONE", "WONTFIX", "CLOSED")]
    ck.add("T-lead", not odd, "no DEFERRALS row leads with an open token "
           "while its cell carries a dated discharge; found %s" % (
               odd or "none"))
    dfv = {r["id"]: r["verdict"] for r in rows9 if r["class"] == "df-row"}
    odd = [k for k, v in dfv.items()
           if k not in dfs or dfs[k]["open"] == (v == "MET")]
    ck.add("T-verdicts", not odd, "%d DF rows: MET is discharged and every "
           "other one is open in DEFERRALS.md; disagree %s" % (
               len(dfv), odd or "none"))

    # ---- R: the routing register -------------------------------------
    routed, unrouted = [], []
    for rid in sorted(cur):
        if r8_base(cur[rid]) in R8_SATISFIED:
            continue
        r = ids9.get(rid, {})
        h = r.get("routing", "")
        if h == "accepted":
            m = re.search(r"\((ADR-\d+)\)", cur[rid])
            h = m.group(1) if m else ""
        owner, trig, held = R9_ROUTES.get(h, ("", "", ""))
        if not trig or (h.startswith("DF-")
                        and not dfs.get(h, {}).get("open")):
            unrouted.append(rid)
        routed.append({"id": rid, "verdict": cur[rid], "home": h,
                       "owner": owner, "trigger": trig, "withheld": held,
                       "owner_ticket": r.get("owning_tickets", ""),
                       "state": "routed — never satisfied"})
    ck.add("R-every-id", not unrouted and
           len(routed) == after["of"] - after["requirement_satisfied"],
           "%d unsatisfied ids, each with a live home, an owner and a "
           "trigger; unrouted %s" % (len(routed), unrouted or "none"))
    opens = sorted(k for k, v in dfs.items() if v["open"])
    miss = [k for k in opens if k not in R9_ROUTES]
    stale = [k for k in R9_ROUTES if k.startswith("DF-") and k not in opens]
    ck.add("R-open-rows", not miss and not stale, "%d open DEFERRALS rows "
           "over all rounds, each routed; missing %s; routed but closed %s"
           % (len(opens), miss or "none", stale or "none"))
    dead = [c["id"] for c in amend if c["op"] == "defer"
            and c["id"].startswith("DF-") and c["id"] not in opens]
    dead += [k for _, k, _ in R9_G52 if k not in opens]
    ck.add("R-deferred", not dead, "every row deferred beyond Round 9, and "
           "every GATE-G52 stay or keep-off ruling, is open and routed; not: "
           "%s" % (dead or "none"))
    with_id = {x["home"] for x in routed}

    # ---- G: Round-9 gate and HUMAN rows (GATE-G55 threshold 3) -------
    mrows = manifest_rows(rd("manifest"), "Round 9")
    gates = []
    for seq, tk, kind, fn, state in mrows:
        if kind not in ("gate", "human") or tk == "GATE-G55":
            continue
        st = state.strip("`") if state.startswith("`unused{") else ""
        p = os.path.join(root, "docs/build/readouts", tk + ".md")
        if not st and os.path.isfile(p):
            with open(p, encoding="utf-8") as f:
                st = r8_status(f.read())
        gates.append({"seq": seq, "row": tk, "state": st or "none"})
    open_g = [g["row"] for g in gates if not (
        g["state"] in ("PASSED", "DONE", "DECLINED")
        or g["state"].startswith("unused{"))]
    ck.add("G-gates", bool(gates) and not open_g, "%d Round-9 gate and HUMAN "
           "rows before GATE-G55 are dispositioned; not: %s" % (
               len(gates), open_g or "none"))

    spend = r9_spend(ck, root, mrows, rd("h37"), rd("g51"))
    packet = {
        "schema": "hh-cap9-closure/1", "row": "CAP9.2",
        "producer": "docs/build/tools/cap5_closure.py --round 9",
        "inputs": {k: hashlib.sha256(rd(k).encode()).hexdigest()
                   for k in R9_INPUTS},
        "sums": {"after_gate_g48": start, "after_cap9_2": after,
                 "histogram_after": dict(sorted(hist.items()))},
        "moves": moves, "routing": routed,
        "open_rows": [{"id": k, "carries_ids": k in with_id,
                       "owner": R9_ROUTES.get(k, ("",) * 3)[0],
                       "trigger": R9_ROUTES.get(k, ("",) * 3)[1],
                       "withheld": R9_ROUTES.get(k, ("",) * 3)[2]}
                      for k in opens],
        "gate_g52": [{"item": i, "row": k, "ruling": r}
                     for i, k, r in R9_G52],
        "gates": gates, "adrs": r9_adrs(root), "spend": spend,
        "deploys": [{"sha": r["sha"], "run": r["id"],
                     "conclusion": r["conclusion"]} for r in runs],
        "checks": ck.rows,
        "counts": {"checks": len(ck.rows),
                   "passed": sum(r["verdict"] == "pass" for r in ck.rows),
                   "routed_ids": len(routed), "open_rows": len(opens),
                   "obligations": 0}}
    canon = json.dumps(packet, sort_keys=True, separators=(",", ":"))
    packet["packet_id"] = hashlib.sha256(canon.encode()).hexdigest()
    return packet, r9_register_md(packet), r9_spend_md(packet), ck.ok()


def r9_register_md(p):
    a, b = p["sums"]["after_cap9_2"], p["sums"]["after_gate_g48"]
    L = ["# ROUTING_REGISTER — Round-9 routing register (CAP9.2)", "",
         "<!-- GENERATED by `python3 docs/build/tools/cap5_closure.py "
         "--round 9`; do not hand-edit. -->", "",
         "Every REQ-L id and DEFERRALS row not satisfied after Round 9, with "
         "its live home, owner and trigger. **A routed id is routed, never "
         "satisfied.** Packet `%s`, id `%s`." % (R9["out"],
                                                 p["packet_id"][:12]), "",
         "Two sums: engineering closed **%d/%d**, requirement satisfied "
         "**%d/%d** (after GATE-G48: %d and %d)." % (
             a["engineering_closed"], a["of"], a["requirement_satisfied"],
             a["of"], b["engineering_closed"], b["requirement_satisfied"]),
         "", "## 1. Unsatisfied ids (%d)" % len(p["routing"]), "",
         "| id | verdict | owner row | live home | owner | trigger | state |",
         "|---|---|---|---|---|---|---|"]
    for x in p["routing"]:
        L.append("| " + " | ".join(r8_esc(x[k]) for k in (
            "id", "verdict", "owner_ticket", "home", "owner", "trigger",
            "state")) + " |")
    L += ["", "## 2. Open DEFERRALS rows, all rounds (%d)"
          % len(p["open_rows"]), "",
          "| row | carries ids | owner | trigger | withheld claim |",
          "|---|---|---|---|---|"]
    for x in p["open_rows"]:
        L.append("| %s | %s | %s | %s | %s |" % (
            x["id"], "yes" if x["carries_ids"] else "no",
            r8_esc(x["owner"]), r8_esc(x["trigger"]), r8_esc(x["withheld"])))
    L += ["", "## 3. GATE-G52 items ruled \"stay\" or \"keep off\" (%d)"
          % len(p["gate_g52"]), "", "No item was ruled WONTFIX.", "",
          "| item | ruling | row above |", "|---|---|---|"]
    for x in p["gate_g52"]:
        L.append("| %s | %s | %s |" % (x["item"], x["ruling"], x["row"]))
    L += ["", "## 4. Round-9 gate and HUMAN rows before GATE-G55 (%d)"
          % len(p["gates"]), "", "| seq | row | state |", "|---|---|---|"]
    for g in p["gates"]:
        L.append("| %s | %s | %s |" % (g["seq"], g["row"], g["state"]))
    L.append("")
    return "\n".join(L)


def r9_spend_md(p):
    s = p["spend"]
    na = sum(r["model_usd"] == "n/a" for r in s["rows"])
    L = ["# SPEND_TABLE — Round-9 spend per row (CAP9.2)", "",
         "<!-- GENERATED by `python3 docs/build/tools/cap5_closure.py "
         "--round 9`; do not hand-edit. -->", "",
         "The GAP-DX1 re-run is `%s`: GATE-G51 opened no window, so HUMAN-H37 "
         "had no bill to read and no GATE-G53 envelope exists. By kind: model "
         "USD %s, compute USD %s, total USD %s. %d rows: %d at $0, %d n/a. "
         "The $0 basis is each contract and the absence of any billed act in "
         "the records; no billing export was read for Round 9." % (
             s["rerun"], s["by_kind"]["model_usd"],
             s["by_kind"]["compute_usd"], s["by_kind"]["total_usd"],
             len(s["rows"]), len(s["rows"]) - na, na), "",
         "| seq | row | kind | model USD | compute USD | basis |",
         "|---|---|---|---|---|---|"]
    for r in s["rows"]:
        L.append("| %s | %s | %s | %s | %s | %s |" % (
            r["seq"], r["row"], r["kind"], r["model_usd"], r["compute_usd"],
            r8_esc(r["basis"])))
    L.append("")
    return "\n".join(L)


def r9_main(argv, root=None):
    return round_main(argv, root or ROOT, 9, R9, r9_compute)


if __name__ == "__main__":
    if sys.argv[1:3] == ["--round", "8"]:
        sys.exit(r8_main(sys.argv[3:]))
    if sys.argv[1:3] == ["--round", "9"]:
        sys.exit(r9_main(sys.argv[3:]))
    sys.exit(main())
