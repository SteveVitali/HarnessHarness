<!--
  Round-8 contract — launch readiness (decompose-spec mode=extend, 2026-11-30).
  Spec: docs/launch-spec.md (canonical v1.0, ratified by the operator under Q-L74; sha256 326d89f3c24b…).
  Hand-off: docs/launch-decomposition-prompt.md (frozen). Partition + coverage:
  docs/build/planning/2026-11-30_round8-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES the spec; it does not copy a design. Executed contracts are frozen:
  amend by appending a dated note.
-->

# HUMAN-H27 — DX1 integrity review

- **Sequence:** 393 of 401 · **Phase:** Round 8 · **Kind:** human
- **Alias:** GAP-DX1 integrity review
- **base_branch:** current checkout
- **Depends on:** R8.36
- **Blocks:** R8.37
- **Owner:** operator or the operator-named reviewer   **Scheduled:** trigger — the window sealed (the actual date is recorded `date -u +%F` at the trigger)
- **Withheld until done:** the results freeze (REQ-LB-308)
- **Deferrals so far:** 0
- **Readout:** `docs/build/readouts/HUMAN-H27.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation)

> **Operator work — NOT an `implement-spec` input.** These are actions only the operator can
> take. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.
> Code tickets may proceed past this row only by opening D-rows that cite it and name the claims
> they withhold. The row itself is never skipped by default.

## Source (verbatim from the spec)

Spec [§7.3.2](../launch-spec.md#s7-3) HUMAN row (verbatim):

> | **HUMAN-H27** (GAP-DX1 integrity review) | operator or the operator-named reviewer | the window sealed | flagged passes in both arms reviewed before the fold; the ruling verbatim with its form named (mass ruling vs per flag, A1 F3 lesson); zero flags recorded as trivially done | the results freeze (REQ-LB-308) |

## Checklist

- [x] Review flagged passes in both arms before the fold; record the ruling verbatim with its form named (mass ruling vs per flag, A1 F3 lesson); zero flags recorded as trivially done. — 2026-12-22, readout `docs/build/readouts/HUMAN-H27.md`

## Exit criterion

The spec's exit cell above holds, recorded in the readout with the operator's own words, UTC time and channel, and the readout's `Status:` leaves PENDING. A HUMAN act readout lands only at `DONE` or `DECLINED`, never `PARTIAL` (REQ-LH-006, R8.1's leg); attempted but unconfirmed action is not completion.

## REQ coverage

- none as primary (Appendix A assigns this marker no id).

## DEFERRALS rule for tickets that run before this completes

A ticket that depends on this row but runs before it is done opens a `DF-<TICKET>-<n>` row (kind `P`) in `DEFERRALS.md` — why deferred = "HUMAN-H27 pending · withholds: <claim>", unblocked by = "HUMAN-H27 · owner: operator or the operator-named reviewer · trigger: the window sealed", how to verify — and reports "gate pending": never a failure, never a fabricated pass, never a claim this row withholds (DEFERRALS rule 5). A second deferral stops the chain for the operator's explicit words. Follow the [manifest operating rules](00_MANIFEST.md#operating-rules) and RI-01…RI-16.

> **Dated note 2026-12-22T01:48:08Z (coordinator insert; GATE DECISIONS 2026-12-22T01:39:06Z, "Fix it and run a new window (Recommended)").** This row is DONE for the R8.36 window and is not re-opened. `Blocks` read `R8.37`; R8.37 now depends on HUMAN-H34 (row 393d), which applies this row's exit cell to the second window (R8.36b). The chain after this row is R8.36a → GATE-G49 → R8.36b → HUMAN-H34 → R8.37.
