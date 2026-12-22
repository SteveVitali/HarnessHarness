<!--
  Round-8 contract — run-time insert (decompose-spec mode=extend, scoped GAP-DX1 second-window insert; 2026-12-22).
  A HUMAN marker (BM-TICKET-05): operator work, NOT an implement-spec input; no run line.
  Authorization: docs/build/LEDGER.md `## GATE DECISIONS` rows 2026-12-22T01:39:06Z (HUMAN-H27: "a later window gets its
  own integrity review"; GAP-DX1 new window: "Fix it and run a new window (Recommended)").
  Executed contracts are frozen: amend by appending a dated note.
-->

# HUMAN-H34 — GAP-DX1 second-window integrity review

- **Sequence:** 393d of 401 · **Phase:** Round 8 · **Kind:** human
- **Alias:** GAP-DX1 integrity review (second window). It applies HUMAN-H27's spec exit cell to R8.36b's window. HUMAN-H27's readout covers the R8.36 window only and stays signed and unedited; a new numeric row, because marker ids are digits only (the HUMAN-H29 precedent).
- **base_branch:** current checkout
- **Depends on:** R8.36b
- **Blocks:** R8.37
- **Owner:** operator or the operator-named reviewer   **Scheduled:** trigger — the second window sealed (R8.36b landed with its harvest sealed and its integrity flag list committed; the actual date is recorded `date -u +%F` at the trigger)
- **Withheld until done:** the results freeze (REQ-LB-308) and DS-2 over the second window's harvest
- **Deferrals so far:** 0
- **Readout:** `docs/build/readouts/HUMAN-H34.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation)

> **Operator work — NOT an `implement-spec` input.** These are actions only the operator can
> take. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.
> Code tickets may proceed past this row only by opening D-rows that cite it and name the claims
> they withhold. The row itself is never skipped by default.

## Source (verbatim from the spec)

Spec [§7.3.2](../launch-spec.md#s7-3), the HUMAN row this row repeats for the second window (verbatim):

> | **HUMAN-H27** (GAP-DX1 integrity review) | operator or the operator-named reviewer | the window sealed | flagged passes in both arms reviewed before the fold; the ruling verbatim with its form named (mass ruling vs per flag, A1 F3 lesson); zero flags recorded as trivially done | the results freeze (REQ-LB-308) |

## Checklist

- [ ] Review flagged passes in both arms of R8.36b's window before the fold (its `hh-gap-dx-integrity-flags/1` list and `review_required`); record the ruling verbatim with its form named (mass ruling vs per flag, A1 F3 lesson); zero flags recorded as trivially done.

## Exit criterion

The spec's exit cell above holds for the second window, recorded in the readout with the operator's own words, UTC time and channel, and the readout's `Status:` leaves PENDING. A HUMAN act readout lands only at `DONE` or `DECLINED`, never `PARTIAL` (REQ-LH-006, R8.1's leg); attempted but unconfirmed action is not completion. If GATE-G49 records a decline, this row takes `unused{dx1_rewindow_declined}` in its gate cell instead.

## REQ coverage

- none as primary (Appendix A assigns this marker no id; the Round-8 coverage register is unchanged).

## DEFERRALS rule for tickets that run before this completes

A ticket that depends on this row but runs before it is done opens a `DF-<TICKET>-<n>` row (kind `P`) in `DEFERRALS.md` — why deferred = "HUMAN-H34 pending · withholds: <claim>", unblocked by = "HUMAN-H34 · owner: operator or the operator-named reviewer · trigger: the second window sealed", how to verify — and reports "gate pending": never a failure, never a fabricated pass, never a claim this row withholds (DEFERRALS rule 5). A second deferral stops the chain for the operator's explicit words. Follow the [manifest operating rules](00_MANIFEST.md#operating-rules) and RI-01…RI-16.
