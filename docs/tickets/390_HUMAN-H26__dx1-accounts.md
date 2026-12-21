<!--
  Round-8 contract — launch readiness (decompose-spec mode=extend, 2026-11-30).
  Spec: docs/launch-spec.md (canonical v1.0, ratified by the operator under Q-L74; sha256 326d89f3c24b…).
  Hand-off: docs/launch-decomposition-prompt.md (frozen). Partition + coverage:
  docs/build/planning/2026-11-30_round8-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES the spec; it does not copy a design. Executed contracts are frozen:
  amend by appending a dated note.
-->

# HUMAN-H26 — DX1 account readiness

- **Sequence:** 390 of 401 · **Phase:** Round 8 · **Kind:** human
- **Alias:** GAP-DX1 account readiness
- **base_branch:** current checkout
- **Depends on:** R8.35
- **Blocks:** GATE-G46
- **Owner:** operator   **Scheduled:** trigger — R8.35 landed (the actual date is recorded `date -u +%F` at the trigger)
- **Withheld until done:** GATE-G46
- **Deferrals so far:** 0
- **Readout:** `docs/build/readouts/HUMAN-H26.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation)

> **Operator work — NOT an `implement-spec` input.** These are actions only the operator can
> take. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.
> Code tickets may proceed past this row only by opening D-rows that cite it and name the claims
> they withhold. The row itself is never skipped by default.

## Source (verbatim from the spec)

Spec [§7.3.2](../launch-spec.md#s7-3) HUMAN row (verbatim):

> | **HUMAN-H26** (GAP-DX1 account readiness) | operator | R8.35 landed | `OLLAMA_API_KEY`, `gcloud_auth`, `HF_WRITE_TOKEN` each `provided: yes/no`; Ollama included-allowance and purchased balance read before the window (the last committed observation is "purchased 3.42963 USD remaining; included allowance 0", `2026-11-27-fp-p4c-settlement-confirm.json`, after A3 F13's "3.42965" (RV-25) — the model envelope needs a balance at or above $14 or a recorded consequence); GCP project and billing-alert state | GATE-G46 |

## Checklist

- [x] `OLLAMA_API_KEY`, `gcloud_auth`, `HF_WRITE_TOKEN` each recorded `provided: yes/no` (never a value). — 2026-12-21, readout `docs/build/readouts/HUMAN-H26.md`
- [x] Ollama included-allowance and purchased balance read before the window (the model envelope needs a balance ≥ $14 or a recorded consequence); topping up is the operator's prepayment, not Round-8 spend (spec §7.5). — 2026-12-21, readout `docs/build/readouts/HUMAN-H26.md`
- [x] GCP project and billing-alert state recorded. — 2026-12-21, readout `docs/build/readouts/HUMAN-H26.md`

## Out-of-chain operator acts in this window (not exit criteria)

- **Decomposition note (not spec text; split review SR-18):** days 14, 21 and 28–30 after launch fall inside the GAP-DX1 block. The weekly triage readouts (REQ-LE-144) and the day-14 Round-9 route decision (REQ-LE-146) that R8.33 schedules are operator acts recorded as they fall due; they are not part of this row's exit and never hold GATE-G46. CAP8.2 verifies them or routes them with owner and trigger.

## Exit criterion

The spec's exit cell above holds, recorded in the readout with the operator's own words, UTC time and channel, and the readout's `Status:` leaves PENDING. A HUMAN act readout lands only at `DONE` or `DECLINED`, never `PARTIAL` (REQ-LH-006, R8.1's leg); attempted but unconfirmed action is not completion.

## REQ coverage

- none as primary (Appendix A assigns this marker no id).

## DEFERRALS rule for tickets that run before this completes

A ticket that depends on this row but runs before it is done opens a `DF-<TICKET>-<n>` row (kind `P`) in `DEFERRALS.md` — why deferred = "HUMAN-H26 pending · withholds: <claim>", unblocked by = "HUMAN-H26 · owner: operator · trigger: R8.35 landed", how to verify — and reports "gate pending": never a failure, never a fabricated pass, never a claim this row withholds (DEFERRALS rule 5). A second deferral stops the chain for the operator's explicit words. Follow the [manifest operating rules](00_MANIFEST.md#operating-rules) and RI-01…RI-16.
