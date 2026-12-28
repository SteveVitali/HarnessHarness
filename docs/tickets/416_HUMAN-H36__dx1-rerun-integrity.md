<!--
  Round-9 contract — Round-8 routing-register cleanup + GAP-DX1 re-run (decompose-spec mode=extend, 2026-12-24).
  Authority: docs/build/LEDGER.md GATE DECISIONS 2026-12-24T04:04:19Z (two rows, operator verbatim).
  Partition + coverage: docs/build/planning/2026-12-24_round9-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES its sources (DEFERRALS rows, REQ-L ids, ADRs, spec §§); it does not copy a design.
  Executed contracts are frozen: amend by appending a dated note.
  Phase-4 fold-back 2026-12-24 (review docs/build/planning/2026-12-24_round9-review.md): sequence 418 → 416;
  F-05 (the checklist is fixed by the post-GATE-G53 insert).
-->

# HUMAN-H36 — GAP-DX1 re-run integrity review

- **Sequence:** 416 of 425 · **Phase:** Round 9 · **Kind:** human
- **Alias:** re-run integrity review
- **base_branch:** current checkout
- **Depends on:** R9.9
- **Blocks:** R9.10
- **Owner:** operator or the operator-named reviewer   **Scheduled:** trigger — R9.9's window sealed (the actual date is recorded `date -u +%F` at the trigger)
- **Withheld until done:** the re-run results freeze
- **Deferrals so far:** 0
- **Readout:** `docs/build/readouts/HUMAN-H36.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation)

> **Operator work — NOT an `implement-spec` input.** These are actions only the operator can
> take. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.
> Code tickets may proceed past this row only by opening D-rows that cite it and name the claims
> they withhold. The row itself is never skipped by default.

> **Skeleton checklist.** HUMAN-H27/HUMAN-H34's shape; the scoped insert after GATE-G53 (the one that fleshes R9.9 and R9.10) fixes the flag list, the review form and the slots in scope, or a re-run decline marks this row `unused{dx1_rerun_declined}`.

## Source

Contracts `393_HUMAN-H27__dx1-integrity.md` and `393d_HUMAN-H34__dx1-second-integrity.md` (the shape); launch spec §2.4.3 and REQ-LA-228 (flagged passes reviewed before the fold).

## Checklist

- [ ] The integrity flag list of the re-run window reviewed against the sealed harvest (slots and flags only; no outcome read before the review), the ruling recorded verbatim with its form named.
- [ ] `review_required`, any integrity stop and every infrastructure retry dispositioned.

## Exit criterion

The ruling recorded in the readout with the operator's own words, UTC time and channel, and the readout's `Status:` leaves PENDING. A HUMAN act readout lands only at `DONE` or `DECLINED`, never `PARTIAL` (REQ-LH-006).

## REQ coverage

- none as primary.

## DEFERRALS rule for tickets that run before this completes

A ticket that depends on this row but runs before it is done opens a `DF-<TICKET>-<n>` row (kind `P`) in `DEFERRALS.md` — why deferred = "HUMAN-H36 pending · withholds: <claim>", unblocked by = "HUMAN-H36 · owner: operator · trigger: R9.9 sealed" — and reports "gate pending": never a failure, never a fabricated pass (DEFERRALS rule 5). Follow the [manifest operating rules](00_MANIFEST.md#operating-rules) and `### Round 9 scope`.

> Amended 2026-12-28: `unused{dx1_rerun_declined}` — GATE-G51 PASSED (LEDGER GATE DECISIONS 2026-12-24T18:27:58Z; item 2 "(d) No new window (Recommended)", operator verbatim, received 2026-12-24T18:27:21Z). No re-run window exists, so this row never runs. Its manifest gate cell carries the token (REQ-LH-012), which counts it as landed for routing; the body above is unchanged and is never implemented. In place of the re-run block, the offline rows R9.14 (manifest 410a: the fix, the pre-registration amendment and its ADR) and R9.15 (410b: the post hoc correction record and the exposure check) run before R9.7 (411), which mints the publication drafts and the GATE-G54 readout (GATE-G52 item 5; planning record `docs/build/planning/2026-12-26_round9-insert-g51g52.md`).
