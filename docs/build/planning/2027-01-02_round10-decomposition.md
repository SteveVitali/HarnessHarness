# Round 10: a small cleanup round of four items

`decompose-spec mode=extend`, `tail=minimal`, Phases 0–3 and 5, written 2027-01-02 (`date -u`). Planning only: no script, product or site edit, no build, no copy of the repository, USD 0. Phase 4 was done by a separate fresh-context reviewer ([review](2027-01-02_round10-review.md)); its findings are folded into the text below, and § Phase-4 review dispositions lists each one. Branch `claude/harnessharness-r10-plan`, from main `083a9d0c`.

## Authority

LEDGER GATE DECISIONS 2027-01-02T00:05:52Z: "Plan a small cleanup round (Recommended)", operator verbatim. Round 10 holds only the four items put to the operator: DF-R9.19-2, DF-R9.19-1, DF-CAP9.1-5 and DF-CAP9.1-1. The plan is reviewed and then brought to the operator. No ticket starts before that, and there is no cloud or model-API spend.

## Rows

| seq | id | kind | what it does | size |
|---|---|---|---|---|
| 427 | GATE-G56 | gate | the operator approves this plan | — |
| 428 | R10.1 | ticket | ten check scripts stop copying the history; 18 shell pipelines converted; check 7 widened | S |
| 429 | R10.2 | ticket | the Rust tests the row lists clean up their temporary directories | S |
| 430 | R10.3 | ticket | HF's own interval in the success-rate tables on `/phase-2/` and `/external/`; public surface | S |
| 431 | CAP10.1 | capstone | fresh check of the four items, REQ-LB-223, REQ-LC-019 and REQ-LC-256 | S |
| 432 | CAP10.2 | capstone | the count, the deploy check, routing changes, GATE-G57 readout drafted | S |
| 433 | GATE-G57 | gate | the operator accepts the round | — |
| 434 | DOC10.1 | docs | status page and agent docs; public surface | S |

Every implement row has one stop, at 300K tokens. The sizes are estimates, calibrated on R9.19 (599 changed lines, 262K tokens) and CAP9.2 (222K):

| row | changed lines | working set |
|---|---|---|
| R10.1 | 120–260 | 150–240K |
| R10.2 | 220–380 | 180–280K |
| R10.3 | 120–240 | 170–270K |
| CAP10.1 | records | 100–170K |
| CAP10.2 | records | 90–160K |
| DOC10.1 | up to 150 | 80–150K |

## Why this shape

- **Items 1 and 2 are one ticket.** Both change `scripts/ci/check-ci-gating.sh` and its battery, and share one CI run. It goes first because it lowers the disk that every later `--head` check uses.
- **Item 3 is its own ticket.** It needs cargo, the factory poller's GO and 20 GiB free. Nothing else in the round does.
- **Item 4 is its own ticket, last of the three.** It is the only public-surface one, so the wait for its merge words holds up no other ticket.
- **Four closing rows, not one.** The guard requires `capstone, capstone, accept gate, docs` in a row (`TAIL_KINDS_MINIMAL`, checked by `tail-roles`), and the build-memory layout asks for the same minimal tail. A single closing ticket would need a guard change before this plan could pass. That costs more than four short rows. They are cut to size instead: seven verdicts, no new mode in the closure tools, and one pull request for both capstones if GATE-G56 item 5 agrees.
- **No skeleton, HUMAN or spend row.** Nothing in the round depends on an act or an answer that isn't known now.

## The lighter shape

The operator was offered "likely three or four tickets", and this is eight rows. There is a smaller precedent: R9.19, and rows 339–344 in Round 7, were added after a finished tail without a new one. So GATE-G56 item 2 offers it: the same three tickets, as R9.20 to R9.22 under Round 9.

**The guard accepts it with no change.** Simulated on scratch copies of `docs/` at `53af2531`, before this round was registered, with the three contracts re-numbered 427–429 (`--no-checker`):

| state of the copy | result |
|---|---|
| Round 9 as closed (control) | PASS, `HOLD — active round fully landed` |
| three rows after R9.19, `nextTicket: R9.20` | PASS, `DISPATCH — R9.20` |
| R9.20 landed, `nextTicket: R9.21` | PASS, `DISPATCH — R9.21` |
| all three landed, `nextTicket: DONE` | PASS, `HOLD — active round fully landed` |
| three rows added, `nextTicket` left at `DONE` | FAIL (`nextticket`) |

No entry in Round 9's amendments record was needed for that result; Round 9's own practice would add them.

| | full round (planned) | lighter shape |
|---|---|---|
| rows | 8 | 3 |
| operator stops | GATE-G56, R10.3's merge, GATE-G57, DOC10.1's merge | the approval, R9.22's merge |
| closing check by someone who built none of it | yes | no |
| count of record | 506 or 508, decided at GATE-G57 | stays 505 |
| status page | refreshed | not refreshed |
| the accepted Round 9 | untouched | gains three rows after the operator accepted and closed it |
| start control | the guard holds until GATE-G56 is signed | the guard dispatches as soon as the rows are registered, so the approval must be recorded first |

The full round is recommended, because without the closing check the count can't move and nobody re-reads the public change.

## Item 1: the repository copies (DF-R9.19-2, R10.1)

**Why `--no-hardlinks` is there: no reason is recorded.** It came in with `9e40bed8` (L4.7, 2026-10-23) in `check-quickstart.sh`. The nine other scripts copied that block between 2026-11-03 and 2026-12-09. No commit message, comment, ADR, contract or run ledger explains it. The only stated aim is a clean clone of the commit, and a hard-linked clone is equally clean: same commit, same files, its own refs, index and working tree. `check-quickstart.sh` already makes one: the README block it runs clones the first clone without the option.

**Measured.** The shared git folder has 7 packs of 2.22 GiB and 451 loose objects. The tracked tree is 12,090 files, 582 MiB. `/Users`, `/tmp` and the macOS temp folder are one APFS volume, so links work there. So a run should fall from about 2.8 GiB to about 0.6 GiB. That is calculated; R10.1 measures it.

**Tried on a throwaway repository** (git 2.39.3, cloned from a linked worktree, as these scripts do):

| what | result |
|---|---|
| plain `git clone` | the pack has two links, shared with the source |
| a commit, `git gc --prune=now` and `rm -rf` in the clone | the source's object files are byte-identical; `git fsck` passes |
| `git repack -ad` in the source after the clone | `git fsck` passes in the clone |
| a shallow source | git clones it without links, and the clone stays shallow |

- **CI:** its checkout has the full history (`fetch-depth: 0`). Where the temp folder is on another disk, git copies as it does today. No workflow change is needed.
- **Scripts that write in the clone:** none of the ten runs `gc`, `repack` or `chmod` there. Git writes new objects as new files and never rewrites one in place.
- **The one condition** (Phase-4 review): nothing may change files or modes under the clone's `.git/objects`. `chmod u+w` and an in-place write to a pack in the clone did corrupt the source's pack; without the `chmod`, Git's read-only mode blocked the write. A commit in the clone can change the modification time of a shared object file, not its bytes. The ADR states this, and R10.1 AC-3 records a source read that it holds.
- **No check refuses the option.** Its return would cost disk, not correctness, and it is in neither row's exit. The ADR carries the rule.

**Rejected:**

- `git worktree add`: it writes into the shared git folder, leaves an entry there when a run is killed, and makes `.git` a file.
- `--shared`: the clone would break if the source dropped an object.
- `--depth 1`, or `git archive`: some checks read history, `check-relocations.sh` among them.

**How to measure.** Add up the sizes of files with a link count of 1. `du` counts linked files in full and would show no saving.

**What stays withheld:** that these checks can run side by side on a nearly full disk. Each run still writes about 0.6 GiB.

## Item 2: pipes into `grep` (DF-R9.19-1, R10.1)

Check 7's own shell reader, in a scratch copy that accepts any command before the pipe, run at `53af2531` (133 of 134 shell files read; the committed check reports 0):

- **Into `grep` with an early-stopping option: exactly the row's 18 pipelines in 12 files, and no others.** `scripts/check-gce-backend.sh` 392, 393; `scripts/gce-backend.sh` 271; `scripts/gce-backend/gap-dx1-setup.sh` 56; in `scripts/ci/`: `check-ci-gating.sh` 523, `check-live-verify-workflow.sh` 25, 29, 39, `check-pages-workflow.sh` 53, `check-release-workflow.sh` 96, 148, `test-check-examples.sh` 153, `test-check-reader-docs.sh` 111, `test-check-relocations.sh` 133, `test-check-site.sh` 1526, 1552, `test-full-run.sh` 124, 178. So widening check 7 newly catches these 18 and nothing else.
- **Into `head`: 66 more pipelines in 29 files**, 10 of them in `scripts/live-verify.sh`. They pick a first line or shorten a message. Converting them too would push R10.1 past its size, so they stay out, and GATE-G56 item 3 decides how they are recorded. The review read the list and opened about 20; none can turn a failure into a silent pass. Until they and the other early-stopping readers ADR-0520 names are gone, the claim that no shell check can fail at random on a broken pipe stays withheld.
- **Forms the wider check doesn't see:** `grep` behind `sudo`, `timeout` or `xargs`, `zgrep`, and `while read …; do grep -q`. None occurs in the tree today; the ADR lists them.

One existing case changes its verdict: `echo "$a"; other | grep -q x` is accepted today and will be refused.

## Item 3: Rust temporary directories (DF-CAP9.1-5, R10.2)

**Recount.** 23 test files in 7 crates still match the row's definition (no `remove_dir_all`, no `Drop`). Read by hand, two of them need no guard, so **21 files in 6 crates get one**:

| crate | files | gets a guard |
|---|---|---|
| hh-varhost | 11 | 10; `protocol.rs` only names a path, which nothing creates |
| hh-hosting | 4 | 4 |
| hh-kernel | 3 | 3 |
| hh-xcheck | 2 | 2; they leave a file, not a directory |
| hh-hir | 1 | 1; its directory is shared by every test in the process, so the guard is unique per call |
| hh-tls | 1 | 1; `r4_5c.rs` removes its file, but only when the test passes |
| hh-mcp-lab | 1 | 0; `r4_7a_live.rs`, a live test, passes two state files from one leg to the next |

This is a source read. R10.2 runs each file on the base first, and the run decides. `l4_6a.rs` in hh-varhost is live only, so its change is shown by reading.

**A clean run can mislead.** Nine of hh-varhost's ten files look for a plugin program next to the test binary, and return early, several without a message, when it is missing. They then pass and leave nothing. `cargo test -p hharness-varhost` doesn't build those programs. Checked in the sources:

| program in `target/debug` | package | needed by |
|---|---|---|
| `hh-helper` | `hharness-helper` | all nine |
| `hh-plugin-fixture` | `hharness-plugin-fixture` | control_strategy, isolation, overhead, proposer, validator_conformance |
| `hh-github-issues` | `hharness-github-issues` | github_plugin |
| `hh-memory-store` | `hharness-memory-store` | memory_store_plugin |
| `hh-tracker-fixture` | `hharness-tracker-fixture` | tracker_plugin |
| `hh-compact-evict-oldest` | `hharness-compact-evict-oldest` | package_variant |

So R10.2 builds all six, shows that they exist, and allows no "skipped" line.

**The problem is wider than the row.** By two heuristic reads (203 files in 30 crates here, 204 in 29 by the review), about 200 more test files clear their directory only before use. They are outside the four items. GATE-G56 item 3 decides how they are recorded, and the wider claim stays withheld.

**Which guard.**

| option | for | against |
|---|---|---|
| `tempfile` in all six crates | no new code | widens an admitted dependency to five more crates: an ADR, five manifests, the lockfile and the texts that state the admission |
| one shared module through `#[path]` | one copy | ADR-0516 rejected exactly this: no precedent, and broken test paths in published crates |
| **`tempfile` where it is admitted (hh-varhost); a small guard per crate elsewhere** | no dependency change; the form ADR-0516 chose for test code | five small copies, kept in step by their comments |

The third is planned. CC1 forbids a second codec, store or class table; a test helper of some 20 lines is none of these, and there is one per crate. It adds no dependency, so GATE-G56 only states it for the record.

## Item 4: HF's own interval (DF-CAP9.1-1, R10.3)

**The value is already pinned.** `docs/build/reports/2026-12-05-hf-external-reference.json` holds it at `/cells/<c>/sets/<s>/interval_hf_rule`, labelled "HF's own rule, table only". For the 10 phase-2 tasks at high effort: mini-swe-agent 426772–910376 ppm, Claude Code the same, Pi 558923–970881 ppm. For the 37 phase-4 tasks, mini-swe-agent: 560806–839114 ppm at high effort, 514634–803669 ppm at low effort.

**Three tables, not one.** DF-CAP9.1-1 names the table on `/phase-2/`. REQ-LB-223 also covers phase 4's tasks, and design note 48 § F8 is titled "(P2 and P4-C)". Those rows are drawn only on `/external/`, in chart (a′), whose two tables lack the column too. So R10.3 changes all three (review F-03, option (a)). The operator was told of one table; GATE-G56 item 2 says so.

**The label goes in the cell.** Each chart's `<desc>` must equal the sentence built from its whole table, without column names, so the values reach it too. Tried in memory with the site's own chart code and "(HF's rule)" in each cell: the label appears in the `<desc>` of all three charts, and each figure grows by 116 to 126 bytes compressed. Both pages have a 60 KiB cap; R10.3 measures them.

**Files that change:** `scripts/site/hhsite/unitdata.py`, `scripts/site/hhsite/phasefigs.py`, `scripts/site/hhsite/extpages.py`, `scripts/site/tests/test_phasepages.py`, `scripts/site/tests/test_extpages.py`; regenerated, `docs/results/site-data/external.json` and three goldens (`phase/dw-p2-external.html`, `r817/fig-ext-p2-10.html`, `r817/fig-ext-p4-c-37.html`); an ADR and a dated note on ADR-0511.

**Files that don't:** `scripts/site/config/inputs.json`, every publication record and its hash file, the pinned record, every other golden, home card 1, `/how-to-read/`, the exported figures in `docs/assets/generated/`, and the launch kit.

**The launch kit's stored images depend on two of these figures, and stay as they are** (review N-4, checked by reading). `scripts/launch/kit-images.py` captures `#fig-dw-p2` and `#fig-ext-p2-10` as pixels, with `<desc>` as alt text. Its two records are each tied to one deployed commit (`530b17f0`, `167e1fd5`). `check` refuses a page that prints any other commit, so neither record reproduces against today's site whatever R10.3 does; R9.3 had already changed the first figure. CI validates only the records' shape. R10.3 leaves them and `docs/launch/` alone, runs `validate` on both, and its ADR says that slots 2 and 4 need a new capture before the kit is ever used.

**No publication record is needed.** Those records pin input packets, and this packet is already pinned by `external-2026-12-30.json`. R9.3 put new external numbers on the site the same way. It is still public surface, so the merge needs the operator's words.

**The count goes up by one through this item.** REQ-LB-223 is PARTIAL in Round 9's matrix for this column alone. Its alias REQ-LA-106 already counts as met. The total stays 522. So 505 becomes **506**, if CAP10.1 finds the whole requirement met. REQ-LC-019 and REQ-LC-256 were reported met after Round 9 was signed, and the operator chose to keep 505 (GATE DECISIONS 2027-01-01T04:18:12Z); counting them too gives **508**. Their only basis today is the coordinator's own dated note, so CAP10.1 judges both afresh, and no figure is offered without its verdict.

**How it is recorded.** Round 9's records aren't edited. CAP10.2 writes Round 10's own closure record: it starts from the signed 505, adds the cited move, and states 508 only if CAP10.1 finds the other two met. The operator picks the figure of record at GATE-G57 item 2.

## Coverage

| item | row | owner | verified by |
|---|---|---|---|
| repository copies | DF-R9.19-2 | R10.1 | CAP10.1 |
| pipes into `grep` | DF-R9.19-1 | R10.1 | CAP10.1 |
| Rust temporary directories | DF-CAP9.1-5 | R10.2 | CAP10.1 |
| HF interval column | DF-CAP9.1-1, REQ-LB-223 | R10.3 | CAP10.1 |
| two ids reported met after Round 9's signature | REQ-LC-019, REQ-LC-256 | none; verdict only | CAP10.1 |

The other four open rows (DF-R8.10-1, DF-R8.16-1, DF-CAP8.2-2, DF-R9.15-1) and the other 14 ids that Round 9 left unsatisfied keep their Round-9 routing. No separate coverage register: the guard reads one only for Rounds 8 and 9, and these rows fit in one table.

## Shared decisions

| decision | owner | used by |
|---|---|---|
| the clone rule; check 7's new reach | R10.1 | every later shell line |
| the disk level to start a copying step: 18.5 GiB until R10.1's measurement is recorded, then 16 GiB; the 15 GiB floor is unchanged | R10.1 | R10.3, CAP10.2, DOC10.1 |
| the temp guard's form | R10.2 | — |
| the HF-rule column and its site-data field | R10.3 | CAP10.1 |
| the starting figure and the figure of record | CAP10.2, then GATE-G57 | DOC10.1 |

## The guard

**It needs no change** (version 1.4.1, read and run). Routing, order, dependencies, tail shape, landing evidence and signature reuse work for any round. The checks on gate markers, spend, windows, external acts and the site's inputs run only for Rounds 6, 8 and 9, so they don't run under `round: 10`, as they didn't under Round 7. Nothing in this round needs them: no spend, no HUMAN row, no skeleton, no publication. The one that could matter, that `inputs.json` doesn't change, is an acceptance criterion in R10.3 and CAP10.1 instead.

## Stops the operator meets

| stop | rule |
|---|---|
| GATE-G56 | GATE DECISIONS 2027-01-02T00:05:52Z: no ticket starts before the operator approves the plan. Without it, the guard would route straight to R10.1 |
| merge of R10.3's pull request | public surface (GATE DECISIONS 2026-12-16T05:54:23Z; RI-15) |
| GATE-G57 | the guard's `tail-roles` rule and the minimal tail |
| merge of DOC10.1's pull request | public surface: `docs/status.md` must say that Round 10 is accepted, and the count. GATE-G56 item 6 can fold this into GATE-G57 |
| every other merge | `mergePolicy: OPERATOR`, unless GATE-G56 item 5 extends Round 9's rule |

## Questions put to the Phase-4 reviewer, and the answers

1. Is a check that refuses `--no-hardlinks` worth its lines? No; dropped (F-08).
2. A guard per crate, or a wider `tempfile`? A guard per crate.
3. Is any of the 66 `head` pipelines urgent? No. A few feed a verdict, but a break would keep the value or stop the script with an error.
4. Is a closure written by hand acceptable? Yes, for one id or three.

## Checks

| check | result |
|---|---|
| build-memory validator | 0 violations, 75 warnings (the baseline) |
| supplement guard, as committed, with the stock validator | PASS, `HOLD — gate GATE-G56 pending — RETURN PASS` |
| gitleaks over `origin/main..HEAD` | no leaks |
| `check-living-docs.sh`, `check-bm-tools.sh` | OK |

Simulated on scratch copies of `docs/`, with the guard's `--no-checker` option:

| change to the copy | result |
|---|---|
| GATE-G56 signed, `nextTicket: R10.1` | PASS, `DISPATCH — R10.1` |
| the same, with the base re-pinned to main `083a9d0c` | PASS, `DISPATCH — R10.1` |
| `nextTicket: R10.1` while GATE-G56 is pending | FAIL (`nextticket`) |
| GATE-G56 signed, `nextTicket: R10.2` | FAIL (`nextticket`) |
| one capstone instead of two | FAIL (`tail-roles`) |
| GATE-G56 signed with words recorded before 2027-01-02 | FAIL (`signature-reuse`) |

Every check and simulation in the two tables was run again on the folded-back text.

The last row matters for the questions at both gates: every answer needs wording that no earlier date has recorded.

Not run: any Rust test, the site build, a real before-and-after clone of this repository, and the full before-use scan as a test run. The tickets do those.

## Phase-4 review dispositions

2027-01-02T01:04:31Z. The review ([2027-01-02_round10-review.md](2027-01-02_round10-review.md), copied verbatim, sha256 `8e09a23817c7f5db81bc0ec63b370645071fc47206cc21dd1724e179e459a4d8`) read `dbf3680d` against `53af2531`: accept with fixes, 20 findings (4 major, 11 minor, 5 nits). The coordinator accepted all 20. No row was added, removed or moved. GATE-G56's items were re-numbered (1–11 became 1–7), before the gate was presented.

| finding | disposition |
|---|---|
| F-01 major, AC-2 would fail a correct result | fixed: the label is in each cell; 430 deliverable 2, AC-2 and the tests now cover `<desc>` |
| F-02 major, missing programs make eight files look clean | fixed, all three parts: 429 deliverable 1, AC-1 and Load; names checked against the sources, and `hh-helper` added to the listing |
| F-03 major, chart (a) is also drawn for phase 4 | fixed, option (a): the column goes into both tables of chart (a′) too, so three tables on two pages; 430, the DEFERRALS note and GATE-G56 item 2 |
| F-04 major, 508 had no fresh verdict | fixed: REQ-LC-019 and REQ-LC-256 join CAP10.1's matrix; 432 and 433 offer no figure without one |
| F-05 minor, AC-6 and the flipped case | fixed: 428 AC-6 names the one changed line |
| F-06 minor, producer forms | fixed: three group forms with the right line in 428 AC-5; the released claim is limited to what check 7 reads; the ADR lists the unseen forms |
| F-07 minor, AC-3 couldn't fail | fixed: replaced by a recorded source read; the ADR states the condition and the `chmod` result |
| F-08 minor, the `--no-hardlinks` check | fixed: dropped; 428 AC-1 is a plain grep |
| F-09 minor, DF-R9.19-2's withheld claim | fixed: stays withheld, with the measured figure |
| F-10 minor, the new `head` row too narrow | fixed: it also names ADR-0520's other readers |
| F-11 minor, `r4_5c.rs` | fixed: it gets a guard; 21 files in 6 crates, 2 without |
| F-12 minor, the registration pull request and the base | fixed: both facts and the values to set are in GATE-G56 item 5 |
| F-13 minor, the true size | fixed: GATE-G56 item 2 states eight rows and offers the lighter shape; § The lighter shape has the simulation |
| F-14 minor, too many questions | fixed: five questions are left (items 2–6); `tempfile` is for the record |
| F-15 minor, two disk rules | fixed: 18.5 GiB until R10.1's measurement is recorded, then 16 GiB to start; floor 15 GiB |
| N-1 nit, a file, not a directory | fixed: 429 deliverable 3 |
| N-2 nit, a shared directory in `cli_ops.rs` | fixed: 429 deliverable 3 |
| N-3 nit, the `ext-v` class | fixed: 430 deliverable 2 |
| N-4 nit, the launch kit's images | checked by reading: both records depend on the figures, and neither can be reproduced already; 430 deliverable 7 says what to do |
| N-5 nit, NR-32 | fixed: 434 adds a new claims row |
