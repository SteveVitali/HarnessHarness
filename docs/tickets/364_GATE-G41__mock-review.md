<!--
  Round-8 contract — launch readiness (decompose-spec mode=extend, 2026-11-30).
  Spec: docs/launch-spec.md (canonical v1.0, ratified by the operator under Q-L74; sha256 326d89f3c24b…).
  Hand-off: docs/launch-decomposition-prompt.md (frozen). Partition + coverage:
  docs/build/planning/2026-11-30_round8-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES the spec; it does not copy a design. Executed contracts are frozen:
  amend by appending a dated note.
-->

# GATE-G41 — Identity mock review (REQ-XF-101)

- **Sequence:** 364 of 401 · **Phase:** Round 8 · **Kind:** gate
- **Alias:** identity mock review (Q-L34)
- **base_branch:** current checkout
- **Depends on:** R8.18
- **Blocks:** R8.19 onward in the linear chain; R8.22 in the DAG
- **Gate status:** PENDING — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G41.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation; no pre-signed readout)
- **Spend:** none — this gate authorizes no spend (spec §7.5)

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim from the spec)

Spec [§7.3.1](../launch-spec.md#s7-3) gate row (verbatim):

> | **GATE-G41** (identity mock review, Q-L34) | REQ-XF-101 review of the refreshed identity, separate from publication | B3 REQ-LB-242 verbatim: "The refreshed identity SHALL pass the operator's REQ-XF-101 mock-review gate on the specimen page and review shots before publication"; the R8.18 review record: criteria A1–A12 on every shot and the HF rubric "every dimension ≥ HF baseline; = 2 on phone layout, typed absences, receipts, weight, accessibility" (REQ-LB-247); widths 390/768/1440 × light/dark × collapsed/expanded; the decided defaults it shows (Q-L33 disclosure collapsed; Q-L35 HF markers on home card 1 once pinned; Q-L39 numberless OG image; Q-L41 flip-share axis 0–50 % labelled a diagnostic) | verbatim approve or redirect; none | R8.19 onward (in the linear chain); R8.22 in the DAG |

Requirement rows this gate's readout discharges (verbatim from the spec body):

> | REQ-LB-242 | The refreshed identity SHALL pass the operator's REQ-XF-101 mock-review gate on the specimen page and review shots before publication. That gate is GATE-G41, one review after the component work, separate from the publication gate. (per Q-L34) *Basis:* F17, F19 · *OL:* OL-02, OL-24 · *Source:* note 48 l.717 | `AC-3.3-42` · agt · D — gate readout | GATE-G41 |

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered.

1. REQ-LB-242 verbatim (quoted above): the refreshed identity passes the operator's REQ-XF-101 mock-review on the specimen page and review shots before publication.
2. The R8.18 review record: criteria A1–A12 on every shot; the HF rubric "every dimension ≥ HF baseline; = 2 on phone layout, typed absences, receipts, weight, accessibility" (REQ-LB-247).
3. Coverage: widths 390/768/1440 × light/dark × collapsed/expanded.
4. The decided defaults it shows: Q-L33 disclosure collapsed; Q-L35 HF markers on home card 1 once pinned; Q-L39 numberless OG image; Q-L41 flip-share axis 0–50 % labelled a diagnostic.
5. Decision form: verbatim approve or redirect; a redirect returns to a scoped `decompose-spec mode=extend` before R8.19. Credentials: none.

## REQ coverage

<a id="ac-gate-g41-req-lb-242"></a>

- **Primary (discharged by this marker's readout and its recorded words):** REQ-LB-242 (`AC-3.3-42` · agt · D)

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). This decomposition is not that disposition.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (C-11, RI-14).

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 8 scope` and RI-01…RI-16. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10).
