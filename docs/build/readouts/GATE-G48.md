<!--
  Readout for docs/tickets/400_GATE-G48__accept.md (manifest 400, Round 8, gate — the round's
  acceptance). Drafted by CAP8.2 (manifest 399, contract deliverable 4) from
  docs/build/readouts/_TEMPLATE.md. APPEND-ONLY: the `Status:` line is the only line that ever
  changes; signing APPENDS the Signature block and never edits or deletes anything above it.
-->
# GATE-G48 readout — Round-8 acceptance
Status: PENDING   <!-- the ONLY line that may change: → SIGNED | PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE -->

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

## Signature   <!-- appended at signing; nothing above is edited or deleted -->
