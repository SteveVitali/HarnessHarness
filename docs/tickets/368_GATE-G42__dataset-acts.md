<!--
  Round-8 contract — launch readiness (decompose-spec mode=extend, 2026-11-30).
  Spec: docs/launch-spec.md (canonical v1.0, ratified by the operator under Q-L74; sha256 326d89f3c24b…).
  Hand-off: docs/launch-decomposition-prompt.md (frozen). Partition + coverage:
  docs/build/planning/2026-11-30_round8-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES the spec; it does not copy a design. Executed contracts are frozen:
  amend by appending a dated note.
-->

# GATE-G42 — Dataset acts: REQ-XH-105 ruling + DS-1 confirmation

- **Sequence:** 368 of 401 · **Phase:** Round 8 · **Kind:** gate
- **Alias:** dataset acts (Q-L16, Q-L8); act rows HUMAN-L(ds)
- **base_branch:** current checkout
- **Depends on:** R8.21
- **Blocks:** R8.22
- **Gate status:** PENDING — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G42.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation; no pre-signed readout)
- **Spend:** none — this gate authorizes no spend (spec §7.5)

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim from the spec)

Spec [§7.3.1](../launch-spec.md#s7-3) gate row (verbatim):

> | **GATE-G42** (dataset acts, Q-L16, Q-L8) | Rule REQ-XH-105 on the public `raw_receipts` (287) and `store_segment` (75) members from DS-0's role census, then confirm the card upload | Q-L16 verbatim: "Scan, then rule — read-only scan establishes contents; operator rules (deviation ADR vs removal) at the dataset-acts gate before any upload"; DS-0 record (`unregistered_hits: 0`, `oci.scanned = 42/42`, role census); the card file sha; act DS-1 (frozen command via `hf-upload.sh`, precondition reads incl. `hf version` = admitted 2.4.0, expected after-state "`cardData.license` non-null; tree diff R0→R1 = {`README.md` added}", rollback DS-1R); Q-L22 front matter and Q-L27 direct-to-`main` | the REQ-XH-105 ruling verbatim (deviation ADR or removal; under a removal, per-act confirmation of the conditional DS-3 act row — frozen deletion command, the pinned path list from DS-0's role census, precondition reads, expected after-state, rollback — executed by R8.22 before DS-0b; RV-08, per Q-L68); per-act confirmation for DS-1 (and DS-1R); `HF_WRITE_TOKEN` provided: yes/no | R8.22 |

Requirement rows this gate's readout discharges (verbatim from the spec body):

> | REQ-LH-035 | No dataset upload SHALL precede GATE-G42's REQ-XH-105 ruling; DS-2 SHALL run only under GATE-G46's act row and the ruling's role allow-list. *Basis:* Q-L16; C-19 · *OL:* OL-20 · *Source:* note 57 l.611 | `AC-7.10-35` · det+agt · E — Declaration lint; readouts | GATE-G42 |

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered.

1. Q-L16 verbatim (quoted above): scan, then rule — the operator rules REQ-XH-105 (deviation ADR vs removal) on the public `raw_receipts` (287) and `store_segment` (75) members before any upload (REQ-LH-035).
2. DS-0 record: `unregistered_hits: 0`, `oci.scanned = 42/42`, the role census; the card file sha.
3. Act DS-1: frozen command via `hf-upload.sh`, precondition reads incl. `hf version` = admitted 2.4.0, expected after-state "`cardData.license` non-null; tree diff R0→R1 = {`README.md` added}", rollback DS-1R; Q-L22 front matter; Q-L27 direct-to-`main`.
4. Under a removal ruling: per-act confirmation of the conditional DS-3 act row (frozen deletion command, pinned path list from DS-0's role census, precondition reads, expected after-state, rollback), executed by R8.22 before DS-0b (RV-08, per Q-L68). Under a deviation ruling: AR-09 and Appendix F line F-12 approved here.
   - **Decomposition note (not spec text; split review SR-09, Q-L68):** the act order is DS-1 → DS-3 (removal ruling only; its expected after-state measured from R1) → DS-0b, so DS-1's frozen after-state holds; the LP1 drafts pin the dataset head after the last executed act (R8.21 drafts the order; R8.22 executes it).
5. One verbatim confirmation per act id (DS-1, DS-1R, and DS-3 if ruled); `HF_WRITE_TOKEN` `provided: yes/no` only.

## REQ coverage

<a id="ac-gate-g42-req-lh-035"></a>

- **Primary (discharged by this marker's readout and its recorded words):** REQ-LH-035 (`AC-7.10-35` · det+agt · E)
- **Evidence sources (machinery built elsewhere; split review §2 item 4):** the declaration lint is R8.21's REQ-LB-334; the DS-2 act row is drafted by R8.35 into the GATE-G46 readout (coverage register `contributors`).

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). This decomposition is not that disposition.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (C-11, RI-14).

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 8 scope` and RI-01…RI-16. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10).
