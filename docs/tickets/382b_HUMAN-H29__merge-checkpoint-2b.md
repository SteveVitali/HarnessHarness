<!--
  Round-8 contract — run-time insert (decompose-spec mode=extend, scoped claims-binding insert; 2026-12-10).
  A HUMAN marker (BM-TICKET-05): operator work, NOT an implement-spec input; no run line.
  Authorization: docs/build/LEDGER.md `## GATE DECISIONS` row 2026-12-10T07:03:06Z ("Insert a fix row
  (Recommended)": "then its PR merges at a merge checkpoint giving a new launch commit, and R8.32 is
  re-dispatched at that commit"). Planning record: docs/build/planning/2026-12-10_R8.31a-insert-review.md.
  Executed contracts are frozen: amend by appending a dated note.
-->

# HUMAN-H29 — Merge checkpoint 2b: launch candidate after the claims binding

- **Sequence:** 382b of 401 · **Phase:** Round 8 · **Kind:** human
- **Alias:** merge checkpoint 2b; a second instance of HUMAN-H23's checkpoint (merge checkpoint 2; launch candidate). It applies HUMAN-H23's spec exit cell to the stack through R8.31a. HUMAN-H23 stays DONE at `078b5153`, and its signed readout is not edited.
- **base_branch:** current checkout
- **Depends on:** R8.31a
- **Blocks:** R8.32
- **Owner:** operator   **Scheduled:** trigger — R8.31a landed (its PR's CI green and the coordinator's close confirmed; the actual date is recorded `date -u +%F` at the trigger)
- **Withheld until done:** the acceptance run (public URLs) — R8.32 at the launch-commit candidate this row records
- **Deferrals so far:** 0
- **Readout:** `docs/build/readouts/HUMAN-H29.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation)

> **Operator work — NOT an `implement-spec` input.** These are actions only the operator can
> take. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.
> Code tickets may proceed past this row only by opening D-rows that cite it and name the claims
> they withhold. The row itself is never skipped by default.

## Source (verbatim from the spec)

Spec [§7.3.2](../launch-spec.md#s7-3) HUMAN row of the checkpoint this row repeats (verbatim):

> | **HUMAN-H23** (merge checkpoint 2; launch candidate) | operator | R8.31 landed | the stack merged; the launch-commit candidate SHA and the Pages run recorded | the acceptance run (public URLs) |

The spec defines one launch-candidate checkpoint. HUMAN-H23 met it at `078b5153`, and R8.32's claims trace then failed there (L-4). The operator's ruling of 2026-12-10T07:03:06Z orders a new merge checkpoint after the fix row, giving a new launch commit. This row is that checkpoint. It uses the same exit cell, with R8.31a in place of R8.31 as the trigger. REQ-LH-007 and RI-15 allow merges "at the operator's discretion" besides HUMAN-H22, HUMAN-H23 and HUMAN-H28. This row records that discretionary merge, so that R8.32 depends on a merged-main SHA only through a recorded HUMAN act.

## Checklist

- [x] Merge the stack through R8.31a into `main` with merge commits (`mergePolicy: OPERATOR`; the merge poller may carry it on the operator's words). — 2026-12-10 · [readout](../build/readouts/HUMAN-H29.md)
- [x] Record the launch-commit candidate SHA (the new `main` head) and the push-triggered Pages run for that SHA, with its conclusion. — 2026-12-10 · [readout](../build/readouts/HUMAN-H29.md)

## Exit criterion

The spec's exit cell above holds for the stack through R8.31a ("the stack merged; the launch-commit candidate SHA and the Pages run recorded"). It is recorded in `docs/build/readouts/HUMAN-H29.md` with the operator's own words, UTC time and channel, and the readout's `Status:` leaves PENDING. The readout also records:
- every first-parent commit on `main` after `078b5153` is a two-parent PR merge commit;
- the candidate's tree contains R8.31a's passing claims-trace record and the binding changes it cites.

A HUMAN act readout lands only at `DONE` or `DECLINED`, never `PARTIAL` (REQ-LH-006); an attempted but unconfirmed merge is not completion. A `DECLINED` readout leaves R8.32 blocked and routes the operator's next ruling.

## REQ coverage

- none as primary (a run-time insert; Appendix A assigns this marker no id). It serves REQ-LH-007 and RI-15 (merges are operator acts) and REQ-LE-136 (the launch commit is the merged-main SHA at which R8.32 produces the acceptance records).

## DEFERRALS rule for tickets that run before this completes

A ticket that depends on this row but runs before it is done opens a `DF-<TICKET>-<n>` row (kind `P`) in `DEFERRALS.md` — why deferred = "HUMAN-H29 pending · withholds: <claim>", unblocked by = "HUMAN-H29 · owner: operator · trigger: R8.31a landed", how to verify — and reports "gate pending": never a failure, never a fabricated pass, never a claim this row withholds (DEFERRALS rule 5). A second deferral stops the chain for the operator's explicit words. Follow the [manifest operating rules](00_MANIFEST.md#operating-rules) and RI-01…RI-16.
