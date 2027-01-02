<!--
  Round-10 contract — a small cleanup round of four items (decompose-spec mode=extend, 2027-01-02).
  Authority: docs/build/LEDGER.md GATE DECISIONS 2027-01-02T00:05:52Z (operator verbatim).
  Partition, coverage and measurements: docs/build/planning/2027-01-02_round10-decomposition.md.
  This contract CITES its sources; it does not copy a design. Executed contracts are frozen: amend by a dated note.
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

1. **What is reviewed (recomputed at presentation):** the sha256 of the planning record and of the Phase-4 review record; manifest rows 427–434; `bash scripts/deferrals-open.sh` output verbatim; the guard's route and the build-memory validator's result.
2. **The split:** three tickets (R10.1, R10.2, R10.3) and the four closing rows the guard requires — accept or redirect.
3. **The Phase-4 review:** every finding dispositioned in the planning record — accept or redirect.
4. **What R10.1 leaves out:** 66 pipelines in 29 files end in `head`, which can also stop early. (a) R10.1 records them as a new `OPEN` row with an owner and a trigger (recommended); (b) R10.1 converts them too, which needs a split; (c) accepted as a limit in the ADR, with no row.
5. **What R10.2 leaves out:** by a source read, about 203 more Rust test files in 30 crates clear their temporary directory only before use. (a) R10.2 records them as a new `OPEN` row (recommended); (b) a later round is scheduled for them now; (c) accepted as a limit, with no row.
6. **How R10.2 cleans up:** hh-varhost's tests use `tempfile`, which is already admitted there; the other four crates each get a small guard of their own, the form ADR-0516 chose (recommended). The alternative is to admit `tempfile` as a test dependency of those four crates too, which widens an admitted dependency's scope.
7. **Dispatch.** (a) This gate authorizes R10.1, R10.2, R10.3, CAP10.1 and CAP10.2 in order, each on the guard's `PASS` with `DISPATCH — <id>` (recommended: no other stop is needed before R10.3's merge); or (b) R10.1 only. Separately: LEDGER `dispatchTarget` names `claude-opus-5-5`, while the workers have been running `claude-opus-5-6` at high effort (`harness:` line). The operator confirms the model, and the coordinator then corrects the line.
8. **Merges.** `mergePolicy: OPERATOR`. Round 9's standing rule, that a non-public pull request merges on green CI after the coordinator's check, was given for Round 9 only. (a) Extend it to Round 10 (recommended); or (b) ask for each one. Public-surface pull requests always need the operator's words for that pull request.
9. **Fewer pull requests.** (a) The registration commits travel in R10.1's pull request, and CAP10.1 and CAP10.2 share one (recommended; GATE DECISIONS 2026-12-23T17:42:07Z is the precedent for the second); or (b) one each, as #519 was. Either way the coordinator re-pins `buildBranchBase` and `pinnedBaseSha` to merged `main` before R10.1 starts.
10. **DOC10.1's merge words.** (a) Asked as its own question when its pull request is ready, as the public-surface rule says; or (b) asked at GATE-G57 with the exact status text shown, and valid only for a pull request with that text. (b) saves one stop and departs from the Round-9 form, so only the operator can choose it.
11. **Not authorized by this gate:** spend of any kind, publication, a change to `scripts/site/config/inputs.json`, any other external write, any merge beyond item 8's answer, or a Round-10 row after GATE-G57. It answers no later gate.

For the record, not for decision here: the count question (506 or 508 of 522) is GATE-G57's item 2.

## REQ coverage

- **Primary:** none.

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). The four rows of this round are routed to named rows by dated notes; the other four open rows (DF-R8.10-1, DF-R8.16-1, DF-CAP8.2-2, DF-R9.15-1) keep the dispositions of GATE-G55 item 9 and GATE-G54 item 7.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (RI-14).

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 10 scope` and RI-01…RI-16 as read there. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10).
- Every answer offered to the operator is worded for Round 10. The guard refuses this gate if any quoted answer was already recorded on an earlier date, such as "Accept all eight (Recommended)".
