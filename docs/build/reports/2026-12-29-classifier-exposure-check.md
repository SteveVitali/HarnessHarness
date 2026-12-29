# Classifier exposure check: did the two GAP-DX1 defects change any other committed classification since R6.9? (R9.15)

- **Recorded:** 2026-12-29T11:55:46Z · **Ticket:** R9.15 (manifest 410b), deliverables 3 and 4 · **Authority:** the GATE-G51 readout's open question, "exposure beyond GAP-DX1", and GATE-G51 item 5(b). Outcomes are handled as the operator ruled (GATE DECISIONS 2026-12-28T16:04:12Z): "Affected → correct via G54; unexaminable → disclose (Recommended)".
- **Evidence index:** `2026-12-29-classifier-exposure-check.json` beside this file (`hh-classifier-exposure/1`, canonical JSON, `.sha256` sidecar). It holds the census, the screen counts, the 152 fixed-code reads and one outcome for each of its 41 record rows.
- **Evidence class:** an offline re-reading of sealed local harvests and committed records, not live evidence (RI-13). It holds no secret and no task, test, solution, oracle or trajectory text; every harvest byte went through `hh-secret-scan redact`.
- **Publication:** none. This is a build record (GATE DECISIONS 2026-12-28T16:10:50Z). Corrections and limits are published only through GATE-G54.

## 1. Census (since R6.9 `73c5694c`, 2026-11-07)

- **Commits.** Five commits changed `verdict.rs` before the fix: `73c5694c`, `fe87c637`, `b8310b68`, `6b811619` and `a70efad7`. Two changed `gap_dx1.rs` (`settle`): `3ac842e7` and `ccc416f3`. The fix is `38b8278c`. Defect 1 (`ctrf_facts` reading through the strict parser) is present at every one of those `verdict.rs` versions and at the g49 runner `cf86a3ec`. Defect 2 exists only in `gap_dx1::settle`, which only GAP-DX1 windows run. The fix touches only `ctrf_facts`, `MediatorRow` and rule 4 of `classify`, and rules 1–2 are byte-unchanged.
- **Consumers.**
  - `hh_w1` `h_run_once` classifies and records the classification in each cell report, with no flags.
  - `arm_run_once` classifies only from R8.34 on, so the Round-6 arm-run windows W4, W4x, W4xv, Ws1 and Ws1r recorded no classification.
  - `cell` classifies nothing.
  - `harbor` reads reward files only (rule 2).
  - `reproof` folds its discordance classes from success booleans and denied hosts.
  - `verify_hosts` reads denied hosts only, and the fix keeps every deny.
  - `gap_dx1` settles GAP-DX1 windows.
- **Which classifications can change.** Only rule-4 outputs can change, that is `verifier_unavailable:bootstrap:egress_denied`, `upstream_error` or `signature`. Rule 4 fires only at reward 0, and a slot it no longer catches is decided at reward 0. So no pass boolean changes under the fix, and nothing folded from one does. Only a recorded classification string, or a GAP-DX1 settlement, can change.

## 2. Record-text screen

- **Committed records outside the harvests (851 files).** Classification-like values appear only in these records:
  - S4 and R5.57 (`inconclusive{verifier_unavailable:no_parseable_verdict}`). These predate the classifier (`predates_classifier`), and no later record re-read them through it.
  - W4's 20 `verifier_unavailable{env_closed_or_unmounted}`. These come from `w4-main-driver.py`'s own verifier step, not from `classify`.
  - P4x1 and P4-C (`verifier_timeout`), from those drivers' own verifier step.
  - smoke1 and smoke2.
  - The GAP-DX1 g49 records.
- **Local harvests.** All 27 local sealed archives match their receipts by sha256. Their cell reports hold rule-4 outputs only in these windows:
  - Wc4: 18 `egress_denied`
  - Wc7: 38 `signature`
  - Wc8: 4 `signature`
  - Wc10: 1 `signature`
  - smoke1: 2 `egress_denied`
  - g49: 8 `egress_denied`

  Every other classification is `decided`, `verifier_timeout` or `reward_missing`.
- **The two flag effects of defect 1.** No committed or published record carries either flag, because cell reports record none. In the 15 screened harvests:
  - reward-1 slots whose CTRF report has failures: **0**;
  - reward-0 slots decided through rule 4's fallback even though their CTRF report names collected tests, which the old code flagged `infra_suspected:verifier_no_report`: **44** (smoke2 1, smoke4 2, Wc9 8, Wc10 2, g49 31).

  Every CTRF report naming collected tests carries a non-integer number.

## 3. Fixed-code reads

`hh-w1 reclassify` made 152 reads: g49 85 (deliverable 2), Wc4 18, Wc7 38, Wc8 4, Wc10 1, and smoke1 6, which covers all of its cells. **9 changed:** the expected eight g49 slots and one smoke1 cell, `pytorch-model-cli/H-allow-diag/r0`. That cell's CTRF report names collected tests, so the fixed code decides it at reward 0 rather than `verifier_unavailable:bootstrap:egress_denied`. Its pass state does not change, and its verify-phase denies stay recorded. Every Wc rule-4 slot is unchanged.

## 4. Outcomes and the close-boundary list

- **`affected_published`, each with its own dated correction:**
  - the g49 window record and results-disclosed record → `2026-12-29-gap-dx1-g49-correction.json`;
  - smoke1's window record, which is published as file `smoke1/run-root/smoke1-window-record.json` of the public archive dataset (revision `8803d5ef`, through `external-2026-12-07.json`), together with its sealed cell report → `smoke/2026-12-29-smoke1-correction.json`.
- **`not_examined{harvest_not_local}`, published by pin → DF-R9.15-1 with a disclosed limit:** the Wc window's 141 cell reports (archive `5f9d8f88…`, neither committed nor retained). Its harvest receipt is reached from the 2026-12-07 publication. No published file carries those classifications, and Wc's published reproof results cannot change under the fix. The disclosed limit, which R9.7 carries, is quoted verbatim in the DF row and the index.
- **`affected_unpublished`:** the committed `smoke/2026-11-16-smoke1.json` and the g49 results record. The same corrections cover both.
- **`unaffected`:** every other row of the index, 34 in all.
