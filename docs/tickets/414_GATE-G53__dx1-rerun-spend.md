<!--
  Round-9 contract — Round-8 routing-register cleanup + GAP-DX1 re-run (decompose-spec mode=extend, 2026-12-24).
  Authority: docs/build/LEDGER.md GATE DECISIONS 2026-12-24T04:04:19Z (two rows, operator verbatim).
  Partition + coverage: docs/build/planning/2026-12-24_round9-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES its sources (DEFERRALS rows, REQ-L ids, ADRs, spec §§); it does not copy a design.
  Executed contracts are frozen: amend by appending a dated note.
  Phase-4 fold-back 2026-12-24 (review docs/build/planning/2026-12-24_round9-review.md): sequence 416 → 414;
  F-08 (the GATE-G46/G49 shape: dataset acts, the project after the answer, a billing read, the quote rule),
  F-05 (numeric values from R9.8's quote), F-11, F-12, F-15.
-->

# GATE-G53 — GAP-DX1 re-run spend gate

- **Sequence:** 414 of 425 · **Phase:** Round 9 · **Kind:** gate
- **Alias:** re-run spend (GATE-G46/GATE-G49 shape)
- **base_branch:** current checkout
- **Depends on:** HUMAN-H35
- **Blocks:** the scoped insert that fleshes R9.9 and R9.10 together (and fixes HUMAN-H36's and HUMAN-H37's checklists)
- **Gate status:** PENDING — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G53.md` (drafted `Status: PENDING` by R9.8 from `docs/build/readouts/_TEMPLATE.md`, at R9.8's effort; recomputed and presented by the coordinator at xhigh; never pre-signed)
- **Spend:** the only Round-9 spend gate; its envelope is not set at registration
- **Effort:** xhigh for the coordinator's presentation (the readout draft runs inside R9.8 at high; F-15)

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

> **Skeleton thresholds.** The fields and rules below are fixed now. The numeric values are filled from R9.8's committed quote record by R9.8's readout draft, with a dated note on this marker before presentation and before any subject (the GATE-G49 revision-note precedent), never moved to fit a result.

## Criterion (verbatim from the authority)

The operator's Round-9 scope row (LEDGER GATE DECISIONS 2026-12-24T04:04:19Z), track 2's reading (verbatim): "a design note with operator decisions, a spec amendment and ADR, and a spend gate". The frozen protocol (launch spec §2.4.1, verbatim): "No completion window without a new operator authorization."

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered.

1. REQ-XH-004 readout fields: model authorization, compute authorization (separately), quote id, hard-cap formula.
2. The envelope, verbatim, from R9.8's committed quote record: model line (proxy root cap), compute line (quote ceiling and dead-man), reserve (not pre-authorized; usable only under a further operator authorization, never outcome-driven) and the total.
3. The committed pre-registration (amended or new, per GATE-G51 item 4) and its sha256, minted before any subject; the quote record and its sha256. **A quote that differs from the records the pre-registration pins is a pre-registration change** and is not presented under this gate.
4. The probe plan, the stop rules and the arm postures as amended by the post-GATE-G51 insert (or `n/a` where the scope has one arm); the freeze records each arm uses.
5. Credentials re-confirmed from HUMAN-H35 (`provided: yes/no`) and the current provider balance read at presentation; auto-reload disclosed.
6. **The project:** named in HUMAN-H35 (a fresh id or a restored GAP-DX1 project, as REQ-XB-212 permits); created or restored, billing-linked and given a scoped budget alert by the coordinator **only after the operator's answer to this item**, never before it, read back read-only, recorded `provided: yes/no` for billing and never with an account id.
7. **A read-only billing read at presentation:** the provider's usage and the compute billing of any GAP-DX1 project still billable; a posted figure that leaves less than the quoted ceiling stops the window for the operator before provisioning.
8. **Dataset acts:** each act the re-run needs (for example a DS-2-shaped upload of the sealed harvest) as a frozen act row with its own per-act confirmation (RI-11; the GATE-G46 DS-2 template), or "none". R9.10 runs only the acts this item confirms; a public Hugging Face write is never inferred.
9. **A decline** is recorded verbatim. R9.9 and HUMAN-H36 then take `unused{dx1_rerun_declined}`; R9.10 is fleshed by the insert that records the decline as a drafts-only row for R9.7's records if R9.7 left any (no fold), else takes `unused{dx1_rerun_declined}`, and GATE-G54 and R9.11 follow GATE-G51 item 2(d)'s rule; HUMAN-H37's billing items read `n/a{dx1_rerun_declined}` and its merge checkpoint stays; the coordinator deletes any project created or restored for this gate and records it; CAP9.2 routes the re-run as `not_run{operator_declined}`.

## REQ coverage

- **Primary:** none at registration; the re-run ids the post-GATE-G51 amendment appends that name the spend gate are owned here through the amendments record.

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). This decomposition is not that disposition.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (RI-14).

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 9 scope` and RI-01…RI-16 as read there. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10); the project act after the answer is the coordinator's, USD 0, and names the project on every call.

> Amended 2026-12-28: `unused{dx1_rerun_declined}` — GATE-G51 PASSED (LEDGER GATE DECISIONS 2026-12-24T18:27:58Z; item 2 "(d) No new window (Recommended)", operator verbatim, received 2026-12-24T18:27:21Z). No re-run window exists, so this row never runs. Its manifest gate cell carries the token (REQ-LH-012), which counts it as landed for routing; the body above is unchanged and is never implemented. In place of the re-run block, the offline rows R9.14 (manifest 410a: the fix, the pre-registration amendment and its ADR) and R9.15 (410b: the post hoc correction record and the exposure check) run before R9.7 (411), which mints the publication drafts and the GATE-G54 readout (GATE-G52 item 5; planning record `docs/build/planning/2026-12-26_round9-insert-g51g52.md`).

> Amended 2026-12-28: this gate authorizes no spend and is never presented; its readout fields above stay as registered. CAP9.2's spend item reads `n/a{dx1_rerun_declined}` for the re-run.
