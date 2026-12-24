# Round 9 — decomposition record (decompose-spec mode=extend)

**Status:** planning record, written 2026-12-24 by the Round-9 planner (Claude Code sub-agent, Opus 5.5, planning effort xhigh). Phases 0–3 and 5 of `decompose-spec mode=extend` are applied here; **Phase 4**, the fresh-context adversarial split review, was run by a separate reviewer who did not author this plan ([review record](2026-12-24_round9-review.md), committed verbatim), and its findings were folded back the same day — the dispositions, the old → new id map and the positions on the review's answers are in `## Phase-4 review record` below and summarized in the manifest's `### Round 9 decomposition decisions`. The ids and row numbers in §§ 3–12 are the resequenced ones. Nothing here is execution evidence, and nothing here answers a gate. The plan is revisable at run time by a scoped `decompose-spec mode=extend` insert (BM-MANIFEST-03).

## 1. Authority

The two GATE DECISIONS rows dated 2026-12-24T04:04:19Z in `docs/build/LEDGER.md` bind this plan (operator verbatim; Claude Code orchestrator session, structured-question dialog and typed reply):

- **Scope.** "let's do cleanup plus the gap-dx1 re-run. before we jump in, can you let me know how much of the spec and tickets and so much is already written versus we need to do research/synthesis/design and so on?" (received 2026-12-24T02:56:54Z), then "yes start round 9 planning on these two tracks" (received 2026-12-24T04:00:19Z). Recorded reading: two tracks — (1) cleanup of the Round-8 routing register (ready items as tickets; one investigation ticket for DF-R8.29-1/DF-R8.30-1; DF-R8.16-1, DF-R8.10-1, DF-R8.10-2 and GH-7 routed to operator gates or HUMAN rows); (2) a GAP-DX1 re-run opened by one offline diagnosis row for the `hf-model-inference` arm-A `oracle_failure`, then a design note with operator decisions, a spec amendment and ADR, and a spend gate; its execution rows stay skeletons until the diagnosis lands. Planning only: no ticket runs before the Round-9 registration gate.
- **Worker.** "the tickets will be done with opus 5.5 1M on high. I only turned on xhigh for the planning / spec synthesis / decomposition / etc. process upstream of driving orchestrate-build over new tickets, which will be on high effort" (received 2026-12-24T04:03:58Z). Recorded reading: `subagent · worker=claude-code/claude-opus-5-5[1m]/high · window=1M · confirmed`; planning, review and design rows upstream of dispatch run at xhigh.

Also binding, by citation: the GATE-G48 operator rulings (`docs/build/readouts/GATE-G48.md`, Operator rulings block, sha256:1e73901fa294 confirmed 2026-12-23T21:32:50Z) — item 9 routes the site and hygiene rows to "one scoped Round-9 insert", item 3 routes the quickstart byte-identity check there, item 8 keeps GH-7 off, item 12 records the route as a direct `decompose-spec mode=extend`.

## 2. Inputs read (sha256 prefix at read, 2026-12-24)

| input | sha256 | used for |
|---|---|---|
| `docs/build/reports/round8/ROUTING_REGISTER.md` | `c3d5493b41c35e37` | the 37 CAP8.2-time unsatisfied ids, the 21 open rows, GH-7 |
| `docs/build/reports/round8/CAPSTONE_GAP_ANALYSIS.md` (§§ 2, 3, 7, 8, 11) | `99100434ff757500` | finding detail, the seam residuals, DF-R8.21c-1's proposed fix |
| `docs/build/reports/round8/CAPSTONE_CLOSURE.md` (§§ 4–6) | `a1c021bf2a54515c` | routing, lead tokens, the GATE-G48 items |
| `docs/build/readouts/GATE-G48.md` (Operator rulings block) | `cb8ff17a3ac9c87c` | the 26 not-satisfied ids after the rulings |
| `docs/tickets/DEFERRALS.md` — the 17 open rows by `bm-row.sh` | (rows) | each row's exit and withheld claim |
| `docs/build/runs/DOC8.1.md` § For the operator | `7eebe9e40c63fd97` | the two doc gaps |
| `docs/program/launch/launch-spec.md` §2.4 (bounded read) | `326d89f3c24b6323` | GAP-DX1's frozen protocol, quote, gate and claims discipline |
| ADR-0498, ADR-0502 (+ the 2026-12-23 addendum) | — | the driver's §6.8 settle map, retries, the scoped spend gate |
| `docs/build/reports/2026-12-22-gap-dx1-g49-results.json` | `fd2e60cb1c0ae3ae` | frozen `inconclusive{unresolved_cell}`; arm A `hf-model-inference` 8 unresolved |
| `docs/build/reports/2026-12-22-gap-dx1-g49-window.json` | `9e3a2167c054fab9` | the eight arm-A attempts' recorded cause (§ 6) |
| `docs/build/reports/2026-12-16-gap-dx1-prereg.json` | `58302b90d9ccda1a` | the pre-registration a re-run must amend or replace |
| `crates/hh-runner/src/gap_dx1.rs` (`settle`, l.139–190) | `a33ebc2b256c6908` | the `OracleFailure` arm: any classification other than `decided` |
| `docs/build/tools/supplement_guard.py` | `945cdf2cd7f65a9b` | the round-aware guard (§ 8) |
| `docs/build/reports/compute/2026-12-22-dx1-dx1-harvest.json` | `568b121a04a01172` | the private harvest's receipt (the harvest itself was not read) |

The private harvest `~/hh-retained/dx1-dx1-gate-g49/harvest/run-root.tar.gz` was not opened by this planning run.

## 3. Phase 0 lists

- **Requirements (what Round 9 must make true).** The 17 open DEFERRALS rows, each by its own "how to verify" cell (cited, not copied); the 26 REQ-L ids not satisfied after GATE-G48 (§ 9); the two doc gaps DOC8.1 left (`docs/reproduce-results.md` still links the 2026-11-30 spend summary; `docs/results/README.md`'s phase-records table has no GAP-DX1 results row); Track 2's diagnosis, design decisions, amendment, spend gate and execution block.
- **Acceptance criteria.** Each DF row's exit cell, each REQ id's spec acceptance cell (Appendix A of the launch spec), the GAP-DX1 frozen protocol (§2.4.1) for any re-run, and the universal phase-gate AC.
- **Cross-cutting invariants.** CC1–CC10, XO-01…XO-06 and the launch spec's RI-01…RI-16 where their machinery is touched, read for Round 9 in the manifest's `### Round 9 scope` (RI-03's landing rows become Round 9's landing row; RI-15's merge points become the operator's per-PR words). Added for Round 9: **no signed record changes** (publication records, signed readouts, the frozen GAP-DX1 records, pre-registrations — a correction is a dated record beside them); **benchmark task bytes stay identical** in any re-run — the planner's proposal, not an operator rule: GATE-G51 item 3 puts it to the operator as an option, and GATE-G50 item 2 flags it (Phase-4 F-16); **no harvest secret or task body** enters a committed record or a transcript (R9.1's read discipline: every harvest byte through `hh-secret-scan redact`); **public-surface rows** are marked and merge under the rule in § 10.
- **Out of scope.** Everything launch spec §7.6.2 lists; any post or launch act (HUMAN-H25 DECLINED; ADR-0504); a new harness, a Terminus-2 block or an HF re-pin; spend other than under the Round-9 spend gate; a change to the frozen Round-8 GAP-DX1 records or to the Round-8 coverage register (append-only); a change to `docs/build/tools/dispatch_driver.py` (operator ruling OQ-2, Round 8; Phase-4 F-14).

## 4. Phase 1 — dependency and coupling map

**Dependencies (fixing order).**

1. The diagnosis (R9.1) precedes the design gate (GATE-G51), which precedes every Track-2 body (operator scope ruling). It is records-only and touches no marker, paid body, window, act readout or `inputs.json`, so none of the guard's round-keyed legs protects it, and it can run first (Phase-4 F-10).
2. The guard's round-keyed legs (marker, paid-body, spend-gate readout fields, window order, act readouts, inputs leg) are inert under `round: 9` (§ 8). They protect the spend gate, the skeleton window bodies, the publication landing and the `inputs.json` rule that binds the Track-1 rows, so their generalization (R9.2) precedes Track 1 and every skeleton; it is cheap, as R8.1 was for Round 8.
3. The site renders (R9.3) precede the Round-9 publication batch (GATE-G54): a re-minted `external` unit must render the operator-archive disclosure (REQ-LA-215) and chart (a)'s HF rows.
4. DF-R8.16-1's new `hh-gap-analysis/1` version (R9.7, if authorized) precedes Track 2's fold (R9.10), which builds the next version on top (shared decision, below).
5. The record and settings decisions (GATE-G52) precede their follow-ups R9.7 and R9.12; GATE-G52 does not depend on GATE-G51 (F-06).
6. GH-7 (R9.12) runs only after HUMAN-H37's merge checkpoint, on a merged stack — the stacked-PR exposure its precondition exists to prevent (F-06).

**Coupling seams (where not to cut).**

| shared decision | rows that would share it | owner |
|---|---|---|
| Chart (a)'s spec `phasefigs.rates_p2` gaining external sub-rows | DF-CAP8.1-2 (REQ-LB-223/224) and DF-R8.15-2 (home card 1 draws the same spec, REQ-LB-207) | R9.3 (kept in one ticket) |
| The site battery's mutation harness | DF-R8.21c-1 and every new site test R9.3 adds | R9.3 (the harness is fixed before the new mutations rely on it) |
| One readout-`Status:` / GATE DECISIONS parser | DF-CAP8.1-6 (the duplicate parsers), DF-R8.26-1 (`changelog-candidates.py` counts a WITHHELD HUMAN row as landed), the guard's own readers (`supplement_guard.py` l.1385, l.1671, l.1683, `load_decisions`) and the hunter's (`cap6_gap_hunt.py` l.181) | R9.5: one stdlib module in `docs/build/tools/` (the `relocation.py` pattern), called by the guard, the hunter and the three `scripts/` consumers; R9.2 adds no new `Status:` regex; CAP9.1's profile consumes it (F-04) |
| The `hh-gap-dx-results/1` `disclosures` member (R8.37, no ADR) | DF-CAP8.1-6 and the Track-2 fold's new results record | R9.5 records it by ADR; R9.10 cites it |
| The next `hh-gap-extract/1` / `hh-gap-analysis/1` version | DF-R8.16-1 (R9.7) and the Track-2 fold (R9.10) | R9.7 mints it if and only if GATE-G52 item 1 authorizes it; R9.10 builds on it (F-12) |
| The `external` publication draft and the GATE-G54 readout | R9.7's records and the Track-2 fold | R9.10 (or its drafts-only form after a GATE-G53 decline); R9.7 if and only if GATE-G51 declined the re-run (F-12) |
| `scripts/site/config/inputs.json` (publication input set) | R9.7's site-input bindings (DF-R8.10-1/-2) and Track 2's re-mint | changes only in R9.11 after GATE-G54, or a gated correction-only insert (RI-03 read for Round 9) |
| The Round-9 guard legs, the frozen plan base and its amendments record | every Round-9 gate, HUMAN and skeleton row; every later change to the coverage register | R9.2 (`docs/build/planning/2026-12-24_round9-amendments.jsonl`, append-only, each entry citing a PASSED gate or a landed insert; F-03) |

**Repo boundaries.** GH-7's prerequisite, the chain-merge tooling's behaviour with auto-deleted head branches, lives in the agent-skills repository (`pr-chain-merge`), which is out of chain: R9.12 depends on it informationally and verifies it — in a real scratch GitHub repository, whose creation, pushes, stacked PRs, merges and deletion are external writes and each a frozen act row with its own confirmation, or by a local-only emulation with its limits stated, as GATE-G52 item 4 rules (F-18).

## 5. Phase 2 — the partition

24 rows, 402–425, under `### Round 9` (tail=minimal), resequenced at the Phase-4 fold-back (the old → new map is in `## Phase-4 review record`). Sizes use Round 8's scale (S ≤ 600, M ≤ 1,500, L ≤ 3,000 changed source/test lines excluding generated files, goldens, fixtures and records) and the worker ceiling (§ 7); the working-set estimates are the Phase-4 reviewer's (review § 4), from the byte sizes each contract loads.

| # | id | kind | scope | owns | size | est. working set | effort | public surface |
|---|---|---|---|---|---|---|---|---|
| 402 | GATE-G50 | gate | Round-9 registration review; authorizes R9.1 only | — | — | — | xhigh (readout, review) | — |
| 403 | R9.1 | ticket | GAP-DX1 arm-A `hf-model-inference` `oracle_failure` diagnosis — offline, USD 0, read-only through the canonical redactor, no fix | the diagnosis record | S | 150–250K (byte bound, no trajectory reads) | high | no |
| 404 | R9.2 | ticket | Guard 1.4.0: the round-keyed legs run under `round: 9`; the frozen plan base plus its amendments record | guard posture, amendments record | M | 120–180K | high | no |
| 405 | R9.3 | ticket | Site renders after the external and exploration pins + mutation-harness target check + review-tool overlay + the release-lint SIGPIPE fix | DF-CAP8.1-2, DF-R8.15-2, DF-R8.21c-1, DF-R8.29-2, DF-R8.34-2 | M | 250–350K (seam is a stop point at ~200K; F-23) | high | **yes** |
| 406 | R9.4 | ticket | README quickstart byte-identity leg, hero caption, the two reader-doc gaps | DF-CAP8.1-3, DF-R8.32-1, doc gaps | S | < 150K | high | **yes** |
| 407 | R9.5 | ticket | Script hygiene: single sources (CC1), one Status parser for `scripts/` and `docs/build/tools/`, temp files | DF-CAP8.1-6, DF-R8.26-1, DF-R8.24a-1 | M | 200–300K | high | **yes** (scripts/site, scripts/claims; no rendered byte may change) |
| 408 | R9.6 | ticket | Rust test robustness: the shared HTTP reader + a bounded, disk-checked load-sensitivity reproduction (fix, follow-up or not reproduced) | DF-R8.21a-1, DF-R8.29-1, DF-R8.30-1 | M | 200–300K (once bounded; F-07) | high | no |
| 409 | GATE-G51 | gate | GAP-DX1 re-run design decisions (design note drafted from R9.1's record) | — | — | — | xhigh (design note) | — |
| 410 | GATE-G52 | gate | Record and settings decisions: DF-R8.16-1, DF-R8.10-1, DF-R8.10-2, GH-7 | — | — | — | xhigh (readout) | — |
| 411 | R9.7 | skeleton | Record follow-ups as ruled at GATE-G52 (may split R9.7a/b) | DF-R8.16-1, DF-R8.10-1, DF-R8.10-2 | at insert | at insert | insert xhigh · run high | at insert |
| 412 | R9.8 | skeleton | Re-run machinery, pre-registration and quote; GATE-G53 readout drafted (fleshed by the insert that writes the amendment) | ids at insert | at insert | at insert | insert xhigh · run high | at insert |
| 413 | HUMAN-H35 | human | Re-run account readiness | — | — | — | — | — |
| 414 | GATE-G53 | gate | Re-run spend gate (numeric values from R9.8's quote) | — | — | — | R9.8 drafts at high; presentation xhigh | — |
| 415 | R9.9 | skeleton | Re-run window | — | at insert | at insert | insert xhigh · run high | no |
| 416 | HUMAN-H36 | human | Re-run integrity review | — | — | — | — | — |
| 417 | R9.10 | skeleton | Fold, results record, publication drafts | — | at insert | at insert | insert xhigh · run high | yes (the dataset, if a GATE-G53 act runs) |
| 418 | GATE-G54 | gate | Round-9 publication batch | — | — | — | drafting row at high; presentation xhigh | — |
| 419 | R9.11 | skeleton | Landing commit | — | at insert | at insert | insert xhigh · run high | **yes** |
| 420 | HUMAN-H37 | human | Re-run billing reconciliation + merge checkpoint | — | — | — | — | — |
| 421 | R9.12 | skeleton | GH-7 as ruled at GATE-G52, on the merged stack | DF-CAP8.2-2 | at insert | at insert | insert xhigh · run high | no (a repository setting) |
| 422 | CAP9.1 | capstone | Round-9 gap analysis | REQ-LC-019, REQ-LC-229, REQ-LC-231, REQ-LC-256 (verdict) | M | fits (CAP8.1 precedent; may fan out read-only) | high | no |
| 423 | CAP9.2 | capstone | Closure: sums, spend, live reads, routing register | — | M | fits (CAP8.2 precedent) | high | no |
| 424 | GATE-G55 | gate | Round-9 acceptance (GATE-ACCEPT role) | — | — | — | CAP9.2 drafts at high; presentation xhigh | — |
| 425 | DOC9.1 | docs | Docs refresh (refresh-repo-docs, then agent-docs) | — | S | fits (DOC8.1 precedent) | high | **yes** |

Counts: 9 implement-spec contracts now (R9.1–R9.6, CAP9.1, CAP9.2, DOC9.1), 6 skeletons (R9.7–R9.12), 6 gates (GATE-G50…G55), 3 HUMAN rows (HUMAN-H35…H37). Ids: GATE-G50…G55 and HUMAN-H35…H37 are the next free ids (checked against the manifest, LEDGER, DEFERRALS and `git grep HEAD`; `GATE-G50` appears only as a synthetic PENDING id inside `docs/build/tools/test_cap6_gap_hunt.py`'s status map, which passes its own `status_of` and reads no real readout).

**Order and the reasons for it.** The diagnosis R9.1 first (dependency 1), so the operator has its record while Track 1 runs and GATE-G51 can be presented as soon as it lands. The guard R9.2 second (dependency 2), before every row its legs protect. Track 1's four tickets next, in the order site → reader → script hygiene → Rust, so the site renders land before any re-mint and the Python hygiene ticket stacks on the site ticket it shares `scripts/site/` with. The two decision gates then sit side by side, so one sitting can decide both; GATE-G52 does not depend on GATE-G51 (its item 5 is ruled conditionally if GATE-G51 is undecided). R9.7, then Track 2's block in Round 8's shape (R8.35 → HUMAN-H28): machinery R9.8, HUMAN-H35, GATE-G53, window R9.9, HUMAN-H36, fold R9.10, GATE-G54, landing R9.11, HUMAN-H37; then GH-7 R9.12 on the merged stack, then the tail. If R9.7 carries GATE-G52 item 1's data act, its fleshing insert may place it just before R9.10 so the act does not sit on Track 2's path.

**Fleshing (F-05, F-13).** The post-GATE-G51 insert (xhigh, with a fresh-context review) writes the re-run's spec amendment, its ADR, the `## Spec amendments applied` lines, the launch spec's amendment-register entry and the coverage amendments-record entry, fleshes R9.8 and fixes HUMAN-H35's checklist. The post-GATE-G53 insert fleshes R9.9 and R9.10 together, before any subject runs, and fixes HUMAN-H36's and HUMAN-H37's checklists; R9.10 runs only after HUMAN-H36 is DONE. The post-GATE-G52 insert fleshes R9.7 and R9.12; the post-GATE-G54 insert fleshes R9.11. GATE-G53's numeric values come from R9.8's committed quote, by a dated note on the marker before presentation.

**Decline paths (one wording; F-11).** If GATE-G51 records no re-run, rows 412–417 take `unused{dx1_rerun_declined}` in their gate cells (REQ-LH-012's rule, the guard's `unused{…}` leg); GATE-G54 and R9.11 stay only if R9.7 leaves records to publish (R9.7 then mints the drafts and the GATE-G54 readout), else they take `unused{no_publication_drafts}`; HUMAN-H37 stays, its billing items `n/a{dx1_rerun_declined}` and its merge checkpoint unchanged. If GATE-G53 records a decline, R9.9 and HUMAN-H36 take `unused{dx1_rerun_declined}`; R9.10 is fleshed by the insert recording the decline as a drafts-only row for R9.7's records if any (no fold), else it takes the same token; the coordinator deletes any project created or restored for that gate; CAP9.2 routes `not_run{operator_declined}`. A GATE-G52 item ruled "stay PARTIAL", "keep off" or "WONTFIX" sends its DF row to the deferred-beyond-Round-9 table by a dated disposition and an amendments-record entry, and its skeleton takes `unused{<reason>}` if no item is left in it.

## 6. Track 2 — what is recorded, and what the diagnosis must answer

Recorded, not interpreted: the window record `9e3a2167…` books every one of the eight arm-A `hf-model-inference` attempts as class `oracle_failure` with cause `verifier_unavailable:bootstrap:egress_denied`; all eight arm-B attempts of the same task scored `exited{0}`; `gap_dx1::settle` maps any verifier classification other than `decided` to `OracleFailure` with `pass: None` (l.177–189); the frozen protocol maps a verifier failure to "regrade from sealed state, else unresolved" and says "No completion window without a new operator authorization"; ADR-0498 decision 7 says the bounded regrade ran inside the cell. The same cause class appears in Round-6 records (for example `2026-11-16-fp-a5-reclassification.json` and the Wc task lists), which the diagnosis reads as precedent; the epoch-4 → 5 amendment resolved this exact cause string from runtime-observed hosts, and R6.51's `hh-verify-host-derivation/1` (`crates/hh-runner/src/verify_hosts.rs`) is the method of record that separates verify-phase hosts from `non_verify_denies` and `unattributed_denies` (Phase-4 F-02).

The diagnosis row (R9.1) answers, from the sealed harvest, the committed records and the code: why the eight slots settled `oracle_failure` — the task, the restricted network, our grading or settlement path, or something else — and whether arm B or other tasks show related signals. It ranks candidate causes by evidence strength, states what a re-run would have to change and whether a Round-8 correction record is warranted, and chooses nothing. Every harvest byte it reads passes through `hh-secret-scan redact`, built once in a disk-checked scratch target; task, solution, test, oracle and trajectory members are never displayed (F-01). The design gate (GATE-G51) then presents the options; the machinery, spend gate and execution rows stay skeletons (BM-TICKET-03) until it passes, and the amendment is written by the insert that follows it.

## 7. Worker, ceiling and effort

`dispatchTarget: subagent · worker=claude-code/claude-opus-5-5[1m]/high · window=1M · confirmed` (operator words in § 1). Claude Code sub-agents auto-compact, so the ceiling is soft; the size target is a working set of **about 350K tokens or less** per ticket (well under half the 1M window, below the ~367K auto-compact line). Every row here is sized under it with an overflow seam in its contract; the estimates in § 5 are the Phase-4 reviewer's. Per-row effort (F-15): implement-spec rows run at **high**, and a gate readout drafted inside a ticket runs at that ticket's effort (GATE-G53's by R9.8, GATE-G54's by R9.10 or R9.7, GATE-G55's by CAP9.2). At **xhigh**: the Phase-4 review and its fold-back, the coordinator-drafted readouts (GATE-G50, the GATE-G51 design note, GATE-G52), the coordinator's recomputation and presentation of every gate, and every scoped `decompose-spec` insert with its fresh-context review — including the post-GATE-G51 insert that writes the re-run's spec amendment and ADR (spec synthesis, which the operator put at xhigh; F-13).

## 8. The guard (`hh-supplement-guard/1` 1.3.0)

Read by symbol: `ROUND8 = 8`, `MARKER_ROUNDS = (ROUND6, ROUND8)`, `LATER_ROUND_IDS = {ROUND6: …, ROUND8: …}` (no Round-9 key), `SPEND_GATES = SPEND_GATES6 | {"GATE-G46", "GATE-G49"}`, `INPUTS_WRITERS8 = {"R8.23", "R8.38"}`, and the `hh-supplement-plan/1` round check (`data.get("round") != ROUND8`, l.1070) which binds only the Round-8 register. In `run()`, the marker, window, act-readout and inputs legs run only under `active_round == ROUND6` or `== ROUND8`; `check_chain`, `check_routing`, the tail-roles leg, the HUMAN landing rule (`round >= ROUND8`) and the Round-5/6/8 register legs run for any round. The gate-criterion leg (l.1345–1358) checks only `> |` table lines, while every Round-9 marker quotes with `> "…"` lines.

**Finding.** The guard as it stands **can route** a Round-9 banner: with the seed applied it reads `round: 9`, takes the Round-9 rows as the active round, checks their files, `Depends on` lines, skeleton run lines and the contiguous minimal tail, and routes the first unlanded row. Run at the seed (488f3843 numbering; `TMPDIR=<scratch> bash docs/build/tools/check-supplement-guard.sh --no-checker`, 2026-12-24T04:43:32Z): `verdict PASS`, `route: HOLD — gate GATE-G50 pending — RETURN PASS`, `active_round_rows` 25, `chain_rows` 531; the stock-checker run is recorded in the LEDGER PHASE LOG, and the fold-back's re-run (24 rows) in the fold-back's PHASE LOG bullet. A reverted probe confirmed the inertness: with HUMAN-H35's `Owner:` line deleted and GATE-G53's `quote id` and `hard-cap formula` fields renamed, the guard still read `verdict PASS` and the same route (under `round: 8` the same defects would be `human-marker` and `readout-fields` errors). But its **round-keyed legs are inert under `round: 9`** — the Round-7 limitation — so it would not refuse a fleshed window body before its spend gate, a spend-gate marker missing a readout field, a HUMAN marker missing its owner or trigger, or an `inputs.json` commit outside the landing row. Round 9 has all four.

So the guard generalization R9.2 (R8.1's shape) runs before Track 1 and every skeleton. Since the Phase-4 fold-back it runs second, after the records-only diagnosis R9.1, which none of those legs protects (F-10); GATE-G50 authorizes R9.1 only (the planning brief: the registration gate "authorizes the first ticket only"), and R9.2 then dispatches on the standard route (`PASS` + `DISPATCH — R9.2` with the stock checker). R9.2 also owns the frozen plan base plus the append-only amendments record (F-03), reads each skeleton's fleshing gate from its BM-TICKET-03 banner (`paid-body` for the spend-gated window R9.9, `skeleton-body` for the rest; F-05), extends the criterion leg to `> "…"` quote lines, adds no new `Status:` regex (F-04), and leaves `dispatch_driver.py` unchanged (OQ-2; F-14). The `--no-checker` posture of GATE-G40 is kept as the fallback the readout lists, used only if the stock validator reports a violation the guard cannot classify. The operator may instead accept the inert posture (the Round-7 precedent), in which case R9.2 takes `unused{guard_inert_accepted}`, or move R9.2 later; that is GATE-G50 item 5, not decided here. Neither the planning run nor the fold-back edited the guard.

## 9. Coverage

The full register is [2026-12-24_round9-coverage.md](2026-12-24_round9-coverage.md) ([json](2026-12-24_round9-coverage.json)). Summary: every one of the 17 open DF rows and the two doc gaps maps to exactly one Round-9 row; of the 26 REQ-L ids not satisfied after GATE-G48, 14 map to one Round-9 row each (R9.3: 5, R9.4: 2, R9.7: 3, CAP9.1: 4) and 12 — the WAIVED ids under ADR-0499 and ADR-0504 — are in the deferred-beyond-Round-9 table with their reason. Track 2 owns no Round-8 unsatisfied id (REQ-LA-216…229 are MET for the Round-8 window); its new ids are appended by the spec amendment the post-GATE-G51 insert writes and owned there through an entry in the append-only amendments record `2026-12-24_round9-amendments.jsonl` (R9.2's leg; absent until the first entry). The register's base is frozen at the sha256 the GATE-G50 readout records; every later change — new ids, a DF row moved to the deferred table by a GATE-G52 ruling — is an amendments-record entry citing a PASSED gate or a landed insert (F-03). The register was recomputed at the Phase-4 fold-back (DF-CAP8.2-2 → R9.12; CAP9.1 → row 422). The Round-8 register (`2026-11-30_round8-coverage.{md,json}`) is append-only and untouched.

## 10. Operating posture specific to Round 9

- **Public-surface rows** carry `Public surface: yes` in their header (README, `docs/launch/`, `docs/results/`, `scripts/site/`, `scripts/claims/`, reader docs, the deployed site); every skeleton carries a `Public surface:` line (F-20). Such a PR merges only on the operator's words for that PR, asked as its own merge question — the R8.35 precedent (GATE DECISIONS 2026-12-16T05:54:23Z, "R8.35 changes site code, a public surface (REQ-LE-136)"), and RI-15 as GATE-G48 item 4 read it. The merge redeploys Pages; CAP9.2's deploy-verify read checks the deployed tip. A public-surface merge fires ADR-0499's revisit trigger, answered by the manifest's hold rule: Round 9 posts nothing (HUMAN-H25 DECLINED; ADR-0504). The coordinator writes the dated ADR-0499 note at the first Round-9 public-surface merge (the ADR's l.29 precedent addendum), and CAP9.1's RI re-check verifies it (F-22).
- **No row changes a signed record.** Signed readouts, publication records, the frozen GAP-DX1 records and pre-registrations are append-only; a correction is a dated note or a new record (GATE-G51 item 5(b) offers a dated correction record beside the frozen Round-8 GAP-DX1 records).
- **Disk.** The floor is 15 GiB free. A row that extracts a harvest, builds the workspace or renders the site checks free space first and stops for the coordinator below the floor; harvest members are read by streaming (`tar -xzOf`), never by a whole extraction. There is no `target/` in the build worktree: a row that builds uses one scratch `CARGO_TARGET_DIR`, polls free space and stops at 18 GiB, and removes the directory by exact path (R9.1: ≥ 20 GiB to start the scanner build; R9.6: ≥ 31 GiB to start, a cold workspace build being about 13 GiB; F-01, F-07).
- **Spend.** Registration authorizes none. Every row is USD 0 except the re-run window under GATE-G53's verbatim authorization; no envelope is set here. GATE-G53 follows the GATE-G46/G49 shape: dataset acts as frozen act rows, the project created or restored only after the operator's answer, a read-only billing read at presentation, and a quote that differs from the pre-registration's pins is a pre-registration change (F-08).
- **The registration PR and the base (F-21).** GATE-G50 item 7 asks whether the registration PR merges before presentation, with `buildBranchBase`/`pinnedBaseSha` re-pinned to the merged `main` (the GATE-G40 OQ-1 precedent; recommended), or the gate is presented on the unmerged branch. CURRENT STATE is not re-pinned by this planning run.

## 11. Tail

`tail=minimal`, as Rounds 6–8: CAP9.1 (CAP.1), CAP9.2 (CAP.3 + live reads, the CAP6.2/CAP8.2 precedent), GATE-G55 (GATE-ACCEPT, `424_GATE-G55__accept.md`), DOC9.1 (DOC.1 + DOC.2). Reasons: (1) the guard parses a banner's `tail=minimal` and the operator chose it for three rounds; (2) Round 9's composed checks live in its rows (R9.3's site battery, R9.4's reader legs, CAP9.2's deploy verify) and a `CAP.2` would repeat them; (3) the full tail's `REC.*` roles are covered by CAP9.2's routing register and HUMAN-H37's merge checkpoint.

## 12. For the Phase-4 reviewer — tradeoffs and open questions

Asked of the reviewer at 488f3843; the ids below are the resequenced ones (old → new map in `## Phase-4 review record`), and the item numbers are unchanged, so the review's § 3 answers map one to one.

1. **R9.6 merges a deterministic fix (DF-R8.21a-1) with an investigation (DF-R8.29-1, DF-R8.30-1).** Reason: all three are Rust test-robustness work needing a workspace build and CI cycle, which the low disk makes expensive to repeat. Overflow seam: (a) DF-R8.21a-1 / (b) the investigation. The brief named "one investigation ticket"; R9.6 is that ticket, carrying one more row. Split if the reviewer judges the mixed acceptance incoherent.
2. **DF-CAP8.1-6 sits in R9.5, not R9.3,** although two of its residuals live in `scripts/site/` (`meta.py` `FORBIDDEN`, `components.frontier_svg`). R9.5 may change no rendered byte; `frontier_svg` moves into the chart kit only if the A/B site build is byte-identical, else it is kept by an ADR (an option the row's exit names). The reviewer may prefer the site ticket to own it.
3. **DF-R8.29-2 (the review-tool overlay) rides with the site renders** so R9.3 can review its own changed pages in internal-profile mode before deploy. **DF-R8.34-2 (SIGPIPE in the release-lint self-test) also rides with R9.3,** not with the script-hygiene row the brief suggested: its own earlier trigger is "the next ticket that touches `scripts/ci/`" (it still stands per its GATE-G48 disposition), and R9.3 is that ticket (`scripts/ci/test-check-site.sh`; R9.1 and R9.2 touch only records and `docs/build/`); it is also the same class of fix as DF-R8.21c-1 (bash strictness in a `scripts/ci/` self-test).
4. **The two decision gates sit after Track 1's tickets,** not right after the diagnosis, so the operator's design deliberation never stalls Track 1. A decision recorded early still lands the gate.
5. **GATE-G52 bundles four unrelated decisions** (a data act, two record changes, a settings act) in one marker with separate items, and R9.7 holds three DF rows whose follow-ups may diverge; the fleshing insert may split R9.7.
6. **HUMAN-H35…H37 and GATE-G53/G54 are markers with skeleton banners:** their checklists and thresholds are fixed at the inserts that follow GATE-G51 and GATE-G53, and GATE-G53's numeric values come from R9.8's quote. The reviewer should check they carry enough to be guarded (owner, trigger, exit, withheld; the REQ-XH-004 readout fields).
7. **The Round-9 frozen source for gate-criterion quotes** is left to R9.2 (this record and the coverage register at their GATE-G50 sha256, plus the amendments record, are the proposal).
8. **CAP9.1 owns four ids as verdict-only** (REQ-LC-019, -229, -231, -256, whose lines DOC8.1 landed). The alternative is R9.4 re-verdicting them; CAP9.1 keeps verdicts records-in and independent.
9. **No Round-9 `REQ-*` register of new ids** exists yet; the coverage register lists ids and DF rows, and R9.2's legs bind the JSON plus its amendments record.

## Phase-4 review record

**Review.** `docs/build/planning/2026-12-24_round9-review.md`, written 2026-12-24T05:23Z by a fresh-context reviewer (Claude Code sub-agent, Opus 5.5) who did not author the plan, over `488f3843`; committed verbatim at `482196e7` (sha256 `43b7274f3d25fc3a0b76027d0174fb1dd8608c7fb46b770766093a7f91bbfc63`) and never edited. **Verdict: accept with fixes** — 23 findings: 1 blocker, 8 major, 9 minor, 5 nit.

**Fold-back.** 2026-12-24, by the Round-9 planner (Claude Code sub-agent, Opus 5.5, xhigh), offline and USD 0, under the fold-back brief and the coordinator's addendum (which wins where more specific). Dispositions: **20 fixed, 3 fixed-differently, 0 tradeoffs**. Every gate stays PENDING; no GATE DECISIONS row is written; the guard, the dispatch driver, code, signed records and the GATE-G48 readout are untouched.

**Renumbering.** Allowed because no Round-9 row had run, no Round-9 PR existed and no gate had been presented: the files and ids were resequenced so lexical order is chain order and every `Depends on` lands earlier. A record outside the Round-9 planning files that cites an old id gets a dated note, never a rewrite (DEFERRALS DF-CAP8.2-2; the fold-back's LEDGER PHASE LOG bullet maps the 2026-12-24T04:43:32Z registration bullet).

| 488f3843 file | id then | id now | file now |
|---|---|---|---|
| `402_GATE-G50__registration.md` | GATE-G50 | GATE-G50 | `402_GATE-G50__registration.md` |
| `403_R9.1__guard-round9.md` | R9.1 (guard) | R9.2 | `404_R9.2__guard-round9.md` |
| `404_R9.2__dx1-diagnosis.md` | R9.2 (diagnosis) | R9.1 | `403_R9.1__dx1-diagnosis.md` |
| `405_R9.3`…`410_GATE-G52` | R9.3–R9.6, GATE-G51, GATE-G52 | unchanged | unchanged |
| `411_R9.7__record-follow-ups.md` | R9.7 | R9.7 | unchanged |
| `412_R9.8__gh7.md` | R9.8 (GH-7) | R9.12 | `421_R9.12__gh7.md` |
| `413_R9.9__dx1-rerun-amendment.md` | R9.9 (amendment) | removed (F-13) | — |
| `414_R9.10__dx1-rerun-machinery.md` | R9.10 | R9.8 | `412_R9.8__dx1-rerun-machinery.md` |
| `415_HUMAN-H35__dx1-rerun-accounts.md` | HUMAN-H35 | HUMAN-H35 | `413_HUMAN-H35__dx1-rerun-accounts.md` |
| `416_GATE-G53__dx1-rerun-spend.md` | GATE-G53 | GATE-G53 | `414_GATE-G53__dx1-rerun-spend.md` |
| `417_R9.11__dx1-rerun-window.md` | R9.11 | R9.9 | `415_R9.9__dx1-rerun-window.md` |
| `418_HUMAN-H36__dx1-rerun-integrity.md` | HUMAN-H36 | HUMAN-H36 | `416_HUMAN-H36__dx1-rerun-integrity.md` |
| `419_R9.12__dx1-rerun-fold.md` | R9.12 | R9.10 | `417_R9.10__dx1-rerun-fold.md` |
| `420_GATE-G54__publication.md` | GATE-G54 | GATE-G54 | `418_GATE-G54__publication.md` |
| `421_R9.13__landing.md` | R9.13 | R9.11 | `419_R9.11__landing.md` |
| `422_HUMAN-H37__dx1-rerun-reconcile.md` | HUMAN-H37 | HUMAN-H37 | `420_HUMAN-H37__dx1-rerun-reconcile.md` |
| `423_CAP9.1`…`426_DOC9.1` | CAP9.1, CAP9.2, GATE-G55, DOC9.1 | unchanged | `422_CAP9.1__gap-analysis.md` … `425_DOC9.1__docs.md` |

**Dispositions.** File numbers are the new ones.

| finding | severity | disposition | files changed | reason |
|---|---|---|---|---|
| F-01 | blocker | fixed-differently | 403; planning §3, §6, §10 | Every harvest byte passes through `hh-secret-scan redact`, the one canonical redactor (CC1), instead of a new filter; it is built once in a scratch `CARGO_TARGET_DIR` started at ≥ 20 GiB free and stopped at 18 GiB; with no redactor there is no harvest read (`blockedOn: disk`), not a filter-only fallback; task, solution, test, oracle and trajectory members are never displayed; AC-3's overlap script prints a count; AC-4 checks the ledger, PR record and quoted outputs |
| F-02 | major | fixed | 403; planning §6 | R6.51's derivation named the method of record; its code, runtime-verify, the epoch-5 and epoch-6 amendments, smoke1, the first window and the scanner patterns added to Load; `fp_verify_hosts` optional at ≥ 30 GiB, else its rules applied by hand and said so |
| F-03 | major | fixed | 404, 409, 410, 412, 414, 417, 418, 419, 422, 423, 424; coverage md and json; manifest scope and ownership; planning §4, §9, §12 | R9.2 owns `2026-12-24_round9-amendments.jsonl` beside a frozen base; entries carry date, authority, change and the previous entry's sha256; a base byte change and an uncited amendment fail, a valid one passes; a fixture shows the Round-8 legs ignore appended ids; CAP9.1 reads base plus amendments |
| F-04 | major | fixed | 407, 404, 422; manifest shared decisions; planning §4 | R9.5 owns one stdlib module in `docs/build/tools/` (the `relocation.py` pattern); the guard, the hunter (its sha256 sidecar re-pinned) and the three `scripts/` consumers call it with both batteries unchanged; R9.2 adds no `Status:` regex; CAP9.1 consumes it |
| F-05 | major | fixed | 404, 412, 413, 414, 415, 416, 417, 420; manifest HUMAN and gates blocks; planning §5 | The machinery R9.8 is fleshed by the post-GATE-G51 insert; the window and fold are fleshed together after GATE-G53, before any subject; headers agree with banners; GATE-G53's numbers come from R9.8's quote by a dated marker note; R9.2 reads the fleshing gate from the banner (`paid-body` for R9.9, `skeleton-body` for the rest) with an R9.8 fixture |
| F-06 | major | fixed | 410, 412, 421, 422; manifest chain; planning §4, §5 | GH-7 moved after HUMAN-H37 as R9.12 (row 421 by renumbering, not a `422a` suffix); R9.8 depends on GATE-G51 and R9.7; GATE-G52 no longer depends on GATE-G51; R9.7 may be placed before R9.10 if it carries the data act |
| F-07 | major | fixed | 408; planning §10 | Disk precondition ≥ 31 GiB to start (cold build about 13 GiB against the 15 GiB floor), one scratch target, packages one at a time, stop at 18 GiB, removability only at ≥ 31 GiB else `skipped(disk)`, CI's two legs for cross-platform evidence; at most 5 attempts of 10 minutes at a recorded load; outcomes fix, follow-up, or not reproduced within the bound; deliverable 1 lands first |
| F-08 | major | fixed | 414, 417, 413; planning §10 | GATE-G53 gains dataset acts as frozen act rows (or none), the project created or restored only after the answer and deleted on a decline, a read-only billing read at presentation, and the quote/pre-registration rule; the fold carries `Public surface: yes (the dataset, if a GATE-G53 act runs)`; HUMAN-H35 names the project only |
| F-09 | major | fixed | 410; coverage md and json | Item 2 restated: the levels record is already pinned as `p4-levels-gen3`; options a template slot plus `sentences` leg, a rewording by amendment, or stay PARTIAL; a parity experiment is out of Round 9; item 1 locates the stores (local retained copies, listed not read: offline USD 0; else its own spend item) |
| F-10 | minor | fixed-differently | 402, 403, 404 (swapped); manifest; planning §4, §5, §8 | The diagnosis-first order is adopted by resequencing (diagnosis R9.1, guard R9.2); GATE-G50 still authorizes one ticket (the planning brief: "It authorizes the first ticket only"), and R9.2 follows on the standard route; item 5 lists the old order as option (d) and makes options (c) and (d) resequencing-only |
| F-11 | minor | fixed | 409, 414, 418, 420; manifest banner and HUMAN block; planning §5 | One wording: rows 412–417 take `unused{dx1_rerun_declined}`; HUMAN-H37 stays with billing `n/a{dx1_rerun_declined}` and its merge checkpoint; also a GATE-G53 decline path (drafts-only fold, project deletion), a seam the review did not name |
| F-12 | minor | fixed | 411, 417, 418, 410; manifest shared decisions; planning §4 | R9.7 mints the next gap-analysis version if and only if GATE-G52 item 1 authorizes it; R9.10 builds on it and owns the `external` draft and the GATE-G54 readout; R9.7 owns them if and only if GATE-G51 declined |
| F-13 | minor | fixed-differently | old 413 removed; 409, 412; manifest; planning §5, §7 | The post-GATE-G51 insert (xhigh, fresh-context review) writes the amendment, ADR, amendment-register entry and coverage amendment; the row is removed rather than kept as `unused{amendment_in_insert}`, since nothing had run and a dead row adds a gate cell that means nothing |
| F-14 | minor | fixed | 404; planning §3, §8 | Deliverable 4 and the driver half of AC-5 dropped; `dispatch_driver.py` stays the Round-5 subagent proof under operator ruling OQ-2 (Round 8; ADR-0456), recorded by R9.2's ADR as a known limit; AC-5 is an empty diff on the driver; no frozen ruling is amended |
| F-15 | minor | fixed | 414, 418, 424; manifest gates block and decisions; planning §5, §7 | A readout drafted inside a ticket runs at that ticket's effort; coordinator-drafted readouts, every insert and the coordinator's recomputation and presentation of every gate run at xhigh (both of the review's options at once) |
| F-16 | minor | fixed | 409, 402; manifest invariants; planning §3 | GATE-G51 item 3 adds "no fix exists under the chosen constraint" and puts the byte-identical-tasks constraint to the operator as an option (the planner's proposal, not an operator rule); item 5 adds a dated correction record beside the frozen Round-8 records, published through the Round-9 batch; GATE-G50 item 2 flags it |
| F-17 | minor | fixed | 406 | The published `-disclosed` record cited; `scripts/claims/` added conditionally to the surface; a dated ADR-0508 note; AC-1 names the CI step |
| F-18 | minor | fixed | 410, 421; planning §4 | "read-only" dropped; GATE-G52 item 4 names the scratch-repository acts as frozen act rows with confirmation, or a local-only emulation with its limits |
| F-19 | nit | fixed | 408 | `r4_7e.rs` and `r6_45.rs` added to Load and classified in deliverable 1 |
| F-20 | nit | fixed | 412, 415, 417, 421 | Every skeleton has a `Public surface:` line (R9.7 and R9.11 already had one) |
| F-21 | nit | fixed | 402; planning §10 | GATE-G50 item 7: merge the registration PR and re-pin `buildBranchBase`/`pinnedBaseSha` before presentation (recommended), or present on the unmerged branch; CURRENT STATE is not re-pinned now |
| F-22 | nit | fixed | manifest Round 9 scope; 422; planning §10 | The coordinator writes the dated ADR-0499 note at the first Round-9 public-surface merge; CAP9.1's RI re-check verifies it |
| F-23 | nit | fixed | 405 | The seam is a stop point at about 200K tokens; part (a) lands as its own commit |

**Positions on the reviewer's § 3 answers.**

1. R9.6 stays one row (agree); deliverable 1 lands first as its own commit (F-07).
2. DF-CAP8.1-6 stays in R9.5 (agree), widened per F-04.
3. DF-R8.29-2 and DF-R8.34-2 stay in R9.3 (agree): R9.1 and R9.2 touch only records and `docs/build/`, so R9.3 is still the first row to touch `scripts/ci/`.
4. The gates stay together after R9.6 (agree); GATE-G51 may be presented as soon as R9.1 lands; GATE-G52's dependency on GATE-G51 is dropped and GH-7 moves (F-06). The two-row bootstrap scope is not adopted (F-10).
5. One GATE-G52 marker (agree), item 2 corrected (F-09); the fleshing insert splits R9.7 into R9.7a/b if items 1 and 2(a) are both authorized.
6. The markers' substance is fixed through F-05 and F-08 (agree).
7. A frozen base plus the amendments record, with the criterion leg extended to `> "…"` quote lines checked against the authority GATE DECISIONS rows by timestamp and the launch spec at its digest (agree; R9.2 deliverable 1).
8. R9.4's DONE disposition of DF-CAP8.1-3 cites `f9e2d4a2` for the DOC8.1 part and its own commit for the byte leg, and states no verdict on the four ids (agree).
9. The REQ-L matcher stays; new ids enter only through the amendment, the spec's amendment register and the amendments record (agree).

**Working-set estimates (review § 4).** Folded into each contract's size line and § 5: R9.1 150–250K (with the byte bound and no trajectory reads), R9.2 120–180K, R9.3 250–350K (stop point at about 200K; F-23), R9.4 under 150K, R9.5 200–300K, R9.6 200–300K once bounded. No size class changed.

**Rebutted, with reasons.** (1) F-10's two-row bootstrap: the planning brief binds the registration gate to "the first ticket only"; the order fix is kept. (2) F-01's fallback to a filter-only local scan: a second redaction implementation would break CC1, and the coordinator's addendum makes redaction a hard rule; without the canonical redactor, R9.1 stops before its first harvest read. (3) F-13's `unused{amendment_in_insert}`: the row is removed instead, since nothing had run. (4) F-06's `422a` suffix: plain renumbering instead, for the same reason. (5) F-16's "confirm the invariant": put to the operator as an option at GATE-G51 item 3, as the addendum asks, not presented as a presumed rule awaiting confirmation.

**Unresolved (for the operator, through the gates, not decided here).** GATE-G50 items 5 and 7 (guard posture; registration merge and re-pin). R9.1 needs ≥ 20 GiB free for its scanner build and R9.6 needs ≥ 31 GiB to start building; about 28 GiB was free during this fold-back, so R9.6 may have to wait for the coordinator to free space. GATE-G52 item 1's spend basis depends on where the 220 P4-C stores are; the readout re-confirms by listing paths.
