<!--
  Round-9 contract — Round-8 routing-register cleanup + GAP-DX1 re-run (decompose-spec mode=extend, 2026-12-24).
  Authority: docs/build/LEDGER.md GATE DECISIONS 2026-12-24T04:04:19Z (two rows, operator verbatim).
  Partition + coverage: docs/build/planning/2026-12-24_round9-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES its sources (DEFERRALS rows, REQ-L ids, ADRs, spec §§); it does not copy a design.
  Executed contracts are frozen: amend by appending a dated note.
  Phase-4 fold-back 2026-12-24 (review docs/build/planning/2026-12-24_round9-review.md): F-16 (no-fix and
  correction options; the task-bytes constraint put to the operator), F-13 (the amendment in the insert),
  F-05, F-11, § 3 item 4.
-->

# GATE-G51 — GAP-DX1 re-run design decisions (the design note)

- **Sequence:** 409 of 425 · **Phase:** Round 9 · **Kind:** gate
- **Alias:** GAP-DX1 re-run design
- **base_branch:** current checkout
- **Depends on:** R9.1, R9.6
- **Blocks:** the scoped `decompose-spec` insert that writes the re-run's spec amendment and ADR and fleshes R9.8 (and, by the decline path, rows 412–417)
- **Gate status:** PENDING — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G51.md` — the **design note**: drafted by the coordinator at presentation from R9.1's committed diagnosis record, inside a labelled agent-drafted block (BM-GATE-08), at **xhigh** effort (operator, GATE DECISIONS 2026-12-24T04:04:19Z, worker row); never pre-signed. It may be presented as soon as R9.1 lands, in the same sitting as GATE-G52; a decision recorded early lands the gate when the chain reaches it
- **Spend:** none — this gate authorizes no spend (GATE-G53 is the Round-9 spend gate)
- **Effort:** xhigh (design row upstream of dispatch)

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim from the authority)

The operator's Round-9 scope row (LEDGER GATE DECISIONS 2026-12-24T04:04:19Z), its recorded reading of track 2 (verbatim):

> (2) a GAP-DX1 re-run opened by one offline diagnosis row for the hf-model-inference arm-A oracle_failure, then a design note with operator decisions, a spec amendment and ADR, and a spend gate; its execution rows stay skeletons until the diagnosis lands.

The frozen protocol's own terms for any further window (launch spec §2.4.1, verbatim):

> No completion window without a new operator authorization.

> Any change after a subject runs is a dated amendment, never silent.

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered. The design note states, for each item, the options the diagnosis leaves open, what each changes and what each keeps pinned, and a recommendation the operator may reject.

1. **The diagnosis record** (R9.1): its path and sha256, recomputed at presentation; its findings as recorded, with their evidence labels — accepted as the basis, or returned with a named question (which reopens R9.1 by a scoped insert).
2. **Re-run scope:** (a) the unresolved cell only — arm A of `hf-model-inference`, 8 slots, a completion window under a new authorization; (b) the full 84-trial design again; (c) a new pre-registered study; (d) no re-run — rows 412–417 take `unused{dx1_rerun_declined}`, GATE-G54 and R9.11 remain only if R9.7 leaves records to publish (R9.7 then mints the drafts and the GATE-G54 readout), and HUMAN-H37's billing items read `n/a{dx1_rerun_declined}` while its merge checkpoint stays.
3. **How the fix is made, and under which constraint.** The plan *proposes* that benchmark task bytes stay identical in any re-run (task files, images and digests unchanged); that is the planner's constraint, not an operator rule, and the operator rules on it here. Options: (a) **a fix with the task bytes identical** — the change the diagnosis points to, for example in the verify layer or a freeze epoch, the classification or regrade path, the settlement map, or the harness or driver — each option with the pinned artefacts it touches (epoch-5/epoch-6 freezes, ADR-0498 decisions, the runner version) and the ones it leaves alone; (b) **a disclosed change to a task's bytes or image** (the constraint relaxed), with what it costs comparability with the frozen Round-8 window and how it is disclosed; (c) **no fix exists** under the chosen constraint — which leads to item 2(d), or to a disclosed design change named here.
4. **Pre-registration handling after results have been seen:** a dated amendment of `58302b90…` (the protocol's "dated amendment, never silent") or a new pre-registration record; what is disclosed as seen (the frozen Round-8 outcome, its per-task tables), and the claim class that follows for the re-run (which outputs may stay confirmatory, which become descriptive or post hoc).
5. **Records and claims:** (a) the Round-8 GAP-DX1 records stay frozen and published as they are; or (b) **a dated correction record beside the frozen Round-8 records** — offered where R9.1 labels a grading or settlement-path cause `established` — published through the Round-9 batch (GATE-G54; RI-01, RI-05), the frozen records themselves unchanged. Either way a re-run writes new records, published only through GATE-G54; the claims templates of §2.4.1 (as resolved there) and RI-01 apply.
6. **What follows (no choice here, stated so the operator sees the path):** a scoped `decompose-spec mode=extend` insert at xhigh, with a fresh-context review, (i) writes the re-run's spec amendment by the amendment protocol — its ADR, the `## Spec amendments applied` lines and the launch spec's amendment register, never inside the frozen file's bytes (REQ-LH-024), with requirement ids appended, never renumbered; (ii) appends the coverage amendment entry that names those ids and their owners (the amendments record, R9.2's leg); (iii) fleshes R9.8 (machinery, pre-registration, quote, and the GATE-G53 readout drafted `PENDING` with its numeric values from the quote); and (iv) fixes HUMAN-H35's checklist. The window R9.9 and the fold R9.10 are fleshed together after GATE-G53, before any subject runs. The spend envelope is not decided here.

## REQ coverage

- **Primary:** none. New requirement ids for the re-run are appended by the post-GATE-G51 insert's amendment (ids append-only) and owned through the amendments record.

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). This decomposition is not that disposition.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (RI-14).

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 9 scope` and RI-01…RI-16 as read there. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10).
