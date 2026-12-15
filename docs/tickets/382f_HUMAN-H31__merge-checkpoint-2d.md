<!--
  Round-8 contract — run-time insert (decompose-spec mode=extend, scoped site-fix insert; 2026-12-11).
  A HUMAN marker (BM-TICKET-05): operator work, NOT an implement-spec input; no run line.
  Authorization: docs/build/LEDGER.md `## GATE DECISIONS` row 2026-12-11T20:50:40Z ("Insert a site-fix row
  (Recommended)": "then a merge checkpoint and R8.32 attempt 4"). Planning record:
  docs/build/planning/2026-12-11_R8.31c-insert-review.md. Executed contracts are frozen: amend by appending a dated note.
-->

# HUMAN-H31 — Merge checkpoint 2d: launch candidate after the site fix and the terms re-read

- **Sequence:** 382f of 401 · **Phase:** Round 8 · **Kind:** human
- **Alias:** merge checkpoint 2d. It is a fourth instance of HUMAN-H23's checkpoint (merge checkpoint 2; launch candidate), after HUMAN-H29 (2b) and HUMAN-H30 (2c), and applies HUMAN-H23's spec exit cell to the stack through R8.31c. HUMAN-H23 stays DONE at `078b5153`, HUMAN-H29 at `4c5ccd9c` and HUMAN-H30 at `5c686543`. Their signed readouts are not edited.
- **base_branch:** current checkout
- **Depends on:** R8.31c
- **Blocks:** R8.32
- **Owner:** operator   **Scheduled:** trigger — R8.31c landed: its PR's CI is green and the coordinator's close is confirmed. The actual date is recorded with `date -u +%F` at the trigger.
- **Withheld until done:** the acceptance run (public URLs): R8.32 attempt 4 at the launch-commit candidate this row records, including the official S-8 run against its deployment and the L-5 carry check
- **Deferrals so far:** 0
- **Readout:** `docs/build/readouts/HUMAN-H31.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation)

> **Operator work — NOT an `implement-spec` input.** These are actions only the operator can
> take. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.
> Code tickets may proceed past this row only by opening D-rows that cite it and name the claims
> they withhold. The row itself is never skipped by default.

## Source (verbatim from the spec)

Spec [§7.3.2](../launch-spec.md#s7-3), the HUMAN row of the checkpoint this row repeats (verbatim):

> | **HUMAN-H23** (merge checkpoint 2; launch candidate) | operator | R8.31 landed | the stack merged; the launch-commit candidate SHA and the Pages run recorded | the acceptance run (public URLs) |

HUMAN-H30 met that exit cell at `5c686543`. R8.32's third attempt then found L-1 red there: the S-8 review of the deployment clipped the `/spend/` floor note at 390 and 320 px. The operator's ruling of 2026-12-11T20:50:40Z orders a site fix with the terms re-read folded in, then a merge checkpoint giving a new launch commit, where R8.32 runs attempt 4. This row is that checkpoint. It uses the same exit cell, with R8.31c in place of R8.31 as the trigger. REQ-LH-007 and RI-15 allow merges "at the operator's discretion" besides HUMAN-H22, HUMAN-H23 and HUMAN-H28. This row records that discretionary merge, so that R8.32 depends on a merged-main SHA only through a recorded HUMAN act.

## Checklist

- [x] Merge the stack through R8.31c into `main` with merge commits (`mergePolicy: OPERATOR`; the merge poller may carry it on the operator's words). — 2026-12-11 · [readout](../build/readouts/HUMAN-H31.md)
- [x] Record the launch-commit candidate SHA (the new `main` head) and the Pages run that deployed that SHA, with its conclusion. If the push-triggered run fails, record it as failed and not counted. A `workflow_dispatch` run of the pages workflow on `main` at that SHA, on the operator's words, may stand in for it, as at HUMAN-H29 (GATE DECISIONS 2026-12-10T16:57:06Z). — 2026-12-11 · [readout](../build/readouts/HUMAN-H31.md)

## Exit criterion

The spec's exit cell above holds for the stack through R8.31c ("the stack merged; the launch-commit candidate SHA and the Pages run recorded"). It is recorded in `docs/build/readouts/HUMAN-H31.md` with the operator's own words, UTC time and channel, and the readout's `Status:` leaves PENDING. The readout also records:
- every first-parent commit on `main` after `5c686543` is a two-parent PR merge commit;
- the candidate's tree contains R8.31c's chart-kernel fix, its tests, the appended terms-record retrievals and its passing claims-trace record;
- for information only, whether `git diff --quiet 5c686543 <candidate> -- README.md` exits 0. R8.32 attempt 4 makes the L-5 carry check itself (contract 383, third dated note); this line decides nothing;
- the site at the public URL answered after the deploy (HTTP status and `date -u` of the read). R8.32 still runs its own deploy verification (L-1) and the official S-8 run against that deployment.

A HUMAN act readout lands only at `DONE` or `DECLINED`, never `PARTIAL` (REQ-LH-006). An attempted but unconfirmed merge is not completion. A `DECLINED` readout leaves R8.32 blocked and routes the operator's next ruling.

## REQ coverage

- None as primary: this is a run-time insert, and Appendix A assigns this marker no id. It serves:
  - REQ-LH-007 and RI-15 (merges are operator acts);
  - REQ-LE-136 (the launch commit is the merged-main SHA at which R8.32 produces the acceptance records);
  - REQ-LE-131 (the deploy that the official S-8 run reviews is the deploy of this candidate);
  - REQ-LE-127 (the README and the deployed site must be merged before any cold-reader round, and R8.32's L-5 carry check compares this candidate's README and site home with `5c686543`).

## DEFERRALS rule for tickets that run before this completes

A ticket that depends on this row but runs before it is done opens a `DF-<TICKET>-<n>` row (kind `P`) in `DEFERRALS.md`, with:
- why deferred = "HUMAN-H31 pending · withholds: <claim>";
- unblocked by = "HUMAN-H31 · owner: operator · trigger: R8.31c landed";
- how to verify.

It reports "gate pending": never a failure, never a fabricated pass, never a claim this row withholds (DEFERRALS rule 5). A second deferral stops the chain for the operator's explicit words. Follow the [manifest operating rules](00_MANIFEST.md#operating-rules) and RI-01…RI-16.
