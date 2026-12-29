# GAP-DX1 post hoc result under the re-bound HUMAN-H34 flag list: addendum to the g49 correction (R9.16)

- **Recorded:** 2026-12-29T16:19:58Z (the index's `recorded_at`) · **Ticket:** R9.16 (manifest 410c, `docs/tickets/410c_R9.16__dx1-h34-rebind-posthoc.md`) · **Authority:** LEDGER GATE DECISIONS 2026-12-29T14:03:06Z item 2, "Re-bind H34 to the corrected copy (Recommended)", and 2026-12-29T15:30:02Z, "Re-bind, carrying all 70 'cleared' (Recommended)"; the operator's confirmation 2026-12-29T16:13:09Z, "Carry all 70 cleared (Recommended)" (operator verbatim, each).
- **Label:** post hoc correction, **not confirmatory**.
- **Result of record for Round 8:** `inconclusive{unresolved_cell}`, as the frozen results record `2026-12-22-gap-dx1-g49-results.json` (`fd2e60cb…`) states it. It stays the result of record. That record, the sealed window, the sealed flag list, `HUMAN-H34.md` and R9.15's correction record are byte-unchanged.
- **Evidence index:** `2026-12-29-gap-dx1-g49-correction-addendum.json` beside this file (`hh-gap-dx-correction-addendum/1`, canonical JSON, `.sha256` sidecar). It is an addendum to R9.15's `2026-12-29-gap-dx1-g49-correction.json` (`a932943c…`), which stays unchanged and of record.
- **Evidence class:** a deterministic re-fold of committed records, offline at USD 0. It is not a new verifier run, answer scan or integrity review, and not live evidence (RI-13).
- **Publication:** none. A committed build record is not publication (GATE DECISIONS 2026-12-28T16:10:50Z). This addendum is published only through GATE-G54 and R9.11.

## 1. The post hoc result

**Post hoc (not confirmatory): `separated`**, reasons `[]`, beside the result of record **`inconclusive{unresolved_cell}`**.

Readers take only `post_hoc_result.value` and `post_hoc_result.reasons`. The index also embeds the fold's whole output as `post_hoc_result.fold_output`, labelled "the fold's output, embedded; not a results record", with the sha256 of the bytes the fold wrote (`2ab50471…`). It is not a results record and is not to be read as one.

R9.15's post hoc value, `n/a{the flag list is not the sealed window's}`, is its refusal under the sealed flag list. This addendum quotes it verbatim and does not replace it. It is not a competing result.

## 2. Why it is post hoc, on two counts

1. **The classifier fix.** The eight arm-A `hf-model-inference` attempts are re-settled from the sealed outputs under the fixed classifier (GATE-G51 item 4; R9.15). Seven become `budget_exhausted` and one `scored`, all graded fails.
2. **The re-bound review.** HUMAN-H34's mass ruling, "All 70 cleared (Recommended)", was re-bound to the corrected copy after the eight fixed values were known. HUMAN-H34 itself ruled over all 70 flags whatever their outcome. Seven of the 70, `gdx1-A-hf-model-inference-r2` to `-r8`, are corrected slots. Under the sealed window their disposition had no effect (null outcome, unresolved either way). Under the copy, `cleared` counts them as graded fails. The departure from `inconclusive{unresolved_cell}` runs through that carried `cleared`: in the post hoc fold the arm-A `hf-model-inference` cell reads 8 failed, 0 unresolved, where the frozen record reads 0 failed, 8 unresolved. No other cell differs.

## 3. How

- **Inputs:** the post hoc window copy `2026-12-29-gap-dx1-g49-window-posthoc-copy.json` (`6e890f6b…`), the re-bound flag list `2026-12-29-gap-dx1-g49-integrity-flags-rebound.json` (`fcbd2f42…`) and the signed confirmation record `2026-12-29-gap-dx1-g49-h34-rebind-confirmation.md` (Status DONE). The copy and the list were committed, and the confirmation was signed, before the fold ran.
- **Fold:** `gap_dx1_records::results` through `gap_dx1 results`, unchanged since `9d583e25`, unfrozen, in R9.15's shape, with no disclosures argument. The disclosures record (`3eb06562…`) names the sealed window, and its `freeze_order` item describes the frozen emission. Its `request_fingerprint_not_supplied` and `archive_scope` items still describe the window.
- **Checks:** the output's pins name the copy, the re-bound list and the signed confirmation by their committed sha256; its `integrity` reads flagged 70, cleared 70, confirmed 0. Two runs are byte-identical. The method check (sealed window, sealed list, HUMAN-H34, frozen-at 2026-12-22T16:29:38Z) reproduces `fd2e60cb…` and, with the disclosures, `c125122e…` byte for byte, at both stages. Before the confirmation, the only folds over the copy were four refusals (v2–v5), each before the result is computed; they are quoted in the index.

## 4. What this does not do

It does not edit, replace or re-freeze any Round-8 record, and it does not make the post hoc value the result of record or confirmatory. It runs no verifier, answer scan, flag analysis or integrity review, and it makes no new disposition: the 70 `cleared` are HUMAN-H34's, carried one to one. It is not published, and no page mentions it before GATE-G54.
