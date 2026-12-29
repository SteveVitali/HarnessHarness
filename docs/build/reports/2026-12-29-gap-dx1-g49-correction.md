# GAP-DX1 dated post hoc correction: the eight arm-A `hf-model-inference` slots under the fixed classifier (R9.15)

- **Recorded:** 2026-12-29T11:35:46Z · **Ticket:** R9.15 (manifest 410b, `docs/tickets/410b_R9.15__dx1-correction-exposure.md`) · **Authority:** GATE-G51 item 5, "(b) Dated correction beside frozen records (Recommended)" (LEDGER GATE DECISIONS 2026-12-24T18:27:58Z, operator verbatim).
- **Label:** post hoc correction, **not confirmatory** (GATE-G51 item 4; the amendment record `2026-12-28-gap-dx1-prereg-amendment.md` § 5).
- **Result of record for Round 8:** `inconclusive{unresolved_cell}`, as the frozen results record `2026-12-22-gap-dx1-g49-results.json` (`fd2e60cb…`) states it. That record and every other frozen Round-8 record stay byte-unchanged and of record.
- **Evidence index:** `2026-12-29-gap-dx1-g49-correction.json` beside this file (`hh-gap-dx-correction/1`, canonical JSON, `.sha256` sidecar). It holds the pins, the 85 per-attempt rows and the fold's refusal verbatim.
- **Evidence class:** a deterministic re-reading of sealed, collected bytes, offline at USD 0. It is not a new verifier run and not live evidence (RI-13).
- **What this record holds:** classification strings, settlement classes and causes, reward ppm, flags, attempt ids, file paths and sha256 values. It holds no secret, no task, test, solution or oracle text and no model output (RI-10).
- **Publication:** none. A committed build record is not publication (GATE DECISIONS 2026-12-28T16:10:50Z). This correction is published only through GATE-G54 and R9.11.

## 1. What was re-read

The sealed harvest `~/hh-retained/dx1-dx1-gate-g49/harvest/run-root.tar.gz` hashed to `8c746e3e…`, equal to the harvest receipt. Its retained `MANIFEST.sha256` is byte-identical to the committed one (`4b80fb83…`). For each of the window's 85 attempts, the slot's sealed members were streamed by name, each through `hh-secret-scan redact`, into one scratch directory. The members were the cell report, the verify-layer `policy.json`, the settle request, the `collect/` reward files, the CTRF report and test streams, and the mediator store. The 10,029 proxy-store blobs that the settle requests name were streamed the same way. The archive was never extracted whole.

The 850 slot members carried 0 redactor hits, and every one matches `MANIFEST.sha256`. 296 proxy-store blobs did carry hits, all in the model-proxy traffic of the four `sanitize-git-repo` attempts (this record does not look at what matched). For each of those blobs, the facts `settle` reads were compared between the sealed and the redacted bytes: the upstream status, the proxy disposition, the reservation's `premature` and the response's context-length phrases. They are equal in 171 of 171 receipts and responses, and `reclassify` reads no request body. So the redaction cannot move a settlement class.

## 2. How

The entry point is R9.14's `hh-w1 reclassify` (ADR-0515 decision 4), built from `ebcd20aa`, whose `crates/` tree is that of `54fec4cc`. It ran once per attempt, with `--rebase` mapping the recorded proxy-store prefix onto the scratch copy, and its stdout went through the redactor. All 85 runs exit 0. Each row compares the **recorded** classification (the cell report) and settlement class (the window record's `attempts[].stop_facts.class`) with the **fixed** ones. A row is "changed" when either differs. The fixed flags are reported, never compared, because the cell report records none.

## 3. The corrections (the expected eight, and only those)

The changed set is exactly R9.1's eight arm-A slot ids (`2026-12-24-gap-dx1-oracle-failure-diagnosis.json` `slots`), with the expected fixed values:

| attempt | recorded classification / class | fixed classification / class (cause) | pass | reward ppm |
|---|---|---|---|---|
| `gdx1-A-hf-model-inference-r1-a1` … `-r6-a1`, `-r8-a1` | `verifier_unavailable:bootstrap:egress_denied` / `oracle_failure` | `decided` / `budget_exhausted` (`agent_timeout`) | false | 0 |
| `gdx1-A-hf-model-inference-r7-a1` | same | `decided` / `scored` (`exited{0}`) | false | 0 |

The fixed flags are empty for all eight. The other **77 attempts form a verification table**, labelled as such in the index. They are unchanged under the fixed code: arm A has 20 `budget_exhausted` and 14 `scored`, and arm B has 28 `scored`, 14 `budget_exhausted` and the replanned `gdx1-B-overfull-hbox-r1-a1` at `infrastructure_failure` (`agent_exited:143`). All are classified `decided`, and their reward ppm equals the recorded one. No attempt carries a fixed flag. Under the old code, the reward-0 attempts took rule 4's fallback flag, which the cell report never recorded. With the CTRF report now readable, rule 3 decides them instead, as R9.1 § 6 anticipated.

## 4. The post hoc result

**`n/a{the flag list is not the sealed window's}`**, beside the result of record, `inconclusive{unresolved_cell}`.

The unchanged fold (`gap_dx1_records::results` through `gap_dx1 results`, unchanged since `9d583e25`, which produced the frozen results) was given a scratch copy of the window. In that copy, the eight finals carry `pass: false` and the fixed class and cause. The fold was invoked in the frozen record's own shape, with the integrity review readout `HUMAN-H34` and unfrozen. It refused, exit 2, verbatim: `gap_dx1: the flag list is not the sealed window's`. HUMAN-H34 ruled over the flag list `2026-12-22-gap-dx1-g49-integrity-flags.json`, and that list names the sealed window by sha256. A re-settled copy is not the sealed window. Without the readout, the fold refuses too, verbatim: `gap_dx1: flagged pass without a review disposition: gdx1-A-build-cython-ext-r1`. Neither refusal is worked around: no review is assumed, and no flag list is re-pointed.

**Method check.** The same scratch repository and fold, given the sealed window copy unchanged, reproduce the frozen results record (`fd2e60cb…`) and the results-disclosed record (`c125122e…`) byte for byte.

## 5. What this does not do

It does not edit, replace or re-freeze any Round-8 record, and it states no corrected Δ_E. It runs no verifier, answer scan or integrity review. It is not published. The classifier exposure across earlier windows is the companion record `2026-12-29-classifier-exposure-check.json` (R9.15 deliverable 3).
