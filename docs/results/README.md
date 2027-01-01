# Results — dated phase records

This page indexes the project's dated result records and the publication
records that put them on the results site. Read the summary first; the
tables below list every record, and nothing here is outside-verified.

## In plain words

- **Phase 1** replays the execution surface with an oracle participant. It
  shows the machinery runs and records; it says nothing about agent quality
  ([site page](https://stevevitali.github.io/HarnessHarness/phase-1/)).
- **Phase 2** compares three harnesses on one model. The pre-registered
  test separated none of them, which does not show that they perform
  alike ([site page](https://stevevitali.github.io/HarnessHarness/phase-2/)).
- **Phase 3** passed the request-level conformance gate, which is not
  parity evidence; verdict-level parity is unavailable
  ([site page](https://stevevitali.github.io/HarnessHarness/phase-3/)).
- **Phase 4** has no first-pass comparison. Its held-out confirmation,
  completed by an amended run labelled post-hoc, reads
  `not confirmed; interval includes 0`
  ([site page](https://stevevitali.github.io/HarnessHarness/phase-4/)).

The numbers behind these lines are on the site pages and in
[status](../status.md#current-state), quoted from the site's generated
sentences. The [first-results write-up](2026-12-16-first-results.md)
tells the whole story in one place, and
[reproducing the results](../reproduce-results.md) shows how to check
each number yourself. The comparison with the external Hugging Face board is on the
site's [external reference page](https://stevevitali.github.io/HarnessHarness/external/),
published from the external-reference record and the
[gap-analysis record of 2026-12-22](../build/reports/2026-12-22-gap-analysis.json),
which supersedes the
[2026-12-02 record](../build/reports/2026-12-02-gap-analysis.json); it is
descriptive; not causal, and the board's figures are an external reference
from a different serving setup, never a HarnessHarness measurement. The
same page shows the pre-registered network-access diagnostic (GAP-DX1)
from its frozen
[results record](../build/reports/2026-12-22-gap-dx1-g49-results-disclosed.json):
the result is
[`inconclusive{unresolved_cell}`](../glossary.md#g-inconclusive), so it
establishes no cause of the gap. That frozen result stays the result of
record. Beside it, the page shows a
[dated correction](../build/reports/2026-12-29-gap-dx1-g49-correction.json)
and its
[addendum](../build/reports/2026-12-29-gap-dx1-g49-correction-addendum.json),
labelled "post hoc correction, not confirmatory". Under the fixed
classifier and a re-bound review, the addendum reads the diagnostic as
`separated`, a post hoc result; before that review was re-bound, the
correction was refused and gave no result. The
recorded spend is on the site's
[spend page](https://stevevitali.github.io/HarnessHarness/spend/). Every
record is an internal record; not outside-verified, and none is
`live-executed`.

## Phase records

One row per phase record. Each record is an internal, dated artifact;
corrections land as dated addenda, never in-place rewrites.

<!-- history:begin -->
| Date | Phase | Record | Class |
|---|---|---|---|
| 2026-11-07 | 1 | [Execution-surface replay record — phase 1 (TB-core 0.1.1, $0 oracle)](phase1-execution-surface-replay.md) | recorded execution — internal record; not outside-verified <!-- cl:NR-03,NR-04 --> |
| 2026-11-26 | 4 (second pass) | [P4-C held-out confirmation packet](../build/reports/2026-11-26-fp-p4c-confirmation.json) — `hh-p4-c-confirmation/1`, outcome `inconclusive{unresolved_cell}` verbatim | recorded execution — internal record; not outside-verified <!-- cl:NR-05 --> |
| 2026-11-28 | 4 (completion) | [P4-C confirmation completion packet](../build/reports/2026-11-28-fp-p4c-confirmation-completion.json) — the amended fold, labelled post-hoc; outcome `not confirmed; interval includes 0`; the 2026-11-26 packet is unchanged | recorded execution — internal record; not outside-verified <!-- cl:NR-06 --> |
| 2026-12-22 | external | [GAP-DX1 network-access diagnostic results record](../build/reports/2026-12-22-gap-dx1-g49-results-disclosed.json) — `hh-gap-dx-results/1`, frozen, outcome `inconclusive{unresolved_cell}` verbatim; it establishes no cause of the gap | recorded execution — internal record; not outside-verified |
| 2026-12-29 | external | [GAP-DX1 correction](../build/reports/2026-12-29-gap-dx1-g49-correction.json) — `hh-gap-dx-correction/1` — and its [addendum](../build/reports/2026-12-29-gap-dx1-g49-correction-addendum.json) — `hh-gap-dx-correction-addendum/1` — labelled "post hoc correction, not confirmatory"; the correction alone was refused and gives no result, and the addendum reads `separated` post hoc; the 2026-12-22 outcome stays the result of record | dated correction — internal record; not outside-verified |
<!-- history:end -->

## Publication

`site-data/` is the generated `hh-site-data/1` layer (rebuild:
`python3 scripts/site/build.py --emit`; drift check `--check`).
`publication/` holds `hh-site-publication/1` records — the only path a
phase takes to the public profile (REQ-XF-128/129; schema and
operator checklist in [publication/README.md](publication/README.md)).

| Date | Phase | Publication record | Gate |
|---|---|---|---|
| 2026-11-09 | 1 | [phase-1-2026-11-09.json](publication/phase-1-2026-11-09.json) — the pinned phase-1 input set (`inputs_digest` `sha256:15f819883d372ebe…`) | [GATE-G22](../build/readouts/GATE-G22.md) PASSED <!-- cl:NR-03 --> |
| 2026-11-19 | 3 | [phase-3-2026-11-19.json](publication/phase-3-2026-11-19.json) — the pinned phase-3 input set (`inputs_digest` `sha256:1ecaf168ab5ca9ac…`); superseded by the flip record below | [GATE-G31](../build/readouts/GATE-G31.md) PASSED — publish <!-- cl:NR-18 --> |
| 2026-11-19 | 4 | [phase-4-2026-11-19.json](publication/phase-4-2026-11-19.json) — the pinned phase-4 input set (`inputs_digest` `sha256:937aa94c7b0012aa…`); superseded by the flip record below | [GATE-G31](../build/readouts/GATE-G31.md) PASSED — publish <!-- cl:NR-19 --> |
| 2026-11-19 | 3 | [phase-3-2026-11-19-flip.json](publication/phase-3-2026-11-19-flip.json) — supersedes the phase-3 base record; dataset `visibility: public` at pinned revision `a11591e9…` (`dataset_flip: done{human_h17:2026-11-19T04:23Z}`) | [HUMAN-H17](../build/readouts/HUMAN-H17.md) PASSED — flip executed <!-- cl:NR-20 --> |
| 2026-11-19 | 4 | [phase-4-2026-11-19-flip.json](publication/phase-4-2026-11-19-flip.json) — supersedes the phase-4 base record; dataset `visibility: public` at pinned revision `a11591e9…` (`dataset_flip: done{human_h17:2026-11-19T04:23Z}`) | [HUMAN-H17](../build/readouts/HUMAN-H17.md) PASSED — flip executed <!-- cl:NR-21 --> |
| 2026-11-19 | 2 | [phase-2-2026-11-19.json](publication/phase-2-2026-11-19.json) — the pinned phase-2 input set (`inputs_digest` `sha256:47b94e794783d917…`); superseded by the 2026-11-20 record below | GATE-G31 per [ADR-0453](../adr/ADR-0453-w4x-extension-unblock-rulings.md) ruling 3 — "Publish — same terms as G31" <!-- cl:NR-22 --> |
| 2026-11-20 | 2 | [phase-2-2026-11-20.json](publication/phase-2-2026-11-20.json) — the W4x re-pinned phase-2 input set (`inputs_digest` `sha256:47b94e794783d917…`); superseded by the flip record below | [GATE-G31](../build/readouts/GATE-G31.md) PASSED — publish <!-- cl:NR-23 --> |
| 2026-11-20 | 3 | [phase-3-2026-11-20.json](publication/phase-3-2026-11-20.json) — the W4x re-pinned phase-3 input set (`inputs_digest` `sha256:e0d68dc40a068cde…`); superseded by the flip record below | [GATE-G31](../build/readouts/GATE-G31.md) PASSED — publish <!-- cl:NR-24 --> |
| 2026-11-20 | 4 | [phase-4-2026-11-20.json](publication/phase-4-2026-11-20.json) — the W4x re-pinned phase-4 input set (`inputs_digest` `sha256:c62475cb8a1c18a4…`); superseded by the flip record below | [GATE-G31](../build/readouts/GATE-G31.md) PASSED — publish <!-- cl:NR-25 --> |
| 2026-11-20 | 2 | [phase-2-2026-11-20-flip.json](publication/phase-2-2026-11-20-flip.json) — supersedes the phase-2 base record; dataset `visibility: public` restored at pinned revision `a11591e9…` (HUMAN-H20 restore 18:26Z) | [GATE-G31](../build/readouts/GATE-G31.md) PASSED — publish <!-- cl:NR-26 --> |
| 2026-11-20 | 3 | [phase-3-2026-11-20-flip.json](publication/phase-3-2026-11-20-flip.json) — supersedes the phase-3 base record; dataset `visibility: public` restored at pinned revision `a11591e9…` (HUMAN-H20 restore 18:26Z) | [GATE-G31](../build/readouts/GATE-G31.md) PASSED — publish <!-- cl:NR-27 --> |
| 2026-11-20 | 4 | [phase-4-2026-11-20-flip.json](publication/phase-4-2026-11-20-flip.json) — supersedes the phase-4 base record; dataset `visibility: public` restored at pinned revision `a11591e9…` (HUMAN-H20 restore 18:26Z); superseded by the second-pass record below | [GATE-G31](../build/readouts/GATE-G31.md) PASSED — publish <!-- cl:NR-28 --> |
| 2026-11-26 | 4 (second pass) | [phase-4-2026-11-26.json](publication/phase-4-2026-11-26.json) — supersedes the phase-4 flip record; pins `{p4-fp, p4c-confirm}` (`inputs_digest` `sha256:966bf3c4ab5a3575…`) — the `hh-p4-c-confirmation/1` fold `ebaf0b17…` joins the phase-4 page | [GATE-G38](../build/readouts/GATE-G38.md) PASSED — publish <!-- cl:NR-05 --> |
| 2026-11-28 | 4 (completion) | [phase-4-2026-11-28.json](publication/phase-4-2026-11-28.json) — supersedes the 2026-11-26 record; the completion packet joins the phase-4 input set beside the unchanged 2026-11-26 packet; dataset re-pinned to revision `65d470e5…` (`inputs_digest` `sha256:2efcef0d9be98510…`) | [GATE-G39](../build/readouts/GATE-G39.md) PASSED <!-- cl:NR-06 --> |
| 2026-12-07 | 2 | [phase-2-2026-12-07.json](publication/phase-2-2026-12-07.json) — supersedes the phase-2 flip record; adds the pre-registration and the W4 and W4x outcome records and retires the pilot, quote and receipt-index inputs; dataset re-pinned to revision `8803d5ef…` (`inputs_digest` `sha256:4856b83c16fe71c9…`) | [GATE-G43](../build/readouts/GATE-G43.md) PASSED <!-- cl:NR-29 --> |
| 2026-12-07 | 3 | [phase-3-2026-12-07.json](publication/phase-3-2026-12-07.json) — supersedes the phase-3 flip record with the same inputs; dataset re-pinned to revision `8803d5ef…` (`inputs_digest` `sha256:6fa24e41fc23d609…`) | [GATE-G43](../build/readouts/GATE-G43.md) PASSED <!-- cl:NR-30 --> |
| 2026-12-07 | 4 | [phase-4-2026-12-07.json](publication/phase-4-2026-12-07.json) — supersedes the 2026-11-28 record; adds seven phase-4 records (level generation, P4-C pre-registration, exploration, selection, activation refold, completion authorization and the completion window); dataset re-pinned to revision `8803d5ef…` (`inputs_digest` `sha256:28fba78938e3b2a5…`) | [GATE-G43](../build/readouts/GATE-G43.md) PASSED <!-- cl:NR-31 --> |
| 2026-12-07 | external | [external-2026-12-07.json](publication/external-2026-12-07.json) — the first record of the external unit: the Hugging Face board reference, the gap extract and the gap analysis; dataset revision `8803d5ef…` (`inputs_digest` `sha256:345fcd086b34d32e…`) | [GATE-G43](../build/readouts/GATE-G43.md) PASSED |
| 2026-12-07 | spend | [spend-2026-12-07.json](publication/spend-2026-12-07.json) — the first record of the spend unit: the spend summary; dataset revision `8803d5ef…` (`inputs_digest` `sha256:9bd5e0abdc6723db…`) | [GATE-G43](../build/readouts/GATE-G43.md) PASSED |
| 2026-12-22 | external | [external-2026-12-22.json](publication/external-2026-12-22.json) — supersedes `external-2026-12-07.json`; dataset revision `e76a2a77…` (`inputs_digest` `sha256:094e0e67e0b122da…`) | [GATE-G47](../build/readouts/GATE-G47.md) PASSED |
| 2026-12-22 | spend | [spend-2026-12-22.json](publication/spend-2026-12-22.json) — supersedes `spend-2026-12-07.json`; dataset revision `e76a2a77…` (`inputs_digest` `sha256:799c81e02af52f06…`) | [GATE-G47](../build/readouts/GATE-G47.md) PASSED |
| 2026-12-30 | external | [external-2026-12-30.json](publication/external-2026-12-30.json) — supersedes `external-2026-12-22.json`; dataset revision `e76a2a77…` (`inputs_digest` `sha256:5f9ca87b8617de8b…`) | [GATE-G54](../build/readouts/GATE-G54.md) PASSED |
| 2026-12-30 | phase-2 | [phase-2-2026-12-30.json](publication/phase-2-2026-12-30.json) — supersedes `phase-2-2026-12-07.json`; dataset revision `e76a2a77…` (`inputs_digest` `sha256:c830b5bc84a15d6b…`) | [GATE-G54](../build/readouts/GATE-G54.md) PASSED |

The [results site](https://stevevitali.github.io/HarnessHarness/)
renders the pinned phase-1 to phase-4 pages (the phase-4 page with its
second pass, the completion window and the held-out confirmation), the
external reference page and the spend page; it is an internal record;
not outside-verified. The external and spend pages were first published
from the 2026-12-07 records. The spend page now comes from the 2026-12-22
record, which adds Round 8's spend. The external page comes from the
2026-12-30 record, which adds the post hoc correction beside the GAP-DX1
result, and the phase-2 page from the 2026-12-30 record, which adds the
records of how the flagged attempts were reviewed. The dataset
`SteveVitali/harnessharness-archive` is public. The 2026-12-07 phase-3
and phase-4 records pin revision `8803d5ef8b261931673f4dcb6ec2159ef4af6603`
(re-pinned from `a11591e9…` through `9a3feaaa…` and `65d470e5…`); the
2026-12-22 spend record and both 2026-12-30 records pin
`e76a2a77895b32fd154cd3c53b7e24506ff81bfc`, the dataset revision after the
GAP-DX1 egress logs were uploaded. All of them reference the
[dataset card](dataset/2026-12-07-dataset-card.md) of 2026-12-07. The
dataset holds sanitized derivatives only; transcripts link to it, with no
in-site viewer. Deployment follows only the operator's merge of the record to
`main` through `pages.yml`.

### Phase-4 completion — published under GATE-G39

The [phase-4-2026-11-28.json](publication/phase-4-2026-11-28.json)
record supersedes the GATE-G38 record below. The three trials the
original run could not grade were re-executed under GATE-G39, and the
[completion packet](../build/reports/2026-11-28-fp-p4c-confirmation-completion.json)
amends the fold; the 2026-11-26 packet stays unchanged. The archive
upload and the dataset re-pin that the GATE-G38 record deferred landed
in the same record. The section below is the GATE-G38 record as written.

<!-- history:begin -->
### Phase-4 second pass — published under GATE-G38

GATE-G38 PASSED `publish` (operator verbatims
`e2773490…` authorizing the publish and `aa273de7…` the packet-only
transcript surface): the record
[phase-4-2026-11-26.json](publication/phase-4-2026-11-26.json) pins
`{p4-fp, p4c-confirm}` and the `/phase-4/` page renders the
[confirmation packet](../build/reports/2026-11-26-fp-p4c-confirmation.json)'s
§8.8 two-statement claims verbatim:

<!-- quote:docs/build/reports/2026-11-26-fp-p4c-confirmation.json#/claims/statement_confirmatory:begin -->
> "Not confirmed on 37 held-out tasks: no selected member was
> confirmed different from the baseline at Holm α = .05 (family
> P4-C1). V1 — inconclusive{unresolved_cell}"
<!-- quote:end --> <!-- cl:CL-20 -->
<!-- quote:docs/build/reports/2026-11-26-fp-p4c-confirmation.json#/claims/statement_exploratory:begin -->
> "In exploration on 11 development tasks, the level(s) with the
> highest estimated contrast vs the baseline were V1 (+0.0455,
> reasoning effort · declared lane parameter, proxy pin). These
> estimates are descriptive, selected from the same data, and
> expected to be optimistic (expected optimism ≈ +.03 to +.10 by
> design simulation)."
<!-- quote:end --> <!-- cl:CL-21 -->

Outcome verbatim: `inconclusive{unresolved_cell}` — 367/370 slots
resolved (2 `verifier_unavailable{verifier_timeout}` +
1 `recorded{reward_absent}`, never imputed), V1 Δ̂
`refused{UnresolvedCell}`, descriptive cost fields baseline
10,398,498 / V1 6,239,536 µ$. The transcript surface stays
packet-only — the sanitized archive upload, fresh scans and a
dataset revision re-pin are deferred verbatim by the operator; the
`a11591e9…` dataset pin is carried untouched. <!-- cl:CL-22,CL-23 -->
<!-- history:end -->
