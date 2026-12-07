<!--
  Round-8 contract — launch readiness (decompose-spec mode=extend, 2026-11-30).
  Spec: docs/launch-spec.md (canonical v1.0, ratified by the operator under Q-L74; sha256 326d89f3c24b…).
  Hand-off: docs/launch-decomposition-prompt.md (frozen). Partition + coverage:
  docs/build/planning/2026-11-30_round8-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES the spec; it does not copy a design. Executed contracts are frozen:
  amend by appending a dated note.
-->

# GATE-G43 — LP1 publication: five records

- **Sequence:** 370 of 401 · **Phase:** Round 8 · **Kind:** gate
- **Alias:** LP1, publication batch 1 (GATE-LP1)
- **base_branch:** current checkout
- **Depends on:** R8.22
- **Blocks:** R8.23
- **Gate status:** PENDING — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G43.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation; no pre-signed readout)
- **Spend:** none — this gate authorizes no spend (spec §7.5)

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim from the spec)

Spec [§7.3.1](../launch-spec.md#s7-3) gate row (verbatim):

> | **GATE-G43** (LP1, batch 1) | Publish every launch input-set change in one decision | B4 REQ-LB-318 verbatim: "GATE-LP1 SHALL authorize exactly five records: phase-2, phase-3 (correction-only), phase-4, `external` and `spend`, each superseding its head where one exists. Phase-1 SHALL NOT be re-minted."; the readout contents of REQ-LB-343 (records table with each draft's path and file sha256, per-unit input diffs, overlay preview tree sha256 for both profiles, the checker transcript of REQ-LB-321, the dataset scan refs and card sha, the rulings relied on: Q-L19, Q-L20, Q-L21, Q-L24, Q-L32, Q-L43, the GATE-G42 ruling) | verbatim decision + `verbatim_sha256`; none | R8.23 |

Requirement rows this gate's readout discharges (verbatim from the spec body):

> | REQ-LB-318 | GATE-G43 (LP1) SHALL authorize exactly five records: phase-2, phase-3 (correction-only), phase-4, `external` and `spend`, each superseding its head where one exists. Phase-1 SHALL NOT be re-minted. *Basis:* F3, F15 · *OL:* OL-05, OL-24 · *Source:* note 49 l.460 | `AC-3.4-18` · det+agt · E — Readout records table; `check-publication.sh` | GATE-G43 |

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered.

1. REQ-LB-318 verbatim (quoted above): exactly five records — phase-2, phase-3 (correction-only), phase-4, `external` and `spend` — each superseding its head where one exists; phase-1 not re-minted.
2. The readout contents of REQ-LB-343: records table with each draft's path and file sha256, per-unit input diffs, overlay preview tree sha256 for both profiles, the checker transcript of REQ-LB-321, the dataset scan refs and card sha, the rulings relied on (Q-L19, Q-L20, Q-L21, Q-L24, Q-L32, Q-L43, the GATE-G42 ruling).
3. Decision form: verbatim decision + `verbatim_sha256`. Credentials: none.

## REQ coverage

<a id="ac-gate-g43-req-lb-318"></a>

- **Primary (discharged by this marker's readout and its recorded words):** REQ-LB-318 (`AC-3.4-18` · det+agt · E)
- **Evidence source (machinery built elsewhere; split review §2 item 4):** `check-publication.sh`'s token gate matching and strict legs are R8.9's (REQ-LB-313…316); the readout cites that row's transcript.

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). This decomposition is not that disposition.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (C-11, RI-14).

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 8 scope` and RI-01…RI-16. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10).

## Dated note — 2026-12-01T12:23:24Z (operator ruling, LEDGER GATE DECISIONS row 2026-12-01T12:23:24Z)

- The readout cites RC-13 so the operator sees the HUMAN-H20-reviewed (d8d98441e0ee…) vs committed (d8d9844123fa…) flag-analysis difference; batch-1 records pin the committed bytes. Operator: "Pin committed bytes (Recommended)".

## Dated note — 2026-12-01T16:51:39Z (operator ruling, LEDGER GATE DECISIONS row 2026-12-01T16:51:39Z)

- The readout lists ADR-0463 (R8.10) decisions 3 (amended P4-C sentence rendered at page time from the publication record), 10 (K8/K9/K11 templates against contract pointers) and 11 (facts no pinned input carries are omitted), together with the registered sentence wording and its goldens (note 47 F9), for the operator's acknowledgement. Operator: "Acknowledge at GATE-G43 (Recommended)".

## Dated note — 2026-12-07T19:38:05Z (R8.22a, DF-R8.22-1 card correction)

- The readout's records are R8.22a's re-minted set (`docs/build/reports/lp1/drafts-r8.22a/`, pinned to dataset revision R3 a1dc23f6 and the corrected card), presented in its dated section "Card correction (DF-R8.22-1) — appended by R8.22a 2026-12-07T19:37:40Z" with a restated decisions list that supersedes Item 1's table and Item 2's card and scan lines for the decision. DF-R8.22-1 is DONE (R8.22a, PR #465).

## Dated note — 2026-12-07T21:33:27Z (R8.22a, DS-5 card marker)

- The readout's records are now R8.22a's DS-5 set (`docs/build/reports/lp1/drafts-r8.22a-ds5/`, pinned to dataset revision R4 8803d5ef and the marked card), presented in its second dated section "Card marker (DS-5) — appended by R8.22a 2026-12-07T21:33:08Z", whose decisions list supersedes both earlier lists.
