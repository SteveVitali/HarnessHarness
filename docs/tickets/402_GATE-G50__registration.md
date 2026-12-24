<!--
  Round-9 contract — Round-8 routing-register cleanup + GAP-DX1 re-run (decompose-spec mode=extend, 2026-12-24).
  Authority: docs/build/LEDGER.md GATE DECISIONS 2026-12-24T04:04:19Z (two rows, operator verbatim).
  Partition + coverage: docs/build/planning/2026-12-24_round9-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES its sources (DEFERRALS rows, REQ-L ids, ADRs, spec §§); it does not copy a design.
  Executed contracts are frozen: amend by appending a dated note.
  Phase-4 fold-back 2026-12-24 (review docs/build/planning/2026-12-24_round9-review.md): items kept in step with
  the resequenced plan (F-10, F-06, F-13), F-21, and the review's dispositions (item 4).
-->

# GATE-G50 — Round-9 registration review: partition, coverage, guard posture, dispatch posture; authorizes R9.1 only

- **Sequence:** 402 of 425 · **Phase:** Round 9 · **Kind:** gate
- **Alias:** Round-9 registration (bootstrap)
- **base_branch:** current checkout
- **Depends on:** DOC8.1
- **Blocks:** R9.1 only
- **Gate status:** PENDING — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G50.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation, after the Phase-4 review is dispositioned; no pre-signed readout)
- **Spend:** none — this gate authorizes no spend
- **Effort:** the readout, its presentation and the Phase-4 review upstream of it run at xhigh (operator, GATE DECISIONS 2026-12-24T04:04:19Z, worker row)

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim from the authority)

The operator's Round-9 scope and worker rulings, `docs/build/LEDGER.md` GATE DECISIONS 2026-12-24T04:04:19Z (verbatim):

> "let's do cleanup plus the gap-dx1 re-run. before we jump in, can you let me know how much of the spec and tickets and so much is already written versus we need to do research/synthesis/design and so on?" — then — "yes start round 9 planning on these two tracks"

> "the tickets will be done with opus 5.5 1M on high. I only turned on xhigh for the planning / spec synthesis / decomposition / etc. process upstream of driving orchestrate-build over new tickets, which will be on high effort"

The recorded reading of the first row ends: "Planning only: no ticket runs before the Round-9 registration gate." This gate is that registration gate, in GATE-G40's shape (`345_GATE-G40__bootstrap.md`): review the decomposed Round 9 before any dispatch.

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered. A recommendation, where one is given, is the plan's or the Phase-4 reviewer's, and the operator may reject it.

1. **Artifact identity (recomputed at presentation, never pre-filled; values from the registration commit are not carried forward).** The readout records the sha256 of `docs/build/planning/2026-12-24_round9-decomposition.md`, `2026-12-24_round9-coverage.md`, `2026-12-24_round9-coverage.json` and the Phase-4 review record `2026-12-24_round9-review.md`, and that the amendments record `2026-12-24_round9-amendments.jsonl` is absent; the manifest `### Round 9` banner (declaring `tail=minimal`) and rows 402–425; LEDGER `round: 9`, `nextTicket: GATE-G50`, `chainTip`/`buildBranchBase` resolving, the `dispatchTarget` line; `main` `90a6e5f8` an ancestor of the chain base; `bash scripts/deferrals-open.sh` output verbatim (17 rows at registration). These sha256 values become the frozen base R9.2's plan source pins.
2. **Partition and chain order** (decomposition record § 5): 24 rows — 9 implement-spec contracts (R9.1–R9.6, CAP9.1, CAP9.2, DOC9.1), 6 skeletons (R9.7–R9.12), 6 gates (GATE-G50…G55), 3 HUMAN rows (HUMAN-H35…H37); the two tracks and their order — the diagnosis R9.1 first, the guard R9.2 second, Track 1's four tickets, the two decision gates side by side, R9.7, the Track-2 block, GH-7 (R9.12) after HUMAN-H37's merge checkpoint, the minimal tail; the decline paths; the Phase-4 resequencing (the old → new map in the decomposition record's `## Phase-4 review record`; nothing had run, so renumbering was allowed); the spec amendment and ADR for a re-run written by the scoped insert after GATE-G51 rather than by a separate docs row (F-13) — accept or redirect. The constraint "benchmark task bytes stay identical" is the planner's proposal, not an operator rule: it is put to the operator at GATE-G51 item 3 and is not decided here.
3. **Coverage** (coverage register): each of the 17 open DF rows and the two DOC8.1 doc gaps maps to exactly one Round-9 row; of the 26 REQ-L ids not satisfied after GATE-G48, 14 map to one row each and the 12 WAIVED ids (ADR-0499, ADR-0504) are deferred beyond Round 9 with their reason; Track 2 owns no Round-8 unsatisfied id; after this gate the register changes only through the append-only amendments record, each entry citing a PASSED gate or a landed insert (F-03) — accept or redirect.
4. **The Phase-4 fresh-context split review** — present (`docs/build/planning/2026-12-24_round9-review.md`, committed verbatim, written by a reviewer who did not author the plan: accept with fixes, 23 findings — 1 blocker, 8 major, 9 minor, 5 nit), every finding dispositioned in the decomposition record's `## Phase-4 review record` and summarized in the manifest's `### Round 9 decomposition decisions`; the readout lists the dispositions that depart from the reviewer's fix (fixed-differently or tradeoff) for the operator to accept or redirect.
5. **Guard posture** (decomposition record § 8). The guard 1.3.0 routes the seeded Round 9 (its route at registration is quoted verbatim in the readout), but its round-keyed legs — marker, paid-body, spend-gate readout fields, window order, act readouts, inputs leg — are inert under `round: 9`. Options, each with its consequence: (a) **the plan as registered — R9.1 (the diagnosis) first, then R9.2 (the guard) before any row its legs protect** — the diagnosis is records-only and touches nothing those legs protect, and R9.2 still precedes Track 1 and every skeleton (the R8.1 precedent, applied after the diagnosis; recommended by the Phase-4 review, F-10); (b) **accept the inert posture** (the Round-7 precedent): R9.2 takes `unused{guard_inert_accepted}` and the skeleton discipline binds through the contracts and the stock validator only; (c) **move R9.2 to just before R9.7**, so Track 1 also runs on the routing legs alone — by resequencing the files before the registration PR merges, never by a dated manifest line alone; (d) **the 488f3843 order** — the guard first, the diagnosis second (also by resequencing before the merge).
6. **Dispatch posture.** `dispatchTarget: subagent · worker=claude-code/claude-opus-5-5[1m]/high · window=1M · confirmed`; per-row effort high for implement-spec rows and xhigh for the planning, review and design work the decomposition record § 7 lists. **This gate authorizes R9.1 only.** R9.1 dispatches on `bash docs/build/tools/check-supplement-guard.sh` → `PASS` with `DISPATCH — R9.1`, after this gate's decision row lands, with the stock validator at 0 violations; if the stock validator reports a violation the guard cannot classify, the fallback is the GATE-G40 posture — the guard route in `--no-checker` mode plus the stock validator's violations listed verbatim in the readout. Both transcripts are recorded before and after the boundary. From R9.2 on, `PASS` with `DISPATCH — <id>` with the stock checker is required; R9.2 therefore also runs while the round-keyed legs are inert, which option (a) accepts. **Expiry:** R9.1 landing. **Void if:** a reviewed artifact's bytes change, the base moves without re-review, or the validator reports a new violation.
7. **The registration PR and the base (F-21).** GATE-G40 was presented only after its registration PR merged (operator ruling OQ-1, Round 8). For Round 9: (a) the coordinator opens the registration PR, the operator merges it, and the gate is presented on a base containing rows 402–425 and these dispositions, with `buildBranchBase` and `pinnedBaseSha` (today Round 8's `claude/harnessharness-r8` and `001490c1…`) re-pinned by the coordinator to the merged `main` SHA before presentation (the GATE-G40 precedent; recommended by the plan); or (b) the gate is presented on the unmerged registration branch, the PR merging with R9.1's stack and the re-pin recorded at that merge. The worktree stays `buildWorktree` as recorded unless the operator names another.
8. **Budget and the merge rule** (manifest `### Round 9 scope`): registration authorizes no spend; every row is USD 0 except the re-run window under GATE-G53's verbatim authorization, whose numeric thresholds are filled from R9.8's committed quote before that gate is presented; public-surface rows merge only on the operator's words for that PR — quoted, not re-decided.
9. **Not authorized by this gate:** any row other than R9.1, spend of any kind, provisioning, publication, an external write or a merge. It answers no later gate.

## REQ coverage

- **Primary:** none (the Round-9 coverage register maps work, not new requirement ids).

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). The 17 open rows are routed to named Round-9 rows by dated notes written at registration (and, for DF-CAP8.2-2, a dated note at the Phase-4 fold-back); this decomposition is not that disposition.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (RI-14).

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 9 scope` and RI-01…RI-16 as read there. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10).
