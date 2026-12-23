# CAP8.1 — Round-8 gap analysis (manifest 398)

- **Spec:** `docs/tickets/398_CAP8.1__gap-analysis.md` (with its dated notes of 2026-12-16 and 2026-12-22T01:48:08Z) · spec rows REQ-LH-008, REQ-LH-009, REQ-LH-025, REQ-LH-028, REQ-LH-033, REQ-LH-048, RI-01…RI-16 (§7.6.1), §7.6.2, §7.1 row CAP8.1 and §7.2.2 row 398, read by id in `docs/program/launch/launch-spec.md` with bounded `rg`/`sed`.
- **Authority:** GATE DECISIONS 2026-12-23T17:42:07Z, "One PR for both (Recommended)": CAP8.1 and CAP8.2 land on `claude/harnessharness-cap8` as one PR; CAP8.1 runs first with read-only checker sub-agents fanned out by requirement section, each starting fresh with no run ledgers before its verdicts, and one writer. Same timestamp, "Confirm both (Recommended)": `not_run{operator_declined}` applies to the declined launch posts.
- **Base:** `claude/harnessharness-cap8` @ `e5941108` (one commit above main `c1f6aa8d`); the coordinator's ledger-only commits `c46a6ce2` (pause) and `480d8ac2` (resume) landed during the run and were taken before the content commit.
- **Branch:** `claude/harnessharness-cap8`, worked on directly. No PR (the coordinator opens one PR after CAP8.2).

Harness: claude-code/claude-opus-5-5/subagent
Skills: agent-skills checkout at `$AGENT_SKILLS_ROOT` (the session's checkout of SteveVitali/agent-skills)
Started: 2026-12-23T17:42:38Z (the scratch directory's creation, the first recorded time of the session)

## Deferrals read

`bash scripts/deferrals-open.sh` at the start: 13 open rows (DF-R8.10-1, DF-R8.10-2, DF-R8.15-2, DF-R8.16-1, DF-R8.21a-1, DF-R8.21c-1, DF-R8.24a-1, DF-R8.26-1, DF-R8.29-1, DF-R8.29-2, DF-R8.30-1, DF-R8.32-1, DF-R8.34-2). DF-R8.21c-1 names CAP8.1 as its latest reviewer (reviewed below).

## Guard at dispatch

`TMPDIR=<mktemp> AGENT_SKILLS_ROOT=… bash docs/build/tools/check-supplement-guard.sh` (2026-12-23T17:45Z, before any edit; scratch `TMPDIR` removed after): `hh-supplement-guard/1 v1.3.0 — verdict PASS`, `route: DISPATCH — CAP8.1`, rc 0.

## Plan

1. Generalise `docs/build/tools/cap6_gap_hunt.py` to the REQ-L register (one hunter, round profiles; CC1, SR-20) and run it records-in for the draft matrix.
2. Fan out 11 read-only checkers (operator-adopted): LA, LB1, LB2a, LB2b, LC1, LC2, LD, LE, LH, RI (RI-01…RI-16 and the five re-checks) and SEAM (shared-decision table). Each fresh, given only its id list, the verdict rules, the binding context and record pointers; barred from `docs/build/runs/`, `docs/build/pr/` and the writer's outputs; no repo writes.
3. Reconcile as the only writer, re-reading the record for every disagreement and every reported finding; record the verdicts; only then read run ledgers (REQ-LH-028's per-ticket clause).
4. Row every gap (DEFERRALS), write the matrix, packet, reconciliation record and the Round-8 `CAPSTONE_GAP_ANALYSIS.md`; close the records.

## Deliverables

| contract deliverable | where |
|---|---|
| 1. `COVERAGE_MATRIX.csv` for the 522 REQ-L ids from the generalised hunter | `docs/build/reports/round8/COVERAGE_MATRIX.csv` (sha256 `05a5374d…`); `docs/build/tools/cap6_gap_hunt.py --round 8` (sha256 `b9d3a9c3…`, pinned as `tool_sha256` in the packet) |
| 2. every `verify_at` leg passed or routed; marker legs from readouts; REQ-LH-015 on HUMAN-H28's readout | packet `verify_legs` (50: 43 passed, 4 routed, 3 `not_run{operator_declined}`); gap analysis § 4 |
| 3. RI-01…RI-16 and the REQ-LH-008/-009/-025/-033/-048 re-checks | gap analysis § 5, § 6; packet checks RI-01…RI-16, NC-12, NC-13, NC-16 |
| 4. seam hunt; Round-8 section of `CAPSTONE_GAP_ANALYSIS.md` | `docs/build/reports/round8/CAPSTONE_GAP_ANALYSIS.md` § 7 (sha256 `99100434…`) |
| machine packet and reconciliation | `docs/build/reports/2026-12-23-cap8.1-gap-hunt.json` (`a8e7d74e…`), `docs/build/reports/round8/2026-12-23-cap8.1-reconciliation.json` (`2254c43a…`) |

The Round-8 section is its own file under `docs/build/reports/round8/`, as Round 6's was; `docs/build/CAPSTONE_GAP_ANALYSIS.md` (CAP.1's historical record) is unchanged.

## Ordering

- Hunter draft (records-in): 501 MET, 21 PARTIAL.
- Checkers ran 2026-12-23 from about 18:00Z; all eleven returned by 19:00Z. The operator paused the build during their run (LEDGER `c46a6ce2`); no result was acted on until the resume (`480d8ac2`).
- Stage 1, the reconciled verdicts for all 522 ids with REQ-LH-028 provisional, recorded at 2026-12-23T19:07:43Z (scratch file sha256 `7a27e5c3667f86a7b2165c454b86b131e54db211a047d4eff5358de0f4334167`; not committed). No run ledger had been read.
- Stage 2: the 56 Round-8 run ledgers read, for REQ-LH-028 only (`grep -oE 'RI-(0[1-9]|1[0-6])'` per file): 53 carry the RI table; `R8.32f.md`, `R8.32g.md`, `R8.36a.md` carry none. REQ-LH-028 stays PARTIAL → DF-CAP8.1-7.
- Between stage 1 and the committed reconciliation: REQ-LH-028's stage-2 verdict; three HUMAN-H24 leg readings from checker LE's results (REQ-LE-104, -123, -127 → `routed{DF-CAP8.1-4}`); scratch paths scrubbed from evidence strings. No other verdict changed.
- Process disclosures: checker LB1 once ran `check-claims-trace.sh` without `--out`, writing `docs/build/reports/launch/2026-12-23-claims-trace-e5941108.json` into the tree; it deleted it and re-ran into scratch; never committed. Checker LD's broad `git grep` printed three lines of `docs/build/runs/R8.5.md` / `docs/build/pr/R8.5.md`, unused.

## Reconciliation (where checkers and the draft disagreed)

The draft and the final verdicts differ on 40 ids; each was re-read by the writer (gap analysis § 3, 25 findings: 21 confirmed, 4 rejected). The writer took the checker's reading in every case except REQ-LH-026 (checker LH PARTIAL pending this record; writer MET, because this record checks all 50 verify legs) and REQ-LH-028 (decided after stage 2). The draft had called REQ-LE-136, -146, -147 and REQ-LH-031 MET; the final reading is MET-ENGINEERED, because every count or act they describe is `not_run{operator_declined}`. Rejected findings: the kit image's "undefined — (no site input)" cells (a typed absence by design, `unitdata.py:481`), K8/K9 templates unrendered (no id gap), the gap extract/analysis sharing a commit (the pin carries the order), DF-R8.26-1 as blocking (it names no id).

## DEFERRALS written

- Opened: DF-CAP8.1-1 (P; posting legs `not_run{operator_declined}`; owner operator, trigger GATE-G48), DF-CAP8.1-2 (V; site renders after the external/exploration pins), DF-CAP8.1-3 (V; reader-doc drift incl. the quickstart line), DF-CAP8.1-4 (D; rulings in Proposed or missing ADRs, the gitleaks entries), DF-CAP8.1-5 (V; deploy verification since 2026-12-16 and the GATE-G47 public tree; CAP8.2), DF-CAP8.1-6 (D; CC1/RI-05 residuals), DF-CAP8.1-7 (V; three run ledgers without RI rows).
- Dated notes: DF-R8.21c-1 (reviewed at CAP8.1, still reproduces, stays OPEN), DF-R8.15-2, DF-R8.10-1, DF-R8.10-2 (exit rows landed without the fix; owner now DF-CAP8.1-2's row).
- Closed: none.

## Evidence log

- **Content commit `83331473`** (2026-12-23T19:14Z): `git show --stat` lists nine files — `docs/build/reports/2026-12-23-cap8.1-gap-hunt.json`, `docs/build/reports/round8/2026-12-23-cap8.1-reconciliation.json`, `docs/build/reports/round8/CAPSTONE_GAP_ANALYSIS.md`, `docs/build/reports/round8/COVERAGE_MATRIX.csv`, `docs/build/tools/README.md`, `docs/build/tools/cap6_gap_hunt.py`, `docs/build/tools/cap6_gap_hunt.py.sha256`, `docs/build/tools/test_cap6_gap_hunt.py`, `docs/tickets/DEFERRALS.md` (6946 insertions, 18 deletions).
- **Hunter:** `python3 docs/build/tools/cap6_gap_hunt.py --round 8` rc 0, every check pass (NC-1…NC-16, AC-1, VL, RI-01…RI-16, SEAM); two runs byte-identical. `--round 6 --out-dir <scratch>`: `round6/COVERAGE_MATRIX.csv` byte-identical to the committed CAP6.1 matrix (`cmp`); the CAP6.1 packet differs only where its checks read current records. `--round 6` without `--out-dir` exits 2 and writes nothing.
- **Tests:** `python3 -m unittest docs/build/tools/test_cap6_gap_hunt.py`: 19 tests, OK.
- **Checks:** `cargo fmt --all --check` rc 0. `check-living-docs.sh`: OK, 919 living files. `check-mode-map.sh`: OK, 67 rows, 2539 files mapped. No token, billing id or personal path in the new records (scan of the four outputs and DEFERRALS).
- **Not run:** cargo build/test (disk; the contract needs none), the site batteries and doc-surface `--head` passes by the writer (the checkers ran them read-only: `check-site.sh` both profiles, 25+ site batteries, `test-check-site.sh`, `check-publication.sh`, the doc-surface checkers, `check-relocations.sh`, `check-frozen-refs.sh`, guard fixture batteries 111/0 and 23/0, all green), any network read.
- **Size (REQ-LH-032, M ≤ 1,500 changed source/test lines excluding records):** 949 (`cap6_gap_hunt.py` +727/−14, `test_cap6_gap_hunt.py` +208).
- **Public surfaces:** none changed. README, `docs/launch/`, `docs/results/`, `scripts/site/`, `scripts/claims/` and reader docs untouched.
- **The tool pin:** `cap6_gap_hunt.py.sha256` keeps the CAP6.1 hash line (recomputable from `git show 2cd3d249:docs/build/tools/cap6_gap_hunt.py`) with a dated append-only note; the working-tree bytes no longer match it by design.

## Gap table

| item | required layer | achieved layer | status | evidence |
|---|---|---|---|---|
| AC-1 REQ-LH-008 (`AC-7.10-8`) | E | engineered | met | NC-12; guard inputs leg; gap analysis § 6 |
| AC-2 REQ-LH-009 (`AC-7.10-9`) | E | engineered | met | NC-16; R8.8 producer-record leg; `check-publication.sh` (checker RI) |
| AC-3 REQ-LH-025 (`AC-7.10-25`) | E | engineered | met | NC-13; `adr-index.sh --check`, `gen-revisit-triggers.sh --check` in sync (checker RI) |
| AC-4 REQ-LH-028 (`AC-7.10-28`) | E | engineered | partial: CAP8.1's re-check complete; 3 of 56 run ledgers lack RI rows → DF-CAP8.1-7 | gap analysis § 5, § 6 |
| AC-5 REQ-LH-033 (`AC-7.10-33`) | P | public (after-state reads of executed acts) | met: 41 acts, executed = frozen, confirmation first | gap analysis § 6 |
| AC-6 REQ-LH-048 (`AC-7.10-48`) | E | engineered | met; 393a–393d departure and the guard limitation recorded | gap analysis § 6 |
| AC-7 live-read (BM-TAIL-04) | E | — | owed at PR open: no PR is open for this branch (one PR after CAP8.2); network limited to `git push`; no production statement made | gap analysis § 10 |
| AC-8 RI-01…RI-16 one row each; size | E | engineered | met; 949 of M 1,500 | gap analysis § 5; § Evidence log |
| AC-9 universal phase gate | E | engineered | met at close: every new behaviour of the hunter has a self-test that fails without it (19); ids stamped in the commit; gaps rowed DF-CAP8.1-1…7; no ADR owed (no deviation decided here); BUILD_INDEX row 398 and LEDGER advanced; dates from `date -u`; harness above | this ledger |
| RI-01 no promotion | — | — | met | posting ids MET-ENGINEERED, never MET; inconclusive kept verbatim |
| RI-02 claims only from the register | — | — | met | no public numeral added |
| RI-03 `inputs.json` | — | — | met | untouched |
| RI-04 generated via generators | — | — | met | no generated file touched |
| RI-05 append-only | — | — | met | new records; DEFERRALS, LEDGER, BUILD_INDEX and the tool sidecar appended only; dated notes prepend a new status token per the row rule |
| RI-06 pins | — | — | met | no pin changed |
| RI-07 no dependency | — | — | met | stdlib only |
| RI-08 shell/Python writes; `git show --stat` | — | — | met | heredoc and Python writes, `git diff` checked; `git show --stat` per commit |
| RI-09 doc checkers | — | — | met for the files touched | `check-living-docs.sh`, `check-mode-map.sh` |
| RI-10 secrets | — | — | met | none handled; no token or billing id recorded |
| RI-11 external acts | — | — | met | `git push` to this branch only |
| RI-12 external labelling | — | — | met | no HF figure |
| RI-13 evidence labels | — | — | met | no evidence class raised |
| RI-14 aliases never ids | — | — | met | — |
| RI-15 no merge | — | — | met | no PR, nothing merged |
| RI-16 deferrals-first | — | — | met | § Deferrals read |
| BM-CLOCK-01 / BM-CI-01 / BM-STATUS-01 / BM-GATE-05…09 / BM-PROD-01 / BM-TEST-01 / BM-HARNESS-01 | — | — | met (BM-CI-01: CI owed on the combined PR) | `date -u` stamps; no status token raised; guard before and after; no production mutation; hunter self-tests; harness above |

## For the operator (GATE-G48 reads this)

See `docs/build/reports/round8/CAPSTONE_GAP_ANALYSIS.md` § 11: the posting legs (DF-CAP8.1-1), the Proposed and missing ADRs (DF-CAP8.1-4), the README quickstart line (DF-CAP8.1-3), RI-15's poller merges, REQ-LH-028's three run ledgers (DF-CAP8.1-7), the site and reader rows to schedule, and CAP8.2's inputs.

## Close

- **Guard at close** (2026-12-23T19:18Z–19:20:36Z, working tree with these close records; scratch `TMPDIR` removed after): `hh-supplement-guard/1 v1.3.0 — verdict PASS`, `route: DISPATCH — CAP8.2`, `stock_violations` 0, `stock_warnings` 76, rc 0. (A first run at 19:17Z, before this ledger existed, read FAIL on the one unexplained diagnostic "PHASE LOG marks CAP8.1 done but neither docs/build/runs/CAP8.1.md …"; this ledger answers it.)
- **Validator** (`check-build-memory.sh .`, 2026-12-23T19:22:44Z): "no violations (76 warning(s))", rc 0; the warnings are the standing ones the guard's dated baseline amendments explain.
- **Formatting and tests:** `cargo fmt --all --check` rc 0; `python3 -m unittest docs/build/tools/test_cap6_gap_hunt.py` 19 OK.
- **CI:** none read. No PR is open for this branch; CI runs on the combined CAP8.1 + CAP8.2 PR (BM-CI-01 owed there).
- **Records:** this ledger, BUILD_INDEX row 398, the PHASE LOG line, CURRENT STATE (`lastCompleted: CAP8.1`, `nextTicket: CAP8.2`, `chainTip` unchanged `claude/harnessharness-cap8`).
- **Disk:** 14–17 GiB free during the run; no clone, no cargo build. Scratch lived in the session scratchpad, apart from the guard's and validator's `TMPDIR`s, each removed by exact path.

## Evidence report

- **Commits:** content `83331473`; this close commit follows. Pushed to `origin/claude/harnessharness-cap8`. Never merged (`mergePolicy: OPERATOR`); no PR opened (the coordinator opens one after CAP8.2).
- **ACs:** AC-1, AC-2, AC-3, AC-5, AC-6, AC-8, AC-9 met; AC-4 partial (DF-CAP8.1-7); AC-7 owed at PR open.
- **Deferrals:** DF-CAP8.1-1…DF-CAP8.1-7 opened; none closed. **Deviations:** none new. **ADR:** none.
