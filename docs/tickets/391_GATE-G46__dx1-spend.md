<!--
  Round-8 contract — launch readiness (decompose-spec mode=extend, 2026-11-30).
  Spec: docs/launch-spec.md (canonical v1.0, ratified by the operator under Q-L74; sha256 326d89f3c24b…).
  Hand-off: docs/launch-decomposition-prompt.md (frozen). Partition + coverage:
  docs/build/planning/2026-11-30_round8-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES the spec; it does not copy a design. Executed contracts are frozen:
  amend by appending a dated note.
-->

# GATE-G46 — DX1 spend gate (+ DS-2 act)

- **Sequence:** 391 of 401 · **Phase:** Round 8 · **Kind:** gate
- **Alias:** GAP-DX1 spend (GATE-DX1, Q-L10); act DS-2
- **base_branch:** current checkout
- **Depends on:** HUMAN-H26
- **Blocks:** the scoped insert that fleshes R8.36
- **Gate status:** PASSED 2026-12-21 (readout `docs/build/readouts/GATE-G46.md`) — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G46.md` (drafted `Status: PENDING` by R8.35 from `docs/build/readouts/_TEMPLATE.md` with the DS-2 act row; never pre-signed — split review SR-02)
- **Spend:** the only Round-8 spend gate — GAP-DX1 ≤ $25.00 (spec §7.5)

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim from the spec)

Spec [§7.3.1](../launch-spec.md#s7-3) gate row (verbatim):

> | **GATE-G46** (GAP-DX1 spend, Q-L10) | Authorize the diagnostic window and its archive upload | REQ-XH-004 fields (model authorization, compute authorization separately, quote id, hard-cap formula); A3 F15 verbatim: "Operator authorizes, verbatim: model ≤ $14.00 (proxy root cap), compute ≤ $6.00 (quote ceiling, 12 h dead-man), reserve $5.00 not pre-authorized"; the committed `hh-gap-dx-prereg/1` hash (minted by R8.35 before any subject) and the quote record (planning cap ≈ $13.07 model + ≈ $5.42 compute; expected ≈ $9.4); the egress-epoch ADR (accepted); the probe plan; the stop rules (REQ-LA-223); the B-arm posture (Q-L10 "open-minus-answer-keys egress arm by ADR"); act DS-2 (C-19; role allow-list from GATE-G42); window start ≥ the end of the freeze | verbatim authorization or decline; credentials re-confirmed from HUMAN-H26 | the scoped insert that fleshes R8.36 |

Requirement rows this gate's readout discharges (verbatim from the spec body):

> | REQ-LA-225 | The window SHALL NOT start without GATE-G46 (DX1)'s verbatim authorization; credentials SHALL be recorded only as `provided: yes/no`. The HUMAN rows are HUMAN-H26 (account readiness, including the pre-window Ollama balance read), HUMAN-H27 (integrity review) and HUMAN-H28 (after-window balance, settlement and reconciliation); publication is GATE-G47 (LP2). (per C-18; Q-L10) *Basis:* F15 · *OL:* OL-11, OL-24 · *Source:* note 45 l.337 | `AC-2.4-10` · det · E — Supplement guard refuses dispatch without the gate record | GATE-G46 |

> | REQ-LH-013 | GATE-G46 SHALL be presented only after R8.35 has committed the GAP-DX1 pre-registration and quote, and the window SHALL NOT start before the end of the launch freeze. *Basis:* Q-L10, Q-L63; A3 F12 · *OL:* OL-11 · *Source:* note 57 l.589 | `AC-7.10-13` · det · E — Hash-before-subjects check; window start ≥ day 7 in the fleshed body | GATE-G46 |

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered.

1. REQ-XH-004 readout fields: model authorization, compute authorization (separately), quote id, hard-cap formula.
2. A3 F15 verbatim: "Operator authorizes, verbatim: model ≤ $14.00 (proxy root cap), compute ≤ $6.00 (quote ceiling, 12 h dead-man), reserve $5.00 not pre-authorized"; GAP-DX1 total ≤ $25.00 unless re-authorized (spec §7.5).
3. The committed `hh-gap-dx-prereg/1` hash (minted by R8.35 before any subject) and the quote record (planning cap ≈ $13.07 model + ≈ $5.42 compute; expected ≈ $9.4) (REQ-LH-013).
4. The egress-epoch ADR (AR-08) accepted; the probe plan; the stop rules (REQ-LA-223); the B-arm posture (Q-L10 "open-minus-answer-keys egress arm by ADR").
5. Act DS-2 (C-19; role allow-list from GATE-G42's ruling, REQ-LH-035).
6. Window start ≥ the end of the freeze (REQ-LH-013). Credentials re-confirmed from HUMAN-H26 (`provided: yes/no`).
7. A decline is recorded verbatim; rows 392–397 then take `unused{dx1_declined}` in their gate cells (spec §7.2.2) and CAP8.2 routes the DX1 ids as `not_run{operator_declined}` (REQ-LH-037).
   - **Decomposition note (not spec text; operator ruling OQ-4, 2026-11-30T04:45:12Z; split review SR-10):** a decline also routes a conditional correction-only publication — a scoped `decompose-spec mode=extend` insert placed after this gate (e.g. `391a…`) with its own gate — that re-mints `external` and `spend` with the declined wording (R8.10's declined diagnostic variant); until it lands, CAP8.2's routing register lists the stale public state (`pending{operator_spend_gate}`) with owner and trigger. If the re-mint touches `scripts/site/config/inputs.json`, its landing is a gated correction-only landing (REQ-LH-008, RI-03; R8.1's inputs leg).

## REQ coverage

<a id="ac-gate-g46-req-la-225"></a>
<a id="ac-gate-g46-req-lh-013"></a>

- **Primary (discharged by this marker's readout and its recorded words):** REQ-LA-225 (`AC-2.4-10` · det · E), REQ-LH-013 (`AC-7.10-13` · det · E)
- **Evidence source (machinery built elsewhere; split review §2 item 4):** the guard's refusal to dispatch without the gate record (REQ-LA-225's acceptance) is R8.1's skeleton, paid-body and spend-gate legs; the readout is R8.35's draft.

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). This decomposition is not that disposition.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (C-11, RI-14).

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 8 scope` and RI-01…RI-16. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10).

> Amended 2026-12-16 (GATE DECISIONS 2026-12-16T03:10:57Z and 2026-12-16T05:54:23Z; ADR-0499). The text above stands, except where this note says otherwise.
>
> - **Freeze.** The operator waived the launch freeze. Threshold 6 and "window start ≥ day 7" are read without it; the window still cannot start before this gate passes.
> - **Order.** This gate now comes before HUMAN-H25. If the operator has not posted when it is presented, the presentation says which public text signing makes untrue (contract 389's note) and asks them to post first or to have it corrected and approved again.
