<!--
  Round-8 contract — launch readiness (decompose-spec mode=extend, 2026-11-30).
  Spec: docs/launch-spec.md (canonical v1.0, ratified by the operator under Q-L74; sha256 326d89f3c24b…).
  Hand-off: docs/launch-decomposition-prompt.md (frozen). Partition + coverage:
  docs/build/planning/2026-11-30_round8-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES the spec; it does not copy a design. Executed contracts are frozen:
  amend by appending a dated note.
-->

# GATE-G44 — External acts: release + repository, per-act confirmations

- **Sequence:** 376 of 401 · **Phase:** Round 8 · **Kind:** gate
- **Alias:** external acts: release + repository (Q-L8); act rows HUMAN-L(gh)
- **base_branch:** current checkout
- **Depends on:** HUMAN-H22
- **Blocks:** R8.27
- **Gate status:** PENDING — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G44.md` (created `Status: PENDING` by R8.25 from `docs/build/readouts/_TEMPLATE.md`, REL rows appended by R8.26; never pre-signed — split review SR-16)
- **Spend:** none — this gate authorizes no spend (spec §7.5)

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim from the spec)

Spec [§7.3.1](../launch-spec.md#s7-3) gate row (verbatim):

> | **GATE-G44** (external acts: release + repository, Q-L8) | One readout, one confirmation entry per act id (D2 F20; REQ-LD-150: "Blanket confirmations count only for the act ids they enumerate") | acts REL-1 (`release.yml` dispatch dry run with `--ref main` while `main` is at the merged-main SHA; the record asserts `headSha`; RV-25), REL-2 (annotated tag push), REL-4 (crates publish by the agent under `--confirm`, Q-L66), REL-3 (un-draft, Q-L51 "Draft release, then publish"); GH-1 homepage → the site, GH-2 description, GH-3 topics, GH-4 Discussions, GH-5 social preview (operator UI act; recorded read-back), GH-6 secret scanning + push protection (Q-L18 "Enable before launch"; not declinable, evidenced under L-8 — RV-10, per Q-L72), GH-6b alert triage (`used_in_tests`, E1 disposition ids, values never printed), GH-7 `deleteBranchOnMerge` (Q-L52: "Leave off until verified against the stacked chain-merge tooling" — recorded `not_run{pending_chain_tooling_verification}` with owner and trigger, routed by CAP8.2; RV-10), GH-8 labels incl. `claims`, `reproduce`, `launch-feedback`, `needs-triage` (Q-L61), GH-9 the 8–12 issue seeds, GH-10 the Discussions contact link, GH-11 Dependabot (optional); BR-M merged-branch batches (selection rule REQ-LD-153, TSV sha256 pinned at gate time) and BR-U per unmerged branch (six proposed deletes with backup bundle; `claude/experiments-spec` kept, Q-L53). Preconditions: HUMAN-H22 done; Pages deploy green. `Status: PASSED` when every act id is confirmed or declined | one verbatim confirmation per act id; GitHub auth and crates.io token `provided: yes/no` | R8.27 |

Requirement rows this gate's readout discharges (verbatim from the spec body):

> | REQ-LH-040 | GATE-G44 SHALL be the single confirmation gate for the release and repository acts, with one entry per act id, and SHALL reach `PASSED` only when every act id is confirmed or declined. *Basis:* D2 F20; Part 4 · *OL:* OL-18, OL-19 · *Source:* note 57 l.616 | `AC-7.10-40` · det+agt · E — Readout structure check | GATE-G44 |

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered.

1. One readout, one confirmation entry per act id (REQ-LD-150: "Blanket confirmations count only for the act ids they enumerate"); `Status: PASSED` only when every act id is confirmed or declined (REQ-LH-040).
2. Release acts REL-1 (dispatch dry run with `--ref main` at the merged-main SHA; the record asserts `headSha`), REL-2 (annotated tag push), REL-4 (crates publish under `--confirm`, Q-L66), REL-3 (un-draft, Q-L51).
3. Repository acts GH-1…GH-11 as enumerated in the row above (GH-6 not declinable, evidenced under L-8; GH-7 recorded `not_run{pending_chain_tooling_verification}` with owner and trigger; GH-11 optional); BR-M merged-branch batches (selection rule REQ-LD-153, TSV sha256 pinned at gate time) and BR-U per unmerged branch (`claude/experiments-spec` kept, Q-L53).
   - **Decomposition note (not spec text; split review SR-16):** the coordinator regenerates the BR-M TSV with R8.25's recipe and pins its sha256 at presentation, after HUMAN-H22's merges change the branch set.
4. Preconditions: HUMAN-H22 done; Pages deploy green.
5. GitHub auth and crates.io token `provided: yes/no` only.

## REQ coverage

<a id="ac-gate-g44-req-lh-040"></a>

- **Primary (discharged by this marker's readout and its recorded words):** REQ-LH-040 (`AC-7.10-40` · det+agt · E)

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). This decomposition is not that disposition.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (C-11, RI-14).

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 8 scope` and RI-01…RI-16. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10).
