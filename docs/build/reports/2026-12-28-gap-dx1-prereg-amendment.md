# GAP-DX1 pre-registration amendment (dated 2026-12-28)

- **Amends:** `docs/build/reports/2026-12-16-gap-dx1-prereg.json` (`hh-gap-dx-prereg/1`, sha256 `58302b90d9ccda1a1ba503c644bc5d0b0f5f5e58ef793d3188a8bf7f2a99dba8`, sidecar `2026-12-16-gap-dx1-prereg.sha256`). That record stays byte-unchanged and of record. This file is the dated amendment beside it.
- **Authority:** GATE-G51 item 4, "Dated amendment of the pre-registration (Recommended)" (operator verbatim, Claude Code orchestrator session, structured-question dialog, received 2026-12-24T18:27:21Z), signed PASSED 2026-12-24T18:27:58Z. The content was written at the post-GATE-G51/GATE-G52 insert's Phase-4 fold-back under GATE DECISIONS 2026-12-28T16:04:12Z (F-01, "Write the decision text now at xhigh (Recommended)").
- **Rule it follows:** launch spec §2.4.1, "The k split and the threshold are frozen at pre-registration; any change after a subject runs is a dated amendment, never silent."
- **Record mode:** append-only. R9.14 (manifest 410a) appends one dated note under § 6, naming the fix commit, the test names, the entry point's name and the runner commit a later window would declare. Nothing above § 6 changes. Written 2026-12-28T16:35:18Z (`date -u`).

## 1. What was seen before the defects were found

The second GAP-DX1 window (run `dx1-dx1-gate-g49`) ended 2026-12-22T11:25:09Z (`docs/build/reports/2026-12-22-gap-dx1-g49-window.json`, sha256 `9e3a2167…`). Its results record was frozen at 2026-12-22T16:29:38Z under HUMAN-H34 (`2026-12-22-gap-dx1-g49-results.json`, `fd2e60cb…`; disclosed form `2026-12-22-gap-dx1-g49-results-disclosed.json`, `c125122e…`) with outcome `inconclusive{unresolved_cell}`. GATE-G47 accepted it for publication at 2026-12-22T19:26:53Z. R9.1's diagnosis record (`docs/build/reports/2026-12-24-gap-dx1-oracle-failure-diagnosis.md`, 2026-12-24) found the two defects after that. So the Round-8 outcome was seen before the defects were known, and any result computed under the fix is **post hoc**.

## 2. The two defects

As R9.1's record establishes them (§§ 4–5; cited, not restated beyond this):

- **Defect 1, the classifier:** CTRF reports with non-integer numbers were refused by the strict wire parser, so `classify` rule 3 never fired. At reward 0, a verify-phase non-public-guard deny (`0.0.0.0:5000`) was then read as bootstrap egress evidence.
- **Defect 2, settlement:** `gap_dx1::settle` mapped any non-`decided` classification to `OracleFailure`, overriding the class it had computed (`budget_exhausted` for 7 slots, `scored` for 1).

Together they settled the eight arm-A `hf-model-inference` slots `oracle_failure`, which left the cell unresolved.

## 3. The fix

ADR-0515 decisions 1–6, with the task bytes identical (no task file, image, digest, freeze epoch, egress list, `no_proxy` value or cell environment changes):

- CTRF reports are read through the canonical codec's provider projection.
- A non-public-guard deny is kept in the record but is not bootstrap egress evidence.
- After the verdict, a `budget_exhausted` slot keeps its class, and `OracleFailure` applies only to a `scored` slot whose classification is not `decided`.
- An offline re-classification entry point is added.
- The runner pin is recorded.

## 4. What does not change

- §2.4.1's **Grading** and **Missingness** rows stay as written. The fix makes the code follow them. The Missingness row, verbatim: "§6.8 as written: sandbox/OOM and non-zero agent exit (incl. exit 134, F4) → `infrastructure_failure`, a new attempt on the same slot, ≤ 2 per slot, failed attempt preserved; agent timeout → `budget_exhausted`, graded; verifier failure → regrade from sealed state, else unresolved. Any unresolved E slot refuses Δ_E as `inconclusive{unresolved_cell}` with all-planned bounds (unresolved as fail in B / pass in A for the lower bound, the reverse for the upper). No completion window without a new operator authorization."
- The design, the k split, the threshold, the primary estimand and test, the uncertainty rules, the manipulation check, the stopping rules and the claims templates are unchanged.
- The frozen window, results, results-disclosed, settlement and pre-registration records are unchanged.

## 5. How a result under the fix is labelled and published

A result computed under the fix from the sealed outputs is a **post hoc correction, not confirmatory** (GATE-G51 item 4). It is reported beside the frozen `inconclusive{unresolved_cell}`, which stays the result of record for Round 8. GATE-G51 item 5(b) is the new operator authorization that §2.4.1's "No completion window without a new operator authorization" requires for such a re-reading, whichever way it is counted.

The correction is published only through GATE-G54. A committed build record is not publication (GATE DECISIONS 2026-12-28T16:10:50Z, "A committed build record isn't publication (Recommended)"). Publication means the site and the reader docs through GATE-G54, and no page mentions the correction before then.

## 6. Implementation notes (appended by R9.14, dated)

(none yet)
