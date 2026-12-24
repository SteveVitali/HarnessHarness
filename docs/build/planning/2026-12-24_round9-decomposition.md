# Round 9 — decomposition record (decompose-spec mode=extend)

**Status:** planning record, written 2026-12-24 by the Round-9 planner (Claude Code sub-agent, Opus 5.5, planning effort xhigh). Phases 0–3 and 5 of `decompose-spec mode=extend` are applied here; **Phase 4, the fresh-context adversarial split review, is pending** and is run afterwards by a separate reviewer who did not author this plan. Its record and dispositions are appended below § 12 and to the manifest's `### Round 9 decomposition decisions`. Nothing here is execution evidence, and nothing here answers a gate. The plan is revisable at run time by a scoped `decompose-spec mode=extend` insert (BM-MANIFEST-03).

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
- **Cross-cutting invariants.** CC1–CC10, XO-01…XO-06 and the launch spec's RI-01…RI-16 where their machinery is touched, read for Round 9 in the manifest's `### Round 9 scope` (RI-03's landing rows become Round 9's landing row; RI-15's merge points become the operator's per-PR words). Added for Round 9: **no signed record changes** (publication records, signed readouts, the frozen GAP-DX1 records, pre-registrations — a correction is a dated record beside them); **benchmark task bytes stay identical** in any re-run; **no harvest secret or task body** enters a committed record; **public-surface rows** are marked and merge under the rule in § 10.
- **Out of scope.** Everything launch spec §7.6.2 lists; any post or launch act (HUMAN-H25 DECLINED; ADR-0504); a new harness, a Terminus-2 block or an HF re-pin; spend other than under the Round-9 spend gate; a change to the frozen Round-8 GAP-DX1 records or to the Round-8 coverage register (append-only).

## 4. Phase 1 — dependency and coupling map

**Dependencies (fixing order).**

1. The guard's round-keyed legs (marker, paid-body, spend-gate readout fields, window order, act readouts, inputs leg) are inert under `round: 9` (§ 8). They protect the spend gate, the skeleton window bodies and the publication landing, so their generalization (R9.1) precedes every row they protect; it is cheapest first, as R8.1 was for Round 8.
2. The diagnosis (R9.2) precedes the design gate (GATE-G51), which precedes every Track-2 body (operator scope ruling).
3. The site renders (R9.3) precede the Round-9 publication batch (GATE-G54): a re-minted `external` unit must render the operator-archive disclosure (REQ-LA-215) and chart (a)'s HF rows.
4. DF-R8.16-1's new `hh-gap-analysis/1` version (R9.7, if authorized) precedes Track 2's fold (R9.12), which builds the next version on top (shared decision, below).
5. The record and settings decisions (GATE-G52) precede their follow-ups R9.7 and R9.8.

**Coupling seams (where not to cut).**

| shared decision | rows that would share it | owner |
|---|---|---|
| Chart (a)'s spec `phasefigs.rates_p2` gaining external sub-rows | DF-CAP8.1-2 (REQ-LB-223/224) and DF-R8.15-2 (home card 1 draws the same spec, REQ-LB-207) | R9.3 (kept in one ticket) |
| The site battery's mutation harness | DF-R8.21c-1 and every new site test R9.3 adds | R9.3 (the harness is fixed before the new mutations rely on it) |
| One readout-`Status:` / GATE DECISIONS parser | DF-CAP8.1-6 (the duplicate parsers) and DF-R8.26-1 (`changelog-candidates.py` counts a WITHHELD HUMAN row as landed) | R9.5 (kept in one ticket) |
| The `hh-gap-dx-results/1` `disclosures` member (R8.37, no ADR) | DF-CAP8.1-6 and the Track-2 fold's new results record | R9.5 records it by ADR; R9.12 cites it |
| The next `hh-gap-extract/1` / `hh-gap-analysis/1` version | DF-R8.16-1 (R9.7) and the Track-2 fold (R9.12) | the earlier of the two to land mints the version; the later builds on it and supersedes it; one `external` draft per batch, minted by the last |
| `scripts/site/config/inputs.json` (publication input set) | R9.7's site-input bindings (DF-R8.10-1/-2) and Track 2's re-mint | changes only in R9.13 after GATE-G54, or a gated correction-only insert (RI-03 read for Round 9) |
| The Round-9 guard legs and frozen source | every Round-9 gate, HUMAN and skeleton row | R9.1 |

**Repo boundaries.** GH-7's prerequisite, the chain-merge tooling's behaviour with auto-deleted head branches, lives in the agent-skills repository (`pr-chain-merge`), which is out of chain: R9.8 depends on it informationally and verifies it read-only in a scratch repository.

## 5. Phase 2 — the partition

25 rows, 402–426, under `### Round 9` (tail=minimal). Sizes use Round 8's scale (S ≤ 600, M ≤ 1,500, L ≤ 3,000 changed source/test lines excluding generated files, goldens, fixtures and records) and the worker ceiling (§ 7).

| # | id | kind | scope | owns | size | effort | public surface |
|---|---|---|---|---|---|---|---|
| 402 | GATE-G50 | gate | Round-9 registration review; authorizes R9.1 only | — | — | xhigh (readout, review) | — |
| 403 | R9.1 | ticket | Guard 1.4.0: the round-keyed legs run under `round: 9` | guard posture | M | high | no |
| 404 | R9.2 | ticket | GAP-DX1 arm-A `hf-model-inference` `oracle_failure` diagnosis — offline, USD 0, read-only, no fix | the diagnosis record | S | high | no |
| 405 | R9.3 | ticket | Site renders after the external and exploration pins + mutation-harness target check + review-tool overlay + the release-lint SIGPIPE fix | DF-CAP8.1-2, DF-R8.15-2, DF-R8.21c-1, DF-R8.29-2, DF-R8.34-2 | M | high | **yes** |
| 406 | R9.4 | ticket | README quickstart byte-identity leg, hero caption, the two reader-doc gaps | DF-CAP8.1-3, DF-R8.32-1, doc gaps | S | high | **yes** |
| 407 | R9.5 | ticket | Script hygiene: single sources (CC1), one Status parser, temp files | DF-CAP8.1-6, DF-R8.26-1, DF-R8.24a-1 | M | high | **yes** (scripts/site, scripts/claims; no rendered byte may change) |
| 408 | R9.6 | ticket | Rust test robustness: the shared HTTP reader in nine test files + the load-sensitivity root cause | DF-R8.21a-1, DF-R8.29-1, DF-R8.30-1 | M | high | no |
| 409 | GATE-G51 | gate | GAP-DX1 re-run design decisions (design note drafted from R9.2's record) | — | — | xhigh (design note) | — |
| 410 | GATE-G52 | gate | Record and settings decisions: DF-R8.16-1, DF-R8.10-1, DF-R8.10-2, GH-7 | — | — | xhigh (readout) | — |
| 411 | R9.7 | skeleton | Record follow-ups as ruled at GATE-G52 | DF-R8.16-1, DF-R8.10-1, DF-R8.10-2 | at insert | insert xhigh · run high | at insert |
| 412 | R9.8 | skeleton | GH-7 as ruled at GATE-G52 | DF-CAP8.2-2 | at insert | insert xhigh · run high | no |
| 413 | R9.9 | skeleton | GAP-DX1 re-run spec amendment + ADR (docs) | new ids at insert | at insert | insert xhigh · run high | no |
| 414 | R9.10 | skeleton | Re-run machinery, pre-registration and quote; GATE-G53 readout drafted | — | at insert | insert xhigh · run high | at insert |
| 415 | HUMAN-H35 | human | Re-run account readiness | — | — | — | — |
| 416 | GATE-G53 | gate | Re-run spend gate (thresholds pre-registered once the quote exists) | — | — | xhigh (readout) | — |
| 417 | R9.11 | skeleton | Re-run window | — | at insert | insert xhigh · run high | no |
| 418 | HUMAN-H36 | human | Re-run integrity review | — | — | — | — |
| 419 | R9.12 | skeleton | Fold, results record, publication drafts | — | at insert | insert xhigh · run high | at insert |
| 420 | GATE-G54 | gate | Round-9 publication batch | — | — | xhigh (readout) | — |
| 421 | R9.13 | skeleton | Landing commit | — | at insert | insert xhigh · run high | **yes** |
| 422 | HUMAN-H37 | human | Re-run billing reconciliation + merge checkpoint | — | — | — | — |
| 423 | CAP9.1 | capstone | Round-9 gap analysis | REQ-LC-019, REQ-LC-229, REQ-LC-231, REQ-LC-256 (verdict) | M | high | no |
| 424 | CAP9.2 | capstone | Closure: sums, spend, live reads, routing register | — | M | high | no |
| 425 | GATE-G55 | gate | Round-9 acceptance (GATE-ACCEPT role) | — | — | xhigh (readout) | — |
| 426 | DOC9.1 | docs | Docs refresh (refresh-repo-docs, then agent-docs) | — | S | high | **yes** |

Counts: 9 implement-spec contracts now (R9.1–R9.6, CAP9.1, CAP9.2, DOC9.1), 7 skeletons (R9.7–R9.13), 6 gates (GATE-G50…G55), 3 HUMAN rows (HUMAN-H35…H37). Ids: GATE-G50…G55 and HUMAN-H35…H37 are the next free ids (checked against the manifest, LEDGER, DEFERRALS and `git grep HEAD`; `GATE-G50` appears only as a synthetic PENDING id inside `docs/build/tools/test_cap6_gap_hunt.py`'s status map, which passes its own `status_of` and reads no real readout).

**Order and the reasons for it.** R9.1 first (dependency 1). The diagnosis second, so the operator has its record while Track 1 runs (the design gate is not on Track 1's path). Track 1's four tickets next, in the order site → reader → script hygiene → Rust, so the site renders land before any re-mint and the Python hygiene ticket stacks on the site ticket it shares `scripts/site/` with. The two decision gates then sit side by side, so one sitting can decide both; GATE-G51 comes first because its ruling (re-run or not, one batch or not) shapes GATE-G52's item 5. Track 1's follow-up skeletons, then Track 2's block in Round 8's shape (R8.35 → HUMAN-H28), then the tail.

**Decline paths.** If GATE-G51 records no re-run, rows 413–419 and 422 take `unused{dx1_rerun_declined}` in their gate cells (REQ-LH-012's rule, the guard's `unused{…}` leg); GATE-G54 and R9.13 stay only if R9.7 carries publication drafts, else they take the same token. A GATE-G52 item ruled "stay PARTIAL", "keep off" or "WONTFIX" sends its DF row to the deferred-beyond-Round-9 table by a dated disposition, and its skeleton takes `unused{<reason>}` if no item is left in it.

## 6. Track 2 — what is recorded, and what the diagnosis must answer

Recorded, not interpreted: the window record `9e3a2167…` books every one of the eight arm-A `hf-model-inference` attempts as class `oracle_failure` with cause `verifier_unavailable:bootstrap:egress_denied`; all eight arm-B attempts of the same task scored `exited{0}`; `gap_dx1::settle` maps any verifier classification other than `decided` to `OracleFailure` with `pass: None` (l.177–189); the frozen protocol maps a verifier failure to "regrade from sealed state, else unresolved" and says "No completion window without a new operator authorization"; ADR-0498 decision 7 says the bounded regrade ran inside the cell. The same cause class appears in Round-6 records (for example `2026-11-16-fp-a5-reclassification.json` and the Wc task lists), which the diagnosis reads as precedent.

The diagnosis row (R9.2) answers, from the sealed harvest and the code: why the eight slots settled `oracle_failure` — the task, the restricted network, our grading or settlement path, or something else — and whether arm B or other tasks show related signals. It ranks candidate causes by evidence strength, states what a re-run would have to change, and chooses nothing. The design gate (GATE-G51) then presents the options; the amendment, machinery, spend gate and execution rows stay skeletons (BM-TICKET-03) until it passes.

## 7. Worker, ceiling and effort

`dispatchTarget: subagent · worker=claude-code/claude-opus-5-5[1m]/high · window=1M · confirmed` (operator words in § 1). Claude Code sub-agents auto-compact, so the ceiling is soft; the size target is a working set of **about 350K tokens or less** per ticket (well under half the 1M window, below the ~367K auto-compact line). Every row here is sized under it with an overflow seam in its contract. Per-row effort: implement-spec rows run at **high**; planning, review and design rows upstream of dispatch run at **xhigh** — the GATE-G50 readout and the Phase-4 review, the GATE-G51 design note, the gate readouts GATE-G52…G55 drafted at presentation, and every scoped `decompose-spec` insert that fleshes R9.7–R9.13.

## 8. The guard (`hh-supplement-guard/1` 1.3.0)

Read by symbol: `ROUND8 = 8`, `MARKER_ROUNDS = (ROUND6, ROUND8)`, `LATER_ROUND_IDS = {ROUND6: …, ROUND8: …}` (no Round-9 key), `SPEND_GATES = SPEND_GATES6 | {"GATE-G46", "GATE-G49"}`, `INPUTS_WRITERS8 = {"R8.23", "R8.38"}`, and the `hh-supplement-plan/1` round check (`data.get("round") != ROUND8`, l.1070) which binds only the Round-8 register. In `run()`, the marker, window, act-readout and inputs legs run only under `active_round == ROUND6` or `== ROUND8`; `check_chain`, `check_routing`, the tail-roles leg, the HUMAN landing rule (`round >= ROUND8`) and the Round-5/6/8 register legs run for any round.

**Finding.** The guard as it stands **can route** a Round-9 banner: with the seed applied it reads `round: 9`, takes rows 402–426 as the active round, checks their files, `Depends on` lines, skeleton run lines and the contiguous minimal tail, and routes the first unlanded row. Run at the seed (`TMPDIR=<scratch> bash docs/build/tools/check-supplement-guard.sh --no-checker`, 2026-12-24T04:43:32Z): `verdict PASS`, `route: HOLD — gate GATE-G50 pending — RETURN PASS`, `active_round_rows` 25, `chain_rows` 531; the stock-checker run is recorded in the LEDGER PHASE LOG. A reverted probe confirmed the inertness: with HUMAN-H35's `Owner:` line deleted and GATE-G53's `quote id` and `hard-cap formula` fields renamed, the guard still read `verdict PASS` and the same route (under `round: 8` the same defects would be `human-marker` and `readout-fields` errors). But its **round-keyed legs are inert under `round: 9`** — the Round-7 limitation — so it would not refuse a fleshed window body before its spend gate, a spend-gate marker missing a readout field, a HUMAN marker missing its owner or trigger, or an `inputs.json` commit outside the landing row. Round 9 has all four. So the first Round-9 ticket is R9.1, a guard generalization in R8.1's shape, and GATE-G50 authorizes R9.1 only. Because the guard routes Round 9, R9.1 can dispatch on the standard route (`PASS` + `DISPATCH — R9.1` with the stock checker); the `--no-checker` posture of GATE-G40 is kept as the fallback the readout lists, used only if the stock validator reports a violation the guard cannot explain. The operator may instead accept the inert posture (the Round-7 precedent), in which case R9.1 takes `unused{guard_inert_accepted}`; that is a GATE-G50 item, not decided here. This planning run did not edit the guard.

## 9. Coverage

The full register is [2026-12-24_round9-coverage.md](2026-12-24_round9-coverage.md) ([json](2026-12-24_round9-coverage.json)). Summary: every one of the 17 open DF rows and the two doc gaps maps to exactly one Round-9 row; of the 26 REQ-L ids not satisfied after GATE-G48, 14 map to one Round-9 row each (R9.3: 5, R9.4: 2, R9.7: 3, CAP9.1: 4) and 12 — the WAIVED ids under ADR-0499 and ADR-0504 — are in the deferred-beyond-Round-9 table with their reason. Track 2 owns no Round-8 unsatisfied id (REQ-LA-216…229 are MET for the Round-8 window); its new ids are appended by R9.9's amendment and owned at that insert. The Round-8 register (`2026-11-30_round8-coverage.{md,json}`) is append-only and untouched.

## 10. Operating posture specific to Round 9

- **Public-surface rows** carry `Public surface: yes` in their header (README, `docs/launch/`, `docs/results/`, `scripts/site/`, `scripts/claims/`, reader docs, the deployed site). Such a PR merges only on the operator's words for that PR, asked as its own merge question — the R8.35 precedent (GATE DECISIONS 2026-12-16T05:54:23Z, "R8.35 changes site code, a public surface (REQ-LE-136)"), and RI-15 as GATE-G48 item 4 read it. The merge redeploys Pages; CAP9.2's deploy-verify read checks the deployed tip. A public-surface merge fires ADR-0499's revisit trigger, answered by the manifest's hold rule: Round 9 posts nothing (HUMAN-H25 DECLINED; ADR-0504).
- **No row changes a signed record.** Signed readouts, publication records, the frozen GAP-DX1 records and pre-registrations are append-only; a correction is a dated note or a new record.
- **Disk.** The floor is 15 GiB free. A row that extracts a harvest, builds the workspace or renders the site checks free space first and stops for the coordinator below the floor; harvest members are read by streaming (`tar -xzOf`), never by a whole extraction.
- **Spend.** Registration authorizes none. Every row is USD 0 except the re-run window under GATE-G53's verbatim authorization; no envelope is set here.

## 11. Tail

`tail=minimal`, as Rounds 6–8: CAP9.1 (CAP.1), CAP9.2 (CAP.3 + live reads, the CAP6.2/CAP8.2 precedent), GATE-G55 (GATE-ACCEPT, `425_GATE-G55__accept.md`), DOC9.1 (DOC.1 + DOC.2). Reasons: (1) the guard parses a banner's `tail=minimal` and the operator chose it for three rounds; (2) Round 9's composed checks live in its rows (R9.3's site battery, R9.4's reader legs, CAP9.2's deploy verify) and a `CAP.2` would repeat them; (3) the full tail's `REC.*` roles are covered by CAP9.2's routing register and HUMAN-H37's merge checkpoint.

## 12. For the Phase-4 reviewer — tradeoffs and open questions

1. **R9.6 merges a deterministic fix (DF-R8.21a-1) with an investigation (DF-R8.29-1, DF-R8.30-1).** Reason: all three are Rust test-robustness work needing a full workspace build and CI cycle, which the low disk makes expensive to repeat. Overflow seam: (a) DF-R8.21a-1 / (b) the investigation. The brief named "one investigation ticket"; R9.6 is that ticket, carrying one more row. Split if the reviewer judges the mixed acceptance incoherent.
2. **DF-CAP8.1-6 sits in R9.5, not R9.3,** although two of its residuals live in `scripts/site/` (`meta.py` `FORBIDDEN`, `components.frontier_svg`). R9.5 may change no rendered byte; `frontier_svg` moves into the chart kit only if the A/B site build is byte-identical, else it is kept by an ADR (an option the row's exit names). The reviewer may prefer the site ticket to own it.
3. **DF-R8.29-2 (the review-tool overlay) rides with the site renders** so R9.3 can review its own changed pages in internal-profile mode before deploy. **DF-R8.34-2 (SIGPIPE in the release-lint self-test) also rides with R9.3,** not with the script-hygiene row the brief suggested: its own earlier trigger is "the next ticket that touches `scripts/ci/`" (it still stands per its GATE-G48 disposition), and R9.3 is that ticket (`scripts/ci/test-check-site.sh`); it is also the same class of fix as DF-R8.21c-1 (bash strictness in a `scripts/ci/` self-test).
4. **The two decision gates sit after Track 1's tickets,** not right after the diagnosis, so the operator's design deliberation never stalls Track 1. A decision recorded early still lands the gate.
5. **GATE-G52 bundles four unrelated decisions** (a data act, two record changes, a settings act) in one marker with separate items, and R9.7 holds three DF rows whose follow-ups may diverge; the fleshing insert may split R9.7.
6. **HUMAN-H35…H37 and GATE-G53/G54 are markers with skeleton banners:** their checklists and thresholds are fixed at the inserts that follow GATE-G51 and R9.10's quote. The reviewer should check they carry enough to be guarded (owner, trigger, exit, withheld; the REQ-XH-004 readout fields).
7. **The Round-9 frozen source for gate-criterion quotes** is left to R9.1 (this record and the coverage register at their GATE-G50 sha256 are the proposal).
8. **CAP9.1 owns four ids as verdict-only** (REQ-LC-019, -229, -231, -256, whose lines DOC8.1 landed). The alternative is R9.4 re-verdicting them; CAP9.1 keeps verdicts records-in and independent.
9. **No Round-9 `REQ-*` register of new ids** exists yet; the coverage register lists ids and DF rows, and R9.1 decides whether its legs bind the JSON.

## Phase-4 review record

Pending — a separate fresh-context reviewer runs it after this registration; its findings, dispositions and any operator questions are appended here and to the manifest.
