# 48_site-visual-design — Site IA, visual design and chart set
Stream: B
Researched: 2026-11-29 (UTC; inspection, live reference captures and scratch prototypes 21:04Z–21:25Z)
Author: Devin fresh-context subagent (launch program row B3)
Ledger rows covered: B3
Repository baseline: 844f199d (worktree `claude/launch-spec`; working tree carries only the program's untracked `docs/launch-*.md` and accepted notes; no product file read was modified; no scratch worktree was created — prototypes ran in `/tmp/hh-B3/` against copies of `scripts/site/assets/*`)
Confidence overall: medium — high for the constraint analysis, the measured headless-Chrome behaviour, the contrast computations and the prototype feasibility (all executed); medium for the aesthetic choices, which are proposals that must pass the operator's REQ-XF-101 mock-review gate

## Scope and method

I read the founding brief (§2.2 Q-L1/Q-L2/Q-L3, §3 audit §1.2 S1–S12, W1–W2, §5 claim/don't-claim, §6 guardrails, Appendix A/B), the ledger row B3 and its execution contract, CONVENTIONS, the outline trace, root and `docs/` AGENTS.md, and the four dependency notes in full or in bounded sections: [43](../research/43_results-inventory.md) (A1 claims register, F1–F19, do-not-claim list, REQ-LA-001…018), [44](../research/44_hf-board-reference.md) (A2 F3–F14, recomputation output, REQ-LA-101…116), [46](../research/46_site-anatomy.md) (B1 F1–F26, root causes, REQ-LB-001…026) and [47](47_plain-language-layer.md) (B2 F1–F16, REQ-LB-101…138). I re-read [29](../research/29_reference-sites.md) (headings, F1–F13 claims) and [39](39_results-site.md) (design overview, tokens, chart grammar, F1–F15 headings), and A3's in-progress [45](45_gap-diagnosis-design.md) F10–F11 (gap record shape) because the External-reference page renders it.

Repository sources read at 844f199d: `scripts/site/assets/tokens.css`, `site.css`, `glyphs.svg`; `scripts/site/hhsite/components.py` (full), `pages.py` (:1–140: `THEME_INIT`, `CSP`, `NAV`, `URL_MAP`, `shell`), `raster.py` (full), `contrast.py`; `scripts/site/config/{harnesses,origins}.json`; `scripts/claims-lexicon.json`; `scripts/check-site.sh` (ProvParse :160–180, a11y-static :843–916, budgets :973–1000); `docs/experiments-spec.md` REQ-XF-101…116, -021, -131, -133, -137, -138 rows (:1772–1913); site-data `tfp.json` key tree; packets P2-FP, P4-C completion (`estimand`, `claims`), the exploration record `2026-11-24-fp-p4x-exploration.json` (levels), and `optimism` strings in the P4-C prereg / selection-rule records.

External reads (read-only, free): the HF board Space app and Artificial Analysis' coding-agents page, captured with headless Chrome; the brief's evidence screenshots `~/hh-launch/evidence/{hh-home,hh-p2,hh-p3,hh-p4,hf-board}.png` were viewed.

Scratch execution (all under `/tmp/hh-B3/`, not retained in the repository): `proto/gen.py` renders three prototype pages (home, phase 2, phase 4) in both themes from committed packet values with the proposed chart components; `harness.sh` screenshots any width through an iframe; `proto/probe.html` is a same-origin DOM probe that measures overflow, escaped markup, duplicate headings, untitled SVGs, text contrast and SVG text size. No spend, no external writes, no git commands beyond `git status`/`git log`.

---

## Findings

### F1 — Visual audit: what the HF board does that HH must match, where HH can exceed it, and what the deployed HH site shows today
Claim: The HF board's quality comes from eight dense, consistently framed bands each answering one question with uncertainty visible, plus long method prose; it still ranks, highlights "best" cells and overflows at phone width. The deployed HH site shows none of its results visually: phase 1 tiles on home, an absent block on `/phase-2/`, and a label wall plus raw tables on `/phase-4/`.
Status: VERIFIED (observation of captured pages)
Evidence kind: recorded execution (screenshots) + source inspection
Evidence:
- HF (`hf-board.png`, 1440×3000, v0.1.12; live capture `https://joelniklaus-harness-leaderboard.hf.space/` at 1440×9000 and 390 wide, 2026-11-29T21:07:22Z): top tab bar (Results · Reliability · Method · FAQ, sub-tabs Overall · Performance · Cost · Pareto · Ranks · Leaderboard), a hero with a one-line question and a one-line method promise ("Same model and weights. Same reasoning effort, three attempts with confidence intervals, every trajectory public."), three side-by-side bar panels (Overall, Performance with tie brackets "=2 … tied", Cost), a Pareto chart with "↖ better", range brackets ("2.4× cost range", "12-point range"), a ranks-by-model heatmap with a plain lead sentence ("OpenCode is the only harness tied for first on every model."), the leaderboard table with in-cell CI bars and "PARETO" chips, a **reliability dumbbell** (solved on all 3 → solved on ≥ 1, with an average-attempt tick — not a bar from zero), a **Harness vs noise** panel (rerun vs swap flip bars, "harness adds +3.3"), then ~3,000 words of method prose.
- HF at 390 px (live, 21:07Z): the title, the panels and the Pareto chart are cut off at the right edge — the page overflows horizontally on a phone.
- Artificial Analysis (`https://artificialanalysis.ai/agents/coding-agents`, 21:07:54Z): light editorial layout, serif display, three headline bar panels with vendor colours and logos, a cost-vs-index scatter with a "most attractive quadrant" and dotted Pareto line, an explainer link under each chart, no uncertainty marks.
- HH deployed (`hh-home.png`, `hh-p2.png`, `hh-p4.png`, dark, 1440): home = hero + "Channels" (four status cards) + six "Readings" tiles (all phase 1; the `inconclusive_with_receipt` numeral overflows into the receipt column; two "Confound" tiles look duplicated) + "What we don't claim" + calibration block with `unavailable{no .git}`; `/phase-2/` = "Not yet available · awaits schema comparative-quote/1 · gate FP-S" with an empty skeleton; `/phase-4/` = 13 banner lines, prose dumps, JSON pointers, `all_planned_bound`, `(1000000 ppm)` and tables, and no figure. These match B1 F10/F13/F14/F15/F18.
Retrieved: 2026-11-29T21:05Z (evidence PNGs viewed), 21:07:22Z (HF live), 21:07:54Z (AA live)
Implication for the spec: Adopt HF's *band discipline* (one question per framed band, plain lead sentence, uncertainty on every estimate, dumbbell reliability, noise panel, method transparency, per-task drill-down) and exceed it on three axes HF does not cover: receipts per figure, typed absences and negative results at equal prominence, and phone layout without overflow. Do not adopt HF's ranks, "PARETO"/best-cell highlights, vendor logos, mascot, yellow accent or rounded display face (REQ-XF-107, REQ-XF-110), nor AA's vendor colours and serif.
Outline delta: CONFIRMS OL-05 (presentation, not evidence, is the gap); EXTENDS OL-02.
Limitations: HF's interactive states (hover cards, chip toggles) were not exercised; AA was captured once at 1440 only.

### F2 — Headless Chrome does not lay out below 500 CSS px; phone-width review needs an iframe harness, which also enables a scripted DOM probe
Claim: `--window-size=390,…` produces a 500-CSS-px layout viewport (screenshots are cropped, not re-laid-out), so any 390 px review taken that way is invalid; rendering the page inside a 390-px iframe gives a true 390 layout, and a same-origin harness page can measure the framed document.
Status: VERIFIED
Evidence kind: recorded execution
Evidence: Chrome (`/Applications/Google Chrome.app`, `--headless=new`) with `--window-size=390,300 --dump-dom` on a page printing `innerWidth` → `innerWidth=500 dw=500` (2026-11-29T21:13Z). The first prototype pass at "390" showed text clipped at the right edge for this reason; the iframe harness (`/tmp/hh-B3/harness.sh <url> <w> <h> <png>`: writes a page with `<iframe width=w>`, screenshots at max(w, 500), crops to w with `ffmpeg`) rendered true 390-px layouts of all six prototype pages. The probe (`proto/probe.html?w=<w>&u=<path>`, served by `python3 -m http.server` for same-origin access, read back with `--dump-dom`) returned, per page and width, `page_overflow`, `box_overflow`, `escaped` (count of `<span|b|svg|a|code` in rendered text), `dup_headings`, `svg_no_title`, `low_contrast` (computed WCAG ratio per text element against its nearest opaque ancestor background) and `svg_text_min_px`. Example output: home-light 390 → `{"page_overflow":null,"box_overflow":[],"escaped":0,"dup_headings":[],"svg_no_title":0,"low_contrast_n":0,"svg_text_min_px":11}`; p2-dark 390 → `svg_no_title: 2` (two legend icons lacked `aria-hidden` — a real defect the probe caught); p4-light 1440 → `box_overflow` 7 × `LI` (the pipeline's decorative `::after` connectors, a false positive to whitelist); compact charts at 390 → `svg_text_min_px: 10` (glyph boxes ≈ 8.5 px type — too small, see F7).
Retrieved: 2026-11-29T21:13Z (viewport test), 21:18Z (probe runs)
Implication for the spec: The review protocol (F19) must use the iframe harness (or DevTools `Emulation.setDeviceMetricsOverride`) for every width below 500 px and must run the probe for its objective criteria; screenshot reading by an agent covers the subjective rubric only.
Outline delta: EXTENDS OL-22 (deployed-site review method), OL-05.
Limitations: One Chrome build on macOS; the minimum may differ by platform. The probe's contrast walk ignores background images and gradients (the hero graph-paper is decorative and was checked separately by token computation, F17).

### F3 — Feasibility: the full chart set renders from committed packet values in stdlib Python with integer geometry, CSP-clean, byte-stable and far inside the budgets
Claim: A scratch generator using only stdlib (`html`, `decimal`) rendered nine chart types from committed packet values with no inline `style`, no script, deterministic bytes across runs, and a phase-2 page of 6.7 KB gzip with ten SVGs.
Status: VERIFIED (scratch prototype; not a proposed implementation)
Evidence kind: recorded execution
Evidence: `/tmp/hh-B3/proto/gen.py` (≈ 430 lines) with the real tokens and `site.css` copied from 844f199d plus a 8.4 KB prototype stylesheet. Values transcribed from P2-FP (`/harnesses/*/theta/{ppm,interval}`, `/pass_at/{all,any}_ppm`, `/flips/{rerun,swap_vs,harness_excess}`), the P4-C completion (`/estimand/arms/*/theta_ppm`, `/estimand/contrast/members/0/{delta_ppm,fm_interval}`, `/claims/cost/rows/*/per_executed_slot_micros`, `/claims/exploratory_estimates/members/0/delta_ppm`), the 11-26 bound (A1 F11), the exploration record `/levels/*/{level_id,delta_ppm,bootstrap_interval_ppm}`, A1 F4's per-task table and A2's v0.1.12 matched-task output. Pages: `home-{light,dark}.html`, `p2-…`, `p4-…`, each with `<meta http-equiv="Content-Security-Policy" content="default-src 'self'; style-src 'self'; img-src 'self'; script-src 'none'">` — all charts rendered under it (class-only styling). Sizes (gzip, mtime 0): home 3,214 B (4 SVGs), phase 2 6,708 B (10 SVGs incl. wide+compact pairs; SVG share 5,325 B gz), phase 4 4,442 B; prototype CSS 2,191 B gz on top of the existing 5.8 KB gz. Two consecutive runs gave identical md5 for `p2-light.html` (`383ef28a…`). Coordinates are integer tenths of a pixel computed by integer half-up division; log positions use `decimal.Decimal.log10` (software arithmetic, platform-independent) quantized to 0.1 px. Screenshots `proto/d-*.png` (1440) and `proto/m-*.png` (390) in both themes were viewed; the probe (F2) reported zero page overflow, zero escaped markup, zero low-contrast text on all six pages at both widths.
Retrieved: 2026-11-29T21:10Z–21:19Z
Implication for the spec: Thesis T5 holds technically. The budget allows ~10 charts per page (wide+compact pairs) far under 60 KB gz (REQ-XF-138); no dependency, font, script or CSP change is needed for the chart set. The prototype exposed design defects that the spec's rules below prevent (label collisions, tiny compact text, a heading jump, untitled legend icons).
Outline delta: CONFIRMS thesis T5; EXTENDS OL-05, OL-02.
Limitations: The prototype skipped the production envelope (receipt rail, data tables, `data-src` attributes) and the plain-layer machinery; values were transcribed, not read through `packets.load_inputs`; byte-stability was shown on one machine.

### F4 — Page map and information architecture
Claim: The launch site needs the existing §9.2 URL map plus four new paths (`/reference/`, `/how-to-read/`, `/glossary/`, `/404.html`) and two generated files (`sitemap.xml`, `robots.txt` revision), a six-item primary nav, a phase strip, and a real `/phase-2/` overview that leads the phase-2 family.
Status: UNVERIFIED (design proposal; URL facts VERIFIED against `pages.URL_MAP`)
Evidence kind: design proposal + source inspection
Evidence: `pages.URL_MAP` (pages.py:45–80) holds 21 paths; `/phase-2/` has no renderer and falls back to the absent tuple (B1 F10); `NAV` is ten flat links (pages.py:28). B2 F13 needs `/glossary/`; Q-L2 needs the External-reference panel; brief W2-5 asks for "How to read this site".

**Page map** (lead order on every results page: *plain sentence → chart → verbatim statements / caveats → provenance*; see F5):

| Path | Title (h1) | Leads with | Then | Data inputs (site-data / records) | Status at launch |
|---|---|---|---|---|---|
| `/` | Swap the harness. Keep the model. Keep the receipts. | Hero + three findings cards (F6) | "How we work" strip; experiments list (P1–P4 cards with stamps, replacing "Channels"); external-reference teaser; "What we don't claim" | `claims.json`, `tfp.json`, `phase4.json`, `phase1.json`, external record | renders now (finding 1's HF markers wait for the external record) |
| `/phase-1/` · `/tasks/` | Phase 1 — execution-surface replay | `p1.replay@1` sentence | existing interval needle, tasks grid (REQ-XF-131) | `phase1.json` | renders now |
| `/phase-2/` | Phase 2 — three harnesses on one model | K1 headline | chart (a) dot-whisker (+HF markers), three summary cards linking to `fp/` sub-pages (reliability (c), noise (h), per-task (b)), integrity panel, Holm family table | `tfp.json`, external record | **new builder** (B1 REQ-LB-003); HH-only until the external record is pinned |
| `/phase-2/fp/` | Phase 2 — first-pass tranche | K1 detail sentences | leaderboard table (REQ-XF-115 columns, no ranks), observed-leader band (REQ-XF-111), Full record | `tfp.json` | renders from the frozen packet (B1 REQ-LB-001) |
| `/phase-2/fp/frontier/` | Phase 2 — cost | `cmp.detail.cost@1` | chart (e) cost strip; frontier **refused** — "frontier needs ≥ 2 metered entries; 1 of 3 metered (Pi, Claude Code `w4x_unmetered`)" | `tfp.json` | renders now (typed refusal) |
| `/phase-2/fp/noise/` | Phase 2 — harness swap vs rerun noise | reliability sentence | charts (h) and (c) | `tfp.json` | renders now |
| `/phase-2/fp/tasks/` | Phase 2 — per task | — (grid page) | chart (b) | outcome records (new inputs) + external record | **absent until B4 pins** the W4/W4x outcome records (A1 REQ-LA-002) |
| `/phase-2/pilot/`, `/quote/`, `/fp/trial/` | (existing) | — | — | fixtures | internal-only (B1 REQ-LB-001) |
| `/phase-3/` | Phase 3 — does the native port reproduce the harness? | K2 + K3 sentences | chart (j) parity ladder; Full record | `phase3.json` | renders now |
| `/phase-4/` | Phase 4 — does lowering reasoning effort change success? | K5 completion headline + §8.8 verbatim pair | charts (d) shrinkage, (e) paired cost readout; K4 single-arm block (P4-FP); history: 11-26 executed block | `phase4.json` (+ exploration record for the full forest) | renders now in minimal mode (B1 REQ-LB-007, B2 REQ-LB-121) |
| `/reference/` **new** | External reference: the HF board on the same tasks | K8 sentences (external class) | charts (a′) both task sets, (b) excerpt, (k) effort two-source; method-differences matrix (A2 F7); "Why our absolute numbers are lower" with chart (i) gap ledger (A3 F10); diagnostic status (GAP-DX1); pins and attribution | external record (A2 F13), `hh-gap-analysis/1` (A3 F11), diagnostic records | **absent until B4 pins** the records; the page renders its designed absent state, never a fabricated panel |
| `/method/` | Method — how a result gets here | one-paragraph summary | chart (g) pipeline with per-phase instance rows; existing hub sections (prereg freeze vs first outcome, parity status, egress policy, scan coverage, missingness) fed from pinned inputs (B1 REQ-LB-006) | `method.json` + per-phase records | renders now (partly; prereg/scan packets wait for B4) |
| `/spend/` | Spend — what the experiments cost | K7 sentences | chart (f) cumulative spend vs envelope; per-round ledger table | spend rollup (A1 REQ-LA-010) | **absent until the rollup is pinned**; meanwhile per-arm cost already pinned, labelled partial (B1 REQ-LB-012) |
| `/limits/` | Limits — what we don't claim | the do-not-claim list (A1) | `RESULT_LABELS` disclosure | `claims.json` | renders now |
| `/data/` | Data and recompute | recompute command | packet list with sha + publication record per phase; dataset link (once declared, B1 REQ-LB-021); site-data download | `manifest.json` | renders now |
| `/how-to-read/` **new** | How to read this site | "Every number here has a receipt" paragraph | annotated specimen figure (F16 anatomy), typed-absence table, stamps legend, "not confirmed" explainer, external styling key | static copy + `glossary.json` | renders now |
| `/glossary/` **new** | Glossary | — | entries from `scripts/glossary.json` (B2 REQ-LB-123) | glossary | renders now |
| `/about/` | About HarnessHarness | what HH is (one paragraph) | licences, terms record (Q-X26, E1), HF attribution, contact | static | renders now |
| `/changelog/` | Changelog — site versions | — | — | `changelog.json` | renders now |
| `/404.html` **new** | Not found | link home | — | static | renders now (GitHub Pages serves it) |
| `/specimen/` | (internal) | — | — | fixture | internal-only |

**Navigation.**
- Primary nav (header, in this order): `Findings` (`/`) · `Experiments` (`/#experiments`) · `External reference` (`/reference/`) · `Method` · `Spend` · `Data`. The label is "External reference", not "HF board": any visible "HF … board" string triggers leg 7's REQ-XC-014 proximity rule (B1 F7), and a nav label cannot carry the label sentence.
- Phase strip under the header on every phase page: `P1 · P2 · P3 · P4`, each with its disposition stamp (glyph + verbatim text) and `aria-current`.
- Footer: `How to read` · `Glossary` · `Limits` · `Changelog` · `About` · repository link · the calibration block.
- At ≤ 600 px the primary nav becomes one horizontally scrollable row (`overflow-x: auto`, a labelled `<nav>`), never a second wrapped block above the content; no JavaScript menu.

**The `/phase-2/` resolution.** `/phase-2/` gets its own builder (B1 REQ-LB-003). It is the phase overview and the page every link targets; `/phase-2/fp/` stays the detailed tranche page (tables, toggles, Full record). The overview reuses the same site-data and components; it never duplicates the full tables.

Retrieved: 2026-11-29T21:20Z
Implication for the spec: New paths need the REQ-XF-114 dated note (shared with B2's `/glossary/`). `/reference/` needs a publication decision: it renders from records pinned by the phase-2 and phase-4 records (recommended — both phases display the external markers), or by a new `PHASE_GATES` entry (B1 F8). Every absent-until-pinned page renders the existing designed absent state with its awaited schema and gate.
Outline delta: EXTENDS OL-05, OL-09, OL-10 (S11 how-to-read), OL-11 (panel), OL-16 (glossary).
Limitations: The menu was not tested with screen readers; the exact gate for `/reference/` is B4's.

### F5 — One results-page template: header disclosure, plain lead, figure bands, verbatim block, provenance footer
Claim: Every results page can share one template whose order is fixed and checkable, and which satisfies the a11y-static heading rule that the prototype violated.
Status: UNVERIFIED (design proposal); the heading-rule fact VERIFIED
Evidence kind: design proposal + source inspection
Evidence: a11y-static (check-site.sh:890–902) fails a page whose first heading is not `h1` or whose heading levels skip (h1 → h3). The prototype's phase pages put figure `h3`s directly under the `h1` — a violation the leg would catch. B2 F11/F12/F16 fix the disclosure and verbatim placement; REQ-XF-109 fixes the figure envelope.

Template, top to bottom:
1. Header (glyph, wordmark, nav) → phase strip (phase pages) → **Scope & caveats** disclosure (`details.scope`, collapsed, evidence class in the summary; B2 REQ-LB-115).
2. Page head: kicker line (`Phase 4 · held-out confirmation · amended completion, post-hoc · published 2026-11-28 · GATE-G39` — date and gate from the publication record, A1 REQ-LA-006), `h1` question-style title, disposition stamp(s) (REQ-XF-105; never inside the disclosure).
3. `section[data-result]` per result block: the plain headline `p.plain` (one), the §8.8 verbatim pair where applicable, up to three detail sentences.
4. One `h2` per band ("Success rate on the same tasks", "Per task", "Reliability", "Noise", "Cost", "Full record"), each holding one `figure` (`h3` title, subtitle with the metric's direction, chart, receipt rail, "How to read this", data table).
5. History blocks (superseded folds) under an `h2` "History".
6. Calibration block footer.

Width: prose measure ≤ 70ch; figures span the 1200 px shell; the receipt rail sits right of the chart at ≥ 900 px and folds under it below.

Retrieved: 2026-11-29T21:20Z
Implication for the spec: A template leg (or a `test_sitepages` assertion) checks the order headline → verbatim → figures → Full record per result block (B2 REQ-LB-136) and the h1 → h2 → h3 nesting; the prototype's defect becomes a test fixture.
Outline delta: EXTENDS OL-05, OL-12.
Limitations: Long verbatim blocks on narrow screens were only checked on the prototype's single P4-C statement.

### F6 — Home page: hero copy, three findings cards with mini-charts, "how we work", CTAs
Claim: A home page that answers "what is this, what did it find, why trust it" in the first screen can be written entirely in lexicon-clean copy plus registered sentences; two wordings proposed earlier ("every call receipted"; "did not replicate") are unsafe and are replaced.
Status: PARTIALLY VERIFIED (copy scanned against the lexicon in scratch; layout prototyped and screenshotted; wording remains an operator decision under A1 OQ-1 / B2 OQ-1)
Evidence kind: recorded execution (scratch lexicon scan, prototype screenshots) + design proposal
Evidence:
- Scratch scan (2026-11-29T21:17Z) of the candidate strings below against `banned`, `record_banned`, `site_banned` (word-bounded, as check-site.sh:206), B2's proposed `plain_banned` list and the `replicat` prefix: 19/19 strings clean. Two strings ("How our numbers relate to the HF board", "External reference: the HF Harness Leaderboard on the same tasks") trigger leg 7's REQ-XC-014 proximity rule, so each must be followed within 200 characters by "different serving setup" or "external prior" — the design puts the fixed external label directly under each.
- **Unsafe wordings.** The audit's hero "Same model, same tasks, every call receipted" (brief W2-2) overstates the record: Pi's and Claude Code's calls went through the proxy but their usage objects were absent on every call (`w4x_unmetered`, A1 F5), so "every call receipted" is not supportable on the site. A1's allowed form "did not replicate on held-out tasks, as the design warned" (A1 do-not-claim #6) contains `replicat`, which B2's `plain_banned` forbids (B2 F9) — this note uses "did not hold up on held-out tasks, as the design warned" instead.
- Prototype `home-{light,dark}.html` screenshots at 1440 and 390 (`proto/d-home-*.png`, `proto/m-home-*.png`): hero, three cards and the strip fit the first 1,100 px at 1440; at 390 the cards stack in reading order with no overflow (probe F2).

**Hero copy (proposal; lexicon-clean).**
- Eyebrow: "Open-source Rust runtime and experiment lab · not a leaderboard"
- `h1`: "Swap the harness. Keep the model. Keep the receipts."
- Lede: "HarnessHarness treats the agent harness as a typed, swappable experimental variable. We ran three harnesses on one open model, pre-registered a held-out test, and kept every number recomputable from committed records — including the result that did not hold up." (CL-01 basis "recomputable from committed, hash-pinned records"; CL-03; CL-13.)
- CTAs: primary "See the findings" (`#findings`); secondary "External reference: the HF board →" followed in the same line by "different serving setup, 3 attempts, HF's harness versions" (leg 7); tertiary "Try it in 5 minutes ↗" (README quickstart).

**Findings cards.** Card anatomy: kicker (`Finding n · Phase p` + a descriptive tag where applicable), `h3` title (generator copy, lexicon-checked, numerals only as `class="num"` spans), the registered plain sentence (B2 REQ-LB-129: K1 headline / K5 headline / `p4c.cost@1`), the mini-chart, a foot row (`See Phase n →` and the packet short sha as a receipt link). The scope suffix is not repeated per card; the home Scope & caveats disclosure carries it once.

| Card | Title | Sentence (registry id) | Mini-chart | Data |
|---|---|---|---|---|
| 1 | Three harnesses on one model: the test separated none | `cmp.headline.none_separated@1` (identical text, home layout) | three outline intervals with needles on 0–100 %, a hollow ◇ HF marker with dashed whisker beneath each, values column "58 % · 73◇" | P2 `/harnesses/*/theta`, external record cells (high) |
| 2 | An exploration estimate that did not hold up on held-out tasks | `p4c.not_confirmed@1` + `p4c.exploration@1` (home layout) | two-row Δ axis (−20…+20 points): "Exploration +4.5" needle; "Held-out −1 (−7 to +6)" outline interval; arrow between | completion `/claims/exploratory_estimates/members/0/delta_ppm`, `/estimand/contrast/members/0/{delta_ppm,fm_interval}` |
| 3 | Low effort: 40 % less recorded model spend per attempt · *descriptive* | `p4c.cost@1` | two-row log cost axis ($0.02–$0.10): "High effort $0.057", "Low effort $0.034", arrow labelled −40 % (D-9) | completion `/claims/cost/rows/*/per_executed_slot_micros` |

Card 1 shows the HF markers only once the external record is pinned; before that it renders HH-only with the sentence unchanged. The mini-charts are the same components as the page charts in a "mini" render (320-unit viewBox, no axis title, ticks at 0/50/100 or equivalent).

**"How we work" strip** (four steps, an `ol`): `01 · PRE-REGISTER` "Freeze the question — tasks, arms, k and the test are hashed before any outcome exists." · `02 · RUN` "Swap only the harness — same model, same tasks, every model call through the HarnessHarness proxy." · `03 · SEAL` "Fold, then look — outcomes are sealed and folded by the registered analysis, negative results included." · `04 · PUBLISH` "Receipts for every number — each figure links to a hash-pinned record you can recompute." Links to `/method/`.

**Text wireframe — home, 1440 (≈ first 1,100 px):**
```text
┌──────────────────────────────────────────────────────────────────────────────────────┐
│ [▣] HarnessHarness | RESULTS      Findings  Experiments  External reference  Method  │
│                                                                   Spend  Data  [◐]   │
├──────────────────────────────────────────────────────────────────────────────────────┤
│ ▸ Scope & caveats · internal record; not outside-verified · 9 notes                  │
├──────────────────────────────────────────────────────────────────────────────────────┤
│ ░ OPEN-SOURCE RUST RUNTIME AND EXPERIMENT LAB · NOT A LEADERBOARD          (graph-  ░│
│ ░ Swap the harness. Keep the model.                                          paper) ░│
│ ░ Keep the receipts.                                                                ░│
│ ░ HarnessHarness treats the agent harness as a typed, swappable experimental        ░│
│ ░ variable. We ran three harnesses on one open model, pre-registered a held-out…    ░│
│ ░ [See the findings]  [External reference: the HF board →] [Try it in 5 minutes ↗]  ░│
│ ░ different serving setup, 3 attempts, HF's harness versions                        ░│
├──────────────────────────────────────────────────────────────────────────────────────┤
│ What we found so far          glm-5.3-flash via Ollama Cloud · TB 2.1 held-out tasks │
│ ┌─FINDING 1 · PHASE 2──────┐ ┌─FINDING 2 · PHASE 4──────┐ ┌─FINDING 3 · DESCRIPTIVE──┐│
│ │Three harnesses on one    │ │An exploration estimate   │ │Low effort: 40% less      ││
│ │model: the test separated │ │that did not hold up on   │ │recorded model spend per  ││
│ │none                      │ │held-out tasks            │ │attempt                   ││
│ │On 10 held-out tasks …58% │ │Held-out confirmation on  │ │Recorded model spend per  ││
│ │… 60% … 62% …separated    │ │37 tasks … −1 point (95%  │ │attempt was $0.057 … and  ││
│ │neither … (adjusted p = 1)│ │credible −7 to +6) …      │ │$0.034 … 40% less; …      ││
│ │──────────────────────────│ │──────────────────────────│ │──────────────────────────││
│ │MS 58% 73◇ ├─┼─┤   ◇      │ │Exploration +4.5     ┃    │ │High  $0.057         ┃    ││
│ │CC 60% 73◇ ├─┼─┤   ◇      │ │                ↙         │ │                ↙ −40%    ││
│ │PI 62% 87◇ ├─┼─┤      ◇   │ │Held-out −1  ├──┼──┤      │ │Low   $0.034     ┃        ││
│ │   0%     50%      100%   │ │    −20      0     +20    │ │   $0.02    $0.05   $0.10 ││
│ │◇ HF board — external…    │ │                          │ │                          ││
│ │See Phase 2 →  pkt 1b0117 │ │See Phase 4 →  pkt 5eb05b │ │See cost →     pkt 5eb05b ││
│ └──────────────────────────┘ └──────────────────────────┘ └──────────────────────────┘│
│ How we work                                                                Method →  │
│ ┌01 PRE-REGISTER────┬02 RUN──────────────┬03 SEAL─────────────┬04 PUBLISH──────────┐ │
│ │Freeze the question│Swap only the harness│Fold, then look      │Receipts for every # │ │
│ └───────────────────┴─────────────────────┴─────────────────────┴─────────────────────┘ │
│ Experiments  (#experiments)   P1 ■ recorded · P2 ■ executed · P3 ◌ L2 unavailable · P4 … │
│ External reference teaser (one sentence + link; absent state until pinned)            │
│ What we don't claim (3 bullets → /limits/)                                            │
├──────────────────────────────────────────────────────────────────────────────────────┤
│ CALIBRATION BLOCK  experiment id · site version · source commit · packet-set digest … │
└──────────────────────────────────────────────────────────────────────────────────────┘
```
At 390 the same order stacks: hero (h1 at 1.875 rem), one card per row, the strip vertical, nav as a scrolling row.

Retrieved: 2026-11-29T21:17Z (lexicon scan), 21:16Z (screenshots)
Implication for the spec: The home page is a renderer change over existing site-data plus the registered sentences (no pin change), except card 1's HF markers. The hero and card titles live in one generator-copy table that the lexicon, `plain_banned` and leg-7 HF rules scan; "every call receipted" and any "replicat*" form are excluded. The home's three cards replace "Channels" and "Readings" (S6, S11).
Outline delta: EXTENDS OL-05 (S6), OL-21 (launch copy consistency), CORRECTS the brief W2-2 hero wording and A1's "did not replicate" form (via B2's `plain_banned`).
Limitations: Final wording is the operator's (A1 OQ-1, B2 OQ-1/OQ-2). The numerals in the wireframe follow B2 OQ-2 option (a) (whole points); option (b) would change "−1 (−7 to +6)" to "−0.5 (−6.9 to +6.0)".

### F7 — Shared chart grammar: one row-chart kernel, two fixed renders, integer geometry, computable label widths, typographic identity, an "outline register" for external data
Claim: Eight of the ten charts are row charts (label · track · value) and can share one kernel; every chart can be made deterministic, responsive without JavaScript and legible at 390 px by rendering two fixed geometries, computing geometry in integers, setting width-critical labels in the monospace stack, and drawing external data only in an outline register.
Status: PARTIALLY VERIFIED (kernel and two-render approach prototyped, F3; legibility thresholds measured, F2; the rest is design proposal)
Evidence kind: recorded execution + design proposal + source inspection
Evidence: The prototype's compact renders at a 360-unit viewBox scaled to ~310 px gave 8.5–10 px glyph boxes (probe `svg_text_min_px` 10) — too small; wide renders at 720 units gave 12–18 px. Existing components use `"%.1f"` float formatting and `stroke="var(--…)"` presentation attributes (components.py:78–130, :280–420) and the frontier label placer is a pure function of sorted input (B1 F18). The a11y-static leg requires `<title>` or `aria-label` on every non-hidden SVG and a `<table>` and `howto` in every `<figure>` (check-site.sh:850–862). ProvParse records any element carrying `data-src`, SVG `<text>` included (check-site.sh:166–176).

Rules (each becomes a requirement):
1. **Kernel.** `charts.row_chart(rows, axis, marks, render)` draws: a label column (monogram chip + name, or a level id + caption), a track with gridlines and an axis, marks from a closed set, and a value column. Charts (a), (c), (d), (h), (i), (j), (k) and the two halves of (e) are row charts; (b) heatmap, (f) spend steps and (g) pipeline are separate.
2. **Two fixed renders.** Every chart emits `wide` (viewBox width 720, labels left, values right) and `compact` (viewBox width 340, label row above each track, values on the label row), switched by one CSS media query at 600 px (`display: none` on the other). Both are pure functions of the same inputs and both have goldens. Compact type is sized so rendered glyph boxes are ≥ 12 px at 390 px (13–14 px font units at the 340 viewBox); the probe enforces it. Wide charts never scale above 720 px of CSS width (centred in the band) so type stays at 1:1. The heatmap is the one exception: it scrolls inside a labelled `role="region" tabindex="0"` container with a sticky task column.
3. **Integer geometry.** Positions are integer tenths of a pixel from integer arithmetic on ppm/micros (half-up); log positions use `decimal.Decimal.log10` quantized to 0.1 px; no `float` formatting reaches the SVG. Gridline sets and tick labels are constants per axis kind.
4. **Computable label widths.** Labels whose width matters for placement are set in the mono stack, whose advance is ≈ 0.6 em in every listed face, so `width = len(text) × 0.6 × size` is computable in Python; the placer checks collisions against that estimate plus a 4 px pad and falls back to a leader line or a second row, deterministically. Sans text appears only where it may wrap freely (HTML captions).
5. **Identity is typographic.** Harnesses and arms are identified by monogram chip + name in every chart (REQ-XF-103); no series colour appears in the launch chart set (so REQ-XF-104 cannot be violated). The P4-C arms get monograms in `harnesses.json`-style presentation config: `HB` baseline (HH-native, high effort), `V1` (low effort); exploration levels use their level ids `V1`…`V7`.
6. **Mark vocabulary** (closed; CSS classes only, no inline style, no `<style>` in SVG):

| Mark | Meaning | Drawing | Token |
|---|---|---|---|
| needle | HH point estimate | 2.5 px vertical tick | `--needle` |
| interval, solid | HH interval separated by the recorded test | 2 px rule + 6 px caps | `--ink-2` |
| interval, outline | HH interval not separated (REQ-XF-108) | two 1 px hairlines + caps | `--ink-2` |
| bound | all-planned bound (not an interval estimate) | 2 px rule, square ends, label "bound" | `--ink-3` |
| ext point | external (HF) point | hollow diamond, 1.5 px | `--ink` stroke, `--panel` fill |
| ext interval | external interval | 1.25 px dashed rule, no caps | `--ink-2` |
| floor band | chance-alone band (rerun flips) / observed-leader band | `--floor` fill + `--floor-edge` edges | REQ-XF-111/112 |
| pip on / off | one HH attempt solved / not | filled circle / ring | `--ink` / `--ink-3` ring |
| ext pip on / off | one HF scored attempt solved / not | filled / dashed diamond | `--ink-2` |
| infra pip | infra-excluded, unscored | hatched square glyph + count | `--ink-3` (status tokens stay out of charts) |
| dumbbell ends | pass^k / pass@k | filled dot / ring | `--ink` |
| arrow | a reading path, never a quantity | 1.25 px with head | `--ink-3` |
| absent glyph | typed absence in place of a mark | dotted circle ◌ + verbatim token text | `--ink-3` |

7. **The outline register for external data.** HF values are always hollow and dashed, sit on their own sub-row under the HH row they relate to, carry the text "HF board (external)" in the label column, and the figure legend repeats A2's fixed label ("external reference — different serving setup, 3 attempts, HF's harness versions; not an HH measurement"). No connector, shaded gap or difference numeral is ever drawn between an HH mark and an HF mark (A2 REQ-LA-113; B2 K8).
8. **Typed absences in place.** When a value's absence predicate holds (B2 F5: typed object, brace token, `w4x_unmetered` basis, member status ≠ computed, degenerate interval), the mark is replaced by the absent glyph and the verbatim token in the value column (e.g. "◌ not metered · `w4x_unmetered`"); a missing interval drops the interval mark and prints "no interval of its own" (P4-C arms) — never a zero-width interval, never a zero.
9. **Provenance in SVG.** Every value label in a chart is `<text class="num" data-src=… data-sha=…>` with the D-2 display; every mark carries `data-src` of its value (no text compare). The figure's data table repeats every value with provenance (REQ-XF-109/121).
10. **Accessibility.** `role="img"`, `aria-labelledby` → `<title>` (the figure title) + `<desc>` (one generated sentence listing the values, identical to the data-table content in order); decorative legend icons carry `aria-hidden="true"` (the prototype defect, F2); the hidden render is `display:none` so assistive technology reads one chart.
11. **Numbers.** Every displayed numeral uses B2's integer-exact D-2 functions under the governing-interval rule (B2 REQ-LB-104), identical to the sentence it accompanies; geometry uses exact ppm.
12. **Goldens.** Each component has committed goldens per render (`wide`, `compact`, `mini` where used) for (i) the committed packets and (ii) one fixture per absence variant, byte-compared by a test leg; regeneration is an explicit `--update-goldens` with a reviewed diff; each geometry function is registered in `derive.LAYOUT_FUNCS` (B1 REQ-LB-013).

Retrieved: 2026-11-29T21:19Z
Implication for the spec: Build one chart kit module (`hhsite/charts/`) with the kernel, the mark vocabulary, the two-render wrapper, the label placer and the envelope; each chart is a thin specification over it (F8–F16). The kit's CSS classes replace `stroke="var(…)"` presentation attributes so forced-colors and print stylesheets can restyle marks.
Outline delta: EXTENDS OL-02, OL-05; CONFIRMS design/39's chart grammar (needle, outline intervals, floor band) and extends it to external data.
Limitations: The 0.6 em mono estimate was not measured across every listed face; the placer's fallback rules were not prototyped beyond fixed offsets.

### F8 — Chart (a): per-arm rate dot-and-whisker with external HF markers (P2 and P4-C)
Claim: The central chart of the launch can show HH's arms with their recorded intervals on a fixed 0–100 % scale and HF's matched-task rates as clearly external markers on the same scale, without implying a test, a gap or a ranking.
Status: PARTIALLY VERIFIED (prototyped from packet and A2 values, screenshots both themes and widths; spec below is a proposal)
Evidence kind: recorded execution (prototype) + design proposal
Evidence: Prototype `dotwhisker()` (wide 720 / compact 360) in `proto/p2-*.html`; values P2 θ/FM interval (A1 F1), HF high v0.1.12 rates and task-bootstrap intervals on the P2 set (A2 F8). Outline intervals (none separated, Holm adj. p = 1). The P4-C arms have no interval of their own (`bound_ppm` lo/hi differ by 1 ppm; B2 F3).

| Aspect | Specification |
|---|---|
| Purpose | Show each arm's success rate with its uncertainty, and where the HF board's published trials on the same tasks put the same harness — as context, not a comparison. |
| Pages | `/phase-2/` (P2 set), `/reference/` (both sets), home card 1 (mini), `/phase-4/` only in the External-reference band. |
| Inputs | HH: `tfp.json` `/body/harnesses[i]/theta/{point,lo_ppm,hi_ppm}` (packet `/harnesses/<arm>/theta/{ppm,interval}`), `/delta_vs_ref/separated` (solid vs outline); P4-C: `phase4.json` `p4c_completion` `/estimand/arms/*/theta_ppm`. External: `hh-external-reference/1` `cells[harness,effort,task_set].{rate_ppm, interval_ppm (task_bootstrap), wilson_ppm}` (A2 F13). Arm order = `harnesses.json` admission order (MS, CC, PI), never by rate. |
| Encoding | One row per HH arm: monogram + name; outline or solid interval (finite-manifest, kind from packet) with caps; needle at θ. Sub-row "HF board (external)": hollow diamond at HF rate, dashed whisker = HF task-bootstrap 95 % interval (A2 OQ-A2-4 — B3 decision: the bootstrap, because it is the estimator A2 computed on HH's task set; HF's Wilson rule appears in the data table, labelled "HF's own interval rule"). P2 shows HF **high** effort (matches P2's pinned `high`); P4-C shows HF original mini-swe-agent high beside the baseline (`HB`) and low beside `V1`. |
| Scales | x fixed 0–100 % (REQ-XF-108); gridlines every 10, labels 0/25/50/75/100 (wide) or 0/50/100 (compact). |
| Labels | Value column: "58 % 47–65" (D-2 whole percent, en dash, B2 F4) and "73 % ◇"; P4-C arms "47 % · no interval of its own". Axis title "success rate on these N tasks (fixed 0–100 % scale)". Legend: HH mark ("finite-manifest interval; open = not separated by the Holm test") and HF mark with A2's fixed label. P2 interval phrase without a level ("finite-manifest interval") until a pointer supplies the level (B2 OQ-3). |
| Typed absences | Missing external cell → sub-row shows "◌ HF board: `unavailable{cell_absent:…}`"; refused external aggregate (A2 REQ-LA-109) → "◌ `partial{attempts_lt_3:…}`"; whole external record absent → no sub-rows, legend line "External reference not yet available (awaits `hh-external-reference/1`)". |
| Text alternative | `<desc>` = "HH: mini-swe-agent 58 % (47–65), Claude Code 60 % (49–65), Pi 62 % (50–67). HF board, external reference, high effort, 3 attempts: 73 % (50–93), 73 % (50–93), 87 % (67–100)." Data table columns: arm · HH rate · HH interval (kind) · separated · HF rate · HF interval (bootstrap) · HF interval (HF's rule) · HF version · HH version. |
| Tokens | `--needle`, `--ink-2`, `--ink`, `--panel`, `--rule`, `--axis`; no series or status token. |
| Determinism | Integer tenths; admission order; label placement fixed columns. |
| Goldens | `golden/charts/dw-p2-{wide,compact,mini}.svg` (committed packets + external record fixture until pinned), `dw-p2-hh-only-*.svg` (record absent), `dw-p4c-*.svg`, `dw-ext-refused-*.svg`. |
| Checker legs | provenance (every `text.num` + data table), a11y-static (title/desc, table, howto), leg 7 HF rule (label within 200 chars — met by the legend and subtitle), `plain_banned` external list on captions (no "significant", "different from", "gap is"), a new **external-styling** sub-check: any element sourced from an `hh-external-reference/1` path must carry an `ext-` class and sit in a row labelled "(external)". |

Retrieved: 2026-11-29T21:16Z
Implication for the spec: Chart (a) ships HH-only now (renderer change) and gains the HF sub-rows when B4 pins the external record — no other code change. The external-styling sub-check makes "clearly labelled external" mechanical.
Outline delta: EXTENDS OL-04, OL-11 (panel), OL-09.
Limitations: The task-bootstrap choice for the marker interval is a design decision recorded here (A2 OQ-A2-4); HF's Wilson interval differs (A2 F8 table).

### F9 — Chart (b): per-task heatmap — HH k = 5 pips beside HF's 3 scored attempts
Claim: A pip grid shows every attempt on every task for each HH arm, with HF's three scored attempts in a separated external column group, and makes infra-excluded attempts visible without scoring them.
Status: PARTIALLY VERIFIED (prototyped on A1 F4's table and A2's per-task output; inputs not yet pinned)
Evidence kind: recorded execution + design proposal
Evidence: Prototype `heatmap()` (`proto/p2-*.html`, 800-unit viewBox in a scroll region); A1 F4 (lexicographic cell order proved; per-task counts), A2 §Recomputation P2-10 rows (HF passes/scored [infra]). REQ-XF-131 requires k pips per (task, participant) cell and links to trial pages.

| Aspect | Specification |
|---|---|
| Purpose | Show *where* results come from: which tasks every harness solves, which none do, and where HH and HF disagree. |
| Pages | `/phase-2/fp/tasks/` (P2, 10 tasks), `/reference/` (P2 and P4-C sets; P4-C 37 tasks: `HB`, `V1` vs HF mini high/low), excerpt card on `/phase-2/`. |
| Inputs | HH: per-slot pass from the W4/W4x outcome records keyed by task id (A1 REQ-LA-002), with the regression test against `seed_material.cells`; replicate order = slot replicate index. P4-C: `2026-11-28-fp-p4c-window-r5c.json` slot results (reward file). External: `cells[].per_task[{task, passes, scored, infra_excluded}]`. All three are **new inputs** (pin change, B4). |
| Encoding | Rows = tasks in byte-lexicographic order (never sorted by outcome — sorting by difficulty would imply an ordering claim the packets do not make; an alternative pre-rendered order is out of scope). Columns: HH arms (admission order), a dotted gutter, then HF columns. Each HH cell: k = 5 pips in replicate order (● solved, ○ not), a background tint step `--heat-n` = number solved (0–5). Each HF cell: 3 diamonds (◆ solved, ◇ dashed not) in attempt order as recorded, plus "+n ▨" for infra-excluded attempts (unscored). Cell link → trial page (REQ-XF-131) where trial pages exist (dormant until the dataset origin is declared; otherwise no link). |
| Scales | Discrete; tint ramp is redundant with the pip count (WCAG 1.4.1). |
| Labels | Column heads: monogram chips; group heads "HarnessHarness · 5 attempts" and "HF board · high · 3 attempts · external"; row heads task ids (mono, right-aligned). Legend under the grid. Phase-2 caption names the two windows (mini W4 2026-11-19; Pi/CC W4x 2026-11-20) per A1 F4. |
| Typed absences | A task absent on HF → HF cell "◌" + `unavailable{task_absent_on_hf}`; an unresolved HH slot → hatched pip with the token in the cell's `title` and the data table. |
| Text alternative | Data table: task · per arm "3/5" · per HF cell "2/3 (+1 infra-excluded)"; `<desc>` summarises counts ("10 tasks; mini-swe-agent 29/50, Claude Code 30/50, Pi 31/50; HF 22/30, 22/30, 26/30 scored"). |
| Tokens | `--ink`, `--ink-2`, `--ink-3`, `--panel`, new `--heat-0…5` (pre-blended hex, F17), `--rule`. |
| Determinism | Fixed grid; integer coordinates; no float tints (hex tokens). |
| Goldens | `hm-p2-wide.svg` (scroll), `hm-p4c-wide.svg`, `hm-ext-absent.svg`; plus the A1 order-equality test. |
| Checker legs | provenance (cell counts as `text.num` in the table; pips carry `data-src` of their slot), links (trial links), canary on task-derived pages (REQ-XF-133), budgets (120 KB task-page class), a11y-static. |

Retrieved: 2026-11-29T21:16Z
Implication for the spec: The heatmap is blocked on B4 pinning the outcome/window records and the external record; until then `/phase-2/fp/tasks/` keeps its designed absent state. A1 F19's cross-window HH-native-vs-original observation is **not** shown (A1 REQ-LA-013).
Outline delta: EXTENDS OL-04, OL-09, OL-11.
Limitations: P4-C's 37-row grid was not prototyped; at 37 rows × 4 cells it fits the task-page budget by estimate only.

### F10 — Chart (c): reliability dumbbell, pass^k → pass@k
Claim: HF's reliability dumbbell can be adopted directly because it is not a bar from zero: a rule from pass^k (all attempts) to pass@k (any attempt) with an average-attempt needle.
Status: PARTIALLY VERIFIED (prototyped, wide and compact)
Evidence kind: recorded execution + design proposal
Evidence: HF capture (F1) "Reliability over three attempts"; prototype `reliability()`; P2 `/harnesses/*/pass_at/{all_ppm,any_ppm,k}`; REQ-XF-112 ("with k ≥ 3 all-k/any-k").

| Aspect | Specification |
|---|---|
| Purpose | Separate "solves it sometimes" from "solves it every time". |
| Inputs | `tfp.json` `/harnesses[i]/pass_at/{all_ppm,any_ppm,k}`, `/theta/point` (needle). P4-C: pass^k/pass@k are **not packet fields** (A1 F19) → the chart refuses for P4-C. |
| Encoding | Row per arm; filled dot at pass^5, ring at pass@5, 2 px rule between, needle at θ ("average attempt"). |
| Scales | Fixed 0–100 %. |
| Labels | Value column "40 % → 90 %". Subtitle defines both ends and the tick. |
| External | HF's pass^3/pass@3 are **not drawn** (k = 3 vs 5 — pass^k falls with k, so co-plotting would mislead); they appear in the data table, labelled "HF, k = 3 — not comparable with k = 5". |
| Absences | k < 3 → "not computed — R=⟨k⟩" (REQ-XF-112 wording, pinned string); P4-C → absent block "pass^k/pass@k not computed by the packet". |
| Text alternative | `<desc>` lists the three pairs; data table arm · pass^5 · pass@5 · θ. |
| Tokens / determinism / goldens | `--ink`, `--panel`, `--needle`; integer geometry; `rel-p2-{wide,compact}.svg`, `rel-k2-refusal.svg` fixture. |
| Legs | provenance, a11y-static; the pinned "not computed — R=" string (B1 F20). |

Retrieved: 2026-11-29T21:16Z
Implication for the spec: Renders now on `/phase-2/fp/noise/` and as a summary card on `/phase-2/`.
Outline delta: EXTENDS OL-05.
Limitations: none beyond the prototype scope.

### F11 — Chart (d): exploration → confirmation shrinkage
Claim: The P4-C result can be shown as the selection effect it is — seven noisy exploration estimates, the largest selected, then the held-out difference near zero — but the full form needs the exploration record pinned, and the "optimism band" has no numeric field anywhere, so it must be text until a structured pointer exists.
Status: PARTIALLY VERIFIED (forest prototyped from the exploration record; field absence verified)
Evidence kind: recorded execution + source inspection
Evidence: `2026-11-24-fp-p4x-exploration.json` `/levels/*`: V1 +45 455 [−45 454, +159 091], V2 −127 273 [−222 726, −27 272], V3 −22 727 [−127 272, +81 818], V4 −22 727 [−131 817, +86 364], V5 −81 818 [−177 272, +27 273], V6 −18 182 [−104 545, +68 182], V7 −18 182 [−131 817, +113 636] (ppm, `bootstrap_interval_ppm`); V1 is the only positive estimate. Completion `/estimand/contrast/members/0` Δ −5 405, credible [−68 863, +59 517]; 11-26 bound [−10 810, +5 406] (A1 F11). The expected optimism exists only as text: "selected from the same data; expected optimism ≈ +.03 to +.10 (design simulation)" in the P4-C prereg `/labels/selection`, the exploration record `/labels/selection`, and `2026-11-20-fp-p4x-selection-rule.json` `/expected_optimism/exploration_estimate` (grep, 2026-11-29T21:12Z). The exploration record is not a site input (B2 F14).

| Aspect | Specification |
|---|---|
| Purpose | Make the pre-registered warning visible: an estimate selected as the largest of several noisy ones overstates; the held-out test is the answer. |
| Inputs | Minimal mode (pinned now): completion `/claims/exploratory_estimates/members/0/{delta_ppm,label}`, `/estimand/contrast/members/0/{delta_ppm,fm_interval}`, 11-26 `/estimand/contrast/members/0/bound_ppm`. Full mode (after B4 pins the exploration record): `/levels/*/{level_id,factor,delta_ppm,bootstrap_interval_ppm}` and the selection record's selected id. Optimism band geometry: only from a structured pointer (none exists — B4 may add a companion field). |
| Encoding | Symmetric Δ axis in points (−25…+25), 1.5 px zero rule. Group 1 "EXPLORATION · 11 DEVELOPMENT TASKS · SELECTED FROM THE SAME DATA": one row per level (full mode) with outline interval + needle; the selected level boxed with a dashed `--needle` outline and labelled "selected". Minimal mode: one row, needle only, "no interval in a pinned record". Group 2 "HELD-OUT CONFIRMATION · 37 TASKS · PRE-REGISTERED": V1 vs baseline outline interval (credible 95 %) + needle; label "−1 (−7 to +6)". Group 3 "HISTORY": the 11-26 all-planned bound drawn as a *bound* mark. One curved reading arrow from the selected estimate to the confirmed one with the callout "did not hold up on held-out tasks, as the design warned". Optimism: the verbatim label as a caption line under group 1 (text span with `data-src`), not a band. |
| Scales | Fixed symmetric −25…+25 points, ticks every 10 (domain covers every committed interval: min −22.3, max +15.9). |
| Labels | D-2 whole points under B2 OQ-2(a): exploration "+5 (−5 to +16)" in full mode, "+4.5" in minimal mode (no-interval one-decimal cap); confirmation "−1 (−7 to +6)"; bound "−1.1 to +0.5". The same numerals as the K5 sentences. |
| Absences | Exploration record unpinned → minimal mode with the caption "other exploration levels are in a record not yet published" (no levels drawn); missing credible interval → refusal block. |
| Text alternative | `<desc>`: "Exploration (selected from the same data): V1 +4.5 points. Held-out confirmation on 37 tasks: −1 point, 95 % credible interval −7 to +6; not confirmed." Data table: group · level · factor · Δ · interval · kind · source. |
| Tokens | `--needle`, `--ink-2`, `--ink`, `--ink-3`, `--rule`; dashed `--needle` selection box (non-text, 4.72/7.16:1 on paper). |
| Determinism / goldens | Integer geometry; level order = level id order (V1…V7), never by estimate; `sh-minimal-{wide,compact,mini}.svg`, `sh-full-{wide,compact}.svg` (fixture until pinned). |
| Legs | provenance; `plain_banned` on the callout ("replicat*" excluded, F6); class words (the callout is A2 descriptive; "pre-registered"/"held-out" only on the confirmatory group, B2 F8); the §8.8 verbatim pair stays adjacent (B2 REQ-LB-121). |

Retrieved: 2026-11-29T21:12Z (field search), 21:16Z (prototype)
Implication for the spec: Ship minimal mode now; full mode with the B4 pin of the exploration (and selection) record, which B2 OQ-4 already recommends. Drawing an optimism band requires a structured, committed field; drawing it from parsed prose would be site-side arithmetic over text and is barred.
Outline delta: EXTENDS OL-05, OL-21 (the launch's shrinkage chart, brief W8-2); CORRECTS the brief W2-3 wording "optimism band" (no numeric source).
Limitations: The full forest shows exploration intervals that are themselves exploratory and computed on 11 tasks; the caption must say so.

### F12 — Chart (e): cost vs accuracy — a paired readout for two arms; the frontier only where ≥ 2 entries are metered
Claim: With two P4-C arms whose success rates differ by one solve in 185 and have no intervals of their own, a frontier scatter on the mandatory 0–100 % domain collapses both points onto one spot; two aligned readouts (success | log cost) sharing rows communicate the finding legibly. P2 has one metered arm, so its frontier must refuse.
Status: PARTIALLY VERIFIED (scatter and paired forms both prototyped and screenshotted)
Evidence kind: recorded execution + design proposal
Evidence: Prototype pass 1 (`costacc` scatter, 0–100 % × log $0.01–$1): baseline (47 %, $0.057) and V1 (46 %, $0.034) marks and labels overlapped (`proto/v2.png`); pass 2 (paired readout) read cleanly at 1440 and 390 (`proto/v4.png`, `proto/m-p4-*.png`). REQ-XF-108: rates on 0–100 %, cost on log axes, "Pareto frontier among complete entries only, captioned descriptive". P2 cost: mini `cost/per_trial/micros` 52 212 and `per_solve` 90 022; Pi/CC `w4x_unmetered` (A1 F5). `components.cost_axis_svg` already treats $0 as not plottable (components.py:280).

| Aspect | Specification |
|---|---|
| Purpose | Show the descriptive cost difference next to the (not separated) success difference, so neither is read without the other. |
| Inputs | P4-C: completion `/estimand/arms/*/theta_ppm`, `/claims/cost/rows/*/per_executed_slot_micros`, `/claims/cost/label`, `/estimand/contrast/members/0/{delta_ppm,fm_interval}`; D-9 `rel_change` for "40 % less" (B2 REQ-LB-107). P2: `tfp.json` `/harnesses[i]/cost/{per_trial,per_solve}/{micros,basis}`. |
| Encoding (P4-C) | Two panels sharing rows `HB` and `V1`: left "SUCCESS (0–100 %)" needles (no intervals; caption "arm rates carry no interval of their own; difference −1 point (95 % credible −7 to +6) · not confirmed"); right "MODEL SPEND PER ATTEMPT (LOG)" needles with "$0.057"/"$0.034" and caption "40 % less · descriptive, no cost claim pre-registered". Compact render stacks the panels. |
| Encoding (P2) | A single cost strip (`cost_axis_svg` successor, log $0.01–$1): mini's tick at $0.052 per attempt and $0.090 per solved task; Pi and Claude Code listed under the axis as "◌ not metered · `w4x_unmetered`" — never at $0. The frontier view (`/phase-2/fp/frontier/`) renders the refusal "Pareto frontier needs at least two complete (metered) entries; 1 of 3 metered" (a typed absence, not an empty chart). |
| External | HF cost per trial (A2 F11) is **not plotted**: HF prices tokens at the cheapest checked provider's list price while HH records Ollama billing — different bases; the data table may list it under "HF board (external; list-price basis)". |
| Scales | Success 0–100 % fixed; cost log₁₀ with 1–2–5 ticks ($0.02, $0.05, $0.10 for P4-C; $0.01…$1 for P2). |
| Absences | Unmetered basis → absent glyph; `per_solve` with 0 solves → "undefined (0 solves)" (pinned string). |
| Text alternative | `<desc>`: "Baseline 47 % at $0.057 per attempt; V1 46 % at $0.034 per attempt (40 % less, descriptive). Arm rates carry no interval of their own." Table: arm · success · model spend per attempt · per resolved slot · total · basis. |
| Tokens / determinism / goldens | `--needle`, `--ink*`; Decimal log; `ca-p4c-{wide,compact,mini}.svg`, `cost-p2-strip.svg`, `frontier-refused.svg`. |
| Legs | provenance; REQ-XD-224 (no "same accuracy", "no worse" — lexicon + `plain_banned`); REQ-XF-112 strings; budgets. |

Retrieved: 2026-11-29T21:18Z
Implication for the spec: The P4-C "cost vs accuracy" requirement is met by the paired readout, which is a REQ-XF-108-compliant cost view; the scatter/frontier form stays for future sets with ≥ 2 metered entries and is retained in the kit (existing `frontier_svg`).
Outline delta: CORRECTS the brief W2-3 form "P4-C cost-vs-accuracy (baseline vs V1)" (paired readout instead of a scatter); EXTENDS OL-05 (S9).
Limitations: The P2 per-solve cost has no interval (`not_computed`); the strip shows points only.

### F13 — Chart (f): spend per round vs the ceiling — a cumulative step ledger on a log axis, rendered only from a committed rollup
Claim: A spend "waterfall" can be drawn as a cumulative step line (with a range band where the basis is a range) against the authorized envelope on a log cost axis, which keeps REQ-XF-108's letter (log cost axes, no bars from zero) and never sums on the site; it renders only when A1's rollup record (REQ-LA-010) carries cumulative fields.
Status: UNVERIFIED (design proposal; data facts VERIFIED by A1)
Evidence kind: design proposal + source inspection
Evidence: A1 F15: R6 W1…Ws1 $31.887214 (GATE-G32), W4 $10.36 (≤ $12.55 provider-side), W4x $10.94, W4xv $2.81, R6 total $55.98–$58.30; R7 X0+X1 $45.32, P4-C $27.23, R7.9 $0.00, completion $1.13, R7 total $73.68; R6+R7 $129.66–$131.97; mixed bases; GATE-G37's $68.828421 is a compute-only cross-round cumulative, not a round total; envelopes differ (first-pass ≤ $100 Q-X47; ADR-0453 $100 for W4; GATE-G35/G36 caps; GATE-G39 $2). B2 K7 and REQ-LB-133: the site never sums. REQ-XF-108: "cost axes as labelled log scales … total vs authorized spend".

| Aspect | Specification |
|---|---|
| Purpose | Answer "what did this cost, against what was authorized" honestly, per round and in total, with bases visible. |
| Inputs | Rollup record (schema B4; A1 REQ-LA-010) `lines[]`: `{round, scope, window, model_micros \| model_lo/hi, model_basis, compute_micros, compute_basis, cumulative_lo_micros, cumulative_hi_micros, envelope_ref}`, `envelopes[]: {id, micros, authority}`, `totals[]`. |
| Encoding | x = chronological lines (categorical, label = window/scope, grouped by round with a round bracket); y = cumulative recorded spend, log₁₀ ($1…$200, 1–2–5 ticks). A step line through `cumulative_*`; where lo ≠ hi a `--floor` band between the lo and hi steps (labelled "range across bases"); each envelope as a horizontal `--floor-edge` rule spanning the lines it governs with its label ("first-pass envelope ≤ $100 · Q-X47"). Per-line basis glyphs under the x labels: ● billed / WAL-authoritative, ◐ metered, ○ estimate (compute), ◌ unrecorded. No bars. |
| Labels | End-of-round labels "R6 $56–58" / "R7 $73.7" only from `totals[]`; never "$68.83" as a round total (A1 do-not-claim #10). |
| Absences | No rollup pinned → no chart; the page shows K7's `spend.round_absent@1` sentences and the per-arm cost cells already pinned, labelled "partial: per-arm model spend only" (B1 REQ-LB-012). A line with an unrecorded component → ◌ glyph + token, and the cumulative step breaks (no interpolation). |
| Text alternative | Ledger table (the primary view on mobile): round · scope · model (basis) · compute (basis) · cumulative range · envelope. |
| Tokens / determinism / goldens | `--ink`, `--floor`, `--floor-edge`, `--needle` for the current-total marker; Decimal log; `spend-steps-{wide,compact}.svg` from a rollup fixture; `spend-absent.html`. |
| Legs | provenance (every amount from the rollup), code audit (no summation in site code), lexicon ("billed" only where the basis says billed). |

Retrieved: 2026-11-29T21:20Z
Implication for the spec: The chart waits on the rollup (B4). If the operator prefers a bar waterfall, REQ-XF-108 needs a dated note confirming that its "never a bar from zero" rule binds estimates only; the recommended step form needs none (OQ-B3-3).
Outline delta: EXTENDS OL-10 (S8), OL-05.
Limitations: Not prototyped; the rollup schema is B4's, so field names are indicative.

### F14 — Chart (g): the pipeline diagram (pre-register → quote → gate → window → seal → fold → review → publish)
Claim: The pipeline is best drawn as semantic HTML (an ordered list with CSS connectors), not SVG: it reflows from eight columns to a vertical rail at phone width without a second render, stays readable without CSS, and each station can carry the committed record that instantiates it for a given phase.
Status: PARTIALLY VERIFIED (prototyped at 1440 and 390; probe flagged only the decorative connector)
Evidence kind: recorded execution + design proposal
Evidence: Prototype `ol.pipeline` (`proto/p4-*.html`, `v4.png`, `m-p4-*.png`): eight numbered stations; operator-gated stations (gate, review, publish) drawn with a square `--needle` marker; vertical at ≤ 767 px. Probe: `box_overflow` on the `li` elements at 1440 (decorative `::after` connector) — whitelisted as decorative.

| Aspect | Specification |
|---|---|
| Purpose | Explain how any number reaches the site, and show for each phase which record and gate instantiated each station. |
| Pages | `/method/` (all phases), compact single-phase strip on `/phase-4/` and `/how-to-read/`. |
| Inputs | Static station copy (generator copy, lexicon-checked; terms glossed); per-phase instance rows from committed records: prereg record (`recorded_at`, sha), quote/cost record, gate row (publication record `gate_row`, D-13 token), window record (`started_at`), seal record, fold packet (schema, sha), review (HUMAN row from the publication record or packet `/review/disposition`), publication record (`recorded_at`). Station without a committed record for a phase → ◌ + typed token (e.g. `not_applicable{phase_1_no_quote}`), never omitted silently. |
| Encoding | `<ol class="pipeline">` of eight `<li>`; counter numbers in circles; gated stations square with `--needle` border; connectors are decorative pseudo-elements; an instance table (`<table>`) below lists phase × station → record link + date. Wrapped in a `<figure>` with title, subtitle, howto and the instance table as its data table (a11y-static). |
| Text alternative | The list itself is the text; the instance table is the data. |
| Tokens | `--ink`, `--axis` connectors, `--needle` for gated stations (non-text 4.72:1+). |
| Determinism / goldens | Pure HTML; golden `pipeline-method.html` fragment. |
| Legs | provenance (dates and shas are `data-src` spans), links (record links resolve at the commit), lexicon, a11y-static. |

Retrieved: 2026-11-29T21:18Z
Implication for the spec: One component serves `/method/` and the phase pages; docs (C3's `how-experiments-work.md` Mermaid flowchart) should use the same eight station names.
Outline delta: EXTENDS OL-02, OL-10 (S3), OL-16.
Limitations: Instance rows for P2's prereg/quote depend on B4 pinning those records (B1 REQ-LB-006).

### F15 — Additional high-value charts: (h) harness swap vs rerun noise, (i) gap ledger, (j) parity ladder, (k) effort difference from two sources
Claim: Four more charts answer questions a technical reader will ask — "is the harness difference bigger than rerun noise?", "why are your numbers lower than HF's?", "did the native port reproduce the harness?", "does HF's own data show an effort effect?" — each from committed or planned records and inside the same grammar.
Status: PARTIALLY VERIFIED ((h) prototyped; (i), (j), (k) design proposals over verified record facts)
Evidence kind: recorded execution + design proposal + source inspection
Evidence: (h) P2 `/harnesses/*/flips` (A1 F1; values read 2026-11-29T21:11Z): rerun mini 240 000 [80 000, 400 000], Pi 140 000 [0, 280 000], CC 140 000 [0, 280 000]; swap vs mini: Pi 264 000 [108 000, 424 000], CC 228 000 [92 000, 364 000]; harness excess vs mini: Pi 74 000 [10 000, 150 000], CC 38 000 [−11 999, 106 000]; label "descriptive flip diagnostics — ignores task clustering". REQ-XF-112: "with k ≥ 2 the noise page shows rerun vs swap flip with the rerun rate as a noise floor". Prototype `noise()` (`proto/v3.png`). (i) A3 F10 ranked causes table and F11 `hh-gap-analysis/1` `causes[]`, `gap[]` with two-stage bootstrap intervals and `evidence_class`. (j) P3: L1 `pass` on 8 sequences ("not parity evidence"); L2 `unavailable{h_side_verdicts_absent}`, `kl_report/h_scored_n` 0 of 50 launched (A1 F7/F8). (k) A2 F9: HF paired high−low on the 37 tasks: mini +4.5 [−2.7, +12.6], Pi +0.0 [−10.8, +9.9], CC −4.5 [−15.3, +6.3]; HH P4-C high−low = −Δ(V1 − baseline) — note sign: HH's recorded contrast is V1 − baseline = −0.5.

| Chart | Purpose | Inputs | Encoding | Notes and refusals |
|---|---|---|---|---|
| (h) Swap vs rerun noise | Show whether swapping harness flips more tasks than rerunning the same one | `tfp.json` `/harnesses[i]/flips/{rerun,swap_vs,harness_excess}` | Row per arm, x = flip share 0–50 % (linear; it is a share, not a rate estimate needing 0–100 — the domain is fixed and labelled); `--floor` band = rerun interval with a 2 px rule at the point (signature element 2); swap interval solid + needle over it; value column "swap 26 % · rerun 14 %"; a third column "harness excess +7 (+1 to +15) points" as text only | Caption carries the verbatim "descriptive flip diagnostics — ignores task clustering". Pi's excess interval excludes 0 — it is descriptive and the sentence must not call it a difference or separation (A3/B2 class rules: A2 descriptive). Pages `/phase-2/fp/noise/`, card on `/phase-2/`. |
| (i) Gap ledger | Explain HH's lower absolute rates with evidence classes, not causal claims | `hh-gap-analysis/1` `causes[]` (rank, scope, measures, evidence_class), `gap[]` (per pair, interval) | Two parts: per pair, HH ↔ HF gap as a dot-whisker on a points axis (0–30) with its bootstrap interval (descriptive); then a ranked cause table-chart: one row per cause with its measured share (needle, no bar) where defined, an evidence-class chip (text, not colour: "mechanism observed", "association", "facts only", "ruled out") and "what would settle it" | Causal verbs only for diagnosed causes (B2 REQ-LB-132); "descriptive; not causal" label on every share; no gap numeral without the record (B2 K8/K9). Page `/reference/#gap`. Absent until the record is pinned. |
| (j) Parity ladder | Show the P3 gates as a ladder: precondition passed, verdict test produced nothing | `phase3.json` L1 `/result`, `/legs` counts, `/label`; L2 `/verdict`, `/kl_report/{h_scored_n,launched_n,planned_n}` | Two stations: "L1 request-level conformance — `pass` · 8 sequences · not parity evidence" (■ stamp) → "L2 verdict-level parity — `unavailable{h_side_verdicts_absent}` · 0 of 50 scored" (◌ stamp); a needle on a 0–50 count track for scored vs planned | Never "parity verified" (record_banned). Page `/phase-3/`. Renders now. |
| (k) Effort difference, two sources | Correct the brief's "diverges from HF" reading with both sources' intervals | external record paired high−low per harness on P4-C-37 (A2 REQ-LA-107); HH completion contrast | Δ axis −20…+20 points; rows: HF mini / Pi / CC (outline register) and one HH row "HH-native port: high − low" | HH's packet records V1 − baseline (low − high); the chart must either show that sign as recorded with an explicit row label "low − high", or the HF rows must be presented as low − high too — **never negate a packet value on the site** (no unregistered arithmetic). Recommendation: present all rows as "low − high" and request A2's record to carry low − high (−4.5, 0.0, +4.5). Page `/reference/`. Absent until pinned. |

Retrieved: 2026-11-29T21:11Z (flip values), 21:16Z (prototype)
Implication for the spec: (h) and (j) render now from pinned data; (i) and (k) render with B4's external and gap records. (k)'s sign convention is a record-design requirement on A2/B4, not a site transform.
Outline delta: EXTENDS OL-04, OL-11, OL-05; CORRECTS the brief §1.1 "effort result diverges from HF's" presentation (with A2 F9).
Limitations: (i)–(k) were not prototyped; (h)'s 0–50 % domain is a design choice that needs the mock-review gate's acceptance under REQ-XF-108 (the rule's 0–100 % applies to "rates"; flip shares are diagnostics).

### F16 — `/how-to-read/` and `/glossary/`: an annotated specimen and a family-indexed glossary
Claim: The two reader pages can be built from the chart kit and B2's glossary source with no new data: an annotated specimen figure teaches every mark once, and the glossary page groups entries by family with stable anchors that the tooltips link to.
Status: UNVERIFIED (design proposal)
Evidence kind: design proposal
Evidence: B2 F13 (glossary source, anchors `#g-<id>`, families token/unit/interval/method/id-prefix/evidence-class/label); audit S11 (no glossary, no how-to-read); F7 mark vocabulary.

`/how-to-read/` sections:
1. "Every number has a receipt" — one paragraph and a pointer to the calibration block.
2. **Anatomy of a figure** — a specimen of chart (a) rendered from a *labelled fixture* (internal values marked "specimen — not a result"; a fixture label as `site_required` demands) with numbered callouts: ① needle = estimate; ② solid interval = separated by the recorded test, ③ outline = not separated; ④ hollow ◇ + dashed whisker = external reference (HF board); ⑤ receipt rail = packet short sha · schema · date → link at commit; ⑥ "How to read this" and data table; ⑦ disposition stamp (glyph + verbatim text); ⑧ ◌ typed absence.
3. **Typed absences** — table of state → plain words → example token (B2 F6's shared absent phrases), each glossed.
4. **Reading a result** — "not confirmed; interval includes 0" vs "confirmed"; "the test separated none" vs "they perform alike" (they are not the same; B2 F2); exploratory vs confirmatory; post-hoc completion.
5. **Scope & caveats** — what the disclosure holds and why it is collapsed (B2 F11).
6. **Stamps legend** — the eight dispositions (existing `stamp_legend`).

`/glossary/`: family index (chips linking to `#family-…`), then entries `dt#g-<id>` (term in mono) / `dd` (short, then long), "see also" links and spec sources. No client-side search (no JS); the browser's find works because everything is text. Each tooltip anchor elsewhere targets these ids (B2 REQ-LB-124).

Retrieved: 2026-11-29T21:21Z
Implication for the spec: Both pages are static renders over `glossary.json` and the chart kit; the specimen must carry the fixture label and be excluded from the provenance leg's packet resolution in the same way `/specimen/` is today.
Outline delta: EXTENDS OL-10 (S11), OL-16, OL-12.
Limitations: The specimen-fixture exemption needs checking against the public-scan refusal of "fixture ·" strings (B1 F10).

### F17 — Visual identity refresh: keep "Instrument", add a heat ramp and an outline register, enlarge the display scale, keep system fonts
Claim: The existing identity (REQ-XF-101) supports an HF-grade site with five targeted changes — a larger display step, a monochrome heat ramp with computed contrast, the outline register for external data, a findings-card component, and phone-specific chart renders — and does not need a font file, a categorical palette or any new hue.
Status: PARTIALLY VERIFIED (contrast computed with the repository's `contrast.py`; prototype screenshots; aesthetic choices are proposals for the mock-review gate)
Evidence kind: recorded execution + design proposal + source inspection
Evidence: `tokens.css` (both themes; 8-slot series; status tokens), `site.css` (type scale, 4 px spacing, 6 px cards, 120 ms transitions, `prefers-reduced-motion`), REQ-XF-101/102/103/106/107. Scratch computation (2026-11-29T21:17Z, `hhsite.contrast.ratio`):

| Pair | Light | Dark | Requirement |
|---|---|---|---|
| `--ink` pip on heat step 5 (ink 16 % over panel) | 12.57 | 9.21 | non-text ≥ 3 |
| `--ink-3` ring on heat step 3 (10 %) | 4.52 | 4.58 | non-text ≥ 3 |
| `--ink-3` ring on heat step 5 (16 %) | 3.97 | 3.82 | non-text ≥ 3 |
| `--ink-3` ring on 20 % (rejected step) | 3.62 | 3.34 | margin too thin |
| `--ink` text on heat step 5 | 12.57 | 9.21 | text ≥ 4.5 |
| `--needle` on `--floor` | 4.27 | 5.63 | non-text ≥ 3 |
| `--ink-3` text on `--floor` | 4.57 | 5.07 | text ≥ 4.5 |
| `--ink-2` (external dashed rule / labels) on panel | 8.14 | 9.10 | text ≥ 4.5 |
| `--axis` on panel | 3.67 | 3.75 | non-text ≥ 3 |

Pre-blended heat hex values (ink over panel at 0/4/7/10/13/16 %, half-up per channel), with `--ink-3` ring / `--ink` contrast on each: light `#FFFFFF` (5.55/17.58) `#F5F6F6` (5.12/16.23) `#EEEFF0` (4.82/15.27) `#E7E8E9` (4.52/14.33) `#E0E1E2` (4.24/13.42) `#D9DADC` (3.97/12.57); dark `#161C21` (5.98/14.41) `#1E2429` (5.45/13.15) `#252B2F` (4.99/12.02) `#2B3135` (4.58/11.06) `#31373B` (4.20/10.12) `#383D41` (3.82/9.21) — all six steps computed (2026-11-29T21:22Z). The probe found no text below 4.5:1 on any prototype page in either theme (F2).

Decisions:
- **Typography.** Keep the system stacks (REQ-XF-106 needs no ADR). Add a `display-0` step for the home `h1`: mono 600, 2.75 rem / 1.08, −0.025 em (1.875 rem under 600 px). Card titles mono 600 1.25 rem; figure titles sans 600 1.0625 rem (existing `h3`). Chart labels whose width matters in mono (F7 rule 4). **Self-hosting evaluated and not recommended for launch**: an OFL face (e.g. IBM Plex Mono, JetBrains Mono) would make chart metrics identical across platforms, but it requires an ADR (AR-29), a licence entry through the third-party-notices generator, a `font-src 'self'` file of an estimated 20–40 KB per weight subset (UNVERIFIED — to be measured in the ADR if pursued), FOUT handling, and a new identity review; mono stacks already have near-uniform 0.6 em advances, which is what the label placer needs.
- **Colour.** No categorical palette in the launch charts: arms are identified by monogram + name (REQ-XF-103 permits series colour only in adjacent-pair forms and forbids it in scatters; HF's per-harness colours would also require a 3-colour legend on every chart for little gain at three arms). Accent stays `--needle` (estimates, focus, gated stations). New tokens: `--heat-0…5` (above). External data uses existing `--ink`/`--ink-2` in the outline register (hollow, dashed) — shape, not hue, carries "external", so it survives forced colours and greyscale print. Status tokens stay on stamps and out of charts.
- **Spacing and grid.** Keep the 4 px scale and 1200 px shell. Bands separated by 40 px (`--sp-10` new = 40 px) with `h2` + figure card; card padding 20 px (`--sp-5` new = 20 px); findings grid gap 16 px.
- **Components.** *Finding card* (panel, 1 px rule, 6 px radius — REQ-XF-101's card spec is kept; the prototype's 8 px is not adopted): kicker · title · plain sentence · mini-chart (top rule) · foot (link + receipt). *Figure card*: the REQ-XF-109 envelope inside a card; receipt rail right ≥ 900 px. *Phase strip*: chips with stamps. *How-we-work strip*: four-cell `ol`, vertical < 768 px. *Scope bar*: the `details.scope` under the header, full-bleed panel.
- **Breakpoints.** 390 (phone design target; compact charts; single column), 600 (chart render switch; nav becomes a scroll row), 768 (strips and pipeline become vertical below), 1024 (findings grid 3 columns at ≥ 1024, 1 below), 1080 (existing 12-column grid), 1440 (review width; content capped at 1200). Reflow holds at 320 px (REQ-XF-137) — the compact renders are designed at 340 units and must not overflow a 288 px content box (scale to fit, type ≥ 11 px).
- **Motion.** None beyond the existing 120 ms colour/opacity transitions on links and chips; no chart animation, no scroll effects; all off under `prefers-reduced-motion`.
- **Graph paper.** Behind the hero only (existing rule); never behind data.

Retrieved: 2026-11-29T21:17Z
Implication for the spec: Token additions extend `tokens.css` and `test_tokens.py` (REQ-XF-102); the identity changes require the operator's REQ-XF-101 mock-review gate (Q-X43) on the specimen page plus the review shots (F19).
Outline delta: EXTENDS OL-02, OL-05; CONFIRMS design/39 F2/F3 (no font files; typographic identity).
Limitations: Contrast was computed for the heat ramp, floor and external styling only, not for every new component state; aesthetic judgement awaits the gate.

### F18 — Titles, descriptions, Open Graph, sitemap, robots, favicon and a text-bearing OG image
Claim: Per-page metadata can be generated from one table with absolute URLs from a declared site origin; the OG image can carry the wordmark and tagline (no result numerals) by extending `raster.py` with a hand-authored bitmap font, staying stdlib and byte-stable.
Status: PARTIALLY VERIFIED (current meta defects and raster capabilities VERIFIED by source; the bitmap-font OG renderer is a proposal not executed)
Evidence kind: source inspection + design proposal
Evidence: `pages.shell` emits the page title into `<title>`, `description` and `og:title`, and a relative `og:image` (pages.py:129–134; B1 F19); `raster.py` paints only rectangles (glyph frames and needle) into an RGBA buffer and writes deterministic PNGs (`write_png`, fixed zlib level 9); `og_png` is glyph-on-paper with "no numbers, no text" (design/39 F13 "a card that can never go stale"). The no-third-party leg rejects any external `<link href>` including the site's own origin (B1 F19), so canonical needs the declared-own-origin change (B1 REQ-LB-014).

**Per-page metadata** (titles ≤ 60 characters before the suffix " · HarnessHarness results"; descriptions ≤ 160 characters; generator copy scanned by the lexicon and leg 7; **no result numerals** in any meta field or the OG image — they cannot carry `data-src` and would go stale silently):

| Path | `<title>` | `description` / `og:description` |
|---|---|---|
| `/` | Swap the harness, keep the model, keep the receipts | Results from HarnessHarness, an open-source Rust runtime and lab that treats the agent harness as an experimental variable. Pre-registered, recomputable, not a leaderboard. |
| `/phase-1/` | Phase 1 — execution-surface replay | Does the runner reproduce a reference runner's task outcomes? An oracle-participant replay; it tests the execution surface, not agent quality. |
| `/phase-2/` | Phase 2 — three harnesses on one model | mini-swe-agent, Pi and Claude Code on one open model and the same held-out Terminal-Bench 2.1 tasks, with intervals and a pre-registered test. |
| `/phase-2/fp/` (+ `frontier/`, `noise/`, `tasks/`) | Phase 2 — tranche detail / cost / noise / per task | (one line each, same pattern) |
| `/phase-3/` | Phase 3 — does the native port reproduce the harness? | The request-level gate and the verdict-level parity test for the HarnessHarness-native port of mini-swe-agent. |
| `/phase-4/` | Phase 4 — does lower reasoning effort change success? | An exploration estimate, a pre-registered held-out confirmation and the recorded cost of each arm. |
| `/reference/` | External reference — the HF board on the same tasks | How the HF Harness Leaderboard's published trials compare on the same tasks — external reference, different serving setup — and why our absolute numbers are lower. |
| `/method/` | Method — how a result gets here | Pre-registration, quotes, operator gates, sealed windows, registered analysis, review and publication records. |
| `/spend/` | Spend — what the experiments cost | Recorded model and compute spend per round against each authorized envelope, with the basis of every figure. |
| `/limits/`, `/data/`, `/how-to-read/`, `/glossary/`, `/about/`, `/changelog/` | (as titled) | (one line each) |

Head elements per page: `<title>`, `meta description`, `link rel="canonical" href="<origin><path>"`, `og:type=website`, `og:site_name=HarnessHarness results`, `og:title`, `og:description`, `og:url` (absolute), `og:image` (absolute `<origin>assets/og.png`), `og:image:width=1200`, `og:image:height=630`, `og:image:alt`, `twitter:card=summary_large_image`, `twitter:title`, `twitter:description`, `twitter:image`, `meta name="theme-color"` twice with `media="(prefers-color-scheme: light|dark)"` (`--paper` values), favicon SVG + 64 px PNG + 180 px `apple-touch-icon.png` (raster). Trial pages keep `noindex` (REQ-XF-133). The declared origin is `https://stevevitali.github.io/HarnessHarness/` in `config/origins.json` (new `site_origin` key).

`sitemap.xml`: every indexable page (not trial pages, not internal-only pages), absolute URLs, `<lastmod>` only from the governing publication record's `recorded_at` (deterministic; omitted for static pages). `robots.txt`: `Allow: /`, the existing trial-path disallows, `Sitemap: <origin>sitemap.xml`. `404.html`: shell with links home and to the glossary.

**OG image (1200 × 630).** Light `--paper` ground; the double-frame glyph at left (existing geometry, scale 8); the wordmark "HarnessHarness" (ink, second "Harness" in `--ink-2`) and the tagline "Swap the harness. Keep the model. Keep the receipts." in a hand-authored 5 × 7 bitmap font scaled by integer factors (no licence question: own glyph table, ASCII letters, digits, punctuation, ≈ 70 glyphs ≈ 1 KB of source); a needle-coloured rule; the URL line. Rendered by rectangles only, so pixel-exact and byte-stable like the favicon. **No result numerals** (stale/provenance risk). Chart images for the X thread (brief W8-2) are launch-kit artefacts captured by the review protocol (F19) at the launch commit, outside the site build.

Retrieved: 2026-11-29T21:22Z
Implication for the spec: A `meta` leg checks presence and absoluteness of each head element, title/description uniqueness across pages, length caps, absence of digits that match packet values in meta content, and the sitemap ⇔ indexable-page set; the no-third-party leg accepts exactly the declared origin (B1 REQ-LB-014); the OG image joins the determinism leg (byte-stable PNG over two builds).
Outline delta: EXTENDS OL-10 (S10), OL-19 (the GitHub social preview can reuse the OG image), OL-21.
Limitations: The bitmap renderer is not executed here; pure-Python painting of a 1200 × 630 buffer per build costs time (estimated a few seconds; to be measured). Crawler handling of SVG favicons varies.

### F19 — Screenshot review protocol and acceptance criteria, with a comparison rubric against the HF board
Claim: A repeatable review over every page at 390, 768 and 1440 px in both themes and both disclosure states can combine objective DOM-probe criteria (executable, F2) with an agent-read visual rubric scored against the HF board.
Status: PARTIALLY VERIFIED (harness and probe executed on prototypes; the full protocol is a proposal)
Evidence kind: recorded execution + design proposal
Evidence: F2 (500 px minimum; iframe harness; probe outputs); `THEME_INIT` honours `#theme=light|dark` (pages.py:19–22), so theme selection needs no build change; `<details>` cannot be opened by URL today.

**Procedure** (a review tool `scripts/site/review/shoot.py`, stdlib + an installed Chrome; outside CI; `skipped(chrome_absent)` when no browser):
1. Build `python3 scripts/site/build.py --out <tmp>/site --profile public` (and internal), serve with `python3 -m http.server --bind 127.0.0.1 --directory <tmp>/site`.
2. For each page in the built sitemap plus internal-only pages (internal profile), each width ∈ {390, 768, 1440}, each theme ∈ {light, dark} (`#theme=`), each disclosure state ∈ {collapsed, expanded} (expanded via a new `#open=all` handled by `site.js` — opens every `<details>`; also useful to readers): render through the iframe harness page; full-page height = probe-measured `scrollHeight`.
3. Record the probe JSON per shot and the PNG's sha256; write `docs/build/reports/site-review/<date>-review.json` (shots, criteria results, rubric scores, commit). PNGs stay out of git by default (repository weight, brief §1.5); four representative PNGs may be committed if the operator wants (OQ-B3-8).
4. An agent (or the operator) reads the PNGs for the rubric; failures become tickets or fixes before the mock-review and publication gates.

**Objective acceptance criteria** (all must hold on every shot):

| # | Criterion | Measure |
|---|---|---|
| A1 | No horizontal page overflow | `documentElement.scrollWidth ≤ clientWidth` |
| A2 | No clipped text box | no element in `main` with `scrollWidth > clientWidth + 1` and `overflow-x: visible`, excluding decorative pseudo-elements (whitelist by class) |
| A3 | No escaped markup | 0 matches of `<(span\|b\|svg\|a\|code)\b` in rendered text (complements B1 REQ-LB-011's static leg) |
| A4 | No duplicate cards/headings | no repeated `h1–h3` text within a page section; no two cards with identical title + value |
| A5 | Text contrast ≥ 4.5:1 | computed per text element against the nearest opaque background, both themes; non-text marks ≥ 3:1 by token test |
| A6 | Every chart has a text alternative | every visible non-`aria-hidden` SVG has `<title>` (+ `<desc>` for charts); every `figure` has a `table` and `howto` |
| A7 | Chart type legible | rendered SVG text box height ≥ 13 px at 768/1440 and ≥ 12 px at 390 |
| A8 | One render visible | exactly one of each wide/compact pair is displayed |
| A9 | Page weight | gzip(page) + CSS + JS ≤ 60 KB (task grids 120 KB) — the budgets leg; target ≤ 25 KB for chart pages |
| A10 | No CSP violation | Chrome console free of "Content Security Policy" messages (`--enable-logging=stderr`; UNVERIFIED capture method) |
| A11 | Disclosure states | collapsed: summary shows the evidence class; expanded: every label entry visible, no overlap |
| A12 | Absent states designed | every absent block shows reason, awaited schema, gate, numberless skeleton; no blank band |

**Comparison rubric vs the HF board** (score 0–2 each; HF baseline scored from the 2026-11-29 captures):

| Dimension | HF baseline | HH target |
|---|---|---|
| First screen answers "what did it find" | 2 | 2 at 1440 *and* 390 |
| Uncertainty on every estimate | 2 | 2 |
| Separation/tie semantics explicit and honest | 1 (rank numerals, "=2", best-cell highlight) | 2 (stamps, outline intervals, no ranks) |
| Per-task drill-down | 2 (trial explorer) | 2 once pinned (heatmap + trial pages) |
| Reliability view | 2 | 2 |
| Noise view | 2 | 2 |
| Cost view | 2 | 2 (refusals where unmetered) |
| Method transparency | 2 (long prose) | 2 (pipeline + method hub + glossary) |
| Visual polish (alignment, rhythm, hierarchy, density) | 2 | ≥ 2 (judged at the mock gate) |
| Phone layout | 0 (overflow at 390, F1) | 2 |
| Typed absences and negative results at equal prominence | 1 | 2 |
| Receipts per figure | 0–1 (bucket link, no per-figure receipt) | 2 |
| Weight and no-JS readability | 1 (JS-rendered) | 2 |
| Accessibility (tables, contrast, keyboard) | not assessed | 2 |

Pass: every HH dimension ≥ the HF baseline and = 2 on the last five.

Retrieved: 2026-11-29T21:18Z (probe runs), 21:23Z (protocol)
Implication for the spec: The review is a ticket deliverable before the REQ-XF-101 mock-review gate and again on the deployed site after the operator's merge (brief W9-5); its JSON record is the evidence, and failures are fixes, not waivers.
Outline delta: EXTENDS OL-22, OL-05, OL-02.
Limitations: A10's capture method was not executed; HF accessibility was not assessed; the rubric's polish dimension remains a judgement.

### F20 — Data gating matrix: what renders from today's pins, and what waits on B4's batched publication inputs
Claim: Six of the ten charts and every page except `/reference/`, `/spend/` (chart) and `/phase-2/fp/tasks/` can ship from inputs already pinned by the current publication records; the rest render designed absent states until B4's batch.
Status: VERIFIED (pin facts from B1 F8/F10/F17 and B2 F14) / design classification
Evidence kind: source inspection + inference
Evidence: Current heads pin p2-fp (+3 fixtures), p3 inputs, p4-fp + p4c-confirm + p4c-confirm-completion (B1 F8); the outcome/window records, exploration/selection records, external reference, gap analysis and spend rollup are not site inputs (B1 F10/F17, B2 F14, A1 F15, A2 F13, A3 F11).

| Component | Renders from today's pins | Waits on (new input → B4 batch) | Absent state shown meanwhile |
|---|---|---|---|
| (a) dot-whisker | HH arms (P2; P4-C arms without intervals) | external record → HF sub-rows | legend line "external reference not yet available" |
| (b) heatmap | — | W4/W4x outcome records; P4-C r5c window; external record | `/phase-2/fp/tasks/` absent block (`awaits` outcome schema) |
| (c) reliability | P2 | — | P4-C refusal (not packet fields) |
| (d) shrinkage | minimal mode | exploration + selection records (full forest) | caption "other levels in a record not yet published" |
| (e) cost | P4-C paired readout; P2 strip; frontier refusal | — | — |
| (f) spend steps | — | spend rollup (A1 REQ-LA-010) | K7 absent sentences + partial per-arm cost |
| (g) pipeline | stations; P4-C instance row partly | P2 prereg/quote records for full instance rows | ◌ per station |
| (h) noise | P2 | — | — |
| (i) gap ledger | — | `hh-gap-extract/1`, `hh-gap-analysis/1` | `/reference/#gap` absent block |
| (j) parity ladder | P3 | — | — |
| (k) effort two-source | — | external record with low − high paired diffs | absent block |
| Home cards | all three (card 1 HH-only) | external record for card 1 markers | — |

Retrieved: 2026-11-29T21:23Z
Implication for the spec: Site tickets split into "renders now" (no publication record) and "renders after the batch" (code lands earlier behind absent states, goldens from fixtures; the publication gate flips them on). Code for gated charts must be exercised by fixture goldens so it is reviewed before the gate.
Outline delta: CONFIRMS OL-24 (batched publication), EXTENDS OL-09, OL-11.
Limitations: Whether `/reference/` hangs off phase-2/phase-4 records or a new gate is B4's decision.

### F21 — Conflicts and corrections surfaced for synthesis
Claim: The visual design exposes nine conflicts among the brief, A1, B2 and the frozen spec; each has a recommended resolution that keeps checkers "extended, not weakened".
Status: VERIFIED (each conflict located in the cited sources) / resolutions are proposals
Evidence kind: source inspection + inference
Evidence and resolutions:
1. **"did not replicate" (A1 do-not-claim #6) vs `plain_banned` "replicat" (B2 F9).** Use "did not hold up on held-out tasks, as the design warned" on the site; C3/E2 may keep A1's form in docs only if the operator accepts cross-surface difference (not recommended).
2. **Hero "every call receipted" (brief W2-2) vs `w4x_unmetered` (A1 F5).** Not supportable; use the F6 hero.
3. **"Optimism band" (brief W2-3) vs no numeric field (F11).** Text caption until a structured committed field exists.
4. **"Spend waterfall" (brief W2-3) vs REQ-XF-108 (no bars from zero; log cost axes).** Cumulative step on a log axis (F13); a bar form needs a dated note.
5. **"P4-C cost-vs-accuracy" scatter vs legibility on the fixed 0–100 % domain.** Paired readout (F12).
6. **Reliability "bars" (brief) vs REQ-XF-108.** Dumbbell, as HF itself draws it (F10).
7. **HF pass^3/pass@3 vs HH pass^5/pass@5.** Not co-plotted (F10).
8. **Effort comparison sign.** HH records V1 − baseline (low − high); HF diffs are high − low (A2 F9); no site negation — the external record should carry low − high (F15 (k)).
9. **Precision.** Charts use the same D-2 numerals as sentences (B2 OQ-2); wireframes here assume option (a) whole points.
Retrieved: 2026-11-29T21:23Z
Implication for the spec: H1 records these as resolved design choices, with conflicts 1, 2 and 9 also routed to the operator's wording/precision decisions (A1 OQ-1, B2 OQ-1/OQ-2).
Outline delta: CORRECTS brief W2-2/W2-3 wording; EXTENDS OL-21, OL-23.
Limitations: Resolution 1 depends on the operator adopting `plain_banned`.

### F22 — Implementation slicing for Opus-sized tickets
Claim: The site work divides into eight tickets with a shared chart-kit foundation, ordered so that everything renderable from today's pins lands before the publication batch and gated charts land behind absent states with fixture goldens.
Status: UNVERIFIED (design proposal)
Evidence kind: design proposal
Evidence: B1's change classes (projection / renderer / inputs, B1 F1), B2's layer tickets (REQ-LB-101…138), F20's gating matrix, the shared kernel (F7).

| # | Ticket | Contents | Depends on | Touches pins? |
|---|---|---|---|---|
| S-1 | Chart kit + identity tokens | `hhsite/charts/` (kernel, marks, two-render wrapper, label placer, integer/Decimal geometry, SVG provenance, `aria-hidden` legend icons, envelope v2), `--heat-*` and spacing tokens, `test_tokens` additions, golden infrastructure (`--update-goldens`), `LAYOUT_FUNCS` entries; specimen page update | B1's first fixes (REQ-LB-004/011/017/018) | no |
| S-2 | Phase-2 family | `/phase-2/` builder; charts (a) HH-only, (c), (h), (e) strip; frontier refusal; leaderboard on `/fp/` | S-1; B1 REQ-LB-001/003; B2 sentences | no |
| S-3 | Phase-4 and phase-3 | charts (d) minimal, (e) paired, (j); completion-first order; verbatim pair; history block | S-1; B1 REQ-LB-007; B2 K5 | no |
| S-4 | Home, IA and reader pages | nav, phase strip, footer, home (hero, cards with minis, strip, experiments list), `/how-to-read/`, `/glossary/` page shell, `/404.html`, template order and heading test | S-1, S-2, S-3 (minis reuse charts); B2 glossary | no |
| S-5 | Metadata | per-page meta table, declared origin, canonical, OG/Twitter, sitemap, robots, apple-touch icon, OG bitmap-font renderer, `meta` leg, no-third-party own-origin change | S-4 (titles) | no |
| S-6 | External reference and per-task | `/reference/`, chart (a) HF sub-rows, (b), (i), (k), method-differences matrix, external-styling sub-check | B4 records registered; S-1 | yes (batch) |
| S-7 | Method and spend | chart (g) with instance rows, method hub from pinned inputs, chart (f) from the rollup | B4 rollup + prereg pins; S-1 | yes (batch) |
| S-8 | Review protocol and readout | `scripts/site/review/shoot.py`, `#open=all` in `site.js`, probe, review JSON record, rubric readout; run before the mock-review gate and after deploy | S-2…S-5 (S-6/S-7 for the second run) | no |

Shared code: the row kernel serves (a), (c), (d), (e), (h), (i), (j), (k); the mini render serves the home cards; the envelope and provenance helpers serve all. Order: S-1 → (S-2 ∥ S-3) → S-4 → S-5 → S-8 (first run) → operator mock-review gate (REQ-XF-101) → B4 batch → S-6 ∥ S-7 → S-8 (second run) → publication gate.

Retrieved: 2026-11-29T21:24Z
Implication for the spec: H1 can map S-1…S-8 to manifest tickets; each ticket's acceptance is its goldens, the named legs green in both profiles, and the probe criteria on its pages.
Outline delta: EXTENDS OL-07, OL-24.
Limitations: Sizing is by analogy with B1's component sizes, not measured.

---

## Answer and completion assessment

**Settled.**
- **IA:** the page map (F4) keeps the §9.2 URLs, adds `/reference/`, `/how-to-read/`, `/glossary/`, `/404.html`, a generated sitemap and robots, a six-item nav labelled "External reference" (not "HF board"), a phase strip, and a real `/phase-2/` overview builder. Every results page follows one template: plain sentence → chart → verbatim/caveats → provenance (F5).
- **Home:** hero, three findings cards with mini-charts, a four-step "how we work" strip and CTAs, in lexicon-clean copy; two earlier wordings are unsafe and replaced (F6).
- **Charts:** eleven components (a)–(k) are specified by purpose, inputs, encoding, scales, labels, absences, text alternative, tokens, determinism, goldens and checker legs (F8–F15), on one grammar (F7). Six render from today's pins; the rest wait on B4's batch behind designed absent states (F20).
- **Identity:** "Instrument" is kept; a display step, a computed heat ramp, an outline register for external data and phone-specific renders are added; no font file, categorical palette or new hue (F17).
- **Metadata:** per-page titles and descriptions without result numerals, absolute OG/canonical from a declared origin, sitemap/robots, and a text-bearing but numberless OG image (F18).
- **Review:** an executable protocol at 390/768/1440 × themes × disclosure states with twelve objective criteria and an HF rubric; the headless-Chrome 500 px minimum makes the iframe harness mandatory (F2, F19).
- **Feasibility:** T5 holds — the chart set renders stdlib-only, CSP-clean, deterministic and inside budgets (F3).

**Not settled (acceptable for this row).** Aesthetic acceptance is the operator's at the REQ-XF-101 mock-review gate. Wording and precision follow the operator's A1 OQ-1 / B2 OQ-1/OQ-2 decisions. Gated charts depend on B4's records. The OG bitmap renderer and the CSP-console capture were not executed.

No technical blocker was found.

## Open questions

| id | Question | Owner | Affects | Operator decision? | Recommendation |
|---|---|---|---|---|---|
| OQ-B3-1 | Schedule the REQ-XF-101 mock-review gate for the refreshed identity (specimen page + review shots) before the publication gate? | operator / H1 | S-1…S-5, S-8 | yes | Yes — one mock-review gate after S-5, separate from the publication gate. |
| OQ-B3-2 | Show HF markers on home card 1 (finding 1) once the external record is pinned? | operator | S-4, E2 | yes | Yes, with the fixed external label in the card; the gap is then visible up front. |
| OQ-B3-3 | Spend chart form: cumulative step on a log axis (no amendment) or a bar waterfall (dated note on REQ-XF-108)? | operator | S-7 | yes | Step form. |
| OQ-B3-4 | Add a structured optimism field (companion record) so chart (d) can draw a band? | B4 → operator at the batch | S-3, S-6 | yes (record) | Optional; text caption is honest without it. |
| OQ-B3-5 | Self-host a font? | operator | S-1 | yes (ADR) | No for launch. |
| OQ-B3-6 | OG image content: numberless wordmark + tagline, or a headline-number card? | operator | S-5, D1/D2 social preview | yes | Numberless. |
| OQ-B3-7 | Pin the exploration/selection records (full shrinkage forest) and the W4/W4x outcome + P4-C window records (heatmaps) in the batch? | B4 → operator | S-3, S-6 | yes (batch) | Yes (aligns with B2 OQ-4 and A1 REQ-LA-002). |
| OQ-B3-8 | Commit review PNGs, or JSON + hashes only? | operator | S-8 | yes | JSON + hashes; at most four PNGs. |
| OQ-B3-9 | Does `/reference/` render under the phase-2/phase-4 records or a new `PHASE_GATES` entry? | B4 | S-6 | no (unless a new gate) | Under phase-2 and phase-4 records. |
| OQ-B3-10 | Should A2's external record carry low − high paired effort diffs so chart (k) needs no site negation? | A2/B4 | S-6 | no | Yes. |
| OQ-B3-11 | Chart (h)'s flip-share domain 0–50 % vs REQ-XF-108's 0–100 % for rates — accept at the mock gate or use 0–100 %? | operator at the mock gate | S-2 | yes (gate) | 0–50 % labelled, since flip shares are diagnostics, not rates. |

## Spec requirements emitted

| ID | Requirement (candidate) | Rationale / source | OL | Acceptance |
|---|---|---|---|---|
| REQ-LB-201 | The site SHALL implement the F4 page map: existing §9.2 URLs plus `/reference/`, `/how-to-read/`, `/glossary/` and `/404.html`; new paths SHALL be recorded by the REQ-XF-114 dated note. | F4 | OL-05, OL-10, OL-11, OL-16 | `URL_MAP` test; links leg; dated note present |
| REQ-LB-202 | The primary nav SHALL be Findings · Experiments · External reference · Method · Spend · Data; phase pages SHALL carry a phase strip with disposition stamps; the footer SHALL link How to read, Glossary, Limits, Changelog, About. No nav label SHALL contain "HF … board". | F4; B1 F7 | OL-05 | page test; leg 7 |
| REQ-LB-203 | At ≤ 600 px the nav SHALL be a single horizontally scrollable labelled row; no JavaScript menu. | F4 | OL-05 | probe A1 at 390; CSS assertion |
| REQ-LB-204 | `/phase-2/` SHALL be the phase-2 overview (K1 headline, chart (a), summary cards to `fp/` sub-pages, integrity panel, Holm table) and SHALL NOT duplicate `/phase-2/fp/`'s tables. | F4; B1 REQ-LB-003 | OL-09 | page test; availability leg |
| REQ-LB-205 | Every results page SHALL follow the F5 order: header, Scope & caveats, page head with stamps, result blocks (headline → verbatim → details), one `h2` band per figure, history, calibration block; headings SHALL nest h1 → h2 → h3 without skips. | F5; a11y-static | OL-05, OL-12 | template test; a11y-static |
| REQ-LB-206 | Page-head kicker dates and gates SHALL come from the publication record (data-src spans), never from packet-inherited metadata. | F5; A1 REQ-LA-006 | OL-10 | provenance |
| REQ-LB-207 | The home page SHALL lead with the F6 hero, three findings cards (kicker, title, registered sentence, mini-chart, link + receipt), the four-step strip, an experiments list replacing "Channels"/"Readings", an external-reference teaser and the don't-claim list. | F6; Q-L1 | OL-05 (S6, S11) | home page test; budgets |
| REQ-LB-208 | Hero, card titles, CTAs and strip copy SHALL live in one generator-copy table scanned by the lexicon, `plain_banned` and leg 7; "every call receipted" and any "replicat*" form SHALL NOT appear on the site. | F6, F21 | OL-21, OL-23 | lexicon legs; mutation inserting each phrase fails |
| REQ-LB-209 | Any visible "HF … board/leaderboard" string (CTAs, titles, captions) SHALL be followed within 200 characters by A2's fixed external label or "different serving setup". | F6; REQ-XC-014 | OL-04, OL-11 | leg 7 |
| REQ-LB-210 | Charts SHALL be built on one chart kit (`hhsite/charts/`): a row-chart kernel, the closed mark vocabulary of F7, a two-render wrapper, a label placer and the figure envelope; geometry functions SHALL be registered in `derive.LAYOUT_FUNCS`. | F7; B1 REQ-LB-013 | OL-02, OL-05 | code audit; goldens |
| REQ-LB-211 | Every chart SHALL emit a wide (720-unit) and a compact (340-unit) render switched by one CSS media query at 600 px, except the heatmap, which scrolls in a labelled focusable region with a sticky task column. | F7, F3 | OL-05 | goldens per render; probe A8 |
| REQ-LB-212 | Rendered chart text SHALL be ≥ 13 px glyph height at 768/1440 and ≥ 12 px at 390; wide renders SHALL NOT scale above 720 CSS px. | F2, F7 | OL-05 | probe A7 |
| REQ-LB-213 | Chart geometry SHALL use integer arithmetic in tenths of a pixel (half-up) and `decimal.Decimal.log10` for log positions; no float formatting SHALL reach SVG output. | F3, F7 | OL-05, OL-24 | code audit; determinism leg; goldens |
| REQ-LB-214 | Width-critical chart labels SHALL be set in the mono stack and placed by a deterministic placer using a 0.6 em advance estimate, with collision fallback to a leader line or second row. | F7 | OL-05 | placer unit tests with colliding fixtures |
| REQ-LB-215 | Harnesses and arms SHALL be identified by monogram + name in every chart; no series token SHALL be used in the launch chart set; P4-C arms and exploration levels SHALL have registered monograms (`HB`, `V1`; `V1`…`V7`). | F7, F17; REQ-XF-103/104 | OL-05 | logos leg; token scan |
| REQ-LB-216 | Chart styling SHALL use CSS classes only (no inline `style`, no `<style>` in SVG, no `var()` presentation attributes in new components). | F3, F7; CSP | OL-05 | no-third-party/CSP; grep test |
| REQ-LB-217 | External (HF) data SHALL be drawn only in the outline register (hollow diamond, dashed whisker, own sub-row labelled "(external)") with A2's fixed label in the legend; no connector, shading or difference numeral SHALL link an HH mark to an HF mark. | F7, F8; REQ-LA-110/113 | OL-04, OL-11 | new external-styling sub-check; mutation adding a connector fails |
| REQ-LB-218 | A value whose absence predicate holds SHALL render as the absent glyph plus verbatim token in place of its mark; a missing interval SHALL print "no interval of its own", never a zero-width interval or a zero. | F7; B2 REQ-LB-106 | OL-09, OL-12 | absent-variant goldens; mutation (Pi $0 mark) fails |
| REQ-LB-219 | Every chart value label SHALL be `text.num` with `data-src`/`data-sha`; every mark SHALL carry `data-src`; the figure's data table SHALL repeat every value with provenance. | F7; REQ-XF-121 | OL-12 | provenance leg over SVG |
| REQ-LB-220 | Each chart SHALL have `role="img"`, `<title>` = figure title and `<desc>` = a generated value sentence matching the data table order; decorative icons SHALL be `aria-hidden="true"`. | F7, F2 | OL-05 | a11y-static; probe A6 |
| REQ-LB-221 | Chart numerals SHALL use the same integer-exact D-2 functions and governing-interval rule as the plain sentences on the page. | F7; B2 REQ-LB-104 | OL-12 | test comparing chart labels with sentence slots |
| REQ-LB-222 | Each component SHALL have committed goldens per render for the committed packets and one fixture per absence variant, byte-compared in CI; regeneration only via an explicit `--update-goldens` with a reviewed diff. | F7 | OL-24 | golden tests in the CI battery |
| REQ-LB-223 | Chart (a) SHALL follow F8: admission-order rows, HH outline/solid intervals with needles on fixed 0–100 %, HF sub-rows (high effort for P2; high/low beside `HB`/`V1` for P4-C) with the task-bootstrap interval; HF's Wilson interval only in the table, labelled HF's rule. | F8; A2 OQ-A2-4 | OL-04, OL-09 | goldens; provenance |
| REQ-LB-224 | Chart (a) SHALL render HH-only with a legend absence line until the external record is pinned. | F8, F20 | OL-11 | golden `dw-p2-hh-only` |
| REQ-LB-225 | Chart (b) SHALL follow F9: lexicographic task rows, k = 5 pips in replicate order with a redundant heat tint, HF's 3 diamonds plus infra-excluded counts in a separated external group, links to trial pages where they exist. | F9; REQ-XF-131; A1 REQ-LA-002 | OL-04, OL-09 | goldens; order-equality test; canary |
| REQ-LB-226 | Task rows SHALL NOT be sorted by outcome. | F9 | OL-05 | page test |
| REQ-LB-227 | Chart (c) SHALL be a dumbbell from pass^k (filled) to pass@k (ring) with a θ needle on 0–100 %; HF's k = 3 values SHALL NOT be co-plotted; P4-C SHALL show the "not computed by the packet" refusal. | F10; REQ-XF-108/112 | OL-05 | goldens |
| REQ-LB-228 | Chart (d) SHALL follow F11: symmetric Δ axis, exploration group (minimal mode now; all levels in id order once pinned, selected level boxed), confirmation group, history bound mark, one reading arrow with the callout "did not hold up on held-out tasks, as the design warned". | F11 | OL-05, OL-21 | goldens both modes |
| REQ-LB-229 | The optimism range SHALL be shown as its verbatim label text unless a committed structured field supplies numeric bounds; prose SHALL NOT be parsed into geometry. | F11 | OL-12 | code audit; test with the label-only fixture |
| REQ-LB-230 | Chart (e) for P4-C SHALL be the paired success / log-cost readout of F12 with the Δ and "descriptive" captions; P2 SHALL show a cost strip with unmetered arms as typed absences; the frontier SHALL refuse with fewer than two metered entries. | F12; REQ-XF-108/112; REQ-XD-224 | OL-05 (S9) | goldens; mutation plotting Pi at $0 fails |
| REQ-LB-231 | HF cost figures SHALL NOT be plotted on HH cost axes (different price basis). | F12 | OL-04 | external-styling sub-check |
| REQ-LB-232 | Chart (f) SHALL be a cumulative step line on a log USD axis with range bands and envelope rules, rendered only from the committed spend rollup's cumulative fields; with no rollup the page SHALL show K7 absent sentences and partial per-arm cost. | F13; A1 REQ-LA-010; B2 REQ-LB-133 | OL-10 (S8) | goldens from a rollup fixture; code audit (no summation) |
| REQ-LB-233 | Chart (g) SHALL be an HTML ordered list of the eight stations with gated stations marked, plus an instance table of phase × station → committed record, inside a figure envelope; a station without a record SHALL show a typed token. | F14 | OL-02, OL-10 (S3), OL-16 | golden fragment; provenance; links |
| REQ-LB-234 | Chart (h) SHALL draw each arm's rerun-flip interval as a floor band with swap-flip intervals over it and the verbatim flip label in the caption; harness excess SHALL be text only and SHALL NOT be described as a difference or separation. | F15; REQ-XF-112 | OL-05 | goldens; class words |
| REQ-LB-235 | Chart (i) SHALL render the gap per pair (descriptive interval) and ranked causes with measured shares (needles), evidence-class chips and settling experiments, only from `hh-gap-analysis/1`, with "descriptive; not causal" on every share. | F15; A3 F10/F11; B2 REQ-LB-132 | OL-04, OL-11 | goldens from a gap fixture; class words |
| REQ-LB-236 | Chart (j) SHALL render the P3 parity ladder (L1 pass, not parity evidence → L2 unavailable with scored/planned counts). | F15; A1 REQ-LA-015 | OL-03 | golden; record_banned lexicon |
| REQ-LB-237 | Chart (k) SHALL present HF and HH effort differences with one sign convention taken from the records (low − high recommended); the site SHALL NOT negate a packet value. | F15; A2 F9 | OL-04 | code audit; golden |
| REQ-LB-238 | `/how-to-read/` SHALL contain the F16 annotated specimen (fixture-labelled), the typed-absence table, the reading guide and the stamps legend; `/glossary/` SHALL render family-indexed entries with `#g-<id>` anchors from `glossary.json`. | F16; B2 REQ-LB-123/124 | OL-10 (S11), OL-16 | page tests; gloss leg |
| REQ-LB-239 | `tokens.css` SHALL add `--heat-0…5` pre-blended hex values in both themes (≤ 16 % ink over panel) and `test_tokens.py` SHALL assert `--ink-3` ≥ 3:1 and `--ink` ≥ 4.5:1 on every heat step. | F17; REQ-XF-102 | OL-05 | test_tokens |
| REQ-LB-240 | The identity SHALL keep system font stacks, the 6 px card radius and the existing palette; add `display-0` and the 20/40 px spacing steps; no categorical palette or new hue SHALL be introduced. | F17; REQ-XF-101/106 | OL-02 | CSS review; no-third-party |
| REQ-LB-241 | Breakpoints SHALL be 600 (chart render, nav row), 768 (vertical strips/pipeline), 1024 (findings grid), 1080 (12-column grid), with reflow at 320 px; motion SHALL stay at the existing 120 ms transitions and none under reduced motion. | F17; REQ-XF-137 | OL-05 | probe at 390/768/1440; a11y-static |
| REQ-LB-242 | The refreshed identity SHALL pass the operator's REQ-XF-101 mock-review gate on the specimen page and review shots before publication. | F17, F19 | OL-02, OL-24 | gate readout |
| REQ-LB-243 | Every page SHALL carry the F18 head set (unique title and description, canonical, absolute `og:url`/`og:image` with size and alt, `twitter:card=summary_large_image`, two `theme-color` metas) from `origins.json` `site_origin`; meta fields SHALL contain no result numerals. | F18; B1 REQ-LB-014 | OL-10 (S10) | new `meta` leg; mutation with a relative og:image fails |
| REQ-LB-244 | The build SHALL generate `sitemap.xml` (indexable pages only; `lastmod` only from publication records), `robots.txt` with the sitemap line and trial disallows, `404.html`, and a 180 px `apple-touch-icon.png`. | F18 | OL-10 | meta leg; determinism |
| REQ-LB-245 | `og.png` SHALL be rendered by `raster.py` with a hand-authored bitmap font (wordmark, tagline, URL; no result numerals), byte-stable over two builds. | F18; REQ-XF-107 | OL-10, OL-19 | determinism leg on PNG bytes |
| REQ-LB-246 | A review tool (`scripts/site/review/shoot.py`) SHALL screenshot every page at 390, 768 and 1440 px × light/dark × collapsed/expanded through an iframe harness (never `--window-size` below 500 px) and run the DOM probe; it reports `skipped(chrome_absent)` when no browser exists. | F2, F19 | OL-22 | tool self-test on a fixture page |
| REQ-LB-247 | The review SHALL pass criteria A1–A12 on every shot and the HF rubric (every dimension ≥ HF baseline; = 2 on phone layout, typed absences, receipts, weight, accessibility), recorded in `docs/build/reports/site-review/<date>-review.json` with PNG hashes. | F19 | OL-22, OL-05 | review record present and green |
| REQ-LB-248 | `site.js` SHALL open every `<details>` when the URL hash is `#open=all` (review and reader convenience), without new inline script. | F19 | OL-22 | probe A11; CSP unchanged |
| REQ-LB-249 | Components whose inputs are not yet pinned SHALL land behind designed absent states with fixture goldens, and SHALL flip on only through the batched publication gate. | F20; B1 F8 | OL-24 | goldens; availability leg |
| REQ-LB-250 | The HF external sub-check SHALL fail any element sourced from an `hh-external-reference/1` path that lacks the `ext-` class or sits outside a row labelled "(external)". | F8; REQ-XC-014 | OL-04 | mutation test |
| REQ-LB-251 | No chart SHALL show A1 F19's cross-window HH-native vs original comparison or any unpinned record's values. | F9; A1 REQ-LA-013 | OL-23 | claims-traceability check |

## Handoff

- **Dependencies resolved.** A1 (claims register, do-not-claim list, per-task order, spend facts), A2 (matched-task rates, intervals, method differences, record shape), B1 (anatomy, legs, pin rules, chart contract), B2 (sentences, precision, disclosure, glossary) were consumed; A3's in-progress F10/F11 informed chart (i).
- **For B4:** pin (or decide not to pin) the outcome/window, exploration/selection, external-reference, gap and spend-rollup records in one batch (F20); decide `/reference/`'s gate (OQ-B3-9); consider a structured optimism field (OQ-B3-4); add low − high paired effort diffs to the external record (OQ-B3-10); register the P4-C arm monograms.
- **For C3/E2:** use the same eight pipeline station names (F14); X-thread chart images come from the review tool at the launch commit (F18/F19); hero and finding wording per F6 once the operator rules (A1 OQ-1, B2 OQ-1/OQ-2); avoid "every call receipted" and "replicat*" in launch copy for cross-surface consistency.
- **For D2:** the OG image can serve as the GitHub social preview (OL-19).
- **For H1:** tickets S-1…S-8 (F22); conflicts 1–9 (F21); the REQ-XF-114/-108 dated-note needs (new pages; only if a bar form is chosen); the mock-review gate (OQ-B3-1).
- **Conflicts with other notes:** A1's "did not replicate" form vs B2's `plain_banned` (F21-1); the brief's hero, optimism-band, waterfall and scatter wordings (F21-2…5).
- **Proposed follow-up rows:** none.
- **Capability/portfolio disposition changes:** none; no evidence class or token is raised or lowered.
- **Scratch:** `/tmp/hh-B3/` (prototype generator and pages, screenshots, harness, probe, reference captures). No scratch worktree was created; the temporary `http.server` was stopped; nothing outside this note was written in the repository.
