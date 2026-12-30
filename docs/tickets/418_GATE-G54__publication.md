<!--
  Round-9 contract — Round-8 routing-register cleanup + GAP-DX1 re-run (decompose-spec mode=extend, 2026-12-24).
  Authority: docs/build/LEDGER.md GATE DECISIONS 2026-12-24T04:04:19Z (two rows, operator verbatim).
  Partition + coverage: docs/build/planning/2026-12-24_round9-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES its sources (DEFERRALS rows, REQ-L ids, ADRs, spec §§); it does not copy a design.
  Executed contracts are frozen: amend by appending a dated note.
  Phase-4 fold-back 2026-12-24 (review docs/build/planning/2026-12-24_round9-review.md): sequence 420 → 418;
  F-12 (the drafting row named outright), F-15, F-16 (a correction record joins the batch if authorized).
-->

# GATE-G54 — Round-9 publication batch

- **Sequence:** 418 of 425 · **Phase:** Round 9 · **Kind:** gate
- **Alias:** Round-9 publication (GATE-G47 shape)
- **base_branch:** current checkout
- **Depends on:** R9.18
- **Blocks:** R9.11
- **Gate status:** PENDING — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G54.md` — drafted `Status: PENDING` by R9.10 (the fold, or its drafts-only form after a GATE-G53 decline), or by R9.7 if and only if GATE-G51 declined the re-run, at that row's effort; recomputed and presented by the coordinator at xhigh; never pre-signed
- **Spend:** none — this gate authorizes no spend
- **Effort:** xhigh for the coordinator's presentation (the readout draft runs inside the drafting row at high; F-15)

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

> **Skeleton thresholds.** The batch's units and records are fixed by the inserts that flesh R9.7 and R9.10; the items below are fixed now.

## Criterion (verbatim from the authority)

The launch spec's publication rule as Round 9 reads it (RI-03, verbatim from §7.6.1): "**Publication only through records after the operator gate.**" The operator's Round-9 scope row (LEDGER GATE DECISIONS 2026-12-24T04:04:19Z) routes GAP-DX1's re-run to "a spend gate" and its execution rows; publication of its results is this gate.

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered.

1. Each draft publication record in the batch — its unit (`external`, `spend`, and any unit R9.7's rulings bind), its pinned inputs and their sha256, and any dated correction record GATE-G51 item 5(b) authorized — authorized or refused per record. One `external` draft per batch, minted by the drafting row named in the Readout line.
2. Each outcome published with its verbatim class and reason (REQ-LA-227's rule; RI-01): negative, inconclusive and refused outcomes included.
3. The internal and public overlay trees the drafts render (the GATE-G47 lesson: the public-profile tree sha256 recorded), and the landing rehearsal's result.
4. The `inputs.json` change lands only in R9.11 (RI-03 as read for Round 9); nothing else changes the input set.
5. A decline is recorded verbatim; R9.11 then takes `unused{publication_declined}` and CAP9.2 routes the unpublished records. If no draft exists (the re-run declined and R9.7 left no record to publish), this gate and R9.11 take `unused{no_publication_drafts}`.

## REQ coverage

- **Primary:** none at registration; ids the post-GATE-G51 amendment appends that name publication are owned here through the amendments record.

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). This decomposition is not that disposition.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (RI-14).

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 9 scope` and RI-01…RI-16 as read there. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10).

> Amended 2026-12-28: `Depends on` re-pointed from R9.10 to R9.7, because R9.10 is `unused{dx1_rerun_declined}` (GATE-G51 item 2 (d)). Under GATE-G52 item 5 ("R9.7 mints the publication drafts and the GATE-G54 readout, after the GAP-DX1 correction row", LEDGER GATE DECISIONS 2026-12-26T17:37:15Z), the drafting row named in the Readout line is R9.7 (manifest 411), which runs after R9.14 (410a) and R9.15 (410b). Item 1's batch holds: R9.15's dated post hoc correction record (`hh-gap-dx-correction/1`) with R9.14's pre-registration amendment and ADR; R9.7's drafts for the units its bindings change (the `p4c.*@2` baseline-name slot; the `cmp.detail.integrity@2` inputs); and any record the operator adds after R9.15's exposure check. Each is authorized or refused per record. Items 2–5 stand (planning record `docs/build/planning/2026-12-26_round9-insert-g51g52.md`).

> Amended 2026-12-28 (Phase-4 fold-back, review F-05 and F-14; planning record `docs/build/planning/2026-12-26_round9-insert-g51g52.md` § Phase-4 review dispositions): the thresholds are fixed by this insert's notes, not by R9.7. R9.7 appends only the per-record pins (paths and sha256) to the batch fixed here and adds no threshold. Item 1's batch also holds, as ruled at GATE DECISIONS 2026-12-28T16:04:12Z, the dated correction of each `affected_published` record R9.15 found, each authorized or refused per record, and the disclosed limit of each published record R9.15 could not examine. A committed build record is not publication (GATE DECISIONS 2026-12-28T16:10:50Z); publication is the site and reader docs through this gate and R9.11.

> Amended 2026-12-29 (H34 re-bind insert; planning record `docs/build/planning/2026-12-29_round9-insert-h34-rebind.md`; LEDGER GATE DECISIONS 2026-12-29T14:03:06Z, "Accept the list as found (Recommended)" and "Re-bind H34 to the corrected copy (Recommended)", operator verbatim): R9.15's exposure list is accepted as found. Item 1's batch now names, each authorized or refused per record: R9.15's GAP-DX1 g49 correction `docs/build/reports/2026-12-29-gap-dx1-g49-correction.json` (`a932943c…`) with the amendment record and ADR-0515; R9.16's (manifest 410c) dated addendum `docs/build/reports/<D2>-gap-dx1-g49-correction-addendum.json` (`hh-gap-dx-correction-addendum/1`), the post hoc GAP-DX1 result, labelled post hoc beside the frozen `inconclusive{unresolved_cell}`, which stays the result of record for Round 8; the smoke1 one-cell correction `docs/build/reports/smoke/2026-12-29-smoke1-correction.json` (`99fd0ba8…`), which joins the batch by this note as the operator's row directs; the DF-R9.15-1 disclosed limit for the Wc window (counted as published by pin), its text verbatim from the DEFERRALS row; and R9.7's drafts. R9.7 appends the per-record pins (the addendum's path and sha256 among them) and adds no threshold. Item 2 applies to the post hoc value as to every outcome: class and reasons verbatim. Items 3–5 stand.

> Amended 2026-12-30 (R9.7 seam (b) insert; planning record `docs/build/planning/2026-12-30_round9-insert-r97b.md`; LEDGER GATE DECISIONS 2026-12-29T23:52:11Z, "Yes, a scoped insert for a new row (Recommended)", operator verbatim): `Depends on` re-pointed from R9.7 to R9.18 (manifest 411b), which is now the drafting row the Readout line means. R9.18 mints the drafts, drafts the readout and appends the per-record pins here; R9.17 (411a) supplies the correction sentence. Items 1–5 and the batch stand, and no threshold is added. Item 3 needs the rehearsal's result before the signature, and the tool refuses a PENDING readout; R9.18 deliverable 4 plans a mode that reads this gate as PASSED inside the scratch clone only, with the readout saying so. That is not a signature, and the design is an open question for the insert's Phase-4 review. DF-R8.10-1 and REQ-LA-009 are deferred beyond Round 9 (same timestamp, "Stay PARTIAL, deferred past Round 9 (Recommended)"), so the `p4c.*@2` binding named in the first 2026-12-28 note is not in the batch.

> Amended 2026-12-30 (Phase-4 fold-back of the R9.7 seam (b) insert, review F-01, F-03 to F-10; planning record `docs/build/planning/2026-12-30_round9-insert-r97b.md` § Phase-4 review dispositions; LEDGER GATE DECISIONS 2026-12-30T01:24:26Z, operator verbatim): the review accepted the pre-gate rehearsal with a fixed mechanism, now R9.18 deliverable 5; it is not a signature. Items 1–5 stand and no threshold is added. For item 1, the readout quotes each public sentence that changes, old and new; it says that seven of HUMAN-H34's 70 "cleared" rulings sit on corrected slots; it states the HUMAN-H20 hash history as RC-15 does (`docs/build/reports/2026-12-30-launch-record-corrections.md`); and it asks two questions it does not answer: where the smoke1 correction and the Wc limit are stated, and the disposition of DF-R9.15-1 under this marker's DEFERRALS rule. For item 4, the landing's path list gains exactly three files ("Yes, all three (Recommended)"): `docs/status.md` (its generated `p2-fp` integrity block), and `docs/results/publication/README.md` and `CHECKLIST.md` (GATE-G54 entries only). The first-results write-up is not edited ("Leave the write-up as signed (Recommended)").

> Amended 2026-12-30 (R9.18, manifest 411b, deliverable 8; written 2026-12-30T06:00:54Z): the per-record pins of item 1's batch. No threshold is added, and nothing here is decided. **Drafts:** `docs/build/reports/round9/drafts/external-2026-12-30.json` (`408030c87fd62bb0cbdc04bba0b4c6c2320bb2106afa16ff281901b7b184396e`) and `docs/build/reports/round9/drafts/phase-2-2026-12-30.json` (`43bf8639a411d07ac92da635460f461e505cafa19950eca21ab34b0799500c28`). **Pinned in `external`:** `docs/build/reports/2026-12-29-gap-dx1-g49-correction.json` (`a932943c500ad5a4c10cabe32869d37068c6937d8001637fb9ce2a8f0c654eaa`), `docs/build/reports/2026-12-29-gap-dx1-g49-correction-addendum.json` (`d8d8fb257d68eacbb6d1a66acc1e264085236b8d18f84f501d6f510903fccc26`), `docs/build/reports/smoke/2026-12-29-smoke1-correction.json` (`99fd0ba886da50865cd9702746a8bf13761b6d76edf93774e1061846c5930869`) and `docs/build/reports/2026-12-28-gap-dx1-prereg-amendment.md` (`ffd094d77f3dbee604bb631339b639497e1e969bfda91cf5aecac4aefe93c1a0`). **Pinned in `phase-2`:** `docs/build/reports/2026-11-20-fp-w4x-flag-analysis.json` (`d8d9844123fa73729ab64b87a4ee636eb098f5844e1323095336729c56214509`) and `docs/build/reports/2026-11-19-fp-w4-flagged-review.json` (`d56c0d91c16cca6a98c307246598ff457e3f00ce9e06cbbe748de632e50d312e`). ADR-0515 is a dated read, not a pin: `585693c8e2dea910f2693a0663b40091d7fc294bd276c38e0668907f12ceac5f` on 2026-12-30. The DF-R9.15-1 limit is text in the `external` draft's reason and has no file of its own.
