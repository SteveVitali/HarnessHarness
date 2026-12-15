<!--
  Round-8 contract — run-time insert (decompose-spec mode=extend, scoped checker-fix insert; 2026-12-14).
  A HUMAN marker (BM-TICKET-05): operator work, NOT an implement-spec input; no run line.
  Authorization: docs/build/LEDGER.md `## GATE DECISIONS` row 2026-12-14T17:52:44Z ("Plan the insert (Recommended)":
  "a merge checkpoint gives a new launch commit that also absorbs Dependabot #492"). Planning record:
  docs/build/planning/2026-12-14_R8.31d-insert-review.md. Executed contracts are frozen: amend by appending a dated note.
-->

# HUMAN-H32 — Merge checkpoint 2e: launch candidate after the removability carve-out and the `hf_token` shape

- **Sequence:** 382h of 401 · **Phase:** Round 8 · **Kind:** human
- **Alias:** merge checkpoint 2e. It is a fifth instance of HUMAN-H23's checkpoint (merge checkpoint 2; launch candidate), after HUMAN-H29 (2b), HUMAN-H30 (2c) and HUMAN-H31 (2d), and applies HUMAN-H23's spec exit cell to the stack through R8.31d. HUMAN-H23 stays DONE at `078b5153`, HUMAN-H29 at `4c5ccd9c`, HUMAN-H30 at `5c686543` and HUMAN-H31 at `09e64b2c`. Their signed readouts are not edited.
- **base_branch:** current checkout
- **Depends on:** R8.31d
- **Blocks:** R8.32
- **Owner:** operator   **Scheduled:** trigger — R8.31d landed: its PR's CI is green and the coordinator's close is confirmed. The actual date is recorded with `date -u +%F` at the trigger.
- **Withheld until done:** the acceptance run (public URLs): R8.32 attempt 5 at the launch-commit candidate this row records, with the full cargo battery under the disk rule and the commit-specific items re-measured (contract 383, fourth dated note)
- **Deferrals so far:** 0
- **Readout:** `docs/build/readouts/HUMAN-H32.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation)

> **Operator work — NOT an `implement-spec` input.** These are actions only the operator can
> take. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.
> Code tickets may proceed past this row only by opening D-rows that cite it and name the claims
> they withhold. The row itself is never skipped by default.

## Source (verbatim from the spec)

Spec [§7.3.2](../launch-spec.md#s7-3), the HUMAN row of the checkpoint this row repeats (verbatim):

> | **HUMAN-H23** (merge checkpoint 2; launch candidate) | operator | R8.31 landed | the stack merged; the launch-commit candidate SHA and the Pages run recorded | the acceptance run (public URLs) |

HUMAN-H31 met that exit cell at `09e64b2c`. R8.32's fourth attempt then found L-7 failing there (B15 `check-removability.sh` rc 1, and the battery cut short by a factory stop) and one L-8 sub-item failing (`hh-secret-scan` over the new records rc 1). Since then `main` has moved to `43c65d5b`, the operator's merge of Dependabot PR #492 (one `ci.yml` action pin). The operator's ruling of 2026-12-14T17:52:44Z orders one fix row (R8.31d), then a merge checkpoint giving a new launch commit that also absorbs #492, where R8.32 runs attempt 5. This row is that checkpoint. It uses the same exit cell, with R8.31d in place of R8.31 as the trigger. REQ-LH-007 and RI-15 allow merges "at the operator's discretion" besides HUMAN-H22, HUMAN-H23 and HUMAN-H28. This row records that discretionary merge, so that R8.32 depends on a merged-main SHA only through a recorded HUMAN act.

## Checklist

- [x] Merge the stack through R8.31d into `main` with merge commits (`mergePolicy: OPERATOR`; the merge poller may carry it on the operator's words). `main` already holds `43c65d5b` (#492), so the new head contains both. — 2026-12-15 · [readout](../build/readouts/HUMAN-H32.md)
- [x] Record the launch-commit candidate SHA (the new `main` head) and the Pages run that deployed that SHA, with its conclusion. If the push-triggered run fails, record it as failed and not counted. A `workflow_dispatch` run of the pages workflow on `main` at that SHA, on the operator's words, may stand in for it, as at HUMAN-H29 (GATE DECISIONS 2026-12-10T16:57:06Z). — 2026-12-15 · [readout](../build/readouts/HUMAN-H32.md)

## Exit criterion

The spec's exit cell above holds for the stack through R8.31d ("the stack merged; the launch-commit candidate SHA and the Pages run recorded"). It is recorded in `docs/build/readouts/HUMAN-H32.md` with the operator's own words, UTC time and channel, and the readout's `Status:` leaves PENDING. The readout also records:
- every first-parent commit on `main` after `09e64b2c` is a two-parent PR merge commit (expected: #492's `43c65d5b`, then R8.31d's merge);
- the candidate's tree contains R8.31d's carve-out in `scripts/check-removability.sh`, its self-test, the `hf_token` change with its tests in `crates/hh-secrets`, and #492's `taiki-e/install-action` pin in `.github/workflows/ci.yml`;
- the candidate's `CHANGELOG.md` equals `09e64b2c`'s (`git diff --quiet 09e64b2c <candidate> -- CHANGELOG.md`). The chain branch lacks main's tag-date commit `fd5a8387`, and the three-way merge must keep main's `[0.2.0]` line;
- for information only, whether `git diff --quiet 5c686543 <candidate> -- README.md` exits 0. R8.32 attempt 5 makes the L-5 carry check itself (contract 383, fourth dated note); this line decides nothing;
- the site at the public URL answered after the deploy (HTTP status and `date -u` of the read). R8.32 still runs its own deploy verification (L-1) and the S-8 run against that deployment.

A HUMAN act readout lands only at `DONE` or `DECLINED`, never `PARTIAL` (REQ-LH-006). An attempted but unconfirmed merge is not completion. A `DECLINED` readout leaves R8.32 blocked and routes the operator's next ruling.

## REQ coverage

- None as primary: this is a run-time insert, and Appendix A assigns this marker no id. It serves:
  - REQ-LH-007 and RI-15 (merges are operator acts);
  - REQ-LE-136 (the launch commit is the merged-main SHA at which R8.32 produces the acceptance records);
  - REQ-LE-130 (the battery, B15 included, runs at that commit);
  - REQ-LE-131 (the deploy that the S-8 run reviews is the deploy of this candidate);
  - REQ-LE-127 (R8.32's L-5 carry check compares this candidate's README and site home with `5c686543`).

## DEFERRALS rule for tickets that run before this completes

A ticket that depends on this row but runs before it is done opens a `DF-<TICKET>-<n>` row (kind `P`) in `DEFERRALS.md`, with:
- why deferred = "HUMAN-H32 pending · withholds: <claim>";
- unblocked by = "HUMAN-H32 · owner: operator · trigger: R8.31d landed";
- how to verify.

It reports "gate pending": never a failure, never a fabricated pass, never a claim this row withholds (DEFERRALS rule 5). A second deferral stops the chain for the operator's explicit words. Follow the [manifest operating rules](00_MANIFEST.md#operating-rules) and RI-01…RI-16.
