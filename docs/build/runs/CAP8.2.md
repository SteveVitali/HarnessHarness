# CAP8.2 — Round-8 closure (manifest 399)

- **Spec:** `docs/tickets/399_CAP8.2__closure.md` (with its dated note of 2026-12-22T01:48:08Z) · spec rows REQ-LH-014, REQ-LH-015, REQ-LH-037, REQ-LB-336, REQ-LB-343, REQ-LE-144, REQ-LE-146, REQ-LD-042, REQ-LH-018, REQ-LH-032, §7.1 row CAP8.2, §7.5, §7.9, read by id in `docs/program/launch/launch-spec.md` with bounded `rg`/`sed`.
- **Authority:** GATE DECISIONS 2026-12-23T17:42:07Z, "One PR for both (Recommended)": CAP8.1 and CAP8.2 land on `claude/harnessharness-cap8` as one PR. Same time, "Confirm both (Recommended)": `not_run{operator_declined}` applies to the declined launch posts.
- **Base:** `claude/harnessharness-cap8` @ `c2f696ec` (CAP8.1 close), above main `c1f6aa8d`.
- **Branch:** `claude/harnessharness-cap8`, worked on directly; one PR for CAP8.1 and CAP8.2 (§ Close).

Harness: claude-code/claude-opus-5-5/subagent
Skills: agent-skills checkout at `$AGENT_SKILLS_ROOT` (the session's checkout of SteveVitali/agent-skills)
Started: 2026-12-23T19:31:37Z (the first `date -u` of the session; the dispatch guard ran just before it)

## Deferrals read

`bash scripts/deferrals-open.sh` at the start: 20 open rows (DF-R8.10-1, DF-R8.10-2, DF-R8.15-2, DF-R8.16-1, DF-R8.21a-1, DF-R8.21c-1, DF-R8.24a-1, DF-R8.26-1, DF-R8.29-1, DF-R8.29-2, DF-R8.30-1, DF-R8.32-1, DF-R8.34-2, DF-CAP8.1-1…7). DF-CAP8.1-5 names CAP8.2 as its owner; DF-R8.21c-1 and DF-CAP8.1-6 name CAP8.2 for routing and the HUMAN-H33 note.

## Guard at dispatch

`TMPDIR=<mktemp> AGENT_SKILLS_ROOT=… bash docs/build/tools/check-supplement-guard.sh`, before any edit: `hh-supplement-guard/1 v1.3.0 — verdict PASS`, `route: DISPATCH — CAP8.2`. The scratch `TMPDIR` was removed.

## Plan

1. VD-2 at the main merge, built in a scratch worktree (free disk 20 GiB, above the 16 GiB bar; no clone, no cargo). Live GET reads of the release, the repository and Pages settings, and the site.
2. Re-read the GCP billing export read-only to settle or keep HUMAN-H28's compute figures `pending{clock}`.
3. Extend `docs/build/tools/cap5_closure.py` with a `--round 8` profile, as the contract's Notes direct (CC1, SR-20): two sums, movement, routing register, spend table; with self-tests.
4. DEFERRALS reconciliation and dated appends: GATE-G47's public tree, the HUMAN-H33 correction, routing notes.
5. `CAPSTONE_CLOSURE.md`, the GATE-G48 readout drafted PENDING, close records, one PR, CI, stack read.

## Deliverables

| contract deliverable | where |
|---|---|
| 1. `CAPSTONE_CLOSURE.md` Round-8 section headlined with both sums | `docs/build/reports/round8/CAPSTONE_CLOSURE.md` § 1: engineering closed 495/522, requirement satisfied 485/522 (CAP8.1: 491, 481) |
| 2. Spend per kind, GAP-DX1 from HUMAN-H28, every other row "$0, basis: no billed act" | § 2; `round8/SPEND_TABLE.md` (82 rows: 2 billed, 80 at $0); packet `spend` |
| 3. VD-2, live reads, routing register (REQ-LH-037; decline path) | § 3; `docs/build/reports/site/2026-12-23-deploy-verify-c1f6aa8d.json`; `round8/2026-12-23-cap8.2-live-reads.json`; `round8/ROUTING_REGISTER.md` |
| 4. Lead-token reconciliation; GATE-G48 readout drafted `Status: PENDING` | § 5; `docs/build/readouts/GATE-G48.md` (agent-drafted block sha256 `c4c43e387da8…`) |
| 5. Post-day-7 obligations verified or routed | § 4; register § 3 |
| tool | `cap5_closure.py --round 8 [--check]` → `docs/build/reports/2026-12-23-cap8.2-closure.json` (`hh-cap8-closure/1`); `docs/build/tools/test_cap5_closure.py` (17) |

## Live reads and VD-2 (AC-3, AC-4)

- **VD-2:** `TMPDIR=<scratch> python3 scripts/site/verify-deploy.py --commit c1f6aa8da8e25f3b3b1c3d1410929233f425629a --attempts 3 --interval 20` (2026-12-23T19:32:15Z), exit 0: `verified`, 98 files, 0 mismatches, tree `348aeb138bae…` both sides, Pages run 51395523016 success. The tool's scratch worktree was removed (`git worktree list` back to 4 entries).
- **GATE-G47 trees:** `build.py --out <scratch> --profile {public,internal}` at `c7cb19ef`, in a detached scratch worktree with `GITHUB_SHA` set, read 2026-12-23T19:33:57Z. `build_mock.tree_sha256`: public `47611ebc…`, internal `63517b03…`, equal to R8.38's run ledger. `rehearse-landing` form: public `e1ca6c01…`, internal `63125cb1…`. The worktree and trees were removed by exact path.
- **Probes LR-1…LR-9** (2026-12-23T19:43:26Z–19:43:32Z; each carries its raw output and sha256): repo settings, Pages settings, the latest release, the v0.2.0 tag, the remote main head, Pages runs since 2026-12-16 (19, all success), the live home page's source-commit stamp, and two read-only BigQuery reads of the billing export. The table name was resolved in a shell variable, and the record shows it as `<account>`. The probe script refuses to write a record that contains the account suffix. A first trial run went to scratch and was deleted.
- **Billing:** both projects read the same billed figures as HUMAN-H28, with credits 0. The table was last exported 2026-12-23T16:56:08Z, at least 24 h after both teardowns. No other `hh-` project was billed since 2026-11-29. Compute is **settled**.
- **Finding:** HUMAN-H28's printed total (6.063981) is 28 µ$ short of its own components (6.064009). The tool's SP-total check caught it. It is disclosed by a dated note on the readout; the JSON record is not edited.

## Reconciliation and dated appends

- DEFERRALS: DF-CAP8.1-5 → DONE (VD-2 and the GATE-G47 note). DF-R6.7-1's stale lead token was normalized in CAP7.2's `(was: …)` form, because its latest marker is DONE, "Both legs discharged". Dated notes on DF-CAP8.1-6 (the HUMAN-H33 correction now appended) and DF-R8.21c-1 (routing). New: DF-CAP8.2-1 (D, REQ-LH-014's GATE-G49 clause) and DF-CAP8.2-2 (P, GH-7's live home). `deferrals-open.sh`: 20 → 21.
- The first guard run on the working tree read FAIL with one stock violation: "an OPEN DEFERRALS row references GATE-G49 whose readout says PASSED". DF-CAP8.2-1's `unblocked by` cell named the passed gate, while the row's scope is GATE-G48. That cell now names it "the second-window spend gate (manifest 393b)". The rerun read PASS.
- Dated appends: `docs/build/readouts/GATE-G47.md` (2026-12-23T19:42:12Z), `docs/build/readouts/HUMAN-H28.md` (2026-12-23T19:44:33Z), and LEDGER GATE DECISIONS correction row 2026-12-23T19:43:11Z on the 2026-12-15T21:05:26Z HUMAN-H33 row.

## Evidence log

- **Content commit `e36b963b`** (2026-12-23T19:54:24Z): `git show --stat` lists 15 files (2932 insertions, 4 deletions): `docs/build/LEDGER.md`, `docs/build/readouts/GATE-G47.md`, `docs/build/readouts/GATE-G48.md`, `docs/build/readouts/HUMAN-H28.md`, `docs/build/reports/2026-12-23-cap8.2-closure.json`, `docs/build/reports/round8/2026-12-23-cap8.2-live-reads.json`, `docs/build/reports/round8/CAPSTONE_CLOSURE.md`, `docs/build/reports/round8/ROUTING_REGISTER.md`, `docs/build/reports/round8/SPEND_TABLE.md`, `docs/build/reports/site/2026-12-23-deploy-verify-c1f6aa8d.json` and its `.sha256`, `docs/build/tools/README.md`, `docs/build/tools/cap5_closure.py`, `docs/build/tools/test_cap5_closure.py`, `docs/tickets/DEFERRALS.md`. The only deletions are the four DEFERRALS lines rewritten in place by a prepended dated token (CAP8.1's row rule); the readouts and LEDGER are append-only.
- **Tool:** `python3 docs/build/tools/cap5_closure.py --round 8`: 17 of 17 checks pass; packet id `8110639d4406…`; `--round 8 --check`: in sync.
- **Tests:** `python3 -W error::ResourceWarning -m unittest docs/build/tools/test_cap5_closure.py`: 17 tests, OK. Each check of the profile has a case that fails without its behaviour: an unknown or closed home, an unrouted open row, a ceiling breach, an undisclosed total slip, a re-read mismatch or an export under 24 h (`pending{clock}`), another billed project, a refused deploy, a missing GATE-G47 note, an open home for a moved id, a tampered probe, GH-7 switched on, a GATE-G46 decline, and `--check` drift.
- **Checks:** `cargo fmt --all --check` rc 0. `check-living-docs.sh`: OK, 919 files. `check-mode-map.sh`: OK, 67 rows, 2541 files. Token, path and billing-id scan of the new records: clean.
- **Not run:** cargo build or test (no Rust touched); the site batteries (no site file touched). The Round-5 path of `cap5_closure.py` was not run, because it rewrites its frozen Round-5 output in place; the diff leaves it byte-unchanged (additions only: the docstring note, the Round-8 block and the `__main__` dispatch).
- **Size (REQ-LH-032, M ≤ 1,500 changed source/test lines excluding records):** 867 (`cap5_closure.py` +577, `test_cap5_closure.py` +290).
- **Public surfaces:** none changed. README, `docs/launch/`, `docs/results/`, `scripts/site/`, `scripts/claims/` and the reader docs are untouched; `scripts/site/config/inputs.json` is untouched.
- **External acts:** none. GETs (`gh api`, `gh run list`, `git ls-remote`, `curl`) and read-only `bq` queries only; `git push` to this branch.

## Gap table

| item | required layer | achieved layer | status | evidence |
|---|---|---|---|---|
| AC-1 REQ-LH-014 (`AC-7.10-14`) | E | engineered | met by its acceptance cell (the guard's spend-gate legs and this spend table); the id stays PARTIAL on the GATE-G49 clause → DF-CAP8.2-1 | closure § 2; SPEND_TABLE.md; SP-* checks |
| AC-2 REQ-LH-037 (`AC-7.10-37`) | E | engineered | met: 37 ids, 21 open rows and 6 obligations routed with owner and trigger; none counted satisfied | ROUTING_REGISTER.md; R-* checks |
| AC-3 verify leg of REQ-LB-336 | P | public | met: VD-2 verified at `c1f6aa8d` | deploy-verify record; closure § 3 |
| AC-4 live-read (BM-TAIL-04) | P | public | met: every production statement cites LR-n (id, read_at, raw sha256) or the VD-2 record, each read under 1 h before the commit | live-reads record; P-sha256 |
| AC-5 decline path | E | engineered | `n/a{dx1_ran}` (GATE-G46 and GATE-G49 PASSED) | R-decline-path |
| AC-6 post-day-7 obligations | E | engineered | met: day-14/21/28/30 triage readouts and the day-14 decision cited from the launch outcome record, routed `not_run{operator_declined}` with owner and trigger | register § 3; R-obligations |
| AC-7 RI-01…RI-16, size | E | engineered | met: one row each below; 867 of M 1,500 | this table |
| AC-8 universal phase gate | E | engineered | met at close: new behaviour self-tested (17); ids stamped in the commit and PR; gaps rowed (DF-CAP8.2-1, -2); no ADR owed (no deviation decided here; ADR-0502's addendum is the operator's choice); BUILD_INDEX row 399 and LEDGER advanced; dates from `date -u`; harness above; CI read on the PR | this ledger |
| RI-01 no promotion | — | — | met | MET-ENGINEERED, WAIVED and PARTIAL ids stay routed; `inconclusive{unresolved_cell}` cited verbatim |
| RI-02 claims only from the register | — | — | met | no public numeral added |
| RI-03 `inputs.json` | — | — | met | untouched |
| RI-04 generated via generators | — | — | met | the register and spend table come from the tool (`--check`); no ADR index or revisit trigger touched |
| RI-05 append-only | — | — | met | readouts and LEDGER appended below the Signature or at the table end; DEFERRALS changed by prepended dated tokens; the HUMAN-H28 JSON not edited |
| RI-06 pins | — | — | met | no pin changed |
| RI-07 no dependency | — | — | met | stdlib only |
| RI-08 shell/Python writes; `git show --stat` | — | — | met | Python writes, `git diff` reviewed; `git show --stat` above |
| RI-09 doc checkers | — | — | met for the files touched | `check-living-docs.sh`, `check-mode-map.sh` |
| RI-10 secrets | — | — | met | credentials recorded only as `provided: yes`; no account id, project number or email recorded |
| RI-11 external acts | — | — | met | reads only; push to this branch |
| RI-12 external labelling | — | — | met | no HF figure |
| RI-13 evidence labels | — | — | met | VD-2 `public` by its own record; billing reads are provider-billing reads |
| RI-14 aliases never ids | — | — | met | — |
| RI-15 no merge | — | — | met | PR opened, never merged |
| RI-16 deferrals-first | — | — | met | § Deferrals read |
| BM-CLOCK-01 / BM-CI-01 / BM-STATUS-01 / BM-GATE-05…09 / BM-PROD-01 / BM-TEST-01 / BM-HARNESS-01 | — | — | met (BM-CI-01 at § Close) | `date -u` stamps; GATE-G48 drafted PENDING, never signed; no production mutation; 17 self-tests; harness above |

## For the operator (GATE-G48 reads this)

See `docs/build/reports/round8/CAPSTONE_CLOSURE.md` § 6. It has twelve items: CAP8.1's § 11 merged with CAP8.2's REQ-LH-014, VD-2's reading, GH-7, HUMAN-H28's slip and the HUMAN-H33 row. The readout `docs/build/readouts/GATE-G48.md` adds item 13, the round's verbatim acceptance or re-scope.

## Close

- **Guard at close** (2026-12-23T19:56Z, working tree with these close records; scratch `TMPDIR` removed after): `hh-supplement-guard/1 v1.3.0 — verdict PASS`, `route: HOLD — gate GATE-G48 pending — RETURN PASS`, `stock_violations` 0, `stock_warnings` 76, rc 0.
- **Validator** (`check-build-memory.sh .`, finished by 2026-12-23T20:02:43Z; scratch `TMPDIR` removed): "no violations (76 warning(s))", rc 0. The warnings are the standing ones that the guard's dated baseline amendments explain.
- **Stack read before the PR** (2026-12-23T19:59:19Z, `gh pr list --state open`): no open pull request in the repository. The previous stack PR, #516, is merged (`c1f6aa8d`).
- **Records:** this ledger, BUILD_INDEX row 399, the PHASE LOG line, CURRENT STATE (`lastCompleted: CAP8.2`, `nextTicket: GATE-G48`, `chainTip` unchanged `claude/harnessharness-cap8`).
- **Disk:** 20–28 GiB free during the run. VD-2 and the GATE-G47 builds used scratch worktrees (about 575 MiB each), removed afterwards. Scratch lived in the session scratchpad, apart from the guard's and validator's `TMPDIR`s, each removed by exact path.

## PR, CI and the stack read (BM-CI-01; CAP8.1's AC-7 leg)

- **PR:** [#517](https://github.com/SteveVitali/HarnessHarness/pull/517), "CAP8.1 + CAP8.2: Round-8 gap analysis and closure", opened 2026-12-23T20:02:51Z against `main` from `claude/harnessharness-cap8` at head `9b43d3aaa889954d793fd5088942df21482e23c7`. It is one PR for both rows, never merged (`mergePolicy: OPERATOR`).
- **CI at `9b43d3aa`** (run 51425894120, read 2026-12-23T20:36:28Z with `gh pr checks 517`): **4 of 4 SUCCESS**.
  - cargo-deny: 20:03:02Z–20:03:47Z.
  - gitleaks (full history + PR diff): 20:03:12Z–20:03:57Z.
  - build · test · fmt · drift, ubuntu-latest: 20:03:17Z–20:26:59Z.
  - build · test · fmt · drift, macos-latest: 20:02:58Z–20:36:07Z.
- **Stack read** (2026-12-23T20:36:28Z, `gh pr list --state open`): one open PR, #517 itself (`claude/harnessharness-cap8` → `main`, head `9b43d3aa`, mergeable). The PR before it in the stack, #516, merged as `c1f6aa8d`. CAP8.1's AC-7 leg, owed at PR open (its run ledger § AC-7 and its gap analysis § 10), is discharged by this read: the stack is one PR, and its CI is green at the CAP8.2 close head.
- This section lands as a follow-up records-only commit, together with the exact content-commit time in the Evidence log. The follow-up head's CI is read after the push and reported to the coordinator.
