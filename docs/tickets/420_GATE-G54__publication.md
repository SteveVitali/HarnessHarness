<!--
  Round-9 contract — Round-8 routing-register cleanup + GAP-DX1 re-run (decompose-spec mode=extend, 2026-12-24).
  Authority: docs/build/LEDGER.md GATE DECISIONS 2026-12-24T04:04:19Z (two rows, operator verbatim).
  Partition + coverage: docs/build/planning/2026-12-24_round9-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES its sources (DEFERRALS rows, REQ-L ids, ADRs, spec §§); it does not copy a design.
  Executed contracts are frozen: amend by appending a dated note.
-->

# GATE-G54 — Round-9 publication batch

- **Sequence:** 420 of 426 · **Phase:** Round 9 · **Kind:** gate
- **Alias:** Round-9 publication (GATE-G47 shape)
- **base_branch:** current checkout
- **Depends on:** R9.12
- **Blocks:** R9.13
- **Gate status:** PENDING — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G54.md` (drafted `Status: PENDING` by the row that mints the drafts; never pre-signed)
- **Spend:** none — this gate authorizes no spend
- **Effort:** xhigh (readout upstream of dispatch)

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

> **Skeleton thresholds.** The batch's units and records are fixed by the inserts that flesh R9.7 and R9.12; the items below are fixed now.

## Criterion (verbatim from the authority)

The launch spec's publication rule as Round 9 reads it (RI-03, verbatim from §7.6.1): "**Publication only through records after the operator gate.**" The operator's Round-9 scope row (LEDGER GATE DECISIONS 2026-12-24T04:04:19Z) routes GAP-DX1's re-run to "a spend gate" and its execution rows; publication of its results is this gate.

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered.

1. Each draft publication record in the batch, its unit (`external`, `spend`, and any unit R9.7's rulings bind), its pinned inputs and their sha256 — authorized or refused per record.
2. Each outcome published with its verbatim class and reason (REQ-LA-227's rule; RI-01): negative, inconclusive and refused outcomes included.
3. The internal and public overlay trees the drafts render (the GATE-G47 lesson: the public-profile tree sha256 recorded), and the landing rehearsal's result.
4. The `inputs.json` change lands only in R9.13 (RI-03 as read for Round 9); nothing else changes the input set.
5. A decline is recorded verbatim; R9.13 then takes `unused{publication_declined}` and CAP9.2 routes the unpublished records.

## REQ coverage

- **Primary:** none at registration; ids R9.9 appends that name publication are owned here at insert.

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). This decomposition is not that disposition.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (RI-14).

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 9 scope` and RI-01…RI-16 as read there. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10).
