# Round 8 — Phase-4 fresh-context split review (launch readiness)

- **Status:** review record (decompose-spec Phase 4). Reviewer: a fresh-context worker that did not author the plan. It writes findings and recommended dispositions only. A fixer applies the dispositions; the operator decides the questions in §3. Nothing here is a gate answer, an operator decision or a plan edit.
- **Written:** 2026-11-30T02:50:47Z (`date -u`).
- **Contract:** `decompose-spec` SKILL.md §Phase 4 and the objective section; `build-memory` layout.md §5 and `templates/{ticket,ticket-skeleton,GATE,HUMAN}.md`; the frozen hand-off `docs/launch-decomposition-prompt.md`.
- **Inputs (sha256 prefix, read from the working tree):** `docs/launch-spec.md` `326d89f3c24b6323` (equals the hand-off digest) · `docs/launch-decomposition-prompt.md` `98376fe79180e4f5` · `docs/build/planning/2026-11-30_round8-decomposition.md` `59f6406c37837337` · `…-coverage.md` `51456224d3c32f48` · `…-coverage.json` `795bad95a18ac88a` · `docs/tickets/00_MANIFEST.md` `5109565260d2632b` · `docs/build/LEDGER.md` `301b25dfbda4cde9` · the 57 contracts 345–401 concatenated in sequence order `f22ebb2016e5abeb` · `docs/build/tools/supplement_guard.py` `735670a90935fe97` · `docs/build/tools/dispatch_driver.py` `1e2338ecc60dc501`. Repository: branch `claude/launch-spec` at `003c727d`; the plan is uncommitted (`git status`: 2 modified, 60 untracked).

## 0. What was checked, and how

| check | method | result |
|---|---|---|
| Coverage: 522 ids, one primary each | script: parsed spec Appendix A (522 rows) and compared owner, row bytes and verify column with `coverage.json` | 0 owner mismatches; 0 row-byte mismatches; 50 verify legs over 46 ids equal Appendix A's verify column |
| Anchors in contracts | script: every `acceptance_anchor` and every `ac-<row>-verify-<id>` anchor resolves in its file | 522/522 primary anchors, each in exactly one file; 50/50 verify anchors |
| AC tags vs spec | script: hook, kind and layer of every owned AC line vs the register | 0 mismatches (no fixture promoted to R or P) |
| Marker quotes | script: every `> |` and `> "` quote line in the 16 gate/HUMAN markers is a byte substring of the spec | 0 non-verbatim quotes |
| §7.1 counts vs Appendix A | script | every difference is exactly the unit's REQ-LH ids (open item 9 confirmed) |
| Ticket structure | script over 57 files | Run line on 40 rows (none on the skeleton or markers); universal phase-gate AC verbatim on all 40; `## Operating clauses` on every implement-spec row and gate; `Depends on` backward everywhere |
| Guard posture | ran `supplement_guard.py --no-checker` in place; then a scratch copy with a simulated GATE-G40 `PASSED` row | in place: PASS, route `HOLD — gate GATE-G40 pending — RETURN PASS`; with the simulated row: route `DISPATCH — R8.1` (plus the expected `nextticket` error until the coordinator advances `nextTicket`) — the R8.1 bootstrap posture works |
| Guard with the stock checker | `check-supplement-guard.sh` with the agent-skills validator | FAIL on exactly the two unexplained classes the record names (BUILD_INDEX duplicate seq `325a`; `run-root.tar.gz` > 5 MB) |
| Fixture batteries | ran both `run-fixtures.sh` read-only (mktemp sandboxes); then scratch copies that continue past the abort, against both the registered tree and a HEAD-state copy | see SR-01 |
| Anchors at HEAD (≥ 15) | `rg`/existence over the files the contracts name | 31 path checks and 14 symbol/line checks. Present as named: guard `load_manifest` l.229, `check_chain` l.1095, `landed` l.1170, `check_routing` l.1188, `check_markers6` l.966, `check_window6` l.1039, `check_baseline` l.1400, `run` l.1511, `SPEND_GATES6` l.115, `LATER_ROUND_ID6` l.124, `TAIL_KINDS_MINIMAL` l.75, `load_decisions` l.188; `dispatch_driver.py` l.121–125; `crates/hh-cli/src/cli.rs` `HH_KERNEL_CMD` lookup l.94; BUILD_INDEX l.398 (`325a`); `GATE-G39.md` `Status: PASSED`; the 5 MB harvest tar; `scripts/{claims-lexicon.json, check-site.sh, check-publication.sh, hf-upload.sh, publish-order.sh, check-publish-metadata.sh, check-docsrs.sh}`; `scripts/site/{build.py, config/inputs.json}`. Absent as expected (created by their rows): `records.py`, `scripts/spend/`, `scripts/claims/`, `scripts/glossary.json`, `sentences.json`, `gen-redirect-stubs.py`, `docs/program/`, `verify-deploy.py`, `dataset-scan.py`, `scripts/external/`. Already present and extended rather than created: `.github/workflows/release.yml`, `scripts/site/hhsite/raster.py`, `scripts/site/tests/test_tokens.py`, `Guard.path()` (l.153, a plain join today), and `scripts/site/hhsite/publication_relocations.py` (see SR-20) |

## 1. Findings

Severity: **blocker** (the plan cannot proceed as written) · **major** (a fresh implementer would fail, collide or drift, or a ratified decision is not honoured; fix before GATE-G40) · **minor** (clarity, hygiene, or a recoverable trap). Disposition is the reviewer's recommendation: accept | adapt | rebut | defer.

### SR-01 — major — R8.1's fixture-battery scope is understated, and the registration adds a failure cause that no contract scopes

- **Location:** `docs/tickets/346_R8.1__guard-l.md` deliverable 6 and AC-5 (REQ-LH-005); LEDGER `dispatchTarget: headless`; decomposition record open item 2.
- **Evidence:**
  - `346_R8.1__guard-l.md:57`: "Both fixture batteries green (supplement guard and dispatch driver, at their C2 F9 baseline counts plus the new cases) before R8.2 dispatches (REQ-LH-005)".
  - `docs/build/tools/dispatch_driver.py:121-125`: `if target != "subagent": self.err("dispatch-target", … "this driver proves the native subagent launch route only")`.
  - `docs/build/fixtures/dispatch-driver/run-fixtures.sh:89-92`: the era synthesis rewinds `nextTicket`, `lastCompleted`, `chainTip` and `buildBranchBase`, but **not** `dispatchTarget` or `round`. The runner copies the live LEDGER.
  - Measured (read-only runs): the dispatch battery is 17 passed / 5 failed both before and after registration, but after registration the 5 failures (including the `happy` EMIT case) also carry `dispatchTarget 'headless' != 'subagent'`. This refusal appears 0 times on a HEAD-state copy and 5 times on the registered tree. If R8.1 repairs only the pre-existing causes (`old-gate-routing`, the BUILD_INDEX column warning), the `happy` case still cannot emit.
  - The supplement-guard battery aborts at `x-paid-body`, whose patch asserts on a Round-6 manifest literal. The spec's "27 ✓/10 ✗ and abort" (`docs/launch-spec.md:1612`) therefore hides the rest. Continued past the abort, the battery is **46 passed / 18 failed of 64 cases**, identical on the registered and HEAD-state trees. The failing cases are round6-skeleton-run, round6-tail-minimal, x-disposition-tokens-pass, x-failed-basis, x-gate-criterion, x-gate-disposition, x-human-deferred, x-human-deferred-df-pass, x-human-marker, x-human-tokens-pass, x-paid-body (patch abort), x-positive-pass, x-reqcov-explained, x-round7-row, x-tail-undeclared, x-w1-upload-tolerance, x-window-order and x-window-order-gate.
- **Why it matters:** REQ-LH-005 gates R8.2's dispatch. "At their C2 F9 baseline counts" can be read as "17/5 and 27/10 are acceptable", which contradicts "green". The 8 failures hidden behind the abort and the headless-induced refusal are unscoped work in an M row. The GATE-G40 operator decision (open item 2) is also not tied to its concrete consequence.
- **Fix:** replace deliverable 6 with: "Both fixture batteries fully green: dispatch driver 22/22, supplement guard 64/64 plus the new Round-8 cases, with no patch abort. The baseline failing sets are the 5 dispatch cases (causes: `old-gate-routing`, the BUILD_INDEX column-count warning and, since the Round-8 registration, `dispatch-target`) and the 18 guard cases listed in the split review SR-01. The era synthesis of both runners also pins `round` and `dispatchTarget: subagent` for the Round-5/6 cases (fixture-only; the driver's preflight is unchanged unless GATE-G40 rules otherwise, §3 OQ-2)." Add to AC-5: "no case aborts in its patch". The GATE-G40 readout lists both failing sets verbatim.
- **Disposition:** accept.

### SR-02 — major — no row drafts the GATE-G46 readout or the DS-2 act row (orphan seam)

- **Location:** `389_R8.35__dx1-machinery-2.md`, `390_HUMAN-H26__dx1-accounts.md`, `391_GATE-G46__dx1-spend.md`.
- **Evidence:** R8.35 is out of scope for "Presenting or signing GATE-G46" (`389_R8.35__dx1-machinery-2.md:56`), and no deliverable drafts the readout. The gate's pre-registered content (`docs/launch-spec.md:1917`) needs the REQ-XH-004 fields (model authorization, compute authorization separately, quote id, hard-cap formula), the prereg hash, the quote record, the probe plan, the stop rules and "act DS-2 (C-19; role allow-list from GATE-G42)". C-19 requires a **frozen command template**. Every other gate has a drafting row: R8.21 → GATE-G42 (`367_…:51`), R8.22 → GATE-G43 (`369_…:53`), R8.25/R8.26 → GATE-G44, R8.32 → GATE-G45, R8.37 → GATE-G47, CAP8.2 → GATE-G48.
- **Why it matters:** the DS-2 frozen command template would be written ad hoc by the coordinator at the boundary. That is exactly what BM-MANIFEST-03 forbids for contracts, and it is a Q-L8 act row on a paid gate.
- **Fix:** add to R8.35 deliverables: "GATE-G46 readout drafted `Status: PENDING` (READOUT shape, never signed) with: the REQ-XH-004 fields; the quote id and hard-cap formula; the committed prereg hash; the probe plan; the stop rules (REQ-LA-223); AR-08's status; and act row DS-2 (frozen command template, the role allow-list from GATE-G42's ruling, the rule that the manifest sha256 is recorded at execution, and refuse-and-re-present on any deviation; C-19)." Add a matching AC. Change the out-of-scope line to "Signing GATE-G46".
- **Disposition:** accept.

### SR-03 — major — the Python codec home and the producer conventions are owned by R8.2, but the schemas are designed later (fragmented decision, inverted order)

- **Location:** `347_R8.2__record-corrections.md` AC-1 (REQ-LB-305), deliverable 5 and Notes; `361_R8.16__external-gap-records.md`; `367_R8.21__dataset-scan-card.md`; REQ-LB-306 and REQ-LB-341 (both owned by R8.16).
- **Evidence:**
  - `docs/launch-spec.md:846` (REQ-LB-305, owner R8.2): "`hh-external-reference/1`, `hh-gap-extract/1`, `hh-gap-analysis/1`, `hh-spend-summary/1`, `hh-dataset-scan/1` SHALL have one codec in `scripts/site/hhsite/records.py`. `packets.Input` SHALL call it at load"; acceptance "Unit tests per schema (good/bad fixtures)".
  - Four of those five schemas are designed by R8.16 (seq 361) and R8.21 (seq 367). Neither contract has a deliverable or AC for adding its codec to `records.py`; R8.16 only loads "R8.2's codec" (`361_…:42`).
  - R8.2 lists them as "consumers" (`347_…:115`).
  - REQ-LB-306 (`docs/launch-spec.md:847`, producer conventions: stdlib, deterministic, `hhsite.values.canonical` bytes plus sidecar, self-recorded path and sha) and REQ-LB-341 (`:882`, the `ci-mode: both` step that runs `spend_summary.py --check` among others) are owned by R8.16. R8.2 builds the first producer, `spend_summary.py`, 14 rows earlier and cites neither.
- **Why it matters:** R8.2 can pass AC-1 only by pre-designing the R8.16 and R8.21 schemas, and those rows would then have to conform to codecs they did not write. Otherwise AC-1 fails. Either way, the producer conventions are decided twice.
- **Fix:**
  1. Narrow R8.2's AC-1 to its build leg: "`records.py` created with the codec framework, the `packets.Input` load hook (malformed → exit 2) and the `hh-spend-summary/1` codec with good/bad fixtures; the other four schemas are added by R8.16 (external-reference, gap-extract, gap-analysis) and R8.21 (dataset-scan) into this module, never a second codec (CC1)."
  2. Add to R8.2's Load and Notes: "`spend_summary.py` follows REQ-LB-306's producer conventions and joins the REQ-LB-341 `ci-mode: both` step."
  3. Add a deliverable and AC to R8.16 and R8.21: "codec for <schema> added to `records.py` with good/bad fixtures."
  4. Record R8.16 and R8.21 as `contributors` of REQ-LB-305 in `coverage.json` (the field exists and is empty). Add `hh-gap-extract/1` to the shared-decision table, owner R8.16.
- **Disposition:** adapt (the Appendix A owner stays R8.2; contributors are recorded).

### SR-04 — major — the F19 site-data key shape is enforced at R8.17 but consumed first by R8.10, R8.13 and R8.14 (fragmented decision)

- **Location:** REQ-LB-338 (owner R8.17, `362_…:98`); `355_R8.10…`, `358_R8.13…`, `359_R8.14…`.
- **Evidence:** `docs/launch-spec.md:879`: "B2 templates and B3 chart components SHALL read only the F19 site-data keys (value/text/absent objects with `src`)". B2 templates are built in R8.10/R8.11 (seq 355–356) and B3 components in R8.13/R8.14 (358–359), all before R8.17 (362). None of those four contracts cites F19 or REQ-LB-338 (grep over the three named contracts: no hit). Only R8.9 lists F19 among its named findings.
- **Why it matters:** the earliest consumers would each choose the key shape for sentences and charts, and R8.17's code audit would then find two or three shapes to unify. This is the naming/helper collision Phase 4 exists to prevent.
- **Fix:** make the F19 key shape a shared decision owned by R8.8, the first renderer ticket and owner of the "text-span provenance helpers". Add to R8.8's deliverables: "the F19 site-data value/text/absent object shape with `src` (REQ-LB-338's predicate; R8.17 audits it)". Add a Load/Notes line to R8.10, R8.11, R8.13 and R8.14: "read only F19 site-data keys (R8.8's shape); REQ-LB-338 is audited in R8.17". Add the row to the shared-decision table.
- **Disposition:** accept.

### SR-05 — major — the Q-L69 dating-only commit has no authoring row (orphan seam; implementation hidden in a HUMAN row)

- **Location:** `386_HUMAN-H25__posts-triage.md:43`; `378_R8.28__reproduce-writeup.md:50`; REQ-LC-230 and REQ-LE-107.
- **Evidence:**
  - HUMAN-H25 checklist: "Before the first post: merge the dating-only commit (write-up filename and dateline); L-4 re-run for the write-up and L-9 CI run on it". R8.28 only says the write-up is "dated at GATE-LAUNCH by HUMAN-H25's dating-only commit".
  - The commit renames `docs/results/YYYY-MM-DD-first-results.md`. It must also update every inbound link: the fact sheet, the `x-thread.md` final slot, the results README and the mode map, all named in REQ-LC-230 (`docs/launch-spec.md:1125`) and REQ-LE-107.
  - It also needs a re-run L-4 trace record. No implement-spec row prepares the edit or the record, and the operator, being a HUMAN-row owner, does not author repository edits.
- **Why it matters:** this commit becomes the launch commit of record. Without a prepared, checked recipe, it is either an ad-hoc agent edit at a boundary or a hand edit by the operator, and both are untested.
- **Fix:** add to R8.28 (owner of the alias REQ-LC-230) a deliverable "`scripts/launch/date-writeup.sh <YYYY-MM-DD>` (or an equivalent documented, tested recipe) that renames the write-up, sets the dateline and rewrites every inbound link, with a `--check` asserting that the resulting diff touches only those paths; a self-test". In HUMAN-H25, item 1 reads: "the coordinator prepares the dating-only commit with R8.28's recipe on the operator's instruction; the operator merges it; the L-4 re-run record and the L-9 run id are committed as HUMAN-H25 readout evidence".
- **Disposition:** adapt.

### SR-06 — major — a freeze-period correction has no dispatch route: the guard HOLDs on a pending HUMAN-H25 (orphan seam)

- **Location:** spec §7.2.3 item 8, §7.2.4 and REQ-LH-031 (owner R8.33); `386_HUMAN-H25…`; the guard's routing.
- **Evidence:**
  - Q-L63: "Seven days; correction-only publication allowed". `docs/launch-spec.md:1899` places post-launch inserts "after HUMAN-H25", and `:1892` gives them as "`387a…`". HUMAN-H25's exit includes "the freeze observed to day 7".
  - `supplement_guard.py:1261` routes `HOLD — <kind> <id> pending` at the first pending gate or HUMAN row, so any row after 386 cannot dispatch until HUMAN-H25 lands at day 7.
- **Why it matters:** the only corrections the plan can execute during the freeze are ones that wait for the freeze to end. That narrows a ratified operator decision without saying so. A wrong claim found on day 1 has no route.
- **Fix:** see §3 OQ-3. Recommended text for the R8.33 Notes and the HUMAN-H25 marker: "A correction-only publication during the freeze is a scoped `decompose-spec mode=extend` insert placed `385a…` (after GATE-G45, before HUMAN-H25) with its own correction gate, so the guard routes it while HUMAN-H25 is open. Reader-path fixes that can wait are `387a…`."
- **Disposition:** adapt (operator question OQ-3).

### SR-07 — major — two acceptance legs cite guard/site "inputs legs" that no row builds (orphan seam)

- **Location:** REQ-LH-008 and REQ-LH-009 (owner CAP8.1); `346_R8.1…`, `353_R8.8…`.
- **Evidence:**
  - `docs/launch-spec.md:2035` (REQ-LH-008): acceptance "guard inputs leg from R8.1 on; CAP8.1's `git log` over Round 8 shows no other commit touching the file".
  - `:2036` (REQ-LH-009): "inputs leg from R8.8 on; record paths under `docs/build/reports/`".
  - R8.1 mentions `inputs.json` only as out of scope (`346_…:66`). R8.8 only asserts its own diff leaves `inputs.json` unchanged (`353_…:103`). No contract builds either leg.
- **Why it matters:** RI-03 ("publication only through records after the operator gate") would be enforced only after the fact, by CAP8.1's `git log` read, at the end of the round. The spec's per-boundary enforcement "from R8.1 on" is silently dropped.
- **Fix:**
  - R8.1, add to deliverable 2: "inputs leg: within the active round, a commit outside the R8.23/R8.38 landing rows (or a correction-only insert carrying its gate) that touches `scripts/site/config/inputs.json` is an error; mutation test".
  - R8.8, add: "producer-record leg: committed producer records (REQ-LH-009 list) live under `docs/build/reports/` and are not named in `inputs.json` before their landing commit; mutation test".
  - Alternatively, record a DEFERRALS row naming CAP8.1's `git log` as the compensating control.
- **Disposition:** accept.

### SR-08 — major — the L contracts do not carry their pre-registered overflow seams

- **Location:** `355_R8.10…`, `361_R8.16…`, `365_R8.19…`, `350_R8.5…`, `377_R8.27…` and the other L rows; decomposition record lines 148–166.
- **Evidence:** the seams exist only in the decomposition record ("Each row's seam is pre-registered here; a measured overflow stops at that seam", `…-decomposition.md:148`). `grep -il seam` over the 57 contracts finds only CAP8.1. Each contract's Load list says "do not re-read others". R8.10's size line is the generic one (`355_…:20`).
- **Why it matters:** REQ-LH-032's stop-at-the-next-boundary rule needs the worker to know where the boundary is. A fresh headless worker that never reads the decomposition record will improvise a cut at the moment it is under context pressure, and may sever a shared decision. For example, R8.16's REQ-LB-306 producer conventions and REQ-LB-341 CI step span both halves.
- **Judgment per at-risk row:** none needs a split now. Every seam is clean enough to cut at run time, and a split now would re-own Appendix A ids, a ratified owner table. Record the split point in each contract instead.
  - **R8.10:** (a) D-2 and D-9…D-13, the predicate language, the lattice, `plain_banned`/`class_words`, **and AR-07 with F-05…F-10** (REQ-LB-127 requires the ADR "before the layer ships"; the first half owns the shared decision) — ids LA-004/007/008/009/014/015/017/113/226, LB-023/024/104/107/108/110/111/127/135 (+ LA-012 alias with LB-131 if the external list lands here); (b) `sentences.json` K1–K11, the `sentences` leg, `verbatim88`, `test_sentences.py` and the export.
  - **R8.16:** (a) `hf_reference.py`, its tamper fixtures, **REQ-LB-306's producer conventions** and the `--check-offline` CI entry: LA-101…109, 111, 114, 115, 116, LB-306, 307, 325, LE-013; (b) `gap_extract.py`, `gap_analysis.py`, the remaining REQ-LB-341 entries: LA-201…215, LB-341, 342. This is the first row to split if the early L rows run near the ceiling.
  - **R8.19:** (a) `check-reader-docs.sh` with its self-test and CI step, `docs_banned`, `docs/style.md`, `docs/assets/README.md`; (b) status, results README, evidence cards, getting-started. (b) depends on (a)'s checker being green.
  - **R8.5:** (a) the compat hash, metadata, licences and REQ-LH-041, and the bump/changelog tools; (b) publish-order, publish-metadata, `release.yml`, MAINTAINING and AR-04.
  - **R8.27:** (a) VD-1 and REL-1…REL-4 with the release record; (b) the GH and branch acts. Both halves sit under the one GATE-G44 confirmation.
- **Fix:** append to each L contract's Notes: "Pre-registered overflow seam (decomposition record): (a) … | (b) …; on a measured overflow stop after (a) lands green and request a scoped split; ids by half: …", using the partitions above (fixer verifies the id lists against Appendix A).
- **Disposition:** accept (record the split points; no split now).

### SR-09 — major — R8.22 pins "R1" unconditionally and leaves the DS-1/DS-3 act order open (Q-L68 fidelity)

- **Location:** `369_R8.22__lp1-prep.md:52`; `368_GATE-G42__dataset-acts.md:40-41`; `367_R8.21…:51`.
- **Evidence:**
  - R8.22 deliverable 3: "five draft records … pinning R1 (Q-L43)".
  - Q-L68 (`docs/launch-spec.md:217`): "the LP1 records pin the post-removal revision".
  - DS-1's frozen expected after-state is "tree diff R0→R1 = {`README.md` added}" (`368_…:40`), which holds only if DS-1 runs before any deletion.
  - The spec text (`:792`) orders DS-1 → DS-0b → drafts and inserts DS-3 "before DS-0b" without fixing DS-3's position relative to DS-1.
- **Why it matters:** under a removal ruling, the drafts would pin a revision that still holds the members ruled for removal. That is exactly what Q-L68 rules out. A DS-3 run first would also falsify DS-1's frozen after-state, so the act would refuse.
- **Fix:**
  - R8.21 (which drafts the conditional DS-3 row form) adds to deliverable 3: "act order frozen in the readout: DS-1 → DS-3 (removal ruling only; expected after-state measured from R1) → DS-0b".
  - R8.22 deliverable 3 reads: "pinning the dataset head after the last executed GATE-G42 act — R1 under a deviation ruling, the post-DS-3 revision under a removal ruling (Q-L68), re-pinned per Q-L43".
  - REQ-LH-011's "drafts pin R1" acceptance is then read through Q-L68 and noted in the GATE-G40 readout.
- **Disposition:** accept.

### SR-10 — major — under a GATE-G46 decline the public diagnostic block keeps `pending{operator_spend_gate}` (orphan state)

- **Location:** `391_GATE-G46…` threshold 7; spec §7.2.2 (a decline makes rows 392–397 `unused{dx1_declined}`); R8.17's absent state; CAP8.2.
- **Evidence:** R8.17 renders `pending{operator_spend_gate}` on `/external/` until LP2 (spec §7.1, R8.17 cell). R8.10 builds "pending/declined diagnostic variants" (`docs/launch-spec.md:1621`). Under a decline, R8.37, GATE-G47 and R8.38 are `unused`, so no record or landing ever publishes the declined variant. CAP8.2 routes the ids, but nothing changes the live page.
- **Why it matters:** after a recorded decline, "pending an operator spend gate" is a false public statement. That conflicts with RI-01, honest refusal and REQ-LA-227 (outcomes publish with their verbatim class).
- **Fix:** see OQ-4. Recommended text for the GATE-G46 marker threshold 7 and CAP8.2: "A decline also routes a conditional correction-only publication (scoped insert, own gate) that re-mints `external` and `spend` with the declined variant; until it lands, CAP8.2's routing register lists the stale public state with owner and trigger."
- **Disposition:** adapt (operator question OQ-4).

### SR-11 — minor — R8.1's AC-4 is vacuous after registration: the GATE-G39 HOLD is already gone

- **Location:** `346_R8.1__guard-l.md:82`; spec §7.8; decomposition record verification table lines 198–199.
- **Evidence:** AC-4's pass condition is "Guard route no longer HOLD on GATE-G39". The registration alone moved the route to `HOLD — gate GATE-G40 pending` (decomposition record l.198–199, reproduced here). §7.8's "the HOLD needs the GATE-G39 decision restatement" (`docs/launch-spec.md:2012`) predates registration.
- **Why it matters:** the universal AC requires a test that fails without the change. This one passes without it.
- **Fix:** AC-4 reads: "the restated GATE DECISIONS row is appended (`check-history.sh` additions only) and the guard's decision parser reads GATE-G39 as `PASSED` from it. A fixture with `round: 7` and the row removed routes HOLD on GATE-G39 (fails without the row)."
- **Disposition:** accept.

### SR-12 — minor — the 21 contracts after R8.30 point their spec `rg` at a redirect stub

- **Location:** the Load bullets of rows 381–401 (e.g. `398_CAP8.1__gap-analysis.md:40`); Appendix F F-31 (R8.30 moves `docs/launch-spec.md`).
- **Evidence:** "`rg -n '^\| (REQ-L…) \|' docs/launch-spec.md` plus a bounded `sed -n`". After R8.30 that path is an `hh-redirect/1` stub. The links still forward (REQ-LH-039), but `rg` returns no rows.
- **Fix:** in rows 381–401, the Load bullet reads "… in the launch spec at `docs/program/launch/launch-spec.md` (moved by R8.30; `docs/launch-spec.md` is then a stub that forwards links only)". The contracts are unexecuted, so this is an edit, not an amendment.
- **Disposition:** accept.

### SR-13 — minor — GATE-G45 threshold 2 omits Q-L72's GH-6 exclusion from L-13's waiver

- **Location:** `385_GATE-G45__launch.md:74`.
- **Evidence:** "Waivable only by the operator's verbatim words per item: L-10, L-13, …". The quoted frozen sub-section on the same page carries "GH-6 … excluded from L-13's per-act decline (RV-10, per Q-L72)", but the summary that R8.32 drafts from does not.
- **Fix:** append to threshold 2: "— except GH-6 (secret scanning + push protection), which is evidenced under blocking L-8 and is not waivable under L-13 (Q-L72, REQ-LE-132)".
- **Disposition:** accept.

### SR-14 — minor — a mechanical AC excerpt drops a superseded-by partial disposition (open item 6)

- **Location:** `379_R8.29__launch-kit.md:69` (REQ-LD-011).
- **Evidence:** the excerpt "The build-time warning in the README and getting-started states a measured range and …" cuts off before "the note's 7.5–10.6 min … is an interim data point" and before the disposition "interim numerals superseded-by(REQ-LE-129) (C-26)". The REQ-LA-017 excerpt in R8.10 AC-7 handles its partial disposition correctly.
- **Fix:** append to R8.29 AC-1: "(interim numerals superseded by REQ-LE-129, C-26: no 7.5–10.6 min figure survives)".
- **Disposition:** accept.

### SR-15 — minor — the CI-mode labels mis-predict ADR-0362's classifier for three rows

- **Location:** `377_R8.27…:21` ("docs + external"), `381_R8.31…:21` ("docs"), `401_DOC8.1…:21` ("docs").
- **Evidence:** R8.27 edits root `README.md` ("README 'Download a release'", `377_…:51`). R8.31 and DOC8.1 run `agent-docs` over the AGENTS hierarchy (root and `crates/*/AGENTS.md`). Only `docs/` and `research/` qualify as docs paths (AGENTS.md gotcha 11), so all three run full CI.
- **Fix:** the CI mode reads "full (touches `README.md` / `AGENTS.md` outside `docs/`)" for these three. Add a note that the spec §7.1 label was a prediction.
- **Disposition:** accept.

### SR-16 — minor — the GATE-G44 readout assembly is split between R8.25 and R8.26 without naming who creates the file

- **Location:** `373_R8.25…:25` ("the repository-act drafts the GATE-G44 readout will carry"); `374_R8.26…:51` ("Release act rows … appended to the GATE-G44 readout drafted `Status: PENDING`").
- **Fix:** R8.25 creates `docs/build/readouts/GATE-G44.md` (`Status: PENDING`) with the GH-1…GH-11 and BR-M/BR-U act rows; R8.26 appends REL-1…REL-4. The BR-M TSV is regenerated and its sha256 pinned at presentation, after HUMAN-H22's merges change the branch set.
- **Disposition:** accept.

### SR-17 — minor — no row records HUMAN-H24's evidence into the GATE-G45 readout

- **Location:** `384_HUMAN-H24__pre-launch-acts.md:42` ("committed by the operator or by R8.32's resumed readout").
- **Evidence:** R8.32 has landed before HUMAN-H24 starts (HUMAN-H24 depends on it), so "R8.32's resumed readout" names no executable step. The human-reader record (L-5), the trace rows (L-11) and the courtesy-note send (L-14) must reach the GATE-G45 readout before the signature.
- **Fix:** HUMAN-H24 item 4 and GATE-G45 Disposition read: "The coordinator appends HUMAN-H24's evidence pointers to the GATE-G45 readout in a labelled agent-drafted block (BM-GATE-08) and commits the operator-supplied trace records before presentation."
- **Disposition:** accept.

### SR-18 — minor — post-day-7 launch obligations have no recording row

- **Location:** REQ-LE-144 (owner HUMAN-H25; `docs/launch-spec.md:1594`); REQ-LE-146 (owner R8.33; `:1596`).
- **Evidence:** REQ-LE-144 requires "Days 0–7 (then weekly to day 30)" triage readouts. REQ-LE-146 requires that "at day 14 the operator SHALL decide between a direct Round-9 extend and a `synthesize-spec` pass". HUMAN-H25 exits at day 7 and R8.33 runs at day 7. Days 14, 21 and 28 fall inside the GAP-DX1 block, where no row records them.
- **Fix:** add both to HUMAN-H26's checklist (or to §7.2.4-style out-of-chain operator acts) as "weekly triage readouts to day 30; the day-14 Round-9 route decision recorded verbatim". CAP8.2 verifies their presence or routes them with owner and trigger.
- **Disposition:** accept.

### SR-19 — minor — `@short` variants extend R8.10's schema from R8.12

- **Location:** `357_R8.12__claims-trace.md:51` (REQ-LE-114: "B2's sentence registry SHALL gain registered @short variants"); `355_R8.10…:50`.
- **Evidence:** R8.10's load-time lint (REQ-LB-112) rejects unknown template keys, so R8.12 must change R8.10's schema and lint rather than only adding entries.
- **Fix:** R8.10 Notes: "the `hh-site-sentences/1` schema reserves registered `@short` variants (≤ 230 weighted characters; REQ-LE-114, entries added by R8.12)".
- **Disposition:** accept.

### SR-20 — minor — two existing relocation and coverage tools are not named, which invites a second implementation (CC1)

- **Location:** `351_R8.6__relocation-machinery.md`; `398_CAP8.1…`; `399_CAP8.2…`.
- **Evidence:**
  - `scripts/site/hhsite/publication_relocations.py:1-11` already implements `hh-site-publication-relocations/1`, hash-bound relocation views of publication pins. R8.6 adds `hh-docs-relocation/1` and does not mention the existing scheme.
  - `docs/build/tools/cap6_gap_hunt.py` (records-in, never reads run ledgers, emits `docs/build/reports/round6/COVERAGE_MATRIX.csv`) and `cap5_closure.py` are the Round-5/6 capstone tools. CAP8.1 says only "decide at build time" for the matrix location (`398_…:49`) and does not name them.
  - CAP8.1's Load does not say that marker verify legs (HUMAN-H24 ×6, HUMAN-H25 ×1) are read from readouts (open item 7).
  - REQ-LH-015 (owner HUMAN-H28) is accepted by "CAP8.2 record", a later row.
- **Fix:**
  - R8.6 Notes: "`hh-site-publication-relocations/1` covers publication-pin relocations and stays unchanged. `hh-docs-relocation/1` covers docs file moves, a distinct concern. Reuse its canonical-path and hash helpers where they fit."
  - CAP8.1: "generalise `cap6_gap_hunt.py` (records-in) to the REQ-L register rather than writing a second hunter; the matrix is `docs/build/reports/round8/COVERAGE_MATRIX.csv`; marker verify legs are judged from readouts; HUMAN-H28's REQ-LH-015 is judged on its readout plus CAP8.2's citation."
  - CAP8.2: name `cap5_closure.py` and the CAP6.2 tooling as the precedent to extend.
- **Disposition:** accept.

### SR-21 — minor — R8.1's alias-owner rule lives only in its Notes

- **Location:** `346_R8.1__guard-l.md:125`.
- **Evidence:** "the Round-6 alias rule (alias shares the target's primary owner) must not be imported unchanged". The Round-6 `alias-predicate`/`disposition` legs check "resolve to adopted targets sharing the primary owner" (tools README). Copied unchanged, they would fail 15 ids.
- **Fix:** promote this to an AC: "the Round-8 alias legs read `primary` and `target_primary` separately; a mutation that sets one of the 15 cross-owned aliases' `primary` to its target owner fails; the 15 pass unmodified".
- **Disposition:** accept.

### SR-22 — minor — record hygiene

- **Evidence and fix:**
  1. `347_R8.2…:51` hard-codes `docs/build/reports/2026-11-30-launch-record-corrections.md` and then says "date in the filename from the clock at landing". Use `<D>`, as the spec does at `docs/launch-spec.md:1613`.
  2. The decomposition record's overflow table (l.150–166) has a 4-column header, but each row's seam cell contains a `|`, so the rows render shifted. Use "(a) … · (b) …".
  3. `coverage.json` `revision` (l.5) and the `coverage.md` status line still read "Phase-4 fresh-context split review pending". Update them when the dispositions are applied, before R8.1 pins the register as a frozen source.
  4. AC layer words: the contracts use the spec's D/E/R/P letters with a mapping comment (decomposition record l.96). BM-STATUS-01's words are what the PR must state, so add one sentence to the manifest's `### Round 8 decomposition decisions` making the mapping binding: E → `engineered` or `fixture-verified` as observed; R → `recorded execution` (never `live-executed`); P → `public` or `human-completed`.
- **Disposition:** accept.

### SR-23 — minor — GATE-G40's artifact-identity threshold does not require the registration on the chain base

- **Location:** `345_GATE-G40__bootstrap.md:68` (threshold 1); LEDGER `chainTip: main`, `buildBranchBase: main`.
- **Evidence:** the plan lands through an operator-merged PR (hand-off §1). Threshold 1 checks `main 844f199d` as an ancestor but not that `main` contains rows 345–401. If the gate is presented before that merge, R8.1 forks from a `main` without its own contract.
- **Fix:** threshold 1 adds: "the registration PR is merged, and `chainTip`/`buildBranchBase` resolve to a commit containing manifest rows 345–401 and this review's dispositions". This is coupled to OQ-1.
- **Disposition:** accept.

## 2. The author's open items

| # | item | reviewer's evaluation |
|---|---|---|
| 1 | Alias ownership (15 cross-owned aliases) | **Confirmed.** All 15 are coherent: each alias owner is the row whose surface carries the alias's own hook (e.g. REQ-LC-024 at R8.27 after the crates.io publish; REQ-LC-028 at R8.1; REQ-LC-230 at R8.28). Appendix A verbatim governs. R8.1 must not import the Round-6 shared-owner rule; promote that rule to an AC (SR-21). |
| 2 | `dispatchTarget: headless` vs the subagent-only driver | It is not only an ADR choice: it already changes the dispatch fixture battery's failure causes (SR-01). Recommend OQ-2 (a). |
| 3 | `buildWorktree` | Correctly left unchanged and flagged. Operator question OQ-1; not decided here. |
| 4 | 35 marker-owned ids are readout obligations | **Confirmed, with two notes.** The 29 gate-owned and 6 HUMAN-owned acceptance cells are readout, signature, manifest-order or operator-act evidence. Three cite machinery that other rows build: REQ-LA-225 (the guard refuses dispatch without the gate record; R8.1's paid-body/skeleton legs), REQ-LH-035 (the declaration lint; R8.21's REQ-LB-334) and REQ-LB-318/323 (`check-publication.sh`; R8.9). The markers should cite those rows as the evidence source. No implementation is hidden in a marker except the dating-only commit (SR-05). |
| 5 | Overflow: pre-split now? | **No split now.** Record the split points in the contracts (SR-08). R8.16 is the first candidate if early L rows run hot. |
| 6 | Mechanical AC lines | REQ-LA-017 is handled. REQ-LD-011 drops its superseded interim numerals (SR-14). The build/verify-split excerpts sampled (REQ-LC-028, REQ-LB-333, REQ-LA-216) state "verify leg … owed there, never counted here" correctly. |
| 7 | Verify legs on markers | Add to CAP8.1 explicitly (SR-20). |
| 8 | Guard posture after registration | **Confirmed** against §7.8 by direct run and simulation: two unexplained classes remain; the route is HOLD on GATE-G40; a simulated GATE-G40 `PASSED` gives `DISPATCH — R8.1`. The GATE-G39 restatement AC needs re-anchoring (SR-11). |
| 9 | §7.1 counts vs Appendix A | **Confirmed** by script. Every difference is exactly the unit's REQ-LH ids. |
| 10 | Legacy `nextTicket` warning | Pre-existing stock-validator class (rows 1–106; GATE-G1). Fine to carry. Note it in the GATE-G40 readout's baseline list. |

**Other hunt results with no finding:**

- **Ordering:** there are no cycles or forward `Depends on` links.
- **Q-L11:** launch follows GATE-G43, and the DX1 block follows the freeze.
- **NQ-2:** HUMAN-H22, HUMAN-H23 and HUMAN-H28 sit after R8.26, R8.31 and R8.38.
- **Q-L68:** DS-3 runs in R8.22 before DS-0b (see SR-09 for the open act order).
- **Q-L69 and Q-L73:** the HUMAN-H24 and HUMAN-H25 duties are carried verbatim.
- **Spend:** only GATE-G46 authorizes it. Every row reads $0.
- **Skeleton:** R8.36 carries no Run line, only the permitted sections, and its six verify-leg anchors.
- **Gate fidelity:** all criteria quotes are verbatim, and the F14 criterion and item table are quoted in full in GATE-G45. No gate is pre-answered. The GATE DECISIONS table is untouched, and no pre-authorization row exists.
- **HUMAN markers:** every one carries owner, trigger, exit, withheld claims and "Deferrals so far".
- **Merged-with targets:** literal predicates are retained in the register (`literal_row`, `source_sha256`).
- **Over-factoring:** none worth merging. R8.30 + R8.31 is rebutted by Q-L45 ("Late Round 8, own ticket"). R8.23 and R8.38 each sit behind their own gate. R8.18 and R8.28 are small but distinct, and their inputs are gated.

## 3. Operator-only questions (proposed; none is answered here)

| id | question | options | recommendation (not an answer) | finding |
|---|---|---|---|---|
| OQ-1 | Where does orchestrate-build run Round 8, and when is GATE-G40 presented? | (a) keep `buildWorktree` as the shared build worktree; (b) the launch program worktree; (c) a new dedicated worktree created by orchestrate-build SETUP from `main` after the registration PR merges | (c). The shared worktree belongs to the other build agents, and the program worktree sits on the planning branch. R8.16's `gap_extract` and R8.29's clone timing must run on the operator machine, so the worktree must be local, not cloud. Present GATE-G40 only after the registration PR merges (SR-23). | SR-23; open item 3 |
| OQ-2 | Dispatch posture under Q-L7 "Opus 1M, headless" | (a) AR-01 records that Round-8 boundaries dispatch headless (orchestrate-build `drive-build`) with the guard route (`PASS` + `DISPATCH — <id>` before and after) as the authority. `dispatch_driver.py` stays the Round-5 subagent-route proof, and its fixture era pins `dispatchTarget: subagent`. (b) R8.1 adds a headless leg to the driver (new code in an M row). (c) Register `dispatchTarget: subagent` (contradicts Q-L7). | (a) | SR-01; open item 2 |
| OQ-3 | How is Q-L63's "correction-only publication allowed" executed during the freeze, given that the guard holds on a pending HUMAN-H25? | (a) freeze-period corrections are scoped inserts `385a…` (after GATE-G45, before HUMAN-H25), each with its own correction gate; (b) R8.1 teaches the guard to route an insert past a pending HUMAN row when it carries a D-row citing that row (BM-TICKET-05 semantics); (c) corrections wait to day 7, which narrows Q-L63 and needs the operator's words | (a): no guard change, and the existing grammar suffices | SR-06 |
| OQ-4 | If GATE-G46 records a decline, what does the public `/external/` diagnostic block say? | (a) a conditional correction-only publication insert (own gate) re-mints `external`/`spend` with the declined variant; (b) leave `pending{operator_spend_gate}` and have CAP8.2 route the stale state with owner and trigger; (c) a docs-only note (status page, DOC8.1) without a site change | (a): the site must not keep saying "pending" after a recorded decline | SR-10 |

## 4. Counts and verdict

- **Findings:** 23 — **0 blocker**, **10 major** (SR-01…SR-10), **13 minor** (SR-11…SR-23).
- **Recommended dispositions:** accept 19 (SR-01, 02, 04, 07, 08 — split points recorded, no split now — 09, 11–23) · adapt 4 (SR-03, 05, 06, 10) · rebut 0 · defer 0.
- **Operator questions:** 4 (OQ-1…OQ-4).
- **Verdict: revise.** Coverage, gate/HUMAN fidelity, ordering and the R8.1 bootstrap route are sound, and the partition needs no split. The 10 majors are concrete and textual: two orphan readouts or commits, three fragmented decisions with an inverted owner order, two unbuilt enforcement legs, missing in-contract seams, the DS-1/DS-3 pin, and the decline-path public state. They should be dispositioned, and OQ-1…OQ-4 put to the operator, before GATE-G40 is presented.

## 5. Limitations

- **Contract reading:** contracts were read in full for R8.1, R8.10, R8.16, R8.22, R8.32, CAP8.1, GATE-G40, GATE-G45, GATE-G46, HUMAN-H24, HUMAN-H25 and R8.36. Scope and out-of-scope sections were read for R8.2, R8.5, R8.19, R8.25–R8.27, R8.30, R8.33, CAP8.2 and DOC8.1. All 57 were checked structurally by script. Other contracts' per-id AC lines were checked only mechanically (anchor, hook, kind and layer).
- **Spec reading:** §0, §1, §7 and Appendices A and F were read in full. Other sections were read row by row where a finding needed it. The source notes (normative by reference) were not read, so a fragmented decision visible only in a note's design detail would be missed.
- **Size estimates** are judgment. No contract was trial-implemented, and the line counts behind SR-08 are not measurements.
- **Fixture and guard runs** were read-only. Mutations ran in mktemp sandboxes and scratch copies under `/tmp/hh-O4r/`, using a modified runner that continues past patch aborts. The working tree was unchanged afterwards (`git status`: the same 2 modified and 60 untracked paths plus this file). The stock-validator run used the local agent-skills checkout and is not a CI result.
- **Not checked:** the external build-memory validator and `check-history.sh` were not re-run on the plan (the author's record reports 0 violations). PR CI state, GitHub, HF and crates.io were not read.
