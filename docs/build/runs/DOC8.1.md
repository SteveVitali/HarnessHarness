# DOC8.1 — Post-launch docs refresh (manifest 401, Round 8's last row)

- **Spec:** `docs/tickets/401_DOC8.1__docs.md`, with its dated note of 2026-12-23T21:23:07Z (GATE-G48 item 9) · launch spec §7.1 row DOC8.1, §7.6.1 RI-01…RI-16, §7.7 · REQ-LC-019, REQ-LC-229, REQ-LC-231, REQ-LC-256 (rows read by id).
- **Authority:** GATE-G48 PASSED 2026-12-23T21:23:07Z (readout `docs/build/readouts/GATE-G48.md`). Its operator rulings include item 9, "Reader docs to DOC8.1, rest to Round 9 (Recommended)" (operator verbatim, received 2026-12-23T21:09:37Z).
- **Base:** `claude/harnessharness-doc8.1` @ `35c64a3d`, stacked on PR #517 (CAP8.1 + CAP8.2 + the GATE-G48 records). Main is `c1f6aa8d`.
- **Branch:** `claude/harnessharness-doc8.1`, worked on directly.

Harness: claude-code/claude-opus-5-5/subagent
Skills: agent-skills checkout at `/Users/stevenvitali/agent-skills` (`AGENT_SKILLS_ROOT`): refresh-repo-docs, agent-docs, build-memory validator
Started: 2026-12-23T21:46:41Z (the first recorded `date -u` of the session)

## Deferrals read

Before any edit, `bash scripts/deferrals-open.sh` listed seventeen rows:

- DF-R8.10-1, DF-R8.10-2, DF-R8.15-2, DF-R8.16-1, DF-R8.21a-1, DF-R8.21c-1, DF-R8.24a-1, DF-R8.26-1, DF-R8.29-1, DF-R8.29-2, DF-R8.30-1, DF-R8.32-1, DF-R8.34-2;
- DF-CAP8.1-2, DF-CAP8.1-3 (PARTIAL), DF-CAP8.1-6, DF-CAP8.2-2.

Only DF-CAP8.1-3 names this row. It gets the dated progress note described in § Deferrals. The other rows are routed by GATE-G48 to the Round-9 insert, or are OPEN as recorded.

## Guard at dispatch

The guard ran at `35c64a3d`, before any edit and before the session's first recorded `date -u` (2026-12-23T21:46:41Z), with `AGENT_SKILLS_ROOT` set and a scratch `TMPDIR` that was removed after the run. Result: `hh-supplement-guard/1 v1.3.0 — verdict PASS`, `route: DISPATCH — DOC8.1`.

## The passages, before and after

Modes come from the `docs/README.md` mode map. Every edited page is living.

1. **`docs/status.md`, Current state.**
   - **Header.** Before: "As of 2026-12-10, checked against commit `e43b371c`". After: "As of 2026-12-23, checked against commit `35c64a3d`, after Round 8 was accepted at GATE-G48". The release row is sourced from the release record plus the live read of 2026-12-23. The Results site row adds the deploy check of 2026-12-23.
   - **Release and distribution.** Adds "A live read on 2026-12-23 found v0.2.0 still the latest release", citing `round8/2026-12-23-cap8.2-live-reads.json` `LR-3`.
   - **Experiments.** Adds a sentence on the GAP-DX1 network diagnostic: run, frozen 2026-12-22, `inconclusive{unresolved_cell}`, establishes no cause. It cites the frozen results record and the GATE-G47 readout.
   - **Results site.** Before: the 2026-12-07 external and spend records. After: the 2026-12-22 records supersede them; the external page shows the GAP-DX1 result and the spend page includes Round 8. The row also cites the VD-2 record `site/2026-12-23-deploy-verify-c1f6aa8d.json`, read 2026-12-23T19:32:15Z (within 24 h; AC-1, BM-TAIL-04).
   - **Dataset.** Before: public at `8803d5ef…`. After: the phase-2 to phase-4 records pin `8803d5ef…`, and the 2026-12-22 external and spend records pin `e76a2a77…`. Earlier pins are listed.
   - **Spend.** Relinked to the 2026-12-22 summary and record (GATE-G47).
   - **Open work.** Before: "Launch-readiness work is in progress". After: Round 8 accepted at GATE-G48; no launch announcement posted (HUMAN-H25 declined; ADR-0504); open rows each have an owner and a trigger, and most are assigned to the Round-9 work that has not started. The row cites the GATE-G48 readout, the launch outcome record, ADR-0504 and the Round-8 routing register.
2. **`docs/results/README.md`, narrative.**
   - The external page is now published from the 2026-12-22 gap analysis, which supersedes the 2026-12-02 one. A new sentence covers the GAP-DX1 result.
   - The site paragraph no longer says "as of the 2026-12-07 records". It names the 2026-12-22 external and spend records and both dataset pins.
   - The long sentence was split. The phase-records table, the publication table and the history blocks are untouched.
3. **`docs/faq.md`, "Why are your numbers lower than the HF board's?"** (REQ-LC-229).
   - The body goes from 227 to 149 words (`wc -w` of the section body; cap 150).
   - It cites the 2026-12-22 gap analysis, keeps the seven candidate causes in the record's order, keeps "descriptive; not causal", and keeps the two ruled-out factors.
   - It says the diagnostic compares restricted and wider network access, was `inconclusive{unresolved_cell}` and establishes no cause, because no restricted-network trial of one task could be graded. That matches the R8.38a answer-notes addendum, which says the FAQ carries the same facts.
   - The spend answer relinks to the 2026-12-22 summary. Its sentence "Model spend comes from the provider's billing" becomes "…from the provider's billing or from HarnessHarness's own metering", because both summaries carry `hh_metered` model lines.
4. **`docs/evidence.md`** (REQ-LC-256, REQ-LC-019).
   - **[results-site] card.** The "not yet published" claim for the external and spend units is gone; only a unit without a record renders that state. The card names the heads: phase-1-2026-11-09.json, phases 2 to 4 at 2026-12-07 (GATE-G43), external and spend at 2026-12-22 (GATE-G47). It replaces the stale phase-4-2026-11-28.json / `65d470e5…` head with both current pins and records that phase-1 is private. It cites the deploy check.
   - **[config-sweep] card.** Names `phase-4-2026-12-07.json` as the head.
   - The pinned mutation points are kept: the state line `Available — internal record; not outside-verified`, the phase-1 and phase-4 flip links, and the site URL.
5. **`docs/tutorial-first-experiment.md`** (REQ-LC-231). Before: "Last executed: 2026-12-03 (…), on the change that adds this page (Rust 1.94, macOS)." After: "Last executed: 2026-12-23, at commit `35c64a3d` (running the lesson, reading the analysis and watching it refuse; Rust 1.94, macOS)." Execution is in § Evidence log.
6. **agent-docs, refresh mode.** The detector reported 0 issues before and after the edits, across 5 docs. Drift found by hand:
   - `AGENTS.md`:
     - the `rust-toolchain.toml` line count, 6 → 8, with the musl target;
     - the `ci.yml` line count, ~535 → ~550;
     - GAP-DX1's home in `hh-runner` (`gap_dx1.rs`, `gap_dx1_records.rs`);
     - the results-site row names `scripts/external/` and `scripts/spend/spend_summary.py`;
     - "Round-7 entry points" becomes "Round-9 entry points": Round 8 accepted at GATE-G48; the rulings record the Round-9 route and supersede, where they differ, the CAP8.2 routing register.
   - `docs/AGENTS.md`:
     - `bm-row.sh` ~200 → ~180;
     - `check-live-evidence.sh` ~150 → ~215;
     - a new bullet on `check-claims-trace.sh`: what it traces, its default record path under `docs/build/reports/launch/` and `--out`, and the register checks.
   - `CLAUDE.md`, `crates/AGENTS.md`, `clients/AGENTS.md` and `foreign/AGENTS.md`: no drift. Their line counts and paths were checked with `wc -l` and `ls`.

## Independent review

A fresh-context general-purpose sub-agent reviewed the diff read-only before the content commit. Its verdict: **accept with fixes**, with 2 major, 5 minor and 5 nit findings. All were applied except nit 12, which was optional: naming the ticket in the tutorial line. The fixes:

1. Phase-1 is not public; the visibility sentence now treats the record groups separately.
2. The FAQ cut had dropped the "compares" and "establishes no cause" facts, and had added the numeral "the seven".
3. The deploy-check wording was inverted. `verify-deploy.py` fetches each locally built file, so the claim is now "each file of a local build … served unchanged".
4. "There was no launch" clashed with the 2026-10-28 launch record; it now reads "No launch announcement was posted".
5. The dataset re-pin chain was reworded.
6. The over-long results-README sentence was split.
7. The FAQ spend link was stale.
8. "head" became "the dataset revision".
9. AGENTS counts, and "accepted" instead of "closed".
10. The status header wording.
11. Glossary links were added.

A re-read of the fixed tree **confirmed** all of them, with one remaining optional nit, which was not taken: matching the "re-pinned from" wording in the results README to the status page.

## Evidence log

**Content commit `f9e2d4a2023aac1697930a5b73db3fbb8480120a`** (2026-12-23T22:07Z). `git show --stat`: seven files, 100+/75−. They are `AGENTS.md`, `docs/AGENTS.md`, `docs/evidence.md`, `docs/faq.md`, `docs/results/README.md`, `docs/status.md` and `docs/tutorial-first-experiment.md`.

**Tutorial execution.** Run in this worktree at 2026-12-23T21:49:56Z–21:53:25Z. `git diff 35c64a3d --stat -- crates scripts Cargo.toml Cargo.lock` was empty, so the tree equalled `35c64a3d` except for the docs edits. Toolchain: rustc 1.94.1, macOS 14.4.

| step | command | result |
|---|---|---|
| 1 | `cargo test -p hharness --test r5_29 ex02` | 6 passed; 0 failed; 2 filtered out (incremental build 1m01s) |
| 4 | `HH_EXAMPLE_REPORT=<scratch>/ex02-report.json cargo test -p hharness --test r5_29 ex02`, then `python3 -m json.tool` | 6 passed; report `verdict: pass`, checks `subjects_20`, `cells_pinned`, `report_identity`, `informative_contrast`, `exploratory_label`, `refusal_controls`, `recipient_recompute` |
| 5 | the tutorial's one-line fixture edit, then step 1 | 5 passed, 1 failed: `ex02_card_runs_the_informative_lesson` panicked with `Refused { code: "stale_pin", … }` naming both hashes |
| 5 (restore) | `git checkout scripts/examples/ex-02-fixture.json`, then step 1 | 6 passed; `git status` shows the fixture restored |

**Working tree, final wording** (2026-12-23T22:00Z–22:05Z; each exit 0):

| Check | Result |
|---|---|
| `check-living-docs.sh` | OK — 919 living files |
| `check-position.sh` | OK — 15 legs green |
| `check-trace.sh` | OK — all legs green |
| `check-contributing.sh` | OK — 12 check ids green |
| `check-examples.sh` | OK — 4 cards, 6 pins recomputed, 29 runner check ids, displayed and tutorial blocks equivalent |
| `check-reader-docs.sh` | OK — 10 legs green |
| `check-mode-map.sh` | OK — 67 rows, 2552 files, 14 reader pages |
| `check-relocations.sh` | OK — 21 map entries, 7 legs |
| `check-bm-tools.sh` | OK |
| `scripts/claims/register.py --check` | OK — agrees with spec Appendix B; schema lint clean |
| `scripts/claims/tests/test_claims.py` | OK (9 ok lines) |
| `check-claims-trace.sh --out <scratch>` | OK — 256 numerals, 25 surfaces |
| `check-site.sh --profile internal` / `--profile public` | OK — 21 legs each |
| `python3 scripts/site/build.py --check` | site-data drift check clean |
| `scripts/launch/check-kit.sh` | ok — 0 findings |
| `cargo fmt --all --check` | exit 0 |

**Committed HEAD `f9e2d4a2`, clean clones** (2026-12-23T22:08:43Z–22:10:31Z; each exit 0):

| Check | Result |
|---|---|
| `check-position.sh --head` | OK — 15 legs |
| `check-trace.sh --head` | OK — all legs |
| `check-contributing.sh --head` | OK — 12 check ids |
| `check-examples.sh --head` | OK — 4 cards, 6 pins, 29 runner check ids |
| `check-reader-docs.sh --head` | OK — 10 legs |
| `check-mode-map.sh --head` | OK — 67 rows |
| `check-relocations.sh --head` | OK — 21 map entries, 7 legs |
| `check-claims-trace.sh --head` | OK — 256 numerals, 25 surfaces; record `docs/build/reports/launch/2026-12-23-claims-trace-f9e2d4a2.json` (sha256 `8c5921cf…84fd`), verdict `pass` |

The living-docs check has no `--head` mode; CI runs it on the committed tree.

**Self-tests** (after the content commit; each exit 0): `test-check-reader-docs` OK; `test-check-claims-trace` OK; `test-check-position` OK; `test-check-trace` 9 passed / 0 failed; `test-check-contributing` OK; `test-check-living-docs` OK; `test-check-mode-map` 17 passed / 0 failed; `test-check-kit` PASS.

**CI classifier** (ADR-0362):

- `scripts/ci/fast-path.sh nondocs-tree` gives `d39eea59…` at `c1f6aa8d` and at `35c64a3d`, and `d00beae2…` at `f9e2d4a2`.
- The one non-docs path changed is `AGENTS.md`, so the head is classified **full**, as the contract's CI mode requires.
- `check-ci-gating.sh .github/workflows/ci.yml`: OK. `ci.yml` is unchanged.

**Site diff.**

- The public site was built in temporary detached worktrees at `c1f6aa8d` (origin/main) and `f9e2d4a2` with `python3 scripts/site/build.py --out <scratch> --profile public`.
- Each build gave 74 pages and 98 files. The main tree sha256 was `348aeb13…`, equal to VD-2's deployed tree.
- A raw `diff -r` differs only by the embedded commit id. After `c1f6aa8d…` and `f9e2d4a2…` (full, 12-, 8- and 7-character forms) were replaced with a placeholder, 0 of 98 files differ, and no file is added or removed.
- The site build reads none of the edited docs. In `scripts/site/`, only `rehearse-landing.py` names `docs/results/README.md`, and that is not part of `build.py`.
- Both worktrees and both builds were removed after.

**Protected paths.** `git diff --stat 35c64a3d f9e2d4a2 -- README.md docs/results/publication docs/results/site-data docs/results/dataset scripts docs/build/readouts docs/adr schema clients crates` is empty.

**Size** (REQ-LH-032, S ≤ 600): 100+/75− in docs, AGENTS files included. No source or test line changed. Records are excluded.

**Disk.** Free space was 19 to 24 GiB throughout, above the 15.5 GiB pause line. The incremental `cargo test` build used about 3 GiB in the existing `target/`.

## Deferrals

- **Opened:** none.
- **Closed:** none.
- **DF-CAP8.1-3:** a dated **PARTIAL** progress note of 2026-12-23T22:16:34Z, prepended to its disposition cell.
  - The DOC8.1 part has landed: the FAQ answer at 149 words, the [results-site] and [config-sweep] cards, and the tutorial line.
  - Still owed: the README quickstart byte-identity check · owner: the operator, who schedules the one scoped Round-9 insert · trigger: that insert's run · withheld: REQ-LC-003 and REQ-LC-205 stay PARTIAL, and the row flips DONE only when that part lands.
- `deferrals-open.sh` after the edit: 17 rows, unchanged.

## Gap table

| item | required layer | achieved layer | status | evidence |
|---|---|---|---|---|
| AC-1 live statements cite a ≤ 24 h probe; claims trace green | E | engineered | met | the Results site row cites VD-2 (fetched 2026-12-23T19:32:15Z) and the release row cites LR-3 (read 19:43:27Z), both under 24 h at the commit; trace 256 numerals, 0 findings in both modes |
| AC-2 RI-01…RI-16 re-checked; size | E | engineered | met | rows below; 175 changed lines of S 600 |
| AC-3 universal phase gate | E | engineered | met at close | ids in the PR; no new behaviour, so no test owed (the tutorial was executed); no DF row needed beyond the DF-CAP8.1-3 note; no ADR; BUILD_INDEX row 401 and LEDGER advanced; `date -u` stamps; CI read (§ Evidence report) |
| GATE-G48 item 9 — FAQ, evidence card, tutorial | D, E | document review + engineered | met | § The passages 3–5; `check-reader-docs.sh`, `check-position.sh` and the claims trace green in both modes |
| refresh-repo-docs (status Current state, results README) | D | document review | met | § The passages 1–2; independent review |
| agent-docs refresh | D | document review | met | § The passages 6; detector 0 issues |
| RI-01 no promotion | — | — | met | `inconclusive{unresolved_cell}` verbatim; "establishes no cause"; "internal record; not outside-verified" kept on every site mention |
| RI-02 claims only from the register | — | — | met | no new numeral (trace 256, as at `35c64a3d`); "the seven" removed after review |
| RI-03 `inputs.json` | — | — | met | untouched |
| RI-04 generated via generators | — | — | met | no generated file or block touched; `build.py --check` clean |
| RI-05 append-only | — | — | met | living pages edited in place; History blocks, publication tables and records untouched; DEFERRALS and LEDGER appended |
| RI-06 pins with self-tests | — | — | met | card mutation points kept; self-tests green |
| RI-07 no dependency | — | — | met | none |
| RI-08 shell/Python writes; `git show --stat` | — | — | met | every write by Python, verified with `git diff`; `git show --stat` per commit |
| RI-09 doc checkers in both modes | — | — | met | § Evidence log |
| RI-10 secrets | — | — | met | none handled |
| RI-11 external acts | — | — | met | `git push` and `gh pr create` to this repository only |
| RI-12 external labelling | — | — | met | "descriptive; not causal" kept; no HF figure added |
| RI-13 evidence labels | — | — | met | no class raised; the deploy check is worded to what `verify-deploy.py` checks |
| RI-14 aliases never ids | — | — | met | LP2 and VD-2 appear only as alias text in records |
| RI-15 no merge | — | — | met | PR open |
| RI-16 deferrals-first | — | — | met | § Deferrals read |
| BM-CLOCK-01 / BM-CI-01 / BM-STATUS-01 / BM-GATE-05…09 / BM-PROD-01 / BM-TEST-01 / BM-HARNESS-01 / BM-TAIL-04 | — | — | met | `date -u` stamps; ci line below; DF-CAP8.1-3's lead token unchanged (PARTIAL); guard before and after; no production mutation; no behaviour added; harness in the header; probe-backed live statements |

## For the operator

- **Round 8 is fully landed** once this PR and #517 merge. CURRENT STATE reads `lastCompleted: DOC8.1` and `nextTicket: DONE`, following the DOC7.1 and R7.9 terminal-row precedent; `projectStatus` stays IN_PROGRESS. The Round-9 route, a direct `decompose-spec mode=extend` (GATE-G48 item 12), is not started.
- **Findings left for the Round-9 insert** (not fixed here; out of this row's scope):
  - `docs/reproduce-results.md` still links the 2026-11-30 spend summary.
  - `docs/results/README.md`'s phase-records table lists phase records only. The GAP-DX1 results record has no row there; it is linked from the narrative.
- **CI mode is full** because `AGENTS.md` changed outside `docs/` (SR-15).

## Evidence report

- **PR:** https://github.com/SteveVitali/HarnessHarness/pull/518, against main.
  - Opened 2026-12-23T22:16:34Z on the content commit `f9e2d4a2`; this close commit follows.
  - Stacked on #517.
  - Never merged (`mergePolicy: OPERATOR`).
- **ACs:** AC-1 and AC-2 are met (§ Gap table). AC-3 is met at close.
- **Deferrals:** none opened and none closed. DF-CAP8.1-3 has a dated PARTIAL progress note.
- **Deviations:** none.
- **ADR:** none.
- **Guard at close.**
  - Run on `f9e2d4a2` with these close records in the working tree, 2026-12-23T22:19:37Z–22:20:32Z. `AGENT_SKILLS_ROOT` was set, and a scratch `TMPDIR` was removed after the run.
  - Result: `hh-supplement-guard/1 v1.3.0 — verdict PASS`, `route: HOLD — active round fully landed`, `stock_violations 0`, 76 stock warnings, all explained, and 82 active rows.
  - This is the terminal-state route on `nextTicket: DONE`, as in the DOC7.1 precedent.
  - A first close run, made before this ledger existed, returned FAIL with one unexplained index warning, "PHASE LOG marks DOC8.1 done but neither docs/build/runs/DOC8.1.md…". Writing this ledger cleared it.
- **Validator:** `check-build-memory.sh .` exited 0 with `✓ no violations (76 warning(s))`. All 76 are pre-existing size warnings.
- **Cleanup:**
  - The two temporary site worktrees and their builds are removed.
  - The session scratch (logs, scratch trace records, the review notes and the scratch `TMPDIR`s) is removed by exact path at the end.
  - The `--head` checks removed their own clones.

ci: pass #518@46ad6b3 (build · test · fmt · drift (ubuntu-latest) 51452187799; build · test · fmt · drift (macos-latest) 51452187799; gitleaks (full history + PR diff) 51452187799; cargo-deny (licenses · advisories · bans · sources) 51452187799). Full mode: `AGENTS.md` is outside `docs/`. Read 2026-12-23T23:12:07Z. Stack: #517 head `35c64a3d` is an ancestor of this head.

Closed: 2026-12-23T22:20:32Z (close records); CI read 2026-12-23T23:12:07Z.
