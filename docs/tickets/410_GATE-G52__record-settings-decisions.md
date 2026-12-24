<!--
  Round-9 contract — Round-8 routing-register cleanup + GAP-DX1 re-run (decompose-spec mode=extend, 2026-12-24).
  Authority: docs/build/LEDGER.md GATE DECISIONS 2026-12-24T04:04:19Z (two rows, operator verbatim).
  Partition + coverage: docs/build/planning/2026-12-24_round9-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES its sources (DEFERRALS rows, REQ-L ids, ADRs, spec §§); it does not copy a design.
  Executed contracts are frozen: amend by appending a dated note.
-->

# GATE-G52 — Record and settings decisions: DF-R8.16-1, DF-R8.10-1, DF-R8.10-2, GH-7

- **Sequence:** 410 of 426 · **Phase:** Round 9 · **Kind:** gate
- **Alias:** Round-9 record and settings decisions
- **base_branch:** current checkout
- **Depends on:** GATE-G51
- **Blocks:** the scoped `decompose-spec` insert that fleshes R9.7 and R9.8
- **Gate status:** PENDING — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G52.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation, drafted at xhigh; no pre-signed readout)
- **Spend:** none — this gate authorizes no spend
- **Effort:** xhigh (readout upstream of dispatch)

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim from the authority)

The operator's Round-9 scope row (LEDGER GATE DECISIONS 2026-12-24T04:04:19Z), its recorded reading of track 1 (verbatim):

> (1) cleanup of the Round-8 routing register (ready items as tickets; one investigation ticket for DF-R8.29-1/DF-R8.30-1; DF-R8.16-1, DF-R8.10-1, DF-R8.10-2 and GH-7 routed to operator gates or HUMAN rows)

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered. Each item quotes its DF row (`bash scripts/bm-row.sh <id>`), states what each option changes — records, site inputs, settings, spend — and what it withholds.

1. **DF-R8.16-1 (REQ-LA-206):** authorize, or not, a pin of the 220 P4-C r5c stores whose contents have no committed sha256 — a data act: where the stores are, who reads them, the committed manifest it produces — followed by a later `hh-gap-extract/1` and `hh-gap-analysis/1` version carrying the P4-C network share and its residual (the row's exit); or leave REQ-LA-206 PARTIAL, deferred beyond Round 9.
2. **DF-R8.10-1 (REQ-LA-009):** the P4/P4-C plain sentences cannot yet name the control as REQ-LA-009 requires (the levels record is not a site input), and the named form carries the phrase "verdict-level parity with the original untested". Options: (a) an experiment that tests the parity (new spend and design work this round does not register — choosing it routes the row to a later scoped insert with its own gates); (b) a rewording by spec amendment and ADR; (c) bind the levels record as a site input through the Round-9 batch as the row's exit names; (d) stay PARTIAL, deferred beyond Round 9.
3. **DF-R8.10-2 (REQ-LA-014):** the integrity counts and review form are not in the published P2 packet; binding them means pinning the flag-analysis/readout input — a record change through a publication batch — or stay PARTIAL, deferred beyond Round 9.
4. **GH-7 / DF-CAP8.2-2 (REQ-LD-042, Q-L52):** keep `deleteBranchOnMerge` off (as recorded at GATE-G48 item 8); or schedule R9.8 — verify the out-of-chain chain-merge tooling against auto-deleted head branches in a scratch repository, then run GH-7 from a frozen act row with its own per-act confirmation and an after-state read (RI-11); or record WONTFIX with a reason.
5. **Publication routing** for whatever items 1–3 authorize: their drafts join the Round-9 publication batch (GATE-G54), or, if GATE-G51 declined the re-run, a batch of their own; any `inputs.json` change lands only in R9.13 after GATE-G54 (RI-03 as read for Round 9).

A ruling of "stay PARTIAL", "keep off" or "WONTFIX" moves its DF row to the coverage register's deferred-beyond-Round-9 table by a dated disposition, and the follow-up skeleton takes `unused{<reason>}` when nothing is left in it.

## REQ coverage

- **Primary:** none (the ids are owned at R9.7 and R9.8 per the coverage register; this marker decides how).

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). This decomposition is not that disposition.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (RI-14).

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 9 scope` and RI-01…RI-16 as read there. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10).
