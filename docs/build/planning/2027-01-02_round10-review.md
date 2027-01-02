# Phase-4 review: Round 10, the small cleanup round

- **Reviewed:** `dbf3680d` against `53af2531`, committed bytes only. Written 2027-01-02 (UTC).
- **Verdict: accept with fixes.** 0 blockers, 4 major, 11 minor, 5 nits. All fixes are text changes to the contracts, the planning record or the gate questions. No row is added or removed.
- **Method.** I read the eight contracts, the planning record and the manifest, ledger and deferral changes in full. I ran experiments on an extracted copy of `scripts/` and on a throwaway git repository, both in a private temp folder that is now removed. I ran no cargo, no site build or battery, and no clone of this repository, and wrote nothing in it.

Contract line numbers below are for the files in `docs/tickets/` at `dbf3680d`.

## Major

### F-01: R10.3 AC-2 fails a correct result

**Where.** Contract 430 l.47 ("nothing else on the page states the HF-rule interval") and l.62 ("the HF-rule values appear nowhere on the page outside that column").

**Evidence.** Each chart carries an SVG `<desc>` that must equal the sentence built from its whole data table (`scripts/site/hhsite/charts/audit.py` l.92–95, a check-site leg; REQ-LB-220). I simulated the column on the committed golden and on real site data:

| how the column is added | result |
|---|---|
| in the table only, as AC-2 reads | the audit fails for both SVGs: "`<desc>` is not the sentence over the data table" |
| through the `cells=` hook, as l.47 prefers | the audit passes, and the values appear in both `<desc>` texts |

The second form produces "mini-swe-agent high (external): 73.3%, 50% to 93%, 43% to 91%" (43–91 is my placeholder on every row). `<desc>` has no column names, so a screen-reader user hears two intervals and is not told that the second follows HF's rule.

**Why it matters.** The worker either reports a failed criterion or weakens the audit. And the page would state HF's interval without its label, which REQ-LB-223 forbids.

**Fix.**
1. Put the label in the cell itself, for example "43% to 91% (HF's rule)". I tested this form: the audit passes, both `<desc>` texts carry the label, and the figure grows by 84 bytes compressed.
2. Reword l.47 and AC-2: the values appear only in that column and in the two generated `<desc>` sentences, labelled in both places.
3. Add the label in `<desc>` to what `leg_external_a` requires.

### F-02: R10.2's build list makes eight of the ten hh-varhost files look clean

**Where.** Contract 429 l.45 ("A file that leaves nothing on the base is not changed"), l.61 (AC-1) and l.83 ("Build only the five packages and hharness-tls. hh-varhost's tests need `cargo build -p hharness-helper` first").

**Evidence.** Nine of the ten files look for a plugin program next to the test binary and return early when it is missing. Those programs come from five packages that the contract doesn't name:

| program | needed by |
|---|---|
| `hh-plugin-fixture` | control_strategy, isolation, overhead, proposer, validator_conformance |
| `hh-github-issues` | github_plugin |
| `hh-memory-store` | memory_store_plugin |
| `hh-tracker-fixture` | tracker_plugin |
| `hh-compact-evict-oldest` | package_variant |

- `cargo test -p hharness-varhost` builds the library of a dependency, not its programs (from knowledge of cargo; not run). That worktree's `target/debug` holds none of the five now.
- Without them, all of these except `isolation` make no directory, pass, and exit 0 on the base. `isolation` still leaves some, because two of its tests need only the helper.
- Several return with no message (`let Some(bin) = fixture_bin() else { return };`, control_strategy l.201). Where there is a message, cargo hides it for a passing test. `overhead` switches to an in-memory lane and passes.

**Why it matters.** Under l.45 the worker would leave these eight files unchanged and close the row. "The same tests passed and ignored" can't show it. l.83 does say that an early return isn't a pass, but it gives the wrong list to prevent one.

**Fix.**
1. Add to l.83: also build `hharness-plugin-fixture`, `hharness-github-issues`, `hharness-memory-store`, `hharness-tracker-fixture` and `hharness-compact-evict-oldest`.
2. AC-1: first show that the helper and all five programs exist in `target/debug`; run with `-- --nocapture` and require no "skipped" line.
3. l.45: an exit 0 on the base counts as "leaves nothing" only when those files were present and no test returned early.

### F-03: REQ-LB-223 may still not be met, because chart (a) is also drawn for P4-C

**Where.** Contract 430 l.56 puts `/external/` and its chart (a′) out of scope. Contract 431 l.38 judges the requirement on its whole cell. The planning record l.105 expects 506.

**Evidence.**
- REQ-LB-223 (launch spec l.757) covers P2 and P4-C: "high/low beside `HB`/`V1` for P4-C … HF's Wilson interval only in the table". Design note 48 § F8 is titled "(P2 and P4-C)", and lists the reference page with "both sets".
- The P4-C rows are drawn only on `/external/` (`scripts/site/hhsite/extpages.py` l.523–524). That chart's table has the columns row, success rate and interval (l.179), so HF's interval is missing there too.
- CAP9.1's evidence says the interval "is in no chart (a) table". It tested `/phase-2/`, and the DF row's exit names only `/phase-2/`.

**Why it matters.** The P4-C half can only be met by chart (a′), and that table would still lack the column. A strict fresh reader can return PARTIAL. The count then stays at 505, after a public merge.

**Fix.** Choose one before GATE-G56:
- **(a) Recommended: add the column to chart (a′) too.** Deliverable 1 already projects the value for every rates row, and the same hook works in `fig_rates`. The P4-C values are 560806–839114 ppm (high) and 514634–803669 ppm (low). AC-3 then allows two changed pages and the chart (a′) goldens. Measure the `/external/` page budget.
- **(b) Keep one page.** Then state the reading in the contract and ask the operator to accept it at GATE-G56, so that CAP10.1 doesn't decide it alone.

### F-04: 508 would be offered with no fresh verdict behind it

**Where.** Contract 433 l.32 offers 506 or 508. Contract 431 l.38 judges REQ-LB-223 and four deferral rows only.

**Evidence.** The signed matrix has REQ-LC-019 and REQ-LC-256 as PARTIAL. The only later basis is the coordinator's own dated note in `docs/build/reports/round9/CAPSTONE_CLOSURE.md` (l.92–96), read at `3c9be4b0`. CAP10.2 would copy it, and DOC10.1 would publish the number.

**Why it matters.** Every other id in the count has a verdict from a reader who didn't build it.

**Fix.** Add both ids to CAP10.1's matrix (two more rows, no code). Or remove 508 from GATE-G57 item 2. I recommend adding them.

## Minor

### F-05: R10.1 AC-6 fails a correct result
Contract 428 l.77 requires "the same `ok` lines … plus only this row's new cases". Deliverable 5 flips the case at `scripts/ci/test-check-ci-gating.sh` l.190, and the battery prints a refused case with "(rejected)" added. **Fix:** name that one changed line in AC-6.

### F-06: R10.1 AC-5 misses three producer forms
I widened check 7 in a scratch copy and probed it. It catches `{ …; } | grep -q`, `done | grep -q` and `( … ) | grep -q`, but it names the wrong line for the last form when the subshell opens the command (line 1 instead of 2). It doesn't see `sudo`, `timeout` or `xargs` before `grep`, `zgrep`, or `while read …; do grep -q`. None of these occurs in the tree today. Deliverable 7 still releases a claim about all of `scripts/`. **Fix:** add the three cases to AC-5 with the right line, and word the released claim "as check 7 reads it, within the limits the ADR lists".

### F-07: R10.1 AC-3 can't fail on a bad change
It tests git in a throwaway repository, and the planner already ran it. I repeated it with the same result. I also found two things the ADR should say:
- a commit in the clone can change the modification time of shared object files in the source, though not their bytes;
- `chmod u+w` followed by an in-place write to a pack in the clone **did corrupt the source's pack**. Git's read-only file mode blocked the same write without the `chmod`.

So the safety rests on no script changing files under the clone's `.git/objects`. **Fix:** replace AC-3 with a battery case that hashes the source's objects before and after one real `--head` leg. Or drop AC-3 and have the ADR state that condition.

### F-08: the new check against `--no-hardlinks` is outside the four items
Deliverable 2 (contract 428 l.47) is in neither deferral row's exit, and the operator limited the round to four items. A return of the option costs disk, not correctness. **Fix:** drop it and its part of AC-1, and let the ADR carry the rule. This answers planner question 1.

### F-09: DF-R9.19-2's withheld claim gets no disposition
The row withholds "that these checks can run side by side on a nearly full disk". Deliverable 7 handles only DF-R9.19-1's claims. Each run still writes about 0.6 GiB. **Fix:** say that the claim stays withheld, or release it with the measured figure and a limit.

### F-10: the new row for `head` is too narrow
ADR-0520 names other readers that stop early. If DF-R10.1-1 lists only `head`, closing it would release the wider claim. **Fix:** name the other readers in the row.

### F-11: "also when a test fails" isn't met for `r4_5c.rs`
Contract 429 l.25 promises cleanup when a test fails. `crates/hh-tls/tests/r4_5c.rs` l.258 removes its file only after the assertion passes. The DF row's exit also says "each listed test … through a guard on drop". **Fix:** give that one file a guard. Or tell the operator at GATE-G56 that the row closes with three named exceptions.

### F-12: separate registration pull request (GATE-G56 item 9 (b))
The poller's `closeout_check.py` needs a ticket closeout commit, so a registration-only pull request would be held. #519 merged on the operator's specific words. Under 9 (a) nothing from Round 10 has merged yet, and the ledger still says `buildBranchBase: claude/harnessharness-r9` and `pinnedBaseSha: 41f26f91…`. **Fix:** say both in item 9, and name the values to set: `083a9d0c…` and the new base branch.

### F-13: tell the operator the true size
The guard and the minimal tail do force four closing rows for a new round. But the operator was offered a small round, and this is eight rows: three tickets, two capstones, one docs row and two gates. The record also omits the smaller precedent: R9.19, and rows 339–344, were added after a finished tail without a new one. **Fix:** state both in GATE-G56 item 2, with the reason for choosing a full round.

### F-14: GATE-G56 asks more than it needs to
It has 11 items. Items 2 and 3, 4 and 5, and 8 and 9 can each be one question. Item 6 needs no answer if the default is taken, because the default adds no dependency. **Fix:** merge them, and move item 6 to "for the record".

### F-15: two disk rules for the same act
Contract 428 l.96 lowers the start level for a clone to the 15 GiB floor once AC-2 is recorded. Contract 430 l.83 keeps 18.5 GiB for any step that copies the repository. **Fix:** use one rule after R10.1 lands.

## Nits

- **N-1:** `r4_4.rs` and `r4_4b.rs` in hh-xcheck leave a file, not a directory. The guard, or a directory around the file, must cover that.
- **N-2:** `tmp()` in `crates/hh-hir/tests/cli_ops.rs` (l.19) gives every test in the process the same directory. A guard there must be unique per call, or one test removes another's files.
- **N-3:** cells added through the hook must carry the `ext-v` class themselves, or the external-styling check fails.
- **N-4:** `scripts/launch/kit-images.py` l.62 captures `#fig-dw-p2`. Its stored image record may stop reproducing. I didn't check whether it still does today.
- **N-5:** the claims category for NR-32 says "at the Round-9 acceptance". A new claims row for DOC10.1 is cleaner than re-pointing that one.

## Answers to the planner's questions

1. **The `--no-hardlinks` check:** not worth it; see F-08.
2. **A guard per crate:** yes. It follows ADR-0516 and needs no dependency change.
3. **The 66 `head` pipelines:** I read the list and opened the ones that looked able to affect a result, about 20. None can turn a failure into a silent pass. A few feed a verdict (`scripts/ci/check-release-workflow.sh` 56, 106, 108, 109, 125; `check-compute-receipts.sh` 71; `check-bm-tools.sh` 46; `check-gce-backend.sh` 310, 386). Their producers print a few lines, and a break would keep the value or stop the script with an error. Leaving them is acceptable.
4. **The closure by hand:** yes, for one id, or for three if F-04 is accepted.

## Checked and found sound

- **Why the option is there.** The history of `--no-hardlinks` is as the plan says: `9e40bed8`, then nine copies, with no recorded reason.
- **Hard links.** In my throwaway repository, a clone from a linked worktree shared its objects. A commit, `git gc --prune=now` and a second clone left the source's bytes unchanged. The ten scripts and the Python they run use only reading git commands in the clone, plus `checkout`.
- **AC-2 can fail.** Counting files with one link measures the real saving. Don't repack the source during the measurement.
- **The 18 pipelines.** My widened scan gives the same 18 in 12 files, and 66 into `head` in 29 files. A separate regex scan over shell, Python and YAML agrees.
- **The conversion form.** `v=$(cmd) && grep -q … <<<"$v"` gave the old verdict for a match, no match, an empty value and a failing producer on bash 3.2. The one difference is `grep -qv` on an empty value, which the contract already warns about. It occurs at `test-check-examples.sh` 153, where it can't be reached.
- **Hash pins.** Only `docs/build/runs/R8.36b.md` records the hash of an edited script, as the contract says.
- **The Rust recount.** Exactly 23 files in 7 crates match the row. My count of the wider set is 204 files in 29 crates, against the plan's "about 203 in 30".
- **The temp check.** `lib-temp-hygiene.sh run` returns 3 for a passing command that leaves something, and 0 when clean, so AC-1's form works once F-02 is fixed.
- **The site values.** The three P2-10 intervals match the pinned record. Only `external.json` should change among the site data, and no publication record or `inputs.json` entry has to move.
- **The guard.** I ran it: PASS, with `HOLD — gate GATE-G56 pending — RETURN PASS`. Its round-specific checks run only for Rounds 6, 8 and 9, as the record says.
- **The stops.** R10.3 and DOC10.1 each need the operator's own merge words. GATE-G57 is forced by the guard. I found no stop to remove beyond the option in item 10 (b).

## Not checked

- Any cargo run, so F-02 is from the sources and from how cargo builds dependencies.
- The site build, its batteries and the measured size of `/phase-2/` and `/external/`. F-01 used the site's own chart and audit code on one figure.
- A before-and-after clone of this repository.
- The build-memory validator (the record reports 0 violations, 75 warnings).
- Whether `crates/hh-varhost/tests/protocol.rs` leaves nothing. It names a path and attaches in memory; AC-1's run will show it.
