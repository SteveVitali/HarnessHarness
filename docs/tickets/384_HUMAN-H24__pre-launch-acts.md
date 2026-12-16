<!--
  Round-8 contract — launch readiness (decompose-spec mode=extend, 2026-11-30).
  Spec: docs/launch-spec.md (canonical v1.0, ratified by the operator under Q-L74; sha256 326d89f3c24b…).
  Hand-off: docs/launch-decomposition-prompt.md (frozen). Partition + coverage:
  docs/build/planning/2026-11-30_round8-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES the spec; it does not copy a design. Executed contracts are frozen:
  amend by appending a dated note.
-->

# HUMAN-H24 — Human cold reader + courtesy note (≥ 72 h before posting) + operator day-0 texts traced (per Q-L73)

- **Sequence:** 384 of 401 · **Phase:** Round 8 · **Kind:** human
- **Alias:** pre-launch operator acts
- **base_branch:** current checkout
- **Depends on:** R8.32
- **Blocks:** GATE-G45
- **Owner:** operator   **Scheduled:** trigger — R8.32's readout drafted (the actual date is recorded `date -u +%F` at the trigger)
- **Withheld until done:** GATE-G45 items L-5 (human sub-item), L-11 and L-14
- **Deferrals so far:** 0
- **Readout:** `docs/build/readouts/HUMAN-H24.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation)

> **Operator work — NOT an `implement-spec` input.** These are actions only the operator can
> take. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.
> Code tickets may proceed past this row only by opening D-rows that cite it and name the claims
> they withhold. The row itself is never skipped by default.

## Source (verbatim from the spec)

Spec [§7.3.2](../launch-spec.md#s7-3) HUMAN row (verbatim):

> | **HUMAN-H24** (pre-launch operator acts) | operator | R8.32's readout drafted | (1) one human cold reader outside the project read the two URLs and answered questions 1–5, recorded `human-completed` (Q-L49); (2) the courtesy note sent privately ≥ 72 h before the planned posting time, or declined (Q-L65); (3) the optional TB-maintainers FYI sent or not (Q-L54; REQ-LE-109); (4) the operator writes the day-0 HN title/body and X thread from the fact sheet and the `x-thread.md` skeleton and runs `bash scripts/check-claims-trace.sh --surface <file>` on each (operator-run; agents never edit the text), and the trace record is committed by the operator or by R8.32's resumed readout as L-11 evidence (RV-01, per Q-L73). The human reader's record is anonymised with consent recorded yes/no and is informational under L-5 (RV-15, per Q-L70) | GATE-G45 items L-5 (human sub-item), L-11 and L-14 |

Requirement rows this row's readout discharges (verbatim from the spec body):

> | REQ-LE-109 | An optional FYI to the Terminal-Bench maintainers about the `sanitize-git-repo` fixture in the public dataset MAY be sent by the operator inside the courtesy notes, framed per REQ-LE-002. (per Q-L54) *Basis:* F16; E1 OQ-E1-1 · *OL:* OL-20 · *Source:* note 56 l.435 | `AC-6.2-9` · agt · P — Operator's record of send or decline | HUMAN-H24 |

## Checklist

- [x] (1) One human cold reader outside the project reads the two URLs and answers questions 1–5; recorded `human-completed` (Q-L49), anonymised, consent recorded yes/no; informational under L-5 (RV-15, per Q-L70). — 2026-12-15 (not run; waived by the operator 2026-12-15T18:26:06Z, not a pass) · [readout](../build/readouts/HUMAN-H24.md) <!-- tick with `date -u +%F` + readout pointer -->
- [x] (2) The courtesy note sent privately ≥ 72 h before the planned posting time, or declined (Q-L65). — 2026-12-15 (declined / not sent; operator 2026-12-15T17:08:04Z) · [readout](../build/readouts/HUMAN-H24.md) <!-- tick with `date -u +%F` + readout pointer -->
- [x] (3) The optional TB-maintainers FYI sent or not (Q-L54; REQ-LE-109). — 2026-12-15 (declined / not sent; operator 2026-12-15T17:08:04Z) · [readout](../build/readouts/HUMAN-H24.md) <!-- tick with `date -u +%F` + readout pointer -->
- [x] (4) Write the day-0 HN title/body and X thread from the fact sheet and the `x-thread.md` skeleton; run `bash scripts/check-claims-trace.sh --surface <file>` on each (operator-run; agents never edit the text); the trace record committed by the operator or by R8.32's resumed readout as L-11 evidence (RV-01, per Q-L73). — 2026-12-15 (agent-drafted and agent-traced, operator-approved 2026-12-15T18:37:49Z and 19:00:44Z; ADR-0496) · [readout](../build/readouts/HUMAN-H24.md) <!-- tick with `date -u +%F` + readout pointer -->

**Decomposition note (not spec text; split review SR-17):** "R8.32's resumed readout" is a coordinator act — before GATE-G45 is presented, the coordinator appends this row's evidence pointers (L-5 human sub-item, L-11, L-14) to the GATE-G45 readout in R8.32's labelled agent-drafted block (BM-GATE-08) and commits the operator-supplied trace records; agents never edit the operator's texts.

## Exit criterion

The spec's exit cell above holds, recorded in the readout with the operator's own words, UTC time and channel, and the readout's `Status:` leaves PENDING. A HUMAN act readout lands only at `DONE` or `DECLINED`, never `PARTIAL` (REQ-LH-006, R8.1's leg); attempted but unconfirmed action is not completion.

## REQ coverage

<a id="ac-human-h24-req-le-109"></a>
<a id="ac-human-h24-verify-req-le-103"></a>
<a id="ac-human-h24-verify-req-le-104"></a>
<a id="ac-human-h24-verify-req-le-105"></a>
<a id="ac-human-h24-verify-req-le-108"></a>
<a id="ac-human-h24-verify-req-le-123"></a>
<a id="ac-human-h24-verify-req-le-127"></a>

- **Primary (discharged by this marker's readout and its recorded words):** REQ-LE-109 (`AC-6.2-9` · agt · P)
- **Verify legs carried here:** REQ-LE-103 (owner R8.29; det+agt · P), REQ-LE-104 (owner R8.29; det+agt · P), REQ-LE-105 (owner R8.29; det · P), REQ-LE-108 (owner R8.29; agt · P), REQ-LE-123 (owner R8.12; agt · P), REQ-LE-127 (owner R8.32; agt · P)

## DEFERRALS rule for tickets that run before this completes

A ticket that depends on this row but runs before it is done opens a `DF-<TICKET>-<n>` row (kind `P`) in `DEFERRALS.md` — why deferred = "HUMAN-H24 pending · withholds: <claim>", unblocked by = "HUMAN-H24 · owner: operator · trigger: R8.32's readout drafted", how to verify — and reports "gate pending": never a failure, never a fabricated pass, never a claim this row withholds (DEFERRALS rule 5). A second deferral stops the chain for the operator's explicit words. Follow the [manifest operating rules](00_MANIFEST.md#operating-rules) and RI-01…RI-16.

> Amended 2026-12-15 (run-time insert; GATE DECISIONS 2026-12-15T18:33:16Z and 18:37:49Z). The text above stands, except where this note says otherwise.
>
> - **Chain order.** Rows 383a (R8.32f, kit authorship correction), 383b (HUMAN-H33, merge checkpoint 2f) and 383c (R8.32g, re-measurement) now come between R8.32 and this row. The `Depends on` line is frozen, so the guard enforces R8.32g by chain position.
> - **Act 4.** The day-0 texts were drafted by an agent and approved by the operator, by the rulings above. This departs from the act's wording; R8.32f's ADR records it. The act 4 trace at `75beb447` is invalidated when the kit changes (REQ-LE-123), and R8.32g repeats it at the new launch commit with the same three approved files. A changed text is traced and approved again.
> - **This readout** reads DONE only after R8.32g has landed and its trace is cited.
