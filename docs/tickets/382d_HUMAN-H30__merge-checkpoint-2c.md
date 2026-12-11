<!--
  Round-8 contract — run-time insert (decompose-spec mode=extend, scoped docs-fix insert; 2026-12-10).
  A HUMAN marker (BM-TICKET-05): operator work, NOT an implement-spec input; no run line.
  Authorization: docs/build/LEDGER.md `## GATE DECISIONS` row 2026-12-10T18:54:40Z ("Docs-fix row + new round
  (Recommended)": "then merge, new launch commit, R8.32 runs round 2"). Planning record:
  docs/build/planning/2026-12-10_R8.31b-insert-review.md. Executed contracts are frozen: amend by appending a dated note.
-->

# HUMAN-H30 — Merge checkpoint 2c: launch candidate after the start-page fixes

- **Sequence:** 382d of 401 · **Phase:** Round 8 · **Kind:** human
- **Alias:** merge checkpoint 2c. It is a third instance of HUMAN-H23's checkpoint (merge checkpoint 2; launch candidate), after HUMAN-H29 (2b), and applies HUMAN-H23's spec exit cell to the stack through R8.31b. HUMAN-H23 stays DONE at `078b5153` and HUMAN-H29 stays DONE at `4c5ccd9c`. Their signed readouts are not edited.
- **base_branch:** current checkout
- **Depends on:** R8.31b
- **Blocks:** R8.32
- **Owner:** operator   **Scheduled:** trigger — R8.31b landed: its PR's CI is green and the coordinator's close is confirmed. The actual date is recorded with `date -u +%F` at the trigger.
- **Withheld until done:** the acceptance run (public URLs): R8.32 at the launch-commit candidate this row records, including cold-reader round 2
- **Deferrals so far:** 0
- **Readout:** `docs/build/readouts/HUMAN-H30.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation)

> **Operator work — NOT an `implement-spec` input.** These are actions only the operator can
> take. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.
> Code tickets may proceed past this row only by opening D-rows that cite it and name the claims
> they withhold. The row itself is never skipped by default.

## Source (verbatim from the spec)

Spec [§7.3.2](../launch-spec.md#s7-3), the HUMAN row of the checkpoint this row repeats (verbatim):

> | **HUMAN-H23** (merge checkpoint 2; launch candidate) | operator | R8.31 landed | the stack merged; the launch-commit candidate SHA and the Pages run recorded | the acceptance run (public URLs) |

HUMAN-H29 met that exit cell at `4c5ccd9c`. R8.32's cold-reader round 1 then failed there (L-5). The operator's ruling of 2026-12-10T18:54:40Z orders a docs fix and then a new merge checkpoint giving a new launch commit, where R8.32 runs round 2. This row is that checkpoint. It uses the same exit cell, with R8.31b in place of R8.31 as the trigger. REQ-LH-007 and RI-15 allow merges "at the operator's discretion" besides HUMAN-H22, HUMAN-H23 and HUMAN-H28. This row records that discretionary merge, so that R8.32 depends on a merged-main SHA only through a recorded HUMAN act.

## Checklist

- [x] Merge the stack through R8.31b into `main` with merge commits (`mergePolicy: OPERATOR`; the merge poller may carry it on the operator's words). — 2026-12-11 · [readout](../build/readouts/HUMAN-H30.md)
- [x] Record the launch-commit candidate SHA (the new `main` head) and the Pages run that deployed that SHA, with its conclusion. If the push-triggered run fails, record it as failed and not counted. A `workflow_dispatch` run of the pages workflow on `main` at that SHA, on the operator's words, may stand in for it, as at HUMAN-H29 (GATE DECISIONS 2026-12-10T16:57:06Z). — 2026-12-11 · [readout](../build/readouts/HUMAN-H30.md)

## Exit criterion

The spec's exit cell above holds for the stack through R8.31b ("the stack merged; the launch-commit candidate SHA and the Pages run recorded"). It is recorded in `docs/build/readouts/HUMAN-H30.md` with the operator's own words, UTC time and channel, and the readout's `Status:` leaves PENDING. The readout also records:
- every first-parent commit on `main` after `4c5ccd9c` is a two-parent PR merge commit;
- the candidate's tree contains R8.31b's README and site changes, its passing claims-trace record, and the two committed prompt artifacts with sidecars that verify (`shasum -a 256 -c`);
- the site at the public URL answered after the deploy (HTTP status and `date -u` of the read). R8.32 still runs its own deploy verification (L-1) before any reader starts (REQ-LE-127).

A HUMAN act readout lands only at `DONE` or `DECLINED`, never `PARTIAL` (REQ-LH-006). An attempted but unconfirmed merge is not completion. A `DECLINED` readout leaves R8.32 blocked and routes the operator's next ruling.

## REQ coverage

- None as primary: this is a run-time insert, and Appendix A assigns this marker no id. It serves:
  - REQ-LH-007 and RI-15 (merges are operator acts);
  - REQ-LE-136 (the launch commit is the merged-main SHA at which R8.32 produces the acceptance records);
  - REQ-LE-127 (the README and the deployed site must be merged before the cold-reader run).

## DEFERRALS rule for tickets that run before this completes

A ticket that depends on this row but runs before it is done opens a `DF-<TICKET>-<n>` row (kind `P`) in `DEFERRALS.md`, with:
- why deferred = "HUMAN-H30 pending · withholds: <claim>";
- unblocked by = "HUMAN-H30 · owner: operator · trigger: R8.31b landed";
- how to verify.

It reports "gate pending": never a failure, never a fabricated pass, never a claim this row withholds (DEFERRALS rule 5). A second deferral stops the chain for the operator's explicit words. Follow the [manifest operating rules](00_MANIFEST.md#operating-rules) and RI-01…RI-16.
