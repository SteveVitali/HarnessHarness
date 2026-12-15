<!--
  Round-8 contract — run-time insert (decompose-spec mode=extend, scoped kit-correction insert; 2026-12-15).
  A HUMAN marker (BM-TICKET-05): operator work, NOT an implement-spec input; no run line.
  Authorization: docs/build/LEDGER.md `## GATE DECISIONS` row 2026-12-15T18:37:49Z ("corrected by PR before GATE-G45 is
  signed, which makes a new launch commit and reopens the affected items (REQ-LE-136)"). Planning record:
  docs/build/planning/2026-12-15_R8.32f-insert-review.md. Executed contracts are frozen: amend by appending a dated note.
-->

# HUMAN-H33 — Merge checkpoint 2f: launch commit after the kit correction

- **Sequence:** 383b of 401 · **Phase:** Round 8 · **Kind:** human
- **Alias:** merge checkpoint 2f. It applies HUMAN-H23's exit cell to the stack through R8.32f, as HUMAN-H29 to HUMAN-H32 did for theirs. Those readouts stay signed and are not edited.
- **base_branch:** current checkout
- **Depends on:** R8.32f
- **Blocks:** R8.32g, HUMAN-H24, GATE-G45
- **Owner:** operator   **Scheduled:** trigger — R8.32f landed: its PR's CI is green and the coordinator's close is confirmed. The actual date is recorded with `date -u +%F` at the trigger.
- **Withheld until done:** R8.32g's re-measurement, and any GATE-G45 evidence at the new launch commit
- **Deferrals so far:** 0
- **Readout:** `docs/build/readouts/HUMAN-H33.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation)

> **Operator work — NOT an `implement-spec` input.** An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval. The row itself is never skipped by default.

## Source (verbatim from the spec)

Spec [§7.3.2](../launch-spec.md#s7-3), the HUMAN row of the checkpoint this row repeats:

> | **HUMAN-H23** (merge checkpoint 2; launch candidate) | operator | R8.31 landed | the stack merged; the launch-commit candidate SHA and the Pages run recorded | the acceptance run (public URLs) |

R8.32 measured every GATE-G45 item at `3d6472a6`, and PR #494 (records only) left that launch commit in place. R8.32f changes `docs/launch/`, a public surface, so its merge makes a new launch commit (REQ-LE-136). REQ-LH-007 and RI-15 make merges operator acts, so R8.32g depends on the new SHA through this record.

## Checklist

- [x] Merge R8.32f's PR into `main` with a merge commit (`mergePolicy: OPERATOR`; the merge poller may carry it at an exact head on the operator's words). — 2026-12-15 · [readout](../build/readouts/HUMAN-H33.md)
- [x] Record the new launch commit and the Pages run that deployed it, with its conclusion. A failed push run is recorded as failed and not counted; a `workflow_dispatch` run at the same SHA may stand in for it on the operator's words. — 2026-12-15 · [readout](../build/readouts/HUMAN-H33.md)

## Exit criterion

The spec's exit cell holds for the stack through R8.32f. It is recorded in `docs/build/readouts/HUMAN-H33.md` with the operator's own words, UTC time and channel, and `Status:` leaves PENDING. The readout also records:
- every first-parent commit on `main` after `3d6472a6` is a two-parent PR merge (expected: #494's `91549f47`, then R8.32f's). Anything else is listed, and R8.32g's scope is reread against it;
- the full list of files that differ from `3d6472a6` outside `docs/build/`, `docs/tickets/` and `docs/adr/`. Expected: only the kit files R8.32f names;
- `bash scripts/ci/fast-path.sh nondocs-tree` prints the same value for `3d6472a6` and the new commit (`13b3859ad9cc…` at insert time), so no code, script, workflow, `README.md` or `CHANGELOG.md` byte changed;
- the push-triggered CI run id at the new commit, with its state at the read;
- the HTTP status of the public site after the deploy, with the time of the read;
- that no other PR merges into `main` until R8.32g reports its public reads done. Any merge redeploys the site, and the deploy check, the S-8 run and the image capture would then no longer match the launch commit.

The readout lands only at `DONE` or `DECLINED`, never `PARTIAL` (REQ-LH-006). An attempted but unconfirmed merge is not completion.

## REQ coverage

- None as primary. It serves REQ-LH-007 and RI-15 (merges are operator acts), REQ-LE-136 and REQ-LH-029 (the launch commit), and REQ-LE-131 (the deployment R8.32g verifies).

## DEFERRALS rule for tickets that run before this completes

A ticket that depends on this row but runs before it is done opens a `DF-<TICKET>-<n>` row (kind `P`) in `DEFERRALS.md`: why deferred = "HUMAN-H33 pending · withholds: <claim>"; unblocked by = "HUMAN-H33 · owner: operator · trigger: R8.32f landed"; how to verify. It reports "gate pending", never a pass (DEFERRALS rule 5). Follow the [manifest operating rules](00_MANIFEST.md#operating-rules) and RI-01…RI-16.
