<!--
  Readout for docs/tickets/400_GATE-G48__accept.md (manifest 400, Round 8, gate — the round's
  acceptance). Drafted by CAP8.2 (manifest 399, contract deliverable 4) from
  docs/build/readouts/_TEMPLATE.md. APPEND-ONLY: the `Status:` line is the only line that ever
  changes; signing APPENDS the Signature block and never edits or deletes anything above it.
-->
# GATE-G48 readout — Round-8 acceptance
Status: PASSED   <!-- the ONLY line that may change: → SIGNED | PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE -->

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is
> approval.

## Criterion (verbatim)

Spec §7.3.1 gate row, as quoted in the contract `docs/tickets/400_GATE-G48__accept.md`:

> | **GATE-G48** (Round-8 acceptance; GATE-ACCEPT role) | Accept the round | CAP8.1's verdicts over the REQ-L coverage matrix; CAP8.2's two sums, spend per kind (HUMAN-H28), the routing register (every unsatisfied id with owner and trigger; "a routed id is routed, never satisfied"), live reads (VD-2, release, settings), the launch outcome record, accepted deviations listed | verbatim acceptance or re-scope; none | DOC8.1 |

> | REQ-LH-018 | GATE-G48 SHALL be the Round-8 acceptance role, distinct from GATE-G45, and SHALL follow the GAP-DX1 block or its decline. *Basis:* C-14 · *OL:* OL-07 · *Source:* note 57 l.594 | `AC-7.10-18` · det · E — Tail-roles leg; manifest order | GATE-G48 |

Pre-registered thresholds (contract, verbatim): 1. CAP8.1's verdicts over the REQ-L coverage matrix. 2. CAP8.2's two sums (*engineering closed*, *requirement satisfied*), spend per kind (HUMAN-H28), the routing register (every unsatisfied id with owner and trigger; "a routed id is routed, never satisfied"), the live reads (VD-2, release, settings), the launch outcome record, accepted deviations listed. 3. Distinct from GATE-G45 and after the GAP-DX1 block or its decline (REQ-LH-018). 4. Decision form: verbatim acceptance or re-scope. Credentials: none.

DEFERRALS rule 4: this gate does not pass while an `OPEN` row scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims. `bash scripts/deferrals-open.sh` lists 21 open Round-8 rows at drafting; `docs/build/reports/round8/ROUTING_REGISTER.md` § 2 gives each one's owner and trigger for that disposition.

## Evidence (per item: source, `date -u` of the read, layer reached)
- CAP8.1 verdicts — `docs/build/reports/round8/COVERAGE_MATRIX.csv`, `CAPSTONE_GAP_ANALYSIS.md` — recorded 2026-12-23T19:08Z — layer: engineered (per id, its own layer)
- Two sums, movement, routing, spend — `docs/build/reports/2026-12-23-cap8.2-closure.json` via `cap5_closure.py --round 8` — computed 2026-12-23T19:44Z — layer: engineered
- Spend — `docs/build/readouts/HUMAN-H28.md` (DONE) and `docs/build/reports/2026-12-23-gap-dx1-billing-reads.json`; GCP re-read probes LR-8/LR-9 — read 2026-12-23T19:43:30Z — layer: provider billing
- VD-2 — `docs/build/reports/site/2026-12-23-deploy-verify-c1f6aa8d.json` — fetched 2026-12-23T19:32:15Z — layer: public (deployed bytes)
- Release, settings, Pages, main head, Pages runs, live home — `docs/build/reports/round8/2026-12-23-cap8.2-live-reads.json` LR-1…LR-7 — read 2026-12-23T19:43:26Z–19:43:29Z — layer: public (after-state reads)
- Launch outcome — `docs/build/reports/launch/2026-12-23-launch-outcome.md` — recorded 2026-12-23 — layer: recorded (no launch)
- CI of the combined CAP8.1 + CAP8.2 PR — read after it opens; recorded in `docs/build/runs/CAP8.2.md`

<!-- agent-drafted:begin sha256=c4c43e387da8717b154045f606ead643088aff57dbe5dc3f2937c2cb89142dc6 -->
GATE-G48 accepts Round 8. CAP8.1 and CAP8.2 land together as one PR (GATE DECISIONS 2026-12-23T17:42:07Z). Every figure below cites a committed record. A routed id is routed, never satisfied.

- **CAP8.1's verdicts (item 1):** 522 REQ-L ids: 479 MET, 2 MET-DIFFERENTLY, 10 MET-ENGINEERED, 2 WAIVED, 27 PARTIAL, 1 AT-RISK-INTEGRATION, 1 MISSING (`docs/build/reports/round8/CAPSTONE_GAP_ANALYSIS.md` § 1). RI-01…RI-16: none violated; RI-05 and RI-15 held with operator-ruled departures (§ 5).
- **The two sums (item 2):** after CAP8.2, engineering closed **495/522** and requirement satisfied **485/522** (CAP8.1: 491 and 481). CAP8.2 moved REQ-LB-336, REQ-LB-343, REQ-LH-015 and REQ-LH-037 to MET (`docs/build/reports/round8/CAPSTONE_CLOSURE.md` § 1; packet `docs/build/reports/2026-12-23-cap8.2-closure.json`, 17/17 checks).
- **Spend per kind (item 2):** GAP-DX1 model USD 4.49248 (R8.36b, `settled_discrepant` as recorded), compute USD 1.571529 (0.086774 + 1.484755, billed and settled by CAP8.2's GCP re-read), total **USD 6.064009** of the USD 25.00 envelope; the other 80 Round-8 rows are "$0, basis: no billed act" (`round8/SPEND_TABLE.md`). HUMAN-H28's printed total, 6.063981, is 28 µ$ short of its own components (dated note on its readout). REQ-LH-014 stays PARTIAL: GATE-G49, not GATE-G46, authorized the second window, and ADR-0502 does not name the id (DF-CAP8.2-1).
- **Routing register (item 2):** 37 unsatisfied ids, each with a live home, owner and trigger; 21 open Round-8 DEFERRALS rows routed; the post-day-7 obligations and GH-7 routed (`round8/ROUTING_REGISTER.md`). Decline path `n/a{dx1_ran}`.
- **Live reads (item 2):** VD-2 verified at main `c1f6aa8d` (98 files, 0 mismatches, tree `348aeb13…`, Pages run 51395523016); the 19 deploys since `c32cbf5f` all have successful Pages runs and are disclosed. Release `v0.2.0` is public and latest, and its tag points to `963dde57`. Settings: homepage, Discussions, topics, secret scanning and push protection on; `delete_branch_on_merge` off (GH-7). Pages: workflow build, HTTPS enforced (`round8/2026-12-23-cap8.2-live-reads.json`, read 2026-12-23T19:43Z).
- **Launch outcome record (item 2):** `docs/build/reports/launch/2026-12-23-launch-outcome.md`: no launch (HUMAN-H25 DECLINED); every posting leg is `not_run{operator_declined}`.
- **Accepted deviations (item 2):** ADR-0499 (freeze waived; REQ-LE-140 and REQ-LH-017 WAIVED, REQ-LE-139 and REQ-LH-013 MET-DIFFERENTLY); ADR-0502 decision 4 (GATE-G49 a scoped spend gate); the operator-ruled in-place planning fix `3572bb29` (RI-05); the poller's merges on per-PR words (RI-15).
- **Order (item 3):** GATE-G48 follows the GAP-DX1 block (R8.36 to HUMAN-H28, all landed) and is distinct from GATE-G45 (PASSED 2026-12-16T00:22:55Z).

Decisions requested, each separate (`CAPSTONE_CLOSURE.md` § 6 has the detail):

1. Posting legs (DF-CAP8.1-1): waive by an ADR quoting the HUMAN-H25 decline, or schedule the posts.
2. Proposed and missing ADRs (DF-CAP8.1-4): accept ADR-0496, ADR-0491, ADR-0471 decision 7; record the cold-reader waiver, the post-1 image exception and the gitleaks entries; or leave 8 ids PARTIAL.
3. README quickstart line (DF-CAP8.1-3): ADR amending REQ-LC-205, or revert; plus a byte-identity leg.
4. RI-15: confirm the per-PR reading of the poller's merges, or record a standing authority.
5. REQ-LH-028 (DF-CAP8.1-7): accept the whole-round RI re-check by ADR, or direct dated RI addenda to three run ledgers.
6. Site, reader and hygiene rows (DF-CAP8.1-2, DF-CAP8.1-6 and eleven rows without an id): schedule them.
7. REQ-LH-014 (DF-CAP8.2-1): a dated ADR-0502 addendum naming the id, or leave it PARTIAL.
8. REQ-LB-336: confirm MET on VD-2 at the tip with the 19 superseded deploys disclosed, or ask for a per-merge verify step.
9. GH-7 (DF-CAP8.2-2): keep it off pending the tooling verification, or WONTFIX.
10. HUMAN-H28: acknowledge the 28 µ$ slip and the settled compute figures.
11. HUMAN-H33: acknowledge the dated correction row for `89ee72f5`.
12. Round-9 route: direct `decompose-spec mode=extend`, or `synthesize-spec` first.
13. The round: accept Round 8 verbatim, or re-scope.
<!-- agent-drafted:end -->

<!-- agent-drafted:begin sha256=1e73901fa2947e6069f52cf127a4bc9615fa4a2c2e6762b4b5373cbe55f979a8 -->
## Operator rulings — 2026-12-23T21:23:07Z (GATE-G48; recorded by the coordinator)

The operator answered in the coordinator's structured-question dialog in three batches: items 1 to 4 received 2026-12-23T21:08:48Z, items 5 to 8 received 2026-12-23T21:09:06Z, items 9 to 13 received 2026-12-23T21:09:37Z. The dialog numbered the items differently from "Decisions requested" above. Dialog items 1 to 5 and 10 to 13 are the readout's items with the same numbers; dialog item 6 is the readout's item 7 (REQ-LH-014), 7 is 8 (REQ-LB-336), 8 is 9 (GH-7) and 9 is 6 (site, reader and hygiene rows). The list below uses the dialog's numbers. Each answer is verbatim in the Signature below.

1. **Posting legs (DF-CAP8.1-1):** waived by ADR-0504, which quotes the HUMAN-H25 decline; revisit trigger: any later operator decision to post. REQ-LC-230, REQ-LE-107, REQ-LE-136, REQ-LE-137, REQ-LE-142, REQ-LE-143, REQ-LE-144, REQ-LE-146, REQ-LE-147 and REQ-LH-031 move MET-ENGINEERED → WAIVED(ADR-0504); the post-day-7 schedule is waived. DF-CAP8.1-1 DONE.
2. **ADRs (DF-CAP8.1-4):** ADR-0496 and ADR-0491 Accepted, and ADR-0471 decision 7 Accepted, each by a dated status note; ADR-0505 (the human cold-reader waiver), ADR-0506 (no image on X post 1) and ADR-0507 (the two `.gitleaks.toml` entries) written, each quoting the operator's recorded words and where they are. The R8.21 entry `2eaef500` has no earlier operator words; ADR-0507 says so. REQ-LB-225, REQ-LE-015, REQ-LE-102, REQ-LE-104, REQ-LE-105, REQ-LE-123, REQ-LE-126 and REQ-LE-127 move PARTIAL → MET. DF-CAP8.1-4 DONE.
3. **README quickstart line (DF-CAP8.1-3, first part):** ADR-0508 amends REQ-LC-205 to the current line (`"exit_class":"ok"`), with a manifest `## Spec amendments applied` line; no README change. The byte-identity check goes to the Round-9 insert (owner the operator; trigger that insert's run), so REQ-LC-205 and its alias REQ-LC-003 stay PARTIAL and routed.
4. **RI-15:** confirmed: every merge was made on the operator's words for that PR, or on the standing merge-when-green instruction for build PRs, so RI-15 held. No id moves.
5. **REQ-LH-028 (DF-CAP8.1-7):** ADR-0509 records that CAP8.1's whole-round RI re-check covers R8.32f, R8.32g and R8.36a. REQ-LH-028 moves PARTIAL → MET-DIFFERENTLY(ADR-0509). DF-CAP8.1-7 DONE.
6. **REQ-LH-014 (DF-CAP8.2-1):** ADR-0502 carries a dated addendum naming REQ-LH-014 and accepting GATE-G49 as the second window's spend authority. REQ-LH-014 moves PARTIAL → MET-DIFFERENTLY(ADR-0502). DF-CAP8.2-1 DONE.
7. **REQ-LB-336:** confirmed MET: the tip `c1f6aa8d` is verified (VD-2) and the 19 earlier deploys are disclosed. No move (MET since CAP8.2).
8. **GH-7 (DF-CAP8.2-2):** kept off; the row stays OPEN, routed as recorded.
9. **Fixes:** the three reader-doc lines (the FAQ answer over the 150-word cap, the `docs/evidence.md` results card, the tutorial's "last executed" line) go to DOC8.1, by a dated note on `docs/tickets/401_DOC8.1__docs.md`. The site and hygiene rows (DF-CAP8.1-2, DF-CAP8.1-6 and the 13 older open Round-8 rows) go to one scoped Round-9 insert, each with owner and trigger in its DEFERRALS disposition. DF-CAP8.1-3 reads PARTIAL (the GATE-G43 precedent for a row whose exit names a passed gate beside owed work).
10. **HUMAN-H28:** acknowledged: the component sum is USD 6.064009 (28 µ$ above the printed 6.063981), and compute is settled.
11. **HUMAN-H33:** acknowledged: the correction row of 2026-12-23T19:43:11Z for `89ee72f5`.
12. **Round 9:** route recorded as a direct `decompose-spec mode=extend`. Nothing is started.
13. **The round:** Round 8 accepted. GATE-G48 PASSED. REQ-LH-018 (GATE-G48's acceptance act; its order clauses held) moves PARTIAL → MET.

**DEFERRALS (rule 4), 21 open Round-8 rows:** DONE: DF-CAP8.1-1, DF-CAP8.1-4, DF-CAP8.1-7, DF-CAP8.2-1. PARTIAL: DF-CAP8.1-3 (DOC8.1 and the Round-9 insert). OPEN, routed to the Round-9 insert: DF-CAP8.1-2, DF-CAP8.1-6, DF-R8.10-1, DF-R8.10-2, DF-R8.15-2, DF-R8.16-1, DF-R8.21a-1, DF-R8.21c-1, DF-R8.24a-1, DF-R8.26-1, DF-R8.29-1, DF-R8.29-2, DF-R8.30-1, DF-R8.32-1, DF-R8.34-2. OPEN as recorded: DF-CAP8.2-2. DF-CAP8.1-5 was already DONE (CAP8.2). Each row carries a dated GATE-G48 disposition with owner, trigger and withheld claims.

**The sums after the rulings.** Start: CAP8.1's `COVERAGE_MATRIX.csv` (not rewritten) plus CAP8.2's four moves (REQ-LB-336, REQ-LB-343, REQ-LH-015, REQ-LH-037 → MET): MET 483, MET-DIFFERENTLY 2, MET-ENGINEERED 10, WAIVED 2, PARTIAL 24, AT-RISK-INTEGRATION 1, MISSING 0 (522).

| verdict | after CAP8.2 | ruled moves | after GATE-G48 |
|---|---|---|---|
| MET | 483 | +8 (item 2) +1 (REQ-LH-018) | 492 |
| MET-DIFFERENTLY | 2 | +2 (items 5, 6) | 4 |
| MET-ENGINEERED | 10 | −10 (item 1) | 0 |
| WAIVED | 2 | +10 (item 1) | 12 |
| PARTIAL | 24 | −8 −2 −1 | 13 |
| AT-RISK-INTEGRATION | 1 | 0 | 1 |
| total | 522 | 0 | 522 |

- **Engineering closed** (MET + MET-DIFFERENTLY + MET-ENGINEERED): 492 + 4 + 0 = **496/522** (was 495: +8 +2 +1 −10 = +1).
- **Requirement satisfied** (MET + MET-DIFFERENTLY): 492 + 4 = **496/522** (was 485: +8 +2 +1 = +11).
- WAIVED counts toward neither sum, which is why item 1 lowers engineering-closed by ten.
- **Not satisfied: 26**, each routed, never satisfied: WAIVED 12 (REQ-LE-140 and REQ-LH-017 under ADR-0499; the ten ids of item 1 under ADR-0504); PARTIAL 13 (REQ-LA-009, REQ-LA-014, REQ-LA-206, REQ-LA-215, REQ-LB-207, REQ-LB-223, REQ-LB-224 to the Round-9 insert; REQ-LC-003 and REQ-LC-205 to the Round-9 byte-identity check; REQ-LC-019, REQ-LC-229, REQ-LC-231 and REQ-LC-256 to DOC8.1); AT-RISK-INTEGRATION 1 (REQ-LB-228, Round-9 insert).
- The four ids of item 2 that were departures by ruling (REQ-LE-102, REQ-LE-104, REQ-LE-105, REQ-LE-127) are entered as MET, as the ruling states; reading them MET-DIFFERENTLY would leave both sums unchanged.
- The generated `ROUTING_REGISTER.md` and CAP8.1's matrix keep their CAP8.2-time content; these rulings are the later dated record.
<!-- agent-drafted:end -->

## Signature   <!-- appended at signing; nothing above is edited or deleted -->

Operator decision (verbatim, received 2026-12-23T21:09:37Z via Claude Code orchestrator session, structured-question dialog, item 13): "Accept Round 8 (Recommended)" — verbatim_sha256 `c1bac204541a28ed53801b705369c3e25c71371fb726c950d3833fdb580e38e4`
Item answers, batch 1 (verbatim, received 2026-12-23T21:08:48Z, same channel): item 1 "Waive by an ADR (Recommended)" (verbatim_sha256 `f1a8136a7d3f9584d51e61834637cffd5d43dd89661ecad4cd4f00ad1d13d135`); item 2 "Accept and record them (Recommended)" (verbatim_sha256 `81c39fa6c2de6349c4ee552ae606140fc5871fdaa94fefec81a4823737219f60`); item 3 "Accept the new line by ADR (Recommended)" (verbatim_sha256 `51c5ff5b6d51f182790a9f85fac60a707606095df50559a4fe0b1a439d386ff0`); item 4 "Confirm the per-PR reading (Recommended)" (verbatim_sha256 `478bbea030b092dc759155b872f2c1d06528c685416e269beb7cf181b4dca56e`).
Item answers, batch 2 (verbatim, received 2026-12-23T21:09:06Z, same channel): item 5 "Accept the whole-round check by ADR (Recommended)" (verbatim_sha256 `7af5973d349c082be895d48743aad43c3127f2b49be5ade47a242942a12f98fd`); item 6 "Dated ADR-0502 addendum (Recommended)" (verbatim_sha256 `6cef84f110024f1aba442f0a41016211ae8ef8d3f47801dfde4d2375c2877272`); item 7 "Confirm met on that basis (Recommended)" (verbatim_sha256 `e7dc6390afd5cd9df6cafb0ebeeb1cf5f4aeda408210d50ceb5cd89fe23c61b9`); item 8 "Keep it off for now (Recommended)" (verbatim_sha256 `bdded2912a2442894f041cf4d2aa0819e31fa27b2e414818b03a9971cf13eb96`).
Item answers, batch 3 (verbatim, received 2026-12-23T21:09:37Z, same channel): item 9 "Reader docs to DOC8.1, rest to Round 9 (Recommended)" (verbatim_sha256 `77ac50f78ee221b0d08ec833d9ce45e8e09bb916d723cc47dd396f8ab447a36c`); items 10 and 11 "Acknowledge both (Recommended)" (verbatim_sha256 `4ec69070451eb2cb4c98431ceb6b8006258dd45108b5281e315041fd84acbea6`); item 12 "Direct decompose-spec extend (Recommended)" (verbatim_sha256 `e1bbf8a788ba2af3dffdff741da0e7fb4afa774ae290af32b7ffe0257c86dd04`); item 13 "Accept Round 8 (Recommended)" (verbatim_sha256 `c1bac204541a28ed53801b705369c3e25c71371fb726c950d3833fdb580e38e4`).
Item numbers are the dialog's (mapping in the Operator rulings block above).
Main at signing: `c1f6aa8da8e25f3b3b1c3d1410929233f425629a`
GATE DECISIONS row: 2026-12-23T21:23:07Z — GATE-G48 (item rows: 2026-12-23T21:23:07Z, batches received 2026-12-23T21:08:48Z, 21:09:06Z and 21:09:37Z)
Operator confirmation of agent-drafted text (verbatim, 2026-12-23T21:09:37Z): "Accept Round 8 (Recommended)" — covers sha256:c4c43e387da8, sha256:1e73901fa294 — verbatim_sha256 `c1bac204541a28ed53801b705369c3e25c71371fb726c950d3833fdb580e38e4` (the second block was drafted at 2026-12-23T21:23:07Z, after the answers were received; it restates them and adds no decision)
Signed by: the operator. Recorded by Claude Code (Opus 5.5) orchestrator session, which does not sign.

Operator confirmation of agent-drafted text, after review (verbatim, received 2026-12-23T21:32:50Z via Claude Code orchestrator session, structured-question dialog): "Confirm as recorded (Recommended)" — covers sha256:1e73901fa294 (the operator-rulings block, presented with the post-ruling sums 496/522 and 496/522, 26 routed, and judgment calls (a) REQ-LH-018 MET on the signature, (b) item 2's 8 ids recorded MET, (c) ADR-0507's R8.21 entry resting on GATE-G48 item 2 alone) — verbatim_sha256 `4e097006b46603fdf1daed7847c76da6645ad07c7ce27a679958121ba51e8ece`
