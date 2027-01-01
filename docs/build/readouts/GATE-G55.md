<!--
  Readout for docs/tickets/424_GATE-G55__accept.md (manifest 424, Round 9, gate — the round's acceptance).
  Drafted by CAP9.2 (manifest 423, deliverable 5) from docs/build/readouts/_TEMPLATE.md. APPEND-ONLY: the
  `Status:` line is the only line that ever changes; signing APPENDS the Signature block and never edits or
  deletes anything above it.
-->
# GATE-G55 readout — Round-9 acceptance
Status: PASSED   <!-- the ONLY line that may change: → PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE -->

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is
> approval.

## Criterion (verbatim)

From the contract `docs/tickets/424_GATE-G55__accept.md`:

> The build-memory tail's GATE-ACCEPT role, as Round 8 used it (GATE-G48's criterion, verbatim from launch spec §7.3.1, read for Round 9): "Accept the round". The operator's Round-9 scope row (LEDGER GATE DECISIONS 2026-12-24T04:04:19Z) defines what the round is: "cleanup of the Round-8 routing register" and "a GAP-DX1 re-run".

Pre-registered thresholds (verbatim):

> 1. CAP9.1's verdicts over the Round-9 coverage register (its frozen base plus the amendments record, the appended re-run ids included).
> 2. CAP9.2's two sums (*engineering closed*, *requirement satisfied*), spend per kind (HUMAN-H37), the routing register (every unsatisfied id and DF row with owner and trigger; "a routed id is routed, never satisfied"), the live reads (VD at the merged tip, release, settings including GH-7), accepted deviations listed.
> 3. Every gate and HUMAN row of Round 9 dispositioned (PASSED, DONE, DECLINED or `unused{…}`) before this gate.
> 4. Decision form: verbatim acceptance or re-scope. Credentials: none.

DEFERRALS rule 4: this gate does not pass while an `OPEN` row scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims. `bash scripts/deferrals-open.sh` lists nine; items 4 to 9 below cover all nine.

## Evidence (per item: source, date of the read, layer reached)

- Verdicts — `docs/build/reports/round9/COVERAGE_MATRIX.csv`, `CAPSTONE_GAP_ANALYSIS.md` — recorded 2026-12-31T08:36:07Z — layer: engineered.
- Sums, spend table, routing register, ADR count — `docs/build/reports/2026-12-31-cap9.2-closure.json` (`cap5_closure.py --round 9`, 17 of 17 checks), `round9/ROUTING_REGISTER.md`, `round9/SPEND_TABLE.md`, `round9/CAPSTONE_CLOSURE.md` — computed 2026-12-31 — layer: engineered.
- Spend — `docs/build/readouts/HUMAN-H37.md` (DONE 2026-12-31T08:18:56Z) — layer: n/a, no bill exists.
- Deployed site — `docs/build/reports/site/2026-12-31-deploy-verify-7edb7e5a.json` — fetched 2026-12-31T10:10:57Z — layer: public.
- Release, settings with GH-7, Pages, deploy list, main head — `round9/2026-12-31-cap9.2-live-reads.json`, LR-1 to LR-9 — read 2026-12-31T10:10:59Z to 10:11:02Z — layer: public.

<!-- agent-drafted:begin sha256=84ae4c84017f1f3ff0959f181fbf9633a4ccf356a2e43cde33af848e29ebcc11 -->
GATE-G55 accepts Round 9. Each item is decided separately. The recommendations are the agent's and decide nothing.

**What Round 9 did.** It took 26 requirement ids that Round 8 left unsatisfied. Nine are now satisfied, and 17 are not: 12 waived and 5 partial. It billed nothing on record. The live site matches its build at main `7edb7e5a`.

### Results

1. **Verdicts and sums.** CAP9.1 judged 26 ids: 7 MET, 2 MET-DIFFERENTLY, 12 WAIVED, 5 PARTIAL. It also judged 18 DEFERRALS rows (14 met, 1 partial, 3 not run) and 2 doc gaps (both met). Both sums rise from 496 to **505 of 522**; the closure report § 1 lists the nine moves.
   - Accept (recommended): 505/522 becomes the sum of record.
   - Return it with a question: the round stays open until it is answered.

2. **Spend.** The GAP-DX1 re-run was declined, so its cost is `n/a{dx1_rerun_declined}`. The other Round-9 rows are $0 with no billed act. That rests on the contracts and records; no billing export was read.
   - Accept on the records (recommended): leaves the $0 without an independent billing check.
   - Ask for a read-only billing read first: one more step before acceptance.

3. **Deployed site.** The current site is verified: 100 files, 0 mismatches. Main deployed 19 times since Round 8's last verified deploy, and every Pages run succeeded. Only the last two have their own byte comparison; the other 17 can no longer be checked.
   - Accept with the 17 disclosed, as you did for 19 at GATE-G48 (recommended): leaves those 17 without a byte check.
   - Require a check after every merge from now on: needs a new step in the merge process.

### Open rows from CAP9.1 (DEFERRALS rule 4)

4. **DF-CAP9.1-1: a missing table column.** The first chart table on `/phase-2/` lacks Hugging Face's own interval, labelled as its rule. REQ-LB-223 asks for it, and the pinned record holds the value. Withheld: that REQ-LB-223 is met.
   - Leave it with a trigger, the next ticket that changes that chart or table (recommended): REQ-LB-223 stays PARTIAL.
   - Schedule a site row now: another public-surface change for one column.
   - Reword the requirement by amendment and ADR: the column is never added.

5. **DF-CAP9.1-3: a random CI failure.** A shell pattern that can fail on a broken pipe turned main red once, at `a2b1733f`. It appears in 21 scripts. Withheld: that no shell check can fail at random this way.
   - Schedule one small hygiene row (recommended): the risk stays until it lands.
   - Leave it with a trigger, the next ticket touching those scripts or the next such failure: random red runs stay possible.

6. **DF-CAP9.1-4: a test page at the size limit.** A site-test page sits at the 12,288-byte cap and failed once by one byte, cause unknown. Real pages keep at least 2,560 bytes of room. Withheld: that the test page has a stated margin.
   - Add it to item 5's hygiene row (recommended): leaves the cause unknown until then.
   - Leave it with a trigger, its next failure or the next ticket touching that test.

7. **DF-CAP9.1-5: leftover temporary folders.** 23 Rust test files never delete theirs. No result depends on it; it costs disk space. Withheld: that the Rust tests leave no temporary folder.
   - Leave it with a trigger, the next ticket touching one of those files (recommended): leftovers continue.
   - Schedule a row now: it needs a Rust build and touches seven crates.

8. **DF-CAP9.1-2: five outdated reader docs.** They still describe the records from before the Round-9 landing. REQ-LC-256 and its alias REQ-LC-019 stay PARTIAL until fixed. Withheld: that the evidence card states the current dataset pin.
   - Confirm DOC9.1 as owner, running right after this gate (recommended): the docs stay outdated until it merges.
   - Hold DOC9.1: they stay outdated with no date.

### Rows and waivers you already ruled on

9. **Four deferred rows.** You own all four. Rule 4 needs them dispositioned here; you can pull any one out.

   | row | what is not done | trigger | withheld claim |
   |---|---|---|---|
   | DF-R8.10-1 | full baseline name on `/phase-4/` and in the docs (REQ-LA-009) | you reword the requirement, or a pinned record states "verdict-level parity with the original untested" | the full baseline name |
   | DF-R8.16-1 | the P4-C network share (REQ-LA-206) | you authorize a pin of the 220 stores | any P4-C network share or residual |
   | DF-CAP8.2-2 | GitHub's automatic branch deletion (GH-7) | the merge tooling is tested against deleted branches | that the setting is on |
   | DF-R9.15-1 | re-reading 141 Wc cell reports under the fixed classifier | you authorize a local, checked copy of that archive | that no Wc classification changed |

   - Keep all four as ruled (recommended): all four stay undone.
   - Reopen one: it needs its own scoped row.

10. **Twelve waived ids.** Ten cover the launch posts (ADR-0504) and two the launch freeze (ADR-0499). ADR-0499's trigger fired in Round 9, because seven public changes merged before any post. The rule for that case is to hold the posts, and there were none. The note recording this was due on 2026-12-25 and written on 2026-12-31.
    - Carry the waivers forward and accept the late note (recommended): the 12 ids stay unsatisfied.
    - Reopen either ADR: posts or a freeze would need new work.

### ADRs still marked `Proposed`

Forty-four merged ADRs read `Proposed`. CAP9.1 did not report this. No id depends on it under Round 8's reading.

11. **Round 9's eight** (ADR-0510, 0511, 0512, 0513, 0515, 0517, 0518, 0519). They record choices made inside contracts you approved, and four carry out rulings you gave.
    - Accept all eight by dated status notes (recommended): nothing left undone for Round 9.
    - Accept only the four that carry out your rulings (0515, 0517, 0518, 0519): four stay Proposed.
    - Leave them: the index keeps showing merged decisions as undecided.

12. **The 36 older ones** (ADR-0362, 0440 to 0442, 0465 to 0490, 0492 to 0495, 0497, 0503). You accepted two others and one decision of ADR-0471 at GATE-G48, and left these.
    - Leave them, and record that `Proposed` means "in force, not individually accepted" (recommended): 36 stay without your acceptance.
    - Accept them as a group: quick, but you would accept 36 texts without a review.
    - Schedule a review row: the most work.

### The round

13. **Accept Round 9, or re-scope it.** Recommended: accept, once items 1 to 12 are decided. Every earlier Round-9 gate and HUMAN row is PASSED, DONE or unused. Accepting also accepts these departures, each already ruled or recorded:
    - two ids met differently: the README quickstart reference (ADR-0508);
    - R9.7 split into R9.17 and R9.18, and R9.17 finished past its 200K-token stop (your waiver, 2026-12-30T02:59:36Z);
    - lower disk start lines for R9.6, R9.14 and R9.18 (your rulings);
    - GATE-G51 and GATE-G52 signed before their rows were reached;
    - one unmerged R9.11 commit rewritten to clear a false secret-scan alarm;
    - a cargo build that CAP9.1 started by mistake, with no effect on a record.

    Accepting lets DOC9.1 start. It authorizes no spend and no merge.
<!-- agent-drafted:end -->

## Signature   <!-- appended at signing; nothing above is edited or deleted -->
Operator decisions, items 1–4 (verbatim, received 2026-12-31T20:13:54Z via Claude Code orchestrator session, structured-question dialog): item 1 "Accept 505 of 522 (Recommended)" (verbatim_sha256 `b23de8ae47300f14ce9dfa54ef65c90ee2c5407398fd26a5bb78fd7c4151820b`); item 2 "Accept on the records (Recommended)" (verbatim_sha256 `255ee150f571f2be7597243856e3be2614cfdfea9974ee5de9133d135dfff0e6`); item 3 "Accept, 17 disclosed (Recommended)" (verbatim_sha256 `28629f676fe77235229750db60cb8c598dbf23f37b50fda8179f833cd9e6a8a7`); item 4 "Leave it with a trigger (Recommended)" (verbatim_sha256 `a5b01a02f4af0be5c233842355951a75d5d5bdc8dfe47b4d12acb19e983a317a`).
Operator decisions, items 5–8 (verbatim, received 2026-12-31T20:14:12Z, same channel): item 5 "Schedule one small fix ticket (Recommended)" (verbatim_sha256 `db85e06b5dd7020b7b46c592057aa9a4ee9912c44a32ff133849efbf7e89cc03`); item 6 "Add it to the item 5 ticket (Recommended)" (verbatim_sha256 `65b407959e479784e51ed9c102ac9f00e5bc89ed1afe1ed6f7316ed85f488798`); item 7 "Leave it with a trigger (Recommended)" (verbatim_sha256 `a5b01a02f4af0be5c233842355951a75d5d5bdc8dfe47b4d12acb19e983a317a`); item 8 "Confirm DOC9.1 (Recommended)" (verbatim_sha256 `23202f6ed1d4e883125aedb55212c6c38533d142a82c1bf7830da4d922dfb159`).
Operator decisions, items 9–12 (verbatim, received 2026-12-31T21:36:46Z, same channel): item 9 "Keep all four as ruled (Recommended)" (verbatim_sha256 `bafb133d1769631f4805e1193fc6fac7adea478ba47614ed4aa4acd19844b460`); item 10 "Carry forward, accept late note (Recommended)" (verbatim_sha256 `9dc4bfe1cac048403b461d5d96883055454a6bd342d50f4ddf0e353be33e83c3`); item 11 "Accept all eight (Recommended)" (verbatim_sha256 `16d789e1ea48a9dd30eadadf8aa7a3946e20675c80d4ba03578040c863c987a4`); item 12 "Leave them, record the meaning (Recommended)" (verbatim_sha256 `bd02938978be150f6dfb2572b6b86f3ab4c3abcbf6a0246360b64b615b30d3ea`).
Operator decision, item 13 (verbatim, received 2026-12-31T21:53:54Z, same channel): "I accept Round 9 and sign GATE-G55 as PASSED (Recommended)" — verbatim_sha256 55e3699fd515607e53ba28d6c41c23fd6b3933e84bd6f5d9dd97988fc580e1ad
GATE DECISIONS row: 2026-12-31T21:53:54Z | GATE-G55
Operator confirmation of agent-drafted text (verbatim, 2026-12-31T21:53:54Z): "I accept Round 9 and sign GATE-G55 as PASSED (Recommended)" — covers sha256:84ae4c84017f. Recorder's note: the dialogs put each of the block's 13 items to the operator in shorter words, with the same choices, and the signing question listed the six departures of item 13. They did not print this prefix. The marked block holds the only agent-drafted text in this file.
Items 5 and 6: the dialog said that the one hygiene ticket runs after DOC9.1, fixes all 21 scripts, adds a check so that the pattern cannot return, finds the cause of the test page's failure and gives that page a stated margin. The readout did not fix the ticket's place; the operator chose the dialog's wording.
Item 12: in this repository's older ADRs, `Proposed` means "in force, not individually accepted". No text of the 36 was accepted here.
Main at signing: `abdbd97b908bfb3c4f4f9e4d27f065f931d627a1` (#536, CAP9.2).
What follows: DOC9.1 (manifest 425), then the hygiene ticket, which needs a scoped insert first. Neither may spend or merge on this signature.
Signed by: the operator. Recorded by Claude Code (Opus 5.6) orchestrator session, which does not sign.
