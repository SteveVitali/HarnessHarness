# Round 8 — decomposition record (launch readiness)

- **Status:** decomposition draft — O4 author pass (`decompose-spec mode=extend` Phases 0–3 and 5). The Phase-4 fresh-context split review is a separate worker and is **pending**; GATE-G40 is pending. No row is landed, no gate pre-signed, nothing executed.
- **Written:** 2026-11-30T02:11:22Z (`date -u`).
- **Invocation (frozen hand-off §1):** `decompose-spec spec=docs/launch-spec.md build_name=launch mode=extend tickets_dir=docs/tickets tail=minimal req_id_pattern='REQ-L[A-H]-[0-9]+' dispatch_target='<fresh top-level Opus-class session, 1M context, headless>'`.
- **Skills:** `decompose-spec` (SKILL.md, episteme copy) and `build-memory` (the episteme copy is a symlink to the agent-skills checkout — one source; layout.md, templates/ticket.md, ticket-skeleton.md, GATE.md, HUMAN.md, tail/).

## Inputs (sha256 at decomposition)

| input | sha256 | note |
|---|---|---|
| `docs/launch-spec.md` | `326d89f3c24b6323a3a7bfe273768d9dc4320532aa6b5efc87e653b89bf10565` | canonical v1.0 (Q-L74); equals the hand-off's recorded digest |
| `docs/launch-decomposition-prompt.md` | `98376fe79180e4f502167fbd0836b01aa29744f1f06304e0ed2a34c938bedf01` | frozen hand-off |
| `docs/launch-research-ledger.md` | `cd5910fac3e660c0ac115f4a2b9a205d1806f81efb9df0216ccba134c6baee16` | frozen; §Q register |
| `docs/tickets/00_MANIFEST.md (before)` | `da746297c8fd36a8c0b7f49f5345aa27a5e95bac74667ea96a4ba6ef57afb364` | tail at row 344 |
| `docs/build/LEDGER.md (before)` | `6d4d0175aa9881632a7d68a6bcd881ab0d0f0b488dc6089ea1c8c3ced3fada73` | round 7, nextTicket DONE |
| `docs/build/BUILD_INDEX.md` | `182b01467e24693016cd375490121dc543a677cf5ef024f4f18f1775efa10219` | R7.10 landed (row 344) |
| `docs/tickets/DEFERRALS.md` | `7f1c3a6ac7945f4620b413007f760721a498ef201e1240643b4bc9c560a6fbc2` | `deferrals-open.sh` empty |
| `docs/build/tools/supplement_guard.py` | `735670a90935fe975fd482cbdfd780cd84bbdde0b51551f29716b237bcab4fad` | guard 1.1.0 (unchanged; R8.1 extends it) |

Repository baseline: `main` = `origin/main` = `844f199d`; program branch `claude/launch-spec` at `003c727d`; no open PRs; `bash scripts/deferrals-open.sh` printed nothing (zero open rows). Today's clock date is 2026-11-30 (UTC), so `<D>` = `2026-11-30` in every path.

## Partition (57 rows, 345–401)

Spec §7.1's units and §7.2.2's linear chain, unchanged: every row keeps its proposed sequence number, id, kind and `depends on` cell. Sizes are Q-L7's S/M/L; `REQ` counts the ids spec Appendix A assigns the row as primary owner; `verify` counts the verify legs it carries for other owners.

| # | id | kind | file | size | REQ | verify | depends on | gate |
|---|---|---|---|---|---|---|---|---|
| 345 | GATE-G40 | gate | `345_GATE-G40__bootstrap.md` | — | 16 | 0 | R7.10 | STOP |
| 346 | R8.1 | ticket | `346_R8.1__guard-l.md` | M | 9 | 0 | GATE-G40 | — |
| 347 | R8.2 | ticket | `347_R8.2__record-corrections.md` | M | 7 | 1 | R8.1 | — |
| 348 | R8.3 | ticket | `348_R8.3__secret-legal-hygiene.md` | M | 6 | 0 | R8.1 | — |
| 349 | R8.4 | ticket | `349_R8.4__cli-help-discovery.md` | L | 24 | 0 | R8.1 | — |
| 350 | R8.5 | ticket | `350_R8.5__release-tooling.md` | L | 20 | 0 | R8.4, R8.3 | — |
| 351 | R8.6 | ticket | `351_R8.6__relocation-machinery.md` | M | 9 | 0 | R8.1 | — |
| 352 | R8.7 | ticket | `352_R8.7__docs-move.md` | M | 26 | 0 | R8.6 | — |
| 353 | R8.8 | ticket | `353_R8.8__site-ci-hardening.md` | L | 17 | 0 | R8.2 | — |
| 354 | R8.9 | ticket | `354_R8.9__publication-units.md` | L | 16 | 0 | R8.8 | — |
| 355 | R8.10 | ticket | `355_R8.10__plain-language-1.md` | L | 34 | 0 | R8.8 | — |
| 356 | R8.11 | ticket | `356_R8.11__plain-language-2.md` | M | 17 | 0 | R8.10 | — |
| 357 | R8.12 | ticket | `357_R8.12__claims-trace.md` | M | 19 | 0 | R8.11 | — |
| 358 | R8.13 | ticket | `358_R8.13__chart-kit.md` | M | 16 | 0 | R8.8 | — |
| 359 | R8.14 | ticket | `359_R8.14__phase-pages.md` | L | 12 | 0 | R8.11, R8.13 | — |
| 360 | R8.15 | ticket | `360_R8.15__home-ia-meta.md` | L | 19 | 0 | R8.14, R8.3 | — |
| 361 | R8.16 | ticket | `361_R8.16__external-gap-records.md` | L | 34 | 0 | R8.2 | — |
| 362 | R8.17 | ticket | `362_R8.17__external-spend-renders.md` | L | 21 | 0 | R8.9, R8.14, R8.16 | — |
| 363 | R8.18 | ticket | `363_R8.18__review-run-1.md` | M | 2 | 0 | R8.15, R8.17 | — |
| 364 | GATE-G41 | gate | `364_GATE-G41__mock-review.md` | — | 1 | 0 | R8.18 | STOP |
| 365 | R8.19 | ticket | `365_R8.19__reader-docs-machinery.md` | L | 34 | 1 | R8.7, R8.12 | — |
| 366 | R8.20 | ticket | `366_R8.20__concepts-tutorial.md` | L | 12 | 0 | R8.19, R8.14, R8.11 | — |
| 367 | R8.21 | ticket | `367_R8.21__dataset-scan-card.md` | M | 10 | 0 | R8.3, R8.9 | — |
| 368 | GATE-G42 | gate | `368_GATE-G42__dataset-acts.md` | — | 1 | 0 | R8.21 | STOP |
| 369 | R8.22 | ticket | `369_R8.22__lp1-prep.md` | M | 3 | 4 | GATE-G42, GATE-G41, R8.16, R8.17, R8.20 | — |
| 370 | GATE-G43 | gate | `370_GATE-G43__lp1-publication.md` | — | 1 | 0 | R8.22 | STOP |
| 371 | R8.23 | ticket | `371_R8.23__lp1-landing.md` | S | 4 | 0 | GATE-G43 | — |
| 372 | R8.24 | ticket | `372_R8.24__readme-faq.md` | M | 16 | 0 | R8.23, R8.20 | — |
| 373 | R8.25 | ticket | `373_R8.25__changelog-gh-drafts.md` | M | 10 | 0 | R8.24, R8.5 | — |
| 374 | R8.26 | ticket | `374_R8.26__version-bump.md` | M | 5 | 3 | R8.25 | — |
| 375 | HUMAN-H22 | human | `375_HUMAN-H22__merge-checkpoint-1.md` | — | 1 | 0 | R8.26 | — |
| 376 | GATE-G44 | gate | `376_GATE-G44__external-acts.md` | — | 1 | 0 | HUMAN-H22 | STOP |
| 377 | R8.27 | ticket | `377_R8.27__execute-acts.md` | L | 19 | 18 | GATE-G44 | — |
| 378 | R8.28 | ticket | `378_R8.28__reproduce-writeup.md` | M | 3 | 0 | R8.27 | — |
| 379 | R8.29 | ticket | `379_R8.29__launch-kit.md` | L | 14 | 3 | R8.28 | — |
| 380 | R8.30 | ticket | `380_R8.30__launch-files-relocation.md` | S | 4 | 0 | R8.29 | — |
| 381 | R8.31 | ticket | `381_R8.31__closing-docs-refresh.md` | M | 4 | 0 | R8.30 | — |
| 382 | HUMAN-H23 | human | `382_HUMAN-H23__merge-checkpoint-2.md` | — | 0 | 0 | R8.31 | — |
| 383 | R8.32 | ticket | `383_R8.32__launch-acceptance.md` | M | 13 | 1 | HUMAN-H23 | — |
| 384 | HUMAN-H24 | human | `384_HUMAN-H24__pre-launch-acts.md` | — | 1 | 6 | R8.32 | — |
| 385 | GATE-G45 | gate | `385_GATE-G45__launch.md` | — | 5 | 0 | HUMAN-H24 | STOP |
| 386 | HUMAN-H25 | human | `386_HUMAN-H25__posts-triage.md` | — | 3 | 1 | GATE-G45 | — |
| 387 | R8.33 | ticket | `387_R8.33__day7-closeout.md` | S | 5 | 2 | HUMAN-H25 | — |
| 388 | R8.34 | ticket | `388_R8.34__dx1-machinery-1.md` | M | 5 | 0 | R8.33 | — |
| 389 | R8.35 | ticket | `389_R8.35__dx1-machinery-2.md` | M | 7 | 0 | R8.34 | — |
| 390 | HUMAN-H26 | human | `390_HUMAN-H26__dx1-accounts.md` | — | 0 | 0 | R8.35 | — |
| 391 | GATE-G46 | gate | `391_GATE-G46__dx1-spend.md` | — | 2 | 0 | HUMAN-H26 | STOP |
| 392 | R8.36 | skeleton | `392_R8.36__dx1-window.md` | M | 1 | 6 | GATE-G46 | — |
| 393 | HUMAN-H27 | human | `393_HUMAN-H27__dx1-integrity.md` | — | 0 | 0 | R8.36 | — |
| 394 | R8.37 | ticket | `394_R8.37__dx1-fold.md` | M | 2 | 2 | HUMAN-H27 | — |
| 395 | GATE-G47 | gate | `395_GATE-G47__lp2-publication.md` | — | 1 | 0 | R8.37 | STOP |
| 396 | R8.38 | ticket | `396_R8.38__lp2-landing.md` | S | 0 | 1 | GATE-G47 | — |
| 397 | HUMAN-H28 | human | `397_HUMAN-H28__dx1-reconcile.md` | — | 1 | 0 | R8.38 | — |
| 398 | CAP8.1 | capstone | `398_CAP8.1__gap-analysis.md` | M | 6 | 0 | HUMAN-H28 | — |
| 399 | CAP8.2 | capstone | `399_CAP8.2__closure.md` | M | 2 | 1 | CAP8.1 | — |
| 400 | GATE-G48 | gate | `400_GATE-G48__accept.md` | — | 1 | 0 | CAP8.2 | STOP |
| 401 | DOC8.1 | docs | `401_DOC8.1__docs.md` | S | 0 | 0 | GATE-G48 | — |

Totals: 57 rows = 41 implement-spec (37 tickets + 1 skeleton + 2 capstones + 1 docs) + 9 gates + 7 HUMAN rows; sizes S 5 · M 23 · L 13 (implement-spec rows incl. the skeleton); 522 ids over 52 owner rows (R8.38 and DOC8.1 own none, as §7.1 states).

## Deviations from spec §7 (with reasons)

- **Chain and sequence: none.** The 57 rows, their order, kinds, ids and proposed sequence numbers 345–401 are §7.2.2's; `400_GATE-G48__accept.md` is the spec's own filename. The guard and the stock validator parse the rows unchanged (grammar, backward `Depends on:` lines, contiguous minimal tail with an `accept` gate file).
- **Slugs** (not fixed by the spec) were chosen short and descriptive; aliases (LP1, LP2, DX1, LAUNCH, merge checkpoints) appear only in slugs and `Alias:` bullets, never as ids (C-11, §0.6).
- **Partition: none.** No unit was split or merged at authoring. Overflow risk is recorded per L row below with a pre-registered seam, for the Phase-4 reviewer to accept or act on (Q-L6).
- **Owner assignment: Appendix A verbatim**, including the 15 merged-with aliases owned at a row other than their target's owner (table below). This departs from the Round-6 register rule "an alias inherits its target's owner" because the ratified Appendix A says otherwise; the register records `target_primary` beside `primary`.
- **Per-id AC lines are derived mechanically** from each id's spec acceptance cell (hook, kind, layer and a ≤ 170-character method excerpt), with a short requirement label; the spec row governs (cite, don't copy). Unit-level ACs (guard route, CI mode, byte-equality, act order) are hand-authored from §7.1–§7.3.
- **Layer words:** contracts keep the spec's D/E/R/P layer letters (§0.5; the round-5 ladder) and state the BM-STATUS-01 reading once per contract (D, E → engineered/fixture-verified; R → recorded execution, never live-executed; P → public or human-completed by after-state read).
- **LEDGER registration:** `chainTip: main` and `buildBranchBase: main` (both resolve; equal = the pre-first-ticket case the guard accepts); the earlier `codex/harnessharness-evidence` base and the `main (post-round tail …)` tip text are replaced in place (values only, BM-LEDGER-08). `pinnedBaseSha` (`001490c1…`, an ancestor of `main`) and `buildWorktree` are unchanged — orchestrate-build SETUP decides both (the launch worktree vs the shared build worktree is an operator call). `harness: claude-code/opus-1m/headless` names Q-L7's class; each run ledger records the exact model id (BM-HARNESS-01).
- **Manifest:** `## Spec amendments applied` is not touched (Appendix F lines are written by their owning units at landing); the `req_id_pattern:` header line is unchanged (spec §7.4).

## Merged-with aliases owned away from their target

| alias | target | alias owner (discharges the alias hook) | target owner |
|---|---|---|---|
| REQ-LA-003 | REQ-LB-105 | R8.14 | R8.10 |
| REQ-LA-005 | REQ-LB-106 | R8.14 | R8.10 |
| REQ-LA-011 | REQ-LB-314 | R8.2 | R8.9 |
| REQ-LA-013 | REQ-LB-134 | R8.12 | R8.10 |
| REQ-LA-207 | REQ-LB-339 | R8.16 | R8.17 |
| REQ-LC-004 | REQ-LC-206 | R8.19 | R8.24 |
| REQ-LC-010 | REQ-LC-121 | R8.6 | R8.7 |
| REQ-LC-023 | REQ-LC-232 | R8.7 | R8.31 |
| REQ-LC-024 | REQ-LC-254 | R8.27 | R8.19 |
| REQ-LC-028 | REQ-LH-002 | R8.1 | GATE-G40 |
| REQ-LC-209 | REQ-LE-118 | R8.19 | R8.12 |
| REQ-LC-229 | REQ-LE-110 | R8.24 | R8.29 |
| REQ-LC-230 | REQ-LE-107 | R8.28 | R8.29 |
| REQ-LD-020 | REQ-LD-121 | R8.26 | R8.5 |
| REQ-LD-031 | REQ-LD-133 | R8.25 | R8.27 |

## Shared-decision ownership

A shared decision lands once, in the earliest row that needs it; later rows cite it and never redefine it (CC1, CC7, CC10).

| decision | owner | consumers |
|---|---|---|
| Round-8 guard legs, act-readout semantics, `unused{…}` disposition, GATE-G39 restatement, baseline amendments, AR-01 | R8.1 | every Round-8 gate/HUMAN row; R8.6; CAP8.1; CAP8.2 |
| Single Python codec `scripts/site/hhsite/records.py`; `hh-spend-summary/1` | R8.2 | R8.8, R8.9, R8.16, R8.17, R8.21, R8.22, R8.35, R8.37 |
| Benchmark-fixture registry (by sha256); per-member prescan outcome; terms record; AR-02 | R8.3 | R8.15, R8.21, R8.22, R8.32 |
| CLI help table, discovery order, spawn rule; AR-03 | R8.4 | R8.5, R8.24, R8.27 |
| Release tooling, `release.yml`, licence text; AR-04 | R8.5 | R8.25, R8.26, R8.27 |
| `hh-docs-relocation/1`, `relocation.py`, `Guard.path()` (guard 1.3.0); AR-05 | R8.6 | R8.7, R8.30, R8.31 |
| Units and text-span provenance helpers | R8.8 | R8.9, R8.10, R8.13, R8.14 |
| Publication units `external`/`spend`, token gate matching, overlay, `hh-site-deploy-verify/1`; AR-06 | R8.9 | R8.17, R8.22, R8.23, R8.27, R8.32, R8.38, CAP8.2 |
| `hh-site-sentences/1`, D-2 functions, D-9…D-13, lexicon lists, `docs_banned` decision; AR-07 | R8.10 | R8.11, R8.12, R8.14, R8.17, R8.19, R8.24, R8.29 |
| `scripts/glossary.json` (single glossary source) | R8.11 | R8.15, R8.20 |
| Claims register, tokenizer (in `scripts/claims/`), `hh-claims-trace/1` | R8.12 | R8.19, R8.25, R8.29, R8.32, HUMAN-H24, HUMAN-H25 |
| Chart kit `hhsite/charts/`, identity tokens | R8.13 | R8.14, R8.15, R8.17, R8.18, R8.20 |
| `hh-external-reference/1`, `hh-gap-analysis/1` | R8.16 | R8.17, R8.22, R8.37 |
| Screenshot review tool and record form | R8.18 | GATE-G41, R8.29 |
| `check-reader-docs.sh`, `docs/style.md`, `docs_banned` list (created) | R8.19 | R8.20, R8.24, R8.28, R8.29, R8.31, R8.32 |
| `hh-dataset-scan/1`; dataset card v2 | R8.21 | R8.22, R8.36 |
| `mint-publication.py`; draft-record form | R8.22 | R8.23, R8.37, R8.38 |
| Open-minus-answer-keys egress epoch; AR-08 | R8.34 | R8.35, R8.36 |
| `hh-gap-dx-prereg/1`, `hh-gap-dx-results/1`, estimators | R8.35 | GATE-G46, R8.36, R8.37 |

## Overflow judgments (L rows, Q-L7: L ≤ 3,000 changed source/test lines; focused context under ≈ 40 % of a 1M window)

Every L row fits the soft ceiling of the headless target on a context estimate (spec slice + named files + tests, well under 400k tokens). The line budget is the binding risk. Each row's seam is pre-registered here; a measured overflow stops at that seam for a scoped `decompose-spec` split (REQ-LH-032).

| row | owned ids | judgment | pre-registered seam |
|---|---|---|---|
| R8.4 | 24 | fits; tests dominate the line count | (a) help pre-dispatch + discovery + spawn | (b) `config explain`, `--version`, stderr summaries, docs edits, ADR |
| R8.5 | 20 | **at risk** — many independent scripts, each with a self-test, plus `release.yml` | (a) compat hash, metadata, licences, bump/changelog tools | (b) publish-order, publish-metadata, `release.yml`, MAINTAINING, ADR |
| R8.8 | 17 | fits | (a) CI hardening + S1/S2 | (b) S3/S4/S6/S7, units, text-span provenance |
| R8.9 | 16 | fits | (a) units + token matching + strict legs | (b) overlay, origins, deploy verifier, README/CHECKLIST, ADR |
| R8.10 | 34 | **highest risk** — 34 ids; goldens are excluded from the count, the template engine and lattice are not | (a) D-2/D-9…D-13 derivations, predicate language, lattice, lexicon lists | (b) `sentences.json` K1–K11, `sentences` leg, `test_sentences.py`, export, ADR — (a) owns the shared functions |
| R8.14 | 12 | fits | (a) phase-2 pages | (b) phase-3/4 pages + figure export |
| R8.15 | 19 | fits | (a) nav, home, reader pages, About | (b) metadata, OG image, `raster.py`, `meta` leg |
| R8.16 | 34 | **at risk** — 34 ids over three tools | (a) `hf_reference.py` + tamper fixtures | (b) `gap_extract.py` + `gap_analysis.py` — separate schemas, the weakest seam in the round |
| R8.17 | 21 | fits | (a) `/external/` | (b) per-task grid, method pipeline, `/spend/` |
| R8.19 | 34 | **at risk** — 34 ids; checker plus current-state docs | (a) `check-reader-docs.sh` + self-test + CI + `docs_banned` + `docs/style.md` | (b) status, results README, evidence cards, getting-started |
| R8.20 | 12 | fits; prose-heavy (reader docs count as changed lines) | (a) concepts, glossary, how-experiments-work | (b) tutorial + diagrams + exported figures |
| R8.27 | 19 | fits on lines; context dominated by act transcripts and 18 carried verify legs | (a) release acts VD-1…REL-3 + record | (b) GH and branch acts |
| R8.29 | 14 | fits | (a) launch kit | (b) clone timing + review run 2 |

## Tail = minimal (spec §7.9)

Three reasons, quoted from the spec's own record: the operator chose the minimal tail for Rounds 6 and 7 and the retained guard already parses a banner's `tail=minimal`; R8.32's acceptance run is a stronger whole-build check than `CAP.2`; the full tail's `REC.1`/`REC.3` roles are covered by the three merge checkpoints, the release record and CAP8.2's live reads and routing register. Mapping: CAP.1 → CAP8.1, CAP.3 (+ live reads) → CAP8.2, GATE-ACCEPT → GATE-G48, DOC → DOC8.1; contiguous and last (REQ-LH-036).

## Open items for the Phase-4 reviewer

1. **Alias ownership.** 15 merged-with aliases are owned away from their target (table above). Confirm the Appendix-A-verbatim reading, and that R8.1's alias legs must not import the Round-6 shared-owner rule.
2. **Dispatch driver vs the Q-L7 target.** The LEDGER now says `dispatchTarget: headless`; `docs/build/tools/dispatch_driver.py`'s preflight refuses anything but `subagent`. Either R8.1 records (by ADR) that the Round-8 boundary uses the guard route without the driver, or the driver gains a headless leg — an R8.1 decision to present at GATE-G40.
3. **`buildWorktree`.** Left as recorded (the shared build worktree); orchestrate-build SETUP decides it with the operator.
4. **Marker-owned ids.** 29 ids are owned by gates and 6 by HUMAN rows; their readouts discharge them and the markers carry anchors, not ACs. Check that each is literally a readout or operator obligation.
5. **Overflow.** R8.10, R8.16, R8.19 (34 ids each) and R8.5 are the at-risk rows; decide whether any should be pre-split now rather than at run time.
6. **Mechanical AC lines.** Sample-check that the method excerpts do not mislead where a cell carries a build/verify split or a superseded-by partial disposition (REQ-LA-017, REQ-LD-011).
7. **Verify legs on markers.** HUMAN-H24 carries six verify legs and HUMAN-H25 one; CAP8.1 must read them from readouts, not run ledgers.
8. **Guard posture after registration.** The three registration-dependent diagnostics vanish; the two unexplained stock-warning classes remain for R8.1's dated amendments; the route is `HOLD — gate GATE-G40 pending` (see Verification below). Confirm this matches spec §7.8.
9. **§7.1 REQ counts vs Appendix A.** Differences are exactly the O1-assigned REQ-LH ids (e.g. R8.30 "1" vs 4 = REQ-LC-119 + REQ-LH-020/038/039); no note id moved.
10. **Stock-validator warning carried:** `LEDGER nextTicket … is not the lowest chain row that has not landed ('GATE-G1' …)` is a pre-existing legacy warning (rows 1–106); it persists with `GATE-G40` and is in the guard's reviewed baseline class.

<a id="phase-4-review-record"></a>
## Phase-4 review record

**Pending — fresh-context review.** A separate worker re-reads the spec, this record, the coverage register and the contracts from disk and hunts for fragmented decisions, overflow, orphan seams, coverage/scope gaps, ordering and over-factoring. Its findings and dispositions are appended below with `date -u` and summarized in the manifest's `### Round 8 decomposition decisions`; the author does not self-review in its place.

## Verification at planning time

Run from the worktree root after writing, clock 2026-11-30 (UTC); outputs kept in the author's scratch, summarized here.

| check | before (baseline at `003c727d`) | after (this registration, uncommitted) |
|---|---|---|
| `bash "$AGENT_SKILLS_ROOT/skills/build-memory/scripts/check-build-memory.sh" .` | exit 0 · 0 violations · 72 warnings | exit 0 · 0 violations · 71 warnings — no new warning class; the `nextTicket` warning now names `GATE-G40` (same legacy class: GATE-G1 is the lowest unlanded legacy row); the five current-region PHASE LOG size warnings moved to the older-region count (Round 8 opened a new region) |
| `check-history.sh --staged` (temporary index; the real index untouched) | — | 0 violations · 0 warnings (3 record dates, 24 683 protected lines judged) |
| `bash scripts/check-bm-tools.sh` | OK | OK |
| `bash scripts/check-living-docs.sh` | OK (628 files) | OK (628 files) |
| `bash docs/build/tools/check-supplement-guard.sh` (stock checker) | FAIL · route `HOLD — gate GATE-G39 pending` · 5 errors: `dependency` (R7.10 header), `nextticket` (`DONE`), `chain-tip` (unresolvable text), 2 × `unexplained-diagnostic` | FAIL · route `HOLD — gate GATE-G40 pending — RETURN PASS` · 2 errors: `unexplained-diagnostic` × 2 (BUILD_INDEX duplicate seq `325a`; `p4-p4c-completion/run-root.tar.gz` > 5 MB) — the two R8.1 owes as dated baseline amendments (spec §7.8) |
| `python3 docs/build/tools/supplement_guard.py --no-checker` | — | PASS · route `HOLD — gate GATE-G40 pending — RETURN PASS` (57 active-round rows; the minimal tail found) |
| coverage + chain script (scratch) | — | 57 manifest rows ↔ 57 files; chain order equals spec §7.2.2; every `Depends on:` backward; Run lines on the 40 implement-spec rows only (skeleton and markers none); 522/522 ids owned once in the register and once in exactly one contract; every `acceptance_anchor` and verify anchor present |

The guard and its baselines were not changed (R8.1 owns that).

