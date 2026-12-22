<!--
  Round-8 contract — launch readiness (decompose-spec mode=extend, 2026-11-30).
  Spec: docs/launch-spec.md (canonical v1.0, ratified by the operator under Q-L74; sha256 326d89f3c24b…).
  Hand-off: docs/launch-decomposition-prompt.md (frozen). Partition + coverage:
  docs/build/planning/2026-11-30_round8-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES the spec; it does not copy a design. Executed contracts are frozen:
  amend by appending a dated note.
-->

# GATE-G47 — LP2 publication: `external`, `spend`

- **Sequence:** 395 of 401 · **Phase:** Round 8 · **Kind:** gate
- **Alias:** LP2, publication batch 2 (GATE-LP2)
- **base_branch:** current checkout
- **Depends on:** R8.37
- **Blocks:** R8.38
- **Gate status:** PASSED 2026-12-22 (readout `docs/build/readouts/GATE-G47.md`) — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G47.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation; no pre-signed readout)
- **Spend:** none — this gate authorizes no spend (spec §7.5)

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim from the spec)

Spec [§7.3.1](../launch-spec.md#s7-3) gate row (verbatim):

> | **GATE-G47** (LP2, batch 2) | Publish the diagnostic | B4 REQ-LB-323 verbatim: "GATE-LP2 SHALL authorize only the `external` and `spend` records (with `gap-analysis` v2, `spend-summary` v2 and the GAP-DX1 inputs). It SHALL NOT re-mint phases 2–4."; readout contents as GATE-G43; the results record's verbatim class (REQ-LA-227: negative, inconclusive and refused outcomes publish with their class) | verbatim decision; none | R8.38 |

Requirement rows this gate's readout discharges (verbatim from the spec body):

> | REQ-LB-323 | GATE-G47 (LP2) SHALL authorize only the `external` and `spend` records (with `gap-analysis` v2, `spend-summary` v2 and the GAP-DX1 inputs). It SHALL NOT re-mint phases 2–4. *Basis:* F15 · *OL:* OL-11 · *Source:* note 49 l.465 | `AC-3.4-23` · det+agt · E — Readout; `check-publication.sh` | GATE-G47 |

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered.

1. REQ-LB-323 verbatim (quoted above): only the `external` and `spend` records (with `gap-analysis` v2, `spend-summary` v2 and the GAP-DX1 inputs); no re-mint of phases 2–4.
2. Readout contents as GATE-G43 (REQ-LB-343 form).
3. The results record's verbatim class (REQ-LA-227: negative, inconclusive and refused outcomes publish with their class).
4. Decision form: verbatim decision. Credentials: none.

## REQ coverage

<a id="ac-gate-g47-req-lb-323"></a>

- **Primary (discharged by this marker's readout and its recorded words):** REQ-LB-323 (`AC-3.4-23` · det+agt · E)
- **Evidence source (machinery built elsewhere; split review §2 item 4):** `check-publication.sh`'s token gate matching and strict legs are R8.9's (REQ-LB-313…316); the readout cites that row's transcript.

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). This decomposition is not that disposition.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (C-11, RI-14).

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 8 scope` and RI-01…RI-16. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10).
