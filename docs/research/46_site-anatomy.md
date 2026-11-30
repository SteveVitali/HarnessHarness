# 46_site-anatomy — Site generator and checker anatomy; root causes of audit findings S1–S12
Stream: B
Researched: 2026-11-29 (inspection and runs 2026-11-29T19:12Z–19:47Z)
Author: Devin fresh-context subagent (launch program row B1)
Ledger rows covered: B1
Repository baseline: 844f199d (worktree `claude/launch-spec`; untracked launch-program files only; checks were run in a scratch detached worktree `/tmp/hh-B1/wt` at 844f199d, removed before closing)
Confidence overall: high (root causes reproduced on a local public build that is byte-identical to the deployed site; one feasibility probe executed in scratch)

## Scope and method

I read the brief (§3 audit §1.2 S1–S12, §4 handoff, §6 guardrails), the ledger row B1 and its execution contract, CONVENTIONS, the outline trace, root/`docs`/`crates` AGENTS.md, then every file under `scripts/site/` (bounded reads for `sitepages.py` 131 KB and `project.py` 70 KB), `scripts/check-site.sh`, `scripts/check-publication.sh`, `scripts/claims-lexicon.json`, `.github/workflows/pages.yml`, the site steps of `.github/workflows/ci.yml`, `docs/results/publication/*` and experiments-spec §8.8/§9 (bounded). I built both profiles to `/tmp/hh-B1/`, fetched the live site read-only, ran every site check and unit battery in a scratch worktree, and ran one scratch-only feasibility patch (F26). Nothing was written in the repository except this note. No spend; the only external reads were GitHub Pages GETs and the HF Hub dataset API/file GETs.

Line locators below are at 844f199d.

---

### F1 — Module map of the generator
Claim: The site is a stdlib-only, two-stage generator — `project.py` projects named packets into the committed `hh-site-data/1` layer, `sitepages.py` renders HTML from that layer through `pages.shell` and `components` — gated by `publication.py` records.
Status: VERIFIED
Evidence kind: source inspection
Evidence:
| Module | Responsibility | Key symbols (file:line) | Pinned by |
|---|---|---|---|
| `scripts/site/build.py` | CLI: `--emit` (write site-data), `--check` (drift), `--out DIR [--profile]` (render) | `emit_bodies` :51, `run_emit` :83, `run_check` :92, `load_publications` :110 (refuses a head record that does not pin the current set), `run_out` :138 | `test_sitedata` (canonical/inputs legs), check-site drift + determinism legs |
| `hhsite/packets.py` | Loads `config/inputs.json` (never globs), sha256, JSON-pointer resolve, the X-07 seal | `FIXTURE_GATED_SCHEMAS` :40 (admits gated schemas only as `fixture:true` or `frozen:true` + `freeze.state=="frozen"`), `Input` :49, `load_inputs` :134, `inputs_digest` :158 (path+schema+sha over all inputs) | `test_sitedata` inputs leg, `test_phase34` seal leg |
| `hhsite/values.py` | Value/text/absent objects, envelope, schema validate, canonical JSON, hygiene | `ABSENT_STATES` :28, `_HYGIENE_RE` :32, `value` :63, `text` :85, `absent` :96, `derived` :117, `canonical` :158 | `test_sitedata` absent/hygiene legs, mutation (u) |
| `hhsite/project.py` | Per-file projections; `FILES` map :1603 names which inputs feed which site-data file | `phase1` :158, `spend` :410, `method` :464, `claims` :540, `tfp` :878, `_tree` :1086, `phase3` :1191, `_p4c` :1412, `phase4` :1475, `trials_fp` :1510 | drift leg; `test_phase2/2b/34/4c` |
| `hhsite/derive.py` | Closed derivation registry D-1…D-8 + AST code audit | `DERIVATIONS` :149, `EXPECTED_IDS` :162, `LAYOUT_FUNCS` :169, `audit_source` :220 | `test_sitedata` registry/derivation-units/formatter legs |
| `hhsite/components.py` | Stamps, interval needle, cost axis, frontier, skeleton, absent block, calibration block, figure envelope, receipt rail, provenance attrs | `stamp` :51, `interval_svg` :78, `receipt_rail` :154, `absent_block` :207, `calibration_block` :226, `prov_attrs` :238, `figure` :261, `cost_axis_svg` :280, `frontier_svg` :327 | `test_site` (component guards), `test_sitedata` figures leg, golden `golden/fp-frontier.svg`, `golden/fp-band.html` (`test_phase2` :263) |
| `hhsite/pages.py` | `URL_MAP` (§9.2 paths with their absent tuples) :45, `CSP` :24, `THEME_INIT` :19, `NAV` :28, `shell` :94 (head/meta/header/banner/footer), mock pages | `shell` emits `<title>`, `description`, CSP meta, `og:title`, relative `og:image` :129–134 | golden `golden/all-absent.manifest` (`test_site`), `test_tokens` |
| `hhsite/sitepages.py` | Real pages for both profiles and the profile gating | `source_commit` :59, `_val_table` :122, `_receipt` :132, `_calib` :140, `_labels` :152, `home_page` :216, `phase1_page` :335, `method_page` :580, `spend_page` :624, `leaderboard_page` :1072, `_fp_withheld_page` :1905, `phase3_page` :2009, `_ppm_cell` :2115, `_p4c_section` :2159, `_p4c_completion_section` :2348, `phase4_page` :2365, `_public_scan` :2489, `build` :2507 | `test_sitepages`, `test_phase*`, goldens `tests/golden/phase3-{equivalent,inconclusive,withheld-l1}.html` (`test_phase34` :215), `golden/p1-tasks-grid.html` (`test_phase2b` :263) |
| `hhsite/publication.py` | `hh-site-publication/1` validator, pins, manifest rows | `PHASE_GATES` :46, `record_digest` :73, `validate` :87, `load_dir` :233, `pin_errors` :279, `checked_pin_errors` :302 | `check-publication.sh`, `test-check-site.sh` publication legs, `test_phase4c` gate leg |
| `hhsite/publication_relocations.py` | Hash-bound relocation views for historical records whose input paths moved (`relocations/2026-11-19-l1.json`, `2026-11-20-flip-l1.json`) | `verify_record` :38, `load` :51, `relocated_inputs` :88 | `test_publication_relocations.py` (32 unittest cases; in CI) |
| `hhsite/raster.py`, `tokparse.py`, `contrast.py` | Stdlib PNG writer (favicon 64², OG 1200×630 glyph on `--paper`), token parser, WCAG ratio | `og_png` raster.py:80 | `test_tokens.py` (40 pairs), `test_site` determinism |
| `build_mock.py` | Mock/all-absent build; `tree_sha256` used by `sitepages.tree_sha256` | :32, :57 | `golden/all-absent.manifest` |
| `config/inputs.json` | 18 named inputs (8 phase-1, 4 phase-2 of which 3 fixtures, 3 phase-3, 3 phase-4) | p2 fixtures `p2-pilot`, `p2-quote`, `p2-index` :59–81 | publication pins |
| `config/harnesses.json`, `config/origins.json` | Monograms; declared origin set (`asset_origins: []`, `dataset_origins: []`, `dataset_hosts: ["huggingface.co"]`) | — | logos, no-third-party, hygiene legs |
| `assets/` | `tokens.css` (both themes, 8-slot series), `site.css` (15,108 B), `site.js` (theme toggle + pre-rendered variant toggles), `viewer.js` (dormant transcript viewer), `glyphs.svg`, `favicon.svg` | — | budgets, a11y-static |
| `fixtures/` | Phase-1/2/3/4 presentation fixtures (incl. `phase2-fp-results.json`, `phase2-fp-sealed.json`) | — | test batteries |
Retrieved: 2026-11-29T19:12Z–19:46Z
Implication for the spec: Every redesign change lands in one of three places: a projection in `project.py` (site-data regenerates; no pin change), a renderer in `sitepages.py`/`components.py` (no site-data change), or `inputs.json` (pin change → publication gate). The spec should classify each launch ticket by which of the three it touches.
Outline delta: CONFIRMS OL-05, OL-24 — anatomy as the audit and handoff described, with corrections in F10–F21.
Limitations: Function-level coverage of every test leg was read from docstrings and spot checks, not exhaustively.

### F2 — Builds are deterministic, write only to `--out`, and the live site equals the local public build byte-for-byte
Claim: `build.py --out DIR --profile public|internal` writes nothing in the repository, and the deployed Pages site is byte-identical to a local public build at 844f199d.
Status: VERIFIED
Evidence kind: recorded execution
Evidence: `python3 scripts/site/build.py --out /tmp/hh-B1/pub --profile public` → "63 page(s) … tree sha256 4ee43843dff4…"; `--profile internal` → 63 pages, tree sha256 `4073ff61e84b…` (Python 3.15.2, macOS). `git status --porcelain` before/after identical. `build.py` writes the repo only under `--emit` (`run_emit` :83). `curl` of 12 live pages (`/`, `/phase-1/`, `/phase-2/`, `/phase-2/fp/`, `/phase-3/`, `/phase-4/`, `/method/`, `/spend/`, `/data/`, `/about/`, `/limits/`, `/changelog/`) all HTTP 200; `cmp` against `/tmp/hh-B1/pub/…` → all IDENTICAL. Both builds share packet-set digest `sha256:fc3de4a0b5ea…` (18 files).
Retrieved: build 2026-11-29T19:14:37Z; live fetch 2026-11-29T19:18:48Z
Implication for the spec: Every S-finding is a deterministic generator defect reproducible offline; no Pages-environment difference is involved (this corrects the audit's S2 hypothesis — F11). The deploy acceptance can be "local public build tree sha256 == deployed tree".
Outline delta: CORRECTS OL-10 — no environment-specific causes.
Limitations: Pages job logs were not inspected; equality of the 12 pages is shown, the other 51 pages were not fetched.

### F3 — Checker and CI coverage: 15 legs green on both profiles; the public profile, `check-publication.sh` and most unit batteries are outside `ci.yml`
Claim: `check-site.sh` implements 15 legs (§9.4's fourteen plus `logos`), all green on both profiles at 844f199d, but CI runs only the internal profile; the public profile is checked only inside `pages.yml` after merge.
Status: VERIFIED
Evidence kind: recorded execution + source inspection
Evidence: Legs (check-site.sh): lexicon :305, conditional :341, intervals :373, ranks :417, availability :454, provenance :573, labels :670, no-third-party :789, a11y-static :843, links :917, budgets :973, determinism :1005, drift :1029, hygiene :1046, logos :1095. Runs in `/tmp/hh-B1/wt`: `bash scripts/check-site.sh --profile internal` → "OK — 15 leg(s) green" (33 s); `--profile public` → "OK — 15 leg(s) green" (37 s); `bash scripts/check-publication.sh` → "OK — 14 record(s); manifest rows and checklist present (nothing published until GATE-G22)"; `bash scripts/ci/test-check-site.sh` → rc 0, 35 ok lines, 0 FAIL (1,098 s); `bash scripts/ci/test-check-pages-workflow.sh` → rc 0, 12 ok. CI (`ci.yml`): "CI scripts self-test" runs `test-check-site.sh`, `test_publication_relocations.py`, `test-check-pages-workflow.sh` (:122–124); "Results site build" runs `check-site.sh` and `--head` with no `--profile` (:202–205, i.e. internal). No workflow invokes `check-site.sh --profile public` except `pages.yml` ("Check the public profile", after build, before deploy), and none invokes `check-publication.sh`, `test_site.py`, `test_sitedata.py`, `test_sitepages.py`, `test_phase2*.py`, `test_phase34.py`, `test_phase4c.py`, `test_fp_seal.py` (grep over `.github/workflows/*.yml` and `scripts/ci/*.sh`). `test_tokens.py` runs indirectly inside the a11y-static leg.
Retrieved: 2026-11-29T19:17:10Z (internal), 19:17:47Z (public), 19:23:54Z (mutation battery start)
Implication for the spec: A PR that breaks the public build passes CI and fails only at deploy (the stale site stays up); REQ-XF-117's "tested on both CI operating systems" is met only by the internal check. The launch should add the public profile, `check-publication.sh` and the unit batteries to the `ci-mode: both` site step (REQ-LB-018).
Outline delta: EXTENDS OL-24 — CI gap.
Limitations: The mutation battery was run once on macOS only.

### F4 — The provenance leg's "raw-verbatim" rule is narrower than the handoff states
Claim: The provenance leg checks that every `data-src` resolves and its `data-sha` matches the packet, but compares displayed text only for elements with `class="num"`, against the D-1/D-2-formatted value (`_fmt_value`), not the raw packet value; text spans and numbers outside `data-src` spans are not compared.
Status: PARTIALLY VERIFIED (handoff §1 "every number … must carry the packet's raw value verbatim")
Evidence kind: source inspection + recorded execution
Evidence: check-site.sh :573–668. Part (a) checks committed site-data `v`/`text` equals the resolved packet value. Part (b) for rendered elements: `want = o["text"]` if a text object else `sp._fmt_value(o)`; then `if is_num and want and want != "—" and want not in text: bad…` (:660). `is_num` is `"num" in class` (ProvParse :176). `_fmt_value` (sitepages.py:82) formats `micros_usd` via D-1/D-2 and `ppm` via D-2, and returns `str(v)` for any other unit. Because `project._tree` (:1086) projects every packet integer as unit `"count"` (site-data census: 491 `count`, 109 `ppm`, 51 `micros_usd`, 22 `ms`, 18 `flag`), most ppm members must show their raw integer in the text — which is why `_ppm_cell` (sitepages.py:2115) appends "(N ppm)" ("the provenance leg needs the raw value in the displayed text"). Recorded probe: rewriting the §8.8 confirmatory statement inside its `data-src` span tripped only `determinism`, not `provenance` (F5).
Retrieved: 2026-11-29T19:30Z
Implication for the spec: A plain-language sentence whose numbers sit in `class="num"` spans is checkable today only if each number's formatted text contains `_fmt_value(o)`; prose and label text under `data-src` is not compared. B2 must either (i) project ppm members with unit `ppm` so the D-2 percent is the compared form (REQ-LB-017), and (ii) extend the leg to compare text spans byte-for-byte (REQ-LB-019), or explicitly accept the gap.
Outline delta: CORRECTS OL-08 (handoff §1) and EXTENDS OL-12.
Limitations: I did not enumerate every number rendered outside a `data-src` span; examples include figure "How to read this" strings ("30 × 1 (R=1)", sitepages.py:388) and constants.

### F5 — The "verbatim-pinned §8.8 language" is pinned by a non-CI test and by the determinism leg, not by the provenance leg
Claim: The §8.8 two-statement claims render byte-verbatim with provenance (`test_phase4c.leg_claims`), but `check-site.sh` alone does not detect a generator-side paraphrase; the existing "fabricated statement fails check-site" mutation passes only because the determinism leg fails on any post-render edit.
Status: PARTIALLY VERIFIED (handoff §2 "verbatim-pinned by the check suite")
Evidence kind: recorded execution + source inspection
Evidence: `_p4c_section` renders `_span(cl["statement_confirmatory"])` (sitepages.py:2291) — a text span without `class="num"`. `test_phase4c.leg_claims` asserts the packet strings and pointers are present; `leg_mutations` (a) replaces the statement in a caller-built tree and asserts only `rc != 0`. Probe: same replacement in `/tmp/hh-B1/mut/phase-4/index.html`, then `bash scripts/check-site.sh . /tmp/hh-B1/mut` → the only failure was "FAIL [determinism] byte differences: phase-4/index.html". `test_phase4c.py` is not run by CI (F3).
Retrieved: 2026-11-29T19:31Z
Implication for the spec: Coexistence of a plain-language layer with the verbatim statements needs an explicit checker pin: the statement strings present byte-for-byte on `/phase-4/` in public, with data-src, as a check-site leg (or a text-span provenance comparison), and mutation tests that assert the failing leg's name (REQ-LB-019). Until then "don't paraphrase" is a convention guarded by a test outside CI.
Outline delta: CORRECTS OL-08; EXTENDS OL-12.
Limitations: One mutation probed; a generator-side paraphrase was reasoned from code, not executed.

### F6 — The D-registry and code audit are as described, with documented bounds
Claim: `derive.py` holds exactly D-1…D-8; `test_sitedata.leg_registry` fails if the key set differs, and `audit_source` flags `Sub/Pow/Add/Mult` (non-string), constant `Div/FloorDiv/Mod`, `AugAssign` and aggregate calls outside the registry, skipping layout modules and allowlisted functions.
Status: VERIFIED (with bounds)
Evidence kind: source inspection + recorded execution
Evidence: `DERIVATIONS` derive.py:149 (D-1 `ppm_to_percent`/`to_micros`/`usd_str`; D-2 `fmt`/`fmt_interval`; D-3 `order`; D-4 `counts`; D-5 `pareto`; D-6 `ratio` fixed 2 dp; D-7 `member`; D-8 `fmt_time`); `EXPECTED_IDS` :162; `LAYOUT_MODULES = {raster, tokparse, contrast, pages}` :167; `LAYOUT_FUNCS` :169 includes `interval_svg`, `cost_axis_svg`, `frontier_svg`, `receipt_rail`, and (2026-11-28) `sitepages._prob_str`, `sitepages._ppm_cell`; `_arith_risky` :202 documents that a bare identifier `a / b` is not caught. `test_sitedata.py` leg_registry :121 ("closed list D-1…D-8"; code-audit; `sum()/len()` mutation). Run: `python3 scripts/site/tests/test_sitedata.py` → OK (18 ok lines).
Retrieved: 2026-11-29T19:19Z
Implication for the spec: (1) New chart geometry goes in `components.py` and is registered in `LAYOUT_FUNCS` (precedent R6.20). (2) "40% cheaper" is `1 − ratio`: D-6 yields "0.60" only; a percent-change display is new arithmetic and needs a new derivation, which changes `EXPECTED_IDS` and amends REQ-XF-118's closed list (dated note/ADR) (REQ-LB-024). (3) The audit is a heuristic, not a proof; it is not in CI.
Outline delta: CONFIRMS OL-08 (handoff §3), EXTENDS OL-12.
Limitations: The audit was not mutation-tested beyond the shipped leg.

### F7 — Claims lexicon and labels leg constrain the launch wording
Claim: `scripts/claims-lexicon.json` is the single phrase source (banned 15, record_banned 7, site_banned 19 incl. "winner", "statistically tied", "no difference", "same performance", bare "leader"; 5 conditional forms; `site_required` labels per page prefix), applied word-bounded and case-insensitively to every visible string, attribute and site-data string.
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence: lexicon file (147 lines); `banned_hits` check-site.sh:206 uses `\b<phrase>\b`; leg 1 :305 exempts only `BAND_LABEL_FIXED` and `P4C_FAMILY_LABEL`; leg 7 :670 requires "internal record; not outside-verified" on every page, `RESULT_LABELS` on home/phase-1/limits, `site_required` entries on `phase-2/fp/`, `phase-3/`, `phase-4/` (first-pass label; pipeline; baseline; finite-manifest; OFAT; W; catalog window), the REQ-XC-014 HF rule (an "HF/Hugging Face" mention followed within 200 chars by board/leaderboard/figure must carry "external prior" or "different serving setup"), REQ-XD-003 extrapolation phrases, REQ-XH-022 reserved spellings (`\bS[056789]\b|\bG[1-9]\b`), REQ-XF-112. Probe (Python `re`): "the winner's curse shrinkage" hits `winner`; "a three-harness tie" hits nothing; "tied" requires "95% interval covers 0" in the same sentence; "leaderboard" does not hit `leader`. REQ-XD-224 (spec :1752) bars any "no-worse" cost claim without an admitted method.
Retrieved: 2026-11-29T19:40Z
Implication for the spec: The Q-L1 findings' informal names cannot appear on the site verbatim: "winner's curse" is site-banned (and a bare `S5`/`G9` token anywhere fails leg 7); "same accuracy" is a no-worse claim under REQ-XD-224. B2/E2 must use packet-supported forms (e.g. "exploration estimate +4.5 pp; held-out Δ −0.5 pp, 95% interval includes 0") or amend the lexicon by ADR (REQ-LB-023). Note the audit IDs "S1–S12" themselves would trip REQ-XH-022 if rendered.
Outline delta: EXTENDS OL-12, OL-21, OL-23.
Limitations: README and docs use `check-position.sh` (banned + record_banned only); site_banned does not apply there (row C1).

### F8 — Publication pin rules: what forces a new record
Claim: The public build renders a phase only when the head of that phase's supersession chain pins exactly the current `inputs.json` entries for that phase (path + sha256); site-data and renderer changes never affect pins.
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence: `build.load_publications` :110 skips superseded records (by `supersedes`) and raises `Refusal` (exit 2) on any head-record mismatch; `publication.pin_errors` :279 compares `{path: sha256}` of `current_inputs` with `i.phase == phase` to `record["inputs"]` both ways; `validate` :87 requires schema, filename `<phase>-<YYYY-MM-DD>[-flip].json` with matching `recorded_at`, a gate row naming a `PHASE_GATES` gate (:46 — phase-1 GATE-G22; phase-2/3 GATE-G31; phase-4 G31/G38/G39) and a readout naming it, `pages[]` covering `/<phase>/`, `inputs_digest == record_digest(inputs)` (:73, path+sha only — distinct from `packets.inputs_digest`, which adds schema and covers all inputs), `labels.outside_verified: false`, evidence class in the vocabulary, dataset refs when public, and a same-phase, not-newer `supersedes`. `check-publication.sh` adds "a second record for a phase must supersede". Heads today: phase-1 `phase-1-2026-11-09`, phase-2 `phase-2-2026-11-20-flip` (pins p2-fp `1b011728…` plus the three fixtures), phase-3 `phase-3-2026-11-20-flip`, phase-4 `phase-4-2026-11-28` (p4-fp, p4c-confirm, p4c-confirm-completion; GATE-G39). Public `published` set in `sitepages.build` :2518 is every record's phase.
Retrieved: 2026-11-29T19:25Z
Implication for the spec: Input-set changes (new HF external-reference packet, spend/settlement records, prereg packets, dropping the p2 fixtures) each require a new record for the affected phase(s) → batch them into one publication gate (brief §3 §6). A new *phase* name (e.g. an "external" page family) also needs a `PHASE_GATES` entry and a manifest gate row. Projection/renderer fixes (S1–S7, S9–S11 as scoped below) need no new record.
Outline delta: CONFIRMS OL-24.
Limitations: The relocation path (`checked_pin_errors` :302) was read, not exercised beyond its unittest run.

### F9 — Unit-battery results: one stale failure on main
Claim: All site unit batteries pass except `test_phase4c.py`, whose gate leg still expects the phase-4 head record to pin `{p4-fp, p4c-confirm}` although the 2026-11-28 head adds `p4c-confirm-completion`.
Status: VERIFIED
Evidence kind: recorded execution
Evidence: in `/tmp/hh-B1/wt` (Python 3.15.2): `test_fp_seal` rc 0 (5 ok); `test_phase2` rc 0 (14 ok); `test_phase2b` rc 0 (9 ok); `test_phase34` rc 0 (12 ok, 127 s); `test_phase4c` **rc 1** — "FAIL [gate] head record inputs != {p4-fp, p4c-confirm}" (9 ok, 1 FAIL; test_phase4c.py:165–171); `test_publication_relocations` "Ran 32 tests … OK"; `test_site` rc 0 (17 ok); `test_sitedata` rc 0 (18 ok); `test_sitepages` rc 0 (8 ok); `test_tokens` rc 0 ("40 token×surface pairs, all above floor").
Retrieved: 2026-11-29T19:19:10Z–19:23Z
Implication for the spec: The failure went unnoticed because the battery is not in CI (F3). The launch's first site ticket should repair this leg (head = latest record; set includes the completion input) and put the batteries in CI (REQ-LB-018).
Outline delta: EXTENDS OL-24.
Limitations: Single run, macOS only.

### F10 — S1 root cause: the public `fp_live` gate is hard-coded off, and `/phase-2/` has no builder in either profile
Claim: The public phase-2 pages are absent because `sitepages.build` sets `fp_live = (not public) and …` regardless of the phase-2 record, and `/phase-2/` is not in the renderer map at all, so it falls back to `URL_MAP`'s absent tuple in both profiles; `FIXTURE_PAGES` at sitepages.py:818 is dead code.
Status: VERIFIED (corrects the audit's attribution)
Evidence kind: recorded execution + source inspection
Evidence: sitepages.py:2524 `fp_live = (not public) and "p2-fp" in {i.id for i in inputs}`; :2527 `p2_live = fp_live and {"p2-pilot","p2-quote","p2-index"} <= ids`; :2614 every `P2_FP_PATHS` (:815) page renders `_pub_absent_page` ("not yet published — publication gate pending") when `not p2_live`. `real` (:2582–2601) has no `"phase-2/"` key, so the `elif absent:` branch (:2644) emits `_absent_page` with `URL_MAP`'s `("not_yet_available", "comparative-quote/1", "FP-S")` (pages.py:52) — the internal and public `/phase-2/` text is identical ("Not yet available · awaits schema comparative-quote/1 · gate FP-S"). `grep FIXTURE_PAGES` finds only its definition (sitepages.py:818) and an unrelated check-site constant (check-site.sh:1065). Home channels: in **public** all P2–P4 channels are overridden to "first pass — landed W4 · published — GATE-G31" / "first pass + P4-C confirm · published — GATE-G38" (:252–265; the deployed home shows these). The hard-coded "Not yet available · awaits the FP-S gate" states (:239–250) appear in the **internal** profile only. The internal `/phase-2/fp/`, `/frontier/`, `/noise/`, `/tasks/` all render the same `_fp_withheld_page` tree dump (`leaderboard_page` :1077 takes that route because `tfp.json` carries `verbatim_structure` — `project.tfp` :885 routes any packet lacking `/tasks`, which the executed W4x packet lacks). Why the checker stays green: the availability leg's public predicate only tests for the string "publication gate pending" (check-site.sh:552–561), and `/phase-2/index.html` carries the generic absent block instead; `test_phase2.leg_public` (:248–258) *asserts* the fp pages are publication-pending.
Retrieved: 2026-11-29T19:20Z
Implication for the spec: Minimal fix (no pin change): gate the frozen-packet pages (`/phase-2/`, `/phase-2/fp/`, `frontier/`, `noise/`, `tasks/`) on `p2-fp` frozen + a phase-2 record, keep fixture-backed `pilot/`, `quote/`, `fp/trial/` internal-only (they would trip `_public_scan`'s "fixture ·" refusal), add a `/phase-2/` overview builder, invert `test_phase2.leg_public` for the frozen config, and harden the availability leg so a pinned phase's overview may not render any absent block (REQ-LB-001…003). A real leaderboard/frontier/noise render needs a projection of the packet's per-arm fields into the leaderboard template (site-data change only); a per-task grid needs task identities the packet does not carry (`tranche` = `{id, k:5, state, tasks:10}`; `seed_material.cells` is unlabelled) → new input → pin change (A1/B4). Dropping the fixtures is a phase-2 pin change.
Outline delta: CORRECTS OL-09 — the cause is the build gate and the missing builder, not `FIXTURE_PAGES` or the public home channels.
Limitations: Leaderboard/frontier semantics over three arms (band membership, Pareto) were not validated against the executed packet's fields.

### F11 — S2 root cause: `source_commit` is passed `scripts/`, not the repository root
Claim: Every build, everywhere, shows `unavailable{no .git}` because `build()` calls `source_commit(site_root.parent)` where `site_root` is `scripts/site`, so the reader looks for `scripts/.git`; worktree `.git` files are a secondary failure mode.
Status: VERIFIED (corrects the audit's hypothesis)
Evidence kind: recorded execution
Evidence: sitepages.py:2547 `site_root = Path(__file__).resolve().parent.parent` (= `scripts/site`), :2558 `commit = source_commit(site_root.parent)` (= `scripts`). Probe: `source_commit(<wt>/scripts)` → `unavailable{no .git}`; `source_commit(<wt>)` (worktree; `.git` is a file "gitdir: …") → `unavailable{no .git}`; `source_commit(~/MetaHarness)` (ordinary repo) → `85a3960640b5`, equal to `git rev-parse HEAD`. `pages.yml` uses `actions/checkout@3d3c42e5…` (an ordinary `.git` directory), so the root would resolve there; site-data carries no commit (it is computed at render). `_receipt` (:132) and `phase1_page` (:348) build `https://github.com/SteveVitali/HarnessHarness/blob/<commit>/<path>` links unconditionally. The links leg strips the commit segment before checking the path (check-site.sh:943), so `blob/unavailable{no .git}/…` passes.
Retrieved: 2026-11-29T19:21Z
Implication for the spec: Fix = repo root + `git rev-parse HEAD` (stdlib `subprocess`) → `GITHUB_SHA` → typed absent with **no link**; tests for a worktree `.git` file and no `.git`; the links leg must require a 7–40-hex commit segment (REQ-LB-004, -005). Renderer-only; no pin change. Calibration block and receipts change on every page (tree sha changes; no goldens pin the commit — `all-absent.manifest` is the mock build).
Outline delta: CORRECTS OL-10 (S2).
Limitations: The probe of the Pages-checkout path is inferential (normal-checkout behaviour shown on a local repository).

### F12 — S3 root cause: `method.json` hard-codes four absent sections
Claim: The Method page's "no pre-registration packet", "L1 gate not reached", "no scan packet" and "no results packet" are generator constants in `project.method`, which consumes only two phase-1 inputs.
Status: VERIFIED
Evidence kind: source inspection
Evidence: project.py:482–513 (`absent("not_yet_available", awaits="comparative_protocol/1", gate="FP-PREREG", reason="no pre-registration packet")`, and likewise `hh-l1-conformance/1`/G-L1, `answer-scan/1`/FP-RESULTS, `hh-comparative-results/1`/FP-RESULTS); `FILES["method.json"] = (method, ("s4-repairs", "deviations"))` :1610. `method/` is in `PHASE1_PATHS` (sitepages.py:2476) — gated on the phase-1 record only.
Retrieved: 2026-11-29T19:27Z
Implication for the spec: Sections can be filled without a pin change from inputs already pinned: L1 from `p3-l1`; scan coverage from `p2-fp` per-arm `integrity` (detector `answer-scan/1`, `coverage_ppm`); missingness from `p2-fp` completion and `p4c*` population; pre-registration references from `p4c*` `prereg`/`input_manifest` (already projected into `phase4.json`). Rendering the prereg packets themselves (`2026-11-10-fp-prereg.json`, `2026-11-24-fp-p4c-prereg.json`) or the scan records adds inputs → pin change. Because `method/` is phase-1-gated, each section must gate on its own phase's record in public (REQ-LB-006).
Outline delta: CONFIRMS OL-10 (S3).
Limitations: Whether each committed packet carries freeze-time vs first-outcome-time (REQ-XF-114's hub content) was not checked.

### F13 — S4 root cause: section order in `phase4_page`, and the completion packet itself carries the parent's `recorded_at`/`ticket`
Claim: The executed 11-26 fold renders first because `phase4_page` calls `_p4c_section` before `_p4c_completion_section`; the "recorded 2026-11-26 · ticket 333_R7.6" label on the completion block is the completion packet's own verbatim fields, inherited from emitter constants — not a projection bug.
Status: VERIFIED (corrects the audit's "shown with the parent's fields")
Evidence kind: source inspection + recorded execution
Evidence: sitepages.py:2427–2428 order; `_p4c_section` meta line (:2281) renders `c["recorded_at"]`, `c["ticket"]`; `project._p4c` (:1412) reads `/recorded_at`, `/ticket` from whichever packet it is given (`phase4` :1487 passes `p4c-confirm-completion`). The committed `2026-11-28-fp-p4c-confirmation-completion.json` has `recorded_at "2026-11-26"`, `ticket "333_R7.6"`; `crates/hh-runner/src/fp_p4c_fold.rs:59` `TICKET = "333_R7.6"`, :61 `RECORDED_AT = "2026-11-26"`. Its claims: `statement_confirmatory` "… V1 — not confirmed; interval includes 0"; V1 θ 464,865 ppm vs baseline 470,270; Δ −5,405 ppm; fm interval [−68,863, +59,517]; cost rows 6,321,070 vs 10,597,576 µ$. The publication record `phase-4-2026-11-28.json` has `recorded_at "2026-11-28"`, gate row GATE-G39. Rendered public `/phase-4/` heading order: "Second pass — P4-C held-out confirmation" → … → "Amended fold — completion window (post-hoc)" → "First pass". Raw ppm/JSON-pointer clutter follows from F4/F22 (`_tree` count units; `_tree_table` dumps).
Retrieved: 2026-11-29T19:29Z
Implication for the spec: Reorder (completion first, labelled post-hoc GATE-G39, executed fold beneath as history); show the completion's dating from its publication record (a committed record the build already loads), and keep the packet's `recorded_at`/`ticket` visible as "packet field (inherited emitter constant)" — never rewritten (REQ-LB-007). Fix the emitter for future amended folds (REQ-LB-008). No pin change.
Outline delta: CORRECTS OL-10 (S4).
Limitations: Whether a dated note should record the inherited fields against the frozen packet is an A1/operator question.

### F14 — S5 root cause: the producer concatenates the first-pass label into every packet label; the site then adds it again
Claim: Each frozen P2/P4 packet's six `labels.*` strings already end with " — first pass — capability demonstration …; not leaderboard-comparable"; the site renders them verbatim and also appends `FIRST_PASS_LABEL` and four more constants, giving 17 banner lines and 7 suffix repetitions on `/phase-4/` and `/phase-2/fp/`.
Status: VERIFIED (corrects the audit's "the site concatenates")
Evidence kind: source inspection + recorded execution
Evidence: `crates/hh-runner/src/fp_w4x.rs:1063` `Json::str(subs.join("; ") + " — " + crate::fp_results::FP_CLAIM_LABEL)` (also `fp_w4.rs:947`, `fp_results.rs:728`); packet `labels` e.g. `allowlisted_network` = "allowlisted — first pass — capability demonstration on 10 held-out TB 2.1 tasks at k = 5; below the declared precision target; not leaderboard-comparable". Renderer: `_labels(claims, results=True)` (1 always + card + evidence + 3 results) plus `[*plabels, FIRST_PASS_LABEL, PIPELINE_LABEL, OFAT_LABEL, W_LABEL, CATALOG_WINDOW_LABEL]` (sitepages.py:1949–1952, :2408–2411; phase-3 adds two constants at :2031). Count in rendered text: 7 occurrences of "capability demonstration on 10 held-out" on internal `/phase-2/fp/` and public `/phase-4/`, 1 on `/phase-3/`. `/phase-4/` additionally renders each P4-C fold's `claims.labels` table ("mandatory labels (verbatim)").
Retrieved: 2026-11-29T19:33Z
Implication for the spec: The packets are frozen, so de-duplication is a presentation transform: show the scope suffix once and each distinct label head once inside one disclosure, while the full verbatim strings stay in markup under their `data-src` (the provenance leg does not compare text spans, F4; `site_required` needs the full first-pass label once, which `FIRST_PASS_LABEL` supplies). This conflicts with REQ-XF-116's "every page header SHALL carry the mandatory labels" only in presentation (disclosure vs banner) → B2's dated note/ADR (REQ-LB-009). No pin change; `test_phase34` goldens (phase-3 header) change.
Outline delta: CORRECTS OL-10 (S5); EXTENDS OL-12.
Limitations: Whether assistive technology treats collapsed `<details>` labels as "carried" for REQ-XD-092 is a design judgement.

### F15 — S6 root cause: the home page reads only phase-1 site-data; the confound "duplicate" is two slots of one task; the display numeral never wraps
Claim: `home_page` reads `claims.json`, `phase1.json` and `spend.json` only; the two "Confound — hf-model-inference" tiles are two distinct packet confounds (different `slot_ref`) rendered without the distinguishing field; `.reading` has no wrapping rule.
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence: sitepages.py:221–223 (inputs), Readings :271–321, confound loop :311–316 (title from `task_id`, value `kind`, no `slot_ref`). Packet `2026-11-07-p1-surface-xcheck.json` `/confounds/0` and `/1`: same task, `kind inconclusive_with_receipt`, slot refs `720c7b48…` and `7dfd220b…`. CSS `site.css:40` `.reading { font: 500 2rem/1 var(--mono) … }` and `:173` — no `overflow-wrap`; `.figure-body` has `min-width: 0` (:131) but no wrap; the receipt rail has `overflow-wrap: anywhere` (:130).
Retrieved: 2026-11-29T19:34Z
Implication for the spec: Home readings per published phase from existing site-data (`tfp.json`, `phase3.json`, `phase4.json`) — no pin change; group confounds by task or show the slot ref; add `overflow-wrap: anywhere` (or render word tokens at a text size) (REQ-LB-010). Copy changes must keep the home labels the availability/labels legs require.
Outline delta: CONFIRMS OL-10 (S6) and corrects "duplicated".
Limitations: Visual overflow was inferred from CSS and the audit screenshot description; no browser render here.

### F16 — S7 root cause: HTML passed into escaping parameters
Claim: Two call sites pass markup into parameters the component escapes: a `stamp()` inside a `figure` subtitle, and `<b>` inside `_val_table` keys.
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence: sitepages.py:383–386 subtitle includes `stamp("verified", t3["verdict"]["text"])` (:385); components.py:275 `ESC(subtitle)`. sitepages.py:629–630 `("<b>%s</b> — model" % e["name"], …)`; `_val_table` :125 `ESC(k)`. Public build: `&lt;span class=&quot;stamp verified&quot;…` in `/phase-1/`; `&lt;b&gt;parity tranche 3&lt;/b&gt; — model` (and five siblings) in `/spend/`. The a11y-static stamp regex (check-site.sh:865) matches only unescaped stamps, so the escaped one passes. Probe (F26) removing both made the text disappear and kept 15 legs green.
Retrieved: 2026-11-29T19:35Z
Implication for the spec: Fix both sites; add a hygiene sub-leg that fails on escaped tag markup (`&lt;(span|b|svg|a|code)\b`) in visible text (REQ-LB-011). No pin change.
Outline delta: CONFIRMS OL-10 (S7).
Limitations: Other escaped `&lt;` occurrences on `/limits/`, `/method/`, `/phase-3/` are legitimate "<" characters in packet text.

### F17 — S8 root cause: `spend.json` is a phase-1 projection
Claim: The Spend page projects three phase-1 packets and a constant compute absent; no round-6/7 spend record is a site input.
Status: VERIFIED
Evidence kind: source inspection
Evidence: `FILES["spend.json"] = (spend, ("parity-t3","s4-repairs","study-r559","deviations","record"))` project.py:1607; `spend()` :410–461 (three entries, `COMPUTE_ABSENT`); `spend_page` :624–668 (empty `cost_axis_svg` marks, "phase-1 packets" population). Settlement/spend records exist under `docs/build/reports/` (e.g. `2026-11-19-fp-w4-settlement-*.json`, `2026-11-24-fp-p4x1-wal-slot-costs.json`) but none is in `inputs.json`.
Retrieved: 2026-11-29T19:36Z
Implication for the spec: Per-round spend needs new inputs (settlement/compute records, or a reconciled spend record per A1) → pin change for the owning phase(s) — or, with no pin change, the per-arm cost fields already pinned (p2-fp `cost`, p4c `claims.cost.rows`) labelled as partial model spend, with typed absents for unrecorded rounds (REQ-LB-012). The reconciliation of $31.89/$68.83 is A1's.
Outline delta: CONFIRMS OL-10 (S8).
Limitations: I did not verify which records carry the G32/G37 totals.

### F18 — S9: chart inventory and the deterministic path for a new chart
Claim: Three chart components exist (`interval_svg`, `cost_axis_svg`, `frontier_svg`); the public build uses two (one interval needle on `/phase-1/`, one empty cost axis on `/spend/`); the frontier and leaderboard needles render only from the internal phase-2 fixture.
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence: components.py:78, :280, :327; uses sitepages.py:362, :636, :865, :1162. Public build counts: `/phase-1/` 1 `needle-fig`, 3 `<figure>`; `/spend/` 1 `needle-fig cost-axis`, 1 figure; home, `/phase-2/fp/`, `/phase-3/`, `/phase-4/` 0 figures. Contracts a new chart must meet: REQ-XF-108 (0–100 % rate domain, log cost axis, interval rule with caps + needle, never a bar from zero — `test_sitedata.leg_figures` fails on `<rect` in an interval figure); REQ-XF-109 envelope (`components.figure` — `<figure>`, subtitle, receipt rail, "How to read this", data table; a11y-static checks table + howto in every `<figure>`, `<title>`/`aria-label` on every non-hidden `<svg>`); REQ-XF-103/104 (monogram + direct label; no status and series token in one chart — `validate_chart_tokens`, `scatter_mark`); determinism (label placement a pure function of sorted input, `frontier_svg` precedent; `test_phase2` frontier-determinism + golden `golden/fp-frontier.svg`); geometry registered in `derive.LAYOUT_FUNCS`; values only from site-data (D-1…D-8).
Retrieved: 2026-11-29T19:37Z
Implication for the spec: New chart = pure function in `components.py` + `LAYOUT_FUNCS` entry + golden SVG under `scripts/site/golden/` + a test leg byte-comparing it + `figure()` envelope + data table carrying `class="num"` provenance spans (REQ-LB-013). HF-style bars from zero (reliability bars, cost bars) conflict with REQ-XF-108 → use dot/needle or amend.
Outline delta: CONFIRMS OL-02, OL-10 (S9).
Limitations: Chart aesthetics are B3's.

### F19 — S10 root cause: `pages.shell` reuses the page title for every meta field and emits a relative `og:image`
Claim: `<title>`, `description` and `og:title` are all the page title ("Overview" on home), `og:image` is `<prefix>assets/og.png` (relative), and there is no `og:description`, Twitter card, canonical or sitemap — although design/39 F13 specified canonical, `og:description` and `sitemap.xml`.
Status: VERIFIED
Evidence kind: source inspection
Evidence: pages.py:129–134 (`ESC(title)` three times; `"%sassets/og.png" % p`); home passes "Overview" (sitepages.py:329). `og.png` is 1200×630 from `raster.og_png` (no numbers). design/39 F13 "SEO and meta" (`docs/design/39_results-site.md`:795). Checker interaction: a `<link rel="canonical" href="https://…">` would fail the no-third-party leg (URL_ATTR matches any external `<link href>`, check-site.sh:791–809, with no allowance for the site's own origin); `<meta content>` URLs are not scanned by that leg but are scanned as text by the lexicon. No site base URL exists in config (`origins.json` has no own-origin field).
Retrieved: 2026-11-29T19:38Z
Implication for the spec: Add a declared site origin (config), per-page description text, absolute `og:image`/`og:url`, `og:description`, `twitter:card`, canonical and `sitemap.xml`; extend the no-third-party leg to accept exactly the declared own origin (REQ-LB-014). No pin change.
Outline delta: CONFIRMS OL-10 (S10).
Limitations: Crawler behaviour with relative `og:image` not tested.

### F20 — S11: vocabulary is generator copy, mostly unpinned
Claim: "Channels", "Readings", "Calibration block", "awaits schema", "reason", "gate" and the `(N ppm)` annotations are generator strings; only a few strings are pinned by checkers.
Status: VERIFIED
Evidence kind: source inspection
Evidence: sitepages.py:235 "Channels", :271 "Readings"; components.py:233 "Calibration block", :214–216 absent-meta "reason/awaits schema/gate"; `_ppm_cell` :2128. Pinned strings that must survive copy edits: "internal record; not outside-verified", the card state "Available — internal record; not outside-verified" (availability leg :504–508), `RESULT_LABELS` (:672), `site_required` labels, the band label (REQ-XF-111), "publication gate pending" (availability leg + `test_phase2`/`test_phase34`/`test_phase4c`), "exploratory; measures, never ranks", "How to read this", the TB canary, "undefined (0 solves)", "not computed — R=…".
Retrieved: 2026-11-29T19:38Z
Implication for the spec: Copy and a glossary/how-to-read page are free to change except the pinned strings (REQ-LB-015).
Outline delta: CONFIRMS OL-10 (S11).
Limitations: The list of pinned strings is from the checker and tests read here; `check-position.sh` pins for docs are C1's.

### F21 — S12: a byte-identical card is uploaded, but not as `README.md`
Claim: The public dataset's root carries the committed card as `2026-11-19-fp-dataset-card.md` (sha256 equal to the committed file), with no `README.md`, so HF shows no card (`cardData: null`, no licence).
Status: VERIFIED (corrects "no dataset card")
Evidence kind: recorded execution (read-only GETs)
Evidence: `GET https://huggingface.co/api/datasets/SteveVitali/harnessharness-archive` → 200; `sha 65d470e56cd30ea7903a3a1304e49a30ec673c4c`, `private false`, `gated false`, `lastModified 2026-11-28T21:52:09Z`, `cardData null`, `license null`, 1,507 files; root files `.gitattributes`, `2026-11-19-fp-dataset-card.md`, `hh-receipt-index-w4x.json`. `…/resolve/main/README.md` → 404. `…/resolve/65d470e5…/2026-11-19-fp-dataset-card.md` sha256 `50c417b3c252bafffdae7f460e6d83572ef197fec6d313f0b7cd8d3e7212737a` = committed `docs/build/reports/2026-11-19-fp-dataset-card.md` = `dataset_card_ref.sha256` in the publication records. The card text still says "Status: draft for GATE-G31 / HUMAN-H17".
Retrieved: 2026-11-29T19:36:45Z
Implication for the spec: A `README.md` (with YAML front matter: licence, task categories, links) at the dataset root, uploaded as an agent-with-confirm act (Q-L8), creates a new dataset revision; the records pin `dataset.revision` (`65d470e5…`), which the build does not compare, so a re-pin is a record-hygiene choice for B4, not a build refusal (REQ-LB-016).
Outline delta: CORRECTS OL-10 (S12).
Limitations: HF card rendering rules were not re-verified from HF docs.

### F22 — Raw ppm values in page bodies come from `_tree`'s unit choice
Claim: Generic deep projection assigns unit `count` to every integer, including `*_ppm` members, so the provenance leg forces raw integers into the displayed text (the "0.05 (50000 ppm)" form and raw ppm in tree tables).
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence: project.py:1104–1105 `if isinstance(raw, int): return value(raw, "count", src)`; `family.alpha_ppm` in `phase4.json` is `{"unit":"count","v":50000}`; census in F4; `_ppm_cell` docstring (sitepages.py:2116–2120).
Retrieved: 2026-11-29T19:44Z
Implication for the spec: Project keys ending `_ppm` (and µ$ keys) with their real units so `_fmt_value` yields D-2 percent/USD and the provenance leg compares that; then drop the raw annotation (REQ-LB-017). Site-data regenerates (`--emit`); drift leg; no pin change. Verify D-2 precision against interval half-widths (REQ-XF-021).
Outline delta: EXTENDS OL-10 (S4), OL-12.
Limitations: Unit inference by key suffix needs a test over all projected keys.

### F23 — The hygiene leg and `_public_scan` forbid any `huggingface.co` string while `dataset_origins` is empty
Claim: Any `huggingface.co` substring in a rendered page, asset or site-data file fails the hygiene leg and refuses the public build, which blocks linking the HF board (a Space) or the now-public dataset.
Status: VERIFIED
Evidence kind: source inspection
Evidence: check-site.sh:1084–1087 (`if not DATASET_ORIGINS and host in t`); sitepages.py:2486 `_DATASET_HOST_RE = re.compile(r"huggingface\.co", re.I)` raised in `_public_scan` :2499; `origins.json` note "empty while the receipt dataset stays private (C-07, HUMAN-H17)" although every head record has `dataset.visibility: "public"` and `dataset_flip: done{human_h17:2026-11-19T04:23Z}`. REQ-XF-009 allows outbound links; REQ-XF-132's dataset origin is the only runtime-fetch exception.
Retrieved: 2026-11-29T19:39Z
Implication for the spec: The external-reference panel and dataset links need a declared outbound-reference origin list distinct from the fetch origin, and the dataset origin declared now that HUMAN-H17 is done — a config + checker change; declaring the dataset origin also wakes the dormant transcript viewer (REQ-XF-132) and is an operator decision (REQ-LB-021).
Outline delta: EXTENDS OL-11.
Limitations: Whether declaring `dataset_origins` alters trial-page rendering was not executed.

### F24 — Frozen experiments-spec §9 (and §6.11/§8.8) requirements that bind a redesign
Claim: The redesign operates inside these requirements; several need a dated note/ADR for the plain-language layer, new pages and new charts.
Status: VERIFIED (text read); amendment needs are inference
Evidence kind: source inspection + inference
Evidence: `docs/experiments-spec.md` :1756–1945 (§9), :1397–1398, :1737–1752.
| ID | One line | Redesign impact |
|---|---|---|
| REQ-XF-101 | "Instrument" identity, six signature elements, both themes, theme before paint; operator mock-review gate | Binds visual design; a re-skin needs the mock-review gate |
| REQ-XF-102 | Text/status tokens ≥ 4.5:1, non-text ≥ 3:1, both themes, `test_tokens.py` | New tokens must pass |
| REQ-XF-103 | Fixed 8-slot series palette by admission order; scatter/frontier by monogram + label | Binds new charts |
| REQ-XF-104 | No status and series token in one chart | Binds new charts |
| REQ-XF-105 | Every disposition verbatim with glyph, colour, text; never hidden/collapsed to N/A | Plain layer must keep stamps visible |
| REQ-XF-106 | No font file/request in v1 | Binds; fonts need ADR |
| REQ-XF-107 | Glyph rasterized by stdlib; no vendor logos; monograms | Binds OG art; no harness logos |
| REQ-XF-108 | 0–100 % domain, log cost axes, interval-first, never a bar from zero, Pareto descriptive | **Amend** if any bar chart (reliability, cost, waterfall) is wanted |
| REQ-XF-109 | Figure envelope + data table, no-JS readable | Binds every chart |
| REQ-XF-110 | No ordinal/#n; emphasis only Holm-separated | Binds heatmaps/tables |
| REQ-XF-111 | Fixed observed-leader band label | Binds P2 leaderboard |
| REQ-XF-112 | Refusal + bounds; "undefined (0 solves)"; noise k rules | Binds cost cells (hosted arms unmetered) |
| REQ-XF-113 | Pilot pages never band/order | Binds |
| REQ-XF-114 | §9.2 URL map incl. /method/ hub; designed absent states | **Amend/extend by dated note** for new pages (external reference, glossary, how-to-read, sitemap) |
| REQ-XF-115 | Leaderboard columns/toggles from packet values | Binds P2 render |
| REQ-XF-116 | Every page header carries applicable REQ-XD-092 labels, card state, evidence class | **Dated note/ADR** for the label-once disclosure |
| REQ-XF-021 | Decimals governed by interval half-width (D-2) | Binds plain-language percentages |
| REQ-XF-131/133 | Per-task pips + trial pages; noindex + canary | Binds a heatmap (k pips) |
| REQ-XF-132 | Dormant viewer; single fetch exception | Binds dataset links (F23) |
| REQ-XF-141 | Phase-1 caveats verbatim | Binds |
| REQ-XF-117 | Stdlib Python, min version, both CI OSes | Binds; CI gap (F3) |
| REQ-XF-118 | No statistic; closed D-1…D-8 | **Amend** for a percent-change/relative-cost derivation |
| REQ-XF-119/120/122/125 | Named inputs; generated canonical site-data; typed absents; no local paths | Binds new inputs (B4) |
| REQ-XF-121 | Every displayed value carries data-src/data-sha; formatted-value compare | Plain sentences' numbers must be spans; consider text compare (F4) |
| REQ-XF-123/143 | Results schema fields; phase3/phase4.json | Binds |
| REQ-XF-126/127/134/135 | CI step; drift + determinism; single lexicon; 14 legs + mutation battery | New legs extend the battery |
| REQ-XF-009/137/138/139/140 | Same-origin assets; WCAG 2.2 AA; budgets; calibration block every page; changelog/archive | Bind; canonical/OG need F19 checker change |
| REQ-XF-128/129/130/136/142 | pages.yml; record-pinned phases; HUMAN rows; README link; public refusals | Bind publication batching |
| REQ-XH-018/019/020/022 | Publication gate + flip; card register; equal prominence of negatives; reserved spellings | Bind |
| REQ-XD-092 | Labels on every results surface (incl. "HF board figures are context from a different serving setup") | Binds the label-once design |
| REQ-XC-014 | HF figures only as labelled external priors (version, provider, date) | Binds the external-reference panel |
| REQ-XD-219/222/224, REQ-XH-119 | Not-confirmed templates; §8.8 two-statement form; descriptive cost only; first-pass labels | Bind headline sentences (F7) |
Retrieved: 2026-11-29T19:41Z
Implication for the spec: Amendments needed by dated note/ADR: REQ-XF-116 (label-once disclosure), REQ-XF-114/§9.2 (new pages), REQ-XF-118 (new derivation, if any), REQ-XF-108 (only if bars are adopted), the §9.4 lexicon only if the operator wants currently banned phrasing, and `origins.json`'s declared sets (REQ-XF-009/132 interpretation). Everything else is satisfiable as written.
Outline delta: EXTENDS OL-12, OL-24.
Limitations: Requirements outside §9/§8.8/§6.11 rows quoted were not reviewed.

### F25 — Performance and accessibility baseline
Claim: The public site is ~1.16 MB over 84 files with ample budget headroom; CSS 5.8 KB gz and JS 2.2 KB gz site-wide; system font stacks only; strict CSP meta per page.
Status: VERIFIED
Evidence kind: recorded execution + source inspection
Evidence: gzip (mtime 0) of the public build: home 2,942 B (10,978 B with CSS+JS — the budget leg's measure), `/phase-1/` 7,150 (15,186), `/phase-3/` 7,348 (15,384), `/phase-4/` 15,707 (23,743; raw 139,831 B), `/phase-1/tasks/` 4,238 (12,274), `/method/` 3,373, `/spend/` 3,065; internal `/phase-2/fp/` tree page 7,362 B gz. Budgets (check-site.sh:975–1000): 60 KB per page class (120 KB task grids, 12 KB trial pages), CSS 15 KB, JS 20 KB, total 50 MB. Site-data copied into the site: 508,679 B. CSP (pages.py:24): `default-src 'self'; script-src 'self' 'sha256-<THEME_INIT>'; style-src 'self'; img-src 'self'; font-src 'self'; connect-src 'self'; base-uri 'none'; form-action 'none'` as `<meta http-equiv>`. Fonts: `--mono: ui-monospace, "SF Mono", …`, `--sans: system-ui, …` (site.css:7–9). Tokens: light on `:root`, dark on `[data-theme="dark"]`, `prefers-color-scheme` fallback (tokens.css). Theme init inline + hashed; `site.js` toggle with `aria-pressed`; `prefers-reduced-motion`, `:focus-visible`, `@media (max-width…)` required by a11y-static (:897–902).
Retrieved: 2026-11-29T19:43Z
Implication for the spec: Room for ~3–5 inline SVG charts per page within 60 KB gz; inline `style=` attributes would violate `style-src 'self'` (charts must use classes/attributes, as existing SVG does); a new script needs a CSP hash or a self-hosted file (REQ-LB-025).
Outline delta: CONFIRMS OL-02, OL-05.
Limitations: No browser-measured paint/Lighthouse figures (no browser in scope).

### F26 — Feasibility probe: S1 (minimal), S2 and S7 fixes pass all 15 public legs without any input change
Claim: A scratch patch to `sitepages.py` that (a) gates the frozen-packet phase-2 pages on the phase-2 record, (b) renders `/phase-2/`, (c) passes the repo root to `source_commit` with a `git rev-parse` fallback, and (d) removes the two escaped-markup sites builds and passes `check-site.sh --profile public` and `--profile internal`; `test_phase2.leg_public` then fails as predicted.
Status: VERIFIED (scratch only; not a proposed implementation)
Evidence kind: recorded execution
Evidence: in `/tmp/hh-B1/wt` (removed afterwards): public build 63 pages; `/phase-2/` shows "claim P2-FP · packet disposition executed{adr-0453} …", Holm family rows (pi raw p 0.84375, adj. 1; claude-code 1/1), source commit `844f199da1ea` and `blob/844f199da1ea/` links. `bash scripts/check-site.sh --profile public` → "OK — 15 leg(s) green"; `--profile internal` → 15 green; `test_sitepages` OK; `test_sitedata` OK; `test_phase2` rc 1: "FAIL [public] phase-2/fp/index.html not publication-pending", same for `frontier/`. The mutation battery was not re-run on the patch.
Retrieved: 2026-11-29T19:42:57Z
Implication for the spec: The S1/S2/S7 repairs are renderer-only and need no publication record; they must ship with the inverted `test_phase2` leg and the strengthened availability leg so the gate cannot regress silently.
Outline delta: CONFIRMS OL-09 feasibility; supports thesis T1 for phase 2.
Limitations: The probe rendered the tree-dump page, not a designed leaderboard; mutation (c) "phase 2 Available with no packet" was not re-run against the patch.

---

## Root-cause summary S1–S12

| # | Root cause (corrected where noted) | Minimal fix | Checker legs / tests / goldens touched | Pinned input set change? |
|---|---|---|---|---|
| S1 | `fp_live = (not public) …` sitepages.py:2524; no `/phase-2/` builder (URL_MAP fallback, pages.py:52); executed packet routes to the tree page; `FIXTURE_PAGES` :818 is dead (**corrected**) | Gate frozen-packet pages on the phase-2 record; add overview builder; keep fixture pages internal; project per-arm fields into the leaderboard template | availability leg (new predicate + mutation), `test_phase2.leg_public` inverted, new regression test; leaderboard/band goldens if the template renders real rows | No (yes only if the p2 fixtures are dropped or a per-task input is added) |
| S2 | `source_commit(site_root.parent)` reads `scripts/.git` :2558 (**corrected**: not Pages/worktree specific) | Repo root + `git rev-parse` → `GITHUB_SHA` → typed absent with no link | links leg commit-segment check; new tests (worktree `.git` file, no `.git`) | No |
| S3 | `project.method` hard-coded absents :482–513; consumes 2 phase-1 inputs | Fill from pinned p3-l1/p2-fp/p4c members; per-section phase gating | drift (method.json), `test_sitepages`, availability (method in PHASE1_PATHS) | No (Yes if prereg/scan packets are added) |
| S4 | Call order :2427–2428; completion packet carries emitter constants `recorded_at 2026-11-26`, `ticket 333_R7.6` (fp_p4c_fold.rs:59/61) (**corrected**) | Completion first; dating from publication record; label inherited packet fields; future emitter fix | `test_phase4c` (also fix stale gate leg), provenance unaffected | No |
| S5 | Producer appends `FP_CLAIM_LABEL` to each label (fp_w4x.rs:1063) + renderer adds 5 constants (**corrected**) | Label-once disclosure; full strings retained in markup | labels leg (`site_required` still satisfied), `test_phase34` goldens, B2's new legs | No |
| S6 | `home_page` reads phase-1 data only; two confounds = two slots; `.reading` no wrap | Per-phase readings; group/disambiguate; CSS wrap | availability (home channel regexes :526–535), labels (home RESULT_LABELS), budgets | No |
| S7 | Markup into `ESC`'d params: :385→components.py:275; :629–630→:125 | Pass text; new escaped-markup sub-leg | hygiene (new sub-leg), `test_sitepages` | No |
| S8 | `spend.json` from phase-1 inputs (project.py:1607) | Typed per-round absents now; new spend inputs later | drift, provenance | Yes for full per-round spend (new inputs) |
| S9 | Only three chart components; none used on phase 2–4 pages | New pure SVG components + goldens | a11y-static, budgets, `test_sitedata.leg_figures`, new goldens, code audit | No (charts over pinned data); Yes for HF reference data |
| S10 | `pages.shell` :129–134 reuses title; relative og:image; no canonical/sitemap | Declared site origin; per-page meta; sitemap | no-third-party (own origin), new meta leg | No |
| S11 | Generator copy | Copy + glossary/how-to-read pages | pinned strings preserved (F20) | No |
| S12 | Card uploaded as `2026-11-19-fp-dataset-card.md`, no `README.md` (**corrected**) | Upload README.md with front matter (Q-L8 confirm) | none in repo; optional record re-pin of `dataset.revision` | No (record hygiene optional) |

## Answer and completion assessment

The site generator and checker are mapped (F1–F9). Every S-finding is a deterministic defect reproduced offline; the deployed site equals the local public build byte for byte (F2). Root causes: S1, S2, S4, S5 and S12 are **corrected** against the audit's hypotheses (F10, F11, F13, F14, F21); S3, S6, S7, S8, S9, S10 and S11 are confirmed with exact loci. Only S8 (full per-round spend) and the optional changes (dropping the p2 fixtures, per-task grid input, prereg/scan packets, the HF external-reference input) change a phase's pinned input set and therefore need the batched publication gate. The rest are renderer or projection changes; site-data regenerates through `--emit` without affecting pins.

The handoff's operating facts are partially accurate. The D-registry and code audit are as stated, within documented bounds (F6). The "raw-verbatim provenance" rule binds only `class="num"` spans, against formatted values (F4). The "verbatim-pinned §8.8 language" is pinned by a test that CI does not run, plus the determinism leg (F5).

Checks at 844f199d: both check-site profiles green (15 legs); check-publication green (14 records); mutation battery green (35 ok); pages-workflow test green; site unit batteries green except `test_phase4c` (stale gate leg, F9).

Thesis T4 is feasible, with one caveat: the checker must be extended so that it pins text, not only numbers. T5 is feasible: the budget headroom and CSP are compatible with inline SVG, but REQ-XF-108 forbids bars from zero. Nothing blocks this row technically.

## Open questions

1. **Drop the phase-2 fixture inputs?** Should `p2-pilot`, `p2-quote` and `p2-index` stay pinned in phase-2? Owner: operator (B4 recommends). Affects: B4, H1. Operator decision: yes, because dropping them needs a new phase-2 record.
2. **Declare dataset and reference origins?** Should `dataset_origins` declare the public HF dataset now? Doing so wakes the dormant viewer, REQ-XF-132. Should a separate outbound "reference origin" (the HF board Space) be admitted? Owner: operator, with B3/B4. Operator decision: yes.
3. **Dated note for the S4 completion packet?** Should the completion packet's inherited `recorded_at` and `ticket` get a dated note in build memory, alongside the site-side labelling? Owner: A1/operator. Affects: B2, B4. Operator decision: possibly.
4. **Text-span pin and label de-duplication.** Should the provenance leg compare text spans byte for byte (REQ-LB-019)? If it does, how does the label de-duplication (REQ-LB-009) express its registered presentation transform? Owner: B2. No operator decision needed unless a frozen REQ is amended.
5. **Wording for Q-L1 findings.** "Winner's curse" and "same accuracy" are barred on the site. Should the spec use packet-supported phrasing or ask for a lexicon ADR? Owner: B2/E2. Operator decision only for a lexicon change.
6. **Re-pin after the dataset card upload?** Should each record's `dataset.revision` be re-pinned after the README upload? Owner: B4. Operator decision: yes, if new records are minted.

## Spec requirements emitted

| ID | Requirement (candidate) | Rationale / source | OL | Acceptance |
|---|---|---|---|---|
| REQ-LB-001 | When `p2-fp` is a frozen input and a phase-2 record pins the phase-2 set, the public profile SHALL render `/phase-2/`, `/phase-2/fp/`, `frontier/`, `noise/` and `tasks/` from that packet. Fixture-backed `pilot/`, `quote/` and `fp/trial/` SHALL stay internal-only until their inputs are real. | F10, F26 | OL-09 | Regression test failing on the 844f199d gate (inverted `test_phase2.leg_public`); `check-site.sh --profile public` green |
| REQ-LB-002 | The availability leg SHALL fail when a record-pinned phase's overview or first-pass pages render any absent block, not only the string "publication gate pending". A mutation SHALL reproduce the 844f199d `/phase-2/` state. | F10 | OL-09, OL-24 | New mutation in `test-check-site.sh` fails on the availability leg |
| REQ-LB-003 | `/phase-2/` SHALL have a dedicated overview builder. It shows arms with θ and intervals, pass^5/pass@5, the Holm family and the integrity panel from `tfp.json`. No published phase falls back to the `URL_MAP` absent tuple. | F10 | OL-09 | Page test on the public build; provenance leg |
| REQ-LB-004 | The source commit SHALL resolve at the repository root via `git rev-parse HEAD`, then `GITHUB_SHA`, else a typed absent. A typed absent renders no repository link. | F11 | OL-10 | Unit tests: ordinary `.git`, worktree `.git` file, no `.git` |
| REQ-LB-005 | The links leg SHALL require the commit segment of a `github.com/…/blob/<commit>/…` URL to be 7–40 lowercase hex. | F11 | OL-10 | Mutation with `blob/unavailable{no .git}/` fails `links` |
| REQ-LB-006 | `/method/` sections SHALL render from already-pinned inputs where they exist: L1 from `p3-l1`; scan coverage and missingness from `p2-fp`/`p4c*`; prereg references from `p4c*`. Each section SHALL be gated on its own phase's record in the public profile. Adding the prereg/scan packets themselves is an input-set change. | F12 | OL-10 | Page test; drift; availability |
| REQ-LB-007 | `/phase-4/` SHALL lead with the GATE-G39 completion fold, labelled post-hoc, with the executed 11-26 fold beneath as history. The completion's dating SHALL come from its publication record. The packet's own `recorded_at`/`ticket` SHALL be shown as a labelled verbatim packet field, never rewritten. | F13 | OL-10 | `test_phase4c` order and label legs |
| REQ-LB-008 | Future amended-fold emissions SHALL take `recorded_at`/`ticket` as parameters, not `fp_p4c_fold.rs` constants. Frozen packets stay unchanged. | F13 | OL-10 | Rust unit test in `hh-runner` |
| REQ-LB-009 | Mandatory labels SHALL appear once per page in a single scope disclosure. The shared first-pass suffix is shown once. Every full verbatim label string remains in markup under its `data-src`. `site_required` and REQ-XD-092 labels stay satisfied. This needs a dated note/ADR against REQ-XF-116. | F14 | OL-10, OL-12 | Labels leg + a new label-once leg (each label head exactly once visible); `test_phase34` goldens regenerated deliberately |
| REQ-LB-010 | The home page SHALL show readings for every published phase from existing site-data. Confounds sharing a task SHALL be grouped or carry their slot ref. Display numerals SHALL wrap. | F15 | OL-10 | Home page test; budgets; CSS assertion |
| REQ-LB-011 | No generator call SHALL pass markup into an escaping parameter. A hygiene sub-leg SHALL fail on escaped tag markup (`&lt;(span|b|svg|a|code)\b`) in visible text. | F16 | OL-10 | Mutation reinserting the 844f199d spend label fails hygiene |
| REQ-LB-012 | `/spend/` SHALL show per-round rows. Each row is either a committed value with provenance or a typed absent. Full per-round values arrive only through new inputs batched into the publication gate. | F17 | OL-10 | Provenance + drift; page test for typed absents |
| REQ-LB-013 | Every new chart SHALL be a pure function in `components.py`. It SHALL be registered in `derive.LAYOUT_FUNCS`, pinned by a committed golden SVG with a byte-compare test, wrapped in `figure()` with a provenance'd data table, and SHALL obey REQ-XF-103/104/108. | F18 | OL-02, OL-10 | Golden test; a11y-static; code audit |
| REQ-LB-014 | Pages SHALL carry per-page `description`, `og:title`, `og:description`, absolute `og:image`/`og:url` from a declared site origin, `twitter:card`, canonical, and a generated `sitemap.xml`. The no-third-party leg SHALL accept exactly the declared own origin. | F19 | OL-10 | New meta leg; no-third-party mutation |
| REQ-LB-015 | Copy changes and new glossary/how-to-read pages SHALL preserve the checker-pinned strings enumerated in F20. | F20 | OL-10 | Full check-site + unit batteries green |
| REQ-LB-016 | The public dataset SHALL carry a root `README.md` card (with licence front matter) derived from the committed card, uploaded as a confirmed act under Q-L8. Any record re-pin SHALL be batched with the publication gate. | F21 | OL-10, OL-19 | HF API `cardData` non-null; confirmation record |
| REQ-LB-017 | Projection SHALL assign real units to `*_ppm` and µ$ members, so the provenance leg compares the D-2 display and raw-ppm annotations can be removed. | F22, F4 | OL-10, OL-12 | Drift; provenance; unit-inference test over all projected keys |
| REQ-LB-018 | `ci.yml`'s `ci-mode: both` site step SHALL also run `check-site.sh --profile public` (+ `--head`), `check-publication.sh` and the `scripts/site/tests/` batteries. The stale `test_phase4c` gate leg SHALL be repaired first. | F3, F9 | OL-24 | `check-ci-gating.sh` OK; CI log |
| REQ-LB-019 | `check-site.sh` SHALL pin text spans: a `data-src` element without `class="num"` displays its site-data text byte-for-byte, or a registered presentation transform of it. The §8.8 statements SHALL be present verbatim on the public `/phase-4/`. Mutation tests SHALL assert the failing leg by name. | F4, F5 | OL-08, OL-12 | New mutations fail `provenance` (not just `determinism`) |
| REQ-LB-020 | Any relocated or re-pinned publication input SHALL keep the relocation/pin validators green, and each change SHALL be recorded by a new record, never by an edit. This restates F8 as a spec obligation. | F8 | OL-24 | `check-publication.sh`; `test_publication_relocations.py` |
| REQ-LB-021 | `origins.json` SHALL distinguish fetch origins (REQ-XF-132) from outbound reference links (REQ-XF-009). The hygiene leg and `_public_scan` SHALL allow declared reference links (e.g. the HF board) while still refusing undeclared dataset paths. Declaring the dataset origin is an operator decision. | F23 | OL-11 | Mutations: undeclared HF URL fails; declared reference link passes |
| REQ-LB-022 | Stale living strings SHALL be corrected: `check-publication.sh` OK message, `docs/results/publication/README.md` "holds no records", `origins.json` note. | F3, F8, F23 | OL-14, OL-24 | Text review; checks green |
| REQ-LB-023 | Site headline and plain-language copy SHALL avoid site-banned forms ("winner" incl. "winner's curse", "statistically tied", "same performance", bare "leader") and REQ-XD-224 no-worse claims ("same accuracy"). "Tied" appears only with "95% interval covers 0". Any change to the lexicon needs an ADR. | F7 | OL-12, OL-21, OL-23 | Lexicon/conditional legs over the built site |
| REQ-LB-024 | A relative-change display (e.g. cost −40%) SHALL be a new registered derivation with unit tests. `EXPECTED_IDS` SHALL be extended, with a dated note/ADR amending REQ-XF-118's closed list. Otherwise it SHALL be shown as the D-6 ratio. | F6 | OL-12 | `test_sitedata` registry/derivation legs |
| REQ-LB-025 | Redesigned pages SHALL stay within the F13 budgets (60 KB gz per page incl. CSS+JS; CSS ≤ 15 KB; JS ≤ 20 KB). They SHALL use no inline `style` attributes, no fonts, and no unhashed inline scripts. | F25 | OL-02, OL-05 | Budgets, no-third-party, a11y-static legs |
| REQ-LB-026 | Internal-profile home channel states SHALL derive from the inputs and records, not constants (the "Not yet available · awaits the FP-S gate" literals at sitepages.py:239–250). | F10 | OL-10 | Availability leg internal profile; page test |

## Handoff

- **Dependencies resolved.** None outstanding (wave 1).
- **For A1.**
  - The P2 packet carries no per-task identities: `seed_material.cells` is unlabelled. A per-task display needs the window record as an input. Confirm the cell order (brief W1-5).
  - The completion packet's inherited `recorded_at`/`ticket` is relevant to the claims register (F13).
  - Hosted-arm cost appears as `micros 0` with a `w4x_unmetered` basis. It must render as unmetered, never as $0 (REQ-XF-112).
- **For B2.**
  - F4, F5, F7, F14 and F22 define the checker surfaces a plain-language layer must extend.
  - REQ-XF-116 and REQ-XF-118 are the likely amendments.
  - "Winner" and "same accuracy" are blocked on the site (F7).
- **For B3.**
  - Chart contract: F18, F25.
  - Meta and canonical need a checker change (F19).
  - HF links need an origins/checker change (F23).
  - REQ-XF-108 forbids bars from zero.
- **For B4.**
  - Pin rules and what forces new records: F8.
  - Fixture retirement and dataset card (F21).
  - The origins decision (F23).
  - Batch all input-set changes into one phase-by-phase publication gate.
- **For H1.**
  - The renderer-only fixes (S1 minimal, S2–S7, S10, S11) can land before any gate.
  - S8-full, the HF reference, per-task grids and fixture retirement wait for the publication gate.
  - Ticket 1 should repair `test_phase4c` and wire the batteries into CI (REQ-LB-018).
- **Conflicts with other notes:** none known. This note corrects the audit's S1/S2/S4/S5/S12 causes and the handoff's provenance and verbatim-pin descriptions.
- **Scratch.**
  - Builds and logs are under `/tmp/hh-B1/` (`pub/`, `int/`, `live/`, `*.log`).
  - The scratch worktree `/tmp/hh-B1/wt` was removed with `git worktree remove --force`.
