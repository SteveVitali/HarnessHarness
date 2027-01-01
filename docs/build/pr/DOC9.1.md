# DOC9.1 — Round-9 docs refresh (manifest 425)

> **Public surface.** This PR changes reader docs. It merges only on the operator's own words for this PR (`mergePolicy: OPERATOR`).

- **The built site does not change.** Both profiles were built at the base `f784893e` and at `3d573f9e`: 100 files each, none added or removed. After the commit id is normalized, 0 files differ. The later commits change only words in docs the site does not read, and records.
- **The docs now match the publication records in force.** This closes DF-CAP9.1-2: five pages still described the records from before the Round-9 landing.
- **Status** says that Round 9 was accepted with 505 of 522 requirements satisfied, what it did, and that it ran no new diagnostic window. The number is bound to CAP9.2's closure record by a new claims-register row, NR-32.
- **GAP-DX1:** `inconclusive{unresolved_cell}` stays the result of record. The post hoc correction is stated only beside it, labelled post hoc.
- **ADR index:** the docs map says that an older ADR still marked `Proposed` is in force but was not individually accepted (GATE-G55 item 12).

**Live read:** main `abdbd97b` was served unchanged at 2026-12-31T22:18:04Z (100 files, 0 mismatches).

**For the operator to judge, not decided here:** the evidence behind REQ-LC-256 and its alias REQ-LC-019 now holds again. The sum of record stays 505 of 522.

Requirement ids owned: none. DF rows: DF-CAP9.1-2 closed, none opened. Contract: `docs/tickets/425_DOC9.1__docs.md`. Checks, the independent review and the gap table: `docs/build/runs/DOC9.1.md`.

## Every changed sentence, old and new

A path in brackets is a link target. Statements beyond the contract's list are marked in the run ledger.

### `docs/status.md`

1. **Old:** As of 2026-12-23, checked against commit `35c64a3d`, after Round 8 was accepted at GATE-G48 (`build/readouts/GATE-G48.md`). The Release and distribution row is from the v0.2.0 release record (2026-12-09) and a live read of 2026-12-23; the Results site row adds the deploy check of 2026-12-23.

   **New:** As of 2026-12-31, checked against commit `f784893e`, after Round 9 was accepted at GATE-G55 (`build/readouts/GATE-G55.md`). The Release and distribution row is from the v0.2.0 release record (2026-12-09) and a live read of 2026-12-31; the Results site row adds the deploy check of 2026-12-31.

2. **Old:** A live read on 2026-12-23 found v0.2.0 still the latest release.

   **New:** A live read on 2026-12-31 found v0.2.0 still the latest release.

3. **Old:** live reads of 2026-12-23 (`build/reports/round8/2026-12-23-cap8.2-live-reads.json`) (`LR-3`);

   **New:** live reads of 2026-12-31 (`build/reports/round9/2026-12-31-cap9.2-live-reads.json`) (`LR-3`);

4. **Old:** GAP-DX1 results record (`build/reports/2026-12-22-gap-dx1-g49-results-disclosed.json`) and GATE-G47 readout (`build/readouts/GATE-G47.md`); site pages:

   **New:** Beside that frozen result, which stays the result of record, a dated correction labelled "post hoc correction, not confirmatory" reads the diagnostic under a fixed classifier and a re-bound review as `separated`, a post hoc result; before that review was re-bound, the same correction was refused and gave no result. GAP-DX1 results record (`build/reports/2026-12-22-gap-dx1-g49-results-disclosed.json`) and GATE-G47 readout (`build/readouts/GATE-G47.md`); the post hoc correction (`build/reports/2026-12-29-gap-dx1-g49-correction.json`) and its addendum (`build/reports/2026-12-29-gap-dx1-g49-correction-addendum.json`) of 2026-12-29; site pages:

5. **Old:** The external and spend records of 2026-12-22 supersede those of 2026-12-07: the external reference page now shows the GAP-DX1 result, and the spend page includes Round 8. On 2026-12-23 each file of a local build of `main` at `c1f6aa8d` was found served unchanged.

   **New:** The phase-2 record of 2026-12-30 supersedes that of 2026-12-07, and the external record of 2026-12-30 that of 2026-12-22: the phase-2 page now says more about how the flagged attempts were reviewed, and the external reference page shows the post hoc correction beside the GAP-DX1 result. The spend record is still that of 2026-12-22, which includes Round 8. On 2026-12-31 each file of a local build of `main` at `abdbd97b` was found served unchanged.

6. **Old:** external-2026-12-22.json (`results/publication/external-2026-12-22.json`) and spend-2026-12-22.json (`results/publication/spend-2026-12-22.json`) (GATE-G47 readout (`build/readouts/GATE-G47.md`)); deploy check of 2026-12-23 (`build/reports/site/2026-12-23-deploy-verify-c1f6aa8d.json`) |

   **New:** phase-2-2026-12-30.json (`results/publication/phase-2-2026-12-30.json`) and external-2026-12-30.json (`results/publication/external-2026-12-30.json`) (GATE-G54 readout (`build/readouts/GATE-G54.md`)); spend-2026-12-22.json (`results/publication/spend-2026-12-22.json`) (GATE-G47 readout (`build/readouts/GATE-G47.md`)); deploy check of 2026-12-31 (`build/reports/site/2026-12-31-deploy-verify-abdbd97b.json`) |

7. **Old:** The phase-2 to phase-4 records pin revision `8803d5ef…`; the external and spend records of 2026-12-22 pin `e76a2a77…`, the dataset revision after the GAP-DX1 egress logs were uploaded.

   **New:** The phase-3 and phase-4 records of 2026-12-07 pin revision `8803d5ef…`. The spend record of 2026-12-22 and the phase-2 and external records of 2026-12-30 pin `e76a2a77…`, the dataset revision after the GAP-DX1 egress logs were uploaded.

8. **Old:** `phase-4-2026-12-07.json` and `external-2026-12-22.json` `dataset` |

   **New:** `phase-4-2026-12-07.json`, `phase-2-2026-12-30.json` and `external-2026-12-30.json` `dataset` |

9. **Old:** (nothing)

   **New:** Round 9 has no billed act on record, so the rollup did not change; no billing export was read for it.

10. **Old:** spend-2026-12-22.json (`results/publication/spend-2026-12-22.json`) |

   **New:** spend-2026-12-22.json (`results/publication/spend-2026-12-22.json`); Round-9 spend table (`build/reports/round9/SPEND_TABLE.md`) |

11. **Old:** Round 8, the launch-readiness round, was accepted at GATE-G48 on 2026-12-23.

   **New:** Round 9 was accepted at GATE-G55 on 2026-12-31, with 505 of 522 launch-readiness requirements satisfied . It finished work that Round 8 had left open on the site, in the docs and in the checkers, fixed the classifier behind the GAP-DX1 result, and published that result's post hoc correction. It ran no new diagnostic window: the operator declined one. The requirements that are not satisfied are waived or only partly met, and each has an owner and a trigger.

12. **Old:** the operator declined the launch posts (HUMAN-H25), and ADR-0504 waives the Round-8 requirements that depended on them. `bash scripts/deferrals-open.sh` lists the open rows; each has an owner and a trigger, and most are assigned to one later block of work (Round 9) that has not started.

   **New:** the operator declined the launch posts (HUMAN-H25), and ADR-0504 waives the requirements that depended on them. `bash scripts/deferrals-open.sh` lists the open rows; each has an owner and a trigger.

13. **Old:** GATE-G48 readout (`build/readouts/GATE-G48.md`);

   **New:** GATE-G55 readout (`build/readouts/GATE-G55.md`); Round-9 closure (`build/reports/round9/CAPSTONE_CLOSURE.md`) and routing register (`build/reports/round9/ROUTING_REGISTER.md`); GATE-G51 readout (`build/readouts/GATE-G51.md`) (no new window);

14. **Old:** Round-8 routing register (`build/reports/round8/ROUTING_REGISTER.md`);

   **New:** (removed)

15. **Old:** routing register (`build/reports/round6/LATER_PASS_ROUTING.md`);

   **New:** Round-6 later-pass routing (`build/reports/round6/LATER_PASS_ROUTING.md`);


### `docs/evidence.md`

16. **Old:** the External reference page also shows the network-access diagnostic (GAP-DX1).

   **New:** the External reference page also shows the network-access diagnostic (GAP-DX1) and, beside its frozen result, a dated correction labelled post hoc.

17. **Old:** - **Evidence:** the committed `hh-site-publication/1` records (`results/publication/`) — phase-1 pinned by phase-1-2026-11-09.json (`results/publication/phase-1-2026-11-09.json`) (`inputs_digest` `sha256:15f819883d372ebe…`, GATE-G22 (`build/readouts/GATE-G22.md`)); phases 2–4 by the heads phase-2-2026-12-07.json (`results/publication/phase-2-2026-12-07.json`), phase-3-2026-12-07.json (`results/publication/phase-3-2026-12-07.json`) and phase-4-2026-12-07.json (`results/publication/phase-4-2026-12-07.json`) (GATE-G43 (`build/readouts/GATE-G43.md`)), which supersede the GATE-G31 flip records and, for phase 4, the completion-window record phase-4-2026-11-28.json (`results/publication/phase-4-2026-11-28.json`) (GATE-G39 (`build/readouts/GATE-G39.md`)) and the second-pass record phase-4-2026-11-26.json (`results/publication/phase-4-2026-11-26.json`) (GATE-G38 (`build/readouts/GATE-G38.md`)); the external and spend units by the heads external-2026-12-22.json (`results/publication/external-2026-12-22.json`) and spend-2026-12-22.json (`results/publication/spend-2026-12-22.json`) (GATE-G47 (`build/readouts/GATE-G47.md`)), which supersede the first records of 2026-12-07 (GATE-G43 (`build/readouts/GATE-G43.md`)). The phase-2 to phase-4 records carry `dataset.visibility: public` at pinned revision `8803d5ef…` (earlier pins `a11591e9…`, `9a3feaaa…` and `65d470e5…`), and the external and spend records at `e76a2a77…`, the dataset revision after the GAP-DX1 egress logs were uploaded;

   **New:** - **Evidence:** the committed `hh-site-publication/1` records (`results/publication/`) — phase-1 pinned by phase-1-2026-11-09.json (`results/publication/phase-1-2026-11-09.json`) (`inputs_digest` `sha256:15f819883d372ebe…`, GATE-G22 (`build/readouts/GATE-G22.md`)); phase 2 by the head phase-2-2026-12-30.json (`results/publication/phase-2-2026-12-30.json`) (GATE-G54 (`build/readouts/GATE-G54.md`)), which supersedes the 2026-12-07 record; phases 3 and 4 by the heads phase-3-2026-12-07.json (`results/publication/phase-3-2026-12-07.json`) and phase-4-2026-12-07.json (`results/publication/phase-4-2026-12-07.json`) (GATE-G43 (`build/readouts/GATE-G43.md`)), which supersede the GATE-G31 flip records and, for phase 4, the completion-window record phase-4-2026-11-28.json (`results/publication/phase-4-2026-11-28.json`) (GATE-G39 (`build/readouts/GATE-G39.md`)) and the second-pass record phase-4-2026-11-26.json (`results/publication/phase-4-2026-11-26.json`) (GATE-G38 (`build/readouts/GATE-G38.md`)); the external unit by the head external-2026-12-30.json (`results/publication/external-2026-12-30.json`) (GATE-G54 (`build/readouts/GATE-G54.md`)) and the spend unit by the head spend-2026-12-22.json (`results/publication/spend-2026-12-22.json`) (GATE-G47 (`build/readouts/GATE-G47.md`)), which supersede their earlier records. The phase-3 and phase-4 records carry `dataset.visibility: public` at pinned revision `8803d5ef…` (earlier pins `a11591e9…`, `9a3feaaa…` and `65d470e5…`), and the phase-2, external and spend records at `e76a2a77…`, the dataset revision after the GAP-DX1 egress logs were uploaded;

18. **Old:** `check-site.sh` (every profile and `--head`) verifies the rendered claims and provenance, and the deploy check of 2026-12-23 (`build/reports/site/2026-12-23-deploy-verify-c1f6aa8d.json`) found each file of a local build of `main` at `c1f6aa8d` served unchanged.

   **New:** `check-site.sh` (every profile and `--head`) verifies the rendered claims and provenance, and the deploy check of 2026-12-31 (`build/reports/site/2026-12-31-deploy-verify-abdbd97b.json`) found each file of a local build of `main` at `abdbd97b` served unchanged.


### `docs/results/README.md`

19. **Old:** (nothing)

   **New:** That frozen result stays the result of record. Beside it, the page shows a dated correction (`../build/reports/2026-12-29-gap-dx1-g49-correction.json`) and its addendum (`../build/reports/2026-12-29-gap-dx1-g49-correction-addendum.json`), labelled "post hoc correction, not confirmatory". Under the fixed classifier and a re-bound review, the addendum reads the diagnostic as `separated`, a post hoc result; before that review was re-bound, the correction was refused and gave no result.

20. **Old:** (nothing)

   **New:** | 2026-12-29 external GAP-DX1 correction (`../build/reports/2026-12-29-gap-dx1-g49-correction.json`) — `hh-gap-dx-correction/1` — and its addendum (`../build/reports/2026-12-29-gap-dx1-g49-correction-addendum.json`) — `hh-gap-dx-correction-addendum/1` — labelled "post hoc correction, not confirmatory"; the correction alone was refused and gives no result, and the addendum reads `separated` post hoc; the 2026-12-22 outcome stays the result of record dated correction — internal record; not outside-verified |

21. **Old:** The external and spend pages were first published from the 2026-12-07 records and now come from the 2026-12-22 records, which add the GAP-DX1 result and Round 8's spend.

   **New:** The external and spend pages were first published from the 2026-12-07 records. The spend page now comes from the 2026-12-22 record, which adds Round 8's spend. The external page comes from the 2026-12-30 record, which adds the post hoc correction beside the GAP-DX1 result, and the phase-2 page from the 2026-12-30 record, which adds the records of how the flagged attempts were reviewed.

22. **Old:** The 2026-12-07 phase records pin revision `8803d5ef8b261931673f4dcb6ec2159ef4af6603` (re-pinned from `a11591e9…` through `9a3feaaa…` and `65d470e5…`); the 2026-12-22 external and spend records pin `e76a2a77895b32fd154cd3c53b7e24506ff81bfc`, the dataset revision after the GAP-DX1 egress logs were uploaded. Both reference the dataset card (`dataset/2026-12-07-dataset-card.md`) of 2026-12-07.

   **New:** The 2026-12-07 phase-3 and phase-4 records pin revision `8803d5ef8b261931673f4dcb6ec2159ef4af6603` (re-pinned from `a11591e9…` through `9a3feaaa…` and `65d470e5…`); the 2026-12-22 spend record and both 2026-12-30 records pin `e76a2a77895b32fd154cd3c53b7e24506ff81bfc`, the dataset revision after the GAP-DX1 egress logs were uploaded. All of them reference the dataset card (`dataset/2026-12-07-dataset-card.md`) of 2026-12-07.


### `docs/reproduce-results.md`

23. **Old:** the run record (`build/reports/2026-12-09-r8.28-reproduce-run.md`) holds every command, its output and its timestamps.*

   **New:** the run record (`build/reports/2026-12-09-r8.28-reproduce-run.md`) holds every command, its output and its timestamps. The publication-record check and the dataset check now read the phase-2 record of 2026-12-30; their commands were last executed on 2026-12-31, at commit `f784893e`, in a working checkout (run record (`build/runs/DOC9.1.md#reproduce-steps`)).*

24. **Old:** `rec = json.load(open("docs/results/publication/phase-2-2026-12-07.json"))`

   **New:** `rec = json.load(open("docs/results/publication/phase-2-2026-12-30.json"))`

25. **Old:** `pub = json.load(open("docs/results/publication/phase-2-2026-12-07.json"))`

   **New:** `pub = json.load(open("docs/results/publication/phase-2-2026-12-30.json"))`

26. **Old:** `curl -sSL "https://huggingface.co/datasets/SteveVitali/harnessharness-archive/resolve/8803d5ef8b261931673f4dcb6ec2159ef4af6603/p4c/2026-11-26-fp-p4c-confirmation.json" | shasum -a 256`

   **New:** `curl -sSL "https://huggingface.co/datasets/SteveVitali/harnessharness-archive/resolve/e76a2a77895b32fd154cd3c53b7e24506ff81bfc/p4c/2026-11-26-fp-p4c-confirmation.json" | shasum -a 256`


### `docs/faq.md`

27. **Old:** The gap analysis of 2026-12-22 (`build/reports/2026-12-22-gap-analysis.json`) measures that difference and lists candidate causes in its own order — descriptive; not causal:

   **New:** The gap analysis of 2026-12-22 (`build/reports/2026-12-22-gap-analysis.json`) lists candidate causes in its own order — descriptive; not causal:

28. **Old:** The network diagnostic (GAP-DX1), pre-registered to test the first, compares restricted and wider network access. It was `inconclusive{unresolved_cell}` (`glossary.md#g-inconclusive`) and establishes no cause: no restricted-network trial of one task could be graded, so its pre-registered rule refuses the comparison (frozen record (`build/reports/2026-12-22-gap-dx1-g49-results-disclosed.json`)). The external reference page (`https://stevevitali.github.io/HarnessHarness/external/`) shows each cause's evidence class.

   **New:** The pre-registered network diagnostic (GAP-DX1) compares restricted and wider network access. Its result of record (`build/reports/2026-12-22-gap-dx1-g49-results-disclosed.json`) is `inconclusive{unresolved_cell}` (`glossary.md#g-inconclusive`), because no restricted-network trial of one task was graded; it establishes no cause. A dated post hoc correction (`build/reports/2026-12-29-gap-dx1-g49-correction-addendum.json`), not confirmatory, reads `separated`. The external reference page (`https://stevevitali.github.io/HarnessHarness/external/`) shows both, and each cause's evidence class.


### `docs/README.md`

29. **Old:** ADR index (`adr/README.md`) |

   **New:** ADR index (`adr/README.md`). An older ADR, up to ADR-0503, whose status there still begins with `Proposed` is in force; it was not individually accepted (GATE-G55 (`build/readouts/GATE-G55.md`)) |

30. **Old:** Round-8 partition (`build/planning/2026-11-30_round8-decomposition.md`) and REQ-L ownership register (`build/planning/2026-11-30_round8-coverage.md`).

   **New:** Round-8 partition (`build/planning/2026-11-30_round8-decomposition.md`) and REQ-L ownership register (`build/planning/2026-11-30_round8-coverage.md`); Round-9 partition (`build/planning/2026-12-24_round9-decomposition.md`) and coverage register (`build/planning/2026-12-24_round9-coverage.md`).

31. **Old:** Operator publication-gate checklist (GATE-G22, GATE-G31, GATE-G38, GATE-G43 and GATE-G47;

   **New:** Operator publication-gate checklist (GATE-G22, GATE-G31, GATE-G38, GATE-G43, GATE-G47 and GATE-G54;


### `docs/AGENTS.md`

32. **Old:** The supplemental guard (1.3.0) and the coverage checkers resolve historical register paths through the map, so registers keep their logical paths.

   **New:** The supplemental guard (1.3.0 and later) and the coverage checkers resolve historical register paths through the map, so registers keep their logical paths.

33. **Old:** (nothing)

   **New:** One block is frozen instead: `p2-fp` in the dated first-results write-up keeps its signed text (ADR-0519), so never regenerate or reword it.


### `AGENTS.md`

34. **Old:** - Round-9 entry points: Round 8 was accepted at GATE-G48. Its readout's operator rulings (docs/build/readouts/GATE-G48.md (`docs/build/readouts/GATE-G48.md`)) record the Round-9 route (a direct scoped `decompose-spec mode=extend`) and supersede, where they differ, CAP8.2's routing register docs/build/reports/round8/ROUTING_REGISTER.md (`docs/build/reports/round8/ROUTING_REGISTER.md`), which gives every unsatisfied id an owner and a trigger (a routed id is routed, never satisfied).

   **New:** - Entry points for later work: Round 9 was accepted at GATE-G55. Its readout's operator decisions (docs/build/readouts/GATE-G55.md (`docs/build/readouts/GATE-G55.md`)) disposition every row then open and supersede, where they differ, CAP9.2's routing register docs/build/reports/round9/ROUTING_REGISTER.md (`docs/build/reports/round9/ROUTING_REGISTER.md`), which gives every unsatisfied id an owner and a trigger (a routed id is routed, never satisfied).

35. **Old:** Tools resolve historical register paths through the append-only map `docs/program/relocations.jsonl` (`docs/build/tools/relocation.py`; guard 1.3.0), so registers keep their logical paths.

   **New:** Tools resolve historical register paths through the append-only map `docs/program/relocations.jsonl` (`docs/build/tools/relocation.py`; guard 1.3.0 and later), so registers keep their logical paths.

36. **Old:** (nothing)

   **New:** Tools read a readout's `Status:` and the GATE DECISIONS rows through `docs/build/tools/gate_status.py`; do not write a second reader (ADR-0512).

### `scripts/claims/register.json`

Row NR-32 added (category, record, hash and two pointers); no other row changed.

## Outside the docs

`scripts/ci/landing-state.py` and `scripts/ci/test-check-reader-docs.sh` (test helper and battery, not public surface). The first CI run failed because the helper removed the newest publication records from its test tree while the status page now links them. The helper now points such links to the superseded record. The battery fails without the fix.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
