<!--
  Round-8 contract — launch readiness (decompose-spec mode=extend, 2026-11-30).
  Spec: docs/launch-spec.md (canonical v1.0, ratified by the operator under Q-L74; sha256 326d89f3c24b…).
  Hand-off: docs/launch-decomposition-prompt.md (frozen). Partition + coverage:
  docs/build/planning/2026-11-30_round8-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES the spec; it does not copy a design. Executed contracts are frozen:
  amend by appending a dated note.
-->

# GATE-G48 — Round-8 acceptance (`400_GATE-G48__accept.md`)

- **Sequence:** 400 of 401 · **Phase:** Round 8 · **Kind:** gate
- **Alias:** Round-8 acceptance (GATE-ACCEPT role)
- **base_branch:** current checkout
- **Depends on:** CAP8.2
- **Blocks:** DOC8.1
- **Gate status:** PASSED 2026-12-23 (readout `docs/build/readouts/GATE-G48.md`) — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G48.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation; no pre-signed readout)
- **Spend:** none — this gate authorizes no spend (spec §7.5)

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim from the spec)

Spec [§7.3.1](../launch-spec.md#s7-3) gate row (verbatim):

> | **GATE-G48** (Round-8 acceptance; GATE-ACCEPT role) | Accept the round | CAP8.1's verdicts over the REQ-L coverage matrix; CAP8.2's two sums, spend per kind (HUMAN-H28), the routing register (every unsatisfied id with owner and trigger; "a routed id is routed, never satisfied"), live reads (VD-2, release, settings), the launch outcome record, accepted deviations listed | verbatim acceptance or re-scope; none | DOC8.1 |

Requirement rows this gate's readout discharges (verbatim from the spec body):

> | REQ-LH-018 | GATE-G48 SHALL be the Round-8 acceptance role, distinct from GATE-G45, and SHALL follow the GAP-DX1 block or its decline. *Basis:* C-14 · *OL:* OL-07 · *Source:* note 57 l.594 | `AC-7.10-18` · det · E — Tail-roles leg; manifest order | GATE-G48 |

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered.

1. CAP8.1's verdicts over the REQ-L coverage matrix.
2. CAP8.2's two sums (*engineering closed*, *requirement satisfied*), spend per kind (HUMAN-H28), the routing register (every unsatisfied id with owner and trigger; "a routed id is routed, never satisfied"), the live reads (VD-2, release, settings), the launch outcome record, accepted deviations listed.
3. Distinct from GATE-G45 and after the GAP-DX1 block or its decline (REQ-LH-018).
4. Decision form: verbatim acceptance or re-scope. Credentials: none.

## REQ coverage

<a id="ac-gate-g48-req-lh-018"></a>

- **Primary (discharged by this marker's readout and its recorded words):** REQ-LH-018 (`AC-7.10-18` · det · E)

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). This decomposition is not that disposition.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (C-11, RI-14).

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 8 scope` and RI-01…RI-16. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10).
