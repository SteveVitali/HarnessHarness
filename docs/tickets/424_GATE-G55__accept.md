<!--
  Round-9 contract — Round-8 routing-register cleanup + GAP-DX1 re-run (decompose-spec mode=extend, 2026-12-24).
  Authority: docs/build/LEDGER.md GATE DECISIONS 2026-12-24T04:04:19Z (two rows, operator verbatim).
  Partition + coverage: docs/build/planning/2026-12-24_round9-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES its sources (DEFERRALS rows, REQ-L ids, ADRs, spec §§); it does not copy a design.
  Executed contracts are frozen: amend by appending a dated note.
  Phase-4 fold-back 2026-12-24 (review docs/build/planning/2026-12-24_round9-review.md): sequence 425 → 424 (renumbered).
-->

# GATE-G55 — Round-9 acceptance (`424_GATE-G55__accept.md`)

- **Sequence:** 424 of 425 · **Phase:** Round 9 · **Kind:** gate
- **Alias:** Round-9 acceptance (GATE-ACCEPT role)
- **base_branch:** current checkout
- **Depends on:** CAP9.2
- **Blocks:** DOC9.1
- **Gate status:** PENDING — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G55.md` (drafted `Status: PENDING` by CAP9.2, at CAP9.2's effort; recomputed and presented by the coordinator at xhigh; never pre-signed)
- **Spend:** none — this gate authorizes no spend
- **Effort:** xhigh for the coordinator's presentation (the readout draft runs inside CAP9.2 at high; F-15)

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim from the authority)

The build-memory tail's GATE-ACCEPT role, as Round 8 used it (GATE-G48's criterion, verbatim from launch spec §7.3.1, read for Round 9): "Accept the round". The operator's Round-9 scope row (LEDGER GATE DECISIONS 2026-12-24T04:04:19Z) defines what the round is: "cleanup of the Round-8 routing register" and "a GAP-DX1 re-run".

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered.

1. CAP9.1's verdicts over the Round-9 coverage register (its frozen base plus the amendments record, the appended re-run ids included).
2. CAP9.2's two sums (*engineering closed*, *requirement satisfied*), spend per kind (HUMAN-H37), the routing register (every unsatisfied id and DF row with owner and trigger; "a routed id is routed, never satisfied"), the live reads (VD at the merged tip, release, settings including GH-7), accepted deviations listed.
3. Every gate and HUMAN row of Round 9 dispositioned (PASSED, DONE, DECLINED or `unused{…}`) before this gate.
4. Decision form: verbatim acceptance or re-scope. Credentials: none.

## REQ coverage

- **Primary:** none.

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). This decomposition is not that disposition.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (RI-14).

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 9 scope` and RI-01…RI-16 as read there. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10).
