<!--
  Round-9 contract — Round-8 routing-register cleanup + GAP-DX1 re-run (decompose-spec mode=extend, 2026-12-24).
  Authority: docs/build/LEDGER.md GATE DECISIONS 2026-12-24T04:04:19Z (two rows, operator verbatim).
  Partition + coverage: docs/build/planning/2026-12-24_round9-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES its sources (DEFERRALS rows, REQ-L ids, ADRs, spec §§); it does not copy a design.
  Executed contracts are frozen: amend by appending a dated note.
  Phase-4 fold-back 2026-12-24 (review docs/build/planning/2026-12-24_round9-review.md): sequence 415 → 413;
  F-08 (the project only after GATE-G53's answer), F-05 (the checklist is fixed by the post-GATE-G51 insert).
-->

# HUMAN-H35 — GAP-DX1 re-run account readiness

- **Sequence:** 413 of 425 · **Phase:** Round 9 · **Kind:** human
- **Alias:** re-run account readiness
- **base_branch:** current checkout
- **Depends on:** R9.8
- **Blocks:** GATE-G53
- **Owner:** operator   **Scheduled:** trigger — R9.8 landed (the actual date is recorded `date -u +%F` at the trigger)
- **Withheld until done:** GATE-G53
- **Deferrals so far:** 0
- **Readout:** `docs/build/readouts/HUMAN-H35.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation)

> **Operator work — NOT an `implement-spec` input.** These are actions only the operator can
> take. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.
> Code tickets may proceed past this row only by opening D-rows that cite it and name the claims
> they withhold. The row itself is never skipped by default.

> **Skeleton checklist.** The items below are HUMAN-H26's shape; the scoped insert after GATE-G51 (the one that writes the amendment and fleshes R9.8) fixes the exact credentials, balances and project this re-run needs, or a re-run decline marks this row `unused{dx1_rerun_declined}`.

## Source

Contract `390_HUMAN-H26__dx1-accounts.md` (the shape); contract `393b_GATE-G49__dx1-second-window-spend.md` item 6 (the project act after the operator's answer); launch spec §2.4.3 and REQ-LA-225 (credentials `provided: yes/no` only).

## Checklist

- [ ] Each credential the re-run needs (for the Round-8 window: `OLLAMA_API_KEY`, `gcloud_auth`, `HF_WRITE_TOKEN`) recorded `provided: yes/no` — never a value.
- [ ] Model-provider balance read before the window, against the model line R9.8's quote names (a balance below it needs a recorded consequence).
- [ ] The compute project **named** (fresh or restored) and its billing-alert plan recorded; the project is **created or restored only after GATE-G53's answer**, by the coordinator, and deleted on a decline (GATE-G53 item 9).

## Exit criterion

Every checklist item recorded in the readout with the operator's own words, UTC time and channel, and the readout's `Status:` leaves PENDING. A HUMAN act readout lands only at `DONE` or `DECLINED`, never `PARTIAL` (REQ-LH-006).

## REQ coverage

- none as primary.

## DEFERRALS rule for tickets that run before this completes

A ticket that depends on this row but runs before it is done opens a `DF-<TICKET>-<n>` row (kind `P`) in `DEFERRALS.md` — why deferred = "HUMAN-H35 pending · withholds: <claim>", unblocked by = "HUMAN-H35 · owner: operator · trigger: R9.8 landed" — and reports "gate pending": never a failure, never a fabricated pass (DEFERRALS rule 5). Follow the [manifest operating rules](00_MANIFEST.md#operating-rules) and `### Round 9 scope`.

> Amended 2026-12-28: `unused{dx1_rerun_declined}` — GATE-G51 PASSED (LEDGER GATE DECISIONS 2026-12-24T18:27:58Z; item 2 "(d) No new window (Recommended)", operator verbatim, received 2026-12-24T18:27:21Z). No re-run window exists, so this row never runs. Its manifest gate cell carries the token (REQ-LH-012), which counts it as landed for routing; the body above is unchanged and is never implemented. In place of the re-run block, the offline rows R9.14 (manifest 410a: the fix, the pre-registration amendment and its ADR) and R9.15 (410b: the post hoc correction record and the exposure check) run before R9.7 (411), which mints the publication drafts and the GATE-G54 readout (GATE-G52 item 5; planning record `docs/build/planning/2026-12-26_round9-insert-g51g52.md`).
