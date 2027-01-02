<!--
  Round-10 contract — a small cleanup round of four items (decompose-spec mode=extend, 2027-01-02).
  Authority: docs/build/LEDGER.md GATE DECISIONS 2027-01-02T00:05:52Z (operator verbatim).
  Partition, coverage and measurements: docs/build/planning/2027-01-02_round10-decomposition.md.
  This contract CITES its sources; it does not copy a design. Executed contracts are frozen: amend by a dated note.
  Revised 2027-01-02 by the Phase-4 fold-back (docs/build/planning/2027-01-02_round10-review.md; dispositions in the planning record).
-->

# GATE-G56 — Round-10 registration review: the plan for four cleanup items

- **Sequence:** 427 of 434 · **Phase:** Round 10 · **Kind:** gate
- **Alias:** Round-10 registration
- **base_branch:** current checkout
- **Depends on:** R9.19
- **Blocks:** R10.1 and every later Round-10 row
- **Gate status:** PENDING — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G56.md` (created from `docs/build/readouts/_TEMPLATE.md` at presentation, after the Phase-4 review is dispositioned; never pre-signed)
- **Spend:** none — this gate authorizes no spend
- **Effort:** xhigh for the Phase-4 review, the readout and its presentation

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim from the authority)

`docs/build/LEDGER.md` GATE DECISIONS 2027-01-02T00:05:52Z, operator verbatim: "Plan a small cleanup round (Recommended)". Its recorded reading: "Round 10 is drafted with only those four items, reviewed, and brought to the operator; no ticket starts before the operator approves the plan; no cloud or model-API spend". This gate is that approval.

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered. A recommendation is the plan's, and the operator may reject it.

1. **What is reviewed (recomputed at presentation; no question):** the sha256 of the planning record and of the Phase-4 review record (`docs/build/planning/2027-01-02_round10-review.md`); manifest rows 427–434; `bash scripts/deferrals-open.sh` output verbatim; the guard's route and the build-memory validator's result.
2. **The plan and its size.** The operator was offered a small round of "likely three or four tickets". This plan is **eight rows**: three tickets for the four items, two closing checks, a docs row and two gates. The guard and the minimal tail force the closing rows on any new round. The Phase-4 review's 20 findings are all accepted and folded in.
   - **(a) The full round, as planned (recommended).** It gives a closing check by someone who built none of it, a new count of record, and a refreshed status page. It costs four short closing rows and two more stops: GATE-G57 and DOC10.1's merge.
   - **(b) The lighter shape:** the same three tickets, added after R9.19 under Round 9 with no new closing rows, as R9.19 itself was added. The guard accepts it without a change (simulated; planning record § The lighter shape). It costs this: it extends a round the operator has already accepted and closed. Nobody checks the three tickets afresh. The count of record stays 505, even though R10.3 builds what REQ-LB-223 lacks. The status page isn't refreshed. If chosen, the coordinator has the eight rows re-planned as three before anything runs, and this answer is the approval of record, because that shape has no gate of its own.
   - **One item has grown since the operator saw it.** DF-CAP9.1-1 named one table, chart (a)'s on `/phase-2/`. The plan now adds the column to three tables on two pages: that one, and the two tables of the same chart on `/external/`. REQ-LB-223 also covers phase 4's tasks, and those rows are drawn only on `/external/`. With one table changed, a strict closing check could still find the requirement only partly met, after a public merge.
3. **What the tickets leave out.** R10.1 leaves 66 shell pipelines in 29 files that end in `head`, which can also stop early; the review found none that can hide a failure. R10.2 leaves about 200 more Rust test files that clear their temporary directory only before use. (a) Each ticket records its remainder as a new `OPEN` row with an owner and a trigger (recommended); (b) plan them now, which adds tickets; (c) accept both as limits stated in the ADRs, with no row.
4. **Dispatch.** (a) This gate authorizes R10.1, R10.2, R10.3, CAP10.1 and CAP10.2 in order, each on the guard's `PASS` with `DISPATCH — <id>` (recommended: no other stop is needed before R10.3's merge); or (b) R10.1 only. With it, the worker model: LEDGER `dispatchTarget` names `claude-opus-5-5`, while the workers have been running `claude-opus-5-6` at high effort (`harness:` line). The operator confirms the model, and the coordinator then corrects the line.
5. **Merges and pull requests.** `mergePolicy: OPERATOR`. Public-surface pull requests always need the operator's words for that pull request.
   - **(a) Recommended, as one answer:** Round 9's rule is extended to Round 10, so a non-public pull request merges on green CI after the coordinator's check. The registration commits travel in R10.1's pull request. CAP10.1 and CAP10.2 share one (precedent: GATE DECISIONS 2026-12-23T17:42:07Z).
   - **(b)** The operator is asked for each merge, and each row has its own pull request.
   - Two facts. A separate registration pull request would be held by the factory poller, which looks for a ticket's closeout commit; #519 merged only on the operator's specific words (GATE DECISIONS 2026-12-24T06:34:48Z). Under (a), nothing of Round 10 has merged when R10.1 starts, and the ledger still names Round 9's base. So before R10.1 starts the coordinator creates `claude/harnessharness-r10` at main `083a9d0c6570987187760bcdc05c15450e717c45`, and sets `buildBranchBase: claude/harnessharness-r10` and `pinnedBaseSha: 083a9d0c6570987187760bcdc05c15450e717c45`.
6. **DOC10.1's merge words.** (a) Asked as its own question when its pull request is ready, as the public-surface rule says; or (b) asked at GATE-G57 with the exact status text shown, and valid only for a pull request with that text. (b) saves one stop and departs from the Round-9 form, so only the operator can choose it.
7. **Not authorized by this gate (no question):** spend of any kind, publication, a change to `scripts/site/config/inputs.json`, any other external write, any merge beyond item 5's answer, or a Round-10 row after GATE-G57. It answers no later gate.

For the record, with no answer needed:

- **No dependency is added.** R10.2 uses `tempfile` only in hh-varhost, where it is already admitted. The other crates get a small guard of their own, the form ADR-0516 chose. An objection changes R10.2 before it starts.
- **The count** (506, or 508 of 522) is GATE-G57's item 2.

## REQ coverage

- **Primary:** none.

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). The four rows of this round are routed to named rows by dated notes; the other four open rows (DF-R8.10-1, DF-R8.16-1, DF-CAP8.2-2, DF-R9.15-1) keep the dispositions of GATE-G55 item 9 and GATE-G54 item 7.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (RI-14).

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 10 scope` and RI-01…RI-16 as read there. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10).
- Every answer offered to the operator is worded for Round 10. The guard refuses this gate if any quoted answer was already recorded on an earlier date, such as "Accept all eight (Recommended)".
