# GATE-G41 — Identity mock review (REQ-XF-101) · readout
Status: PASSED

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim)

From the marker [`docs/tickets/364_GATE-G41__mock-review.md`](../../tickets/364_GATE-G41__mock-review.md), quoting Spec [§7.3.1](../../launch-spec.md#s7-3) gate row (verbatim):

> | **GATE-G41** (identity mock review, Q-L34) | REQ-XF-101 review of the refreshed identity, separate from publication | B3 REQ-LB-242 verbatim: "The refreshed identity SHALL pass the operator's REQ-XF-101 mock-review gate on the specimen page and review shots before publication"; the R8.18 review record: criteria A1–A12 on every shot and the HF rubric "every dimension ≥ HF baseline; = 2 on phone layout, typed absences, receipts, weight, accessibility" (REQ-LB-247); widths 390/768/1440 × light/dark × collapsed/expanded; the decided defaults it shows (Q-L33 disclosure collapsed; Q-L35 HF markers on home card 1 once pinned; Q-L39 numberless OG image; Q-L41 flip-share axis 0–50 % labelled a diagnostic) | verbatim approve or redirect; none | R8.19 onward (in the linear chain); R8.22 in the DAG |

REQ-LB-242 (verbatim): "The refreshed identity SHALL pass the operator's REQ-XF-101 mock-review gate on the specimen page and review shots before publication. That gate is GATE-G41, one review after the component work, separate from the publication gate. (per Q-L34)"

Pre-registered thresholds: items 1–5 of the marker, each decided separately; none is pre-answered.

## Evidence (per item: source, `date -u` of the read, layer reached)

All reads by the coordinator in `~/MetaHarness-harnessharness-r8` at `f1cc4637` (chain tip `claude/harnessharness-r8.18`; tree equal to the merged PR #453 plus the close-confirmation ledger commit), between 2026-12-03T14:59:50Z and 2026-12-03T15:04:11Z.

### Item 1 — REQ-LB-242: the specimen page and the review shots

- **Specimen page** — `/how-to-read/`, internal profile only (DF-R8.15-3; the public build holds no specimen content). Coordinator shots made with `scripts/site/review/shoot.py shoot --profile internal --page how-to-read/index.html` at 2026-12-03T15:02:52Z on `f1cc4637`: 12 shots (390/768/1440 × light/dark × collapsed/expanded) and 2 reflow probes, 0 with findings. Not committed; kept at `~/hh-launch/g41-shots/` (12 PNGs + run.json). The coordinator opened the 1440 light collapsed shot: the "specimen — fixture-labelled values, not a result" figure (arms SA, SB, SX and SZ with `not_computed`), its legend and data table, the eight numbered callouts, the typed-absence table (14 tokens), the reading guide, scope and caveats, the stamps legend (8 stamps) and the calibration block. Layer: engineered (deterministic probe) + coordinator read.
- **Review shots** — the four PNGs committed with the record, each hash-equal to its shot in the record (coordinator recompute):
  - [`public / @390 light collapsed`](../reports/site-review/2026-12-03-public-390-light-collapsed.png)
  - [`public / @1440 dark collapsed`](../reports/site-review/2026-12-03-public-1440-dark-collapsed.png)
  - [`overlay /phase-2/fp/noise/ @1440 dark collapsed`](../reports/site-review/2026-12-03-overlay-phase-2-fp-noise-1440-dark-collapsed.png) (internal-only preview, banner shown)
  - [`overlay /spend/ @390 dark collapsed`](../reports/site-review/2026-12-03-overlay-spend-390-dark-collapsed.png) (internal-only preview, banner shown)
- **The whole site** can be viewed locally: `python3 scripts/site/build.py --out /tmp/hh-site` (internal; add `--profile public` for public, or `--inputs-overlay scripts/site/fixtures/overlay-lp1.json` for the post-LP1 preview), then `python3 -m http.server -b 127.0.0.1 -d /tmp/hh-site 8000`. The live public site is at https://stevevitali.github.io/HarnessHarness/ (deployed from 76fd3a56).

### Item 2 — the R8.18 review record (REQ-LB-247)

- [`docs/build/reports/site-review/2026-12-03-review.json`](../reports/site-review/2026-12-03-review.json) — `hh-site-review/1`, verdict `green`, shots of `b588b8ae`, recorded 2026-12-03T12:02:57Z, Chrome/158.0.8127.91; sidecar sha256 `6070f3ccef7c…` OK (coordinator `shasum -c`). Layer: engineered.
- Coordinator recount from the record: 1,716 shots with an empty `fail` map; 286 reflow probes at 320 px, none failing; A7 minimum 12.4 px (at 390), A5 minimum contrast 5.06:1; 1,092 legend keys on 228 shots.
- Criteria: A1 no horizontal page overflow · A2 no clipped text box · A3 no escaped markup · A4 no duplicate cards/headings · A5 text contrast ≥ 4.5:1 · A6 every chart has a text alternative · A7 chart type legible · A8 one render visible · A9 page weight · A10 no CSP violation · A11 disclosure states · A12 absent states designed · L breakpoints and the ≤ 600 px nav row.
- Rubric (scorer: agent, from the PNGs and probe numbers; "the operator judges at GATE-G41"), as HF baseline → HH score:
  - First screen answers "what did it find" 2 → 2 · Uncertainty on every estimate 2 → 2 · Separation/tie semantics 1 → 2 · Per-task drill-down 2 → 2 ("2 once pinned"; public shows the typed absence until GATE-G43) · Reliability view 2 → 2 · Noise view 2 → 2 · Cost view 2 → 2 · Method transparency 2 → 2 · Visual polish 2 → 2 ("judged at the mock gate")
  - The five that must be 2: Phone layout 0 → 2 · Typed absences and negative results at equal prominence 1 → 2 · Receipts per figure 0 → 2 · Weight and no-JS readability 1 → 2 · Accessibility 0 → 2
- The record's overlay tree line reads `FAIL [hygiene] … preview marker 'INTERNAL PREVIEW'`: every internal preview carries that marker by design; A9 reads the budgets leg, which is green.

### Item 3 — coverage

- Widths 390/768/1440 × light/dark × collapsed/expanded (`#open=all`) on every page: public 804 shots (67 pages × 12), internal 108 and overlay 804 (internal and overlay pages are shot only where their bytes differ from the profile before). 572 shots at 390, 858 expanded. Browser window never below 500 px (iframe harness). Layer: engineered.

### Item 4 — the decided defaults it shows

- **Q-L33 disclosure collapsed** — coordinator builds of `f1cc4637`: 0 `<details open>` by default across 67 pages in each profile (114 public, 123 internal, 129 overlay disclosures). Layer: engineered.
- **Q-L35 HF markers on home card 1 once pinned** — not yet pinned: the public home card 1 renders the HH points and intervals with "External reference not yet available (awaits hh-external-reference/1)", gate GATE-G43; no `m-ext-pt`/`m-ext-int` marks. The markers arrive with the external unit (DF-R8.15-2). Layer: engineered (pre-pin state).
- **Q-L39 numberless OG image** — `assets/og.png` 1200×630, opened by the coordinator: the mark, "HarnessHarness", "Swap the harness. Keep the model. Keep the receipts." and the site URL; no numerals. Layer: coordinator read.
- **Q-L41 flip-share axis 0–50 % labelled a diagnostic** — overlay `/phase-2/fp/noise/`: the subtitle reads "flip share, a diagnostic on a fixed scale up to one half"; the axis ends at a highlighted 50 % tick; the label "descriptive flip diagnostics — ignores task clustering". Layer: engineered.

### Item 5 — decision form

- Verbatim approve or redirect; a redirect returns to a scoped `decompose-spec mode=extend` before R8.19. Credentials: none. Spend: none.

### DEFERRALS rule (marker § DEFERRALS rule)

- `bash scripts/deferrals-open.sh` at 2026-12-03T15:04:11Z: 13 OPEN rows. Scoped to this gate or overdue against it:
  - **DF-R8.15-3** — owner GATE-G41: "the operator rules how, or whether, the public page shows a specimen". REQ-LB-238 asks for the fixture-labelled specimen on `/how-to-read/`; REQ-XF-142 makes the public profile refuse fixture-labelled values. Needs a ruling here.
  - **DF-R8.15-2** — owner "R8.17 (manifest 362) adding chart (a)'s external sub-rows from the pinned record". R8.17 has landed, but the row's exit needs the external unit live, which is unpublished until GATE-G43. The row has no dated note. It needs a re-owner note pointing at the row that publishes the external unit.
  - **DF-R8.10-4** — owner R8.12. R8.12's run (Finding F-5) records the verification as done (the `quote` and `drift` legs) and the flip held only because the stock history check refused DF-row status changes. Later rows (R8.15, R8.17, R8.18) have flipped DF rows with the same known finding, so the flip can be recorded.
  - The others are owned by later rows or standing watches: DF-R8.5-1 (watch), DF-R8.8-2 (any hh-runner test row), DF-R8.9-1, DF-R8.10-1, DF-R8.10-2 (R8.23), DF-R8.10-3 (R8.35), DF-R8.11-1 (R8.20), DF-R8.12-1 (surface rows before R8.32), DF-R8.16-1 (a later gap-record version after a pin), DF-R8.17-1 (operator-assigned row before GATE-G43).

### R8.18 content residuals (operator ruling 2026-12-03: "Judge at GATE-G41 (Recommended)")

- Dense record text at the top of phase pages at 390 px.
- The home P1 card lists full slot ids at 1440 px, so it runs much longer than its neighbours.
- Per-task grid rows are tall at 390 px.
- The noise table's mini-swe-agent rerun row leaves its rerun-floor and rerun-interval cells empty rather than typed.

<!-- agent-drafted:begin sha256=a997a884257cc7b57ac9f042c96c0dc59002265cfe6e19f775cb998109f97581 -->
**Agent-drafted summary (not a decision).** R8.18 landed the screenshot review tool and review run 1 (PR #453, merged as 76fd3a56; main CI and the pages deploy green). Its record covers every page of the public, internal and overlay builds at 390/768/1440 × light/dark × collapsed/expanded: 1,716 shots and 286 reflow probes, none with an A1–A12 or L finding. The 14-dimension rubric scores 2 everywhere, at or above every HF baseline, but the scorer is the agent; REQ-LB-242 makes the judgement yours. Of the four decided defaults, three show as decided: disclosures collapsed (0 of 114/123/129 open by default), the numberless OG image (viewed), and the flip-share axis to 50 % labelled a diagnostic. The fourth, Q-L35, shows its pre-pin state: home card 1 says the external reference is not yet available, because the external unit is unpublished until GATE-G43. The specimen page is /how-to-read/ in the internal profile only (DF-R8.15-3). The public page carries the absence table, reading guide and stamps legend without the figure, and this gate must rule how or whether the public page shows a specimen. The coordinator's 12 fresh specimen shots have no finding. The four content residuals R8.18 read in its PNGs are yours to accept or redirect. Approving authorizes nothing beyond unblocking R8.19 onward; dispatch of R8.19 needs its own authorization.
<!-- agent-drafted:end -->

## Decisions requested (each separate)

1. REQ-LB-242: the refreshed identity on the specimen page and the review shots — approve or redirect.
2. DF-R8.15-3: how, or whether, the public `/how-to-read/` shows a specimen.
3. The four R8.18 content residuals — accept as-is, or redirect to a fix row.
4. Deferral bookkeeping: DF-R8.15-2's owner and DF-R8.10-4's held flip.

## Signature   <!-- appended at signing; nothing above is edited or deleted -->

Operator decision (verbatim, received 2026-12-03T17:27:22Z via the Claude Code orchestrator session's structured-question dialog): "Approve (Recommended)" — REQ-LB-242 passes: GATE-G41 PASSED, R8.19 onward unblocked; dispatching R8.19 still needs its own authorization.
Same dialog, items 2–4: DF-R8.15-3 "Real published figure (Recommended)"; residuals "One deferral, fix before G43 (Recommended)"; deferral bookkeeping "Do both (Recommended)".
GATE DECISIONS row: 2026-12-03T17:27:22Z · GATE-G41
Operator confirmation of agent-drafted text: none given separately; the decision approves on the evidence as presented. The agent-drafted block (sha256:a997a884257c) is not represented as hash-confirmed.
Signed by: the operator. Recorded by claude-code/claude-opus-5-5/orchestrator, which does not sign.
