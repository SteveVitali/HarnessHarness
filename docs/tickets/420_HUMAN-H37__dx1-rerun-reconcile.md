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

> Amended 2026-12-28: the re-run was declined (GATE-G51 PASSED (LEDGER GATE DECISIONS 2026-12-24T18:27:58Z; item 2 "(d) No new window (Recommended)", operator verbatim, received 2026-12-24T18:27:21Z)), so, as the skeleton-checklist banner above says, the billing item reads `n/a{dx1_rerun_declined}`: no window, no teardown, no bill. The merge checkpoint stays, and this row is never `unused`. The trigger reads: R9.11 landed or `unused{…}`. The "≥ 24 h after R9.9's teardown" clause has no teardown to count from and reads `n/a{dx1_rerun_declined}`, both here and in the DEFERRALS-rule text below. Withheld until done: GH-7 (R9.12) is moot (`unused{gh7_kept_off}`, GATE-G52 item 4); CAP9.2's spend sums and the deploy-verify read of the merged tip stay withheld. The manifest scope cell is unchanged (planning record `docs/build/planning/2026-12-26_round9-insert-g51g52.md`).

> Amended 2026-12-30 (post-GATE-G54 insert; planning record `docs/build/planning/2026-12-30_round9-insert-r911.md`): R9.11 is fleshed, and the merge checkpoint covers its PR. The checklist names the merged SHA and the Pages run, but the deploy verification only as "withheld". After the merge and the Pages run, an agent runs `python3 scripts/site/verify-deploy.py --commit <merge sha>` (REQ-LB-336). In the same visit it reads the two changed sentences on the live site: the correction sentence on `/external/`, and the integrity sentence on `/phase-2/`. The results go in this row's readout, and they are R9.11's owed public legs (contract 419, AC-12). CAP9.2's own deploy verification, at the final merged tip, stands. The operator's two items and the exit criterion are unchanged.

> Amended 2026-12-30 (Phase-4 fold-back of the post-GATE-G54 insert, review F-06; planning record `docs/build/planning/2026-12-30_round9-insert-r911.md` § Phase-4 review dispositions): the note above puts the deploy verification's results in this row's readout. REQ-LB-336 also needs the committed `hh-site-deploy-verify/1` record. `verify-deploy.py` writes it as `docs/build/reports/site/<date>-deploy-verify-<sha8>.json` with its `.sha256` sidecar. Both files are committed together with this row's readout, and the readout cites the record by path and sha256.
