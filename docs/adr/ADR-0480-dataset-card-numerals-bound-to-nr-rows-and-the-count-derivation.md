# ADR-0480: The corrected dataset card's counts bind to NR rows; the claims register gains a `count` derivation; the marked card is uploaded by DS-5 (R8.22a)

- **Status:** Proposed — carries out the operator ruling "Bind numbers, DS-5 (Recommended)" (GATE DECISIONS 2026-12-07T20:28:05Z); the rest is agent-made engineering inside R8.22a's contract (run-time insert 369a). The upload act DS-5 is decided by its own per-act confirmation, and the re-minted drafts at GATE-G43.
- **Date:** 2026-12-07
- **Ticket:** R8.22a (manifest 369a)
- **Requirement ids:** REQ-LE-111, REQ-LE-116, REQ-LE-121 (owner R8.12) — contributions; REQ-LB-332, REQ-LB-333 (owner R8.21); REQ-LD-150; DF-R8.22-1.
- **Spec:** `docs/launch-spec.md` §6.2, §6.3, Appendix B (B.4); ADR-0477 decisions 5 and 6; ADR-0479
- **Rung (ADR-0024 obligation):** an explicit non-contract note — documentation tooling (Python, stdlib), the claims register and a public dataset card; no `hh-embed/1`, kernel or Rust contract change.

## Context

The corrected card (`docs/results/dataset/2026-12-07-dataset-card.md`, uploaded by DS-4 as the dataset's `README.md` at R3) states in paragraph 16 how many files the removal deleted and what R2 holds: 287, 75, 1,146, 244, 55, four 0s and 362. The claims trace reads every `docs/results/dataset/*-dataset-card.md` as a `dataset_card` surface and found each count bound to no claim, so `scripts/ci/test-check-claims-trace.sh` failed on PR #465. These are non-result facts (REQ-LE-111). Every count but 362 is a member of a committed record. 362 is the length of the DS-3 deletion receipt's file list, and no record holds it as a number.

## Decision

1. **Three NR rows.** All three are `never_headline` and pin their record's sha256.
   - **NR-07** reads the DS-0c scan the card cites, `2026-12-07-ruled-dataset-scan-18191dc1.json`, at `/tree/file_count` and at `/roles/census/<role>` for native_log, egress_log, raw_receipts, store_segment, transcript and atif.
   - **NR-08** reads the R0 census of the DS-0 scan `2026-12-04-dataset-scan-65d470e5.json`, whose path lists DS-3 executed, at `/roles/census/raw_receipts` and `/roles/census/store_segment`.
   - **NR-09** reads the DS-3 receipt `2026-12-07-launch-ds3-delete.json` at `/files`. The REQ-XH-105 ruling record cites this receipt as `executed_by`.
2. **A `count` derivation.** `register.py` admits `count`, and `trace.py` derives it as the length of the list at the pointer. Anything that is not a list derives no value, so it cannot resolve a numeral. NR-09 is its only use.
3. **One marker.** Paragraph 16 ends its last line with `<!-- cl:NR-07,NR-08,NR-09 -->` (ADR-0477 decision 6). No word of the card changes. A rendered card hides the comment, and the marker binds every count before it.
4. **DS-5.** The marked card differs from the R3 `README.md`, so it is uploaded by a new act DS-5, with DS-5R as its rollback, frozen in a dated append to the GATE-G42 readout like DS-4. The DS-4 confirmation does not cover it.
   - DS-0e then scans R4.
   - The five LP1 drafts are re-minted, because their card pin changes.
5. **Tests.** `test-check-claims-trace.sh` gains two legs: a card count off by one fails `recompute`, and the card without its marker fails `untraced`. The clean seed fails `recompute` when the `count` derivation is removed.

## Consequences

- The claims trace passes on the dataset card. The card's counts recompute from committed records, and a changed record turns them `unpinned`.
- Until DS-5, DS-0e and the re-mint land, the committed card is not R3's `README.md`. `mint-publication.py` and `test_mint.py` refuse on that, as designed (ADR-0478).
- A fourth dataset revision, R4, exists only to add an invisible comment. The 2026-12-07 card's text is unchanged from R3.

## Alternatives considered

- **Pinned exemption for the card in the claims trace.** Rejected by the ruling: it keeps public counts unbound and changes the checker.
- **Remove the counts from the card.** Rejected by the ruling ("change no word").
- **Accept red CI with a deferral.** Rejected by the ruling.

## Revisit trigger

Reopen when a later dataset card states counts that no committed record carries as a member or a list, or when the claims register gains a second aggregating derivation.
