<!--
  Round-10 contract — a small cleanup round of four items (decompose-spec mode=extend, 2027-01-02).
  Authority: docs/build/LEDGER.md GATE DECISIONS 2027-01-02T00:05:52Z (operator verbatim).
  Partition, coverage and measurements: docs/build/planning/2027-01-02_round10-decomposition.md.
  This contract CITES its sources; it does not copy a design. Executed contracts are frozen: amend by a dated note.
  Revised 2027-01-02 by the Phase-4 fold-back (docs/build/planning/2027-01-02_round10-review.md; dispositions in the planning record).
-->

# GATE-G57 — Round-10 acceptance (`433_GATE-G57__accept.md`)

- **Sequence:** 433 of 434 · **Phase:** Round 10 · **Kind:** gate
- **Alias:** Round-10 acceptance (GATE-ACCEPT role)
- **base_branch:** current checkout
- **Depends on:** CAP10.2
- **Blocks:** DOC10.1
- **Gate status:** PENDING — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G57.md` (drafted `Status: PENDING` by CAP10.2; recomputed and presented by the coordinator; never pre-signed)
- **Spend:** none — this gate authorizes no spend
- **Effort:** xhigh for the coordinator's presentation

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim from the authority)

The build-memory tail's GATE-ACCEPT role, as Rounds 8 and 9 used it (GATE-G48's criterion, verbatim from launch spec §7.3.1, read for Round 10): "Accept the round". LEDGER GATE DECISIONS 2027-01-02T00:05:52Z defines the round: "Round 10 is drafted with only those four items".

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered.

1. **The four items:** CAP10.1's verdicts for DF-R9.19-2, DF-R9.19-1, DF-CAP9.1-5 and DF-CAP9.1-1, and for REQ-LB-223, REQ-LC-019 and REQ-LC-256.
2. **The count,** from CAP10.1's verdicts: 506 of 522 (Round 9's signed 505 plus REQ-LB-223), or 508 of 522 (also counting REQ-LC-019 and REQ-LC-256, reported met after Round 9 was signed). An id that CAP10.1 doesn't find met is in neither figure. The operator picks the figure of record. Round 9's signed record stays as it is either way.
3. **The live site:** the deploy check at the merged tip.
4. **What stays open:** each new row with its owner, trigger and withheld claim; the ids and rows that keep their Round-9 routing.
5. **The round's ADRs:** accepted one by one or as a set.
6. **DOC10.1's merge words,** only if GATE-G56 item 6 chose (b).
7. Decision form: verbatim acceptance or re-scope. Credentials: none.

## REQ coverage

- **Primary:** none.

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). This decomposition is not that disposition.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (RI-14).

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 10 scope` and RI-01…RI-16 as read there. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10).
- Every answer offered to the operator is worded for Round 10. The guard refuses this gate if any quoted answer was already recorded on an earlier date, such as "Accept all eight (Recommended)".
