# Round 9 scoped insert — R9.7 seam (b): correction sentence, drafts, rehearsal, GATE-G54 readout (2026-12-30)

`decompose-spec mode=extend`, planning only: no product code, harvest read, build, spend or external write. Branch `claude/harnessharness-r9-insert3`, from `a8ff37ad`. Phases 0–3 and 5 are here; Phase 4 is a separate fresh-context review, pending.

## Authorization

LEDGER GATE DECISIONS 2026-12-29T23:52:11Z, three rows, operator verbatim (structured-question dialog):

| Item cell | Words | What this insert does with it |
|---|---|---|
| R9.7 PR #531 merge | "Merge #531 when CI is green (Recommended)" | Nothing; it covers that PR only |
| GATE-G52 item 2 return (DF-R8.10-1) | "Stay PARTIAL, deferred past Round 9 (Recommended)" | Records the deferral: amendments lines 26–27, a DEFERRALS note, notes on 411, 418, 419 and 425 |
| R9.7 seam (b) split | "Yes, a scoped insert for a new row (Recommended)" | Adds rows 411a and 411b before GATE-G54, with contract 411's scope and limits |

Earlier rulings stand: GATE-G51 item 5(b); GATE-G52 items 3 and 5; GATE DECISIONS 2026-12-28T16:04:12Z and 16:10:50Z; 2026-12-29T14:03:06Z, 15:30:02Z and 16:13:09Z.

## Phase 0 — ground truth at `a8ff37ad`

- R9.7 landed deliverables 0–2 (PR #531). It stopped at about 355K tokens, above its 200K hard stop.
- Guard: PASS, `HOLD — gate GATE-G54 pending — RETURN PASS`. Its embedded validator run: 0 violations, 75 warnings.
- The hand-off folder `~/hh-launch/drafts/R9.7b-handoff/` (operator-local, uncommitted, unchanged by this insert) holds a finished draft of deliverable 3 and an unminted mint plan.

## Partition

| Row | Carries | Size | Seam |
|---|---|---|---|
| 411a R9.17 | Deliverable 3: site code, tests, ADR | S; about 350 source/test lines; 120–170K tokens | (a) merge and outcome-check test; (b) page and leak tests, placement, ADR |
| 411b R9.18 | Deliverables 4–7: binding, plan, drafts, trees, scan, rehearsal, readout | M; 200–400 source/test lines; 180–260K tokens | (a) binding, plan, drafts, readout skeleton; (b) trees, scan, rehearsal, readout |

**Why two rows.** One row is estimated at 250–370K tokens against a working set of about 350K. R9.7's own estimate (250–330K) was exceeded with half its work left. The rehearsal is the uncertain part: LP2's first run failed 9 of 30 steps and needed a row of its own (R8.37a). The coupling at the split is weak: R9.18 needs R9.17's committed sentence, overlay and ADR, and nothing from its working state. The cost is a second public-surface PR, so a second merge question for the operator.

**Why not three.** The drafts, trees, rehearsal and readout form one loop: the rehearsal checks the drafts against the readout's table, and its result goes back into the readout.

## Probe (scratch copy, removed; no build, nothing written to the repository)

1. **The hand-off patch is stale.** It applies at `965be4b7`, not at HEAD. It repeats the landed seam (a), would delete two registry checks that `6da85853` added to `[r97]`, and edits generated files and `BACKLOG.csv`. R9.17 merges it by hunk.
2. **The uncaught mutation.** With `unitdata.correction`'s outcome check switched off, `render_template` still refuses the input through the template's `when`. The behaviour is guarded twice and only the message changes. R9.17 tests the message, and mutates each guard.
3. **An allowlist gap.** The draft allowlists the addendum's schema but not the correction's, whose `/pins/harvest/archive` is a home-relative path. R9.17 adds it.
4. **Mint refusals, in order:** the plan is not in `packets.LANDING_PLANS`; GATE-G54 is not in `publication.PHASE_GATES`; the readout file is absent. With stubs for all three, `external` and `phase-2` mint.
5. **`labels` check: done.** The draft plan's `labels`, `dataset`, `retire` and `schema` equal LP2's. R9.18 makes this a test.
6. **Dropped pins.** The draft plan omits the superseded heads' own unit pins and review blocks. R9.18 carries them or says why not.
7. **The rehearsal refuses before the gate.** With a `PENDING` readout: `readout docs/build/readouts/GATE-G54.md Status PENDING, not PASSED`. Marker 418 item 3 needs its result before the gate, so R9.18 adds a labelled pre-gate mode.
8. **Tests.** The patched `test_sentences.py` passed. Of the other site tests, 18 passed and seven failed in the partial scratch copy: six for files the copy lacked, and `test_extpages.py` on a golden difference whose cause was not established. `test_extpages.py` passes in the real worktree.

## The four open items

| Item | Where | How |
|---|---|---|
| Regression test for the outcome check | R9.17 deliverable 3, AC-4 | Asserts the refusal's own message; two mutations must fail |
| Mint plan `labels`; `LANDING_PLANS` | R9.18 deliverables 1–2, AC-1, AC-2 | Equality checked here (probe 5) and asserted by a new test leg; the plan is registered after LP2's |
| HUMAN-H20's W4x hash | R9.18 deliverable 6, AC-6 | Disclosed in readout item 1 under the `phase-2` draft, cause stated as not established |
| Post hoc label on both counts | R9.17 rules 1–4, AC-2 and AC-3; R9.18 AC-3 | The frozen class stays the headline and result of record |

**On the W4x hash.** Three values are on record for this analysis:

- `d8d98441e0ee…`, printed on HUMAN-H20's evidence line;
- `d8d9844123fa…`, the committed file and its sidecar;
- `52567ef2…`, HUMAN-H20's Signature basis; the commit that added the file (`3801f5f1`) calls it the pre-elision original.

RC-13 cites the elision as evidence for the difference. That does not fit: the printed value is not the pre-elision hash either. The printed and committed values share their first eight digits, which two unrelated files almost never do, so a copying error is possible. Nothing on record establishes it. The ruling to pin the committed bytes (GATE DECISIONS 2026-12-01T12:23:24Z) does not depend on the cause. RC-13 and HUMAN-H20 are unchanged.

## Shared decisions and coverage

- Amendments lines 26–33: DF-R8.10-1 and REQ-LA-009 deferred (26–27); lines 21, 22 and 25 retracted (28–30); their decisions re-appended to R9.17 (31) and R9.18 (32); the GATE-G54 binding and pre-gate mode owned by R9.18 (33).
- Effective coverage, before → after: ids mapped 13 → 12; DF rows mapped 15 → 14; deferred 15 → 17. The pinned register is unedited. REQ-LA-014 and DF-R8.10-2 stay R9.7's.

## Dated notes

- Contracts 411, 418 (`Depends on` R9.7 → R9.18), 419, 422 and 425.
- DEFERRALS: DF-R8.10-1 (deferral), DF-R8.10-2 and DF-R9.15-1 (owner of the drafts).
- Manifest: rows 411a and 411b, the ownership-table note, the decisions bullet and the Plan extensions line.

## Open questions for the reviewer

1. Is a pre-gate rehearsal that reads GATE-G54 as PASSED inside its scratch clone acceptable, with the label and refusals in R9.18 deliverable 4? The alternative is to rehearse after signature, as LP1 and LP2 did, which leaves marker 418 item 3 without a result at decision time.
2. Is it enough that the smoke1 correction and the Wc limit appear in the `external` publication record and the readout, not on a page? No page shows either frozen result, and site code does not render a record's supersession reason.
3. ADR-0515 is named as a dated read and not pinned in `scan_refs`, because an ADR may still take a note. Contract 411 asks the `external` draft to carry it. Does naming it with its sha256 satisfy that?
4. DF-R8.10-1's lead token stays OPEN, in DF-R8.16-1's form, though the ruling's words are "Stay PARTIAL". The trigger is drafted here, not ruled. Are both right?
5. The note on 425 drops the requirement to name the baseline in full in reader-doc prose. Does the deferral reach that far?
6. RC-13's stated evidence does not explain the W4x hash. Should a dated correction follow? This insert adds none.

## Checks

Results are in the LEDGER PHASE LOG bullet for this insert.

## Change log

- 2026-12-30: written with the insert.

## Phase-4 review dispositions (2026-12-30)

An independent fresh-context review read `a8ff37ad..1784172e` (`~/hh-launch/drafts/insert-r97b-review.md`, operator-local, not committed): 17 findings, accept with fixes. The operator ruled on four points (LEDGER GATE DECISIONS 2026-12-30T01:24:26Z). This section supersedes the earlier text where they differ.

| Id | Severity | Disposition | Where |
|---|---|---|---|
| F-01 | blocker | Applied as ruled, not as proposed: `docs/status.md` is regenerated, the write-up is frozen | 411b deliverable 4, item 4, AC-4a; notes on 418, 419, 425; amendments line 34 |
| F-02 | major | Applied | 411a rule 9, deliverable 4, AC-7a |
| F-03 | major | Applied | 411b deliverable 5, AC-4 |
| F-04 | major | Applied | 411b deliverable 7 item 2, AC-6 |
| F-05 | major | Applied as a question for the operator at the gate | 411b deliverable 7; note on 418 |
| F-06 | major | Applied as ruled, after checking the commits here | RC-15; 411b deliverable 7 |
| F-07 | major | Applied; the claim about the run ledger was confirmed first | 411b Load, deliverable 7, AC-6; dated correction in `docs/build/runs/R9.7.md` |
| F-08 | minor | Applied as a question for the operator at the gate | 411b deliverable 7; note on 418 |
| F-09 | minor | Applied as ruled: both files join the landing | 411b deliverable 4 and item 4; note on 419 |
| F-10 | minor | Applied | Note on 419 |
| F-11 | minor | Applied | 411b deliverables 2 and 7, AC-3, AC-6 |
| F-12 | minor | Applied | 411b deliverable 6, AC-5 |
| F-13 | minor | Applied | 411b AC-8 |
| F-14 | minor | Applied; the estimate rises with the added work | 411b size budget and seam |
| F-15 | minor | Applied | 411a § Operating clauses, Scanning |
| F-16 | minor | Applied as ruled | Dated note on DF-R8.10-1 |
| F-17 | nit | No change: amendments lines 17, 18, 23 and 24 are append-only and the note on 411 redirects their reader; `nextTicket` stays R9.17 as the coordinator directed | — |

**F-01, checked in memory at `62bd43d5`.** The real claims trace was run over the committed text surfaces with patched reads; nothing was written, and the built site and the public tree were not audited.

| State | Findings |
|---|---|
| Before the landing, CL-08 with `@1` and `@2`, frozen rule on | 0 |
| Landed, same register, today's trace | 2: the write-up block drifts, and its `@1` line is "not a registered render" |
| Landed, same register, frozen rule on | 0 |
| Landed, frozen rule on, frozen block edited | 2 |
| Landed, frozen rule on, another write-up block edited | 2 |
| Landed, frozen rule on, `docs/status.md` left at `@1` | 2 |
| Landed, frozen rule on, CL-08 without `@2` | 1: untraced |

So the ruling works, on two conditions the contract now fixes: the trace needs the rule as well as `docblocks`, and it must render `@1` directly for the frozen line. `register.py --check` passes with both ids.

**W4x hash.** The section above says that nothing on record establishes the cause and suggests a copying error. RC-15 replaces it. One detail differs from the review's wording: `3801f5f1` does not descend from `c3cabd95`. Main's history first gets the readout in `3801f5f1`, already printing the new value. The two versions also differ on line 24, whose earlier text is not quoted.

**Sizing.** R9.18 is now estimated at 220–310K tokens and 400–700 source and test lines. It stays one row, with a stop after seam (a) at 200K and one after the first full rehearsal at 280K. The first stop may well be reached, because (a) now holds all the code.

**Open questions 1–6** are answered: 1 yes, with F-03's limits; 2 and part of 5 go to the operator at the gate or are settled by the notes on 425; 3 yes; 4 confirmed by ruling; 6 done as RC-15.

- 2026-12-30: change log — Phase-4 fold-back applied.
