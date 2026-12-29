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

### 2026-12-29T10:00:10Z — R9.14 implementation note (manifest 410a)

- **Fix commit:** `38b8278caaa99c54182b49c1746141a5df0190d4` on `claude/harnessharness-r9.14`, implementing ADR-0515 decisions 1–3 as written (ADR-0515 itself unchanged). `verdict::ctrf_facts` reads through `hharness_wire::json::parse_provider`; `MediatorRow` carries the decided row's optional `source`, minted by `verdict::verify_deny_rows`, and rule 4's deny leg skips `non_public_guard` rows while `denied_hosts` keeps them; `gap_dx1::settle` applies decision 3 (a)–(c) after the class computation.
- **Regression tests** (synthetic fixtures only), in `crates/hh-runner/tests/r9_14.rs`: `a_ctrf_report_with_non_integer_numbers_classifies_by_rule_3`, `a_report_the_codec_still_refuses_stays_a_non_parse`, `a_reward_1_slot_with_ctrf_failures_is_flagged_inconsistent_again`, `a_verify_phase_non_public_deny_is_not_bootstrap_egress_evidence`, `the_deny_rows_carry_their_source_and_keep_the_denied_hosts`, `the_fold_reads_a_durable_mediator_store`, `settle_case_a_decided_keeps_the_computed_class_graded`, `settle_case_b_a_budget_exhausted_slot_keeps_its_class_ungraded`, `settle_case_c_a_scored_slot_without_a_verdict_is_oracle_failure`. In `crates/hh-runner/tests/r8_34.rs`, `la222_the_missingness_table` now expects `budget_exhausted` for its fixture row "verifier bootstrap failure after a timeout", as decision 3(b) requires.
- **Entry point:** `hh-w1 reclassify` (the name ADR-0515 decision 4 gives; no subcommand of that name existed at the fix commit, so there was no collision). It writes `hh-reclassify/1` and is delivered by R9.14's deliverable 8 in a later commit of the same PR. The run ledger `docs/build/runs/R9.14.md` records that commit.
- **Runner pin:** the g49 window ran `runner.commit` `cf86a3ec1fd0049f7c9dd52ffba8815dbf3a60d8`, and `scripts/gce-backend/declarations/gap-dx1-g49.json` stays as the window ran it (sha256 `7229a7a7b9054923cf3affa21a4c6459207e9709b04795c5133c5da3ca52b009`, unchanged). A later GAP-DX1 window, if one is ever authorized, declares a runner commit at or after `38b8278caaa99c54182b49c1746141a5df0190d4`.
- **Unchanged:** the frozen pre-registration (sha256 `58302b90d9ccda1a1ba503c644bc5d0b0f5f5e58ef793d3188a8bf7f2a99dba8`), window (`9e3a2167…`), results (`fd2e60cb…`) and results-disclosed (`c125122e…`) records, as checked by sha256 at this note, and every task file, image, digest, freeze epoch, egress list, `no_proxy` value and cell environment.
