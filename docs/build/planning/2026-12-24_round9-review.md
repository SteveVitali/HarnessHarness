# Round 9 — Phase-4 adversarial split review (decompose-spec)

**Status:** review record, written 2026-12-24T05:23Z by a fresh-context reviewer (Claude Code sub-agent, Opus 5.5) who did not author the plan, under `decompose-spec` Phase 4. Scope: branch `claude/harnessharness-r9-plan` at `488f3843`, read-only; this file is the only write, and it is uncommitted. It answers no gate and dispositions no DEFERRALS row. Line numbers are at `488f3843`. The planner records a disposition for each finding in the decomposition record's `## Phase-4 review record` and in the manifest's `### Round 9 decomposition decisions`.

## Verdict

**Accept with fixes.** There are 23 findings: 1 blocker, 8 major, 9 minor and 5 nit.

The partition holds up. The two tracks match the operator's scope row. Coverage is exact. No row has a forward dependency, no gate is pre-answered, the skeletons carry no run line, the validator reports 0 violations, and the planner's guard finding reproduces. The fixes are mostly contract text. Two of them change structure:

- R9.8 moves off Track 2's critical path (F-06).
- R9.2 may run before R9.1 (F-10).

Fix F-01 to F-09 before GATE-G50 is presented. F-01 must be fixed before R9.2 dispatches in any case. Fix the minor and nit findings, or record each one as a conscious tradeoff.

## 1. What was checked, and how

- **Validator.** `check-build-memory.sh .` reported `✓ no violations (75 warning(s))`. No warning names rows 402–426. The one warning that mentions GATE-G50 is the legacy `nextTicket`-vs-`GATE-G1` warning.
- **Guard, stock checker.** The command was `TMPDIR=<scratch> AGENT_SKILLS_ROOT=… bash docs/build/tools/check-supplement-guard.sh`. It reported `hh-supplement-guard/1 v1.3.0 — verdict PASS` and `route: HOLD — gate GATE-G50 pending — RETURN PASS`. The counts were `active_round_rows` 25, `chain_rows` 531, `stock_violations` 0 and `stock_warnings` 75, and every warning was classified by a dated baseline amendment.
- **Guard inertness.** I reproduced it in a scratch copy of `docs/` (without `docs/build/reports` and `logs`) and ran the guard with `--no-checker`. I made three edits:
  1. deleted HUMAN-H35's `**Owner:**` line;
  2. renamed GATE-G53's `quote id` and `hard-cap formula` fields;
  3. turned R9.11 into `Kind: ticket` with a `Run:` line while GATE-G53 is PENDING.
  
  The guard still returned `verdict PASS` with the same route. The stock validator, run on the same copy, flagged none of the three edits; its only violation came from the missing `logs/` directory I excluded. The cause in code: `run()` calls `check_markers`, `check_window`, `check_acts` and `check_inputs` only under `active_round == ROUND6` or `== ROUND8` (`supplement_guard.py:2054`, `:2062`).
- **Fixture batteries at the registered tree, in scratch TMPDIRs.** The supplement guard returned `111 accepted/rejected as expected, 0 failures`. The dispatch driver returned `23 passed, 0 failures`.
- **Coverage.**
  - The coverage JSON holds 26 unique ids: 14 mapped and 12 deferred. Its 17 DF rows are unique, and the JSON agrees with the md.
  - The 26 equal the GATE-G48 rulings block's not-satisfied set: 12 WAIVED, 13 PARTIAL and 1 AT-RISK-INTEGRATION.
  - `bash scripts/deferrals-open.sh` lists the same 17 rows.
  - REQ-LA-216…229 are all `MET` in `docs/build/reports/round8/COVERAGE_MATRIX.csv`.
- **Record hygiene.**
  - DEFERRALS: 17 rows changed. A script confirmed that each change is a prepend to the status cell only, with no other cell or line changed.
  - Manifest: +83/−0.
  - LEDGER: the CURRENT STATE edits (`nextTicket`, `dispatchTarget`, `round`, `updatedAt`) and the new `## PHASE LOG — Round 9`. The only two new GATE DECISIONS rows are the operator's, from commit `d71075ab`. No planner-written decision or pre-authorization row exists.
- **Ordering.** A script over rows 402–426 found that every `Depends on` id lands earlier, and that there are no cycles.
- **Disk.** Free space was 28.0 GiB at the start of this review and 23.5 GiB at 05:19Z; other sessions were running. No `target/` exists in `/Users/stevenvitali/MetaHarness-harnessharness-r8` (the LEDGER `buildWorktree`) or in any other HH worktree.
- **Harvest.** I did not open the tarball and printed no member body. Every member path and hash I used comes from the committed `docs/build/reports/compute/harvest/dx1-dx1-gate-g49/MANIFEST.sha256`.

## 2. Findings

| # | sev | finding | files |
|---|---|---|---|
| F-01 | blocker | R9.2 forbids committing a harvest secret, but nothing stops it printing one | 404 |
| F-02 | major | R9.2's Load list omits the method of record and the direct precedent, and "do not re-read others" bars finding them | 404 |
| F-03 | major | The coverage register is pinned at GATE-G50, but the plan requires edits to it later | 403, 413, 410, coverage md/json, planning §4 |
| F-04 | major | "One Status parser" is split across R9.1, R9.5 and CAP9.1, and the guard's own parsers are outside R9.5's scope | 407, 403, 423, manifest l.958, planning §4 |
| F-05 | major | Fleshing triggers disagree between headers and banners, and R9.1's skeleton rule misses R9.10 and R9.12 | 414, 419, 416, 403, manifest l.94, l.931 |
| F-06 | major | R9.8 (GH-7) and R9.7 sit on Track 2's critical path, and GH-7 would run while the stack is open | manifest chain, 412, 413, 410, 423 |
| F-07 | major | R9.6 assumes a `target/` that does not exist, and its investigation has no bound | 408 |
| F-08 | major | GATE-G53 departs from the GATE-G46/G49 shape, and the dataset act has no gate | 416, 419, 415 |
| F-09 | major | GATE-G52 item 2 rests on a stale premise | 410, coverage md/json |
| F-10 | minor | Run R9.2 before R9.1 | 402, 403, 404, manifest |
| F-11 | minor | HUMAN-H37's decline path contradicts itself | manifest l.801, planning l.102, 409, 416 |
| F-12 | minor | Ownership of the gap-analysis version, the `external` draft and the GATE-G54 readout is stated conditionally | manifest l.958, planning §4, 411, 419, 420 |
| F-13 | minor | R9.9 is over-factored and runs at the wrong effort | 413, manifest l.1623, planning §7 |
| F-14 | minor | R9.1 deliverable 4 changes a preflight that operator ruling OQ-2 froze | 403, 402 |
| F-15 | minor | The readout effort reading conflicts with which rows draft the readouts | manifest l.1623, planning §7 |
| F-16 | minor | GATE-G51 lacks a correction option and a "no fix" option | 409, 402 |
| F-17 | minor | R9.4: wrong record name, claims-register path, ADR-0508 note, CI | 406 |
| F-18 | minor | R9.8's "read-only scratch repository" needs external writes | 410, 412, planning l.64 |
| F-19 | nit | Two more `Err(_) => break` test files need classifying | 408 |
| F-20 | nit | Skeletons R9.8–R9.12 have no `Public surface:` line | 412–419 |
| F-21 | nit | GATE-G50 is silent on when the registration PR merges and on re-pinning the base | 402 |
| F-22 | nit | No one owns ADR-0499's revisit-trigger note | manifest l.999 |
| F-23 | nit | R9.3 is the heaviest row; make its seam a stop point | 405 |

### F-01 · blocker · R9.2 forbids committing a harvest secret, but nothing stops it printing one

**Evidence.**
- The out-of-scope clause bans `hf_` values only "in a committed file" (404:58). AC-3 checks only the new files (404:66).
- The Load list prescribes `tar -xzOf <tar> <member> | …` with a byte bound, and no filter (404:45). Nothing governs what a read prints to the worker's terminal and transcript.
- Every slot's harvest holds task and solution bodies. The committed MANIFEST lists `staging/tests/test.sh`, `staging/tests/test_outputs.py`, `staging/solution/solve.sh`, `native-log/mini-swe-agent.trajectory.json` and `collect/test-stdout.txt` for each slot. These are the files most likely to carry the TB-2.1 fixture `hf_` values:
  - the ruled dataset scan counts 2,730 `pattern:hf_token` hits (`docs/build/reports/archive/2026-12-07-ruled-dataset-scan-18191dc1.json`, `secret.hits_by_detector`);
  - `scripts/secret-scan/benchmark-fixtures.json` registers five `hf_token` fixtures (FX-TB21-01…05).
- AC-3's overlap check names `instruction.md`, which is not a harvest member of these slots. As written, it invites opening task bodies.
- AC-3's scanner, `target/debug/hh-secret-scan`, does not exist, because there is no `target/`. `scripts/check-gce-backend.sh:292-293` builds `-p hharness-secrets --bins` on demand, which would be an unplanned cold build in a records-only row.

**Fix (404).** Add a read discipline under Load and Operating clauses:
1. Every harvest read pipes through one redaction filter, covering the scanner's detector classes, before anything reaches the terminal. At minimum, `hf_[A-Za-z0-9]{8,}` becomes `hf_<redacted>`, and the github, openai, aws and pem shapes are covered too. The run ledger records the filter's command shape.
2. Task, solution, test and trajectory members are never displayed. Facts come from them only through a script that prints hashes, counts or exit codes.
3. AC-3's overlap check is that script. It runs against `staging/tests/*`, `staging/solution/*` and the task text inside the trajectory, prints a count, and no longer names `instruction.md`.
4. The scanner build uses a scratch `CARGO_TARGET_DIR`, with free space read before and after and the directory removed by exact path. Otherwise, the row relies on CI's gitleaks plus a filter-based local scan.
5. New AC: the run ledger, the PR record and every quoted command output contain no unredacted detector hit, and the scanner is clean over those files.

### F-02 · major · R9.2's Load list omits the method of record and the direct precedent

**Evidence.**
- "Load (read these — do not re-read others)" (404:39) omits five groups of sources:
  1. R6.51's runtime verify-host derivation: `crates/hh-runner/src/verify_hosts.rs`, `crates/hh-runner/src/bin/fp_verify_hosts.rs` and `scripts/egress-conformance/runtime-verify.sh` (`hh-verify-host-derivation/1`; it separates verify-phase hosts from `non_verify_denies` and `unattributed_denies`; DF-R6.45l-1 is DONE).
  2. The epoch-4→5 amendment, which resolved this exact cause string from runtime-observed hosts. Leg 6 of `scripts/check-fp-allowlist-amendment-epoch5.sh` asserts `verifier_unavailable:bootstrap:egress_denied` on smoke1's cells. See also `docs/build/reports/smoke/2026-11-16-smoke1.json` and `docs/build/reports/2026-11-16-fp-w1-q-x55-amendment-epoch5.md`.
  3. `docs/build/reports/2026-12-16-gap-dx1-egress-allowlist-amendment-epoch6.md`.
  4. The first window, `docs/build/reports/2026-12-21-gap-dx1-window.json`, where the same 16 slots ended `withheld{infra}`.
  5. `2026-12-22-gap-dx1-g49-flag-analysis.json` and `…-g49-disclosures.json`.
- Why it matters. Read from committed records only:
  - The epoch-5 and epoch-6 freezes have equal `list.verify` sets (ADR-0498 decision 3), and neither contains a Hugging Face host.
  - Arm A's slot docs list `huggingface.co`, `hf.co` and `cdn-lfs*.hf.co` among their denied hosts. Arm B (`agent_open`) allows `huggingface.co`.
  - In the committed `MANIFEST.sha256`, every arm-A slot has a `collect/reward.txt` in both the primary attempt and the `attempt-1` regrade. All 16 of those files hash to `sha256("0\n")`, and arm B's 16 hash to `sha256("1\n")`.
  
  So the question R9.2 must answer is which phase the denials belong to: the agent phase or the verify phase. R6.51's derivation exists to make exactly that attribution. This is a feasibility observation of mine, made from hashes only. It is not evidence for any claim, and R9.2 should reach its own reading.
- Re-deriving the attribution by hand would create a second implementation (CC1).

**Fix (404).**
- Add the sources above to Load.
- Name R6.51's derivation as the method of record. If `fp_verify_hosts` accepts the harvest layout, run it offline over the 16 slots (scratch target, free space read, directory removed by exact path). Otherwise, apply the attribution rules in `verify_hosts.rs` and say so.
- In deliverable 3, name the first window and the smoke1/epoch-5 precedent.

### F-03 · major · The coverage register is pinned at GATE-G50, but the plan requires edits to it later

**Evidence.**
- What is pinned:
  - R9.1 reads the plan "at the sha256 GATE-G50 records" (403:47).
  - R9.1's AC-4 says a one-byte change after GATE-G50 must produce a digest or plan diagnostic (403:66).
  - The coverage register calls itself "frozen by sha256 at GATE-G50" (coverage md l.3).
- What the plan requires afterwards:
  - R9.9 extends "the Round-9 coverage register … to own them" (413:21).
  - A GATE-G52 ruling "moves its DF row to the coverage register's deferred-beyond-Round-9 table" (410:40; coverage md l.73).
  - CAP9.1 seam-hunts "the planning record § 4", and later inserts cannot extend it without editing a pinned file.
- `check_coverage8` runs in every round. No row checks how the REQ-L ids R9.9 appends interact with it.
- Implemented literally, R9.1 turns the first legitimate extension into a guard error that stops routing.

**Fix.**
- R9.1 (403) owns the extension path. The base files stay frozen, and one append-only amendments record sits beside them. Each entry carries its date, the gate or insert that authorizes it, the change, and the previous entry's sha256. The guard reads the base and the amendments together.
- Reword AC-4: a byte change to a frozen base file fails; an amendment that cites no PASSED gate or landed insert fails; a valid amendment passes.
- Add a fixture: an id appended through the amendment record does not trip the Round-8 register legs.
- R9.9 (or the insert, per F-13), the GATE-G52 follow-up and later inserts append amendments. CAP9.1 (423) reads the base plus the amendments.
- Also update 413, 410, the coverage md and json (rules, status), planning §4, and § 12 items 7 and 9.

### F-04 · major · "One Status parser" is split across R9.1, R9.5 and CAP9.1

**Evidence.**
- The manifest (l.958) and planning §4 (l.58) make R9.5 the owner of "the one readout-`Status:`/GATE DECISIONS parser".
- CAP8.1's seam hunt records the duplicates as consumer-side copies of R8.1's owned act-readout semantics (`CAPSTONE_GAP_ANALYSIS.md:151`).
- More parsers exist than R9.5 covers. The guard parses `^Status:` itself (`supplement_guard.py:1385`, `:1671`, `:1683`), and so does the hunter (`cap6_gap_hunt.py:181`). R9.5's Load and item 1d (407:40, 407:49) cover only `publication.py:474`, `claims/trace.py:186-188` and `changelog-candidates.py:55`.
- Two other rows touch the same decision: R9.1, which comes earlier, edits the guard's readout legs, and CAP9.1, which comes later, generalizes the hunter.
- The regexes disagree today: `changelog-candidates.py` accepts bolded tokens, and `trace.py` matches only PASSED|SIGNED.
- As written, R9.5 can add a fourth parser module rather than leave one.

**Fix.** Decide the owner now. The recommended split:
- R9.5 lifts the guard's readout-`Status:` and GATE DECISIONS reading into one stdlib module in `docs/build/tools/`, following the `relocation.py` pattern that `scripts/` already imports.
- The guard and the hunter call that module, with both fixture batteries unchanged, and the three `scripts/` consumers move onto it.
- R9.1 adds no new `Status:` regex.
- CAP9.1's profile consumes the module.

Add `supplement_guard.py`, `cap6_gap_hunt.py` and both batteries to 407's Load and ACs. Update the manifest's shared-decisions line, planning §4, and the out-of-scope list in 403.

### F-05 · major · Fleshing triggers disagree, and R9.1's skeleton rule keys on `Depends on`

**Evidence.**
- R9.12: its header says "HUMAN-H36 recorded DONE before fleshing" (419:14), while its banner says "written after GATE-G53 (fleshed with R9.11, run after HUMAN-H36)" (419:17).
- R9.10: its header says "GATE-G51 PASSED and R9.9 landed before fleshing" (414:14), while GATE-G51 item 6 has one insert flesh both R9.9 and R9.10 (409:45).
- HUMAN checklists: manifest l.94 says they are "fixed by the scoped insert after GATE-G51", while HUMAN-H36 and HUMAN-H37 say "the insert that fleshes R9.11" (418:26, 422:26).
- GATE-G53's thresholds are "pre-registered only once R9.10's quote record exists, by the scoped insert that fleshes R9.10" (416:24), but that insert comes before the quote exists. Manifest l.931 says instead "at the inserts that follow R9.10's quote".
- R9.1 deliverable 1 (403:47) defines paid bodies as "Round-9 skeleton rows whose `Depends on` names a gate". Two consequences:
  - R9.10 (Depends on R9.9) and R9.12 (Depends on HUMAN-H36, R9.7) fall outside the rule, so a body fleshed before its gate would pass.
  - The rule labels follow-ups that spend nothing (R9.7, R9.8, R9.9, R9.13) as paid.
- Integrity. R8.37's fold contract existed at registration, before its window ran. A fold fleshed after HUMAN-H36 would be written after the outcomes are sealed and readable.

**Fix.**
- R9.12 is fleshed with R9.11 at the post-G53 insert, before any subject runs; align its header with its banner (419).
- R9.10 is fleshed with R9.9 at the post-G51 insert (414).
- Align manifest l.94.
- R9.10's readout draft fills GATE-G53's numeric values from its quote, with a dated note on the marker before presentation, as in GATE-G49's revision note (416; manifest l.931).
- R9.1 (403) reads each skeleton's fleshing gate from its BM-TICKET-03 banner (`the body is written after **GATE-Gnn**`). It reports `paid-body` only for the row whose live stage names the spend gate (R9.11), and a distinct code such as `skeleton-body` for the rest. Add a fixture for R9.10.

### F-06 · major · R9.8 and R9.7 sit on Track 2's critical path, and GH-7 would run mid-stack

**Evidence.**
- The chain links Track 2 to Track 1's follow-ups: R9.9 Depends on GATE-G51 and R9.8 (413:13); R9.8 Depends on GATE-G52 and R9.7 (412:13); GATE-G52 Depends on GATE-G51 (410:14).
- If GATE-G52 rules R9.8 should run, it verifies out-of-chain tooling and then changes repository merge behaviour (412:22). That would happen while Round 9's stack is open: `mergePolicy: OPERATOR`, with the merge checkpoint at HUMAN-H37 (422:35). That is the stacked-PR exposure GH-7's precondition exists to prevent.
- R9.7 may carry a data act over 220 stores (410:34).
- If either row stalls, the paid re-run stalls with it, and Track 1's follow-ups wait on the re-run design ruling.

**Fix.**
- Move R9.8 after HUMAN-H37, for example as a `422a` row, so that GH-7 runs on a merged stack. CAP9.1 already Depends on R9.8 (423:14).
- R9.9 Depends on GATE-G51 and R9.7.
- Drop GATE-G52's dependency on GATE-G51. The two gates can still be presented together, and item 5 can be ruled conditionally.
- If R9.7 carries the data act, the post-GATE-G52 insert may place R9.7 just before R9.12.
- Files: manifest chain table, 412 (resequenced), 413, 410, 423, planning §5.

### F-07 · major · R9.6 assumes a `target/` that does not exist, and its investigation has no bound

**Evidence.**
- The contract says "reuse the existing `target/` (incremental builds only; no `cargo clean`, no second target directory…)" (408:80). No `target/` exists in the build worktree.
- Free space was 23.5 GiB at 05:19Z, against a 15 GiB floor.
- A workspace target measured about 13 GiB in R8.32 (run ledger l.318). R8.31 records 17.5 GiB for a clone with its target (l.135).
- A cold `cargo test -p` across the five touched packages (hh-embed, hh-gateway, hh-mcp-lab, hh-env, hh-hosting), plus a conditional `check-removability.sh` (408:62), can cross the floor partway through a build. The contract checks free space only "before each build".
- Deliverables 2 and 3 (408:47-48) set no attempt or time bound, and offer no "not reproduced" outcome. AC-2 (408:60) requires a recorded reproduction.

**Fix (408).**
- Disk plan:
  - Use one scratch `CARGO_TARGET_DIR`, never the worktree's.
  - Build packages one at a time.
  - Poll free space during builds, and stop at the floor plus a margin, for example 18 GiB.
  - Remove the directory by exact path at close.
  - Run `check-removability.sh` only above a stated free-space line; otherwise leave it to CI.
  - Take cross-platform evidence from CI's two legs.
- Bounded reproduction: N attempts of T minutes each, at a recorded load. Add a third outcome: not reproduced within the bound. That outcome records a dated note on the DF row and a follow-up row with candidate causes, and claims no fix.
- Land deliverable 1 as its own commit first, so a stalled investigation leaves it intact.

### F-08 · major · GATE-G53 departs from the GATE-G46/G49 shape, and the dataset act has no gate

**Evidence.**
- Round 8's spend gate authorized the window and DS-2 together (391: "DX1 spend gate (+ DS-2 act)"). DS-2 and DS-2b ran in R8.37 after the integrity review (394, dated note 2026-12-21T19:53:02Z).
- GATE-G53's fixed items (416:34-39) include no dataset act.
- R9.12 runs "the dataset acts the ruling names" (419:22) but names no ruling.
- HUMAN-H35 asks for `HF_WRITE_TOKEN` (415:34).
- So a public Hugging Face write has no gate item, and R9.12 is not marked as a public-surface row.
- GATE-G53 also lacks three items GATE-G49 had (393b items 2, 3 and 6):
  - the compute project created or restored only after the operator's answer (HUMAN-H35 records it before the gate, 415:36);
  - a billing read at presentation;
  - the rule that "a quote that differs from the records the pre-registration pins is a pre-registration change".

**Fix.**
- Add four fixed items to 416:
  1. the dataset acts as frozen act rows with per-act confirmation, or "none";
  2. the project created or restored by the coordinator only after the operator's answer, and deleted on a decline;
  3. a read-only billing read at presentation;
  4. the quote/pre-registration consistency rule.
- R9.12 (419) cites the dataset-act item and carries `Public surface: yes (the dataset, if the act runs)`.
- HUMAN-H35's project item (415) reads "named; created or restored only after GATE-G53's answer".

### F-09 · major · GATE-G52 item 2 rests on a stale premise

**Evidence.**
- Item 2 says "the levels record is not a site input" (410:35). But `scripts/site/config/inputs.json` pins it as `p4-levels-gen3` → `docs/build/reports/2026-11-21-fp-p4-levels-gen3.json`, added by R8.23 commit C `a882b2af` on 2026-12-08.
- CAP8.1 records the residual as "baseline-name template and claims check not built; exit row R8.23 landed without it" (`CAPSTONE_GAP_ANALYSIS.md:47`).
- So option (c), "bind the levels record as a site input", is already done. The option the row's exit actually needs is missing: a `p4c.*@2` template slot over the pinned record, plus check-site's `sentences` leg, with no `inputs.json` change.
- The coverage md note (l.55) lists yet another set of options.
- Item 1 does not say where the 220 r5c stores are, or what the act's spend basis is. `~/hh-retained/p4c-completion` is local, which would make the act offline and USD 0.

**Fix.**
- Rewrite item 2's premise and options (410):
  - (a) a template slot and `sentences` leg over the pinned record: site code and `sentences.json`, a public surface, no input change;
  - (b) a rewording by amendment and ADR;
  - (c) stay PARTIAL.
- Note that a parity experiment is out of Round 9 (manifest, Out of scope, Round 9).
- In item 1, state where the stores are and that the act is offline at USD 0, or else that it needs its own spend item.
- Align the DF-R8.10-1 note in the coverage md and json.

### F-10 · minor · Run R9.2 before R9.1

**Evidence.**
- R9.2 is records-only and offline, and it touches no marker, paid body or `inputs.json` (404:17-21, 404:67). None of R9.1's legs protects it.
- The 1.3.0 guard already routes the round (§ 1).
- R9.1 still matters before R9.3, because the inputs leg is the one leg that protects Track-1 rows.
- GATE-G50 option (c) moves R9.1 "by a dated manifest line" (403:89). Without resequencing a file, that move breaks the rule that lexical order is chain order.

**Fix.**
- Add option (d) to GATE-G50 item 5, recommended: R9.2, then R9.1, then Track 1. Item 6 scopes the bootstrap authorization to R9.2 and R9.1, in that order.
- Resequence before the registration PR merges, for example by swapping 403 and 404; nothing has run yet. R9.1 AC-1's after-boundary route becomes `DISPATCH — R9.3`.
- Files: 402, 403, 404, manifest, planning §5.

### F-11 · minor · HUMAN-H37's decline path contradicts itself

**Evidence.** Four places make HUMAN-H37 `unused{dx1_rerun_declined}`: manifest l.801, planning l.102, GATE-G51 l.15 and l.41, and GATE-G53 l.39. Two places keep its merge checkpoint: manifest l.94 and 422:26. CAP9.1 Depends on HUMAN-H37 (423:14), and CAP9.2's VD reads the merged tip.

**Fix.** Use one wording everywhere: rows 413–419 take `unused{dx1_rerun_declined}`; HUMAN-H37's billing items read `n/a{dx1_rerun_declined}`, and its merge checkpoint stays.

### F-12 · minor · Ownership of the gap-analysis version, the `external` draft and the GATE-G54 readout is stated conditionally

**Evidence.** Manifest l.958 and planning l.60 say "the earlier of R9.7 and R9.12 to land mints the version … one `external` draft per batch, minted by the last". GATE-G54's readout is "drafted by the row that mints the drafts" (420:17). Chain order already puts R9.7 before R9.12, so ownership can be stated outright.

**Fix.** R9.7 mints the next `hh-gap-extract/1` and `hh-gap-analysis/1` version if and only if GATE-G52 item 1 authorizes it, and R9.12 builds on it. The `external` draft and the GATE-G54 readout belong to R9.12, or to R9.7 if and only if GATE-G51 declined the re-run. Files: manifest, planning §4, 411, 419, 420.

### F-13 · minor · R9.9 is over-factored and runs at the wrong effort

**Evidence.**
- One xhigh insert fleshes both R9.9 and R9.10 (409:45).
- R9.10's contract must cite the re-run ids, so that insert already has to fix the amendment's ids and content. That leaves R9.9 (413:21; "insert xhigh · run high", planning l.83) to transcribe them at high effort.
- A spec amendment is spec synthesis, which the operator put at xhigh (worker row, 2026-12-24T04:04:19Z).
- R9.9 also sits behind R9.8 (F-06).

**Fix.** Have the post-GATE-G51 insert write the amendment, the ADR and the coverage amendment itself (docs only, with its fresh-context review), and give R9.9 `unused{amendment_in_insert}`. Alternatively, keep R9.9 and run it at xhigh, citing the operator's words.

### F-14 · minor · R9.1 deliverable 4 changes a preflight that operator ruling OQ-2 froze

**Evidence.**
- Deliverable 4 (403:50) edits `dispatch_driver.py`'s `step_dispatch_target`. Round-8 operator ruling OQ-2 kept that preflight unchanged (346:60, 346:69, AC-14 at 346:102; GATE-G40 item 9).
- The driver is not on Round 9's dispatch route. Round 9 dispatches on the guard's `PASS` plus `DISPATCH — <id>`, and no run ledger invokes `dispatch-driver.sh plan`.
- Its battery is green at the registered tree (23/23), because the era synthesis pins `dispatchTarget: subagent`.

**Fix (403, 402).** Drop deliverable 4 and the driver half of AC-5. R9.1's ADR records that the driver stays the Round-5 subagent proof. If the planner wants the change, make it a GATE-G50 item.

### F-15 · minor · The readout effort reading conflicts with which rows draft the readouts

**Evidence.** Manifest l.1623 and planning §7 put "the readouts of GATE-G52…G55 drafted at presentation" at xhigh. But three of those readouts are drafted inside tickets that run at high: GATE-G53's by R9.10 (416:17), GATE-G54's by the drafting row (420:17) and GATE-G55's by CAP9.2 (425:17).

**Fix.** State that a readout drafted inside a ticket runs at that ticket's effort. Coordinator-drafted readouts (GATE-G50, GATE-G51's design note, GATE-G52) and every insert run at xhigh. Alternatively, the coordinator finalizes GATE-G53 to G55 at xhigh before presentation.

### F-16 · minor · GATE-G51 lacks a correction option and a "no fix" option

**Evidence.**
- Item 3 (409:42) presupposes that a fix exists with the task bytes unchanged.
- Item 5 (409:44) keeps the Round-8 records "frozen and published as they are". It has no option for a dated correction if R9.2 labels the settlement path `established`.
- The planner introduced the "benchmark task bytes stay identical" invariant (manifest l.973); no operator row states it.

**Fix.**
- Item 3 adds an option: no fix exists under that invariant, which leads to 2(d) or to a disclosed design change.
- Item 5 adds an option: a dated correction record beside the frozen Round-8 records, published through the Round-9 batch (RI-01, RI-05).
- GATE-G50 item 2, or GATE-G51, asks the operator to confirm the invariant.

### F-17 · minor · R9.4: wrong record name, claims-register path, ADR-0508 note, CI

**Evidence.**
- Deliverable 4 (406:51) names `2026-12-22-gap-dx1-g49-results.json`. The published record and site input is `…-g49-results-disclosed.json`: it is `dx1-results` in `inputs.json`, and `docs/results/README.md:38` links it.
- The phase-records table sits between `<!-- history:begin -->` markers with `cl:` claim markers. A new row therefore probably needs a claims-register row under `scripts/claims/`, which is not in R9.4's surface list (406:21).
- ADR-0508's revisit trigger includes "when the Round-9 byte-identity check lands" (l.40), and its decision 3 says the check runs "in a run record and in CI" (l.26). AC-1 (406:62) does not mention CI.

**Fix (406).** Cite the disclosed record, or both records with the reason. Add `scripts/claims/` to the surface list if a register row is needed. Require a dated ADR-0508 note when the check lands, and name the CI step in AC-1.

### F-18 · minor · R9.8's "read-only scratch repository" needs external writes

**Evidence.** R9.8 and planning l.64 describe a "read-only, scratch repository" (412:22). GitHub's `deleteBranchOnMerge` on stacked PRs can only be exercised in a real GitHub repository: creating it, pushing branches, opening and merging PRs, and deleting it. All of those are external writes.

**Fix.** GATE-G52 item 4 names those acts as frozen act rows with confirmation, or names a local-only emulation and states its limits. Drop "read-only" from R9.8's scope.

### F-19 · nit · Two more `Err(_) => break` test files need classifying

`crates/hh-embed/tests/r4_7e.rs` and `crates/hh-env/tests/r6_45.rs` also carry `Err(_) => break`. R9.6 should classify both (HTTP reader or not) in its run ledger, so that CAP9.1's seam hunt does not reopen DF-R8.21a-1.

### F-20 · nit · Skeletons R9.8–R9.12 have no `Public surface:` line

R9.7 and R9.13 carry one. Add `Public surface: set at insert` to the others, so that R9.1's legs and the merge rule have a field to read.

### F-21 · nit · GATE-G50 is silent on when the registration PR merges and on re-pinning the base

GATE-G50 does not say whether the registration PR merges before presentation, as GATE-G40's OQ-1 required. It also does not say whether `buildBranchBase` and `pinnedBaseSha` are re-pinned for Round 9; they still hold Round 8's `claude/harnessharness-r8` and `001490c1…`. Add both to item 1 or item 6.

### F-22 · nit · No one owns ADR-0499's revisit-trigger note

ADR-0499's revisit trigger fires at Round 9's first public-surface merge: "Reopen this ADR if a change merged before the posts touches a public surface" (l.38). The manifest answers it "by the hold rule" (l.999) but names no one to write the dated note. The precedent is the coordinator's addendum for R8.35 (ADR-0499 l.29). Assign the note to the coordinator at that merge, with a check in CAP9.1's RI re-check.

### F-23 · nit · R9.3 is the heaviest row; make its seam a stop point

R9.3's Load list is about 600 KB, roughly 150K tokens, before any battery output. It has 135 `mutate`/`pmut`/`r815` call sites, any of which may turn out to be passing silently, and it captures pages in both themes. Make its declared seam (405:99) a stop point once the working set passes about 200K tokens, instead of splitting only on a measured overflow.

## 3. The planner's § 12 questions

1. **Should R9.6 combine the deterministic fix with the investigation?** Keep it as one row. Splitting would add a second cold build on a host with about 8 GiB above the floor. Apply F-07, and land deliverable 1 as its own commit first.
2. **DF-CAP8.1-6 in R9.5 rather than R9.3?** Keep it in R9.5. R9.3 changes rendered bytes on purpose, so R9.5's page-by-page A/B identity check against R9.4's tip only means something in a row that changes none. Widen R9.5's scope per F-04.
3. **DF-R8.29-2 and DF-R8.34-2 riding with R9.3?** Agree. DF-R8.34-2's earlier trigger stands "whichever comes first": "the next ticket after the pause that touches `scripts/ci/`". R9.1 edits only `docs/build/`, so R9.3 is that ticket. F-10 does not change this.
4. **The two decision gates after Track 1?** Keep GATE-G51 and GATE-G52 together after R9.6, so Track 1 never stalls. In addition:
   - run R9.2 first (F-10);
   - present GATE-G51 as soon as R9.2 lands, since a decision recorded early lands the gate when the chain reaches it;
   - drop GATE-G52's dependency on GATE-G51;
   - move R9.8 off Track 2's path (F-06).
5. **GATE-G52 bundles four decisions?** Keep one marker with separate items, and correct item 2 (F-09). If both the DF-R8.16-1 data act and the DF-R8.10 template work are authorized, R9.7's insert should split R9.7: they touch different files, involve different acts and have different acceptance.
6. **Do the HUMAN and GATE skeleton markers carry enough to be guarded?** On form, yes:
   - the four HUMAN fields match the guard's regexes (`supplement_guard.py:1374-1377`) on HUMAN-H35 to H37;
   - the four REQ-XH-004 names match `SPEND_READOUT_FIELDS6` (l.140–145) on 416:34.
   
   On substance, no: see GATE-G53 (F-08) and the fleshing triggers (F-05).
7. **The Round-9 frozen source for gate-criterion quotes?** Leave the mechanism to R9.1, but bind it now to a frozen base plus an append-only amendments record (F-03). Check quotes against the authority GATE DECISIONS rows, by timestamp, and against the launch spec at its digest. Extend the criterion leg from `> |` table rows (l.1353) to `> "…"` quote lines, because that is how every Round-9 marker quotes.
8. **CAP9.1 owning four ids as verdict-only?** Agree. R9.4's DONE disposition of DF-CAP8.1-3 should cite `f9e2d4a2` for the DOC8.1 part and its own commit for the byte leg, and state no verdict on the four ids.
9. **No Round-9 register of new ids?** Keep the REQ-L matcher, with no new supplement. R9.1 binds the coverage JSON plus its amendments. New ids enter only through the amendment record and the spec's amendment register, and one fixture proves the Round-8 legs ignore them (F-03).

**Is R9.1 first right, and is its contract right-sized?** R9.1 belongs ahead of Track 1 and every skeleton, but not ahead of R9.2 (F-10). With F-03, F-04, F-05 and F-14 applied, its contract stays size M. The tool code and README it loads come to about 190 KB.

**Can R9.2 do its job?** It is read-only and makes no fix, and its evidence labels and re-run implications are well specified. With F-01 and F-02 applied, it can answer the question: the committed records alone already narrow it to which phase each egress denial belongs to.

## 4. Working-set estimates (rule 1: about 350K tokens or less)

These are estimates. The basis is the byte sizes of the files each contract loads, at about 4 bytes per token, plus the implement-spec passes.

| row | basis | estimate | note |
|---|---|---|---|
| R9.1 | guard, driver and README ≈ 190 KB; fixtures read by case | 120–180K | fits |
| R9.2 | window record 156 KB read by member; records; bounded harvest reads | 150–250K | fits only with the byte bound and no trajectory reads |
| R9.3 | Load ≈ 600 KB; battery output; page captures | 250–350K | closest to the ceiling (F-23) |
| R9.4 | small | < 150K | fits |
| R9.5 | Load ≈ 390 KB; A/B build diffs; F-04 adds the guard by symbol | 200–300K | fits |
| R9.6 | Rust tests and `http.rs` ≈ 400 KB; product code by symbol; cargo output | 200–300K | fits once bounded (F-07) |
| CAP9.1, CAP9.2, DOC9.1 | the CAP8.1, CAP8.2 and DOC8.1 precedents | — | fit; CAP9.1 may fan out read-only |

## 5. Checked and held

- **Out of scope.** No row schedules a post, a Terminus-2 block, an HF re-pin, or a change to the Round-8 register or to the frozen GAP-DX1 records. The DF-R8.10-1 experiment appears only as a routed option.
- **Gates.** All six markers are PENDING with no pre-signed readout. A pending gate is RETURN PASS throughout.
- **Spend.** Only GATE-G53 authorizes spend, and registration sets no envelope. The gaps are the project timing (F-08) and GATE-G52 item 1's spend basis (F-09).
- **Public surface.** R9.3, R9.4, R9.5, R9.13 and DOC9.1 are marked. The gaps are F-08 and F-20.
- **Signed records.** No row edits one. R9.5 item 1g keeps the `disclosures` member, R9.4 makes no README change, and R9.13 lands its records byte-equal to their signed drafts.
- **Round-8 GAP-DX1 shape.** The Track-2 block follows it: R8.34/R8.35 → HUMAN-H26 → GATE-G46 → R8.36 → HUMAN-H27 → R8.37 → GATE-G47 → R8.38 → HUMAN-H28 maps to R9.9/R9.10 → HUMAN-H35 → GATE-G53 → R9.11 → HUMAN-H36 → R9.12 → GATE-G54 → R9.13 → HUMAN-H37.
- **Tail.** The minimal tail is contiguous and last. GATE-G55's criterion "Accept the round" appears verbatim in launch spec §7.3.1 (l.1919).
