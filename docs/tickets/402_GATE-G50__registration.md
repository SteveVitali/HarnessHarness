<!--
  Round-9 contract — Round-8 routing-register cleanup + GAP-DX1 re-run (decompose-spec mode=extend, 2026-12-24).
  Authority: docs/build/LEDGER.md GATE DECISIONS 2026-12-24T04:04:19Z (two rows, operator verbatim).
  Partition + coverage: docs/build/planning/2026-12-24_round9-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES its sources (DEFERRALS rows, REQ-L ids, ADRs, spec §§); it does not copy a design.
  Executed contracts are frozen: amend by appending a dated note.
-->

# GATE-G50 — Round-9 registration review: partition, coverage, guard posture, dispatch posture; authorizes R9.1 only

- **Sequence:** 402 of 426 · **Phase:** Round 9 · **Kind:** gate
- **Alias:** Round-9 registration (bootstrap)
- **base_branch:** current checkout
- **Depends on:** DOC8.1
- **Blocks:** R9.1 only
- **Gate status:** PENDING — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G50.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation, after the Phase-4 review is dispositioned; no pre-signed readout)
- **Spend:** none — this gate authorizes no spend
- **Effort:** the readout and the Phase-4 review upstream of it run at xhigh (operator, GATE DECISIONS 2026-12-24T04:04:19Z, worker row)

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim from the authority)

The operator's Round-9 scope and worker rulings, `docs/build/LEDGER.md` GATE DECISIONS 2026-12-24T04:04:19Z (verbatim):

> "let's do cleanup plus the gap-dx1 re-run. before we jump in, can you let me know how much of the spec and tickets and so much is already written versus we need to do research/synthesis/design and so on?" — then — "yes start round 9 planning on these two tracks"

> "the tickets will be done with opus 5.5 1M on high. I only turned on xhigh for the planning / spec synthesis / decomposition / etc. process upstream of driving orchestrate-build over new tickets, which will be on high effort"

The recorded reading of the first row ends: "Planning only: no ticket runs before the Round-9 registration gate." This gate is that registration gate, in GATE-G40's shape (`345_GATE-G40__bootstrap.md`): review the decomposed Round 9 before any dispatch.

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered.

1. **Artifact identity (recomputed at presentation, never pre-filled).** The readout records the sha256 of `docs/build/planning/2026-12-24_round9-decomposition.md`, `2026-12-24_round9-coverage.md` and `2026-12-24_round9-coverage.json`; the manifest `### Round 9` banner (declaring `tail=minimal`) and rows 402–426; LEDGER `round: 9`, `nextTicket: GATE-G50`, `chainTip`/`buildBranchBase` resolving, the `dispatchTarget` line; `main` `90a6e5f8` an ancestor of the chain base; `bash scripts/deferrals-open.sh` output verbatim (17 rows at registration).
2. **Partition and chain order** (decomposition record § 5): 25 rows — 9 implement-spec contracts (R9.1–R9.6, CAP9.1, CAP9.2, DOC9.1), 7 skeletons (R9.7–R9.13), 6 gates (GATE-G50…G55), 3 HUMAN rows (HUMAN-H35…H37); the two tracks, their order, the decline paths and the minimal tail — accept or redirect.
3. **Coverage** (coverage register): each of the 17 open DF rows and the two DOC8.1 doc gaps maps to exactly one Round-9 row; of the 26 REQ-L ids not satisfied after GATE-G48, 14 map to one row each and the 12 WAIVED ids (ADR-0499, ADR-0504) are deferred beyond Round 9 with their reason; Track 2 owns no Round-8 unsatisfied id — accept or redirect.
4. **The Phase-4 fresh-context split review** — present, written by a reviewer who did not author the plan, every finding dispositioned in the decomposition record and the manifest's `### Round 9 decomposition decisions`, any operator question it raises answered before this gate.
5. **Guard posture** (decomposition record § 8). The guard 1.3.0 routes the seeded Round 9 (its route at registration is quoted verbatim in the readout), but its round-keyed legs — marker, paid-body, spend-gate readout fields, window order, act readouts, inputs leg — are inert under `round: 9`. Options, each with its consequence: (a) **R9.1 first**, generalizing them before any row they protect (the R8.1 precedent; the plan as registered); (b) **accept the inert posture** (the Round-7 precedent), R9.1 takes `unused{guard_inert_accepted}` and the skeleton discipline binds through the contracts and the stock validator only; (c) **move R9.1** to just before R9.7, so the diagnosis and Track 1 run first on the routing legs alone.
6. **Dispatch posture.** `dispatchTarget: subagent · worker=claude-code/claude-opus-5-5[1m]/high · window=1M · confirmed`, per-row effort high for implement-spec rows and xhigh for the planning, review and design rows the decomposition record § 7 lists. R9.1 dispatches on `bash docs/build/tools/check-supplement-guard.sh` → `PASS` with `DISPATCH — R9.1`, after this gate's decision row lands, with the stock validator at 0 violations; if the stock validator reports a violation the guard cannot classify, the fallback is the GATE-G40 posture — the guard route in `--no-checker` mode plus the stock validator's violations listed verbatim in the readout. Both transcripts are recorded before and after the boundary. **Expiry:** R9.1 landing (from R9.2 on, `PASS` with the stock checker is required). **Void if:** a reviewed artifact's bytes change, the base moves without re-review, or the validator reports a new violation.
7. **Budget and the merge rule** (manifest `### Round 9 scope`): registration authorizes no spend; every row is USD 0 except the re-run window under GATE-G53's verbatim authorization, whose thresholds are pre-registered only once R9.10's quote exists; public-surface rows merge only on the operator's words for that PR — quoted, not re-decided.
8. **Not authorized by this gate:** any row other than R9.1, spend of any kind, provisioning, publication, an external write or a merge. It answers no later gate.

## REQ coverage

- **Primary:** none (the Round-9 coverage register maps work, not new requirement ids).

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). The 17 open rows are routed to named Round-9 rows by dated notes written at registration; this decomposition is not that disposition.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (RI-14).

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 9 scope` and RI-01…RI-16 as read there. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10).
