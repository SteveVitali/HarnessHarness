<!--
  Round-9 contract — Round-8 routing-register cleanup + GAP-DX1 re-run (decompose-spec mode=extend, 2026-12-24).
  Authority: docs/build/LEDGER.md GATE DECISIONS 2026-12-24T04:04:19Z (two rows, operator verbatim).
  Partition + coverage: docs/build/planning/2026-12-24_round9-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES its sources (DEFERRALS rows, REQ-L ids, ADRs, spec §§); it does not copy a design.
  Executed contracts are frozen: amend by appending a dated note.
  Phase-4 fold-back 2026-12-24 (review docs/build/planning/2026-12-24_round9-review.md): sequence 422 → 420;
  F-11 (on a decline the billing items read n/a and the merge checkpoint stays — this row is never unused),
  F-06 (GH-7, R9.12, runs after this checkpoint, on a merged stack).
-->

# HUMAN-H37 — GAP-DX1 re-run billing reconciliation + merge checkpoint

- **Sequence:** 420 of 425 · **Phase:** Round 9 · **Kind:** human
- **Alias:** re-run reconciliation + merge checkpoint
- **base_branch:** current checkout
- **Depends on:** R9.11
- **Blocks:** R9.12, CAP9.1, CAP9.2
- **Owner:** operator   **Scheduled:** trigger — ≥ 24 h after R9.9's teardown, and R9.11 landed or `unused{…}` (the actual date is recorded `date -u +%F` at the trigger)
- **Withheld until done:** GH-7 (R9.12); CAP9.2's spend sums; the deploy-verify read of the merged tip
- **Deferrals so far:** 0
- **Readout:** `docs/build/readouts/HUMAN-H37.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation)

> **Operator work — NOT an `implement-spec` input.** These are actions only the operator can
> take. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.
> Code tickets may proceed past this row only by opening D-rows that cite it and name the claims
> they withhold. The row itself is never skipped by default.

> **Skeleton checklist.** HUMAN-H28's shape; the scoped insert after GATE-G53 (the one that fleshes R9.9 and R9.10) fixes the billing reads. If the re-run is declined (at GATE-G51 or GATE-G53), the billing items read `n/a{dx1_rerun_declined}` and the merge checkpoint stays: this row is never `unused`.

## Source

Contract `397_HUMAN-H28__dx1-reconcile.md` (the shape); launch spec §2.4.3 (after-window balance, settlement and reconciliation ≥ 24 h after teardown).

## Checklist

- [ ] After-window provider balance and settlement read ≥ 24 h after teardown; compute billing read; the totals reconciled against the GATE-G53 envelope (settled, or `pending{clock}` with its date) — or `n/a{dx1_rerun_declined}`.
- [ ] Merge checkpoint: the operator merges the open Round-9 stack (each public-surface PR on its own words), and the merged `main` SHA and the Pages run that deployed it are recorded. GH-7 (R9.12), if GATE-G52 scheduled it, runs only after this item.

## Exit criterion

Both items recorded in the readout with the operator's own words, UTC time and channel, and the readout's `Status:` leaves PENDING. A HUMAN act readout lands only at `DONE` or `DECLINED`, never `PARTIAL` (REQ-LH-006).

## REQ coverage

- none as primary.

## DEFERRALS rule for tickets that run before this completes

A ticket that depends on this row but runs before it is done opens a `DF-<TICKET>-<n>` row (kind `P`) in `DEFERRALS.md` — why deferred = "HUMAN-H37 pending · withholds: <claim>", unblocked by = "HUMAN-H37 · owner: operator · trigger: ≥ 24 h after teardown" — and reports "gate pending": never a failure, never a fabricated pass (DEFERRALS rule 5). Follow the [manifest operating rules](00_MANIFEST.md#operating-rules) and `### Round 9 scope`.
