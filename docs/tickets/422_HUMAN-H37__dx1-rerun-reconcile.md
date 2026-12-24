<!--
  Round-9 contract — Round-8 routing-register cleanup + GAP-DX1 re-run (decompose-spec mode=extend, 2026-12-24).
  Authority: docs/build/LEDGER.md GATE DECISIONS 2026-12-24T04:04:19Z (two rows, operator verbatim).
  Partition + coverage: docs/build/planning/2026-12-24_round9-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES its sources (DEFERRALS rows, REQ-L ids, ADRs, spec §§); it does not copy a design.
  Executed contracts are frozen: amend by appending a dated note.
-->

# HUMAN-H37 — GAP-DX1 re-run billing reconciliation + merge checkpoint

- **Sequence:** 422 of 426 · **Phase:** Round 9 · **Kind:** human
- **Alias:** re-run reconciliation + merge checkpoint
- **base_branch:** current checkout
- **Depends on:** R9.13
- **Blocks:** CAP9.1, CAP9.2
- **Owner:** operator   **Scheduled:** trigger — ≥ 24 h after R9.11's teardown, and R9.13 landed or `unused{…}` (the actual date is recorded `date -u +%F` at the trigger)
- **Withheld until done:** CAP9.2's spend sums; the deploy-verify read of the merged tip
- **Deferrals so far:** 0
- **Readout:** `docs/build/readouts/HUMAN-H37.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation)

> **Operator work — NOT an `implement-spec` input.** These are actions only the operator can
> take. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.
> Code tickets may proceed past this row only by opening D-rows that cite it and name the claims
> they withhold. The row itself is never skipped by default.

> **Skeleton checklist.** HUMAN-H28's shape; the insert that fleshes R9.11 fixes the billing reads. If the re-run is declined, the billing items read `n/a{dx1_rerun_declined}` and the merge checkpoint stays.

## Source

Contract `397_HUMAN-H28__dx1-reconcile.md` (the shape); launch spec §2.4.3 (after-window balance, settlement and reconciliation ≥ 24 h after teardown).

## Checklist

- [ ] After-window provider balance and settlement read ≥ 24 h after teardown; compute billing read; the totals reconciled against the GATE-G53 envelope (settled, or `pending{clock}` with its date).
- [ ] Merge checkpoint: the operator merges the open Round-9 stack (each public-surface PR on its own words), and the merged `main` SHA and the Pages run that deployed it are recorded.

## Exit criterion

Both items recorded in the readout with the operator's own words, UTC time and channel, and the readout's `Status:` leaves PENDING. A HUMAN act readout lands only at `DONE` or `DECLINED`, never `PARTIAL` (REQ-LH-006).

## REQ coverage

- none as primary.

## DEFERRALS rule for tickets that run before this completes

A ticket that depends on this row but runs before it is done opens a `DF-<TICKET>-<n>` row (kind `P`) in `DEFERRALS.md` — why deferred = "HUMAN-H37 pending · withholds: <claim>", unblocked by = "HUMAN-H37 · owner: operator · trigger: ≥ 24 h after teardown" — and reports "gate pending": never a failure, never a fabricated pass (DEFERRALS rule 5). Follow the [manifest operating rules](00_MANIFEST.md#operating-rules) and `### Round 9 scope`.
