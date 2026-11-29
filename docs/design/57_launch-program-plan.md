# 57_launch-program-plan — Program plan and synthesis readiness (Round 8)
Stream: H
Researched: 2026-11-29 (inspection and computation 2026-11-29T22:04Z–22:40Z)
Author: fresh-context subagent (launch program row H1)
Ledger rows covered: H1
Repository baseline: 844f199d (main) + launch notes at the current `claude/launch-spec` HEAD `3b513a9a` (the branch adds only `docs/launch-*.md` and notes 43–56; no product, record or checker file differs from `844f199d`). No working-tree change was read or made outside this note.
Confidence overall: high for the repository facts, the requirement census and the mapping (source inspection plus recorded executions this session); medium for the rulings, the DAG, the linear order and the gate/HUMAN set (design proposals resting on the notes and the §Q decisions); low for sizes and wall-clock (estimates by analogy; nothing here was built).

## Scope, inputs and method

H1 integrates the fourteen accepted launch notes (research 43, 44, 46, 50, 53, 55; design 45, 47, 48, 49, 51, 52, 54, 56) into one plan for a **Round 8** appended after manifest row 344, for the synthesizer (O1) and the decomposer (O4). It decides nothing the operator owns. Every gate below is recorded with its pre-registered content and is never answered here. Every recommendation is labelled as a design proposal. The §Q register (Q-L1…Q-L67, all decided or confirmed) binds every ruling; where a ruling rests on a §Q row it cites it.

**Read in full:** [`docs/launch-brief.md`](../launch-brief.md); [`docs/launch-research-ledger.md`](../launch-research-ledger.md) (row H1, Execution contract, standing limits, the whole §Q register, the change log); [`docs/research/CONVENTIONS.md`](../research/CONVENTIONS.md); [`docs/launch-OUTLINE_TRACE.md`](../launch-OUTLINE_TRACE.md); root, `docs/` and `crates/` AGENTS.md (as loaded rules). For each of the fourteen notes: the header, every finding's Claim / Status / Implication lines, and the four closing sections verbatim, through a mechanical digest (`/tmp/hh-H1/digest.py`, scratch).

**Read as bounded ranges, to resolve conflicts or to verify facts used here:** 43 F1–F19 and the launch claims register; 45 F12–F15 (protocol, quote, machinery delta, HUMAN rows); 46 F1–F26 claims and the S1–S12 root-cause table; 47 F15 (ADR outline and dated-note list); 48 F4 (page map), F20–F22; 49 F13–F20; 50 F12 (baseline checker results); 51 F12–F15; 52 §D3 common rules, §D7, §D8, §D9 and the requirement table; 53 answer, open questions and requirements; 54 F17, F18, F21, open questions and requirements; 55 answer, open questions and requirements; 56 F14, F15, F19, F21, F22 and the requirement table. Precedent: [`docs/design/40_program-plan.md`](40_program-plan.md) (structure and Parts 1–3); [`docs/tickets/00_MANIFEST.md`](../tickets/00_MANIFEST.md) header, `## How to build`, the Round 6/7 banners and rows 252–260, 313–344, `## Milestone gates` (Round 6/7 list), `## Cross-cutting invariants`, `## Operating rules` (Round 5/6/7 scope), `## Out of scope`, the Round 5/6/7 supplemental ownership paragraphs, the tail of `## Spec amendments applied`, and the Round 5/6/7 decomposition decisions; ticket files `331_GATE-G36__p4-c.md`, `332_R7.5__confirm-window.md`, `333_R7.6__confirm-fold-claims.md`, `334_HUMAN-H21__r7-billing.md`, the `Depends on` lines of 343/344; [`docs/build/LEDGER.md`](../build/LEDGER.md) CURRENT STATE, OPEN FINDINGS head and the GATE DECISIONS row ids; [`docs/build/tools/supplement_guard.py`](../build/tools/supplement_guard.py) l.1–130, l.188–228, l.1095–1300, l.1531–1548; `docs/build/readouts/GATE-G39.md` head; `docs/adr/ADR-0455-…md` status; the agent-skills build-memory layout contract at `a135161` (`skills/build-memory/layout.md` l.70–84, l.198–316) and its `templates/` listing.

**Executed (read-only; scratch under `/tmp/hh-H1/`):**

| command | started (UTC) | result |
|---|---|---|
| `bash scripts/deferrals-open.sh` | 22:08Z | no output, rc 0 — the valid zero-open-rows result |
| `AGENT_SKILLS_ROOT=<agent-skills @ a135161> bash docs/build/tools/check-supplement-guard.sh` | 22:09:43Z | **verdict FAIL, rc 1**; `route: HOLD — gate GATE-G39 pending — RETURN PASS`; ✗ `[dependency] R7.10: contract lacks a 'Depends on:' header`; ✗ `[nextticket] nextTicket 'DONE' is not a chain row`; ✗ `[chain-tip] … does not resolve to a commit`; ✗ two unexplained stock warnings (BUILD_INDEX duplicate seq `325a` at line 398; `…/p4-p4c-completion/run-root.tar.gz` > 5 MB); `stock_violations: 0`, `stock_warnings: 72`, `chain_rows: 424`, `active_round_rows: 19` — identical to C1 F12 |
| `bash scripts/check-living-docs.sh` | 22:10Z | OK — 624 living files, no personal paths, rc 0 (the committed launch notes pass) |
| `REPO_DOCS_FRESHNESS_OUT=/tmp/hh-H1/rdf.json bash <agent-skills>/skills/refresh-repo-docs/scripts/check-repo-docs-freshness.sh` | 22:11:49Z | rc 1; 1,248 docs; **43 broken references, all inside frozen notes** (23: 1; 50: 7; 51: 12; 52: 22; 53: 1); 37 stale suspects; 0 in a living reader doc |
| requirement census and mapping (`/tmp/hh-H1/map.py`) | 22:20Z | 474 distinct `REQ-L[A-E]-n` candidates defined in the fourteen "Spec requirements emitted" sections; no id collision; all 474 mapped to exactly one primary unit (Part 8) |

Nothing was built, provisioned, spent, fetched from a paid service, committed or pushed. No git command other than `rev-parse`, `log`, `status` and `branch -a` was run.

---
## Part 1 — Cross-note conflict register with rulings

Each ruling is a **design proposal** that binds synthesis unless O2 or the operator overturns it. "Governs" names the note or decision whose text the spec adopts. C-01…C-09 are the conflicts the assignment named; the rest were found while integrating.

| id | conflict (sources) | ruling | consequence for spec and decomposition |
|---|---|---|---|
| C-01 | External-reference page path: B3 F4 `/reference/` ("External reference") vs B4 F14 `/external/` and unit `external` (E2 F21-5, OQ-E2-15) | **`/external/` governs the path; B3 governs the label.** Q-L20 (confirmed) fixes the unit name `external`; B4 F14 item 1 keeps the existing rule that a record's `pages[]` covers `/<unit>/`, so a same-named URL needs no second unit→path map. B3's concern (REQ-XC-014 proximity on a visible "HF … board" string) is about visible text, which stays "External reference" in the nav and the h1 "External reference: the HF board on the same tasks". | B3 REQ-LB-201/202 and every B3 mention of `/reference/` read as `/external/`; B4 REQ-LB-311/312 unchanged. Docs, README, FAQ and kit link `/external/`; the claims trace checks link targets against the built site (E2 F21-5). |
| C-02 | `docs/README.md` maintainer heading: C2 F12 "For maintainers: how documentation changes" vs C3 F4 (a frozen note links `docs/README.md#how-documentation-changes`) | **C3 governs.** An H2 "For maintainers" containing an H3 literally "How documentation changes" (C3 REQ-LC-233). | R8.7 (move) lands the structure with the H3; R8.19's anchor leg (REQ-LC-243) pins it permanently. |
| C-03 | Kit directory `docs/launch/` (E2 F19) beside `docs/program/launch/` (C2 F1/F14) | **Both stand.** The kit (living until GATE-LAUNCH, historical after) lives at `docs/launch/`; the frozen launch-program records move to `docs/program/launch/` in R8.30. No guard, CI or checker glob matches `docs/launch*` (grep over `scripts/`, `docs/build/tools/`, `.github/` at 22:24Z found none); `fast-path.sh` classifies by the `docs/` prefix only. | `docs/README.md`'s mode map and `docs/program/README.md` each carry one disambiguating sentence ("launch kit" vs "launch-readiness program records"). |
| C-04 | Acceptance-record directory: C3 REQ-LC-249 `docs/build/reports/<date>-cold-reader.json` vs E2 F19/OQ-E2-14 `docs/build/reports/launch/` | **E2 governs:** every launch-acceptance record (claims trace, clone timing, battery, cold reader, human reader, triage readouts, outcome record) lives under `docs/build/reports/launch/`. Site review records stay under `docs/build/reports/site-review/` (B3 REQ-LB-247) and deploy-verify records under `docs/build/reports/site/` (B4 REQ-LB-336): they are per-site-change evidence, not launch acceptance. | C3 REQ-LC-249's path is read as `docs/build/reports/launch/<date>-cold-reader.json`. |
| C-05 | Glossary source location (B2 OQ-6: `scripts/glossary.json` vs a `docs/` path) | **`scripts/glossary.json`** (`hh-glossary/1`). B2 REQ-LB-123 and C3 REQ-LC-228 already agree; the file is a generator input of both the site and the `docs/glossary.md` generated block, like `scripts/claims-lexicon.json`. An edit to it runs full CI, which is correct because it changes site output. | R8.11 creates it; R8.20 extends the entry set. |
| C-06 | OQ-C3-10: broken references inside frozen notes (C3 counted 21 in 50, 51, 53 and 23; this session's detector run counts **43**, now including note 52) | **Report-only, classified before freezing.** The detector's hits are (a) prospective paths of files Round 8 creates (`docs/concepts.md`, `program/README.md`, …), (b) relative paths inside quoted drafts written against another base (note 52's README draft is root-relative), and (c) non-links the detector misparses (`1−p`, `…`, `target`, `ADR-NNNN-….md`). The coordinator records one dated classification table (path, count, class a/b/c) in the launch ledger change log before O3; no frozen note is edited. R8.31's refresh-repo-docs pass re-runs the detector and dispositions the set as `report-only (frozen note; classified <date>)`; a hit outside the classified set fails it. | REQ-LH-030. This note uses only links that resolve from `docs/design/`; prospective paths appear in code spans. |
| C-07 | Headline wording: A1 CL-05/brief §5 "no difference detected" vs B2 F2 (`site_banned` "no difference") | **Q-L9 governs** ("Test-outcome, strict"): "the pre-registered Holm test separated neither Pi nor Claude Code from mini-swe-agent (adjusted p = 1 for both); this does not show that they perform alike" (B2 REQ-LB-137), on every surface. | A1 REQ-LA-004 stays (ban list); CL-05's candidate sentence is superseded by the registered template; no lexicon amendment. |
| C-08 | Numeral precision: A1's one-decimal register and REQ-LA-017 goldens ("47.0 %", "−6.9") vs B2 F3 (strict REQ-XF-021 D-2) | **Q-L9 governs:** strict REQ-XF-021 with B2's governing-interval rule and integer-exact D-2 functions ("47% vs 46%, −1 point (95% credible interval −7 to +6)"). REQ-LA-017 is adopted for its registration rule and **superseded for its goldens** by REQ-LB-104. | The claims register's numerals are regenerated from the registry (R8.12); docs and kit quote generated sentences only. |
| C-09 | D2's v0.2.0 publish vs crate names already owned at 0.1.0 (D1 F11: `publish-order.sh` phase 3 stops a re-publish) | **D2 governs:** ownership- and version-aware verdicts `free` / `ours-update` / `already-published` (with `--resume`) / `VERSION_EXISTS` / `TAKEN` (REQ-LD-126); the real `--check-only` at 0.2.0 expects 49 `ours-update` + 1 `free` (`hharness-runner`). 0.2.0 is the correct semver step (D1 F12). | R8.5 builds the verdicts; R8.26 records the check-only run; R8.27 publishes under the confirmed act. |
| C-10 | "Dated notes appended to frozen spec" (B2 REQ-LB-127 "frozen-spec notes appended"; B4, C3 likewise) vs the guard's byte pin on `docs/experiments-spec.md` (the Round-6 register's `supplement_sha256`; C2 F7/F15) | **Never inside the frozen bytes.** A dated note against a frozen `REQ-X*` requirement is (1) the owning ADR, (2) one `## Spec amendments applied` line per requirement in the manifest — the 2026-11-07 and 2026-11-16 "experiments spec §… register row" precedent — and (3) the launch spec's amendment register (Appendix F). Appending inside `docs/experiments-spec.md` would change the pinned sha and fail the guard's frozen-source leg. | REQ-LH-024; Part 5 lists every amendment line. |
| C-11 | Gate and HUMAN names in the notes (`GATE-LP1`, `GATE-LP2`, `GATE-DX1`, `GATE-LAUNCH`, `HUMAN-L<n>`, `GATE-L<n>`) vs the stock id grammar `^(HUMAN-H|GATE-G)?[A-Z]+[0-9]*[A-Z]*(\.[0-9]+[a-z]?)?$` (layout.md l.72) | **Stock grammar governs:** markers are `GATE-G40…G48` and `HUMAN-H22…H28` (Part 4). The note names survive only as **aliases** in the marker's `Alias:` header bullet and slug (the GATE-G36 "Alias: GATE G-P4-C" precedent), never as chain ids, `gate_row` tokens, `PHASE_GATES` entries or absent-block `gate` strings. | B4 REQ-LB-313's prefix hazard (`GATE-G4` ⊂ `GATE-G40`) is real for the new ids: token matching (R8.9) lands before any `GATE-G4x` enters `PHASE_GATES` (REQ-LH-034). |
| C-12 | C2's ticket ids `DOC8.a/b/c` and E2's `E2-T1…T5` vs `CHAIN_ID` (`\.\d+` after the dot; no hyphen) and the minimal tail's `DOC8.1` | Round-8 ids are `R8.<n>`, the tail is `CAP8.1`, `CAP8.2`, `DOC8.1`. DOC8.a/b/c → R8.6/R8.7/R8.30; E2-T1…T5 → R8.12/R8.29/R8.32/R8.33. | The note-level names stay as aliases. |
| C-13 | B4 F20 "DS-1, DS-0b in the same ticket's resume" after the HUMAN readout vs the chain rule (a ticket never waits on a gate mid-run) | Prep ticket (R8.21) → confirmation gate (GATE-G42) → execution folded into the next ticket's first leg (R8.22 runs DS-1 and DS-0b, then mints the LP1 drafts that pin R1). | One fewer row than a separate execution ticket. |
| C-14 | GATE-LAUNCH as the round's GATE-ACCEPT (E2 F22 puts it last) vs GAP-DX1 after the freeze (Q-L11, Q-L63) | **Two gates.** GATE-G45 (LAUNCH) authorizes posting at the launch commit; GATE-G48 (the tail's accept role) accepts the round after the freeze, GAP-DX1 and its reconciliation. They are distinct decisions ≥ 7 days apart (Round-6 precedent: publication GATE-G31 before acceptance GATE-G32). | The minimal tail sits at the end (Part 3). |
| C-15 | C3 §D8/§D9 closing refresh (DOCS-7) **before** acceptance vs the minimal tail's DOC row **after** its gate | The closing reader/agent-docs refresh is a product ticket (R8.31) before the acceptance run; the tail's DOC8.1 is the post-launch refresh (status Current state, launch outcome, GAP-DX1 state). | Cold readers test the final docs. |
| C-16 | Guard versions: C2 REQ-LC-105 sets `GUARD_VERSION 1.2.0` for the relocation resolver vs the Round-8 guard extension, which lands first | R8.1 ships guard **1.2.0** (Round 8); R8.6's relocation resolver ships **1.3.0**. | C2's acceptance ("guard output equal to the pre-move baseline") is measured against 1.3.0 on an empty map, then the move. |
| C-17 | D2 REQ-LD-156 (a HUMAN legal-decision entry LIC-1 before any `LICENSE-APACHE` commit) vs Q-L15 (already decided: "Restore canonical") | Q-L15's verbatim is the LIC-1 decision; GATE-G40's readout re-records it with its verbatim and receipt date. No separate HUMAN row. | R8.5 cites GATE-G40 for the licence commit. |
| C-18 | A3 F15's five DX1 HUMAN rows vs the H18/H21 consolidation precedent | Three HUMAN rows (readiness; integrity review; reconciliation + merge) plus the spend gate GATE-G46 and the publication gate GATE-G47, which replaces A3's "HUMAN — publication". Balance reads ride the readiness and reconciliation rows. | Part 4. |
| C-19 | DS-2 (the DX1 archive upload) per-act confirmation (B4 F17) vs the path list being unknown until the window seals | DS-2 is an act row in GATE-G46's readout with a frozen command template, the role allow-list from GATE-G42's REQ-XH-105 ruling and the rule that the manifest sha256 is recorded at execution; any deviation from the template refuses and re-presents (the GATE-G26 upload-authorization precedent). | R8.36's fleshed body carries the DS-2 leg. |
| C-20 | E2 REQ-LE-136 ("any later commit touching … `docs/` … re-opens the affected items") vs the acceptance run's own records under `docs/build/` | Refined: only public surfaces re-open items (README, `CHANGELOG.md`, licence files, the C3 reader set, `docs/results/`, `docs/launch/`, `scripts/site/`, `docs/results/site-data/`). Build-memory records under `docs/build/` and `docs/tickets/` do not. | REQ-LH-029. |
| C-21 | E2 F22 puts the claims tokenizer under DOCS-1 ("DOCS-1 for the tokenizer owner") vs the trace tool needed before the site batch | The tokenizer's home is `scripts/claims/` (R8.12); R8.19's `numbers` leg imports it (REQ-LE-118: one module). | R8.12 precedes R8.19. |
| C-22 | A1 F18 ("128-hex in five fields") vs B4 F3 (120 hex, 8 fields of 5 records, three current heads) | **B4 governs**; REQ-LA-011's mutation uses B4's exact value; batch 1 supersedes the phase-3 head for correction only (REQ-LB-318). | R8.2's correction note and R8.9's shape leg. |
| C-23 | A2 F7's P4-C network cell ("allowlisted") vs A3 F3 (the HH-native agent ran with no network) | **A3 governs**; every P4-C ↔ HF statement says "no network" (REQ-LA-208). | The external record's method-differences row (R8.16). |
| C-24 | Brief §3 candidate causes ("900 s verifier cap", "rc −15 timeouts") vs A3 F6 | **A3 governs**; both phrasings are banned as causes (REQ-LA-209). | R8.10's lexicon, R8.16's record. |
| C-25 | A2 REQ-LA-103 (byte-for-byte rerun) vs B4 F12 (HF rebuilds `results/` in place) | **B4's two recompute classes:** `derived: offline` (CI recomputes every aggregate from committed per-task counts) and `ingest: online-while-served` (an agent act; after HF moves on it records `unavailable{pinned_bytes_not_served}`). | R8.16. |
| C-26 | Build-time wording: D1 REQ-LD-011 (7.5–10.6 min), C3 F5 (42 s – 10 min 37 s), E2 F8 (41–120 s under load) | The R8.29 clone-timing record governs; README and getting-started state a range that brackets its medians and cite it (REQ-LE-129). Interim copy (R8.19, R8.24) cites C3 F5's dated samples. | No "5 minutes" for a source build. |
| C-27 | CHANGELOG ownership: D2 F15 (derivation, checker) vs C3 §D6 (voice) | One owning ticket, R8.25, applies D2's derivation and checker in C3's voice (C3 F13 already agrees). | REQ-LD-134 and REQ-LC-247 share an owner. |
| C-28 | `getting-started.md` edited by three streams (D2 REQ-LD-116; C3 REQ-LC-254; E1 REQ-LE-014; E2 REQ-LE-129) | One owner per section, in order: R8.4 (help, discovery), R8.19 (build-time table, two clone paths, crates hedge), R8.27 (release facts after publish), R8.29 (measured ranges). | Each ticket keeps the `examples` block byte-identical. |
| C-29 | B1 REQ-LB-001 (fixture pages internal-only) vs B4 REQ-LB-302 (fixtures retired) | Both, in order: R8.8 keeps them internal-only; the LP1 landing commit (R8.23) removes them from the input set (Q-L19). | No early input change. |
| C-30 | C3 §D9 "DOCS-5 after the B-stream publication batch merged" vs a stacked chain that merges only at checkpoints | "Landed on the stack" suffices for authoring (the site-data sentences exist on the branch after R8.23); only public-URL work (deploy verification, kit images, cold readers, GH-1) waits for a merge checkpoint. | HUMAN-H22/H23 (Part 4). |
| C-31 | E2's machine-readable register (`scripts/claims/register.json`) vs A1 REQ-LA-018 ("or equivalent spec appendix") | Both: the launch spec's Appendix B carries the ratified CL/NR rows; R8.12 commits `scripts/claims/register.json` generated from it, with a test that the two agree. | The JSON references the sentence registry; it never copies numbers (REQ-LE-116). |
| C-32 | Brief W8-2 ("the HF dot plot carries the X thread") vs LP1 gating | Resolved by E2 F21-9: thread images are captured only after the LP1 deploy is verified (R8.29). | — |
| C-33 | Q-L1 option text "winner's-curse shrinkage", "same accuracy" vs `site_banned` "winner" and REQ-XD-224 | Q-L9 plus C3 REQ-LC-257: banned on every surface; the concept is "the exploratory estimate was optimistic, as the design predicted". | `docs_banned` (R8.19) and `plain_banned` (R8.10). |

**Requirement-id collisions.** None: the 474 candidate ids are distinct (computation, F4). Overlaps are handled as alias groups in Part 8.3: ids are never renumbered; the primary keeps the requirement, the alias is dispositioned `merged-with(<primary>)` in the Round-8 coverage register (the Round-6 register precedent), and an alias that only refines its primary stays `adopted` with the same owner.

---
## Part 2 — Implementation units (proposed ticket slices)

Sizes are for the Q-L7 target (a fresh top-level Opus-class session, 1M context, headless, auto-compaction as a soft ceiling): **S** ≤ 600 changed source/test lines, **M** ≤ 1,500, **L** ≤ 3,000, each excluding generated files, goldens, fixtures and records; the focused-context estimate stays under about 40 % of the window so verification and compaction have room. A ticket measured over its budget at run time stops at its next boundary for a scoped `decompose-spec` split (Round-6 rule). "Acceptance" names the dominant AC kind (D deterministic, A agentic); every ticket also carries the universal phase-gate AC. "CI" is ADR-0362's mode: **full** when anything outside `docs/` and `research/` changes. The REQ ids each unit discharges are in Part 8 (counts here). Note-level slice names are kept as aliases.

| unit | title (alias) | scope (deliverables) | REQ (n) | key anchors (from the notes) | depends on | acc. | size | CI |
|---|---|---|---|---|---|---|---|---|
| R8.1 | Round-8 guard extension (GUARD-L) | `hh-supplement-guard/1` 1.2.0: third frozen source `docs/launch-spec.md` + the Round-8 REQ-L coverage register (`docs/build/planning/<D>_round8-coverage.{md,json}`, pattern `REQ-L[A-H]-[0-9]+`) with register/owner/count legs; Round-8 marker, skeleton, window and spend-gate legs (generalise `check_markers6`/`check_window6`, `SPEND_GATES` gains GATE-G46); act-readout legs (an executed act needs a prior per-act confirmation entry with `verbatim_sha256`; HUMAN act readouts land only at `DONE`/`DECLINED`, never `PARTIAL`); gate-cell `unused{…}` counted as dispositioned in dependency checks; `LATER_ROUND_ID` for Round 9; dated, append-only GATE DECISIONS restatement of GATE-G39 (readout `Status: PASSED`, no decision row → the HOLD); dated baseline amendments for the two unexplained stock warnings; chainTip/buildBranchBase set to resolvable refs at registration; both fixture batteries green (supplement guard 27 ✓/10 ✗ and abort; dispatch driver 17/5 at baseline, C2 F9); `docs/build/tools/README.md`; Round-8 scope ADR. | 3 + REQ-LH | C1 F12, C2 F9, F7; guard l.57, l.124, l.188–228, l.1095–1300 | GATE-G40 | D | M | full |
| R8.2 | Record corrections + spend rollup (B4-T5) | `docs/build/reports/<D>-launch-record-corrections.md` (+sidecar, machine block) RC-1…RC-12; dated LEDGER corrections: the `hf_` finding (Q-L54; upstream `FAKE_HUGGINGFACE_TOKEN_2`, byte-identical, no rotation, closed; the "w4x unaffected" line corrected, counts and sha256 only); dated notes: P4-C completion inherited metadata (Q-L42), Pi `write-compressor` exit 134 under §6.8 (Q-L56, no re-fold), P2 Δ-interval gap vs §6.11 (A1 F2c), mini integrity fields, `build-cython-ext` re-admission trace (REQ-LA-211); `scripts/spend/spend_summary.py` + `hh-spend-summary/1` record (Q-L13 per-round + range; Q-L23 PHASE_SPEND untouched); creates the single Python codec home `scripts/site/hhsite/records.py`. | 7 | A1 F2/F3/F13/F15/F18; B4 F3–F7, F13, F16; E1 F2; A3 F2, F4 | R8.1 | D | M | full |
| R8.3 | Secret-scan and legal hygiene | committed benchmark-fixture registry (by sha256, never value); `hf_token` pattern dated row + regression pin; upload receipts record a per-member prescan outcome; narrow the two broad gitleaks allowlists (Q-L55) + ADR, full-history scan still rc 0; TB 2.1 attribution through the third-party-notices generator (`--check` drift); the terms record (Anthropic, Ollama, HF; URLs, dates, retrieval) the About page cites. | 6 | E1 F1–F7, F13, REQ-LE-004/006/011/015/017/018 | R8.1 | D | M | full |
| R8.4 | CLI help, discovery, minimal human output (R8-CLI) | kernel-free help pre-dispatch step and static help table with forward/reverse completeness tests; discovery `--kernel-cmd` → `HH_KERNEL_CMD` → beside `current_exe()` (and its canonical path) → `PATH`; single-program spawn of discovered paths; `config explain` resolution + kernel-free; `hh --version`; stderr summaries; 16 new / 7 updated tests; getting-started/reference edits (REQ-LD-116); CLI ADR. | 24 | D1 F1–F7; D2 F1–F8 | R8.1 | D | L | full |
| R8.5 | Release tooling and licence (R8-REL-PREP + R8-COMPAT) | retire the v0.1.0 schema hash (compat matrix regenerated via `check-drift.sh`); `bump-version.sh` (not run); `changelog-candidates.py` + `check-changelog.sh`; `publish-order.sh` verdicts + confirm-guarded publish mode with self-tests; `check-publish-metadata.sh` legs; per-crate licence symlinks; `[workspace.package]` repository → HarnessHarness, homepage → the results site (Q-L50); canonical Apache-2.0 text (Q-L15; LIC-1 = GATE-G40 record); `release.yml` (ubuntu-22.04 legs, glibc ≤ 2.35 check, archive contents, tag guard, CHANGELOG notes, draft release, help/doctor smokes); MAINTAINING Releasing (Q-L51); v0.2.0 release ADR (Q-L14 three binaries). | 19 | D1 F9–F16; D2 F9–F16 | R8.4, R8.3 | D | L | full |
| R8.6 | Docs relocation machinery (DOC8.a) | `docs/program/relocations.jsonl` (`hh-docs-relocation/1`, empty), `docs/build/tools/relocation.py` used by `Guard.path()` and `check_round6_coverage.py` (guard 1.3.0), fixture-runner map copies + three negative cases, `gen-redirect-stubs.py`, `check-relocations.sh` + self-test + CI step, `history.policy`, the relocation ADR with the 424-link census (Q-L12). No file moves. | 9 | C2 F5, F7, F8, F11, F14, F15 | R8.1 | D | M | full |
| R8.7 | Docs move (DOC8.b) | commit 1 = 16 pure renames (15 program files + `experiments.md` → `examples.md`); then stubs, map entries, consumer literals, living rewrites, `docs/program/README.md`, `docs/README.md` restructure (H2 "For maintainers" › H3 "How documentation changes", C-02), GOVERNANCE/AGENTS/tools README, manifest amendment lines per moved file; PR states "merge commit, no squash" (Q-L44). | 25 | C1 F13–F17; C2 F1–F15 | R8.6 | D | M | full |
| R8.8 | Site CI hardening and correctness (B1) | repair `test_phase4c`; public profile, `check-publication.sh` and the site batteries in the `ci-mode: both` step; S1 minimal (phase-2 pages from `p2-fp`, overview builder, fixture pages internal-only, availability-leg predicate); S2 source commit; S3 method sections from pinned inputs; S4 completion-first with dates from the publication record + emitter parameters in `hh-runner`; S6; S7 + escaped-markup leg; ppm/µ$ units; text-span provenance; stale strings; links-leg commit segment. | 17 | B1 F3–F17, F22, F26 | R8.2 | D | L | full |
| R8.9 | Publication units and validator strictness (B4-T1 + T2) | units `external`, `spend` (filename, `PHASES`, `PHASE_GATES`, pages prefix); token gate matching; strict legs for heads and launch-gated records (64-hex, scan refs at the pinned revision, card ref, sidecar form, readout `PASSED` + records table); unit gating, fragments (`data-unit`), absent fallbacks; `build.py --inputs-overlay` (internal-only); `manifest.json` literals; `origins.json` `reference_links` (Q-L21); `verify-deploy.py` + `hh-site-deploy-verify/1`; publication README/CHECKLIST; site IA/units ADR. | 14 | B4 F1–F8, F14, F18, F19 | R8.8 | D | L | full |
| R8.10 | Plain-language layer I | `scripts/site/config/sentences.json` (`hh-site-sentences/1`) K1–K11 templates (incl. external, gap, spend, pending/declined diagnostic variants with fixture goldens), integer-exact D-2, D-9 `rel_change`, D-10…D-13, closed predicate language, no-promotion lattice, `plain_banned` + `class_words`, `sentences` leg and `verbatim88`, `test_sentences.py`, export for docs (`--readme-findings`), plain-language ADR (+ `docs_banned` decision, Q-L47). | 34 | B2 F1–F9, F12, F14–F16 | R8.8 | D | L | full |
| R8.11 | Plain-language layer II | one "Scope & caveats" disclosure (collapsed, evidence class in summary, expanded in print, Q-L33); D-10/D-11 de-duplication; `labels-once` leg; `scripts/glossary.json` + `/glossary/` source + docs block generator; CSP-neutral tooltips; `gloss` leg; mutations B2-M1…M12; legs 16–18 in both profiles in CI. | 16 | B2 F10, F11, F13 | R8.10 | D | M | full |
| R8.12 | Claims register and trace tool (E2-T1) | `scripts/claims/register.json` (`hh-claims-register/1`) from the spec's Appendix B; shared tokenizer module; `scripts/claims/trace.py` + `check-claims-trace.sh` (eleven legs) + per-leg self-test + CI step; `hh-claims-trace/1` records; `@short` registered variants; NR rows and the committed dated line-census record (Q-L64). | 18 | A1 register; E2 F4–F7 | R8.11 | D | M | full |
| R8.13 | Chart kit and identity tokens (S-1) | `hhsite/charts/` (row kernel, marks, two renders, label placer, integer/Decimal geometry, provenance, envelope v2), `LAYOUT_FUNCS`, `--heat-*` and spacing tokens + `test_tokens.py`, golden infrastructure, specimen update. | 16 | B3 F3, F7, F17 | R8.8 | D | M | full |
| R8.14 | Phase 2–4 pages and charts (S-2 + S-3) | `/phase-2/` overview (K1, chart (a) HH-only, cards), `/phase-2/fp/`, noise (h), reliability (c), cost strip + frontier refusal; `/phase-3/` ladder (j); `/phase-4/` completion-first, §8.8 pair, shrinkage (d) minimal mode, paired cost readout (e), history block; block-order test; chart-(d) figure export hook for docs. | 12 | B3 F4, F5, F8–F12, F15 | R8.11, R8.13 | D | L | full |
| R8.15 | Home, IA, reader pages, metadata, disclosures (S-4 + S-5) | nav (Findings · Experiments · External reference · Method · Spend · Data), phase strip, footer, home (hero, three cards with minis, strip, experiments list), `/how-to-read/`, `/glossary/` page, `/404.html`, About (terms record, Claude Code disclosure Q-L17, non-affiliation, no logos); per-page meta, canonical, OG/Twitter, sitemap, robots, apple-touch icon, numberless OG image (Q-L39) via `raster.py`, `meta` leg. | 19 | B3 F4–F6, F16, F18; E1 F8, F14 | R8.14, R8.3 | D+A | L | full |
| R8.16 | External-reference and gap records (B4-T3 + T4; A3 X7) | `scripts/external/hf_reference.py` (`hh-external-reference/1`, v0.1.12 pins, derived-only per Q-L29, both interval families per Q-L30, low − high paired diffs, agent-limit hits, `--check-offline`/`--check-online`, tamper fixtures); `gap_extract.py` (read-only act on the operator machine over retained roots, manifest-chain verified, labels not paths) and `gap_analysis.py` (`hh-gap-analysis/1`, ranked causes); all committed as build records, not site inputs. | 34 | A2 F1–F14; A3 F1–F11; B4 F12, F13 | R8.2 | D | L | full |
| R8.17 | External, per-task, method and spend renders behind absent states (S-6 + S-7 + B4-T7) | `/external/` (charts (a′), (b) excerpt, (i) gap ledger, (k) effort, method-differences matrix, diagnostic `pending{operator_spend_gate}`), external styling sub-check, P2 per-task grid (lexicographic-order equality test), method pipeline (g) with instance rows, `/spend/` cumulative step chart (Q-L36), site-data interface; everything exercised by overlay fixtures and designed absent states until LP1. | 21 | B3 F9, F13–F15, F20; B4 F15, F19 | R8.9, R8.14, R8.16 | D | L | full |
| R8.18 | Screenshot review tool and run 1 (S-8) | `scripts/site/review/shoot.py` (iframe harness below 500 px, DOM probe A1–A12, HF rubric), `#open=all`, review record; first run over every page; JSON + hashes, ≤ 4 PNGs (Q-L40). | 2 | B3 F2, F19 | R8.15, R8.17 | A+D | M | full |
| R8.19 | Reader-docs machinery and current-state docs (DOCS-1 + DOCS-4) | `check-reader-docs.sh` (lexicon, jargon, commands, numbers, anchors, diagrams, result markers) + self-test + CI; `docs_banned`; spine-scoped position mutations; `docs/style.md`; `docs/assets/README.md`; `status.md` Current state over a byte-identical History; results README summary; evidence cards within pins; getting-started build-time table, two clone paths, crates hedge. | 34 | C1 F3–F10, F18–F20; C3 F1–F4, F9, F12; E1 F15 | R8.7, R8.12 | D | L | full |
| R8.20 | Concepts, glossary, experiments explanation, tutorial, diagrams (DOCS-2 + DOCS-3) | `concepts.md`, `glossary.md` (prose + generated block; entry set extended), `how-experiments-work.md`, `tutorial-first-experiment.md` (+ EX-02 `HH_EXAMPLE_REPORT` hook and test; `check-examples.sh` tutorial leg), architecture component map, hero and hash-chain SVG pairs, Mermaid G2–G6, exported data figures under `docs/assets/generated/`. | 12 | C3 §D3.1–3.3, §D3.5, §D4, F7, F11 | R8.19, R8.14, R8.11 | D+A | L | full |
| R8.21 | Dataset scan, card v2 and act table (B4-T6) | `scripts/dataset-scan.py` (`hh-dataset-scan/1`), DS-0 at `65d470e5` over all members incl. 42/42 OCI images (Q-L28) with the REQ-XH-105 role census; card `docs/results/dataset/<D>-dataset-card.md` (Q-L22 front matter, canary, attribution, sanitization scope, third-party section); GATE-G42 readout drafted `PENDING` with DS-1/DS-1R act rows. | 10 | B4 F9, F10, F17; E1 F3, F7, F9, F11 | R8.3, R8.9 | D | M | full |
| R8.22 | LP1 preparation | DS-1 (confirmed upload through `hf-upload.sh`, Q-L27) and DS-0b delta scan; `scripts/site/mint-publication.py`; five draft records (phase-2, phase-3 correction-only, phase-4, external, spend), pinning R1 (Q-L43); GATE-G43 readout `PENDING` with the records table, per-unit input diffs, overlay tree sha256 for both profiles, the checker transcript and the rulings relied on; conditional REQ-XH-105 deviation ADR. | 3 | B4 F15–F17 | GATE-G42, GATE-G41, R8.16, R8.17, R8.20 | D | M | full |
| R8.23 | LP1 landing commit | commit C only: `inputs.json` (13 added, 3 retired), `build.py --emit`, stale site-data removed, the five records byte-equal to the signed drafts + sidecars; bookkeeping. | 4 | B4 F1, F15 | GATE-G43 | D | S | full |
| R8.24 | README, docs map reader copy, FAQ (DOCS-5) | README per C3 §D1 (generated findings block, HF paragraph, Try it, spine "Readiness at a glance", reference-style links, badges), `docs/README.md` reader sections, `docs/faq.md`. | 16 | C3 §D1, §D3.6, F2–F6, F10 | R8.23, R8.20 | D+A | M | full |
| R8.25 | CHANGELOG, doc counts and repository-act drafts (R8-CHANGELOG + R8-GH-PREP) | `[0.2.0]` (rounds 5–8, cited ids; 0.1.0 artifacts carried the reworded licence, Q-L15); unreleased notes moved verbatim; 50 crates / 55 members; GH-1…GH-11 act rows, branch selection rule + TSV recipe, issue drafts (8–12), label set incl. triage labels (Q-L61), expected secret-scanning alerts with dispositions; description text audited by the trace tool. | 10 | D2 F15, F17–F19; C3 §D6; E2 F20 | R8.24, R8.5 | D+A | M | full |
| R8.26 | Version bump and pre-release evidence (R8-BUMP) | bump to 0.2.0 (last code change before the tag); `cargo test --workspace` counts; `cargo publish --workspace --dry-run`; `publish-order.sh --check-only` (49 + 1); `check-docsrs.sh`; release act rows REL-1…REL-4 appended to the GATE-G44 readout drafted `PENDING`. | 5 | D1 F11–F13; D2 F9, F12 | R8.25 | D | M | full |
| R8.27 | Execute confirmed external acts + release record | VD-1 on the merged main; REL-1 dispatch dry run at the main SHA; REL-2 tag; asset and `SHA256SUMS` verification; REL-4 crates publish (Q-L66); REL-3 un-draft; post-publish verification and `cargo install` smoke; release record; status Availability; README "Download a release"; GH acts in dependency order; merged-branch batches and per-branch acts (Q-L53 keeps `claude/experiments-spec`; Q-L52 `deleteBranchOnMerge` stays off). | 18 | D2 F12, F13, F17, F18, F20 | GATE-G44 | D | L | docs + external |
| R8.28 | Reproduce guide and dated write-up (DOCS-6) | `reproduce-results.md` executed from a clean full clone with the deploy-equality step (VD-1 exists); `docs/results/YYYY-MM-DD-first-results.md` living draft, dated at GATE-LAUNCH (Q-L48). | 3 | C3 §D3.4, §D3.7, F8 | R8.27 | D+A | M | docs |
| R8.29 | Launch kit, clean-clone timing, review run 2 (E2-T2 + T3) | `docs/launch/` (README, `hn-brief.md` fact sheet only, `x-thread.md`, `courtesy-note.md`, `answer-notes.md`, `triage.md`, `as-posted/`); kit images as element captures of the verified deployment; `scripts/launch/clone-timing.sh` (macOS, Linux container; release, full and code-only paths; three samples per cell) and record; measured ranges in README/getting-started; S-8 run 2 against the deployment. | 14 | E2 F1–F4, F8, F16–F20 | R8.28 | A+D | L | full |
| R8.30 | Launch-program files relocation (DOC8.c) | map append, stubs, guard inputs through `Guard.path()`, program-index section; guard output equal before and after (Q-L45). | 1 | C2 F14, REQ-LC-119 | R8.29 | D | S | docs + tools |
| R8.31 | Closing reader/agent-docs refresh (DOCS-7) | §D8: agent-docs (0 issues), refresh-repo-docs full audit (0 broken references in living reader docs; frozen-note set classified, C-06), mode-map completeness, the docs checker battery in both modes. | 3 | C3 §D8, F14 | R8.30 | D+A | M | docs |
| R8.32 | Launch acceptance run (E2-T4) | at the launch commit (HUMAN-H23): checker battery transcript, mirror full-history gitleaks, claims trace over every surface, three agent cold readers + blind grader (build-harness subagents, Q-L49), deploy verification, security and release re-reads; GATE-G45 readout drafted `PENDING` with per-item evidence. | 10 | E2 F6, F9–F14; C3 §D7 | HUMAN-H23 | D+A | M | records |
| R8.33 | Day-7 closeout (E2-T5) | launch outcome record, triage summary, freeze compliance (no violating merge), scoped-insert routing list, Round-9 decision prompt. | 3 | E2 F20 | HUMAN-H25 | D | S | docs |
| R8.34 | GAP-DX1 machinery I (X1, X2, X4) | open-minus-answer-keys epoch constructor + `hh-w1 freeze` flag + epoch record + tests (permanent deny beats global allow; non-public denied; verify layer unchanged); the egress-epoch ADR; two-arm hosted driver with pair launch; reachability probes; §6.8 retry mapping incl. exit 134; stop rules; arm-B integrity stop. | 5 | A3 F12, F14 | R8.33 | D | M | full |
| R8.35 | GAP-DX1 machinery II (X3, X5, X6) | `hh-gap-dx-prereg/1` and `hh-gap-dx-results/1` emitters + check script; permutation, Newcombe and stratified-bootstrap estimators; manipulation-check fold; quote and spend-bound records; site seal (`FIXTURE_GATED_SCHEMAS`); mints the frozen pre-registration (hash before subjects) and the quote. | 7 | A3 F12, F13; B4 F11 | R8.34 | D | M | full |
| R8.36 | GAP-DX1 window (skeleton) | fleshed only after GATE-G46 PASSED by a scoped `decompose-spec` insert: provision, probes, 84 trials, teardown, harvest, DS-2 + DS-2b, settlement records. | 0 + REQ-LH | A3 F12, F13, F15 | GATE-G46 | D | M | external |
| R8.37 | GAP-DX1 fold, v2 records, LP2 drafts | frozen results record after HUMAN-H27; claims from templates; `gap-analysis` v2, `spend-summary` v2; two draft records; GATE-G47 readout `PENDING`. | 2 | A3 F12; B4 F15 | HUMAN-H27 | D | M | full |
| R8.38 | LP2 landing commit | commit C for `external` and `spend` only. | 0 + REQ-LH | B4 F15 | GATE-G47 | D | S | full |
| CAP8.1 | Gap analysis (tail) | fresh-context verdicts over the Round-8 coverage matrix before any run ledger; seam hunt. | REQ-LH | tail template | HUMAN-H28 | A | M | records |
| CAP8.2 | Closure (tail) | the two sums; spend per kind from HUMAN-H28; VD-2 and live reads; routing register for every unsatisfied REQ-L id (owner + trigger); lead-token reconciliation. | REQ-LH | tail template; CAP6.2 precedent | CAP8.1 | D+A | M | records |
| DOC8.1 | Post-launch docs refresh (tail) | `refresh-repo-docs` then `agent-docs` over the landed state: status Current state (launch, GAP-DX1 state), results README, AGENTS. | REQ-LH | tail template | GATE-G48 | A | S | docs |

---
## Part 3 — DAG and the linear chain

### 3.1 Dependency DAG (edges are "must land before")

```text
GATE-G40 ─► R8.1 (guard 1.2.0) ─┬─► R8.2 (corrections, rollup, records.py) ─┬─► R8.8 (B1) ─┬─► R8.9 (units/validator) ─────────────┐
                                │                                           │              ├─► R8.10 ─► R8.11 ─► R8.12 (claims)  │
                                │                                           │              └─► R8.13 (kit) ──┐                   │
                                │                                           │        R8.11 + R8.13 ─► R8.14 ─► R8.15 (+R8.3)     │
                                │                                           └─► R8.16 (HF ref + gap records) ──┐                 │
                                │                          {R8.9, R8.14, R8.16} ─► R8.17 ─► R8.18 ─► GATE-G41  │                 │
                                ├─► R8.3 (secret-scan/legal) ──► R8.15, R8.21, R8.5                            │                 │
                                ├─► R8.4 (CLI) ─► R8.5 (release prep)                                          │                 │
                                └─► R8.6 (relocation machinery) ─► R8.7 (move) ─► R8.19 (+R8.12) ─► R8.20 (+R8.14, R8.11)        │
{R8.3, R8.9} ─► R8.21 ─► GATE-G42 ─► R8.22 (+GATE-G41, R8.16, R8.17, R8.20) ─► GATE-G43 ─► R8.23 (commit C)
R8.23 + R8.20 ─► R8.24 ─► R8.25 (+R8.5) ─► R8.26 ─► HUMAN-H22 (merge 1) ─► GATE-G44 ─► R8.27 (acts, release, VD-1)
R8.27 ─► R8.28 ─► R8.29 (kit, timing) ─► R8.30 (launch-set move) ─► R8.31 (closing refresh) ─► HUMAN-H23 (merge 2)
HUMAN-H23 ─► R8.32 (acceptance) ─► HUMAN-H24 (human reader, courtesy note) ─► GATE-G45 (LAUNCH) ─► HUMAN-H25 (posts, week) ─► R8.33
R8.33 ─► R8.34 ─► R8.35 (prereg + quote minted) ─► HUMAN-H26 ─► GATE-G46 (spend) ─► R8.36 (skeleton → flesh) ─► HUMAN-H27
HUMAN-H27 ─► R8.37 ─► GATE-G47 (LP2) ─► R8.38 ─► HUMAN-H28 (reconcile + merge 3) ─► CAP8.1 ─► CAP8.2 ─► GATE-G48 ─► DOC8.1
```

**Truly parallel in the DAG** (their order in the linear chain is a choice): the four early branches after R8.1 (records, security, CLI, docs machinery); R8.13 with R8.10/R8.11; R8.16 with the whole site renderer line; R8.19/R8.20 with R8.21. **Strictly sequential:** corrections before any surface that states the corrected values; renderer fixes before any input-set change; every rendering ticket and the mock-review gate before the LP1 drafts (so the operator previews the final design, B4 F15); DS-1 before the drafts (they pin R1); signature before commit C; the bump before the merge before the tag; the release before the kit and timing; the merge before every public-URL check; GATE-LAUNCH before posting; the freeze before any DX1 window; GATE-G46 before the window body exists; the integrity review before the results freeze; the reconciliation before closure.

### 3.2 The linear chain (stacked PRs; each ticket forks from the previous ticket's branch)

Banner: `### Round 8 — <date -u +%F at decomposition> · launch readiness (decompose-spec mode=extend; tail=minimal)`. Sequence numbers continue after 344 (the decomposer assigns them; shown here as proposals).

| # | id | kind | scope (one line) | depends on | gate cell |
|---|---|---|---|---|---|
| 345 | GATE-G40 | gate | Round-8 registration review: partition, coverage register, split review, ADR/amendment register, LIC-1, dispatch posture; authorizes R8.1 only | R7.10 | STOP |
| 346 | R8.1 | ticket | Guard 1.2.0 for Round 8 + GATE-G39 decision restatement + baseline amendments + fixture batteries green | GATE-G40 | — |
| 347 | R8.2 | ticket | Record corrections (RC-1…RC-12, LEDGER `hf_`, dated notes) + `hh-spend-summary/1` | R8.1 | — |
| 348 | R8.3 | ticket | Secret-scan and legal hygiene + gitleaks narrowing ADR + TB 2.1 attribution + terms record | R8.1 | — |
| 349 | R8.4 | ticket | CLI help, discovery, minimal human output + CLI ADR | R8.1 | — |
| 350 | R8.5 | ticket | Release tooling, compat hash, metadata, canonical licence, `release.yml` + release ADR | R8.4, R8.3 | — |
| 351 | R8.6 | ticket | Docs relocation machinery (empty map) + relocation ADR | R8.1 | — |
| 352 | R8.7 | ticket | Docs move: pure-rename commit, stubs, rewrites, program index (merge commit) | R8.6 | — |
| 353 | R8.8 | ticket | Site CI hardening + S1–S4, S6, S7 fixes, units, text-span provenance | R8.2 | — |
| 354 | R8.9 | ticket | Publication units, strict validator, gating, overlay, origins, deploy verifier + site IA ADR | R8.8 | — |
| 355 | R8.10 | ticket | Plain-language layer I + plain-language ADR | R8.8 | — |
| 356 | R8.11 | ticket | Plain-language layer II (disclosure, labels-once, glossary, tooltips) | R8.10 | — |
| 357 | R8.12 | ticket | Claims register + claims-trace tool | R8.11 | — |
| 358 | R8.13 | ticket | Chart kit + identity tokens | R8.8 | — |
| 359 | R8.14 | ticket | Phase 2–4 pages and charts | R8.11, R8.13 | — |
| 360 | R8.15 | ticket | Home, IA, reader pages, metadata, disclosures | R8.14, R8.3 | — |
| 361 | R8.16 | ticket | External-reference and gap records | R8.2 | — |
| 362 | R8.17 | ticket | External, per-task, method, spend renders behind absent states | R8.9, R8.14, R8.16 | — |
| 363 | R8.18 | ticket | Review tool + review run 1 | R8.15, R8.17 | — |
| 364 | GATE-G41 | gate | Identity mock review (REQ-XF-101) | R8.18 | STOP |
| 365 | R8.19 | ticket | Reader-docs machinery + current-state docs | R8.7, R8.12 | — |
| 366 | R8.20 | ticket | Concepts, glossary, how experiments work, tutorial, diagrams | R8.19, R8.14, R8.11 | — |
| 367 | R8.21 | ticket | Dataset scan (DS-0), card v2, dataset act table | R8.3, R8.9 | — |
| 368 | GATE-G42 | gate | Dataset acts: REQ-XH-105 ruling + DS-1 confirmation | R8.21 | STOP |
| 369 | R8.22 | ticket | LP1 prep: DS-1, DS-0b, five draft records, readout | GATE-G42, GATE-G41, R8.16, R8.17, R8.20 | — |
| 370 | GATE-G43 | gate | LP1 publication: five records | R8.22 | STOP |
| 371 | R8.23 | ticket | LP1 landing commit (commit C) | GATE-G43 | — |
| 372 | R8.24 | ticket | README, docs map reader copy, FAQ | R8.23, R8.20 | — |
| 373 | R8.25 | ticket | CHANGELOG `[0.2.0]`, counts, repository-act drafts | R8.24, R8.5 | — |
| 374 | R8.26 | ticket | Version bump + pre-release evidence + release act rows | R8.25 | — |
| 375 | HUMAN-H22 | human | Merge checkpoint 1: stack through R8.26; Pages deploys | R8.26 | — |
| 376 | GATE-G44 | gate | External acts: release + repository, per-act confirmations | HUMAN-H22 | STOP |
| 377 | R8.27 | ticket | Execute confirmed acts; release record; VD-1 | GATE-G44 | — |
| 378 | R8.28 | ticket | Reproduce guide + dated write-up draft | R8.27 | — |
| 379 | R8.29 | ticket | Launch kit + clean-clone timing + review run 2 | R8.28 | — |
| 380 | R8.30 | ticket | Launch-program files relocation | R8.29 | — |
| 381 | R8.31 | ticket | Closing reader/agent-docs refresh | R8.30 | — |
| 382 | HUMAN-H23 | human | Merge checkpoint 2: launch candidate | R8.31 | — |
| 383 | R8.32 | ticket | Launch acceptance run + GATE-G45 readout | HUMAN-H23 | — |
| 384 | HUMAN-H24 | human | Human cold reader + courtesy note (≥ 72 h before posting) | R8.32 | — |
| 385 | GATE-G45 | gate | LAUNCH (sixteen pre-registered criteria) | HUMAN-H24 | STOP |
| 386 | HUMAN-H25 | human | Operator posts + first-week triage; freeze to day 7 | GATE-G45 | — |
| 387 | R8.33 | ticket | Day-7 closeout | HUMAN-H25 | — |
| 388 | R8.34 | ticket | GAP-DX1 machinery I + egress-epoch ADR | R8.33 | — |
| 389 | R8.35 | ticket | GAP-DX1 machinery II + minted prereg and quote | R8.34 | — |
| 390 | HUMAN-H26 | human | DX1 account readiness | R8.35 | — |
| 391 | GATE-G46 | gate | DX1 spend gate (+ DS-2 act) | HUMAN-H26 | STOP |
| 392 | R8.36 | skeleton | DX1 window body (fleshes after GATE-G46 PASSED) | GATE-G46 | — |
| 393 | HUMAN-H27 | human | DX1 integrity review | R8.36 | — |
| 394 | R8.37 | ticket | DX1 fold, v2 records, LP2 drafts | HUMAN-H27 | — |
| 395 | GATE-G47 | gate | LP2 publication: `external`, `spend` | R8.37 | STOP |
| 396 | R8.38 | ticket | LP2 landing commit | GATE-G47 | — |
| 397 | HUMAN-H28 | human | DX1 billing reconciliation + merge checkpoint 3 | R8.38 | — |
| 398 | CAP8.1 | capstone | Round-8 gap analysis | HUMAN-H28 | — |
| 399 | CAP8.2 | capstone | Closure: sums, VD-2, live reads, routing register | CAP8.1 | — |
| 400 | GATE-G48 | gate | Round-8 acceptance (`400_GATE-G48__accept.md`) | CAP8.2 | STOP |
| 401 | DOC8.1 | docs | Post-launch docs refresh | GATE-G48 | — |

**Shape:** 57 rows = 38 R8 tickets (one a skeleton) + 2 capstones + 1 docs row = **41 implement-spec rows**, **9 gates** (GATE-G40…G48), **7 HUMAN rows** (HUMAN-H22…H28). The minimal tail (CAP8.1, CAP8.2, GATE-G48, DOC8.1) is contiguous and last, as the guard's tail-roles leg requires. If GATE-G46 records a decline, rows 392–397 take `unused{dx1_declined}` in their gate cells (the R6.47 `unused{scope_end}` precedent) and CAP8.1 follows; R8.1 teaches the guard's dependency check to treat an `unused{…}` row as dispositioned.

### 3.3 Ordering decisions with their evidence

1. **Guard first, dispatched under the documented alternative posture.** The guard is red at baseline (F1). GATE-G40 authorizes R8.1 only; R8.1 dispatches with the guard's route computed in `--no-checker` mode plus the stock validator at 0 violations and the five baseline diagnostics enumerated in the readout — the GATE-G8/GATE-G20 → R5.1/R6.1 precedent (manifest "Round 6 scope"). From R8.2 on, `check-supplement-guard.sh` must return `PASS` with `DISPATCH — <id>` before and after every boundary.
2. **Record corrections early** (R8.2 before any site ticket): A1 F18/B4 F3, F16 and E1 F2 change what a surface may say (the 64-hex pin, the "treated as exposed" wording, the P4-C dates). The rollup lands here so `/spend/` has a source before its renderer.
3. **Renderer fixes before input changes.** B1 F26 proved S1 (minimal), S2 and S7 pass all 15 public legs with no input change; B4 F1 shows any `inputs.json` change refuses even the internal build until its record lands. All of R8.8–R8.18 change only code, config and committed build records; the single input-set change is R8.23's commit C after GATE-G43 (and R8.38 after GATE-G47).
4. **Docs moves before the reader docs** (R8.6, R8.7 before R8.19). Evidence: C2 REQ-LC-120 and C3 §D3's common rule ("living docs never link a redirect stub"; paths are C2's tree); C3 F4 (the "How documentation changes" anchor) lands with the restructure. Moving later would make R8.19–R8.24 write links that R8.7 must then rewrite. The launch-* files move late in their own ticket (Q-L45), after the last authoring ticket that writes prose against the program files and before the closing refresh.
5. **LP1 after all rendering work and the mock review**, so the operator signs the final design (B4 F15); the dataset acts precede it because the records pin R1 (Q-L43).
6. **Release after the site and docs product work, before the kit** (D2 F21; E2 F15): the tag must contain what the docs describe; clean-clone timing and the README release route need the published archives.
7. **Merge checkpoints are explicit HUMAN rows** (F8). A stacked chain never reaches `main` by itself (`mergePolicy: OPERATOR`), but the tag (REQ-LD-136: a merged-main SHA), the Pages deploy (B4 F18) and every public-URL check need `main`.
8. **GAP-DX1 after the freeze**, as a post-launch block inside Round 8 (Q-L10 run it; Q-L11 launch after LP1; Q-L63 no experiment window during the seven-day freeze). Its $0 machinery waits until day 7 as well: the chain pauses during the freeze by design, which also keeps reader-path fixes from triage (scoped inserts `387a…`, REQ-LE-146) ahead of new machinery.
9. **Two acceptance-style gates** (C-14): GATE-G45 for posting, GATE-G48 for the round.

### 3.4 Out-of-chain items

- **Upstream program acts before the chain exists:** O1 synthesis, O2 review, O3 ratification (freezes the launch ledger; writes `docs/launch-decomposition-prompt.md`), the C-06 classification of the frozen-note broken references, O4 decomposition with its fresh-context split review.
- **Operator-only acts with no row:** merging PRs outside the three checkpoints (allowed at any time, never by an agent); the HF board author's reply to the courtesy note; any post-launch reply.
- **Post-launch scoped inserts** (REQ-LE-146): reader-path defects and wrong claims enter as `decompose-spec mode=extend` inserts after HUMAN-H25 with a fresh-context review; a correction-only publication during the freeze is such an insert with its own gate.
- **Not in Round 8** (Part 7.2): HF re-pin (an external-only gate after launch, Q-L26), the serving-route arm and HH-native-with-network (Q-L58), the ADR-0363 annotation row type for `PHASE_SPEND.jsonl` (Q-L23).

---
## Part 4 — Gates and HUMAN rows

**Naming rule.** Markers continue the repository grammar from the highest ids in use: GATE-G39 (`docs/tickets/343_GATE-G39__p4c-completion.md`; readout `PASSED`) and HUMAN-H21 (`334_HUMAN-H21__r7-billing.md`); no `GATE-G4x` or `HUMAN-H2[2-9]` exists in `docs/tickets/`, `docs/build/readouts/` or the LEDGER (grep 2026-11-29T22:06Z). The notes' names become `Alias:` bullets (C-11). Each marker quotes its criterion and pre-registered thresholds verbatim from the ratified launch spec before the gated work begins (BM-TICKET-05); none is pre-answered; a pending gate is RETURN PASS; an agent never signs. Readouts use `docs/build/readouts/_TEMPLATE.md` (single mutable `Status:` line; signature appended with the operator's verbatim words and `verbatim_sha256`). Credentials are recorded `provided: yes/no` only.

### 4.1 Gates

| gate (alias) | purpose | pre-registered content (quoted or cited from the notes; never pre-answered) | operator provides | unblocks |
|---|---|---|---|---|
| **GATE-G40** (Round-8 registration; bootstrap) | Review the decomposed Round 8 before any dispatch (GATE-G20 precedent) | the partition and chain order (Part 3); the Round-8 REQ-L coverage register (474 candidates, primary owners, aliases); the Phase-4 fresh-context split-review record with dispositions; the ADR register and the enumerated frozen-spec amendment lines (Part 5) with the approver of record (NQ-1); LIC-1 = Q-L15 verbatim ("Restore canonical", 2026-11-29T22:02Z) (C-17); the dispatch posture for R8.1 (guard `--no-checker` route + stock validator 0 violations; the five baseline diagnostics of F1 listed); the budget statement (Part 6); the freeze terms (Q-L63) | verbatim approval or redirect; credentials: none | R8.1 only |
| **GATE-G41** (identity mock review, Q-L34) | REQ-XF-101 review of the refreshed identity, separate from publication | B3 REQ-LB-242 verbatim: "The refreshed identity SHALL pass the operator's REQ-XF-101 mock-review gate on the specimen page and review shots before publication"; the R8.18 review record: criteria A1–A12 on every shot and the HF rubric "every dimension ≥ HF baseline; = 2 on phone layout, typed absences, receipts, weight, accessibility" (REQ-LB-247); widths 390/768/1440 × light/dark × collapsed/expanded; the decided defaults it shows (Q-L33 disclosure collapsed; Q-L35 HF markers on home card 1 once pinned; Q-L39 numberless OG image; Q-L41 flip-share axis 0–50 % labelled a diagnostic) | verbatim approve or redirect; none | R8.19 onward (in the linear chain); R8.22 in the DAG |
| **GATE-G42** (dataset acts, Q-L16, Q-L8) | Rule REQ-XH-105 on the public `raw_receipts` (287) and `store_segment` (75) members from DS-0's role census, then confirm the card upload | Q-L16 verbatim: "Scan, then rule — read-only scan establishes contents; operator rules (deviation ADR vs removal) at the dataset-acts gate before any upload"; DS-0 record (`unregistered_hits: 0`, `oci.scanned = 42/42`, role census); the card file sha; act DS-1 (frozen command via `hf-upload.sh`, precondition reads incl. `hf version` = admitted 2.4.0, expected after-state "`cardData.license` non-null; tree diff R0→R1 = {`README.md` added}", rollback DS-1R); Q-L22 front matter and Q-L27 direct-to-`main` | the REQ-XH-105 ruling verbatim (deviation ADR or removal; a removal becomes a separately confirmed DS-3 act by scoped insert); per-act confirmation for DS-1 (and DS-1R); `HF_WRITE_TOKEN` provided: yes/no | R8.22 |
| **GATE-G43** (LP1, batch 1) | Publish every launch input-set change in one decision | B4 REQ-LB-318 verbatim: "GATE-LP1 SHALL authorize exactly five records: phase-2, phase-3 (correction-only), phase-4, `external` and `spend`, each superseding its head where one exists. Phase-1 SHALL NOT be re-minted."; the readout contents of REQ-LB-343 (records table with each draft's path and file sha256, per-unit input diffs, overlay preview tree sha256 for both profiles, the checker transcript of REQ-LB-321, the dataset scan refs and card sha, the rulings relied on: Q-L19, Q-L20, Q-L21, Q-L24, Q-L32, Q-L43, the GATE-G42 ruling) | verbatim decision + `verbatim_sha256`; none | R8.23 |
| **GATE-G44** (external acts: release + repository, Q-L8) | One readout, one confirmation entry per act id (D2 F20; REQ-LD-150: "Blanket confirmations count only for the act ids they enumerate") | acts REL-1 (`release.yml` dispatch dry run at the merged-main SHA), REL-2 (annotated tag push), REL-4 (crates publish by the agent under `--confirm`, Q-L66), REL-3 (un-draft, Q-L51 "Draft release, then publish"); GH-1 homepage → the site, GH-2 description, GH-3 topics, GH-4 Discussions, GH-5 social preview (operator UI act; recorded read-back), GH-6 secret scanning + push protection (Q-L18 "Enable before launch"), GH-6b alert triage (`used_in_tests`, E1 disposition ids, values never printed), GH-7 `deleteBranchOnMerge` (Q-L52: leave off — act recorded as declined by decision), GH-8 labels incl. `claims`, `reproduce`, `launch-feedback`, `needs-triage` (Q-L61), GH-9 the 8–12 issue seeds, GH-10 the Discussions contact link, GH-11 Dependabot (optional); BR-M merged-branch batches (selection rule REQ-LD-153, TSV sha256 pinned at gate time) and BR-U per unmerged branch (six proposed deletes with backup bundle; `claude/experiments-spec` kept, Q-L53). Preconditions: HUMAN-H22 done; Pages deploy green. `Status: PASSED` when every act id is confirmed or declined | one verbatim confirmation per act id; GitHub auth and crates.io token `provided: yes/no` | R8.27 |
| **GATE-G45** (LAUNCH) | Authorize posting at the launch commit | the E2 F14 criterion verbatim, which the marker quotes in full: "GATE-LAUNCH passes when, at a single launch commit on `main`: (L-1) GATE-LP1 is PASSED, its records are merged, and an `hh-site-deploy-verify/1` record for the last site-changing commit reads `verified`; (L-2) the v0.2.0 release record exists, …; (L-16) the dataset card is uploaded with a licence key, or declined with its consequence recorded. Items L-1 to L-9, L-11, L-12 (for a row that blocks a stated claim) and L-15 are blocking. Items L-10, L-13, L-14 and L-16, the crates sub-item of L-2 and a non-critical shortfall in L-5 may be waived only by the operator's verbatim words …" — with GATE-LP1 read as GATE-G43 and GATE-LP2 as GATE-G47 (C-11); Q-L62 "critical cold-reader failures cannot be waived"; the cold-reader thresholds of REQ-LE-125 ("3 of 3 valid sessions; each 5/5 critical answers graded correct (partial = fail); ≥ 4/6 others correct; 0 must-not violations"); the human reader (Q-L49) recorded `human-completed` under L-5, never as the agent pass; the do-not-claim list verbatim; residual risks; the freeze terms of Q-L63 and REQ-LE-140 | signature with verbatim words; any waiver in verbatim words per item | HUMAN-H25 (posting window opens) |
| **GATE-G46** (GAP-DX1 spend, Q-L10) | Authorize the diagnostic window and its archive upload | REQ-XH-004 fields (model authorization, compute authorization separately, quote id, hard-cap formula); A3 F15 verbatim: "Operator authorizes, verbatim: model ≤ $14.00 (proxy root cap), compute ≤ $6.00 (quote ceiling, 12 h dead-man), reserve $5.00 not pre-authorized"; the committed `hh-gap-dx-prereg/1` hash (minted by R8.35 before any subject) and the quote record (planning cap ≈ $13.07 model + ≈ $5.42 compute; expected ≈ $9.4); the egress-epoch ADR (accepted); the probe plan; the stop rules (REQ-LA-223); the B-arm posture (Q-L10 "open-minus-answer-keys egress arm by ADR"); act DS-2 (C-19; role allow-list from GATE-G42); window start ≥ the end of the freeze | verbatim authorization or decline; credentials re-confirmed from HUMAN-H26 | the scoped insert that fleshes R8.36 |
| **GATE-G47** (LP2, batch 2) | Publish the diagnostic | B4 REQ-LB-323 verbatim: "GATE-LP2 SHALL authorize only the `external` and `spend` records (with `gap-analysis` v2, `spend-summary` v2 and the GAP-DX1 inputs). It SHALL NOT re-mint phases 2–4."; readout contents as GATE-G43; the results record's verbatim class (REQ-LA-227: negative, inconclusive and refused outcomes publish with their class) | verbatim decision; none | R8.38 |
| **GATE-G48** (Round-8 acceptance; GATE-ACCEPT role) | Accept the round | CAP8.1's verdicts over the REQ-L coverage matrix; CAP8.2's two sums, spend per kind (HUMAN-H28), the routing register (every unsatisfied id with owner and trigger; "a routed id is routed, never satisfied"), live reads (VD-2, release, settings), the launch outcome record, accepted deviations listed | verbatim acceptance or re-scope; none | DOC8.1 |

### 4.2 HUMAN rows

| HUMAN row (alias) | owner | trigger / schedule | exit | withheld until done |
|---|---|---|---|---|
| **HUMAN-H22** (merge checkpoint 1) | operator | R8.26 landed (PR open) | the stack through R8.26 merged with merge commits (R8.7's PR must not be squashed, Q-L44); the merged `main` SHA and the green Pages run id recorded | release acts, GH-1, kit images, cold readers |
| **HUMAN-H23** (merge checkpoint 2; launch candidate) | operator | R8.31 landed | the stack merged; the launch-commit candidate SHA and the Pages run recorded | the acceptance run (public URLs) |
| **HUMAN-H24** (pre-launch operator acts) | operator | R8.32's readout drafted | (1) one human cold reader outside the project read the two URLs and answered questions 1–5, recorded `human-completed` (Q-L49); (2) the courtesy note sent privately ≥ 72 h before the planned posting time, or declined (Q-L65); (3) the optional TB-maintainers FYI sent or not (Q-L54; REQ-LE-109) | GATE-G45 items L-5 (human sub-item) and L-14 |
| **HUMAN-H25** (posts and first-week triage) | operator (sole responder, Q-L60) | GATE-G45 PASSED | the operator writes the HN and X posts from the fact sheet (Q-L67; the Show HN body states that coding agents built the code through gated, recorded tickets), each passing the claims trace within 24 h before posting (REQ-LE-123); HN and X on day 0, r/LocalLLaMA and an HF community post after day 2 (Q-L59), not before the courtesy note + 72 h; as-posted text, URL and UTC time supplied for `docs/launch/as-posted/`; daily triage entries days 0–7 (REQ-LE-144); the freeze observed to day 7 | the day-7 outcome record |
| **HUMAN-H26** (GAP-DX1 account readiness) | operator | R8.35 landed | `OLLAMA_API_KEY`, `gcloud_auth`, `HF_WRITE_TOKEN` each `provided: yes/no`; Ollama included-allowance and purchased balance read before the window (the last committed observation is "purchased 3.42965 USD remaining; included allowance 0", A3 F13 — the model envelope needs a balance at or above $14 or a recorded consequence); GCP project and billing-alert state | GATE-G46 |
| **HUMAN-H27** (GAP-DX1 integrity review) | operator or the operator-named reviewer | the window sealed | flagged passes in both arms reviewed before the fold; the ruling verbatim with its form named (mass ruling vs per flag, A1 F3 lesson); zero flags recorded as trivially done | the results freeze (REQ-LB-308) |
| **HUMAN-H28** (GAP-DX1 reconciliation + merge checkpoint 3) | operator | ≥ 24 h after the window's teardown (H18/H21 pattern), and R8.38 landed | Ollama after-window balance read; GCP billed amount or `pending{clock}`; discrepancy class recorded (`settled_discrepant` allowed, never recomputed); the stack through R8.38 merged so Pages deploys LP2 | CAP8.2's spend sums; VD-2 |

If GATE-G46 records a decline, HUMAN-H27 and HUMAN-H28 take `unused{dx1_declined}`; any stack still unmerged at that point is merged at the operator's convenience before CAP8.2's live reads.

---
## Part 5 — ADR and amendment register

**Allocation rule.** The latest ADR at the baseline is ADR-0455 (Accepted, 2026-11-26). Numbers are allocated by the owning ticket at landing, from **ADR-0456** upward in chain order, after `ls docs/adr` at run time (another session may have taken a number). The expected sequence below is a projection, not a reservation. Every ADR follows `docs/adr/_TEMPLATE.md` (mandatory revisit trigger); `docs/adr/README.md` and `REVISIT_TRIGGERS.md` are regenerated by their generators in the same commit. An ADR that amends a frozen `REQ-X*` requirement is accepted only with its approver of record (NQ-1) and lands with the manifest amendment lines (C-10).

| # | expected no. | title | owner | decisions (source) | frozen-spec amendment lines it carries (manifest `## Spec amendments applied`) |
|---|---|---|---|---|---|
| AR-01 | ADR-0456 | Round-8 launch-readiness scope, guard 1.2.0 and the marker alias convention | R8.1 | third frozen source; act-readout semantics; `unused{…}` disposition; merge checkpoints as HUMAN rows; GATE-G40 ruling (precedent ADR-0454) | none |
| AR-02 | ADR-0457 | Secret-scan and legal hygiene for launch: narrow gitleaks allowlists, benchmark-fixture registry, push-protection posture | R8.3 | Q-L55 narrowing only (harvest-log `generic-api-key`; p4c `order_key` scope); REQ-LE-004/006/015/018; Q-L18 alert handling | none |
| AR-03 | ADR-0458 | CLI help pseudo-command, kernel discovery and spawn rule | R8.4 | D2 F1–F6; amends ADR-0261 D1 and extends ADR-0169 D2 by dated record, never by rewrite (REQ-LD-115) | none (canonical-spec surfaces unchanged; additive per K-3) |
| AR-04 | ADR-0459 | v0.2.0 release: binary set, runners, archive contents, draft-then-publish, notes, rollback | R8.5 | supersedes ADR-0380 (c) for v0.2.0; Q-L14 three binaries; ubuntu-22.04 and the glibc ≤ 2.35 floor; archives carry `LICENSE-MIT`, canonical `LICENSE-APACHE` (Q-L15), `README.md`, `THIRD_PARTY_NOTICES.md`, `CHANGELOG.md`; Q-L51; notes = the CHANGELOG section, no "signed" claim; tag guard; `hharness-runner` outside the facade (install line); Q-L50 crate homepage; Q-L66 publisher; REQ-LD-139 rollback rules | none |
| AR-05 | ADR-0460 | Relocate the frozen program corpus under `docs/program/` behind generated redirect stubs | R8.6 | C2 F15 D1–D10; Q-L12 accept + permalinks (424-link census); Q-L44; Q-L45 (launch set in R8.30) | one relocation pointer line per moved file, added by R8.7 (15 files) and R8.30 (5 launch files): "<date> · relocation (no section) · `<old>` → `<new>`, bytes unchanged sha256 `<…>` · approver · ADR-0460" |
| AR-06 | ADR-0461 | Results-site IA and the `external` and `spend` publication units | R8.9 | Q-L20 units; `/external/`, `/how-to-read/`, `/glossary/`, `/404.html` (C-01); token gate matching; strict records; Q-L21 `reference_links`; the external-reference framing | REQ-XF-114 (URL map), REQ-XF-129 ("phase" includes the two units), REQ-XC-014 (External reference is labelled context, never a replication target), REQ-XF-009/REQ-XF-132 (interpretation: outbound reference links are not fetch origins) |
| AR-07 | ADR-0462 | Plain-language presentation layer for the results site and reader docs | R8.10 | B2 F15 decisions 1–9 under Q-L3 and Q-L9 (strict REQ-XF-021, so no REQ-XF-021 note); the docs lexicon `docs_banned` over the C3 reader set (Q-L47) | REQ-XF-116, REQ-XF-118, REQ-XF-121, REQ-XF-134, REQ-XF-135, REQ-XD-222 |
| AR-08 | ADR-0463 | GAP-DX1 open-minus-answer-keys agent egress epoch | R8.34 | A3 F12/F14 X1; REQ-LA-218; Q-L10; permanent denies kept, `non_public_destinations: deny`, verify layer unchanged | REQ-XB-116 (a later change is a dated amendment and a new epoch); the §3.5 later-pass posture pointer |
| AR-09 | conditional | REQ-XH-105 deviation for the public `raw_receipts`/`store_segment` members | R8.22 | written only if GATE-G42 rules "deviation"; a "removal" ruling produces no ADR but a separately confirmed DS-3 act (scoped insert) | REQ-XH-105 (only under a deviation ruling) |

**Dated records that are not ADRs** (all append-only, owned by R8.2 unless stated): the consolidated correction note RC-1…RC-12 (B4 F16); the LEDGER `hf_` correction and the "w4x unaffected" correction (Q-L54, REQ-LE-001); the GATE-G39 GATE DECISIONS restatement (R8.1); the P4-C completion inherited-metadata note (Q-L42); the Pi exit-134 §6.8 note against the P2 packet (Q-L56); the P2 Δ-interval note against §6.11 (A1 F2c); the mini integrity-field note (A1 F3); the `build-cython-ext` re-admission trace (REQ-LA-211). The manifest also gains, at decomposition, the Round-8 banner, `### Round 8 scope`, the Round-8 ownership paragraph and the Round-8 decomposition decisions; the `req_id_pattern:` header line is not changed (mixed-namespace literal matching stays disabled, the Round 5/6 rule).

**Count:** eight ADRs plus one conditional; nine frozen-spec requirement amendment lines (XF-009/132 counted once as an interpretation line) plus REQ-XH-105 conditionally; twenty relocation pointer lines.

---

## Part 6 — Budget envelope

| scope | ceiling | basis | authorized by | reconciled by |
|---|---|---|---|---|
| GAP-DX1 model (Ollama via `hh-model-proxy`) | **$14.00** = the proxy root cap | A3 F13: p̂ = 1.2 × max(1.5 × mean, P90) over W4 mini slots = 155,615 µ$ × 84 = $13.07 planning cap; expected ≈ $5.77 | GATE-G46, verbatim | HUMAN-H28 (provider-side vs HH-metered; `settled_discrepant` allowed) |
| GAP-DX1 compute (GCE e2-standard-8) | **$6.00** | `pricing.json` × ≈ 9.2 h; ceiling ×1.5 = $5.42; 12 h dead-man bounds instance time at ≈ $4.49 | GATE-G46, verbatim, separately (REQ-XH-004) | HUMAN-H28 (billed or `pending{clock}`) |
| GAP-DX1 reserve | **$5.00, not pre-authorized** | infrastructure overrun or completion only | a new operator authorization (a scoped gate), never outcome-driven | HUMAN-H28 |
| **GAP-DX1 total** | **≤ $25.00** unless the operator re-authorizes (brief §6) | expected ≈ $9.4 | — | CAP8.2 sums |
| Everything else in Round 8 | **$0** | cold readers are build-harness subagents (Q-L49), no paid API; clone timing on the local machine and a local container (no Codespaces); `release.yml` dispatch on a public repository; HF Hub and GitHub reads anonymous or operator-credentialed but free; crates.io publish free | no spend gate exists for them; any need for spend stops the ticket (`blockedOn`) | CAP8.2 records "$0, basis: no billed act" per row |

Account note: the last committed Ollama observation shows $3.43 purchased and no included allowance (A3 F13); HUMAN-H26 reads the current balance, and topping it up is the operator's prepayment, not Round-8 spend. No Round-8 row authorizes spend; only GATE-G46 does.

---

## Part 7 — Cross-cutting invariants and out of scope

### 7.1 Round-8 invariants (every ticket's gap analysis re-checks these; CAP8.1 re-checks all)

The canonical CC1–CC10 and the Round-6 invariants XO-01–XO-06 continue wherever their machinery is touched.

| id | invariant | source |
|---|---|---|
| RI-01 | **No promotion.** Typed absences, inconclusive and negative outcomes keep their verbatim class; the plain layer restates and never upgrades; no "tie", "equivalent", "same accuracy", "winner", "replicat*" near HF, "confirmed" for P4-C, "$0" for Pi/Claude Code. | brief §6; A1 do-not-claim list; Q-L9 |
| RI-02 | **Claims only from the register.** Every public numeral resolves through `check-claims-trace.sh` to a publication-pinned packet value; reader docs and the kit quote generated sentences byte-for-byte. | REQ-LA-001, REQ-LE-115…121 |
| RI-03 | **Publication only through records after the operator gate.** `inputs.json` changes only in the LP1/LP2 landing commits (R8.23, R8.38) or a correction-only gate during the freeze. | B4 F1, REQ-LB-319 |
| RI-04 | **Generated files via generators** (`site-data/`, `schema/*.json`, generated clients, `THIRD_PARTY_NOTICES.md`, `docs/adr/README.md`, `REVISIT_TRIGGERS.md`, redirect stubs, the glossary and findings blocks, `docs/assets/generated/`, the compat matrix). | AGENTS.md gotcha 2; C2, C3 |
| RI-05 | **Frozen and historical records are append-only** (specs, ledgers, briefs, notes, ADRs, readouts, packets, publication records, `PHASE_SPEND.jsonl`); corrections are dated records outside the frozen bytes (C-10). | AGENTS.md; C2 F15 |
| RI-06 | **Pins preserved or legitimately re-pinned with self-tests** (check-position spine and mutations, quickstart blocks, check-trace, check-examples, check-contributing, the §8.8 verbatim pair). A pin changes only with its mutation in the same commit. | C1 F3–F8; C3 F1–F2 |
| RI-07 | **No new dependency** (crates or Python packages) without an ADR; the site stays stdlib-only and CSP-strict; no font file (Q-L38). | AGENTS.md; brief §6 |
| RI-08 | **Shell/Python writes for build memory** with `git diff` verification; `git show --stat` lists every claimed file (BL-41). | AGENTS.md gotcha 4 |
| RI-09 | **Doc-surface checkers run in working-tree mode before commit and `--head` mode after**; `check-quickstart.sh` after commit; `check-living-docs.sh` (no absolute personal paths) on every docs commit. | REQ-LC-025; AGENTS.md |
| RI-10 | **Secrets `provided: yes/no` only**; token values never printed or committed; fixtures referenced by sha256. | brief §6; E1 |
| RI-11 | **External acts only from frozen act rows with a per-act confirmation**; the executed command equals the frozen one; after-state appended. | Q-L8; REQ-LD-150 |
| RI-12 | **External reference labelling:** every HF figure carries A2's fixed label, never `live-executed` or HH-measured; gaps are "descriptive; not causal". | REQ-LA-110, REQ-LA-208; REQ-XC-014 |
| RI-13 | **Evidence labels require evidence**: no `live-executed`, `staging-verified` or outside-verified claim; a fixture stays a fixture. | AGENTS.md gotcha 5 |
| RI-14 | **Marker aliases never become ids** (C-11); gate ids are matched as tokens. | layout.md l.72; REQ-LB-313 |
| RI-15 | **`mergePolicy: OPERATOR`**: no agent merges; merges happen at HUMAN-H22/H23/H28 or at the operator's discretion; R8.7's PR is never squashed. | AGENTS.md; Q-L44 |
| RI-16 | **Deferrals-first** every run; zero open rows at baseline; a ticket that cannot verify a leg opens a DEFERRALS row with its compensating control instead of claiming it. | AGENTS.md gotcha 1 |

### 7.2 Out of scope for Round 8 (no row builds these)

The canonical N1–N13 continue. In addition: a serving-route (provider) arm and the HH-native-with-network extension (Q-L58); any HF reference re-pin before launch (Q-L26; a later re-pin is an external-only gate); new harnesses or a Terminus-2 block; a Δ interval for P2 by new computation; an optimism-band companion record (Q-L37) or a P2 interval-level companion record (Q-L25); a bar-form spend waterfall (Q-L36); a self-hosted font (Q-L38); waking the transcript viewer by declaring `dataset_origins` (Q-L21); raw HF CSV rows in the repository or a licence ask (Q-L29); apparatus binaries in release archives (Q-L14); code signing; an ADR-0363 annotation row type for `PHASE_SPEND.jsonl` (Q-L23); moving `docs/research/` or `docs/design/` (REQ-LC-118); real `/phase-2/fp/trial/` pages (no committed receipt index); a performance score as a launch threshold (E2 F11); Codespaces or paid CI environments; agent-written posts, replies or scheduling (Q-L67, REQ-LE-102); per-arm Pi/Claude Code cost attribution from retained proxy logs (A1 OQ-5); `deleteBranchOnMerge` (Q-L52); deleting `claude/experiments-spec` (Q-L53).

---
## Part 8 — Requirement mapping

### 8.1 Census

Definitions were counted in each note's "Spec requirements emitted" section (`^- **REQ-L…` or `^| REQ-L…` rows), 2026-11-29T22:20Z:

| note | range | defined | gaps (intentional, per the note) |
|---|---|---|---|
| 43 A1 | REQ-LA-001…018 | 18 | — |
| 44 A2 | REQ-LA-101…116 | 16 | — |
| 45 A3 | REQ-LA-201…230 | 30 | — |
| 46 B1 | REQ-LB-001…026 | 26 | — |
| 47 B2 | REQ-LB-101…138 | 38 | — |
| 48 B3 | REQ-LB-201…251 | 51 | — |
| 49 B4 | REQ-LB-301…343 | 43 | — |
| 50 C1 | REQ-LC-001…028 | 28 | — |
| 51 C2 | REQ-LC-101…125 | 25 | — |
| 52 C3 | REQ-LC-201…258 | 58 | — |
| 53 D1 | REQ-LD-001…045 | 30 | 012–019, 033–039 |
| 54 D2 | REQ-LD-101…170 | 45 | 111, 117–119, 140–149, 159–169 |
| 55 E1 | REQ-LE-001…018 | 18 | — |
| 56 E2 | REQ-LE-101…148 | 48 | — |
| **total** | | **474** | no id defined twice; no id outside its row's allocated hundred |

This note adds REQ-LH-001…REQ-LH-048 (below), for **522** candidates in all.

### 8.2 Every candidate → its primary unit

Ranges are inclusive; every id in a cell is defined in that note. No id is de-scoped: the ids that depend on GAP-DX1 (REQ-LA-216…229, REQ-LB-308/309/323) are owned by the post-launch block and, if GATE-G46 records a decline, are dispositioned by CAP8.2's routing register as `not_run{operator_declined}` with owner and trigger (routed, never satisfied). Ordering requirements (REQ-LC-120, REQ-LC-253, REQ-LD-170, REQ-LE-138, REQ-LE-148) are owned by GATE-G40, which reviews the registered order that the guard's dependency legs then enforce; REQ-LD-156 is owned by GATE-G40 through C-17.

| note | ids (count) | unit → ids |
|---|---|---|
| A1 (43) | REQ-LA-001–018 (18) | **R8.2** 010–011; **R8.8** 006; **R8.10** 004, 007–009, 012, 014–015, 017; **R8.11** 016; **R8.12** 001, 013, 018; **R8.14** 003, 005; **R8.17** 002 |
| A2 (44) | REQ-LA-101–116 (16) | **R8.10** 113; **R8.16** 101–109, 111, 114–116; **R8.17** 110, 112 |
| A3 (45) | REQ-LA-201–230 (30) | **R8.10** 226; **R8.16** 201–215; **R8.17** 230; **R8.34** 218–219, 222–223, 228; **R8.35** 216–217, 220–221, 224; **R8.37** 227, 229; **GATE-G46** 225 |
| B1 (46) | REQ-LB-001–026 (26) | **R8.8** 001–008, 010–011, 017–020, 022, 026; **R8.9** 021; **R8.10** 023–024; **R8.11** 009; **R8.13** 013; **R8.15** 014–015, 025; **R8.17** 012; **R8.21** 016 |
| B2 (47) | REQ-LB-101–138 (38) | **R8.10** 101–114, 127, 130–135, 137; **R8.11** 115–126, 128, 138; **R8.14** 136; **R8.15** 129 |
| B3 (48) | REQ-LB-201–251 (51) | **R8.13** 210–216, 218–222, 239–241; **R8.14** 204, 223–224, 227–230, 234, 236; **R8.15** 201–203, 205–209, 238, 243–245, 248; **R8.17** 217, 225–226, 231–233, 235, 237, 249–251; **R8.18** 246–247; **GATE-G41** 242 |
| B4 (49) | REQ-LB-301–343 (43) | **R8.2** 305, 310, 326, 328; **R8.9** 311–317, 320, 329–330, 336–337, 340; **R8.16** 306–307, 325, 341–342; **R8.17** 303–304, 322, 338–339; **R8.21** 331–335; **R8.22** 321, 327, 343; **R8.23** 301–302, 319, 324; **R8.35** 308–309; **GATE-G43** 318; **GATE-G47** 323 |
| C1 (50) | REQ-LC-001–028 (28) | **R8.1** 027–028; **R8.6** 008, 010; **R8.7** 005–007, 009, 011–014, 023; **R8.19** 004, 015–022, 025; **R8.20** 026; **R8.24** 001–003; **R8.27** 024 |
| C2 (51) | REQ-LC-101–125 (25) | **R8.6** 104–108, 113, 123; **R8.7** 101–103, 109–112, 114–118, 121–122, 124–125; **R8.30** 119; **GATE-G40** 120 |
| C3 (52) | REQ-LC-201–258 (58) | **R8.19** 203–204, 209, 216–219, 225, 231, 237, 239–246, 254–258; **R8.20** 213, 220–224, 228, 234–236, 238; **R8.24** 201–202, 205–206, 208, 210–212, 214–215, 229, 233; **R8.25** 247–248; **R8.27** 207; **R8.28** 226–227, 230; **R8.31** 232, 251–252; **R8.32** 249; **GATE-G40** 253; **GATE-G45** 250 |
| D1 (53) | REQ-LD-001–011, 020–032, 040–045 (30) | **R8.4** 001–009; **R8.5** 022, 024–025, 028–029, 040–041; **R8.24** 010; **R8.25** 030–031, 044–045; **R8.26** 020–021, 023; **R8.27** 026–027, 032, 042–043; **R8.29** 011 |
| D2 (54) | REQ-LD-101–110, 112–116, 120–139, 150–158, 170 (45) | **R8.1** 150; **R8.4** 101–110, 112–116; **R8.5** 120–121, 123–127, 130–132, 135, 139; **R8.25** 134, 155; **R8.26** 122, 128; **R8.27** 129, 133, 136–138, 151–154, 157–158; **GATE-G40** 156, 170 |
| E1 (55) | REQ-LE-001–018 (18) | **R8.2** 001; **R8.3** 004, 006, 011, 015, 017–018; **R8.12** 002; **R8.15** 008, 010; **R8.16** 013; **R8.19** 014; **R8.21** 005, 007, 009, 012; **R8.25** 016; **R8.32** 003 |
| E2 (56) | REQ-LE-101–148 (48) | **R8.12** 111–124; **R8.25** 141; **R8.29** 101–108, 110, 128–129, 143, 145; **R8.32** 125–127, 130–133, 136; **R8.33** 140, 146–147; **GATE-G40** 138, 148; **GATE-G45** 134–135, 139; **HUMAN-H24** 109; **HUMAN-H25** 137, 142, 144 |

Unit totals (primary ids): R8.1 3 · R8.2 7 · R8.3 6 · R8.4 24 · R8.5 19 · R8.6 9 · R8.7 25 · R8.8 17 · R8.9 14 · R8.10 34 · R8.11 16 · R8.12 18 · R8.13 16 · R8.14 12 · R8.15 19 · R8.16 34 · R8.17 21 · R8.18 2 · R8.19 34 · R8.20 12 · R8.21 10 · R8.22 3 · R8.23 4 · R8.24 16 · R8.25 10 · R8.26 5 · R8.27 18 · R8.28 3 · R8.29 14 · R8.30 1 · R8.31 3 · R8.32 10 · R8.33 3 · R8.34 5 · R8.35 7 · R8.37 2 · GATE-G40 6 · GATE-G41 1 · GATE-G43 1 · GATE-G45 4 · GATE-G46 1 · GATE-G47 1 · HUMAN-H24 1 · HUMAN-H25 3 = 474. R8.36, R8.38 and the tail rows own REQ-LH ids only.

### 8.3 Alias groups the coverage register must record (primary ← aliases; ids stay append-only)

Disposition `merged-with(<primary>)` where the alias restates the primary; `adopted` (same or later owner) where it refines. Synthesis keeps both texts.

- **D2 adopts D1 (merged-with):** LD-101 ← LD-001, LD-003; LD-102 ← LD-002; LD-107 ← LD-004; LD-108 ← LD-005; LD-109 ← LD-006; LD-113 ← LD-007; LD-112 ← LD-008; LD-110 ← LD-009; LD-121 ← LD-020; LD-122 ← LD-021; LD-126 ← LD-022; LD-128 ← LD-023; LD-130 ← LD-024; LD-123 ← LD-025; LD-129 ← LD-026; LD-137 ← LD-027; LD-135 ← LD-028; LD-132 ← LD-029; LD-134 ← LD-030, LC-247 (adopted, same owner); LD-133 ← LD-031; LD-125 ← LD-040; LD-124 ← LD-041; LD-151 ← LD-042; LD-153 ← LD-043; LD-155 ← LD-044, LE-141 (adopted). D1-only ids: LD-010, LD-011, LD-032, LD-045.
- **Docs (C1 → C2/C3):** LC-201 ← LC-001, LC-214; LC-204 ← LC-002 (adopted); LC-205 ← LC-003; LC-206 ← LC-004, LD-011, LE-129 (the R8.29 record governs the numbers, C-26); LC-116 ← LC-005; LC-117 ← LC-006; LC-102 ← LC-007; LC-105 ← LC-008; LC-109 ← LC-009; LC-121 ← LC-010; LC-111 ← LC-011; LC-114 ← LC-012; LC-118 ← LC-013; LC-216/218 ← LC-015; LC-255 ← LC-016; LC-243 ← LC-017; LC-256 ← LC-019; LC-240 ← LC-022, LB-110 (docs side); LC-232 ← LC-023; LC-254 ← LC-024, LE-014 (adopted); LC-234/236 ← LC-026.
- **Site (B1 → B2/B3/B4):** LB-122 ← LB-019 (refines; B1 owner lands first); LB-107 ← LB-024; LB-115/116/118 ← LB-009; LB-138 ← LB-018 (adds legs); LB-210 ← LB-013; LB-243 ← LB-014; LB-337 ← LB-021; LB-332 ← LB-016, LE-012; LB-232 ← LB-012; LB-204 ← LB-003 (full builder after the minimal one); LB-312 refines LB-002.
- **Results truth (A1/A2/A3 ↔ B/E):** LB-303 ← LA-002, LB-225; LB-105 ← LA-003 (+ LB-218 chart form); LB-110/137 ← LA-004; LB-106/230 ← LA-005; LB-007/304/206 ← LA-006; LB-310 ← LA-010; LB-314/326 ← LA-011; LB-131 ← LA-012, LA-110 (surface label stays LA-110's); LB-134/LE-120 ← LA-013; LB-104 ← LA-017 (**superseded for its goldens** by Q-L9, C-08); LE-116 ← LA-018; LB-325 ← LA-115; LE-013 ← LA-114; LB-223 ← LA-106 (chart side); LB-308 ← LA-229 (seal side); LB-322 ← LA-230; LB-339/227 ← LA-207.
- **Security/launch:** LE-112 ← LE-008 (launch surfaces); LE-113 ← LE-002; LC-211 ← LE-010 (README/FAQ sentence); LB-331 ← LE-005; LE-125/126/127 ← LC-249; LE-118 ← LC-209 (one tokenizer); LE-107 ← LC-230; LE-110 ← LC-229 (answer notes route to the FAQ).
- **Program (this note):** REQ-LH-002 ← REQ-LC-028; REQ-LH-024 ← REQ-LB-127's "frozen-spec notes appended" clause (the note's location rule only).

---

## Part 9 — Outline coverage (OL-01…OL-24)

| OL | obligation (short) | units | note |
|---|---|---|---|
| OL-01 | robust, usable docs | R8.6, R8.7, R8.19, R8.20, R8.24, R8.28, R8.31, DOC8.1 | cold-reader acceptance in R8.32 |
| OL-02 | visuals and diagrams | R8.13, R8.14, R8.15, R8.17, R8.20 | review runs R8.18, R8.29; GATE-G41 |
| OL-03 | where results stand | R8.2, R8.10, R8.14, R8.19 (status), R8.28 (write-up) | claims from the register (R8.12) |
| OL-04 | HF subset presented honestly | R8.16, R8.17, R8.10 (external sentences), R8.24 (README HF paragraph, FAQ) | labels RI-12 |
| OL-05 | hosted results complete, rigorous, beautiful | R8.8–R8.18, GATE-G41, R8.22, GATE-G43, R8.23 | deploy verification R8.27/R8.32 |
| OL-06 | ready to share | R8.27 (repository acts), R8.29, R8.32, GATE-G45, HUMAN-H25, R8.33 | |
| OL-07 | decomposed and drivable | GATE-G40, R8.1, the Round-8 registration (O4) | guard PASS + DISPATCH from R8.2 on |
| OL-08 | reviewer handoff incorporated | R8.8 (provenance leg, LB-019), R8.10 (`verbatim88`), R8.2 (`hf_` correction) | handoff framing adjudicated by A1 F16 |
| OL-09 | P2 renders publicly | R8.8 (S1 minimal), R8.14, R8.17 (per-task), R8.23 | |
| OL-10 | S2–S12 repaired | R8.8 (S2, S3, S4, S6, S7), R8.11 (S5), R8.13/R8.14 (S9), R8.15 (S10, S11), R8.17 (S8), R8.21/R8.22 (S12) | |
| OL-11 | external reference, gap analysis, panel, ≤ $25 diagnostic behind a spend gate | R8.16, R8.17, GATE-G43, R8.34, R8.35, GATE-G46, R8.36, R8.37, GATE-G47, R8.38 | diagnostic after the freeze (Q-L11, Q-L63) |
| OL-12 | plain-language layer by ADR; checkers extended | R8.10 (ADR-0462 expected), R8.11 | |
| OL-13 | reader-first README, pins honest | R8.24 (+ R8.19 spine mutations, R8.27 release subsection, R8.29 ranges) | |
| OL-14 | status restructured | R8.19 (+ R8.27 availability, DOC8.1) | |
| OL-15 | frozen corpus moved; `examples.md` | R8.6, R8.7, R8.30 | |
| OL-16 | new reader docs | R8.19, R8.20, R8.24 (FAQ), R8.28 (reproduce) | |
| OL-17 | CLI first-run fixes | R8.4 | |
| OL-18 | v0.2.0 with CHANGELOG, binaries, confirmed crates publish | R8.5, R8.25, R8.26, GATE-G44, R8.27 | |
| OL-19 | repository and GitHub hygiene as agent-with-confirm | R8.25 (drafts), GATE-G44, R8.27; R8.21/R8.22 (dataset card) | |
| OL-20 | security and legal pre-flight | R8.2, R8.3, R8.21, GATE-G42, R8.27 (GH-6), R8.32 (mirror scan) | |
| OL-21 | launch kit | R8.29, HUMAN-H24 (courtesy note), HUMAN-H25 (operator posts) | |
| OL-22 | final verification and GATE-LAUNCH | R8.29 (timing), R8.32, HUMAN-H24 (human reader), GATE-G45 | |
| OL-23 | claims register, every number traced | R8.12 (+ R8.10 sentences) | |
| OL-24 | guardrails respected | R8.1, RI-01…RI-16, GATE-G43/GATE-G47 batching, R8.3 | REQ-LH-001…048 |

Every OL maps to at least one unit; none is de-scoped.

---

## Part 10 — Synthesis readiness

### 10.1 Recommended structure of `docs/launch-spec.md` (O1)

- **Front matter:** status, version, synthesized-from list with sha256 prefixes of the brief, the ledger at freeze and the fifteen notes (43–57); repository baseline; `req_id_pattern: REQ-L[A-H]-[0-9]+`.
- **§0 Conventions:** requirement grammar (SHALL/MAY), evidence vocabulary (fixture-verified, recorded execution, external reference, `human-completed`), typed-absence vocabulary, the marker alias convention (C-11), acceptance tags (deterministic/agentic + layer).
- **§1 Decision register:** Q-L1…Q-L67 verbatim pointers; LIC-1 = Q-L15; NQ answers once given; the conflict rulings of Part 1 as resolved design choices.
- **§2 Results truth and the external reference** (A1, A2, A3 (a)): the claims rules; the external-reference and gap records; the GAP-DX1 pre-registration protocol verbatim (A3 F12) as a frozen sub-section.
- **§3 Results site** (B1–B4): fixes, plain layer, IA and charts, data and publication, the two batches.
- **§4 Documentation** (C1–C3): moves, reader docs, style, diagrams, cold-reader protocol.
- **§5 Product surface and release** (D1, D2).
- **§6 Security, legal, launch kit and acceptance** (E1, E2), including the GATE-LAUNCH criterion verbatim.
- **§7 Program** (this note): the Round-8 plan (Parts 2–3), gates and HUMAN rows with their criteria quoted (Part 4), budget (Part 6), invariants and out of scope (Part 7), the Round-8 operating rules (10.3).
- **Appendix A** requirement inventory: all 522 ids with dispositions (`adopted`, `merged-with`, `superseded-by`) and primary owners (Part 8). **B** claims register (CL/NR rows, do-not-claim list) as ratified. **C** source notes with sha256. **D** outline-superset proof (Part 9). **E** O2 review dispositions. **F** frozen-spec amendment register (each line's before/after, approver, ADR; Part 5).

### 10.2 The decompose-spec invocation (O4)

`decompose-spec mode=extend spec=docs/launch-spec.md req_id_pattern='REQ-L[A-H]-[0-9]+' round=8 append_after=344 tail=minimal dispatch_target='<fresh top-level Opus-class session, 1M context, headless>'`, with the Phase-4 fresh-context split review (Q-L6) recorded in `docs/build/planning/<D>_round8-decomposition.md` and the coverage register `docs/build/planning/<D>_round8-coverage.{md,json}`.

**Tail = minimal**, for three reasons. (1) Precedent: the operator chose the minimal tail for Rounds 6 and 7, and the retained guard already parses a banner's `tail=minimal`. (2) Round 8 carries its own composed verification: R8.32's acceptance run (battery, claims trace, cold readers, deploy verification) is a stronger whole-build check than `CAP.2`, and its record feeds GATE-G45. (3) The full tail's `REC.1`/`REC.3` roles (backlog/readiness, integration plan) are covered by the three merge checkpoints, the release record and CAP8.2's live reads and routing register; a full tail would add five rows of overlap. CAP8.2 takes the CAP.3 + live-read role (the CAP6.2 precedent). LEDGER registration sets `round: 8`, `nextTicket: GATE-G40`, a resolvable `chainTip`/`buildBranchBase`, and `dispatchTarget`/`harness` for the Q-L7 target.

### 10.3 Round-8 operating rules (proposed text for `### Round 8 scope`)

> Round 8 is the launch-readiness round under the ratified launch spec (`REQ-L[A-H]-[0-9]+`, a third supplement; no mixed matcher). The canonical CC1–CC10 and the Round-6 invariants XO-01–XO-06 continue wherever their machinery is touched; the Round-8 invariants RI-01–RI-16 bind every row. Dispatch: GATE-G40 authorizes R8.1 only, dispatched with the retained guard's route computed in `--no-checker` mode plus the stock validator at 0 violations (the GATE-G8/GATE-G20 precedent; the baseline red diagnostics are listed in the GATE-G40 readout); from R8.2 on, `check-supplement-guard.sh` → `PASS` with `DISPATCH — <id>` before and after each dispatch boundary. Gate and HUMAN aliases (LP1, LP2, DX1, LAUNCH, merge checkpoints) never appear as ids. Only GATE-G46 authorizes spend (GAP-DX1 ≤ $25: model ≤ $14.00, compute ≤ $6.00, reserve $5.00 not pre-authorized); every other row is $0. Input-set changes land only in R8.23 and R8.38 after their gates. External acts run only from frozen act rows with per-act confirmations (Q-L8). The GAP-DX1 window body is a skeleton fleshed by a scoped `decompose-spec` insert after GATE-G46. From the GATE-G45 signature to day 7: no publication gate except correction-only, no README findings change except corrections, no experiment window, no HF re-pin. Merges remain `mergePolicy: OPERATOR` at HUMAN-H22, HUMAN-H23 and HUMAN-H28 or at the operator's discretion; R8.7's PR is merged with a merge commit.

### 10.4 Guard posture

The guard is red today for reasons independent of the launch work (F1). Three diagnostics vanish once Round 8 is registered (`round: 8` makes R7.10 an inactive row; `nextTicket` becomes GATE-G40; `chainTip` names a real ref); two need dated baseline amendments; the HOLD needs the GATE-G39 decision restatement. R8.1 makes all five green and adds the Round-8 legs; until then the documented alternative posture applies to R8.1 alone. The external build-memory validator (`check-build-memory.sh`) runs at every boundary as before; `stock_violations` is 0 at baseline.

---
## Findings

### F1 — The guard is red at baseline for five reasons; three disappear on registration, two need dated records, and the HOLD is a missing GATE-G39 decision row
Claim: The retained guard's FAIL and its route "HOLD — gate GATE-G39 pending" come from a GATE-G39 readout marked `Status: PASSED` with no GATE DECISIONS row, plus four diagnostics of which three are Round-7 artefacts that registration of Round 8 removes.
Status: VERIFIED
Evidence kind: recorded execution + source inspection
Evidence: `check-supplement-guard.sh` at 2026-11-29T22:09:43Z (table in Scope). `load_decisions` (`supplement_guard.py` l.188–213) indexes only `## GATE DECISIONS` rows; the GATE DECISIONS row ids end at GATE-G38 (LEDGER l.180–345), while `docs/build/readouts/GATE-G39.md` line 7 reads `Status: PASSED` and the R7.10 phase-log entry records the signature "Run (recommended)". `landed()` for a gate needs a PASSED decision row (l.1170–1175), so the first unlanded active row is GATE-G39 → HOLD. The dependency check runs only over active-round rows (l.1123); R7.10's `Depends on` sits inline after `**Block:**` (`344_R7.10…md` l.8), which the line-start regex misses. `nextTicket: DONE` with an unlanded row and `chainTip: main (post-round …)` produce the other two errors. The two stock warnings are outside the reviewed baseline classes.
Retrieved: 2026-11-29T22:09Z–22:16Z
Implication for the spec: R8.1 restates the GATE-G39 decision as a dated, append-only GATE DECISIONS row (the 2026-11-19 and 2026-11-26 placement-defect precedents), adds dated baseline amendments for the two warnings, and registration sets `round: 8`, `nextTicket: GATE-G40` and a resolvable chain tip. R8.1 itself dispatches under the GATE-G8/G20 posture.
Outline delta: EXTENDS OL-07 — guard readiness is a dispatch prerequisite (confirms C1 F12, C2 F9).
Limitations: The fixture batteries' failures were not re-run here; C2 F9's counts are used.

### F2 — The stock id grammar admits only `GATE-G<k>` and `HUMAN-H<k>` markers and dotted-digit ordinals
Claim: The notes' gate names (`GATE-LP1`, `GATE-LP2`, `GATE-DX1`, `GATE-LAUNCH`, `HUMAN-L<n>`) and C2/E2 ticket names (`DOC8.a`, `E2-T1`) fail the validator or the guard grammar.
Status: VERIFIED
Evidence kind: source inspection
Evidence: layout.md l.72 `^(HUMAN-H|GATE-G)?[A-Z]+[0-9]*[A-Z]*(\.[0-9]+[a-z]?)?$` (only `GATE-ACCEPT` is named); `supplement_guard.py` `CHAIN_ID` l.62 requires `\.\d+` after a dot. The highest ids in use are GATE-G39 and HUMAN-H21; no GATE-G4x or HUMAN-H2[2-9] exists.
Retrieved: 2026-11-29T22:06Z–22:25Z
Implication for the spec: GATE-G40…G48, HUMAN-H22…H28, `R8.<n>`, `CAP8.<n>`, `DOC8.1`; aliases in `Alias:` bullets only (C-11, C-12). Gate-id token matching (REQ-LB-313) must land before any `GATE-G4x` enters `PHASE_GATES`, because `GATE-G4` is a substring of every new id.
Outline delta: EXTENDS OL-07, OL-24.
Limitations: The stock validator's own regex was read in the layout contract, not executed against a fixture manifest.

### F3 — A "dated note" against a frozen experiments-spec requirement cannot live inside the spec file
Claim: The guard pins `docs/experiments-spec.md` by sha256 through the Round-6 register, and the repository's precedent records experiments-spec amendments as manifest lines; so B2/B4/C3's "frozen-spec notes appended" must be realised outside the frozen bytes.
Status: VERIFIED
Evidence kind: source inspection
Evidence: `supplement_guard.py` l.47–52 (SPEC6 and "the register's `supplement_sha256` pins the spec bytes"); manifest `## Spec amendments applied` lines dated 2026-11-07 and 2026-11-16 ("experiments spec §10.5 register row A1 …"); C2 F15 ("Appending one would change the sha256 that the registers pin").
Retrieved: 2026-11-29T22:12Z
Implication for the spec: REQ-LH-024; Part 5's amendment lines; the approver of record is an operator question (NQ-1).
Outline delta: CORRECTS OL-24's "frozen records by dated notes" for frozen specs — the dated note is an ADR plus a manifest line.
Limitations: Whether O3 ratification may serve as the approver is the operator's to confirm.

### F4 — 474 candidate requirements, no collisions, all mapped; about sixty alias pairs
Claim: The fourteen notes define 474 distinct candidates; each maps to exactly one primary Round-8 unit, and the overlaps form alias groups without contradiction except two resolved by Q-L9.
Status: VERIFIED (census and mapping are computation); alias judgements are design proposals
Evidence kind: recorded execution + inference
Evidence: `/tmp/hh-H1/map.py` over the extracted id lists (22:20Z): `ids 474 mapped 474 missing [] extra []`. Conflicts: REQ-LA-017 goldens vs REQ-LB-104 (precision), CL-05 vs REQ-LB-137 (wording).
Retrieved: 2026-11-29T22:20Z
Implication for the spec: Appendix A lists 522 ids (with REQ-LH) and their dispositions; the Round-8 coverage register binds each to one row.
Outline delta: CONFIRMS OL-23/OL-24 coverage mechanics.
Limitations: The mapping assigns primaries; contributing rows are named only where they matter.

### F5 — Fifty-seven rows, forty-one implement-spec runs, nine gates, seven HUMAN rows
Claim: The launch work fits a 57-row Round 8 in one linear stacked chain whose sizes sit inside the Q-L7 soft ceiling.
Status: UNVERIFIED (design proposal)
Evidence kind: design proposal
Evidence: Parts 2–4; the notes' slicing (B3 F22, B4 F20, C2 F14, C3 §D9, D2 F21, E2 F22, A3 F14), merged where they share code and a battery (S-2+S-3, S-4+S-5, S-6+S-7+B4-T7, B4-T1+T2, B4-T3+T4, DOCS-1+DOCS-4, DOCS-2+DOCS-3, E2-T2+T3, R8-CHANGELOG+R8-GH-PREP, the release and repository execution).
Retrieved: n/a (proposal)
Implication for the spec: §7's chain table; the decomposer may split a row whose measured size exceeds its budget.
Outline delta: EXTENDS OL-07.
Limitations: Sizes are by analogy; wall-clock (the 42-OCI dataset scan, the workspace suite, crate publish pacing, clone timing, the freeze) dominates context.

### F6 — Three merge checkpoints are structurally required
Claim: The tag (a merged-main SHA), the Pages deploy and every public-URL acceptance check need `main`, which a stacked chain never reaches without the operator; they become HUMAN-H22, HUMAN-H23 and HUMAN-H28.
Status: PARTIALLY VERIFIED (requirements read; the placement is a proposal)
Evidence kind: source inspection + design proposal
Evidence: REQ-LD-136; B4 F18 (`pages.yml` deploys on merge to `main`); REQ-LE-127, REQ-LE-131; `mergePolicy: OPERATOR` (LEDGER CURRENT STATE).
Retrieved: 2026-11-29T22:30Z
Implication for the spec: REQ-LH-007.
Outline delta: EXTENDS OL-18, OL-22.
Limitations: Whether the operator prefers more frequent merges is their choice (NQ-2).

### F7 — Eight ADRs and one conditional ADR cover every decision the notes route to an ADR
Claim: The notes' ADR asks deduplicate to eight ADRs (scope/guard, secret-scan hygiene, CLI, release, relocation, site IA/units, plain-language layer, egress epoch) plus a conditional REQ-XH-105 deviation ADR.
Status: VERIFIED (asks located in the notes); grouping is a design proposal
Evidence kind: source inspection + design proposal
Evidence: B2 F15 (REQ-LB-127); C2 F15 (REQ-LC-123); D2 REQ-LD-115, REQ-LD-132; E1 OQ-E1-4 (Q-L55); A3 F14 (X1 ADR); B4 F14 and A1 OQ-3 (REQ-XF-114/129, REQ-XC-014 notes); Q-L16 (deviation ADR vs removal). Latest ADR at baseline: ADR-0455.
Retrieved: 2026-11-29T22:12Z
Implication for the spec: Part 5.
Outline delta: EXTENDS OL-12, OL-15, OL-17, OL-18, OL-24.
Limitations: Numbers are projections.

### F8 — The frozen notes now carry 43 detector-flagged references, all report-only
Claim: The repo-docs detector flags 43 broken references in five frozen notes and none in a living reader doc; they are prospective paths, base-shifted draft links and misparsed non-links.
Status: VERIFIED (detector output); the classification is inference
Evidence kind: recorded execution
Evidence: detector run 22:11:49Z (note 23: 1; 50: 7; 51: 12; 52: 22; 53: 1); `check-living-docs.sh` OK at 22:10Z (it checks personal paths, not links).
Retrieved: 2026-11-29T22:11Z
Implication for the spec: C-06; REQ-LH-030.
Outline delta: EXTENDS OL-01, OL-24.
Limitations: The per-hit classification is for the coordinator to record.

### F9 — GAP-DX1 belongs after the freeze, and the round's acceptance after GAP-DX1
Claim: Q-L10, Q-L11 and Q-L63 together place every DX1 window after day 7 of the launch, which makes a separate round-acceptance gate after the diagnostic cleaner than treating GATE-LAUNCH as the tail gate.
Status: UNVERIFIED (design proposal)
Evidence kind: inference
Evidence: §Q rows Q-L10, Q-L11, Q-L63; E2 F15; B4 F15 ("if it is approved after launch, batch 2 is a post-launch gate"); Round-6 precedent (publication GATE-G31 then acceptance GATE-G32); the guard tail rule ("presence, not strictly-last", l.1147–1160).
Retrieved: n/a
Implication for the spec: C-14; Part 3 rows 388–401.
Outline delta: EXTENDS OL-11, OL-22.
Limitations: A decline at GATE-G46 makes six rows `unused`.

### F10 — Program-level gaps no stream owned
Claim: Seven rules are needed that no note specifies: the approver of frozen-spec amendments; merge checkpoints; the HUMAN `PARTIAL` status hazard (the guard counts any non-`PENDING` HUMAN readout as landed, l.1176–1184); `unused{…}` in dependency checks; the build-record exception to REQ-LE-136; the frozen-note broken-reference disposition; and the gate-id prefix hazard for the new ids.
Status: VERIFIED (each gap located); the rules are design proposals
Evidence kind: source inspection + design proposal
Evidence: as cited in C-10, C-11, C-20, F1, F6, F8; `landed()` l.1170–1186.
Retrieved: 2026-11-29T22:15Z
Implication for the spec: REQ-LH-006, 007, 012, 024, 029, 030, 034.
Outline delta: EXTENDS OL-24.
Limitations: none beyond proposal status.

## Answer and completion assessment

**Answer.** Round 8 is a 57-row stacked chain appended after row 344 (Part 3): a registration gate (GATE-G40) and the guard extension (R8.1) first; $0 record corrections, secret-scan hygiene, the CLI and release tooling, and the docs relocation next; the site line (B1 fixes → publication units → plain-language layer → claims trace → charts → pages → external/gap records → gated renders → review) closing with the identity mock review (GATE-G41); the reader docs; the dataset acts (GATE-G42) and the single input-set batch (GATE-G43 → commit C); the README and FAQ; CHANGELOG and bump; merge checkpoint 1; one per-act confirmation gate for the release and repository acts (GATE-G44) and their execution; the reproduce guide, kit and timing, the launch-set move and the closing refresh; merge checkpoint 2, the acceptance run, the human reader and courtesy note, and GATE-LAUNCH (GATE-G45); the operator's posts and the seven-day freeze; then GAP-DX1 (machinery, readiness, spend gate GATE-G46, a skeleton window, integrity review, LP2 GATE-G47, reconciliation) and the minimal tail (CAP8.1, CAP8.2, GATE-G48, DOC8.1). All 474 note requirements map to units; 48 program requirements are added; 33 conflicts carry rulings; eight ADRs (plus one conditional) are registered; the only spend is GAP-DX1's ≤ $25.

**Settled:** the repository facts (guard state and its causes, id grammar, the frozen-spec pin, ADR and marker numbering), the requirement census and mapping, the conflict rulings that rest on §Q decisions. **Design proposals** (for O2 to test): the unit boundaries, the linear order, the gate and HUMAN set, the merge checkpoints, the post-freeze DX1 placement. **Acceptable uncertainty:** sizes and wall-clock; whether O3 ratification is the approver for the enumerated amendments (NQ-1). **Technical blockers:** none for synthesis; the red guard is R8.1's work and cannot be repaired before the chain exists.

## Open questions

| id | question | owner | affects | operator decision? | recommendation |
|---|---|---|---|---|---|
| NQ-1 | Does ratifying the launch spec (O3) approve the frozen-spec amendment lines it enumerates (Part 5: REQ-XF-009/114/116/118/121/129/132/134/135, REQ-XD-222, REQ-XC-014, REQ-XB-116; REQ-XH-105 only under a deviation ruling), or must each be approved at a gate? | operator at O3 | R8.9, R8.10, R8.22, R8.34, GATE-G40 | yes | Ratification approves the enumerated set, re-listed for the record in GATE-G40's readout; anything not enumerated needs its own gate. |
| NQ-2 | Confirm three merge checkpoints as HUMAN rows (after R8.26, after R8.31, after R8.38) in place of a single end-of-round merge. | operator at O3 or GATE-G40 | R8.27, R8.32, CAP8.2 | yes (workflow) | Confirm; merging more often is always allowed. |
| H1-OQ-3 | The coordinator's dated classification of the 43 frozen-note references (C-06) before O3. | coordinator | O1, R8.31 | no | Record it in the ledger change log. |
| H1-OQ-4 | R8.1 must choose whether the GATE-G39 restatement is a GATE DECISIONS row only or also a dated OPEN FINDINGS note naming the placement defect. | R8.1 | R8.1 | no | Row plus a one-line restated-placement note (2026-11-26 precedent). |

## Spec requirements emitted

| id | requirement (candidate) | rationale / findings | OL | acceptance |
|---|---|---|---|---|
| REQ-LH-001 | Round 8 SHALL be appended after manifest row 344 under `### Round 8 — <date> · launch readiness (decompose-spec mode=extend; tail=minimal)`, with ticket ids `R8.<n>`, tail ids `CAP8.<n>`/`DOC8.1`, markers `GATE-G40`… and `HUMAN-H22`… | F2 | OL-07 | Stock validator 0 violations; guard chain-id legs green |
| REQ-LH-002 | The first Round-8 row SHALL be GATE-G40, which authorizes R8.1 only; R8.1 SHALL dispatch with the guard's route in `--no-checker` mode plus the stock validator at 0 violations, the baseline diagnostics listed in the readout; from R8.2 on every dispatch boundary SHALL show `PASS` with `DISPATCH — <id>` before and after. (Adopts REQ-LC-028.) | F1 | OL-07 | Readout and run records carry the guard output verbatim |
| REQ-LH-003 | R8.1 SHALL extend `hh-supplement-guard/1` to 1.2.0 with the launch spec and the Round-8 coverage register as a third frozen source and with Round-8 marker, skeleton, window, spend-gate and act-readout legs, keeping every Round-5/6 count byte-for-byte. | F1 | OL-07, OL-24 | Guard self-tests; Round-5/6 counts unchanged |
| REQ-LH-004 | R8.1 SHALL restate the GATE-G39 decision as a dated append-only GATE DECISIONS row transcribed from its readout signature, and SHALL record dated baseline amendments for the two unexplained stock warnings; no existing row is edited. | F1 | OL-24 | Guard route no longer HOLD on GATE-G39; `check-history.sh` additions only |
| REQ-LH-005 | Both guard fixture batteries (supplement guard, dispatch driver) SHALL be green before R8.2 dispatches. | C2 F9 | OL-07 | Both `run-fixtures.sh` transcripts green |
| REQ-LH-006 | A HUMAN act readout SHALL count as landed only at `DONE` or `DECLINED` (never `PARTIAL`), and an executed act SHALL cite a prior per-act confirmation entry with `verbatim_sha256`; the guard SHALL check both. | F10; REQ-LD-150 | OL-19, OL-24 | Guard mutation: `PARTIAL` readout does not land; execution entry without confirmation fails |
| REQ-LH-007 | Merges to `main` SHALL be operator acts at HUMAN-H22 (after R8.26), HUMAN-H23 (after R8.31) and HUMAN-H28 (after R8.38), or at the operator's discretion; no ticket SHALL depend on a public URL or a merged-main SHA except through one of them. | F6 | OL-18, OL-22 | Contracts' `Depends on` lines; readouts record merged SHAs |
| REQ-LH-008 | `scripts/site/config/inputs.json` SHALL change only in R8.23 and R8.38 (and in a correction-only gate's landing during the freeze). | B4 F1 | OL-24 | `git log` over Round 8 shows no other commit touching the file |
| REQ-LH-009 | Producer records (external reference, gap extract/analysis, spend rollup, dataset scans, corrections note) SHALL land as build records before their batch and SHALL NOT be site inputs until the landing commit. | B4 F1, F15 | OL-24 | Inputs leg; record paths under `docs/build/reports/` |
| REQ-LH-010 | Record-defect corrections (R8.2) SHALL land before any site or docs ticket that states an affected value. | A1 F18; B4 F16; E1 F2 | OL-24 | Manifest order; R8.2 precedes R8.8 |
| REQ-LH-011 | Every rendering change and GATE-G41 SHALL precede the LP1 drafts; DS-1 and DS-0b SHALL precede them. | B4 F15 | OL-05 | Manifest order; drafts pin R1 |
| REQ-LH-012 | A row whose gate cell carries `unused{<reason>}` SHALL count as dispositioned in dependency checks; GAP-DX1 rows SHALL take `unused{dx1_declined}` if GATE-G46 records a decline. | F9, F10 | OL-11 | Guard mutation with an `unused` dependency |
| REQ-LH-013 | GATE-G46 SHALL be presented only after R8.35 has committed the GAP-DX1 pre-registration and quote, and the window SHALL NOT start before the end of the launch freeze. | Q-L10, Q-L63; A3 F12 | OL-11 | Hash-before-subjects check; window start ≥ day 7 in the fleshed body |
| REQ-LH-014 | The Round-8 spend ceiling SHALL be $0 for every row except GAP-DX1 (model ≤ $14.00, compute ≤ $6.00, reserve $5.00 not pre-authorized; ≤ $25 unless re-authorized), authorized only by GATE-G46's verbatim record. | Part 6; A3 F13 | OL-11, OL-24 | CAP8.2 spend table; guard spend-gate legs |
| REQ-LH-015 | HUMAN-H28 SHALL record the DX1 billing reads ≥ 24 h after teardown, and CAP8.2's sums SHALL cite it or `pending{clock}`. | H18/H21 precedent | OL-24 | CAP8.2 record |
| REQ-LH-016 | GATE-G45 SHALL carry E2 F14's criterion verbatim with GATE-LP1/LP2 read as GATE-G43/G47; posting SHALL begin only after its `Status: PASSED`. (Refines REQ-LE-134.) | E2 F14; C-11 | OL-22 | Readout review |
| REQ-LH-017 | The launch freeze (Q-L63) SHALL run from the GATE-G45 signature to day 7; R8.33's record SHALL list every merge in that window and its class (correction-only or none). | Q-L63; REQ-LE-140 | OL-24 | Day-7 record |
| REQ-LH-018 | GATE-G48 SHALL be the Round-8 acceptance role, distinct from GATE-G45, and SHALL follow the GAP-DX1 block or its decline. | C-14 | OL-07 | Tail-roles leg; manifest order |
| REQ-LH-019 | Launch-acceptance records SHALL live under `docs/build/reports/launch/`; site-review and deploy-verify records keep `docs/build/reports/site-review/` and `docs/build/reports/site/`. | C-04 | OL-22 | Path review |
| REQ-LH-020 | The launch kit SHALL live under `docs/launch/`; the frozen launch-program records SHALL move to `docs/program/launch/` in R8.30; `docs/README.md` and `docs/program/README.md` SHALL each disambiguate the two. | C-03 | OL-15, OL-21 | Mode-map review; relocation checker |
| REQ-LH-021 | The external-reference page SHALL be `/external/` (unit `external`), labelled "External reference" in navigation and headings. | C-01; Q-L20 | OL-11 | `URL_MAP` test; links leg |
| REQ-LH-022 | `scripts/glossary.json` SHALL be the single glossary source for the site and `docs/glossary.md`. | C-05 | OL-12, OL-16 | `build.py --check` |
| REQ-LH-023 | `docs/README.md` SHALL keep an H3 literally titled "How documentation changes" under an H2 "For maintainers". | C-02 | OL-15 | Anchor leg |
| REQ-LH-024 | A dated note against a frozen spec requirement SHALL be recorded as its ADR plus one `## Spec amendments applied` line per requirement and the launch spec's amendment register, never inside the frozen file's bytes; its approver SHALL be named per NQ-1. | F3 | OL-24 | Guard frozen-source legs green; manifest lines present |
| REQ-LH-025 | ADR numbers SHALL be allocated at landing in chain order from ADR-0456 after reading `docs/adr/`; each ADR SHALL follow the template with a revisit trigger and regenerate the index and triggers with their generators. | F7 | OL-24 | `adr-index.sh` output equals the index; `gen-revisit-triggers.sh --check` |
| REQ-LH-026 | A Round-8 coverage register (`.md` + `.json`) SHALL bind every adopted `REQ-L*` id to exactly one primary row, recording `merged-with` aliases (Part 8.3) and literal predicates. | F4 | OL-07, OL-23 | Guard register legs; counts 522 candidates |
| REQ-LH-027 | Ordering requirements (REQ-LC-120, REQ-LC-253, REQ-LD-170, REQ-LE-138, REQ-LE-148, this note's) SHALL be discharged by the registered manifest order, reviewed at GATE-G40 and enforced by the guard's dependency legs. | Part 8.2 | OL-07 | GATE-G40 readout; guard dependency legs |
| REQ-LH-028 | Every Round-8 ticket SHALL re-check RI-01…RI-16 in its gap analysis, and CAP8.1 SHALL re-check them all. | Part 7.1 | OL-24 | Run ledgers; CAP8.1 record |
| REQ-LH-029 | Only commits touching public surfaces (README, `CHANGELOG.md`, licence files, the reader set, `docs/results/`, `docs/launch/`, `scripts/site/`, `docs/results/site-data/`) SHALL re-open GATE-G45 items; build-memory records SHALL NOT. (Refines REQ-LE-136.) | C-20 | OL-22 | Readout compares surface commits with the launch commit |
| REQ-LH-030 | The detector-flagged references inside frozen notes SHALL be classified once by a dated coordinator record before O3; R8.31 SHALL report them as classified and SHALL fail on any unclassified new hit. | F8 | OL-01, OL-24 | Detector JSON vs the classification table |
| REQ-LH-031 | Post-launch reader-path fixes and wrong-claim corrections SHALL enter as scoped `decompose-spec mode=extend` inserts after HUMAN-H25 with a fresh-context review; a correction-only publication during the freeze SHALL have its own gate. | E2 F20; REQ-LE-146 | OL-06, OL-24 | Plan-extensions lines; insert reviews |
| REQ-LH-032 | Each Round-8 ticket SHALL declare a size budget (S ≤ 600, M ≤ 1,500, L ≤ 3,000 changed source/test lines excluding generated files, goldens, fixtures and records); a measured overflow SHALL stop at its next boundary for a scoped split. | F5; Q-L7 | OL-07 | Contract header; run records |
| REQ-LH-033 | Every Q-L8 act SHALL execute from a frozen act row with its per-act confirmation; the executed command SHALL equal the frozen one; credentials SHALL appear as `provided: yes/no`. | Q-L8; REQ-LD-150 | OL-19, OL-24 | Readout execution logs |
| REQ-LH-034 | Token gate matching (REQ-LB-313) SHALL land (R8.9) before any `GATE-G4x` id enters `PHASE_GATES` or a `gate_row`. | F2 | OL-24 | `check-publication.sh` mutation `GATE-G4` vs `GATE-G40` |
| REQ-LH-035 | No dataset upload SHALL precede GATE-G42's REQ-XH-105 ruling; DS-2 SHALL run only under GATE-G46's act row and the ruling's role allow-list. | Q-L16; C-19 | OL-20 | Declaration lint; readouts |
| REQ-LH-036 | The Round-8 tail SHALL be minimal and contiguous at the end: CAP8.1, CAP8.2 (closure, live reads incl. VD-2, routing register), GATE-G48 (`…__accept.md`), DOC8.1. | §10.2 | OL-07 | Guard tail-roles leg |
| REQ-LH-037 | CAP8.2 SHALL route every unsatisfied REQ-L id (including declined-DX1 ids) with owner and trigger; a routed id SHALL NOT be reported as satisfied. | Round-6/7 precedent | OL-07, OL-24 | Routing register record |
| REQ-LH-038 | From R8.6 on, the guard SHALL read every launch input through `Guard.path()`; R8.30's move SHALL leave guard output, route and `input_digests` identical. | C2 F7; REQ-LC-119 | OL-15 | Guard output diff empty |
| REQ-LH-039 | Ticket contracts SHALL cite `docs/launch-spec.md` §-anchors; after R8.30 the redirect stub SHALL forward every launch-spec anchor. | C2 F3 | OL-15 | Stub `--check`; anchor probe |
| REQ-LH-040 | GATE-G44 SHALL be the single confirmation gate for the release and repository acts, with one entry per act id, and SHALL reach `PASSED` only when every act id is confirmed or declined. | D2 F20; Part 4 | OL-18, OL-19 | Readout structure check |
| REQ-LH-041 | The licence-text commit (R8.5) SHALL cite LIC-1 as Q-L15's verbatim re-recorded in GATE-G40's readout; no separate HUMAN row SHALL be created. | C-17 | OL-19, OL-20 | Commit cites the readout |
| REQ-LH-042 | R8.27 SHALL execute release acts in the order VD-1 → REL-1 → REL-2 → asset verification → REL-4 → REL-3, stopping (`blockedOn`) on any failure, with the tag never moved after a crate publishes. | D2 F12, F13 | OL-18 | Release record |
| REQ-LH-043 | The GAP-DX1 window SHALL remain a skeleton with no Run line until a scoped insert fleshes it under GATE-G46 PASSED with the envelope verbatim. | R6.45x / R7.5 precedent | OL-11 | Guard skeleton leg |
| REQ-LH-044 | The claims tokenizer SHALL live in `scripts/claims/` (R8.12) and SHALL be imported by `check-reader-docs.sh`'s `numbers` leg. | C-21 | OL-22, OL-23 | Import check |
| REQ-LH-045 | The cold-reader run SHALL use build-harness subagents with no paid API, and the human reader SHALL be recorded `human-completed` under L-5, never as the agent pass. | Q-L49 | OL-22 | Records name harness and model |
| REQ-LH-046 | The LEDGER registration SHALL set `round: 8`, `nextTicket: GATE-G40`, a resolvable `chainTip`/`buildBranchBase`, and `dispatchTarget`/`harness` for the Q-L7 target, through shell writes with diff verification. | F1; Q-L7 | OL-07 | Stock validator; guard state legs |
| REQ-LH-047 | R8.7's PR SHALL be merged with a merge commit (no squash), its PR body SHALL state it, and any stack merge that contains R8.7 SHALL preserve its pure-rename first commit. | Q-L44; C2 F6 | OL-15, OL-20 | PR body; `git log --merges` |
| REQ-LH-048 | No Round-8 row SHALL build an out-of-scope item of Part 7.2; a proposal to do so SHALL be a new operator decision recorded before decomposition of the row. | Part 7.2 | OL-24 | CAP8.1 scope check |

## Handoff

- **Dependencies resolved:** all fourteen notes consumed (Scope); §Q Q-L1…Q-L67 applied (every ruling citing a §Q row names it). C1 F12 and C2 F9 confirmed by this session's guard run; C3 OQ-C3-10 re-measured (43 hits).
- **For O1:** adopt Part 1's rulings as the decision register's resolved design choices; carry Parts 2–7 into §7; Appendix A from Part 8 (522 ids, aliases of 8.3); Appendix D from Part 9; Appendix F from Part 5. Read every `/reference/` in B3 as `/external/` and every `GATE-LP*`/`GATE-DX1`/`GATE-LAUNCH`/`HUMAN-L*` as the Part 4 id. Ask NQ-1 and NQ-2 at O3.
- **For O2:** the claims most worth attacking are F5's sizes, F6's merge checkpoints, F9's DX1 placement, C-01 and C-14.
- **For the coordinator:** H1-OQ-3 (classification record) before O3.
- **For O4:** the invocation in 10.2; the operating-rules text in 10.3; the registration writes in REQ-LH-046.
- **Proposed follow-up rows:** none.
- **Capability/portfolio disposition changes:** none. No evidence class is raised; nothing was executed beyond read-only checks.
- **Scratch:** `/tmp/hh-H1/` (digests, id lists, `map.py`, `map.json`, `render.py`, `guard.txt`, `rdf.json`, `cld.txt`, the note's draft parts). No worktree was created; no repository file other than this note was written.
