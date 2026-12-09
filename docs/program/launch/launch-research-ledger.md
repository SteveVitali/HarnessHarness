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
projectStatus:   DONE
nextUnit:        DONE
lastCompleted:   O3
blockedOn:       (nothing)
pauseRequested:  false
returnPass:      (none)
brief:           docs/launch-brief.md
specOut:         docs/launch-spec.md
memoryRoot:      docs
autonomy:        checkpoint-per-wave
round:           1
updatedAt:       2026-11-30T01:47:52Z
```

**Current phase:** research/design waves. Waves 1–4 done (A1–A3, B1–B4, C1–C3, D1, D2, E1, E2); all research/design rows done (A1–H1); O1 synthesized; O2 reviewed (note 58) and folded; O3 ratified (2026-11-30T01:45:09Z; Q-L74) — `docs/launch-spec.md` canonical v1.0; **ledger frozen**. Downstream: O4 (`decompose-spec mode=extend`) from [launch-decomposition-prompt.md](launch-decomposition-prompt.md), O3 ratify, O4 decompose.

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
| E2 | **Launch kit and launch acceptance.** Requirements for the Show HN post, X thread, dated results write-up and courtesy note to the HF board author (claims only from the A1 register; the gap stated up front); the FAQ answer set; the claims-traceability audit; the cold-reader test (fresh context, public URLs only); clean-clone timing on macOS and Linux; pre-registered GATE-LAUNCH thresholds; post-launch triage. Depends A1, A3, B3, C3, D2, E1. Reqs `REQ-LE-101…`. | D | done | [56_launch-kit-design.md](design/56_launch-kit-design.md) |

## H. Program plan

| id | item | owner | status | evidence |
|---|---|---|---|---|
| H1 | **Program plan and synthesis readiness.** Phase ordering and dependency DAG for a Round 8 appended after manifest row 344; every gate (publication, diagnostic spend, Q-L8 confirmations, GATE-LAUNCH) and HUMAN row; the ADR register; the ≤ $25 envelope; ticket sizing for the Opus 1M headless target (Q-L7); cross-note conflict resolution; cross-cutting invariants and out of scope for decomposition. Depends on all other rows. Reqs `REQ-LH-001…`. | A | done | [57_launch-program-plan.md](design/57_launch-program-plan.md) |

## O. Spec synthesis & review process

| id | item | owner | status | evidence |
|---|---|---|---|---|
| O1 | Synthesize `docs/launch-spec.md` from the accepted notes (front matter, §0 conventions with `req_id_pattern: REQ-L[A-H]-[0-9]+`, decision register, body by stream, appendices A–F incl. outline-superset proof). | S | done | [launch-spec.md](launch-spec.md) v0.1 (Draft for operator review) |
| O2 | Fresh-context adversarial review (`design/58_launch-spec-review.md`); dispositions in Appendix E (`accept/adapt/rebut/defer`). | S | done | [58_launch-spec-review.md](design/58_launch-spec-review.md); spec v0.2 [Appendix E](launch-spec.md#appendix-e) |
| O3 | Operator ratification; freeze this ledger; write `docs/launch-decomposition-prompt.md`. | S | done | spec canonical v1.0 (§1.3; Q-L74); [launch-decomposition-prompt.md](launch-decomposition-prompt.md) |
| O4 | (Downstream, not a synthesis unit) `decompose-spec mode=extend` appending Round 8 after manifest row 344, with a fresh-context split review. | S | open | — |

**Dispatch waves.** Wave 1 (parallel, no dependencies): A1, A2, B1, C1, D1, E1. Wave 2: A3,
B2, C2, D2. Wave 3: B3, B4, C3. Wave 4: E2. Wave 5: H1. Then O1–O3, then O4.

## Q. Operator decisions register

Answers are recorded verbatim (selected option label, plus any free text) with receipt date and
channel. Channel for Q-L1…Q-L8: the planning conversation, Devin CLI session of 2026-11-29,
structured-question dialog; Q-L1…Q-L8 received ≈2026-11-29T19:00Z, Q-L9…Q-L18, Q-L66 and Q-L67 received ≈2026-11-29T22:02Z (verbatim selected labels, the shown option description following the dash); recorded 2026-11-29T19:11:18Z. The option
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
| Q-L9 | Headline wording & numeral precision (A1 OQ-1, B2 OQ-1/2, C3 OQ-C3-1/4) | "Test-outcome, strict" — test-outcome wording (e.g. the pre-registered Holm test separated neither Pi nor Claude Code from mini-swe-agent, adjusted p = 1, which does not show they perform alike; P4-C 47% vs 46%, −1 point, 95% credible interval −7 to +6, not confirmed; low effort 40% lower recorded model spend per trial, descriptive), strict REQ-XF-021 precision, no lexicon amendment | B2, B3, C3, E2 |
| Q-L10 | Run GAP-DX1 (A3 OQ-A3-1/2) | "Primary, 84 trials" — 3 network-sensitive tasks at k = 8 + 9 other P2 tasks at k = 2; planning cap ≈ $18.5; envelope $14 model / $6 compute / $5 reserve; open-minus-answer-keys egress arm by ADR; spend behind its own operator gate | A3, B4, H1 |
| Q-L11 | Launch sequencing vs GAP-DX1 (A3 OQ-A3-7, B4 OQ-B4-9, E2 OQ-E2-3) | "Launch after GATE-LP1" | B4, E2, H1 |
| Q-L12 | Docs-move link policy (C2 OQ-1) | "Accept + permalinks" — layout `docs/program/{founding,evidence-adoption,experiments}/`, frozen bytes untouched, anchor-forwarding stubs and program index link each record at `844f199d`, broken-link census committed | C2, H1 |
| Q-L13 | Spend headline (A1 OQ-2, B4 OQ-B4-6) | "Per-round + range" — per-round rows with a basis column plus a range total from `hh-spend-summary/1` | B3, B4, C3, E2 |
| Q-L14 | v0.2.0 archive binaries (D1 OQ-1, D2 OQ-1) | "Three, as now" — `hh`, `hh-kernel`, `hh-helper` | D2, C3 |
| Q-L15 | LICENSE-APACHE text (D1 OQ-2, D2 OQ-2) | "Restore canonical" — verbatim Apache-2.0 text; CHANGELOG notes the 0.1.0 artifacts carried the reworded file | D2, E1 |
| Q-L16 | REQ-XH-105 vs public raw_receipts/store_segment members (E1 OQ-E1-5, B4 OQ-B4-5) | "Scan, then rule" — read-only scan establishes contents; operator rules (deviation ADR vs removal) at the dataset-acts gate before any upload | B4, E1, H1 |
| Q-L17 | Claude Code terms (E1 OQ-E1-2, C3 OQ-C3-7) | "Keep + disclose" — keep published results; add the non-Claude-model disclosure on site/README/FAQ; future docs present Claude Code only as a user-supplied, user-credentialed harness; name in plain text, no logo or implied endorsement | B3, C3, E2 |
| Q-L18 | GitHub secret scanning + push protection (E1 OQ-E1-3, D2 OQ-8) | "Enable before launch" — both; known-fixture alerts closed with recorded dispositions; future harvests scrubbed/allowlisted | D2, E1, H1 |
| Q-L66 | Crates publish actor (D2 OQ-4) | "Agent with confirm" | D2, H1 |
| Q-L67 | Launch posts and disclosure (E2 OQ-E2-1/2) | "You write; disclose" — the operator writes HN/X posts and replies from the kit's fact sheet; the Show HN body states plainly that the code was built by coding agents through gated, recorded tickets | E2 |

### Agent-drafted defaults (pending operator confirmation)

Collected from the notes' open questions. Each row is the recommending note's proposal,
recorded as `agent-drafted, pending confirmation`; it becomes a decision only when the
operator confirms it (by id or as a set), with the confirmation quoted and dated here.
Confirmed as a set on 2026-11-29T22:02:46Z through the structured-question dialog: question "Confirm the
agent-drafted defaults Q-L19…Q-L65 exactly as written in docs/launch-research-ledger.md §Q",
operator selection verbatim "Confirm all" ("I confirm Q-L19…Q-L65 as written.").

| id | question (abridged; source) | agent-drafted answer | status |
|---|---|---|---|
| Q-L19 | Phase-2 fixture inputs `p2-pilot`/`p2-quote`/`p2-index` (B1 OQ-1, B4 OQ-B4-1) | Drop from the phase-2 input set at GATE-LP1; keep the files for tests | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L20 | HF reference, gap analysis, diagnostic and spend rollup placement (B4 OQ-B4-2) | New publication units `external` and `spend`, with a dated note against REQ-XF-114/129 | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L21 | Outbound links and the dataset viewer (B1 OQ-2, B4 OQ-B4-3) | Declare outbound `reference_links` (HF board, dataset page); keep `dataset_origins` empty so the transcript viewer stays dormant | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L22 | Dataset card front matter (B4 OQ-B4-4) | `license: other` with `license_name`/`license_link` (MIT OR Apache-2.0 for HH-authored content, third-party carve-out), `viewer: false` | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L23 | `PHASE_SPEND.jsonl` (B4 OQ-B4-7) | Leave unchanged; dispositions live in the `hh-spend-summary/1` rollup and one dated correction note | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L24 | Activation refold + completion authorization as phase-4 inputs (B4 OQ-B4-8) | Yes, pinned at GATE-LP1 | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L25 | P2 interval level companion record (B2 OQ-3, B4 OQ-B4-10) | No companion record; render "finite-manifest interval" without a level | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L26 | HF reference pin after HF's next release (A2 OQ-A2-5, B4 OQ-B4-11) | Keep v0.1.12 for launch; any re-pin is a separate external-only gate after launch | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L27 | Dataset card upload form (B4 OQ-B4-12) | Direct to `main` through `hf-upload.sh` under per-act confirmation | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L28 | Scan all 42 OCI images before the card states sanitization scope (B4 OQ-B4-13) | Yes (free reads) | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L29 | HF board raw rows (A2 OQ-A2-1, E2 OQ-E2-4) | Commit derived per-task counts and rates only; no raw CSVs; no licence ask | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L30 | HF marker interval (A2 OQ-A2-4) | HH's task bootstrap on the chart; the record carries both it and HF's own rule | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L31 | Effort framing (A2 OQ-A2-6) | "Neither source separates low from high effort on these tasks" | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L32 | Extra phase pins for charts (B2 OQ-4, B3 OQ-B3-7) | Pin levels-gen3, exploration/selection, W4/W4x outcome and P4-C window records in GATE-LP1 | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L33 | "Scope & caveats" default (B2 OQ-5) | Collapsed, evidence class in the summary line, expanded in print | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L34 | Identity mock-review gate (B3 OQ-B3-1) | One REQ-XF-101 mock-review gate after the component work, separate from the publication gate | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L35 | HF markers on home card 1 (B3 OQ-B3-2) | Yes, with the fixed external label | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L36 | Spend chart form (B3 OQ-B3-3) | Cumulative step chart (no REQ-XF-108 amendment) | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L37 | Optimism-band companion record (B3 OQ-B3-4) | No; caption text only | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L38 | Self-hosted font (B3 OQ-B3-5) | No for launch (system stacks) | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L39 | OG image content (B3 OQ-B3-6) | Numberless wordmark + tagline | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L40 | Review screenshots / X images in the repo (B3 OQ-B3-8, E2 OQ-E2-11) | JSON + hashes + capture recipe; at most four PNGs | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L41 | Flip-share axis (B3 OQ-B3-11) | 0–50 % labelled as a diagnostic | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L42 | P4-C completion packet's inherited date/ticket (B1 OQ-3, A1 OQ-4) | Dated correction note in build memory + site-side labelling; packet bytes unchanged | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L43 | Dataset `revision` re-pin after the card upload (B1 OQ-6) | Re-pin in the records minted after the upload | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L44 | Merge method for the docs-move PR (C2 OQ-2) | Merge commit (pure-rename commit first); no gitleaks exception | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L45 | Timing of moving the launch-* program files (C2 OQ-3) | Late Round 8, own ticket | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L46 | Quickstart checked block (C3 OQ-C3-2) | Keep the full clone in the checked block; sparse-clone tip in prose | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L47 | Docs lexicon (C3 OQ-C3-3) | Curated `docs_banned` list over the reader doc set, with a dated note against REQ-XF-134 | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L48 | Write-up timing (C3 OQ-C3-6) | Publish with GATE-LAUNCH, dated at the signature | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L49 | Human cold reader (C3 OQ-C3-8, E2 OQ-E2-8) | Agent cold readers as build-harness subagents (no paid API) plus one human reader recorded `human-completed` | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L50 | Crate `homepage` (D2 OQ-3) | The results site; `repository` → the HarnessHarness repo | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L51 | Release flow (D2 OQ-5) | Draft release, then publish; MAINTAINING.md Releasing updated | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L52 | `deleteBranchOnMerge` (D2 OQ-6) | Leave off until verified against the stacked chain-merge tooling | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L53 | `claude/experiments-spec` remote branch (D2 OQ-9) | Keep until its worktree is retired | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L54 | `hf_` residual disposition (E1 OQ-E1-1, OQ-E1-6) | Dated LEDGER correction: upstream TB 2.1 fixture, byte-identical; no rotation; finding closed; the "w4x unaffected" line corrected; optional FYI to TB maintainers inside the courtesy notes | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L55 | Narrow the two broad gitleaks allowlists (E1 OQ-E1-4) | Yes, by ADR, narrowing only | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L56 | Pi `write-compressor` exit-134 slots (A3 OQ-A3-5) | Dated note against the P2 packet; no re-fold; published numbers stand | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L57 | W4/W4x archive privacy for the gap extract (A3 OQ-A3-4) | Keep private; label `recompute: operator-archive` | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L58 | Serving-route arm / HH-native-with-network extension (A3 OQ-A3-3, OQ-A3-8) | Neither for launch | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L59 | Launch-day channels (E2 OQ-E2-5) | HN and X on day 0; r/LocalLLaMA and an HF community post after day 2, from the same audited kit | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L60 | First-week response targets (E2 OQ-E2-6) | As in note 56 F20; the operator is the only responder | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L61 | Triage labels (E2 OQ-E2-7) | Add `claims`, `reproduce`, `launch-feedback`, `needs-triage` to D2's labels act | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L62 | GATE-LAUNCH blocking/waivable split (E2 OQ-E2-9) | As proposed in note 56 F14; critical cold-reader failures cannot be waived | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L63 | Launch freeze (E2 OQ-E2-10) | Seven days; correction-only publication allowed | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L64 | Line-count census in public (E2 OQ-E2-12) | Only as a committed dated record with the src/tests split; never a headline | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |
| Q-L65 | Courtesy note to the HF board author (E2 OQ-E2-4) | Private message ≥ 72 h before posting | confirmed (operator "Confirm all", 2026-11-29T22:02Z) |

### Decided at O3 (raised by note 57 and the O2 review)

Channel: the Claude Code coordinator session that resumed the Devin session, structured-question dialog. Receipt stamps are `date -u` taken immediately after each dialog returned: round 1 (Q-L73, Q-L72, Q-L70, Q-L71) 2026-11-30T01:44:02Z; round 2 (Q-L69, Q-L68, NQ-1, NQ-2) 2026-11-30T01:44:41Z; ratification (Q-L74) 2026-11-30T01:45:09Z. Questions are reproduced verbatim as put; decisions are the selected option labels verbatim, followed by the option description shown. The options and agent recommendations are in spec v0.2 §1.3 (commit `fc079bda`); every selection was the recommended option.

| id | question (verbatim as put) | decision (verbatim) | unblocks / new rows |
|---|---|---|---|
| Q-L73 | "Q-L73 (fixes the review's one blocker): GATE-LAUNCH item L-11 requires your day-0 HN/X post texts to have passed the claims trace, but the plan has you writing them only after the gate. How should this work?" | "Write + trace before gate (Recommended)" — You write the day-0 HN/X texts before GATE-G45 (in HUMAN-H24) and run the trace on them; changed texts and day-2 texts are re-traced in HUMAN-H25. | spec §6.2, §6.4.1, HUMAN-H24/H25; closes RV-01 |
| Q-L72 | "Q-L72: Is GH-6 (GitHub secret scanning + push protection) blocking at the launch gate? Q-L18 said "Enable before launch", but the confirmed Q-L62 split makes GitHub-settings acts waivable per act." | "Blocking (Recommended)" — Blocking under L-8 (security evidence, REQ-LE-132), excluded from L-13's per-act waiver. Matches Q-L18 literally. | REQ-LE-132; GATE-G44/G45 |
| Q-L70 | "Q-L70: Q-L49 requires one human cold reader in addition to the agent cold readers. What role does that human reader play at GATE-LAUNCH? (In every option the record is anonymised and consent is recorded.)" | "Required, informational (Recommended)" — Absence blocks unless you waive it in verbatim words; wrong answers become findings for R8.33, not a non-waivable critical failure. | REQ-LE-127; HUMAN-H24 |
| Q-L71 | "Q-L71: The pinned exploration statement reads "+4.5" byte-exact, while Q-L9 requires strict whole-percent precision in plain sentences. How should the exploration estimate appear in plain sentences and the launch kit?" | `"+5" with caption (Recommended)` — Plain sentence and kit say "+5 points", with the fixed caption "rounded to whole points; the recorded statement reads +4.5". Keeps Q-L9 strict. | spec Appendix B.3 (K8) |
| Q-L69 | "Q-L69: Q-L48 says the results write-up is "dated at the GATE-LAUNCH signature", but the date isn't known until you sign, and any later commit to a public surface re-opens acceptance. How should the dating work?" | "Dating-only commit (Recommended)" — After the signature, a dating-only commit (filename + dateline) that you merge, with L-4 re-run on the write-up and L-9 CI; it becomes the launch commit of record. Keeps Q-L48 literally. | REQ-LC-230, REQ-LE-107, REQ-LE-136; HUMAN-H25 |
| Q-L68 | "Q-L68: If GATE-G42 rules "removal" for the public raw_receipts/store_segment members of the HF dataset (a destructive external delete, DS-3), when does DS-3 run relative to the LP1 publication gate?" | "Before LP1 (Recommended)" — DS-3 is confirmed at GATE-G42 as a conditional act and run by R8.22 before DS-0b, so the LP1 records pin the post-removal revision; launch waits for it. Records never pin bytes ruled for removal. | REQ-LB-334; GATE-G42; R8.22 |
| NQ-1 | "NQ-1: Does ratifying the launch spec approve its frozen-spec amendment lines (Appendix F: the eleven amendments to REQ-XF/XD/XC/XB rows, plus the twenty relocation pointer lines F-13…F-32), or must each be approved at a gate?" | "Ratification approves all (Recommended)" — Ratification approves the eleven amendment lines and the twenty pointer lines, re-listed in GATE-G40's readout; anything not enumerated needs its own gate. | spec Appendix F (F-01…F-11, F-13…F-32 approved at ratification; conditional F-12 at GATE-G42); GATE-G40 readout |
| NQ-2 | "NQ-2: Launching before the GAP-DX1 diagnostic (Q-L11) needs a release tag on a merged-main SHA and merged LP1 records, so a single end-of-round merge doesn't work. Which merges to main should be minimum HUMAN checkpoints?" | "H22/H23/H28 minimum (Recommended)" — HUMAN-H22 (after R8.26), HUMAN-H23 (after R8.31) and HUMAN-H28 (after R8.38) as the minimum merge points; merging more often is always allowed. | REQ-LH-007; RI-15 |
| Q-L74 | "Ratify docs/launch-spec.md v0.2 as canonical, with NQ-1, NQ-2 and Q-L68…Q-L73 answered as just recorded? Ratifying flips the spec to canonical, approves the 31 Appendix F frozen-spec amendment and pointer lines (per your NQ-1 answer), freezes the launch research ledger, and writes the decomposition hand-off for O4." | "Ratify v0.2 (Recommended)" — Spec becomes canonical (v1.0); ledger frozen; docs/launch-decomposition-prompt.md written. Decomposition (O4) is a separate next step. | O3 → spec canonical v1.0 (pre-flip v0.2 sha256 `0a0eedc7e4288bb805f539d6aeaf462c90f1e50025564f242006b8f05f964106`); O4 |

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
- 2026-11-29T21:53:43Z — E2 closed (note 56; REQ-LE-101…148): HN bans AI-generated/edited posts and comments — agents supply facts, the operator writes; `check-claims-trace.sh`; GATE-LAUNCH 16 criteria (12 blocking); launch after GATE-LP1 without waiting for GAP-DX1 recommended. Open questions consolidated: high-impact ones to be asked as Q-L9…Q-L18; the rest recorded as agent-drafted defaults Q-L19…Q-L65 pending confirmation.
- 2026-11-29T22:02:08Z — Operator decision round 2 recorded verbatim: Q-L9…Q-L18, Q-L66, Q-L67 (all recommended options except Q-L15 "Restore canonical", Q-L18 "Enable before launch", Q-L66 "Agent with confirm", which carried no agent recommendation). Q-L19…Q-L65 presented for confirmation as a set.
- 2026-11-29T22:02:46Z — Q-L19…Q-L65 confirmed as a set by the operator ("Confirm all"); 47 rows flipped to confirmed. Next unit H1.
- 2026-11-29T22:03:50Z — Wave 5 assignment: H1 → `design/57_launch-program-plan.md` (deps: all 14 notes done; §Q Q-L1…Q-L67 bind). Assignment prompt kept on the operator machine at `~/hh-launch/prompts/H1.md`.
- 2026-11-29T22:34:31Z — H1 closed (note 57; REQ-LH-001…048; 474 note requirements + 48 program requirements = 522, each mapped to exactly one unit, ~60 alias pairs): Round 8 = 57 rows after manifest row 344 (R8.1–R8.38 incl. one GAP-DX1 skeleton window, CAP8.1, CAP8.2, DOC8.1; GATE-G40…G48; HUMAN-H22…H28), ADR-0456+ (8 + 1 conditional), 33 note conflicts ruled, guard red at baseline because LEDGER lacks the GATE-G39 decision row (R8.1 repairs + Round-8 legs). New operator questions for O3: NQ-1 (does spec ratification approve its listed frozen-spec amendments) and NQ-2 (three mid-round merge checkpoints after R8.26/R8.31/R8.38). Coordinator to classify 43 broken references inside frozen notes before O3.
- 2026-11-29T22:36:14Z — O1 assignment: a fresh-context synthesis subagent writes `docs/launch-spec.md` from notes 43–57 per H1 Part 10.1 (front matter, §0–§7, Appendices A–H incl. the C-06 frozen-note reference classification as Appendix H; ID sync must show 522 ids, 0 missing). Prompt kept at `~/hh-launch/prompts/O1.md`. The coordinator updates the outline trace from its reply.
- 2026-11-29T22:53:56Z — O1 re-dispatch (coordinator: Claude Code session, resuming the Devin session that ended mid-O1; operator confirmed that session and its subagents stopped). The first O1 worker left scratch only (renamed to `/tmp/hh-O1.prev-interrupted/`) and no `docs/launch-spec.md`; per the Resume rule the row is re-dispatched with the unchanged assignment at `~/hh-launch/prompts/O1.md` (same baseline, allowed writes, limits and stop conditions).
- 2026-11-29T23:21:52Z — O1 closed: `docs/launch-spec.md` v0.1 (2,904 lines; §0–§7 + Appendices A–H). ID sync PASS — 522 note ids, 522 body rows, 522 Appendix A rows, 0 missing/extra/duplicate (444 adopted, 78 merged-with); coordinator re-ran the worker's `idsync.py` and an independent note-vs-spec id diff (the only spec-only ids, REQ-LD-012/111, appear solely in the §0.3 gaps sentence). `check-living-docs.sh` OK; 113 relative links, 0 broken. Outline trace OL-01…OL-24 all `mapped(§…)`. Appendix H: 43 refs = 13 prospective, 17 base-shifted, 13 misparsed, 0 genuine errors. Worker-flagged items for O2: note 57's "nine" vs eleven frozen-spec amendment lines (App F lists eleven); REQ-LD-011 treated as merged-with REQ-LC-206; REQ-LH owner units assigned by O1 (marked "(O1)" in App A); acceptance kind/layer tags assigned by keyword rule; REQ-LE-138 order vs note 57's chain (chain governs). NQ-1, NQ-2 remain open for O3.
- 2026-11-29T23:22:29Z — O2 assignment: a fresh-context adversarial reviewer (no authoring history) writes `design/58_launch-spec-review.md` over `docs/launch-spec.md` v0.1 at commit `2e27927c`; inputs = review mode contract, spec, brief, ledger, outline trace, notes 43–57, read-only code spot-checks; findings RV-nn with severity, evidence, proposed fix and recommended disposition; operator-only items as proposed Q-L68+; writes only that note (scratch `/tmp/hh-O2/`); same limits as the Execution contract. The coordinator dispositions into spec Appendix E. Prompt kept at `~/hh-launch/prompts/O2.md`.
- 2026-11-29T23:57:47Z — O2 closed: review note 58 (25 findings: 1 blocker, 15 major, 9 minor) dispositioned by a fresh author-reviser worker into spec v0.2 Appendix E (41 rows: 30 accept, 5 adapt, 0 rebut, 6 defer → O3); RV-03 acceptance tags re-derived for every row under §0.5 (75 build-leg tags changed); coordinator re-verified ID sync PASS (522/522/522, 0 missing/extra/dup, 0 synthesis-allocated), living-docs OK, every RV-01…RV-25 present in Appendix E. Open for O3 (§Q above, spec §1.3): NQ-1, NQ-2, Q-L68…Q-L73. Outline trace unchanged (sections unchanged; spec Appendix D carries the HUMAN-H24/H25 notes). Paused at operator request (`pauseRequested: true`) before O3; resume by presenting spec §1.3 to the operator (`synthesize-spec` mode `ratify`).
- 2026-11-30T01:43:41Z — Resumed by operator ("resume"); `pauseRequested: false`. O3 (ratify) begins: NQ-1, NQ-2, Q-L68…Q-L73 presented from spec §1.3 through the structured-question dialog.
- 2026-11-30T01:45:09Z — O3: operator answered NQ-1, NQ-2, Q-L68…Q-L73 (all recommended options; verbatim in §Q "Decided at O3") and ratified (Q-L74). Spec flipped to canonical v1.0 (pre-flip v0.2 sha256 `0a0eedc7…`, commit `fc079bda`): pending markers resolved to `(per …)`, §1.3 records the decisions, Appendix F approvers set per NQ-1 (F-12 conditional stays with GATE-G42, not enumerated in the chosen option), Appendix E defer rows marked resolved. ID sync PASS after the flip. H1-OQ-3 satisfied by the O1-close line above (Appendix H: 13 prospective, 17 base-shifted, 13 misparsed, 0 genuine errors). Hand-off written: `docs/launch-decomposition-prompt.md`.
- 2026-11-30T01:47:52Z — Ledger frozen at ratification, round 1. `projectStatus: DONE`; this ledger is now historical (corrections by dated note only). O4 is downstream: run `decompose-spec` per the hand-off.
