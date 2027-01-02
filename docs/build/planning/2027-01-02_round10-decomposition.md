# Round 10: a small cleanup round of four items

`decompose-spec mode=extend`, `tail=minimal`, Phases 0–3 and 5, written 2027-01-02 (`date -u`). Planning only: no script, product or site edit, no build, no copy of the repository, USD 0. A fresh-context reviewer does Phase 4 separately, and this record does not review itself. Branch `claude/harnessharness-r10-plan`, from main `083a9d0c`.

## Authority

LEDGER GATE DECISIONS 2027-01-02T00:05:52Z: "Plan a small cleanup round (Recommended)", operator verbatim. Round 10 holds only the four items put to the operator: DF-R9.19-2, DF-R9.19-1, DF-CAP9.1-5 and DF-CAP9.1-1. The plan is reviewed and then brought to the operator. No ticket starts before that, and there is no cloud or model-API spend.

## Rows

| seq | id | kind | what it does | size |
|---|---|---|---|---|
| 427 | GATE-G56 | gate | the operator approves this plan | — |
| 428 | R10.1 | ticket | ten check scripts stop copying the history; 18 shell pipelines converted; check 7 widened | S |
| 429 | R10.2 | ticket | the Rust tests the row lists remove their temporary directories | S |
| 430 | R10.3 | ticket | HF's own interval in chart (a)'s table on `/phase-2/`; public surface | S |
| 431 | CAP10.1 | capstone | fresh check of the four items and REQ-LB-223 | S |
| 432 | CAP10.2 | capstone | the count, the deploy check, routing changes, GATE-G57 readout drafted | S |
| 433 | GATE-G57 | gate | the operator accepts the round | — |
| 434 | DOC10.1 | docs | status page and agent docs; public surface | S |

Every implement row has one stop, at 300K tokens. The sizes are estimates, calibrated on R9.19 (599 changed lines, 262K tokens) and CAP9.2 (222K).

## Why this shape

- **Items 1 and 2 are one ticket.** Both change `scripts/ci/check-ci-gating.sh` and its battery, and share one CI run. It goes first because it lowers the disk that every later `--head` check uses.
- **Item 3 is its own ticket.** It needs cargo, the factory poller's GO and 20 GiB free. Nothing else in the round does.
- **Item 4 is its own ticket, last of the three.** It is the only public-surface one, so the wait for its merge words holds up no other ticket.
- **Four closing rows, not one.** The guard requires `capstone, capstone, accept gate, docs` in a row (`TAIL_KINDS_MINIMAL`, checked by `tail-roles`), and the build-memory layout asks for the same minimal tail. A single closing ticket would need a guard change before this plan could pass. That costs more than four short rows. They are cut to size instead: five verdicts, no new mode in the closure tools, and one pull request for both capstones if GATE-G56 item 9 agrees.
- **No skeleton, HUMAN or spend row.** Nothing in the round depends on an act or an answer that isn't known now.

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

**Rejected:**

- `git worktree add`: it writes into the shared git folder, leaves an entry there when a run is killed, and makes `.git` a file.
- `--shared`: the clone would break if the source dropped an object.
- `--depth 1`, or `git archive`: some checks read history, `check-relocations.sh` among them.

**How to measure.** Add up the sizes of files with a link count of 1. `du` counts linked files in full and would show no saving.

## Item 2: pipes into `grep` (DF-R9.19-1, R10.1)

Check 7's own shell reader, in a scratch copy that accepts any command before the pipe, run at `53af2531` (133 of 134 shell files read; the committed check reports 0):

- **Into `grep` with an early-stopping option: exactly the row's 18 pipelines in 12 files, and no others.** `scripts/check-gce-backend.sh` 392, 393; `scripts/gce-backend.sh` 271; `scripts/gce-backend/gap-dx1-setup.sh` 56; in `scripts/ci/`: `check-ci-gating.sh` 523, `check-live-verify-workflow.sh` 25, 29, 39, `check-pages-workflow.sh` 53, `check-release-workflow.sh` 96, 148, `test-check-examples.sh` 153, `test-check-reader-docs.sh` 111, `test-check-relocations.sh` 133, `test-check-site.sh` 1526, 1552, `test-full-run.sh` 124, 178. So widening check 7 newly catches these 18 and nothing else.
- **Into `head`: 66 more pipelines in 29 files**, 10 of them in `scripts/live-verify.sh`. They pick a first line or shorten a message. Converting them too would push R10.1 past its size, so they stay out, and GATE-G56 item 4 decides how they are recorded. Until they are gone, the claim that no shell check can fail at random on a broken pipe stays withheld.

One existing case changes its verdict: `echo "$a"; other | grep -q x` is accepted today and will be refused.

## Item 3: Rust temporary directories (DF-CAP9.1-5, R10.2)

**Recount.** 23 test files in 7 crates still match the row's definition (no `remove_dir_all`, no `Drop`). Read by hand, three of them leave no directory, so **20 files in 5 crates need a guard**:

| crate | files | needs a guard |
|---|---|---|
| hh-varhost | 11 | 10; `protocol.rs` only names a path, which nothing creates |
| hh-hosting | 4 | 4 |
| hh-kernel | 3 | 3 |
| hh-xcheck | 2 | 2 |
| hh-hir | 1 | 1 |
| hh-tls | 1 | 0; `r4_5c.rs` writes one file and removes it |
| hh-mcp-lab | 1 | 0; `r4_7a_live.rs`, a live test, passes two state files from one leg to the next |

This is a source read. R10.2 runs each file on the base first, and the run decides. `l4_6a.rs` in hh-varhost is live only, so its change is shown by reading.

**The problem is wider than the row.** By a heuristic read, three samples of which were checked by hand, about 203 more test files in 30 crates clear their directory only before use. They are outside the four items. GATE-G56 item 5 decides how they are recorded, and the wider claim stays withheld.

**Which guard.**

| option | for | against |
|---|---|---|
| `tempfile` in all five crates | no new code | widens an admitted dependency to four more crates: an ADR, four manifests, the lockfile and the texts that state the admission |
| one shared module through `#[path]` | one copy | ADR-0516 rejected exactly this: no precedent, and broken test paths in published crates |
| **`tempfile` where it is admitted (hh-varhost); a small guard per crate elsewhere** | no dependency change; the form ADR-0516 chose for test code | up to four small copies, kept in step by their comments |

The third is planned. CC1 forbids a second codec, store or class table; a test helper of some 20 lines is none of these, and there is one per crate. GATE-G56 item 6 lets the operator choose the first instead.

## Item 4: HF's own interval on `/phase-2/` (DF-CAP9.1-1, R10.3)

**The value is already pinned.** `docs/build/reports/2026-12-05-hf-external-reference.json` holds it at `/cells/<c>/sets/<s>/interval_hf_rule`, labelled "HF's own rule, table only". For the 10 phase-2 tasks at high effort: mini-swe-agent 426772–910376 ppm, Claude Code the same, Pi 558923–970881 ppm.

**Files that change:** `scripts/site/hhsite/unitdata.py`, `scripts/site/hhsite/phasefigs.py`, `scripts/site/tests/test_phasepages.py`; regenerated, `docs/results/site-data/external.json` and `scripts/site/golden/phase/dw-p2-external.html`; an ADR and a dated note on ADR-0511.

**Files that don't:** `scripts/site/config/inputs.json`, every publication record and its hash file, the pinned record, every other golden, home card 1, `/how-to-read/` and `/external/`.

**No publication record is needed.** Those records pin input packets, and this packet is already pinned by `external-2026-12-30.json`. R9.3 put new external numbers on the site the same way. It is still public surface, so the merge needs the operator's words.

**The count goes up by exactly one.** REQ-LB-223 is PARTIAL in Round 9's matrix for this column alone. Its alias REQ-LA-106 already counts as met. The total stays 522. So 505 becomes **506**, if CAP10.1 finds the whole requirement met. REQ-LC-019 and REQ-LC-256 were met after Round 9 was signed, and the operator chose to keep 505 (GATE DECISIONS 2027-01-01T04:18:12Z); counting them too gives **508**.

**How it is recorded.** Round 9's records aren't edited. CAP10.2 writes Round 10's own closure record: it starts from the signed 505, adds the one cited move, and names the other two ids. The operator picks the figure of record at GATE-G57 item 2.

## Coverage

| item | row | owner | verified by |
|---|---|---|---|
| repository copies | DF-R9.19-2 | R10.1 | CAP10.1 |
| pipes into `grep` | DF-R9.19-1 | R10.1 | CAP10.1 |
| Rust temporary directories | DF-CAP9.1-5 | R10.2 | CAP10.1 |
| HF interval column | DF-CAP9.1-1, REQ-LB-223 | R10.3 | CAP10.1 |

The other four open rows (DF-R8.10-1, DF-R8.16-1, DF-CAP8.2-2, DF-R9.15-1) and the other 16 ids that Round 9 left unsatisfied (two of them, REQ-LC-019 and REQ-LC-256, met since) keep their Round-9 routing. No separate coverage register: the guard reads one only for Rounds 8 and 9, and four rows fit in this table.

## Shared decisions

| decision | owner | used by |
|---|---|---|
| the clone rule and its check; check 7's new reach | R10.1 | every later shell line |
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
| merge of DOC10.1's pull request | public surface: `docs/status.md` must say that Round 10 is accepted, and the count. GATE-G56 item 10 can fold this into GATE-G57 |
| every other merge | `mergePolicy: OPERATOR`, unless GATE-G56 item 8 extends Round 9's rule |

## Questions for the Phase-4 reviewer

1. Is the small check that refuses `--no-hardlinks` worth its lines, or is the ADR enough?
2. Is a guard per crate right, or is a wider `tempfile` the simpler answer now that five crates need one?
3. Are any of the 66 `head` pipelines a check's verdict, which would make them urgent?
4. Is it right to write the closure by hand, with no Round-10 mode in `cap5_closure.py`, when one id moves?

## Checks

| check | result |
|---|---|
| build-memory validator | 0 violations, 75 warnings (the baseline) |
| supplement guard, as committed, with the stock validator | PASS, `HOLD — gate GATE-G56 pending — RETURN PASS` |
| `check-living-docs.sh`, `check-bm-tools.sh` | OK |

Simulated on scratch copies of `docs/`, with the guard's `--no-checker` option:

| change to the copy | result |
|---|---|
| GATE-G56 signed, `nextTicket: R10.1` | PASS, `DISPATCH — R10.1` |
| `nextTicket: R10.1` while GATE-G56 is pending | FAIL (`nextticket`) |
| GATE-G56 signed, `nextTicket: R10.2` | FAIL (`nextticket`) |
| one capstone instead of two | FAIL (`tail-roles`) |
| GATE-G56 signed with words recorded before 2027-01-02 | FAIL (`signature-reuse`) |

The last row matters for the questions at both gates: every answer needs wording that no earlier date has recorded.

Not run: any Rust test, the site build, a real before-and-after clone of this repository, and the full before-use scan as a test run. The tickets do those.
