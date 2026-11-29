# HarnessHarness launch-readiness program — research & design ledger

- **Status vocabulary:** `open` → `in-progress` → `done` | `blocked-on-operator` | `dropped(reason)`.
  Completed rows require evidence: an accepted note, a source actually read,
  a spec section, or an explicit decision with rationale.
- **Owner vocabulary:** `R` research · `D` design · `A` architecture · `P` product · `S` synthesis.
- **⚑** marks an operator-fixed constraint (not up for redesign).
- **Nothing cited that was not read.**

Read the [founding brief](launch-brief.md), the [outline obligations](launch-OUTLINE_TRACE.md)
and the [note conventions](research/CONVENTIONS.md) (shared with the round-5 and experiments
programs; its finding format, closing sections and evidence rules apply unchanged). This
ledger is living until operator ratification, then frozen. It is a sibling of the frozen
[research ledger](research-ledger.md) and [experiments research ledger](experiments-research-ledger.md),
and upstream of the [build ledger](build/LEDGER.md), whose state it never writes.

## CURRENT STATE

```text
projectStatus:   IN_PROGRESS
nextUnit:        E2
lastCompleted:   B4
blockedOn:       (nothing)
pauseRequested:  false
returnPass:      (none)
brief:           docs/launch-brief.md
specOut:         docs/launch-spec.md
memoryRoot:      docs
autonomy:        checkpoint-per-wave
round:           1
updatedAt:       2026-11-29T21:31:04Z
```

**Current phase:** research/design waves. Waves 1–3 done (A1–A3, B1–B4, C1–C3, D1, D2, E1); wave 4 (E2) in progress; then H1, O1–O3, O4.

**Resume (any harness — Devin or Claude Code).** This ledger is the resume surface. In a fresh session in this worktree: read the brief, this ledger's CURRENT STATE, the row tables and the latest change-log lines; `git log --oneline main..claude/launch-spec` shows committed progress. Any row still `in-progress` whose reserved note does not exist was interrupted — re-dispatch it with the same assignment (the row text plus the Execution contract are the full prompt; a prompt template is any wave assignment in the change log). A row whose note exists but whose status is `in-progress` needs only the coordinator close (status → `done`, evidence link, change-log line). Then continue the wave order below, then the `synthesize-spec` modes `synthesize` (O1), `review` (O2), `ratify` (O3, operator answers required), then `decompose-spec mode=extend` (O4).

**Working location.** This program works only in the worktree
`~/MetaHarness-harnessharness-launch` on branch `claude/launch-spec` (base `main` `844f199d`).
The shared build worktree `~/MetaHarness-harnessharness` and other sessions' worktrees are
never touched. Workers never run `git checkout`, `git stash`, `git commit` or any
branch-moving command in any worktree.

## 0. Working theses (to be tested, not assumed)

- **T1 — Every result the launch states is already in a committed packet; the gap is presentation, not evidence.** The site and docs under-show and mis-order what the packets carry (P2 public render, the P4-C completion, spend by round). (A1, B1)
- **T2 — The HF board's public per-trial data is a legitimate, reusable external reference on byte-identical TB 2.1 tasks, and the HH–HF absolute gap is mostly explainable from committed records.** (A2, A3, E1)
- **T3 — A small (≤ $25) pre-registered diagnostic can separate at least one serving/network cause of the gap using the existing runner machinery.** (A3)
- **T4 — A plain-language presentation layer can be generated from packet fields under the existing provenance and claims checkers without weakening any pin.** (B1, B2)
- **T5 — The site can reach HF-board visual quality with stdlib-only deterministic inline SVG under the strict CSP.** (B1, B3)
- **T6 — The frozen program corpus can be physically moved behind stubs without breaking any historical record, checker or guard.** (C1, C2)
- **T7 — A newcomer can learn what HH is, what it found and how to try it from the README and site alone in about five minutes.** (C3, E2)
- **T8 — v0.2.0 (binaries + crates) and the CLI first-run fixes are mechanically small and need no new dependency.** (D1, D2)
- **T9 — Nothing blocks a public launch on security or licence grounds once the token residual, full-history scan and attribution are dispositioned.** (E1)

## Execution contract

One row is a bounded unit for a fresh context (a fresh-context subagent, Q-L6), ending in its
listed note and an explicit answer to its question. A worker reads the brief, this ledger's
row and its dependencies' notes, the relevant repository instructions (root and nested
`AGENTS.md`), then the necessary sources. Read-only fan-out inside a row is allowed; a row
writes exactly one note at its reserved path and nothing else in the repository.

Only the coordinator (this session) changes `CURRENT STATE`, row status, the §Q register, the
change log and the outline trace. Before dispatch the coordinator records an assignment in the
change log (unit, baseline, allowed writes, inputs, dependencies, output, stop conditions). An
assignment authorizes only its recorded scope.

**Standing limits for every worker:** no spend of any kind (no model inference, no paid API
call, no provisioning); no external writes, posts, issues, uploads or PRs; no `git` commands
that move branches, commit, or touch the stash in any worktree (a scratch
`git worktree add --detach /tmp/hh-<row> HEAD` for local execution is allowed and must be
removed with `git worktree remove` before the row closes); no edits in the repository outside
the reserved note path (scratch files go under `/tmp/hh-<row>/`); no secret values in any note
(credentials are `provided: yes/no`; a token found in data is reported by count and sha256
only). Free read-only endpoints are allowed: GitHub web/API reads, the HF Hub/bucket/Space
reads and `https://joelniklaus-harness-leaderboard.hf.space/api/index`, crates.io API reads,
upstream repository clones into `/tmp`. Web sources: primary sources first, exact URL and
retrieval time, `INACCESSIBLE` when a page cannot be read.

A row is complete when its note answers the question, records limitations, emits candidate
requirements (or explicitly none) and lists open questions with owners. A negative or
inaccessible finding can complete a row; it cannot discharge dependent claims.

**Candidate requirement IDs** use `REQ-L<stream>-<n>` with per-row hundreds pre-allocated in
the tables below (A1 emits `REQ-LA-001…099`, A2 `REQ-LA-101…199`, …). Synthesis folds them
into the spec's convention verbatim; IDs are append-only and never renumbered. Outline
obligations are `OL-*` in the [outline trace](launch-OUTLINE_TRACE.md).

## A. Results truth and the external reference

| id | item | owner | status | evidence |
|---|---|---|---|---|
| A1 | **Results inventory and launch claims register.** Exactly what each committed packet supports for P1–P4: the P2 first-pass fold (arms, θ and intervals, pass^k/pass@k, Holm family, integrity review, the per-task cell order in `seed_material` against the window's slot list, Pi/CC cost metering state), P3 L1/L2, P4 first pass, the P4-C executed and amended (GATE-G39) folds (θ, Δ and its fm interval, cost rows), the R7.9 activation refold; spend per round (reconcile GATE-G32's $31.89 with GATE-G37's $68.83 and HUMAN-H21). Adjudicate the audit (brief §3) vs the reviewer handoff (brief §4) framing. Output: a **launch claims register** — claim text → packet path + JSON pointer → verbatim class → mandatory labels → plain-language candidate — that every later number must come from. Reqs `REQ-LA-001…`. | R | done | [43_results-inventory.md](research/43_results-inventory.md) |
| A2 | **HF board ground truth and matched-task reference.** The board at release v0.1.12: `results/index.json` (per-file sha256), `cells.csv`, `trials.csv` schema, verdict and infra-exclusion and cheating rules, harness versions, providers and effort enforcement, attempts, time limits, network, context-limit settings; every method difference from HH's P2/P4-C windows. Recompute (stdlib Python, scratch) HF rates on the P2 10-task and P4-C 37-task sets for mini-swe-agent / Pi / Claude Code at high and low effort, per task and with a task-bootstrap interval; specify what an `hh-external-reference/1` record must carry (source pins, licence, labels). Starting point: brief §5 `hf_matched_tasks.py`. Reqs `REQ-LA-101…`. | R | done | [44_hf-board-reference.md](research/44_hf-board-reference.md) |
| A3 | **Gap diagnosis and the funded diagnostic (Q-L2).** (a) A $0 decomposition of the HH–HF gap from committed and retained records (rc census, agent/verifier timeouts vs declared limits and the 900 s cap, egress denials in relay logs, served-model identity on the Ollama route, per-task discordance with HF), ranked by evidence. (b) A pre-registered ≤ $25 diagnostic that isolates the strongest separable cause with the existing runner machinery: question, arms, tasks, k, seed, quote method from committed cost records, stop rules, claims language, the spend gate and HUMAN rows, and the machinery delta (what is ready, what must be built). Depends A1, A2. Reqs `REQ-LA-201…`. | D | done | [45_gap-diagnosis-design.md](design/45_gap-diagnosis-design.md) |

## B. Results site

| id | item | owner | status | evidence |
|---|---|---|---|---|
| B1 | **Site generator and checker anatomy; root causes.** Map `scripts/site/` (build.py, `hhsite/*`, config, fixtures, golden, tests), `scripts/check-site.sh` and `scripts/check-publication.sh` legs (the provenance leg's `data-src` raw-verbatim rule, banned phrases and claims language, the `derive.py` D-registry and `test_sitedata` code audit, goldens), publication-record pin rules and `pages.yml`. Root-cause each audit finding S1–S12 (brief §3 §1.2) with file:line, the minimal fix, and the checker legs/goldens it changes; list the frozen experiments-spec §9 `REQ-XF-*` requirements that constrain a redesign. Reqs `REQ-LB-001…`. | R | done | [46_site-anatomy.md](research/46_site-anatomy.md) |
| B2 | **Plain-language presentation layer (Q-L3).** A generated-sentence grammar per result kind from packet fields (never free text), percent/interval formatting as registered derivations, one "Scope & caveats" disclosure carrying each mandatory label once, glossary tooltips, de-duplication of the scope suffix, coexistence with the verbatim-pinned §8.8 statements, checker extensions (sentence ↔ packet consistency; label-once presence; no promotion), the ADR outline and the dated notes it needs against frozen `REQ-XF-*`. Depends B1, A1. Reqs `REQ-LB-101…`. | D | done | [47_plain-language-layer.md](design/47_plain-language-layer.md) |
| B3 | **Site IA, visual design and chart set.** Page map (home, phases 1–4, external reference, method, spend, limits, data, how-to-read, glossary, about), the home hero and three findings (Q-L1), chart components each specified by inputs, encoding, accessible text, theme tokens, determinism and golden tests — dot-whisker with HF markers, per-task heatmap (HH k=5 beside HF's 3 attempts), reliability bars, exploration→confirmation shrinkage, cost-vs-accuracy, spend waterfall, pipeline diagram; OG/meta/sitemap; the headless-Chrome screenshot review protocol and acceptance. Re-read `research/29_reference-sites.md`, `design/39_results-site.md` and the brief §5 screenshots. Depends B1, B2, A1, A2. Reqs `REQ-LB-201…`. | D | done | [48_site-visual-design.md](design/48_site-visual-design.md) |
| B4 | **Site data layer and publication changes.** New inputs and schemas (`hh-external-reference/1`, the gap-analysis record, the diagnostic results), codec registration, `inputs.json` changes, retiring the phase-2 fixture inputs, batched publication-record re-mints (one publication gate per batch), dataset re-pin and the HF dataset card upload under Q-L8, deploy sequencing. Depends B1, A2, A3. Reqs `REQ-LB-301…`. | D | done | [49_site-data-publication.md](design/49_site-data-publication.md) |

## C. Documentation

| id | item | owner | status | evidence |
|---|---|---|---|---|
| C1 | **Docs corpus inventory and pins.** Every human-facing doc by mode (living/frozen/historical/generated), audience, Diátaxis mode and quality; every checker pin (`check-position`, `check-examples`, `check-trace`, `check-contributing`, `check-quickstart`, `check-living-docs`, any site/claims checks over docs) with the exact pinned phrases and their mutation self-tests; inbound-reference counts (files and scripts, by path) for each frozen top-level `docs/` file a move would touch, including guards and scripts that read those paths; jargon and staleness audit of README, status, evidence and results README; diagrams present. Reqs `REQ-LC-001…`. | R | done | [50_docs-inventory.md](research/50_docs-inventory.md) |
| C2 | **Docs IA and physical-move design (Q-L5).** Target tree for the frozen program corpus, stub format and mode marker, link-rewrite policy (living docs rewritten; historical and frozen records resolve through stubs, never rewritten), checker/guard/script updates for moved paths, `docs/README.md` mode map, AGENTS.md references, the ADR and the dated amendment notes for moved frozen files, `docs/experiments.md` → `docs/examples.md`. Depends C1. Reqs `REQ-LC-101…`. | D | done | [51_docs-ia-moves.md](design/51_docs-ia-moves.md) |
| C3 | **Reader documentation set and style.** README rewrite outline preserving pins; `docs/status.md` restructure (current state above dated history); new pages — concepts, first-experiment tutorial, how experiments work, reproduce our results, glossary, FAQ, a dated results write-up — each with Diátaxis mode, outline, the claim sources it may cite (A1 register), diagrams (Mermaid vs committed SVG); a style guide (voice, jargon budget); the CHANGELOG backfill policy; the cold-reader acceptance protocol; the closing `agent-docs` refresh. Depends C1, C2, A1, B2. Reqs `REQ-LC-201…`. | D | done | [52_reader-docs-design.md](design/52_reader-docs-design.md) |

## D. Product surface and release

| id | item | owner | status | evidence |
|---|---|---|---|---|
| D1 | **CLI and release ground truth.** `hh-cli` argument parsing and the result-envelope contract (tests that pin usage errors), the kernel spawn path and K-2; measured build times; `release.yml` targets and artifacts; `scripts/publish-order.sh`; crates.io state per crate (API read) and what changed since 0.1.0; which binaries a v0.2.0 should ship; GitHub repository state (settings, licence detection, branches merged/unmerged, topics, Discussions, labels, issue templates). Reqs `REQ-LD-001…`. | R | done | [53_cli-release-ground-truth.md](research/53_cli-release-ground-truth.md) |
| D2 | **CLI UX, release and housekeeping design (Q-L4, Q-L8).** Help text without a kernel spawn, kernel discovery order, optional human output, the tests that pin each; the v0.2.0 plan (version mechanics across the workspace, CHANGELOG, tag, release workflow, crates publish order); GitHub settings, licence detection, labels and good-first-issue seeds, stale-branch deletion — each as an agent-with-confirm act with its exact command list and confirmation-record format. Depends D1. Reqs `REQ-LD-101…`. | D | done | [54_cli-release-design.md](design/54_cli-release-design.md) |

## E. Security, legal and launch

| id | item | owner | status | evidence |
|---|---|---|---|---|
| E1 | **Security and legal pre-flight.** The `hf_` residual: byte-match the exposed values against upstream TB 2.1 `sanitize-git-repo` at `12b75656` (report match yes/no, counts and sha256 only — never the value); full-history secret-scan plan and tool availability; HF dataset scan; licences and terms for publishing results of Claude Code, Pi and mini-swe-agent on GLM-5.3-Flash via Ollama Cloud (Q-X26 record), HF and Ollama terms, TB 2.1 Apache-2.0 attribution for vendored harvest material, reuse terms of the HF board's bucket data, harness names/logos on the site; repository weight and clone guidance. Reqs `REQ-LE-001…`. | R | done | [55_security-legal-preflight.md](research/55_security-legal-preflight.md) |
| E2 | **Launch kit and launch acceptance.** Requirements for the Show HN post, X thread, dated results write-up and courtesy note to the HF board author (claims only from the A1 register; the gap stated up front); the FAQ answer set; the claims-traceability audit; the cold-reader test (fresh context, public URLs only); clean-clone timing on macOS and Linux; pre-registered GATE-LAUNCH thresholds; post-launch triage. Depends A1, A3, B3, C3, D2, E1. Reqs `REQ-LE-101…`. | D | in-progress | — (reserved `design/56_launch-kit-design.md`) |

## H. Program plan

| id | item | owner | status | evidence |
|---|---|---|---|---|
| H1 | **Program plan and synthesis readiness.** Phase ordering and dependency DAG for a Round 8 appended after manifest row 344; every gate (publication, diagnostic spend, Q-L8 confirmations, GATE-LAUNCH) and HUMAN row; the ADR register; the ≤ $25 envelope; ticket sizing for the Opus 1M headless target (Q-L7); cross-note conflict resolution; cross-cutting invariants and out of scope for decomposition. Depends on all other rows. Reqs `REQ-LH-001…`. | A | open | — (reserved `design/57_launch-program-plan.md`) |

## O. Spec synthesis & review process

| id | item | owner | status | evidence |
|---|---|---|---|---|
| O1 | Synthesize `docs/launch-spec.md` from the accepted notes (front matter, §0 conventions with `req_id_pattern: REQ-L[A-H]-[0-9]+`, decision register, body by stream, appendices A–F incl. outline-superset proof). | S | open | — |
| O2 | Fresh-context adversarial review (`design/58_launch-spec-review.md`); dispositions in Appendix E (`accept/adapt/rebut/defer`). | S | open | — |
| O3 | Operator ratification; freeze this ledger; write `docs/launch-decomposition-prompt.md`. | S | open | — |
| O4 | (Downstream, not a synthesis unit) `decompose-spec mode=extend` appending Round 8 after manifest row 344, with a fresh-context split review. | S | open | — |

**Dispatch waves.** Wave 1 (parallel, no dependencies): A1, A2, B1, C1, D1, E1. Wave 2: A3,
B2, C2, D2. Wave 3: B3, B4, C3. Wave 4: E2. Wave 5: H1. Then O1–O3, then O4.

## Q. Operator decisions register

Answers are recorded verbatim (selected option label, plus any free text) with receipt date and
channel. Channel for Q-L1…Q-L8: the planning conversation, Devin CLI session of 2026-11-29,
structured-question dialog; received ≈2026-11-29T19:00Z; recorded 2026-11-29T19:11:18Z. The option
descriptions shown to the operator are reproduced in the [brief §2.2](launch-brief.md#22-operator-decisions-recorded-at-planning).
Recommendations live in the notes; an agent recommendation is never recorded as an operator answer.

| id | question (abridged) | decision (verbatim) | unblocks / new rows |
|---|---|---|---|
| Q-L1 | Launch positioning | "Instrument + 3 findings" | A1, B3, C3, E2 |
| Q-L2 | Handling the HH–HF absolute gap | "$0 + funded diagnostic" | A2, A3, B4, H1 |
| Q-L3 | Caveat / typed-token presentation | "Plain-language layer" | B2, B3, C3 |
| Q-L4 | Release before launch | "v0.2.0 + crates" | D1, D2 |
| Q-L5 | Docs IA for frozen files | "Physical moves + stubs" | C1, C2 |
| Q-L6 | Upstream synthesis rigor | "Full, subagent rows" | this ledger; O1–O4 |
| Q-L7 | Ticket sizing / dispatch target | "Opus 1M, headless" | H1, O4 |
| Q-L8 | Destructive or settings-level housekeeping | "Agent with confirm" | B4, D2, E1, H1 |

## Change log

- 2026-11-29T19:11:18Z — Ledger seeded from the [founding brief](launch-brief.md) (operator instructions, the audit plan sha256 `6ffe5090…`, the reviewer handoff sha256 `9abffe55…`); Q-L1…Q-L8 recorded verbatim; 15 rows in streams A–E/H plus O1–O4; outline trace seeded with OL-01…OL-24.
- 2026-11-29T19:11:43Z — Wave 1 assignment (coordinator): A1 → `research/43_results-inventory.md`, A2 → `research/44_hf-board-reference.md`, B1 → `research/46_site-anatomy.md`, C1 → `research/50_docs-inventory.md`, D1 → `research/53_cli-release-ground-truth.md`, E1 → `research/55_security-legal-preflight.md`. Baseline `844f199d`; each worker writes only its reserved note (scratch under `/tmp/hh-<row>/`); inputs = brief, this ledger, CONVENTIONS, repository sources; free reads per the Execution contract; stop on any spend need or operator decision (record as open question). Fresh-context subagents (Q-L6).
- 2026-11-29T20:33:32Z — Wave 1 closed for A1, A2, B1, C1, D1 (notes 43, 44, 46, 50, 53; REQ-LA-001…018, REQ-LA-101…116, REQ-LB-001…026, REQ-LC-001…028, REQ-LD-001…045). E1 still in progress. Coordinator path fix in note 44 (dated note appended). Operator-facing questions surfaced so far (held for ratification unless blocking): A1 OQ-1 headline rewording ("tie"→"no difference detected"; "confirmed −0.5 pp" is the not-confirmed point estimate; "40% cheaper" is descriptive model spend only), OQ-2 spend basis/total, OQ-3 REQ-XC-014 dated note for the external-reference panel; A2 raw HF CSV reuse; B1 phase-2 fixture retirement, text-span pinning, packet dated note for S4; C1 broken relative links inside moved frozen files, moving research/ and design/ after O3, Round-8 guard readiness; D1 apparatus binaries in v0.2.0 (ADR-0380 amendment), canonical Apache text restoration, crate metadata URL, secret scanning, 7 unmerged branches.
- 2026-11-29T20:33:32Z — Wave 2 assignment (coordinator, dispatched early since none depends on E1): A3 → `design/45_gap-diagnosis-design.md`, B2 → `design/47_plain-language-layer.md`, C2 → `design/51_docs-ia-moves.md`, D2 → `design/54_cli-release-design.md`. Same baseline, limits and stop conditions as wave 1.
- 2026-11-29T21:04:21Z — E1 (note 55; REQ-LE-001…018), B2 (note 47; REQ-LB-101…138) and D2 (note 54; REQ-LD-101…170) closed. E1: the `hf_` residual values are byte-identical to the public TB 2.1 `sanitize-git-repo` fixture (FAKE_HUGGINGFACE_TOKEN_2) — the LEDGER finding needs a dated correction; full-history gitleaks clean under committed config. New operator questions held for ratification: B2 headline wording / precision (REQ-XF-021) / P2 interval level / extra pins / disclosure default; D2 archive binary set, canonical Apache text, crate homepage, publish actor, draft releases, branch auto-delete, secret scanning timing, `claude/experiments-spec` branch; E1 OQ-E1-1…6. Wave 3 assignment: B3 → `design/48_site-visual-design.md` (deps A1, A2, B1, B2 done); B4 and C3 wait on A3 and C2.
- 2026-11-29T21:05:31Z — C2 closed (note 51; REQ-LC-101…125): 15 frozen files → `docs/program/{founding,evidence-adoption,experiments}/`, generated anchor-forwarding stubs, guard relocation map, pure-rename commit + merge-commit landing; operator questions OQ-1 (accept 424 in-file relative links broken at new depth, with commit-pinned links from stubs/index) and OQ-2 (merge commit vs gitleaks exception) held for ratification. Wave 3 assignment: C3 → `design/52_reader-docs-design.md` (deps C1, C2, A1, B2 done).
- 2026-11-29T21:09:01Z — A3 closed (note 45; REQ-LA-201…230): ranked descriptive causes — agent egress restriction (P2 allowlist denial on `build-cython-ext`; P4-C native lane had no network), a Pi Node OOM on `write-compressor` scored as fails (§6.8 infra-retry question), small-sample noise, HH-side agent timeouts; serving route and harness versions untested; the "900 s cap / rc −15" hypothesis ruled out. Gap records `hh-gap-extract/1` + `hh-gap-analysis/1`; diagnostic GAP-DX1 (original mini-swe-agent, allowlisted vs open egress, 84 trials, planning cap ≈ $18.5 within ≤ $25). Operator questions held for ratification. Wave 3 assignment: B4 → `design/49_site-data-publication.md` (deps B1, A2, A3 done).
- 2026-11-29T21:30:08Z — C3 closed (note 52; REQ-LC-201…258): reader-first README prototyped against all pins (spine self-test trap F2 — reference-style links above the spine), JSON-RPC quickstart retained, code-only sparse clone, new pages, diagram plan, style guide, cold-reader protocol (three fresh agents, eleven questions, blind grader); conflict with C2 on the `docs/README.md#how-documentation-changes` anchor recorded for H1. Operator questions held for ratification.
- 2026-11-29T21:30:53Z — B3 closed (note 48; REQ-LB-201…251): page map incl. `/reference/` ("External reference" — REQ-XC-014-safe), `/phase-2/` overview, `/how-to-read/`, `/glossary/`; eleven chart specs (six shippable now, five waiting on B4 pins); identity kept (system fonts, contrast-checked ramp, no per-harness colours); screenshot protocol (iframe for 390 px, DOM probe, rubric vs HF). Wording hazards: "every call receipted", "did not replicate". Operator questions held for ratification.
- 2026-11-29T21:31:04Z — B4 closed (note 49; REQ-LB-301…343): 13 new batch-1 inputs, two new publication units (`external`, `spend` with `hh-spend-summary/1`), phase-2 fixtures retired, inputs + records land in one commit after GATE-LP1 (five records), GATE-LP2 only if GAP-DX1 runs; 120-hex pin defect in 8 fields/5 records repaired by superseding records + one dated correction; dataset acts (full scan incl. 42 OCI images → card as README.md → delta scan) behind per-act confirmation; REQ-XH-105 ruling needed before any upload. 13 operator questions held for ratification. Wave 4 assignment: E2 → `design/56_launch-kit-design.md` (deps A1, A3, B3, C3, D2, E1 done).
