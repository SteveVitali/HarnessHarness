# CAP8.1 — Round-8 Capstone Gap Analysis

Ticket: `398_CAP8.1__gap-analysis.md` (manifest row 398) · Branch: `claude/harnessharness-cap8`, worked from `e5941108` and rebased onto the coordinator's ledger-only commits `c46a6ce2` (pause) and `480d8ac2` (resume) · Analysis date: 2026-12-23 · Records: `docs/build/reports/round8/COVERAGE_MATRIX.csv` (522 rows), `docs/build/reports/2026-12-23-cap8.1-gap-hunt.json` (machine packet), `docs/build/reports/round8/2026-12-23-cap8.1-reconciliation.json` (checker reconciliation) · Hunter: `docs/build/tools/cap6_gap_hunt.py --round 8` (records-in, read-only; generalised from CAP6.1's, CC1, split review SR-20). Append-only: a later change is a dated addendum at the end.

## 0. Method and ordering declaration

**Verdicts were recorded before any Round-8 run ledger was read.** The order was:

1. **Hunter draft (records-in).** `cap6_gap_hunt.py` was generalised in place to a Round-8 profile (§ 9) and run over committed records only: the REQ-L register `docs/build/planning/2026-11-30_round8-coverage.json`, `BUILD_INDEX.md`, `LEDGER.md`, `deferrals-open.sh`, readouts, reports, publication records, sidecars, the decomposition record's shared-decision table, landed tests (`git grep`) and git history. Its draft: 501 MET, 21 PARTIAL. It reads `docs/build/runs/*` and `docs/build/pr/*` only for existence.
2. **Eleven fresh-context read-only checkers** (operator-adopted fan-out, GATE DECISIONS 2026-12-23T17:42:07Z): LA, LB1 (LB-001…199), LB2a (LB-200…299), LB2b (LB-300…399), LC1 (LC-001…199), LC2 (LC-200…299), LD, LE, LH (less CAP8.1's six), RI (RI-01…RI-16 and CAP8.1's own ids) and SEAM. Each got only its id list, the BM-VERDICT-01 rules with each id's required layer, the binding context (HUMAN-H25 DECLINED → `not_run{operator_declined}`; GAP-DX1 frozen `inconclusive{unresolved_cell}`; REQ-LH-015 on HUMAN-H28's readout, CAP8.2's citation owed; R8.36's legs read R8.36b's too) and pointers to records. Each was barred from `docs/build/runs/`, `docs/build/pr/` and the writer's outputs. The register has no LF or LG section; the six families are LA, LB, LC, LD, LE, LH.
3. **Writer reconciliation.** The writer alone wrote files. Every checker verdict that differed from the draft, and every finding a checker reported, was re-read in the record before it was accepted (§ 3). The reconciled verdicts were recorded (stage 1, sha256 `7a27e5c3…`, 2026-12-23T19:07:43Z) before any run ledger was opened.
4. **Stage 2 (run ledgers).** Only then were the 56 Round-8 run ledgers read, for REQ-LH-028's per-ticket clause alone (§ 6).

Two process notes, disclosed: checker LB1 ran `check-claims-trace.sh` once without `--out`, which wrote `docs/build/reports/launch/2026-12-23-claims-trace-e5941108.json` into the tree; it deleted the file at once and re-ran into scratch, and the file was never committed. Checker LD's broad `git grep` for a test name printed three lines from `docs/build/runs/R8.5.md` and `docs/build/pr/R8.5.md`; it used none of them. The operator paused the build during reconciliation (LEDGER `c46a6ce2`) and resumed it (`480d8ac2`); no checker result was acted on during the pause.

Vocabulary: BM-VERDICT-01. Layers: BM-STATUS-01, read per contract 398 / spec §0.5: D and E → `engineered` (or fixture-verified); R → recorded execution, never live-executed; P → `public` or `human-completed` by an after-state read. A scoped operator acceptance never raises a verdict. A merged-with alias is never better than its target (checked mechanically: 0 aliases better than their target).

## 1. Verdict roll-up

| verdict | rows |
|---|---|
| MET | 479 |
| MET-DIFFERENTLY | 2 |
| MET-ENGINEERED | 10 |
| WAIVED | 2 |
| PARTIAL | 27 |
| AT-RISK-INTEGRATION | 1 |
| MISSING | 1 |

**Engineering closed** (MET + MET-DIFFERENTLY + MET-ENGINEERED): **491/522**. **Requirement satisfied** (MET + MET-DIFFERENTLY): **481/522**. MET-ENGINEERED is never counted as MET; WAIVED is neither.

| family | MET | MET-DIFFERENTLY | MET-ENGINEERED | WAIVED | PARTIAL | AT-RISK-INTEGRATION | MISSING | total |
|---|---|---|---|---|---|---|---|---|
| LA | 60 | 0 | 0 | 0 | 4 | 0 | 0 | 64 |
| LB | 151 | 0 | 0 | 0 | 6 | 1 | 0 | 158 |
| LC | 104 | 0 | 1 | 0 | 6 | 0 | 0 | 111 |
| LD | 75 | 0 | 0 | 0 | 0 | 0 | 0 | 75 |
| LE | 49 | 1 | 8 | 1 | 7 | 0 | 0 | 66 |
| LH | 40 | 1 | 1 | 1 | 4 | 0 | 1 | 48 |

Register integrity (NC-11): 522 candidates = 446 adopted + 76 merged-with; every `appendix_a_row` is verbatim in the spec. Every owner landed (48), declined (HUMAN-H25), is this row (CAP8.1) or is a later chain row (CAP8.2, GATE-G48) (NC-2). Every landed ticket owner has run and PR anchors; every PASSED gate has a GATE DECISIONS row (NC-2b, NC-2c).

## 2. Every id that is not MET, and its one live home

| verdict | ids | home | why |
|---|---|---|---|
| PARTIAL | REQ-LA-009 | DF-R8.10-1 | baseline-name template and claims check not built; exit row R8.23 landed without it |
| PARTIAL | REQ-LA-014 | DF-R8.10-2 | integrity-sentence counts not a site input; exit row R8.23 landed without it |
| PARTIAL | REQ-LA-206 | DF-R8.16-1 | P4-C network share and residual unavailable for 220 of 370 r5c slots |
| PARTIAL | REQ-LA-215, REQ-LB-223, REQ-LB-224 | DF-CAP8.1-2 | site not updated after the external pin: no HF sub-rows on chart (a), a stale "not pinned" absence line, the operator-archive disclosure not rendered |
| PARTIAL | REQ-LB-207 | DF-R8.15-2 | home card 1 shows no HF markers although the external unit is published |
| PARTIAL | REQ-LB-225, REQ-LE-015, REQ-LE-102, REQ-LE-104, REQ-LE-105, REQ-LE-123, REQ-LE-126, REQ-LE-127 | DF-CAP8.1-4 | operator rulings resting on Proposed ADRs (ADR-0496, ADR-0491, ADR-0471 d7) or no ADR (cold-reader waiver, post-1 image, two gitleaks entries) |
| AT-RISK-INTEGRATION | REQ-LB-228 | DF-CAP8.1-2 | chart (d) full mode built and golden-tested, never used by the live `/phase-4/` page although `p4x-exploration` is pinned |
| PARTIAL | REQ-LB-336, REQ-LB-343 | DF-CAP8.1-5 | no deploy-verify record after 2026-12-16 (VD-2 owed by CAP8.2); GATE-G47 readout lacks the public tree sha256 |
| PARTIAL | REQ-LC-003, REQ-LC-019, REQ-LC-205, REQ-LC-229, REQ-LC-231, REQ-LC-256 | DF-CAP8.1-3 | reader-doc drift: quickstart block not byte-identical to `844f199d`; stale evidence card; FAQ answer 227 words; tutorial line has no commit |
| MET-ENGINEERED(DF-CAP8.1-1) | REQ-LC-230, REQ-LE-107, REQ-LE-136, REQ-LE-137, REQ-LE-142, REQ-LE-143, REQ-LE-144, REQ-LE-146, REQ-LE-147, REQ-LH-031 | DF-CAP8.1-1 | engineering complete; every posting-dependent clause or leg is `not_run{operator_declined}` (HUMAN-H25 DECLINED); routed, never a pass |
| MET-DIFFERENTLY(ADR-0499) | REQ-LE-139, REQ-LH-013 | accepted | intent met (GAP-DX1 did not gate the launch; GATE-G46 followed the prereg and quote); the after-freeze clause departed under the operator's freeze waiver, ADR-0499 (Accepted) cites both ids |
| WAIVED(ADR-0499) | REQ-LE-140, REQ-LH-017 | accepted | operator verbatim "no need for launch freeze at all actually" (GATE DECISIONS 2026-12-16T03:10:57Z); ADR-0499 Accepted, departed-from ids named, revisit trigger; REQ-LH-017's record clause holds |
| PARTIAL | REQ-LH-014, REQ-LH-015 | CAP8.2 | REQ-LH-014: CAP8.2's spend table owed (GATE-G49 a second spend authority, ADR-0502 d4); REQ-LH-015: HUMAN-H28's reads hold, CAP8.2's citation owed |
| PARTIAL | REQ-LH-018 | GATE-G48 | structural clauses hold; the acceptance act is GATE-G48's |
| PARTIAL | REQ-LH-028 | DF-CAP8.1-7 | 3 of 56 Round-8 run ledgers (R8.32f, R8.32g, R8.36a) carry no RI re-check |
| MISSING | REQ-LH-037 | CAP8.2 | CAP8.2's routing register does not exist yet |

## 3. Findings: confirmed and rejected

Each finding a checker reported was re-read by the writer before it was accepted. Confirmed findings are rowed (§ 2, DEFERRALS), never fixed in place.

| # | sev | finding | source | writer's check | result |
|---|---|---|---|---|---|
| 1 | high | README `quickstart` block not byte-identical to `844f199d` (REQ-LC-205; alias REQ-LC-003) | LC1, LC2 | Python block extraction of both revisions: one line differs, `# → {"exit_class":"ok","kind":…` added by `466afcf0` (R8.31); `quickstart-live` identical; no ADR names REQ-LC-205 | confirmed → DF-CAP8.1-3 (operator: ADR or revert) |
| 2 | high | home card 1 has no HF markers although the external unit is published (REQ-LB-207); DF-R8.15-2 has no live owner | LB2a | `phasefigs.rates_p2` builds HH rows only; `external-2026-12-07.json` and `external-2026-12-22.json` exist; R8.23 landed | confirmed; DF-R8.15-2 dated owner note → DF-CAP8.1-2's row |
| 3 | medium | chart (a) prints "not drawn: the external record is not pinned" and an absence line unconditionally (REQ-LB-224); no HF sub-rows (REQ-LB-223) | LB2a | `phasefigs.fig_rates_p2` lines 102–122: legend tuple and `after=` absence paragraph have no pin condition | confirmed → DF-CAP8.1-2 |
| 4 | medium | chart (d) full mode never wired (REQ-LB-228) | LB2a | `sitepages._p4c_figures` calls `fig_shrinkage(p, rc)` with no `exploration`; `inputs.json` pins `p4x-exploration`; the page prints "in a record not yet published" | confirmed (AT-RISK-INTEGRATION) → DF-CAP8.1-2 |
| 5 | medium | `/external/` omits the operator-archive disclosure (REQ-LA-215) | LA | the sentence is in `records.GAP_LABELS` and `site-data/external.json` (`gap.labels[4]`); `extpages.external_body` renders `gap.label` only | confirmed → DF-CAP8.1-2 |
| 6 | medium | `docs/evidence.md` [results-site] card stale (REQ-LC-256, alias REQ-LC-019) | LC1, LC2 | card text: "not yet published — publication gate pending", head `phase-4-2026-11-28.json`, revision `65d470e5`; current heads `phase-4-2026-12-07.json`, `external-`/`spend-2026-12-22.json` | confirmed → DF-CAP8.1-3 |
| 7 | medium | FAQ answer over the 150-word cap (REQ-LC-229) | LC2 | word count of the section body: 227 at HEAD, 146 at `c32cbf5f` | confirmed → DF-CAP8.1-3 |
| 8 | low | tutorial "Last executed" names no commit (REQ-LC-231) | LC2 | `docs/tutorial-first-experiment.md:9` gives a date and "the change that adds this page"; the reproduce guide names `bdd4ea0d` | confirmed → DF-CAP8.1-3 |
| 9 | medium | no `hh-site-deploy-verify/1` record after 2026-12-16 (REQ-LB-336) | LB2b | newest record `site/2026-12-16-deploy-verify-c32cbf5f.json`; 18 first-parent merges since, incl. `0a8f4b65` (LP2) and `82b80f15`; HUMAN-H28 recorded a live read only | confirmed → DF-CAP8.1-5 (CAP8.2's VD-2) |
| 10 | medium | GATE-G47 readout lacks the public-profile tree sha256 (REQ-LB-343) | LB2b | readout l.61 gives the internal overlay tree; Item 2 "accept as presented (the public overlay tree is not available before the landing commit)"; no dated note appended at `c7cb19ef` | confirmed → DF-CAP8.1-5 |
| 11 | medium | two `.gitleaks.toml` allowlist additions with no ADR (REQ-LE-015) | LE | `2eaef500` (R8.21) and `ad5811d0` (R8.22a) each add a new `[[allowlists]]` entry (scoped by commit, path, rule); ADR-0474 and ADR-0479 never mention gitleaks | confirmed → DF-CAP8.1-4 |
| 12 | medium | operator rulings recorded only in Proposed ADRs or no ADR (REQ-LE-102, -104, -105, -123, -126, -127; REQ-LB-225) | LE, LB2a | status lines: ADR-0465…ADR-0497 and ADR-0503 Proposed (33 of 48); ADR-0496, ADR-0491, ADR-0471 Proposed; no ADR quotes the cold-reader waiver or the post-1 exception (GATE-G45 readout l.331) | confirmed → DF-CAP8.1-4 (operator at GATE-G48) |
| 13 | medium | freeze waived and diagnostic run before day 7 (REQ-LE-139, -140; REQ-LH-013, -017) | LE, LH | ADR-0499: Accepted, quotes the operator, names REQ-LE-140/REQ-LH-017 as departed and REQ-LE-139/REQ-LH-013 as cited, has a revisit trigger | confirmed as WAIVED / MET-DIFFERENTLY (not a gap). Note: ADR-0499's revisit trigger (a public-surface change merged before the posts) has fired (R8.38, R8.38a), and its addendum points to the manifest rule |
| 14 | medium | HUMAN-H28's GCP export was last updated 20 h after R8.36b's teardown (REQ-LH-015) | LH | readout l.24: export last updated 2026-12-23T07:39:04Z; teardown 2026-12-22T11:30:03Z; the read itself was ≥ 24 h after | confirmed as a CAP8.2 input (settled vs `pending{clock}`); REQ-LH-015 stays PARTIAL → CAP8.2 |
| 15 | medium | second banned-phrase list in Python, `meta.py` `FORBIDDEN` (CC1) | SEAM | `scripts/site/hhsite/meta.py:35`; the lexicon note says "the one banned-phrase source (CC1)"; ADR-0468 l.52 rejected Python constants. REQ-LB-208's own predicate (one copy table; phrases absent) holds | confirmed as a seam residual → DF-CAP8.1-6; REQ-LB-208 stays MET |
| 16 | low | consumer-side duplicates (frontier_svg outside the kit; two `read_deploy`; status/decision parsers; hardcoded spec path; copied protected list; R8.37 `disclosures` member without ADR) | SEAM | each location read; none a second codec or an unrecorded insert redefinition | confirmed → DF-CAP8.1-6 |
| 17 | low | `89ee72f5` rewrote the kind cells of the HUMAN-H33 GATE DECISIONS row in place (RI-05) | RI | `git show 89ee72f5`: the 2026-12-15T21:05:26Z row's `DONE` kind cells became `confirmation`; words unchanged | confirmed → DF-CAP8.1-6 (dated note by CAP8.2) |
| 18 | low | merges performed by the poller session on the operator's "via poller" approvals (RI-15) | RI | GATE DECISIONS rows carry the operator's per-PR words; no single row grants standing authority | confirmed as held-with-departure; for the operator at GATE-G48 |
| 19 | medium | DF-R8.21c-1 still reproduces | RI, LB1, LB2a | `scripts/ci/test-check-site.sh` l.156 `mutate()` has no target check; `pmut` calls run in `$(r815 …)` | confirmed; dated CAP8.1 review note; stays OPEN |
| 20 | medium | GH-7 (`deleteBranchOnMerge`) has no live home (REQ-LD-042 says CAP8.2 routes it) | LD | GATE DECISIONS 2026-12-15T18:26:06Z declined it for launch; no D/BL row | accepted as a CAP8.2 routing input; REQ-LD-042 MET (its routing clause is CAP8.2's by text) |
| 21 | low | slot-1 kit image cells read "undefined — (no site input)" | LE | `unitdata.py:481` emits `absent("undefined", reason="no site input")`, a typed absence by design; GATE-G45 readout l.331 and l.491 disclose it | **rejected** as a gap: honest typed absence |
| 22 | low | K8/K9 external sentence templates render nowhere | LB1 | registry entries exist and are golden-tested; REQ-LB-131/132 are conditions on such sentences | **rejected** as an id gap; noted for the post-launch site row |
| 23 | low | gap extract and analysis landed in one commit (REQ-LB-342) | LB2b | `4821b496`; the analysis pins the extract's bytes | **rejected** as a gap (the pin carries the order) |
| 24 | low | DF-R8.26-1 latent changelog-candidates defect | LD | row names no id; nothing in 0.2.0 cites a WITHHELD row | **rejected** as blocking REQ-LD-134/030; row stays OPEN on its own |

Where checkers and the draft disagreed: the draft called 40 ids differently from the final verdicts; the packet's `draft_vs_final` lists the hunter's own draft against the final rows for this run. In every case the writer used the checker's reading after re-reading the record, except REQ-LH-026 (checker LH: PARTIAL, pending this record; writer: MET, because this record checks every verify leg, § 4) and REQ-LH-028 (checker RI: PARTIAL pending run ledgers; writer: PARTIAL after the stage-2 read, § 6). The draft's MET for the posting-dependent ids REQ-LE-136, -146, -147 and REQ-LH-031 was replaced by MET-ENGINEERED: their records exist but every count or act they describe is `not_run{operator_declined}`, which the operator confirmed is never a pass.

## 4. Verify legs (REQ-LH-026, contract deliverable 2)

All 50 `verify_at` legs (46 ids) are passed in their named row or routed: 43 passed, 4 routed, 3 `not_run{operator_declined}` (routed by CAP8.2). The marker legs are judged from readouts: HUMAN-H24 ×6 and HUMAN-H25 ×1. R8.36's eight R-layer legs read R8.36b's records too (contract 398 amendment of 2026-12-22T01:48:08Z): R8.36 stopped at the lane probe, R8.36b ran 84 of 84 slots.

| id | leg row | result | record |
|---|---|---|---|
| REQ-LB-336 | CAP8.2 | `routed{CAP8.2}` | CAP8.2 not yet run (VD-2) |
| REQ-LE-104 | HUMAN-H24 | `routed{DF-CAP8.1-4}` | `docs/build/readouts/HUMAN-H24.md` (agent-run or waived; DF-CAP8.1-4) |
| REQ-LE-107 | HUMAN-H25 | `not_run{operator_declined}` | `docs/build/readouts/HUMAN-H25.md` (DECLINED) |
| REQ-LE-123 | HUMAN-H24 | `routed{DF-CAP8.1-4}` | `docs/build/readouts/HUMAN-H24.md` (agent-run or waived; DF-CAP8.1-4) |
| REQ-LE-123 | R8.33 | `not_run{operator_declined}` | `docs/build/reports/launch/2026-12-23-launch-outcome.md` |
| REQ-LE-127 | HUMAN-H24 | `routed{DF-CAP8.1-4}` | `docs/build/readouts/HUMAN-H24.md` (agent-run or waived; DF-CAP8.1-4) |
| REQ-LE-143 | R8.33 | `not_run{operator_declined}` | `docs/build/reports/launch/2026-12-23-launch-outcome.md` |

## 5. RI-01…RI-16 re-check over Round 8 (REQ-LH-028, AC-8)

Scope: manifest rows 345–401 and every commit since 2026-11-29 (checker RI, re-read by the writer where a departure or finding was reported). No invariant was violated.

| RI | result | evidence (abridged) |
|---|---|---|
| RI-01 | held | Public surfaces (README.md, docs/faq.md, docs/launch/*.md, docs/results/site-data/*.json, reader docs): 0 hits for tie/tied, equivalent, same accuracy, winner(s); 'replicat' hits are only the site-data field name 'replicate' (phase2.json); every 'confirmed' is 'not confirmed' for P4-C (README.md:52, docs/launch/hn-brief.md:85,12 |
| RI-02 | held | bash scripts/check-claims-trace.sh --head --out <scratch>: OK — 256 numerals, 25 surfaces, all legs ok (HEAD e5941108); Transient: at launch candidate 078b5153 the trace read fail{untraced} (159 numerals; docs/build/reports/launch/2026-12-10-claims-trace-078b5153.json); carried by DF-R8.12-1 and repaired by inserted R8.31a (GATE |
| RI-03 | held | git log --all --since=2026-11-29 -- scripts/site/config/inputs.json: only a882b2af (R8.23 commit C, 2026-12-08) and c7cb19ef (R8.38 commit C, 2026-12-22); R8.23's rewritten red commit 6d8e19c5 is unreachable from every ref (force-with-lease ruling 2026-12-08T06:17:55Z); docs/build/tools/supplement_guard.py check_inputs (INPUTS_W |
| RI-04 | held | bash scripts/gen-revisit-triggers.sh --check: in sync; adr-index.sh --check docs/adr output byte-identical to docs/adr/README.md |
| RI-05 | held-with-departure — operator-ruled in-place planning fix `3572bb29` (2026-12-14T19:06:09Z); unruled kind-cell edit `89ee72f5` → DF-CAP8.1-6 | No deletions in docs/results/publication/*.json or docs/build/reports/live/PHASE_SPEND.jsonl (two +6 appends: 666c2684, e5fa092a); Readouts: every post-draft deletion is the single Status line flip or a pre-signature PENDING edit (GATE-G42 b743a9b7 template placeholders before be2b99b1 signing; GATE-G45 b9527078 and 87ddb546 bef |
| RI-06 | held | check-position.sh --head, check-trace.sh --head, check-examples.sh --head, check-contributing.sh --head: pass at e5941108; Round-8 changes to check-position.sh (f6f2bdb4, 4bbe0070), check-trace.sh (4bbe0070), check-examples.sh (06ea1be1) each carry their test-check-*.sh in the same commit; check-contributing.sh's f6f2bdb4 change |
| RI-07 | held | git diff 844f199d..HEAD over Cargo.toml and crates/*/Cargo.toml: only internal hharness-* path deps re-versioned and repository/homepage metadata; Cargo.lock has no added name/source lines; AST scan of every scripts/**/*.py and docs/build/tools/*.py: no non-stdlib, non-local import |
| RI-08 | held | Sample: a882b2af (R8.23 commit C) claims 27 rehearsed paths plus 2 operator-added paths; git show --stat lists 29 files; AGENTS.md gotcha 4 / BL-41 policy in force; HUMAN-H22 readout verifies rename commit 5dae65d363 16/16 by git show -M --stat |
| RI-09 | held | check-living-docs.sh: OK, 919 living files, no personal paths; check-position/trace/examples/contributing pass in --head mode at HEAD; .github/workflows/ci.yml runs the doc-surface checkers (15 references) |
| RI-10 | held | Token-shape scan over every line added in 844f199d..HEAD outside docs/build/runs (hf_, gh*_, github_pat_, sk-ant-, sk-, AKIA, AIza, xox*, ya29., private-key headers): only a gitleaks rule pattern in .gitleaks.toml and a composed synthetic test literal in scripts/site/tests/test_dataset_scan.py; no token value; Credentials record |
| RI-11 | held | Parsed every act line in GATE-G42.md, GATE-G44.md, GATE-G46.md: 41 act-executed entries (DS-1, DS-3, DS-4, DS-5; REL-1..4, GH-1..6, GH-8..11, GH-9-01..09, BR-M-01..08, BR-U-1..6; DS-2) — each executed command byte-equal to its act-frozen line, each cites a confirmation whose utc precedes execution, and each cited verbatim_sha256 |
| RI-12 | held | A2 label 'external reference — different serving setup, 3 attempts, ... not an HH measurement' in docs/results/site-data/external.json; no 'live-executed' or 'HH-measured' there; 'descriptive; not causal' in docs/build/reports/2026-12-02-gap-analysis.json, 2026-12-22-gap-analysis.json, external.json and the kit (docs/launch/hn-b |
| RI-13 | held | Round-8 added lines naming live-executed/staging-verified/outside-verified are definitions, negations or banned-form lists (docs/status.md:94 'has not earned staging-verified'; docs/launch/hn-brief.md:104 do-not-claim list; 'internal record; not outside-verified' labels); Window records are recorded execution (R8.36/R8.36b), nev |
| RI-14 | held | Manifest rows 345–401 use only R8.n, CAP8.n, DOC8.1, GATE-Gnn, HUMAN-Hnn ids; LP1/LP2/DX1/LAUNCH appear only in scope text; Guard PASS with stock_violations 0 (CAP8.1 pre-edit guard run); agent-skills PR #16 gate-id substring match fixed to tokens (GATE DECISIONS 2026-12-02T05:40:01Z) |
| RI-15 | held-with-departure — the poller session merged on the operator's recorded per-PR words; no agent merged unasked; R8.7's #441 a merge commit | origin/main first-parent since 2026-11-29: 78 commits, all GitHub PR merge commits (committer GitHub), no direct push; R8.7: PR #441 merged as 6fbd8fe5 (2 parents), pure-rename commit 5dae65d363 an ancestor (docs/build/readouts/HUMAN-H22.md l.23-24) |
| RI-16 | held | Baseline zero open rows: docs/build/readouts/GATE-G40.md l.26 (deferrals-open.sh empty, rc 0); Today 13 open Round-8 rows (deferrals-open.sh), each with owner, trigger and compensating control (e.g. DF-R8.21c-1); routed legs carried as rows rather than claimed (DF-R8.12-1, DF-R8.36-1) |

## 6. Re-checks of the ids CAP8.1 owns

| id | verdict | basis |
|---|---|---|
| REQ-LH-008 | MET (E) | hunter NC-12 and checker RI: `git log --since=2026-11-29 -- scripts/site/config/inputs.json` lists only `a882b2af` (R8.23 commit C) and `c7cb19ef` (R8.38 commit C); no correction-only gate used; R8.1's guard inputs leg (`check_inputs`, fixtures `l-inputs-*`) passes |
| REQ-LH-009 | MET (E) | hunter NC-16: every input and scan ref of the 7 Round-8 publication records is a `docs/build/reports/` record first committed before the record that pins it; checker RI: R8.8's producer-record leg (`records.producer_record_errors`) and `check-publication.sh` OK (21 records). Note: the leg's schema list omits the GAP-DX1 records, which REQ-LH-009 does not name |
| REQ-LH-025 | MET (E) | hunter NC-13: ADR-0456…ADR-0503 contiguous (48) and first committed in number order; checker RI: template with revisit trigger in each; `adr-index.sh --check` and `gen-revisit-triggers.sh --check` in sync |
| REQ-LH-028 | PARTIAL → DF-CAP8.1-7 | this whole-round re-check (§ 5) is complete. Stage 2, after every other verdict was recorded: 53 of the 56 Round-8 run ledgers carry an RI-01…RI-16 gap-table re-check; `R8.32f.md`, `R8.32g.md` and `R8.36a.md` carry none |
| REQ-LH-033 | MET (P) | checker RI, act lines re-read: all 41 `act-executed` commands in the GATE-G42, GATE-G44 and GATE-G46 readouts (R8.22/R8.22a DS-1, DS-3, DS-4, DS-5; R8.27's 36; R8.37's DS-2) byte-equal their frozen lines, each confirmation precedes its execution, each `verbatim_sha256` matches, every act has its after-state read; credentials only `provided: yes/no`. The GATE-G49 cloud-project act ran outside the act-row grammar; it is not a Q-L8 act (REQ-LD-150's inventory) |
| REQ-LH-048 | MET (E) | no §7.6.2 item built (no font file; `dataset_origins` empty; no raw HF CSV; release archives hold only the binaries and docs; no code signing; HF pin unchanged; no research/design move). Recorded departure: the GAP-DX1 second-window insert (rows 393a–393d) departs from §7.5's "only GATE-G46 authorizes spend" (manifest line 2026-12-22T01:48:08Z; ADR-0502 decision 4; GATE-G49). Guard limitation it names, still standing: the spend-gate and paid-body legs read GATE-G46 and the §7.2.2 chain only (R8.36a added GATE-G49 to `SPEND_GATES`, but 393b/393c are invisible to the paid-body and window-order legs) |

## 7. Seam hunt (shared-decision table, contract deliverable 4)

All 21 owners landed their decision once and before every consumer (hunter NC-8; checker SEAM). Run-time inserts that touched a shared decision each have a dated record (ADR or GATE DECISIONS row). All 15 merged-with aliases owned away from their target agree with it (REQ-LC-023 only partly verifiable without R8.7's run ledger). Files written by more than one row (`inputs.json`, `site-data/`, publication records, `register.json`, lexicon lists) are written by design. The residuals are consumer-side and rowed in DF-CAP8.1-6.

| owner | decision | result |
|---|---|---|
| R8.1 | Round-8 guard legs, act-readout semantics, unused{} disposition, GATE-G39 restatement, baseline amendments, in | finding: gate-readout `Status:` line re-parsed by independent regexes: scripts/site/hhsite/publication.py:474 (_STATUS_RE, R8.9), scripts/claims/trace.py:186-188 (holds, R8.12), scripts/changelog-candidates.py |
| R8.2 | Single Python codec scripts/site/hhsite/records.py (framework, packets.Input load hook); hh-spend-summary/1; R | clean |
| R8.3 | Benchmark-fixture registry (by sha256); per-member prescan outcome; terms record; AR-02 | clean |
| R8.4 | CLI help table, discovery order, spawn rule; AR-03 | clean |
| R8.5 | Release tooling, release.yml, licence text; AR-04 | clean |
| R8.6 | hh-docs-relocation/1, relocation.py, Guard.path() (guard 1.3.0); AR-05 — distinct from hh-site-publication-rel | finding: scripts/claims/register.py:26 hardcodes the physical path docs/program/launch/launch-spec.md (R8.30 d1a9e0e2) instead of resolving the logical path through relocation.py (guard uses logical SPEC8 docs |
| R8.8 | Units, text-span provenance helpers, F19 site-data key shape (REQ-LB-338, audited by R8.17 — SR-04); producer- | clean |
| R8.9 | Publication units external/spend, token gate matching, overlay, hh-site-deploy-verify/1; AR-06 | finding: scripts/site/review/shoot.py:606-619 read_deploy and scripts/launch/kit-images.py:206-219 read_deploy — two near-identical helpers (both added by R8.29 7413563d) that hand-check hh-site-deploy-verify/ |
| R8.10 | hh-site-sentences/1 (incl. reserved @short slot — SR-19), D-2 functions, D-9…D-13, lexicon lists, docs_banned  | finding: scripts/site/hhsite/meta.py:35 FORBIDDEN = (('every call receipted', False), ('replicat', True)) — a banned-phrase list in Python code (R8.15 77c28f7b, REQ-LB-208) outside scripts/claims-lexicon.json, |
| R8.11 | scripts/glossary.json (single glossary source) | clean |
| R8.12 | Claims register, tokenizer (scripts/claims/), hh-claims-trace/1 | clean |
| R8.13 | Chart kit hhsite/charts/, identity tokens | finding: scripts/site/hhsite/components.py:360 frontier_svg (R6.20 legacy SVG chart) still renders /phase-2/fp/frontier/ via sitepages.py:1754 outside the kit (REQ-LB-210 'one chart kit'); R8.18 (b588b8ae) pat |
| R8.16 | hh-external-reference/1, hh-gap-extract/1, hh-gap-analysis/1 and their codecs in R8.2's records.py (SR-03) | clean |
| R8.18 | Screenshot review tool and record form | clean |
| R8.19 | check-reader-docs.sh, docs/style.md, docs_banned list (created) | clean |
| R8.21 | hh-dataset-scan/1 (codec in records.py); dataset card v2; frozen DS-1 → DS-3 → DS-0b act order (SR-09) | clean |
| R8.22 | mint-publication.py; draft-record form | clean |
| R8.25 | The GATE-G44 readout file (GH-1…GH-11, BR-M/BR-U act rows; BR-M TSV recipe) (SR-16) | clean |
| R8.28 | The dating-only-commit recipe scripts/launch/date-writeup.sh (SR-05) | finding: scripts/launch/date-writeup.sh PROTECTED/PROTECTED_FILES hardcode a copy of docs/README.md's mode-map classes (comment: 'the mode map in docs/README.md') while scripts/docmap.py (R8.31) parses that ma |
| R8.34 | Open-minus-answer-keys egress epoch; AR-08 | clean |
| R8.35 | hh-gap-dx-prereg/1, hh-gap-dx-results/1, estimators; GATE-G46 readout draft and its DS-2 act row (SR-02) | finding: R8.37 (9d583e25) added an optional `disclosures` member to hh-gap-dx-results/1 (crates/hh-runner/src/bin/gap_dx1.rs results [disclosures]) from a new hh-gap-dx-disclosures/1 record; no ADR (BUILD_INDE |

## 8. DF-R8.21c-1 (reviewed at the latest by CAP8.1)

Reviewed: it still reproduces. `mutate()` (`scripts/ci/test-check-site.sh` l.156) is a bare `sed -i` with no target check, and the 33 `pmut` calls that run inside `$(r815 …)` lose `errexit` in the command substitution, so an absent target runs the case on an unmutated tree. Disposition: stays OPEN with a dated CAP8.1 note; fix proposed (`shopt -s inherit_errexit`, a named-target check in `mutate`/`r815`, a self-test with a missing target); CAP8.2 routes it. The mutations behind the ids checked by LB1, LB2a and LE assert their targets separately, so no verdict rests on the gap.

## 9. The generalised hunter

`cap6_gap_hunt.py` keeps CAP6.1's REQ-X hunt as `--round 6`, which now refuses to rewrite its frozen outputs and writes only under `--out-dir`; run that way at CAP8.1 it reproduced `docs/build/reports/round6/COVERAGE_MATRIX.csv` byte for byte. `--round 8` adds the REQ-L profile: owner states from BUILD_INDEX and readouts, typed verify-leg results, open D-rows as legs (item cell), aliases never better than their target, level from the SHALL/SHOULD/MAY text, landed tests per id by `git grep`, the new checks NC-12…NC-16 and the BM-VERDICT-01 self-check over the final rows. Self-tests: `docs/build/tools/test_cap6_gap_hunt.py` (19). `cap6_gap_hunt.py.sha256` keeps the CAP6.1 pin with a dated note; the CAP8.1 bytes are pinned by the packet's `tool_sha256`.

## 10. Live read (AC-7, BM-TAIL-04)

No pull request is open for `claude/harnessharness-cap8`: CAP8.1 and CAP8.2 land as one PR, opened after CAP8.2 (GATE DECISIONS 2026-12-23T17:42:07Z). The previous stack PR, #516, is merged (`c1f6aa8d` on main). This session's network was limited to `git push`, so it made no CI read; the CI read of the combined PR is owed when it opens, and GATE-G48 is presented on that PR's green CI. This record makes no statement about production state.

## 11. For the operator (GATE-G48)

1. **Posting legs (DF-CAP8.1-1):** waive them by an ADR that quotes the HUMAN-H25 decline and names a revisit trigger, or schedule the posts as later work. Until then 10 ids stay MET-ENGINEERED.
2. **Proposed ADRs and missing ADRs (DF-CAP8.1-4):** accept ADR-0496, ADR-0491 and ADR-0471 (decision 7), and record the cold-reader waiver, the post-1 image exception and the two gitleaks allowlist entries, or leave 8 ids PARTIAL.
3. **The README quickstart line (DF-CAP8.1-3):** accept `"exit_class":"ok"` by an ADR amending REQ-LC-205, or revert it; either way add a byte-identity leg.
4. **RI-15:** the poller session merged on your per-PR words; confirm that reading, or record a standing authority.
5. **REQ-LH-028 (DF-CAP8.1-7):** accept this whole-round re-check for R8.32f, R8.32g and R8.36a by ADR, or have CAP8.2 append dated RI rows.
6. **Site and reader rows (DF-CAP8.1-2, DF-CAP8.1-3, DF-CAP8.1-6):** schedule them; each changes a public surface, so it re-opens REQ-LE-136's launch items.
7. **CAP8.2 inputs:** VD-2 and the GATE-G47 tree note (DF-CAP8.1-5); settled vs `pending{clock}` for HUMAN-H28's GCP figure; GH-7's routing; the HUMAN-H33 row's correction note; the routing of every non-MET id (REQ-LH-037).

## 12. Bottom line

Round 8 built what it set out to build: 479 of 522 ids are MET at their own layer and 491 are engineering-closed. The launch was not posted, so the 10 ids that need a post stop at MET-ENGINEERED, and nothing here calls them passes. The remaining gaps are small and named: site renders that were not refreshed after the external and exploration pins, four reader-doc drifts including one changed line in the README quickstart, operator rulings that sit in Proposed ADRs, unverified deploys since 2026-12-16, three run ledgers without an RI table, and the two rows (CAP8.2, GATE-G48) that have not run. Each has one live home. No invariant was violated; two held with operator-ruled departures.
