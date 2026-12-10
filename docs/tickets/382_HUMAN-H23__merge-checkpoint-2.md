<!--
  Round-8 contract — launch readiness (decompose-spec mode=extend, 2026-11-30).
  Spec: docs/launch-spec.md (canonical v1.0, ratified by the operator under Q-L74; sha256 326d89f3c24b…).
  Hand-off: docs/launch-decomposition-prompt.md (frozen). Partition + coverage:
  docs/build/planning/2026-11-30_round8-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES the spec; it does not copy a design. Executed contracts are frozen:
  amend by appending a dated note.
-->

# HUMAN-H23 — Merge checkpoint 2: launch candidate

- **Sequence:** 382 of 401 · **Phase:** Round 8 · **Kind:** human
- **Alias:** merge checkpoint 2; launch candidate
- **base_branch:** current checkout
- **Depends on:** R8.31
- **Blocks:** R8.32
- **Owner:** operator   **Scheduled:** trigger — R8.31 landed (the actual date is recorded `date -u +%F` at the trigger)
- **Withheld until done:** the acceptance run (public URLs)
- **Deferrals so far:** 0
- **Readout:** `docs/build/readouts/HUMAN-H23.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation)

> **Operator work — NOT an `implement-spec` input.** These are actions only the operator can
> take. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.
> Code tickets may proceed past this row only by opening D-rows that cite it and name the claims
> they withhold. The row itself is never skipped by default.

## Source (verbatim from the spec)

Spec [§7.3.2](../launch-spec.md#s7-3) HUMAN row (verbatim):

> | **HUMAN-H23** (merge checkpoint 2; launch candidate) | operator | R8.31 landed | the stack merged; the launch-commit candidate SHA and the Pages run recorded | the acceptance run (public URLs) |

## Checklist

- [x] Merge the stack through R8.31. — 2026-12-10 · [readout](../build/readouts/HUMAN-H23.md) <!-- tick with `date -u +%F` + readout pointer -->
- [x] Record the launch-commit candidate SHA and the Pages run. — 2026-12-10 · [readout](../build/readouts/HUMAN-H23.md) <!-- tick with `date -u +%F` + readout pointer -->

## Exit criterion

The spec's exit cell above holds, recorded in the readout with the operator's own words, UTC time and channel, and the readout's `Status:` leaves PENDING. A HUMAN act readout lands only at `DONE` or `DECLINED`, never `PARTIAL` (REQ-LH-006, R8.1's leg); attempted but unconfirmed action is not completion.

## REQ coverage

- none as primary (Appendix A assigns this marker no id).

## DEFERRALS rule for tickets that run before this completes

A ticket that depends on this row but runs before it is done opens a `DF-<TICKET>-<n>` row (kind `P`) in `DEFERRALS.md` — why deferred = "HUMAN-H23 pending · withholds: <claim>", unblocked by = "HUMAN-H23 · owner: operator · trigger: R8.31 landed", how to verify — and reports "gate pending": never a failure, never a fabricated pass, never a claim this row withholds (DEFERRALS rule 5). A second deferral stops the chain for the operator's explicit words. Follow the [manifest operating rules](00_MANIFEST.md#operating-rules) and RI-01…RI-16.
