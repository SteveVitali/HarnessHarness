<!--
  Round-9 contract — Round-8 routing-register cleanup + GAP-DX1 re-run (decompose-spec mode=extend, 2026-12-24).
  Authority: docs/build/LEDGER.md GATE DECISIONS 2026-12-24T04:04:19Z (two rows, operator verbatim).
  Partition + coverage: docs/build/planning/2026-12-24_round9-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES its sources (DEFERRALS rows, REQ-L ids, ADRs, spec §§); it does not copy a design.
  Executed contracts are frozen: amend by appending a dated note.
-->

# GATE-G53 — GAP-DX1 re-run spend gate

- **Sequence:** 416 of 426 · **Phase:** Round 9 · **Kind:** gate
- **Alias:** re-run spend (GATE-G46/GATE-G49 shape)
- **base_branch:** current checkout
- **Depends on:** HUMAN-H35
- **Blocks:** the scoped insert that fleshes R9.11
- **Gate status:** PENDING — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G53.md` (drafted `Status: PENDING` by R9.10 from `docs/build/readouts/_TEMPLATE.md`; never pre-signed)
- **Spend:** the only Round-9 spend gate; its envelope is not set at registration
- **Effort:** xhigh (readout upstream of dispatch)

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

> **Skeleton thresholds.** The numeric thresholds are pre-registered only once R9.10's quote record exists, by the scoped insert that fleshes R9.10 (before presentation and before any subject); the fields below are fixed now.

## Criterion (verbatim from the authority)

The operator's Round-9 scope row (LEDGER GATE DECISIONS 2026-12-24T04:04:19Z), track 2's reading (verbatim): "a design note with operator decisions, a spec amendment and ADR, and a spend gate". The frozen protocol (launch spec §2.4.1, verbatim): "No completion window without a new operator authorization."

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered.

1. REQ-XH-004 readout fields: model authorization, compute authorization (separately), quote id, hard-cap formula.
2. The envelope, verbatim, from R9.10's committed quote record: model line (proxy root cap), compute line (quote ceiling and dead-man), reserve (not pre-authorized; usable only under a further operator authorization, never outcome-driven) and the total — values filled by the insert from the quote, never moved to fit a result.
3. The committed pre-registration (amended or new, per GATE-G51 item 4) and its sha256, minted before any subject; the quote record and its sha256.
4. The probe plan, the stop rules and the arm postures as amended by R9.9 (or `n/a` where the scope has one arm); the freeze records each arm uses.
5. Credentials re-confirmed from HUMAN-H35 (`provided: yes/no`); the compute project named.
6. A decline is recorded verbatim; R9.11, HUMAN-H36, R9.12 and HUMAN-H37 then take `unused{dx1_rerun_declined}` and CAP9.2 routes the re-run as `not_run{operator_declined}`.

## REQ coverage

- **Primary:** none at registration; the re-run ids R9.9 appends that name the spend gate are owned here at insert.

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). This decomposition is not that disposition.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (RI-14).

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 9 scope` and RI-01…RI-16 as read there. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10).
