# DOC9.1 — Round-9 docs refresh (manifest 425)

- **Spec:** `docs/tickets/425_DOC9.1__docs.md` with its five dated notes; contract 419 deliverable 6 (the stale-line table).
- **Authority:** GATE-G55 PASSED 2026-12-31T21:53:54Z (`docs/build/readouts/GATE-G55.md`), items 8 (DF-CAP9.1-2 is this row's) and 12 (what `Proposed` means on the older ADRs).
- **Base / branch:** `claude/harnessharness-doc9.1` @ `f784893e`, worked on directly; main is `abdbd97b`.
- **Config:** all phases on; one stop at 350K tokens; no cargo command.

Harness: claude-code/claude-opus-5-6/subagent
Skills: `/Users/stevenvitali/.claude-episteme-2/skills` (implement-spec, refresh-repo-docs, agent-docs); build-memory validator from `/Users/stevenvitali/agent-skills`
Started: 2026-12-31T22:15:49Z (the first recorded `date -u` of the session)

## Deferrals read

`bash scripts/deferrals-open.sh`, before any edit: nine rows (DF-R8.10-1, DF-R8.16-1, DF-CAP8.2-2, DF-R9.15-1, DF-CAP9.1-1 to DF-CAP9.1-5). Only DF-CAP9.1-2 is this row's. Nothing else is unblocked by a docs change.

## Reproduce steps

`docs/reproduce-results.md` changed the commands of its publication-record check (section 3) and its dataset check (section 6). Both were run as written on the page, in this worktree. The files they read were equal to `f784893e` (`git diff --quiet f784893e -- docs/results/publication docs/build/reports/archive scripts/check-publication.sh`). The other sections were not run again.

```sh
bash scripts/check-publication.sh

python3 - <<'EOF'
import hashlib, json
rec = json.load(open("docs/results/publication/phase-2-2026-12-30.json"))
for i in rec["inputs"]:
    got = hashlib.sha256(open(i["path"], "rb").read()).hexdigest()
    print("ok  " if got == i["sha256"] else "BAD ", i["path"])
EOF

python3 - <<'EOF'
import json
pub = json.load(open("docs/results/publication/phase-2-2026-12-30.json"))
scan = json.load(open(pub["dataset"]["secret_scan_ref"]))
want = {f["path"]: f["sha256"] for f in scan["files"]}
print(pub["dataset"]["revision"])
print(want["p4c/2026-11-26-fp-p4c-confirmation.json"])
EOF
curl -sSL "https://huggingface.co/datasets/SteveVitali/harnessharness-archive/resolve/e76a2a77895b32fd154cd3c53b7e24506ff81bfc/p4c/2026-11-26-fp-p4c-confirmation.json" | shasum -a 256
shasum -a 256 docs/build/reports/2026-11-26-fp-p4c-confirmation.json
```

Output:

```text
--- block ## 3.
2026-12-31T22:20:59Z
check-publication: OK — 23 publication record(s) (6 chain head(s)); 10 strict record(s), 0 disclosed pre-launch defect(s); manifest rows and checklist present; 19 producer record(s) under docs/build/reports/, none named in inputs.json before landing
--- block ## 3.
2026-12-31T22:21:00Z
ok   docs/build/reports/2026-11-10-fp-prereg.json
ok   docs/build/reports/2026-11-19-fp-w4-flagged-review.json
ok   docs/build/reports/2026-11-19-fp-w4-outcomes.json
ok   docs/build/reports/2026-11-20-fp-w4x-flag-analysis.json
ok   docs/build/reports/2026-11-20-fp-w4x-outcomes.json
ok   docs/build/reports/2026-11-20-fp-w4x-results-p2-fp-frozen.json
--- block ## 6.
2026-12-31T22:21:01Z
e76a2a77895b32fd154cd3c53b7e24506ff81bfc
ebaf0b17f7c3ae22b1be39f2c646a17c58b4c4e23b7b233c3ede9c754752f44c
ebaf0b17f7c3ae22b1be39f2c646a17c58b4c4e23b7b233c3ede9c754752f44c  -
ebaf0b17f7c3ae22b1be39f2c646a17c58b4c4e23b7b233c3ede9c754752f44c  docs/build/reports/2026-11-26-fp-p4c-confirmation.json
```

## The changes

Every changed sentence, old and new: `docs/build/pr/DOC9.1.md`. Each listed line was confirmed stale at `f784893e` before the edit.

**On the contract's list (DF-CAP9.1-2):** `docs/status.md` (current external record; phase-2 dataset revision), `docs/evidence.md` [results-site] (phase-2 and external heads; revisions), `docs/reproduce-results.md` sections 3 and 6, `docs/README.md` (the checklist's gates), `docs/results/README.md` (where the external page comes from).

**Found beyond the list:**

1. `docs/status.md`: the header date, commit and gate; the release live read; the current phase-2 record; the deploy check; the GAP-DX1 row without the correction; the spend row silent on Round 9; "Round 9 … has not started".
2. `docs/evidence.md` [results-site]: the scope without the correction; the deploy check of 2026-12-23.
3. `docs/results/README.md`: the narrative without the correction; the phase-2 page's record and revision; the record table, which says it lists every record, without the 2026-12-29 correction and addendum (one row appended).
4. `docs/faq.md`: the GAP-DX1 answer without the correction (147 words, cap 150).
5. `docs/README.md`: no link to the Round-9 plan; the meaning of `Proposed` (GATE-G55 item 12) stated nowhere.
6. `AGENTS.md`: the entry points named Round 8's readout and register; the one gate-status reader (ADR-0512) unnamed. `docs/AGENTS.md`: the write-up's frozen block (ADR-0519) unnamed. In both, "guard 1.3.0" is now "1.3.0 and later".

**NR-32.** The claims trace refuses an unbound number on the status page, so `scripts/claims/register.json` gains one row for 505 and 522, read from `docs/build/reports/2026-12-31-cap9.2-closure.json`. ADR-0489 already decides this mechanism; no new ADR.

**Left alone:** `CHANGELOG.md` (written per release); the launch kit files and the write-up (historical); `docs/results/publication/` and `scripts/site/config/inputs.json`.

## REQ-LC-256 and REQ-LC-019 (for the operator; no sum changed)

The clause asks that the [results-site] and [config-sweep] cards describe the phase-4 second pass, its completion and the current dataset pin, keep the State line, and keep the pinned links. The one part CAP9.1 found broken was the pin and two heads. Both cards now name the chain heads, and the revisions equal each head's `dataset.revision`. The State line and both links are unchanged. My reading is that both ids are met. The sum of record stays 505 of 522 until the operator moves it.

## Live reads

- Deploy check of main `abdbd97b`: fetched 2026-12-31T22:18:04Z, 100 files, 0 mismatches, Pages run 52958313423 `success`; record `docs/build/reports/site/2026-12-31-deploy-verify-abdbd97b.json`. Its public tree stamp changes with every push to main.
- Latest release v0.2.0: `LR-3`, read by CAP9.2 between 2026-12-31T10:10:59Z and 10:11:00Z; read again with `gh api` at 2026-12-31T22:17:41Z, same tag.
- The dataset file of reproduce section 6 at `e76a2a77…`: digest equal to the committed packet.

## Site comparison

`f784893e` against `3d573f9e`, public and internal profiles, detached scratch worktrees, one build at a time: 100 files on each side, none added or removed. 76 files differ raw, all through the embedded commit id; after normalizing it, 0 differ. Dates, digest and packet count needed no normalizing. No page changes. The commits after `3d573f9e` touch two words-only lines in `docs/faq.md` and `docs/status.md`, which the build does not read, and records.

## Independent review

A fresh sub-agent reviewed `f784893e..3d573f9e` read-only: accept with fixes. Both fixes are in `e27483ef`: the FAQ said a trial "could be graded" where the record says none was graded, and the status page now says the phase-2 page says "more" about the flag review.
It also left an untracked claims-trace record in this worktree, which I removed by exact path.

## CI failure at `a852409b` and its fix

- **Failure:** run 53048413978, ubuntu, step "CI scripts self-test", `scripts/ci/test-check-reader-docs.sh`, case "pre-landing tree: the signed block passes [results]". The seed's `docs/status.md` linked `phase-2-2026-12-30.json` and `external-2026-12-30.json`, which did not resolve ([anchors]). I had not run this battery before pushing.
- **Cause:** the test helper `scripts/ci/landing-state.py SEED pre` removes the newest batch's records but left the pages' links to them. The page was right; no page linked those records before this row.
- **Fix, in the helper:** in `pre`, a link to a removed record points to the record it supersedes, read from the committed draft; a unit's first record has no predecessor, so its link becomes plain text. No case is skipped and no leg is changed.
- **For the next landing:** the battery now plants a link to every record of the newest batch in both states, so it does not depend on what the page links; a unit case covers both link forms.
- **Proof:** the battery passes at `16ba8a86` (22:34:14Z). With the helper's one call removed, the same battery fails with CI's exact two [anchors] messages and nothing else (22:35:53Z); the helper was then restored. `test-check-claims-trace.sh`, the other user of the helper, passed at the old head and the new one: that trace does not resolve links. No other reader page linked the two records in the seed.

## Evidence log

Committed HEAD `16ba8a86`, clean clones, each exit 0: position, trace, contributing, examples, reader-docs (11 legs), mode-map (67 rows), relocations (21 entries), claims-trace (260 numerals, 25 surfaces; record to scratch). Working tree: the same eight, plus living-docs, bm-tools, publication, `register.py --check`, `build.py --check`, check-kit and frozen-refs (238 hits, all classified) — exit 0. `check-site.sh` internal and public: 21 legs each.

Self-tests, each exit 0: position, living-docs, mode-map, contributing, trace, claims-trace, publication, reader-docs, examples, kit, `test_claims.py`, `test_rehearse.py`.

agent-docs detector: 5 docs, 0 issues.

**Counts:** 38 checks passed at their last run, 0 failed, 0 skipped. The live legs of position, trace, contributing and examples report `skipped` by design (ADR-0363). Repeats:

- claims-trace, working tree: failed first on five unbound numbers in my wording; passed after a reword.
- reader-docs battery: failed in CI at `a852409b`; passed after the helper fix.
- relocations and claims-trace `--head`: run twice, because their first runs outlived the runner that would have reported their exit codes.

No cargo command ran here. Build, tests, format and the example runs are CI only, at the commit on the `ci:` line.

## Deviations

1. **Two copying loops overlapped** (22:24Z): my reviewer sub-agent ran `--head` checks in `rev.4znqeX` while my self-test loop ran, and free space fell to 17 GiB. I had not told it to run one at a time. Its loop was ended and its directory removed.
2. **A clone began at about 22:38:51Z with 17.8 GiB free**, under the 18.5 GiB start line, as the coordinator read it. My runner tested for 18.5 GiB before each step but did not log the reading, so I cannot show the start figure. A clone lowers free space by about 3 GiB while it runs. The remaining steps ran under a runner that logs free space on `/System/Volumes/Data`, waits at the line and stops at 16 GiB: starts at 20.1 GiB, lowest 17.2 GiB.
3. **One push before its battery ran:** `a852409b` went to CI with the reader-docs battery still owed.
4. **Outside the docs:** `scripts/claims/register.json` (NR-32), `scripts/ci/landing-state.py` and `scripts/ci/test-check-reader-docs.sh`. None is public surface.

## Deferrals

- **Closed:** DF-CAP9.1-2, citing `e27483ef`.
- **Opened:** none. `deferrals-open.sh` after the edit: eight rows.

## Gap table

| item | required layer | achieved layer | status | evidence |
|---|---|---|---|---|
| Deliverable 1, `refresh-repo-docs` | engineered | engineered | met | § The changes; detector and frozen-refs green |
| Deliverable 2, `agent-docs` | engineered | engineered | met | `AGENTS.md`, `docs/AGENTS.md`; detector 0 issues |
| AC-1 live statements and doc checkers | engineered | engineered, public live read | met | deploy record fetched 22:18:04Z, under 24 h at the commit; checkers green in both modes |
| AC-2 RI-01…RI-16; size | engineered | engineered | met | rows below; under 200 changed lines outside records, of 600 |
| AC-3 universal phase gate | engineered | engineered | met at close | the helper's test fails without the fix; DF row stamped; no ADR owed (ADR-0489 decides NR-32's mechanism); CI read below |
| Note 2026-12-28 and 12-30 (control's name, GAP-DX1) | engineered | engineered | met | no full-name text added; the FAQ's "HH-native mini-swe-agent port" stays, since it does not call the control "mini-swe-agent" alone; the correction stands beside the result of record, labelled post hoc |
| Note 2026-12-30 (`p2-fp` block) | engineered | engineered | met | the write-up is unchanged |
| Note 2026-12-30 (stale lines), 2026-12-31 (DF-CAP9.1-2; R9.19 next) | engineered | engineered | met | § The changes; no reader doc states DF-CAP9.1-3 or DF-CAP9.1-4 |
| GATE-G55 item 12 | engineered | engineered | met | `docs/README.md`, the row that links the ADR index; it covers exactly the 36 |
| Out of scope | — | — | met | no publication record, `inputs.json`, readout, other contract or signed text changed |
| RI-01 no promotion | — | — | met | evidence states unchanged; `inconclusive{unresolved_cell}` verbatim |
| RI-02 claims only from the register | — | — | met | trace 260 numerals, 0 unbound |
| RI-03 `inputs.json` | — | — | met | untouched |
| RI-04 generated by generators | — | — | met | `register.json` through `register.py`'s writer; no generated page edited |
| RI-05 append-only | — | — | met | one row appended in the results index; history regions otherwise unchanged |
| RI-06 pins with self-tests | — | — | met | batteries green |
| RI-07 no dependency | — | — | met | none |
| RI-08 shell/Python writes; `git show --stat` | — | — | met | per commit |
| RI-09 doc checkers in both modes | — | — | met | § Evidence log |
| RI-10 secrets | — | — | met | gitleaks clean before each push |
| RI-11 external acts | — | — | met | push and one PR on this repository only |
| RI-12 external labelling | — | — | met | "descriptive; not causal" kept |
| RI-13 evidence labels | — | — | met | "internal record; not outside-verified" kept |
| RI-14 aliases never ids | — | — | met | REQ-LC-019 named as an alias |
| RI-15 no merge | — | — | met | PR open |
| RI-16 deferrals first | — | — | met | § Deferrals read |
| BM-CLOCK-01 | — | — | met | every stamp from `date -u` or its record |
| BM-CI-01 | — | — | met at close | `ci:` line |
| BM-STATUS-01 | — | — | met | layers stated; one lead token flipped with its evidence |
| BM-GATE-05…09 | — | — | met | gate words quoted from the readout; nothing signed |
| BM-PROD-01 | — | — | met | no production mutation |
| BM-TEST-01 | — | — | met | the battery reads the newest batch from the plans, not a pinned name |
| BM-HARNESS-01 | — | — | met | header |

## Resume point (stopped before the 350K-token line; the ticket is not closed)

Done and committed: every docs change, the CI fix, all local checks, the review, the gap table, and DF-CAP9.1-2 DONE. No reader-facing text is owed.

Left for a fresh worker, in order:

1. Read CI on the pushed head of PR #537 and put the `ci:` line at the end of this file. A macOS failure only on the `test-check-site.sh` budgets line is DF-CAP9.1-4: rerun it.
2. Append the BUILD_INDEX row 425 and the PHASE LOG entry; set CURRENT STATE `lastCompleted: DOC9.1`, `nextTicket: R9.19`, `updatedAt`.
3. Set `Closed:`, then the trace line (`build-trace.py record`, base `f784893e`) and the digest, as CAP9.2's close commit `ac63e341` did.
4. Run the build-memory validator (0 violations; 75 warnings is the baseline) and the guard (expected route: R9.19). Neither has run on the edited tree. The guard passed at `f784893e` before any edit; its route line was not captured there.
5. Set the PR body on GitHub again from `docs/build/pr/DOC9.1.md` only if that file changes; run gitleaks, commit, push, and read CI on the final head.
6. Delete this run's scratch directory by its exact path (`doc91`, in the session scratchpad).

## Second run (records only)

Harness (second run): claude-code/claude-opus-5-6/subagent, at `2ce394ad`, tree clean and equal to origin. It finishes the steps of the resume point above and changes no reader-facing text and no script.

- **Facts checked against the commits:** `git diff --stat f784893e 2ce394ad` lists 16 files; 199 changed lines (added plus deleted) are outside `docs/build/` and `DEFERRALS.md`, so AC-2's "under 200" holds. The 38 checks add up from the evidence log: 8 at committed HEAD, 15 on the working tree, 2 site runs, 12 self-tests, 1 detector. DF-CAP9.1-2 reads DONE. The figures in deviation 2 come from the first run and the coordinator; no commit can show them.
- **One addition:** the failure at `a852409b` was on macOS as well as ubuntu, at the same step, with the same two [anchors] messages.

## CI (BM-CI-01)

- `a852409b`, run 53048413978: gitleaks and cargo-deny passed; ubuntu and macOS failed at "CI scripts self-test". Fixed at `16ba8a86` (section "CI failure at `a852409b` and its fix").
- `2ce394ad`, run 53050780613, read 2026-12-31T23:42:26Z: pass #537@2ce394a (gitleaks (full history + PR diff) 53050780613; cargo-deny (licenses · advisories · bans · sources) 53050780613; build · test · fmt · drift (ubuntu-latest) 53050780613; build · test · fmt · drift (macos-latest) 53050780613). No job was rerun.

The close commit's own CI is read after the push and given in the report to the coordinator.

## Close

- 2026-12-31T23:42:26Z: CURRENT STATE `lastCompleted: DOC9.1`, `nextTicket: R9.19`; PHASE LOG entry; BUILD_INDEX row 425; trace; operator digest.
- Validator: 0 violations, 75 warnings (the baseline). Guard at close: `verdict PASS`, `route: DISPATCH — R9.19`.
- The trace measures the second run's tokens only; its start time is the first run's.
- Not merged. The merge is the operator's.

ci: pass #537@2ce394a (gitleaks (full history + PR diff) 53050780613; cargo-deny (licenses · advisories · bans · sources) 53050780613; build · test · fmt · drift (ubuntu-latest) 53050780613; build · test · fmt · drift (macos-latest) 53050780613)
Closed: 2026-12-31T23:42:26Z
