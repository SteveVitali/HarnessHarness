# 50_docs-inventory — Docs corpus inventory, checker pins and move impact
Stream: C
Researched: 2026-11-29 (inspection and runs 19:14Z–19:59Z UTC)
Author: Devin fresh-context subagent (launch program row C1)
Ledger rows covered: C1
Repository baseline: `844f199d` (`main`, #431). Working tree: the untracked launch-program files (`docs/launch-brief.md`, `docs/launch-research-ledger.md`, `docs/launch-OUTLINE_TRACE.md`) and other wave-1 notes under `docs/research/` being written in parallel; no tracked file modified.
Confidence overall: high (inventory, pins, consumers, staleness); medium (Diátaxis/quality judgements, GitHub rendering)

This note answers row C1 of the [launch research ledger](../launch-research-ledger.md):
what the human-facing documentation is, which checkers pin which bytes of it, what a
physical move of the frozen program corpus (Q-L5 "Physical moves + stubs") would break,
and which statements a newcomer meets that are stale or internal. It is an input to C2
(IA and moves), C3 (reader docs) and H1 (program plan). Scratch artifacts (the reference
scanner `refs2.py`, checker logs) were kept under the row's scratch directory and are not
committed.

### F1 — Human-facing corpus inventory
Claim: The human-facing corpus is 27 living/generated reader and contributor surfaces plus an 18-file frozen/checkpoint program corpus at `docs/` top level, 43 tracked research/design notes, the frozen `spec/` and root `research/` trees; only a handful are newcomer-grade.
Status: VERIFIED (modes, sizes); quality and Diátaxis columns are judgement
Evidence kind: source inspection
Evidence: `docs/README.md` mode tables (lines 46–118); `wc -l -c` over every listed file at `844f199d`; first-screen and heading reads of each file. Modes below are quoted from `docs/README.md`; "(not in map)" means the map does not list the file. Diátaxis modes per <https://diataxis.fr/> (tutorial / how-to / reference / explanation; retrieved 2026-11-29T19:52Z); "record" marks material outside Diátaxis (a dated account).
Retrieved: 2026-11-29T19:20Z–19:45Z

Reader, contributor and maintainer surfaces:

| Doc | Mode | Audience | Diátaxis | Lines / bytes | One-line newcomer assessment |
|---|---|---|---|---|---|
| `README.md` | living | newcomer, integrator | landing: explanation + tutorial | 165 / 8,989 | Accurate and checker-verified, but the first screen after a 3-paragraph intro is the pinned readiness spine in build vocabulary; no visual, results teaser or badges; quickstart is a raw JSON-RPC heredoc. |
| `CHANGELOG.md` | living | users | reference | 110 / 6,031 | Stops at `[0.1.0] — 2026-10-28`; `[Unreleased]` holds only two availability notes; rounds 5–7 absent. |
| `CONTRIBUTING.md` | living (checker-pinned) | contributors | how-to | 230 / 11,343 | Strong, explicit report lanes; long; every lane heading and many terms pinned (F8). |
| `MAINTAINING.md` | living | maintainers | how-to + reference | 232 / 12,788 | Fit for maintainers; dense with BL/ADR/HUMAN ids. |
| `GOVERNANCE.md` | living | contributors, maintainers | explanation (policy) | 70 / 3,586 | Clear; its "The spec and the frozen corpus" section names only `spec/` and root `research/`, not the frozen `docs/` program files. |
| `SECURITY.md` | living | reporters | how-to (policy) | 50 / 2,065 | Clear, standard. |
| `CODE_OF_CONDUCT.md` | living | community | policy | 133 / 5,631 | Standard. |
| `THIRD_PARTY_NOTICES.md` | generated | legal | reference | 132 / 5,938 | Generated; n/a. |
| `AGENTS.md`, `CLAUDE.md`, `docs/AGENTS.md`, `crates/AGENTS.md`, `clients/AGENTS.md`, `foreign/AGENTS.md` | living (agent-docs) | coding agents | reference + how-to | 144 / 14,302 (root) | Agent-facing; not reader docs. |
| `docs/README.md` | living (nav pinned, F3/F7) | everyone | navigation + maintainer mode map | 125 / 13,603 | Complete map, but the edit-mode tables dominate; program rows are long link lists; stale P4-C row with a broken anchor (F19). |
| `docs/getting-started.md` | living (examples block pinned, F6) | newcomer | tutorial + how-to | 221 / 10,099 | Solid and verified; one stale crates.io hedge (F19); no route to the experiments or results. |
| `docs/architecture.md` | living | evaluator, integrator | explanation | 141 / 7,923 | Solid; holds the only Mermaid diagram in living docs (F21). |
| `docs/reference.md` | living | integrator | reference | 158 / 8,760 | Solid. |
| `docs/status.md` | living | evaluator | explanation (status), record-like | 234 / 14,430 | Layered dated "Update" paragraphs since 2026-10-27; several statements stale or self-contradictory (F18). |
| `docs/evidence.md` | living (most-pinned page) | evaluator, skeptic | reference (cards) + explanation | 579 / 36,932 | Rigorous, heavy; cards predate the phase-4 second pass and its completion (F19). |
| `docs/inspect-a-run.md` | living (pinned, F7) | integrator | explanation + how-to | 74 / 4,132 | Dense coordinate annotations, little narrative. |
| `docs/experiments.md` | living (pinned, F7) | learner | reference | 77 / 4,008 | Misnamed: documents the four offline example cards (audit D-d). |
| `docs/results/README.md` | living | evaluator | reference (index) | 76 / 6,992 | Gate-record minutiae; table split by a blank line; misses the 2026-11-28 completion (F19). |
| `docs/results/phase1-execution-surface-replay.md` | historical (pinned, F3) | evaluator | record | 104 / 7,662 | Honest bounds block; dense. |
| `docs/results/publication/README.md` | living | maintainer | reference (schema) | 101 / 5,962 | Opening sentence stale (F19). |
| `docs/results/publication/CHECKLIST.md` | living | operator | how-to | 62 / 3,060 | Operator-only. |
| `docs/results/site-data/` | generated | site generator | data | — | Never hand-edited. |
| `scripts/examples/README.md` | (not in map; pinned, F6) | learner | reference (index) | 31 / 2,003 | Terse card index. |
| `scripts/site/README.md` | (not in map) | site developer | reference | 79 / 4,628 | Ticket-ID-heavy title; developer-only. |
| `foreign/e2-python/README.md` | living | implementer | how-to | 165 / 9,052 | Good. |
| `foreign/e3-typescript/README.md` | living | implementer | how-to | 175 / 9,093 | Good. |
| `clients/` | generated + living | integrator | — | — | No human README; only `clients/AGENTS.md` and the generated `clients/ts/hh-embed.ts`. |
| `spikes/README.md` | living | historian | index | 51 / 3,274 | Clearly framed as historical. |
| `spec/CANONICAL_SPEC.md` (+ `spec/sections/`) | frozen | implementer, auditor | reference (normative) | 10,002 / 2,550,964 | Has a reader's guide; not newcomer material. |
| `spec/READINESS_REPORT.md` | frozen | auditor | record | 317 / 75,858 | Historical audit. |

Program corpus at `docs/` top level (move candidates, F13):

| File | Mode | Lines / bytes |
|---|---|---|
| `docs/1_harness_engineering_frontier_report.md` | frozen ("doc 1") | 1,102 / 107,371 |
| `docs/2_Harness_Engineering_Genealogy_Anatomy_2026_Frontier_v2.md` | frozen ("doc 2") | 1,931 / 200,967 |
| `docs/3_MetaHarness_Meta_Plan_and_Research_Ledger.md` | frozen ("doc 3") | 550 / 56,626 |
| `docs/brief.md` | frozen | 207 / 15,969 |
| `docs/decomposition-prompt.md` | frozen | 104 / 17,779 |
| `docs/OUTLINE_TRACE.md` | frozen | 72 / 27,718 |
| `docs/research-ledger.md` | frozen | 354 / 71,623 |
| `docs/evidence-and-adoption-spec.md` | frozen | 1,337 / 229,074 |
| `docs/spec-ratification-review.md` | "living checkpoint summary" | 37 / 7,161 |
| `docs/protocol-resource-review.md` | "living checkpoint summary" | 74 / 13,350 |
| `docs/experiments-brief.md` | frozen | 198 / 15,977 |
| `docs/experiments-spec.md` | frozen | 3,119 / 456,139 |
| `docs/experiments-research-ledger.md` | frozen | 243 / 50,729 |
| `docs/experiments-OUTLINE_TRACE.md` | frozen | 27 / 4,659 |
| `docs/experiments-decomposition-prompt.md` | frozen | 41 / 5,925 |
| `docs/launch-brief.md` | (not in map; untracked; self-declared "Frozen charter") | 563 / 60,788 |
| `docs/launch-research-ledger.md` | (not in map; untracked; living until ratification) | 167 / 19,488 |
| `docs/launch-OUTLINE_TRACE.md` | (not in map; untracked) | 34 / 4,430 |

Notes trees: `docs/research/` ("living conventions + frozen accepted notes": `CONVENTIONS.md`, notes 01–05, 24–29; 12 tracked files, plus in-flight launch notes 43–58) and `docs/design/` ("frozen accepted notes": 06–23, 30–42; 31 tracked files); together ≈2.0 MB. Root `research/` is frozen (449 tracked files).
Implication for the spec: C3 keeps architecture/reference/getting-started substance (audit D-h confirmed), restructures README/status/results README, and renames `experiments.md`; C2 decides the program-corpus tree. The audit's "1,100–1,900-line" reports are confirmed (1,102 / 1,931 / 550 lines).
Outline delta: CONFIRMS OL-01, OL-13, OL-14, OL-15 — the audit's D-a…D-h findings hold at `844f199d`; EXTENDS OL-15 — the launch-program files themselves are a fourth program set at `docs/` top level and are absent from the mode map.
Limitations: Quality judgements are one reader's assessment, not a cold-reader test (E2 owns that). Byte sizes of untracked launch files will change before commit.

### F2 — The mode vocabulary in use is wider than the closed five-mode table
Claim: `docs/README.md` defines five modes but assigns at least five other labels, and several human-facing files are absent from the map.
Status: VERIFIED
Evidence kind: source inspection
Evidence: `docs/README.md` lines 38–46 (five modes: generated, frozen, append-only, historical, living) versus assigned labels "living checkpoint summary" (protocol-resource-review, spec-ratification-review), "living conventions + frozen accepted notes" (`research/`), "frozen accepted notes" (`design/`), "living + append-only evidence" (`../foreign/`), "generated + living" (`../clients/`). Not listed: the three `docs/launch-*` files, `scripts/examples/README.md`, `scripts/site/README.md`. `docs/protocol-resource-review.md` line 3 reads "**Ready for the operator checkpoint.** … Q-3–Q-6 remain unanswered" — a point-in-time checkpoint, not current guidance, despite its "living" label. `GOVERNANCE.md` lines 33–43 name `spec/` and `research/` as the frozen corpus but not the `docs/` frozen program set.
Retrieved: 2026-11-29T19:22Z
Implication for the spec: The IA redesign should map every file to one closed-vocabulary mode (or extend the vocabulary explicitly), add the launch program files, and make GOVERNANCE name the frozen program subtree after the move.
Outline delta: EXTENDS OL-15, OL-24 — mode-map completeness is a precondition for "frozen records by dated notes".
Limitations: `refresh-repo-docs` (external skill) reads the mode column; its tolerance of compound labels was not tested.

### F3 — `check-position.sh` pins the README spine, `docs/evidence.md`, the phase-1 record, `docs/README.md` and the frozen round-5 supplement
Claim: `scripts/check-position.sh` (14 legs) reads six inputs and pins exact markers, entry names, card shapes and states, and lexicon absences; one input is a move candidate.
Status: VERIFIED
Evidence kind: source inspection
Evidence: `scripts/check-position.sh` at `844f199d`:
- Inputs: `README.md` (spine block), `docs/evidence.md`, `docs/README.md`, `docs/results/phase1-execution-surface-replay.md`, `docs/results/publication/*.json`, `scripts/claims-lexicon.json`, and **`docs/evidence-and-adoption-spec.md`** (line 165, `spec_rel`; parses the tables between `### 1.1`…`### 1.4` and fails `[canon]` unless it finds 22 families, 9 later groups, 6 scenarios).
- README spine (lines 213–244): a block between `<!-- spine:begin -->` and `<!-- spine:end -->` (regex also accepts `<!-- spine -->`). Inside it: each of `"Run a useful task"`, `"Inspect a recorded result"`, `"Learn offline"` appears **exactly once**, each in the shape `- **<entry>** — *<state>*` (regex `- \*\*E\*\*\s*—\s*\*([^*]+)\*`, an em dash and an italic state); `troubleshooting` or `report` (case-insensitive) appears; `https://stevevitali.github.io/HarnessHarness/` appears **exactly once** and only when a publication record exists; `docs/results/phase1-execution-surface-replay.md` and `not outside-verified` appear (lines 421–424); repo-relative links resolve.
- `docs/evidence.md`: its own spine block with the three entries and `troubleshooting|sanitized report`; every `### Card — <title> [<key>]` section has `- **State:**`, `**Scope:**`, `**Evidence:**`, `**Limits:**`, `**Access:**`; ≥9 cards; State starts with `Available` / `Not yet available` / `Restricted` / `Unsupported`; 15 required keys with fixed states (`setup`, `ex-01`, `ex-02`, `receipt`, `contribute`, `replay-record`, `results-site`, `hir-parity`, `config-sweep` = Available; `useful-task`, `study`, `operations` = Not yet available; `component`, `interchange`, `evidence-access` = Restricted); `[replay-record]`, `[results-site]`, `[hir-parity]`, `[config-sweep]` carry `internal record; not outside-verified`, a `results/publication/` link and the site URL; marked blocks `portfolio:families`, `portfolio:later`, `portfolio:scenarios`, `job` (must contain `technically prepared harness evaluator`, `hypothesis`, `no outside demand`), `unmet:begin` (`S1`, `S3`, `are **unmet**`, `substitut`/`never`), `claims:begin` (rows `| Benefit`, `| Overlap`, `| Exclusion`, `| Revisit`; links resolve).
- Phase-1 record: header contains `internal record; not outside-verified`; the `<!-- bounds -->` block contains the 13 `BOUNDS` sentences verbatim after whitespace collapse (lines 133–147).
- Lexicon: `banned` (15) and `record_banned` (7) from `scripts/claims-lexicon.json`, word-bounded, over evidence.md + spine + record only. **The README outside the spine is not lexicon-scanned by any checker.**
- `docs/README.md` (lines 485–500): `[evidence.md]` or `(evidence.md)` ≥2 times and the literal `evidence.md) | living |`.
- The checker does **not** require the spine to be at the top of the README, and does **not** tie the spine's italic state words to the card states.
Retrieved: 2026-11-29T19:24Z
Implication for the spec: A README rewrite may move the spine below a reader-first intro and reword around it, but must keep the marker pair, the three entry strings once each in `- **…** — *…*` shape, the report exit, one site link and the record link with "not outside-verified". Moving `docs/evidence-and-adoption-spec.md` requires changing line 165. Changing a state word in the spine is unchecked, so honesty there rests on review unless a new leg is added.
Outline delta: CONFIRMS OL-13 (the audit's "keep the spine markers"); CORRECTS OL-13 — the spine's position is not pinned, only its contents; EXTENDS OL-15 — check-position is a non-markdown consumer of a move candidate.
Limitations: A rewrite can satisfy the regexes and still mislead; checker conformance is necessary, not sufficient.

### F4 — `test-check-position.sh` pins exact README and evidence substrings, and two of its mutations pass for an incidental reason
Claim: The self-test's mutations are `str.replace`/`sed` substitutions on exact byte strings (including a line wrap), so rewording those strings without editing the test turns a mutation into a no-op and fails the self-test; mutations (l) and (o) are rejected through the `[links]` leg rather than the `[record]` leg their labels name.
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence: `scripts/ci/test-check-position.sh` (360 lines). Seed copies `README.md`, `docs/evidence.md`, `docs/README.md`, `docs/evidence-and-adoption-spec.md` (line 28), the checker, the lexicon, the phase-1 record and publication JSONs, then creates placeholder files only for links in evidence.md, the README spine and the record. Exact pinned substrings:
- `README.md`: `**Run a useful task**` (lines 102, 194); `[troubleshooting](docs/getting-started.md#troubleshooting) or a\n[report](CONTRIBUTING.md)` **with that exact line break** (line 109); `[phase-1 execution-surface replay record](docs/results/phase1-execution-surface-replay.md)` (line 260); `](https://stevevitali.github.io/HarnessHarness/)` (line 314).
- `docs/evidence.md`: `- **State:** Available — scoped evidence` (first card), `### Card — Run a useful task [useful-task]` containing `**State:** Not yet available`, `- **Limits:**`, a row starting `| Fleet and external work sources |`, a row starting `| L7 — external harnesses`, a row matching `^\| S4 — operations`, `harness evaluator`, `a *hypothesis* chosen`, `are **unmet**:`, `](research/04_audiences-and-jobs.md)` (line 176), `- **State:** Available — internal record; not outside-verified`, `### Card — The results site [results-site]` containing `results/publication/phase-1-2026-11-09.json`, `### Card — HIR parity, first pass [hir-parity]`, `### Card — Configuration sweep, first pass [config-sweep]` containing `results/publication/phase-4-2026-11-19-flip.json`.
- `docs/README.md`: `(evidence.md)`.
- `.github/workflows/ci.yml`: the comment line `# ci-mode: both — reads committed reader-spine` (line 203 of the test).
Recorded execution: an instrumented scratch copy that prints each rejection's FAIL lines (run 2026-11-29T19:55Z, baseline `844f199d`) shows `(l) results-site loses the record link` rejected **only** by `[links] docs/evidence.md: link results/README.md does not resolve` (the seed has no `docs/results/README.md` placeholder) and `(o)` rejected by `[record]` and `[links]`. The `[record]` leg checks only that the card body contains the substring `results/publication/` (checker lines 447–448); the results-site card also links `results/publication/` and two flip records, so loss of the phase-1 link is not detected by `[record]`.
Retrieved: 2026-11-29T19:40Z–19:56Z
Implication for the spec: Every README/evidence edit that rewords a listed substring must update the matching mutation in the same commit. Adding a `](results/README.md)` link to docs/evidence.md (for example, linking the results index from a card) makes the seed create that placeholder and turns (l) into a pass, failing the self-test. Adding a second publication-record link to `[config-sweep]` does the same to (o)'s `[record]` path. The checker's record leg should verify the specific phase record, and the self-test should assert the leg id it means to exercise.
Outline delta: EXTENDS OL-24 — "pinned phrases… change a checker only deliberately, with its test" also requires strengthening two mutations that currently pass incidentally.
Limitations: Only test-check-position was instrumented; the other self-tests were read and run but their rejection legs were not traced individually.

### F5 — `check-quickstart.sh` and the live quickstart leg pin the README's two fenced blocks
Claim: The hermetic quickstart is executed verbatim from a clean clone of committed HEAD and asserts four output strings; the live block is extracted by `scripts/live-verify.sh quickstart-live`.
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence: `scripts/check-quickstart.sh` (77 lines): awk extracts every line inside a ```` ```sh ```` fence between the literal lines `<!-- quickstart:begin -->` and `<!-- quickstart:end -->` of the **clone's** `README.md`; requires the block to contain `https://github.com/SteveVitali/HarnessHarness.git` (the only substitution); runs it under `bash -eu` from an empty scratch directory (so the block must clone and `cd HarnessHarness`); asserts `"connectivity":"ok"`, `"class":"lifecycle.run.finished"`, `"status":"succeeded"`, `"stop_reason":{"kind":"completed"}`. `scripts/live-verify.sh` lines 1348–1407 extract `<!-- quickstart-live:begin -->`…`<!-- quickstart-live:end -->` and record `skipped(no-quickstart-live-block)` if absent. CI runs check-quickstart only on the full path, ubuntu leg (`.github/workflows/ci.yml` lines 282–288). Execution: `TMPDIR=<scratch> bash scripts/check-quickstart.sh`, started 2026-11-29T19:51:03Z, finished 19:59:37Z (≈8.5 min wall with a cold `target/`, cargo registry cached, concurrent with other checks), rc 0: "clone 844f199d… → cargo build → doctor connectivity:ok → run finished succeeded/completed".
Retrieved: 2026-11-29T19:25Z (source); 19:59:37Z (run)
Implication for the spec: If W5 lands `hh run start` as the quickstart, the four assertions still hold only if the new command prints those JSON fragments; otherwise the assertions change deliberately with the README in one commit, and the check runs after the commit (HEAD-reading). A source build of ≈8 min must be disclosed near the quickstart.
Outline delta: CONFIRMS OL-13, OL-17; CONFIRMS OL-22's clean-clone timing need (one macOS data point here).
Limitations: One macOS host, warm cargo registry; not a clean-machine timing.

### F6 — `check-examples.sh` pins `docs/getting-started.md` and `scripts/examples/README.md`, not `docs/experiments.md`
Claim: The example-card checker reads the getting-started examples block and the scripts index; renaming `docs/experiments.md` does not touch it (the audit's W3-4 note to "update the `check-examples.sh` references" is misdirected; `check-trace.sh` is the consumer, F7).
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence: `scripts/check-examples.sh` lines 219–252: in `docs/getting-started.md`, the fenced `sh` block between `<!-- examples:begin -->` and `<!-- examples:end -->` must equal, line for line and in card order, the cards' `run` members — `cargo test -p hharness --test r5_29 ex01`, `… r5_29 ex02`, `cargo test -p hharness --test r5_45 ex03`, `… r5_45 ex04`; repo-relative links in the enclosing `## ` section resolve; `scripts/examples/README.md` names each card filename and its `run` verbatim. Cards pin `clients/ts/fixture-definition.json`, `scripts/examples/ex-02-fixture.json` and two packets under `docs/build/reports/`. `scripts/ci/test-check-examples.sh` seeds `docs/getting-started.md` and `MAINTAINING.md` and mutates `cargo test -p hharness --test r5_29 ex01`. `grep` finds no `experiments.md` read in check-examples or its test.
Retrieved: 2026-11-29T19:27Z
Implication for the spec: The tutorial rewrite must keep the marked block exactly; a narrative first-experiment tutorial can live elsewhere and link to it.
Outline delta: CORRECTS OL-15 — the rename touches `check-trace.sh` and its test, not `check-examples.sh`.
Limitations: none material.

### F7 — `check-trace.sh` pins `docs/inspect-a-run.md`, `docs/experiments.md` and two nav rows in `docs/README.md`
Claim: The trace checker and its self-test hard-code `docs/experiments.md`; the `docs/experiments.md` → `docs/examples.md` rename requires edits to both scripts and to the docs/README nav rows.
Status: VERIFIED
Evidence kind: source inspection
Evidence: `scripts/check-trace.sh` lines 97–198: `docs/inspect-a-run.md` must mention 21 class names that exist in `crates/hh-ledger/src/classes.rs`, never `action.effect.decided`, have exactly six `^\d+\.\s+\*\*` excerpt items, and cite the `packet_id`s of `docs/build/reports/2026-11-04-r5.43-s1-useful.json` and `…r5.44-ops-live-second.json`; `ex_rel = "docs/experiments.md"` (line 157) must contain `EX-01`…`EX-04` and each card's `run`; across both pages the tokens `fixture`, `scratch is not sandbox`, `input-required is not approval`, a match for `adaptation.{0,40}causal|adaptation — no causal`, and `new viewer` only as `no new viewer`; nav (lines 200–213): for `inspect-a-run.md` and `experiments.md`, ≥2 occurrences of `[name]` or `(name)` and the literal `name) | living |` in `docs/README.md`. `scripts/ci/test-check-trace.sh` lines 15, 33 (`EX-04`), 35 (`scratch is not sandbox`), 39 (replace `experiments.md` in docs/README), 41 (`cargo test -p hharness --test r5_45 ex04`) name the path and phrases.
Retrieved: 2026-11-29T19:27Z
Implication for the spec: The rename edits `check-trace.sh` (comment line 15, `ex_rel`, the nav tuple), `test-check-trace.sh`, the docs/README nav and mode rows, and keeps the honesty tokens. The banned-phrase leg (`causal efficacy|proven|guaranteed|statistically significant`) only fires if the word `not` is absent from both pages, so it is effectively inert.
Outline delta: CONFIRMS OL-15 (rename); EXTENDS OL-24 (inert honesty leg).
Limitations: none material.

### F8 — `check-contributing.sh` pins CONTRIBUTING lanes, issue/PR templates, CODEOWNERS and `hh` command citations
Claim: CONTRIBUTING.md edits must keep eight exact headings, five term lists, the "no ritual" intro and token confinement, and every `hh <noun> [verb]` it cites must exist in the CLI dispatch.
Status: VERIFIED
Evidence kind: source inspection
Evidence: `scripts/check-contributing.sh` lines 156–329: headings `## Report a problem or propose a change`, `### Report a failure without a run`, `### Report a wrong run or receipt`, `### Before you attach evidence`, `### Propose a change`, `### Show a fix works: verifyfixed`, `### Two routes that are not open yet`, `### Where a contribution lands` (each exactly once); term lists `NO_RUN_TERMS`, `RECEIPT_TERMS`, `PRIV_TERMS`, `VFIX_TERMS`; text before the first `### ` contains `internal question register`, `build ledger`, `manifest ticket ritual`; heading `### If you are implementing a manifest ticket` exists and `deferrals-open.sh`, `bm-row.sh`, `00_MANIFEST.md`, `docs/build/LEDGER.md` occur only inside it; gated lane contains `hharness-compact-evict-oldest`, `Scientific replication`, `separately admitted`, `not an ordinary`; `.github/pull_request_template.md` contains `(if applicable)`; `.github/ISSUE_TEMPLATE/bug_report.yml` and `config.yml` fields; `CODEOWNERS` keeps `* @SteveVitali` and `manifest ticket chain governs assigned`; `commands_real` parses `crates/hh-cli/src/cli.rs` dispatch pairs. `scripts/ci/test-check-contributing.sh` mutates `### Report a wrong run or receipt`, `including the exit code or signal`, `` `hh run export <run-id> --out <dir>` produces ``, `blocked until`, `unable to reproduce`, `stays gated until its`, `(SECURITY.md)`.
Retrieved: 2026-11-29T19:28Z
Implication for the spec: If W5 adds `hh help` or `hh --help`, CONTRIBUTING may cite it only once `cli.rs` dispatch carries the pair (or the leg learns flags). New good-first-issue templates must not drop bug_report.yml fields.
Outline delta: CONFIRMS OL-19 (labels/templates) constraint; EXTENDS OL-17 — CLI help changes interact with `commands_real`.
Limitations: none material.

### F9 — `check-living-docs.sh` scans `docs/research/` and `docs/design/` notes for personal paths; one in-flight launch note would fail
Claim: The living set is every tracked file except `docs/build/`, `docs/tickets/`, `docs/adr/`, root `research/`, fixtures and code; committed launch notes are therefore scanned, and one in-flight note contains a personal absolute path.
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence: `scripts/check-living-docs.sh` lines 27–31 (exclusions), 47 (pattern `/(Users|home)/<segment>` with placeholders `user|example|demo|runner|<…>`). Run 2026-11-29T19:28Z: "OK — 607 living files scanned, no personal paths" (tracked files only). `grep` over the untracked wave-1 notes finds a `/Users/<name>` path at `docs/research/44_hf-board-reference.md` line 273 (another row's in-progress note). The launch brief uses `~/…` paths, which pass.
Retrieved: 2026-11-29T19:58Z
Implication for the spec: Program notes and moved files under `docs/` stay in the living set; moving them under any `docs/` subtree other than `docs/build|tickets|adr` keeps them scanned.
Outline delta: EXTENDS OL-24 — the "secrets/paths" guardrail applies to the launch notes at commit time.
Limitations: The note-44 path may be removed before that row closes; reported for the coordinator, not edited.

### F10 — `check-site.sh` reads `docs/evidence.md`; the claims lexicon covers the site, the spine, evidence.md and the phase-1 record, and nothing else
Claim: The site checker's availability leg parses evidence-card states, so card edits are also site-checked; no checker scans README prose outside the spine or any new reader page for lexicon phrases.
Status: VERIFIED
Evidence kind: source inspection
Evidence: `scripts/check-site.sh` lines 453–545 (reads `docs/evidence.md`, requires `[replay-record]` to start `Available`, compares phase pages with publication records and card states); `scripts/ci/test-check-site.sh` line 25 seeds `docs/evidence.md`. `scripts/claims-lexicon.json` `site_banned` includes `winner`, `beats`, `no difference`, `statistically tied`, `best configuration`, … applied to every visible site string; `banned`/`record_banned` are used by check-position (F3). The Q-L1 finding phrase "winner's curse" contains the word-bounded `winner` and would fail the site lexicon if rendered on the site.
Retrieved: 2026-11-29T19:46Z
Implication for the spec: New reader pages (concepts, FAQ, results write-up) and the README body are outside every lexicon scan; C3 should either extend a checker or accept review-only enforcement. Any site copy naming the Q-L1 finding needs lexicon-safe wording (for example "selection-optimism shrinkage") or a registered conditional form.
Outline delta: EXTENDS OL-12, OL-21, OL-24.
Limitations: Lexicon matching of `winner's` inferred from the documented "case-insensitive and word-bounded" rule; not executed against a mutated site.

### F11 — CI path modes for docs edits
Claim: All five doc-surface checkers run on the docs-only fast path (`# ci-mode: both`); a README-only change is not a docs path and runs full CI; moved files under `docs/` stay docs paths.
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence: `.github/workflows/ci.yml` lines 160–201 (Example cards, Contribution routes, Reader spine + evidence cards, Annotated trace, Results site — each with `--head`), 282–293 (quickstart and run-examples gated full-path); `scripts/ci/fast-path.sh` (docs paths are exactly `docs/` and `research/`); `scripts/ci/docs-readers.allow` (232 literal-line entries; line 141 allowlists `crates/hh-lab/src/p4x.rs`'s `"docs/design/37_sweep-method.md#part-3"` literal). `bash scripts/ci/check-ci-gating.sh .github/workflows/ci.yml` → `OK` (2026-11-29T19:52Z).
Retrieved: 2026-11-29T19:47Z
Implication for the spec: A move confined to `docs/` keeps the fast-path classification; editing a checker under `scripts/` makes the PR full-path. A change to a docs-path literal in crate code needs the exact allowlist line updated.
Outline delta: CONFIRMS OL-24.
Limitations: Fast-path behaviour itself was not exercised (needs GitHub Actions).

### F12 — Baseline checker results at `844f199d`
Claim: Every docs checker and self-test is green at baseline; the supplemental dispatch guard is red with route HOLD.
Status: VERIFIED
Evidence kind: recorded execution
Evidence: macOS host, repository root, `TMPDIR` pointed at row scratch, source `844f199d` plus untracked notes (the `--head` modes test a clean clone of `844f199d`):

| Command | Started (UTC) | Result |
|---|---|---|
| `bash scripts/check-position.sh` / `--head` | 19:26:28Z / 19:26:29Z | OK — 14 legs green, rc 0 / rc 0 |
| `bash scripts/check-examples.sh` / `--head` | 19:27:07Z / 19:27:08Z | OK — 4 cards, 6 pins, 29 runner check ids, rc 0 / rc 0 |
| `bash scripts/check-trace.sh` / `--head` | 19:27:52Z | OK — all legs green, rc 0 / rc 0 |
| `bash scripts/check-contributing.sh` / `--head` | 19:28:29Z | OK — 12 check ids, rc 0 / rc 0 |
| `bash scripts/check-living-docs.sh` | ≈19:28:40Z | OK — 607 living files, rc 0 |
| `bash scripts/ci/test-check-position.sh` | 19:29:14Z | OK, 37 ok lines, 0 FAIL |
| `bash scripts/ci/test-check-examples.sh` | 19:30:28Z | OK, 15 ok lines |
| `bash scripts/ci/test-check-trace.sh` | 19:30:51Z | 9 passed / 0 failed |
| `bash scripts/ci/test-check-contributing.sh` | 19:32:00Z | OK, 20 ok lines |
| `bash scripts/ci/test-check-living-docs.sh` | 19:32:30Z | OK, 7 ok lines |
| `AGENT_SKILLS_ROOT=<agent-skills @ a135161a> bash docs/build/tools/check-supplement-guard.sh` | 19:42:32Z | **verdict FAIL, rc 1**; `route: HOLD — gate GATE-G39 pending — RETURN PASS`; ✗ `[dependency] R7.10: contract lacks a 'Depends on:' header`; ✗ `[nextticket] nextTicket 'DONE' is not a chain row`; ✗ `[chain-tip] … does not resolve to a commit`; ✗ two unexplained stock warnings (BUILD_INDEX duplicate seq at line 398 `325a`; `run-root.tar.gz` > 5 MB); no `frozen-source` errors |
| `bash scripts/check-site.sh --profile internal` / `public` | 19:51:16Z / 19:51:30Z | OK — 15 legs, rc 0 / rc 0 |
| `bash scripts/check-quickstart.sh` | 19:51:03Z → 19:59:37Z | rc 0 (F5) |
| `bash scripts/check-bm-tools.sh` | 19:51:57Z | OK |
| `bash scripts/check-live-evidence.sh` | 19:51:57Z | OK — 51 records, cumulative $25.2598 |
| `bash scripts/gen-revisit-triggers.sh --check` | 19:51:57Z | in sync |
| `bash scripts/ci/check-ci-gating.sh .github/workflows/ci.yml` | 19:51:57Z | OK |

`bash scripts/deferrals-open.sh` printed nothing (zero open rows). `git status --short` after all runs showed only untracked launch files and notes — no checker wrote into the tree.
Retrieved: 2026-11-29T19:26Z–19:59Z
Implication for the spec: Every docs change is measured against an all-green baseline. The guard is red at `main` independent of docs work. Manifest dispatch needs `PASS` with `DISPATCH — <id>`, so Round 8 needs the guard's Round-8 extension (H1/O4) before any ticket, including docs moves, dispatches.
Outline delta: EXTENDS OL-07 — guard readiness is a prerequisite for "drivable by orchestrate-build".
Limitations: `bash scripts/run-examples.sh` (full offline cards) and the stock external build-memory validator as a separate command were not run. The guard ran the stock validator internally.

### F13 — Inbound references to each move candidate
Claim: Inbound references are concentrated in historical records (tickets, build planning, ADRs, design notes) and in root `research/`, which cannot be rewritten; only `docs/README.md`, `docs/evidence.md` and the phase-1 record among living or historical reader docs link to the frozen corpus.
Status: VERIFIED (counts are scanner output; see limitations)
Evidence kind: recorded execution
Evidence: A stdlib Python scanner over `git ls-files -co --exclude-standard` (10,726 tracked files plus untracked notes) at `844f199d`, run 2026-11-29T19:34Z–19:42Z. "links" counts markdown links that resolve to the path, "full" counts textual `…docs/<name>` occurrences, "bare" counts the bare basename. "files" counts distinct referencing files by area (overlapping categories; a link written `../x.md` also counts in "full" only if it spells `docs/`). Self-references are excluded. `docs/<top>` includes the other program files themselves.

| Candidate | Referencing files | links / full / bare | Files by area |
|---|---|---|---|
| `1_harness_engineering_frontier_report.md` | 3 | 1 / 2 / 2 | docs top 1, `research/` 1, `spec/` 1 |
| `2_Harness_Engineering_Genealogy_…_v2.md` | 55 | 1 / 53 / 4 | docs top 2, `research/` 52, `spec/` 1 |
| `3_MetaHarness_Meta_Plan_…_Ledger.md` | 58 | 1 / 58 / 2 | docs top 1, `research/` 56, `spec/` 1 |
| `brief.md` | 25 | 27 / 1 / 9 | docs top 6, design 16, research notes 2, build/runs 1 |
| `decomposition-prompt.md` | 13 | 8 / 2 / 12 | docs top 6, build/planning 4, build/runs 1, design 2 |
| `OUTLINE_TRACE.md` | 25 | 50 / 0 / 9 | docs top 7, design 16, build/planning 1, research notes 1 |
| `research-ledger.md` | 29 | 32 / 1 / 13 | docs top 9, design 16, research notes 3, build/runs 1 |
| `evidence-and-adoption-spec.md` | **189** | 1,419 / 116 / 133 | tickets 89, ADRs 40, build/fixtures 18, build/pr 11, docs top 9, design 7, build/planning 6 (695 links), build/reports 3, scripts 2, build/tools 1, build/readouts 1, build/runs 1, build top 1 |
| `spec-ratification-review.md` | 4 | 4 / 0 / 6 | docs top 4 |
| `protocol-resource-review.md` | 5 | 5 / 0 / 7 | docs top 3, design 2 |
| `experiments-brief.md` | 10 | 7 / 7 / 9 | docs top 5, design 5 |
| `experiments-spec.md` | **144** | 815 / 186 / 7 | tickets 109, build/planning 5 (459 links), build/readouts 5, docs top 4, build/reports 4, ADRs 3, build/runs 3, build/tools 3, design 2, research notes 2, results 1, build/fixtures 1, build/pr 1, build top 1 |
| `experiments-research-ledger.md` | 17 | 8 / 11 / 10 | design 6, docs top 5, build/runs 2, build/planning 1, build/pr 1, build top 1, research notes 1 |
| `experiments-OUTLINE_TRACE.md` | 12 | 7 / 9 / 9 | design 8, docs top 4 |
| `experiments-decomposition-prompt.md` | 82 | 6 / 79 / 5 | tickets 75, docs top 3, build/planning 3, build/readouts 1 |
| `launch-brief.md` | 3 | 5 / 1 / 4 | docs top 2, research notes 1 |
| `launch-research-ledger.md` | 2 | 2 / 0 / 1 | docs top 1, research notes 1 |
| `launch-OUTLINE_TRACE.md` | 2 | 3 / 0 / 2 | docs top 1, research notes 1 |
| `experiments.md` (rename) | 18 | 2 / 24 / 11 | docs top 6, build/runs 2, build/pr 2, build top 2, design 3, scripts 2, build/reports 1 |
| `docs/research/` (directory) | 66 | 114 / 171 / — | design 30, tickets 15, docs top 9, build/planning 3, build/reports 2, others 1 each, scripts 1 |
| `docs/design/` (directory) | 73 | 362 / 421 / — | tickets 37, docs top 11, build/planning 3, build/reports 4, ADRs 4, build/runs 3, design-from-research 2, build/fixtures 2, build/pr 2, scripts 2, crates 1, results 1, build top 1 |

Living or reader-surface referrers (outside the program files themselves): `docs/README.md` links all 15 tracked candidates and `experiments.md`; `docs/evidence.md` links `evidence-and-adoption-spec.md#s1` (lines 450, 553, 561–565) and `research/01_…`, `research/04_…`, `research/05_…`, `design/06_…` in its pinned claims map; `docs/results/phase1-execution-surface-replay.md` (historical) line 104 links `../experiments-spec.md`; no README, CONTRIBUTING, MAINTAINING, GOVERNANCE, AGENTS or getting-started link. `spec/CANONICAL_SPEC.md` names `docs/1_…`, `docs/2_…`, `docs/3_…` as "doc 1/2/3" in plain text. No file contains a `github.com/SteveVitali/HarnessHarness/blob|tree/main/…` URL; the site's source links are commit-pinned (`scripts/site/hhsite/sitepages.py` lines 136, 348).
Retrieved: 2026-11-29T19:42Z
Implication for the spec: Historical and frozen referrers (≈ 600 files across candidates) can only be served by a stub at the old path. The living rewrite set is small: `docs/README.md`, the `docs/evidence.md` claims map, and any new pages.
Outline delta: CONFIRMS OL-15 / thesis T6 for markdown referrers (a stub at the old path keeps every link resolving); see F14–F16 for code, guard and outbound-link breakage that a stub does not fix.
Limitations: A bare basename (for example `brief.md`) may occasionally name another file; plain-text relative mentions (`../brief.md`) were counted only when they resolve. Root `research/` and `spec/` mentions are plain-text citations, not links. Files under `docs/build/logs/` are gitignored and were not scanned.

### F14 — Non-markdown consumers of move candidates (complete list from the scan)
Claim: Ten code/script locations name a move-candidate path; five open the file at run time, and two of those gate CI or dispatch.
Status: VERIFIED
Evidence kind: source inspection
Evidence (file:line — behaviour):
1. `scripts/check-position.sh:165` — opens `docs/evidence-and-adoption-spec.md` and parses §1.1–§1.4 tables; **CI step "Reader spine + evidence cards"**. A stub at the old path fails `[canon]`.
2. `scripts/ci/test-check-position.sh:28` — copies `docs/evidence-and-adoption-spec.md` into seeds; `:176` mutates `](research/04_audiences-and-jobs.md)` in docs/evidence.md (breaks if the docs/research move rewrites that link).
3. `docs/build/tools/supplement_guard.py:1516` (`spec_rel = "docs/evidence-and-adoption-spec.md"`), `:52` (`SPEC6 = "docs/experiments-spec.md"`), `:1512–1515` (digests both), `:261–284` / `:460–484` (coverage `supplement` path + `supplement_sha256`), `:583–591` (round-6 `literal_source` opened, `literal_source_sha256` compared) — **the manifest dispatch guard** (F15).
4. `docs/build/tools/check_round6_coverage.py:31,55,170` — opens `docs/experiments-spec.md`, compares sha256 with the register (legacy tool; its legs are folded into the guard, per guard line 767).
5. `docs/build/fixtures/supplement-guard/run-fixtures.sh:24–27` — `cp docs/evidence-and-adoption-spec.md docs/experiments-spec.md`, `cp docs/research/*.md`, `cp docs/design/*.md` into fixture roots; `cases/x-synthesis-literal/patch.sh:9` sets `literal_source = "docs/design/40_program-plan.md"`.
6. `docs/build/fixtures/dispatch-driver/run-fixtures.sh:58` — `cp docs/evidence-and-adoption-spec.md`.
7. `scripts/check-trace.sh:15,157,207` and `scripts/ci/test-check-trace.sh:15,33,35,39,41` — `docs/experiments.md` (F7); **CI step "Annotated trace"**.
8. `crates/hh-lab/src/p4x.rs:392` — emits `analysis_plan_ref: "docs/design/37_sweep-method.md#part-3"` (an identity string, not opened) + its literal allowlist line `scripts/ci/docs-readers.allow:141`.
9. `scripts/site/assets/tokens.css:2` — comment citing `docs/design/39_results-site.md` (no read).
10. `research/briefs/gen_briefs.py:36,37,67` — frozen prompt template naming `{ROOT}/docs/2_…` and `{ROOT}/docs/3_…`; not invoked anywhere (`grep` finds no caller).
Data records that contain candidate paths as identity strings (not opened by any reader found): `docs/build/planning/2026-11-07_round6-coverage.json` (opened by the guard, item 3), `docs/build/planning/2026-10-30_evidence-coverage.json` (`supplement`, opened by the guard; its other `design/NN_…` mentions are inside `literal_row` text), `docs/build/planning/2026-10-30_evidence-legacy-baseline.json` (1), `docs/build/fixtures/dispatch-driver/cases/*/transcript.json` (16 mentions), `docs/build/reports/2026-11-20-fp-p4x-prereg.json`, `…2026-11-21-fp-p4x-prereg.json`, `…2026-11-21-fp-p4x-prereg-gen3.json` (`docs/design/37…`), `docs/build/reports/2026-11-08-fp-exclusion-record.json` (`docs/research/25_tb21-harbor.md`, 5). `.github/workflows/*.yml` name no candidate path directly; CI reaches them through items 1 and 7.
Retrieved: 2026-11-29T19:43Z–19:47Z
Implication for the spec: Items 1–7 must change with any move that relocates their files; items 8–10 and the data records stay byte-identical (identity strings and historical records), served by stubs.
Outline delta: CORRECTS OL-15 / thesis T6 — a stub alone does not keep the frozen corpus "without breaking any … checker or guard": check-position, the guard and its fixtures read the bytes, not a link.
Limitations: Consumers that build paths dynamically from other tokens (for example `os.path.join("docs", name)`) would not match a literal scan. The guard and dispatch-driver Python were read around every `path`/`open` call. Other `docs/build/tools/*.py` were checked for top-level `docs/*.md` literals only.

### F15 — The dispatch guard is data-driven by historical registers and byte-pins moved files
Claim: The guard resolves two specs and 17 note paths from append-only planning registers and compares file sha256 to recorded digests, so relocation must happen in the guard (a relocation map) rather than in the historical registers. Byte preservation keeps the digests valid.
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence: `docs/build/planning/2026-10-30_evidence-coverage.json` top-level `supplement: "docs/evidence-and-adoption-spec.md"` + `supplement_sha256`; `docs/build/planning/2026-11-07_round6-coverage.json` `supplement: "docs/experiments-spec.md"` and candidate `literal_source` values over 18 distinct paths: `docs/experiments-spec.md` (32), `docs/design/30_…`–`40_…` (11 files, 23–42 each) and `docs/research/24_…`–`29_…` (6 files, 14–22 each), each with `literal_source_sha256`. Guard code: `supplement_guard.py` lines 275–284 (`supplement {sup_rel!r} missing` / `supplement sha256 drifted`), 583–593 (`literal_source … missing` / `literal_source_sha256 drifted` / `literal_row is not verbatim in`). The baseline run (F12) has no `frozen-source` errors, so all 20 pins currently hold.
Retrieved: 2026-11-29T19:45Z
Implication for the spec: A move ADR must (a) `git mv` frozen bytes unchanged (sha256 recorded before/after), (b) add a committed relocation map consulted by `supplement_guard.py`'s path resolution (`self.path`), check-position and the fixtures, and (c) never hash a stub as a source. Rewriting the planning registers would violate their historical mode.
Outline delta: EXTENDS OL-15, OL-24 — the move is a guard change, with its own fixture case (missing map entry must fail).
Limitations: The guard's other inputs (manifest, tickets, readouts, `docs/build/*`) are not move candidates and were not traced.

### F16 — Moving byte-frozen files to a different directory depth breaks their outbound relative links
Claim: Frozen files cannot be edited, so any move that changes their directory depth leaves their relative links to `../crates/`, `../spec/`, `build/…` and sibling docs pointing at wrong locations. The notes trees carry most of these links.
Status: VERIFIED
Evidence kind: recorded execution
Evidence: Link census 2026-11-29T19:47Z (relative markdown links; all currently resolve): `OUTLINE_TRACE.md` 381 (all into `design/`, `research/`, other program files), `evidence-and-adoption-spec.md` 59 (9 outside the docs program/note set: `../CONTRIBUTING.md`, `../GOVERNANCE.md`, `../MAINTAINING.md`, `../spec/CANONICAL_SPEC.md`, five `../spec/sections/*.md`), `research-ledger.md` 38 (`../MAINTAINING.md`, `../crates/AGENTS.md`, `../spec/CANONICAL_SPEC.md`, `build/LEDGER.md`, `build/README.md`), `experiments-spec.md` 35 (`../MAINTAINING.md`, `../spec/CANONICAL_SPEC.md`), `experiments-research-ledger.md` 25 (`build/LEDGER.md`), `decomposition-prompt.md` 11 (`../MAINTAINING.md`), `protocol-resource-review.md` 13, `spec-ratification-review.md` 8, `brief.md` 3, the three founding reports 0. The 43 tracked notes in `docs/research/` + `docs/design/` hold ≈ 718 relative links; by target: `crates/` 272, `docs/build/` 81, `docs/design/` 81, `docs/research/` 64, `spec/` 24, `scripts/` 19, `.github/` 9, `docs/adr/` 9, plus top-level docs (`brief.md` 21, `research-ledger.md` 20, `OUTLINE_TRACE.md` 19, …).
Retrieved: 2026-11-29T19:47Z
Implication for the spec: C2 must choose between (i) a target tree that keeps sibling structure and accepts a documented, counted set of broken outbound links in frozen bytes (readers follow the stub or a commit permalink), (ii) moving only files whose outbound links survive (the three founding reports have none), or (iii) a dated, ADR-authorized link-only amendment protocol, which changes bytes and so needs guard re-pinning. The move ADR records the before/after census either way.
Outline delta: CORRECTS OL-15 / thesis T6 — "without breaking any historical record" is false for outbound links of moved frozen files unless the design handles them.
Limitations: Moving everything together under one parent at the same relative layout keeps intra-set links; links to `../crates/`, `../spec/`, `build/` still break once depth changes.

### F17 — `docs/research/` and `docs/design/` are shared by three programs, including the in-flight launch program
Claim: The notes trees hold the evidence/adoption (01–23), experiments (24–42) and launch (43–58, reserved) programs; the launch ledger and CONVENTIONS address notes by these paths.
Status: VERIFIED
Evidence kind: source inspection
Evidence: `docs/launch-research-ledger.md` rows A1–H1 reserve `research/43_…`–`design/58_…`; `docs/research/CONVENTIONS.md` line 21–22 ("Research findings go under `docs/research/`; design findings go under `docs/design/`"); `docs/README.md` mode rows for `research/` and `design/`; evidence.md claims map (F13).
Retrieved: 2026-11-29T19:30Z
Implication for the spec: Moving the notes trees mid-program breaks the launch ledger's reserved paths and the self-test at `test-check-position.sh:176`. A move belongs after O3 freezes this ledger, or the notes trees stay put while only the top-level program files move.
Outline delta: EXTENDS OL-15 — sequencing constraint for H1.
Limitations: none material.

### F18 — `docs/status.md` stale and contradictory statements
Claim: At least nine statements in `docs/status.md` are superseded by committed records, three of them in the round-7 section.
Status: VERIFIED
Evidence kind: source inspection + recorded execution (deferrals-open, site fetch)
Evidence (status.md line → superseding record):
1. L10–21 "As checked on **2026-10-27** … Crates.io publication is incomplete … `hharness-kernel` and the `hharness` facade are unavailable" → contradicted 8 lines later by L29–38 "*Update 2026-10-28 (R4.18):* … all 49 publishable crates are at `0.1.0`" (`docs/build/reports/2026-10-28-launch-record.md`). The reader is left to reconcile them.
2. L24–27 "The recorded launch checklist still has pending work, and the build ledger has not recorded launch closeout" → contradicted by L29–33 ("the launch checklist is COMPLETE … `projectStatus: DONE`").
3. L163–166 "the recorded #414–#418 stack-CI red span awaits its operator-ruled 'Fix with allowlist' repair (GATE-G32 item I-3) before Phase-B merges" → `docs/build/LEDGER.md` line 1567 "**I-3 done — reader allowlist repair** … 2026-11-19T16:56Z"; `main` is at #431.
4. L184–189 the P4-C outcome "`inconclusive{unresolved_cell}` — 367/370 slots resolved" as the standing result → superseded by `docs/build/reports/2026-11-28-fp-p4c-confirmation-completion.json` (GATE-G39 PASSED, signed 2026-11-28): `packet_disposition` "executed — no selected member was confirmed different from the baseline at Holm α = .05 on 37 held-out tasks", `statement_confirmatory` "… V1 — not confirmed; interval includes 0", cost rows baseline 10,597,576 µ$ / V1 6,321,070 µ$ (185 slots each). Neither GATE-G39 nor the 2026-11-28 completion is mentioned anywhere in status.md.
5. L193–197 "**The packet is not on the results site** — adding it as a phase-4 input trips the publication pin … its site surface is a typed absence" → `docs/build/readouts/GATE-G38.md` "Status: PASSED"; `docs/results/publication/phase-4-2026-11-26.json` (GATE-G38) and `phase-4-2026-11-28.json` (GATE-G39, supersedes 11-26); the deployed `/phase-4/` page, fetched 2026-11-29T19:48Z, contains "370/370" and "interval includes 0" (audit D-b confirmed and extended).
6. L199 "8 open deferral rows" → `bash scripts/deferrals-open.sh` prints zero rows (2026-11-29T19:47Z).
7. L205–206 "The P4-C ≥24 h provider confirming read stays `pending{clock}`" → `docs/build/reports/2026-11-27-fp-p4c-settle-confirm-read.json` (`read_at` 2026-11-27T07:30:00Z, status 200) exists; whether it discharges the item is A1's to confirm.
8. L149–151 / L142–148 the dataset "flipped to public at pinned revision `a11591e9…`" as current → `phase-4-2026-11-28.json` `dataset.revision` `65d470e5…` (re-pinned `a11591e9 → 9a3feaaa → 65d470e5`, supersession reason names a task-baked `hf_` credential, "treated as exposed").
9. Structure: the page has no current-state summary; "Round-5/6/7" sections are dated update paragraphs, oldest first within the Availability section.
Retrieved: 2026-11-29T19:36Z–19:48Z
Implication for the spec: W3-3's "current state above verbatim dated history" is necessary. The current-state table must cite GATE-G38, GATE-G39, the 2026-11-28 completion packet and publication record, zero open deferrals, and the dataset re-pin, with numbers taken only from A1's claims register.
Outline delta: CONFIRMS and EXTENDS OL-14 — beyond D-b's P4-C sentence, items 1–4 and 6–8 are also stale.
Limitations: Items 4, 7 and 8 interpret packet fields; A1 owns the authoritative reading of the P4-C numbers.

### F19 — Other stale or defective statements in reader surfaces
Claim: `docs/results/README.md`, `docs/README.md`, `docs/evidence.md`, `docs/results/publication/README.md`, `docs/getting-started.md`, `CHANGELOG.md` and the README spine each carry a superseded or defective statement.
Status: VERIFIED (except item 4b, PARTIALLY VERIFIED)
Evidence kind: source inspection + recorded execution
Evidence:
1. `docs/results/README.md`: (a) line 27 is a blank line inside the publication table, so lines 28–35 are not table rows on GitHub. Per GFM, "The table is broken at the first empty line" (<https://github.github.com/gfm/>, tables extension, retrieved 2026-11-29T19:52Z), and the following pipe lines lack a delimiter row, so they render as a paragraph. (b) No row for `phase-4-2026-11-28.json` (GATE-G39) or the 2026-11-28 completion packet. (c) Lines 41–43 and 74–76 give the dataset as "public at pinned revision `a11591e9…`" and "the `a11591e9…` dataset pin is carried untouched", and lines 73–75 say "the sanitized archive upload, fresh scans and a dataset revision re-pin are deferred". All three are superseded by `phase-4-2026-11-28.json` (archive uploaded, re-pinned to `65d470e5…`).
2. `docs/README.md` line 30: the P4-C row says "not on the site — [publication-gate pending](results/README.md#phase-4-second-pass--not-yet-published-publication-gate-pending)". The statement is stale (F18 item 5), and the anchor no longer exists: the heading is now "Phase-4 second pass — published under GATE-G38". An anchor scan of 486 repo-relative links in 25 living docs found this as the only broken anchor. No checker verifies anchors: every `link_failures` splits on `#` and checks file existence only.
3. `docs/results/publication/README.md` lines 4–5: "**Until GATE-G22 is decided, this directory holds no records and nothing is public.**". GATE-G22 passed and 22 records exist.
4. `docs/evidence.md` [results-site] card (lines 276–312): (a) cites `phase-3/4-2026-11-19-flip.json` as "the superseding records", though they are superseded by the 2026-11-20 flips and, for phase 4, by 2026-11-26 and 2026-11-28. It also names dataset revision `a11591e9…` and does not mention the phase-4 second pass. (b) "Phase 2 renders its designed absent state: 'not yet published — publication gate pending', no numbers" matches the deployed `/phase-2/` page (fetched 2026-11-29T19:48Z: "Not yet available … awaits schema comparative-quote/1 gate FP-S", the audit's S1) but sits beside committed phase-2 publication records. Which is "truth" depends on B1's S1 repair. The [config-sweep] card (lines 337–355) describes only the first-pass withhold.
5. `docs/getting-started.md` lines 196–199: "The presence of individual crates on crates.io does not guarantee that the full package set has been published" — stale relative to the R4.18 update (all 49 published at 0.1.0). The release table names only v0.1.0, whose archives predate rounds 5–7 (D1/D2).
6. `CHANGELOG.md`: `[Unreleased]` contains only the 2026-10-27/28 availability notes; rounds 5–7 are unsummarized (audit D-g confirmed).
7. `README.md` spine lines 40–42: "the results site renders that pinned record and the first-pass phase-3/4 pages". This omits the phase-4 second pass and its completion, now rendered, and is silent on phase 2.
Retrieved: 2026-11-29T19:36Z–19:52Z
Implication for the spec: C3's set of edits is concrete: fix the results table, add 11-28 rows and the dataset re-pin, repair the docs/README P4-C row and anchor, refresh the publication README opener, the evidence cards (within the F3/F4 pins), getting-started's crates text and the spine's site clause. An anchor-checking leg would prevent recurrence.
Outline delta: EXTENDS OL-14, OL-09, OL-03 — staleness is not confined to status.md.
Limitations: Item 4b depends on B1's root cause for S1. The anchor scan used GitHub-style slugging approximated in Python.

### F20 — Internal vocabulary on the first screen
Claim: A newcomer's first screens carry project-internal vocabulary without definitions, densest in `docs/results/README.md` and `docs/status.md`. README prose has few typed IDs but conceptual jargon throughout the spine.
Status: VERIFIED (counts); the "undefined" judgement is reader assessment
Evidence kind: source inspection
Evidence: Counts over each file's first 40 lines / whole file (regex families: GATE/HUMAN/ADR/REQ/DF/BL/Q ids; ticket ids such as `R5.43`, `L4.7`; typed tokens `x{…}`; schema ids `hh-*/1`; hex digest fragments): `README.md` 0/0, 0/0, 0/0, 1/1, 0/0; `docs/status.md` 1/33, 1/9, 0/14, 0/3, 0/2; `docs/evidence.md` 0/22, 0/6, 0/16, 0/15, 0/3; `docs/results/README.md` **33/37**, 0/0, 3/8, 4/4, **14/18**; `docs/getting-started.md` 0/0, 0/0, 0/0, 1/2, 0/0; `docs/README.md` 1/13, 0/0, 1/1, 0/4, 0/0. Terms met in README lines 1–56 without definition or link: "kernel", "Laboratory", "provenance", "event ledger", "`hh-embed/1`", "MCP and ACP surfaces", "the MetaHarness research program", "useful-task recipe", "fixture model", "bounded round-5 execution attempt … honestly recorded as failed", "fixture-verified", "phase-1 execution-surface replay record", "internal record, not outside-verified", "first-pass phase-3/4 pages", "receipt", "example cards", "EX-01", "two-arm Lab lesson", "sealed submission", "bounded cap edit", "confined-effect matrix", "labelled fixtures". status.md opens with a dated availability check and a crates.io statement that L29 contradicts. evidence.md opens with "First value", "useful-task, teaching, receipt/replay, and study readiness" and S1/S3 later. results/README opens with "`live-executed` (ADR-0363 owns that class)", `hh-p4-c-confirmation/1`, `inconclusive{unresolved_cell}`, `hh-site-data/1`, `REQ-XF-128/129`, `inputs_digest`, GATE-G22/G31/G38, HUMAN-H17/H20, "flip record", "W4x re-pinned".
Retrieved: 2026-11-29T19:49Z
Implication for the spec: A glossary (D-e) plus a first-screen jargon budget for README, status, results README; the spine's pinned entry strings and "not outside-verified" can remain, placed after a plain intro (F3).
Outline delta: CONFIRMS OL-01, OL-13, OL-16 (glossary).
Limitations: The token-count regexes are crude and undercount conceptual jargon.

### F21 — Diagrams in living docs
Claim: The living docs carry exactly one diagram, a Mermaid flowchart in `docs/architecture.md`; there are no images in any living doc and no `docs/assets/`; GitHub renders fenced `mermaid` blocks in Markdown files.
Status: PARTIALLY VERIFIED (rendering on github.com not observed directly)
Evidence kind: source inspection + web source
Evidence: `grep '```mermaid'` across tracked Markdown: `docs/architecture.md` lines 14–28 (a `flowchart TD` with 11 nodes), plus frozen `docs/3_MetaHarness_Meta_Plan_and_Research_Ledger.md` (1), `spec/sections/04-architecture-overview.md` (1) and `spec/CANONICAL_SPEC.md`. No `![…](…)` image references in README, docs top-level, `docs/results/`, foreign, scripts READMEs, spikes, CONTRIBUTING or MAINTAINING. Tracked images outside harvest fixtures: `scripts/site/assets/favicon.svg`, `scripts/site/assets/glyphs.svg` (site only). GitHub Docs "Creating diagrams" (<https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams>, retrieved 2026-11-29T19:48Z): "Diagram rendering is available in … Markdown files", using a fenced block with the `mermaid` identifier. A direct fetch of the github.com blob page returned HTTP 503 (2026-11-29T19:49:10Z).
Retrieved: 2026-11-29T19:48Z
Implication for the spec: Mermaid is a viable in-Markdown diagram format for GitHub readers (sequence and flowchart). A committed SVG in `docs/assets/` is needed for the README hero and the PyPI/crates/HF surfaces that do not render Mermaid. `check-living-docs` scans `.svg` text (not excluded), so SVGs must contain no personal paths.
Outline delta: CONFIRMS OL-02 / audit D-f.
Limitations: The architecture diagram's actual GitHub render was not observed; crates.io README rendering of Mermaid was not checked.

## Answer and completion assessment

**Inventory.** The reader layer is small and mostly sound (architecture, reference, getting-started, CONTRIBUTING, foreign READMEs). The README, status, results README and evidence cards are accurate to their checkers but written for the build record. status.md, results/README, docs/README, publication/README, evidence.md cards, getting-started and CHANGELOG carry superseded statements (F18, F19). The mode map has non-standard labels and omits the launch files and two scripts READMEs (F2).

**Pins.** The README rewrite is constrained by the spine contents (not its position), the quickstart and quickstart-live markers and block, exact self-test substrings including one line wrap, and the docs/README nav literals (F3–F7). Two self-test mutations pass incidentally (F4). README prose outside the spine and every new reader page are outside all lexicon scans (F10). All docs checkers and self-tests are green at `844f199d`; the dispatch guard is red with route HOLD (F12).

**Moves (Q-L5).** Markdown referrers (≈600 historical files) are served by stubs (F13). Stubs do **not** suffice for: check-position and its self-test (read `docs/evidence-and-adoption-spec.md` bytes), the supplement guard and its fixtures (resolve 20 paths from historical registers and byte-pin them), check-trace and its test (`docs/experiments.md`), and the outbound relative links inside moved frozen bytes when depth changes (F14–F16). The notes trees are in use by the in-flight launch program (F17). Thesis T6 holds only with a guard relocation map, checker path updates, byte-preserving `git mv`, an explicit outbound-link policy and post-O3 sequencing.

**Settled:** the inventory, the pins, the consumer list, the baseline results and the staleness list. **Acceptable uncertainty:** quality and Diátaxis judgements, the GitHub render of Mermaid, and the authoritative P4-C completion reading (A1). **Technical blockers:** none for C2/C3 design. The guard's red baseline is a Round-8 dispatch prerequisite for H1, not a docs blocker.

## Open questions

1. **Outbound links of moved frozen bytes (F16).** Should the move accept a counted set of broken outbound links in frozen files, restrict moves to files whose links survive, or authorize a link-only amendment protocol? Owner: C2. Affects C2, H1. An operator decision is likely needed, since the choice qualifies Q-L5's "without breaking" intent.
2. **Notes-tree timing (F17).** Do `docs/research/` and `docs/design/` move at all, and if so after O3? Owner: C2/H1. Affects C2, H1, O3. No operator decision unless C2 proposes moving them mid-program.
3. **Guard red at baseline (F12).** The guard's Round-8 extension (`nextTicket DONE`, chain-tip, R7.10 `Depends on:`, two unexplained stock warnings, route HOLD "GATE-G39 pending" although G39 PASSED) must be designed before any Round-8 dispatch. Owner: H1. Affects O4. No operator decision for the design; the gate/route semantics may need one.
4. **Phase-2 card truth (F19 item 4b).** Does `docs/evidence.md` describe the deployed absent page or the committed phase-2 publication records? Owner: B1 (S1 root cause), then C3. No operator decision.
5. **In-flight note path (F9).** `docs/research/44_hf-board-reference.md` line 273 contains a personal absolute path that would fail `check-living-docs` on commit. Owner: coordinator / row A2. No operator decision.
6. **"Winner's curse" wording (F10).** The Q-L1 finding name trips the site lexicon's `winner` if rendered on the site. Owner: B2/E2. Affects B3, C3, E2. No operator decision unless the lexicon itself changes (a §9.4 dated note).

## Spec requirements emitted

| ID | Requirement (candidate) | Rationale / source | OL | Proposed acceptance |
|---|---|---|---|---|
| REQ-LC-001 | The README keeps one `<!-- spine:begin -->`…`<!-- spine:end -->` block containing `Run a useful task`, `Inspect a recorded result`, `Learn offline` exactly once each in `- **<entry>** — *<state>*` form, a troubleshooting/report exit, the results-site URL exactly once, and the phase-1 record link with "not outside-verified"; the block may move below a reader-first introduction. | F3 | OL-13 | `check-position.sh` and `--head` green after commit |
| REQ-LC-002 | Any README or `docs/evidence.md` edit that changes a substring mutated by `scripts/ci/test-check-position.sh` (F4 list, including the wrapped `…or a\n[report](CONTRIBUTING.md)`) updates that mutation in the same commit with an equivalent negative case. | F4 | OL-13, OL-24 | `test-check-position.sh` green; diff review shows each changed pin's mutation changed |
| REQ-LC-003 | The hermetic quickstart keeps the literal `<!-- quickstart:begin -->`/`<!-- quickstart:end -->` lines, one ```` ```sh ```` block that clones `https://github.com/SteveVitali/HarnessHarness.git`, `cd HarnessHarness`, and prints `"connectivity":"ok"`, `"class":"lifecycle.run.finished"`, `"status":"succeeded"`, `"stop_reason":{"kind":"completed"}`; any change to these assertions edits `check-quickstart.sh` in the same commit; the live block keeps `<!-- quickstart-live:begin/end -->`. | F5 | OL-13, OL-17 | `check-quickstart.sh` green on the committed head |
| REQ-LC-004 | The README states the measured source-build time next to the quickstart, with the platform and date of the measurement. | F5 | OL-13, OL-22 | Statement cites a dated timing record (≈8.5 min, macOS, 2026-11-29, warm registry) or a fresher E2 measurement |
| REQ-LC-005 | A restructured `docs/README.md` keeps, for `evidence.md`, `inspect-a-run.md` and the example-families page, ≥2 bare-form links (`(name)` or `[name]`) and a mode-table cell ending `name) | living |`. | F3, F7 | OL-15 | `check-position.sh`, `check-trace.sh` green both modes |
| REQ-LC-006 | Renaming `docs/experiments.md` to `docs/examples.md` updates `scripts/check-trace.sh` (lines 15, 157, 207), `scripts/ci/test-check-trace.sh` (lines 15, 33, 35, 39, 41), the docs/README nav and mode rows and living links, leaves a stub at the old path, and does not modify `check-examples.sh`. | F6, F7, F13 | OL-15 | `check-trace.sh` both modes + `test-check-trace.sh` green; no living link targets the old path except the stub |
| REQ-LC-007 | Every frozen file moved under Q-L5 is moved with `git mv` and byte-identical content; the move ADR records each file's sha256 before and after. | F15 | OL-15, OL-24 | Recorded digests equal; guard reports no `frozen-source` error |
| REQ-LC-008 | `docs/build/tools/supplement_guard.py` resolves historical register paths (`supplement`, `literal_source`) through a committed, append-only relocation map, without rewriting the planning registers, and verifies digests against the moved file, never a stub. | F14, F15 | OL-15, OL-07 | Guard diagnostic set equals the pre-move baseline; a new fixture case with a missing map entry fails `frozen-source` |
| REQ-LC-009 | `scripts/check-position.sh` and `scripts/ci/test-check-position.sh` read the round-5 supplement from its new path (or via the same relocation map); the guard and dispatch-driver fixture scripts copy from the new paths. | F14 | OL-15 | `check-position.sh` both modes, `test-check-position.sh`, both `run-fixtures.sh` green |
| REQ-LC-010 | The move design states its outbound-link policy for byte-frozen files and records a before/after relative-link census per moved file; no breakage is silent. | F16 | OL-15 | Census table in the move ADR; reviewer recomputes it |
| REQ-LC-011 | Each moved path keeps a stub at the old path that exists (so historical links and existence-only checker legs resolve), links the new path repo-relatively, carries a mode marker, and contains no `banned`/`record_banned` lexicon phrase. | F13, F14 | OL-15 | Link census of all historical/frozen referrers resolves 100 % before and after; stub lint |
| REQ-LC-012 | Living documents (README, `docs/README.md`, the `docs/evidence.md` claims map, status, results README, GOVERNANCE, AGENTS files) are rewritten to new paths; historical and frozen records are not rewritten. | F13 | OL-15, OL-24 | `grep` over the living set finds old paths only in stubs; `git diff --stat` touches no historical file other than moved bytes |
| REQ-LC-013 | `docs/research/` and `docs/design/` are not moved while the launch research ledger is unfrozen; any later move updates `test-check-position.sh:176`, the evidence.md claims map, `CONVENTIONS.md` and the guard map. | F14, F17 | OL-15 | Ledger frozen (O3) before the move ticket; checks green |
| REQ-LC-014 | Identity strings that name candidate paths in code and packets (`crates/hh-lab/src/p4x.rs:392`, prereg/exclusion packets, dispatch transcripts) stay byte-unchanged; if code changes a docs-path literal, the exact `scripts/ci/docs-readers.allow` line changes with it. | F11, F14 | OL-24 | `check-ci-gating.sh` green; packet digests unchanged |
| REQ-LC-015 | `docs/status.md` opens with a dated current-state table (runtime, release, experiments, site, dataset, known gaps); the dated updates move verbatim under History; the statements in F18 items 1–8 are corrected in the current-state layer with citations to GATE-G38, GATE-G39, `2026-11-28-fp-p4c-confirmation-completion.json`, `phase-4-2026-11-28.json`, zero open deferrals and the I-3 repair. | F18 | OL-14 | Every current-state cell cites a committed record; numbers appear in A1's claims register |
| REQ-LC-016 | `docs/results/README.md` renders each table as a single GFM table, lists the 2026-11-28 completion packet and `phase-4-2026-11-28.json`, states the current dataset revision, and gains a plain summary above the gate tables. | F19 | OL-03, OL-14 | GitHub render shows one table per section; rows equal `docs/results/publication/*.json` |
| REQ-LC-017 | A docs checker verifies anchors (not only files) for repo-relative links in living documents, with a mutation self-test. | F19 item 2 | OL-01, OL-24 | Zero broken anchors on the rewritten set; mutated anchor fails |
| REQ-LC-018 | The stale P4-C row and broken anchor in `docs/README.md` and the opening sentence of `docs/results/publication/README.md` are corrected. | F19 | OL-14, OL-15 | Anchor leg green; text cites GATE-G38/G39 |
| REQ-LC-019 | The `docs/evidence.md` [results-site] and [config-sweep] cards describe the phase-4 second pass and its completion and the current dataset pin, keep `Available — internal record; not outside-verified`, and preserve the pinned links (`phase-1-2026-11-09.json`, `phase-4-2026-11-19-flip.json`) or update their mutations. | F3, F4, F10, F19 | OL-09, OL-14 | `check-position.sh`, `check-site.sh` both profiles and `test-check-position.sh` green |
| REQ-LC-020 | `check-position.sh`'s record leg verifies that each publication card links a record for its own phase, and `test-check-position.sh` asserts the leg id each mutation targets (so (l) and (o) cannot pass via `[links]`). | F4 | OL-24 | Mutation (l) with a `docs/results/README.md` placeholder present still fails on `[record]` |
| REQ-LC-021 | A checker leg ties each README spine entry's italic state to the corresponding evidence card state (or a declared mapping), with a mutation test. | F3 | OL-13, OL-24 | Mutating `*not yet available*` to `*available*` fails |
| REQ-LC-022 | The `banned` and `record_banned` lexicon scan extends to the full README and to every new reader page (concepts, tutorial, how-experiments-work, reproduce, glossary, FAQ, results write-up), or the spec records review-only enforcement for them explicitly. | F3, F10 | OL-12, OL-21, OL-24 | Appending a banned phrase to the README body or a new page fails the extended scan |
| REQ-LC-023 | The docs mode map lists every human-facing file, including the launch program files, `scripts/examples/README.md` and `scripts/site/README.md`, with a mode from a closed, documented vocabulary; GOVERNANCE's frozen-corpus section names the frozen program set or its subtree. | F2 | OL-15, OL-24 | Script compares tracked human-facing `*.md` against map rows; zero unmapped |
| REQ-LC-024 | `docs/getting-started.md`'s crates.io hedge and release table, and the README spine's site clause, reflect the current release and site state (after D2's release). | F19 items 5, 7 | OL-13, OL-18 | Statements cite the crates.io API read and the publication records |
| REQ-LC-025 | Every docs change that touches a pinned surface runs the surface's checker in working-tree mode before commit and in `--head` mode after commit; `check-quickstart.sh` runs after commit. | F3–F8 | OL-22, OL-24 | Ticket run record lists both modes with timestamps |
| REQ-LC-026 | Diagrams in living docs are fenced `mermaid` blocks (rendered on GitHub) or committed SVGs under `docs/assets/` with their sources and alt text; SVGs contain no personal paths. | F21, F9 | OL-02 | GitHub render screenshot per diagram; `check-living-docs.sh` green |
| REQ-LC-027 | Committed launch-program notes pass `check-living-docs.sh` (no personal absolute paths). | F9 | OL-24 | `check-living-docs.sh` green on the commit that adds them |
| REQ-LC-028 | Before any Round-8 dispatch, the supplemental guard is extended for Round 8 so that it returns `PASS` with a `DISPATCH — <id>` route; its current red diagnostics (F12) are dispositioned, not suppressed. | F12 | OL-07 | `check-supplement-guard.sh` verdict PASS on the Round-8 base |

## Handoff

- **Dependencies resolved:** none were required (wave 1). This note is the C1 input for C2 (F13–F17: consumers, guard, outbound links, sequencing) and for C3 (F3–F8 pins; F18–F21 staleness, jargon, diagrams).
- **Proposed follow-up rows:** none new. C2 should absorb REQ-LC-006…014 and 023. C3 should absorb 001…005, 015…022, 024…026. H1 should absorb 028 and the move-after-O3 sequencing (013).
- **Conflicts with other notes or records:** the founding audit's W3-4 ("update the `check-examples.sh` references") is corrected by F6/F7, since the rename consumer is `check-trace.sh`. Thesis T6 is corrected by F14–F16. The audit's D7 "don't move frozen files" alternative, overridden by Q-L5, remains the zero-guard-change option and is useful as C2's comparison baseline.
- **Cross-row notes:** A1 owns the authoritative P4-C completion figures used in F18 item 4. B1 owns S1 (F19 item 4b) and should note F10 (check-site reads evidence-card states). D1/D2 own the release text in F19 items 5–6. E1 should note the `hf_` exposure stated in the `phase-4-2026-11-28.json` supersession reason (counts only, no values recorded here). The coordinator should flag F9's note-44 path to row A2.
- **Capability/portfolio disposition changes:** none. No card state, evidence class or deferral row changes as a result of this note.
