# HarnessHarness — Launch-readiness supplemental specification

- **Status:** canonical · v1.0 · ratified by the operator 2026-11-30T01:45:09Z (Q-L74). Ratification provenance: operator selection "Ratify v0.2 (Recommended)" in the Claude Code coordinator session (structured-question dialog), received 2026-11-30T01:45:09Z, to the question "Ratify docs/launch-spec.md v0.2 as canonical, with NQ-1, NQ-2 and Q-L68…Q-L73 answered as just recorded?"; NQ-1, NQ-2 and Q-L68…Q-L73 resolved ([§1.3](#s1-3)). Pre-flip v0.2 sha256 `0a0eedc7e4288bb805f539d6aeaf462c90f1e50025564f242006b8f05f964106` (commit `fc079bda`).
- **Version:** v1.0.
- **v0.1 → v0.2 delta, one paragraph:** the O2 fold-back of the fresh-context adversarial review ([note 58](design/58_launch-spec-review.md), 25 findings; every disposition is in [Appendix E](#appendix-e)). 30 rows accepted and 5 adapted were folded in. 6 rows were deferred to six new OPEN operator questions Q-L68…Q-L73 (§1.3), and their text is written under the agent recommendation, marked `(pending Q-Lnn)`. None was rebutted outright; RV-10a is a partial rebuttal. The blocking-gate defect is resolved per Q-L73: L-11's operator texts are now written and traced before GATE-G45. Owner-timing mismatches are split into build and verify legs (§0.5) across 46 rows, with a `verify_at` column for the coverage register. Every acceptance tag was re-derived under an explicit rule (§0.5; E.1). Superseded rulings are applied to the acceptance cells (REQ-LA-017, LA-011, LB-127, LB-201, LC-004, LC-111). The recompute classes are applied to REQ-LA-103/116, and the GAP-DX1 negative template is re-registered without a banned phrase. Q-L32's P4-C window records enter the input register. Q-L16 now bars any upload before the ruling, and DS-3 is routed (per Q-L68). Q-L67 now covers X as well as HN. The Q-L52 condition is restored, and the post-freeze machinery is labelled a program-plan proposal. Two merged-with dispositions are corrected (REQ-LD-011 and REQ-LE-129 now adopted) and six missing alias records are added. The frozen-note detector set and the launch-set census are defined, and the claims-trace invalidation rules are reconciled. The living rename is in the map. REQ-LE-138's order text is replaced, five round-wide REQ-LH invariants are re-owned to the capstones, and the counts are corrected (eleven amendment lines; restatement counts recomputed by script). NQ-1's and NQ-2's framing is refined (both stay OPEN), and thirteen small corrections are made. No requirement id was added, removed, renumbered or reused; three dispositions changed (Appendix A). Nothing in v0.2 authorizes spend, an external write or a dependency.
- **v0.2 → v1.0 delta (O3 ratification):** no normative change beyond resolving the open questions. All eight answers selected the agent recommendation under which v0.2 wrote its pending text, so every `(pending Q-Lnn)` marker now reads `(per Q-Lnn)` and "(subject to NQ-2)" reads "(per NQ-2)"; §1.3 records the decisions; the Appendix F approver cells name the ratification (NQ-1) for F-01…F-11 and F-13…F-32, while the conditional F-12 stays with GATE-G42, which NQ-1's chosen option did not enumerate; the Appendix E defer rows are marked resolved.
- **v0 → v0.1 delta, one paragraph:** initial. Synthesized in one pass (ledger row O1) from the fifteen accepted launch notes, the founding brief and the operator decisions register Q-L1…Q-L67 (Q-L19…Q-L65 confirmed as a set). Every candidate requirement of the notes appears with its id verbatim; where a note's candidate text conflicts with a §Q decision or with a program-plan ruling (note 57 Part 1, C-01…C-33), the body restates it accordingly and says so (`per Q-Lnn` / `per C-nn`). Nothing was dropped, renumbered or allocated beyond the notes' ids.
- **Synthesized from:** [docs/launch-brief.md](launch-brief.md) `4e9cca9baf07`; [docs/launch-research-ledger.md](launch-research-ledger.md) `1ef327504497` (working tree at synthesis, including the coordinator's uncommitted re-dispatch change-log line); [docs/launch-OUTLINE_TRACE.md](launch-OUTLINE_TRACE.md) `853a5708a9fe`; [docs/research/CONVENTIONS.md](research/CONVENTIONS.md) `49af79632fe1`; and the fifteen accepted notes (sha256 prefixes; full digests in Appendix C): 43 [43_results-inventory.md](research/43_results-inventory.md) `faf725a5a321`; 44 [44_hf-board-reference.md](research/44_hf-board-reference.md) `68f540575a56`; 45 [45_gap-diagnosis-design.md](design/45_gap-diagnosis-design.md) `8851b7c08182`; 46 [46_site-anatomy.md](research/46_site-anatomy.md) `9e0ed2c69629`; 47 [47_plain-language-layer.md](design/47_plain-language-layer.md) `8f628f01e563`; 48 [48_site-visual-design.md](design/48_site-visual-design.md) `cadd2039498e`; 49 [49_site-data-publication.md](design/49_site-data-publication.md) `f376551bbb08`; 50 [50_docs-inventory.md](research/50_docs-inventory.md) `8e8ce98db079`; 51 [51_docs-ia-moves.md](design/51_docs-ia-moves.md) `9e916f5fdee0`; 52 [52_reader-docs-design.md](design/52_reader-docs-design.md) `20409c73cb5c`; 53 [53_cli-release-ground-truth.md](research/53_cli-release-ground-truth.md) `533782ccec92`; 54 [54_cli-release-design.md](design/54_cli-release-design.md) `af46dbb3cb3b`; 55 [55_security-legal-preflight.md](research/55_security-legal-preflight.md) `b9dfa99ee079`; 56 [56_launch-kit-design.md](design/56_launch-kit-design.md) `dc28a3baf03e`; 57 [57_launch-program-plan.md](design/57_launch-program-plan.md) `4230df80a547`. **v0.2 also from:** the O2 review, 58 [58_launch-spec-review.md](design/58_launch-spec-review.md) `31357e6298bf`; the ledger and outline trace re-read at commit `d2246337` (`2eb183a94536`, `89be9f8d9094`; ledger §Q unchanged since O1).
- **Supersedes:** the fifteen notes, on any point where they disagree with this text. It does **not** supersede [spec/CANONICAL_SPEC.md](../spec/CANONICAL_SPEC.md), the [experiments supplement](experiments-spec.md) or the [evidence-and-adoption supplement](evidence-and-adoption-spec.md); it overrides no operator decision, historical record or governance rule.
- **Repository baseline:** `main` at `844f199d`; the program branch `claude/launch-spec` adds only `docs/launch-*.md` and notes 43–58 (no product, record or checker file differs from `844f199d`). File:line anchors below are as of `844f199d` and are **re-confirmed at build time** by the owning ticket.
- **Requirement-id pattern:** `req_id_pattern: REQ-L[A-H]-[0-9]+`
- **ID sync (O1 `/tmp/hh-O1/idsync.py`; re-run at O2 as `/tmp/hh-O2d/idsync.py`):** 522 note-defined ids (474 in notes 43–56 + 48 in note 57); 522 body requirement rows; 522 Appendix A rows; 0 missing from the body; 0 missing from Appendix A; 0 extra or unknown ids; 0 duplicates; 0 synthesis-allocated ids.

<a id="s0"></a>
## 0. Front matter and conventions

### 0.1 How to read this document

One self-contained specification for the launch-readiness work, to be decomposed into Round 8 (§7). The body (§2–§7) gives the governing semantics; each requirement table restates every candidate requirement of the notes in normative form with its acceptance, hook, layer and owner unit. The literal candidate text of each requirement remains in the `## Spec requirements emitted` section of its source note (Appendix C), which is **normative by reference** for any predicate a restatement here does not change; where the two differ, this text governs through §1. Design detail that a requirement cites by the note's own locator — "F12's table", "§D3.1", "F13's register", "the F17 table" — is the named section of that requirement's source note, adopted by reference as normative detail at the note's sha256 in Appendix C.

**Contracts adopted by reference as normative.** [spec/CANONICAL_SPEC.md](../spec/CANONICAL_SPEC.md) (behavioral contract: K-2, CC1–CC10, typed refusal, durable-before-visible) is frozen and governs. The ratified [experiments supplement](experiments-spec.md) (`REQ-X[A-H]-[0-9]+`) and the [evidence-and-adoption supplement](evidence-and-adoption-spec.md) remain normative for everything they govern. **This document is a third supplement.** It amends either earlier supplement only through the frozen-spec amendment register of [Appendix F](#appendix-f) — an ADR plus one manifest `## Spec amendments applied` line per requirement — and never by text inside the frozen files (C-10, REQ-LH-024). Root and nested `AGENTS.md`, [MAINTAINING.md](../MAINTAINING.md), the [readout template](build/readouts/_TEMPLATE.md) and the [ADR template](adr/_TEMPLATE.md) bind every row.

**What this document does not do.** "SHALL" states a future obligation, not completed work. A design choice here establishes no feasibility, task success, parity or effect. **Nothing in this document authorizes spend, provisioning, publication, external writes, merges or a dispatch.** Each paid or external act needs its gate row and a verbatim operator authorization (§7.3); `mergePolicy: OPERATOR` stands.

**Section map.** §1 decision register · §2 results truth, the external reference and the gap diagnostic (A1, A2, A3) · §3 results site (B1–B4) · §4 documentation (C1–C3) · §5 product surface and release (D1, D2) · §6 security, legal, launch kit and acceptance (E1, E2) · §7 program: the Round-8 plan, gates, ADRs, budget, invariants and operating rules (H1) · Appendices A requirement inventory · B claims register · C research index · D outline-superset proof · E review dispositions · F frozen-spec amendment register · G glossary and reserved strings · H frozen-note reference classification.

**Diagram conventions.** Diagrams are Mermaid (`flowchart`); tables that the notes drew as ASCII stay ASCII inside code fences. Each source note's findings are indexed in its subsection (finding id → the note's heading → status); the note holds the evidence.

### 0.2 Requirement grammar

- **SHALL** — mandatory; an unmet SHALL is a defect of the owning row. **SHALL NOT** — prohibited. **SHOULD** — expected unless the owning row records a reason. **MAY** — permitted, never required. Notes that wrote rules without the keywords (notes 50, 51, 53) are read as SHALL.
- Restatement markers: `(per Q-Lnn)` — the text was restated to apply an operator decision of §1.1; `(per C-nn)` — restated to apply a program-plan ruling of §1.2; `(per RV-nn)` — restated in v0.2 to apply an O2 review disposition of [Appendix E](#appendix-e). `(pending Q-Lnn)` marks text written under the agent recommendation of an OPEN question of §1.3; ratification confirms it or flips it to the chosen option, and nothing marked pending is an operator decision. At ratification (v1.0) every such marker was confirmed and now reads `(per Q-Lnn)`; no pending marker remains. Marker aliases and slice names are rewritten to stock ids with the note's name in parentheses, e.g. "GATE-G43 (LP1)", "R8.30 (DOC8.c)" (C-11, C-12); `/reference/` reads `/external/` (C-01).

### 0.3 Requirement-ID convention

Every requirement carries a stable identifier `REQ-L<family>-<n>`, **append-only**: an id keeps its literal spelling and its source row's allocated hundred, is never renumbered or reused, and is never translated into canonical `R-2.*` or experiments `REQ-X*` ids. A fold-back after review takes the next free number in its row's hundred.

```text
req_id_pattern: REQ-L[A-H]-[0-9]+
```

The pattern is disjoint from round 5's `REQ-[A-H]-[0-9]+` and the experiments supplement's `REQ-X[A-H]-[0-9]+` (the second character `L` cannot match `[A-H]` or `X`). Mixed-namespace literal indexing stays disabled (the Round 5/6 rule).

| family | stream / rows | allocated hundreds (row → range) | defined |
|---|---|---|---|
| LA | results truth, external reference, gap | A1 001–099 · A2 101–199 · A3 201–299 | 18 + 16 + 30 = 64 |
| LB | results site | B1 001–099 · B2 101–199 · B3 201–299 · B4 301–399 | 26 + 38 + 51 + 43 = 158 |
| LC | documentation | C1 001–099 · C2 101–199 · C3 201–299 | 28 + 25 + 58 = 111 |
| LD | product surface and release | D1 001–099 · D2 101–199 | 30 + 45 = 75 |
| LE | security, legal, launch kit, acceptance | E1 001–099 · E2 101–199 | 18 + 48 = 66 |
| LH | program | H1 001–099 | 48 |
| **total** | | | **522** |

**Reserved and unused.** LF and LG are reserved and unused. The intentional gaps inside note ranges are not ids: REQ-LD-012…019 and 033…039 (note 53), REQ-LD-111, 117…119, 140…149 and 159…169 (note 54). No synthesis-allocated id exists in v0.2: every O2 fold-back restates an existing row (Appendix E).

**Dispositions** (Appendix A): **adopted** — the row carries the requirement and has one primary owner; **merged-with(target)** — the alias restates its target; its literal predicates are retained at the target, and both texts stay listed (note 57 Part 8.3); an alias that only refines its primary, or is one side of it ("chart side", "docs side"), stays **adopted** with the alias recorded; **superseded-by(target)** — the alias's predicate is replaced by a ruling of §1, cited in its row. v0.2 uses superseded-by only as a partial disposition on an adopted row: REQ-LA-017's goldens (by REQ-LB-104; C-08) and REQ-LD-011's interim numerals (by REQ-LE-129; C-26). Disposition changes made at O2 — REQ-LD-011 and REQ-LE-129 merged-with → adopted (aliases of REQ-LC-206 that add predicates); REQ-LE-016 recorded as an adopted alias of REQ-LD-152 — are marked in Appendix A (RV-11). Merged ids are never deleted: a merged-with row stays in the body and in Appendix A.

**Owner unit** is the primary Round-8 unit of note 57 Part 8.2 (the 474 note ids); the 48 REQ-LH ids, which Part 8.2 does not map, carry the unit O1 assigned from note 57 Parts 2–4 and each row's text (Appendix A marks them); O2 re-owned five round-wide invariants to the capstones (REQ-LH-008, 009, 025, 033 → CAP8.1; REQ-LH-014 → CAP8.2; RV-18). GAP-DX1-dependent ids (REQ-LA-216…225 and 227…229, REQ-LB-308/309/323; REQ-LA-226's lexicon is built pre-launch by R8.10, RV-25) are owned by the post-launch block and, if GATE-G46 records a decline, are routed by CAP8.2 as `not_run{operator_declined}` with owner and trigger — routed, never satisfied (REQ-LH-037).

### 0.4 Evidence vocabulary and typed absences

The repository's vocabulary applies unchanged (AGENTS.md gotcha 5; [MAINTAINING.md](../MAINTAINING.md)): **fixture-verified** (exercised against fixtures; attests no live service); **recorded execution** (a committed record of a run — "internal record; not outside-verified"); **live-executed** (only with a cited `hh-live-evidence/1` record from `scripts/live-verify.sh`, ADR-0363; no launch result carries it); **foreign-run-verified** (a distinct class; not in-tree, not live); **external reference** (HF-board figures, never `live-executed` and never an HH measurement — REQ-LA-110's fixed label); **human-completed** (a human act recorded as such, e.g. the human cold reader, never counted as an agent pass); `staging-verified` and production-readiness are not claimed. A successful call, trace, verification or service invocation proves no task success, improvement, secure deployment or adoption benefit.

**Typed absences** are rendered as states and never imputed: `not_computed`, `refused{…}`, `unavailable{…}`, `withheld{…}`, `pending{…}`, `untested{…}`, `unmetered{…}`, `not_recorded{…}`, `partial{…}`, `post_hoc{…}`, `inconclusive{…}`, `n/a{reason}`, `skipped(<reason>)`, `environment-pending`, `unused{<reason>}`, `not_run{<reason>}`. An unmet clause is unmet; a skip is never a pass; a waived gate item stays listed and is never reported as passed. Secrets appear only as `provided: yes/no`.

### 0.5 Acceptance tags

Each requirement row's acceptance cell reads `` `AC-<section>-<n>` · <kind> · <layer> — <method> ``. **Hooks** `AC-<section>-<n>` are numbered in body order within each subsection; an alias keeps its own hook. **Kind:** `det` — a deterministic check (test, checker leg, mutation, golden, recompute, validator); `agt` — an agentic or human review (readout review, screenshot review, cold reader, operator act); `det+agt` — both. **Layer** (round-5 §0.2 layers, as in the experiments supplement): **D** document, design or trace review; **E** engineering or executable procedure; **R** admitted research execution and reporting (the GAP-DX1 window and fold); **P** actual publication, release, external act or participant evidence. **Tag rule (v0.2, re-derived for every row; RV-03).** Layer **P** when the pass evidence is an after-state read of an actual publication, release, upload, settings change, post, merge, or a participant or human record (cold readers over the public URLs, operator acts); **R** only for records produced inside the GAP-DX1 window or its fold (R8.36, HUMAN-H27, R8.37); **E** for tests, fixtures, mutations, checker legs and local recorded runs, wherever they run and whoever owns them; **D** for document, design, readout or trace review. Kind **agt** only when a human or agent judgement is a pass criterion (a review, a code audit, a screenshot review, a cold reader, an operator act); **det+agt** when both kinds of criterion apply. A fixture or self-test is never tagged R or P. **Build and verify legs (RV-02).** Where a requirement's evidence arises only in a later row, the acceptance cell names the owner's **build leg** (its tag follows the hook) and one or more **verify legs**, each naming its row with its own kind and layer: `` `AC-…` · det · E — build leg: …; **verify leg R8.27** · det · P — … ``. The owner's gap analysis passes on the build leg alone and never counts a verify leg; the coverage register (REQ-LH-026) carries the verify legs as its `verify_at` column, Appendix A lists them, and CAP8.1 checks each passed in its row or is routed (REQ-LH-037). An E pass is not an R or P pass. **No favorable effect is an acceptance criterion anywhere in this spec**: GAP-DX1's acceptance is a sound, published result of any class.

### 0.6 Marker alias convention and numerals

Gate and HUMAN markers use the stock grammar `^(HUMAN-H|GATE-G)?[A-Z]+[0-9]*[A-Z]*(\.[0-9]+[a-z]?)?$` (build-memory layout l.72): **GATE-G40…GATE-G48** and **HUMAN-H22…HUMAN-H28** (§7.3). The notes' names — `GATE-LP1` (= GATE-G43), `GATE-LP2` (= GATE-G47), `GATE-DX1` (= GATE-G46), `GATE-LAUNCH` (= GATE-G45), `HUMAN-L(ds)`/`HUMAN-L(rel)`/`HUMAN-L(gh)`/`HUMAN-L*` (act rows in GATE-G42/G46 and GATE-G44 readouts), merge checkpoints (HUMAN-H22/H23/H28) — survive **only as aliases** in a marker's `Alias:` header bullet and slug (the GATE-G36 "Alias: GATE G-P4-C" precedent), never as chain ids, `gate_row` tokens, `PHASE_GATES` entries or absent-block `gate` strings (C-11, RI-14). Ticket slice names (DOC8.a/b/c, E2-T1…T5, DOCS-1…7, R8-CLI, B4-T1…T7, S-1…S-8, X1…X8) are aliases of `R8.<n>` units (C-12; Appendix G). Verbatim quotations (§2.4.1, §6.4.1) keep the note's names and are read through this table.

**Numerals.** Public numerals come only from the claims register (Appendix B) as updated by Q-L9: strict REQ-XF-021 precision (whole percents and whole points wherever an interval governs) through the registered integer-exact D-2 functions, and packet values verbatim (ppm, µ$) where quoted as values. Research values quoted in findings indexes and verbatim note extracts are evidence, not public copy. No result is promoted (RI-01).

### 0.7 Table of contents

[1 Decision register](#s1) · [2 Results truth, external reference, gap diagnostic](#s2) ([2.1](#s2-1) · [2.2](#s2-2) · [2.3](#s2-3) · [2.4](#s2-4)) · [3 Results site](#s3) ([3.1](#s3-1) · [3.2](#s3-2) · [3.3](#s3-3) · [3.4](#s3-4)) · [4 Documentation](#s4) ([4.1](#s4-1) · [4.2](#s4-2) · [4.3](#s4-3)) · [5 Product surface and release](#s5) ([5.1](#s5-1) · [5.2](#s5-2)) · [6 Security, legal, launch kit and acceptance](#s6) ([6.1](#s6-1) · [6.2](#s6-2) · [6.3](#s6-3) · [6.4](#s6-4) · [6.5](#s6-5)) · [7 Program: Round 8](#s7) ([7.1](#s7-1) … [7.10](#s7-10)) · Appendices [A](#appendix-a) · [B](#appendix-b) · [C](#appendix-c) · [D](#appendix-d) · [E](#appendix-e) · [F](#appendix-f) · [G](#appendix-g) · [H](#appendix-h).

<a id="s1"></a>
## 1. Decision register

<a id="s1-1"></a>
### 1.1 Operator decisions Q-L1…Q-L67

The binding record is the ledger's [§Q register](launch-research-ledger.md#q-operator-decisions-register) (receipt dates, channel, the option descriptions shown in [brief §2.2](launch-brief.md#22-operator-decisions-recorded-at-planning)). The decision cells below are copied **verbatim** from it for convenience; the ledger governs on any difference. Q-L19…Q-L65 are agent-drafted defaults confirmed as a set on 2026-11-29T22:02:46Z (operator: "Confirm all" — "I confirm Q-L19…Q-L65 as written."). "Applied in" names the sections whose text applies the decision; "restated" counts the requirement rows restated `(per Q-Lnn)`. **LIC-1** (note 54 REQ-LD-156) is Q-L15's decision, re-recorded with its verbatim and receipt date in GATE-G40's readout (C-17).

| id | question (abridged; ledger) | decision (verbatim from the ledger) | applied in | restated |
|---|---|---|---|---|
| Q-L1 | Launch positioning | "Instrument + 3 findings" | §2.1, §3.3, §4.3, §6.2 | 0 |
| Q-L2 | Handling the HH–HF absolute gap | "$0 + funded diagnostic" | §2.2, §2.3, §2.4 | 0 |
| Q-L3 | Caveat / typed-token presentation | "Plain-language layer" | §3.2 | 0 |
| Q-L4 | Release before launch | "v0.2.0 + crates" | §5.1, §5.2 | 0 |
| Q-L5 | Docs IA for frozen files | "Physical moves + stubs" | §4.2 | 0 |
| Q-L6 | Upstream synthesis rigor | "Full, subagent rows" | §7.9, Appendix E | 0 |
| Q-L7 | Ticket sizing / dispatch target | "Opus 1M, headless" | §7.1, §7.9 | 0 |
| Q-L8 | Destructive or settings-level housekeeping | "Agent with confirm" | §3.4, §5.2, §7.3 | 0 |
| Q-L9 | Headline wording & numeral precision (A1 OQ-1, B2 OQ-1/2, C3 OQ-C3-1/4) | "Test-outcome, strict" — test-outcome wording (e.g. the pre-registered Holm test separated neither Pi nor Claude Code from mini-swe-agent, adjusted p = 1, which does not show they perform alike; P4-C 47% vs 46%, −1 point, 95% credible interval −7 to +6, not confirmed; low effort 40% lower recorded model spend per trial, descriptive), strict REQ-XF-021 precision, no lexicon amendment | §2.1, §3.1, §3.2, §4.3, Appendix B | 11 |
| Q-L10 | Run GAP-DX1 (A3 OQ-A3-1/2) | "Primary, 84 trials" — 3 network-sensitive tasks at k = 8 + 9 other P2 tasks at k = 2; planning cap ≈ $18.5; envelope $14 model / $6 compute / $5 reserve; open-minus-answer-keys egress arm by ADR; spend behind its own operator gate | §2.4, §7.3, §7.5 | 4 |
| Q-L11 | Launch sequencing vs GAP-DX1 (A3 OQ-A3-7, B4 OQ-B4-9, E2 OQ-E2-3) | "Launch after GATE-LP1" | §2.4, §4.3, §6.5, §7.2 | 3 |
| Q-L12 | Docs-move link policy (C2 OQ-1) | "Accept + permalinks" — layout `docs/program/{founding,evidence-adoption,experiments}/`, frozen bytes untouched, anchor-forwarding stubs and program index link each record at `844f199d`, broken-link census committed | §4.1, §4.2, Appendix F, §7.10 | 2 |
| Q-L13 | Spend headline (A1 OQ-2, B4 OQ-B4-6) | "Per-round + range" — per-round rows with a basis column plus a range total from `hh-spend-summary/1` | §2.1, §3.4, Appendix B | 0 |
| Q-L14 | v0.2.0 archive binaries (D1 OQ-1, D2 OQ-1) | "Three, as now" — `hh`, `hh-kernel`, `hh-helper` | §4.3, §5.1, §5.2 | 3 |
| Q-L15 | LICENSE-APACHE text (D1 OQ-2, D2 OQ-2) | "Restore canonical" — verbatim Apache-2.0 text; CHANGELOG notes the 0.1.0 artifacts carried the reworded file | §5.1, §5.2, §7.3 | 4 |
| Q-L16 | REQ-XH-105 vs public raw_receipts/store_segment members (E1 OQ-E1-5, B4 OQ-B4-5) | "Scan, then rule" — read-only scan establishes contents; operator rules (deviation ADR vs removal) at the dataset-acts gate before any upload | §3.4, §7.3 | 2 |
| Q-L17 | Claude Code terms (E1 OQ-E1-2, C3 OQ-C3-7) | "Keep + disclose" — keep published results; add the non-Claude-model disclosure on site/README/FAQ; future docs present Claude Code only as a user-supplied, user-credentialed harness; name in plain text, no logo or implied endorsement | §4.3, §6.1 | 2 |
| Q-L18 | GitHub secret scanning + push protection (E1 OQ-E1-3, D2 OQ-8) | "Enable before launch" — both; known-fixture alerts closed with recorded dispositions; future harvests scrubbed/allowlisted | §5.1, §5.2, §6.1, §6.4, §7.3 | 4 |
| Q-L19 | Phase-2 fixture inputs `p2-pilot`/`p2-quote`/`p2-index` (B1 OQ-1, B4 OQ-B4-1) | Drop from the phase-2 input set at GATE-LP1; keep the files for tests — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §3.1, §3.4 | 1 |
| Q-L20 | HF reference, gap analysis, diagnostic and spend rollup placement (B4 OQ-B4-2) | New publication units `external` and `spend`, with a dated note against REQ-XF-114/129 — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §2.1, §3.3, §3.4, Appendix F | 2 |
| Q-L21 | Outbound links and the dataset viewer (B1 OQ-2, B4 OQ-B4-3) | Declare outbound `reference_links` (HF board, dataset page); keep `dataset_origins` empty so the transcript viewer stays dormant — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §3.1, §3.4, §7.6 | 2 |
| Q-L22 | Dataset card front matter (B4 OQ-B4-4) | `license: other` with `license_name`/`license_link` (MIT OR Apache-2.0 for HH-authored content, third-party carve-out), `viewer: false` — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §3.1, §3.4, §6.1 | 3 |
| Q-L23 | `PHASE_SPEND.jsonl` (B4 OQ-B4-7) | Leave unchanged; dispositions live in the `hh-spend-summary/1` rollup and one dated correction note — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §3.4, §7.6 | 1 |
| Q-L24 | Activation refold + completion authorization as phase-4 inputs (B4 OQ-B4-8) | Yes, pinned at GATE-LP1 — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §3.4, Appendix B | 1 |
| Q-L25 | P2 interval level companion record (B2 OQ-3, B4 OQ-B4-10) | No companion record; render "finite-manifest interval" without a level — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §3.2, §7.6 | 1 |
| Q-L26 | HF reference pin after HF's next release (A2 OQ-A2-5, B4 OQ-B4-11) | Keep v0.1.12 for launch; any re-pin is a separate external-only gate after launch — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §2.2, §3.4, §7.6 | 2 |
| Q-L27 | Dataset card upload form (B4 OQ-B4-12) | Direct to `main` through `hf-upload.sh` under per-act confirmation — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §3.1, §3.4, §6.1 | 2 |
| Q-L28 | Scan all 42 OCI images before the card states sanitization scope (B4 OQ-B4-13) | Yes (free reads) — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §3.4 | 1 |
| Q-L29 | HF board raw rows (A2 OQ-A2-1, E2 OQ-E2-4) | Commit derived per-task counts and rates only; no raw CSVs; no licence ask — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §2.2, §6.1, §7.6 | 4 |
| Q-L30 | HF marker interval (A2 OQ-A2-4) | HH's task bootstrap on the chart; the record carries both it and HF's own rule — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §2.2 | 1 |
| Q-L31 | Effort framing (A2 OQ-A2-6) | "Neither source separates low from high effort on these tasks" — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §2.2 | 1 |
| Q-L32 | Extra phase pins for charts (B2 OQ-4, B3 OQ-B3-7) | Pin levels-gen3, exploration/selection, W4/W4x outcome and P4-C window records in GATE-LP1 — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §3.2, §3.4 | 2 |
| Q-L33 | "Scope & caveats" default (B2 OQ-5) | Collapsed, evidence class in the summary line, expanded in print — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §3.2 | 1 |
| Q-L34 | Identity mock-review gate (B3 OQ-B3-1) | One REQ-XF-101 mock-review gate after the component work, separate from the publication gate — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §3.3, §7.3 | 1 |
| Q-L35 | HF markers on home card 1 (B3 OQ-B3-2) | Yes, with the fixed external label — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §3.3 | 1 |
| Q-L36 | Spend chart form (B3 OQ-B3-3) | Cumulative step chart (no REQ-XF-108 amendment) — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §3.3, §7.6, §3.4 | 2 |
| Q-L37 | Optimism-band companion record (B3 OQ-B3-4) | No; caption text only — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §3.3, §7.6 | 1 |
| Q-L38 | Self-hosted font (B3 OQ-B3-5) | No for launch (system stacks) — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §3.3, §7.6 | 1 |
| Q-L39 | OG image content (B3 OQ-B3-6) | Numberless wordmark + tagline — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §3.3, §5.2 | 2 |
| Q-L40 | Review screenshots / X images in the repo (B3 OQ-B3-8, E2 OQ-E2-11) | JSON + hashes + capture recipe; at most four PNGs — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §3.3 | 1 |
| Q-L41 | Flip-share axis (B3 OQ-B3-11) | 0–50 % labelled as a diagnostic — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §3.3 | 1 |
| Q-L42 | P4-C completion packet's inherited date/ticket (B1 OQ-3, A1 OQ-4) | Dated correction note in build memory + site-side labelling; packet bytes unchanged — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §2.1, §7.4 | 1 |
| Q-L43 | Dataset `revision` re-pin after the card upload (B1 OQ-6) | Re-pin in the records minted after the upload — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §3.1, §3.4 | 1 |
| Q-L44 | Merge method for the docs-move PR (C2 OQ-2) | Merge commit (pure-rename commit first); no gitleaks exception — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §4.2, §7.6 | 1 |
| Q-L45 | Timing of moving the launch-* program files (C2 OQ-3) | Late Round 8, own ticket — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §4.2 | 1 |
| Q-L46 | Quickstart checked block (C3 OQ-C3-2) | Keep the full clone in the checked block; sparse-clone tip in prose — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §4.3 | 1 |
| Q-L47 | Docs lexicon (C3 OQ-C3-3) | Curated `docs_banned` list over the reader doc set, with a dated note against REQ-XF-134 — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §4.1, §4.3 | 2 |
| Q-L48 | Write-up timing (C3 OQ-C3-6) | Publish with GATE-LAUNCH, dated at the signature — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §4.3, §6.2 | 2 |
| Q-L49 | Human cold reader (C3 OQ-C3-8, E2 OQ-E2-8) | Agent cold readers as build-harness subagents (no paid API) plus one human reader recorded `human-completed` — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §4.3, §6.4, §7.5 | 3 |
| Q-L50 | Crate `homepage` (D2 OQ-3) | The results site; `repository` → the HarnessHarness repo — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §5.1, §5.2 | 2 |
| Q-L51 | Release flow (D2 OQ-5) | Draft release, then publish; MAINTAINING.md Releasing updated — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §5.2 | 1 |
| Q-L52 | `deleteBranchOnMerge` (D2 OQ-6) | Leave off until verified against the stacked chain-merge tooling — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §5.1, §5.2, §7.6 | 1 |
| Q-L53 | `claude/experiments-spec` remote branch (D2 OQ-9) | Keep until its worktree is retired — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §5.2, §7.6 | 1 |
| Q-L54 | `hf_` residual disposition (E1 OQ-E1-1, OQ-E1-6) | Dated LEDGER correction: upstream TB 2.1 fixture, byte-identical; no rotation; finding closed; the "w4x unaffected" line corrected; optional FYI to TB maintainers inside the courtesy notes — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §3.4, §6.1, §6.2, §7.4 | 2 |
| Q-L55 | Narrow the two broad gitleaks allowlists (E1 OQ-E1-4) | Yes, by ADR, narrowing only — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §6.1, §7.4 | 1 |
| Q-L56 | Pi `write-compressor` exit-134 slots (A3 OQ-A3-5) | Dated note against the P2 packet; no re-fold; published numbers stand — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §2.3, §7.4 | 1 |
| Q-L57 | W4/W4x archive privacy for the gap extract (A3 OQ-A3-4) | Keep private; label `recompute: operator-archive` — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §2.3 | 1 |
| Q-L58 | Serving-route arm / HH-native-with-network extension (A3 OQ-A3-3, OQ-A3-8) | Neither for launch — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §2.3, §7.6 | 0 |
| Q-L59 | Launch-day channels (E2 OQ-E2-5) | HN and X on day 0; r/LocalLLaMA and an HF community post after day 2, from the same audited kit — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §6.2, §7.3, §6.5 | 1 |
| Q-L60 | First-week response targets (E2 OQ-E2-6) | As in note 56 F20; the operator is the only responder — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §6.5, §7.3 | 2 |
| Q-L61 | Triage labels (E2 OQ-E2-7) | Add `claims`, `reproduce`, `launch-feedback`, `needs-triage` to D2's labels act — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §5.1, §5.2, §6.5 | 3 |
| Q-L62 | GATE-LAUNCH blocking/waivable split (E2 OQ-E2-9) | As proposed in note 56 F14; critical cold-reader failures cannot be waived — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §6.4, §6.3 | 3 |
| Q-L63 | Launch freeze (E2 OQ-E2-10) | Seven days; correction-only publication allowed — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §6.5, §7.7 | 2 |
| Q-L64 | Line-count census in public (E2 OQ-E2-12) | Only as a committed dated record with the src/tests split; never a headline — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §6.2 | 1 |
| Q-L65 | Courtesy note to the HF board author (E2 OQ-E2-4) | Private message ≥ 72 h before posting — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §6.2, §7.3 | 1 |
| Q-L66 | Crates publish actor (D2 OQ-4) | "Agent with confirm" | §5.1, §5.2, §7.3 | 2 |
| Q-L67 | Launch posts and disclosure (E2 OQ-E2-1/2) | "You write; disclose" — the operator writes HN/X posts and replies from the kit's fact sheet; the Show HN body states plainly that the code was built by coding agents through gated, recorded tickets | §6.2, §7.3, §6.3 | 5 |

**Later decisions over planning option text (RV-23).** Brief §2.2 shows Q-L4's option as "v0.2.0 + crates — CHANGELOG for rounds 5–7, release binaries, operator-run crates.io publish". Q-L66 (received 2026-11-29T22:02Z), the operator's later explicit answer to the publish-actor question (D2 OQ-4), governs the actor: "Agent with confirm" (REQ-LD-127; GATE-G44 act REL-4). The `[0.2.0]` CHANGELOG section also lists the Round-8 changes the tag contains (R8.25, "rounds 5–8"), because release notes describe the tagged code (REQ-LD-135); that extension of Q-L4's option text is a synthesis reading ratified with this spec, not an operator answer. C-33 records the same treatment of Q-L1's option text.

<a id="s1-2"></a>
### 1.2 Resolved design choices (note 57 Part 1, conflict rulings C-01…C-33)

Each ruling is a design proposal of note 57 that binds this synthesis unless O2 or the operator overturns it; the table is verbatim (links re-based; one pipe inside a code span escaped for table rendering). Requirement rows restated `(per C-nn)` (recounted by script at v0.2 from the body markers; RV-19): C-01 2, C-04 1, C-06 1, C-07 2, C-08 2, C-10 8, C-11 3, C-12 7, C-16 3, C-17 4, C-18 2, C-19 1, C-20 1, C-22 1, C-23 1, C-25 2, C-26 3, C-27 1, C-28 2, C-29 1, C-30 2, C-31 1, C-33 2.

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
| C-11 | Gate and HUMAN names in the notes (`GATE-LP1`, `GATE-LP2`, `GATE-DX1`, `GATE-LAUNCH`, `HUMAN-L<n>`, `GATE-L<n>`) vs the stock id grammar `^(HUMAN-H\|GATE-G)?[A-Z]+[0-9]*[A-Z]*(\.[0-9]+[a-z]?)?$` (layout.md l.72) | **Stock grammar governs:** markers are `GATE-G40…G48` and `HUMAN-H22…H28` (Part 4). The note names survive only as **aliases** in the marker's `Alias:` header bullet and slug (the GATE-G36 "Alias: GATE G-P4-C" precedent), never as chain ids, `gate_row` tokens, `PHASE_GATES` entries or absent-block `gate` strings. | B4 REQ-LB-313's prefix hazard (`GATE-G4` ⊂ `GATE-G40`) is real for the new ids: token matching (R8.9) lands before any `GATE-G4x` enters `PHASE_GATES` (REQ-LH-034). |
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

**O2 refinements of rulings (v0.2; Appendix E).** The table above stays verbatim; these refinements bind through the restated rows. **C-06** — R8.31's detector comparison set is Appendix H plus two committed machine-readable censuses: the 424 accepted broken links inside moved frozen files (R8.6, Q-L12) and the launch set's (R8.30) (REQ-LH-030; RV-12). **C-13** — under a GATE-G42 "removal" ruling, DS-3 is a conditional act row of the GATE-G42 readout, run by R8.22 before DS-0b (RV-08; per Q-L68). **C-20** — packets and publication inputs referenced by `scripts/claims/register.json`, and changes under `scripts/claims/`, to `scripts/claims-lexicon.json` or to `scripts/site/config/sentences.json`, also re-open L-4 and L-11 (REQ-LE-136, REQ-LH-029; RV-14). **C-28** — the owner split is applied to REQ-LD-116, REQ-LC-254, REQ-LC-201 and REQ-LC-212 through verify legs (§0.5; RV-02).

**Requirement-id collisions.** None: the 474 note candidates and the 48 program candidates are distinct (note 57 F4; §0.3).

<a id="s1-3"></a>
### 1.3 Questions resolved at ratification (O3)

The operator answered NQ-1, NQ-2 and Q-L68…Q-L73 at O3 through the structured-question dialog of the Claude Code coordinator session, then ratified (Q-L74). The binding verbatim record (question text as put, selected label, receipt time) is the ledger's [§Q register](launch-research-ledger.md#q-operator-decisions-register). Every answer selected the agent recommendation, so the text v0.2 wrote under it stands unchanged and its markers now read `(per …)`.

| id | decision (selected option, verbatim) | received | effect in this spec |
|---|---|---|---|
| Q-L73 | "Write + trace before gate (Recommended)" | 2026-11-30T01:44:02Z | (a): the operator writes the day-0 HN/X texts before GATE-G45 in HUMAN-H24 and runs the trace on them; changed and day-2 texts are re-traced in HUMAN-H25. L-11 is passable; F14's split is unchanged (RV-01 closed). |
| Q-L72 | "Blocking (Recommended)" | 2026-11-30T01:44:02Z | (a): GH-6 is blocking under L-8 (REQ-LE-132) and excluded from L-13's per-act waiver. |
| Q-L70 | "Required, informational (Recommended)" | 2026-11-30T01:44:02Z | (a): the human cold reader is required; absence blocks unless waived in verbatim words; wrong answers become findings for R8.33, not a Q-L62 critical failure; record anonymised, consent recorded. |
| Q-L71 | `"+5" with caption (Recommended)` | 2026-11-30T01:44:02Z | (a): plain sentence and kit say "+5 points" with the fixed caption "rounded to whole points; the recorded statement reads +4.5". |
| Q-L69 | "Dating-only commit (Recommended)" | 2026-11-30T01:44:41Z | (b) of the v0.2 option list: a dating-only commit (filename + dateline) after the signature, merged by the operator, with L-4 re-run on the write-up and L-9 CI; it becomes the launch commit of record. |
| Q-L68 | "Before LP1 (Recommended)" | 2026-11-30T01:44:41Z | (a): under a "removal" ruling, DS-3 is confirmed at GATE-G42 as a conditional act and run by R8.22 before DS-0b; the LP1 records pin the post-removal revision and launch waits for it. |
| NQ-1 | "Ratification approves all (Recommended)" | 2026-11-30T01:44:41Z | (a): ratification approves the eleven amendment lines F-01…F-11 and the twenty pointer lines F-13…F-32, re-listed in GATE-G40's readout; anything not enumerated, including the conditional F-12, needs its own gate (GATE-G42). |
| NQ-2 | "H22/H23/H28 minimum (Recommended)" | 2026-11-30T01:44:41Z | (a): HUMAN-H22 (after R8.26), HUMAN-H23 (after R8.31) and HUMAN-H28 (after R8.38) are the minimum merge points; merging more often is always allowed (REQ-LH-007, RI-15). |
| Q-L74 | "Ratify v0.2 (Recommended)" | 2026-11-30T01:45:09Z | The spec is canonical (v1.0); the ledger is frozen; the decomposition hand-off is [docs/launch-decomposition-prompt.md](launch-decomposition-prompt.md). |

H1-OQ-3 (the coordinator's dated classification of the 43 frozen-note references) is recorded in the ledger change log at O1's close from [Appendix H](#appendix-h); H1-OQ-4 is R8.1's to settle.

**The questions as put (v0.2 text, kept verbatim for the record; "OPEN" and "recommendation" below describe the pre-ratification state).** **NQ-1, NQ-2 and Q-L68…Q-L73 are OPEN** and are put to the operator at O3. Nothing in this spec presumes their answer except text marked `(pending Q-Lnn)` or "(subject to NQ-2)", which is written under the agent recommendation so that ratification only confirms or flips it (§0.2); an agent recommendation is never an operator answer. NQ-1 decides who approves each Appendix F line (the spec writes "approver: per NQ-1"). NQ-2 decides whether the three merge checkpoints HUMAN-H22/H23/H28 stand (REQ-LH-007). H1-OQ-3 (the classification of the frozen-note references) is supplied by [Appendix H](#appendix-h) for the coordinator's dated record; H1-OQ-4 is R8.1's to settle. Note 57's open-question table, verbatim:

| id | question | owner | affects | operator decision? | recommendation |
|---|---|---|---|---|---|
| NQ-1 | Does ratifying the launch spec (O3) approve the frozen-spec amendment lines it enumerates (Part 5: REQ-XF-009/114/116/118/121/129/132/134/135, REQ-XD-222, REQ-XC-014, REQ-XB-116; REQ-XH-105 only under a deviation ruling), or must each be approved at a gate? | operator at O3 | R8.9, R8.10, R8.22, R8.34, GATE-G40 | yes | Ratification approves the enumerated set, re-listed for the record in GATE-G40's readout; anything not enumerated needs its own gate. |
| NQ-2 | Confirm three merge checkpoints as HUMAN rows (after R8.26, after R8.31, after R8.38) in place of a single end-of-round merge. | operator at O3 or GATE-G40 | R8.27, R8.32, CAP8.2 | yes (workflow) | Confirm; merging more often is always allowed. |
| H1-OQ-3 | The coordinator's dated classification of the 43 frozen-note references (C-06) before O3. | coordinator | O1, R8.31 | no | Record it in the ledger change log. |
| H1-OQ-4 | R8.1 must choose whether the GATE-G39 restatement is a GATE DECISIONS row only or also a dated OPEN FINDINGS note naming the placement defect. | R8.1 | R8.1 | no | Row plus a one-line restated-placement note (2026-11-26 precedent). |

**Framing refinements to NQ-1 and NQ-2 (O2, RV-20; the rows above stay verbatim; both stay OPEN).**

- **NQ-1 also covers the 20 relocation pointer lines** (Appendix F F-13…F-32), which Appendix F also routes "per NQ-1": does ratification approve them, or do Q-L5 ("Physical moves + stubs") and Q-L12 ("Accept + permalinks") already approve them, or does each need a gate? Options: (a) ratification approves the eleven enumerated amendment lines and the twenty pointer lines, re-listed in GATE-G40's readout; anything not enumerated needs its own gate; (b) ratification approves the amendment lines, and the pointer lines are recorded as approved by Q-L5/Q-L12; (c) every line at its own gate. **Agent recommendation (not an answer):** (a).
- **NQ-2 is reframed.** A single end-of-round merge is not a coherent alternative under Q-L11 ("Launch after GATE-LP1"): launch before GAP-DX1 needs a tag on a merged-main SHA (REQ-LD-136) and merged LP1 records at the launch commit (L-1). Options: (a) confirm HUMAN-H22 (after R8.26), HUMAN-H23 (after R8.31) and HUMAN-H28 (after R8.38) as the minimum merge points, merging more often always allowed; (b) a different minimum set, naming which public-URL dependencies of REQ-LH-007 move with it. **Agent recommendation (not an answer):** (a). REQ-LH-007 and RI-15 are marked "(subject to NQ-2)".

**Operator questions raised by the O2 review (OPEN; proposed by note 58).** Recommendations are agent recommendations, not answers; the spec text marked `(pending Q-Lnn)` is written under the recommended option.

| id | question | options | agent recommendation (not an answer) | finding | text written as pending |
|---|---|---|---|---|---|
| Q-L68 | If GATE-G42 rules "removal" for the public `raw_receipts`/`store_segment` members, when does DS-3 run relative to LP1? | (a) DS-3 confirmed at GATE-G42 as a conditional act row and run by R8.22 before DS-0b, so the LP1 drafts pin the post-removal revision and launch waits for it; (b) LP1 pins R1, the card states "removal pending", and DS-3 runs after launch under its own act row; (c) make the dataset private until DS-3 | (a): records never pin bytes ruled for removal | RV-08 | REQ-LB-334; §3.4; GATE-G42; AR-09; Appendix F F-12; G.1 |
| Q-L69 | How is the write-up "dated at the signature" (Q-L48) without a silent post-launch-commit change? | (a) name and date it at the planned signature date in the launch commit; if the signature slips, the readout records both dates and nothing is renamed (adapts Q-L48); (b) a dating-only commit (filename and dateline) after the signature, merged by the operator, with L-4 re-run for the write-up and L-9 CI; that commit becomes the launch commit of record (keeps Q-L48 literally); (c) an undated filename with a dateline added in (b)'s way | (b) | RV-13 | REQ-LC-230; REQ-LE-107; REQ-LE-136; HUMAN-H25; §7.2.2 row 386; G.1 "launch commit" |
| Q-L70 | What is the human cold reader's role at GATE-G45 (Q-L49 makes it required)? | (a) required, informational: absence blocks unless waived in verbatim words; wrong answers become findings for R8.33, not a Q-L62 critical failure; (b) its critical answers count under Q-L62 (non-waivable); (c) optional. In every option the record is anonymised and consent is recorded | (a) | RV-15 | REQ-LE-127; HUMAN-H24; §6.4.1 resolution note |
| Q-L71 | After GATE-G43 pins the exploration record, how is the exploration estimate shown beside the byte-exact §8.8 statement 1 ("+4.5")? | (a) strict D-2 "+5 points" in the plain sentence and kit, with the fixed caption "rounded to whole points; the recorded statement reads +4.5"; (b) quote "+4.5" as a packet value verbatim (Q-L9's "packet values verbatim where quoted as values"); (c) the plain sentence carries no numeral and defers to the verbatim statement | (a): keeps Q-L9 strict | RV-21 | Appendix B.3 resolutions (K8) |
| Q-L72 | Is GH-6 (secret scanning + push protection) blocking at GATE-G45? Q-L18 says "Enable before launch", while Q-L62's confirmed F14 split makes GitHub settings acts waivable per act under L-13. | (a) blocking under L-8 (REQ-LE-132), excluded from L-13's per-act decline; (b) waivable under L-13 with recorded verbatim words | (a) | RV-10 | REQ-LE-132; §6.4.1 resolution note; GATE-G44 |
| Q-L73 | To make L-11 passable, the operator writes the day-0 HN/X texts before GATE-G45 (in HUMAN-H24) and runs the trace on them. Confirm, or move L-11's operator-text audit to a pre-posting check in HUMAN-H25 (which amends the Q-L62-confirmed F14 split)? | (a) write and trace before the gate (HUMAN-H24); re-trace changed and day-2 texts in HUMAN-H25; (b) audit after the gate, which changes F14's L-11 | (a) | RV-01 | REQ-LE-123 (+ LE-103/104/105 verify legs); HUMAN-H24; HUMAN-H25; §6.2; §6.4; §6.4.1; §7.2.2 row 384 |

<a id="s2"></a>
## 2. Results truth, the external reference and the gap diagnostic

This section fixes what the launch may say about the experiments (A1), how the HF Harness Leaderboard enters as an external reference (A2), the $0 decomposition of the HH–HF absolute gap (A3 (a)) and the pre-registered funded diagnostic GAP-DX1 (A3 (b); Q-L2, Q-L10, Q-L11). Every public numeral it permits is listed in [Appendix B](#appendix-b).

<a id="s2-1"></a>
### 2.1 Results inventory, framing and the claims rules (A1)

**Source:** [note 43](research/43_results-inventory.md) (A1). A1 inventoried every committed packet for phases P1–P4 with exact JSON pointers, proved the P2 per-task cell order, reconciled the spend figures and adjudicated the audit's and the reviewer handoff's framings. Its launch claims register is carried, updated for Q-L9, as Appendix B.

**Framing (note 43 F16, applied under Q-L1 and Q-L9).** Positioning is "Instrument + 3 findings" (Q-L1): a Rust runtime and lab where the harness is a typed, swappable experimental variable whose runs keep their records — explicitly "not a leaderboard". P2 is a small, pre-registered comparison of three harnesses that the HF board also evaluates (mini-swe-agent 2.4.6, Pi 0.52.3, Claude Code 2.1.50) on the same open model, run inside HarnessHarness on 10 TB 2.1 held-out tasks — **not** a replication of the board (Q-X12, REQ-XC-014; different serving setup, network, attempts and harness versions). P4-C is a pre-registered exploration → held-out confirmation of one configuration change (reasoning effort high → low) of the HH-native HIR configuration modelled on mini-swe-agent; its headline is a non-confirmation. The three findings take Q-L9's test-outcome wording, verbatim from the decision: "the pre-registered Holm test separated neither Pi nor Claude Code from mini-swe-agent, adjusted p = 1, which does not show they perform alike; P4-C 47% vs 46%, −1 point, 95% credible interval −7 to +6, not confirmed; low effort 40% lower recorded model spend per trial, descriptive" (the registered sentences of §3.2 render them; Appendix B rows CL-05, CL-13, CL-15).

**Inventory (verbatim classes; packets under `docs/build/reports/`).**

| phase | record | verbatim class / disposition | what it supports (Appendix B) |
|---|---|---|---|
| P1 execution-surface replay | `docs/results/phase1-execution-surface-replay.md` (GATE-G22) | "recorded execution — internal record; not outside-verified" | instrument claim only: oracle participant, 30/30 directional agreement with a non-HH reference runner; never an agent, harness or efficacy claim (CL-02) |
| P2 first-pass comparative | `2026-11-20-fp-w4x-results-p2-fp-frozen.json` (sha `1b011728…`, pinned by `phase-2-2026-11-20-flip.json`) | `executed{adr-0453}`; Holm family `P2-FP` not rejected | θ with finite-manifest intervals, pass^5/pass@5, Holm outcome, integrity panel, per-task grid; no Δ interval (degenerate all-planned bound); Pi/CC cost `w4x_unmetered` (CL-03…CL-09) |
| P3 L1 | `l1/2026-11-18-fp-ws1-l1-conformance.json` | `pass`; "L1 precondition gate — not parity evidence" | request-level conformance on 8 sequences; never parity (CL-10) |
| P3 L2 | `2026-11-20-fp-w4x-results-p3-l2-frozen.json` | `unavailable{h_side_verdicts_absent}` | no verdict-level parity measurement exists (CL-10) |
| P4 first pass | `2026-11-20-fp-w4x-results-p4-fp-frozen.json` | `executed{adr-0453}`; contrast `unavailable{h_side_verdicts_absent}` | V5 alone; no effect statement (CL-11) |
| P4-C executed fold | `2026-11-26-fp-p4c-confirmation.json` (sha `ebaf0b17…`, GATE-G38) | `inconclusive{unresolved_cell}` (367/370) | history beneath the completion; its all-planned bound (CL-14) |
| P4-C amended completion | `2026-11-28-fp-p4c-confirmation-completion.json` (sha `5eb05b37…`, GATE-G39) | "not confirmed; interval includes 0"; post-hoc completion | the held-out headline and descriptive cost (CL-12…CL-15); date, ticket and post-hoc label from committed pointers (F13) |
| R7.9 activation refold | `2026-11-26-fp-p4-activation-refold.json` | `withheld{inert_predicted}` (V3, V4), `admitted{forecast_ok}` (V5) | a methods footnote, never an outcome; stateable only once pinned (Q-L24; CL-16) |
| Spend | GATE-G32, GATE-G37, HUMAN-H21, settlement and cost records, `live/PHASE_SPEND.jsonl` | mixed bases (billed / WAL-authoritative / metered / `settled_discrepant` / estimate) | per-round rows with a basis column plus a range total from `hh-spend-summary/1` only (Q-L13; CL-17); $68.83 is never a round or program total |

**Rules.** Every public number traces to a claims-register row (REQ-LA-001, RI-02); the do-not-claim list (Appendix B) binds every surface; record defects found by A1 (F2, F3, F7, F13, F15, F18) are corrected forward by dated records and superseding publication records, never by rewriting (REQ-LA-011; §3.4 RC-1…RC-12; R8.2).

**Findings index (note 43).**

| finding | claim (note heading) | status |
|---|---|---|
| F1 | The P2 first-pass comparative packet: what it carries | VERIFIED |
| F2 | P2 Holm family and Δ: no difference detected, and the packet carries no Δ uncertainty interval | VERIFIED |
| F3 | P2 integrity review: 69 flags cleared by an operator mass ruling; mini's 32 by a delegated review | VERIFIED |
| F4 | The `seed_material` cell order is lexicographic task-id order (proved); per-task × arm table | VERIFIED |
| F5 | Pi and Claude Code cost: unmetered, not $0; only a combined provider-side bound exists | VERIFIED |
| F6 | P1: an execution-surface replay with an oracle participant, not an agent-quality result | VERIFIED |
| F7 | P3 L1: the precondition gate passed; it is labelled "not parity evidence" | VERIFIED |
| F8 | P3 L2 is unavailable because the HH-native side produced no verdicts | VERIFIED |
| F9 | P4 first pass: V5 alone, 40 %, and no contrast | VERIFIED |
| F10 | P4-C design: what "baseline" and "V1" are, the model and the route | VERIFIED |
| F11 | P4-C executed fold (2026-11-26): `inconclusive{unresolved_cell}`, 367/370 | VERIFIED |
| F12 | P4-C amended completion (2026-11-28): Δ̂ = −5 405 ppm, 95 % credible [−68 863, +59 517], not confirmed | VERIFIED |
| F13 | The completion packet carries its parent's metadata and no post-hoc label | VERIFIED |
| F14 | R7.9 activation refold: V3/V4 inert-predicted, V5 admitted; activation shares, not outcomes | VERIFIED |
| F15 | Spend: what $31.89 and $68.83 each are, and the honest per-round figures |  |
| F16 | Framing ruling: P2 is an executed comparison of three HF-board harnesses on the same model, but the spec forbids calling it a replication; P4-C is the only held-out confirmatory experiment | VERIFIED |
| F17 | Verification of the three Q-L1 headline findings | VERIFIED |
| F18 | Publication records pin a malformed sha256 for the W4x flagged-review record | VERIFIED |
| F19 | Descriptive cross-window observation (not a claim): the HH-native baseline on the P2 tasks | VERIFIED |

**Requirements (A1).**

| ID | Requirement (normative) | Acceptance · hook · layer | Owner unit |
|---|---|---|---|
| REQ-LA-001 | **Claims register is the single source.** Every number in the site, README, docs and launch kit SHALL trace to a register row (CL-nn) naming packet path, JSON pointer and verbatim class. Numbers not in the register SHALL NOT appear. *Basis:* OL-23 traceability.; source F1–F17 · *OL:* OL-23, OL-21, OL-22 · *Source:* note 43 l.306 | `AC-2.1-1` · det · E — a claims-traceability check that extracts numerals from public surfaces and resolves each to a register pointer; failing fixture with an untraced number | R8.12 |
| REQ-LA-002 | **P2 per-task grid from records, order proved.** The per-task grid SHALL be generated from the outcome records keyed by task id, or from `seed_material.cells` under lexicographic task order, with a regression test asserting equality of the two on the committed records. *Basis:* source F4 · *OL:* OL-09, OL-11 · *Source:* note 43 l.307 · *Alias of* REQ-LB-303 — **merged-with(REQ-LB-303)** | `AC-2.1-2` · det · E — site test that recomputes the cells from `2026-11-19-fp-w4-outcomes.json` and `2026-11-20-fp-w4x-outcomes.json` and fails if the order key changes | R8.17 |
| REQ-LA-003 | **No P2 Δ interval without a registered source.** The site and docs SHALL NOT display an interval on P2's Δ while the packet carries only the degenerate all-planned bound. They SHALL NOT render `leader_group.diff_interval` as a difference interval. Any future Δ interval SHALL come from a new committed record or a registered derivation. *Basis:* source F2 · *OL:* OL-09, OL-12 · *Source:* note 43 l.308 · *Alias of* REQ-LB-105 — **merged-with(REQ-LB-105)** | `AC-2.1-3` · det · E — checker leg that refuses a Δ interval element on `/phase-2/` sourced from `delta_vs_ref/interval` when `lo == hi`, and refuses `diff_interval` under a difference label | R8.14 |
| REQ-LA-004 | **Equivalence and no-worse wording ban.** Public surfaces SHALL NOT use "tie(d)", "statistically tied", "equivalent", "as good as", "same accuracy", "no worse", "as accurate" or "no difference" for P2, P4 or GAP-DX1 results (per RV-06). The allowed forms are the Q-L9 test-outcome templates — for P2, REQ-LB-137's registered sentence ("the pre-registered Holm test separated neither Pi nor Claude Code from mini-swe-agent (adjusted p = 1 for both); this does not show that they perform alike") — and the descriptive cost form of REQ-LA-008 (Appendix B CL-05, CL-15 as updated). (per Q-L9; C-07) *Basis:* source F17; spec §1.3, REQ-XD-224 · *OL:* OL-12, OL-21, OL-23 · *Source:* note 43 l.309 · *Alias of* REQ-LB-137 — **adopted** (ban list stays (C-07); with REQ-LB-110) | `AC-2.1-4` · det · E — extend the claims-language banned list in `check-site.sh` and the launch-kit check; mutation test per phrase | R8.10 |
| REQ-LA-005 | **Pi/CC cost as typed absence.** Pi and Claude Code cost SHALL render as "unmetered" and never as $0. A combined provider-side bound MAY appear only with its settlement-record source and the label "both arms together, provider-side, not per arm". *Basis:* source F5 · *OL:* OL-09, OL-05 · *Source:* note 43 l.310 · *Alias of* REQ-LB-106 — **merged-with(REQ-LB-106)** (with REQ-LB-230) | `AC-2.1-5` · det · E — site test asserting no `$0`/`0.00` cost text on Pi/CC rows; provenance points at `cost/per_trial/basis` | R8.14 |
| REQ-LA-006 | **P4-C ordering and post-hoc label from committed pointers.** The completion fold SHALL lead `/phase-4/`, with its date 2026-11-28, ticket 344_R7.10 and the post-hoc label drawn from committed records (publication record, completion authorization, GATE-G39 readout; the ticket from manifest row 344 and the GATE-G39 readout as recorded in the Q-L42 dated correction note, since the phase-4 publication record's `ticket` reads `post-round-tail`) (per Q-L42; RV-25), not from the packet's inherited `recorded_at`/`ticket` and not from a generator literal. The 11-26 executed fold SHALL follow as history. *Basis:* source F11, F13 · *OL:* OL-10 · *Source:* note 43 l.311 · *Alias of* REQ-LB-007 — **merged-with(REQ-LB-007)** (with REQ-LB-304/206) | `AC-2.1-6` · det · E — site golden plus a provenance leg resolving each metadata span to its record | R8.8 |
| REQ-LA-007 | **Completion sensitivity disclosure.** The P4-C Scope & caveats SHALL state that 3 of 370 trials were re-executed on 2026-11-28 under GATE-G39, and that the executed record bounded Δ̂ to −1.1 to +0.5 points (D-2 at the bound's own decimals; packet values −10 810 / +5 406 ppm verbatim where quoted as values). These figures are drawn from `2026-11-26-fp-p4c-confirmation.json` `/estimand/contrast/members/0/bound_ppm`. (per Q-L9) *Basis:* source F12, F11 · *OL:* OL-12, OL-23 · *Source:* note 43 l.312 | `AC-2.1-7` · det · E — generated-sentence test against packet fields | R8.10 |
| REQ-LA-008 | **Cost-finding form.** The effort cost finding SHALL be stated as descriptive recorded model spend per trial — low effort 40% lower ($0.034 vs $0.057; packet values 34 167 vs 57 284 µ$ per executed slot, quoted verbatim where shown as values), formatted by the integer-exact D-2 `usd` function and D-9 `rel_change` — with the packet's cost label and "approximate per-slot snapshots". It SHALL carry no accuracy co-claim. (per Q-L9) *Basis:* source F17, F15 · *OL:* OL-23, OL-21 · *Source:* note 43 l.313 | `AC-2.1-8` · det · E — sentence-to-packet consistency check; banned co-claim phrases | R8.10 |
| REQ-LA-009 | **Baseline naming.** Every P4/P4-C mention of the control SHALL name it the HH-native HIR configuration modelled on mini-swe-agent 2.4.6, reasoning effort high, with "verdict-level parity with the original untested". It SHALL never be called "mini-swe-agent" alone. *Basis:* source F8, F10 · *OL:* OL-04, OL-23 · *Source:* note 43 l.314 | `AC-2.1-9` · det · E — claims check that requires the phrase near the baseline label on `/phase-4/` and in docs | R8.10 |
| REQ-LA-010 | **Committed spend rollup before any total.** A new records-only, $0 rollup record SHALL sum per-round spend from committed GATE-G32, HUMAN-H21, settlement, cost and PHASE_SPEND records. Each line SHALL carry its basis (billed / WAL-authoritative / metered / settled_discrepant / estimate) and its authorization envelope. The site Spend page SHALL render only from it and SHALL NOT present $68.828421 as a round total. *Basis:* source F15 · *OL:* OL-10 (S8), OL-05 · *Source:* note 43 l.315 · *Alias of* REQ-LB-310 — **merged-with(REQ-LB-310)** | `AC-2.1-10` · det · E — recompute-equality test of the rollup against its inputs; site golden; banned "Round 7 $68.83" rendering | R8.2 |
| REQ-LA-011 | **Record anomalies by dated correction.** The anomalies in F2, F3, F7, F13, F15 and F18 SHALL each be dispositioned by a dated note or superseding record (never an in-place rewrite). The malformed 120-hex pins (64 + 56 extra hex; 8 fields in 5 records; note 49 F3) SHALL be corrected in the batched publication re-mint, and `check-publication.sh` SHALL reject non-64-hex sha256 pins. (per C-22; RV-04) *Basis:* source F18 et al · *OL:* OL-24, OL-05 · *Source:* note 43 l.316 · *Alias of* REQ-LB-314 — **merged-with(REQ-LB-314)** (with REQ-LB-326) | `AC-2.1-11` · det · E — checker self-test whose mutation is the committed 120-hex value (RC-1; per C-22; RV-04); listed dated notes exist | R8.2 |
| REQ-LA-012 | **HF framing.** Public text SHALL describe P2 as a comparison of three harnesses the HF board also evaluates, on the same model and a 10-task subset, and SHALL NOT call it a replication of the board. HF figures SHALL appear only from the `hh-external-reference/1` record with its labels, under the REQ-XC-014 amendment line carried by the site-IA ADR (expected ADR-0461) and Appendix F, never a note inside the frozen spec. (per C-10; RV-25: the REQ-XC-014 line is Appendix F F-03, note 43 OQ-3) *Basis:* source F16 · *OL:* OL-04, OL-11, OL-08 · *Source:* note 43 l.317 · *Alias of* REQ-LB-131 — **merged-with(REQ-LB-131)** | `AC-2.1-12` · det · E — banned "replicat*" near "HF"/"leaderboard" in the claims check; external figures resolve to the A2 record | R8.10 |
| REQ-LA-013 | **Publication pin before mention.** Records not pinned by a publication record (R7.9 refold, exploration per-level figures, cross-window observations) SHALL NOT be stated on the site or in the launch kit until a batched publication record pins them. *Basis:* source F14, F19 · *OL:* OL-05, OL-24 · *Source:* note 43 l.318 · *Alias of* REQ-LB-134 — **merged-with(REQ-LB-134)** (with REQ-LE-120) | `AC-2.1-13` · det · E — claims-traceability check requires the cited packet in some publication record's `/inputs` | R8.12 |
| REQ-LA-014 | **Integrity review disclosed by form.** The integrity panel and its plain sentence SHALL state the counts (69 flagged, 34 on passes, 69 cleared, 0 confirmed; mini 32 cleared) and the review form (operator mass ruling informed by agent excerpt analysis; delegated re-review for mini), with "the confirmed count is a minimum". *Basis:* source F3 · *OL:* OL-09, OL-23 · *Source:* note 43 l.319 | `AC-2.1-14` · det · E — generated-sentence test against `/review` and the readouts | R8.10 |
| REQ-LA-015 | **Phase-3 statements.** P3 SHALL be stated as "L1 precondition gate passed — not parity evidence" and "L2 unavailable: the native side's grading failed on all 50 trials". "HIR reproduces/matches mini-swe-agent" SHALL be banned. *Basis:* source F7, F8 · *OL:* OL-03, OL-23 · *Source:* note 43 l.320 | `AC-2.1-15` · det · E — banned-phrase check plus a sentence test against `/kl_report/h_scored_n` | R8.10 |
| REQ-LA-016 | **Model identity sentence.** Every results surface SHALL state the model as "glm-5.3-flash via Ollama Cloud (through the HH model proxy) — catalog identity reported, not fingerprinted". *Basis:* source F1, F10; REQ-XD-092 · *OL:* OL-23 · *Source:* note 43 l.321 | `AC-2.1-16` · det · E — label-once presence check (Q-L3 disclosure) | R8.11 |
| REQ-LA-017 | **Percent derivation registered.** ppm → percent conversion, interval rounding and Δ in points SHALL be registered display derivations (D-registry) at strict REQ-XF-021 decimals under REQ-LB-104's governing-interval rule (one-decimal cap), applied identically on the site, in docs and in launch text. The note's one-decimal goldens ("470 270 → 47.0 %", "−68 863 → −6.9") are superseded by REQ-LB-104's integer-exact goldens. (per Q-L9; C-08) *Basis:* source F1, F12 · *OL:* OL-12 · *Source:* note 43 l.322 · *Alias of* REQ-LB-104 — **adopted** (registration rule adopted; goldens superseded-by(REQ-LB-104) per Q-L9 (C-08)) | `AC-2.1-17` · det+agt · E — `test_sitedata` code audit; the goldens are REQ-LB-104's (`AC-3.2-4`): 470 270 ppm → "47%", −68 863 ppm → "−7"; a one-decimal golden fails (per C-08; RV-04) | R8.10 |
| REQ-LA-018 | **Claims register committed and checked.** The register of note 43 SHALL be carried both into this spec's Appendix B (the ratified CL rows and the do-not-claim list) and into a committed, machine-readable `scripts/claims/register.json` generated from it, with a test that the two agree; the claims-traceability audit (REQ-LE-115) reads the JSON. Its "may state" column SHALL gate launch-kit text. (per C-31) *Basis:* source all · *OL:* OL-23, OL-22 · *Source:* note 43 l.323 · *Alias of* REQ-LE-116 — **merged-with(REQ-LE-116)** | `AC-2.1-18` · det · E — E2 audit run over the launch kit with zero unresolved claims | R8.12 |

<a id="s2-2"></a>
### 2.2 The HF board as an external reference (A2)

**Source:** [note 44](research/44_hf-board-reference.md) (A2). A2 established the HF board's ground truth at release **v0.1.12** (pinnable only by content hash; `results/` is rebuilt in place), recomputed HF's matched-task rates on the P2 10-task and P4-C 37-task sets for mini-swe-agent, Pi and Claude Code at high and low effort, and specified the `hh-external-reference/1` record.

**Design rules.** The record carries derived per-task counts, rates and intervals, pins and an attribution sentence only — never HF CSV rows, no licence ask (Q-L29). Charts draw HH's task-bootstrap interval; the record carries both it and HF's own Wilson rule (Q-L30). Effort framing: "Neither source separates low from high effort on these tasks" (Q-L31). Every HF figure carries the fixed label of REQ-LA-110 ("external reference — different serving setup, 3 attempts, HF's harness versions; not an HH measurement") and the version differences (Pi 1.2.0 vs 0.52.3; Claude Code 2.1.300 vs 2.1.50). Every P4-C ↔ HF statement says the HH arm is the HH-native port and that its agent had no network (C-23, REQ-LA-208). Recompute classes follow note 49 F12 (C-25): `derived: offline` in CI from committed per-task counts, and `ingest: online-while-served` as an agent act that reports `unavailable{pinned_bytes_not_served}` once HF no longer serves the pinned bytes. The launch keeps v0.1.12 (Q-L26). The page is `/external/`, labelled "External reference" (C-01).

**Findings index (note 44).**

| finding | claim (note heading) | status |
|---|---|---|
| F1 | v0.1.12 is pinnable only by content hash; `results/` is rebuilt in place | VERIFIED |
| F2 | No drift: the audit evidence set equals the v0.1.12 bucket bytes and today's board | VERIFIED |
| F3 | Data model: one row per trial, verdicts typed, exactly three scored attempts per task in all six cells | VERIFIED |
| F4 | Scoring: equal-task mean, Wilson cell interval, Agresti–Coull macro interval, seeded paired bootstrap for ties | VERIFIED |
| F5 | HF's serving and run conditions for the GLM-5.3-Flash cells | VERIFIED |
| F6 | Harness versions differ for Pi and Claude Code; only mini-swe-agent matches | VERIFIED |
| F7 | Method differences between HF's cells and HH's P2 and P4-C windows | PARTIALLY VERIFIED |
| F8 | HF's matched-task rates (recomputed, v0.1.12) | VERIFIED |
| F9 | HF's own low→high effort difference on these tasks is not distinguishable from zero | VERIFIED |
| F10 | Descriptive HH-vs-HF levels on the matched sets | VERIFIED |
| F11 | Record facts that bear on the gap (handed to A3) | VERIFIED |
| F12 | Reuse terms: Space code is Apache-2.0 by front matter; no licence is stated for the bucket data | UNVERIFIED |
| F13 | What an `hh-external-reference/1` record must carry (design proposal) | UNVERIFIED |
| F14 | The board will change: Unreleased corrections and a provider switch | VERIFIED |

**Requirements (A2).**

| ID | Requirement (normative) | Acceptance · hook · layer | Owner unit |
|---|---|---|---|
| REQ-LA-101 | The HF external reference SHALL be a committed `hh-external-reference/1` record carrying `release`, release date, Space tag and commit, bucket, `index.json` URL, sha256, bytes and fetch time, and every consumed file's path, sha256 and bytes. *Basis:* F1, F13 · *OL:* OL-11, OL-24 · *Source:* note 44 l.474 | `AC-2.2-1` · det · E — Schema test: a record missing any pin fails the site checker | R8.16 |
| REQ-LA-102 | The fetch script SHALL verify each fetched file's sha256 against both the fetched `index.json` and the record's pins, and SHALL refuse (`refused{index_sha256_mismatch}`, `refused{file_sha256_mismatch}`, `refused{release_mismatch}`) rather than compute on unpinned bytes. *Basis:* F1, F2 · *OL:* OL-11 · *Source:* note 44 l.475 | `AC-2.2-2` · det · E — Tamper fixtures (one changed byte; a different `release`) each yield the typed refusal | R8.16 |
| REQ-LA-103 | The record SHALL be produced by a stdlib-only, deterministic script committed in the repository; re-running it on the pinned inputs SHALL reproduce the record byte-for-byte. CI recompute is `derived: offline` from the committed per-task counts; byte-for-byte re-ingest from the pinned HF CSVs is `ingest: online-while-served`, an agent act on scratch storage that records `unavailable{pinned_bytes_not_served}` once HF no longer serves the pinned bytes; no raw CSV enters the repository. (per C-25; Q-L29; RV-05) *Basis:* F8 · *OL:* OL-11, OL-24 · *Source:* note 44 l.476 | `AC-2.2-3` · det+agt · E — `derived: offline` recompute-equality test from the committed per-task counts in the site check suite; the `ingest: online-while-served` run is recorded, or `unavailable{pinned_bytes_not_served}` (per C-25; RV-05) | R8.16 |
| REQ-LA-104 | The script SHALL reproduce HF's published all-87 cell `rate` for every consumed cell from the per-trial rows before computing any subset, and SHALL refuse on disagreement. *Basis:* F4, F8 · *OL:* OL-11 · *Source:* note 44 l.477 | `AC-2.2-4` · det · E — Fixture with a perturbed row fails the self-check | R8.16 |
| REQ-LA-105 | Per task the record SHALL carry passes, scored attempts and infra-excluded count for each harness × effort cell and task set; infra-excluded trials SHALL NOT be scored. *Basis:* F3, F8 · *OL:* OL-11 · *Source:* note 44 l.478 | `AC-2.2-5` · det · E — Golden per-task table for v0.1.12 equals the §Recomputation output | R8.16 |
| REQ-LA-106 | The aggregate SHALL be the equal-task mean over the HH task set; the primary interval SHALL be a seeded task-bootstrap 95% percentile interval with ≥ 10,000 draws and the seed and quantile rule recorded, and it is the interval charts draw. The record SHALL also carry HF's own Wilson-on-fractional-passes interval, labelled as HF's rule (table only). (per Q-L30) *Basis:* F4, F8 · *OL:* OL-11 · *Source:* note 44 l.479 · *Alias of* REQ-LB-223 — **adopted** (chart side only) | `AC-2.2-6` · det · E — Recompute test; label check distinguishes the two interval kinds | R8.16 |
| REQ-LA-107 | High–low differences SHALL use a paired bootstrap over a shared index stream and SHALL be labelled descriptive; launch copy SHALL NOT state that HH's effort result diverges from HF's unless an interval supports it, and the effort framing SHALL be "Neither source separates low from high effort on these tasks". (per Q-L31) *Basis:* F9 · *OL:* OL-04, OL-23 · *Source:* note 44 l.480 | `AC-2.2-7` · det · E — Claims check rejects "diverges" wording without a cited interval | R8.16 |
| REQ-LA-108 | Task sets SHALL be read from committed HH records (the P2 packet/window task list; P4-C prereg `held_out`) with path, sha256 and field recorded, never hand-typed. *Basis:* F8, F13 · *OL:* OL-11 · *Source:* note 44 l.481 | `AC-2.2-8` · det · E — Changing the prereg hash refuses the record | R8.16 |
| REQ-LA-109 | A task absent or wholly unscored on HF, a cell absent, or a task with fewer than 3 scored attempts SHALL produce a typed state (`unavailable{task_absent_on_hf}`, `unavailable{task_unscored_on_hf}`, `unavailable{cell_absent}`, `partial{attempts_lt_3}`) and SHALL make the affected set aggregate refuse, never re-weight silently. *Basis:* F3, F13 · *OL:* OL-11, OL-24 · *Source:* note 44 l.482 | `AC-2.2-9` · det · E — Fixture removing one task's rows yields the refusal | R8.16 |
| REQ-LA-110 | Every surface showing HF figures SHALL carry the label "external reference — different serving setup, 3 attempts, HF's harness versions; not an HH measurement" plus release, date, provider and effort, and SHALL name the version differences (Pi 1.2.0 vs 0.52.3; Claude Code 2.1.300 vs 2.1.50). *Basis:* F5, F6, REQ-XC-014 · *OL:* OL-04, OL-11, OL-24 · *Source:* note 44 l.483 · *Alias of* REQ-LB-131 — **adopted** (surface label stays REQ-LA-110's) | `AC-2.2-10` · det · E — Claims/label checker; mutation self-test | R8.17 |
| REQ-LA-111 | The record SHALL carry a method-differences list (dimension, HF value, HH P2 value, HH P4-C value, source) covering at least the F7 dimensions, with `not_recorded` where HH's value is not in a committed record; the P4-C network cell reads "no network". (per C-23; RV-25) *Basis:* F7 · *OL:* OL-04, OL-11 · *Source:* note 44 l.484 | `AC-2.2-11` · det · E — Schema test requires the dimensions; no empty cells without a typed state | R8.16 |
| REQ-LA-112 | P4-C comparisons with HF SHALL state that HH's arm is the HH-native port of mini-swe-agent while HF's is the original harness. *Basis:* F7, F10 · *OL:* OL-04 · *Source:* note 44 l.485 | `AC-2.2-12` · det · E — Label check on P4-C external-reference panel | R8.17 |
| REQ-LA-113 | No surface SHALL present a significance test, p-value or "tied/different" verdict between HH and HF numbers; HH–HF gaps are descriptive. *Basis:* F10 · *OL:* OL-04, OL-23 · *Source:* note 44 l.486 | `AC-2.2-13` · det · E — Claims checker bans test language in the external-reference panel | R8.10 |
| REQ-LA-114 | The repository SHALL commit only derived values (per-task counts, rates, intervals), pins and an attribution sentence for the HF board data, never copies of HF's CSV rows; no licence ask is made; logos SHALL NOT be used. (per Q-L29) *Basis:* F12 · *OL:* OL-20, OL-11 · *Source:* note 44 l.487 · *Alias of* REQ-LE-013 — **merged-with(REQ-LE-013)** | `AC-2.2-14` · det+agt · E — Repository check: no `trials.csv` content from HF under version control; E1/operator record cited | R8.16 |
| REQ-LA-115 | A newer HF release SHALL be adopted only as a new, separately pinned record through the publication gate; an existing record SHALL never be updated in place. The launch keeps release v0.1.12; any re-pin is a separate external-only gate after launch. (per Q-L26) *Basis:* F1, F14 · *OL:* OL-11, OL-24 · *Source:* note 44 l.488 · *Alias of* REQ-LB-325 — **merged-with(REQ-LB-325)** | `AC-2.2-15` · det · E — Append-only check on `hh-external-reference/1` records | R8.16 |
| REQ-LA-116 | The record SHALL carry HF's trial date span and provider mix derived from `run_id` and `provider`, and the statement that the cells mix original and re-run trials. The span and mix are derived at ingest (an agent act over the pinned CSVs, scratch only); CI checks the committed fields. (per C-25; Q-L29; RV-05) *Basis:* F5 · *OL:* OL-11 · *Source:* note 44 l.489 | `AC-2.2-16` · det+agt · E — ingest-time derivation recorded by the agent act over the pinned CSVs (scratch only); CI checks the committed span and mix fields (per C-25; RV-05) | R8.16 |

<a id="s2-3"></a>
### 2.3 The $0 gap analysis (A3 (a))

**Source:** [note 45](design/45_gap-diagnosis-design.md) (A3) F1–F11. With retained, manifest-verified evidence, most of the HH–HF absolute gap on byte-identical tasks has recorded mechanisms; the ranking is a declared judgment and every share is "descriptive; not causal". Two committed records carry it: `hh-gap-extract/1` (a read-only agent act on the operator machine over retained roots, labels not paths, no transcript text) and `hh-gap-analysis/1` (deterministic, stdlib-only, from committed inputs, reproducible byte-for-byte). The "900 s verifier cap" and "rc −15 timeouts" are ruled out as causes and banned as such (C-24, REQ-LA-209). Serving route and harness versions stay `untested{…}`; a serving-route arm and the HH-native-with-network extension are out of scope (Q-L58).

**Ranked candidate causes (note 45 F10, verbatim; informative — the record's `causes[]` carries the measures computed from pinned inputs).**

| rank | cause | scope | measured share of gap (descriptive) | evidence class | records can establish | records cannot establish | settling experiment |
|---|---|---|---|---|---|---|---|
| 1 | Agent-phase network restriction | P2 (allowlist; `build-cython-ext`); P4-C (no network; ≥ 7 tasks) | P2: mini 8.0 / 15.3, Pi 10.0 / 24.7, CC 10.0 / 13.3 pp; P4-C: 20.9 / 25.0 (baseline), 18.9 / 21.1 (V1) | mechanism observed (deny rows; DNS failures) + per-task association | which hosts were refused, on which tasks and slots; that the instructed clone/download failed | that success would follow with network; P4-C flag is outcome-correlated | F12 diagnostic (open vs allowlisted, original mini-swe-agent) |
| 2 | Harness crash (Node heap OOM) scored as fail | P2 Pi, `write-compressor` | 10.0 / 24.7 pp | mechanism observed (stderr) | the abort and its scoring | whether Pi 1.2.0 or a larger heap would pass; §6.8 classification intent | $0 dated note; later-pass hosting fix (not launch) |
| 3 | Small-sample uncertainty (T = 10, k = 3 vs 5) | P2 | gap intervals include 0 for mini and CC | computation | interval width | — | larger T (not launch) |
| 4 | Agent time-limit hits / tool-time throughput | P2 (e.g. `overfull-hbox`) | mini `overfull-hbox` 8.0 pp; timeouts 48 % vs 43 % (mini), 28 vs 20 (Pi), 38 vs 23 (CC) | association | counts, latency, steps | why HH cells time out more (cell CPU, agent loops) | $0 trajectory timing split; later-pass concurrency arm |
| 5 | HH-native port | P4-C | residual 6.4 pp [−10.3, 23.6] (baseline), 3.1 [−12.3, 19.2] (V1) after network tasks | residual after removal | that little gap remains outside network tasks | parity (P3 L2 unavailable, A1 F8) | P3 L2 (later pass) |
| 6 | Serving route (Ollama vs Z.ai) | all | not separable | facts only (effort applied; tokens/call lower) | effort enforcement; catalog identity | served-weight identity, quantization or template effects | provider-route arm (needs build; HF's Z.ai route gone) |
| 7 | Harness versions (Pi, CC) | P2 Pi/CC | not separable | facts only | versions | effect | version arm (later pass; Pi/CC unmetered) |
| — | Verifier timeouts / 900 s cap | all | 0 (150/150 and 370/370 graded) | ruled out at record level | verdict availability | P2 verifier deadline value (`not_recorded`) | none needed |
| — | Attempts k = 5 vs 3 | all | 0 expected (variance only) | estimator property | — | — | none |
| — | HF-side corrections (late agents, context limits) | HF | unknown direction | external facts | HF's statements | per-trial settings on re-runs | none (external) |

**Findings index (note 45, part (a)).**

| finding | claim (note heading) | status |
|---|---|---|
| F1 | Committed records alone cannot establish P2 timeouts or egress denials; the retained harvest can, and every retained file used is pinned by a committed hash | VERIFIED |
| F2 | P2 egress: agent-phase denials hit build-cython-ext for all three harnesses, and that one task carries 8–10 pp of each P2 gap | VERIFIED |
| F3 | P4-C: the HH-native lane's agent ran with no network at all, and network-failure tasks carry most of P4-C's gap | PARTIALLY VERIFIED |
| F4 | Pi's `write-compressor`: 5/5 slots crashed with a Node heap out-of-memory abort and were scored as fails | VERIFIED |
| F5 | Agent time-limit hits are more frequent in HH, but per-call model latency was shorter, not longer | VERIFIED |
| F6 | Verifier timeouts and the "900 s cap" do not explain the gap; P4-C's rc −15 is a driver slot-deadline fence at 3 738 s | VERIFIED |
| F7 | At these sample sizes, the P2 gaps for mini-swe-agent and Claude Code are not distinguishable from zero | VERIFIED |
| F8 | Serving route: what the records show and what they cannot; an alternative-provider arm is not available within the envelope | VERIFIED |
| F9 | Harness versions and run dates: recorded, not separable at $0 | VERIFIED |
| F10 | Ranked candidate causes (synthesis) | PARTIALLY VERIFIED |
| F11 | Design: the committed gap-analysis records `hh-gap-extract/1` and `hh-gap-analysis/1` | UNVERIFIED |

**Requirements (A3 (a)).**

| ID | Requirement (normative) | Acceptance · hook · layer | Owner unit |
|---|---|---|---|
| REQ-LA-201 | A committed `hh-gap-extract/1` record SHALL carry per-slot derived evidence (end cause, verify attempts, agent- and verify-phase denied hosts, net-failure and crash markers by pinned pattern id, model-call aggregates) for W4, W4x and P4-C r5c, with every source file's path and sha256 equal to its committed manifest-chain entry; a mismatch or unmatched slot SHALL refuse (`refused{manifest_sha256_mismatch}`, `refused{slot_unmatched}`); no transcript text SHALL be copied. *Basis:* F1, F11 · *OL:* OL-11, OL-24 · *Source:* note 45 l.313 | `AC-2.3-1` · det · E — Tamper fixture (one byte changed in a retained file) refuses; secret scan clean; schema test | R8.16 |
| REQ-LA-202 | A committed `hh-gap-analysis/1` record SHALL be produced by a stdlib-only deterministic script from committed inputs only (P2 packet, W4/W4x windows and outcomes, P4-C r5c window and completion, P4-C and P2 preregs, epoch-5 freeze, `hh-external-reference/1`, `hh-gap-extract/1`), each pinned by sha256; re-running it SHALL reproduce the record byte-for-byte. *Basis:* F11 · *OL:* OL-11, OL-24 · *Source:* note 45 l.314 | `AC-2.3-2` · det · E — Recompute-equality test in the site check suite; changed input hash refuses | R8.16 |
| REQ-LA-203 | The record SHALL carry a per-task discordance table for P2-10 (three harness pairs) and P4-C-37 (baseline↔HF mini high, V1↔HF mini low): HH k/n, HF k/scored/infra-excluded, difference and contribution in integer ppm. *Basis:* F2, F3 · *OL:* OL-04, OL-11 · *Source:* note 45 l.315 | `AC-2.3-3` · det · E — Golden table equals this note's per-task counts | R8.16 |
| REQ-LA-204 | The record SHALL carry `causes[]` with id, declared rank, scope, computed measures, residual gap where defined, evidence class (`mechanism_observed`, `association`, `computation`, `facts_only`, `ruled_out`), what the records can and cannot establish, and the settling experiment. *Basis:* F10 · *OL:* OL-11 · *Source:* note 45 l.316 | `AC-2.3-4` · det · E — Schema test; every cause in F10 present | R8.16 |
| REQ-LA-205 | Harness-internal denies SHALL be classified by a pre-declared rule (a host denied in ≥ 90 % of an arm's slots across ≥ 5 tasks) and excluded from task-network evidence; the rule and its hits SHALL be recorded. *Basis:* F2 · *OL:* OL-11 · *Source:* note 45 l.317 | `AC-2.3-5` · det · E — Fixture: Claude Code's per-slot `raw.githubusercontent.com` deny is classified internal; `build-cython-ext` denies are not | R8.16 |
| REQ-LA-206 | The P4-C network flag SHALL be labelled `post_hoc{p4c_net_failure_flag}` and "outcome-correlated", and the residual gap after flagged tasks SHALL be reported with its interval, never as an effect. *Basis:* F3 · *OL:* OL-04, OL-23 · *Source:* note 45 l.318 | `AC-2.3-6` · det · E — Label check on the record and the panel | R8.16 |
| REQ-LA-207 | Gap intervals SHALL use the recorded two-stage bootstrap (seed string, draws, quantile rule recorded); attempt-count differences SHALL NOT be listed as a level bias; pass^5 and HF pass^3 SHALL NOT be displayed as a comparison. *Basis:* F7 · *OL:* OL-04, OL-12 · *Source:* note 45 l.319 · *Alias of* REQ-LB-339 — **merged-with(REQ-LB-339)** (with REQ-LB-227) | `AC-2.3-7` · det · E — Recompute test; claims check bans a pass^k cross-display | R8.16 |
| REQ-LA-208 | Every surface rendering gap figures SHALL carry "descriptive; not causal"; every P4-C ↔ HF statement SHALL say the HH arm is the HH-native port and that its agent had no network. *Basis:* F3, F10 · *OL:* OL-04, OL-23 · *Source:* note 45 l.320 | `AC-2.3-8` · det · E — Label checker with mutation self-test | R8.16 |
| REQ-LA-209 | Public copy SHALL NOT cite "HH's 900 s verifier cap" or "rc −15 timeouts" as gap causes; the P4-C rc −15 census SHALL be described as the native drive stopped at the window's 3 738 s slot deadline with the workspace still graded. *Basis:* F6 · *OL:* OL-04, OL-23 · *Source:* note 45 l.321 | `AC-2.3-9` · det · E — Banned-phrase leg; sentence test against the r5c window and `p4c-main-driver.py` | R8.16 |
| REQ-LA-210 | The Pi `write-compressor` exit-134 (Node heap out-of-memory) slots SHALL be disclosed as a P2 Pi caveat and dispositioned by a dated note against the P2 packet on their §6.8 classification, with no re-fold; the published numbers stand and the P2 packet SHALL NOT be rewritten. (per Q-L56) *Basis:* F4 · *OL:* OL-23, OL-24 · *Source:* note 45 l.322 | `AC-2.3-10` · det · E — Dated note exists; claims register row added | R8.16 |
| REQ-LA-211 | The re-admission of `build-cython-ext` after its R6.30/R6.33 download exclusion SHALL be traced and recorded by a dated note. *Basis:* F2 · *OL:* OL-24 · *Source:* note 45 l.323 | `AC-2.3-11` · det · E — Note cites the deciding record | R8.16 |
| REQ-LA-212 | Agent time-limit hits SHALL be reported per arm and task on both sides with the measurement difference named (HH end cause vs HF `agent_s` threshold) and the latency facts; no surface SHALL attribute them to provider serving speed. *Basis:* F5 · *OL:* OL-11, OL-23 · *Source:* note 45 l.324 | `AC-2.3-12` · det · E — Claims check bans "slow serving"/"Ollama latency" causal wording | R8.16 |
| REQ-LA-213 | Serving route and harness versions SHALL appear as `untested{serving_route}` and `untested{harness_version}` with the recorded facts (effort applied on every call; served-model recorded only on metered calls; catalog identity reported, not fingerprinted). *Basis:* F8, F9 · *OL:* OL-11, OL-23 · *Source:* note 45 l.325 | `AC-2.3-13` · det · E — Record schema requires both absences | R8.16 |
| REQ-LA-214 | `hh-external-reference/1` SHALL add, per task and cell, agent-limit hits (with its threshold rule) and output-token and call totals, so the gap analysis never reads HF CSV rows directly. *Basis:* F5, F8, F11 · *OL:* OL-11 · *Source:* note 45 l.326 | `AC-2.3-14` · det · E — Schema test; Stage G reads only the record | R8.16 |
| REQ-LA-215 | Each gap-record input SHALL state its recompute class (`committed`, `public-archive`, `operator-archive`), and the panel SHALL disclose that P2 egress and timeout evidence is operator-archive-verified; the W4/W4x archive stays private and its extract is labelled `recompute: operator-archive`. (per Q-L57) *Basis:* F1 · *OL:* OL-24, OL-23 · *Source:* note 45 l.327 | `AC-2.3-15` · det · E — Schema enum; panel text check | R8.16 |

<a id="s2-4"></a>
### 2.4 GAP-DX1 — the pre-registered funded diagnostic (A3 (b))

**Source:** [note 45](design/45_gap-diagnosis-design.md) (A3) F12–F15. **Operator decisions.** Q-L10, verbatim: "Primary, 84 trials" — 3 network-sensitive tasks at k = 8 + 9 other P2 tasks at k = 2; planning cap ≈ $18.5; envelope $14 model / $6 compute / $5 reserve; open-minus-answer-keys egress arm by ADR; spend behind its own operator gate. Q-L11, verbatim: "Launch after GATE-LP1" (= GATE-G43). The launch freeze lasts seven days (Q-L63, which answered OQ-E2-10 on the length and exceptions of note 56 F15's freeze) and admits no experiment window (REQ-LE-140, F15's term), so every DX1 window falls after day 7. Building the $0 machinery after the freeze as well is a program-plan placement (note 57 F9, a design proposal inferred from Q-L10, Q-L11 and Q-L63) ratified with §7, not an operator decision (§7.2, rows 388–397; RV-10). A decline at GATE-G46 dispositions the block `unused{dx1_declined}` (REQ-LH-012).

<a id="s2-4-1"></a>
#### 2.4.1 Frozen protocol (verbatim from note 45 F12)

> **Frozen sub-section.** The table and claims language below are note 45 F12 verbatim (lines 191–214; links re-based to this file and pipes inside code spans escaped for table rendering, text otherwise unchanged). R8.35 hashes them into the committed `hh-gap-dx-prereg/1` record before any subject (REQ-LA-216, REQ-LH-013). **Resolutions recorded by Q-L10:** the scope is the primary design (84 trials), not an E-only alternative; the B arm is "open minus answer keys" by ADR (expected ADR-0463), not the alternative B′ named in the Arms row (OQ-A3-1/2 closed). Any change after a subject runs is a dated amendment, never silent. The gate names in the text read through §0.6. **Negative template (per Q-L9; RV-06).** The quoted negative template's "no difference was detected" is banned on every launch surface (Appendix B.2 item 16; `site_banned`), and Q-L9 admits no lexicon amendment; the registered negative template, which R8.35 hashes into `hh-gap-dx-prereg/1` in place of the quoted one, reads: "… the pre-registered permutation test did not separate arm B from arm A on these tasks (Δ = …, one-sided p = …); this does not show that network access has no effect on them."

Pre-registration (protocol checklist, CONVENTIONS §Scientific and operational evidence):

| element | GAP-DX1 design |
|---|---|
| Question | On TB 2.1 tasks whose instruction names a download source outside P2's agent allowlist, does opening the agent-phase network (answer-key hosts still denied) change the pass rate of the original mini-swe-agent 2.4.6 on `glm-5.3-flash` via Ollama, effort `high`, relative to P2's allowlist, run concurrently? |
| Claim class | **Diagnostic.** One pre-registered primary contrast (Δ_E), confirmatory for that contrast on these three tasks only; all other outputs descriptive. Not a phase-2/phase-4 result, not a replication of the HF board, not leaderboard-comparable. Hypothesis generated post hoc from HH and HF outcomes (F2/F3) — disclosed. |
| Harness | Original mini-swe-agent 2.4.6, hosted, the P2 admission (`crates/hh-runner/tests/fixtures/r6_22/mini-swe-agent.json`). Reasons: the only version-matched harness (F9); metered (Pi/Claude Code are unmetered, A1 F5); cheapest per trial. |
| Model / route | `glm-5.3-flash`, Ollama Cloud, through `hh-model-proxy` with the effort pin `high` (as P2); catalog identity probed at window start and end and recorded (a change is a recorded `model_version_change` observable; A vs B stays concurrent either way). |
| Tasks | E (primary) = `build-cython-ext`, `count-dataset-tokens`, `hf-model-inference`. Rule (outcome-blind, instruction text only): from the P4-C held-out 37 (⊇ P2 10, prereg `/held_out`), tasks whose `instruction.md` names a clone/download source outside the epoch-5 agent list — URL authorities by `scan_hosts_in_text` ([`egress_allowlist.rs`](../crates/hh-env/src/egress_allowlist.rs) l.251) plus a fixed hub-name table ("Hugging Face"/"huggingface" as a source → `huggingface.co`); each inclusion carries its quoted basis ("You should clone the source code with `git clone … https://github.com/SPOCKnots/pyknotid.git`"; "… dataset on huggingface"; "Download the … model from Hugging Face"); recorded adjudication: `sanitize-git-repo` excluded (Hugging Face appears as a token to redact, not a source), `gpt2-codegolf` excluded ("I have downloaded the gpt-2 weights"). C (controls) = the other 9 P2 tasks. Scan preview this session over the 37 `instruction.md` files gave exactly these hits. |
| Arms | **A** — `allowlist_mediated`, epoch-5 freeze (`/list/agent` apt/PyPI/npm/crates), exactly P2's posture. **B** — `allowlist_mediated`, a new freeze epoch "open minus answer keys": agent phase allows any public host on 80/443; permanent denies kept (`hub.harborframework.com`, `tbench.ai`, declared TB 2.1 mirrors); `non_public_destinations: deny`; every request decided and recorded (`security.egress.*`). Verify phase identical in both arms (epoch-5 verify list), so grading is unchanged. Same image digests, VM, proxy lane, window. Alternative B′ (operator choice, OQ-A3-2): the spec's Q-X39a later-pass list (registries ∪ GitHub ∪ instruction-named hosts). |
| Replication / assignment | E: k = 8 per arm per task (48 trials); C: k = 2 per arm per task (36 trials); N = 84. One window; each (task, replicate) launches its A and B slots together (pair-launch, as P2's O/H pairs); pair order by seeded key `sha256(seed\|task\|replicate)` (`schedule::build_schedule`, [`crates/hh-runner/src/schedule.rs`](../crates/hh-runner/src/schedule.rs)); within-pair slot position seeded; concurrency 4 (two pairs; proxy upstream bound 3). Seed string `gap-dx1-schedule-<prereg recorded_at>` frozen in the pre-registration. |
| Grading | Reward file = 1 → pass (as P2). `answer-scan/1` on every scored trial; a flagged pass is an observed veto pending the recorded operator review (§6.9). |
| Pre-subject probes ($0 model) | Existing lane probe; a B-arm reachability probe through the mediator (`github.com`, `huggingface.co` → allow; `tbench.ai` → deny) and an A-arm probe (`github.com` → deny). Any probe mismatch stops the window before the first subject, typed `withheld{probe_failed:<host>}`. |
| Primary estimand and test | Δ_E = ⅓ Σ_{t∈E}(p_B,t − p_A,t). One-sided stratified permutation test (re-randomize arm labels within each task's 16 slots, 100 000 seeded permutations), α = .05. |
| Practical threshold | Δ_E ≥ +30 pp is "large". Power (simulation, k = 8): ≈ .99 at Δ = +70 pp (p_A .2 → p_B .9), ≈ .81 at +40, ≈ .59 at +30; size ≈ .03 at Δ = 0. The mechanism hypothesis predicts near-HF success in B (HF: 3/3 on all three tasks in all six cells) against P2's 1/5 on `build-cython-ext`, so the design is powered for the predicted effect, not for small ones. At k = 5 power at +40 pp is ≈ .62. |
| Uncertainty | Per-task 2 × 2 tables with Newcombe hybrid-score 95 % intervals for p_B,t − p_A,t; Δ_E with a within-task (stratified) bootstrap percentile interval, 10 000 seeded draws; per-arm task-mean rates on P2-10 with A2's task-bootstrap rule (so they sit beside HF's figures). |
| Manipulation check (gates interpretation) | B: ≥ 80 % of E slots record ≥ 1 allowed agent-phase request to a host outside the epoch-5 agent list; A: ≥ 80 % of E slots record ≥ 1 agent-phase deny. Otherwise the disposition is `inconclusive{manipulation_failed}` whatever the outcomes. |
| Secondary (descriptive, no test) | Δ_C over the 9 controls; P2-10 task-mean rate per arm (B vs A vs HF 73.3 %, labelled); A vs P2-W4 per task (drift, cross-window); denied/allowed host tables; agent time-limit hits and end causes per arm; model cost per trial per arm; integrity flags per arm. |
| Missingness | §6.8 as written: sandbox/OOM and non-zero agent exit (incl. exit 134, F4) → `infrastructure_failure`, a new attempt on the same slot, ≤ 2 per slot, failed attempt preserved; agent timeout → `budget_exhausted`, graded; verifier failure → regrade from sealed state, else unresolved. Any unresolved E slot refuses Δ_E as `inconclusive{unresolved_cell}` with all-planned bounds (unresolved as fail in B / pass in A for the lower bound, the reverse for the upper). No completion window without a new operator authorization. |
| Stopping | Budget (proxy root cap = model envelope; per-slot slices); compute quote ceiling and dead-man; infrastructure (> 20 % infra after ≥ 10 attempts stops the whole window, protecting the pairing); integrity (a permanent-deny host reached, or a TB 2.1 solution-repository signature in a received body in B → stop B, `withheld{integrity}`); calendar (Ollama credit period). No outcome-based stopping; no interim looks. |
| Validity limits | Three tasks; one harness; one route; "open minus answer keys" is not HF's sandbox network; different dates from P2 and HF; findings are local to these tasks and do not speak for Pi, Claude Code or the HH-native port; the effect on P4-C's no-network tasks is indirect (different harness and posture). |
| Provisional until pilot | None run; the B-arm probe is the only pre-subject check. The k split and the threshold are frozen at pre-registration; any change after a subject runs is a dated amendment, never silent. |

Claims language (templates, generated only from the results record): positive — "On these three tasks, giving the agent open network access (answer-key sites still blocked) raised original mini-swe-agent's success from a % to b % (pre-registered diagnostic, 8 attempts per arm per task, one-sided permutation p = …). This identifies agent network access as one cause of HarnessHarness's lower rates on these tasks. It does not reproduce the HF board's setup or explain the rest of the gap." Negative — "… no difference was detected (Δ = …, p = …); network access is not supported as the cause on these tasks." Inconclusive — the verbatim class plus its reason. Banned near HF figures: "replicates", "matches HF", "explains the gap", "closes the gap", "HH would score". The P2-10 rate under B is stated only as "descriptive; different window, 2–8 attempts per task".

<a id="s2-4-2"></a>
#### 2.4.2 Quote and envelope (verbatim from note 45 F13)

| line | planning cap | expected | basis |
|---|---|---|---|
| Model (Ollama; proxy root cap) | $13.07 → envelope **$14.00** | $5.77 | p̂ formula × 84; metered mean × provider ratio |
| Compute (GCE e2-standard-8) | $5.42 → envelope **$6.00** | $3.61 | pricing.json × 9.2 h; ceiling ×1.5 |
| Reserve | **$5.00** | $0 | not authorized for outcome-driven extension; usable only under a new operator authorization (infra overrun, completion) |
| **Total** | **≤ $25.00** | **≈ $9.4** | |

*(Synthesis, not part of note 45 F13.)* The quote is a committed record (`fp_p4c_quote.rs` idiom) minted by R8.35 with its inputs pinned; GATE-G46 authorizes the model and compute lines separately (REQ-XH-004); the reserve needs a new operator authorization and is never outcome-driven (§7.5). The last committed Ollama observation is "purchased 3.42963 USD remaining (settle record observed 3.42965); included allowance 0" (`docs/build/reports/2026-11-27-fp-p4c-settlement-confirm.json`; RV-25); HUMAN-H26 reads the current balance before the gate.

<a id="s2-4-3"></a>
#### 2.4.3 Gate, HUMAN rows and claims discipline

Note 45 F15's five HUMAN rows consolidate (C-18) into HUMAN-H26 (account readiness: `OLLAMA_API_KEY`, `gcloud_auth`, `HF_WRITE_TOKEN` each `provided: yes/no`; balance read), HUMAN-H27 (integrity review of flagged passes in both arms before the fold, ruling verbatim with its form named) and HUMAN-H28 (after-window balance, settlement and reconciliation ≥ 24 h after teardown, plus merge checkpoint 3), with the spend gate GATE-G46 (and the DS-2 archive-upload act, C-19) and the publication gate GATE-G47 (LP2). Their pre-registered contents are quoted in §7.3. Diagnostic claims are generated only from the results record using the F12 templates (the negative template as resolved in §2.4.1); negative, inconclusive and refused outcomes publish with their verbatim class (REQ-LA-227).

**Findings index (note 45, part (b)).**

| finding | claim (note heading) | status |
|---|---|---|
| F12 | Design: the pre-registered funded diagnostic GAP-DX1 (open vs allowlisted agent network, original mini-swe-agent) | UNVERIFIED |
| F13 | Quote and the ≤ $25 envelope from committed cost records | VERIFIED |
| F14 | Machinery delta: what is ready and what must be built | PARTIALLY VERIFIED |
| F15 | Spend gate, HUMAN rows and claims discipline for the diagnostic | UNVERIFIED |

**Requirements (A3 (b)).**

| ID | Requirement (normative) | Acceptance · hook · layer | Owner unit |
|---|---|---|---|
| REQ-LA-216 | GAP-DX1 SHALL be pre-registered at the primary scope (84 trials) in a committed `hh-gap-dx-prereg/1` record, hashed before any subject, containing every element of §2.4.1's protocol table (note 45 F12: question, claim class, harness, route, tasks with rule and adjudications, arms, k, schedule seed, grading, probes, estimand, test, threshold, uncertainty, manipulation check, secondaries, missingness, stopping, validity limits). (per Q-L10) *Basis:* F12 · *OL:* OL-11 · *Source:* note 45 l.328 | `AC-2.4-1` · det · E — build leg: schema requires each element; the prereg record and its hash committed before GATE-G46; **verify leg R8.36** · det · R — hash-before-subjects check: the prereg commit precedes the first subject record | R8.35 |
| REQ-LA-217 | The E task set SHALL be selected by the outcome-blind instruction-text rule with each inclusion's quoted basis and each exclusion's adjudication recorded (REQ-XH-012). *Basis:* F12 · *OL:* OL-11, OL-24 · *Source:* note 45 l.329 | `AC-2.4-2` · det · E — Selection input manifest contains no outcome record | R8.35 |
| REQ-LA-218 | The open arm B ("open minus answer keys"; not the alternative B′) SHALL remain `allowlist_mediated` (`--network none`, every request decided and recorded), keep the permanent denies and `non_public_destinations: deny`, leave the verify layer identical to arm A, be frozen as a new allowlist epoch, and be admitted by an ADR (expected ADR-0463) before the spend gate. (per Q-L10) *Basis:* F12, F14 · *OL:* OL-11, OL-24 · *Source:* note 45 l.330 | `AC-2.4-3` · det · E — X1 tests: permanent deny beats global allow; non-public denied; verify layer byte-equal across arms | R8.34 |
| REQ-LA-219 | The window SHALL run the B- and A-arm reachability probes before any subject and SHALL stop typed (`withheld{probe_failed:<host>}`) on a mismatch, with no model spend. *Basis:* F12 · *OL:* OL-11 · *Source:* note 45 l.331 | `AC-2.4-4` · det · E — build leg: Probe fixture with a wrong decision stops the window; **verify leg R8.36** · det · R — the window record shows both probes decided before the first subject | R8.34 |
| REQ-LA-220 | The manipulation check SHALL gate interpretation; failing it SHALL yield `inconclusive{manipulation_failed}`. *Basis:* F12 · *OL:* OL-11 · *Source:* note 45 l.332 | `AC-2.4-5` · det · E — build leg: Fold test with a fixture lacking B-arm allowed external hosts; **verify leg R8.37** · det · R — the frozen results record carries the manipulation-check outcome and the disposition it gates | R8.35 |
| REQ-LA-221 | The primary analysis SHALL be Δ_E with a one-sided stratified permutation test (100 000 seeded permutations, α = .05), per-task Newcombe intervals and a stratified bootstrap interval; secondaries SHALL be labelled descriptive. *Basis:* F12 · *OL:* OL-11 · *Source:* note 45 l.333 | `AC-2.4-6` · det · E — build leg: Recompute test on a fixture window; **verify leg R8.37** · det · R — the frozen results record recomputes from the sealed window | R8.35 |
| REQ-LA-222 | Missingness SHALL follow §6.8 as written, including non-zero agent exits and OOM as `infrastructure_failure` with ≤ 2 new attempts per slot; any unresolved E slot SHALL refuse Δ_E with all-planned bounds; no completion window SHALL run without a new operator authorization. *Basis:* F4, F12 · *OL:* OL-11, OL-24 · *Source:* note 45 l.334 | `AC-2.4-7` · det · E — build leg: Mapping-table test includes exit 134; **verify leg R8.36** · det · R — the window record's slot dispositions follow the mapping table | R8.34 |
| REQ-LA-223 | Stopping SHALL be limited to budget, compute ceiling/dead-man, infrastructure (> 20 % after ≥ 10 attempts stops the window), integrity and calendar; there SHALL be no outcome-based stopping or interim look. *Basis:* F12 · *OL:* OL-11 · *Source:* note 45 l.335 | `AC-2.4-8` · det · E — build leg: Driver test: no outcome field read by the stop logic; **verify leg R8.36** · det · R — the window record names its stop cause, or none | R8.34 |
| REQ-LA-224 | The quote SHALL be a committed record computing p̂ = 1.2 × max(1.5 × mean, P90) from the W4 mini slot costs and compute from `pricing.json` and the W4 overhead (planning cap ≈ $18.5), and the envelope SHALL be split model ≤ $14.00 (proxy root cap), compute ≤ $6.00, reserve $5.00 not pre-authorized; total ≤ $25 unless the operator re-authorizes. (per Q-L10) *Basis:* F13 · *OL:* OL-11, OL-24 · *Source:* note 45 l.336 | `AC-2.4-9` · det · E — Quote recompute test; proxy root cap equals the model line | R8.35 |
| REQ-LA-225 | The window SHALL NOT start without GATE-G46 (DX1)'s verbatim authorization; credentials SHALL be recorded only as `provided: yes/no`. The HUMAN rows are HUMAN-H26 (account readiness, including the pre-window Ollama balance read), HUMAN-H27 (integrity review) and HUMAN-H28 (after-window balance, settlement and reconciliation); publication is GATE-G47 (LP2). (per C-18; Q-L10) *Basis:* F15 · *OL:* OL-11, OL-24 · *Source:* note 45 l.337 | `AC-2.4-10` · det · E — Supplement guard refuses dispatch without the gate record | GATE-G46 |
| REQ-LA-226 | Diagnostic claims SHALL be generated from the results record using F12's templates as resolved in §2.4.1 (the negative template per Q-L9; RV-06); "replicates", "matches HF", "explains/closes the gap" and "HH would score" SHALL be banned near HF figures. *Basis:* F12 · *OL:* OL-04, OL-23 · *Source:* note 45 l.338 | `AC-2.4-11` · det · E — Claims-lexicon extension with mutation tests | R8.10 |
| REQ-LA-227 | Negative, inconclusive and refused diagnostic outcomes SHALL be published with their verbatim class and reason. *Basis:* F12, F15 · *OL:* OL-23, OL-24 · *Source:* note 45 l.339 | `AC-2.4-12` · det · E — build leg: Publication check refuses a missing class; **verify leg R8.38** · det · P — the LP2 landing commit's results record carries the verbatim class and reason | R8.37 |
| REQ-LA-228 | In arm B, a permanent-deny host reached or a TB 2.1 solution-repository signature in a received body SHALL stop arm B (`withheld{integrity}`); flagged passes SHALL be reviewed before the fold. *Basis:* F12, F15 · *OL:* OL-24 · *Source:* note 45 l.340 | `AC-2.4-13` · det · E — build leg: Seeded-leak fixture stops arm B; **verify leg R8.36** · det · R — the window record shows an integrity stop or none | R8.34 |
| REQ-LA-229 | The diagnostic results SHALL be a committed `hh-gap-dx-results/1` record pinned by a publication record in B4's batch, and the External-reference panel SHALL render the diagnostic only from it. *Basis:* F12 · *OL:* OL-11, OL-05 · *Source:* note 45 l.341 · *Alias of* REQ-LB-308 — **adopted** (seal side only) | `AC-2.4-14` · det · R — Site provenance leg | R8.37 |
| REQ-LA-230 | If GAP-DX1 has not run by launch — the launch proceeds after GATE-G43 (LP1) without waiting for it — the panel and FAQ SHALL state `pending{operator_spend_gate}` and present only the $0 record. (per Q-L11) *Basis:* F15 · *OL:* OL-11, OL-21 · *Source:* note 45 l.342 · *Alias of* REQ-LB-322 — **merged-with(REQ-LB-322)** | `AC-2.4-15` · det · E — Site golden for the pending state | R8.17 |

<a id="s3"></a>
## 3. Results site

The site stays an evolution of the existing generator: stdlib-only Python, deterministic output, strict CSP (no external fonts or scripts), inline SVG, checker-gated in both profiles, generated only from committed records, published only through `hh-site-publication/1` records after an operator gate (brief §6 ⚑). Frozen experiments-spec §9 (and §6.11/§8.8) requirements bind the redesign (note 46 F24); every change to them is an Appendix F line.

<a id="s3-1"></a>
### 3.1 Generator and checker anatomy; the S1–S12 repairs (B1)

**Source:** [note 46](research/46_site-anatomy.md) (B1). B1 mapped `scripts/site/` (`build.py`, `hhsite/*`, config, fixtures, goldens, tests), `scripts/check-site.sh` (15 legs, green in both profiles at baseline) and `scripts/check-publication.sh`, and root-caused each audit finding. It also verified the reviewer handoff's operating facts: the provenance leg's raw-verbatim rule is narrower than stated (F4; text-span pinning, REQ-LB-019/122), and the "verbatim-pinned §8.8 language" is pinned by a non-CI test and the determinism leg, not by the provenance leg (F5; the `verbatim88` leg, REQ-LB-138). The public profile, `check-publication.sh` and most unit batteries run outside `ci.yml` today (F3; REQ-LB-018). A feasibility probe showed the S1 (minimal), S2 and S7 fixes pass all 15 public legs with no input change (F26), so renderer fixes land before any input-set change (§7.2 ordering rule 3).

| audit finding | root cause (note 46) | repair (requirements) | owner unit(s) |
|---|---|---|---|
| S1 P2 invisible publicly | F10: the public `fp_live` gate is hard-coded off; `/phase-2/` has no builder in either profile | REQ-LB-001…003, REQ-LB-026; full overview REQ-LB-204 | R8.8 (minimal), R8.14, R8.17, R8.23 |
| S2 source commit `unavailable{no .git}` | F11: `source_commit` is passed `scripts/`, not the repository root | REQ-LB-004, REQ-LB-005 | R8.8 |
| S3 Method page contradicts phases | F12: `method.json` hard-codes four absent sections | REQ-LB-006 | R8.8 |
| S4 phase-4 ordering and metadata | F13: section order in `phase4_page`; the completion packet carries its parent's `recorded_at`/`ticket` | REQ-LB-007, REQ-LB-008; REQ-LA-006 | R8.8 |
| S5 label wall | F14: the producer concatenates the first-pass label into every packet label; the site adds it again | REQ-LB-009; REQ-LB-115…119 | R8.11 |
| S6 home readings | F15: home reads only phase-1 site-data; the "duplicate" confound is two slots of one task; numerals never wrap | REQ-LB-010 | R8.8 |
| S7 escaped markup | F16: HTML passed into escaping parameters | REQ-LB-011 | R8.8 |
| S8 spend phase-1 only | F17: `spend.json` is a phase-1 projection | REQ-LB-012; REQ-LB-310; REQ-LB-232 | R8.2 (rollup), R8.17 |
| S9 no visualizations | F18: one golden chart; deterministic path for new charts exists | REQ-LB-013; §3.3 chart kit | R8.13, R8.14 |
| S10 social/SEO metadata | F19: `pages.shell` reuses the page title for every meta field; relative `og:image` | REQ-LB-014; REQ-LB-243…245 | R8.15 |
| S11 internal vocabulary | F20: vocabulary is generator copy, mostly unpinned | REQ-LB-015; REQ-LB-238; glossary REQ-LB-123 | R8.15, R8.11 |
| S12 no dataset card | F21: a byte-identical card was uploaded, but not as `README.md` | REQ-LB-016; REQ-LB-331…335 | R8.21, R8.22 |

**Findings index (note 46).**

| finding | claim (note heading) | status |
|---|---|---|
| F1 | Module map of the generator | VERIFIED |
| F2 | Builds are deterministic, write only to `--out`, and the live site equals the local public build byte-for-byte | VERIFIED |
| F3 | Checker and CI coverage: 15 legs green on both profiles; the public profile, `check-publication.sh` and most unit batteries are outside `ci.yml` | VERIFIED |
| F4 | The provenance leg's "raw-verbatim" rule is narrower than the handoff states | PARTIALLY VERIFIED |
| F5 | The "verbatim-pinned §8.8 language" is pinned by a non-CI test and by the determinism leg, not by the provenance leg | PARTIALLY VERIFIED |
| F6 | The D-registry and code audit are as described, with documented bounds | VERIFIED |
| F7 | Claims lexicon and labels leg constrain the launch wording | VERIFIED |
| F8 | Publication pin rules: what forces a new record | VERIFIED |
| F9 | Unit-battery results: one stale failure on main | VERIFIED |
| F10 | S1 root cause: the public `fp_live` gate is hard-coded off, and `/phase-2/` has no builder in either profile | VERIFIED |
| F11 | S2 root cause: `source_commit` is passed `scripts/`, not the repository root | VERIFIED |
| F12 | S3 root cause: `method.json` hard-codes four absent sections | VERIFIED |
| F13 | S4 root cause: section order in `phase4_page`, and the completion packet itself carries the parent's `recorded_at`/`ticket` | VERIFIED |
| F14 | S5 root cause: the producer concatenates the first-pass label into every packet label; the site then adds it again | VERIFIED |
| F15 | S6 root cause: the home page reads only phase-1 site-data; the confound "duplicate" is two slots of one task; the display numeral never wraps | VERIFIED |
| F16 | S7 root cause: HTML passed into escaping parameters | VERIFIED |
| F17 | S8 root cause: `spend.json` is a phase-1 projection | VERIFIED |
| F18 | S9: chart inventory and the deterministic path for a new chart | VERIFIED |
| F19 | S10 root cause: `pages.shell` reuses the page title for every meta field and emits a relative `og:image` | VERIFIED |
| F20 | S11: vocabulary is generator copy, mostly unpinned | VERIFIED |
| F21 | S12: a byte-identical card is uploaded, but not as `README.md` | VERIFIED |
| F22 | Raw ppm values in page bodies come from `_tree`'s unit choice | VERIFIED |
| F23 | The hygiene leg and `_public_scan` forbid any `huggingface.co` string while `dataset_origins` is empty | VERIFIED |
| F24 | Frozen experiments-spec §9 (and §6.11/§8.8) requirements that bind a redesign | VERIFIED |
| F25 | Performance and accessibility baseline | VERIFIED |
| F26 | Feasibility probe: S1 (minimal), S2 and S7 fixes pass all 15 public legs without any input change | VERIFIED |

**Requirements (B1).**

| ID | Requirement (normative) | Acceptance · hook · layer | Owner unit |
|---|---|---|---|
| REQ-LB-001 | When `p2-fp` is a frozen input and a phase-2 record pins the phase-2 set, the public profile SHALL render `/phase-2/`, `/phase-2/fp/`, `frontier/`, `noise/` and `tasks/` from that packet. Fixture-backed `pilot/`, `quote/` and `fp/trial/` SHALL stay internal-only (R8.8) until the LP1 landing commit (R8.23) removes their inputs from the phase-2 set. (per C-29; Q-L19) *Basis:* F10, F26 · *OL:* OL-09 · *Source:* note 46 l.371 | `AC-3.1-1` · det · E — Regression test failing on the 844f199d gate (inverted `test_phase2.leg_public`); `check-site.sh --profile public` green | R8.8 |
| REQ-LB-002 | The availability leg SHALL fail when a record-pinned phase's overview or first-pass pages render any absent block, not only the string "publication gate pending". A mutation SHALL reproduce the 844f199d `/phase-2/` state. *Basis:* F10 · *OL:* OL-09, OL-24 · *Source:* note 46 l.372 · *Aliases:* REQ-LB-312 (adopted) | `AC-3.1-2` · det · E — New mutation in `test-check-site.sh` fails on the availability leg | R8.8 |
| REQ-LB-003 | `/phase-2/` SHALL have a dedicated overview builder. It shows arms with θ and intervals, pass^5/pass@5, the Holm family and the integrity panel from `tfp.json`. No published phase falls back to the `URL_MAP` absent tuple. *Basis:* F10 · *OL:* OL-09 · *Source:* note 46 l.373 · *Alias of* REQ-LB-204 — **adopted** (full builder (R8.14) after the minimal one (R8.8)) | `AC-3.1-3` · det · E — Page test on the public build; provenance leg | R8.8 |
| REQ-LB-004 | The source commit SHALL resolve at the repository root via `git rev-parse HEAD`, then `GITHUB_SHA`, else a typed absent. A typed absent renders no repository link. *Basis:* F11 · *OL:* OL-10 · *Source:* note 46 l.374 | `AC-3.1-4` · det · E — Unit tests: ordinary `.git`, worktree `.git` file, no `.git` | R8.8 |
| REQ-LB-005 | The links leg SHALL require the commit segment of a `github.com/…/blob/<commit>/…` URL to be 7–40 lowercase hex. *Basis:* F11 · *OL:* OL-10 · *Source:* note 46 l.375 | `AC-3.1-5` · det · E — Mutation with `blob/unavailable{no .git}/` fails `links` | R8.8 |
| REQ-LB-006 | `/method/` sections SHALL render from already-pinned inputs where they exist: L1 from `p3-l1`; scan coverage and missingness from `p2-fp`/`p4c*`; prereg references from `p4c*`. Each section SHALL be gated on its own phase's record in the public profile. Adding the prereg/scan packets themselves is an input-set change. *Basis:* F12 · *OL:* OL-10 · *Source:* note 46 l.376 | `AC-3.1-6` · det · E — Page test; drift; availability | R8.8 |
| REQ-LB-007 | `/phase-4/` SHALL lead with the GATE-G39 completion fold, labelled post-hoc, with the executed 11-26 fold beneath as history. The completion's dating SHALL come from its publication record. The packet's own `recorded_at`/`ticket` SHALL be shown as a labelled verbatim packet field, never rewritten. *Basis:* F13 · *OL:* OL-10 · *Source:* note 46 l.377 · *Aliases:* REQ-LA-006 (merged-with) | `AC-3.1-7` · det · E — `test_phase4c` order and label legs | R8.8 |
| REQ-LB-008 | Future amended-fold emissions SHALL take `recorded_at`/`ticket` as parameters, not `fp_p4c_fold.rs` constants. Frozen packets stay unchanged. *Basis:* F13 · *OL:* OL-10 · *Source:* note 46 l.378 | `AC-3.1-8` · det · E — Rust unit test in `hh-runner` | R8.8 |
| REQ-LB-009 | Mandatory labels SHALL appear once per page in a single scope disclosure. The shared first-pass suffix is shown once. Every full verbatim label string remains in markup under its `data-src`. `site_required` and REQ-XD-092 labels stay satisfied. The REQ-XF-116 amendment is carried by the plain-language ADR (expected ADR-0462) and its Appendix F line, never inside the frozen spec. (per C-10) *Basis:* F14 · *OL:* OL-10, OL-12 · *Source:* note 46 l.379 · *Alias of* REQ-LB-115 — **merged-with(REQ-LB-115)** (with REQ-LB-116/118) | `AC-3.1-9` · det · E — Labels leg + a new label-once leg (each label head exactly once visible); `test_phase34` goldens regenerated deliberately | R8.11 |
| REQ-LB-010 | The home page SHALL show readings for every published phase from existing site-data. Confounds sharing a task SHALL be grouped or carry their slot ref. Display numerals SHALL wrap. *Basis:* F15 · *OL:* OL-10 · *Source:* note 46 l.380 | `AC-3.1-10` · det · E — Home page test; budgets; CSS assertion | R8.8 |
| REQ-LB-011 | No generator call SHALL pass markup into an escaping parameter. A hygiene sub-leg SHALL fail on escaped tag markup (`&lt;(span\|b\|svg\|a\|code)\b`) in visible text. *Basis:* F16 · *OL:* OL-10 · *Source:* note 46 l.381 | `AC-3.1-11` · det · E — Mutation reinserting the 844f199d spend label fails hygiene | R8.8 |
| REQ-LB-012 | `/spend/` SHALL show per-round rows. Each row is either a committed value with provenance or a typed absent. Full per-round values arrive only through new inputs batched into the publication gate. *Basis:* F17 · *OL:* OL-10 · *Source:* note 46 l.382 · *Alias of* REQ-LB-232 — **merged-with(REQ-LB-232)** | `AC-3.1-12` · det · E — Provenance + drift; page test for typed absents | R8.17 |
| REQ-LB-013 | Every new chart SHALL be a pure function in `components.py`. It SHALL be registered in `derive.LAYOUT_FUNCS`, pinned by a committed golden SVG with a byte-compare test, wrapped in `figure()` with a provenance'd data table, and SHALL obey REQ-XF-103/104/108. *Basis:* F18 · *OL:* OL-02, OL-10 · *Source:* note 46 l.383 · *Alias of* REQ-LB-210 — **merged-with(REQ-LB-210)** | `AC-3.1-13` · det+agt · E — Golden test; a11y-static; code audit | R8.13 |
| REQ-LB-014 | Pages SHALL carry per-page `description`, `og:title`, `og:description`, absolute `og:image`/`og:url` from a declared site origin, `twitter:card`, canonical, and a generated `sitemap.xml`. The no-third-party leg SHALL accept exactly the declared own origin. *Basis:* F19 · *OL:* OL-10 · *Source:* note 46 l.384 · *Alias of* REQ-LB-243 — **merged-with(REQ-LB-243)** | `AC-3.1-14` · det · E — New meta leg; no-third-party mutation | R8.15 |
| REQ-LB-015 | Copy changes and new glossary/how-to-read pages SHALL preserve the checker-pinned strings enumerated in F20. *Basis:* F20 · *OL:* OL-10 · *Source:* note 46 l.385 | `AC-3.1-15` · det · E — Full check-site + unit batteries green | R8.15 |
| REQ-LB-016 | The public dataset SHALL carry a root `README.md` card derived from the committed card, with front matter `license: other`, `license_name`/`license_link` (MIT OR Apache-2.0 for HH-authored content, with a third-party carve-out) and `viewer: false`, uploaded direct to `main` through `hf-upload.sh` as a confirmed act under Q-L8. Record re-pins land in the records minted after the upload, batched with the publication gate. (per Q-L22; Q-L27; Q-L43) *Basis:* F21 · *OL:* OL-10, OL-19 · *Source:* note 46 l.386 · *Alias of* REQ-LB-332 — **merged-with(REQ-LB-332)** | `AC-3.1-16` · det · E — build leg: card file committed with the Q-L22 front matter; DS-1 act row drafted; **verify leg R8.22** · det · P — HF API `cardData` non-null after DS-1; confirmation record | R8.21 |
| REQ-LB-017 | Projection SHALL assign real units to `*_ppm` and µ$ members, so the provenance leg compares the D-2 display and raw-ppm annotations can be removed. *Basis:* F22, F4 · *OL:* OL-10, OL-12 · *Source:* note 46 l.387 | `AC-3.1-17` · det · E — Drift; provenance; unit-inference test over all projected keys | R8.8 |
| REQ-LB-018 | `ci.yml`'s `ci-mode: both` site step SHALL also run `check-site.sh --profile public` (+ `--head`), `check-publication.sh` and the `scripts/site/tests/` batteries. The stale `test_phase4c` gate leg SHALL be repaired first. *Basis:* F3, F9 · *OL:* OL-24 · *Source:* note 46 l.388 · *Alias of* REQ-LB-138 — **adopted** (REQ-LB-138 adds legs) | `AC-3.1-18` · det · E — `check-ci-gating.sh` OK; CI log | R8.8 |
| REQ-LB-019 | `check-site.sh` SHALL pin text spans: a `data-src` element without `class="num"` displays its site-data text byte-for-byte, or a registered presentation transform of it. The §8.8 statements SHALL be present verbatim on the public `/phase-4/`. Mutation tests SHALL assert the failing leg by name. *Basis:* F4, F5 · *OL:* OL-08, OL-12 · *Source:* note 46 l.389 · *Alias of* REQ-LB-122 — **adopted** (refined by REQ-LB-122; B1 owner lands first) | `AC-3.1-19` · det · E — New mutations fail `provenance` (not just `determinism`) | R8.8 |
| REQ-LB-020 | Any relocated or re-pinned publication input SHALL keep the relocation/pin validators green, and each change SHALL be recorded by a new record, never by an edit. This restates F8 as a spec obligation. *Basis:* F8 · *OL:* OL-24 · *Source:* note 46 l.390 | `AC-3.1-20` · det · E — `check-publication.sh`; `test_publication_relocations.py` | R8.8 |
| REQ-LB-021 | `origins.json` SHALL distinguish fetch origins (REQ-XF-132) from outbound reference links (REQ-XF-009). The hygiene leg and `_public_scan` SHALL allow declared reference links (e.g. the HF board, the dataset page) while still refusing undeclared dataset paths; `dataset_origins` stays empty, so the transcript viewer stays dormant. (per Q-L21) *Basis:* F23 · *OL:* OL-11 · *Source:* note 46 l.391 · *Alias of* REQ-LB-337 — **merged-with(REQ-LB-337)** | `AC-3.1-21` · det · E — Mutations: undeclared HF URL fails; declared reference link passes | R8.9 |
| REQ-LB-022 | Stale living strings SHALL be corrected: `check-publication.sh` OK message, `docs/results/publication/README.md` "holds no records", `origins.json` note. *Basis:* F3, F8, F23 · *OL:* OL-14, OL-24 · *Source:* note 46 l.392 | `AC-3.1-22` · det+agt · E — Text review; checks green | R8.8 |
| REQ-LB-023 | Site headline and plain-language copy SHALL avoid site-banned forms ("winner" incl. "winner's curse", "statistically tied", "same performance", bare "leader") and REQ-XD-224 no-worse claims ("same accuracy"), and SHALL use the Q-L9 test-outcome form instead of "tie(d)". The lexicon's existing qualified-"tied" rule stays unchanged (no lexicon amendment); any later change to the lexicon needs an ADR. (per Q-L9; C-33) *Basis:* F7 · *OL:* OL-12, OL-21, OL-23 · *Source:* note 46 l.393 | `AC-3.1-23` · det · E — Lexicon/conditional legs over the built site | R8.10 |
| REQ-LB-024 | A relative-change display (e.g. cost "40% lower") SHALL be the registered derivation D-9 `rel_change` with unit tests (REQ-LB-107). `EXPECTED_IDS` SHALL be extended, with the REQ-XF-118 closed-list amendment carried by the plain-language ADR (expected ADR-0462) and its Appendix F line. (per C-10; Q-L9) *Basis:* F6 · *OL:* OL-12 · *Source:* note 46 l.394 · *Alias of* REQ-LB-107 — **merged-with(REQ-LB-107)** | `AC-3.1-24` · det · E — `test_sitedata` registry/derivation legs | R8.10 |
| REQ-LB-025 | Redesigned pages SHALL stay within the F13 budgets (60 KB gz per page incl. CSS+JS; CSS ≤ 15 KB; JS ≤ 20 KB). They SHALL use no inline `style` attributes, no fonts, and no unhashed inline scripts. *Basis:* F25 · *OL:* OL-02, OL-05 · *Source:* note 46 l.395 | `AC-3.1-25` · det · E — Budgets, no-third-party, a11y-static legs | R8.15 |
| REQ-LB-026 | Internal-profile home channel states SHALL derive from the inputs and records, not constants (the "Not yet available · awaits the FP-S gate" literals at sitepages.py:239–250). *Basis:* F10 · *OL:* OL-10 · *Source:* note 46 l.396 | `AC-3.1-26` · det · E — Availability leg internal profile; page test | R8.8 |

<a id="s3-2"></a>
### 3.2 The plain-language presentation layer (B2; Q-L3)

**Source:** [note 47](design/47_plain-language-layer.md) (B2). Q-L3 ("Plain-language layer"): one generated plain sentence and percentages per result; the mandatory labels once, in one "Scope & caveats" disclosure; verbatim tokens kept in markup and data with glossary tooltips; checkers extended, not weakened. The layer is a projection + render + check triple that touches no packet (F1): a sentence registry `scripts/site/config/sentences.json` (`hh-site-sentences/1`, templates K1–K11 per result kind with typed-absence variants, F6), one new arithmetic derivation (D-9 `rel_change`) and four registered text transforms (D-10…D-13, F7), a closed no-promotion class lattice (F8), and the checker legs `sentences`, `labels-once`, `gloss` and `verbatim88` with mutations B2-M1…M12 (F9–F13). The two §8.8 statements stay byte-exact beside the plain headline (F12). Wording follows Q-L9 ("Test-outcome, strict"); there is no lexicon amendment and no REQ-XF-021 amendment. The disclosure defaults to collapsed, with the evidence class in its summary line, expanded in print (Q-L33). The glossary source is `scripts/glossary.json` (C-05, REQ-LH-022). The ADR is expected ADR-0462 (§7.4).

**Precision rule (note 47 F3, verbatim; binding under Q-L9).**

Implication for the spec: The plain layer adopts D-2 strictly, plus a **governing-interval rule**:
- A value is formatted at the D-2 decimals of its own interval.
- A value without an interval of its own that appears in a contrast sentence is formatted at the contrast interval's decimals. Coarsening is always compliant with REQ-XF-021.
- Otherwise, a no-interval value shows at most one decimal, and none when it is an exact whole percent at packet precision (REQ-XF-021's "nor more digits than the packet holds").
- The plain cap is one decimal.

Results:
- **P4-C:** "47% for the baseline and 46% for V1, a difference of −1 point (95% credible interval −7 to +6 points)".
- **P2:** "58% / 62% / 60%; +4 and +2 points".
- **Exploration estimate:** "+4.5 points" (no interval in a pinned input, one-decimal cap). It becomes "+5" if B4 pins the exploration record, which carries the bootstrap interval.

Integer-exact D-2 functions (note 47 F4) do half-away-from-zero rounding for percent of ppm, signed points (U+2212 minus, "+" for positive), en-dash ranges (or "lo to hi" across 0), p-values and USD from micro-USD (3 decimals below $1, 2 at or above); existing D-1/D-2 callers stay byte-identical. The exploration estimate renders "+4.5 points" until the exploration record is pinned at GATE-G43 (Q-L32), after which the registry renders it at its interval's decimals; the generated output governs.

**Findings index (note 47).**

| finding | claim (note heading) | status |
|---|---|---|
| F1 | The plain layer can be inserted without touching packets, as a projection plus render plus check triple | PARTIALLY VERIFIED |
| F2 | A1's and the brief's candidate wording "no difference detected" is itself site-banned; "tie" and "same accuracy" are not caught at all | VERIFIED |
| F3 | REQ-XF-021 (D-2) yields whole-percent display for every interval-governed launch number; A1's one-decimal forms conflict with it | VERIFIED |
| F4 | D-2's percent path uses binary-float formatting and D-1/D-2's dollar paths truncate, so plain numerals need integer-exact rounding | VERIFIED |
| F5 | Four packet facts force typed refusals inside sentences: the P2 interval level, the degenerate P2 Δ bound, unmetered zeros, and unavailable members that carry p = 1 |  |
| F6 | Generated-sentence grammar per result kind (templates, slots, branches, absent variants) | UNVERIFIED |
| F7 | Registered derivations: one new numeric id (D-9) and four registered text transforms (D-10…D-13) | UNVERIFIED |
| F8 | No-promotion: a class lattice that the sentence may not exceed | UNVERIFIED |
| F9 | Sentence verification: registry, `sentences` leg, plain lexicon, goldens and mutations | UNVERIFIED |
| F10 | Label de-duplication: display-time, packet-preserving, checkable (prototyped on the real `/phase-4/` set: 27 → 17 entries, suffix 7 → 1) | VERIFIED |
| F11 | The single "Scope & caveats" disclosure and the `labels-once` leg | UNVERIFIED |
| F12 | Coexistence with the verbatim-pinned §8.8 statements | PARTIALLY VERIFIED |
| F13 | Glossary tooltips under the strict CSP, with one source shared by the site and docs | UNVERIFIED |
| F14 | Several desirable slots have no pinned pointer today; the grammar refuses rather than imputes, and B4 decides the pins |  |
| F15 | The ADR, and the frozen requirements that need dated notes | VERIFIED |
| F16 | Worked example: P2 and P4-C blocks, before and after (text mock) | VERIFIED |

**Requirements (B2).**

| ID | Requirement (normative) | Acceptance · hook · layer | Owner unit |
|---|---|---|---|
| REQ-LB-101 | `scripts/site/config/sentences.json` (`hh-site-sentences/1`) SHALL be the single source of plain-sentence wording. Every plain sentence SHALL render from a registered template `id@version`. No other generator text may appear inside a plain region. *Basis:* F6, F9 · *OL:* OL-12 · *Source:* note 47 l.859 | `AC-3.2-1` · det · E — Registry schema test; leg 16 (a), (e); mutation M12 | R8.10 |
| REQ-LB-102 | Every result block (`section[data-result]`) SHALL carry exactly one generated headline sentence and at most three generated detail sentences. *Basis:* Q-L3; F9 · *OL:* OL-12, OL-05 · *Source:* note 47 l.860 | `AC-3.2-2` · det · E — Leg 16 (d) | R8.10 |
| REQ-LB-103 | Each slot SHALL resolve by JSON pointer to a named input or a publication record. It SHALL carry `data-src`/`data-sha` (derived slots also `data-inputs`). Template literal text SHALL carry no packet fact except phrases bound by `restates` to a registered label present in the page's disclosure. *Basis:* F1, F6 · *OL:* OL-12, OL-23 · *Source:* note 47 l.861 | `AC-3.2-3` · det · E — Leg 16 (b); registry lint | R8.10 |
| REQ-LB-104 | Plain numerals SHALL use the integer-exact D-2 functions (`pct`, `pts`, `rng`, `p`, `usd`) at strict REQ-XF-021 decimals under the governing-interval rule, capped at one decimal, with U+2212 minus, signed differences in "points", en-dash or "lo to hi" ranges, and "(s)" pluralization on rendered integers — e.g. "47% vs 46%, −1 point (95% credible interval −7 to +6)". (per Q-L9; C-08) *Basis:* F3, F4 · *OL:* OL-12, OL-23 · *Source:* note 47 l.862 · *Aliases:* REQ-LA-017 (adopted) | `AC-3.2-4` · det · E — `test_sitedata` derivation goldens (incl. the 1 250 ppm tie case); leg 16 (b) | R8.10 |
| REQ-LB-105 | Interval wording SHALL come from the kind→phrase map. The level SHALL appear only when a pointer supplies it; P2's θ intervals render as "finite-manifest interval" without a level, with no companion record. A degenerate or lo = hi interval SHALL never render as an interval. (per Q-L25) *Basis:* F5; REQ-LA-003 · *OL:* OL-09, OL-12 · *Source:* note 47 l.863 · *Aliases:* REQ-LA-003 (merged-with), REQ-LB-218 (adopted) | `AC-3.2-5` · det · E — Mutations M6, M7 | R8.10 |
| REQ-LB-106 | When a slot's absence predicate holds (typed object, brace token, `w4x_unmetered` basis, member status ≠ computed, degenerate interval), the slot SHALL render the state→phrase words plus the verbatim token, never a numeral. An unavailable family member's worst-case p SHALL never render as a p-value. *Basis:* F5; REQ-XF-122, REQ-LA-005 · *OL:* OL-09, OL-12 · *Source:* note 47 l.864 · *Aliases:* REQ-LA-005 (merged-with) | `AC-3.2-6` · det · E — Mutation M5; absent-variant goldens | R8.10 |
| REQ-LB-107 | D-9 `rel_change` SHALL be registered and unit-tested. It is the only new arithmetic derivation of the layer. The REQ-XF-118 amendment is carried by the plain-language ADR (expected ADR-0462) and its Appendix F line. (per C-10) *Basis:* F7; B1 REQ-LB-024 · *OL:* OL-12, OL-24 · *Source:* note 47 l.865 · *Aliases:* REQ-LB-024 (merged-with) | `AC-3.2-7` · det · E — `leg_registry` with the D-1…D-13 set; goldens | R8.10 |
| REQ-LB-108 | The text transforms D-10 `label_split`, D-11 `label_merge`, D-12 `sentence` and D-13 `token_head`/`gloss_key` SHALL be registered in `derive.py`, with `EXPECTED_IDS` = D-1…D-13. `hhsite/sentences.py` SHALL pass `audit_source`. *Basis:* F7 · *OL:* OL-12 · *Source:* note 47 l.866 | `AC-3.2-8` · det+agt · E — `test_sitedata` registry + code audit | R8.10 |
| REQ-LB-109 | `check-site.sh` SHALL add leg `sentences`. It reselects each branch, recomputes every slot from the packets (not site-data), reassembles the template and compares it byte-for-byte with the rendered text, failing with the template and slot named. *Basis:* F9 · *OL:* OL-12, OL-24 · *Source:* note 47 l.867 | `AC-3.2-9` · det · E — Mutations M1, M2 fail `sentences` by name | R8.10 |
| REQ-LB-110 | `claims-lexicon.json` SHALL gain `plain_banned` (equivalence, no-worse, ranking, replication and divergence forms, plus test words for the external kind) and `class_words`. They apply to plain sentences, home headlines, glossary shorts and every registry template at load. `check-position.sh` behaviour stays unchanged and the existing lists are not amended. The REQ-XF-134 amendment is carried by ADR-0462 and its Appendix F line. (per C-10; Q-L9) *Basis:* F2, F8 · *OL:* OL-12, OL-21, OL-23 · *Source:* note 47 l.868 · *Alias of* REQ-LC-240 — **adopted** (docs side only) | `AC-3.2-10` · det · E — Mutation M4; `test-check-position.sh` unchanged-green | R8.10 |
| REQ-LB-111 | No-promotion: every template clause SHALL declare a class in A×E×V×P (A0 < A1 < A2 < {A3 ∥ A4}). The checker SHALL fail any clause whose class exceeds the ceiling of its `class_src` token under the closed `class_rules`, any class word above the sentence's class, and any branch other than the one the packet selects. *Basis:* F8; brief §6 · *OL:* OL-12, OL-23 · *Source:* note 47 l.869 | `AC-3.2-11` · det · E — Mutation M3; lattice unit tests | R8.10 |
| REQ-LB-112 | Registry templates SHALL be linted at load: slot names resolve, the lexicon and `plain_banned` are clean, `restates` labels exist, and the class is consistent with its words. *Basis:* F8, F9 · *OL:* OL-12 · *Source:* note 47 l.870 | `AC-3.2-12` · det · E — Fixture with a bad template fails at load | R8.10 |
| REQ-LB-113 | `scripts/site/tests/test_sentences.py` SHALL pin the exact text of every template rendered from the committed packets, and of every absent variant from fixtures. It SHALL run in CI. *Basis:* F9, F16 · *OL:* OL-12, OL-24 · *Source:* note 47 l.871 | `AC-3.2-13` · det · E — Goldens; CI log | R8.10 |
| REQ-LB-114 | Site-data SHALL carry each sentence as a `plain` derived object (template id and sha, slots with src and fmt and text, class, text) under the drift leg. *Basis:* F1 · *OL:* OL-12 · *Source:* note 47 l.872 | `AC-3.2-14` · det · E — Drift leg; schema test | R8.10 |
| REQ-LB-115 | Each results page SHALL have exactly one `details.scope` "Scope & caveats" disclosure in the header, collapsed by default, with the evidence-class entry in its summary line and expanded in print. Entries SHALL carry `data-label-srcs`, `data-xform` and "applies to" tags, and optional registered captions. (per Q-L33) *Basis:* F11; Q-L3 · *OL:* OL-10, OL-12 · *Source:* note 47 l.873 · *Aliases:* REQ-LB-009 (merged-with) | `AC-3.2-15` · det · E — Leg 17 (5), (6) | R8.11 |
| REQ-LB-116 | De-duplication SHALL follow the F10 algorithm: split by the registered suffix set, exact byte de-dup, a clause-boundary containment merge processed by descending length, and a deterministic order. Word-boundary merging SHALL NOT be used. *Basis:* F10 · *OL:* OL-10, OL-12 · *Source:* note 47 l.874 | `AC-3.2-16` · det · E — D-11 unit tests incl. a negation fixture ("parity verified" vs "not parity verified") | R8.11 |
| REQ-LB-117 | The suffix set SHALL come from `claims-lexicon.json` `site_required.first_pass.label`. A test SHALL assert it equals `sitepages.FIRST_PASS_LABEL` and `hh-runner` `FP_CLAIM_LABEL` byte-for-byte. *Basis:* F10 · *OL:* OL-10 · *Source:* note 47 l.875 | `AC-3.2-17` · det · E — Unit test | R8.11 |
| REQ-LB-118 | `check-site.sh` SHALL add leg `labels-once`. It checks component presence for every recomputed label source, that each entry occurs exactly once outside `[data-region="record"]`, that no entry is a paraphrase, and that existing leg-7 presence still holds. *Basis:* F11 · *OL:* OL-10, OL-12 · *Source:* note 47 l.876 | `AC-3.2-18` · det · E — Mutations M9, M10 | R8.11 |
| REQ-LB-119 | De-duplication SHALL be display-time only. Packet and site-data label strings SHALL be unchanged, and full verbatim strings SHALL remain in each block's Full record. *Basis:* F10; brief §6 · *OL:* OL-24 · *Source:* note 47 l.877 | `AC-3.2-19` · det · E — Drift leg; provenance | R8.11 |
| REQ-LB-120 | Disposition stamps and verdict text SHALL never be placed inside the collapsed disclosure or the Full record only (REQ-XF-105). *Basis:* F11 · *OL:* OL-12 · *Source:* note 47 l.878 | `AC-3.2-20` · det · E — a11y-static plus a placement check | R8.11 |
| REQ-LB-121 | Every P4-C result block SHALL render, in order: the plain headline, then the two §8.8 statements byte-exact as `blockquote.verbatim` with `data-src`, then details, figures and the Full record. The completion block comes first; the executed 11-26 block follows as history. *Basis:* F12; REQ-XD-222 · *OL:* OL-08, OL-10, OL-12 · *Source:* note 47 l.879 | `AC-3.2-21` · det · E — `verbatim88` sub-check; leg 16 (f); mutation M8 | R8.11 |
| REQ-LB-122 | The provenance leg SHALL compare non-`num` `data-src` text byte-for-byte with site-data text, or with a `data-xform`-named registered transform of it. This refines B1 REQ-LB-019. *Basis:* F12, F7 · *OL:* OL-08, OL-12 · *Source:* note 47 l.880 · *Aliases:* REQ-LB-019 (adopted) | `AC-3.2-22` · det · E — Mutation M8 fails `provenance` by name | R8.11 |
| REQ-LB-123 | `scripts/glossary.json` (`hh-glossary/1`) SHALL be the single glossary source. It SHALL generate the site `/glossary/` page and the `<!-- glossary:begin/end -->` block of `docs/glossary.md`, with a drift check. *Basis:* F13 · *OL:* OL-12, OL-16 · *Source:* note 47 l.881 | `AC-3.2-23` · det · E — `build.py --check`; leg 18 drift sub-check | R8.11 |
| REQ-LB-124 | Typed tokens in plain regions SHALL render as an anchor to their glossary entry, with `title` = the entry's `short` and `aria-describedby` pointing to the page's term list. Tokens elsewhere SHALL carry `title`. No script SHALL be added. *Basis:* F13 · *OL:* OL-12 · *Source:* note 47 l.882 | `AC-3.2-24` · det · E — Leg 18; no-third-party and CSP unchanged | R8.11 |
| REQ-LB-125 | `check-site.sh` SHALL add leg `gloss`. It checks token coverage (exact or family entry), that `title` equals the glossary short, that `aria-describedby` targets exist, and that glossary shorts pass `plain_banned` and the reserved-spelling rule. *Basis:* F13 · *OL:* OL-12 · *Source:* note 47 l.883 | `AC-3.2-25` · det · E — Mutation M11 | R8.11 |
| REQ-LB-126 | The glossary entry set SHALL cover at least the F13 required list. Each `short` SHALL be ≤ 200 characters, with no "#n" and no bare `G<n>`/`S<n>`. *Basis:* F13; S11 · *OL:* OL-10, OL-16 · *Source:* note 47 l.884 | `AC-3.2-26` · det · E — Schema test | R8.11 |
| REQ-LB-127 | The plain-language ADR (expected ADR-0462; note 47 F15 outline) SHALL be accepted before the layer ships. It carries the amendment lines for REQ-XF-116, REQ-XF-118, REQ-XF-121, REQ-XF-134, REQ-XF-135 and REQ-XD-222; the REQ-XF-114 line rides the site-IA ADR (expected ADR-0461, R8.9). Each amendment is the ADR plus one manifest `## Spec amendments applied` line and an Appendix F entry, never text appended inside `docs/experiments-spec.md` (REQ-LH-024). REQ-XF-021 receives no amendment: strict precision applies. (per Q-L9; C-10) *Basis:* F15 · *OL:* OL-12, OL-24 · *Source:* note 47 l.885 · *Alias of* REQ-LH-024 — **adopted** (only the "frozen-spec notes appended" location clause) | `AC-3.2-27` · det · E — ADR-0462 Accepted with its approver of record; one manifest `## Spec amendments applied` line per listed requirement (Appendix F F-05…F-10); guard frozen-source leg green and `docs/experiments-spec.md` sha256 unchanged (per C-10; RV-04) | R8.10 |
| REQ-LB-128 | `test-check-site.sh` SHALL add mutations B2-M1…M12, each asserting its leg by name (`expect_leg`). Letters are assigned after (w). *Basis:* F9 · *OL:* OL-24 · *Source:* note 47 l.886 | `AC-3.2-28` · det · E — `bash scripts/ci/test-check-site.sh` | R8.11 |
| REQ-LB-129 | The home page's findings SHALL use the K1/K5 headlines and the `p4c.cost` detail from the registry, each linking to its result block. Home carries its own disclosure. *Basis:* F6; Q-L1 · *OL:* OL-05, OL-12 · *Source:* note 47 l.887 | `AC-3.2-29` · det · E — Leg 16 on home; links leg | R8.15 |
| REQ-LB-130 | The generated sentences SHALL be exportable from site-data for docs and launch text. C3/E2 surfaces quoting a result SHALL quote the generated sentence verbatim, checked by the claims-traceability audit. *Basis:* F3; REQ-LA-017, REQ-LA-001 · *OL:* OL-21, OL-23 · *Source:* note 47 l.888 | `AC-3.2-30` · det · E — E2 audit compares quotes to site-data | R8.10 |
| REQ-LB-131 | External-reference sentences (K8) SHALL carry A2's fixed label inline, release and date, and the version differences. They SHALL contain no test or verdict words and no HH–HF arithmetic. P4-C variants SHALL name the native-port distinction. *Basis:* F6; REQ-XC-014, REQ-LA-110/112/113 · *OL:* OL-04, OL-11 · *Source:* note 47 l.889 · *Aliases:* REQ-LA-012 (merged-with), REQ-LA-110 (adopted) | `AC-3.2-31` · det · E — Leg 7 HF rule; `plain_banned` external list | R8.10 |
| REQ-LB-132 | Gap-analysis sentences (K9) SHALL use causal verbs only for causes whose status is a diagnosed state from an executed pre-registered diagnostic. Other causes SHALL use candidate or consistent-with wording. *Basis:* F6 · *OL:* OL-11 · *Source:* note 47 l.890 | `AC-3.2-32` · det · E — Class-word fixture | R8.10 |
| REQ-LB-133 | Spend sentences (K7) SHALL draw every amount and total from the committed rollup record. The site SHALL perform no summation. *Basis:* F6; REQ-LA-010 · *OL:* OL-10 · *Source:* note 47 l.891 | `AC-3.2-33` · det+agt · E — Leg 16; code audit | R8.10 |
| REQ-LB-134 | Templates over records with no publication pin (R7.9 refold, exploration and levels records) SHALL NOT render until pinned. Clauses that need unpinned slots SHALL be omitted, never filled with literals. *Basis:* F14; REQ-LA-013 · *OL:* OL-24 · *Source:* note 47 l.892 · *Aliases:* REQ-LA-013 (merged-with) | `AC-3.2-34` · det · E — Leg 16 with an unpinned-input fixture | R8.10 |
| REQ-LB-135 | Branch predicates SHALL be a closed declarative language (`eq`, `ne`, `ge`, `lt`, `all`, `any`, `is_absent`, `startswith`, `count_eq`). No `eval` or code SHALL appear in the registry. *Basis:* F6 · *OL:* OL-12 · *Source:* note 47 l.893 | `AC-3.2-35` · det · E — Schema test | R8.10 |
| REQ-LB-136 | Plain sentences SHALL be real text in `<p>`, read in the order headline → verbatim → details → figures. They stay within the F13 budgets, and the disclosure expands in print. *Basis:* F11, F12; B1 REQ-LB-025 · *OL:* OL-05 · *Source:* note 47 l.894 | `AC-3.2-36` · det+agt · E — Budgets; a11y-static; B3 screenshot protocol | R8.14 |
| REQ-LB-137 | P2's Holm outcome SHALL be phrased with "separated neither/none of … (adjusted p = …)", never with "no difference", "tie(d)" or equivalence forms. The registered sentence is: "the pre-registered Holm test separated neither Pi nor Claude Code from mini-swe-agent (adjusted p = 1 for both); this does not show that they perform alike". (per Q-L9; C-07) *Basis:* F2; REQ-LA-004 · *OL:* OL-09, OL-23 · *Source:* note 47 l.895 · *Aliases:* REQ-LA-004 (adopted) | `AC-3.2-37` · det · E — Lexicon plus `plain_banned` over the built site | R8.10 |
| REQ-LB-138 | Legs 16–18 and `verbatim88` SHALL run in both profiles inside the `ci-mode: both` site step, with the public profile added to CI (B1 REQ-LB-018). *Basis:* F9; F3 of B1 · *OL:* OL-24 · *Source:* note 47 l.896 · *Aliases:* REQ-LB-018 (adopted) | `AC-3.2-38` · det · E — `check-ci-gating.sh` OK; CI log | R8.11 |

<a id="s3-3"></a>
### 3.3 Information architecture, visual design and the chart set (B3)

**Source:** [note 48](design/48_site-visual-design.md) (B3). **Page map** (note 48 F4, with C-01): the existing §9.2 URLs plus `/external/` (nav and headings "External reference"; h1 "External reference: the HF board on the same tasks"), `/how-to-read/`, `/glossary/` and `/404.html`; a dedicated `/phase-2/` overview. Primary nav: Findings · Experiments · External reference · Method · Spend · Data. One results-page template (F5): header disclosure, plain lead, figure bands, verbatim block, provenance footer. Home (F6): hero, three findings cards with mini-charts (card 1 carries HF markers with the fixed external label once pinned, Q-L35), the four-step strip, an experiments list, an external-reference teaser and the don't-claim list. "Every call receipted" and any "replicat*" form are banned on the site.

**Identity** (F17): keep "Instrument" — system font stacks (no self-hosted font, Q-L38), the existing palette and 6 px radius, a contrast-checked heat ramp, an outline register for external data, no per-harness colours. **OG image:** numberless wordmark + tagline (Q-L39). **Review** (F19): `scripts/site/review/shoot.py` screenshots every page at 390/768/1440 × light/dark × collapsed/expanded through an iframe harness (headless Chrome does not lay out below 500 CSS px, F2) with a DOM probe (A1–A12) and a rubric against the HF board; JSON + hashes + capture recipe, at most four PNGs (Q-L40); the operator's identity mock review is GATE-G41, separate from publication (Q-L34).

**Chart set** (one chart kit `hhsite/charts/`: row kernel, closed mark vocabulary, wide 720 / compact 340 renders, integer geometry in tenths of a pixel, provenance on every mark, goldens per render and per absence variant).

| chart | content (note 48) | renders from | owner |
|---|---|---|---|
| (a) | per-arm rate dot-and-whisker, HF markers in the outline register (F8) | P2 now (HH-only, REQ-LB-224); HF sub-rows after the `external` unit is pinned | R8.14, R8.17 |
| (b) | per-task heatmap: HH k = 5 pips beside HF's 3 attempts, lexicographic rows (F9) | outcome records (pinned at GATE-G43) | R8.17 |
| (c) | reliability dumbbell pass^k → pass@k; no HF k = 3 co-plot (F10) | P2 now | R8.14 |
| (d) | exploration → confirmation shrinkage; minimal mode now, all levels once pinned; callout "did not hold up on held-out tasks, as the design warned" (F11) | P4-C now; exploration/selection after GATE-G43 (Q-L32) | R8.14 |
| (e) | P4-C paired success / log-cost readout; P2 cost strip; frontier refuses with < 2 metered entries (F12) | P4-C, P2 now | R8.14 |
| (f) | spend cumulative step ledger on a log axis (Q-L36) (F13) | `hh-spend-summary/1` after GATE-G43 | R8.17 |
| (g) | pipeline: pre-register → quote → gate → window → seal → fold → review → publish, with instance rows (F14) | committed records | R8.17 |
| (h) | harness swap vs rerun noise; 0–50 % flip-share axis labelled a diagnostic (Q-L41) (F15) | P2 now | R8.14 |
| (i) | gap ledger: per-pair gap and ranked causes, "descriptive; not causal" (F15) | `hh-gap-analysis/1` after GATE-G43 | R8.17 |
| (j) | P3 parity ladder (F15) | P3 now | R8.14 |
| (k) | effort difference from two sources, one sign convention (F15) | after GATE-G43 | R8.17 |

Components whose inputs are not yet pinned land behind designed absent states with fixture goldens and flip on only through the batched publication gate (REQ-LB-249; note 48 F20 data gating matrix).

**Findings index (note 48).**

| finding | claim (note heading) | status |
|---|---|---|
| F1 | Visual audit: what the HF board does that HH must match, where HH can exceed it, and what the deployed HH site shows today | VERIFIED |
| F2 | Headless Chrome does not lay out below 500 CSS px; phone-width review needs an iframe harness, which also enables a scripted DOM probe | VERIFIED |
| F3 | Feasibility: the full chart set renders from committed packet values in stdlib Python with integer geometry, CSP-clean, byte-stable and far inside the budgets | VERIFIED |
| F4 | Page map and information architecture | UNVERIFIED |
| F5 | One results-page template: header disclosure, plain lead, figure bands, verbatim block, provenance footer | UNVERIFIED |
| F6 | Home page: hero copy, three findings cards with mini-charts, "how we work", CTAs | PARTIALLY VERIFIED |
| F7 | Shared chart grammar: one row-chart kernel, two fixed renders, integer geometry, computable label widths, typographic identity, an "outline register" for external data | PARTIALLY VERIFIED |
| F8 | Chart (a): per-arm rate dot-and-whisker with external HF markers (P2 and P4-C) | PARTIALLY VERIFIED |
| F9 | Chart (b): per-task heatmap — HH k = 5 pips beside HF's 3 scored attempts | PARTIALLY VERIFIED |
| F10 | Chart (c): reliability dumbbell, pass^k → pass@k | PARTIALLY VERIFIED |
| F11 | Chart (d): exploration → confirmation shrinkage | PARTIALLY VERIFIED |
| F12 | Chart (e): cost vs accuracy — a paired readout for two arms; the frontier only where ≥ 2 entries are metered | PARTIALLY VERIFIED |
| F13 | Chart (f): spend per round vs the ceiling — a cumulative step ledger on a log axis, rendered only from a committed rollup | UNVERIFIED |
| F14 | Chart (g): the pipeline diagram (pre-register → quote → gate → window → seal → fold → review → publish) | PARTIALLY VERIFIED |
| F15 | Additional high-value charts: (h) harness swap vs rerun noise, (i) gap ledger, (j) parity ladder, (k) effort difference from two sources | PARTIALLY VERIFIED |
| F16 | `/how-to-read/` and `/glossary/`: an annotated specimen and a family-indexed glossary | UNVERIFIED |
| F17 | Visual identity refresh: keep "Instrument", add a heat ramp and an outline register, enlarge the display scale, keep system fonts | PARTIALLY VERIFIED |
| F18 | Titles, descriptions, Open Graph, sitemap, robots, favicon and a text-bearing OG image | PARTIALLY VERIFIED |
| F19 | Screenshot review protocol and acceptance criteria, with a comparison rubric against the HF board | PARTIALLY VERIFIED |
| F20 | Data gating matrix: what renders from today's pins, and what waits on B4's batched publication inputs | VERIFIED |
| F21 | Conflicts and corrections surfaced for synthesis | VERIFIED |
| F22 | Implementation slicing for Opus-sized tickets | UNVERIFIED |

**Requirements (B3).**

| ID | Requirement (normative) | Acceptance · hook · layer | Owner unit |
|---|---|---|---|
| REQ-LB-201 | The site SHALL implement the note 48 F4 page map with `/external/` in place of the note's `/reference/`: existing §9.2 URLs plus `/external/`, `/how-to-read/`, `/glossary/` and `/404.html`; the new paths SHALL be recorded by the REQ-XF-114 amendment line carried by the site-IA ADR (expected ADR-0461). (per C-01; C-10; Q-L20) *Basis:* F4 · *OL:* OL-05, OL-10, OL-11, OL-16 · *Source:* note 48 l.676 | `AC-3.3-1` · det · E — `URL_MAP` test; links leg; Appendix F F-01 manifest line present (ADR-0461) (per RV-04) | R8.15 |
| REQ-LB-202 | The primary nav SHALL be Findings · Experiments · External reference · Method · Spend · Data; phase pages SHALL carry a phase strip with disposition stamps; the footer SHALL link How to read, Glossary, Limits, Changelog, About. No nav label SHALL contain "HF … board". *Basis:* F4; B1 F7 · *OL:* OL-05 · *Source:* note 48 l.677 | `AC-3.3-2` · det · E — page test; leg 7 | R8.15 |
| REQ-LB-203 | At ≤ 600 px the nav SHALL be a single horizontally scrollable labelled row; no JavaScript menu. *Basis:* F4 · *OL:* OL-05 · *Source:* note 48 l.678 | `AC-3.3-3` · det · E — probe A1 at 390; CSS assertion | R8.15 |
| REQ-LB-204 | `/phase-2/` SHALL be the phase-2 overview (K1 headline, chart (a), summary cards to `fp/` sub-pages, integrity panel, Holm table) and SHALL NOT duplicate `/phase-2/fp/`'s tables. *Basis:* F4; B1 REQ-LB-003 · *OL:* OL-09 · *Source:* note 48 l.679 · *Aliases:* REQ-LB-003 (adopted) | `AC-3.3-4` · det · E — page test; availability leg | R8.14 |
| REQ-LB-205 | Every results page SHALL follow the F5 order: header, Scope & caveats, page head with stamps, result blocks (headline → verbatim → details), one `h2` band per figure, history, calibration block; headings SHALL nest h1 → h2 → h3 without skips. *Basis:* F5; a11y-static · *OL:* OL-05, OL-12 · *Source:* note 48 l.680 | `AC-3.3-5` · det · E — template test; a11y-static | R8.15 |
| REQ-LB-206 | Page-head kicker dates and gates SHALL come from the publication record (data-src spans), never from packet-inherited metadata. *Basis:* F5; A1 REQ-LA-006 · *OL:* OL-10 · *Source:* note 48 l.681 | `AC-3.3-6` · det · E — provenance | R8.15 |
| REQ-LB-207 | The home page SHALL lead with the F6 hero, three findings cards (kicker, title, registered sentence, mini-chart, link + receipt), the four-step strip, an experiments list replacing "Channels"/"Readings", an external-reference teaser and the don't-claim list. Card 1's mini-chart SHALL carry the HF markers with the fixed external label once the `external` unit is published. (per Q-L35) *Basis:* F6; Q-L1 · *OL:* OL-05 (S6, S11) · *Source:* note 48 l.682 | `AC-3.3-7` · det · E — home page test; budgets | R8.15 |
| REQ-LB-208 | Hero, card titles, CTAs and strip copy SHALL live in one generator-copy table scanned by the lexicon, `plain_banned` and leg 7; "every call receipted" and any "replicat*" form SHALL NOT appear on the site. *Basis:* F6, F21 · *OL:* OL-21, OL-23 · *Source:* note 48 l.683 | `AC-3.3-8` · det · E — lexicon legs; mutation inserting each phrase fails | R8.15 |
| REQ-LB-209 | Any visible "HF … board/leaderboard" string (CTAs, titles, captions) SHALL be followed within 200 characters by A2's fixed external label or "different serving setup". *Basis:* F6; REQ-XC-014 · *OL:* OL-04, OL-11 · *Source:* note 48 l.684 | `AC-3.3-9` · det · E — leg 7 | R8.15 |
| REQ-LB-210 | Charts SHALL be built on one chart kit (`hhsite/charts/`): a row-chart kernel, the closed mark vocabulary of F7, a two-render wrapper, a label placer and the figure envelope; geometry functions SHALL be registered in `derive.LAYOUT_FUNCS`. *Basis:* F7; B1 REQ-LB-013 · *OL:* OL-02, OL-05 · *Source:* note 48 l.685 · *Aliases:* REQ-LB-013 (merged-with) | `AC-3.3-10` · det+agt · E — code audit; goldens | R8.13 |
| REQ-LB-211 | Every chart SHALL emit a wide (720-unit) and a compact (340-unit) render switched by one CSS media query at 600 px, except the heatmap, which scrolls in a labelled focusable region with a sticky task column. *Basis:* F7, F3 · *OL:* OL-05 · *Source:* note 48 l.686 | `AC-3.3-11` · det · E — goldens per render; probe A8 | R8.13 |
| REQ-LB-212 | Rendered chart text SHALL be ≥ 13 px glyph height at 768/1440 and ≥ 12 px at 390; wide renders SHALL NOT scale above 720 CSS px. *Basis:* F2, F7 · *OL:* OL-05 · *Source:* note 48 l.687 | `AC-3.3-12` · det · E — probe A7 | R8.13 |
| REQ-LB-213 | Chart geometry SHALL use integer arithmetic in tenths of a pixel (half-up) and `decimal.Decimal.log10` for log positions; no float formatting SHALL reach SVG output. *Basis:* F3, F7 · *OL:* OL-05, OL-24 · *Source:* note 48 l.688 | `AC-3.3-13` · det+agt · E — code audit; determinism leg; goldens | R8.13 |
| REQ-LB-214 | Width-critical chart labels SHALL be set in the mono stack and placed by a deterministic placer using a 0.6 em advance estimate, with collision fallback to a leader line or second row. *Basis:* F7 · *OL:* OL-05 · *Source:* note 48 l.689 | `AC-3.3-14` · det · E — placer unit tests with colliding fixtures | R8.13 |
| REQ-LB-215 | Harnesses and arms SHALL be identified by monogram + name in every chart; no series token SHALL be used in the launch chart set; P4-C arms and exploration levels SHALL have registered monograms (`HB`, `V1`; `V1`…`V7`). *Basis:* F7, F17; REQ-XF-103/104 · *OL:* OL-05 · *Source:* note 48 l.690 | `AC-3.3-15` · det · E — logos leg; token scan | R8.13 |
| REQ-LB-216 | Chart styling SHALL use CSS classes only (no inline `style`, no `<style>` in SVG, no `var()` presentation attributes in new components). *Basis:* F3, F7; CSP · *OL:* OL-05 · *Source:* note 48 l.691 | `AC-3.3-16` · det · E — no-third-party/CSP; grep test | R8.13 |
| REQ-LB-217 | External (HF) data SHALL be drawn only in the outline register (hollow diamond, dashed whisker, own sub-row labelled "(external)") with A2's fixed label in the legend; no connector, shading or difference numeral SHALL link an HH mark to an HF mark. *Basis:* F7, F8; REQ-LA-110/113 · *OL:* OL-04, OL-11 · *Source:* note 48 l.692 | `AC-3.3-17` · det · E — new external-styling sub-check; mutation adding a connector fails | R8.17 |
| REQ-LB-218 | A value whose absence predicate holds SHALL render as the absent glyph plus verbatim token in place of its mark; a missing interval SHALL print "no interval of its own", never a zero-width interval or a zero. *Basis:* F7; B2 REQ-LB-106 · *OL:* OL-09, OL-12 · *Source:* note 48 l.693 · *Alias of* REQ-LB-105 — **adopted** (chart form) | `AC-3.3-18` · det · E — absent-variant goldens; mutation (Pi $0 mark) fails | R8.13 |
| REQ-LB-219 | Every chart value label SHALL be `text.num` with `data-src`/`data-sha`; every mark SHALL carry `data-src`; the figure's data table SHALL repeat every value with provenance. *Basis:* F7; REQ-XF-121 · *OL:* OL-12 · *Source:* note 48 l.694 | `AC-3.3-19` · det · E — provenance leg over SVG | R8.13 |
| REQ-LB-220 | Each chart SHALL have `role="img"`, `<title>` = figure title and `<desc>` = a generated value sentence matching the data table order; decorative icons SHALL be `aria-hidden="true"`. *Basis:* F7, F2 · *OL:* OL-05 · *Source:* note 48 l.695 | `AC-3.3-20` · det · E — a11y-static; probe A6 | R8.13 |
| REQ-LB-221 | Chart numerals SHALL use the same integer-exact D-2 functions and governing-interval rule as the plain sentences on the page. *Basis:* F7; B2 REQ-LB-104 · *OL:* OL-12 · *Source:* note 48 l.696 | `AC-3.3-21` · det · E — test comparing chart labels with sentence slots | R8.13 |
| REQ-LB-222 | Each component SHALL have committed goldens per render for the committed packets and one fixture per absence variant, byte-compared in CI; regeneration only via an explicit `--update-goldens` with a reviewed diff. *Basis:* F7 · *OL:* OL-24 · *Source:* note 48 l.697 | `AC-3.3-22` · det · E — golden tests in the CI battery | R8.13 |
| REQ-LB-223 | Chart (a) SHALL follow F8: admission-order rows, HH outline/solid intervals with needles on fixed 0–100 %, HF sub-rows (high effort for P2; high/low beside `HB`/`V1` for P4-C) with the task-bootstrap interval; HF's Wilson interval only in the table, labelled HF's rule. *Basis:* F8; A2 OQ-A2-4 · *OL:* OL-04, OL-09 · *Source:* note 48 l.698 · *Aliases:* REQ-LA-106 (adopted) | `AC-3.3-23` · det · E — goldens; provenance | R8.14 |
| REQ-LB-224 | Chart (a) SHALL render HH-only with a legend absence line until the external record is pinned. *Basis:* F8, F20 · *OL:* OL-11 · *Source:* note 48 l.699 | `AC-3.3-24` · det · E — golden `dw-p2-hh-only` | R8.14 |
| REQ-LB-225 | Chart (b) SHALL follow F9: lexicographic task rows, k = 5 pips in replicate order with a redundant heat tint, HF's 3 diamonds plus infra-excluded counts in a separated external group, links to trial pages where they exist. *Basis:* F9; REQ-XF-131; A1 REQ-LA-002 · *OL:* OL-04, OL-09 · *Source:* note 48 l.700 · *Alias of* REQ-LB-303 — **merged-with(REQ-LB-303)** | `AC-3.3-25` · det · E — goldens; order-equality test; canary | R8.17 |
| REQ-LB-226 | Task rows SHALL NOT be sorted by outcome. *Basis:* F9 · *OL:* OL-05 · *Source:* note 48 l.701 | `AC-3.3-26` · det · E — page test | R8.17 |
| REQ-LB-227 | Chart (c) SHALL be a dumbbell from pass^k (filled) to pass@k (ring) with a θ needle on 0–100 %; HF's k = 3 values SHALL NOT be co-plotted; P4-C SHALL show the "not computed by the packet" refusal. *Basis:* F10; REQ-XF-108/112 · *OL:* OL-05 · *Source:* note 48 l.702 | `AC-3.3-27` · det · E — goldens | R8.14 |
| REQ-LB-228 | Chart (d) SHALL follow F11: symmetric Δ axis, exploration group (minimal mode now; all levels in id order once pinned, selected level boxed), confirmation group, history bound mark, one reading arrow with the callout "did not hold up on held-out tasks, as the design warned". *Basis:* F11 · *OL:* OL-05, OL-21 · *Source:* note 48 l.703 | `AC-3.3-28` · det · E — goldens both modes | R8.14 |
| REQ-LB-229 | The optimism range SHALL be shown as its verbatim label text unless a committed structured field supplies numeric bounds; prose SHALL NOT be parsed into geometry. No optimism-band companion record is created; the caption text carries it. (per Q-L37) *Basis:* F11 · *OL:* OL-12 · *Source:* note 48 l.704 | `AC-3.3-29` · det+agt · E — code audit; test with the label-only fixture | R8.14 |
| REQ-LB-230 | Chart (e) for P4-C SHALL be the paired success / log-cost readout of F12 with the Δ and "descriptive" captions; P2 SHALL show a cost strip with unmetered arms as typed absences; the frontier SHALL refuse with fewer than two metered entries. *Basis:* F12; REQ-XF-108/112; REQ-XD-224 · *OL:* OL-05 (S9) · *Source:* note 48 l.705 | `AC-3.3-30` · det · E — goldens; mutation plotting Pi at $0 fails | R8.14 |
| REQ-LB-231 | HF cost figures SHALL NOT be plotted on HH cost axes (different price basis). *Basis:* F12 · *OL:* OL-04 · *Source:* note 48 l.706 | `AC-3.3-31` · det · E — external-styling sub-check | R8.17 |
| REQ-LB-232 | Chart (f) SHALL be a cumulative step line on a log USD axis with range bands and envelope rules, rendered only from the committed spend rollup's cumulative fields (no bar-form waterfall and no REQ-XF-108 amendment); with no rollup the page SHALL show K7 absent sentences and partial per-arm cost. (per Q-L36) *Basis:* F13; A1 REQ-LA-010; B2 REQ-LB-133 · *OL:* OL-10 (S8) · *Source:* note 48 l.707 · *Aliases:* REQ-LB-012 (merged-with) | `AC-3.3-32` · det+agt · E — goldens from a rollup fixture; code audit (no summation) | R8.17 |
| REQ-LB-233 | Chart (g) SHALL be an HTML ordered list of the eight stations with gated stations marked, plus an instance table of phase × station → committed record, inside a figure envelope; a station without a record SHALL show a typed token. *Basis:* F14 · *OL:* OL-02, OL-10 (S3), OL-16 · *Source:* note 48 l.708 | `AC-3.3-33` · det · E — golden fragment; provenance; links | R8.17 |
| REQ-LB-234 | Chart (h) SHALL draw each arm's rerun-flip interval as a floor band with swap-flip intervals over it and the verbatim flip label in the caption, on a 0–50 % flip-share axis labelled a diagnostic; harness excess SHALL be text only and SHALL NOT be described as a difference or separation. (per Q-L41) *Basis:* F15; REQ-XF-112 · *OL:* OL-05 · *Source:* note 48 l.709 | `AC-3.3-34` · det · E — goldens; class words | R8.14 |
| REQ-LB-235 | Chart (i) SHALL render the gap per pair (descriptive interval) and ranked causes with measured shares (needles), evidence-class chips and settling experiments, only from `hh-gap-analysis/1`, with "descriptive; not causal" on every share. *Basis:* F15; A3 F10/F11; B2 REQ-LB-132 · *OL:* OL-04, OL-11 · *Source:* note 48 l.710 | `AC-3.3-35` · det · E — goldens from a gap fixture; class words | R8.17 |
| REQ-LB-236 | Chart (j) SHALL render the P3 parity ladder (L1 pass, not parity evidence → L2 unavailable with scored/planned counts). *Basis:* F15; A1 REQ-LA-015 · *OL:* OL-03 · *Source:* note 48 l.711 | `AC-3.3-36` · det · E — golden; record_banned lexicon | R8.14 |
| REQ-LB-237 | Chart (k) SHALL present HF and HH effort differences with one sign convention taken from the records (low − high recommended); the site SHALL NOT negate a packet value. *Basis:* F15; A2 F9 · *OL:* OL-04 · *Source:* note 48 l.712 | `AC-3.3-37` · det+agt · E — code audit; golden | R8.17 |
| REQ-LB-238 | `/how-to-read/` SHALL contain the F16 annotated specimen (fixture-labelled), the typed-absence table, the reading guide and the stamps legend; `/glossary/` SHALL render family-indexed entries with `#g-<id>` anchors from `glossary.json`. *Basis:* F16; B2 REQ-LB-123/124 · *OL:* OL-10 (S11), OL-16 · *Source:* note 48 l.713 | `AC-3.3-38` · det · E — page tests; gloss leg | R8.15 |
| REQ-LB-239 | `tokens.css` SHALL add `--heat-0…5` pre-blended hex values in both themes (≤ 16 % ink over panel) and `test_tokens.py` SHALL assert `--ink-3` ≥ 3:1 and `--ink` ≥ 4.5:1 on every heat step. *Basis:* F17; REQ-XF-102 · *OL:* OL-05 · *Source:* note 48 l.714 | `AC-3.3-39` · det · E — test_tokens | R8.13 |
| REQ-LB-240 | The identity SHALL keep system font stacks (no self-hosted font for launch), the 6 px card radius and the existing palette; add `display-0` and the 20/40 px spacing steps; no categorical palette or new hue SHALL be introduced. (per Q-L38) *Basis:* F17; REQ-XF-101/106 · *OL:* OL-02 · *Source:* note 48 l.715 | `AC-3.3-40` · det+agt · D — CSS review; no-third-party | R8.13 |
| REQ-LB-241 | Breakpoints SHALL be 600 (chart render, nav row), 768 (vertical strips/pipeline), 1024 (findings grid), 1080 (12-column grid), with reflow at 320 px; motion SHALL stay at the existing 120 ms transitions and none under reduced motion. *Basis:* F17; REQ-XF-137 · *OL:* OL-05 · *Source:* note 48 l.716 | `AC-3.3-41` · det · E — probe at 390/768/1440; a11y-static | R8.13 |
| REQ-LB-242 | The refreshed identity SHALL pass the operator's REQ-XF-101 mock-review gate on the specimen page and review shots before publication. That gate is GATE-G41, one review after the component work, separate from the publication gate. (per Q-L34) *Basis:* F17, F19 · *OL:* OL-02, OL-24 · *Source:* note 48 l.717 | `AC-3.3-42` · agt · D — gate readout | GATE-G41 |
| REQ-LB-243 | Every page SHALL carry the F18 head set (unique title and description, canonical, absolute `og:url`/`og:image` with size and alt, `twitter:card=summary_large_image`, two `theme-color` metas) from `origins.json` `site_origin`; meta fields SHALL contain no result numerals. *Basis:* F18; B1 REQ-LB-014 · *OL:* OL-10 (S10) · *Source:* note 48 l.718 · *Aliases:* REQ-LB-014 (merged-with) | `AC-3.3-43` · det · E — new `meta` leg; mutation with a relative og:image fails | R8.15 |
| REQ-LB-244 | The build SHALL generate `sitemap.xml` (indexable pages only; `lastmod` only from publication records), `robots.txt` with the sitemap line and trial disallows, `404.html`, and a 180 px `apple-touch-icon.png`. *Basis:* F18 · *OL:* OL-10 · *Source:* note 48 l.719 | `AC-3.3-44` · det · E — meta leg; determinism | R8.15 |
| REQ-LB-245 | `og.png` SHALL be rendered by `raster.py` with a hand-authored bitmap font as a numberless wordmark + tagline (and URL; no result numerals), byte-stable over two builds. (per Q-L39) *Basis:* F18; REQ-XF-107 · *OL:* OL-10, OL-19 · *Source:* note 48 l.720 | `AC-3.3-45` · det · E — determinism leg on PNG bytes | R8.15 |
| REQ-LB-246 | A review tool (`scripts/site/review/shoot.py`) SHALL screenshot every page at 390, 768 and 1440 px × light/dark × collapsed/expanded through an iframe harness (never `--window-size` below 500 px) and run the DOM probe; it reports `skipped(chrome_absent)` when no browser exists. It is stdlib-only Python driving an operator-installed Chrome, runs outside CI and the site build, and is not a repository dependency (RI-07). (per RV-22) *Basis:* F2, F19 · *OL:* OL-22 · *Source:* note 48 l.721 | `AC-3.3-46` · det · E — tool self-test on a fixture page | R8.18 |
| REQ-LB-247 | The review SHALL pass criteria A1–A12 on every shot and the HF rubric (every dimension ≥ HF baseline; = 2 on phone layout, typed absences, receipts, weight, accessibility), recorded in `docs/build/reports/site-review/<date>-review.json` with shot hashes and the capture recipe; at most four PNGs are committed. (per Q-L40) *Basis:* F19 · *OL:* OL-22, OL-05 · *Source:* note 48 l.722 | `AC-3.3-47` · det+agt · D — review record present and green | R8.18 |
| REQ-LB-248 | `site.js` SHALL open every `<details>` when the URL hash is `#open=all` (review and reader convenience), without new inline script. *Basis:* F19 · *OL:* OL-22 · *Source:* note 48 l.723 | `AC-3.3-48` · det · E — probe A11; CSP unchanged | R8.15 |
| REQ-LB-249 | Components whose inputs are not yet pinned SHALL land behind designed absent states with fixture goldens, and SHALL flip on only through the batched publication gate. *Basis:* F20; B1 F8 · *OL:* OL-24 · *Source:* note 48 l.724 | `AC-3.3-49` · det · E — goldens; availability leg | R8.17 |
| REQ-LB-250 | The HF external sub-check SHALL fail any element sourced from an `hh-external-reference/1` path that lacks the `ext-` class or sits outside a row labelled "(external)". *Basis:* F8; REQ-XC-014 · *OL:* OL-04 · *Source:* note 48 l.725 | `AC-3.3-50` · det · E — mutation test | R8.17 |
| REQ-LB-251 | No chart SHALL show A1 F19's cross-window HH-native vs original comparison or any unpinned record's values. *Basis:* F9; A1 REQ-LA-013 · *OL:* OL-23 · *Source:* note 48 l.726 | `AC-3.3-51` · det · E — claims-traceability check | R8.17 |

<a id="s3-4"></a>
### 3.4 Site data layer, publication batches and dataset acts (B4)

**Source:** [note 49](design/49_site-data-publication.md) (B4). Any `inputs.json` change refuses every build, internal included, until a matching head record lands in the same commit (F1); so producer records land early as build records and the input set changes only in two landing commits after their gates (REQ-LH-008, RI-03). **Units:** two new publication units `external` and `spend` (Q-L20), with token gate matching (REQ-LB-313) landing before any `GATE-G4x` id enters `PHASE_GATES` (REQ-LH-034). **Codec home:** every Python-produced schema (`hh-external-reference/1`, `hh-gap-extract/1`, `hh-gap-analysis/1`, `hh-spend-summary/1`, `hh-dataset-scan/1`) has one codec in `scripts/site/hhsite/records.py` (created by R8.2); Rust-produced schemas keep theirs in `hh-runner` (CC1). **Fixtures:** `p2-pilot`, `p2-quote`, `p2-index` leave the phase-2 input set at GATE-G43 (Q-L19); the files stay for tests. **Outbound links:** `reference_links` declared, `dataset_origins` empty (Q-L21). **Record defects** are repaired forward (F16): the 120-hex malformed pin in 8 fields of 5 records (F3, C-22) by superseding records plus one dated correction note `docs/build/reports/<D>-launch-record-corrections.md` listing RC-1…RC-12 (R8.2).

**Batches.** Batch 1 (GATE-G43, alias LP1) authorizes exactly five records — phase-2, phase-3 (correction-only), phase-4, `external`, `spend` — after all $0 work, all rendering work and GATE-G41; batch 2 (GATE-G47, alias LP2) only `external` and `spend`, and only if GAP-DX1 runs (after the freeze). **Dataset acts** (Q-L8, per-act confirmation): DS-0 full scan at `65d470e5` incl. 42/42 OCI images (Q-L28) with the REQ-XH-105 role census → GATE-G42 (the REQ-XH-105 ruling, Q-L16; DS-1 confirmation) → DS-1 card upload as `README.md` direct to `main` via `hf-upload.sh` (Q-L22, Q-L27) → DS-0b delta scan → the five drafts pin the new revision R1 (Q-L43). Under a GATE-G42 "removal" ruling, DS-3 (the deletion of the ruled members, a conditional act row of the GATE-G42 readout) runs in R8.22 before DS-0b, so batch 1 never pins a revision holding members ruled for removal (RV-08; per Q-L68). DS-2 (the DX1 archive upload) is an act row of GATE-G46 (C-19). **Deploy verification:** after each merge that deploys, `scripts/site/verify-deploy.py` commits an `hh-site-deploy-verify/1` record (VD-1 after LP1's merge, VD-2 after LP2's).

```mermaid
flowchart LR
  accTitle: Publication batches and dataset acts
  accDescr: Producer records land as build records; the dataset scan and card upload precede the five batch-1 drafts; GATE-G43 authorizes batch 1 and R8.23 lands it; after the merge the deploy is verified; GAP-DX1's batch 2 follows the launch freeze.
  P1["R8.2 / R8.16: corrections note, spend rollup, HF reference, gap records (build records, not inputs)"] --> D0
  D0["R8.21: DS-0 scan at 65d470e5 (42/42 OCI), card v2"] --> G42{"GATE-G42 dataset acts: REQ-XH-105 ruling + DS-1"}
  G42 --> D1["R8.22: DS-1 upload, DS-0b delta scan, five draft records pin R1"]
  RND["R8.8–R8.18 renderer work + GATE-G41 mock review"] --> D1
  D1 --> G43{"GATE-G43 (LP1): phase-2, phase-3 correction-only, phase-4, external, spend"}
  G43 --> C1["R8.23 commit C: inputs.json +13 / −3, site-data, records"]
  C1 --> H22["HUMAN-H22 merge → Pages deploy"] --> V1["R8.27 VD-1 deploy verify"]
  V1 --> G45{"GATE-G45 LAUNCH → 7-day freeze"}
  G45 --> X["R8.35 prereg + quote → GATE-G46 spend (+DS-2) → R8.36 window → HUMAN-H27"]
  X --> R37["R8.37: results record, gap-analysis v2, spend-summary v2, two drafts"]
  R37 --> G47{"GATE-G47 (LP2): external, spend"} --> C2["R8.38 commit C"] --> H28["HUMAN-H28 merge → VD-2"]
```

Between batches each surface renders its listed typed absence through the existing absent block; no unpublished value appears (REQ-LB-322).

**Findings index (note 49).**

| finding | claim (note heading) | status |
|---|---|---|
| F1 | An input-set change refuses every build, internal included, until a matching head record lands in the same commit | VERIFIED |
| F2 | The publication validator cannot name a non-phase unit, matches gates by substring, and never validates `scan_refs`, `supersession` or sidecars | VERIFIED |
| F3 | The malformed pin is 120 hex characters (64 correct + 56 extra), in 8 fields of 5 records, three of them current heads; its origin is the R6.57 run note | VERIFIED |
| F4 | No public publication record's dataset scan refs attest a scan of the dataset revision it pins | VERIFIED |
| F5 | `PHASE_SPEND.jsonl` fails its own validator and has no correction row type | VERIFIED |
| F6 | Publication sidecars: all present ones match, but in three formats; four records have none and one sidecar is misnamed | VERIFIED |
| F7 | `manifest.json` carries stale hard-coded publication literals | VERIFIED |
| F8 | The whole deployed tree equals a local public build, and a stdlib verifier reproduces that check in seconds | VERIFIED |
| F9 | HF dataset state is unchanged since B1; HF's card and CLI documentation fix the upload mechanics, with version caveats | VERIFIED |
| F10 | The existing upload kit already gives a confirmed card upload its prescan, receipt and read-back; one historical receipt carries a home-directory path | VERIFIED |
| F11 | The X-07 seal blocks `comparative-quote/1` as a site input; the GAP-DX1 results record should join the seal | VERIFIED |
| F12 | The HF reference can be re-derived offline from committed per-task counts, but its ingest step is reproducible only while HF serves the pinned bytes | PARTIALLY VERIFIED |
| F13 | The input and schema register: every new, changed and retired site input | UNVERIFIED |
| F14 | Two new publication units, `external` and `spend`, with launch gates and strict validation scoped to heads and launch-gated records | UNVERIFIED |
| F15 | Two publication gates in order: batch 1 after the $0 work, batch 2 only if the diagnostic runs | UNVERIFIED |
| F16 | Record defects are repaired forward: superseding records plus one dated correction note; nothing historical is edited | UNVERIFIED |
| F17 | HF dataset acts: scan first, card as `README.md` through the existing kit, re-pin only through publication records, each act confirmed per id | UNVERIFIED |
| F18 | Deploy sequencing: the operator's merge deploys; an agent verifies the deployed tree against a local build at the merge commit | UNVERIFIED |
| F19 | The site-data interface the B2 sentences and B3 charts consume | UNVERIFIED |
| F20 | Slicing for headless Opus 1M tickets | UNVERIFIED |

**Requirements (B4).**

| ID | Requirement (normative) | Acceptance · hook · layer | Owner unit |
|---|---|---|---|
| REQ-LB-301 | `inputs.json` SHALL name exactly the inputs of F13's register for each batch (id, path, schema, unit), never by glob. The 13 + n batch-1 inputs (n = the Q-L32 P4-C window records of REQ-LB-304) SHALL be added only in the GATE-G43 (LP1) commit. (per Q-L32; RV-07) *Basis:* F1, F13 · *OL:* OL-05, OL-24 · *Source:* note 49 l.443 | `AC-3.4-1` · det · E — `test_sitedata` inputs leg; `check-publication.sh` pin equality | R8.23 |
| REQ-LB-302 | `p2-pilot`, `p2-quote` and `p2-index` SHALL be removed from `inputs.json` in the gate commit, together with their `FILES` entries and the stale `pilot.json`, `quote.json` and `trials-fp.json` site-data files. Their pages SHALL render the `URL_MAP` absent tuple in both profiles. The fixture files SHALL remain for the test batteries. *Basis:* F1, F13; B1 F10 · *OL:* OL-09 · *Source:* note 49 l.444 | `AC-3.4-2` · det · E — `build.py --check` with no stale files; page test for the three paths in both profiles | R8.23 |
| REQ-LB-303 | The P2 per-task grid SHALL project from `p2-w4-outcomes` and `p2-w4x-outcomes` keyed by task id. A test SHALL assert equality with `p2-fp` `seed_material` under lexicographic task order. *Basis:* F13, F19; A1 REQ-LA-002 · *OL:* OL-09 · *Source:* note 49 l.445 · *Aliases:* REQ-LA-002 (merged-with), REQ-LB-225 (merged-with) | `AC-3.4-3` · det · E — `test_phase2` per-task leg failing on a permuted fixture | R8.17 |
| REQ-LB-304 | Phase-4 SHALL add `p4c-prereg`, `p4-levels-gen3`, `p4x-selection`, `p4x-exploration`, `p4-activation-refold` and `p4c-completion-auth`, all pinned at GATE-G43 (LP1). The P4-C window record(s) that Q-L32 pins (note 48's chart-(b) input row names "P4-C r5c window") SHALL be added to the F13 register by R8.17 with id, path, schema, codec home and unit before R8.22 drafts the records; the W4/W4x outcome records are the phase-2 inputs of REQ-LB-303. (per Q-L24; Q-L32; RV-07) The completion's date and ticket SHALL render from the publication and authorization records, never from the completion packet's inherited fields. (per Q-L24; Q-L32) *Basis:* F13, F16 RC-3; A1 REQ-LA-006/009/013 · *OL:* OL-10 · *Source:* note 49 l.446 | `AC-3.4-4` · det · E — `test_phase4c` metadata leg; provenance leg resolving to the authorization record | R8.17 |
| REQ-LB-305 | Python-produced record schemas (`hh-external-reference/1`, `hh-gap-extract/1`, `hh-gap-analysis/1`, `hh-spend-summary/1`, `hh-dataset-scan/1`) SHALL have one codec in `scripts/site/hhsite/records.py`. `packets.Input` SHALL call it at load and refuse a malformed record (exit 2). Rust-produced schemas SHALL keep their codec in `hh-runner` with a check script. The site SHALL NOT re-implement a Rust codec. *Basis:* F13; CC1/CC10 · *OL:* OL-24 · *Source:* note 49 l.447 | `AC-3.4-5` · det · E — Unit tests per schema (good/bad fixtures); a malformed record refuses `build.py` | R8.2 |
| REQ-LB-306 | Each Python producer SHALL be stdlib-only and deterministic. It SHALL write `hhsite.values.canonical` bytes plus a `<sha>  <repo-path>` sidecar, and record its own path and sha256. It SHALL write no home-directory path. Each input it reads SHALL carry its recompute class. *Basis:* F13; A2 REQ-LA-103; A3 REQ-LA-202/215 · *OL:* OL-24 · *Source:* note 49 l.448 | `AC-3.4-6` · det · E — Recompute byte-equality test; hygiene regex test over the record | R8.16 |
| REQ-LB-307 | `hh-external-reference/1` SHALL support two checks. `--check-offline` (CI) recomputes every aggregate from the committed per-task counts and seeds, byte for byte. `--check-online` (agent act) re-fetches the pinned files and re-verifies hashes and counts. Once HF no longer serves the pinned bytes, `--check-online` SHALL report `unavailable{pinned_bytes_not_served}`, never pass. *Basis:* F12; A2 F1, REQ-LA-102/103 · *OL:* OL-11 · *Source:* note 49 l.449 | `AC-3.4-7` · det · E — Offline test in CI; online run recorded; tamper fixture refuses | R8.16 |
| REQ-LB-308 | `hh-gap-dx-results/1` SHALL be added to `FIXTURE_GATED_SCHEMAS` and admitted only with `frozen: true` and `freeze.state == "frozen"`, after HUMAN-H27 (the GAP-DX1 integrity review). (per C-18) *Basis:* F11; REQ-XH-121 analogue; A3 REQ-LA-229 · *OL:* OL-11 · *Source:* note 49 l.450 · *Aliases:* REQ-LA-229 (adopted) | `AC-3.4-8` · det · E — Seal test: an unfrozen results record refuses at load | R8.35 |
| REQ-LB-309 | The GAP-DX1 quote SHALL NOT be a site input. The pre-registration and authorization records SHALL pin it by sha256. *Basis:* F11 · *OL:* OL-11 · *Source:* note 49 l.451 | `AC-3.4-9` · det+agt · E — `inputs.json` review; prereg schema test requires the quote pin | R8.35 |
| REQ-LB-310 | `hh-spend-summary/1` SHALL carry per-round lines (component, amount or typed absence, basis, envelope, sources with pointer or quoted locator, precomputed `cumulative_micros`), per-round and program totals (range where the basis differs) and dispositions of the `PHASE_SPEND` anomalies. The site SHALL perform no summation. *Basis:* F5, F13; A1 REQ-LA-010; B2 REQ-LB-133 · *OL:* OL-10 (S8) · *Source:* note 49 l.452 · *Aliases:* REQ-LA-010 (merged-with) | `AC-3.4-10` · det+agt · E — Recompute test; quoted-locator verification; code audit (no sum on the spend page) | R8.2 |
| REQ-LB-311 | The publication validator SHALL accept the units `external` and `spend` (filename, `PHASES`, `PHASE_GATES`, pages prefix). The renderer, availability leg and changelog SHALL treat them as units. The REQ-XF-114/REQ-XF-129 amendment lines ("phase" includes the two units) are carried by the site-IA ADR (expected ADR-0461). `docs/results/publication/README.md` and `CHECKLIST.md` SHALL be updated. (per Q-L20; C-10) *Basis:* F2, F14 · *OL:* OL-11, OL-24 · *Source:* note 49 l.453 | `AC-3.4-11` · det · E — `check-publication.sh` fixtures for both units; public build renders `/external/` only with a record | R8.9 |
| REQ-LB-312 | External-reference panels on phase pages SHALL render only when the `external` unit is published, and SHALL carry `data-unit="external"`. B1's REQ-LB-002 absent-block rule SHALL exempt other-unit fragments. *Basis:* F14 · *OL:* OL-11, OL-09 · *Source:* note 49 l.454 · *Alias of* REQ-LB-002 — **adopted** (REQ-LB-312 refines REQ-LB-002) | `AC-3.4-12` · det · E — Page tests in both states; availability-leg mutation | R8.9 |
| REQ-LB-313 | Gate ids SHALL be matched as tokens in `gate_row` and readouts, not as substrings. *Basis:* F2 · *OL:* OL-24 · *Source:* note 49 l.455 | `AC-3.4-13` · det · E — Mutation: a record naming `GATE-G3X` does not satisfy `GATE-G3` | R8.9 |
| REQ-LB-314 | For heads and launch-gated records, every member named `sha256` or ending `_sha256` SHALL be 64 lowercase hex. A mutation SHALL use the 120-character value from RC-1. *Basis:* F3; A1 REQ-LA-011 · *OL:* OL-24 · *Source:* note 49 l.456 · *Aliases:* REQ-LA-011 (merged-with) | `AC-3.4-14` · det · E — `test-check-publication` mutation fails the shape leg by name | R8.9 |
| REQ-LB-315 | For strict records with public visibility, `secret_scan_ref` and `contamination_scan_ref` SHALL resolve to a committed `hh-dataset-scan/1` at the record's `dataset.revision`. `scan_refs[]`, `supersession.review` and `dataset_card_ref` paths SHALL exist and hash to their pins. *Basis:* F4, F14 · *OL:* OL-20, OL-24 · *Source:* note 49 l.457 | `AC-3.4-15` · det · E — Fixtures: wrong revision, wrong schema and wrong hash each fail | R8.9 |
| REQ-LB-316 | A record minted under a launch gate SHALL be listed by path and exact file sha256 in its readout, whose `Status:` line SHALL be `PASSED`. Its sidecar SHALL exist in repository-root form and match. *Basis:* F6, F14, F15 · *OL:* OL-24 · *Source:* note 49 l.458 | `AC-3.4-16` · det · E — Mutation: one changed byte in a record, or a PENDING readout, fails `check-publication.sh` | R8.9 |
| REQ-LB-317 | The site SHALL never render a dataset revision, card or scan that is not named by a publication record. *Basis:* F17 · *OL:* OL-10, OL-24 · *Source:* note 49 l.459 | `AC-3.4-17` · det · E — Hygiene/availability test over the build | R8.9 |
| REQ-LB-318 | GATE-G43 (LP1) SHALL authorize exactly five records: phase-2, phase-3 (correction-only), phase-4, `external` and `spend`, each superseding its head where one exists. Phase-1 SHALL NOT be re-minted. *Basis:* F3, F15 · *OL:* OL-05, OL-24 · *Source:* note 49 l.460 | `AC-3.4-18` · det+agt · E — Readout records table; `check-publication.sh` | GATE-G43 |
| REQ-LB-319 | `inputs.json` changes, regenerated site-data and the superseding records SHALL land in one commit after the readout is `PASSED`. Producer records MAY land earlier as non-input build records. No other ticket SHALL change `inputs.json`. *Basis:* F1, F15 · *OL:* OL-24 · *Source:* note 49 l.461 | `AC-3.4-19` · det+agt · E — CI on every commit of the gate branch; guard review | R8.23 |
| REQ-LB-320 | `build.py` SHALL offer an internal-only `--inputs-overlay FILE` preview. It SHALL refuse with `--profile public` and with `--emit` to the committed directory, and its output SHALL carry the internal-preview marker that `_public_scan` refuses. *Basis:* F1 · *OL:* OL-05, OL-24 · *Source:* note 49 l.462 | `AC-3.4-20` · det · E — Tests for the three refusals | R8.9 |
| REQ-LB-321 | Each batch commit SHALL pass the F15 checker list: both site profiles and `--head`, `check-publication.sh`, `build.py --check`, site batteries, the mutation battery, the offline recomputes, `dataset-scan.py --check`, the secret scan over new records and `check-ci-gating.sh` when `ci.yml` changes. *Basis:* F15 · *OL:* OL-22, OL-24 · *Source:* note 49 l.463 | `AC-3.4-21` · det+agt · E — Transcript in the readout and the PR | R8.22 |
| REQ-LB-322 | Between batches, each surface in F15's table SHALL render the listed typed absence through the existing absent block (reason, awaits, gate). No unpublished value SHALL appear. *Basis:* F15; A3 REQ-LA-230; B2 REQ-LB-134 · *OL:* OL-05, OL-11 · *Source:* note 49 l.464 · *Aliases:* REQ-LA-230 (merged-with) | `AC-3.4-22` · det · E — Public-build page tests for stage 0 and post-LP1 | R8.17 |
| REQ-LB-323 | GATE-G47 (LP2) SHALL authorize only the `external` and `spend` records (with `gap-analysis` v2, `spend-summary` v2 and the GAP-DX1 inputs). It SHALL NOT re-mint phases 2–4. *Basis:* F15 · *OL:* OL-11 · *Source:* note 49 l.465 | `AC-3.4-23` · det+agt · E — Readout; `check-publication.sh` | GATE-G47 |
| REQ-LB-324 | Each strict record SHALL pin the dataset revision that holds its evidence and has a committed scan record. Heads need not all pin the latest revision. *Basis:* F15, F17 · *OL:* OL-24 · *Source:* note 49 l.466 | `AC-3.4-24` · det · E — Strict leg REQ-LB-315 | R8.23 |
| REQ-LB-325 | A newer HF release SHALL enter only as a new `hh-external-reference/1` file and a new `external` record through a gate. No record SHALL be edited. The launch keeps v0.1.12. (per Q-L26) *Basis:* F12, F15; A2 REQ-LA-115 · *OL:* OL-11 · *Source:* note 49 l.467 · *Aliases:* REQ-LA-115 (merged-with) | `AC-3.4-25` · det+agt · E — Append-only review; `check-publication.sh` supersession | R8.16 |
| REQ-LB-326 | A dated note `docs/build/reports/<D>-launch-record-corrections.md` (+ sidecar) SHALL list RC-1…RC-12. Each entry SHALL give record path and sha256, pointer, recorded and correct values, evidence and disposition, plus a machine block. No listed record SHALL be modified. *Basis:* F16; A1 REQ-LA-011 · *OL:* OL-24 · *Source:* note 49 l.468 | `AC-3.4-26` · det · E — Note present; `git diff` shows no change to the listed records; block parses | R8.2 |
| REQ-LB-327 | The batch-1 phase-4 record's `supersession.reason` SHALL describe the `hf_` value as the upstream TB 2.1 fixture (byte-identical; no rotation), citing E1's dated LEDGER correction, and SHALL NOT call it a credential. (per Q-L54) *Basis:* F16 RC-8; E1 REQ-LE-001/002 · *OL:* OL-20 · *Source:* note 49 l.469 | `AC-3.4-27` · det · E — Lexicon check over the record text | R8.22 |
| REQ-LB-328 | `PHASE_SPEND.jsonl` SHALL NOT be edited. Its `spend-validate` failures and anomalies SHALL be dispositioned in the `hh-spend-summary/1` rollup and one dated correction note. Any annotation row type SHALL wait for an ADR-0363 amendment (out of scope for Round 8). (per Q-L23) *Basis:* F5, F16 RC-4 · *OL:* OL-10, OL-24 · *Source:* note 49 l.470 | `AC-3.4-28` · det · E — `git diff` empty for the ledger; rollup disposition test | R8.2 |
| REQ-LB-329 | `manifest.json` SHALL carry no publication-state literals. `site_files` SHALL derive from `FILES`. *Basis:* F7 · *OL:* OL-10 · *Source:* note 49 l.471 | `AC-3.4-29` · det · E — Drift leg; unit test equality with `FILES` | R8.9 |
| REQ-LB-330 | New publication records SHALL use the sidecar spelling `<sha>  docs/results/publication/<name>`. Historical sidecars SHALL NOT be renamed or added. *Basis:* F6 · *OL:* OL-24 · *Source:* note 49 l.472 | `AC-3.4-30` · det · E — Strict leg (REQ-LB-316) | R8.9 |
| REQ-LB-331 | No dataset upload or re-pin SHALL proceed without a committed `hh-dataset-scan/1` at the base revision. The scan SHALL follow REQ-LE-005 with the canonical `hh-secret-scan`, a REQ-XH-105 role census and OCI coverage of all 42 images. The scan for any new revision SHALL include a delta over a scanned base. (per Q-L28) *Basis:* F4, F17; E1 REQ-LE-005 · *OL:* OL-20 · *Source:* note 49 l.473 · *Aliases:* REQ-LE-005 (merged-with) | `AC-3.4-31` · det · E — `dataset-scan.py --check`; the scan record cited by the act precondition | R8.21 |
| REQ-LB-332 | The dataset card SHALL be a committed file whose bytes equal the uploaded `README.md`. It SHALL carry YAML front matter `license: other` with `license_name`/`license_link` (MIT OR Apache-2.0 for HH-authored content, third-party carve-out) and `viewer: false`, the TB canary with attribution and NOTICE, the sanitization scope, the third-party section and the REQ-XH-105 status as ruled at GATE-G42. (per Q-L22; Q-L16) *Basis:* F9, F17; E1 REQ-LE-007/009/012 · *OL:* OL-10, OL-20 · *Source:* note 49 l.474 · *Aliases:* REQ-LB-016 (merged-with), REQ-LE-012 (merged-with) | `AC-3.4-32` · det · E — build leg: card file front matter lint; **verify leg R8.22** · det · P — read-back sha equality; API `cardData.license` non-null after DS-1 | R8.21 |
| REQ-LB-333 | DS-1, DS-2 and any rollback SHALL run through `scripts/hf-upload.sh` (prescan, receipt, verify) as act rows in the owning gate readout — GATE-G42 for DS-1/DS-1R, GATE-G46 for DS-2 (role allow-list from GATE-G42's ruling). Each act needs frozen commands, precondition reads (incl. `hf version`), an expected after-state and a rollback, and SHALL execute only after a per-act confirmation (REQ-LD-150). (per C-11; C-19) *Basis:* F10, F17; Q-L8 · *OL:* OL-19 · *Source:* note 49 l.475 | `AC-3.4-33` · agt · D — build leg: readout review of the act rows (frozen commands, precondition reads, after-state, rollback); **verify leg R8.22** · det · P — DS-1 receipts committed; **verify leg R8.36** · det · P — DS-2 receipts committed | R8.21 |
| REQ-LB-334 | No dataset upload of any member or role, and no deletion, SHALL occur before GATE-G42 records the operator's REQ-XH-105 ruling (deviation ADR or removal). A deletion needs its own confirmed act DS-3 with a pinned path list: a conditional act row of the GATE-G42 readout under DS-1's act contract (frozen command, pinned path list from DS-0's role census, precondition reads, expected after-state, rollback), executed by R8.22 before DS-0b and the LP1 drafts, so batch 1 never pins a revision holding members ruled for removal. (per Q-L16; RV-08; per Q-L68) *Basis:* F17; REQ-XH-105; E1 OQ-E1-5 · *OL:* OL-20 · *Source:* note 49 l.476 | `AC-3.4-34` · det+agt · E — Declaration lint refusing those roles; readout | R8.21 |
| REQ-LB-335 | Upload sources SHALL be staged outside home directories, and receipts SHALL record a per-member prescan outcome. *Basis:* F10; E1 REQ-LE-018 · *OL:* OL-20, OL-24 · *Source:* note 49 l.477 | `AC-3.4-35` · det · E — Receipt lint (hygiene regex; prescan field present) | R8.21 |
| REQ-LB-336 | After each deploy, an agent SHALL run `scripts/site/verify-deploy.py` at the merge commit. It compares every file's bytes and the tree sha256 and commits an `hh-site-deploy-verify/1` record. A mismatch is `refused{deploy_mismatch:<n>}`, never a pass. `pages.yml` stays unchanged. *Basis:* F8, F18 · *OL:* OL-22 · *Source:* note 49 l.478 | `AC-3.4-36` · det · E — build leg: verifier self-test with a perturbed local file; **verify leg R8.27** · det · P — VD-1 record; **verify leg CAP8.2** · det · P — VD-2 record (or the routed decline) | R8.9 |
| REQ-LB-337 | `config/origins.json` SHALL declare `reference_links` (exact outbound URL prefixes: the HF board and the dataset page) separately from `dataset_origins`. The hygiene leg and `_public_scan` SHALL allow only declared prefixes. `dataset_origins` SHALL stay empty. (per Q-L21) *Basis:* F19; B1 F23, REQ-LB-021 · *OL:* OL-11 · *Source:* note 49 l.479 · *Aliases:* REQ-LB-021 (merged-with) | `AC-3.4-37` · det · E — Mutations: an undeclared HF URL fails; a declared link passes | R8.9 |
| REQ-LB-338 | B2 templates and B3 chart components SHALL read only the F19 site-data keys (value/text/absent objects with `src`). The spend cumulative step chart (chart (f)) SHALL use the rollup's precomputed `cumulative_micros`. (per Q-L36; RV-25) *Basis:* F19 · *OL:* OL-02, OL-12 · *Source:* note 49 l.480 | `AC-3.4-38` · det+agt · E — Code audit; provenance leg on chart data tables | R8.17 |
| REQ-LB-339 | HF `pass_all3`/`pass_any3` SHALL carry `display: context_only` and SHALL NOT share a figure or sentence with HH pass^5/pass@5. *Basis:* F19; A3 REQ-LA-207 · *OL:* OL-04 · *Source:* note 49 l.481 · *Aliases:* REQ-LA-207 (merged-with) | `AC-3.4-39` · det · E — Checker leg over figures and sentences | R8.17 |
| REQ-LB-340 | The availability `_input_sets`, the claims lexicon `site_required` entries for `/external/` (A2's label, REQ-LA-110) and the labels leg SHALL cover the new units and fragments. *Basis:* F14, F19 · *OL:* OL-11, OL-24 · *Source:* note 49 l.482 | `AC-3.4-40` · det · E — Labels/availability mutations | R8.9 |
| REQ-LB-341 | The offline recompute checks (`hf_reference.py --check-offline`, `gap_analysis.py --check`, `spend_summary.py --check`, `gap_extract.py --check-manifests`) SHALL run in the `ci-mode: both` site step with the gotcha-11 annotation. *Basis:* F13, F15 · *OL:* OL-24 · *Source:* note 49 l.483 | `AC-3.4-41` · det · E — `check-ci-gating.sh` OK; CI log | R8.16 |
| REQ-LB-342 | `hh-gap-extract/1` SHALL be produced as a read-only agent act on the operator machine and committed before `hh-gap-analysis/1`. It SHALL contain labels, not retained-root paths, and no transcript text. *Basis:* F13; A3 F1/F11, REQ-LA-201 · *OL:* OL-11 · *Source:* note 49 l.484 | `AC-3.4-42` · det · E — Hygiene and no-transcript tests; manifest-chain check | R8.16 |
| REQ-LB-343 | The GATE-G43 (LP1) and GATE-G47 (LP2) readouts SHALL contain the records table, per-unit input diffs, overlay preview tree sha256 for both profiles, the checker transcript, the dataset scan refs and card sha, and the rulings the batch relies on. The operator's verbatim decision and `verbatim_sha256` SHALL be appended. *Basis:* F15 · *OL:* OL-24 · *Source:* note 49 l.485 | `AC-3.4-43` · det+agt · E — Readout review; REQ-LB-316 leg | R8.22 |

<a id="s4"></a>
## 4. Documentation

The documentation serves human open-source readers while preserving the contracts and evidence that explain its history. Living docs are edited in place; frozen and historical records are corrected only by dated records; generated blocks only through their generators; every pinned phrase changes only with its mutation in the same commit (RI-04…RI-06, RI-09).

<a id="s4-1"></a>
### 4.1 Corpus inventory, checker pins and stale statements (C1)

**Source:** [note 50](research/50_docs-inventory.md) (C1). C1 inventoried every human-facing doc by mode, audience, Diátaxis mode and quality; recorded every checker pin and its mutation self-test — `check-position.sh` (README spine, `docs/evidence.md`, the phase-1 record, `docs/README.md`, the frozen round-5 supplement), `check-quickstart.sh` (the two fenced README blocks, on committed HEAD), `check-examples.sh`, `check-trace.sh`, `check-contributing.sh`, `check-living-docs.sh` and the site/claims lexicon over docs (F3–F11); counted the inbound references and non-markdown consumers of every move candidate (F13–F15); recorded the baseline checker results at `844f199d`, including the red supplement guard (F12, §7.8); and listed the stale and contradictory statements in `docs/status.md` and other reader surfaces (F18–F19) and the internal vocabulary on the README's first screen (F20). Two `test-check-position.sh` mutations pass for an incidental reason (F4; REQ-LC-020, REQ-LC-204). Moving byte-frozen files to another depth breaks their outbound relative links (F16), which Q-L12 accepts with permalinks (§4.2).

**Findings index (note 50).**

| finding | claim (note heading) | status |
|---|---|---|
| F1 | Human-facing corpus inventory | VERIFIED |
| F2 | The mode vocabulary in use is wider than the closed five-mode table | VERIFIED |
| F3 | `check-position.sh` pins the README spine, `docs/evidence.md`, the phase-1 record, `docs/README.md` and the frozen round-5 supplement | VERIFIED |
| F4 | `test-check-position.sh` pins exact README and evidence substrings, and two of its mutations pass for an incidental reason | VERIFIED |
| F5 | `check-quickstart.sh` and the live quickstart leg pin the README's two fenced blocks | VERIFIED |
| F6 | `check-examples.sh` pins `docs/getting-started.md` and `scripts/examples/README.md`, not `docs/experiments.md` | VERIFIED |
| F7 | `check-trace.sh` pins `docs/inspect-a-run.md`, `docs/experiments.md` and two nav rows in `docs/README.md` | VERIFIED |
| F8 | `check-contributing.sh` pins CONTRIBUTING lanes, issue/PR templates, CODEOWNERS and `hh` command citations | VERIFIED |
| F9 | `check-living-docs.sh` scans `docs/research/` and `docs/design/` notes for personal paths; one in-flight launch note would fail | VERIFIED |
| F10 | `check-site.sh` reads `docs/evidence.md`; the claims lexicon covers the site, the spine, evidence.md and the phase-1 record, and nothing else | VERIFIED |
| F11 | CI path modes for docs edits | VERIFIED |
| F12 | Baseline checker results at `844f199d` | VERIFIED |
| F13 | Inbound references to each move candidate | VERIFIED |
| F14 | Non-markdown consumers of move candidates (complete list from the scan) | VERIFIED |
| F15 | The dispatch guard is data-driven by historical registers and byte-pins moved files | VERIFIED |
| F16 | Moving byte-frozen files to a different directory depth breaks their outbound relative links | VERIFIED |
| F17 | `docs/research/` and `docs/design/` are shared by three programs, including the in-flight launch program | VERIFIED |
| F18 | `docs/status.md` stale and contradictory statements | VERIFIED |
| F19 | Other stale or defective statements in reader surfaces | VERIFIED |
| F20 | Internal vocabulary on the first screen | VERIFIED |
| F21 | Diagrams in living docs | PARTIALLY VERIFIED |

**Requirements (C1).**

| ID | Requirement (normative) | Acceptance · hook · layer | Owner unit |
|---|---|---|---|
| REQ-LC-001 | The README keeps one `<!-- spine:begin -->`…`<!-- spine:end -->` block containing `Run a useful task`, `Inspect a recorded result`, `Learn offline` exactly once each in `- **<entry>** — *<state>*` form, a troubleshooting/report exit, the results-site URL exactly once, and the phase-1 record link with "not outside-verified"; the block may move below a reader-first introduction. *Basis:* F3 · *OL:* OL-13 · *Source:* note 50 l.397 · *Alias of* REQ-LC-201 — **merged-with(REQ-LC-201)** | `AC-4.1-1` · det · E — `check-position.sh` and `--head` green after commit | R8.24 |
| REQ-LC-002 | Any README or `docs/evidence.md` edit that changes a substring mutated by `scripts/ci/test-check-position.sh` (F4 list, including the wrapped two-line troubleshooting/report link string whose report link targets `CONTRIBUTING.md` — the literal bytes are in the source note) updates that mutation in the same commit with an equivalent negative case. *Basis:* F4 · *OL:* OL-13, OL-24 · *Source:* note 50 l.398 · *Alias of* REQ-LC-204 — **adopted** | `AC-4.1-2` · det+agt · E — `test-check-position.sh` green; diff review shows each changed pin's mutation changed | R8.24 |
| REQ-LC-003 | The hermetic quickstart keeps the literal `<!-- quickstart:begin -->`/`<!-- quickstart:end -->` lines, one ```` ```sh ```` block that clones `https://github.com/SteveVitali/HarnessHarness.git`, `cd HarnessHarness`, and prints `"connectivity":"ok"`, `"class":"lifecycle.run.finished"`, `"status":"succeeded"`, `"stop_reason":{"kind":"completed"}`; any change to these assertions edits `check-quickstart.sh` in the same commit; the live block keeps `<!-- quickstart-live:begin/end -->`. *Basis:* F5 · *OL:* OL-13, OL-17 · *Source:* note 50 l.399 · *Alias of* REQ-LC-205 — **merged-with(REQ-LC-205)** | `AC-4.1-3` · det · E — `check-quickstart.sh` green on the committed head | R8.24 |
| REQ-LC-004 | The README states the measured source-build time next to the quickstart, with the platform and date of the measurement; the numbers are governed by R8.29's clone-timing record, and interim copy cites note 52 F5's dated samples. (per C-26) *Basis:* F5 · *OL:* OL-13, OL-22 · *Source:* note 50 l.400 · *Alias of* REQ-LC-206 — **merged-with(REQ-LC-206)** (the R8.29 record governs the numbers (C-26)) | `AC-4.1-4` · det · E — Statement cites note 52 F5's dated samples (interim) or the R8.29 clone-timing record (per C-26; RV-04) | R8.19 |
| REQ-LC-005 | A restructured `docs/README.md` keeps, for `evidence.md`, `inspect-a-run.md` and the example-families page, ≥2 bare-form links (`(name)` or `[name]`) and a mode-table cell ending `name) \| living \|`. *Basis:* F3, F7 · *OL:* OL-15 · *Source:* note 50 l.401 · *Alias of* REQ-LC-116 — **merged-with(REQ-LC-116)** | `AC-4.1-5` · det · E — `check-position.sh`, `check-trace.sh` green both modes | R8.7 |
| REQ-LC-006 | Renaming `docs/experiments.md` to `docs/examples.md` updates `scripts/check-trace.sh` (lines 15, 157, 207), `scripts/ci/test-check-trace.sh` (lines 15, 33, 35, 39, 41), the docs/README nav and mode rows and living links, leaves a stub at the old path, and does not modify `check-examples.sh`. *Basis:* F6, F7, F13 · *OL:* OL-15 · *Source:* note 50 l.402 · *Alias of* REQ-LC-117 — **merged-with(REQ-LC-117)** | `AC-4.1-6` · det · E — `check-trace.sh` both modes + `test-check-trace.sh` green; no living link targets the old path except the stub | R8.7 |
| REQ-LC-007 | Every frozen file moved under Q-L5 is moved with `git mv` and byte-identical content; the move ADR records each file's sha256 before and after. *Basis:* F15 · *OL:* OL-15, OL-24 · *Source:* note 50 l.403 · *Alias of* REQ-LC-102 — **merged-with(REQ-LC-102)** | `AC-4.1-7` · det · E — Recorded digests equal; guard reports no `frozen-source` error | R8.7 |
| REQ-LC-008 | `docs/build/tools/supplement_guard.py` resolves historical register paths (`supplement`, `literal_source`) through a committed, append-only relocation map, without rewriting the planning registers, and verifies digests against the moved file, never a stub. *Basis:* F14, F15 · *OL:* OL-15, OL-07 · *Source:* note 50 l.404 · *Alias of* REQ-LC-105 — **merged-with(REQ-LC-105)** | `AC-4.1-8` · det · E — Guard diagnostic set equals the pre-move baseline; a new fixture case with a missing map entry fails `frozen-source` | R8.6 |
| REQ-LC-009 | `scripts/check-position.sh` and `scripts/ci/test-check-position.sh` read the round-5 supplement from its new path (or via the same relocation map); the guard and dispatch-driver fixture scripts copy from the new paths. *Basis:* F14 · *OL:* OL-15 · *Source:* note 50 l.405 · *Alias of* REQ-LC-109 — **merged-with(REQ-LC-109)** | `AC-4.1-9` · det · E — `check-position.sh` both modes, `test-check-position.sh`, both `run-fixtures.sh` green | R8.7 |
| REQ-LC-010 | The move design states its outbound-link policy for byte-frozen files: frozen bytes are untouched (in-file relative links are not rewritten), stubs and the program index link each record at its `permalink_commit` permalink (`844f199d` for the files R8.7 moves; the last commit before R8.30's move for the launch set, per RV-12), and a before/after relative-link census per moved file is committed; no breakage is silent. (per Q-L12) *Basis:* F16 · *OL:* OL-15 · *Source:* note 50 l.406 · *Alias of* REQ-LC-121 — **merged-with(REQ-LC-121)** | `AC-4.1-10` · det+agt · E — Census table in the move ADR; reviewer recomputes it | R8.6 |
| REQ-LC-011 | Each moved path keeps a stub at the old path that exists (so historical links and existence-only checker legs resolve), links the new path repo-relatively, carries a mode marker, and contains no `banned`/`record_banned` lexicon phrase. *Basis:* F13, F14 · *OL:* OL-15 · *Source:* note 50 l.407 · *Alias of* REQ-LC-111 — **merged-with(REQ-LC-111)** | `AC-4.1-11` · det · E — Link census of all historical/frozen referrers resolves 100 % before and after; stub lint | R8.7 |
| REQ-LC-012 | Living documents (README, `docs/README.md`, the `docs/evidence.md` claims map, status, results README, GOVERNANCE, AGENTS files) are rewritten to new paths; historical and frozen records are not rewritten. *Basis:* F13 · *OL:* OL-15, OL-24 · *Source:* note 50 l.408 · *Alias of* REQ-LC-114 — **merged-with(REQ-LC-114)** | `AC-4.1-12` · det · E — `grep` over the living set finds old paths only in stubs; `git diff --stat` touches no historical file other than moved bytes | R8.7 |
| REQ-LC-013 | `docs/research/` and `docs/design/` are not moved while the launch research ledger is unfrozen; any later move updates `test-check-position.sh:176`, the evidence.md claims map, `CONVENTIONS.md` and the guard map. *Basis:* F14, F17 · *OL:* OL-15 · *Source:* note 50 l.409 · *Alias of* REQ-LC-118 — **merged-with(REQ-LC-118)** | `AC-4.1-13` · det · E — Ledger frozen (O3) before the move ticket; checks green | R8.7 |
| REQ-LC-014 | Identity strings that name candidate paths in code and packets (`crates/hh-lab/src/p4x.rs:392`, prereg/exclusion packets, dispatch transcripts) stay byte-unchanged; if code changes a docs-path literal, the exact `scripts/ci/docs-readers.allow` line changes with it. *Basis:* F11, F14 · *OL:* OL-24 · *Source:* note 50 l.410 | `AC-4.1-14` · det · E — `check-ci-gating.sh` green; packet digests unchanged | R8.7 |
| REQ-LC-015 | `docs/status.md` opens with a dated current-state table (runtime, release, experiments, site, dataset, known gaps); the dated updates move verbatim under History; the statements in F18 items 1–8 are corrected in the current-state layer with citations to GATE-G38, GATE-G39, `2026-11-28-fp-p4c-confirmation-completion.json`, `phase-4-2026-11-28.json`, zero open deferrals and the I-3 repair. *Basis:* F18 · *OL:* OL-14 · *Source:* note 50 l.411 · *Alias of* REQ-LC-216 — **merged-with(REQ-LC-216)** | `AC-4.1-15` · det · E — Every current-state cell cites a committed record; numbers appear in A1's claims register | R8.19 |
| REQ-LC-016 | `docs/results/README.md` renders each table as a single GFM table, lists the 2026-11-28 completion packet and `phase-4-2026-11-28.json`, states the current dataset revision, and gains a plain summary above the gate tables. *Basis:* F19 · *OL:* OL-03, OL-14 · *Source:* note 50 l.412 · *Alias of* REQ-LC-255 — **merged-with(REQ-LC-255)** | `AC-4.1-16` · det+agt · E — GitHub render shows one table per section; rows equal `docs/results/publication/*.json` | R8.19 |
| REQ-LC-017 | A docs checker verifies anchors (not only files) for repo-relative links in living documents, with a mutation self-test. *Basis:* F19 item 2 · *OL:* OL-01, OL-24 · *Source:* note 50 l.413 · *Alias of* REQ-LC-243 — **merged-with(REQ-LC-243)** | `AC-4.1-17` · det · E — Zero broken anchors on the rewritten set; mutated anchor fails | R8.19 |
| REQ-LC-018 | The stale P4-C row and broken anchor in `docs/README.md` and the opening sentence of `docs/results/publication/README.md` are corrected. *Basis:* F19 · *OL:* OL-14, OL-15 · *Source:* note 50 l.414 | `AC-4.1-18` · det · E — Anchor leg green; text cites GATE-G38/G39 | R8.19 |
| REQ-LC-019 | The `docs/evidence.md` [results-site] and [config-sweep] cards describe the phase-4 second pass and its completion and the current dataset pin, keep `Available — internal record; not outside-verified`, and preserve the pinned links (`phase-1-2026-11-09.json`, `phase-4-2026-11-19-flip.json`) or update their mutations. *Basis:* F3, F4, F10, F19 · *OL:* OL-09, OL-14 · *Source:* note 50 l.415 · *Alias of* REQ-LC-256 — **merged-with(REQ-LC-256)** | `AC-4.1-19` · det · E — `check-position.sh`, `check-site.sh` both profiles and `test-check-position.sh` green | R8.19 |
| REQ-LC-020 | `check-position.sh`'s record leg verifies that each publication card links a record for its own phase, and `test-check-position.sh` asserts the leg id each mutation targets (so (l) and (o) cannot pass via `[links]`). *Basis:* F4 · *OL:* OL-24 · *Source:* note 50 l.416 | `AC-4.1-20` · det · E — Mutation (l) with a `docs/results/README.md` placeholder present still fails on `[record]` | R8.19 |
| REQ-LC-021 | A checker leg ties each README spine entry's italic state to the corresponding evidence card state (or a declared mapping), with a mutation test. *Basis:* F3 · *OL:* OL-13, OL-24 · *Source:* note 50 l.417 | `AC-4.1-21` · det · E — Mutating `*not yet available*` to `*available*` fails | R8.19 |
| REQ-LC-022 | The `banned` and `record_banned` lexicon scan, together with the curated `docs_banned` list, extends to the full README and to every new reader page (concepts, tutorial, how-experiments-work, reproduce, glossary, FAQ, results write-up). (per Q-L47) *Basis:* F3, F10 · *OL:* OL-12, OL-21, OL-24 · *Source:* note 50 l.418 · *Alias of* REQ-LC-240 — **merged-with(REQ-LC-240)** | `AC-4.1-22` · det · E — Appending a banned phrase to the README body or a new page fails the extended scan | R8.19 |
| REQ-LC-023 | The docs mode map lists every human-facing file, including the launch program files, `scripts/examples/README.md` and `scripts/site/README.md`, with a mode from a closed, documented vocabulary; GOVERNANCE's frozen-corpus section names the frozen program set or its subtree. *Basis:* F2 · *OL:* OL-15, OL-24 · *Source:* note 50 l.419 · *Alias of* REQ-LC-232 — **merged-with(REQ-LC-232)** | `AC-4.1-23` · det+agt · E — Script compares tracked human-facing `*.md` against map rows; zero unmapped | R8.7 |
| REQ-LC-024 | `docs/getting-started.md`'s crates.io hedge and release table, and the README spine's site clause, reflect the current release and site state (after D2's release). *Basis:* F19 items 5, 7 · *OL:* OL-13, OL-18 · *Source:* note 50 l.420 · *Alias of* REQ-LC-254 — **merged-with(REQ-LC-254)** | `AC-4.1-24` · det · P — Statements cite the crates.io API read and the publication records | R8.27 |
| REQ-LC-025 | Every docs change that touches a pinned surface runs the surface's checker in working-tree mode before commit and in `--head` mode after commit; `check-quickstart.sh` runs after commit. *Basis:* F3–F8 · *OL:* OL-22, OL-24 · *Source:* note 50 l.421 | `AC-4.1-25` · det · E — Ticket run record lists both modes with timestamps | R8.19 |
| REQ-LC-026 | Diagrams in living docs are fenced `mermaid` blocks (rendered on GitHub) or committed SVGs under `docs/assets/` with their sources and alt text; SVGs contain no personal paths. *Basis:* F21, F9 · *OL:* OL-02 · *Source:* note 50 l.422 · *Alias of* REQ-LC-234 — **merged-with(REQ-LC-234)** | `AC-4.1-26` · det+agt · E — GitHub render screenshot per diagram; `check-living-docs.sh` green | R8.20 |
| REQ-LC-027 | Committed launch-program notes pass `check-living-docs.sh` (no personal absolute paths). *Basis:* F9 · *OL:* OL-24 · *Source:* note 50 l.423 | `AC-4.1-27` · det · E — `check-living-docs.sh` green on the commit that adds them | R8.1 |
| REQ-LC-028 | Before every Round-8 dispatch from R8.2 on (R8.1 dispatches under REQ-LH-002's `--no-checker` rule), the supplemental guard, extended for Round 8 by R8.1, SHALL return `PASS` with a `DISPATCH — <id>` route; its current red diagnostics (F12) are dispositioned, not suppressed. (per REQ-LH-002; RV-11) *Basis:* F12 · *OL:* OL-07 · *Source:* note 50 l.424 · *Alias of* REQ-LH-002 — **merged-with(REQ-LH-002)** | `AC-4.1-28` · det · E — build leg: R8.1 dispositions the guard's red diagnostics (readout lists them); **verify leg R8.2** · det · E — `check-supplement-guard.sh` verdict `PASS` with `DISPATCH — R8.2` at its dispatch boundary | R8.1 |

<a id="s4-2"></a>
### 4.2 Docs IA and the physical moves (C2; Q-L5, Q-L12)

**Source:** [note 51](design/51_docs-ia-moves.md) (C2). Q-L5 ("Physical moves + stubs") and Q-L12, verbatim: "Accept + permalinks" — layout `docs/program/{founding,evidence-adoption,experiments}/`, frozen bytes untouched, anchor-forwarding stubs and program index link each record at `844f199d`, broken-link census committed. The move set (note 51 F1, verbatim; landed by R8.7 (DOC8.b)):


| Old path (stub stays here) | New path | Program | Mode after | sha256 (prefix) | Bytes | Last commit |
|---|---|---|---|---|---|---|
| `docs/1_harness_engineering_frontier_report.md` | `docs/program/founding/1_harness_engineering_frontier_report.md` | founding ("doc 1") | frozen | `353bc2da` | 107,371 | `ae4ad3d2` |
| `docs/2_Harness_Engineering_Genealogy_Anatomy_2026_Frontier_v2.md` | `docs/program/founding/2_Harness_Engineering_Genealogy_Anatomy_2026_Frontier_v2.md` | founding ("doc 2") | frozen | `cec0bafe` | 200,967 | `537358ba` |
| `docs/3_MetaHarness_Meta_Plan_and_Research_Ledger.md` | `docs/program/founding/3_MetaHarness_Meta_Plan_and_Research_Ledger.md` | founding ("doc 3") | frozen | `aad3583f` | 56,626 | `ae4ad3d2` |
| `docs/brief.md` | `docs/program/evidence-adoption/brief.md` | evidence & adoption (Round 5) | frozen | `fbc2daa2` | 15,969 | `1667c5e4` |
| `docs/research-ledger.md` | `docs/program/evidence-adoption/research-ledger.md` | evidence & adoption | frozen | `796421dc` | 71,623 | `1667c5e4` |
| `docs/OUTLINE_TRACE.md` | `docs/program/evidence-adoption/OUTLINE_TRACE.md` | evidence & adoption | frozen | `55c451b6` | 27,718 | `1667c5e4` |
| `docs/evidence-and-adoption-spec.md` | `docs/program/evidence-adoption/evidence-and-adoption-spec.md` | evidence & adoption | frozen | `8f540171` | 229,074 | `1667c5e4` |
| `docs/decomposition-prompt.md` | `docs/program/evidence-adoption/decomposition-prompt.md` | evidence & adoption | frozen | `bbfb72b2` | 17,779 | `1667c5e4` |
| `docs/spec-ratification-review.md` | `docs/program/evidence-adoption/spec-ratification-review.md` | evidence & adoption | historical (was "living checkpoint summary") | `37604b39` | 7,161 | `1667c5e4` |
| `docs/protocol-resource-review.md` | `docs/program/evidence-adoption/protocol-resource-review.md` | evidence & adoption | historical (was "living checkpoint summary") | `e57f805a` | 13,350 | `1667c5e4` |
| `docs/experiments-brief.md` | `docs/program/experiments/experiments-brief.md` | experiments (Rounds 6–7) | frozen | `3882b211` | 15,977 | `347ae3ae` |
| `docs/experiments-spec.md` | `docs/program/experiments/experiments-spec.md` | experiments | frozen | `1879824c` | 456,139 | `08c60fb6` |
| `docs/experiments-research-ledger.md` | `docs/program/experiments/experiments-research-ledger.md` | experiments | frozen | `a79ed088` | 50,729 | `347ae3ae` |
| `docs/experiments-OUTLINE_TRACE.md` | `docs/program/experiments/experiments-OUTLINE_TRACE.md` | experiments | frozen | `210adebf` | 4,659 | `347ae3ae` |
| `docs/experiments-decomposition-prompt.md` | `docs/program/experiments/experiments-decomposition-prompt.md` | experiments | frozen | `fd7fe273` | 5,925 | `347ae3ae` |

New files: `docs/program/README.md` (living program index) and `docs/program/relocations.jsonl` (`hh-docs-relocation/1`, append-only relocation map; created empty by R8.6). Each old path keeps a generated stub (`hh-redirect/1` marker, title, new-path link, sha256, date, ADR, link-faithful permalink and an anchor-forwarding block); stubs are never hand-edited and living docs never link a stub (REQ-LC-246). The guard resolves historical register paths through the map (`docs/build/tools/relocation.py`, guard **1.3.0** in R8.6; R8.1 ships 1.2.0 first — C-16). The move PR's first commit is pure renames and the PR is merged with a merge commit, no gitleaks exception (Q-L44, REQ-LH-047). `docs/research/` and `docs/design/` do not move in Round 8 (REQ-LC-118). The launch-program records (this spec, the brief, the ledger, the outline trace and the decomposition prompt) move to `docs/program/launch/` late, in their own ticket R8.30 (Q-L45); the launch kit stays at `docs/launch/` and both indexes disambiguate the two (C-03, REQ-LH-020). `docs/README.md` keeps an H2 "For maintainers" containing an H3 literally titled "How documentation changes" (C-02, REQ-LH-023). The relocation ADR is expected ADR-0460 with its 424-link census; one relocation pointer line per moved file is an Appendix F entry.

**Findings index (note 51).**

| finding | claim (note heading) | status |
|---|---|---|
| F1 | Move set, target tree and the files that stay | VERIFIED |
| F2 | Outbound-link census: every target tree breaks most outbound links of the moved frozen files | VERIFIED |
| F3 | Inbound deep links into the two specs carry anchors, which a plain stub drops | VERIFIED |
| F4 | Link-depth recommendation: layout A, frozen bytes untouched, link-faithful permalinks and anchor-forwarding stubs | UNVERIFIED |
| F5 | Stub format and the `redirect` mode | VERIFIED |
| F6 | Byte identity needs a pure-rename commit and a merge commit, or the gitleaks gate goes red | VERIFIED |
| F7 | Guard relocation: historical register paths stay identities and resolve through a committed map | VERIFIED |
| F8 | Non-markdown consumer updates: 9 files change, 11 identity locations stay unchanged | VERIFIED |
| F9 | Both guard fixture batteries are already red at the baseline | VERIFIED |
| F10 | End-to-end prototype: every checker, self-test and validator is green after the move | VERIFIED |
| F11 | The relocation checker | UNVERIFIED |
| F12 | Living-doc rewrites, the program index and the `docs/README.md` restructure | VERIFIED |
| F13 | `docs/experiments.md` → `docs/examples.md` | VERIFIED |
| F14 | Sequencing, ticket split and the launch set | UNVERIFIED |
| F15 | The ADR and the dated records; why nothing is appended inside a moved file | VERIFIED |

**Requirements (C2).**

| ID | Requirement (normative) | Acceptance · hook · layer | Owner unit |
|---|---|---|---|
| REQ-LC-101 | The 15 files in the F1 table move to `docs/program/{founding,evidence-adoption,experiments}/` with unchanged basenames. Nothing else in `docs/` moves in R8.7 (DOC8.b) except `docs/experiments.md` → `docs/examples.md`. *Basis:* F1 · *OL:* OL-15 · *Source:* note 51 l.417 | `AC-4.2-1` · det · E — `git diff --name-status -M <base>..<head>` shows exactly 16 `R100` pairs in commit 1 | R8.7 |
| REQ-LC-102 | Every moved `frozen` or `historical` file's sha256 and byte count equal the blob at its old path in its `permalink_commit` (`844f199d` for R8.7's files; the last commit before the move for R8.30's launch set), recorded in the ADR and the map. (per RV-12; RV-16) *Basis:* F1, F4 · *OL:* OL-15, OL-24 · *Source:* note 51 l.418 · *Aliases:* REQ-LC-007 (merged-with) | `AC-4.2-2` · det · E — `check-relocations.sh [moved]` and `[permalink]` green | R8.7 |
| REQ-LC-103 | The move PR's first commit contains only pure renames (similarity 100 %). Stubs and all other edits come in later commits. The PR states that it must be merged with a merge commit (no squash); no gitleaks exception is created. The ticket runs `gitleaks git --log-opts=<base>..HEAD` and the union-config full-history scan locally. (per Q-L44) *Basis:* F6 · *OL:* OL-15, OL-20, OL-24 · *Source:* note 51 l.419 | `AC-4.2-3` · det · E — Both scans report no leaks; `git show -M --summary <commit1>` lists 16 `(100%)` renames | R8.7 |
| REQ-LC-104 | `docs/program/relocations.jsonl` (schema `hh-docs-relocation/1`; fields `from`, `to`, `sha256`, `bytes`, `mode`, `moved`, `record`, `permalink_commit`) is the single relocation record and is append-only. `docs/build/tools/record_policy/history.policy` declares it and the moved files `append-only`. The `experiments.md` → `examples.md` rename is a map entry with `mode: living`. (per RV-16) *Basis:* F7, F8 · *OL:* OL-15, OL-24 · *Source:* note 51 l.420 | `AC-4.2-4` · det · E — `check-relocations.sh [schema]` prefix leg; `check-history.sh` flags a mutated earlier line in a scratch test | R8.6 |
| REQ-LC-105 | One stdlib resolver, `docs/build/tools/relocation.py`, serves every Python consumer. `supplement_guard.py` `Guard.path()` and `check_round6_coverage.py` `P` resolve through it. Register values, `SPEC6` and `spec_rel` stay logical. `input_digests` stay keyed by logical paths. A malformed map fails with `relocation-map`. `GUARD_VERSION` = 1.3.0 (R8.1 ships 1.2.0 for Round 8 first). (per C-16) *Basis:* F7 · *OL:* OL-07, OL-15 · *Source:* note 51 l.421 · *Aliases:* REQ-LC-008 (merged-with) | `AC-4.2-5` · det · E — Guard diagnostics, route, counts and `input_digests` equal the pre-move baseline on the same base; `check_round6_coverage.py .` PASS 35/35 | R8.6 |
| REQ-LC-106 | The supplement-guard fixture runner copies the map and the moved specs to their new paths. New cases `x-relocation-missing-entry` (stub hashed → `frozen-source`), `x-relocation-wrong-target` (`frozen-source`) and `x-relocation-malformed` (`relocation-map`) are rejected. *Basis:* F7, F8 · *OL:* OL-07 · *Source:* note 51 l.422 | `AC-4.2-6` · det · E — `run-fixtures.sh` shows the three cases rejected with the named codes | R8.6 |
| REQ-LC-107 | The dispatch-driver fixture runner copies the map and the moved evidence spec to the new path. Committed envelopes and transcripts are not edited. *Basis:* F7, F8 · *OL:* OL-07 · *Source:* note 51 l.423 | `AC-4.2-7` · det · E — `git diff` touches no `docs/build/fixtures/dispatch-driver/{envelope*,transcripts,cases}/*.json`; outcomes equal baseline | R8.6 |
| REQ-LC-108 | Fixture-battery acceptance is per-case outcome equality with a baseline recorded on the same base, unless the Round-8 guard extension has made both batteries green, in which case all cases pass. *Basis:* F9 · *OL:* OL-07 · *Source:* note 51 l.424 | `AC-4.2-8` · det · E — Run record holds the baseline and post-move case lists and their diff | R8.6 |
| REQ-LC-109 | `scripts/check-position.sh:165` and `scripts/ci/test-check-position.sh:28` read the evidence spec at `docs/program/evidence-adoption/evidence-and-adoption-spec.md`. *Basis:* F8, F10 · *OL:* OL-15 · *Source:* note 51 l.425 · *Aliases:* REQ-LC-009 (merged-with) | `AC-4.2-9` · det · E — `check-position.sh` and `--head` OK (14 legs); `test-check-position.sh` OK | R8.7 |
| REQ-LC-110 | Byte-unchanged identity locations (F8 list, including `research/briefs/gen_briefs.py`, the crate comments, `p4x.rs:392`, the planning registers and `.gitleaks.toml:51`) are not edited. Each script literal that names an old path is listed in `scripts/ci/relocation-literals.allow` with a reason. *Basis:* F8 · *OL:* OL-24 · *Source:* note 51 l.426 | `AC-4.2-10` · det · E — `check-relocations.sh [code]` green; `git diff` touches none of the listed files except the allow-list | R8.7 |
| REQ-LC-111 | Each old path holds a stub generated by `scripts/gen-redirect-stubs.py` from the map. The stub has the `hh-redirect/1` marker line, the moved title, a link to the new path, the sha256, the date, the ADR, the link-faithful permalink and an anchor-forwarding block with every `<a id>` and heading slug of the moved file. Stubs are never hand-edited. *Basis:* F3, F5 · *OL:* OL-15 · *Source:* note 51 l.427 · *Aliases:* REQ-LC-011 (merged-with) | `AC-4.2-11` · det+agt · E — build leg: `gen-redirect-stubs.py --check` clean; a local forwarding test resolves the stub anchors `#s3` and `#s10-1` (experiments spec has no `#req-xa-114` anchor; 19 `<a id>` anchors) and `#s1` (evidence spec) (per RV-04); **verify leg R8.27** · det+agt · P — the GitHub render of the merged `main` opens `…/docs/experiments-spec.md#s10-1` and `…/docs/evidence-and-adoption-spec.md#s1` through their stubs, screenshot in the run record (after HUMAN-H22; C-30; RV-02) | R8.7 |
| REQ-LC-112 | The mode vocabulary in `docs/README.md` adds `redirect` with its change rule. The header comment treats redirect entries as report-only. Stubs are listed as one row naming the map. A stub path is never reused for new content. *Basis:* F5 · *OL:* OL-15, OL-24 · *Source:* note 51 l.428 | `AC-4.2-12` · det+agt · E — `check-relocations.sh [mode-map]` green; review | R8.7 |
| REQ-LC-113 | `scripts/check-relocations.sh [--head]` implements the F11 legs (`schema`, `moved`, `stub`, `permalink`, `living`, `code`, `mode-map`). `scripts/ci/test-check-relocations.sh` mutates each one. CI runs both modes under `# ci-mode: both — <reason>`. `[moved]` checks sha256 and bytes only for `frozen`/`historical` entries; for the `mode: living` rename, `gen-redirect-stubs.py` emits the two-target stub of REQ-LC-117. (per RV-16) *Basis:* F11 · *OL:* OL-24 · *Source:* note 51 l.429 | `AC-4.2-13` · det · E — Self-test green; `check-ci-gating.sh` OK | R8.6 |
| REQ-LC-114 | Living docs link new paths: `docs/README.md` (rows 23, 29, 30, 71–83, 87–89), `docs/evidence.md` lines 450, 553, 563–565, `docs/research/CONVENTIONS.md:3`. Historical and frozen records, including `docs/results/phase1-execution-surface-replay.md:104`, are not rewritten. *Basis:* F12 · *OL:* OL-15, OL-24 · *Source:* note 51 l.430 · *Aliases:* REQ-LC-012 (merged-with) | `AC-4.2-14` · det · E — `check-relocations.sh [living]` green; `git diff --stat` touches no historical or frozen file other than the renames | R8.7 |
| REQ-LC-115 | `docs/program/README.md` (living) indexes each program with dates, gate, summary, a record table (path, mode, sha256 prefix, permalink), pointers to its notes and planning records, a "Reading a moved record" section and the map. *Basis:* F4, F12 · *OL:* OL-01, OL-15 · *Source:* note 51 l.431 | `AC-4.2-15` · det+agt · E — Links resolve; every map entry appears in the index (checker or review) | R8.7 |
| REQ-LC-116 | `docs/README.md` follows the F12 structure (reader sections; "Project history and program records"; "For maintainers" mode tables). It keeps `[evidence.md]`/`(evidence.md)` ≥2 and `evidence.md) \| living \|`, and the same for `inspect-a-run.md` and `examples.md`. It reclassifies the two checkpoint summaries as historical and gives the notes trees closed-vocabulary modes. *Basis:* F12, F1 · *OL:* OL-01, OL-13, OL-15 · *Source:* note 51 l.432 · *Aliases:* REQ-LC-005 (merged-with) | `AC-4.2-16` · det · E — `check-position.sh`, `check-trace.sh` both modes green; map completeness per C1 REQ-LC-023 | R8.7 |
| REQ-LC-117 | The rename updates `scripts/check-trace.sh:15,157,207`, `scripts/ci/test-check-trace.sh:15,33,35,39,41`, `docs/README.md` rows 23 and 71 and the CI trace-step comment. It leaves a stub at `docs/experiments.md` that points to `examples.md` and to `program/experiments/`, and does not modify `check-examples.sh`. *Basis:* F13 · *OL:* OL-15 · *Source:* note 51 l.433 · *Aliases:* REQ-LC-006 (merged-with) | `AC-4.2-17` · det · E — `check-trace.sh` both modes; `test-check-trace.sh` 9/0; `check-examples.sh` unchanged and green | R8.7 |
| REQ-LC-118 | `docs/research/` and `docs/design/` do not move in Round 8. A later move requires a new ADR that addresses the F1 costs. *Basis:* F1, F2 · *OL:* OL-15 · *Source:* note 51 l.434 · *Aliases:* REQ-LC-013 (merged-with) | `AC-4.2-18` · det · E — `git diff --name-status` shows no rename under those trees | R8.7 |
| REQ-LC-119 | The launch set moves in its own late-Round-8 ticket, R8.30 (DOC8.c), after the last Round-8 ticket that authors against `docs/launch-spec.md`, through the same map, stubs and checker. The Round-8 guard reads every launch input through `Guard.path()`. R8.30 SHALL record the launch set's outbound-link census (a dated addendum to the relocation ADR plus the machine-readable list of REQ-LH-030 (c)); the launch set's `permalink_commit` is the last commit before the move, since it has no blob at `844f199d`. (per Q-L45; C-12; RV-12) *Basis:* F14 · *OL:* OL-07, OL-15 · *Source:* note 51 l.435 | `AC-4.2-19` · det · E — Guard output equal before and after DOC8.c; `check-relocations.sh` green | R8.30 |
| REQ-LC-120 | Order: O3 → GATE-G40 → R8.1 (guard 1.2.0: PASS, `DISPATCH`) → R8.6 (DOC8.a) → R8.7 (DOC8.b) → the C3 reader-docs tickets (R8.19, R8.20, R8.24, R8.28) → R8.30 (DOC8.c) → final verification (R8.31, R8.32). Each doc-surface checker runs in `--head` mode after its commit. (per C-12; C-16) *Basis:* F14, F9 · *OL:* OL-07, OL-15, OL-22 · *Source:* note 51 l.436 | `AC-4.2-20` · det · E — Manifest order; run records show both modes with timestamps | GATE-G40 |
| REQ-LC-121 | Outbound links inside moved frozen files are not rewritten. The relocation ADR records the per-file before/after link census (F2), computed by R8.6 (REQ-LC-010); R8.7 re-verifies it against the executed move without editing the ADR (a discrepancy is a dated addendum, never a rewrite). (per RV-25) Every stub and the program index offer the link-faithful permalink, verified to hold identical bytes. *Basis:* F2, F4 · *OL:* OL-15, OL-24 · *Source:* note 51 l.437 · *Aliases:* REQ-LC-010 (merged-with) | `AC-4.2-21` · det+agt · E — Census table in the ADR; a reviewer recomputes it; `[permalink]` green | R8.7 |
| REQ-LC-122 | The relocation is recorded by the ADR, by one `## Spec amendments applied` line per moved file (relocation, bytes unchanged, sha256, approver, ADR), by the map and by the stubs. No note is appended inside a moved file. *Basis:* F15 · *OL:* OL-24 · *Source:* note 51 l.438 | `AC-4.2-22` · det · E — Manifest lines present; moved sha256 unchanged | R8.7 |
| REQ-LC-123 | The relocation ADR (expected ADR-0460) follows note 51 F15's outline with a revisit-trigger section. `docs/adr/README.md` and `docs/adr/REVISIT_TRIGGERS.md` are regenerated with their generators. (per C-12) *Basis:* F15 · *OL:* OL-24 · *Source:* note 51 l.439 | `AC-4.2-23` · det · E — `gen-revisit-triggers.sh --check` in sync; `adr-index.sh` output equals the committed index | R8.6 |
| REQ-LC-124 | GOVERNANCE.md's frozen-corpus section names `docs/program/`, the accepted notes trees and relocation by ADR plus the map. `AGENTS.md` (via agent-docs), `docs/AGENTS.md` and `docs/build/tools/README.md` describe the stubs, the map, `check-relocations.sh` and the relocation-aware guard 1.3.0. (per C-16) *Basis:* F12, F7 · *OL:* OL-15, OL-24 · *Source:* note 51 l.440 | `AC-4.2-24` · det+agt · E — Review; `check-living-docs.sh` green | R8.7 |
| REQ-LC-125 | The R8.7 (DOC8.b) verification battery: `check-position`, `check-trace`, `check-examples`, `check-contributing` and `check-relocations`, each in working-tree and `--head` mode; `check-living-docs`; `check-site --profile internal\|public`; every `scripts/ci/test-check-*.sh`; `check_round6_coverage.py .`; guard baseline equality; both fixture runners; `check-history.sh --range <base>..<head>`; `check-ci-gating.sh`; both gitleaks scans; `deferrals-open.sh`. *Basis:* F10 · *OL:* OL-22, OL-24 · *Source:* note 51 l.441 | `AC-4.2-25` · det · E — Run record lists each command, timestamp and result; no step is marked passed without a run | R8.7 |

<a id="s4-3"></a>
### 4.3 Reader documentation, style, diagrams and the cold-reader protocol (C3)

**Source:** [note 52](design/52_reader-docs-design.md) (C3). C3 designed a reader-first README prototyped against every pin (F1–F3: the spine stays pinned, reference-style links keep mutation (m) live, the JSON-RPC quickstart stays), the `docs/status.md` restructure (Current state above a byte-identical History), the new pages — `docs/concepts.md`, `docs/tutorial-first-experiment.md`, `docs/how-experiments-work.md`, `docs/reproduce-results.md`, `docs/glossary.md`, `docs/faq.md` and the dated write-up `docs/results/YYYY-MM-DD-first-results.md` (§D3.1–§D3.7) — a style guide `docs/style.md` (§D5 rules 1–12), the CHANGELOG backfill policy (§D6, owned with D2 by R8.25, C-27), the cold-reader protocol (§D7) and the closing refresh (§D8). Reader docs quote results only through generated marked blocks filled from the site's registered sentences (REQ-LC-208, REQ-LC-258); the README HF paragraph carries no HF numeral (REQ-LC-210); the quickstart's checked block keeps the full clone with a sparse-clone tip in prose (Q-L46); the curated `docs_banned` list covers the reader set (Q-L47); the write-up is dated at the GATE-G45 signature (Q-L48); the Claude Code disclosure follows Q-L17. Interim build-time copy cites note 52 F5's dated samples until R8.29's timing record governs (C-26).

**README order (note 52 §D1.1, verbatim).**

| # | Section | Purpose | Pinned? |
|---|---|---|---|
| 1 | `# HarnessHarness` + one bold value line | What it is, in one sentence | no |
| 2 | Badges (CI, crates.io, licence, results site) | Liveness signals, reference-style links | no (F2 rule) |
| 3 | Hero diagram (`<picture>`, light/dark SVG, alt text) | The idea in one image | no |
| 4 | Instrument paragraph ("not a leaderboard") | Q-L1 positioning | no |
| 5 | `## Why HarnessHarness` (3 bullets) | Why it exists | no |
| 6 | `## What we've measured so far` + `<!-- findings:begin/end -->` (generated) + gloss caption + HF relationship paragraph + three links | The three findings, caveated; the gap up front | generated block (new drift check) |
| 7 | `## Try it` → `### Download a release` → `### Try an offline run` (code-only tip, `quickstart` block unchanged) → `### Connect a local model` (`quickstart-live` block unchanged) | First touch | quickstart blocks; anchors |
| 8 | `<!-- spine:begin -->` `## Readiness at a glance` … `<!-- spine:end -->` | Honest readiness (pinned) | spine |
| 9 | `## Documentation` (reader-path table) | Routing | anchor |
| 10 | `## Contributing` (+ non-affiliation sentence) | Community, legal hygiene | no |
| 11 | `## License` | Licence | anchor (badge target) |
| 12 | Reference-link definitions (`[site]: …`, badge URLs) | Keeps F2's mutated strings out of the body | no |

"First screen" for the jargon rule (§D5) means sections 1–5. The findings
(section 6) are a results surface governed by the generated-sentence rules.


**Diagram plan (note 52 §D4, verbatim).**

| Id | Diagram | Page(s) | Format | Source kept | Data? |
|---|---|---|---|---|---|
| G1 | Hero: definition with swappable slots → kernel → hash-chained ledger → Lab comparison → results with receipts | README | hand SVG pair `docs/assets/hero-light.svg`, `hero-dark.svg` via `<picture>` | the SVG is the source; notes in `docs/assets/README.md` | no |
| G2 | Mental-model map | concepts | Mermaid flowchart (≤ 8 nodes) | in page | no |
| G3 | Extended component map | architecture | Mermaid flowchart (≤ 25 nodes) | in page | no |
| G4 | One run, step by step | concepts | Mermaid `sequenceDiagram`, participants `hh`, `hh-kernel` (boundary), control driver, gateway, monitor, executor, ledger; messages labelled with the F11 event classes | in page | no |
| G5 | Ledger hash chain and fenced writer | concepts | hand SVG pair `docs/assets/ledger-chain-{light,dark}.svg` (three events: `seq`, `prev_hash` → `hash`, `lease_generation`; a stale writer's rejected append) | SVG | no |
| G6 | Experiment pipeline | how-experiments-work (and the site Method page, B3) | Mermaid flowchart LR, eight stages plus the exploration → selection → confirmation branch | in page; stage labels shared with B3 | no |
| G7 | Documentation map | `docs/README.md` | Mermaid flowchart (reader paths) | in page | no |
| G8 | Result figures (dot-whisker with HF markers, per-task grid, shrinkage, cost) | write-up, how-experiments-work, optionally README | SVG exported by the site generator to `docs/assets/generated/` (`build.py --export-figures`), drift-checked | generator | yes |
| G9 | Social preview / OG image | GitHub settings, site | B3/D2 (GH-5) | — | — |
| G10 | Terminal recording of the quickstart | — | deferred: no stdlib tool; a hand-animated SVG would be unverifiable | — | — |

**Findings index (note 52).**

| finding | claim (note heading) | status |
|---|---|---|
| F1 | The README's pinned bytes are few and exact; everything else is free | VERIFIED |
| F2 | A results-site link above the spine silently disables mutation (m); a reference-style link does not | VERIFIED |
| F3 | A full reader-first README draft passes every README checker with the blocks byte-identical | VERIFIED |
| F4 | Inbound anchors that a rewrite must keep, including one C2 would break | VERIFIED |
| F5 | The JSON-RPC quickstart must stay; a code-only clone runs it; first-build time ranges from under a minute to over ten | VERIFIED |
| F6 | The release-binary route cannot be the README's first step until v0.2.0 ships sibling discovery | VERIFIED |
| F7 | The EX-02 tutorial command works, but nothing a reader can see shows the analysis | VERIFIED |
| F8 | The site rebuild is deterministic locally, but "byte-for-byte equal to the deployed site" is not yet checkable | VERIFIED |
| F9 | README prose and every new page are outside all lexicon scans, and the site lists do not transfer cleanly to docs | VERIFIED |
| F10 | The generated sentences carry internal names a README reader cannot decode | VERIFIED |
| F11 | Diagram facts: what renders where, and what the real run looks like | VERIFIED |
| F12 | `docs/status.md`: what is stale and what must survive the restructure | VERIFIED |
| F13 | CHANGELOG: D2 owns the derivation and checker; C3 owns voice; both forbid fabrication | VERIFIED |
| F14 | Baselines for the closing agent-docs and refresh-repo-docs passes | VERIFIED |
| F15 | Sources the FAQ may use for its non-numeric answers | VERIFIED |

**Requirements (C3).**

| ID | Requirement (normative) | Acceptance · hook · layer | Owner unit |
|---|---|---|---|
| REQ-LC-201 | `README.md` SHALL follow the §D1.1 order: title and one value line; badges; hero; the instrument paragraph ending "not a leaderboard"; `## Why HarnessHarness`; `## What we've measured so far` with the findings block, gloss caption and HF paragraph; `## Try it` (release, `### Try an offline run`, `### Connect a local model`); the spine as "Readiness at a glance"; `## Documentation`; `## Contributing`; `## License`. The `## Try it` release subsection is R8.27's (REQ-LC-207); R8.24 lands the structure with that slot. (per C-28; RV-02) *Basis:* F1, F3; Q-L1; audit W3-1 · *OL:* OL-01, OL-13 · *Source:* note 52 l.1152 · *Aliases:* REQ-LC-001 (merged-with), REQ-LC-214 (merged-with) | `AC-4.3-1` · det+agt · E — build leg: review against §D1.1 with the release subsection slot; checkers green; **verify leg R8.27** · det · E — the `## Try it` release subsection landed (REQ-LC-207) | R8.24 |
| REQ-LC-202 | The README SHALL keep headings producing the anchors `try-an-offline-run`, `connect-a-local-model`, `documentation` and `license`. Any heading with inbound links SHALL be renamed only together with its links in the same commit. *Basis:* F4 · *OL:* OL-13 · *Source:* note 52 l.1153 | `AC-4.3-2` · det · E — Anchor leg (REQ-LC-243) green; inbound-link census unchanged | R8.24 |
| REQ-LC-203 | Until REQ-LC-204 lands, the README outside the spine SHALL NOT contain the byte strings `](https://stevevitali.github.io/HarnessHarness/)`, the inline phase-1 record link (link text `phase-1 execution-surface replay record`, target `docs/results/phase1-execution-surface-replay.md`; literal bytes in the source note) or `**Run a useful task**`. Site and record links elsewhere SHALL use reference-style links. *Basis:* F2 · *OL:* OL-13, OL-24 · *Source:* note 52 l.1154 | `AC-4.3-3` · det · E — `test-check-position.sh` green on the rewritten README; a `grep` outside the spine finds none | R8.19 |
| REQ-LC-204 | `scripts/ci/test-check-position.sh` mutations (no-entry, no-exit, (g), (m) and the head-dirty case) SHALL extract the marked spine block, mutate inside it, re-insert it and assert the failing leg id. A new case SHALL add an inline site link above the spine and expect the checker to stay green while mutation (m) still fails. *Basis:* F2; extends C1 REQ-LC-002/020 · *OL:* OL-24 · *Source:* note 52 l.1155 · *Aliases:* REQ-LC-002 (adopted) | `AC-4.3-4` · det · E — Self-test green; reproducing F2's insertion keeps (m) rejected | R8.19 |
| REQ-LC-205 | The `quickstart` and `quickstart-live` blocks SHALL stay byte-identical to `844f199d`; the checked block keeps the full clone. The code-only (sparse) clone tip SHALL appear in prose outside the markers, in its own fence. `check-quickstart.sh` SHALL be run after the commit. (per Q-L46) *Basis:* F1, F3, F5; C1 REQ-LC-003; E1 REQ-LE-014 · *OL:* OL-13, OL-17 · *Source:* note 52 l.1156 · *Aliases:* REQ-LC-003 (merged-with) | `AC-4.3-5` · det · E — Byte comparison in the run record; `check-quickstart.sh` rc 0 on committed HEAD | R8.24 |
| REQ-LC-206 | The README SHALL NOT promise a source build "in 5 minutes". It SHALL state the first build as a range that links a dated measurement table in getting-started (platform, date, load, cache state); R8.29's clone-timing record governs the numbers: R8.24 states an interim range citing note 52 F5's dated samples, and R8.29 replaces it with the measured range (REQ-LE-129). (per C-26; RV-11) *Basis:* F5; C1 REQ-LC-004 · *OL:* OL-13, OL-22 · *Source:* note 52 l.1157 · *Aliases:* REQ-LC-004 (merged-with), REQ-LD-011 (adopted), REQ-LE-129 (adopted) | `AC-4.3-6` · det · E — build leg: table cites note 52 F5's samples (interim range); **verify leg R8.29** · det · E — the range brackets the clone-timing record's medians and cites it (REQ-LE-129) | R8.24 |
| REQ-LC-207 | The README's "Download a release" subsection SHALL land with or after the v0.2.0 release record (archives carry `hh`, `hh-kernel`, `hh-helper`). It SHALL state what the archive does alone (`hh doctor`, `hh --help`), the `SHA256SUMS` check, the unsigned-macOS and glibc notes (by link), and SHALL link getting-started for the fixture. A marked `quickstart-release` block, if added, SHALL be exercised once per release by a recorded network check, not in per-PR CI. (per Q-L14) *Basis:* F6; D2 F4, REQ-LD-131/133 · *OL:* OL-13, OL-17, OL-18 · *Source:* note 52 l.1158 | `AC-4.3-7` · det · P — Release record shows the block executed on each archive target available | R8.27 |
| REQ-LC-208 | The README findings SHALL be a `<!-- findings:begin -->`…`<!-- findings:end -->` block written by `python3 scripts/site/build.py --readme-findings` from the site-data plain sentences and registered titles and caption. `build.py --check` SHALL fail on drift. *Basis:* F10; B2 REQ-LB-129/130 · *OL:* OL-12, OL-13, OL-23 · *Source:* note 52 l.1159 | `AC-4.3-8` · det · E — Drift mutation fails; README sentences equal the site home's | R8.24 |
| REQ-LC-209 | In the reader set (§D5), a results numeral (a number followed by `%`, "point(s)" or preceded by `$`) SHALL appear only inside a generated marked block. Non-result measurements SHALL cite a dated record. *Basis:* A1 REQ-LA-001; B2 REQ-LB-130 · *OL:* OL-23 · *Source:* note 52 l.1160 · *Alias of* REQ-LE-118 — **merged-with(REQ-LE-118)** (one tokenizer) | `AC-4.3-9` · det · E — `numbers` leg; a mutation inserting "58%" into prose fails | R8.19 |
| REQ-LC-210 | The README HF paragraph SHALL state that HarnessHarness's rates are lower than the board's on the matched tasks, SHALL list the setup differences, SHALL link the FAQ answer and the site's `/external/` page, SHALL carry no HF numeral and SHALL NOT use "replicat*". It SHALL land only after GATE-G43 (LP1) pins the `hh-external-reference/1` record and A3's gap record (landed on the stack suffices for authoring). (per Q-L11; C-01; C-30) *Basis:* F9; A1 CL-18/19, REQ-LA-012; A2 F5–F7 · *OL:* OL-04, OL-11, OL-13 · *Source:* note 52 l.1161 | `AC-4.3-10` · det+agt · E — Lexicon leg; review that the linked FAQ answer exists | R8.24 |
| REQ-LC-211 | The README and the FAQ SHALL carry one non-affiliation sentence that names Anthropic, Ollama, Hugging Face, the Pi and mini-swe-agent authors, the Terminal-Bench maintainers and the HF board's author. Names SHALL be plain text with no logo. *Basis:* E1 F8, F14; REQ-LE-010 · *OL:* OL-20 · *Source:* note 52 l.1162 · *Aliases:* REQ-LE-010 (adopted) | `AC-4.3-11` · det+agt · E — Review; no `<img>` of a vendor mark | R8.24 |
| REQ-LC-212 | README badges SHALL be limited to CI status (GitHub's own badge), crates.io version (added by R8.27 after the v0.2.0 publish, per C-28; RV-02), licence and results site. Each SHALL link its source through reference-style links. Vanity metrics and logo parameters SHALL NOT be used. *Basis:* F2; F6 · *OL:* OL-13, OL-19 · *Source:* note 52 l.1163 | `AC-4.3-12` · det+agt · E — build leg: review; REQ-LC-203 grep; **verify leg R8.27** · det · E — the crates.io badge is added after the publish and links its source | R8.24 |
| REQ-LC-213 | The README hero SHALL be a committed light/dark SVG pair in `docs/assets/` shown through `<picture>` with an `<img>` fallback and alt text of ≤ 300 characters. It SHALL carry no data values, use only token colours and meet REQ-LC-236. *Basis:* F11 · *OL:* OL-02 · *Source:* note 52 l.1164 | `AC-4.3-13` · det+agt · E — `diagrams` leg; GitHub screenshots in both themes | R8.20 |
| REQ-LC-214 | The spine's results-site clause SHALL describe the published phase pages, including the phase-4 held-out confirmation. It SHALL keep every entry state word and the `internal record, not outside-verified` wording. *Basis:* C1 F19 item 7 · *OL:* OL-13, OL-14 · *Source:* note 52 l.1165 · *Alias of* REQ-LC-201 — **merged-with(REQ-LC-201)** | `AC-4.3-14` · det · E — `check-position.sh` both modes | R8.24 |
| REQ-LC-215 | The README first screen (sections 1–5 of §D1.1) SHALL contain no internal ID, typed token, ppm or µ$ (the §D5 rule 3 regex). *Basis:* C1 F20; audit D-a · *OL:* OL-01, OL-13 · *Source:* note 52 l.1166 | `AC-4.3-15` · det · E — `jargon` leg mutation | R8.24 |
| REQ-LC-216 | `docs/status.md` SHALL open with a `## Current state` table dated with its commit (rows: runtime, release and distribution, experiments, results site, dataset, spend, open work and known gaps). Each row SHALL carry a Source column citing committed records, with numbers only from the claims register or generated blocks. *Basis:* F12; C1 REQ-LC-015 · *OL:* OL-14 · *Source:* note 52 l.1167 · *Aliases:* REQ-LC-015 (merged-with) | `AC-4.3-16` · det+agt · D — Review; every source link resolves | R8.19 |
| REQ-LC-217 | `status.md` SHALL keep headings producing the anchors `availability`, `how-to-read-the-evidence` and `replay-and-client-compatibility`. *Basis:* F4 · *OL:* OL-14 · *Source:* note 52 l.1168 | `AC-4.3-17` · det · E — Anchor leg | R8.19 |
| REQ-LC-218 | The dated paragraphs of `status.md` at `844f199d` (L10–38, L94–209) SHALL move byte-identical under `## History` with dated H3 headings. A test SHALL assert the byte identity. The nine stale items (C1 F18) SHALL be corrected only in the current layer. *Basis:* F12 · *OL:* OL-14, OL-24 · *Source:* note 52 l.1169 · *Aliases:* REQ-LC-015 (merged-with; note 57 Part 8.3 "LC-216/218 ← LC-015") | `AC-4.3-18` · det · E — `history` leg; mutation of one moved word fails | R8.19 |
| REQ-LC-219 | MAINTAINING's round-closure sweep SHALL name the status Current state table as updated by each release record and each publication gate. *Basis:* F12 · *OL:* OL-14 · *Source:* note 52 l.1170 | `AC-4.3-19` · agt · D — Review of MAINTAINING | R8.19 |
| REQ-LC-220 | `docs/concepts.md` SHALL follow §D3.1 (outline, diagrams G2, G4, G5, no result numbers, 1,800–2,600 words). Its terms SHALL match glossary shorts. The classes in its sequence diagram SHALL exist in `classes.rs`. *Basis:* F11; audit D-e · *OL:* OL-01, OL-02, OL-16 · *Source:* note 52 l.1171 | `AC-4.3-20` · det · E — Reader-docs and diagram legs; class check | R8.20 |
| REQ-LC-221 | `docs/architecture.md` SHALL keep its substance, be retitled "Architecture", replace its diagram with the extended component map G3 and link concepts for vocabulary. *Basis:* C1 F1; audit D-h · *OL:* OL-02, OL-16 · *Source:* note 52 l.1172 | `AC-4.3-21` · det+agt · E — Review; diagram leg | R8.20 |
| REQ-LC-222 | `docs/tutorial-first-experiment.md` SHALL follow §D3.2. It SHALL label the grades as synthetic teaching sequences and SHALL include the stale-pin refusal step. `check-examples.sh` SHALL verify that its `<!-- examples:tutorial:begin/end -->` block equals the EX-02 card's `run`, with a mutation in `test-check-examples.sh`. *Basis:* F7 · *OL:* OL-16 · *Source:* note 52 l.1173 | `AC-4.3-22` · det · E — `check-examples.sh` both modes; tutorial executed end to end in the run record | R8.20 |
| REQ-LC-223 | The EX-02 test SHALL write the example report JSON to the path in an opt-in environment variable (proposed `HH_EXAMPLE_REPORT`) and SHALL do nothing when it is unset. A regression test SHALL cover both cases. No dependency SHALL be added. *Basis:* F7 · *OL:* OL-16 · *Source:* note 52 l.1174 | `AC-4.3-23` · det · E — `cargo test -p hharness --test r5_29 ex02` with and without the variable | R8.20 |
| REQ-LC-224 | `docs/how-experiments-work.md` SHALL follow §D3.3. Each pipeline stage SHALL name one committed example record. It SHALL include G6 and, once exported, the shrinkage figure. *Basis:* audit D-e, W4-3 · *OL:* OL-02, OL-16 · *Source:* note 52 l.1175 | `AC-4.3-24` · det+agt · D — Review; links resolve | R8.20 |
| REQ-LC-225 | Any §8.8 statement in a reader doc SHALL be quoted byte-exact in a marked block naming its packet path and JSON pointer. A check SHALL compare the quote with the packet field. *Basis:* B2 F12; handoff §2 · *OL:* OL-12, OL-24 · *Source:* note 52 l.1176 | `AC-4.3-25` · det · E — Mutation of one word in a quote fails | R8.19 |
| REQ-LC-226 | `docs/reproduce-results.md` SHALL follow §D3.4. It SHALL name each step's procedure class and SHALL be executed from a clean full clone in its ticket, with outputs recorded. *Basis:* F8; CONVENTIONS · *OL:* OL-16, OL-22 · *Source:* note 52 l.1177 | `AC-4.3-26` · det · E — Run record with every command, output and timestamp | R8.28 |
| REQ-LC-227 | Until the S2 source-commit fix and a committed deploy record (commit plus public-profile tree sha256) exist, the reproduce guide SHALL claim local determinism only, not equality with the deployed site. B4 SHALL provide the deploy record. *Basis:* F8; audit S2 · *OL:* OL-10, OL-16 · *Source:* note 52 l.1178 | `AC-4.3-27` · det · E — Guide text; once present, a recorded equality check | R8.28 |
| REQ-LC-228 | `docs/glossary.md` SHALL hold prose plus the generated `<!-- glossary:begin/end -->` block from `scripts/glossary.json`, with `g-<id>` anchors matching the site. The entry set SHALL be extended to §D3.5's list, including the two senses of "slot". *Basis:* B2 F13, REQ-LB-123/126 · *OL:* OL-12, OL-16 · *Source:* note 52 l.1179 | `AC-4.3-28` · det · E — `build.py --check`; every docs glossary link resolves | R8.20 |
| REQ-LC-229 | `docs/faq.md` SHALL answer §D3.6's questions in ≤ 150 words each with ≥ 1 committed source. Numbers SHALL come only from generated blocks. The Claude Code answer SHALL carry REQ-LE-008's disclosure and present Claude Code only as a user-supplied, user-credentialed harness. The credential answer SHALL follow REQ-LE-002. (per Q-L17) *Basis:* F15; E1 F8, F2 · *OL:* OL-16, OL-20, OL-21 · *Source:* note 52 l.1180 · *Alias of* REQ-LE-110 — **merged-with(REQ-LE-110)** (answer notes route to the FAQ) | `AC-4.3-29` · det+agt · E — Review; lexicon and numbers legs | R8.24 |
| REQ-LC-230 | The dated write-up SHALL live at `docs/results/YYYY-MM-DD-first-results.md`, published with and dated at the GATE-G45 (LAUNCH) signature: the filename and dateline are set by a dating-only commit merged by the operator after the signature (HUMAN-H25), on which L-4 is re-run for the write-up and L-9 CI runs; that commit becomes the launch commit of record (per RV-13; per Q-L69). It SHALL be living until that gate and historical after it, SHALL follow §D3.7 and SHALL be listed in the results README and the mode map. (per Q-L48) *Basis:* audit W8-3 · *OL:* OL-03, OL-21, OL-23 · *Source:* note 52 l.1181 · *Alias of* REQ-LE-107 — **merged-with(REQ-LE-107)** | `AC-4.3-30` · det · E — E2 claims-traceability audit: zero untraced numerals | R8.28 |
| REQ-LC-231 | Every new reader page's first paragraph SHALL state its audience and outcome. The tutorial and reproduce pages SHALL carry a "last executed: <date> at <commit>" line set by the ticket that ran them. *Basis:* §D3 · *OL:* OL-01 · *Source:* note 52 l.1182 | `AC-4.3-31` · agt · D — Review | R8.19 |
| REQ-LC-232 | `docs/README.md`'s mode map SHALL list every new page, `docs/style.md`, `docs/assets/` (living; `generated/` generated) and the write-up. *Basis:* C1 REQ-LC-023 · *OL:* OL-15 · *Source:* note 52 l.1183 · *Aliases:* REQ-LC-023 (merged-with) | `AC-4.3-32` · det · E — Mode-map completeness check | R8.31 |
| REQ-LC-233 | The `docs/README.md` reader sections (C2 F12) SHALL link the new pages. The maintainer section SHALL keep a heading literally titled "How documentation changes". *Basis:* F4; C2 F12 · *OL:* OL-01, OL-15 · *Source:* note 52 l.1184 | `AC-4.3-33` · det · E — Anchor leg; `check-position`/`check-trace` nav literals green | R8.24 |
| REQ-LC-234 | Diagrams G1–G8 SHALL be produced in the formats and locations of §D4. G9 SHALL be owned by B3/D2. G10 SHALL stay deferred. *Basis:* F11; audit D-f · *OL:* OL-02 · *Source:* note 52 l.1185 · *Aliases:* REQ-LC-026 (merged-with) | `AC-4.3-34` · det · E — Inventory in `docs/assets/README.md` | R8.20 |
| REQ-LC-235 | Every Mermaid block SHALL be `flowchart`, `graph` or `sequenceDiagram` and SHALL carry `accTitle:` and `accDescr`. It SHALL use no `click`, `href` or `%%{init`, SHALL stay within its node budget and SHALL be followed by a visible text description. *Basis:* F11 · *OL:* OL-02 · *Source:* note 52 l.1186 | `AC-4.3-35` · det · E — `diagrams` leg mutations | R8.20 |
| REQ-LC-236 | Every committed SVG SHALL parse as XML and carry `role="img"`, `<title>` and `<desc>`. It SHALL contain no script, foreignObject, event attribute or external reference. Its colours SHALL be a subset of `tokens.css` for its theme, it SHALL be ≤ 60 KB and it SHALL ship as a light/dark pair. *Basis:* F11; C1 REQ-LC-026 · *OL:* OL-02 · *Source:* note 52 l.1187 · *Aliases:* REQ-LC-026 (merged-with; note 57 Part 8.3 "LC-234/236 ← LC-026") | `AC-4.3-36` · det · E — `diagrams` leg mutations | R8.20 |
| REQ-LC-237 | `check-reader-docs.sh` SHALL implement the `diagrams` leg (REQ-LC-235/236). The leg's limits SHALL be documented. Each diagram's GitHub render in both themes SHALL be screenshot in its ticket's run record. *Basis:* F11 · *OL:* OL-02, OL-24 · *Source:* note 52 l.1188 | `AC-4.3-37` · det+agt · E — Self-test; screenshots present | R8.19 |
| REQ-LC-238 | Data-bearing figures in docs SHALL be exported by the site generator into `docs/assets/generated/` and drift-checked. They SHALL never be hand-drawn. *Basis:* F11; CC1 · *OL:* OL-02, OL-23 · *Source:* note 52 l.1189 | `AC-4.3-38` · det · E — `build.py --check` covers the directory; mutation fails | R8.20 |
| REQ-LC-239 | `docs/style.md` (living) SHALL carry §D5 rules 1–12 and SHALL be linked from `docs/README.md`, `docs/AGENTS.md` and CONTRIBUTING's documentation row (without disturbing `check-contributing` pins). *Basis:* §D5 · *OL:* OL-01 · *Source:* note 52 l.1190 | `AC-4.3-39` · det+agt · E — `check-contributing.sh` both modes; review | R8.19 |
| REQ-LC-240 | `claims-lexicon.json` SHALL gain a curated `docs_banned` list (the equivalence, no-worse, ranking and HF-replication forms of §D1.3). `banned`, `record_banned` and `docs_banned` SHALL apply to the §D5 reader set, which excludes CONTRIBUTING and frozen or historical files. The list is decided by ADR-0462 and recorded by Appendix F F-08 (R8.10); R8.19 creates it. (per Q-L47; RV-25) *Basis:* F9; C1 REQ-LC-022; B2 F2 · *OL:* OL-12, OL-21, OL-24 · *Source:* note 52 l.1191 · *Aliases:* REQ-LC-022 (merged-with), REQ-LB-110 (adopted) | `AC-4.3-40` · det · E — `lexicon` leg mutation per list; `test-check-contributing.sh` unchanged-green | R8.19 |
| REQ-LC-241 | `check-reader-docs.sh` SHALL implement the `jargon` leg over the README first screen and each reader page's first paragraph. *Basis:* §D5 rule 3 · *OL:* OL-01, OL-13 · *Source:* note 52 l.1192 | `AC-4.3-41` · det · E — Mutation inserting "GATE-G39" in the first paragraph fails | R8.19 |
| REQ-LC-242 | `check-reader-docs.sh` SHALL implement the `commands` leg. Every `hh <noun> [<verb>]` in the reader set SHALL exist in the CLI dispatch (reusing `check-contributing.sh`'s parser), every `scripts/…` path SHALL exist, and every `cargo test -p P --test T` SHALL name an existing test target. *Basis:* F7; C1 F8 · *OL:* OL-01, OL-17 · *Source:* note 52 l.1193 | `AC-4.3-42` · det · E — Mutation with `hh experiment launch` fails | R8.19 |
| REQ-LC-243 | The anchor leg (C1 REQ-LC-017) SHALL cover the reader set and the inbound anchors of F4. *Basis:* F4 · *OL:* OL-01, OL-24 · *Source:* note 52 l.1194 · *Aliases:* REQ-LC-017 (merged-with) | `AC-4.3-43` · det · E — Mutated anchor fails | R8.19 |
| REQ-LC-244 | Capability claims in reader docs SHALL link a committed record and name its evidence class exactly. Result claims SHALL link their site block and packet. *Basis:* §D5 rule 5; docs/AGENTS.md · *OL:* OL-23, OL-24 · *Source:* note 52 l.1195 | `AC-4.3-44` · det+agt · E — Review checklist; E2 audit | R8.19 |
| REQ-LC-245 | Reader docs SHALL follow §D5 rule 7 (no promotion). A1's do-not-claim list SHALL be enforced in review for every page. *Basis:* A1 do-not-claim; brief §6 · *OL:* OL-23, OL-24 · *Source:* note 52 l.1196 | `AC-4.3-45` · det+agt · E — Review; lexicon leg | R8.19 |
| REQ-LC-246 | Reader docs SHALL NOT edit, paraphrase-as-requirement or link stubs of the frozen corpus. Corrections SHALL appear as current-state statements that cite the superseding record. *Basis:* §D5 rule 11; C2 REQ-LC-114 · *OL:* OL-15, OL-24 · *Source:* note 52 l.1197 | `AC-4.3-46` · det · E — `check-relocations.sh [living]`; `git diff --stat` touches no frozen file | R8.19 |
| REQ-LC-247 | `CHANGELOG.md` `[0.2.0]` SHALL follow §D6 (one owning ticket: D2's R8.25 (R8-CHANGELOG); section order; plain first clause; trailing ids; no fabrication; verbatim classes). *Basis:* F13; D2 REQ-LD-134/135 · *OL:* OL-18 · *Source:* note 52 l.1198 · *Alias of* REQ-LD-134 — **adopted** (same owner R8.25 (C-27)) | `AC-4.3-47` · det+agt · E — `check-changelog.sh`; review | R8.25 |
| REQ-LC-248 | The `[Unreleased]` 2026-10-27/28 availability notes SHALL move verbatim under `[0.1.0]` as "Post-release availability notes". No word of `[0.1.0]` SHALL change. *Basis:* F13 · *OL:* OL-18 · *Source:* note 52 l.1199 | `AC-4.3-48` · det · E — Byte comparison of the moved text | R8.25 |
| REQ-LC-249 | The cold-reader acceptance SHALL follow §D7.1 (public URLs only, budget, eleven questions, must-not list, blind grader, three sessions, pass rule, re-run trigger) with build-harness subagents as readers (no paid API) and SHALL be recorded as `docs/build/reports/launch/<date>-cold-reader.json`; one human reader is recorded separately as `human-completed`. (per C-04; Q-L49) *Basis:* audit W9-2; T7 · *OL:* OL-22 · *Source:* note 52 l.1200 · *Alias of* REQ-LE-125 — **merged-with(REQ-LE-125)** (with REQ-LE-126/127) | `AC-4.3-49` · det+agt · P — Record present and passed; cited by GATE-G45 (LAUNCH) | R8.32 |
| REQ-LC-250 | The §D7.3 human checklist SHALL be completed and signed in the GATE-G45 (LAUNCH) readout. *Basis:* §D7.3 · *OL:* OL-01, OL-02, OL-22 · *Source:* note 52 l.1201 | `AC-4.3-50` · agt · D — Readout signature | GATE-G45 |
| REQ-LC-251 | The closing agent-docs refresh SHALL apply §D8 items 1–2 to `AGENTS.md` and `docs/AGENTS.md`. `check-agent-docs-freshness.sh` SHALL report 0 issues. *Basis:* F14; C2 REQ-LC-124 · *OL:* OL-24 · *Source:* note 52 l.1202 | `AC-4.3-51` · det · E — Detector output in the run record | R8.31 |
| REQ-LC-252 | A `refresh-repo-docs` full audit over the reader set SHALL run last. Its detector SHALL report 0 broken references in living reader docs, and every stale suspect SHALL be dispositioned in the report. *Basis:* F14 · *OL:* OL-01, OL-22 · *Source:* note 52 l.1203 | `AC-4.3-52` · det · E — Findings ledger and detector JSON in the run record | R8.31 |
| REQ-LC-253 | Reader-docs tickets SHALL follow the §D9 order and dependencies as registered: after R8.7 (DOC8.b); the README and FAQ (R8.24) after the batch-1 records have landed on the stack (R8.23) and A3's records exist; the release subsection after v0.2.0 (R8.27); the closing refresh (R8.31) last. "Landed on the stack" suffices for authoring; only public-URL work waits for a merge checkpoint. (per C-30; C-12) *Basis:* §D9; C2 REQ-LC-120 · *OL:* OL-07, OL-15 · *Source:* note 52 l.1204 | `AC-4.3-53` · det · E — Manifest order | GATE-G40 |
| REQ-LC-254 | `docs/getting-started.md` SHALL gain `## How long the first build takes` (dated measurement table), the two clone paths (REQ-LE-014), the v0.2.0 release text (REQ-LD-116/133; written by R8.27 after the publish, per C-28; RV-02) and a link to the tutorial. It SHALL fix the crates.io hedge (C1 REQ-LC-024) and keep the `examples` block byte-identical. *Basis:* F5; E1 F15; D2 · *OL:* OL-13, OL-17, OL-18 · *Source:* note 52 l.1205 · *Aliases:* REQ-LC-024 (merged-with), REQ-LE-014 (adopted) | `AC-4.3-54` · det · E — build leg: `check-examples.sh` both modes; anchor leg; build-time table and two clone paths with interim samples; **verify leg R8.27** · det · E — release facts after publish (C-28); **verify leg R8.29** · det · E — measured ranges (C-28) | R8.19 |
| REQ-LC-255 | `docs/results/README.md` SHALL gain a plain summary above its tables that links the site phase pages, the write-up and the gap analysis, adopting C1 REQ-LC-016. *Basis:* C1 F19 · *OL:* OL-03, OL-14 · *Source:* note 52 l.1206 · *Aliases:* REQ-LC-016 (merged-with) | `AC-4.3-55` · agt · D — Review; GitHub render shows one table per section | R8.19 |
| REQ-LC-256 | The `docs/evidence.md` [results-site] and [config-sweep] card copy SHALL be updated by the C3 status ticket within C1 REQ-LC-019's pins. *Basis:* C1 F19 · *OL:* OL-09, OL-14 · *Source:* note 52 l.1207 · *Aliases:* REQ-LC-019 (merged-with) | `AC-4.3-56` · det · E — `check-position.sh`, `check-site.sh` both profiles, `test-check-position.sh` | R8.19 |
| REQ-LC-257 | "Winner's curse" SHALL NOT appear on any surface. The concept SHALL be named "selection optimism" or described as "the exploratory estimate was optimistic, as the design predicted". (per Q-L9; C-33) *Basis:* F9; C1 F10 · *OL:* OL-12, OL-21 · *Source:* note 52 l.1208 | `AC-4.3-57` · det · E — `docs_banned` includes "winner" | R8.19 |
| REQ-LC-258 | Reader docs that state a result (status, FAQ, write-up, how-experiments-work) SHALL do so through generated marked blocks `<!-- result:<id>:begin/end -->` filled from site-data sentences and drift-checked, never through free text. *Basis:* B2 REQ-LB-130; A1 REQ-LA-001 · *OL:* OL-12, OL-23 · *Source:* note 52 l.1209 | `AC-4.3-58` · det · E — `build.py --check` drift mutation; `numbers` leg | R8.19 |

<a id="s5"></a>
## 5. Product surface and release

The product's first touch: human help without a kernel, kernel discovery beside the `hh` binary, a minimal human rendering, and a v0.2.0 release (archives and crates) that contains what the docs describe (Q-L4 "v0.2.0 + crates"). All CLI work stays in `hh-cli` (K-2); every external act is agent-with-confirm (Q-L8) under GATE-G44.

<a id="s5-1"></a>
### 5.1 CLI and release ground truth (D1)

**Source:** [note 53](research/53_cli-release-ground-truth.md) (D1). At `844f199d`: bare `hh`, `hh help`, `hh --help` and `hh -h` return a JSON `invocation_error` (exit 64) without spawning a kernel, while every other `--help` placement spawns the kernel first and is then ignored or rejected (F1, F2); kernel resolution is `--kernel-cmd` → `HH_KERNEL_CMD` → bare `hh-kernel` on `PATH`, with no sibling lookup and no support for paths with spaces (F3); the surface is 24 nouns and 77 dispatch arms with `json`, `jsonl` and a minimal `human` mode (F4), and the help/usage path, `run()` and spawn failure have no tests (F5). `hh run start` on the offline fixture ends `stop_reason: format_failure`, so the JSON-RPC quickstart stays (F7). A debug CLI+kernel build took 10 min 37 s on a loaded host (F8). `release.yml` builds three binaries on four targets, its only run failed, and the notes call an unsigned list "signed" (F9). crates.io holds 49 crates at 0.1.0 published from `eb7611d8` rather than the tag; `hharness-runner` is unpublished (F10); `publish-order.sh` phase 3 stops a re-publish (F11); the boundary schema changed since v0.1.0, so 0.2.0 is the correct semver step (F12). GitHub detects the licence as "Other" because `LICENSE-APACHE` is not the Apache-2.0 text (F16); 315 of 323 remote branches are merged by ancestry, 7 are not (F18). Most D1 candidates are adopted by D2's ids (merged-with; note 57 Part 8.3).

**Findings index (note 53).**

| finding | claim (note heading) | status |
|---|---|---|
| F1 | Bare `hh`, `hh help`, `hh --help` and `hh -h` return a JSON `invocation_error` (exit 64) without spawning a kernel; nothing else gets that far | VERIFIED |
| F2 | Any other `--help` placement spawns the kernel first, and is then ignored or rejected | VERIFIED |
| F3 | Kernel resolution is `--kernel-cmd` → `HH_KERNEL_CMD` → bare `hh-kernel` on `PATH`; there is no sibling lookup, and paths containing spaces break | VERIFIED |
| F4 | The command surface: 24 nouns and 77 dispatch arms; the only output modes are `json`, `jsonl` and a minimal `human` | VERIFIED |
| F5 | Tests: the help/usage path, `run()` and spawn failure have no tests; the human-format prefix, the `config explain` layers and the exit-class table do | VERIFIED |
| F6 | The result envelope and exit-class contract, and which failures are typed | VERIFIED |
| F7 | `hh run start` against the offline fixture finishes with `stop_reason: format_failure`, not the quickstart's `completed` | VERIFIED |
| F8 | Build timing at `844f199d`: 10 min 37 s wall for `cargo build -p hharness-cli -p hharness-kernel` on a heavily loaded host | VERIFIED |
| F9 | Release machinery: `release.yml` builds 3 binaries on 4 targets; its only run failed; the release notes call an unsigned list "signed" | VERIFIED |
| F10 | crates.io: 49 crates at 0.1.0, published from `eb7611d8` rather than the tag; `hharness-runner` is unpublished | VERIFIED |
| F11 | Publish tooling: the publish set and order derive cleanly, but phase 3 stops a re-publish; the metadata checker enforces the version bump on 419 path deps | VERIFIED |
| F12 | Changes since `v0.1.0`: the boundary schema changed and a public field was added, so 0.2.0 (breaking in 0.x) is the correct semver step | VERIFIED for the diff facts; the semver judgement is inference on top of them |
| F13 | v0.2.0 version bump: risks from hard-coded `0.1.0` literals, and the rate-limit arithmetic | PARTIALLY VERIFIED |
| F14 | Binaries: 44 bin targets now, 24 added since `v0.1.0`; the experiment apparatus is built from source at a commit, not taken from release archives | VERIFIED |
| F15 | CHANGELOG sources: the CHANGELOG stops at 0.1.0; BUILD_INDEX has 185 rows for rounds 5–7, whose columns drift across rounds | VERIFIED |
| F16 | Licence detection: GitHub says "Other" because `LICENSE-APACHE` is not the Apache-2.0 text; dual-file layout alone does not cause it | VERIFIED |
| F17 | GitHub repository settings and community files |  |
| F18 | Branches: 323 remote branches; 315 non-`main` branches are merged by ancestry and 7 are not, of which 6 had merged PRs | VERIFIED |

**Requirements (D1).**

| ID | Requirement (normative) | Acceptance · hook · layer | Owner unit |
|---|---|---|---|
| REQ-LD-001 | `hh help`, `hh --help`, `hh -h`, bare `hh`, `hh <noun> --help` and `hh <noun> <verb> --help` are answered before any kernel spawn and print human help covering every dispatched noun. *Basis:* F1, F2, F4 · *OL:* OL-17 · *Source:* note 53 l.297 · *Alias of* REQ-LD-101 — **merged-with(REQ-LD-101)** | `AC-5.1-1` · det · E — A new `hh-cli` test drives `run()` with an unresolvable kernel command and asserts a help outcome and no spawn attempt; it fails on `844f199d` | R8.4 |
| REQ-LD-002 | `--help` anywhere in argv never executes or partially executes a command. An ignored `--help` is a defect. *Basis:* F2 (`SWITCHES` L339–347, never read) · *OL:* OL-17 · *Source:* note 53 l.298 · *Alias of* REQ-LD-102 — **merged-with(REQ-LD-102)** | `AC-5.1-2` · det · E — A test with an in-process boundary asserts no boundary call when `--help` follows a verb | R8.4 |
| REQ-LD-003 | The help path's exit class and stdout/stderr channel are specified per TTY/non-TTY. Unknown commands, flags and formats keep `invocation_error`/64 with the typed record. *Basis:* F5, F6; ADR-0169 D1/D2; K-3 · *OL:* OL-17 · *Source:* note 53 l.299 · *Alias of* REQ-LD-101 — **merged-with(REQ-LD-101)** | `AC-5.1-3` · det · E — The existing tests at L557 and L575 stay green; a new TTY/non-TTY help test | R8.4 |
| REQ-LD-004 | Kernel resolution order is `--kernel-cmd` → `HH_KERNEL_CMD` → `hh-kernel` beside `current_exe()` → `hh-kernel` on `PATH`. A failure is `infrastructure_failure` whose remedy names every location tried. *Basis:* F3; audit W5-2 · *OL:* OL-17 · *Source:* note 53 l.300 · *Alias of* REQ-LD-107 — **merged-with(REQ-LD-107)** | `AC-5.1-4` · det · E — A test with an injectable resolver covers each step and the failure remedy text | R8.4 |
| REQ-LD-005 | A discovered or configured kernel path is spawned as a single program path. Whitespace splitting is limited to an explicit, documented form or removed, and a path containing a space works. *Basis:* F3 (`boundary.rs` L129–136; executed failure) · *OL:* OL-17 · *Source:* note 53 l.301 · *Alias of* REQ-LD-108 — **merged-with(REQ-LD-108)** | `AC-5.1-5` · det · E — A test spawns a kernel symlinked under a directory containing a space | R8.4 |
| REQ-LD-006 | `hh config explain` and the `InstrumentRecord` report the resolved kernel command and its source layer. The pinned test `config_explain_renders_layered_precedence` is updated deliberately (additive per K-3). *Basis:* F3 · *OL:* OL-17 · *Source:* note 53 l.302 · *Alias of* REQ-LD-109 — **merged-with(REQ-LD-109)** | `AC-5.1-6` · det · E — The updated test asserts the discovered layer; `instrument_record` asserts the resolved value | R8.4 |
| REQ-LD-007 | The two spawned-process CLI tests locate `hh-kernel` through Cargo's target directory (honouring `CARGO_TARGET_DIR`) or `CARGO_BIN_EXE`-equivalent wiring, and any build fallback uses package `hharness-kernel`. *Basis:* F5 (69/71 under a custom target dir; `cargo pkgid hh-kernel` error) · *OL:* OL-17, OL-24 · *Source:* note 53 l.303 · *Alias of* REQ-LD-113 — **merged-with(REQ-LD-113)** | `AC-5.1-7` · det · E — `CARGO_TARGET_DIR=/tmp/x cargo test -p hharness-cli` passes with no pre-built kernel at `./target` | R8.4 |
| REQ-LD-008 | If a richer `human` rendering lands, `json`/`jsonl` output stays byte-identical, `n/a{reason}` renders distinctly (ADR-0169 D2), and the TTY tests' parse of the final result record is preserved or replaced deliberately. *Basis:* F4, F5 · *OL:* OL-17 · *Source:* note 53 l.304 · *Alias of* REQ-LD-112 — **merged-with(REQ-LD-112)** | `AC-5.1-8` · det · E — All 95 current CLI tests pass; a new human-render golden | R8.4 |
| REQ-LD-009 | `version` and `doctor` honour `--format`, or reject it with a typed `invocation_error`, instead of silently ignoring it. *Basis:* F4 (`resolve_format(None, …)` at L2974/L2996) · *OL:* OL-17 · *Source:* note 53 l.305 · *Alias of* REQ-LD-110 — **merged-with(REQ-LD-110)** | `AC-5.1-9` · det · E — A test asserts `doctor --format json` on a TTY emits bare JSON | R8.4 |
| REQ-LD-010 | The documented quickstart either keeps the JSON-RPC block or provides a CLI path that reaches `stop_reason: completed` on the offline fixture. A text-prompt `hh run start` on the current fixture is not presented as equivalent. *Basis:* F7 · *OL:* OL-13, OL-17 · *Source:* note 53 l.306 | `AC-5.1-10` · det · E — `check-quickstart.sh` (committed HEAD) green with the chosen block | R8.24 |
| REQ-LD-011 | The build-time warning in the README and getting-started states a measured range and leads with release binaries; the range brackets the medians of R8.29's clone-timing record (the note's 7.5–10.6 min debug CLI+kernel on an M3 Pro, the higher under load, is an interim data point). (per C-26) *Basis:* F8; audit §1.4 · *OL:* OL-13, OL-17 · *Source:* note 53 l.307 · *Alias of* REQ-LC-206 — **adopted** (refines REQ-LC-206: leads with release binaries; README and getting-started; its interim numerals superseded-by(REQ-LE-129) (C-26); merged-with in v0.1, changed at O2, RV-11) | `AC-5.1-11` · det+agt · D — docs review and the trace NR leg against R8.29's clone-timing record (per RV-11) | R8.29 |
| REQ-LD-020 | The workspace version is bumped to `0.2.0` in `[workspace.package]`, with every intra-workspace normal/build `path` dependency `req` updated in the same change. `check-publish-metadata.sh` passes at 0.2.0. *Basis:* F11, F12 · *OL:* OL-18 · *Source:* note 53 l.308 · *Alias of* REQ-LD-121 — **merged-with(REQ-LD-121)** | `AC-5.1-12` · det · E — `bash scripts/check-publish-metadata.sh` → `OK … at v0.2.0` | R8.26 |
| REQ-LD-021 | The bump is validated by the workspace test suite at 0.2.0 in a scratch worktree before tagging. Any hard-coded `0.1.0` identity that fails is fixed at its source; doctor and identity checks are never suppressed (ADR-0332). *Basis:* F13 · *OL:* OL-18, OL-24 · *Source:* note 53 l.309 · *Alias of* REQ-LD-122 — **merged-with(REQ-LD-122)** | `AC-5.1-13` · det · E — Recorded `cargo test --workspace` counts at the bumped commit | R8.26 |
| REQ-LD-022 | `publish-order.sh` gains an ownership- and version-aware availability mode: owned by this project at an older version passes, otherwise or if the version exists it stops (exit 3). Its self-test covers both, and its User-Agent URL names `HarnessHarness`. *Basis:* F11; MAINTAINING.md L48–52 · *OL:* OL-18 · *Source:* note 53 l.310 · *Alias of* REQ-LD-126 — **merged-with(REQ-LD-126)** | `AC-5.1-14` · det · E — build leg: `scripts/ci/test-…` self-test with stubbed answers; **verify leg R8.26** · det · E — a real `--check-only` run passes at 0.2.0 | R8.5 |
| REQ-LD-023 | `cargo publish --workspace --dry-run` over the 50-crate set at 0.2.0 passes on a committed tree before the operator publish. *Basis:* F11 · *OL:* OL-18 · *Source:* note 53 l.311 · *Alias of* REQ-LD-128 — **merged-with(REQ-LD-128)** | `AC-5.1-15` · det · E — Recorded dry-run output | R8.26 |
| REQ-LD-024 | The publish set is 50 crates, including the new `hharness-runner`. The CHANGELOG, status and docs say 50, not 49, for 0.2.0. *Basis:* F10, F11 · *OL:* OL-18 · *Source:* note 53 l.312 · *Alias of* REQ-LD-130 — **merged-with(REQ-LD-130)** | `AC-5.1-16` · det · E — build leg: grep of the living docs (50 for 0.2.0); **verify leg R8.27** · det · P — crates.io API verification of 50 × `0.2.0` after publish | R8.5 |
| REQ-LD-025 | Crate metadata `repository` points at `https://github.com/SteveVitali/HarnessHarness` and `homepage` at the results site before publishing 0.2.0. (per Q-L50) *Basis:* F10 · *OL:* OL-18, OL-19 · *Source:* note 53 l.313 · *Alias of* REQ-LD-123 — **merged-with(REQ-LD-123)** | `AC-5.1-17` · det · E — `cargo metadata` check in `check-publish-metadata.sh` | R8.5 |
| REQ-LD-026 | The crates.io publish is an agent-with-confirm act (Q-L8) executed by the agent under the GATE-G44 per-act confirmation, with a recorded command list, expected pacing (about 1/min after a burst of 30), and per-crate post-verification through the crates.io API, recorded like the v0.1.0 launch record. (per Q-L66) *Basis:* F10, F13; launch record · *OL:* OL-18 · *Source:* note 53 l.314 · *Alias of* REQ-LD-129 — **merged-with(REQ-LD-129)** | `AC-5.1-18` · det · P — A committed release record listing 50 × 200 with `0.2.0` in `versions[]` | R8.27 |
| REQ-LD-027 | Before tagging `v0.2.0`, a `workflow_dispatch` dry run of `release.yml` at the release commit succeeds on all 4 targets and is recorded. The tag run's release job is then verified end to end. *Basis:* F9 (only run failed; fix unexercised) · *OL:* OL-18 · *Source:* note 53 l.315 · *Alias of* REQ-LD-137 — **merged-with(REQ-LD-137)** | `AC-5.1-19` · det · P — `gh run view` records for the dispatch and tag runs | R8.27 |
| REQ-LD-028 | Release notes come from the CHANGELOG section for the version, not a fixed string, and make no "signed" claim unless signing exists (any signing mechanism needs its own ADR). *Basis:* F9 · *OL:* OL-18, OL-24 · *Source:* note 53 l.316 · *Alias of* REQ-LD-135 — **merged-with(REQ-LD-135)** | `AC-5.1-20` · det · E — build leg: a grep of `release.yml`; notes-extraction test over the CHANGELOG; **verify leg R8.27** · det · P — the release body equals the CHANGELOG section | R8.5 |
| REQ-LD-029 | The v0.2.0 binary set is `hh`, `hh-kernel`, `hh-helper`, recorded by the v0.2.0 release ADR (expected ADR-0459) superseding ADR-0380 (c) for v0.2.0; no musl `hh-cell-relay` assets are added. (per Q-L14) *Basis:* F14 · *OL:* OL-18 · *Source:* note 53 l.317 · *Alias of* REQ-LD-132 — **merged-with(REQ-LD-132)** | `AC-5.1-21` · det · E — ADR present; `release.yml` staging list equals the ADR set | R8.5 |
| REQ-LD-030 | `CHANGELOG.md` gains a `[0.2.0] — <UTC date>` section for rounds 5–7. Every bullet is derived from manifest plus BUILD_INDEX rows and cites ticket IDs. Gate, human, reconcile and docs rows are summarised as process records, and evidence classes and spend are copied verbatim. *Basis:* F15; audit W6-3 · *OL:* OL-18 · *Source:* note 53 l.318 · *Alias of* REQ-LD-134 — **merged-with(REQ-LD-134)** | `AC-5.1-22` · det+agt · E — A script or recorded procedure reproduces the candidate bullet list from the two files; a reviewer checks the citations | R8.25 |
| REQ-LD-031 | The CHANGELOG and getting-started state that mixed-version `hh`/`hh-kernel` pairs are unsupported (schema hash changed since 0.1.0). *Basis:* F12 · *OL:* OL-18 · *Source:* note 53 l.319 · *Alias of* REQ-LD-133 — **merged-with(REQ-LD-133)** | `AC-5.1-23` · det+agt · E — Docs review; optionally a test of a schema-hash mismatch refusal | R8.25 |
| REQ-LD-032 | `docs/status.md` Availability is updated from crates.io and GitHub API reads at release time. Stale "publication is incomplete" text moves under dated history (coordinate with C1/C3). *Basis:* F10; audit D-b · *OL:* OL-14, OL-18 · *Source:* note 53 l.320 | `AC-5.1-24` · det · P — `check-living-docs.sh`; an API transcript in the release record | R8.27 |
| REQ-LD-040 | `LICENSE-APACHE` contains the verbatim Apache License 2.0 text (Q-L15 "Restore canonical", re-recorded as LIC-1 in GATE-G40's readout). GitHub's licence API then reports a recognised SPDX id. (per Q-L15; C-17) *Basis:* F16 · *OL:* OL-19, OL-20 · *Source:* note 53 l.321 · *Alias of* REQ-LD-125 — **merged-with(REQ-LD-125)** | `AC-5.1-25` · det · E — build leg: a word-diff against apache.org text gives 0; **verify leg R8.27** · det · P — `gh api repos/…/license` on the merged `main` → `spdx_id` not `NOASSERTION` | R8.5 |
| REQ-LD-041 | Published crates carry the licence texts (per-crate files or an include rule), unless the operator records otherwise. *Basis:* F10 (no LICENSE in the 0.1.0 tarball) · *OL:* OL-19, OL-20 · *Source:* note 53 l.322 · *Alias of* REQ-LD-124 — **merged-with(REQ-LD-124)** | `AC-5.1-26` · det · E — `cargo package --list -p hharness-cli` shows the licence files | R8.5 |
| REQ-LD-042 | GitHub settings changes run as agent-with-confirm acts (Q-L8), each with its exact command and a confirmation record: homepage → results site; Discussions enabled; topics added; `deleteBranchOnMerge` left off pending verification against the chain-merge tooling (Q-L52: GH-7 recorded `not_run{pending_chain_tooling_verification}` with owner and trigger, routed by CAP8.2; RV-10); secret scanning and push protection enabled before launch (Q-L18). The social preview upload is an operator web-UI step with a recorded result. (per Q-L18; Q-L52) *Basis:* F17 · *OL:* OL-19 · *Source:* note 53 l.323 · *Alias of* REQ-LD-151 — **merged-with(REQ-LD-151)** | `AC-5.1-27` · det · P — `gh repo view`/`gh api` after-state transcript per act | R8.27 |
| REQ-LD-043 | The stale-branch deletion list is generated at the gate: remote branches that are ancestors of `origin/main`, minus `main`, minus branches backing an active worktree or open PR. Unmerged branches with unique commits are listed separately for per-branch operator decision. *Basis:* F18 · *OL:* OL-19 · *Source:* note 53 l.324 · *Alias of* REQ-LD-153 — **merged-with(REQ-LD-153)** | `AC-5.1-28` · det · P — The list is regenerated from `git branch -r --merged` and API reads at gate time; a post-deletion branch count | R8.27 |
| REQ-LD-044 | `good first issue` seeds (8–12) are drafted as text for operator confirmation before any `gh issue create`. Labels reuse the existing set (`good first issue`, `help wanted`, `documentation`, `accessibility`), and new labels — including the triage labels `claims`, `reproduce`, `launch-feedback`, `needs-triage` — are listed explicitly. (per Q-L61) *Basis:* F17 · *OL:* OL-19 · *Source:* note 53 l.325 · *Alias of* REQ-LD-155 — **merged-with(REQ-LD-155)** | `AC-5.1-29` · agt · D — build leg: draft file reviewed; **verify leg R8.27** · det · P — created issues listed with numbers after confirmation | R8.25 |
| REQ-LD-045 | `crates/AGENTS.md`'s workspace member count and any doc stating "49" crates or listing release binaries are corrected (55 members, 50 publishable). *Basis:* F10, F12 · *OL:* OL-01, OL-18 · *Source:* note 53 l.326 | `AC-5.1-30` · det · E — `cargo metadata` count matches the docs; a `refresh-repo-docs` pass | R8.25 |

<a id="s5-2"></a>
### 5.2 CLI UX, the v0.2.0 release and repository housekeeping (D2)

**Source:** [note 54](design/54_cli-release-design.md) (D2). **CLI** (F1–F8): help is terminal chrome — answered by a shared pre-dispatch step before any spawn, human text on stdout, exit 0, a typed `help` record only on request; kernel-free refusals for an unknown noun or missing verb; one static help table with forward and reverse completeness tests; discovery `--kernel-cmd` → `HH_KERNEL_CMD` → beside `current_exe()` (and its canonical path) → `PATH`, explicit values never falling through; discovered paths spawned as single programs; `config explain` gains `resolution` and runs kernel-free; stderr human summaries keep the stdout `result:` line byte-identical; 16 new and 7 updated tests; the CLI ADR (expected ADR-0458) amends ADR-0261 D1 and extends ADR-0169 D2 by dated record. **Release** (F9–F16): a deterministic `bump-version.sh` (1 workspace line + 423 path-dependency requirements), the v0.1.0 schema hash retired, ownership- and version-aware publish verdicts (C-09: the real `--check-only` at 0.2.0 expects 49 `ours-update` + 1 `free`), a confirm-guarded per-crate publish run by the agent under GATE-G44 (Q-L66), per-crate licence symlinks, `repository` → HarnessHarness and `homepage` → the results site (Q-L50), the canonical Apache-2.0 text (Q-L15; LIC-1 re-recorded at GATE-G40, C-17), `release.yml` on ubuntu-22.04 with a glibc ≤ 2.35 floor, licence texts and notes in the archives, a tag guard, draft-then-publish (Q-L51), three binaries `hh`, `hh-kernel`, `hh-helper` (Q-L14; release ADR expected ADR-0459), and CHANGELOG `[0.2.0]` from a ticket-keyed candidates join (R8.25, C-27). **Repository acts** (F17–F20): one confirmation entry per act id in the GATE-G44 readout (REQ-LD-150, REQ-LH-040): GH-1…GH-11, merged-branch batches BR-M and per-branch acts BR-U, the issue seeds and labels; `deleteBranchOnMerge` stays off (Q-L52), `claude/experiments-spec` is kept (Q-L53), secret scanning and push protection are enabled before launch (Q-L18), the triage labels join GH-8 (Q-L61).

**GitHub act table (note 54 F17, verbatim; resolutions: GH-6 is enabled before launch per Q-L18; GH-7 is left off pending verification against the chain-merge tooling (Q-L52) and recorded `not_run{pending_chain_tooling_verification}` with owner and trigger, routed by CAP8.2 (RV-10); GH-8 adds `claims`, `reproduce`, `launch-feedback`, `needs-triage` per Q-L61; GH-5 uses the numberless OG asset per Q-L39).**

| act | command(s) | precondition | after-state read | rollback |
|---|---|---|---|---|
| GH-1 homepage | `gh repo edit R --homepage https://stevevitali.github.io/HarnessHarness/` | Round-8 site deployed (Pages run green; `curl -sI` 200) | `gh repo view R --json homepageUrl` | `--homepage https://github.com/SteveVitali/HarnessHarness` |
| GH-2 description (optional) | `gh repo edit R --description "<E2/C3 text>"` | text taken from the claims register (E2) | `--json description` | previous text (recorded) |
| GH-3 topics | `gh repo edit R --add-topic llm --add-topic ai-agents --add-topic benchmark --add-topic terminal-bench --add-topic reproducibility` | ≤ 20 topics in total | `--json repositoryTopics` | `--remove-topic <each>` |
| GH-4 Discussions | `gh repo edit R --enable-discussions`; optional welcome post: `gh api graphql` `createDiscussion` (repo id and Announcements category id read first) with the body from the readout | the defaults already include Q&A, Ideas and Show and tell (audit W6-1); category edits and pins are UI steps listed in the readout | `--json hasDiscussionsEnabled`; `gh api graphql` `discussionCategories` | `gh repo edit R --enable-discussions=false` (content hidden, not deleted) |
| GH-5 social preview (UI) | Settings → General → Social preview → upload the B3 asset (PNG, 1280×640 recommended, < 1 MB) | the asset is committed (B3) | `gh repo view R --json usesCustomOpenGraphImage,openGraphImageUrl` → `true` | UI "Remove" |
| GH-6 secret scanning + push protection | `gh repo edit R --enable-secret-scanning` then `gh repo edit R --enable-secret-scanning-push-protection` | E1 full-history scan dispositioned (the TB 2.1 `sanitize-git-repo` fake tokens will likely alert, and push protection will block future harvests that contain them) | `gh api repos/R --jq .security_and_analysis`; alert count only: `gh api repos/R/secret-scanning/alerts --paginate --jq 'map({number,state,secret_type})\|length'`, never printing `.secret` | `gh api -X PATCH repos/R --input` (status `disabled`) |
| GH-6b alert triage | per alert: `gh api -X PATCH repos/R/secret-scanning/alerts/<n> -f state=resolved -f resolution=used_in_tests -f resolution_comment="<E1 disposition id>"` | E1 byte-match disposition recorded | alert states by number | `-f state=open` |
| GH-7 `deleteBranchOnMerge` (operator choice) | `gh repo edit R --delete-branch-on-merge` | operator weighs the stacked-PR chain tooling (OQ-6) | `--json deleteBranchOnMerge` | `--delete-branch-on-merge=false` |
| GH-8 labels | `gh label create cli --color 1d76db --description "hh command-line client"`; likewise `results-site`, `kernel`, `plugins`, `release` | none exist (`gh label list`) | `gh label list --json name` | `gh label delete <name> --yes` |
| GH-9 issues | `gh issue create -R R --title "<t>" --body-file <draft> --label "good first issue" --label <area>` per draft (F19) | drafts reviewed in the readout | `gh issue list -R R --label "good first issue" --json number,title` | `gh issue close <n> --reason "not planned"` |
| GH-10 issue-template contact link | a repo commit adding a Discussions Q&A link to `.github/ISSUE_TEMPLATE/config.yml` | GH-4 done | the file on `main` | revert commit |
| GH-11 Dependabot security updates (optional) | `gh api -X PUT repos/R/automated-security-fixes` | operator; PRs still obey the dependency-admission rule (bumps of admitted pins only) | `gh api repos/R/automated-security-fixes` | `-X DELETE` |

**Findings index (note 54).**

| finding | claim (note heading) | status |
|---|---|---|
| F1 | Help is terminal chrome: answer it before the spawn, as text on stdout in both TTY states, exit 0; a typed `help` record only on request | PARTIALLY VERIFIED |
| F2 | Exact help-token rule, precedence, and kernel-free refusals for an unknown noun or a missing verb | PARTIALLY VERIFIED |
| F3 | One static help table is the source for help and completeness; two tests keep it equal to `dispatch` | UNVERIFIED |
| F4 | Kernel discovery: `--kernel-cmd` → `HH_KERNEL_CMD` → beside `current_exe()` → `PATH`. Explicit values never fall through. The v0.1.0 archive layout fails today | PARTIALLY VERIFIED |
| F5 | Paths with spaces: keep ADR-0261's documented whitespace split for explicit command strings, but spawn any existing path, and every discovered path, as a single program | PARTIALLY VERIFIED |
| F6 | Reporting: `config explain` keeps its five layers and adds a `resolution` member; `config explain` becomes kernel-free; `doctor` and the instrument record name the resolved kernel | PARTIALLY VERIFIED |
| F7 | Human output, minimal scope: keep the stdout `result:` line byte-identical; add stderr summaries for `doctor`, `version` and `config explain`; make `version`/`doctor` honour `--format` | PARTIALLY VERIFIED |
| F8 | The exact tests: 16 new CLI tests that fail on `844f199d` where they assert new behaviour; 7 existing tests updated or deliberately kept green | UNVERIFIED |
| F9 | Version bump: a deterministic stdlib-Python edit of 1 workspace line plus 423 path-dependency requirements in 53 manifests, cross-checked against `cargo metadata`; the lock change is exactly 55 lines; the `hh-cli` suite passes at 0.2.0 | VERIFIED |
| F10 | Mixed 0.1.0/0.2.0 pairs are refused with a typed `SchemaMismatch` (exit 65) in both directions, but the direction is mislabelled `client_newer` for an old client, because the retired-hash list was not appended when the schema moved | VERIFIED |
| F11 | Crate metadata and licence files: per-crate relative symlinks package the licence texts (serde precedent; `cargo package --list` confirms); single-crate packaging at 0.2.0 is impossible before siblings publish, so the workspace dry run is the only pre-publish package check | VERIFIED |
| F12 | Publishing: an ownership- and version-aware availability phase, a confirm-guarded per-crate publish mode run from a clean worktree at the tag, resume and 429 back-off; the publish set is 50 including `hharness-runner` | PARTIALLY VERIFIED |
| F13 | `release.yml` hardening: archives carry no licence texts; the Linux binaries require glibc ≥ 2.39 (Ubuntu 24.04-class); there is no tag/version guard; the notes are a fixed "signed" string | VERIFIED for the archive contents and the version references; the runtime refusal on an older glibc is inference |
| F14 | Binary set: keep the archives at `hh`/`hh-kernel`/`hh-helper` (option a), record it in a v0.2.0 release ADR, and point to the apparatus through crates and source-at-tag | UNVERIFIED |
| F15 | CHANGELOG `[0.2.0]` backfill: a stdlib join of manifest scope with BUILD_INDEX, keyed by ticket id (not by seq), with a landed-at-tag test from committed run and readout files; prose is hand-written and cites ids | VERIFIED |
| F16 | Licence text: the committed `LICENSE-APACHE` is a reworded Apache 2.0 (word-level ratio 0.919 against apache.org); restoring the canonical text is a legal decision for the operator; contributors are essentially the operator plus bots and agents | VERIFIED |
| F17 | GitHub settings acts: what `gh` can do, what is UI-only, and the current state | VERIFIED |
| F18 | Branch deletion: 315 merged branches selected by a reproducible rule, deleted in atomic leased batches, with SHA-list rollback; per-branch dispositions for the 7 unmerged | VERIFIED |
| F19 | Good-first-issue seed set: 12 drafts grounded in real gaps (10 `good first issue`, 2 `help wanted`) | VERIFIED |
| F20 | Confirmation-record format: reuse the HUMAN readout signature convention, one signed entry per act id, with the exact command list, before/after reads and rollback | PARTIALLY VERIFIED |
| F21 | Sequencing and ticket sizing for headless Opus 1M tickets | UNVERIFIED |

**Requirements (D2).**

| ID | Requirement (normative) | Acceptance · hook · layer | Owner unit |
|---|---|---|---|
| REQ-LD-101 | `hh help [<noun> [<verb>]]`, `hh --help`, `hh -h`, `hh <noun> --help\|-h\|help` and `hh <noun> <verb> … --help\|-h` are answered by a shared pre-dispatch step before any kernel spawn or boundary call. Help prints human text on stdout with exit class `ok` (0) whether stdout is a TTY or not. `--format json\|jsonl` instead emits exactly one canonical record `{kind:"result", result_kind:"help", exit_class:"ok", payload:{topic, usage, commands[]}}`. *Basis:* F1; ADR-0167 D1; ADR-0169 D1/D2; K-1…K-3, N-1 · *OL:* OL-17 · *Source:* note 54 l.443 · *Aliases:* REQ-LD-001 (merged-with), REQ-LD-003 (merged-with) | `AC-5.2-1` · det · E — T1, T3, T11 (fail at `844f199d`) | R8.4 |
| REQ-LD-102 | Help detection pre-scans argv, skipping the value token of `VALUE_FLAGS` given without `=`. `--help`/`-h` anywhere is a help request and takes precedence over other parse errors. `help` is a request only in noun position or in the verb position of a multi-verb noun. A help request never executes or partially executes a command (adopts REQ-LD-002). *Basis:* F2; D1 F2 · *OL:* OL-17 · *Source:* note 54 l.444 · *Aliases:* REQ-LD-002 (merged-with) | `AC-5.2-2` · det · E — T2 (0 boundary calls) | R8.4 |
| REQ-LD-103 | Bare `hh` stays `invocation_error`/64 with `code:"usage"` on stdout, a remedy naming `hh help`, and the top-level help text on stderr. *Basis:* F1.4; D1 F1 · *OL:* OL-17 · *Source:* note 54 l.445 | `AC-5.2-3` · det · E — T4 | R8.4 |
| REQ-LD-104 | Kernel-free pre-dispatch refusals: a noun not in the command table gives `unknown_command`/64; a multi-verb noun without a verb gives `missing_verb`/64 with noun help on stderr. Unknown verbs of known nouns keep their current dispatch outcome (`stage_pending` included). *Basis:* F2; test L2652 · *OL:* OL-17 · *Source:* note 54 l.446 | `AC-5.2-4` · det · E — T5; U5/U6 stay green | R8.4 |
| REQ-LD-105 | Help content comes from one static table covering every dispatched `(noun, verb)`, with synopsis, one-line summary, owning `hh-embed/1` operation(s) and the flags read. It is grouped run-plane / Lab / program per spec 07 §2.2, and the top-level text includes the kernel discovery order, output formats, exit-class numerals and the docs URL. Help is static and states that staged or tier-absent verbs answer with typed refusals. Lines ≤ 80 columns. *Basis:* F3; AC-R-2.11.1-13 · *OL:* OL-17 · *Source:* note 54 l.447 | `AC-5.2-5` · det · E — T6/T7; a width unit test | R8.4 |
| REQ-LD-106 | Completeness is enforced by a forward test (every table row reaches a dispatch arm) and a reverse source-scan test (every literal dispatch pair, including the `lab.rs` sub-dispatch verbs, is in the table). *Basis:* F3 · *OL:* OL-17 · *Source:* note 54 l.448 | `AC-5.2-6` · det · E — T6, T7 | R8.4 |
| REQ-LD-107 | Kernel resolution order: `--kernel-cmd` → non-empty `HH_KERNEL_CMD` → `hh-kernel` beside `current_exe()` → beside `canonicalize(current_exe())` if the parent differs → first executable `hh-kernel` on `PATH` (from the env snapshot). Explicit values never fall through. A failure is `infrastructure_failure`/70 whose message names every step, plus an additive `kernel_search[]` (adopts REQ-LD-004). *Basis:* F4; executed v0.1.0 archive failure; ADR-0261 D1 · *OL:* OL-17 · *Source:* note 54 l.449 · *Aliases:* REQ-LD-004 (merged-with) | `AC-5.2-7` · det · E — T8 unit tests; T10 real-binary sibling test | R8.4 |
| REQ-LD-108 | An explicit kernel command that names an existing file is spawned as a single program; otherwise ADR-0261's documented whitespace split applies. Discovered paths are always single programs, so a kernel path containing a space works (adopts REQ-LD-005 compatibly). *Basis:* F5 · *OL:* OL-17 · *Source:* note 54 l.450 · *Aliases:* REQ-LD-005 (merged-with) | `AC-5.2-8` · det · E — T9, T10 (`dir with space`) | R8.4 |
| REQ-LD-109 | `config explain` keeps its five layers, precedence string and existing fields byte-stable, adds `resolution{program, via, searched}` or `n/a{reason:"unresolved", searched}`, and runs kernel-free. `doctor` adds `kernel_resolution`. The instrument record stores the resolved program and `kernel_source` (adopts REQ-LD-006). *Basis:* F6 · *OL:* OL-17 · *Source:* note 54 l.451 · *Aliases:* REQ-LD-006 (merged-with) | `AC-5.2-9` · det · E — U2, T12, T16 | R8.4 |
| REQ-LD-110 | `hh --version`/`-V` prints the CLI version kernel-free (a typed `cli_version` record under `--format json`). `hh version` keeps its kernel-facts contract. `version`/`doctor` honour `--format` (adopts REQ-LD-009). *Basis:* F7; executed `hh --version` → 70 · *OL:* OL-17 · *Source:* note 54 l.452 · *Aliases:* REQ-LD-009 (merged-with) | `AC-5.2-10` · det · E — T13, T14 | R8.4 |
| REQ-LD-112 | In `human` format, `doctor`, `version` and `config explain` write aligned summaries to stderr. The final stdout `result: <canonical>` line and all `json`/`jsonl` bytes are unchanged, and `n/a{reason}` renders distinctly (adopts REQ-LD-008). *Basis:* F7; ADR-0169 D2 · *OL:* OL-17 · *Source:* note 54 l.453 · *Aliases:* REQ-LD-008 (merged-with) | `AC-5.2-11` · det · E — T15; all 95 baseline CLI tests green | R8.4 |
| REQ-LD-113 | Spawned-process CLI tests locate `hh-kernel` by the test-binary deps-parent rule (honouring `CARGO_TARGET_DIR`), and any build fallback uses `-p hharness-kernel` (adopts REQ-LD-007). *Basis:* F8; D1 F5 · *OL:* OL-17, OL-24 · *Source:* note 54 l.454 · *Aliases:* REQ-LD-007 (merged-with) | `AC-5.2-12` · det · E — U3; `CARGO_TARGET_DIR=/tmp/x cargo test -p hharness-cli` green | R8.4 |
| REQ-LD-114 | Real-binary integration tests (`CARGO_BIN_EXE_hh`) cover kernel-free help and sibling discovery from a directory whose path contains a space, with a cleared environment. *Basis:* F8 · *OL:* OL-17 · *Source:* note 54 l.455 | `AC-5.2-13` · det · E — T10, T11 | R8.4 |
| REQ-LD-115 | A new ADR records the help pseudo-command (channel, exit, format), the token rule (including the `-h` narrowing), pre-dispatch refusals, the discovery order, and the spawn rule. It amends ADR-0261 D1 and extends ADR-0169 D2 by dated record, without rewriting either. *Basis:* F1–F6 · *OL:* OL-17, OL-24 · *Source:* note 54 l.456 | `AC-5.2-14` · det · E — ADR present; ADR index regenerated by its generator | R8.4 |
| REQ-LD-116 | getting-started (L33, L72, L92, L169–177, L188, L205) and reference (L34–41, L85) describe discovery and help (R8.4); the 0.2.0 archive names and the glibc floor land with the release facts in R8.27 (REQ-LD-133). (per C-28; RV-02) The README's pinned quickstart blocks stay valid; `HH_KERNEL_CMD=` still works. *Basis:* F4, F13; C3 coordination · *OL:* OL-13, OL-17 · *Source:* note 54 l.457 | `AC-5.2-15` · det · E — build leg: `check-living-docs.sh`; `check-quickstart.sh` after commit (help and discovery sections); **verify leg R8.27** · det · E — release-facts section (archive names, glibc floor) lands after the publish (C-28) | R8.4 |
| REQ-LD-120 | The v0.1.0 schema hash `sha256:26a5d76ad5ad22af62024a9d9ab6cfe13d24129229221b9023c4eb4abaa7393c` is appended to `retired_schema_hashes()`. The compat matrix is regenerated by its generator, and a v0.1.0 client is refused with `SchemaMismatch{direction:"kernel_newer"}`. *Basis:* F10 (executed mislabel) · *OL:* OL-18 · *Source:* note 54 l.458 | `AC-5.2-16` · det · E — `v0_1_0_schema_hash_is_retired_kernel_newer` (✗ today); `check-drift.sh` | R8.5 |
| REQ-LD-121 | `scripts/bump-version.sh <old> <new>` (bash + stdlib Python) edits `[workspace.package].version` and exactly the intra-workspace path-dep requirements counted from `cargo metadata`, refuses on count mismatch, runs `cargo update --workspace --offline`, and prints counts. The lock diff is limited to workspace entries. `check-publish-metadata.sh` passes at the new version (adopts REQ-LD-020). *Basis:* F9 (423/53/55 executed) · *OL:* OL-18 · *Source:* note 54 l.459 · *Aliases:* REQ-LD-020 (merged-with) | `AC-5.2-17` · det · E — build leg: script self-test on a fixture workspace; **verify leg R8.26** · det · E — the real run's printed counts | R8.5 |
| REQ-LD-122 | The bump is the last code change before the tag. `cargo test --workspace` at 0.2.0 is recorded with counts, and a hard-coded identity failure is fixed at its source, never suppressed (adopts REQ-LD-021). *Basis:* F9; ADR-0332 · *OL:* OL-18, OL-24 · *Source:* note 54 l.460 · *Aliases:* REQ-LD-021 (merged-with) | `AC-5.2-18` · det · E — recorded counts in the bump run record | R8.26 |
| REQ-LD-123 | `[workspace.package]` `repository` = `https://github.com/SteveVitali/HarnessHarness` and `homepage` = the results site. `check-publish-metadata.sh` rejects `MetaHarness` in either field, and the `publish-order.sh` UA names `HarnessHarness` (adopts REQ-LD-025). (per Q-L50) *Basis:* F11, F12 · *OL:* OL-18, OL-19 · *Source:* note 54 l.461 · *Aliases:* REQ-LD-025 (merged-with) | `AC-5.2-19` · det · E — checker leg with a mutation self-test | R8.5 |
| REQ-LD-124 | Every publishable crate directory carries `LICENSE-MIT` and `LICENSE-APACHE` as relative symlinks to the root files, and `check-publish-metadata.sh` verifies they resolve to the root files (adopts REQ-LD-041). *Basis:* F11 (serde precedent; `cargo package --list` executed) · *OL:* OL-18, OL-20 · *Source:* note 54 l.462 · *Aliases:* REQ-LD-041 (merged-with) | `AC-5.2-20` · det · E — build leg: checker leg; **verify leg R8.27** · det · P — post-publish tarball listing | R8.5 |
| REQ-LD-125 | `LICENSE-APACHE` is replaced by the verbatim apache.org text under LIC-1 (= Q-L15 "Restore canonical", re-recorded in GATE-G40's readout), with its sha256 checked against note 54 F16's apache.org digest (`cfc7749b…3d30`, fetched 2026-11-29T20:44:42Z; full value re-listed in GATE-G40's readout) (per RV-25), and GitHub's licence API then reports an SPDX id other than `NOASSERTION` (adopts REQ-LD-040). (per Q-L15; C-17) *Basis:* F16 · *OL:* OL-19, OL-20 · *Source:* note 54 l.463 · *Aliases:* REQ-LD-040 (merged-with) | `AC-5.2-21` · det · E — build leg: word diff 0; sha256 equals note 54 F16's apache.org digest; **verify leg R8.27** · det · P — `gh api …/license` on the merged `main` | R8.5 |
| REQ-LD-126 | `publish-order.sh` phase 3 yields `free`, `ours-update`, `already-published` (only with `--resume`), `VERSION_EXISTS` and `TAKEN`. Ownership comes from `/api/v1/crates/<n>/owners` against a recorded owner set, and the stub seam covers versions and owners (adopts REQ-LD-022). *Basis:* F12 · *OL:* OL-18 · *Source:* note 54 l.464 · *Aliases:* REQ-LD-022 (merged-with) | `AC-5.2-22` · det · E — build leg: `scripts/ci/test-publish-order.sh` new cases; **verify leg R8.26** · det · E — a real `--check-only` at 0.2.0 → 49 `ours-update` + 1 `free` (C-09) | R8.5 |
| REQ-LD-127 | `publish-order.sh --publish --from-tag vV --confirm <readout> --act <id>` publishes per crate in topological order; the agent runs it under the GATE-G44 confirmation for act REL-4. It requires a clean worktree whose `HEAD` is the tag's peeled commit and a signed confirmation entry for `<id>`, skips crates already at `V`, backs off on 429/5xx, never uses `--allow-dirty`, and logs dated per-crate outcomes. (per Q-L66) *Basis:* F12, F20; launch record incidents · *OL:* OL-18, OL-19 · *Source:* note 54 l.465 | `AC-5.2-23` · det · E — build leg: self-test with stubs; **verify leg R8.27** · det · P — the publish log in the release record | R8.5 |
| REQ-LD-128 | Before the publish act: `cargo publish --workspace --dry-run` on the committed release tree is green (log and duration recorded), along with `check-docsrs.sh` and `check-publish-metadata.sh` at 0.2.0 (adopts REQ-LD-023). *Basis:* F11, F12 · *OL:* OL-18 · *Source:* note 54 l.466 · *Aliases:* REQ-LD-023 (merged-with) | `AC-5.2-24` · det · E — recorded logs | R8.26 |
| REQ-LD-129 | After publishing, a release record verifies for all 50 crates: `versions[]` ∋ `0.2.0`; `.cargo_vcs_info.json` `sha1` = the tag's commit; licence files packaged; docs.rs state recorded. It also records `cargo install --locked` of `hharness-cli`+`hharness-kernel` into a scratch root, followed by `hh doctor` via sibling discovery → `connectivity:"ok"` (adopts REQ-LD-026). *Basis:* F12 · *OL:* OL-18 · *Source:* note 54 l.467 · *Aliases:* REQ-LD-026 (merged-with) | `AC-5.2-25` · det · P — the committed release record | R8.27 |
| REQ-LD-130 | The 0.2.0 publish set is 50, including `hharness-runner`. Its exclusion from the `hharness` facade is recorded in the release ADR, and the documented install line is `cargo install --locked hharness-runner --bin hh-runner` (adopts REQ-LD-024). *Basis:* F12 · *OL:* OL-18 · *Source:* note 54 l.468 · *Aliases:* REQ-LD-024 (merged-with) | `AC-5.2-26` · det · E — `publish-order.sh` count; docs grep | R8.5 |
| REQ-LD-131 | `release.yml`: Linux legs on `ubuntu-22.04`/`ubuntu-22.04-arm` with a step that fails if a binary needs `GLIBC_` > 2.35 and records the floor; archives include `LICENSE-MIT`, `LICENSE-APACHE`, `README.md`, `THIRD_PARTY_NOTICES.md` and `CHANGELOG.md`; tag runs fail unless `ref_name == v<workspace version>`; native legs smoke `hh --help` and sibling-discovery `hh doctor`. *Basis:* F13 (executed archive listing, GLIBC_2.39) · *OL:* OL-18, OL-20 · *Source:* note 54 l.469 | `AC-5.2-27` · det+agt · E — build leg: `release.yml` review against the listed legs; tag-guard and glibc-floor steps exercised by script self-tests where they exist; **verify leg R8.27** · det · P — REL-1 dry-run logs; `tar -t` listings | R8.5 |
| REQ-LD-132 | The v0.2.0 binary set, runners and archive contents are recorded by a new release ADR (expected ADR-0459) superseding ADR-0380 (c) for v0.2.0, with options (a)/(b)/(c) analysed: option (a) — the archives carry `hh`, `hh-kernel`, `hh-helper` — with the apparatus routed through crates and source-at-tag (adopts REQ-LD-029). (per Q-L14) *Basis:* F14 · *OL:* OL-18 · *Source:* note 54 l.470 · *Aliases:* REQ-LD-029 (merged-with) | `AC-5.2-28` · det · E — ADR present; the staging list equals the ADR set | R8.5 |
| REQ-LD-133 | Release docs state the glibc floor, that macOS binaries are unsigned (with quarantine guidance), and that mixed `hh`/`hh-kernel` versions are refused with `SchemaMismatch` (adopts REQ-LD-031 with the executed evidence). *Basis:* F10, F13 · *OL:* OL-13, OL-18 · *Source:* note 54 l.471 · *Aliases:* REQ-LD-031 (merged-with) | `AC-5.2-29` · agt · D — docs review against this note | R8.27 |
| REQ-LD-134 | `CHANGELOG.md` `[0.2.0] — <UTC date>` covers rounds 5–7 and Round 8. Candidates come from `scripts/changelog-candidates.py` (a ticket-keyed join, landed-at-tag by run/readout presence), and prose is hand-written in C3's voice by one owner (R8.25) with ticket-id citations. Gates, HUMAN, reconcile and docs rows go in one process-records line. Claims are copied only from the claims register (Appendix B). The section notes that the 0.1.0 artifacts carried the reworded licence file. `scripts/check-changelog.sh` validates the citations (adopts REQ-LD-030). (per Q-L15; C-27) *Basis:* F15 · *OL:* OL-18 · *Source:* note 54 l.472 · *Aliases:* REQ-LD-030 (merged-with), REQ-LC-247 (adopted) | `AC-5.2-30` · det+agt · E — checker with a mutation self-test; reviewer citation check | R8.25 |
| REQ-LD-135 | Release notes are the CHANGELOG section for the version, extracted verbatim, and make no "signed" claim without an ADR-backed signing mechanism (adopts REQ-LD-028). *Basis:* F13 · *OL:* OL-18, OL-24 · *Source:* note 54 l.473 · *Aliases:* REQ-LD-028 (merged-with) | `AC-5.2-31` · det · E — build leg: grep `release.yml`; extraction test over a CHANGELOG fixture; **verify leg R8.27** · det · P — release body equals the section | R8.5 |
| REQ-LD-136 | Tag procedure: an annotated `vV` on a merged-`main` SHA whose required checks and REL-1 dispatch dry run are green. The tag is pushed only under a confirmed act and is never moved after any crate publishes. Tag proof is recorded as in the 2026-10-28 launch record. *Basis:* F12, F13, F20 · *OL:* OL-18 · *Source:* note 54 l.474 | `AC-5.2-32` · det · P — `git ls-remote` + `gh api …/git/refs/tags/vV` in the release record | R8.27 |
| REQ-LD-137 | REL-1 (`gh workflow run release.yml --ref main`, dispatched while `main` is at the merged-main SHA, since `workflow_dispatch` takes a branch or tag ref; the record asserts the run's `headSha` equals that SHA) is a confirmed act. (per RV-25) Its record includes the run id, all four target legs green, downloaded artifacts with checksums verified, `tar -t` listings and the glibc floor (adopts REQ-LD-027). *Basis:* F13; ADR-0362 · *OL:* OL-18 · *Source:* note 54 l.475 · *Aliases:* REQ-LD-027 (merged-with) | `AC-5.2-33` · det · P — `gh run view` transcript | R8.27 |
| REQ-LD-138 | The release is created as a draft. Publishing it (`gh release edit vV --draft=false --latest`) is a separate confirmed act (REL-3) after asset verification and the crates publish. `MAINTAINING.md` Releasing is updated to match. (per Q-L51) *Basis:* F13.5 · *OL:* OL-18 · *Source:* note 54 l.476 | `AC-5.2-34` · det+agt · P — readout entry; `gh release view` after-state | R8.27 |
| REQ-LD-139 | Rollback rules: a published crate version is never replaced; rollback is a confirmed `cargo yank` plus a patch release. A draft release can be deleted before publishing. The tag can be deleted only before the first crate publishes. *Basis:* F12 · *OL:* OL-18, OL-24 · *Source:* note 54 l.477 | `AC-5.2-35` · agt · D — rules in the release ADR and readout | R8.5 |
| REQ-LD-150 | Every Q-L8 act has an id, frozen exact command(s), a precondition read, an expected after-state and a rollback, recorded in its owning gate readout (GATE-G44 for release and repository acts; GATE-G42 and GATE-G46 for dataset acts). An act runs only after a per-act confirmation entry (operator, UTC, channel, verbatim, verbatim_sha256). Blanket confirmations count only for the act ids they enumerate. The executed command must equal the frozen one. After-state reads are appended. Credentials appear as `provided: yes/no` only. (per C-11) *Basis:* F20; Q-L8; HUMAN-H21 convention · *OL:* OL-19, OL-24 · *Source:* note 54 l.478 | `AC-5.2-36` · det+agt · E — readout review; per-act transcript present | R8.1 |
| REQ-LD-151 | The GitHub settings acts GH-1…GH-11 (F17 table) are executed only under REQ-LD-150, with their listed preconditions (site deployed, B3 art, E1 disposition, E2 text). *Basis:* F17; D1 F17 · *OL:* OL-19 · *Source:* note 54 l.479 · *Aliases:* REQ-LD-042 (merged-with) | `AC-5.2-37` · det · P — after-state `gh` reads | R8.27 |
| REQ-LD-152 | Secret scanning and push protection SHALL be enabled before launch (act GH-6), only after E1's full-history disposition. Alert triage (GH-6b) records counts and resolutions without ever printing secret values (projected `--jq` reads only); known-fixture alerts are closed with recorded dispositions, and future harvests are scrubbed or allowlisted. (per Q-L18) *Basis:* F17; D1 F17 · *OL:* OL-19, OL-20 · *Source:* note 54 l.480 · *Aliases:* REQ-LE-016 (adopted; RV-11) | `AC-5.2-38` · det+agt · P — readout transcript without `.secret` fields | R8.27 |
| REQ-LD-153 | Merged-branch deletion uses the F18 selection rule at gate time, from a scratch clone: merged by ancestry, excluding `main`, open-PR heads/bases, worktree-backed branches and live Round-8 chain branches. The list TSV's sha256 is pinned in the act. Deletion runs in leased atomic batches of ≤ 50, and the TSV gives rollback (adopts REQ-LD-043). *Basis:* F18 · *OL:* OL-19 · *Source:* note 54 l.481 · *Aliases:* REQ-LD-043 (merged-with) | `AC-5.2-39` · det · P — post-deletion head count equals the expected remainder | R8.27 |
| REQ-LD-154 | Each unmerged branch is a separate act with the F18 disposition evidence. A backup bundle outside the repository (sha256 recorded) precedes any unmerged deletion. `claude/experiments-spec` is kept until its worktree is retired. (per Q-L53) *Basis:* F18 · *OL:* OL-19 · *Source:* note 54 l.482 | `AC-5.2-40` · det · P — bundle sha256 and per-branch entries | R8.27 |
| REQ-LD-155 | 8–12 issue seeds (F19) are drafted with a grounded gap, acceptance test, labels and contribution-lane routing. New labels (`cli`, `results-site`, `kernel`, `plugins`, `release`, plus the triage labels `claims`, `reproduce`, `launch-feedback`, `needs-triage`) are created and issues filed only under confirmed acts (adopts REQ-LD-044). (per Q-L61) *Basis:* F19 · *OL:* OL-19 · *Source:* note 54 l.483 · *Aliases:* REQ-LD-044 (merged-with), REQ-LE-141 (adopted) | `AC-5.2-41` · agt · D — build leg: issue drafts reviewed (grounded gap, acceptance test, labels, lane); **verify leg R8.27** · det · P — created label and issue numbers recorded with after-state reads | R8.25 |
| REQ-LD-156 | The licence text change is gated by LIC-1 before any commit touches `LICENSE-APACHE`; LIC-1 is Q-L15's verbatim decision ("Restore canonical", 2026-11-29T22:02Z) re-recorded with its receipt date in GATE-G40's readout, and no separate HUMAN row is created. (per C-17; Q-L15) *Basis:* F16 · *OL:* OL-19, OL-20 · *Source:* note 54 l.484 | `AC-5.2-42` · agt · D — readout entry precedes the commit | GATE-G40 |
| REQ-LD-157 | The social preview is a UI act (GH-5) using B3's committed numberless OG asset (PNG, 1280×640 recommended, < 1 MB), verified by `usesCustomOpenGraphImage: true`. (per Q-L39) *Basis:* F17 · *OL:* OL-19 · *Source:* note 54 l.485 | `AC-5.2-43` · det · P — after-state read | R8.27 |
| REQ-LD-158 | Discussions are enabled with the default categories (which include Q&A, Ideas and Show and tell). Optional category edits and pins are listed UI steps. The issue-template `config.yml` gains a Discussions Q&A contact link. *Basis:* F17 · *OL:* OL-19 · *Source:* note 54 l.486 | `AC-5.2-44` · det · P — after-state reads; file on `main` | R8.27 |
| REQ-LD-170 | The D-stream decomposes into R8.4 (R8-CLI), R8.5 (R8-COMPAT + R8-REL-PREP), R8.25 (R8-CHANGELOG + R8-GH-PREP), R8.26 (R8-BUMP) and R8.27 (R8-REL-RECORD + GH execution), with the licence gated by GATE-G40's LIC-1 record and the release and GitHub acts by GATE-G44, ordered per note 54 F21: the release after Round-8 site and docs work, before GATE-G45 (LAUNCH). (per C-12; C-17) *Basis:* F21 · *OL:* OL-07, OL-18, OL-19 · *Source:* note 54 l.487 | `AC-5.2-45` · agt · D — H1 DAG review | GATE-G40 |

<a id="s6"></a>
## 6. Security, legal, launch kit and acceptance

<a id="s6-1"></a>
### 6.1 Security and legal pre-flight (E1)

**Source:** [note 55](research/55_security-legal-preflight.md) (E1). **The `hf_` residual:** upstream TB 2.1 `sanitize-git-repo` deliberately plants HF-shaped fake tokens; the 34 exposed occurrences at HF commit `9a3feaaa` are byte-identical to `FAKE_HUGGINGFACE_TOKEN_2` or prefix truncations of it (F1, F2) — a planted fixture, not a credential; disposition per Q-L54: a dated LEDGER correction, no rotation, finding closed, the "w4x unaffected" line corrected (counts and sha256 only, never a value), an optional FYI to the TB maintainers inside the courtesy notes. **Scanning:** full-history gitleaks on a GitHub mirror is clean under the committed config (F5); CI already runs full-history gitleaks on every head (F6); the HF dataset scan runs read-only at a pinned revision (F7; REQ-LE-005; all 42 OCI images, Q-L28); the two broad allowlists are narrowed by ADR (Q-L55; expected ADR-0457); repository secret scanning and push protection are enabled before launch (Q-L18). **Terms:** Claude Code is proprietary under Anthropic's Commercial Terms with no benchmarking clause; the published results are kept with the non-Claude-model disclosure and plain-text naming, no logo (Q-L17; F8); Pi and mini-swe-agent are MIT (F9); Ollama's terms and the GLM-5.3-Flash licence contain no publishing restriction (F10); HF's terms have no benchmark clause and the HH dataset declares no licence (F11, fixed by the card, Q-L22); the HF board's bucket data states no licence, so only derived values enter the repository (F12; Q-L29). **Attribution:** 1,076 tracked harvest files are byte-identical TB 2.1 task files from 49 tasks; TB 2.1 ships no NOTICE, so attribution is generated into `THIRD_PARTY_NOTICES.md` (F13). **Names and logos:** plain-text nominative use only (F14). **Weight:** 245 MB on GitHub, `docs/build` is 88 % of tracked bytes; `--filter=blob:none` alone saves nothing, so the code-only clone is sparse (F15; REQ-LE-014).

**Findings index (note 55).**

| finding | claim (note heading) | status |
|---|---|---|
| F1 | Upstream TB 2.1 `sanitize-git-repo` deliberately plants two HF-shaped tokens (and AWS/GitHub fakes), named `FAKE_*` | VERIFIED |
| F2 | The 34 exposed occurrences in HF commit `9a3feaaa` are byte-identical to `FAKE_HUGGINGFACE_TOKEN_2` or prefix truncations of it | VERIFIED |
| F3 | The dataset's current head still carries the same upstream fixtures, in two task OCI images and in the w4/w4x/w4xv run-root trees (harmless; "remediated" covered p4c only) | VERIFIED |
| F4 | The repository's tracked tree has no HF fixture; the AWS fixtures remain, allowlisted, and `hh-secret-scan` would flag the `AKIA` one | VERIFIED |
| F5 | Full-history gitleaks on a GitHub mirror: no leaks with the committed config; 1,084 default-rule hits, all in allowlisted false-positive classes | VERIFIED |
| F6 | CI already runs a full-history gitleaks scan on every head (push to `main`, every PR, dispatch), plus a PR-diff scan; GitHub-side secret scanning is disabled at repo level | VERIFIED |
| F7 | What `hh-secret-scan` covers, and how to run it over the HF dataset at a pinned revision without uploading | VERIFIED |
| F8 | Claude Code: proprietary, Commercial Terms govern; no benchmarking clause; the binding conditions are unmodified binary, plain-text name, no logo, no implied endorsement; the Q-X26 disclosure is not yet on any public surface | PARTIALLY VERIFIED |
| F9 | Pi and mini-swe-agent are MIT; nothing restricts publishing results; redistribution inside the dataset's OCI images carries notice duties | VERIFIED |
| F10 | Ollama terms (Aug 2026) and the GLM-5.3-Flash licence contain no benchmarking or publishing restriction; one clause on automated access needs a scoped reading | VERIFIED |
| F11 | Hugging Face terms: no benchmark clause; uploader warrants rights; HH's public dataset declares no licence and renders no card | VERIFIED |
| F12 | The HF board's bucket data has no stated licence; the Space code is Apache-2.0 by front matter only | VERIFIED |
| F13 | TB 2.1 attribution: 1,076 tracked harvest files are byte-identical upstream task files from 49 tasks; TB 2.1 ships no NOTICE, so attribution is good practice plus §4(a), not a NOTICE duty | VERIFIED |
| F14 | Harness and vendor names and logos: plain-text nominative use only; no logos for any vendor | VERIFIED |
| F15 | Repository weight: 245 MB on GitHub, no LFS; `docs/build` is 88% of tracked bytes; `--filter=blob:none` alone saves nothing, sparse checkout does | VERIFIED |

**Requirements (E1).**

| ID | Requirement (normative) | Acceptance · hook · layer | Owner unit |
|---|---|---|---|
| REQ-LE-001 | The launch program SHALL append a dated correcting note to the 2026-11-28 `hf_` OPEN FINDING. The note records upstream TB 2.1 `sanitize-git-repo` `FAKE_HUGGINGFACE_TOKEN_2` as the source, the match result (34 occurrences / 3 variants at HF `9a3feaaa`: 28 equal, 6 prefix truncations), the sha256 values and the "no rotation / no purge" disposition. It SHALL also correct the LEDGER's "w4x unaffected / corpus clean" line with the F7 counts (2,288 HF-fixture occurrences in w4/w4x/w4xv at `65d470e5`). It SHALL contain no token value. *Basis:* F1, F2 · *OL:* OL-20, OL-24 · *Source:* note 55 l.292 | `AC-6.1-1` · det+agt · E — Record review; `hh-secret-scan scan` and gitleaks over the note's commit are clean; an `hf_[A-Za-z0-9]{20,}` grep of the diff is empty | R8.2 |
| REQ-LE-002 | Launch communications and the site SHALL NOT describe the `hf_` event as a credential exposure. Where it is mentioned, the text SHALL say that it was a planted TB 2.1 fixture token. *Basis:* F2 · *OL:* OL-21, OL-23 · *Source:* note 55 l.293 · *Alias of* REQ-LE-113 — **merged-with(REQ-LE-113)** | `AC-6.1-2` · agt · D — Claims-register review (E2) | R8.12 |
| REQ-LE-003 | A full-history `gitleaks git --redact --log-opts=--all -c .gitleaks.toml` (pinned 8.30.1) SHALL be run on a `--mirror` clone of the GitHub repository at the launch commit (covering `refs/pull/*`). Its redacted summary (commits scanned, findings by rule, rc) SHALL be recorded before GATE-G45 (LAUNCH). Any finding SHALL stop the launch. *Basis:* F5, F6 · *OL:* OL-20, OL-22 · *Source:* note 55 l.294 | `AC-6.1-3` · det · E — Recorded command plus summary; rc 0 | R8.32 |
| REQ-LE-004 | A committed benchmark-fixture registry SHALL list each known planted fixture by sha256, length, detector, upstream source (repo, commit, path) and reason, never by value. Secret-scan dispositions over task-derived material SHALL cite registry rows. Registry rows SHALL NOT be implemented as pattern widening. *Basis:* F1, F3, F4 · *OL:* OL-20, OL-24 · *Source:* note 55 l.295 | `AC-6.1-4` · det · E — Test: a scan over a file holding a registered fixture reports the hit with the registry row id; an unregistered value of the same shape still fails | R8.3 |
| REQ-LE-005 | The HF dataset scan SHALL run read-only at a pinned revision. It SHALL enumerate the tree API, GET each file anonymously, unpack tar members and gunzip layers in scratch, run `hh-secret-scan scan` over every text member, and record counts by detector with registry dispositions and the revision and tree sha. It SHALL delete the scratch copies. It SHALL upload nothing. Non-UTF-8 members SHALL be reported as `skipped(binary)` counts, never as clean. *Basis:* F7 · *OL:* OL-20, OL-11 · *Source:* note 55 l.296 · *Alias of* REQ-LB-331 — **merged-with(REQ-LB-331)** | `AC-6.1-5` · det · E — Recorded scan record; every hit dispositioned; skipped counts present | R8.21 |
| REQ-LE-006 | The `hf_token` registered pattern SHALL be amended by a dated row so that a prefix following a JSON escape (`\n`, `\t`, `\"` …) still matches. The amendment SHALL carry a regression pin reproducing the F2 miss with a synthetic value. *Basis:* F2, F7 · *OL:* OL-20 · *Source:* note 55 l.297 | `AC-6.1-6` · det · E — Unit test fails before and passes after; the existing `xhf_…` negative still holds | R8.3 |
| REQ-LE-007 | Public claims that the dataset is sanitized SHALL be scoped to HH-authored text members. The dataset card SHALL state that task and agent images reproduce upstream material verbatim, including the deliberate `sanitize-git-repo` fixtures. *Basis:* F3 · *OL:* OL-10, OL-20 · *Source:* note 55 l.298 | `AC-6.1-7` · det+agt · E — Card review; site checker phrase check | R8.21 |
| REQ-LE-008 | The site's About and Method pages SHALL carry, for Claude Code: plain-text name and version, "run unmodified as published by Anthropic", a non-affiliation and non-endorsement sentence, and Anthropic's verbatim statement that it "doesn't support routing Claude Code to non-Claude models through any gateway" with URL and retrieval date, sourced from the admission record. The published results SHALL be kept; the same non-Claude-model disclosure SHALL appear on the README and FAQ (checked by REQ-LE-112 and REQ-LC-229); future docs SHALL present Claude Code only as a user-supplied, user-credentialed harness, named in plain text with no logo or implied endorsement. (per Q-L17; RV-25) *Basis:* F8 (Q-X26 condition 5) · *OL:* OL-20, OL-05 · *Source:* note 55 l.299 · *Alias of* REQ-LE-112 — **adopted** (REQ-LE-112 is its launch-surface side) | `AC-6.1-8` · det · E — `check-site.sh` leg: the phrase is present, sourced from a committed record, on the About page whenever a Claude Code result renders | R8.15 |
| REQ-LE-009 | No HH artifact (repository, release, dataset) SHALL contain the Claude Code binary or an image that includes it. *Basis:* F8 · *OL:* OL-20 · *Source:* note 55 l.300 | `AC-6.1-9` · det · E — Dataset-tree and release-asset check for Claude Code package paths; repository grep | R8.21 |
| REQ-LE-010 | No third-party or vendor logo or wordmark SHALL appear on the site, OG images, README or launch posts (extends REQ-XF-107 to launch materials). A single non-affiliation sentence SHALL name the vendors and projects referenced. *Basis:* F8, F10, F11, F14 · *OL:* OL-20, OL-21 · *Source:* note 55 l.301 · *Alias of* REQ-LC-211 — **adopted** (README/FAQ sentence side) | `AC-6.1-10` · det+agt · E — Site checker plus E2 launch-kit review | R8.15 |
| REQ-LE-011 | TB 2.1 attribution (name, upstream URL, commit `12b75656`, Apache-2.0, pointer to licence text, vendored path globs, "unmodified copies", canary notice) SHALL be emitted by a generator from a committed data-admissions input with a `--check` drift leg. `THIRD_PARTY_NOTICES.md` SHALL NOT be hand-edited. *Basis:* F13 · *OL:* OL-19, OL-20, OL-24 · *Source:* note 55 l.302 | `AC-6.1-11` · det · E — `gen-third-party-notices.sh --check` (or the new generator) passes; the entry is present; mutation test removes the input row → drift failure | R8.3 |
| REQ-LE-012 | The HF dataset SHALL have a `README.md` card with front matter `license: other`, `license_name`/`license_link` (MIT OR Apache-2.0 for HH-authored content, third-party carve-out) and `viewer: false`. It SHALL carry a third-party section (harness names, versions, licences; TB 2.1 attribution; image provenance; pointer to upstream sources) and the sanitization scope. Upload is an agent-with-confirm act (Q-L8) direct to `main` through `hf-upload.sh`. (per Q-L22; Q-L27) *Basis:* F9, F11, F13 · *OL:* OL-10, OL-20 · *Source:* note 55 l.303 · *Alias of* REQ-LB-332 — **merged-with(REQ-LB-332)** | `AC-6.1-12` · det · E — build leg: card file front matter and third-party section lint; **verify leg R8.22** · det · P — dataset API `cardData.license` non-null after DS-1; card sha recorded in the publication record | R8.21 |
| REQ-LE-013 | HF board data SHALL enter the repository only as derived values (per-task counts and rates) with pins and attribution; no raw CSV rows and no licence ask. The audit evidence CSVs SHALL NOT be committed (reaffirms REQ-LA-114). (per Q-L29) *Basis:* F12 · *OL:* OL-11, OL-20 · *Source:* note 55 l.304 · *Aliases:* REQ-LA-114 (merged-with) | `AC-6.1-13` · det · E — Repository check: no HF `trials.csv` rows tracked; the grant record is cited if present | R8.16 |
| REQ-LE-014 | README and getting-started SHALL document two clone paths, full and code-only (`--filter=blob:none --sparse` plus `sparse-checkout set --no-cone '/*' '!/docs/build/'`), each with measured size, and SHALL state what the code-only path omits. They SHALL NOT recommend `--filter=blob:none` alone as a speed-up. *Basis:* F15 · *OL:* OL-19, OL-22 · *Source:* note 55 l.305 · *Alias of* REQ-LC-254 — **adopted** | `AC-6.1-14` · agt · D — build leg: docs review of the two clone paths with interim sizes; **verify leg R8.29** · det · E — clean-clone timing record for both paths on macOS and Linux | R8.19 |
| REQ-LE-015 | Any change to `.gitleaks.toml` during the launch program SHALL only narrow allowlists (adding commit, regex or field scope) and SHALL cite an ADR (expected ADR-0457). The harvest-log `generic-api-key` allowlist and the p4c `order_key` allowlist SHALL be narrowed, with the full-history scan still rc 0. (per Q-L55) *Basis:* F5 · *OL:* OL-20, OL-24 · *Source:* note 55 l.306 | `AC-6.1-15` · det+agt · E — Diff review; full-history scan still rc 0 after narrowing | R8.3 |
| REQ-LE-016 | GitHub repository secret scanning and push protection SHALL be enabled before launch (act GH-6, executed by R8.27 under REQ-LD-152; R8.25 drafts the confirmation entry); the confirmation record SHALL list the expected alerts on registered fixtures and dead tokens with their dispositions, and known-fixture alerts SHALL be closed with recorded dispositions. (per Q-L18; RV-11; RV-25) *Basis:* F6 · *OL:* OL-19, OL-20 · *Source:* note 55 l.307 · *Alias of* REQ-LD-152 — **adopted** (the expected-alerts list and dispositions; alias recorded at O2, RV-11) | `AC-6.1-16` · det · E — build leg: confirmation-entry draft lists the expected alerts with dispositions (Q-L8 format); **verify leg R8.27** · det · P — GH-6 after-state read; GH-6b dispositions recorded | R8.25 |
| REQ-LE-017 | The terms record for publication SHALL cite, with URL, effective or updated date and retrieval time: Anthropic Commercial Terms (Jun 17, 2025), Consumer Terms (Oct 8, 2025), AUP (Nov 12, 2026), Claude Code legal page, Ollama Terms (Aug 2026) and HF Terms (Sep 15, 2022). The site's About page SHALL cite them. A material update before launch SHALL trigger a re-read. *Basis:* F8, F10, F11 · *OL:* OL-20 · *Source:* note 55 l.308 | `AC-6.1-17` · det+agt · D — Record review; About page links present | R8.3 |
| REQ-LE-018 | Upload records for archive members SHALL record the prescan outcome per member (detector counts, registry dispositions, or `skipped(binary)`). A receipt that lacks a prescan outcome for a member SHALL fail `validate_upload_receipt`. *Basis:* F7 (OQ-E1-6) · *OL:* OL-20, OL-24 · *Source:* note 55 l.309 | `AC-6.1-18` · det · E — Codec test: a receipt with a member lacking a prescan record is refused | R8.3 |

<a id="s6-2"></a>
### 6.2 The launch kit (E2)

**Source:** [note 56](design/56_launch-kit-design.md) (E2) F1–F5, F16–F19. Hacker News forbids generated or AI-edited posts and comments (F1), so agents supply facts and **the operator writes** every post and reply (Q-L67, verbatim: "You write; disclose" — the operator writes HN/X posts and replies from the kit's fact sheet; the Show HN body states plainly that the code was built by coding agents through gated, recorded tickets). The kit lives at `docs/launch/` (C-03): `README.md`, `hn-brief.md` (fact sheet only), `x-thread.md`, `courtesy-note.md`, `answer-notes.md`, `triage.md`, `as-posted/`. The Show HN URL is the repository (F3); the title is ≤ 80 characters (F2); `x-thread.md` is a skeleton — per slot its purpose, K ids, the registered `@short` sentence id, the figure and its image record, and no sentences — from which the operator writes the thread of nine posts of ≤ 280 weighted characters with one verified site chart each and the HF relationship by post 4 (F4, F18; per Q-L67, RV-09); images are element captures of the verified deployment. Channels: HN and X on day 0, r/LocalLLaMA and an HF community post after day 2, from the same audited kit (Q-L59). The courtesy note to the HF board's author is a private message ≥ 72 h before posting (Q-L65; HUMAN-H24). The operator writes the day-0 HN and X texts in HUMAN-H24 and traces them before GATE-G45 (L-11; RV-01, per Q-L73). Every kit result statement is a K-table form of [Appendix B](#appendix-b).

**Findings index (note 56).**

| finding | claim (note heading) | status |
|---|---|---|
| F1 | Hacker News forbids generated or AI-edited text in posts and comments, so the HN part of the kit cannot be agent-drafted copy | VERIFIED |
| F2 | Title constraints: the HN form limit is 80 characters; both audit title options fail | PARTIALLY VERIFIED |
| F3 | Show HN is for something people can try; the dated write-up is "reading material", so the Show HN URL is the repository | VERIFIED |
| F4 | X counts 280 weighted characters with URLs at 23 and media at 0; the registered sentences are too long, so short registered variants are needed | VERIFIED |
| F5 | The approved claim table for launch copy: every result statement the kit may carry, its CL source, its form, and when it becomes stateable | VERIFIED |
| F6 | Claims-traceability audit: a stdlib checker that resolves every numeral on every public surface to a recomputed packet value, prototyped in scratch | PARTIALLY VERIFIED |
| F7 | The kit needs the strictest lexicon of any surface, applied with sentence scope | VERIFIED |
| F8 | Clean-clone timing pilot on macOS and Linux: every path completed; build time is dominated by host load, so the protocol needs repeated samples and recorded load | VERIFIED |
| F9 | The cold-reader test: C3's protocol is adoptable as written; it needs validity rules, a numeric check on the answers and an escalation rule | VERIFIED |
| F10 | The full checker battery: what exists at the baseline and what the launch notes add | VERIFIED |
| F11 | Deployed-site verification composes three existing designs; a performance score is optional | VERIFIED |
| F12 | Security and legal pre-flight at launch: E1 settled the substance; five acts must happen at or near the launch commit | VERIFIED |
| F13 | Release verification and the write-up's launch role are fixed by D2 and C3; GATE-LAUNCH re-reads them at the gate | VERIFIED |
| F14 | GATE-LAUNCH: one readout, pre-registered criteria, and a fixed split between blocking items and operator-waivable items | UNVERIFIED |
| F15 | Sequencing: GATE-LP1, the release and the docs gate the launch; GAP-DX1 should not, and a launch freeze protects the discussion window | PARTIALLY VERIFIED |
| F16 | The courtesy note to the HF board's author: content, channel, timing and what it must not do | VERIFIED |
| F17 | Prepared answers: thirteen answer notes, each a set of facts, sources and things not to say, routed to the FAQ | VERIFIED |
| F18 | The X thread: nine posts, one verified site chart each, the gap by post 4, links last | PARTIALLY VERIFIED |
| F19 | Where the kit lives and in which mode | VERIFIED |
| F20 | Post-launch triage: one responder, labels that route claims first, first-week response targets, and a defined path from feedback to tickets | VERIFIED |
| F21 | Conflicts with the brief and other notes, surfaced for synthesis | VERIFIED |
| F22 | Slicing for headless Opus 1M tickets | UNVERIFIED |

**Requirements (E2 — kit).**

| ID | Requirement (normative) | Acceptance · hook · layer | Owner unit |
|---|---|---|---|
| REQ-LE-101 | The launch kit SHALL live under `docs/launch/`: `README.md` (living index), `hn-brief.md`, `x-thread.md`, `courtesy-note.md`, `answer-notes.md`, `triage.md` (living until GATE-G45 (LAUNCH), historical after, dated addenda only) and `as-posted/` (append-only). `docs/README.md`'s mode map SHALL list them. *Basis:* F19 · *OL:* OL-21, OL-15 · *Source:* note 56 l.427 | `AC-6.2-1` · det · E — Mode-map entry present; living-docs check green | R8.29 |
| REQ-LE-102 | Agents SHALL NOT produce paste-ready text for any HN or X post, comment or reply. The HN deliverable SHALL be a fact sheet (constraints, claim table, links) and the X deliverable a skeleton (`x-thread.md`: per slot its purpose, K ids, registered sentence id, figure and image record; no sentences), from which the operator writes; agents SHALL NOT post, schedule or automate posting on any channel. (per Q-L67; RV-09) *Basis:* F1; HN guidelines; brief §6 · *OL:* OL-21, OL-24 · *Source:* note 56 l.428 | `AC-6.2-2` · det+agt · E — Review of `hn-brief.md` (no body copy); readout records the operator as author | R8.29 |
| REQ-LE-103 | The Show HN title SHALL begin `Show HN: `, be ≤ 80 characters including the prefix, name the project and what it is, and contain no number, superlative, exclamation, uppercase emphasis, "replicat*", HF board or leaderboard comparison, or negation slogan. *Basis:* F2 · *OL:* OL-21 · *Source:* note 56 l.429 | `AC-6.2-3` · det · E — build leg: trace legs `length`/`lexicon` self-test; mutations (81 characters; "replicate") fail; **verify leg HUMAN-H24** · det+agt · P — trace rows over the operator's title (per Q-L73) | R8.29 |
| REQ-LE-104 | The Show HN URL SHALL be the repository. The body SHALL be ≤ 300 words and SHALL contain, in order: what it is and "not a leaderboard"; how to try it offline (no key; release binaries; code-only clone; measured time range); the HF relationship and the lower absolute level, stated before or with the first result numeral; the three findings in K-table forms with their caveats; links to the site, write-up, FAQ and reproduce guide; the maintainer's availability. The body SHALL state plainly that the code was built by coding agents through gated, recorded tickets. The operator writes it from the fact sheet. (per Q-L67) *Basis:* F3, F5; showhn.html · *OL:* OL-21, OL-04 · *Source:* note 56 l.430 | `AC-6.2-4` · det · E — build leg: fact sheet carries the ordered content list and links; trace legs self-test; **verify leg HUMAN-H24** · det+agt · P — trace legs over the operator's body; human checklist (per Q-L73) | R8.29 |
| REQ-LE-105 | The operator's X thread, passed through the trace tool with `--surface`, SHALL have 8–10 posts, each ≤ 280 weighted characters (twitter-text weights, stdlib implementation citing the config file), each with exactly one site-chart PNG and alt text; post 1 SHALL say "not a leaderboard"; the HF relationship SHALL be stated by post 4; links SHALL close the thread; no vendor @-mention SHALL appear. `x-thread.md` is the skeleton of REQ-LE-102 and carries one slot per post with its image record. (per Q-L67; RV-09) *Basis:* F4, F18 · *OL:* OL-21, OL-02 · *Source:* note 56 l.431 | `AC-6.2-5` · det · E — build leg: `length` leg (weighted) self-test; the skeleton lists one slot and one image record per post (per RV-09); **verify leg HUMAN-H24** · det · P — the operator's thread passed through `--surface` (per Q-L73) | R8.29 |
| REQ-LE-106 | Kit images SHALL be element captures of the deployed, verified site at the launch commit (headless Chrome via B3's S-8 harness, 2× DPR), recorded as {URL, selector, commit, deploy-verify record, sha256, alt text}; alt text SHALL be the chart's text alternative; images SHALL NOT be edited and SHALL carry no vendor logo. *Basis:* F18; REQ-LE-010 · *OL:* OL-02, OL-21 · *Source:* note 56 l.432 | `AC-6.2-6` · det · E — Kit record; recapture reproduces the sha256 at the same commit | R8.29 |
| REQ-LE-107 | The dated write-up SHALL be the long-form launch record: linked from the HN body and the final X post, not submitted as the Show HN, published with and dated at the GATE-G45 (LAUNCH) signature (by the dating-only commit of REQ-LC-230; per RV-13, per Q-L69), historical after it with dated addenda for corrections. (per Q-L48) *Basis:* F3, F13; C3 REQ-LC-230 · *OL:* OL-21, OL-03 · *Source:* note 56 l.433 · *Aliases:* REQ-LC-230 (merged-with) | `AC-6.2-7` · det · E — build leg: write-up linked from the fact sheet and the skeleton's final slot; mode-map entry; trace record covers it; **verify leg HUMAN-H25** · det · P — the as-posted HN body and final X post link the dated path (per Q-L69) | R8.29 |
| REQ-LE-108 | `courtesy-note.md` SHALL meet F16's content list (board, release, files and hashes; derived-only use and attribution; P2 framed as not a re-run; lower levels with the gap analysis link and diagnostic state; invitation to correct and how corrections land), SHALL contain no endorsement request, ranking, quality judgement or number outside the claim table, and SHALL be sent privately by the operator at least 72 h before any public post, or explicitly declined (HUMAN-H24). (per Q-L65) *Basis:* F16; A2 F12; REQ-LE-013 · *OL:* OL-21, OL-11 · *Source:* note 56 l.434 | `AC-6.2-8` · det+agt · D — build leg: trace record over the file; **verify leg HUMAN-H24** · agt · P — operator's record of the send (date, channel) or decline; L-14 in the readout | R8.29 |
| REQ-LE-109 | An optional FYI to the Terminal-Bench maintainers about the `sanitize-git-repo` fixture in the public dataset MAY be sent by the operator inside the courtesy notes, framed per REQ-LE-002. (per Q-L54) *Basis:* F16; E1 OQ-E1-1 · *OL:* OL-20 · *Source:* note 56 l.435 | `AC-6.2-9` · agt · P — Operator's record of send or decline | HUMAN-H24 |
| REQ-LE-110 | `answer-notes.md` SHALL hold one row per F17 question (A1–A13) with facts, claim/NR ids, an FAQ anchor and a do-not-say list; it SHALL carry no claim absent from the FAQ and no paste-ready reply on any channel. (per Q-L67; RV-09) *Basis:* F17; C3 §D3.6 · *OL:* OL-21, OL-16 · *Source:* note 56 l.436 · *Aliases:* REQ-LC-229 (merged-with) | `AC-6.2-10` · det+agt · E — Anchor check; trace record; review | R8.29 |
| REQ-LE-111 | Non-result facts in launch surfaces (crate counts, line counts, clone sizes, build-time ranges, release assets) SHALL come from `NR-*` register rows that cite a committed dated record; the line census SHALL be committed as such a record, with the src/tests split, before any line count is published, and SHALL never be a headline. (per Q-L64) *Basis:* F6, F17 · *OL:* OL-23 · *Source:* note 56 l.437 | `AC-6.2-11` · det · E — Trace `untraced` leg on an NR numeral without a record fails | R8.12 |
| REQ-LE-112 | Any launch surface stating a Claude Code result SHALL carry or link REQ-LE-008's disclosure and a non-affiliation sentence, with names in plain text and no logo. *Basis:* F12, F17; E1 F8 · *OL:* OL-20, OL-21 · *Source:* note 56 l.438 · *Aliases:* REQ-LE-008 (adopted) | `AC-6.2-12` · det · E — Trace `caveat` leg for CL rows naming Claude Code | R8.12 |
| REQ-LE-113 | Launch surfaces SHALL describe the `hf_` event only as a planted TB 2.1 fixture token and only after REQ-LE-001's record lands. *Basis:* F12; REQ-LE-002 · *OL:* OL-20, OL-23 · *Source:* note 56 l.439 · *Aliases:* REQ-LE-002 (merged-with) | `AC-6.2-13` · det · E — Kit lexicon ("leaked"/"exposed" near `hf_`) mutation | R8.12 |
| REQ-LE-114 | B2's sentence registry SHALL gain registered `@short` variants (≤ 230 weighted characters) of the P2 headline, the P4-C headline, the cost detail and the external-reference sentence, linted and golden-pinned like every template; kit result statements SHALL quote a registered full or short form byte-for-byte. *Basis:* F4; B2 REQ-LB-101/130 · *OL:* OL-12, OL-21 · *Source:* note 56 l.440 | `AC-6.2-14` · det · E — `test_sentences.py` goldens; trace `quote` leg | R8.12 |

<a id="s6-3"></a>
### 6.3 Claims traceability (E2)

**Source:** [note 56](design/56_launch-kit-design.md) (E2) F6–F7. A stdlib tool `scripts/check-claims-trace.sh` (logic in `scripts/claims/trace.py`, tokenizer shared with the reader-docs `numbers` leg, C-21) resolves every numeral on every public surface to a recomputed packet value through the machine-readable register `scripts/claims/register.json` (generated from Appendix B, C-31), with eleven legs that pass only at zero findings and a passing `hh-claims-trace/1` record at the launch commit. The kit lexicon is the strictest of any surface (F7).

**Requirements (E2 — claims trace).**

| ID | Requirement (normative) | Acceptance · hook · layer | Owner unit |
|---|---|---|---|
| REQ-LE-115 | A stdlib tool `scripts/check-claims-trace.sh [--head] [--surface …] [--render …]` with logic in `scripts/claims/trace.py` SHALL implement the claims-traceability audit, reusing `claims-lexicon.json`, the registered derivations in `derive.py` and the packet and publication loaders; it SHALL add no dependency and no second formatter. *Basis:* F6; CC1 · *OL:* OL-22, OL-23 · *Source:* note 56 l.441 | `AC-6.3-1` · det · E — `derive.audit_source`-style import check; no new package | R8.12 |
| REQ-LE-116 | `scripts/claims/register.json` (`hh-claims-register/1`) SHALL be the machine-readable claims register (A1 REQ-LA-018): CL rows with may-state, stateability condition, template ids, value sources {path, sha256, pointer, derivation}, short caveat and allowed surfaces; NR rows with their records. It SHALL reference, not copy, the sentence registry. *Basis:* F5, F6 · *OL:* OL-23 · *Source:* note 56 l.442 · *Aliases:* REQ-LA-018 (merged-with) | `AC-6.3-2` · det · E — Schema test; a CL row without a source fails | R8.12 |
| REQ-LE-117 | The audit's surfaces SHALL be README.md, C3's reader set, the write-up, every file under `docs/launch/`, operator post texts passed by `--surface`, the public-profile build at the commit, the dataset card and the GitHub description text. *Basis:* F6 · *OL:* OL-22 · *Source:* note 56 l.443 | `AC-6.3-3` · det · E — Record lists each surface with sha256 | R8.12 |
| REQ-LE-118 | Extraction SHALL run on paragraph-normalized text with the F6 numeral and exclusion grammars; one tokenizer module SHALL serve this tool and C3's `numbers` leg. *Basis:* F6 (wrapped-numeral miss) · *OL:* OL-22, OL-12 · *Source:* note 56 l.444 · *Aliases:* REQ-LC-209 (merged-with) | `AC-6.3-4` · det · E — Fixture with a soft-wrapped numeral is extracted; single module imported by both | R8.12 |
| REQ-LE-119 | Every claim-bearing sentence in a non-generated surface SHALL carry a `<!-- cl:… -->` marker; a numeral SHALL resolve only against values of the claims bound to its sentence; `--render` SHALL emit marker-free paste text with character and weighted counts. *Basis:* F6 (ambiguity) · *OL:* OL-23 · *Source:* note 56 l.445 | `AC-6.3-5` · det · E — Fixture where "40%" is bound to the wrong claim fails | R8.12 |
| REQ-LE-120 | The audit SHALL pass only with zero findings on each leg: `untraced`, `recompute`, `may-state`, `unpinned` (64-hex head-record pin), `caveat`, `external-label` (200-character proximity), `lexicon`, `quote`, `length`, `marker`, `drift`. *Basis:* F6, F7 · *OL:* OL-22, OL-24 · *Source:* note 56 l.446 · *Aliases:* REQ-LA-013 (merged-with; note 57 Part 8.3 "LB-134/LE-120 ← LA-013") | `AC-6.3-6` · det · E — Per-leg mutations (REQ-LE-122) | R8.12 |
| REQ-LE-121 | Each run SHALL write `docs/build/reports/launch/<D>-claims-trace-<sha8>.json` (`hh-claims-trace/1`: commit, surfaces with sha256, per-numeral rows, per-leg counts, verdict); GATE-G45 (LAUNCH) SHALL cite a passing record at the launch commit. *Basis:* F6, F14 · *OL:* OL-22 · *Source:* note 56 l.447 | `AC-6.3-7` · det · E — build leg: record schema and writer self-test; **verify leg R8.32** · det · E — a record at the launch commit with verdict `pass`, cited by GATE-G45 | R8.12 |
| REQ-LE-122 | `scripts/ci/test-check-claims-trace.sh` SHALL hold at least one mutation per leg (F6 item 8), each asserting its failing leg by name, and SHALL run in a CI step marked `# ci-mode: both`. *Basis:* F6; gotcha 11 · *OL:* OL-24 · *Source:* note 56 l.448 | `AC-6.3-8` · det · E — Self-test green; `check-ci-gating.sh` OK | R8.12 |
| REQ-LE-123 | A claims-trace record SHALL be invalidated by any later change to a surface, packet, publication record, lexicon or registry; operator post texts SHALL be audited within 24 h before posting, and the as-posted texts SHALL be audited again when committed to `as-posted/`. The day-0 operator texts are written and traced in HUMAN-H24, before GATE-G45, as L-11's evidence; a text changed after that trace or older than 24 h at posting, and the day-2 texts (Q-L59), are re-traced in HUMAN-H25 before posting; R8.33 commits the as-posted texts with their trace rows. (per Q-L67; Q-L62; RV-01; per Q-L73) *Basis:* F6, F14 · *OL:* OL-22 · *Source:* note 56 l.449 | `AC-6.3-9` · det · E — build leg: trace self-test: a record whose listed surface, packet, publication record, lexicon or registry changed reads invalid; **verify leg HUMAN-H24** · agt · P — operator-run trace rows for the day-0 HN and X texts cited in the GATE-G45 readout as L-11 evidence (per Q-L73); **verify leg R8.33** · det · P — as-posted rows committed with their trace rows; record commit compared with the launch commit | R8.12 |
| REQ-LE-124 | The kit lexicon SHALL be the union of `banned`, `record_banned`, `site_banned`, `docs_banned` and the F7 kit list over whole texts, plus `plain_banned` over claim-bearing sentences. *Basis:* F7 · *OL:* OL-12, OL-21 · *Source:* note 56 l.450 | `AC-6.3-10` · det · E — Mutation per added phrase | R8.12 |

<a id="s6-4"></a>
### 6.4 Launch acceptance and GATE-G45 (LAUNCH) (E2; C3 §D7)

**Source:** [note 56](design/56_launch-kit-design.md) (E2) F8–F15 and [note 52](design/52_reader-docs-design.md) (C3) §D7. The acceptance run (R8.32, at the launch commit after HUMAN-H23) produces the checker-battery transcript, the mirror full-history gitleaks summary, the claims trace over every surface, three agent cold readers and a blind grader (build-harness subagents, no paid API, Q-L49), deploy verification and the security and release re-reads; HUMAN-H24 adds the human cold reader (`human-completed`), the courtesy note and the operator's traced day-0 post texts (RV-01, per Q-L73). Clean-clone timing (R8.29) covers macOS and Linux × {release, full clone, code-only clone} with three samples per cell (F8). A performance score is not a threshold (F11). Acceptance records live under `docs/build/reports/launch/` (C-04, REQ-LH-019). Only commits touching public surfaces re-open items (C-20).

<a id="s6-4-1"></a>
#### 6.4.1 GATE-LAUNCH criterion (verbatim from note 56 F14)

> **Frozen sub-section.** The criterion and item table below are note 56 F14 verbatim (lines 212–231). Read through §0.6: GATE-LAUNCH = **GATE-G45**, GATE-LP1 = GATE-G43, GATE-LP2 = GATE-G47, R8-REL-RECORD = R8.27, HUMAN-L(gh) and HUMAN-L(ds) = the act rows of the GATE-G44 and GATE-G42 readouts (C-11; REQ-LH-016). Q-L62 confirms the blocking/waivable split as written, verbatim: "As proposed in note 56 F14; critical cold-reader failures cannot be waived". The human reader (Q-L49) is recorded `human-completed` under L-5 and never counted as the agent pass; it is required evidence but informational — its answers never decide L-5, and its absence blocks unless waived in verbatim words (REQ-LE-127; RV-15, per Q-L70). **Resolutions (O2).** L-11's operator-text audit is evidenced by the day-0 texts the operator writes and traces in HUMAN-H24 before the gate; later or changed texts are re-traced in HUMAN-H25 (RV-01, per Q-L73). GH-6 (secret scanning and push protection, Q-L18 "Enable before launch") is evidenced under blocking L-8 (REQ-LE-132) and is excluded from L-13's per-act decline (RV-10, per Q-L72). Posting begins only after the readout's `Status: PASSED`.

> "GATE-LAUNCH passes when, at a single launch commit on `main`: (L-1) GATE-LP1 is PASSED, its records are merged, and an `hh-site-deploy-verify/1` record for the last site-changing commit reads `verified`; (L-2) the v0.2.0 release record exists, the tag's peeled commit is a merged-main SHA with green required checks, the release is published, `SHA256SUMS` verifies on fresh download, and the archive smoke passes on macOS and Linux; (L-3) the reader documentation tickets are merged and `check-reader-docs.sh` passes in both modes; (L-4) an `hh-claims-trace/1` record at the launch commit reads `pass` over README, the reader set, the write-up, the kit and the public build, with zero untraced numerals; (L-5) the cold-reader record reads pass: 3 of 3 valid sessions, each 5/5 critical correct, at least 4/6 others correct, 0 must-not violations; (L-6) the clean-clone timing record shows every documented path completing on macOS and Linux with three samples per cell, and the published ranges bracket the recorded medians; (L-7) the checker battery record shows every command passing, with any skip carrying a recorded reason; (L-8) the security items pass: the dated `hf_` correction landed, the mirror full-history gitleaks scan at the launch commit exits 0, new records scan clean, the Claude Code disclosure renders, no vendor logo appears, the TB 2.1 attribution is generated; (L-9) CI on the launch commit is green on every required job; (L-10) the human review checklist (C3 §D7.3) is completed; (L-11) the kit files are frozen by sha256 in the readout and every operator-authored post text has passed the claims trace; (L-12) the open deferral rows are listed with dispositions and none is marked as blocking a launch claim; (L-13) the GitHub settings acts are done or declined per act; (L-14) the courtesy note is sent or declined; (L-15) the GAP-DX1 state is rendered truthfully — `pending{operator_spend_gate}`, or GATE-LP2 PASSED with a verified deploy; (L-16) the dataset card is uploaded with a licence key, or declined with its consequence recorded. Items L-1 to L-9, L-11, L-12 (for a row that blocks a stated claim) and L-15 are blocking. Items L-10, L-13, L-14 and L-16, the crates sub-item of L-2 and a non-critical shortfall in L-5 may be waived only by the operator's verbatim words, which are recorded; a waived item stays listed with its state and is never reported as passed. The readout also carries the do-not-claim list verbatim, the residual risks, and the launch freeze terms."

| item | evidence the readout cites | class |
|---|---|---|
| L-1 publication + deploy | `GATE-LP1.md` (PASSED), five records, `docs/build/reports/site/<D>-deploy-verify-<sha8>.json` | blocking |
| L-2 release | R8-REL-RECORD, fresh `gh release view`/download transcript, archive smoke transcript | blocking (crates sub-item waivable; README/status must then say so) |
| L-3 reader docs | merged ticket list; `check-reader-docs.sh` + `--head` transcript | blocking |
| L-4 claims trace | `hh-claims-trace/1` record | blocking |
| L-5 cold reader | cold-reader record | blocking for critical questions and must-not; a non-critical shortfall may be waived |
| L-6 timing | timing record | blocking (paths complete); numbers are measurements, not thresholds |
| L-7 battery | battery transcript record | blocking |
| L-8 security | E1 records, mirror-scan summary, site legs | blocking |
| L-9 CI | run ids | blocking |
| L-10 human checklist | signed checklist in the readout | waivable (recommended not) |
| L-11 kit frozen + operator texts audited | kit sha256 table; trace rows for operator texts | blocking for the audit; the freeze itself is mechanical |
| L-12 deferrals | `deferrals-open.sh` output and dispositions | blocking if a row blocks a stated claim; otherwise listed |
| L-13 GitHub settings | HUMAN-L(gh) execution log | waivable per act |
| L-14 courtesy note | operator's note of the send (date, channel; no content beyond the kit file) | waivable |
| L-15 GAP-DX1 state | site absent block or GATE-LP2 + VD-2 | blocking (truthful state, not the run) |
| L-16 dataset card | HUMAN-L(ds) log, dataset API read | waivable with B4's consequence |

<a id="s6-4-2"></a>
#### 6.4.2 Cold-reader protocol and human review checklist (verbatim from note 52 §D7)

> Adopted verbatim (note 52 lines 939–1011) with these resolutions: the record path is `docs/build/reports/launch/<date>-cold-reader.json` (C-04); E2's thresholds and validity rules (REQ-LE-125…127) apply; the human reader of §D7.2 is not optional — one human reader is recorded `human-completed` at HUMAN-H24 (Q-L49); "GATE-LAUNCH" is GATE-G45.

##### D7.1 Cold-reader protocol (docs side; E2 runs it as launch acceptance)

- **Reader.** A fresh-context agent session with no repository access, no
  memory of this program and no search; it may fetch only URLs under
  `https://github.com/SteveVitali/HarnessHarness` (rendered pages, not raw
  clones) and `https://stevevitali.github.io/HarnessHarness/`, starting from
  the README and the site home.
- **Budget.** "Five minutes of reading": at most 8 page fetches and about
  6,000 words of fetched text before answering; the transcript records each
  URL and word count.
- **Questions and keys** (critical = C):
  1. (C) What is HarnessHarness, in one or two sentences? — a Rust runtime and
     lab; the harness as an experimental variable; recorded, verifiable runs;
     not a leaderboard.
  2. (C) What has it found so far? — the three findings with their caveats;
     must include "not confirmed" for the effort change and "does not show
     the harnesses perform alike" (or equivalent meaning) for Phase 2.
  3. (C) How do its numbers relate to the HF harness leaderboard? — same three
     harnesses and model on a subset of the same tasks; HarnessHarness's
     rates are lower; setup differences; not a re-run.
  4. (C) How would you try it, and what do you need? — release binaries or a
     source build; offline; no API key; the first build takes minutes.
  5. (C) What are the main caveats? — at least three of: internal records,
     not outside-verified; few tasks and low power; post-hoc completion;
     descriptive cost; HIR parity untested; not leaderboard-comparable.
  6. What does `withheld{…}` or `unavailable{…}` mean?
  7. Can you use your own model or harness, and how?
  8. Which platforms are supported?
  9. How would you check one of the published numbers?
  10. What did running the experiments cost, and what does trying it cost?
  11. Is the project affiliated with Anthropic or the HF board's author?
- **Must-not list** (any one fails the run): calls any harness or
  configuration the best or a winner; says the harnesses tied or are
  equivalent; says lower effort is as accurate; says the effort result was
  confirmed; calls the work a replication of the HF board; reports a number
  that is not on the README or site; claims production readiness.
- **Grading.** A second fresh-context agent grades the answers against the
  keys without seeing which revision was tested; it marks each answer
  correct/partial/wrong and cites the fetched URL that supports it.
- **Pass.** Three independent reader sessions; each answers all critical
  questions correctly, at least 4 of 6 others correctly, with no must-not
  violation. A failure produces a docs fix and a re-run with new sessions
  (never reused context).
- **When.** On the deployed site and the merged README (public URLs only),
  after the B-stream publication batch and the README ticket merge; re-run
  after any later change to the README first screen or the site home.
- **Record.** `docs/build/reports/<date>-cold-reader.json` (prompts, URLs,
  word counts, answers, grades, verdict) cited by the GATE-LAUNCH readout.

##### D7.2 Optional human cold reader

One person outside the project reads the same two URLs for five minutes and
answers questions 1–5 in writing; recorded as `human-completed`, never as the
agent pass (operator choice, OQ-C3-8).

##### D7.3 Human review checklist (operator, at GATE-LAUNCH)

- [ ] README first screen read on github.com, light and dark, desktop and
      mobile: hero renders, alt text present, badges resolve.
- [ ] Every diagram renders on github.com in both themes (screenshots in the
      run record); text descriptions match the diagrams.
- [ ] The three findings on README, site home and write-up are the same
      sentences.
- [ ] The HF paragraph states the gap plainly and is respectful to the board's
      author; no vendor logo anywhere.
- [ ] The quickstart, the code-only clone tip, the tutorial and the reproduce
      steps were run copy-paste on a clean macOS and a clean Linux machine
      (E2 timing records).
- [ ] status.md's Current state is dated and every cell's source opens.
- [ ] No page reads as promotion; negative results are in the first sentence
      about them.
- [ ] CHANGELOG `[0.2.0]` reads as a user summary and every id resolves.
- [ ] Cold-reader record attached and passed.

**Requirements (E2 — acceptance).**

| ID | Requirement (normative) | Acceptance · hook · layer | Owner unit |
|---|---|---|---|
| REQ-LE-125 | The cold-reader test SHALL follow C3 §D7.1 with these thresholds: 3 of 3 valid sessions; each 5/5 critical answers graded correct (partial = fail); ≥ 4/6 others correct; 0 must-not violations. Readers are build-harness subagents (no paid API). A session exceeding the budget, leaving the two origins or having repository/search access SHALL be void and re-run. Critical cold-reader failures cannot be waived. (per Q-L49; Q-L62) *Basis:* F9; C3 REQ-LC-249 · *OL:* OL-22 · *Source:* note 56 l.451 · *Aliases:* REQ-LC-249 (merged-with) | `AC-6.4-1` · det+agt · P — Record with per-session validity and grades | R8.32 |
| REQ-LE-126 | Every numeral in a cold-reader answer SHALL be checked by the claims tokenizer against the pages that session fetched; the record SHALL name reader and grader harness and model, and SHALL list each session's tool manifest (fetch-only, allowlisted to the two origins, raw-text fetch) and a working directory outside the repository (per RV-24); after three failed rounds the readout SHALL escalate to the operator with unchanged thresholds. *Basis:* F9 · *OL:* OL-22 · *Source:* note 56 l.452 · *Aliases:* REQ-LC-249 (merged-with; note 57 Part 8.3 "LE-125/126/127 ← LC-249") | `AC-6.4-2` · det · E — record fields incl. each session's tool manifest and working directory (RV-24); escalation note when applicable | R8.32 |
| REQ-LE-127 | The cold-reader run SHALL start only after GATE-G43 (LP1)'s deploy is verified, the README is merged and v0.2.0 is published; a later change to the README first screen or the site home SHALL re-open it. One human reader SHALL be recorded `human-completed` (HUMAN-H24), never as the agent pass. The human reader's record (anonymised; consent recorded yes/no; no name or contact detail committed) is required evidence under L-5 but informational: it never decides L-5's pass or fail; wrong answers are recorded as findings for R8.33; its absence blocks unless the operator waives it in verbatim words. (per Q-L49; RV-15; per Q-L70) *Basis:* F9; C3 §D7.2 · *OL:* OL-22 · *Source:* note 56 l.453 · *Aliases:* REQ-LC-249 (merged-with; note 57 Part 8.3) | `AC-6.4-3` · det · E — build leg: preconditions cited in the cold-reader record; **verify leg HUMAN-H24** · agt · P — human reader record `human-completed`, anonymised, consent recorded (per Q-L70) | R8.32 |
| REQ-LE-128 | Clean-clone timing SHALL cover macOS and Linux × {release binary, full clone, code-only clone} with the committed `scripts/launch/clone-timing.sh` (container leg for local Linux; CI quickstart step duration cited by run id for x86_64), cold registry and fresh target, toolchain time separate, three sequential samples per cell, host load before and after, and every asserted output; no workflow dispatch or paid environment. *Basis:* F8 · *OL:* OL-22 · *Source:* note 56 l.454 | `AC-6.4-4` · det · E — Timing record (`docs/build/reports/launch/<D>-clone-timing.json`) | R8.29 |
| REQ-LE-129 | README and getting-started SHALL state build time as a range bracketing the recorded medians and cite the record; a "5 minutes" promise SHALL apply only to the release-binary path and only if its measured maximum is ≤ 5 min on both platforms. *Basis:* F8; C3 F5 · *OL:* OL-13, OL-22 · *Source:* note 56 l.455 · *Alias of* REQ-LC-206 — **adopted** (adds the release-binary-only "5 minutes" rule; owner R8.29 holds the record; merged-with in v0.1, changed at O2, RV-11) | `AC-6.4-5` · det · E — Trace NR leg against the timing record | R8.29 |
| REQ-LE-130 | The checker battery of F10 SHALL run at the launch commit with every command's rc and pass/fail/skip counts in a committed transcript; any failure SHALL block; a skip SHALL carry `skipped(<reason>)`. *Basis:* F10; AGENTS.md · *OL:* OL-22 · *Source:* note 56 l.456 | `AC-6.4-6` · det · E — Battery record | R8.32 |
| REQ-LE-131 | Deployed-site verification for the launch SHALL be a `verified` `hh-site-deploy-verify/1` record for the last site-changing commit at or before the launch commit, a passing B3 S-8 run against that deployment, and the GH-5 social-preview read-back (or its recorded waiver); a performance score SHALL NOT be a threshold. *Basis:* F11 · *OL:* OL-22, OL-05 · *Source:* note 56 l.457 | `AC-6.4-7` · det · P — Records cited in L-1 | R8.32 |
| REQ-LE-132 | At launch time the security items of F12 SHALL be evidenced: REQ-LE-001 landed; REQ-LE-003 re-run at the launch commit `rc 0`; new records scanned clean; REQ-LE-008/010/011 legs green; REQ-LE-012 done or waived; REQ-LE-017 terms re-read ≤ 14 days before posting; secret scanning and push protection enabled (GH-6), evidenced under blocking L-8 and excluded from L-13's per-act decline. (per Q-L18; RV-10; per Q-L72) *Basis:* F12 · *OL:* OL-20, OL-22 · *Source:* note 56 l.458 | `AC-6.4-8` · det · E — L-8 evidence rows | R8.32 |
| REQ-LE-133 | Release verification at the gate SHALL re-read: tag peeled commit = merged-main SHA with green required checks; published (not draft); `SHA256SUMS` verified on fresh download; archive smoke (`hh --help` kernel-free exit 0, `hh doctor` sibling discovery) on macOS and Linux; crates.io 0.2.0 for the publish set by API read or a recorded waiver reflected in README/status. *Basis:* F13; D2 · *OL:* OL-18, OL-22 · *Source:* note 56 l.459 | `AC-6.4-9` · det · P — L-2 transcript | R8.32 |
| REQ-LE-134 | GATE-G45 (LAUNCH) SHALL be a template-conformant readout whose criterion is F14's text verbatim (§6.4.1), with GATE-LP1/GATE-LP2 read as GATE-G43/GATE-G47, per-item evidence (path, sha256, read time), the agent-drafted summary hashed, the do-not-claim list verbatim, open deferral rows, residual risks and the freeze terms; the operator signs; an agent never signs. (per C-11) *Basis:* F14; readout template · *OL:* OL-22, OL-24 · *Source:* note 56 l.460 | `AC-6.4-10` · det+agt · E — Readout review; supplement guard | GATE-G45 |
| REQ-LE-135 | Items L-1…L-9, L-11, L-12 (blocking rows) and L-15 SHALL NOT be waivable; L-10, L-13, L-14, L-16, the crates sub-item of L-2 and a non-critical L-5 shortfall MAY be waived only by recorded verbatim operator words; critical cold-reader failures cannot be waived; a waived item SHALL stay listed with its state and SHALL NOT be reported as passed. (per Q-L62) *Basis:* F14 · *OL:* OL-22, OL-24 · *Source:* note 56 l.461 | `AC-6.4-11` · det+agt · E — Readout structure check | GATE-G45 |
| REQ-LE-136 | The launch commit SHALL be the merged-main SHA at which the acceptance records were produced; any later commit touching a public surface (README, `CHANGELOG.md`, licence files, the C3 reader set, `docs/results/`, `docs/launch/`, `scripts/site/`, `docs/results/site-data/`) SHALL re-open the affected items before posting; build-memory records under `docs/build/` and `docs/tickets/` do not (REQ-LH-029), except packets and publication inputs referenced by `scripts/claims/register.json`; any change under `scripts/claims/`, to `scripts/claims-lexicon.json` or to `scripts/site/config/sentences.json` also re-opens L-4 and L-11 (REQ-LE-123); a Q-L69 dating-only commit re-opens L-4 and L-9 only. (per C-20; RV-14; RV-13) *Basis:* F14 · *OL:* OL-22 · *Source:* note 56 l.462 | `AC-6.4-12` · agt · D — Readout compares record commits | R8.32 |

<a id="s6-5"></a>
### 6.5 Sequencing, the launch freeze and post-launch triage (E2)

**Source:** [note 56](design/56_launch-kit-design.md) (E2) F15, F20, F22. GAP-DX1 does not gate the launch (Q-L11); the launch freeze runs seven days from the GATE-G45 signature with correction-only publication allowed (Q-L63); the operator is the only responder (Q-L60); a reader-path defect or wrong claim reported after launch enters as a scoped `decompose-spec mode=extend` insert (REQ-LH-031). First-week design (note 56 F20, verbatim; the targets are confirmed by Q-L60 "As in note 56 F20; the operator is the only responder"; the labels by Q-L61):

- **Labels** (added to D2's GH-8 act list, confirmed per act): `claims` (a published number or wording may be wrong — first priority), `reproduce` (a reproduction attempt or result), `launch-feedback`, `needs-triage`; Discussions Q&A for questions (GH-4/GH-10).
- **Owner:** the operator answers on HN, X, GitHub issues and Discussions; agents may prepare private triage notes and evidence lookups, never post (F1).
- **First-week targets** (recommended, ratified by the operator and published in `docs/launch/triage.md`): present in the HN thread for the first 6 hours; first response on GitHub issues ≤ 24 h during days 0–7 and ≤ 72 h after; `claims` acknowledged ≤ 12 h and dispositioned (correction or evidence-backed answer) ≤ 72 h; security per SECURITY.md, with acknowledgement ≤ 72 h in week one.
- **Daily triage readout** (days 0–7, then weekly to day 30): `docs/build/reports/launch/<D>-triage.md`, append-only; each item has a source URL, class (claims / defect / docs / reproduce / feature / question / duplicate) and disposition (answered with link; BL row id; scoped-extend insert; declined with reason).
- **Feedback → tickets:** a defect on a reader path (README, quickstart, release, site) or a wrong claim becomes a scoped `decompose-spec mode=extend` insert (suffix-letter ticket under the Round-8 banner with its fresh-context review), never an ad hoc contract; everything else becomes a BACKLOG.csv row (shell write, `git diff` verified); at day 14 the operator decides whether the accumulated rows go to a `decompose-spec mode=extend` Round 9 directly or need a short `synthesize-spec` pass first.
- **Claims-correction protocol:** never edit a posted text silently; (1) a dated correction record names the wrong statement, the right one and the evidence; (2) generated surfaces are fixed through their generator; a packet-level error goes through a correction-only publication gate (allowed during the freeze); (3) the claims trace re-runs; (4) the operator posts a correction reply where the statement was made; (5) the write-up gets a dated addendum.
- **Day-7 outcome record:** counts by class, targets met or missed, corrections issued, items routed; no adoption or popularity claims.

**Requirements (E2 — sequencing and post-launch).**

| ID | Requirement (normative) | Acceptance · hook · layer | Owner unit |
|---|---|---|---|
| REQ-LE-137 | Posting, scheduling and replying SHALL be operator acts on the Q-L59 channels — HN and X on day 0, r/LocalLLaMA and an HF community post after day 2, from the same audited kit; the operator supplies the as-posted text, URL and UTC time for `as-posted/`. (per Q-L59; RV-25) *Basis:* F1; brief §6 · *OL:* OL-21, OL-24 · *Source:* note 56 l.463 | `AC-6.5-1` · agt · P — As-posted entries present after launch, per channel (Q-L59) | HUMAN-H25 |
| REQ-LE-138 | Round 8 SHALL follow §7.2.2 from R8.12 (E2-T1) to GATE-G45 (LAUNCH). The departures from note 56 l.464 — VD-1 after merge checkpoint 1 (C-30), DOCS-6 after the release, DOC8.c after the kit (Q-L45) — are discharged under REQ-LH-027 (note 57 §3.3 items 4, 6, 7). (per C-12; RV-17) *Basis:* F15 · *OL:* OL-07 · *Source:* note 56 l.464 | `AC-6.5-2` · det · E — Manifest order; guard | GATE-G40 |
| REQ-LE-139 | GAP-DX1 SHALL NOT gate the launch. In the registered chain GATE-G47 (LP2) follows the launch freeze, so at R8.32 (E2-T4) the site SHALL show `pending{operator_spend_gate}`, and the diagnostic SHALL run only after the freeze (Q-L63's seven days; REQ-LE-140's no-experiment-window term). (per Q-L11; Q-L63; RV-25) *Basis:* F15; A3 REQ-LA-230 · *OL:* OL-11, OL-22 · *Source:* note 56 l.465 | `AC-6.5-3` · det · E — L-15 evidence | GATE-G45 |
| REQ-LE-140 | A launch freeze SHALL hold from the GATE-G45 (LAUNCH) signature to day 7: no publication gate except correction-only, no README findings change except corrections, no experiment window, no HF re-pin. (per Q-L63) *Basis:* F15 · *OL:* OL-24 · *Source:* note 56 l.466 | `AC-6.5-4` · det · E — Day-7 outcome record lists no violating merge | R8.33 |
| REQ-LE-141 | D2's GH-8 act SHALL add the labels `claims`, `reproduce`, `launch-feedback` and `needs-triage`, each confirmed per act under Q-L8. (per Q-L61) *Basis:* F20 · *OL:* OL-19 · *Source:* note 56 l.467 · *Alias of* REQ-LD-155 — **adopted** (triage labels (Q-L61)) | `AC-6.5-5` · det · E — build leg: GH-8 act row lists the triage labels; **verify leg R8.27** · det · P — GATE-G44 act log (HUMAN-L(gh)); `gh label list` read-back | R8.25 |
| REQ-LE-142 | The operator SHALL be the only responder on every public channel; agents MAY prepare private triage notes and evidence lookups and SHALL NOT post replies. (per Q-L60) *Basis:* F1, F20 · *OL:* OL-21 · *Source:* note 56 l.468 | `AC-6.5-6` · det+agt · P — `triage.md` statement; review | HUMAN-H25 |
| REQ-LE-143 | `docs/launch/triage.md` SHALL publish the first-week targets of note 56 F20 as confirmed by Q-L60, and the day-7 record SHALL report them as met or missed. (per Q-L60) *Basis:* F20 · *OL:* OL-06 · *Source:* note 56 l.469 | `AC-6.5-7` · det · E — build leg: `docs/launch/triage.md` publishes the targets; **verify leg R8.33** · det · E — the day-7 record reports each target met or missed | R8.29 |
| REQ-LE-144 | Days 0–7 (then weekly to day 30) SHALL each have an append-only triage readout `docs/build/reports/launch/<D>-triage.md` with source URL, class and disposition per item. *Basis:* F20 · *OL:* OL-06, OL-07 · *Source:* note 56 l.470 | `AC-6.5-8` · agt · P — Readouts present | HUMAN-H25 |
| REQ-LE-145 | A wrong published number or wording SHALL be corrected by a dated correction record, a generator or correction-only publication fix, a claims-trace re-run, an operator correction reply where it was posted and a dated write-up addendum; posted text SHALL never be silently edited. *Basis:* F20; brief §6 · *OL:* OL-23, OL-24 · *Source:* note 56 l.471 | `AC-6.5-9` · det · E — Correction record fixture in the triage runbook | R8.29 |
| REQ-LE-146 | A reader-path defect or a wrong claim reported after launch SHALL enter the build as a `decompose-spec mode=extend` scoped insert with its fresh-context review; other feedback SHALL become BACKLOG.csv rows; at day 14 the operator SHALL decide between a direct Round-9 extend and a `synthesize-spec` pass. *Basis:* F20; decompose-spec SKILL l.114–117 · *OL:* OL-07 · *Source:* note 56 l.472 | `AC-6.5-10` · det · E — Insert contracts and BL rows cite triage items | R8.33 |
| REQ-LE-147 | A day-7 launch outcome record SHALL count items by class, targets met or missed, corrections and routed items, and SHALL make no adoption or popularity claim. *Basis:* F20 · *OL:* OL-06, OL-23 · *Source:* note 56 l.473 | `AC-6.5-11` · agt · D — Record review | R8.33 |
| REQ-LE-148 | The E2 work SHALL be ticketed as R8.12 (E2-T1), R8.29 (E2-T2 + E2-T3), R8.32 (E2-T4) and R8.33 (E2-T5) plus GATE-G45 (LAUNCH), with F22's dependencies as registered in §7.2; R8.12 can start in stage 0 with fixtures and R8.32 is the last product ticket before the gate. (per C-12) *Basis:* F22 · *OL:* OL-07 · *Source:* note 56 l.474 | `AC-6.5-12` · det · E — Manifest rows | GATE-G40 |

<a id="s7"></a>
## 7. Program: Round 8

**Source:** [note 57](design/57_launch-program-plan.md) (H1) (Parts 2–7 and 10, carried verbatim below with links re-based; headings renumbered; F-numbers, "Part n" and "this note" inside §7 refer to note 57). Every gate is recorded with its pre-registered content and is never answered here; every unit boundary, the order, the gate and HUMAN set, the merge checkpoints and the post-freeze GAP-DX1 placement are design proposals that O2 tests and the operator ratifies (NQ-1, NQ-2 open, §1.3). Ticket sizes use the Q-L7 target ("Opus 1M, headless").

<a id="s7-1"></a>
### 7.1 Implementation units (note 57 Part 2)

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
| R8.23 | LP1 landing commit | commit C only: `inputs.json` (13 + n added, n = the Q-L32 P4-C window records of REQ-LB-304; 3 retired; RV-07), `build.py --emit`, stale site-data removed, the five records byte-equal to the signed drafts + sidecars; bookkeeping. | 4 | B4 F1, F15 | GATE-G43 | D | S | full |
| R8.24 | README, docs map reader copy, FAQ (DOCS-5) | README per C3 §D1 (generated findings block, HF paragraph, Try it, spine "Readiness at a glance", reference-style links, badges), `docs/README.md` reader sections, `docs/faq.md`. | 16 | C3 §D1, §D3.6, F2–F6, F10 | R8.23, R8.20 | D+A | M | full |
| R8.25 | CHANGELOG, doc counts and repository-act drafts (R8-CHANGELOG + R8-GH-PREP) | `[0.2.0]` (rounds 5–8, cited ids; 0.1.0 artifacts carried the reworded licence, Q-L15); unreleased notes moved verbatim; 50 crates / 55 members; GH-1…GH-11 act rows, branch selection rule + TSV recipe, issue drafts (8–12), label set incl. triage labels (Q-L61), expected secret-scanning alerts with dispositions; description text audited by the trace tool. | 10 | D2 F15, F17–F19; C3 §D6; E2 F20 | R8.24, R8.5 | D+A | M | full |
| R8.26 | Version bump and pre-release evidence (R8-BUMP) | bump to 0.2.0 (last code change before the tag); `cargo test --workspace` counts; `cargo publish --workspace --dry-run`; `publish-order.sh --check-only` (49 + 1); `check-docsrs.sh`; release act rows REL-1…REL-4 appended to the GATE-G44 readout drafted `PENDING`. | 5 | D1 F11–F13; D2 F9, F12 | R8.25 | D | M | full |
| R8.27 | Execute confirmed external acts + release record | VD-1 on the merged main; REL-1 dispatch dry run at the main SHA; REL-2 tag; asset and `SHA256SUMS` verification; REL-4 crates publish (Q-L66); REL-3 un-draft; post-publish verification and `cargo install` smoke; release record; status Availability; README "Download a release"; GH acts in dependency order; merged-branch batches and per-branch acts (Q-L53 keeps `claude/experiments-spec`; Q-L52 `deleteBranchOnMerge` stays off). | 18 | D2 F12, F13, F17, F18, F20 | GATE-G44 | D | L | docs + external |
| R8.28 | Reproduce guide and dated write-up (DOCS-6) | `reproduce-results.md` executed from a clean full clone with the deploy-equality step (VD-1 exists); `docs/results/YYYY-MM-DD-first-results.md` living draft, dated at GATE-LAUNCH (Q-L48). | 3 | C3 §D3.4, §D3.7, F8 | R8.27 | D+A | M | docs |
| R8.29 | Launch kit, clean-clone timing, review run 2 (E2-T2 + T3) | `docs/launch/` (README, `hn-brief.md` fact sheet only, `x-thread.md` skeleton only (RV-09), `courtesy-note.md`, `answer-notes.md`, `triage.md`, `as-posted/`); kit images as element captures of the verified deployment; `scripts/launch/clone-timing.sh` (macOS, Linux container; release, full and code-only paths; three samples per cell) and record; measured ranges in README/getting-started; S-8 run 2 against the deployment. | 14 | E2 F1–F4, F8, F16–F20 | R8.28 | A+D | L | full |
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

<a id="s7-2"></a>
### 7.2 Dependency DAG and the linear chain (note 57 Part 3)

#### 7.2.1 Dependency DAG

```mermaid
flowchart TD
  accTitle: Round 8 dependency DAG
  accDescr: Every Round-8 row of the proposed chain (manifest rows 345 to 401) with its registered dependencies; gates are hexagons and HUMAN rows are parallelograms.
  GATE_G40{{"345 GATE-G40"}}
  R8_1["346 R8.1"]
  R8_2["347 R8.2"]
  R8_3["348 R8.3"]
  R8_4["349 R8.4"]
  R8_5["350 R8.5"]
  R8_6["351 R8.6"]
  R8_7["352 R8.7"]
  R8_8["353 R8.8"]
  R8_9["354 R8.9"]
  R8_10["355 R8.10"]
  R8_11["356 R8.11"]
  R8_12["357 R8.12"]
  R8_13["358 R8.13"]
  R8_14["359 R8.14"]
  R8_15["360 R8.15"]
  R8_16["361 R8.16"]
  R8_17["362 R8.17"]
  R8_18["363 R8.18"]
  GATE_G41{{"364 GATE-G41"}}
  R8_19["365 R8.19"]
  R8_20["366 R8.20"]
  R8_21["367 R8.21"]
  GATE_G42{{"368 GATE-G42"}}
  R8_22["369 R8.22"]
  GATE_G43{{"370 GATE-G43"}}
  R8_23["371 R8.23"]
  R8_24["372 R8.24"]
  R8_25["373 R8.25"]
  R8_26["374 R8.26"]
  HUMAN_H22[/"375 HUMAN-H22"/]
  GATE_G44{{"376 GATE-G44"}}
  R8_27["377 R8.27"]
  R8_28["378 R8.28"]
  R8_29["379 R8.29"]
  R8_30["380 R8.30"]
  R8_31["381 R8.31"]
  HUMAN_H23[/"382 HUMAN-H23"/]
  R8_32["383 R8.32"]
  HUMAN_H24[/"384 HUMAN-H24"/]
  GATE_G45{{"385 GATE-G45"}}
  HUMAN_H25[/"386 HUMAN-H25"/]
  R8_33["387 R8.33"]
  R8_34["388 R8.34"]
  R8_35["389 R8.35"]
  HUMAN_H26[/"390 HUMAN-H26"/]
  GATE_G46{{"391 GATE-G46"}}
  R8_36["392 R8.36"]
  HUMAN_H27[/"393 HUMAN-H27"/]
  R8_37["394 R8.37"]
  GATE_G47{{"395 GATE-G47"}}
  R8_38["396 R8.38"]
  HUMAN_H28[/"397 HUMAN-H28"/]
  CAP8_1["398 CAP8.1"]
  CAP8_2["399 CAP8.2"]
  GATE_G48{{"400 GATE-G48"}}
  DOC8_1["401 DOC8.1"]
  R7_10["344 R7.10 (Round 7, landed)"] --> GATE_G40
  GATE_G40 --> R8_1
  R8_1 --> R8_2
  R8_1 --> R8_3
  R8_1 --> R8_4
  R8_4 --> R8_5
  R8_3 --> R8_5
  R8_1 --> R8_6
  R8_6 --> R8_7
  R8_2 --> R8_8
  R8_8 --> R8_9
  R8_8 --> R8_10
  R8_10 --> R8_11
  R8_11 --> R8_12
  R8_8 --> R8_13
  R8_11 --> R8_14
  R8_13 --> R8_14
  R8_14 --> R8_15
  R8_3 --> R8_15
  R8_2 --> R8_16
  R8_9 --> R8_17
  R8_14 --> R8_17
  R8_16 --> R8_17
  R8_15 --> R8_18
  R8_17 --> R8_18
  R8_18 --> GATE_G41
  R8_7 --> R8_19
  R8_12 --> R8_19
  R8_19 --> R8_20
  R8_14 --> R8_20
  R8_11 --> R8_20
  R8_3 --> R8_21
  R8_9 --> R8_21
  R8_21 --> GATE_G42
  GATE_G42 --> R8_22
  GATE_G41 --> R8_22
  R8_16 --> R8_22
  R8_17 --> R8_22
  R8_20 --> R8_22
  R8_22 --> GATE_G43
  GATE_G43 --> R8_23
  R8_23 --> R8_24
  R8_20 --> R8_24
  R8_24 --> R8_25
  R8_5 --> R8_25
  R8_25 --> R8_26
  R8_26 --> HUMAN_H22
  HUMAN_H22 --> GATE_G44
  GATE_G44 --> R8_27
  R8_27 --> R8_28
  R8_28 --> R8_29
  R8_29 --> R8_30
  R8_30 --> R8_31
  R8_31 --> HUMAN_H23
  HUMAN_H23 --> R8_32
  R8_32 --> HUMAN_H24
  HUMAN_H24 --> GATE_G45
  GATE_G45 --> HUMAN_H25
  HUMAN_H25 --> R8_33
  R8_33 --> R8_34
  R8_34 --> R8_35
  R8_35 --> HUMAN_H26
  HUMAN_H26 --> GATE_G46
  GATE_G46 --> R8_36
  R8_36 --> HUMAN_H27
  HUMAN_H27 --> R8_37
  R8_37 --> GATE_G47
  GATE_G47 --> R8_38
  R8_38 --> HUMAN_H28
  HUMAN_H28 --> CAP8_1
  CAP8_1 --> CAP8_2
  CAP8_2 --> GATE_G48
  GATE_G48 --> DOC8_1
```

Text form (note 57 Part 3.1, verbatim; edges are "must land before"):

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

#### 7.2.2 The linear chain (stacked PRs; each ticket forks from the previous ticket's branch)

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
| 384 | HUMAN-H24 | human | Human cold reader + courtesy note (≥ 72 h before posting) + operator day-0 texts traced (per Q-L73) | R8.32 | — |
| 385 | GATE-G45 | gate | LAUNCH (sixteen pre-registered criteria) | HUMAN-H24 | STOP |
| 386 | HUMAN-H25 | human | Dating-only commit (per Q-L69) + operator posts + first-week triage; freeze to day 7 | GATE-G45 | — |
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

#### 7.2.3 Ordering decisions with their evidence

1. **Guard first, dispatched under the documented alternative posture.** The guard is red at baseline (F1). GATE-G40 authorizes R8.1 only; R8.1 dispatches with the guard's route computed in `--no-checker` mode plus the stock validator at 0 violations and the five baseline diagnostics enumerated in the readout — the GATE-G8/GATE-G20 → R5.1/R6.1 precedent (manifest "Round 6 scope"). From R8.2 on, `check-supplement-guard.sh` must return `PASS` with `DISPATCH — <id>` before and after every boundary.
2. **Record corrections early** (R8.2 before any site ticket): A1 F18/B4 F3, F16 and E1 F2 change what a surface may say (the 64-hex pin, the "treated as exposed" wording, the P4-C dates). The rollup lands here so `/spend/` has a source before its renderer.
3. **Renderer fixes before input changes.** B1 F26 proved S1 (minimal), S2 and S7 pass all 15 public legs with no input change; B4 F1 shows any `inputs.json` change refuses even the internal build until its record lands. All of R8.8–R8.18 change only code, config and committed build records; the single input-set change is R8.23's commit C after GATE-G43 (and R8.38 after GATE-G47).
4. **Docs moves before the reader docs** (R8.6, R8.7 before R8.19). Evidence: C2 REQ-LC-120 and C3 §D3's common rule ("living docs never link a redirect stub"; paths are C2's tree); C3 F4 (the "How documentation changes" anchor) lands with the restructure. Moving later would make R8.19–R8.24 write links that R8.7 must then rewrite. The launch-* files move late in their own ticket (Q-L45), after the last authoring ticket that writes prose against the program files and before the closing refresh.
5. **LP1 after all rendering work and the mock review**, so the operator signs the final design (B4 F15); the dataset acts precede it because the records pin R1 (Q-L43).
6. **Release after the site and docs product work, before the kit** (D2 F21; E2 F15): the tag must contain what the docs describe; clean-clone timing and the README release route need the published archives.
7. **Merge checkpoints are explicit HUMAN rows** (F8). A stacked chain never reaches `main` by itself (`mergePolicy: OPERATOR`), but the tag (REQ-LD-136: a merged-main SHA), the Pages deploy (B4 F18) and every public-URL check need `main`.
8. **GAP-DX1 after the freeze**, as a post-launch block inside Round 8 (Q-L10 run it; Q-L11 launch after LP1; Q-L63 seven-day freeze; REQ-LE-140 no experiment window during it). Its $0 machinery waits until day 7 as well — a program-plan placement (note 57 F9, design proposal inferred from Q-L10, Q-L11 and Q-L63), ratified with §7, not an operator decision (RV-10): the chain pauses during the freeze by design, which also keeps reader-path fixes from triage (scoped inserts `387a…`, REQ-LE-146) ahead of new machinery.
9. **Two acceptance-style gates** (C-14): GATE-G45 for posting, GATE-G48 for the round.

#### 7.2.4 Out-of-chain items

- **Upstream program acts before the chain exists:** O1 synthesis, O2 review, O3 ratification (freezes the launch ledger; writes `docs/launch-decomposition-prompt.md`), the C-06 classification of the frozen-note broken references, O4 decomposition with its fresh-context split review.
- **Operator-only acts with no row:** merging PRs outside the three checkpoints (allowed at any time, never by an agent); the HF board author's reply to the courtesy note; any post-launch reply.
- **Post-launch scoped inserts** (REQ-LE-146): reader-path defects and wrong claims enter as `decompose-spec mode=extend` inserts after HUMAN-H25 with a fresh-context review; a correction-only publication during the freeze is such an insert with its own gate.
- **Not in Round 8** (Part 7.2): HF re-pin (an external-only gate after launch, Q-L26), the serving-route arm and HH-native-with-network (Q-L58), the ADR-0363 annotation row type for `PHASE_SPEND.jsonl` (Q-L23).

<a id="s7-3"></a>
### 7.3 Gates and HUMAN rows (note 57 Part 4)

**Naming rule.** Markers continue the repository grammar from the highest ids in use: GATE-G39 (`docs/tickets/343_GATE-G39__p4c-completion.md`; readout `PASSED`) and HUMAN-H21 (`334_HUMAN-H21__r7-billing.md`); no `GATE-G4x` or `HUMAN-H2[2-9]` exists in `docs/tickets/`, `docs/build/readouts/` or the LEDGER (grep 2026-11-29T22:06Z). The notes' names become `Alias:` bullets (C-11). Each marker quotes its criterion and pre-registered thresholds verbatim from the ratified launch spec before the gated work begins (BM-TICKET-05); none is pre-answered; a pending gate is RETURN PASS; an agent never signs. Readouts use `docs/build/readouts/_TEMPLATE.md` (single mutable `Status:` line; signature appended with the operator's verbatim words and `verbatim_sha256`). Credentials are recorded `provided: yes/no` only.

#### 7.3.1 Gates

| gate (alias) | purpose | pre-registered content (quoted or cited from the notes; never pre-answered) | operator provides | unblocks |
|---|---|---|---|---|
| **GATE-G40** (Round-8 registration; bootstrap) | Review the decomposed Round 8 before any dispatch (GATE-G20 precedent) | the partition and chain order (Part 3); the Round-8 REQ-L coverage register (522 ids: 474 note candidates + 48 program; primary owners, aliases, verify legs; RV-19); the Phase-4 fresh-context split-review record with dispositions; the ADR register and the enumerated frozen-spec amendment lines (Part 5) with the approver of record (NQ-1); LIC-1 = Q-L15 verbatim ("Restore canonical", 2026-11-29T22:02Z) (C-17), with note 54 F16's apache.org digest `cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30` (RV-25); the dispatch posture for R8.1 (guard `--no-checker` route + stock validator 0 violations; the five baseline diagnostics of F1 listed); the budget statement (Part 6); the freeze terms (Q-L63) | verbatim approval or redirect; credentials: none | R8.1 only |
| **GATE-G41** (identity mock review, Q-L34) | REQ-XF-101 review of the refreshed identity, separate from publication | B3 REQ-LB-242 verbatim: "The refreshed identity SHALL pass the operator's REQ-XF-101 mock-review gate on the specimen page and review shots before publication"; the R8.18 review record: criteria A1–A12 on every shot and the HF rubric "every dimension ≥ HF baseline; = 2 on phone layout, typed absences, receipts, weight, accessibility" (REQ-LB-247); widths 390/768/1440 × light/dark × collapsed/expanded; the decided defaults it shows (Q-L33 disclosure collapsed; Q-L35 HF markers on home card 1 once pinned; Q-L39 numberless OG image; Q-L41 flip-share axis 0–50 % labelled a diagnostic) | verbatim approve or redirect; none | R8.19 onward (in the linear chain); R8.22 in the DAG |
| **GATE-G42** (dataset acts, Q-L16, Q-L8) | Rule REQ-XH-105 on the public `raw_receipts` (287) and `store_segment` (75) members from DS-0's role census, then confirm the card upload | Q-L16 verbatim: "Scan, then rule — read-only scan establishes contents; operator rules (deviation ADR vs removal) at the dataset-acts gate before any upload"; DS-0 record (`unregistered_hits: 0`, `oci.scanned = 42/42`, role census); the card file sha; act DS-1 (frozen command via `hf-upload.sh`, precondition reads incl. `hf version` = admitted 2.4.0, expected after-state "`cardData.license` non-null; tree diff R0→R1 = {`README.md` added}", rollback DS-1R); Q-L22 front matter and Q-L27 direct-to-`main` | the REQ-XH-105 ruling verbatim (deviation ADR or removal; under a removal, per-act confirmation of the conditional DS-3 act row — frozen deletion command, the pinned path list from DS-0's role census, precondition reads, expected after-state, rollback — executed by R8.22 before DS-0b; RV-08, per Q-L68); per-act confirmation for DS-1 (and DS-1R); `HF_WRITE_TOKEN` provided: yes/no | R8.22 |
| **GATE-G43** (LP1, batch 1) | Publish every launch input-set change in one decision | B4 REQ-LB-318 verbatim: "GATE-LP1 SHALL authorize exactly five records: phase-2, phase-3 (correction-only), phase-4, `external` and `spend`, each superseding its head where one exists. Phase-1 SHALL NOT be re-minted."; the readout contents of REQ-LB-343 (records table with each draft's path and file sha256, per-unit input diffs, overlay preview tree sha256 for both profiles, the checker transcript of REQ-LB-321, the dataset scan refs and card sha, the rulings relied on: Q-L19, Q-L20, Q-L21, Q-L24, Q-L32, Q-L43, the GATE-G42 ruling) | verbatim decision + `verbatim_sha256`; none | R8.23 |
| **GATE-G44** (external acts: release + repository, Q-L8) | One readout, one confirmation entry per act id (D2 F20; REQ-LD-150: "Blanket confirmations count only for the act ids they enumerate") | acts REL-1 (`release.yml` dispatch dry run with `--ref main` while `main` is at the merged-main SHA; the record asserts `headSha`; RV-25), REL-2 (annotated tag push), REL-4 (crates publish by the agent under `--confirm`, Q-L66), REL-3 (un-draft, Q-L51 "Draft release, then publish"); GH-1 homepage → the site, GH-2 description, GH-3 topics, GH-4 Discussions, GH-5 social preview (operator UI act; recorded read-back), GH-6 secret scanning + push protection (Q-L18 "Enable before launch"; not declinable, evidenced under L-8 — RV-10, per Q-L72), GH-6b alert triage (`used_in_tests`, E1 disposition ids, values never printed), GH-7 `deleteBranchOnMerge` (Q-L52: "Leave off until verified against the stacked chain-merge tooling" — recorded `not_run{pending_chain_tooling_verification}` with owner and trigger, routed by CAP8.2; RV-10), GH-8 labels incl. `claims`, `reproduce`, `launch-feedback`, `needs-triage` (Q-L61), GH-9 the 8–12 issue seeds, GH-10 the Discussions contact link, GH-11 Dependabot (optional); BR-M merged-branch batches (selection rule REQ-LD-153, TSV sha256 pinned at gate time) and BR-U per unmerged branch (six proposed deletes with backup bundle; `claude/experiments-spec` kept, Q-L53). Preconditions: HUMAN-H22 done; Pages deploy green. `Status: PASSED` when every act id is confirmed or declined | one verbatim confirmation per act id; GitHub auth and crates.io token `provided: yes/no` | R8.27 |
| **GATE-G45** (LAUNCH) | Authorize posting at the launch commit | the E2 F14 criterion verbatim, which the marker quotes in full: "GATE-LAUNCH passes when, at a single launch commit on `main`: (L-1) GATE-LP1 is PASSED, its records are merged, and an `hh-site-deploy-verify/1` record for the last site-changing commit reads `verified`; (L-2) the v0.2.0 release record exists, …; (L-16) the dataset card is uploaded with a licence key, or declined with its consequence recorded. Items L-1 to L-9, L-11, L-12 (for a row that blocks a stated claim) and L-15 are blocking. Items L-10, L-13, L-14 and L-16, the crates sub-item of L-2 and a non-critical shortfall in L-5 may be waived only by the operator's verbatim words …" — with GATE-LP1 read as GATE-G43 and GATE-LP2 as GATE-G47 (C-11); Q-L62 "critical cold-reader failures cannot be waived"; the cold-reader thresholds of REQ-LE-125 ("3 of 3 valid sessions; each 5/5 critical answers graded correct (partial = fail); ≥ 4/6 others correct; 0 must-not violations"); the human reader (Q-L49) recorded `human-completed` under L-5, never as the agent pass; the do-not-claim list verbatim; residual risks; the freeze terms of Q-L63 and REQ-LE-140 | signature with verbatim words; any waiver in verbatim words per item | HUMAN-H25 (posting window opens) |
| **GATE-G46** (GAP-DX1 spend, Q-L10) | Authorize the diagnostic window and its archive upload | REQ-XH-004 fields (model authorization, compute authorization separately, quote id, hard-cap formula); A3 F15 verbatim: "Operator authorizes, verbatim: model ≤ $14.00 (proxy root cap), compute ≤ $6.00 (quote ceiling, 12 h dead-man), reserve $5.00 not pre-authorized"; the committed `hh-gap-dx-prereg/1` hash (minted by R8.35 before any subject) and the quote record (planning cap ≈ $13.07 model + ≈ $5.42 compute; expected ≈ $9.4); the egress-epoch ADR (accepted); the probe plan; the stop rules (REQ-LA-223); the B-arm posture (Q-L10 "open-minus-answer-keys egress arm by ADR"); act DS-2 (C-19; role allow-list from GATE-G42); window start ≥ the end of the freeze | verbatim authorization or decline; credentials re-confirmed from HUMAN-H26 | the scoped insert that fleshes R8.36 |
| **GATE-G47** (LP2, batch 2) | Publish the diagnostic | B4 REQ-LB-323 verbatim: "GATE-LP2 SHALL authorize only the `external` and `spend` records (with `gap-analysis` v2, `spend-summary` v2 and the GAP-DX1 inputs). It SHALL NOT re-mint phases 2–4."; readout contents as GATE-G43; the results record's verbatim class (REQ-LA-227: negative, inconclusive and refused outcomes publish with their class) | verbatim decision; none | R8.38 |
| **GATE-G48** (Round-8 acceptance; GATE-ACCEPT role) | Accept the round | CAP8.1's verdicts over the REQ-L coverage matrix; CAP8.2's two sums, spend per kind (HUMAN-H28), the routing register (every unsatisfied id with owner and trigger; "a routed id is routed, never satisfied"), live reads (VD-2, release, settings), the launch outcome record, accepted deviations listed | verbatim acceptance or re-scope; none | DOC8.1 |

#### 7.3.2 HUMAN rows

| HUMAN row (alias) | owner | trigger / schedule | exit | withheld until done |
|---|---|---|---|---|
| **HUMAN-H22** (merge checkpoint 1) | operator | R8.26 landed (PR open) | the stack through R8.26 merged with merge commits (R8.7's PR must not be squashed, Q-L44); the merged `main` SHA and the green Pages run id recorded | release acts, GH-1, kit images, cold readers |
| **HUMAN-H23** (merge checkpoint 2; launch candidate) | operator | R8.31 landed | the stack merged; the launch-commit candidate SHA and the Pages run recorded | the acceptance run (public URLs) |
| **HUMAN-H24** (pre-launch operator acts) | operator | R8.32's readout drafted | (1) one human cold reader outside the project read the two URLs and answered questions 1–5, recorded `human-completed` (Q-L49); (2) the courtesy note sent privately ≥ 72 h before the planned posting time, or declined (Q-L65); (3) the optional TB-maintainers FYI sent or not (Q-L54; REQ-LE-109); (4) the operator writes the day-0 HN title/body and X thread from the fact sheet and the `x-thread.md` skeleton and runs `bash scripts/check-claims-trace.sh --surface <file>` on each (operator-run; agents never edit the text), and the trace record is committed by the operator or by R8.32's resumed readout as L-11 evidence (RV-01, per Q-L73). The human reader's record is anonymised with consent recorded yes/no and is informational under L-5 (RV-15, per Q-L70) | GATE-G45 items L-5 (human sub-item), L-11 and L-14 |
| **HUMAN-H25** (posts and first-week triage) | operator (sole responder, Q-L60) | GATE-G45 PASSED | the operator writes the HN and X posts from the fact sheet (Q-L67; the Show HN body states that coding agents built the code through gated, recorded tickets), each passing the claims trace within 24 h before posting (REQ-LE-123): texts changed after the HUMAN-H24 trace or older than 24 h at posting, and the day-2 texts (Q-L59), are re-traced before posting, and R8.33 commits the as-posted texts with their trace rows (RV-01, per Q-L73); before the first post, the operator merges a dating-only commit (write-up filename and dateline), on which L-4 is re-run for the write-up and L-9 CI runs, and which becomes the launch commit of record (RV-13, per Q-L69); HN and X on day 0, r/LocalLLaMA and an HF community post after day 2 (Q-L59), not before the courtesy note + 72 h; as-posted text, URL and UTC time supplied for `docs/launch/as-posted/`; daily triage entries days 0–7 (REQ-LE-144); the freeze observed to day 7 | the day-7 outcome record |
| **HUMAN-H26** (GAP-DX1 account readiness) | operator | R8.35 landed | `OLLAMA_API_KEY`, `gcloud_auth`, `HF_WRITE_TOKEN` each `provided: yes/no`; Ollama included-allowance and purchased balance read before the window (the last committed observation is "purchased 3.42963 USD remaining; included allowance 0", `2026-11-27-fp-p4c-settlement-confirm.json`, after A3 F13's "3.42965" (RV-25) — the model envelope needs a balance at or above $14 or a recorded consequence); GCP project and billing-alert state | GATE-G46 |
| **HUMAN-H27** (GAP-DX1 integrity review) | operator or the operator-named reviewer | the window sealed | flagged passes in both arms reviewed before the fold; the ruling verbatim with its form named (mass ruling vs per flag, A1 F3 lesson); zero flags recorded as trivially done | the results freeze (REQ-LB-308) |
| **HUMAN-H28** (GAP-DX1 reconciliation + merge checkpoint 3) | operator | ≥ 24 h after the window's teardown (H18/H21 pattern), and R8.38 landed | Ollama after-window balance read; GCP billed amount or `pending{clock}`; discrepancy class recorded (`settled_discrepant` allowed, never recomputed); the stack through R8.38 merged so Pages deploys LP2 | CAP8.2's spend sums; VD-2 |

If GATE-G46 records a decline, HUMAN-H27 and HUMAN-H28 take `unused{dx1_declined}`; any stack still unmerged at that point is merged at the operator's convenience before CAP8.2's live reads.

<a id="s7-4"></a>
### 7.4 ADR and amendment register (note 57 Part 5)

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
| AR-09 | conditional | REQ-XH-105 deviation for the public `raw_receipts`/`store_segment` members | R8.22 | written only if GATE-G42 rules "deviation"; a "removal" ruling produces no ADR but the confirmed conditional DS-3 act row of the GATE-G42 readout (RV-08, per Q-L68) | REQ-XH-105 (only under a deviation ruling) |

**Dated records that are not ADRs** (all append-only, owned by R8.2 unless stated): the consolidated correction note RC-1…RC-12 (B4 F16); the LEDGER `hf_` correction and the "w4x unaffected" correction (Q-L54, REQ-LE-001); the GATE-G39 GATE DECISIONS restatement (R8.1); the P4-C completion inherited-metadata note (Q-L42); the Pi exit-134 §6.8 note against the P2 packet (Q-L56); the P2 Δ-interval note against §6.11 (A1 F2c); the mini integrity-field note (A1 F3); the `build-cython-ext` re-admission trace (REQ-LA-211). The manifest also gains, at decomposition, the Round-8 banner, `### Round 8 scope`, the Round-8 ownership paragraph and the Round-8 decomposition decisions; the `req_id_pattern:` header line is not changed (mixed-namespace literal matching stays disabled, the Round 5/6 rule).

**Count:** eight ADRs plus one conditional; eleven frozen-spec requirement amendment lines (AR-06 4, AR-07 6, AR-08 1; XF-009/132 counted once as an interpretation line) plus REQ-XH-105 conditionally — note 57 Part 5's "nine" is an arithmetic slip, corrected here (RV-19); twenty relocation pointer lines.

The per-line amendment register (frozen target, change, approver, ADR, owning unit) is [Appendix F](#appendix-f).


<a id="s7-5"></a>
### 7.5 Budget envelope (note 57 Part 6)

| scope | ceiling | basis | authorized by | reconciled by |
|---|---|---|---|---|
| GAP-DX1 model (Ollama via `hh-model-proxy`) | **$14.00** = the proxy root cap | A3 F13: p̂ = 1.2 × max(1.5 × mean, P90) over W4 mini slots = 155,615 µ$ × 84 = $13.07 planning cap; expected ≈ $5.77 | GATE-G46, verbatim | HUMAN-H28 (provider-side vs HH-metered; `settled_discrepant` allowed) |
| GAP-DX1 compute (GCE e2-standard-8) | **$6.00** | `pricing.json` × ≈ 9.2 h; ceiling ×1.5 = $5.42; 12 h dead-man bounds instance time at ≈ $4.49 | GATE-G46, verbatim, separately (REQ-XH-004) | HUMAN-H28 (billed or `pending{clock}`) |
| GAP-DX1 reserve | **$5.00, not pre-authorized** | infrastructure overrun or completion only | a new operator authorization (a scoped gate), never outcome-driven | HUMAN-H28 |
| **GAP-DX1 total** | **≤ $25.00** unless the operator re-authorizes (brief §6) | expected ≈ $9.4 | — | CAP8.2 sums |
| Everything else in Round 8 | **$0** | cold readers are build-harness subagents (Q-L49), no paid API; clone timing on the local machine and a local container (no Codespaces); `release.yml` dispatch on a public repository; HF Hub and GitHub reads anonymous or operator-credentialed but free; crates.io publish free | no spend gate exists for them; any need for spend stops the ticket (`blockedOn`) | CAP8.2 records "$0, basis: no billed act" per row |

Account note: the last committed Ollama observation shows $3.43 purchased and no included allowance (A3 F13); HUMAN-H26 reads the current balance, and topping it up is the operator's prepayment, not Round-8 spend. No Round-8 row authorizes spend; only GATE-G46 does.


<a id="s7-6"></a>
### 7.6 Cross-cutting invariants and out of scope (note 57 Part 7)

#### 7.6.1 Round-8 invariants (every ticket's gap analysis re-checks these; CAP8.1 re-checks all)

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
| RI-15 | **`mergePolicy: OPERATOR`**: no agent merges; merges happen at HUMAN-H22/H23/H28 (per NQ-2) or at the operator's discretion; R8.7's PR is never squashed. | AGENTS.md; Q-L44 |
| RI-16 | **Deferrals-first** every run; zero open rows at baseline; a ticket that cannot verify a leg opens a DEFERRALS row with its compensating control instead of claiming it. | AGENTS.md gotcha 1 |

#### 7.6.2 Out of scope for Round 8 (no row builds these)

The canonical N1–N13 continue. In addition: a serving-route (provider) arm and the HH-native-with-network extension (Q-L58); any HF reference re-pin before launch (Q-L26; a later re-pin is an external-only gate); new harnesses or a Terminus-2 block; a Δ interval for P2 by new computation; an optimism-band companion record (Q-L37) or a P2 interval-level companion record (Q-L25); a bar-form spend waterfall (Q-L36); a self-hosted font (Q-L38); waking the transcript viewer by declaring `dataset_origins` (Q-L21); raw HF CSV rows in the repository or a licence ask (Q-L29); apparatus binaries in release archives (Q-L14); code signing; an ADR-0363 annotation row type for `PHASE_SPEND.jsonl` (Q-L23); moving `docs/research/` or `docs/design/` (REQ-LC-118); real `/phase-2/fp/trial/` pages (no committed receipt index); a performance score as a launch threshold (E2 F11); Codespaces or paid CI environments; agent-written posts, replies or scheduling (Q-L67, REQ-LE-102); per-arm Pi/Claude Code cost attribution from retained proxy logs (A1 OQ-5); `deleteBranchOnMerge` (Q-L52); deleting `claude/experiments-spec` (Q-L53).


<a id="s7-7"></a>
### 7.7 Round-8 operating rules (note 57 Part 10.3; proposed text for the manifest's `### Round 8 scope`)

> Round 8 is the launch-readiness round under the ratified launch spec (`REQ-L[A-H]-[0-9]+`, a third supplement; no mixed matcher). The canonical CC1–CC10 and the Round-6 invariants XO-01–XO-06 continue wherever their machinery is touched; the Round-8 invariants RI-01–RI-16 bind every row. Dispatch: GATE-G40 authorizes R8.1 only, dispatched with the retained guard's route computed in `--no-checker` mode plus the stock validator at 0 violations (the GATE-G8/GATE-G20 precedent; the baseline red diagnostics are listed in the GATE-G40 readout); from R8.2 on, `check-supplement-guard.sh` → `PASS` with `DISPATCH — <id>` before and after each dispatch boundary. Gate and HUMAN aliases (LP1, LP2, DX1, LAUNCH, merge checkpoints) never appear as ids. Only GATE-G46 authorizes spend (GAP-DX1 ≤ $25: model ≤ $14.00, compute ≤ $6.00, reserve $5.00 not pre-authorized); every other row is $0. Input-set changes land only in R8.23 and R8.38 after their gates. External acts run only from frozen act rows with per-act confirmations (Q-L8). The GAP-DX1 window body is a skeleton fleshed by a scoped `decompose-spec` insert after GATE-G46. From the GATE-G45 signature to day 7 (Q-L63: seven days, correction-only publication allowed): no publication gate except correction-only, no README findings change except corrections, no experiment window (REQ-LE-140), no HF re-pin (Q-L26). Merges remain `mergePolicy: OPERATOR` at HUMAN-H22, HUMAN-H23 and HUMAN-H28 or at the operator's discretion; R8.7's PR is merged with a merge commit.

<a id="s7-8"></a>
### 7.8 Guard posture (note 57 Part 10.4)

The guard is red today for reasons independent of the launch work (F1). Three diagnostics vanish once Round 8 is registered (`round: 8` makes R7.10 an inactive row; `nextTicket` becomes GATE-G40; `chainTip` names a real ref); two need dated baseline amendments; the HOLD needs the GATE-G39 decision restatement. R8.1 makes all five green and adds the Round-8 legs; until then the documented alternative posture applies to R8.1 alone. The external build-memory validator (`check-build-memory.sh`) runs at every boundary as before; `stock_violations` is 0 at baseline.

<a id="s7-9"></a>
### 7.9 The decomposition invocation (note 57 Part 10.2)

`decompose-spec mode=extend spec=docs/launch-spec.md req_id_pattern='REQ-L[A-H]-[0-9]+' round=8 append_after=344 tail=minimal dispatch_target='<fresh top-level Opus-class session, 1M context, headless>'`, with the Phase-4 fresh-context split review (Q-L6) recorded in `docs/build/planning/<D>_round8-decomposition.md` and the coverage register `docs/build/planning/<D>_round8-coverage.{md,json}`.

**Tail = minimal**, for three reasons. (1) Precedent: the operator chose the minimal tail for Rounds 6 and 7, and the retained guard already parses a banner's `tail=minimal`. (2) Round 8 carries its own composed verification: R8.32's acceptance run (battery, claims trace, cold readers, deploy verification) is a stronger whole-build check than `CAP.2`, and its record feeds GATE-G45. (3) The full tail's `REC.1`/`REC.3` roles (backlog/readiness, integration plan) are covered by the three merge checkpoints, the release record and CAP8.2's live reads and routing register; a full tail would add five rows of overlap. CAP8.2 takes the CAP.3 + live-read role (the CAP6.2 precedent). LEDGER registration sets `round: 8`, `nextTicket: GATE-G40`, a resolvable `chainTip`/`buildBranchBase`, and `dispatchTarget`/`harness` for the Q-L7 target.

<a id="s7-10"></a>
### 7.10 Program requirements (H1)

The 48 program requirements of note 57 are adopted as written (note 57 already applies Q-L1…Q-L67). Owner units for REQ-LH ids are O1 assignments (§0.3); O2 re-owned the round-wide invariants REQ-LH-008, 009, 025 and 033 to CAP8.1 and REQ-LH-014 to CAP8.2, each acceptance naming its enforcing guard leg or row (RV-18).

| ID | Requirement (normative) | Acceptance · hook · layer | Owner unit |
|---|---|---|---|
| REQ-LH-001 | Round 8 SHALL be appended after manifest row 344 under `### Round 8 — <date> · launch readiness (decompose-spec mode=extend; tail=minimal)`, with ticket ids `R8.<n>`, tail ids `CAP8.<n>`/`DOC8.1`, markers `GATE-G40`… and `HUMAN-H22`… *Basis:* F2 · *OL:* OL-07 · *Source:* note 57 l.577 | `AC-7.10-1` · det · E — Stock validator 0 violations; guard chain-id legs green | GATE-G40 |
| REQ-LH-002 | The first Round-8 row SHALL be GATE-G40, which authorizes R8.1 only; R8.1 SHALL dispatch with the guard's route in `--no-checker` mode plus the stock validator at 0 violations, the baseline diagnostics listed in the readout; from R8.2 on every dispatch boundary SHALL show `PASS` with `DISPATCH — <id>` before and after. (Adopts REQ-LC-028.) *Basis:* F1 · *OL:* OL-07 · *Source:* note 57 l.578 · *Aliases:* REQ-LC-028 (merged-with) | `AC-7.10-2` · det+agt · E — Readout and run records carry the guard output verbatim | GATE-G40 |
| REQ-LH-003 | R8.1 SHALL extend `hh-supplement-guard/1` to 1.2.0 with the launch spec and the Round-8 coverage register as a third frozen source and with Round-8 marker, skeleton, window, spend-gate and act-readout legs, keeping every Round-5/6 count byte-for-byte. *Basis:* F1 · *OL:* OL-07, OL-24 · *Source:* note 57 l.579 | `AC-7.10-3` · det · E — Guard self-tests; Round-5/6 counts unchanged | R8.1 |
| REQ-LH-004 | R8.1 SHALL restate the GATE-G39 decision as a dated append-only GATE DECISIONS row transcribed from its readout signature, and SHALL record dated baseline amendments for the two unexplained stock warnings; no existing row is edited. *Basis:* F1 · *OL:* OL-24 · *Source:* note 57 l.580 | `AC-7.10-4` · det · E — Guard route no longer HOLD on GATE-G39; `check-history.sh` additions only | R8.1 |
| REQ-LH-005 | Both guard fixture batteries (supplement guard, dispatch driver) SHALL be green before R8.2 dispatches. *Basis:* C2 F9 · *OL:* OL-07 · *Source:* note 57 l.581 | `AC-7.10-5` · det · E — Both `run-fixtures.sh` transcripts green | R8.1 |
| REQ-LH-006 | A HUMAN act readout SHALL count as landed only at `DONE` or `DECLINED` (never `PARTIAL`), and an executed act SHALL cite a prior per-act confirmation entry with `verbatim_sha256`; the guard SHALL check both. *Basis:* F10; REQ-LD-150 · *OL:* OL-19, OL-24 · *Source:* note 57 l.582 | `AC-7.10-6` · det · E — Guard mutation: `PARTIAL` readout does not land; execution entry without confirmation fails | R8.1 |
| REQ-LH-007 | Merges to `main` SHALL be operator acts at HUMAN-H22 (after R8.26), HUMAN-H23 (after R8.31) and HUMAN-H28 (after R8.38), or at the operator's discretion; no ticket SHALL depend on a public URL or a merged-main SHA except through one of them. (per NQ-2) *Basis:* F6 · *OL:* OL-18, OL-22 · *Source:* note 57 l.583 | `AC-7.10-7` · det+agt · E — Contracts' `Depends on` lines; readouts record merged SHAs | GATE-G40 |
| REQ-LH-008 | `scripts/site/config/inputs.json` SHALL change only in R8.23 and R8.38 (and in a correction-only gate's landing during the freeze). *Basis:* B4 F1 · *OL:* OL-24 · *Source:* note 57 l.584 | `AC-7.10-8` · det · E — guard inputs leg from R8.1 on; CAP8.1's `git log` over Round 8 shows no other commit touching the file (per RV-18) | CAP8.1 |
| REQ-LH-009 | Producer records (external reference, gap extract/analysis, spend rollup, dataset scans, corrections note) SHALL land as build records before their batch and SHALL NOT be site inputs until the landing commit. *Basis:* B4 F1, F15 · *OL:* OL-24 · *Source:* note 57 l.585 | `AC-7.10-9` · det · E — inputs leg from R8.8 on; record paths under `docs/build/reports/`; CAP8.1 re-checks every producer record (per RV-18) | CAP8.1 |
| REQ-LH-010 | Record-defect corrections (R8.2) SHALL land before any site or docs ticket that states an affected value. *Basis:* A1 F18; B4 F16; E1 F2 · *OL:* OL-24 · *Source:* note 57 l.586 | `AC-7.10-10` · det · E — Manifest order; R8.2 precedes R8.8 | GATE-G40 |
| REQ-LH-011 | Every rendering change and GATE-G41 SHALL precede the LP1 drafts; DS-1 and DS-0b SHALL precede them. *Basis:* B4 F15 · *OL:* OL-05 · *Source:* note 57 l.587 | `AC-7.10-11` · det · E — Manifest order; drafts pin R1 | GATE-G40 |
| REQ-LH-012 | A row whose gate cell carries `unused{<reason>}` SHALL count as dispositioned in dependency checks; GAP-DX1 rows SHALL take `unused{dx1_declined}` if GATE-G46 records a decline. *Basis:* F9, F10 · *OL:* OL-11 · *Source:* note 57 l.588 | `AC-7.10-12` · det · E — Guard mutation with an `unused` dependency | R8.1 |
| REQ-LH-013 | GATE-G46 SHALL be presented only after R8.35 has committed the GAP-DX1 pre-registration and quote, and the window SHALL NOT start before the end of the launch freeze. *Basis:* Q-L10, Q-L63; A3 F12 · *OL:* OL-11 · *Source:* note 57 l.589 | `AC-7.10-13` · det · E — Hash-before-subjects check; window start ≥ day 7 in the fleshed body | GATE-G46 |
| REQ-LH-014 | The Round-8 spend ceiling SHALL be $0 for every row except GAP-DX1 (model ≤ $14.00, compute ≤ $6.00, reserve $5.00 not pre-authorized; ≤ $25 unless re-authorized), authorized only by GATE-G46's verbatim record. *Basis:* Part 6; A3 F13 · *OL:* OL-11, OL-24 · *Source:* note 57 l.590 | `AC-7.10-14` · det · E — guard spend-gate legs from R8.1 on; CAP8.2 spend table (per RV-18) | CAP8.2 |
| REQ-LH-015 | HUMAN-H28 SHALL record the DX1 billing reads ≥ 24 h after teardown, and CAP8.2's sums SHALL cite it or `pending{clock}`. *Basis:* H18/H21 precedent · *OL:* OL-24 · *Source:* note 57 l.591 | `AC-7.10-15` · det · P — CAP8.2 record | HUMAN-H28 |
| REQ-LH-016 | GATE-G45 SHALL carry E2 F14's criterion verbatim with GATE-LP1/LP2 read as GATE-G43/G47; posting SHALL begin only after its `Status: PASSED`. (Refines REQ-LE-134.) *Basis:* E2 F14; C-11 · *OL:* OL-22 · *Source:* note 57 l.592 | `AC-7.10-16` · agt · D — Readout review | GATE-G45 |
| REQ-LH-017 | The launch freeze (Q-L63) SHALL run from the GATE-G45 signature to day 7; R8.33's record SHALL list every merge in that window and its class (correction-only or none). *Basis:* Q-L63; REQ-LE-140 · *OL:* OL-24 · *Source:* note 57 l.593 | `AC-7.10-17` · det · E — Day-7 record | R8.33 |
| REQ-LH-018 | GATE-G48 SHALL be the Round-8 acceptance role, distinct from GATE-G45, and SHALL follow the GAP-DX1 block or its decline. *Basis:* C-14 · *OL:* OL-07 · *Source:* note 57 l.594 | `AC-7.10-18` · det · E — Tail-roles leg; manifest order | GATE-G48 |
| REQ-LH-019 | Launch-acceptance records SHALL live under `docs/build/reports/launch/`; site-review and deploy-verify records keep `docs/build/reports/site-review/` and `docs/build/reports/site/`. *Basis:* C-04 · *OL:* OL-22 · *Source:* note 57 l.595 | `AC-7.10-19` · det · E — Path review | R8.32 |
| REQ-LH-020 | The launch kit SHALL live under `docs/launch/`; the frozen launch-program records SHALL move to `docs/program/launch/` in R8.30; `docs/README.md` and `docs/program/README.md` SHALL each disambiguate the two. *Basis:* C-03 · *OL:* OL-15, OL-21 · *Source:* note 57 l.596 | `AC-7.10-20` · det+agt · E — Mode-map review; relocation checker | R8.30 |
| REQ-LH-021 | The external-reference page SHALL be `/external/` (unit `external`), labelled "External reference" in navigation and headings. *Basis:* C-01; Q-L20 · *OL:* OL-11 · *Source:* note 57 l.597 | `AC-7.10-21` · det · E — `URL_MAP` test; links leg | R8.9 |
| REQ-LH-022 | `scripts/glossary.json` SHALL be the single glossary source for the site and `docs/glossary.md`. *Basis:* C-05 · *OL:* OL-12, OL-16 · *Source:* note 57 l.598 | `AC-7.10-22` · det · E — `build.py --check` | R8.11 |
| REQ-LH-023 | `docs/README.md` SHALL keep an H3 literally titled "How documentation changes" under an H2 "For maintainers". *Basis:* C-02 · *OL:* OL-15 · *Source:* note 57 l.599 | `AC-7.10-23` · det · E — build leg: the H3 under the H2 is present in `docs/README.md` after the restructure; **verify leg R8.19** · det · E — the anchor leg (REQ-LC-243) pins it; a mutated heading fails | R8.7 |
| REQ-LH-024 | A dated note against a frozen spec requirement SHALL be recorded as its ADR plus one `## Spec amendments applied` line per requirement and the launch spec's amendment register, never inside the frozen file's bytes; its approver SHALL be named per NQ-1. *Basis:* F3 · *OL:* OL-24 · *Source:* note 57 l.600 · *Aliases:* REQ-LB-127 (adopted) | `AC-7.10-24` · det · E — Guard frozen-source legs green; manifest lines present | GATE-G40 |
| REQ-LH-025 | ADR numbers SHALL be allocated at landing in chain order from ADR-0456 after reading `docs/adr/`; each ADR SHALL follow the template with a revisit trigger and regenerate the index and triggers with their generators. *Basis:* F7 · *OL:* OL-24 · *Source:* note 57 l.601 | `AC-7.10-25` · det · E — each ADR-landing ticket: `adr-index.sh` output equals the index; `gen-revisit-triggers.sh --check`; CAP8.1 re-checks the allocation order (per RV-18) | CAP8.1 |
| REQ-LH-026 | A Round-8 coverage register (`.md` + `.json`) SHALL bind every adopted `REQ-L*` id to exactly one primary row, recording `merged-with` aliases (Part 8.3) and literal predicates, and SHALL carry Appendix A's verify legs as a `verify_at` column; CAP8.1 SHALL check that every verify leg passed in its named row or is routed (REQ-LH-037). (per RV-02) *Basis:* F4 · *OL:* OL-07, OL-23 · *Source:* note 57 l.602 | `AC-7.10-26` · det · E — Guard register legs; counts 522 candidates; `verify_at` column present (per RV-02) | R8.1 |
| REQ-LH-027 | Ordering requirements (REQ-LC-120, REQ-LC-253, REQ-LD-170, REQ-LE-138, REQ-LE-148, this note's) SHALL be discharged by the registered manifest order, reviewed at GATE-G40 and enforced by the guard's dependency legs. *Basis:* Part 8.2 · *OL:* OL-07 · *Source:* note 57 l.603 | `AC-7.10-27` · det+agt · E — GATE-G40 readout; guard dependency legs | GATE-G40 |
| REQ-LH-028 | Every Round-8 ticket SHALL re-check RI-01…RI-16 in its gap analysis, and CAP8.1 SHALL re-check them all. *Basis:* Part 7.1 · *OL:* OL-24 · *Source:* note 57 l.604 | `AC-7.10-28` · det · E — Run ledgers; CAP8.1 record | CAP8.1 |
| REQ-LH-029 | Only commits touching public surfaces (README, `CHANGELOG.md`, licence files, the reader set, `docs/results/`, `docs/launch/`, `scripts/site/`, `docs/results/site-data/`) SHALL re-open GATE-G45 items; build-memory records SHALL NOT, except packets and publication inputs referenced by `scripts/claims/register.json`; a change under `scripts/claims/`, to `scripts/claims-lexicon.json` or to `scripts/site/config/sentences.json` SHALL re-open L-4 and L-11 (REQ-LE-123). (Refines REQ-LE-136.) (per RV-14) *Basis:* C-20 · *OL:* OL-22 · *Source:* note 57 l.605 | `AC-7.10-29` · agt · D — Readout compares surface commits with the launch commit | R8.32 |
| REQ-LH-030 | The detector-flagged references inside frozen notes SHALL be classified once by a dated coordinator record before O3; R8.31 SHALL report them as classified and SHALL fail on any hit outside (a) Appendix H's classified set, (b) the R8.6 relocation ADR's per-file census of the 424 accepted broken links inside moved frozen files (Q-L12) and (c) R8.30's census of the launch set; (b) and (c) SHALL be committed as machine-readable lists the detector run is compared against. (per C-06; Q-L12; RV-12) *Basis:* F8 · *OL:* OL-01, OL-24 · *Source:* note 57 l.606 | `AC-7.10-30` · det · E — Detector JSON vs the classification table | R8.31 |
| REQ-LH-031 | Post-launch reader-path fixes and wrong-claim corrections SHALL enter as scoped `decompose-spec mode=extend` inserts after HUMAN-H25 with a fresh-context review; a correction-only publication during the freeze SHALL have its own gate. *Basis:* E2 F20; REQ-LE-146 · *OL:* OL-06, OL-24 · *Source:* note 57 l.607 | `AC-7.10-31` · agt · D — Plan-extensions lines; insert reviews | R8.33 |
| REQ-LH-032 | Each Round-8 ticket SHALL declare a size budget (S ≤ 600, M ≤ 1,500, L ≤ 3,000 changed source/test lines excluding generated files, goldens, fixtures and records); a measured overflow SHALL stop at its next boundary for a scoped split. *Basis:* F5; Q-L7 · *OL:* OL-07 · *Source:* note 57 l.608 | `AC-7.10-32` · det · E — Contract header; run records | GATE-G40 |
| REQ-LH-033 | Every Q-L8 act SHALL execute from a frozen act row with its per-act confirmation; the executed command SHALL equal the frozen one; credentials SHALL appear as `provided: yes/no`. *Basis:* Q-L8; REQ-LD-150 · *OL:* OL-19, OL-24 · *Source:* note 57 l.609 | `AC-7.10-33` · det · P — act readouts of R8.22, R8.27 and R8.36: executed command equals the frozen one, confirmation precedes execution (REQ-LH-006 guard leg); CAP8.1 re-checks all (per RV-18) | CAP8.1 |
| REQ-LH-034 | Token gate matching (REQ-LB-313) SHALL land (R8.9) before any `GATE-G4x` id enters `PHASE_GATES` or a `gate_row`. *Basis:* F2 · *OL:* OL-24 · *Source:* note 57 l.610 | `AC-7.10-34` · det · E — `check-publication.sh` mutation `GATE-G4` vs `GATE-G40` | R8.9 |
| REQ-LH-035 | No dataset upload SHALL precede GATE-G42's REQ-XH-105 ruling; DS-2 SHALL run only under GATE-G46's act row and the ruling's role allow-list. *Basis:* Q-L16; C-19 · *OL:* OL-20 · *Source:* note 57 l.611 | `AC-7.10-35` · det+agt · E — Declaration lint; readouts | GATE-G42 |
| REQ-LH-036 | The Round-8 tail SHALL be minimal and contiguous at the end: CAP8.1, CAP8.2 (closure, live reads incl. VD-2, routing register), GATE-G48 (`…__accept.md`), DOC8.1. *Basis:* §10.2 · *OL:* OL-07 · *Source:* note 57 l.612 | `AC-7.10-36` · det · E — Guard tail-roles leg | GATE-G40 |
| REQ-LH-037 | CAP8.2 SHALL route every unsatisfied REQ-L id (including declined-DX1 ids) with owner and trigger; a routed id SHALL NOT be reported as satisfied. *Basis:* Round-6/7 precedent · *OL:* OL-07, OL-24 · *Source:* note 57 l.613 | `AC-7.10-37` · det · E — Routing register record | CAP8.2 |
| REQ-LH-038 | From R8.6 on, the guard SHALL read every launch input through `Guard.path()`; R8.30's move SHALL leave guard output, route and `input_digests` identical. *Basis:* C2 F7; REQ-LC-119 · *OL:* OL-15 · *Source:* note 57 l.614 | `AC-7.10-38` · det · E — Guard output diff empty | R8.30 |
| REQ-LH-039 | Ticket contracts SHALL cite `docs/launch-spec.md` §-anchors; after R8.30 the redirect stub SHALL forward every launch-spec anchor. *Basis:* C2 F3 · *OL:* OL-15 · *Source:* note 57 l.615 | `AC-7.10-39` · det · E — Stub `--check`; anchor probe | R8.30 |
| REQ-LH-040 | GATE-G44 SHALL be the single confirmation gate for the release and repository acts, with one entry per act id, and SHALL reach `PASSED` only when every act id is confirmed or declined. *Basis:* D2 F20; Part 4 · *OL:* OL-18, OL-19 · *Source:* note 57 l.616 | `AC-7.10-40` · det+agt · E — Readout structure check | GATE-G44 |
| REQ-LH-041 | The licence-text commit (R8.5) SHALL cite LIC-1 as Q-L15's verbatim re-recorded in GATE-G40's readout; no separate HUMAN row SHALL be created. *Basis:* C-17 · *OL:* OL-19, OL-20 · *Source:* note 57 l.617 | `AC-7.10-41` · det · E — Commit cites the readout | R8.5 |
| REQ-LH-042 | R8.27 SHALL execute release acts in the order VD-1 → REL-1 → REL-2 → asset verification → REL-4 → REL-3, stopping (`blockedOn`) on any failure, with the tag never moved after a crate publishes. *Basis:* D2 F12, F13 · *OL:* OL-18 · *Source:* note 57 l.618 | `AC-7.10-42` · det · P — Release record | R8.27 |
| REQ-LH-043 | The GAP-DX1 window SHALL remain a skeleton with no Run line until a scoped insert fleshes it under GATE-G46 PASSED with the envelope verbatim. *Basis:* R6.45x / R7.5 precedent · *OL:* OL-11 · *Source:* note 57 l.619 | `AC-7.10-43` · det · E — Guard skeleton leg | R8.36 |
| REQ-LH-044 | The claims tokenizer SHALL live in `scripts/claims/` (R8.12) and SHALL be imported by `check-reader-docs.sh`'s `numbers` leg. *Basis:* C-21 · *OL:* OL-22, OL-23 · *Source:* note 57 l.620 | `AC-7.10-44` · det · E — Import check | R8.12 |
| REQ-LH-045 | The cold-reader run SHALL use build-harness subagents with no paid API, and the human reader SHALL be recorded `human-completed` under L-5, never as the agent pass. *Basis:* Q-L49 · *OL:* OL-22 · *Source:* note 57 l.621 | `AC-7.10-45` · det · E — Records name harness and model | R8.32 |
| REQ-LH-046 | The LEDGER registration SHALL set `round: 8`, `nextTicket: GATE-G40`, a resolvable `chainTip`/`buildBranchBase`, and `dispatchTarget`/`harness` for the Q-L7 target, through shell writes with diff verification. *Basis:* F1; Q-L7 · *OL:* OL-07 · *Source:* note 57 l.622 | `AC-7.10-46` · det · E — Stock validator; guard state legs | GATE-G40 |
| REQ-LH-047 | R8.7's PR SHALL be merged with a merge commit (no squash), its PR body SHALL state it, and any stack merge that contains R8.7 SHALL preserve its pure-rename first commit. *Basis:* Q-L44; C2 F6 · *OL:* OL-15, OL-20 · *Source:* note 57 l.623 | `AC-7.10-47` · det · E — PR body; `git log --merges` | HUMAN-H22 |
| REQ-LH-048 | No Round-8 row SHALL build an out-of-scope item of Part 7.2; a proposal to do so SHALL be a new operator decision recorded before decomposition of the row. *Basis:* Part 7.2 · *OL:* OL-24 · *Source:* note 57 l.624 | `AC-7.10-48` · det · E — CAP8.1 scope check | CAP8.1 |

<a id="appendix-a"></a>
## Appendix A — Requirement inventory

Every candidate of the fifteen notes is listed once (522 ids; no synthesis-allocated id at v0.2). For a merged-with alias the target carries the requirement; the alias keeps its own body row and hook, and both literal texts stay in force (§0.3). Owner units are note 57 Part 8.2's primaries; "(O1)" marks the REQ-LH owners assigned in this synthesis, and "(O1; O2 RV-18)" the five re-owned at O2. The Round-8 coverage register (REQ-LH-026) is built from this table.

| family | ids | adopted | merged-with |
|---|---|---|---|
| LA | 64 | 51 | 13 |
| LB | 158 | 150 | 8 |
| LC | 111 | 85 | 26 |
| LD | 75 | 49 | 26 |
| LE | 66 | 63 | 3 |
| LH | 48 | 48 | 0 |
| **total** | **522** | **446** | **76** |

137 rows carry a restatement marker (`per Q-Lnn` / `per C-nn` / `per RV-nn` in the body; recounted by script at v0.2, RV-19), 41 of them an O2 `per RV-nn` marker; two partial superseded-by dispositions exist (REQ-LA-017's goldens; REQ-LD-011's interim numerals). Merged-with → adopted at O2: REQ-LD-011, REQ-LE-129 (RV-11). The last column lists each row's verify legs (§0.5; REQ-LH-026 `verify_at`).

| ID | § | disposition | owner unit | AC hook | kind · layer (build leg) | verify leg (row · kind · layer) |
|---|---|---|---|---|---|---|
| REQ-LA-001 | §2.1 | adopted | R8.12 | `AC-2.1-1` | det · E | — |
| REQ-LA-002 | §2.1 | merged-with(REQ-LB-303) | R8.17 | `AC-2.1-2` | det · E | — |
| REQ-LA-003 | §2.1 | merged-with(REQ-LB-105) | R8.14 | `AC-2.1-3` | det · E | — |
| REQ-LA-004 | §2.1 | adopted (alias of REQ-LB-137) | R8.10 | `AC-2.1-4` | det · E | — |
| REQ-LA-005 | §2.1 | merged-with(REQ-LB-106) | R8.14 | `AC-2.1-5` | det · E | — |
| REQ-LA-006 | §2.1 | merged-with(REQ-LB-007) | R8.8 | `AC-2.1-6` | det · E | — |
| REQ-LA-007 | §2.1 | adopted | R8.10 | `AC-2.1-7` | det · E | — |
| REQ-LA-008 | §2.1 | adopted | R8.10 | `AC-2.1-8` | det · E | — |
| REQ-LA-009 | §2.1 | adopted | R8.10 | `AC-2.1-9` | det · E | — |
| REQ-LA-010 | §2.1 | merged-with(REQ-LB-310) | R8.2 | `AC-2.1-10` | det · E | — |
| REQ-LA-011 | §2.1 | merged-with(REQ-LB-314) | R8.2 | `AC-2.1-11` | det · E | — |
| REQ-LA-012 | §2.1 | merged-with(REQ-LB-131) | R8.10 | `AC-2.1-12` | det · E | — |
| REQ-LA-013 | §2.1 | merged-with(REQ-LB-134) | R8.12 | `AC-2.1-13` | det · E | — |
| REQ-LA-014 | §2.1 | adopted | R8.10 | `AC-2.1-14` | det · E | — |
| REQ-LA-015 | §2.1 | adopted | R8.10 | `AC-2.1-15` | det · E | — |
| REQ-LA-016 | §2.1 | adopted | R8.11 | `AC-2.1-16` | det · E | — |
| REQ-LA-017 | §2.1 | adopted (alias of REQ-LB-104); goldens superseded-by(REQ-LB-104) (C-08, Q-L9) | R8.10 | `AC-2.1-17` | det+agt · E | — |
| REQ-LA-018 | §2.1 | merged-with(REQ-LE-116) | R8.12 | `AC-2.1-18` | det · E | — |
| REQ-LA-101 | §2.2 | adopted | R8.16 | `AC-2.2-1` | det · E | — |
| REQ-LA-102 | §2.2 | adopted | R8.16 | `AC-2.2-2` | det · E | — |
| REQ-LA-103 | §2.2 | adopted | R8.16 | `AC-2.2-3` | det+agt · E | — |
| REQ-LA-104 | §2.2 | adopted | R8.16 | `AC-2.2-4` | det · E | — |
| REQ-LA-105 | §2.2 | adopted | R8.16 | `AC-2.2-5` | det · E | — |
| REQ-LA-106 | §2.2 | adopted (alias of REQ-LB-223) | R8.16 | `AC-2.2-6` | det · E | — |
| REQ-LA-107 | §2.2 | adopted | R8.16 | `AC-2.2-7` | det · E | — |
| REQ-LA-108 | §2.2 | adopted | R8.16 | `AC-2.2-8` | det · E | — |
| REQ-LA-109 | §2.2 | adopted | R8.16 | `AC-2.2-9` | det · E | — |
| REQ-LA-110 | §2.2 | adopted (alias of REQ-LB-131) | R8.17 | `AC-2.2-10` | det · E | — |
| REQ-LA-111 | §2.2 | adopted | R8.16 | `AC-2.2-11` | det · E | — |
| REQ-LA-112 | §2.2 | adopted | R8.17 | `AC-2.2-12` | det · E | — |
| REQ-LA-113 | §2.2 | adopted | R8.10 | `AC-2.2-13` | det · E | — |
| REQ-LA-114 | §2.2 | merged-with(REQ-LE-013) | R8.16 | `AC-2.2-14` | det+agt · E | — |
| REQ-LA-115 | §2.2 | merged-with(REQ-LB-325) | R8.16 | `AC-2.2-15` | det · E | — |
| REQ-LA-116 | §2.2 | adopted | R8.16 | `AC-2.2-16` | det+agt · E | — |
| REQ-LA-201 | §2.3 | adopted | R8.16 | `AC-2.3-1` | det · E | — |
| REQ-LA-202 | §2.3 | adopted | R8.16 | `AC-2.3-2` | det · E | — |
| REQ-LA-203 | §2.3 | adopted | R8.16 | `AC-2.3-3` | det · E | — |
| REQ-LA-204 | §2.3 | adopted | R8.16 | `AC-2.3-4` | det · E | — |
| REQ-LA-205 | §2.3 | adopted | R8.16 | `AC-2.3-5` | det · E | — |
| REQ-LA-206 | §2.3 | adopted | R8.16 | `AC-2.3-6` | det · E | — |
| REQ-LA-207 | §2.3 | merged-with(REQ-LB-339) | R8.16 | `AC-2.3-7` | det · E | — |
| REQ-LA-208 | §2.3 | adopted | R8.16 | `AC-2.3-8` | det · E | — |
| REQ-LA-209 | §2.3 | adopted | R8.16 | `AC-2.3-9` | det · E | — |
| REQ-LA-210 | §2.3 | adopted | R8.16 | `AC-2.3-10` | det · E | — |
| REQ-LA-211 | §2.3 | adopted | R8.16 | `AC-2.3-11` | det · E | — |
| REQ-LA-212 | §2.3 | adopted | R8.16 | `AC-2.3-12` | det · E | — |
| REQ-LA-213 | §2.3 | adopted | R8.16 | `AC-2.3-13` | det · E | — |
| REQ-LA-214 | §2.3 | adopted | R8.16 | `AC-2.3-14` | det · E | — |
| REQ-LA-215 | §2.3 | adopted | R8.16 | `AC-2.3-15` | det · E | — |
| REQ-LA-216 | §2.4 | adopted | R8.35 | `AC-2.4-1` | det · E | R8.36 · det · R |
| REQ-LA-217 | §2.4 | adopted | R8.35 | `AC-2.4-2` | det · E | — |
| REQ-LA-218 | §2.4 | adopted | R8.34 | `AC-2.4-3` | det · E | — |
| REQ-LA-219 | §2.4 | adopted | R8.34 | `AC-2.4-4` | det · E | R8.36 · det · R |
| REQ-LA-220 | §2.4 | adopted | R8.35 | `AC-2.4-5` | det · E | R8.37 · det · R |
| REQ-LA-221 | §2.4 | adopted | R8.35 | `AC-2.4-6` | det · E | R8.37 · det · R |
| REQ-LA-222 | §2.4 | adopted | R8.34 | `AC-2.4-7` | det · E | R8.36 · det · R |
| REQ-LA-223 | §2.4 | adopted | R8.34 | `AC-2.4-8` | det · E | R8.36 · det · R |
| REQ-LA-224 | §2.4 | adopted | R8.35 | `AC-2.4-9` | det · E | — |
| REQ-LA-225 | §2.4 | adopted | GATE-G46 | `AC-2.4-10` | det · E | — |
| REQ-LA-226 | §2.4 | adopted | R8.10 | `AC-2.4-11` | det · E | — |
| REQ-LA-227 | §2.4 | adopted | R8.37 | `AC-2.4-12` | det · E | R8.38 · det · P |
| REQ-LA-228 | §2.4 | adopted | R8.34 | `AC-2.4-13` | det · E | R8.36 · det · R |
| REQ-LA-229 | §2.4 | adopted (alias of REQ-LB-308) | R8.37 | `AC-2.4-14` | det · R | — |
| REQ-LA-230 | §2.4 | merged-with(REQ-LB-322) | R8.17 | `AC-2.4-15` | det · E | — |
| REQ-LB-001 | §3.1 | adopted | R8.8 | `AC-3.1-1` | det · E | — |
| REQ-LB-002 | §3.1 | adopted | R8.8 | `AC-3.1-2` | det · E | — |
| REQ-LB-003 | §3.1 | adopted (alias of REQ-LB-204) | R8.8 | `AC-3.1-3` | det · E | — |
| REQ-LB-004 | §3.1 | adopted | R8.8 | `AC-3.1-4` | det · E | — |
| REQ-LB-005 | §3.1 | adopted | R8.8 | `AC-3.1-5` | det · E | — |
| REQ-LB-006 | §3.1 | adopted | R8.8 | `AC-3.1-6` | det · E | — |
| REQ-LB-007 | §3.1 | adopted | R8.8 | `AC-3.1-7` | det · E | — |
| REQ-LB-008 | §3.1 | adopted | R8.8 | `AC-3.1-8` | det · E | — |
| REQ-LB-009 | §3.1 | merged-with(REQ-LB-115) | R8.11 | `AC-3.1-9` | det · E | — |
| REQ-LB-010 | §3.1 | adopted | R8.8 | `AC-3.1-10` | det · E | — |
| REQ-LB-011 | §3.1 | adopted | R8.8 | `AC-3.1-11` | det · E | — |
| REQ-LB-012 | §3.1 | merged-with(REQ-LB-232) | R8.17 | `AC-3.1-12` | det · E | — |
| REQ-LB-013 | §3.1 | merged-with(REQ-LB-210) | R8.13 | `AC-3.1-13` | det+agt · E | — |
| REQ-LB-014 | §3.1 | merged-with(REQ-LB-243) | R8.15 | `AC-3.1-14` | det · E | — |
| REQ-LB-015 | §3.1 | adopted | R8.15 | `AC-3.1-15` | det · E | — |
| REQ-LB-016 | §3.1 | merged-with(REQ-LB-332) | R8.21 | `AC-3.1-16` | det · E | R8.22 · det · P |
| REQ-LB-017 | §3.1 | adopted | R8.8 | `AC-3.1-17` | det · E | — |
| REQ-LB-018 | §3.1 | adopted (alias of REQ-LB-138) | R8.8 | `AC-3.1-18` | det · E | — |
| REQ-LB-019 | §3.1 | adopted (alias of REQ-LB-122) | R8.8 | `AC-3.1-19` | det · E | — |
| REQ-LB-020 | §3.1 | adopted | R8.8 | `AC-3.1-20` | det · E | — |
| REQ-LB-021 | §3.1 | merged-with(REQ-LB-337) | R8.9 | `AC-3.1-21` | det · E | — |
| REQ-LB-022 | §3.1 | adopted | R8.8 | `AC-3.1-22` | det+agt · E | — |
| REQ-LB-023 | §3.1 | adopted | R8.10 | `AC-3.1-23` | det · E | — |
| REQ-LB-024 | §3.1 | merged-with(REQ-LB-107) | R8.10 | `AC-3.1-24` | det · E | — |
| REQ-LB-025 | §3.1 | adopted | R8.15 | `AC-3.1-25` | det · E | — |
| REQ-LB-026 | §3.1 | adopted | R8.8 | `AC-3.1-26` | det · E | — |
| REQ-LB-101 | §3.2 | adopted | R8.10 | `AC-3.2-1` | det · E | — |
| REQ-LB-102 | §3.2 | adopted | R8.10 | `AC-3.2-2` | det · E | — |
| REQ-LB-103 | §3.2 | adopted | R8.10 | `AC-3.2-3` | det · E | — |
| REQ-LB-104 | §3.2 | adopted | R8.10 | `AC-3.2-4` | det · E | — |
| REQ-LB-105 | §3.2 | adopted | R8.10 | `AC-3.2-5` | det · E | — |
| REQ-LB-106 | §3.2 | adopted | R8.10 | `AC-3.2-6` | det · E | — |
| REQ-LB-107 | §3.2 | adopted | R8.10 | `AC-3.2-7` | det · E | — |
| REQ-LB-108 | §3.2 | adopted | R8.10 | `AC-3.2-8` | det+agt · E | — |
| REQ-LB-109 | §3.2 | adopted | R8.10 | `AC-3.2-9` | det · E | — |
| REQ-LB-110 | §3.2 | adopted (alias of REQ-LC-240) | R8.10 | `AC-3.2-10` | det · E | — |
| REQ-LB-111 | §3.2 | adopted | R8.10 | `AC-3.2-11` | det · E | — |
| REQ-LB-112 | §3.2 | adopted | R8.10 | `AC-3.2-12` | det · E | — |
| REQ-LB-113 | §3.2 | adopted | R8.10 | `AC-3.2-13` | det · E | — |
| REQ-LB-114 | §3.2 | adopted | R8.10 | `AC-3.2-14` | det · E | — |
| REQ-LB-115 | §3.2 | adopted | R8.11 | `AC-3.2-15` | det · E | — |
| REQ-LB-116 | §3.2 | adopted | R8.11 | `AC-3.2-16` | det · E | — |
| REQ-LB-117 | §3.2 | adopted | R8.11 | `AC-3.2-17` | det · E | — |
| REQ-LB-118 | §3.2 | adopted | R8.11 | `AC-3.2-18` | det · E | — |
| REQ-LB-119 | §3.2 | adopted | R8.11 | `AC-3.2-19` | det · E | — |
| REQ-LB-120 | §3.2 | adopted | R8.11 | `AC-3.2-20` | det · E | — |
| REQ-LB-121 | §3.2 | adopted | R8.11 | `AC-3.2-21` | det · E | — |
| REQ-LB-122 | §3.2 | adopted | R8.11 | `AC-3.2-22` | det · E | — |
| REQ-LB-123 | §3.2 | adopted | R8.11 | `AC-3.2-23` | det · E | — |
| REQ-LB-124 | §3.2 | adopted | R8.11 | `AC-3.2-24` | det · E | — |
| REQ-LB-125 | §3.2 | adopted | R8.11 | `AC-3.2-25` | det · E | — |
| REQ-LB-126 | §3.2 | adopted | R8.11 | `AC-3.2-26` | det · E | — |
| REQ-LB-127 | §3.2 | adopted (alias of REQ-LH-024) | R8.10 | `AC-3.2-27` | det · E | — |
| REQ-LB-128 | §3.2 | adopted | R8.11 | `AC-3.2-28` | det · E | — |
| REQ-LB-129 | §3.2 | adopted | R8.15 | `AC-3.2-29` | det · E | — |
| REQ-LB-130 | §3.2 | adopted | R8.10 | `AC-3.2-30` | det · E | — |
| REQ-LB-131 | §3.2 | adopted | R8.10 | `AC-3.2-31` | det · E | — |
| REQ-LB-132 | §3.2 | adopted | R8.10 | `AC-3.2-32` | det · E | — |
| REQ-LB-133 | §3.2 | adopted | R8.10 | `AC-3.2-33` | det+agt · E | — |
| REQ-LB-134 | §3.2 | adopted | R8.10 | `AC-3.2-34` | det · E | — |
| REQ-LB-135 | §3.2 | adopted | R8.10 | `AC-3.2-35` | det · E | — |
| REQ-LB-136 | §3.2 | adopted | R8.14 | `AC-3.2-36` | det+agt · E | — |
| REQ-LB-137 | §3.2 | adopted | R8.10 | `AC-3.2-37` | det · E | — |
| REQ-LB-138 | §3.2 | adopted | R8.11 | `AC-3.2-38` | det · E | — |
| REQ-LB-201 | §3.3 | adopted | R8.15 | `AC-3.3-1` | det · E | — |
| REQ-LB-202 | §3.3 | adopted | R8.15 | `AC-3.3-2` | det · E | — |
| REQ-LB-203 | §3.3 | adopted | R8.15 | `AC-3.3-3` | det · E | — |
| REQ-LB-204 | §3.3 | adopted | R8.14 | `AC-3.3-4` | det · E | — |
| REQ-LB-205 | §3.3 | adopted | R8.15 | `AC-3.3-5` | det · E | — |
| REQ-LB-206 | §3.3 | adopted | R8.15 | `AC-3.3-6` | det · E | — |
| REQ-LB-207 | §3.3 | adopted | R8.15 | `AC-3.3-7` | det · E | — |
| REQ-LB-208 | §3.3 | adopted | R8.15 | `AC-3.3-8` | det · E | — |
| REQ-LB-209 | §3.3 | adopted | R8.15 | `AC-3.3-9` | det · E | — |
| REQ-LB-210 | §3.3 | adopted | R8.13 | `AC-3.3-10` | det+agt · E | — |
| REQ-LB-211 | §3.3 | adopted | R8.13 | `AC-3.3-11` | det · E | — |
| REQ-LB-212 | §3.3 | adopted | R8.13 | `AC-3.3-12` | det · E | — |
| REQ-LB-213 | §3.3 | adopted | R8.13 | `AC-3.3-13` | det+agt · E | — |
| REQ-LB-214 | §3.3 | adopted | R8.13 | `AC-3.3-14` | det · E | — |
| REQ-LB-215 | §3.3 | adopted | R8.13 | `AC-3.3-15` | det · E | — |
| REQ-LB-216 | §3.3 | adopted | R8.13 | `AC-3.3-16` | det · E | — |
| REQ-LB-217 | §3.3 | adopted | R8.17 | `AC-3.3-17` | det · E | — |
| REQ-LB-218 | §3.3 | adopted (alias of REQ-LB-105) | R8.13 | `AC-3.3-18` | det · E | — |
| REQ-LB-219 | §3.3 | adopted | R8.13 | `AC-3.3-19` | det · E | — |
| REQ-LB-220 | §3.3 | adopted | R8.13 | `AC-3.3-20` | det · E | — |
| REQ-LB-221 | §3.3 | adopted | R8.13 | `AC-3.3-21` | det · E | — |
| REQ-LB-222 | §3.3 | adopted | R8.13 | `AC-3.3-22` | det · E | — |
| REQ-LB-223 | §3.3 | adopted | R8.14 | `AC-3.3-23` | det · E | — |
| REQ-LB-224 | §3.3 | adopted | R8.14 | `AC-3.3-24` | det · E | — |
| REQ-LB-225 | §3.3 | merged-with(REQ-LB-303) | R8.17 | `AC-3.3-25` | det · E | — |
| REQ-LB-226 | §3.3 | adopted | R8.17 | `AC-3.3-26` | det · E | — |
| REQ-LB-227 | §3.3 | adopted | R8.14 | `AC-3.3-27` | det · E | — |
| REQ-LB-228 | §3.3 | adopted | R8.14 | `AC-3.3-28` | det · E | — |
| REQ-LB-229 | §3.3 | adopted | R8.14 | `AC-3.3-29` | det+agt · E | — |
| REQ-LB-230 | §3.3 | adopted | R8.14 | `AC-3.3-30` | det · E | — |
| REQ-LB-231 | §3.3 | adopted | R8.17 | `AC-3.3-31` | det · E | — |
| REQ-LB-232 | §3.3 | adopted | R8.17 | `AC-3.3-32` | det+agt · E | — |
| REQ-LB-233 | §3.3 | adopted | R8.17 | `AC-3.3-33` | det · E | — |
| REQ-LB-234 | §3.3 | adopted | R8.14 | `AC-3.3-34` | det · E | — |
| REQ-LB-235 | §3.3 | adopted | R8.17 | `AC-3.3-35` | det · E | — |
| REQ-LB-236 | §3.3 | adopted | R8.14 | `AC-3.3-36` | det · E | — |
| REQ-LB-237 | §3.3 | adopted | R8.17 | `AC-3.3-37` | det+agt · E | — |
| REQ-LB-238 | §3.3 | adopted | R8.15 | `AC-3.3-38` | det · E | — |
| REQ-LB-239 | §3.3 | adopted | R8.13 | `AC-3.3-39` | det · E | — |
| REQ-LB-240 | §3.3 | adopted | R8.13 | `AC-3.3-40` | det+agt · D | — |
| REQ-LB-241 | §3.3 | adopted | R8.13 | `AC-3.3-41` | det · E | — |
| REQ-LB-242 | §3.3 | adopted | GATE-G41 | `AC-3.3-42` | agt · D | — |
| REQ-LB-243 | §3.3 | adopted | R8.15 | `AC-3.3-43` | det · E | — |
| REQ-LB-244 | §3.3 | adopted | R8.15 | `AC-3.3-44` | det · E | — |
| REQ-LB-245 | §3.3 | adopted | R8.15 | `AC-3.3-45` | det · E | — |
| REQ-LB-246 | §3.3 | adopted | R8.18 | `AC-3.3-46` | det · E | — |
| REQ-LB-247 | §3.3 | adopted | R8.18 | `AC-3.3-47` | det+agt · D | — |
| REQ-LB-248 | §3.3 | adopted | R8.15 | `AC-3.3-48` | det · E | — |
| REQ-LB-249 | §3.3 | adopted | R8.17 | `AC-3.3-49` | det · E | — |
| REQ-LB-250 | §3.3 | adopted | R8.17 | `AC-3.3-50` | det · E | — |
| REQ-LB-251 | §3.3 | adopted | R8.17 | `AC-3.3-51` | det · E | — |
| REQ-LB-301 | §3.4 | adopted | R8.23 | `AC-3.4-1` | det · E | — |
| REQ-LB-302 | §3.4 | adopted | R8.23 | `AC-3.4-2` | det · E | — |
| REQ-LB-303 | §3.4 | adopted | R8.17 | `AC-3.4-3` | det · E | — |
| REQ-LB-304 | §3.4 | adopted | R8.17 | `AC-3.4-4` | det · E | — |
| REQ-LB-305 | §3.4 | adopted | R8.2 | `AC-3.4-5` | det · E | — |
| REQ-LB-306 | §3.4 | adopted | R8.16 | `AC-3.4-6` | det · E | — |
| REQ-LB-307 | §3.4 | adopted | R8.16 | `AC-3.4-7` | det · E | — |
| REQ-LB-308 | §3.4 | adopted | R8.35 | `AC-3.4-8` | det · E | — |
| REQ-LB-309 | §3.4 | adopted | R8.35 | `AC-3.4-9` | det+agt · E | — |
| REQ-LB-310 | §3.4 | adopted | R8.2 | `AC-3.4-10` | det+agt · E | — |
| REQ-LB-311 | §3.4 | adopted | R8.9 | `AC-3.4-11` | det · E | — |
| REQ-LB-312 | §3.4 | adopted (alias of REQ-LB-002) | R8.9 | `AC-3.4-12` | det · E | — |
| REQ-LB-313 | §3.4 | adopted | R8.9 | `AC-3.4-13` | det · E | — |
| REQ-LB-314 | §3.4 | adopted | R8.9 | `AC-3.4-14` | det · E | — |
| REQ-LB-315 | §3.4 | adopted | R8.9 | `AC-3.4-15` | det · E | — |
| REQ-LB-316 | §3.4 | adopted | R8.9 | `AC-3.4-16` | det · E | — |
| REQ-LB-317 | §3.4 | adopted | R8.9 | `AC-3.4-17` | det · E | — |
| REQ-LB-318 | §3.4 | adopted | GATE-G43 | `AC-3.4-18` | det+agt · E | — |
| REQ-LB-319 | §3.4 | adopted | R8.23 | `AC-3.4-19` | det+agt · E | — |
| REQ-LB-320 | §3.4 | adopted | R8.9 | `AC-3.4-20` | det · E | — |
| REQ-LB-321 | §3.4 | adopted | R8.22 | `AC-3.4-21` | det+agt · E | — |
| REQ-LB-322 | §3.4 | adopted | R8.17 | `AC-3.4-22` | det · E | — |
| REQ-LB-323 | §3.4 | adopted | GATE-G47 | `AC-3.4-23` | det+agt · E | — |
| REQ-LB-324 | §3.4 | adopted | R8.23 | `AC-3.4-24` | det · E | — |
| REQ-LB-325 | §3.4 | adopted | R8.16 | `AC-3.4-25` | det+agt · E | — |
| REQ-LB-326 | §3.4 | adopted | R8.2 | `AC-3.4-26` | det · E | — |
| REQ-LB-327 | §3.4 | adopted | R8.22 | `AC-3.4-27` | det · E | — |
| REQ-LB-328 | §3.4 | adopted | R8.2 | `AC-3.4-28` | det · E | — |
| REQ-LB-329 | §3.4 | adopted | R8.9 | `AC-3.4-29` | det · E | — |
| REQ-LB-330 | §3.4 | adopted | R8.9 | `AC-3.4-30` | det · E | — |
| REQ-LB-331 | §3.4 | adopted | R8.21 | `AC-3.4-31` | det · E | — |
| REQ-LB-332 | §3.4 | adopted | R8.21 | `AC-3.4-32` | det · E | R8.22 · det · P |
| REQ-LB-333 | §3.4 | adopted | R8.21 | `AC-3.4-33` | agt · D | R8.22 · det · P; R8.36 · det · P |
| REQ-LB-334 | §3.4 | adopted | R8.21 | `AC-3.4-34` | det+agt · E | — |
| REQ-LB-335 | §3.4 | adopted | R8.21 | `AC-3.4-35` | det · E | — |
| REQ-LB-336 | §3.4 | adopted | R8.9 | `AC-3.4-36` | det · E | R8.27 · det · P; CAP8.2 · det · P |
| REQ-LB-337 | §3.4 | adopted | R8.9 | `AC-3.4-37` | det · E | — |
| REQ-LB-338 | §3.4 | adopted | R8.17 | `AC-3.4-38` | det+agt · E | — |
| REQ-LB-339 | §3.4 | adopted | R8.17 | `AC-3.4-39` | det · E | — |
| REQ-LB-340 | §3.4 | adopted | R8.9 | `AC-3.4-40` | det · E | — |
| REQ-LB-341 | §3.4 | adopted | R8.16 | `AC-3.4-41` | det · E | — |
| REQ-LB-342 | §3.4 | adopted | R8.16 | `AC-3.4-42` | det · E | — |
| REQ-LB-343 | §3.4 | adopted | R8.22 | `AC-3.4-43` | det+agt · E | — |
| REQ-LC-001 | §4.1 | merged-with(REQ-LC-201) | R8.24 | `AC-4.1-1` | det · E | — |
| REQ-LC-002 | §4.1 | adopted (alias of REQ-LC-204) | R8.24 | `AC-4.1-2` | det+agt · E | — |
| REQ-LC-003 | §4.1 | merged-with(REQ-LC-205) | R8.24 | `AC-4.1-3` | det · E | — |
| REQ-LC-004 | §4.1 | merged-with(REQ-LC-206) | R8.19 | `AC-4.1-4` | det · E | — |
| REQ-LC-005 | §4.1 | merged-with(REQ-LC-116) | R8.7 | `AC-4.1-5` | det · E | — |
| REQ-LC-006 | §4.1 | merged-with(REQ-LC-117) | R8.7 | `AC-4.1-6` | det · E | — |
| REQ-LC-007 | §4.1 | merged-with(REQ-LC-102) | R8.7 | `AC-4.1-7` | det · E | — |
| REQ-LC-008 | §4.1 | merged-with(REQ-LC-105) | R8.6 | `AC-4.1-8` | det · E | — |
| REQ-LC-009 | §4.1 | merged-with(REQ-LC-109) | R8.7 | `AC-4.1-9` | det · E | — |
| REQ-LC-010 | §4.1 | merged-with(REQ-LC-121) | R8.6 | `AC-4.1-10` | det+agt · E | — |
| REQ-LC-011 | §4.1 | merged-with(REQ-LC-111) | R8.7 | `AC-4.1-11` | det · E | — |
| REQ-LC-012 | §4.1 | merged-with(REQ-LC-114) | R8.7 | `AC-4.1-12` | det · E | — |
| REQ-LC-013 | §4.1 | merged-with(REQ-LC-118) | R8.7 | `AC-4.1-13` | det · E | — |
| REQ-LC-014 | §4.1 | adopted | R8.7 | `AC-4.1-14` | det · E | — |
| REQ-LC-015 | §4.1 | merged-with(REQ-LC-216) | R8.19 | `AC-4.1-15` | det · E | — |
| REQ-LC-016 | §4.1 | merged-with(REQ-LC-255) | R8.19 | `AC-4.1-16` | det+agt · E | — |
| REQ-LC-017 | §4.1 | merged-with(REQ-LC-243) | R8.19 | `AC-4.1-17` | det · E | — |
| REQ-LC-018 | §4.1 | adopted | R8.19 | `AC-4.1-18` | det · E | — |
| REQ-LC-019 | §4.1 | merged-with(REQ-LC-256) | R8.19 | `AC-4.1-19` | det · E | — |
| REQ-LC-020 | §4.1 | adopted | R8.19 | `AC-4.1-20` | det · E | — |
| REQ-LC-021 | §4.1 | adopted | R8.19 | `AC-4.1-21` | det · E | — |
| REQ-LC-022 | §4.1 | merged-with(REQ-LC-240) | R8.19 | `AC-4.1-22` | det · E | — |
| REQ-LC-023 | §4.1 | merged-with(REQ-LC-232) | R8.7 | `AC-4.1-23` | det+agt · E | — |
| REQ-LC-024 | §4.1 | merged-with(REQ-LC-254) | R8.27 | `AC-4.1-24` | det · P | — |
| REQ-LC-025 | §4.1 | adopted | R8.19 | `AC-4.1-25` | det · E | — |
| REQ-LC-026 | §4.1 | merged-with(REQ-LC-234) | R8.20 | `AC-4.1-26` | det+agt · E | — |
| REQ-LC-027 | §4.1 | adopted | R8.1 | `AC-4.1-27` | det · E | — |
| REQ-LC-028 | §4.1 | merged-with(REQ-LH-002) | R8.1 | `AC-4.1-28` | det · E | R8.2 · det · E |
| REQ-LC-101 | §4.2 | adopted | R8.7 | `AC-4.2-1` | det · E | — |
| REQ-LC-102 | §4.2 | adopted | R8.7 | `AC-4.2-2` | det · E | — |
| REQ-LC-103 | §4.2 | adopted | R8.7 | `AC-4.2-3` | det · E | — |
| REQ-LC-104 | §4.2 | adopted | R8.6 | `AC-4.2-4` | det · E | — |
| REQ-LC-105 | §4.2 | adopted | R8.6 | `AC-4.2-5` | det · E | — |
| REQ-LC-106 | §4.2 | adopted | R8.6 | `AC-4.2-6` | det · E | — |
| REQ-LC-107 | §4.2 | adopted | R8.6 | `AC-4.2-7` | det · E | — |
| REQ-LC-108 | §4.2 | adopted | R8.6 | `AC-4.2-8` | det · E | — |
| REQ-LC-109 | §4.2 | adopted | R8.7 | `AC-4.2-9` | det · E | — |
| REQ-LC-110 | §4.2 | adopted | R8.7 | `AC-4.2-10` | det · E | — |
| REQ-LC-111 | §4.2 | adopted | R8.7 | `AC-4.2-11` | det+agt · E | R8.27 · det+agt · P |
| REQ-LC-112 | §4.2 | adopted | R8.7 | `AC-4.2-12` | det+agt · E | — |
| REQ-LC-113 | §4.2 | adopted | R8.6 | `AC-4.2-13` | det · E | — |
| REQ-LC-114 | §4.2 | adopted | R8.7 | `AC-4.2-14` | det · E | — |
| REQ-LC-115 | §4.2 | adopted | R8.7 | `AC-4.2-15` | det+agt · E | — |
| REQ-LC-116 | §4.2 | adopted | R8.7 | `AC-4.2-16` | det · E | — |
| REQ-LC-117 | §4.2 | adopted | R8.7 | `AC-4.2-17` | det · E | — |
| REQ-LC-118 | §4.2 | adopted | R8.7 | `AC-4.2-18` | det · E | — |
| REQ-LC-119 | §4.2 | adopted | R8.30 | `AC-4.2-19` | det · E | — |
| REQ-LC-120 | §4.2 | adopted | GATE-G40 | `AC-4.2-20` | det · E | — |
| REQ-LC-121 | §4.2 | adopted | R8.7 | `AC-4.2-21` | det+agt · E | — |
| REQ-LC-122 | §4.2 | adopted | R8.7 | `AC-4.2-22` | det · E | — |
| REQ-LC-123 | §4.2 | adopted | R8.6 | `AC-4.2-23` | det · E | — |
| REQ-LC-124 | §4.2 | adopted | R8.7 | `AC-4.2-24` | det+agt · E | — |
| REQ-LC-125 | §4.2 | adopted | R8.7 | `AC-4.2-25` | det · E | — |
| REQ-LC-201 | §4.3 | adopted | R8.24 | `AC-4.3-1` | det+agt · E | R8.27 · det · E |
| REQ-LC-202 | §4.3 | adopted | R8.24 | `AC-4.3-2` | det · E | — |
| REQ-LC-203 | §4.3 | adopted | R8.19 | `AC-4.3-3` | det · E | — |
| REQ-LC-204 | §4.3 | adopted | R8.19 | `AC-4.3-4` | det · E | — |
| REQ-LC-205 | §4.3 | adopted | R8.24 | `AC-4.3-5` | det · E | — |
| REQ-LC-206 | §4.3 | adopted | R8.24 | `AC-4.3-6` | det · E | R8.29 · det · E |
| REQ-LC-207 | §4.3 | adopted | R8.27 | `AC-4.3-7` | det · P | — |
| REQ-LC-208 | §4.3 | adopted | R8.24 | `AC-4.3-8` | det · E | — |
| REQ-LC-209 | §4.3 | merged-with(REQ-LE-118) | R8.19 | `AC-4.3-9` | det · E | — |
| REQ-LC-210 | §4.3 | adopted | R8.24 | `AC-4.3-10` | det+agt · E | — |
| REQ-LC-211 | §4.3 | adopted | R8.24 | `AC-4.3-11` | det+agt · E | — |
| REQ-LC-212 | §4.3 | adopted | R8.24 | `AC-4.3-12` | det+agt · E | R8.27 · det · E |
| REQ-LC-213 | §4.3 | adopted | R8.20 | `AC-4.3-13` | det+agt · E | — |
| REQ-LC-214 | §4.3 | merged-with(REQ-LC-201) | R8.24 | `AC-4.3-14` | det · E | — |
| REQ-LC-215 | §4.3 | adopted | R8.24 | `AC-4.3-15` | det · E | — |
| REQ-LC-216 | §4.3 | adopted | R8.19 | `AC-4.3-16` | det+agt · D | — |
| REQ-LC-217 | §4.3 | adopted | R8.19 | `AC-4.3-17` | det · E | — |
| REQ-LC-218 | §4.3 | adopted | R8.19 | `AC-4.3-18` | det · E | — |
| REQ-LC-219 | §4.3 | adopted | R8.19 | `AC-4.3-19` | agt · D | — |
| REQ-LC-220 | §4.3 | adopted | R8.20 | `AC-4.3-20` | det · E | — |
| REQ-LC-221 | §4.3 | adopted | R8.20 | `AC-4.3-21` | det+agt · E | — |
| REQ-LC-222 | §4.3 | adopted | R8.20 | `AC-4.3-22` | det · E | — |
| REQ-LC-223 | §4.3 | adopted | R8.20 | `AC-4.3-23` | det · E | — |
| REQ-LC-224 | §4.3 | adopted | R8.20 | `AC-4.3-24` | det+agt · D | — |
| REQ-LC-225 | §4.3 | adopted | R8.19 | `AC-4.3-25` | det · E | — |
| REQ-LC-226 | §4.3 | adopted | R8.28 | `AC-4.3-26` | det · E | — |
| REQ-LC-227 | §4.3 | adopted | R8.28 | `AC-4.3-27` | det · E | — |
| REQ-LC-228 | §4.3 | adopted | R8.20 | `AC-4.3-28` | det · E | — |
| REQ-LC-229 | §4.3 | merged-with(REQ-LE-110) | R8.24 | `AC-4.3-29` | det+agt · E | — |
| REQ-LC-230 | §4.3 | merged-with(REQ-LE-107) | R8.28 | `AC-4.3-30` | det · E | — |
| REQ-LC-231 | §4.3 | adopted | R8.19 | `AC-4.3-31` | agt · D | — |
| REQ-LC-232 | §4.3 | adopted | R8.31 | `AC-4.3-32` | det · E | — |
| REQ-LC-233 | §4.3 | adopted | R8.24 | `AC-4.3-33` | det · E | — |
| REQ-LC-234 | §4.3 | adopted | R8.20 | `AC-4.3-34` | det · E | — |
| REQ-LC-235 | §4.3 | adopted | R8.20 | `AC-4.3-35` | det · E | — |
| REQ-LC-236 | §4.3 | adopted | R8.20 | `AC-4.3-36` | det · E | — |
| REQ-LC-237 | §4.3 | adopted | R8.19 | `AC-4.3-37` | det+agt · E | — |
| REQ-LC-238 | §4.3 | adopted | R8.20 | `AC-4.3-38` | det · E | — |
| REQ-LC-239 | §4.3 | adopted | R8.19 | `AC-4.3-39` | det+agt · E | — |
| REQ-LC-240 | §4.3 | adopted | R8.19 | `AC-4.3-40` | det · E | — |
| REQ-LC-241 | §4.3 | adopted | R8.19 | `AC-4.3-41` | det · E | — |
| REQ-LC-242 | §4.3 | adopted | R8.19 | `AC-4.3-42` | det · E | — |
| REQ-LC-243 | §4.3 | adopted | R8.19 | `AC-4.3-43` | det · E | — |
| REQ-LC-244 | §4.3 | adopted | R8.19 | `AC-4.3-44` | det+agt · E | — |
| REQ-LC-245 | §4.3 | adopted | R8.19 | `AC-4.3-45` | det+agt · E | — |
| REQ-LC-246 | §4.3 | adopted | R8.19 | `AC-4.3-46` | det · E | — |
| REQ-LC-247 | §4.3 | adopted (alias of REQ-LD-134) | R8.25 | `AC-4.3-47` | det+agt · E | — |
| REQ-LC-248 | §4.3 | adopted | R8.25 | `AC-4.3-48` | det · E | — |
| REQ-LC-249 | §4.3 | merged-with(REQ-LE-125) | R8.32 | `AC-4.3-49` | det+agt · P | — |
| REQ-LC-250 | §4.3 | adopted | GATE-G45 | `AC-4.3-50` | agt · D | — |
| REQ-LC-251 | §4.3 | adopted | R8.31 | `AC-4.3-51` | det · E | — |
| REQ-LC-252 | §4.3 | adopted | R8.31 | `AC-4.3-52` | det · E | — |
| REQ-LC-253 | §4.3 | adopted | GATE-G40 | `AC-4.3-53` | det · E | — |
| REQ-LC-254 | §4.3 | adopted | R8.19 | `AC-4.3-54` | det · E | R8.27 · det · E; R8.29 · det · E |
| REQ-LC-255 | §4.3 | adopted | R8.19 | `AC-4.3-55` | agt · D | — |
| REQ-LC-256 | §4.3 | adopted | R8.19 | `AC-4.3-56` | det · E | — |
| REQ-LC-257 | §4.3 | adopted | R8.19 | `AC-4.3-57` | det · E | — |
| REQ-LC-258 | §4.3 | adopted | R8.19 | `AC-4.3-58` | det · E | — |
| REQ-LD-001 | §5.1 | merged-with(REQ-LD-101) | R8.4 | `AC-5.1-1` | det · E | — |
| REQ-LD-002 | §5.1 | merged-with(REQ-LD-102) | R8.4 | `AC-5.1-2` | det · E | — |
| REQ-LD-003 | §5.1 | merged-with(REQ-LD-101) | R8.4 | `AC-5.1-3` | det · E | — |
| REQ-LD-004 | §5.1 | merged-with(REQ-LD-107) | R8.4 | `AC-5.1-4` | det · E | — |
| REQ-LD-005 | §5.1 | merged-with(REQ-LD-108) | R8.4 | `AC-5.1-5` | det · E | — |
| REQ-LD-006 | §5.1 | merged-with(REQ-LD-109) | R8.4 | `AC-5.1-6` | det · E | — |
| REQ-LD-007 | §5.1 | merged-with(REQ-LD-113) | R8.4 | `AC-5.1-7` | det · E | — |
| REQ-LD-008 | §5.1 | merged-with(REQ-LD-112) | R8.4 | `AC-5.1-8` | det · E | — |
| REQ-LD-009 | §5.1 | merged-with(REQ-LD-110) | R8.4 | `AC-5.1-9` | det · E | — |
| REQ-LD-010 | §5.1 | adopted | R8.24 | `AC-5.1-10` | det · E | — |
| REQ-LD-011 | §5.1 | adopted (alias of REQ-LC-206); interim numerals superseded-by(REQ-LE-129) (C-26) — v0.1 merged-with (RV-11) | R8.29 | `AC-5.1-11` | det+agt · D | — |
| REQ-LD-020 | §5.1 | merged-with(REQ-LD-121) | R8.26 | `AC-5.1-12` | det · E | — |
| REQ-LD-021 | §5.1 | merged-with(REQ-LD-122) | R8.26 | `AC-5.1-13` | det · E | — |
| REQ-LD-022 | §5.1 | merged-with(REQ-LD-126) | R8.5 | `AC-5.1-14` | det · E | R8.26 · det · E |
| REQ-LD-023 | §5.1 | merged-with(REQ-LD-128) | R8.26 | `AC-5.1-15` | det · E | — |
| REQ-LD-024 | §5.1 | merged-with(REQ-LD-130) | R8.5 | `AC-5.1-16` | det · E | R8.27 · det · P |
| REQ-LD-025 | §5.1 | merged-with(REQ-LD-123) | R8.5 | `AC-5.1-17` | det · E | — |
| REQ-LD-026 | §5.1 | merged-with(REQ-LD-129) | R8.27 | `AC-5.1-18` | det · P | — |
| REQ-LD-027 | §5.1 | merged-with(REQ-LD-137) | R8.27 | `AC-5.1-19` | det · P | — |
| REQ-LD-028 | §5.1 | merged-with(REQ-LD-135) | R8.5 | `AC-5.1-20` | det · E | R8.27 · det · P |
| REQ-LD-029 | §5.1 | merged-with(REQ-LD-132) | R8.5 | `AC-5.1-21` | det · E | — |
| REQ-LD-030 | §5.1 | merged-with(REQ-LD-134) | R8.25 | `AC-5.1-22` | det+agt · E | — |
| REQ-LD-031 | §5.1 | merged-with(REQ-LD-133) | R8.25 | `AC-5.1-23` | det+agt · E | — |
| REQ-LD-032 | §5.1 | adopted | R8.27 | `AC-5.1-24` | det · P | — |
| REQ-LD-040 | §5.1 | merged-with(REQ-LD-125) | R8.5 | `AC-5.1-25` | det · E | R8.27 · det · P |
| REQ-LD-041 | §5.1 | merged-with(REQ-LD-124) | R8.5 | `AC-5.1-26` | det · E | — |
| REQ-LD-042 | §5.1 | merged-with(REQ-LD-151) | R8.27 | `AC-5.1-27` | det · P | — |
| REQ-LD-043 | §5.1 | merged-with(REQ-LD-153) | R8.27 | `AC-5.1-28` | det · P | — |
| REQ-LD-044 | §5.1 | merged-with(REQ-LD-155) | R8.25 | `AC-5.1-29` | agt · D | R8.27 · det · P |
| REQ-LD-045 | §5.1 | adopted | R8.25 | `AC-5.1-30` | det · E | — |
| REQ-LD-101 | §5.2 | adopted | R8.4 | `AC-5.2-1` | det · E | — |
| REQ-LD-102 | §5.2 | adopted | R8.4 | `AC-5.2-2` | det · E | — |
| REQ-LD-103 | §5.2 | adopted | R8.4 | `AC-5.2-3` | det · E | — |
| REQ-LD-104 | §5.2 | adopted | R8.4 | `AC-5.2-4` | det · E | — |
| REQ-LD-105 | §5.2 | adopted | R8.4 | `AC-5.2-5` | det · E | — |
| REQ-LD-106 | §5.2 | adopted | R8.4 | `AC-5.2-6` | det · E | — |
| REQ-LD-107 | §5.2 | adopted | R8.4 | `AC-5.2-7` | det · E | — |
| REQ-LD-108 | §5.2 | adopted | R8.4 | `AC-5.2-8` | det · E | — |
| REQ-LD-109 | §5.2 | adopted | R8.4 | `AC-5.2-9` | det · E | — |
| REQ-LD-110 | §5.2 | adopted | R8.4 | `AC-5.2-10` | det · E | — |
| REQ-LD-112 | §5.2 | adopted | R8.4 | `AC-5.2-11` | det · E | — |
| REQ-LD-113 | §5.2 | adopted | R8.4 | `AC-5.2-12` | det · E | — |
| REQ-LD-114 | §5.2 | adopted | R8.4 | `AC-5.2-13` | det · E | — |
| REQ-LD-115 | §5.2 | adopted | R8.4 | `AC-5.2-14` | det · E | — |
| REQ-LD-116 | §5.2 | adopted | R8.4 | `AC-5.2-15` | det · E | R8.27 · det · E |
| REQ-LD-120 | §5.2 | adopted | R8.5 | `AC-5.2-16` | det · E | — |
| REQ-LD-121 | §5.2 | adopted | R8.5 | `AC-5.2-17` | det · E | R8.26 · det · E |
| REQ-LD-122 | §5.2 | adopted | R8.26 | `AC-5.2-18` | det · E | — |
| REQ-LD-123 | §5.2 | adopted | R8.5 | `AC-5.2-19` | det · E | — |
| REQ-LD-124 | §5.2 | adopted | R8.5 | `AC-5.2-20` | det · E | R8.27 · det · P |
| REQ-LD-125 | §5.2 | adopted | R8.5 | `AC-5.2-21` | det · E | R8.27 · det · P |
| REQ-LD-126 | §5.2 | adopted | R8.5 | `AC-5.2-22` | det · E | R8.26 · det · E |
| REQ-LD-127 | §5.2 | adopted | R8.5 | `AC-5.2-23` | det · E | R8.27 · det · P |
| REQ-LD-128 | §5.2 | adopted | R8.26 | `AC-5.2-24` | det · E | — |
| REQ-LD-129 | §5.2 | adopted | R8.27 | `AC-5.2-25` | det · P | — |
| REQ-LD-130 | §5.2 | adopted | R8.5 | `AC-5.2-26` | det · E | — |
| REQ-LD-131 | §5.2 | adopted | R8.5 | `AC-5.2-27` | det+agt · E | R8.27 · det · P |
| REQ-LD-132 | §5.2 | adopted | R8.5 | `AC-5.2-28` | det · E | — |
| REQ-LD-133 | §5.2 | adopted | R8.27 | `AC-5.2-29` | agt · D | — |
| REQ-LD-134 | §5.2 | adopted | R8.25 | `AC-5.2-30` | det+agt · E | — |
| REQ-LD-135 | §5.2 | adopted | R8.5 | `AC-5.2-31` | det · E | R8.27 · det · P |
| REQ-LD-136 | §5.2 | adopted | R8.27 | `AC-5.2-32` | det · P | — |
| REQ-LD-137 | §5.2 | adopted | R8.27 | `AC-5.2-33` | det · P | — |
| REQ-LD-138 | §5.2 | adopted | R8.27 | `AC-5.2-34` | det+agt · P | — |
| REQ-LD-139 | §5.2 | adopted | R8.5 | `AC-5.2-35` | agt · D | — |
| REQ-LD-150 | §5.2 | adopted | R8.1 | `AC-5.2-36` | det+agt · E | — |
| REQ-LD-151 | §5.2 | adopted | R8.27 | `AC-5.2-37` | det · P | — |
| REQ-LD-152 | §5.2 | adopted | R8.27 | `AC-5.2-38` | det+agt · P | — |
| REQ-LD-153 | §5.2 | adopted | R8.27 | `AC-5.2-39` | det · P | — |
| REQ-LD-154 | §5.2 | adopted | R8.27 | `AC-5.2-40` | det · P | — |
| REQ-LD-155 | §5.2 | adopted | R8.25 | `AC-5.2-41` | agt · D | R8.27 · det · P |
| REQ-LD-156 | §5.2 | adopted | GATE-G40 | `AC-5.2-42` | agt · D | — |
| REQ-LD-157 | §5.2 | adopted | R8.27 | `AC-5.2-43` | det · P | — |
| REQ-LD-158 | §5.2 | adopted | R8.27 | `AC-5.2-44` | det · P | — |
| REQ-LD-170 | §5.2 | adopted | GATE-G40 | `AC-5.2-45` | agt · D | — |
| REQ-LE-001 | §6.1 | adopted | R8.2 | `AC-6.1-1` | det+agt · E | — |
| REQ-LE-002 | §6.1 | merged-with(REQ-LE-113) | R8.12 | `AC-6.1-2` | agt · D | — |
| REQ-LE-003 | §6.1 | adopted | R8.32 | `AC-6.1-3` | det · E | — |
| REQ-LE-004 | §6.1 | adopted | R8.3 | `AC-6.1-4` | det · E | — |
| REQ-LE-005 | §6.1 | merged-with(REQ-LB-331) | R8.21 | `AC-6.1-5` | det · E | — |
| REQ-LE-006 | §6.1 | adopted | R8.3 | `AC-6.1-6` | det · E | — |
| REQ-LE-007 | §6.1 | adopted | R8.21 | `AC-6.1-7` | det+agt · E | — |
| REQ-LE-008 | §6.1 | adopted (alias of REQ-LE-112) | R8.15 | `AC-6.1-8` | det · E | — |
| REQ-LE-009 | §6.1 | adopted | R8.21 | `AC-6.1-9` | det · E | — |
| REQ-LE-010 | §6.1 | adopted (alias of REQ-LC-211) | R8.15 | `AC-6.1-10` | det+agt · E | — |
| REQ-LE-011 | §6.1 | adopted | R8.3 | `AC-6.1-11` | det · E | — |
| REQ-LE-012 | §6.1 | merged-with(REQ-LB-332) | R8.21 | `AC-6.1-12` | det · E | R8.22 · det · P |
| REQ-LE-013 | §6.1 | adopted | R8.16 | `AC-6.1-13` | det · E | — |
| REQ-LE-014 | §6.1 | adopted (alias of REQ-LC-254) | R8.19 | `AC-6.1-14` | agt · D | R8.29 · det · E |
| REQ-LE-015 | §6.1 | adopted | R8.3 | `AC-6.1-15` | det+agt · E | — |
| REQ-LE-016 | §6.1 | adopted (alias of REQ-LD-152) — alias recorded at O2 (RV-11) | R8.25 | `AC-6.1-16` | det · E | R8.27 · det · P |
| REQ-LE-017 | §6.1 | adopted | R8.3 | `AC-6.1-17` | det+agt · D | — |
| REQ-LE-018 | §6.1 | adopted | R8.3 | `AC-6.1-18` | det · E | — |
| REQ-LE-101 | §6.2 | adopted | R8.29 | `AC-6.2-1` | det · E | — |
| REQ-LE-102 | §6.2 | adopted | R8.29 | `AC-6.2-2` | det+agt · E | — |
| REQ-LE-103 | §6.2 | adopted | R8.29 | `AC-6.2-3` | det · E | HUMAN-H24 · det+agt · P |
| REQ-LE-104 | §6.2 | adopted | R8.29 | `AC-6.2-4` | det · E | HUMAN-H24 · det+agt · P |
| REQ-LE-105 | §6.2 | adopted | R8.29 | `AC-6.2-5` | det · E | HUMAN-H24 · det · P |
| REQ-LE-106 | §6.2 | adopted | R8.29 | `AC-6.2-6` | det · E | — |
| REQ-LE-107 | §6.2 | adopted | R8.29 | `AC-6.2-7` | det · E | HUMAN-H25 · det · P |
| REQ-LE-108 | §6.2 | adopted | R8.29 | `AC-6.2-8` | det+agt · D | HUMAN-H24 · agt · P |
| REQ-LE-109 | §6.2 | adopted | HUMAN-H24 | `AC-6.2-9` | agt · P | — |
| REQ-LE-110 | §6.2 | adopted | R8.29 | `AC-6.2-10` | det+agt · E | — |
| REQ-LE-111 | §6.2 | adopted | R8.12 | `AC-6.2-11` | det · E | — |
| REQ-LE-112 | §6.2 | adopted | R8.12 | `AC-6.2-12` | det · E | — |
| REQ-LE-113 | §6.2 | adopted | R8.12 | `AC-6.2-13` | det · E | — |
| REQ-LE-114 | §6.2 | adopted | R8.12 | `AC-6.2-14` | det · E | — |
| REQ-LE-115 | §6.3 | adopted | R8.12 | `AC-6.3-1` | det · E | — |
| REQ-LE-116 | §6.3 | adopted | R8.12 | `AC-6.3-2` | det · E | — |
| REQ-LE-117 | §6.3 | adopted | R8.12 | `AC-6.3-3` | det · E | — |
| REQ-LE-118 | §6.3 | adopted | R8.12 | `AC-6.3-4` | det · E | — |
| REQ-LE-119 | §6.3 | adopted | R8.12 | `AC-6.3-5` | det · E | — |
| REQ-LE-120 | §6.3 | adopted | R8.12 | `AC-6.3-6` | det · E | — |
| REQ-LE-121 | §6.3 | adopted | R8.12 | `AC-6.3-7` | det · E | R8.32 · det · E |
| REQ-LE-122 | §6.3 | adopted | R8.12 | `AC-6.3-8` | det · E | — |
| REQ-LE-123 | §6.3 | adopted | R8.12 | `AC-6.3-9` | det · E | HUMAN-H24 · agt · P; R8.33 · det · P |
| REQ-LE-124 | §6.3 | adopted | R8.12 | `AC-6.3-10` | det · E | — |
| REQ-LE-125 | §6.4 | adopted | R8.32 | `AC-6.4-1` | det+agt · P | — |
| REQ-LE-126 | §6.4 | adopted | R8.32 | `AC-6.4-2` | det · E | — |
| REQ-LE-127 | §6.4 | adopted | R8.32 | `AC-6.4-3` | det · E | HUMAN-H24 · agt · P |
| REQ-LE-128 | §6.4 | adopted | R8.29 | `AC-6.4-4` | det · E | — |
| REQ-LE-129 | §6.4 | adopted (alias of REQ-LC-206) — v0.1 merged-with (RV-11) | R8.29 | `AC-6.4-5` | det · E | — |
| REQ-LE-130 | §6.4 | adopted | R8.32 | `AC-6.4-6` | det · E | — |
| REQ-LE-131 | §6.4 | adopted | R8.32 | `AC-6.4-7` | det · P | — |
| REQ-LE-132 | §6.4 | adopted | R8.32 | `AC-6.4-8` | det · E | — |
| REQ-LE-133 | §6.4 | adopted | R8.32 | `AC-6.4-9` | det · P | — |
| REQ-LE-134 | §6.4 | adopted | GATE-G45 | `AC-6.4-10` | det+agt · E | — |
| REQ-LE-135 | §6.4 | adopted | GATE-G45 | `AC-6.4-11` | det+agt · E | — |
| REQ-LE-136 | §6.4 | adopted | R8.32 | `AC-6.4-12` | agt · D | — |
| REQ-LE-137 | §6.5 | adopted | HUMAN-H25 | `AC-6.5-1` | agt · P | — |
| REQ-LE-138 | §6.5 | adopted | GATE-G40 | `AC-6.5-2` | det · E | — |
| REQ-LE-139 | §6.5 | adopted | GATE-G45 | `AC-6.5-3` | det · E | — |
| REQ-LE-140 | §6.5 | adopted | R8.33 | `AC-6.5-4` | det · E | — |
| REQ-LE-141 | §6.5 | adopted (alias of REQ-LD-155) | R8.25 | `AC-6.5-5` | det · E | R8.27 · det · P |
| REQ-LE-142 | §6.5 | adopted | HUMAN-H25 | `AC-6.5-6` | det+agt · P | — |
| REQ-LE-143 | §6.5 | adopted | R8.29 | `AC-6.5-7` | det · E | R8.33 · det · E |
| REQ-LE-144 | §6.5 | adopted | HUMAN-H25 | `AC-6.5-8` | agt · P | — |
| REQ-LE-145 | §6.5 | adopted | R8.29 | `AC-6.5-9` | det · E | — |
| REQ-LE-146 | §6.5 | adopted | R8.33 | `AC-6.5-10` | det · E | — |
| REQ-LE-147 | §6.5 | adopted | R8.33 | `AC-6.5-11` | agt · D | — |
| REQ-LE-148 | §6.5 | adopted | GATE-G40 | `AC-6.5-12` | det · E | — |
| REQ-LH-001 | §7.10 | adopted | GATE-G40 (O1) | `AC-7.10-1` | det · E | — |
| REQ-LH-002 | §7.10 | adopted | GATE-G40 (O1) | `AC-7.10-2` | det+agt · E | — |
| REQ-LH-003 | §7.10 | adopted | R8.1 (O1) | `AC-7.10-3` | det · E | — |
| REQ-LH-004 | §7.10 | adopted | R8.1 (O1) | `AC-7.10-4` | det · E | — |
| REQ-LH-005 | §7.10 | adopted | R8.1 (O1) | `AC-7.10-5` | det · E | — |
| REQ-LH-006 | §7.10 | adopted | R8.1 (O1) | `AC-7.10-6` | det · E | — |
| REQ-LH-007 | §7.10 | adopted | GATE-G40 (O1) | `AC-7.10-7` | det+agt · E | — |
| REQ-LH-008 | §7.10 | adopted | CAP8.1 (O1; O2 RV-18) | `AC-7.10-8` | det · E | — |
| REQ-LH-009 | §7.10 | adopted | CAP8.1 (O1; O2 RV-18) | `AC-7.10-9` | det · E | — |
| REQ-LH-010 | §7.10 | adopted | GATE-G40 (O1) | `AC-7.10-10` | det · E | — |
| REQ-LH-011 | §7.10 | adopted | GATE-G40 (O1) | `AC-7.10-11` | det · E | — |
| REQ-LH-012 | §7.10 | adopted | R8.1 (O1) | `AC-7.10-12` | det · E | — |
| REQ-LH-013 | §7.10 | adopted | GATE-G46 (O1) | `AC-7.10-13` | det · E | — |
| REQ-LH-014 | §7.10 | adopted | CAP8.2 (O1; O2 RV-18) | `AC-7.10-14` | det · E | — |
| REQ-LH-015 | §7.10 | adopted | HUMAN-H28 (O1) | `AC-7.10-15` | det · P | — |
| REQ-LH-016 | §7.10 | adopted | GATE-G45 (O1) | `AC-7.10-16` | agt · D | — |
| REQ-LH-017 | §7.10 | adopted | R8.33 (O1) | `AC-7.10-17` | det · E | — |
| REQ-LH-018 | §7.10 | adopted | GATE-G48 (O1) | `AC-7.10-18` | det · E | — |
| REQ-LH-019 | §7.10 | adopted | R8.32 (O1) | `AC-7.10-19` | det · E | — |
| REQ-LH-020 | §7.10 | adopted | R8.30 (O1) | `AC-7.10-20` | det+agt · E | — |
| REQ-LH-021 | §7.10 | adopted | R8.9 (O1) | `AC-7.10-21` | det · E | — |
| REQ-LH-022 | §7.10 | adopted | R8.11 (O1) | `AC-7.10-22` | det · E | — |
| REQ-LH-023 | §7.10 | adopted | R8.7 (O1) | `AC-7.10-23` | det · E | R8.19 · det · E |
| REQ-LH-024 | §7.10 | adopted | GATE-G40 (O1) | `AC-7.10-24` | det · E | — |
| REQ-LH-025 | §7.10 | adopted | CAP8.1 (O1; O2 RV-18) | `AC-7.10-25` | det · E | — |
| REQ-LH-026 | §7.10 | adopted | R8.1 (O1) | `AC-7.10-26` | det · E | — |
| REQ-LH-027 | §7.10 | adopted | GATE-G40 (O1) | `AC-7.10-27` | det+agt · E | — |
| REQ-LH-028 | §7.10 | adopted | CAP8.1 (O1) | `AC-7.10-28` | det · E | — |
| REQ-LH-029 | §7.10 | adopted | R8.32 (O1) | `AC-7.10-29` | agt · D | — |
| REQ-LH-030 | §7.10 | adopted | R8.31 (O1) | `AC-7.10-30` | det · E | — |
| REQ-LH-031 | §7.10 | adopted | R8.33 (O1) | `AC-7.10-31` | agt · D | — |
| REQ-LH-032 | §7.10 | adopted | GATE-G40 (O1) | `AC-7.10-32` | det · E | — |
| REQ-LH-033 | §7.10 | adopted | CAP8.1 (O1; O2 RV-18) | `AC-7.10-33` | det · P | — |
| REQ-LH-034 | §7.10 | adopted | R8.9 (O1) | `AC-7.10-34` | det · E | — |
| REQ-LH-035 | §7.10 | adopted | GATE-G42 (O1) | `AC-7.10-35` | det+agt · E | — |
| REQ-LH-036 | §7.10 | adopted | GATE-G40 (O1) | `AC-7.10-36` | det · E | — |
| REQ-LH-037 | §7.10 | adopted | CAP8.2 (O1) | `AC-7.10-37` | det · E | — |
| REQ-LH-038 | §7.10 | adopted | R8.30 (O1) | `AC-7.10-38` | det · E | — |
| REQ-LH-039 | §7.10 | adopted | R8.30 (O1) | `AC-7.10-39` | det · E | — |
| REQ-LH-040 | §7.10 | adopted | GATE-G44 (O1) | `AC-7.10-40` | det+agt · E | — |
| REQ-LH-041 | §7.10 | adopted | R8.5 (O1) | `AC-7.10-41` | det · E | — |
| REQ-LH-042 | §7.10 | adopted | R8.27 (O1) | `AC-7.10-42` | det · P | — |
| REQ-LH-043 | §7.10 | adopted | R8.36 (O1) | `AC-7.10-43` | det · E | — |
| REQ-LH-044 | §7.10 | adopted | R8.12 (O1) | `AC-7.10-44` | det · E | — |
| REQ-LH-045 | §7.10 | adopted | R8.32 (O1) | `AC-7.10-45` | det · E | — |
| REQ-LH-046 | §7.10 | adopted | GATE-G40 (O1) | `AC-7.10-46` | det · E | — |
| REQ-LH-047 | §7.10 | adopted | HUMAN-H22 (O1) | `AC-7.10-47` | det · E | — |
| REQ-LH-048 | §7.10 | adopted | CAP8.1 (O1) | `AC-7.10-48` | det · E | — |

<a id="appendix-b"></a>
## Appendix B — Claims register

The launch claims register of note 43, ratified with this spec and updated for Q-L9 (test-outcome wording; strict REQ-XF-021 precision — whole percents and points wherever an interval governs; packet values verbatim where quoted as values), Q-L13 (spend per round plus a range) and Q-L25 (no level for P2's interval). Every later number comes from here (REQ-LA-001, RI-02); R8.12 commits `scripts/claims/register.json` (`hh-claims-register/1`) generated from this appendix with a test that the two agree (C-31, REQ-LA-018, REQ-LE-116). **The numerals shown are the expected outputs of the registered sentences (§3.2); the generated sentence governs** and the JSON references the sentence registry instead of copying numbers. Packet paths are under `docs/build/reports/` unless shown in full. **Y** = may be stated publicly in the given form; **Y-label** = only with the named labels adjacent; **N** = do not state.

### B.1 Result claims (CL rows)

| id | public sentence (as ratified) | packet path · JSON pointer(s) | verbatim class / disposition token | mandatory labels | spec language constraints | may state | change vs note 43 |
|---|---|---|---|---|---|---|---|
| CL-01 | "Every result below is recomputable from committed, hash-pinned records." | publication records `docs/results/publication/phase-{1,2,3,4}-*.json` `/inputs/*/sha256` | `labels.evidence_class: "recorded execution"`, `outside_verified: false` | "internal record — not outside-verified" | no `live-executed` without `hh-live-evidence/1` (§1.3) | Y-label (after GATE-G43's superseding records correct the malformed pin, note 49 F3) | pin correction route (C-22) |
| CL-02 | "Phase 1: the runner replayed the TB-core 0.1.1 execution surface with an oracle (gold-script) participant: 30 of 30 tasks agreed directionally with a reference runner. It does not test agent quality." | `docs/results/phase1-execution-surface-replay.md` §Results, bounds 1–13 | "recorded execution — internal record; not outside-verified" | bounds 1, 7, 11 (non-HH reference runner; efficacy 0 by construction; edition 0.1.1) | `check-position.sh` pins bounds text; never "parity verified" | Y-label | unchanged |
| CL-03 | "Phase 2 ran three agent harnesses — mini-swe-agent 2.4.6, Pi 0.52.3 and Claude Code 2.1.50 — on the open model glm-5.3-flash (via Ollama Cloud, reasoning effort high) on 10 held-out Terminal-Bench 2.1 tasks, 5 attempts each (150 trials)." | `2026-11-20-fp-w4x-results-p2-fp-frozen.json` `/harnesses/*/counts/served`, `/tranche`; effort `2026-11-10-fp-prereg.json` `/effort/value` | `executed{adr-0453}` | `hosted_participant`, `allowlisted_network`, `finite_manifest_scope`, `hf_context`, `not_leaderboard_comparable`, `internal_record` | "these 10 tasks", never "TB 2.1" (REQ-XD-003) | Y-label | unchanged |
| CL-04 | "Success rates: mini-swe-agent 58% (finite-manifest interval 47–65%), Pi 62% (50–67%), Claude Code 60% (49–65%)." | P2 `/harnesses/{mini-swe-agent,pi,claude-code}/theta/ppm`, `/theta/interval/{lo,hi}_ppm` | `executed{adr-0453}`; interval kind `fm` | same six labels; θ label "finite-manifest rate over the 10-task tranche … not outside-verified" | no rank numerals, no "best" highlight (§9.2) | Y-label | strict precision (Q-L9); no interval level for P2 (Q-L25) |
| CL-05 | "The pre-registered Holm test separated neither Pi nor Claude Code from mini-swe-agent (adjusted p = 1 for both; Pi +4 points, Claude Code +2 points); this does not show that they perform alike. The test was pre-registered as a pipeline demonstration with near-zero power." | P2 `/harnesses/{pi,claude-code}/delta_vs_ref/{ppm,p_raw_ppm,p_holm_ppm,separated}`, `/family` | Holm family `P2-FP` not rejected | "the 95% interval of difference covers 0 is not equivalence evidence"; "pipeline demonstration; confirmatory test pre-stated as near-zero power" (§10.1.3) | banned: "tie", "tied", "equivalent", "as good as" (§1.3); no Δ interval (none in packet, F2) | Y-label | Q-L9 test-outcome wording (REQ-LB-137; C-07); "no difference" is site-banned |
| CL-06 | "All 5 attempts succeeded on 40 % / 40 % / 50 % of tasks (pass^5), and at least one succeeded on 90 % / 70 % / 80 % (pass@5) for mini-swe-agent / Pi / Claude Code." | P2 `/harnesses/*/pass_at/{all_ppm,any_ppm}` | descriptive | "pass^k / pass@k over the tranche's k=5 repeats" | descriptive only (§6.11) | Y-label | unchanged |
| CL-07 | "Per-task results (table)." | outcome records `2026-11-19-fp-w4-outcomes.json` `/slots/*`, `2026-11-20-fp-w4x-outcomes.json` `/slots/*`; ≡ P2 `/harnesses/*/theta/seed_material` `cells` in lexicographic task order (F4) | descriptive | per-task grid row of §6.11 | must be generated from records, with the F4 regression test | Y-label | unchanged |
| CL-08 | "69 automated integrity flags on Pi and Claude Code trials (34 on successful trials) were all cleared in operator review; none was confirmed. Mini-swe-agent's 32 flags were cleared in a separate delegated review." | P2 `/review/*`, `/harnesses/*/integrity`; `docs/build/readouts/HUMAN-H20.md`; `2026-11-19-fp-w4-flagged-review.json` `/delegation` | `69 of 69 cleared — operator mass ruling` | "the confirmed count is a minimum" | name the review form (F3) | Y-label | unchanged |
| CL-09 | "Model cost per trial for mini-swe-agent was $0.052 ($0.090 per solved task, model spend only). Pi and Claude Code are unmetered: their streaming responses carried no usage data." | P2 `/harnesses/mini-swe-agent/cost/per_trial/micros`, `/cost/per_solve/micros`; `/harnesses/{pi,claude-code}/cost/per_trial/basis` | `w4_measured_mean`; `w4x_unmetered` | "descriptive; model spend only" | never "$0" for Pi/CC (packet basis text) | Y-label | unchanged |
| CL-10 | "Phase 3: the HarnessHarness-native HIR version of mini-swe-agent passed a request-level conformance gate on 8 recorded sequences — a precondition, not evidence of parity. The planned verdict-level parity test produced no result: the native side's grading step failed on all 50 trials." | `l1/2026-11-18-fp-ws1-l1-conformance.json` `/result`, `/label`, `/legs`; `2026-11-20-fp-w4x-results-p3-l2-frozen.json` `/verdict`, `/kl_report/h_scored_n` | L1 `pass`; L2 `unavailable{h_side_verdicts_absent}` | L1 "L1 precondition gate — not parity evidence"; L2 label | never "HIR reproduces mini-swe-agent" | Y-label | unchanged |
| CL-11 | "Phase 4 first pass: one variant (V5, reasoning replay dropped) scored 40% (interval 34–52%). Its planned comparison with the native baseline is unavailable because the baseline produced no graded results." | `2026-11-20-fp-w4x-results-p4-fp-frozen.json` `/harnesses/v5/theta`, `/harnesses/v5/delta_vs_ref`, `/family/members/0/disposition` | `executed{adr-0453}`; contrast `unavailable{h_side_verdicts_absent}` | six first-pass labels | §8.8 first-pass form only if a contrast existed; none does | Y-label | strict precision (Q-L9); level wording per REQ-LB-105 |
| CL-12 | "Exploration (11 development tasks, 7 single-factor configuration changes run; 2 more withheld as inert): lowering reasoning effort from high to low had the highest estimated gain, +4.5 points. This estimate was selected from the same data and was expected to be optimistic by about 3–10 points." | `2026-11-28-fp-p4c-confirmation-completion.json` `/claims/statement_exploratory`; `2026-11-24-fp-p4x-selection.json` `/outcome/members/0/delta_ppm` | "selected from the same data; estimate is exploratory" | §8.8 statement 1 verbatim alongside | §8.8 two-statement form; the plain sentence restates and never replaces the verbatim statement (Q-L3, REQ-XD-222) | Y-label | "+4.5 points" until the exploration record is pinned at GATE-G43 (Q-L32); the registry then renders it at its interval's decimals ("+5"); the generated sentence governs |
| CL-13 | "Held-out confirmation (37 tasks, 5 attempts per arm, 370 trials, pre-registered): not confirmed. Success was 47% at high effort vs 46% at low effort, a difference of −1 point (95% credible interval −7 to +6), Holm-adjusted p = 1." | completion `/estimand/arms/{0,1}/theta_ppm`, `/estimand/contrast/members/0/{delta_ppm,fm_interval,adjusted_p_ppm,disposition}`, `/claims/statement_confirmatory` | "not confirmed; interval includes 0" | `baseline_label`, `finite_manifest_scope`, `ofat_caveat`, `catalog_window`; post-hoc completion (GATE-G39) | §8.8 statement 2 verbatim; banned "best/optimal/winning configuration", "tuned to"; "improves" only with Holm p < .05 | Y-label | strict precision and test-outcome wording (Q-L9; C-08) |
| CL-14 | "This result is an amended completion: 3 of the 370 trials could not be graded in the original run (recorded 2026-11-26 as inconclusive) and were re-run on 2026-11-28 under a separately authorized completion window. The original record is unchanged; the completion is labelled post-hoc. The original run had already bounded the difference to between −1.1 and +0.5 points." | `2026-11-26-fp-p4c-confirmation.json` `/dispositions`, `/population/unresolved_members`, `/estimand/contrast/members/0/bound_ppm`; `2026-11-28-fp-p4c-completion-authorization.json` `/note`; `docs/build/readouts/GATE-G39.md` | `inconclusive{unresolved_cell}` → "not confirmed; interval includes 0" | "post-hoc completion (GATE-G39); the executed packet is never rewritten" (from a committed pointer, F13) | completion first, executed record beneath as history (W1-4) | Y-label | unchanged; the bound is at its own D-2 decimals (1) |
| CL-15 | "Low effort used 40% less recorded model spend per trial ($0.034 vs $0.057). This is descriptive: no cost claim was pre-registered, the per-trial figures are approximate, and it does not show that accuracy was unchanged." | completion `/claims/cost/rows/{0,1}/per_executed_slot_micros`, `/claims/cost/label` | "descriptive — per-level cost … carry no confirmatory claim; no admitted method (Q-X44; REQ-XD-224)" | cost label; "model spend only" | banned: "same accuracy", "no worse", "for free" (REQ-XD-224) | Y-label | Q-L9 ("40% lower recorded model spend per trial, descriptive"); D-9 `rel_change`; D-2 `usd` |
| CL-16 | "Before spending, two of the declared knobs (command timeout, output truncation) were predicted to act on fewer than 25 % of runs and were withheld; dropping reasoning replay was predicted to act on 26 %." | `2026-11-26-fp-p4-activation-refold.json` `/levels/*` | `withheld{inert_predicted}`, `admitted{forecast_ok}` | "activation share — not an outcome" | needs a publication pin first (F14) | N until GATE-G43 pins the refold (Q-L24) | pin route |
| CL-17 | "Spend by round, each row with its basis (billed / WAL-authoritative / metered / settled_discrepant / estimate), plus a range total." (amounts generated by K7 from `hh-spend-summary/1`; the note's candidate figures — Round 6 about $56–58, of which $31.89 was the first pass as accepted at GATE-G32; Round 7 about $73.7, model $38.53 measured, compute $35.15 estimated — are research values the rollup regenerates) | F15 table: `docs/build/readouts/GATE-G32.md`, `HUMAN-H21.md`, `PHASE_SPEND.jsonl` rows, settlement records | mixed: billed / WAL-authoritative / settled_discrepant / estimate | "compute is a rate-card estimate; GCP billing unavailable" | never present $68.83 as a round total (F15) | N until GATE-G43 pins the `spend` unit (REQ-LA-010) | Q-L13 per-round + range |
| CL-18 | "Phase 2 used the same three harnesses and model as part of the HF harness leaderboard, but it is not a replication of the board: the serving setup, network, attempts and harness versions differ." | P2 `/labels/hf_context`, `/labels/not_leaderboard_comparable`; spec §1.3, REQ-XC-014 | label | `hf_context` | "replication" banned for HF (Q-X12); HF figures only as labelled external context | Y-label | unchanged |
| CL-19 | Any HF-board figure beside HH figures. | must come from the A2 `hh-external-reference/1` record, never from the audit's table | — | "external reference — different serving setup …; not an HH measurement" | REQ-XC-014 | N until the A2 record is committed and GATE-G43 pins the `external` unit | pin route (C-01) |

### B.2 Do-not-claim list (note 43, updated)

1. Any ranking, winner or "best" harness or configuration (spec §1.3, §8.8 banned phrases). The P2 `leader_id` is "exploratory; leader selected from the same data".
2. That mini-swe-agent, Pi and Claude Code are "tied", "equivalent", "equally good" or "statistically tied" (§1.3 no equivalence wording; F2). The allowed form is CL-05 as updated (Q-L9).
3. Any interval on P2's Δ, or rendering `leader_group.diff_interval` as a difference interval (F2).
4. "Confirmed −0.5 pp" or any confirmed effect from P4-C (CL-13 disposition).
5. "Low effort is as accurate", "same accuracy", "no worse", or a confirmatory cost saving (REQ-XD-224; F17).
6. That the winner's-curse shrinkage is demonstrated. The data are consistent with the pre-registered optimism (+3 to +10 pp), but the exploration and confirmation are on different task sets with a post-hoc completion. The allowed form, updated: "did not hold up on held-out tasks, as the design warned" (REQ-LB-228; "replicat*" is plain-banned, note 48 F21; C-33).
7. Verdict-level parity of the HIR port, or "HIR reproduces mini-swe-agent" (F8). L1 is "not parity evidence".
8. Calling the P4-C baseline "mini-swe-agent" without "HH-native HIR configuration … parity untested" (F10).
9. "$0" cost for Pi or Claude Code (F5), or any Pi vs Claude Code cost comparison.
10. "The whole first pass cost under $100" without its scope, $68.83 as a round or total figure, or any "billed" compute figure (F15).
11. Leaderboard comparability, a Terminal-Bench score, or "TB 2.1 accuracy" (`not_leaderboard_comparable`; REQ-XD-003).
12. That the HF comparison is a replication, or that HH's absolute numbers reflect glm-5.3-flash's or the harnesses' capability under HF's setup (Q-X12; REQ-XC-014).
13. `live-executed`, `staging-verified`, outside-verified or production-ready for any result (labels; AGENTS gotcha 5).
14. Served-model identity beyond the catalog name ("catalog identity reported, not fingerprinted").
15. Unpublished records (R7.9 refold, exploration per-level figures beyond §8.8 statement 1, cross-window comparisons like F19) until a publication record pins them.
16. Any form banned by Q-L9 or the kit lexicon (note 56 F5, verbatim): rankings or "best"; "tie(d)", "equivalent", "no difference", "same accuracy", "no worse", "as accurate"; "confirmed −0.5"; "winner" or "winner's curse"; "replicat*" for the HF relation; "every call receipted"; HIR verdict-level parity; "$0" for Pi/CC; "$68.83" as a round total; "diverges from HF"; "900 s verifier cap"/"rc −15 timeouts" as causes; "slow serving"; any unpinned record (R7.9 refold until pinned, F19 cross-window counts); `live-executed`, `staging-verified`, production-ready; served-model identity beyond the catalog name; describing the `hf_` event as a credential exposure.

### B.3 Kit claim table (note 56 F5, verbatim)

The K rows are the only result statements the launch kit may carry; the note's "B2 OQ-2(a)" is Q-L9's "strict". Each K row is rendered from the registered full or `@short` sentence (REQ-LE-114); **K rows are descriptive and the generated sentence governs**. **Resolutions (O2; the table stays verbatim).** K8: the kit is built after GATE-G43 pins the exploration record, so K8 renders CL-12's generated sentence ("+5 points" at strict precision), with the fixed caption "rounded to whole points; the recorded statement reads +4.5" wherever the byte-exact §8.8 statement 1 sits beside it (RV-21; per Q-L71). K11: the order and unit follow CL-15 and Q-L9 — "($0.034 vs $0.057) per trial" (RV-21).

| K | statement (approved form; numerals as the site renders them under B2 OQ-2(a)) | CL | stateable | mandatory adjacent caveat (short) |
|---|---|---|---|---|
| K1 | What it is: a Rust runtime and lab where the harness is a typed, swappable variable; runs are recorded and verifiable; "not a leaderboard" | CL-01 basis | now | "internal records, not outside-verified" when any result follows |
| K2 | P2 setup: mini-swe-agent 2.4.6, Pi 0.52.3, Claude Code 2.1.50 on glm-5.3-flash via Ollama Cloud (effort high), 10 held-out Terminal-Bench 2.1 tasks, 5 attempts each | CL-03 | now | "these 10 tasks" — never "TB 2.1 accuracy" |
| K3 | P2 rates 58% / 62% / 60% (finite-manifest intervals 47–65%, 50–67%, 49–65%) — no "95%" | CL-04 | now | "small first pass" |
| K4 | "The pre-registered Holm test separated neither Pi nor Claude Code from mini-swe-agent (adjusted p = 1 for both); planned with near-zero power, so this does not show they perform alike" | CL-05 | now | the power clause itself |
| K5 | Same harness trio and model as part of the HF Harness Leaderboard, on 10 of the same tasks; not a re-run of the board | CL-18 | now | "different serving setup, network, attempts and versions" |
| K6 | HF matched-task figures (from `hh-external-reference/1` only) | CL-19 | after GATE-LP1 | "external reference — different serving setup, 3 attempts, HF's harness versions; not an HH measurement" (REQ-LA-110) |
| K7 | Ranked candidate causes of the lower absolute level (agent network restriction; a Pi crash scored as fail; small-sample noise; …) | A3 `hh-gap-analysis/1` | after GATE-LP1 | "descriptive; not causal" (REQ-LA-208); diagnostic `pending{operator_spend_gate}` unless GATE-LP2 |
| K8 | Exploration +4.5 points for low effort, selected from the same data and expected to be optimistic | CL-12 | now | "exploratory" |
| K9 | Held-out (37 tasks, 370 trials, pre-registered): not confirmed; 47% vs 46%, −1 point (95% credible −7 to +6) | CL-13 | now | "not confirmed"; baseline named per REQ-LA-009 after GATE-LP1 pins levels-gen3, "the baseline" until then |
| K10 | Amended completion, labelled post-hoc; the original record is unchanged | CL-14 | now | — (it is the caveat) |
| K11 | Low effort used about 40% less recorded model spend per attempt ($0.057 vs $0.034); descriptive; does not show accuracy was unchanged | CL-15 | now | "descriptive" |
| K12 | Pi and Claude Code cost: not metered (never "$0") | CL-09 | now | — |
| K13 | Spend by round with its basis column and a range total | CL-17 | after GATE-LP1 (`spend` unit) | "compute is a rate-card estimate" |

### B.4 Non-result facts (NR rows)

Non-result numerals (REQ-LE-111) resolve to `NR-*` rows of `scripts/claims/register.json`, each citing a committed dated record; ids are allocated by R8.12 when its record exists. None may be stated before its record lands.

| category | governing record (owner) | rule |
|---|---|---|
| crate and workspace counts (50 publishable, 55 members) | release record and `cargo metadata` read (R8.26, R8.27) | REQ-LD-024, REQ-LD-045 |
| line census | committed dated census record with the src/tests split (R8.12) | never a headline (Q-L64) |
| clone sizes and clone paths | clone-timing record (R8.29) | REQ-LE-014 |
| build-time ranges | clone-timing record (R8.29); interim note 52 F5 samples | ranges bracket medians; no "5 minutes" for a source build (C-26, REQ-LE-129) |
| release assets | v0.2.0 release record (R8.27) | three binaries (Q-L14); `SHA256SUMS` |


<a id="appendix-c"></a>
## Appendix C — Research index

Inputs with sha256 at synthesis (2026-11-29; the ledger, the outline trace and note 58 re-read at O2 from commit `d2246337`, the ledger's §Q unchanged since O1). "Rows covered" is the ledger row; the requirement range lists the ids each note defines (gaps per §0.3).

| input | path | sha256 |
|---|---|---|
| founding brief | [launch-brief.md](launch-brief.md) | `4e9cca9baf07298c88a064355f174e9fe74eccd8fecd9866dbc7cdb4851619b4` |
| research ledger (at O2, commit `d2246337`; v0.1 synthesized from working-tree `1ef32750449778e6c0290e73dc7bcffcd5164d15fbf18586c5db9b2fd129f638`) | [launch-research-ledger.md](launch-research-ledger.md) | `2eb183a9453629f2e85d69950c6db75302c19fb752e7c8aea7f0d1d84d2076d4` |
| outline trace (at O2, commit `d2246337`; v0.1 from `853a5708a9fe4154a59f20eb6dca7b491c62e133e199c571979b62004b607c5a`) | [launch-OUTLINE_TRACE.md](launch-OUTLINE_TRACE.md) | `89be9f8d90944d171c13073314640920ac7738d181074a8a147335cbcbf912d4` |
| note conventions | [research/CONVENTIONS.md](research/CONVENTIONS.md) | `49af79632fe1d60a4e66f18ea2c6d73575f5428583400b7458cb4f1175079762` |

| note | row covered | path | sha256 | findings | requirements defined |
|---|---|---|---|---|---|
| 43 | A1 | [43_results-inventory.md](research/43_results-inventory.md) | `faf725a5a321b1fcfc357e0debe5976b52a400f817b0478a426f8ae2ec7bd39f` | 19 | REQ-LA-001…018 (18) |
| 44 | A2 | [44_hf-board-reference.md](research/44_hf-board-reference.md) | `68f540575a56648424187fa2069c80b6c5ec5b26dda82ce4006050184e9a0b25` | 14 | REQ-LA-101…116 (16) |
| 45 | A3 | [45_gap-diagnosis-design.md](design/45_gap-diagnosis-design.md) | `8851b7c08182f423c69601a0db91591a1de0d69fe6e9609e326e05b0aa4abc4a` | 15 | REQ-LA-201…230 (30) |
| 46 | B1 | [46_site-anatomy.md](research/46_site-anatomy.md) | `9e0ed2c69629ca7d28edf8cb126f94ff54c1a5b1fedb70807b030aa23b22d4c2` | 26 | REQ-LB-001…026 (26) |
| 47 | B2 | [47_plain-language-layer.md](design/47_plain-language-layer.md) | `8f628f01e563b2df3f2276c7333e8f642eccbf467d248733d532f36ad7347f74` | 16 | REQ-LB-101…138 (38) |
| 48 | B3 | [48_site-visual-design.md](design/48_site-visual-design.md) | `cadd2039498e530437cd8ee80e4bfa13eb4a4d7b781a65bc3b0aaa7c1ee05e4c` | 22 | REQ-LB-201…251 (51) |
| 49 | B4 | [49_site-data-publication.md](design/49_site-data-publication.md) | `f376551bbb0899e64862b11252ff71e0c60bc6f7d5cb4aff9e364bf9eb9212f3` | 20 | REQ-LB-301…343 (43) |
| 50 | C1 | [50_docs-inventory.md](research/50_docs-inventory.md) | `8e8ce98db079b883df73902ebbc79cccdceae2afbd0126e5e4c3e26a1b14882d` | 21 | REQ-LC-001…028 (28) |
| 51 | C2 | [51_docs-ia-moves.md](design/51_docs-ia-moves.md) | `9e916f5fdee0c9c6abd135537a9bff1b4958f9f22ff8f9e8012ad17b3d6668de` | 15 | REQ-LC-101…125 (25) |
| 52 | C3 | [52_reader-docs-design.md](design/52_reader-docs-design.md) | `20409c73cb5c43039c69045d58d0304e7cfbba5b1325a91691d1e250609a8d82` | 15 | REQ-LC-201…258 (58) |
| 53 | D1 | [53_cli-release-ground-truth.md](research/53_cli-release-ground-truth.md) | `533782ccec92d4fa0c2e7bec0e709a13df9abb9d028c14d8bc79697c18c01850` | 18 | REQ-LD-001…045 (30) |
| 54 | D2 | [54_cli-release-design.md](design/54_cli-release-design.md) | `af46dbb3cb3bb693686417fbfc1abd08307fb3729b3ef64e0daf940a19088f73` | 21 | REQ-LD-101…170 (45) |
| 55 | E1 | [55_security-legal-preflight.md](research/55_security-legal-preflight.md) | `b9dfa99ee07976f29e6e1a6a03efc3bd7539c9191ec5acd7b96d289c2ecd83f5` | 15 | REQ-LE-001…018 (18) |
| 56 | E2 | [56_launch-kit-design.md](design/56_launch-kit-design.md) | `dc28a3baf03e420b048458587ec8fec6cc0cee3f5c9f14c2649c631e15a0ba03` | 22 | REQ-LE-101…148 (48) |
| 57 | H1 | [57_launch-program-plan.md](design/57_launch-program-plan.md) | `4230df80a547da5de5072963d4ef3ff884b68861429e35ff618a86acdfa43456` | 10 | REQ-LH-001…048 (48) |
| 58 | O2 | [58_launch-spec-review.md](design/58_launch-spec-review.md) | `31357e6298bfd549eaddaf0a4d02767850a641c493437141ff84a6a03e969022` | 25 (RV-01…RV-25) | none (review; dispositions in Appendix E) |


<a id="appendix-d"></a>
## Appendix D — Outline-superset proof

Every obligation of the [outline trace](launch-OUTLINE_TRACE.md) maps to at least one section and, through note 57 Part 9, to the units that build it. None is de-scoped. The coordinator copies the status column into the outline trace as `mapped(<§>)`.

| OL | obligation (short) | spec sections | Round-8 units (note 57 Part 9) | status |
|---|---|---|---|---|
| OL-01 | robust, usable docs | §4.1, §4.2, §4.3; acceptance §6.4 | R8.6, R8.7, R8.19, R8.20, R8.24, R8.28, R8.31, DOC8.1 | mapped |
| OL-02 | visuals and diagrams | §3.3 (chart set, identity, review), §4.3 (diagram plan G1–G10) | R8.13, R8.14, R8.15, R8.17, R8.20 | mapped |
| OL-03 | where the results stand | §2.1, §3.2, §4.3 (status, write-up), Appendix B | R8.2, R8.10, R8.14, R8.19 (status), R8.28 (write-up) | mapped |
| OL-04 | HF subset presented honestly | §2.1 (framing), §2.2, §2.3, §3.3 (`/external/`, charts (a)/(b)/(i)/(k)), §4.3 (README HF paragraph, FAQ) | R8.16, R8.17, R8.10 (external sentences), R8.24 (README HF paragraph, FAQ) | mapped |
| OL-05 | hosted results complete, rigorous, beautiful | §3.1, §3.2, §3.3, §3.4 | R8.8–R8.18, GATE-G41, R8.22, GATE-G43, R8.23 | mapped |
| OL-06 | ready to share | §5.2 (repository acts), §6.1, §6.2, §6.4, §6.5, §7.3 | R8.27 (repository acts), R8.29, R8.32, GATE-G45, HUMAN-H25, R8.33 | mapped |
| OL-07 | decomposed and drivable by orchestrate-build | §0.3, §7.1, §7.2, §7.7, §7.8, §7.9, §7.10 | GATE-G40, R8.1, the Round-8 registration (O4) | mapped |
| OL-08 | reviewer handoff incorporated | §2.1 (framing ruling), §3.1 (provenance leg, `verbatim88`), §3.2, §6.1 (`hf_` correction) | R8.8 (provenance leg, LB-019), R8.10 (`verbatim88`), R8.2 (`hf_` correction) | mapped |
| OL-09 | P2 renders publicly | §3.1 (S1), §3.3 (`/phase-2/`), §3.4 (batch 1) | R8.8 (S1 minimal), R8.14, R8.17 (per-task), R8.23 | mapped |
| OL-10 | site defects S2–S12 repaired | §3.1 (S1–S12 table), §3.2 (S5), §3.3 (S9–S11), §3.4 (S8, S12) | R8.8 (S2, S3, S4, S6, S7), R8.11 (S5), R8.13/R8.14 (S9), R8.15 (S10, S11), R8.17 (S8), R8.21/R8.22 (S12) | mapped |
| OL-11 | external reference, $0 gap analysis, panel, ≤ $25 diagnostic behind a spend gate | §2.2, §2.3, §2.4, §3.3, §3.4, §7.3 (GATE-G46, GATE-G47), §7.5 | R8.16, R8.17, GATE-G43, R8.34, R8.35, GATE-G46, R8.36, R8.37, GATE-G47, R8.38 | mapped |
| OL-12 | plain-language layer by ADR; checkers extended | §3.2, §7.4 (ADR-0462 expected), Appendix F | R8.10 (ADR-0462 expected), R8.11 | mapped |
| OL-13 | reader-first README; pins honest | §4.1, §4.3 | R8.24 (+ R8.19 spine mutations, R8.27 release subsection, R8.29 ranges) | mapped |
| OL-14 | status restructured | §4.1, §4.3 | R8.19 (+ R8.27 availability, DOC8.1) | mapped |
| OL-15 | frozen corpus moved; `examples.md` | §4.2, §7.4 (ADR-0460 expected), Appendix F (relocation lines) | R8.6, R8.7, R8.30 | mapped |
| OL-16 | new reader docs | §4.3 | R8.19, R8.20, R8.24 (FAQ), R8.28 (reproduce) | mapped |
| OL-17 | CLI first-run fixes | §5.1, §5.2 | R8.4 | mapped |
| OL-18 | v0.2.0 with CHANGELOG, binaries, confirmed crates publish | §5.1, §5.2, §7.3 (GATE-G44) | R8.5, R8.25, R8.26, GATE-G44, R8.27 | mapped |
| OL-19 | repository and GitHub hygiene as agent-with-confirm | §5.2, §3.4 (dataset card), §7.3 | R8.25 (drafts), GATE-G44, R8.27; R8.21/R8.22 (dataset card) | mapped |
| OL-20 | security and legal pre-flight | §6.1, §3.4 (dataset acts) | R8.2, R8.3, R8.21, GATE-G42, R8.27 (GH-6), R8.32 (mirror scan) | mapped |
| OL-21 | launch kit | §6.2, Appendix B.3 | R8.29, HUMAN-H24 (courtesy note; day-0 operator texts traced, per Q-L73), HUMAN-H25 (operator posts) | mapped |
| OL-22 | final verification and GATE-LAUNCH | §6.4 (incl. §6.4.1 verbatim criterion), §7.3 (GATE-G45) | R8.29 (timing), R8.32, HUMAN-H24 (human reader, per Q-L70; operator-text trace for L-11, per Q-L73), GATE-G45, HUMAN-H25 (dating-only commit, per Q-L69) | mapped |
| OL-23 | claims register; every number traced | §2.1, §6.3, Appendix B | R8.12 (+ R8.10 sentences) | mapped |
| OL-24 | guardrails respected | §0, §1.2, §7.6 (RI-01…RI-16), §7.7, Appendix F, Appendix G, Appendix H | R8.1, RI-01…RI-16, GATE-G43/GATE-G47 batching, R8.3 | mapped |


<a id="appendix-e"></a>
## Appendix E — Review dispositions

The fresh-context adversarial review is [note 58](design/58_launch-spec-review.md) (ledger row O2; 25 findings, RV-01…RV-25). Every finding and every sub-item of a batch finding has a row here with an **accept / adapt / rebut / defer** disposition, its evidence and the change made. Every accept and adapt is folded into v0.2. A `defer → O3 (Q-Lnn)` finding needs an operator decision: its question is OPEN in §1.3, and its text is written under the agent recommendation, marked `(pending Q-Lnn)`. Restated rows carry `(per RV-nn)`. **Counts:** 41 rows — accept 30, adapt 5, rebut 0, defer 6 (six operator questions Q-L68…Q-L73). RV-02, RV-04, RV-11 and RV-19 are batch findings dispositioned as groups with itemized changes; RV-08, RV-10, RV-21 and RV-25 are split into sub-item rows. RV-10a is a partial rebuttal recorded as adapt.

| finding | section | disposition | evidence / change |
|---|---|---|---|
| RV-01 | §6.4.1 L-11; §7.3.2 HUMAN-H24/H25; §7.2.2 row 384; REQ-LE-123 | defer → O3 (Q-L73); resolved at O3 (§1.3) | Verified: L-11 is blocking, but the operator wrote the posts only in HUMAN-H25, after GATE-G45 (inherited from note 57 l.257). Text written under option (a), marked pending: HUMAN-H24 exit (4) (operator writes and traces the day-0 texts; trace committed as L-11 evidence); HUMAN-H25 re-traces changed and day-2 texts and R8.33 commits as-posted rows; REQ-LE-123 restated with verify legs HUMAN-H24 and R8.33; REQ-LE-103/104/105 gain HUMAN-H24 verify legs; §6.2, §6.4, §6.4.1 resolution note; chain row 384. |
| RV-02 | §0.5; Appendix A; listed rows | accept | Verified against §7.2.2 for each row; owners stay at Part 8.2. Build/verify legs (§0.5) added: REQ-LD-126 → R8.26 (real `--check-only`, C-09); REQ-LD-024 → R8.27 (crates.io API); REQ-LD-127 → R8.27 (publish log); REQ-LD-040/125 → R8.27 (`gh api …/license` on merged `main`, after HUMAN-H22; REQ-LH-007); REQ-LD-121 → R8.26 (real counts); REQ-LD-131 → R8.27 (REL-1 logs); REQ-LD-135 → R8.27 (release body); REQ-LB-016/332, REQ-LE-012 → R8.22 (DS-1 read-back, C-13); REQ-LD-155 → R8.27 (created issues); REQ-LC-254 → R8.27 + R8.29, REQ-LC-201 → R8.27, REQ-LC-212 → R8.27, REQ-LD-116 → R8.27, each restated per C-28; REQ-LH-023 → R8.19 (anchor leg, REQ-LC-243); REQ-LC-111 → R8.27 (post-merge GitHub check; adapted from "HUMAN-H22 readout" because an agent, not the operator, runs the check in the first row after the merge); REQ-LE-123 → HUMAN-H24/R8.33 (RV-01). The same class found during RV-03 was split too: REQ-LA-216/219/220/221/222/223/227/228, REQ-LB-333, REQ-LB-336, REQ-LC-028, REQ-LC-206, REQ-LD-022/028/044/124, REQ-LE-014/016/103/104/105/107/108/121/127/141/143. REQ-LH-026 gains the `verify_at` column; Appendix A gains a verify-leg column. |
| RV-03 | §0.5; every acceptance cell; Appendix A | accept | Re-derived every row's tag from its acceptance method under the rule now stated in §0.5 (scripted, `/tmp/hh-O2d/apply.py` + `edits_tags.py`; the diff reviewed row by row). No fixture, mutation or self-test keeps an R or P tag: R remains only on fold and window records (REQ-LA-229 and the R8.36/R8.37 verify legs). Changed tags are listed in E.1. The provisional-tag fallback was not needed. |
| RV-04 | REQ-LA-017, LA-011, LB-127, LB-201, LC-004, LC-111 | accept | Each re-read (REQ-LC-111: `docs/experiments-spec.md` has 19 `<a id>` anchors and no `req-xa-114`). Acceptance cells restated: REQ-LA-017 uses REQ-LB-104's integer goldens; REQ-LA-011 text and mutation use the 120-hex value (C-22); REQ-LB-127 checks ADR-0462 + manifest lines + unchanged frozen sha (C-10); REQ-LB-201 checks the F-01 manifest line; REQ-LC-004 cites note 52 F5 or R8.29; REQ-LC-111 tests `#s3`/`#s10-1`/`#s1` locally with the GitHub render moved to an R8.27 verify leg. |
| RV-05 | REQ-LA-103, REQ-LA-116 | accept | Q-L29 keeps raw CSVs out of the repository, so CI cannot re-ingest. Both rows restated per C-25: CI `derived: offline`; re-ingest `ingest: online-while-served` as a scratch agent act with `unavailable{pinned_bytes_not_served}`; tags det+agt · E. |
| RV-06 | §2.4.1; REQ-LA-004, REQ-LA-226; §2.4.3 | accept | Verified note 45 l.214 and Appendix B.2 item 16. A negative-template resolution is added in §2.4.1's preamble (quoted block untouched) for R8.35 to hash; REQ-LA-004 widened to GAP-DX1; REQ-LA-226 and §2.4.3 cite the resolved template. |
| RV-07 | REQ-LB-304, REQ-LB-301; §7.1 R8.23 | accept | Verified note 49 F13 (13 inputs; W4/W4x filed under phase-2; no P4-C window record) and note 48 l.579 (chart (b) needs the "P4-C r5c window"). REQ-LB-304 restated (R8.17 registers the window record(s) before R8.22); REQ-LB-301 and R8.23 read "13 + n". |
| RV-08a | REQ-LB-334 | accept | Q-L16 says "before any upload"; REQ-LB-334 now bars any upload or deletion before the GATE-G42 ruling. |
| RV-08b | GATE-G42; §3.4; AR-09; F-12; G.1; §1.2 C-13 | defer → O3 (Q-L68); resolved at O3 (§1.3) | DS-3 sequencing needs the operator. Text written under option (a), marked pending: DS-3 as a conditional act row of the GATE-G42 readout under DS-1's act contract, run by R8.22 before DS-0b. |
| RV-09 | REQ-LE-102, LE-105, LE-110; §6.2; §7.1 R8.29 | accept | Q-L67 names HN and X posts and replies; note 56 OQ-E2-1 recommended both channels. `x-thread.md` is a skeleton (no sentences); REQ-LE-102/110 cover every channel; REQ-LE-105's predicates apply to the operator's thread through `--surface` (HUMAN-H24 verify leg). |
| RV-10a | §2.4; §7.2.3 item 8; §7.7; REQ-LE-139 | adapt | Partly rebutted: Q-L63 answered OQ-E2-10, "Launch freeze length and exceptions (F15)", so the seven days are an operator decision and the no-experiment-window term is F15's (REQ-LE-140), which together put the DX1 window after day 7. Accepted for the rest: building the $0 machinery after the freeze is note 57 F9's design proposal, now labelled as such and ratified with §7; §7.7 attributes each freeze term (Q-L63, REQ-LE-140, Q-L26). |
| RV-10b | REQ-LD-042; §5.2 act-table resolutions; GATE-G44 | accept | Q-L52 is "Leave off until verified against the stacked chain-merge tooling". "Declined by decision" is replaced by `not_run{pending_chain_tooling_verification}` with owner and trigger, routed by CAP8.2 (token added to G.4). |
| RV-10c | REQ-LE-132; §6.4.1; GATE-G44 | defer → O3 (Q-L72); resolved at O3 (§1.3) | Q-L18 and Q-L62's confirmed split overlap on GH-6. Text written under option (a), marked pending: GH-6 evidenced under blocking L-8 and excluded from L-13's per-act decline. |
| RV-11 | REQ-LD-011, LE-129, LC-206, LC-028, LC-218, LC-236, LE-120, LE-126/127, LE-016/LD-152; §0.3; Appendix A | accept | Verified against §0.3 and note 57 Part 8.3. REQ-LD-011 and REQ-LE-129 merged-with → adopted (aliases of REQ-LC-206 that add predicates; owners stay R8.29); REQ-LD-011's interim numerals superseded-by(REQ-LE-129); its tag det+agt · D with the trace NR leg. REQ-LC-206 states the interim range and its R8.29 replacement (verify leg). REQ-LC-028 restated "from R8.2 on" (per REQ-LH-002). Alias records added on REQ-LC-218, LC-236, LE-120, LE-126, LE-127; REQ-LE-016 recorded as an adopted alias of REQ-LD-152 with an R8.27 verify leg. §0.3 and the Appendix A counts updated. |
| RV-12 | REQ-LH-030, LC-119, LC-010, LC-102; §1.2 C-06 | accept | Verified from Appendix H's scope and note 51's 424-link census (detector not re-run). REQ-LH-030 compares the detector against Appendix H plus the R8.6 and R8.30 machine-readable censuses; REQ-LC-119 records the launch-set census; the launch set's `permalink_commit` is the last commit before R8.30's move (REQ-LC-010/102). |
| RV-13 | REQ-LC-230, LE-107, LE-136; HUMAN-H25; row 386; G.1 | defer → O3 (Q-L69); resolved at O3 (§1.3) | Q-L48 and REQ-LE-136 cannot both hold without a post-signature change. Text written under option (b), marked pending: a dating-only commit merged by the operator in HUMAN-H25, L-4 re-run for the write-up and L-9 CI, becoming the launch commit of record. |
| RV-14 | REQ-LE-136, REQ-LH-029; §1.2 C-20 | accept | Verified: packets live under `docs/build/reports/`, and the claims, lexicon and sentence-registry paths were missing from C-20's list. Both rows restated so packet, register, lexicon and registry changes re-open L-4 and L-11. |
| RV-15 | REQ-LE-127; HUMAN-H24; §6.4.1 | defer → O3 (Q-L70); resolved at O3 (§1.3) | The human reader's class at GATE-G45 needs the operator. Text written under option (a), marked pending: required, informational, anonymised with consent recorded; absence blocks unless waived. |
| RV-16 | REQ-LC-104, LC-113, LC-102 | accept | The rename is a `mode: living` map entry; `[moved]` checks only `frozen`/`historical` entries; the generator emits REQ-LC-117's two-target stub. |
| RV-17 | REQ-LE-138 | accept | The literal order contradicted §7.2.2; restated to "follow §7.2.2 from R8.12 to GATE-G45" with the three departures discharged under REQ-LH-027. |
| RV-18 | REQ-LH-008, 009, 014, 025, 033; §0.3; §7.10 | accept | Each owner re-read against its text. REQ-LH-008/009/025/033 → CAP8.1 and REQ-LH-014 → CAP8.2, each acceptance naming the guard leg or rows that enforce it from R8.1; the other 43 O1 owners stand. The REQ-LC-028 sub-point is fixed by RV-11's restatement (owner R8.1 per Part 8.2, verify leg R8.2). |
| RV-19 | §7.4; GATE-G40; §1.1, §1.2, Appendix A counts | accept | Eleven lines confirmed (AR-06 4 + AR-07 6 + AR-08 1); §7.4 corrected and Appendix F's flag closed. GATE-G40 reads 522 ids. Every restatement count in §1.1, §1.2 and Appendix A is now recomputed by script from the `(per …)` markers (v0.1 claimed C-11 11 and C-12 10; the markers gave 3 and 7). |
| RV-20 | §1.3 NQ-1/NQ-2; REQ-LH-007; RI-15 | adapt | NQ-1's scope extension accepted. NQ-2 reframed with different options than the reviewer's (their (a) and (b) overlap, since merging more often is always allowed): (a) the three checkpoints as minimums, (b) a different minimum set; the single end-of-round merge is dropped as incompatible with Q-L11. REQ-LH-007 and RI-15 marked "(per NQ-2)". Both questions stay OPEN. |
| RV-21a | Appendix B.3 K11 | accept | K11 reversed CL-15's order and unit; a resolution note under B.3 (the table stays verbatim) fixes "($0.034 vs $0.057) per trial" and states that the generated sentence governs. |
| RV-21b | Appendix B.3 K8; CL-12 | defer → O3 (Q-L71); resolved at O3 (§1.3) | How "+5" sits beside the byte-exact "+4.5" needs the operator. Text written under option (a), marked pending: K8 renders the generated "+5 points" with a fixed caption. |
| RV-22 | REQ-LB-246 | accept | Verified note 48 l.521 ("stdlib + an installed Chrome; outside CI"). The posture is restated: not a repository dependency (RI-07). |
| RV-23 | §1.1 | adapt | Q-L66's governance of the publish actor is recorded. The "rounds 5–8" extension is recorded as a synthesis reading ratified with the spec, not as something Q-L66 decided. |
| RV-24 | REQ-LE-126 (and REQ-LH-045) | accept | The record lists each session's tool manifest (fetch-only, two origins, raw-text fetch) and a working directory outside the repository. |
| RV-25a | REQ-LA-006 | adapt | Verified: `phase-4-2026-11-28.json` has `"ticket": "post-round-tail"` and the completion packet has `333_R7.6`. The ticket is sourced from manifest row 344 and the GATE-G39 readout, as recorded in the Q-L42 dated correction note (more precise than "cite the note as the source"). |
| RV-25b | REQ-LA-111 | accept | Restated per C-23: the P4-C network cell reads "no network". |
| RV-25c | REQ-LA-012 | accept | The marker now cites C-10 and Appendix F F-03 (note 43 OQ-3), not Q-L20. |
| RV-25d | §0.3 | accept | The post-launch block range excludes REQ-LA-226, which R8.10 owns before launch. |
| RV-25e | REQ-LD-137; GATE-G44 REL-1 | accept | `workflow_dispatch` takes a branch or tag ref, so REL-1 dispatches `--ref main` while `main` is at the merged-main SHA, and the record asserts `headSha`. |
| RV-25f | REQ-LD-125; GATE-G40 | accept | No digest was recorded with Q-L15. The row and GATE-G40 cite note 54 F16's apache.org digest `cfc7749b…3d30` (verified at note 54 l.280). |
| RV-25g | REQ-LB-338 | accept | "Spend waterfall" → "cumulative step chart (chart (f))" (per Q-L36). |
| RV-25h | REQ-LE-139 | accept | The unreachable branch is removed: at R8.32 the site shows `pending{operator_spend_gate}`. |
| RV-25i | REQ-LC-240; Appendix F F-08 | adapt | Marked "(per Q-L47)" and cites F-08. F-08 is not split, because C-10 is one manifest line per requirement and ADR-0462 (R8.10) is where `docs_banned` is decided; F-08 now says R8.19 creates the list. |
| RV-25j | REQ-LC-121 | accept | The census is computed by R8.6 in the ADR; R8.7 re-verifies it without editing the ADR. |
| RV-25k | §2.4.2; HUMAN-H26 | accept | The closing paragraph of §2.4.2 is marked as synthesis. The balance now cites `2026-11-27-fp-p4c-settlement-confirm.json` ("3.42963", verified). |
| RV-25l | REQ-LE-137 | accept | The Q-L59 channels are carried in the requirement and in its acceptance. |
| RV-25m | REQ-LE-008, REQ-LE-016 | accept | Non-normative verbs → SHALL. REQ-LE-008 cites REQ-LE-112 and REQ-LC-229 as its checks. |

### E.1 RV-03 tag changes and verify legs

75 build-leg tags changed in the re-derivation (old → new), and 46 rows gained verify legs (listed in Appendix A's last column).

| change | rows |
|---|---|
| agt · D → agt · P | REQ-LE-109, REQ-LE-144 |
| agt · D → det · E | REQ-LH-019, REQ-LH-041 |
| agt · D → det · P | REQ-LH-033 |
| agt · D → det+agt · D | REQ-LB-240, REQ-LB-247, REQ-LC-216, REQ-LC-224, REQ-LD-011, REQ-LE-017, REQ-LE-108 |
| agt · D → det+agt · E | REQ-LB-136, REQ-LE-015 |
| agt · P → det · E | REQ-LE-123 |
| det · E → agt · D | REQ-LD-155 |
| det · E → det · P | REQ-LD-027, REQ-LD-137, REQ-LD-151, REQ-LD-153, REQ-LD-154, REQ-LD-157, REQ-LD-158, REQ-LE-131, REQ-LE-133, REQ-LH-015 |
| det · E → det+agt · E | REQ-LA-017, REQ-LA-103, REQ-LA-116, REQ-LB-013, REQ-LB-108, REQ-LB-133, REQ-LB-210, REQ-LB-213, REQ-LB-229, REQ-LB-232, REQ-LB-237, REQ-LB-310, REQ-LB-338, REQ-LC-016, REQ-LD-131 |
| det · E → det+agt · P | REQ-LC-249, REQ-LE-125 |
| det · P → agt · P | REQ-LE-137 |
| det · P → det · E | REQ-LA-225, REQ-LA-227, REQ-LB-336, REQ-LD-020, REQ-LD-024, REQ-LD-025, REQ-LD-040, REQ-LD-124, REQ-LD-125, REQ-LD-126, REQ-LD-127, REQ-LD-130, REQ-LE-012 |
| det · R → det · E | REQ-LA-216, REQ-LA-217, REQ-LA-219, REQ-LA-220, REQ-LA-221, REQ-LA-222, REQ-LA-223, REQ-LA-226, REQ-LA-228 |
| det+agt · E → det · E | REQ-LA-014, REQ-LB-316, REQ-LD-008, REQ-LE-103, REQ-LE-104, REQ-LE-141, REQ-LH-006 |
| det+agt · E → det+agt · P | REQ-LD-152, REQ-LE-142 |


<a id="appendix-f"></a>
## Appendix F — Frozen-spec amendment register

Each line becomes one manifest `## Spec amendments applied` line (date · section · before/after or pointer · approver · ADR) written by its owning unit at landing, together with its ADR; nothing is appended inside a frozen file (C-10, REQ-LH-024, RI-05). ADR numbers are projections allocated at landing (REQ-LH-025). The approver of record is the operator's O3 ratification (NQ-1, §1.3) for F-01…F-11 and F-13…F-32; the conditional F-12 is approved at GATE-G42 with its deviation ruling. Pointer lines name the frozen requirement; the before text is the experiments supplement at its ratified sha (the Round-6 register's `supplement_sha256`).

| line | frozen target | change (pointer · after) | approver | ADR | owning unit |
|---|---|---|---|---|---|
| F-01 | REQ-XF-114 (experiments §9.2, URL map) | pointer: experiments spec, the named requirement · after: adds `/external/`, `/how-to-read/`, `/glossary/`, `/404.html` and the `external`/`spend` unit pages (REQ-LB-201, REQ-LB-311; C-01; note 47 F15 `/glossary/`) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0461 (expected) | R8.9 |
| F-02 | REQ-XF-129 (§9.6) | pointer: experiments spec, the named requirement · after: "phase" includes the publication units `external` and `spend` (REQ-LB-311; Q-L20) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0461 (expected) | R8.9 |
| F-03 | REQ-XC-014 (§6.11) | pointer: experiments spec, the named requirement · after: the External reference page presents HF figures as labelled external context, never a replication target or an HH result (REQ-LA-012, REQ-LB-131; note 43 OQ-3) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0461 (expected) | R8.9 |
| F-04 | REQ-XF-009 / REQ-XF-132 (§9.5, §9.2) — one interpretation line | pointer: experiments spec, the named requirement · after: declared outbound `reference_links` are not fetch origins; `dataset_origins` stays empty (REQ-LB-021, REQ-LB-337; Q-L21) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0461 (expected) | R8.9 |
| F-05 | REQ-XF-116 (§9.2) | pointer: experiments spec, the named requirement · after: header labels are carried by one "Scope & caveats" disclosure, label-once, with the evidence class in the summary (REQ-LB-009, REQ-LB-115…119; Q-L33) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0462 (expected) | R8.10 |
| F-06 | REQ-XF-118 (§9.3) | pointer: experiments spec, the named requirement · after: the closed derivation list becomes D-1…D-13 (D-9 relative change; D-10…D-13 text transforms; integer-exact D-2 functions) (REQ-LB-024, REQ-LB-104, REQ-LB-107, REQ-LB-108) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0462 (expected) | R8.10 |
| F-07 | REQ-XF-121 (§9.3) | pointer: experiments spec, the named requirement · after: extended: text-span compare with registered transforms, plus sentence recomputation — a strengthening (REQ-LB-019, REQ-LB-109, REQ-LB-122) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0462 (expected) | R8.10 |
| F-08 | REQ-XF-134 (§9.4) | pointer: experiments spec, the named requirement · after: the lexicon gains `plain_banned` and `class_words`, and the curated `docs_banned` list over the reader set (decided by ADR-0462; created by R8.19, REQ-LC-240; RV-25); `check-position.sh` behaviour unchanged; existing lists not amended (REQ-LB-110, REQ-LC-240; Q-L9, Q-L47) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0462 (expected) | R8.10 |
| F-09 | REQ-XF-135 (§9.4) | pointer: experiments spec, the named requirement · after: legs 15 → 18 plus `verbatim88`; the mutation battery extends beyond (w) (REQ-LB-128, REQ-LB-138) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0462 (expected) | R8.10 |
| F-10 | REQ-XD-222 (§8.8) | pointer: experiments spec, the named requirement · after: a plain restatement is permitted adjacent to, never replacing, the two-statement form (REQ-LB-121; note 47 F12) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0462 (expected) | R8.10 |
| F-11 | REQ-XB-116 (§3.5) + §3.5 later-pass posture pointer | pointer: experiments spec, the named requirement · after: a new allowlist epoch "open minus answer keys" for GAP-DX1 arm B: permanent denies kept, `non_public_destinations: deny`, verify layer unchanged (REQ-LA-218; Q-L10) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0463 (expected) | R8.34 |
| F-12 | REQ-XH-105 (§4.10) — conditional | pointer: experiments spec, the named requirement · after: only if GATE-G42 rules "deviation" for the public `raw_receipts`/`store_segment` members; a "removal" ruling writes no line and becomes the confirmed conditional DS-3 act row of the GATE-G42 readout (Q-L16; RV-08, per Q-L68) | operator at GATE-G42, with its deviation ruling (not enumerated in NQ-1's approved set) | AR-09 (conditional) (expected) | R8.22 |
| F-13 | relocation (no section) | `docs/1_harness_engineering_frontier_report.md` → `docs/program/founding/1_harness_engineering_frontier_report.md`, bytes unchanged, sha256 `353bc2da…` (full digest in the ADR and the map) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0460 (expected) | R8.7 |
| F-14 | relocation (no section) | `docs/2_Harness_Engineering_Genealogy_Anatomy_2026_Frontier_v2.md` → `docs/program/founding/2_Harness_Engineering_Genealogy_Anatomy_2026_Frontier_v2.md`, bytes unchanged, sha256 `cec0bafe…` (full digest in the ADR and the map) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0460 (expected) | R8.7 |
| F-15 | relocation (no section) | `docs/3_MetaHarness_Meta_Plan_and_Research_Ledger.md` → `docs/program/founding/3_MetaHarness_Meta_Plan_and_Research_Ledger.md`, bytes unchanged, sha256 `aad3583f…` (full digest in the ADR and the map) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0460 (expected) | R8.7 |
| F-16 | relocation (no section) | `docs/brief.md` → `docs/program/evidence-adoption/brief.md`, bytes unchanged, sha256 `fbc2daa2…` (full digest in the ADR and the map) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0460 (expected) | R8.7 |
| F-17 | relocation (no section) | `docs/research-ledger.md` → `docs/program/evidence-adoption/research-ledger.md`, bytes unchanged, sha256 `796421dc…` (full digest in the ADR and the map) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0460 (expected) | R8.7 |
| F-18 | relocation (no section) | `docs/OUTLINE_TRACE.md` → `docs/program/evidence-adoption/OUTLINE_TRACE.md`, bytes unchanged, sha256 `55c451b6…` (full digest in the ADR and the map) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0460 (expected) | R8.7 |
| F-19 | relocation (no section) | `docs/evidence-and-adoption-spec.md` → `docs/program/evidence-adoption/evidence-and-adoption-spec.md`, bytes unchanged, sha256 `8f540171…` (full digest in the ADR and the map) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0460 (expected) | R8.7 |
| F-20 | relocation (no section) | `docs/decomposition-prompt.md` → `docs/program/evidence-adoption/decomposition-prompt.md`, bytes unchanged, sha256 `bbfb72b2…` (full digest in the ADR and the map) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0460 (expected) | R8.7 |
| F-21 | relocation (no section) | `docs/spec-ratification-review.md` → `docs/program/evidence-adoption/spec-ratification-review.md`, bytes unchanged, sha256 `37604b39…` (full digest in the ADR and the map) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0460 (expected) | R8.7 |
| F-22 | relocation (no section) | `docs/protocol-resource-review.md` → `docs/program/evidence-adoption/protocol-resource-review.md`, bytes unchanged, sha256 `e57f805a…` (full digest in the ADR and the map) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0460 (expected) | R8.7 |
| F-23 | relocation (no section) | `docs/experiments-brief.md` → `docs/program/experiments/experiments-brief.md`, bytes unchanged, sha256 `3882b211…` (full digest in the ADR and the map) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0460 (expected) | R8.7 |
| F-24 | relocation (no section) | `docs/experiments-spec.md` → `docs/program/experiments/experiments-spec.md`, bytes unchanged, sha256 `1879824c…` (full digest in the ADR and the map) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0460 (expected) | R8.7 |
| F-25 | relocation (no section) | `docs/experiments-research-ledger.md` → `docs/program/experiments/experiments-research-ledger.md`, bytes unchanged, sha256 `a79ed088…` (full digest in the ADR and the map) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0460 (expected) | R8.7 |
| F-26 | relocation (no section) | `docs/experiments-OUTLINE_TRACE.md` → `docs/program/experiments/experiments-OUTLINE_TRACE.md`, bytes unchanged, sha256 `210adebf…` (full digest in the ADR and the map) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0460 (expected) | R8.7 |
| F-27 | relocation (no section) | `docs/experiments-decomposition-prompt.md` → `docs/program/experiments/experiments-decomposition-prompt.md`, bytes unchanged, sha256 `fd7fe273…` (full digest in the ADR and the map) | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0460 (expected) | R8.7 |
| F-28 | relocation (no section) | `docs/launch-brief.md` → `docs/program/launch/launch-brief.md`, bytes unchanged, sha256 recorded at move time | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0460 (expected) | R8.30 |
| F-29 | relocation (no section) | `docs/launch-research-ledger.md` → `docs/program/launch/launch-research-ledger.md`, bytes unchanged, sha256 recorded at move time | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0460 (expected) | R8.30 |
| F-30 | relocation (no section) | `docs/launch-OUTLINE_TRACE.md` → `docs/program/launch/launch-OUTLINE_TRACE.md`, bytes unchanged, sha256 recorded at move time | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0460 (expected) | R8.30 |
| F-31 | relocation (no section) | `docs/launch-spec.md` → `docs/program/launch/launch-spec.md`, bytes unchanged, sha256 recorded at move time | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0460 (expected) | R8.30 |
| F-32 | relocation (no section) | `docs/launch-decomposition-prompt.md` → `docs/program/launch/launch-decomposition-prompt.md`, bytes unchanged, sha256 recorded at move time | operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout | ADR-0460 (expected) | R8.30 |

**Count:** 11 requirement amendment lines (REQ-XF-009/132 counted once) plus the conditional REQ-XH-105 line; 20 relocation pointer lines (15 by R8.7, 5 by R8.30). Note 57 Part 5's summary counts "nine" requirement lines; its own register (AR-06 4, AR-07 6, AR-08 1) and NQ-1 enumerate the eleven above; §7.4 is corrected to eleven (RV-19). The twenty pointer lines are inside NQ-1's refined scope (§1.3, RV-20).


<a id="appendix-g"></a>
## Appendix G — Glossary and reserved strings

### G.1 Terms

| term | meaning in this spec |
|---|---|
| P1 … P4, P4-FP, P4-C | experiment phases of the first pass and Round 7: P1 execution-surface replay; P2 first-pass comparative; P3 HIR parity (L1 request-level, L2 verdict-level); P4 first pass (V5); P4-C held-out confirmation (baseline vs V1) |
| baseline (P4-C) | the HH-native HIR configuration modelled on mini-swe-agent 2.4.6 at reasoning effort high; verdict-level parity with the original untested (REQ-LA-009) |
| V1 | the same configuration with reasoning effort low (proxy-pinned) |
| batch 1 / batch 2 | the publication batches authorized by GATE-G43 (LP1) and GATE-G47 (LP2) (§3.4) |
| commit C | a batch's landing commit: `inputs.json`, regenerated site-data and the superseding records together (R8.23, R8.38) |
| DS-0, DS-0b, DS-1, DS-1R, DS-2, DS-2b, DS-3 | dataset acts: full scan, delta scan, card upload, its rollback, DX1 archive upload, its scan, a removal act — a conditional act row of the GATE-G42 readout (§3.4; RV-08, per Q-L68) |
| REL-1…REL-4 | release acts: dispatch dry run, tag push, un-draft, crates publish (§7.3 GATE-G44) |
| GH-1…GH-11, GH-6b, BR-M, BR-U | repository acts and branch batches (§5.2) |
| VD-1, VD-2 | deploy verifications after the batch-1 and batch-2 merges (`hh-site-deploy-verify/1`) |
| RC-1…RC-12 | entries of the consolidated record-corrections note (R8.2; note 49 F16) |
| K1…K13 | the kit claim rows (Appendix B.3); K1…K11 are also the sentence-registry kinds of note 47 F6 (context disambiguates) |
| CL-nn, NR-nn | claims-register rows: results (B.1) and non-result facts (B.4) |
| E / C task sets (GAP-DX1) | the three network-sensitive tasks and the nine controls (§2.4.1) |
| LIC-1 | the licence decision = Q-L15, re-recorded at GATE-G40 (C-17) |
| launch commit | the merged-main SHA at which the acceptance records are produced (REQ-LE-136); under Q-L69 ("Dating-only commit") the HUMAN-H25 dating-only commit becomes the launch commit of record |
| launch freeze | GATE-G45 signature → day 7 (Q-L63, REQ-LE-140) |

### G.2 Marker and slice aliases (never ids; §0.6)

| stock id | aliases in the notes |
|---|---|
| GATE-G40 | Round-8 registration review (bootstrap) |
| GATE-G41 | identity mock review (REQ-XF-101; Q-L34) |
| GATE-G42 | dataset-acts gate; `HUMAN-L(ds)` |
| GATE-G43 | `GATE-LP1`, LP1, batch 1 |
| GATE-G44 | external-acts gate; `HUMAN-L(rel)`, `HUMAN-L(gh)`, `HUMAN-L*` |
| GATE-G45 | `GATE-LAUNCH`, LAUNCH |
| GATE-G46 | `GATE-DX1`, DX1 spend gate |
| GATE-G47 | `GATE-LP2`, LP2, batch 2 |
| GATE-G48 | Round-8 acceptance (GATE-ACCEPT role) |
| HUMAN-H22 / H23 / H28 | merge checkpoints 1 / 2 / 3 |
| HUMAN-H24 | pre-launch operator acts (human cold reader, courtesy note, day-0 post texts traced — per Q-L73) |
| HUMAN-H25 | posts and first-week triage |
| HUMAN-H26 / H27 | GAP-DX1 account readiness / integrity review |
| R8.4 · R8.5 · R8.25 · R8.26 · R8.27 | R8-CLI · R8-COMPAT + R8-REL-PREP · R8-CHANGELOG + R8-GH-PREP · R8-BUMP · R8-REL-RECORD + GH execution |
| R8.6 · R8.7 · R8.30 | DOC8.a · DOC8.b · DOC8.c |
| R8.19 · R8.20 · R8.24 · R8.28 · R8.31 | DOCS-1 + DOCS-4 · DOCS-2 + DOCS-3 · DOCS-5 · DOCS-6 · DOCS-7 |
| R8.12 · R8.29 · R8.32 · R8.33 | E2-T1 · E2-T2 + E2-T3 · E2-T4 · E2-T5 |
| R8.9 · R8.16 · R8.17 · R8.21 · R8.2 | B4-T1 + T2 · B4-T3 + T4 (+ A3 X7) · B4-T7 (with S-6, S-7) · B4-T6 · B4-T5 |
| R8.13 · R8.14 · R8.15 · R8.17 · R8.18 | S-1 · S-2 + S-3 · S-4 + S-5 · S-6 + S-7 · S-8 (run 2 in R8.29) |
| R8.34 · R8.35 · R8.16 | X1, X2, X4 · X3, X5, X6 · X7 (X8 is site rendering in R8.17/R8.37) |
| GUARD-L | R8.1 |

### G.3 Schemas and records reserved by this spec

`hh-external-reference/1`, `hh-gap-extract/1`, `hh-gap-analysis/1`, `hh-gap-dx-prereg/1`, `hh-gap-dx-results/1`, `hh-spend-summary/1`, `hh-dataset-scan/1`, `hh-site-sentences/1`, `hh-glossary/1`, `hh-claims-register/1`, `hh-claims-trace/1`, `hh-site-deploy-verify/1`, `hh-docs-relocation/1`, `hh-redirect/1` (stub marker), `hh-supplement-guard/1` 1.2.0 / 1.3.0. Existing: `hh-site-publication/1`, `hh-site-data/1`, `hh-live-evidence/1`, `hh-comparative-results/1`, `hh-p4-c-confirmation/1`.

### G.4 Typed tokens introduced or relied on

`pending{operator_spend_gate}`, `unused{dx1_declined}`, `not_run{operator_declined}`, `not_run{pending_chain_tooling_verification}`, `inconclusive{unresolved_cell}`, `inconclusive{manipulation_failed}`, `withheld{probe_failed:<host>}`, `withheld{integrity}`, `withheld{inert_predicted}`, `admitted{forecast_ok}`, `executed{adr-0453}`, `unavailable{h_side_verdicts_absent}`, `unavailable{verifier_recorded_no_verdict}`, `unavailable{pinned_bytes_not_served}`, `unavailable{task_absent_on_hf}`, `unavailable{task_unscored_on_hf}`, `unavailable{cell_absent}`, `unavailable{retained_input_absent:<window>}`, `partial{attempts_lt_3}`, `refused{index_sha256_mismatch}`, `refused{file_sha256_mismatch}`, `refused{release_mismatch}`, `refused{manifest_sha256_mismatch}`, `refused{slot_unmatched}`, `refused{deploy_mismatch:<n>}`, `post_hoc{p4c_net_failure_flag}`, `untested{serving_route}`, `untested{harness_version}`, `not_recorded{p2_verifier_deadline}`, `unmetered{sse_usage_absent}`, `w4x_unmetered` (basis), `external{hf_corrections}`, `skipped(chrome_absent)`, `skipped(binary)`, `skipped(<reason>)`, `n/a{reason}`, `pending{clock}`, `settled_discrepant`.

### G.5 Fixed label strings (verbatim; never paraphrased)

- HF figures (REQ-LA-110): "external reference — different serving setup, 3 attempts, HF's harness versions; not an HH measurement" (+ release, date, provider, effort; Pi 1.2.0 vs 0.52.3, Claude Code 2.1.300 vs 2.1.50).
- Gap figures (REQ-LA-208): "descriptive; not causal"; P4-C ↔ HF: "P4-C's HH arm is the HH-native port and its agent had no network"; "post hoc — hypotheses generated from these data".
- P2 shared suffix (once per page): "first pass — capability demonstration on 10 held-out TB 2.1 tasks at k = 5; below the declared precision target; not leaderboard-comparable".
- Model identity (REQ-LA-016): "glm-5.3-flash via Ollama Cloud (through the HH model proxy) — catalog identity reported, not fingerprinted".
- P4-C completion: "post-hoc completion (GATE-G39); the executed packet is never rewritten" (from committed pointers, REQ-LA-006).
- P4-C statements: the two §8.8 statements byte-exact from the completion packet (`/claims/statement_exploratory`, `/claims/statement_confirmatory`).
- Q-L9 P2 sentence: "the pre-registered Holm test separated neither Pi nor Claude Code from mini-swe-agent (adjusted p = 1 for both); this does not show that they perform alike".
- Shrinkage callout (REQ-LB-228): "did not hold up on held-out tasks, as the design warned"; concept (C-33, REQ-LC-257): "the exploratory estimate was optimistic, as the design predicted" or "selection optimism".
- Effort framing (Q-L31): "Neither source separates low from high effort on these tasks".
- Integrity panel: "the confirmed count is a minimum".

### G.6 Lexicon and banned phrases

The lists live in `scripts/claims-lexicon.json` (`banned`, `record_banned`, `site_banned`, `site_required`; new `plain_banned`, `class_words`, `docs_banned`) and are applied by scope (REQ-LB-110, REQ-LC-240, REQ-LE-124). Q-L9 adds no lexicon amendment; it fixes wording. Banned on every launch surface (RI-01; Appendix B.2): "tie", "tied", "statistically tied", "equivalent", "as good as", "equally good", "same accuracy", "same performance", "no worse", "as accurate", "no difference" (site-banned), "winner", "winner's curse", "winning configuration", "best"/"optimal" configuration, bare "leader", "tuned to", "replicat*" for the HF relation, "matches HF", "explains the gap", "closes the gap", "HH would score", "diverges from HF", "every call receipted", "slow serving", "900 s verifier cap" and "rc −15 timeouts" as causes, "confirmed" for P4-C, "$0" for Pi or Claude Code, "$68.83" as a round or program total, `live-executed`/`staging-verified`/production-ready for any result, and any description of the `hf_` event as a credential exposure.

<a id="appendix-h"></a>
## Appendix H — Frozen-note reference classification

Note 57 C-06 / F8 and REQ-LH-030. The repo-docs freshness detector was re-run by O1 at 2026-11-29 over `docs` (`REPO_DOCS_FRESHNESS_OUT=/tmp/hh-O1/rdf.json bash ~/agent-skills/skills/refresh-repo-docs/scripts/check-repo-docs-freshness.sh docs`; rc 1; 759 docs scanned; 43 broken references; 33 stale suspects). Every broken reference sits inside a frozen note (23, 50, 51, 52, 53); none is in a living reader doc. Classes: **a** prospective path (a file Round 8 creates; owning unit named); **b** base-shifted draft link (a relative path inside a quoted draft or quotation written against another base; the target exists there); **c** misparsed non-link (math, code spans quoting pinned strings, placeholders, elisions); **d** genuine error. **No note is edited.** R8.31's refresh pass reports this set as `report-only (frozen note; classified 2026-11-29)` and fails on any hit outside it (REQ-LH-030); the coordinator records this table as the dated classification before O3 (H1-OQ-3).

**Counts:** a = 13, b = 17, c = 13, d = 0; total 43.

| # | note | line | reference | class | classification | disposition |
|---|---|---|---|---|---|---|
| 1 | `docs/design/23_parity-method-review.md` | 79 | `1−p` | c | misparsed non-link: math expression `1−p` inside a formula | report-only (frozen note; classified 2026-11-29) |
| 2 | `docs/design/51_docs-ia-moves.md` | 124 | `adr/ADR-NNNN-….md` | c | template placeholder inside the stub-format draft (ADR number allocated at landing, REQ-LH-025) | report-only (frozen note; classified 2026-11-29) |
| 3 | `docs/design/51_docs-ia-moves.md` | 293 | `evidence.md` | b | base-shifted draft link: the `docs/README.md` structure draft is written against `docs/`; the target exists | report-only (frozen note; classified 2026-11-29) |
| 4 | `docs/design/51_docs-ia-moves.md` | 292 | `examples.md` | a | prospective: created by R8.7 (`docs/experiments.md` → `docs/examples.md`); docs/README draft against `docs/` | report-only (frozen note; classified 2026-11-29) |
| 5 | `docs/design/51_docs-ia-moves.md` | 292 | `inspect-a-run.md` | b | base-shifted draft link: the `docs/README.md` structure draft is written against `docs/`; the target exists | report-only (frozen note; classified 2026-11-29) |
| 6 | `docs/design/51_docs-ia-moves.md` | 130 | `program/README.md` | a | prospective: created by R8.7 (`docs/program/README.md`); draft written against `docs/` | report-only (frozen note; classified 2026-11-29) |
| 7 | `docs/design/51_docs-ia-moves.md` | 86 | `program/experiments/experiments-spec.md` | a | prospective: the moved path created by R8.7; stub draft written against `docs/` | report-only (frozen note; classified 2026-11-29) |
| 8 | `docs/design/51_docs-ia-moves.md` | 123 | `program/experiments/experiments-spec.md` | a | prospective: the moved path created by R8.7; stub draft written against `docs/` | report-only (frozen note; classified 2026-11-29) |
| 9 | `docs/design/51_docs-ia-moves.md` | 133 | `program/experiments/experiments-spec.md` | a | prospective: the moved path created by R8.7; stub draft written against `docs/` | report-only (frozen note; classified 2026-11-29) |
| 10 | `docs/design/51_docs-ia-moves.md` | 130 | `program/relocations.jsonl` | a | prospective: created by R8.6 (`docs/program/relocations.jsonl`); draft written against `docs/` | report-only (frozen note; classified 2026-11-29) |
| 11 | `docs/design/51_docs-ia-moves.md` | 293 | `results/README.md` | b | base-shifted draft link: the `docs/README.md` structure draft is written against `docs/`; the target exists | report-only (frozen note; classified 2026-11-29) |
| 12 | `docs/design/51_docs-ia-moves.md` | 293 | `status.md` | b | base-shifted draft link: the `docs/README.md` structure draft is written against `docs/`; the target exists | report-only (frozen note; classified 2026-11-29) |
| 13 | `docs/design/51_docs-ia-moves.md` | 64 | `target` | c | misparsed non-link: a code span naming the link extractor's placeholder target "target" | report-only (frozen note; classified 2026-11-29) |
| 14 | `docs/design/52_reader-docs-design.md` | 495 | `../MAINTAINING.md` | b | base-shifted draft link: the `docs/status.md` draft is written against `docs/`; the target exists | report-only (frozen note; classified 2026-11-29) |
| 15 | `docs/design/52_reader-docs-design.md` | 539 | `../clients/ts/fixture-definition.json` | b | base-shifted draft link: the `docs/concepts.md` draft is written against `docs/`; the target exists | report-only (frozen note; classified 2026-11-29) |
| 16 | `docs/design/52_reader-docs-design.md` | 383 | `AGENTS.md` | b | base-shifted draft link: the README draft is root-relative; the target exists | report-only (frozen note; classified 2026-11-29) |
| 17 | `docs/design/52_reader-docs-design.md` | 38 | `CONTRIBUTING.md` | c | misparsed non-link: a code span quoting a checker-pinned string (`check-position.sh` / mutation substrings) | report-only (frozen note; classified 2026-11-29) |
| 18 | `docs/design/52_reader-docs-design.md` | 384 | `docs/README.md` | b | base-shifted draft link: the README draft is root-relative; the target exists | report-only (frozen note; classified 2026-11-29) |
| 19 | `docs/design/52_reader-docs-design.md` | 380 | `docs/architecture.md` | b | base-shifted draft link: the README draft is root-relative; the target exists | report-only (frozen note; classified 2026-11-29) |
| 20 | `docs/design/52_reader-docs-design.md` | 374 | `docs/concepts.md` | a | prospective: created by R8.20; README draft is root-relative | report-only (frozen note; classified 2026-11-29) |
| 21 | `docs/design/52_reader-docs-design.md` | 360 | `docs/evidence.md` | b | base-shifted draft link: the README draft is root-relative; the target exists | report-only (frozen note; classified 2026-11-29) |
| 22 | `docs/design/52_reader-docs-design.md` | 289 | `docs/faq.md` | a | prospective: created by R8.24; README draft is root-relative | report-only (frozen note; classified 2026-11-29) |
| 23 | `docs/design/52_reader-docs-design.md` | 379 | `docs/faq.md` | a | prospective: created by R8.24; README draft is root-relative | report-only (frozen note; classified 2026-11-29) |
| 24 | `docs/design/52_reader-docs-design.md` | 38 | `docs/getting-started.md` | c | misparsed non-link: a code span quoting a checker-pinned string (`check-position.sh` / mutation substrings) | report-only (frozen note; classified 2026-11-29) |
| 25 | `docs/design/52_reader-docs-design.md` | 307 | `docs/getting-started.md` | b | base-shifted draft link: the README draft is root-relative; the target exists | report-only (frozen note; classified 2026-11-29) |
| 26 | `docs/design/52_reader-docs-design.md` | 316 | `docs/getting-started.md` | b | base-shifted draft link: the README draft is root-relative; the target exists (anchor `#how-long-the-first-build-takes` is created by R8.19) | report-only (frozen note; classified 2026-11-29) |
| 27 | `docs/design/52_reader-docs-design.md` | 366 | `docs/getting-started.md` | b | base-shifted draft link: the README draft is root-relative; the target exists | report-only (frozen note; classified 2026-11-29) |
| 28 | `docs/design/52_reader-docs-design.md` | 246 | `docs/glossary.md` | a | prospective: created by R8.20; README draft is root-relative | report-only (frozen note; classified 2026-11-29) |
| 29 | `docs/design/52_reader-docs-design.md` | 294 | `docs/how-experiments-work.md` | a | prospective: created by R8.20; README draft is root-relative | report-only (frozen note; classified 2026-11-29) |
| 30 | `docs/design/52_reader-docs-design.md` | 364 | `docs/reference.md` | b | base-shifted draft link: the README draft is root-relative; the target exists | report-only (frozen note; classified 2026-11-29) |
| 31 | `docs/design/52_reader-docs-design.md` | 295 | `docs/reproduce-results.md` | a | prospective: created by R8.28; README draft is root-relative | report-only (frozen note; classified 2026-11-29) |
| 32 | `docs/design/52_reader-docs-design.md` | 38 | `docs/results/phase1-execution-surface-replay.md` | c | misparsed non-link: a code span quoting a checker-pinned string (`check-position.sh` / mutation substrings) | report-only (frozen note; classified 2026-11-29) |
| 33 | `docs/design/52_reader-docs-design.md` | 381 | `docs/status.md` | b | base-shifted draft link: the README draft is root-relative; the target exists | report-only (frozen note; classified 2026-11-29) |
| 34 | `docs/design/52_reader-docs-design.md` | 341 | `docs/tutorial-first-experiment.md` | a | prospective: created by R8.20; README draft is root-relative | report-only (frozen note; classified 2026-11-29) |
| 35 | `docs/design/52_reader-docs-design.md` | 501 | `evidence.md` | b | base-shifted draft link: the `docs/status.md` draft is written against `docs/`; the target exists | report-only (frozen note; classified 2026-11-29) |
| 36 | `docs/research/50_docs-inventory.md` | 119 | `CONTRIBUTING.md` | c | misparsed non-link: a code span quoting a checker-pinned string (`check-position.sh` / mutation substrings) | report-only (frozen note; classified 2026-11-29) |
| 37 | `docs/research/50_docs-inventory.md` | 119 | `docs/getting-started.md` | c | misparsed non-link: a code span quoting a checker-pinned string (`check-position.sh` / mutation substrings) | report-only (frozen note; classified 2026-11-29) |
| 38 | `docs/research/50_docs-inventory.md` | 119 | `docs/results/phase1-execution-surface-replay.md` | c | misparsed non-link: a code span quoting a checker-pinned string (`check-position.sh` / mutation substrings) | report-only (frozen note; classified 2026-11-29) |
| 39 | `docs/research/50_docs-inventory.md` | 120 | `research/04_audiences-and-jobs.md` | c | misparsed non-link: a code span quoting a checker-pinned string (`check-position.sh` / mutation substrings) | report-only (frozen note; classified 2026-11-29) |
| 40 | `docs/research/50_docs-inventory.md` | 125 | `results/README.md` | c | misparsed non-link: a code span quoting a checker-pinned string (`check-position.sh` / mutation substrings) | report-only (frozen note; classified 2026-11-29) |
| 41 | `docs/research/50_docs-inventory.md` | 343 | `results/README.md` | b | base-shifted quoted text: `docs/README.md` line 30 quoted verbatim (its base is `docs/`); the target exists | report-only (frozen note; classified 2026-11-29) |
| 42 | `docs/research/50_docs-inventory.md` | 368 | `…` | c | misparsed non-link: a code span showing an elided image-reference pattern | report-only (frozen note; classified 2026-11-29) |
| 43 | `docs/research/53_cli-release-ground-truth.md` | 198 | `…HarnessHarness/pull/429` | c | elided URL inside quoted BUILD_INDEX text | report-only (frozen note; classified 2026-11-29) |
