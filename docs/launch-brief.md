# HarnessHarness launch-readiness program — founding brief

**Recorded:** 2026-11-29T19:08:29Z
**Status:** Frozen charter for an upstream research/design program (`synthesize-spec`). Later changes are dated addenda; evolving work and decisions live in the [launch research ledger](launch-research-ledger.md).
**Inputs:** (1) the operator's instructions in the planning conversation of 2026-11-29 (Devin CLI session, recorded verbatim in §2); (2) the operator-reviewed launch-readiness audit `~/hh-launch/2026-11-29_launch-readiness-plan.md` (sha256 `6ffe50908c8abefd0a8a6c86eb2d1787d4a1dfce068ad142c8407d873d1f0125`, reproduced verbatim in §3); (3) the round-6/7 build agent's reviewer handoff `~/hh-retained/REVIEWER-HANDOFF.md` (sha256 `9abffe55e85f7c0b3cb0f40c31a832a256d3e9c7242ab60c3e30399c94dd4db3`, reproduced verbatim in §4); (4) the audit evidence set `~/hh-launch/evidence/` (screenshots, the HF board `/api/index` snapshot, HF per-trial CSVs and `hf_matched_tasks.py`; per-file sha256 in §5) — operator-machine artifacts, not committed.
**Repository baseline:** `main` at `844f199d` (#431, post-R7.10 closeout). LEDGER `nextTicket: DONE`, `lastCompleted: R7.10`, manifest 344/344, `deferrals-open.sh` empty.
**Working location:** worktree `~/MetaHarness-harnessharness-launch`, branch `claude/launch-spec` (base `844f199d`). The shared build worktree `~/MetaHarness-harnessharness` and the other sessions' worktrees are not touched.
**Workflow reference:** `SteveVitali/agent-skills` at `a135161ab22ed3b007100b83748e6f3a497fc0a0` — `synthesize-spec`, `decompose-spec` (`mode=extend`), `build-memory`, `orchestrate-build`, `refresh-repo-docs`.

## 1. Purpose

Take HarnessHarness from a completed, heavily recorded build (rounds 1–7) to a
**public open-source launch** for the broader AI community (GitHub, Hacker News,
X/Twitter). Four outcomes:

1. **The results are complete, correct and legible.** Every executed experiment
   is visible on the public results site, presented as rigorously and as
   beautifully as the HF harness leaderboard, with plain-language statements
   generated from the committed packets, charts, and an honest account of how
   our numbers relate to the HF board's on byte-identical tasks.
2. **The documentation serves human open-source readers**, not only the build
   process: a reader-first README, concepts, tutorial, reproduction guide,
   glossary, FAQ and diagrams, with the frozen program corpus reorganised.
3. **The product's first touch is smooth**: CLI help and kernel discovery, a
   v0.2.0 release (binaries and crates) that contains what the docs describe.
4. **The launch itself is prepared and verified**: security/legal pre-flight,
   claims traceability, a cold-reader test, and a launch kit — gated by the
   operator.

## 2. Operator intent (verbatim)

### 2.1 Planning-conversation instructions (2026-11-29, Devin CLI)

Message 1 (audit request):

> I want to do an audit of this project and its readiness for public open-source launch on GitHub with the broader AI community (Twitter, HackerNews, etc.). In particular I want to make sure the documentation is robust, well-written, and thoroughly usable by human open-source community members, as well as includes useful beautiful visuals and other diagrams where applicable. Additionally, I want to understand where the experimental harness evaluation results are, at this point. We had intended to replicate a subset of the results from HuggingFace at https://huggingface.co/spaces/joelniklaus/harness-leaderboard (use chrome browser use and carefully review this site, if possible). Another session running a dumber model is nearing completion, and there is SOMETHING hosted on github now at https://stevevitali.github.io/HarnessHarness/ but it's not clear the results are complete and presented in a way that is rigorous and beautiful and makes sense. On your first pass, do a deep audit of everything and  give me a plan for how we will do the last mile of this project so that it is fully ready to share with open-source community (we'll use a powerful Claude Opus 5.5-class model for the last mile, with 1M context and at least high effort). Open the plan as markdown in zed for me to review when ready

Message 2 (this program):

> Ok great, let's synthesize ~/hh-launch/2026-11-29_launch-readiness-plan.md into a rigorous design and implementation spec that we decompose into tickets inserted into the build ledger so that we can later drive ~/agent-skills orchestrate-build over them as we did for all work upstream

Message 3 (handoff input):

> oh quick note before you begin -- the SWE-2 High Devin orchestrate-build agent wanted to pass you this doc to review and incorporate into your planning, if relevant: ~/hh-retained/REVIEWER-HANDOFF.md

### 2.2 Operator decisions recorded at planning

Asked through the session's structured-question tool on 2026-11-29 (≈19:00Z);
answers recorded verbatim as the selected option labels. Recommended options were
marked by the agent; the operator's selection is what binds. These are the seed
rows of the ledger's §Q register (Q-L1…Q-L8).

| id | question (abridged) | operator selection (verbatim) |
|---|---|---|
| Q-L1 | Launch positioning | "Instrument + 3 findings" — a Rust runtime/lab where the harness is a typed, swappable experimental variable with receipts; lead findings: the P2 three-harness tie on GLM (HF slice), the P4-C winner's-curse shrinkage (+4.5 pp → −0.5 pp), low effort ~40% cheaper at the same accuracy; explicitly "not a leaderboard" |
| Q-L2 | The HF absolute-level gap | "$0 + funded diagnostic" — a committed external-reference record, a $0 gap analysis, an External-reference site panel, plus a small pre-registered diagnostic run (≤ $25 suggested) behind an operator spend gate |
| Q-L3 | Caveat / typed-token presentation | "Plain-language layer" — ADR: one generated plain sentence + percentages per result; mandatory labels once in one "Scope & caveats" disclosure; verbatim tokens kept in markup/data with glossary tooltips; checkers extended, not weakened |
| Q-L4 | Release | "v0.2.0 + crates" — CHANGELOG for rounds 5–7, release binaries, operator-run crates.io publish |
| Q-L5 | Docs IA for frozen files | "Physical moves + stubs" — move the frozen program files into a program subtree and leave redirect stubs at the old paths |
| Q-L6 | Upstream synthesis rigor | "Full, subagent rows" — research ledger rows executed in fresh-context subagents, synthesis from notes, fresh-context adversarial review, operator ratification, then `decompose-spec mode=extend` with a fresh-context split review |
| Q-L7 | Ticket sizing / dispatch target | "Opus 1M, headless" — size for a fresh top-level Claude Opus-class session with 1M context that can auto-compact (soft ceiling) |
| Q-L8 | Destructive or settings-level housekeeping | "Agent with confirm" — agents perform branch deletion, GitHub settings, HF dataset card upload, crates publish and similar acts with `gh`/`hf` CLIs only after an explicit per-action operator confirmation at a gate |

## 3. Founding audit (verbatim)

> Reproduced byte-for-byte apart from the leading `> ` quote markers. Its
> findings and numbers are **inputs to be audited** (ledger rows A1, A2, B1,
> C1, D1, E1), not findings of this program. Its §2 decision table was put to
> the operator; the answers are §2.2 above.

> # HarnessHarness: last-mile plan for the open-source launch
>
> *Audit date: 2026-11-29. Audited tree: `origin/main` @ `887b2ef4` (PR #429), re-checked against `8ce2aa1a` (PR #430, R7.10). Audit worktree: `/tmp/hh-audit` (detached, built). Evidence files referenced below are in `~/hh-launch/evidence/`.*
>
> This plan is for a fresh Claude Opus-class session (1M context, high effort) to carry out after the operator has reviewed it. Section 1 is the audit. Sections 2–4 are the plan. Section 5 is the launch kit. Section 6 is the guardrails the executing session must respect.
>
> ---
>
> ## 0. Bottom line
>
> **The engineering is real, but the launch surface isn't ready.** HarnessHarness has a large, heavily tested Rust runtime: 56 crates, about 888k lines of Rust, CI green on `main`, and a v0.1.0 release with 49 crates on crates.io. The offline quickstart works; I ran it from a clean build. Living-doc links are clean (458 relative links checked, 0 broken). The project also holds unusually rigorous experiment records: pre-registration, sealed outcomes, Holm-controlled families, and typed refusals.
>
> A first-time reader from HN or Twitter would still not learn three things: **what it's for, what it found, and why to trust it.**
>
> 1. **The results that exist are barely visible, and the most interesting one is missing from the public site.** The Phase-2 harness comparison (mini-swe-agent vs Pi vs Claude Code on GLM-5.3-Flash) is published under GATE-G31. The public `/phase-2/` page still says "Not yet available — awaits FP-S", and `/phase-2/fp/` says "not yet published — publication gate pending".
> 2. **The site doesn't present results the way the HF leaderboard does.** The HF board shows charts, ranks, CIs, a cost-accuracy plot and noise analysis. Our site shows walls of typed tokens, ppm integers and repeated label banners, and it has visible rendering bugs.
> 3. **There's an unexplained, launch-critical gap against the HF board.** The task trees are byte-identical (TB 2.1 `12b75656` ≡ HF's pin `d49e28f1`). On the *same tasks*, HF's public per-trial data gives 72–87% for these harnesses at high effort. HH measured 58–62% (Phase 2) and 47% (Phase 4 baseline). An HN commenter will spot this in minutes. We have to diagnose it and present it before launch, not after.
> 4. **The docs are accurate but written for the build process, not for people.** Gate IDs, REQ IDs, `withheld{…}` tokens and "card states" appear in the README's first screen. No hero visual, no "why", no results teaser, and only one diagram in the living docs.
>
> Nothing here needs new engineering of the kernel. The last mile is about the results layer, the site, docs and visuals, CLI first-run polish, release hygiene, and a launch kit. Most of it costs $0. One optional diagnostic run (D3) is a spend decision.
>
> ---
>
> ## 1. Audit findings
>
> ### 1.1 Where the experimental results stand
>
> The intent (experiments spec §10.1, Q-X7/Q-X9) was a ≤ $100 first pass that proves the evaluation machinery end to end. It would replicate a slice of the HF board: mini-swe-agent, Pi and Claude Code on GLM-5.3-Flash, TB 2.1 held-out tasks, k = 5. It would then test HH-native parity with mini-swe-agent and one HH-native configuration contrast. A Round-7 second pass added the §8.x exploration → selection → held-out confirmation pipeline.
>
> | Phase | What ran | Outcome (verbatim class) | Plain numbers | Source |
> |---|---|---|---|---|
> | **P1** execution-surface replay | TB-core 0.1.1, oracle agent, `tb` vs a reference podman runner, $0 | recorded, internal | 30/30 task-pair agreement (oracle, R = 1); HH cells × `tb` 14/16 first-attempt, 26/30 final fold; efficacy 0 *by construction* | `docs/results/phase1-execution-surface-replay.md` |
> | **P2** comparative (first pass) | 10 held-out TB 2.1 tasks × k = 5, GLM-5.3-Flash via Ollama Cloud, effort `high`, allowlisted egress | `executed{adr-0453}`; Holm family not rejected | **mini-swe-agent 58% [47–65]**, **Pi 62% [50–67]**, **Claude Code 60% [49–65]**. Δ vs mini +4 / +2 pp, Holm-adjusted p = 1.0. pass^5 40/40/50%, pass@5 90/70/80%. 69/69 integrity flags cleared (HUMAN-H20). Cost/solve: mini $0.09; **Pi/CC unmetered** | `docs/build/reports/2026-11-20-fp-w4x-results-p2-fp-frozen.json` |
> | **P3** HIR parity | L1 request-level conformance on a 7-task dev corpus; L2 paired verdicts N = 50 | L1 **pass** (8 sequences, 0 divergence); L2 `unavailable{h_side_verdicts_absent}` | The HH-native side produced **no scored verdicts** in W4 (49 × `test.sh` absent, 1 container fault). The headline "HIR reproduces mini-swe-agent" claim is untested at the verdict level | `…/l1/2026-11-18-fp-ws1-l1-conformance.json`, `…/2026-11-20-fp-w4x-results-p3-l2-frozen.json` |
> | **P4** first pass | V5 `rsn-drop` vs HH-native baseline, 10 tasks × k = 5 | contrast `unavailable` (no baseline verdicts) | V5 alone 40% [34–52] | `…/2026-11-20-fp-w4x-results-p4-fp-frozen.json` |
> | **P4** second pass | Exploration on 11 dev tasks selected V1 = `effort_pin=low` (+4.5 pp, exploratory). Confirmation: baseline (HH-native mini-swe-agent, `high`) vs V1 on **37 held-out tasks × k = 5 = 370 slots**, pre-registered and hashed before subjects | 11-26: `inconclusive{unresolved_cell}` (367/370). 11-28 amended completion (GATE-G39, post-hoc labelled): **not confirmed; interval includes 0** | **baseline 47.0%, V1 46.5%, Δ −0.5 pp.** Cost/trial **$0.056 vs $0.034 (−40%)**. The +4.5 pp exploratory winner shrank to −0.5 pp on held-out tasks, which is the winner's-curse effect the design pre-registered | `…/2026-11-26-fp-p4c-confirmation.json`, `…/2026-11-28-fp-p4c-confirmation-completion.json` |
> | Spend | | | Round 6 first pass **$31.89** (GATE-G32). Round-7 phase cumulative **$68.83** (GATE-G37). How these two compose still needs reconciling on the spend page (§3 W1-4) | `docs/status.md`, `docs/build/readouts/GATE-G37.md` |
>
> **HF cross-reference on identical tasks.** This is my audit computation. It is exploratory and not a committed packet. It is mapping-independent: the mean over tasks of the per-task pass share from HF's public `trials.csv` at board v0.1.12 (`~/hh-launch/evidence/hf_matched_tasks.py`).
>
> | Harness (GLM-5.3-Flash) | HF on P2's 10 tasks, high / low | HH P2 (high) | HF on P4-C's 37 tasks, high / low | HH P4-C |
> |---|---|---|---|---|
> | mini-swe-agent | 73.3% / 63.3% | 58% | 72.1% / 67.6% | HH-native baseline (high) 47.0% · V1 (low) 46.5% |
> | Pi | 86.7% / 83.3% | 62% | 73.0% / 73.0% | — |
> | Claude Code | 73.3% / 83.3% | 60% | 71.2% / 75.7% | — |
>
> Readings:
>
> - **The relative picture matches HF's.** On HF's board, GLM's top harnesses are statistically tied too.
> - **The absolute level is 11–25 pp lower in HH.** The serving setup differs, and the labels already say so (`hf_context: different serving setup`). Labels alone won't satisfy a technical audience, though. Candidate causes, all checkable from existing records at $0:
>   - Ollama Cloud serving vs Z.ai or other providers. Quantization and template differences are possible.
>   - Allowlisted egress vs open internet. TB tasks fetch tooling.
>   - HH's 900 s verifier cap vs declared limits up to 12,000 s.
>   - Timeouts: the rc = −15 census is 8 of 185 baseline slots and 13 of 185 V1 slots.
>   - The hosted cell environment.
>   - For P4-C only, the HH-native port itself.
> - **The effort result diverges from HF's.** HF's mini-swe-agent gains +4.5 pp from low → high on these 37 tasks. HH's HH-native lane shows −0.5 pp. This is worth a careful, clearly labelled discussion.
> - The 37-task set contains all 10 P2 tasks. That allows a *descriptive, not pre-registered* per-task look at hosted original mini-swe-agent (P2) vs HH-native mini-swe-agent (P4-C). These are different windows, so label it accordingly.
>
> ### 1.2 Results site (`https://stevevitali.github.io/HarnessHarness/`)
>
> Screenshots: `evidence/hh-home.png`, `hh-p2.png`, `hh-p3.png`, `hh-p4.png`, and `hf-board.png` for comparison.
>
> | # | Severity | Finding | Evidence / probable cause |
> |---|---|---|---|
> | S1 | **critical** | Phase 2 results are invisible in the public profile. `/phase-2/` is a hard-coded "Not yet available · awaits comparative-quote/1 · FP-S". `/phase-2/fp/`, `frontier/`, `noise/` and `tasks/` all render "not yet published". The internal profile renders `/phase-2/fp/` with data | The phase-2 overview builder was never wired to P2-FP. In the public profile, `FIXTURE_PAGES = {"phase-2/fp/index.html", "phase-2/fp/frontier/index.html"}` (`scripts/site/hhsite/sitepages.py:818`) and the R6.20 fixture-era gating still suppress pages that now carry the real frozen packet. The publication record `phase-2-2026-11-20-flip.json` *does* pin `2026-11-20-fp-w4x-results-p2-fp-frozen.json` (sha `1b011728…`). Home "Channels" card for P2 is hard-coded too (`sitepages.py:240-242`) |
> | S2 | **critical** | Every "source commit" is `unavailable{no .git}`, and every "packet ↗" link points to `github.com/…/blob/unavailable{no .git}/…`. Every receipt link on the home page is broken | `_source_commit` (`sitepages.py:~60-75`) reads `.git/HEAD` directly. It fails in git worktrees (where `.git` is a file) and evidently in the Pages job too. Fix: `git rev-parse HEAD`, fall back to `GITHUB_SHA`, then fail closed with a visible typed state that doesn't produce a link |
> | S3 | high | The Method page contradicts the phase pages. It shows "no pre-registration packet", "L1 gate not reached", "no scan packet" and "no results packet", although the P4-C prereg, the L1 pass, `answer-scan/1` and the results packets are all committed and rendered elsewhere | The Method builder only reads phase-1 inputs |
> | S4 | high | Phase 4 leads with the superseded 11-26 `inconclusive{unresolved_cell}` fold. The amended 11-28 completion sits far below it, mislabelled "recorded 2026-11-26 · ticket 333_R7.6". No plain-language headline (47.0% vs 46.5%, Δ −0.5 pp, −40% cost). Raw `all_planned_bound`, ppm values and JSON-pointer paths appear in the body | Section order in `_p4c_section`; completion packet metadata is shown with the parent's fields |
> | S5 | high | Each phase page opens with a wall of 10–12 label lines. The phrase "first pass — capability demonstration on 10 held-out TB 2.1 tasks at k = 5; below the declared precision target; not leaderboard-comparable" repeats about 8 times on `/phase-4/` | Every `labels.*` value gets the scope suffix concatenated, then each is rendered as its own banner line |
> | S6 | high | The home page only shows phase-1 oracle material ("Readings": parity tranche, study report, $0 spend). Nothing about a harness comparison or the P4 finding. The "Confound — hf-model-inference" card is **duplicated**, and `inconclusive_with_receipt` overflows into the packet column | `home_page` readings list; CSS lacks wrapping on display numerals |
> | S7 | medium | Raw HTML escaped into text: `<span class="stamp verified" …>` appears literally on `/phase-1/`, and `<b>parity tranche 3</b>` appears in the Spend table | Double-escaping in a bounds renderer and the spend row label |
> | S8 | medium | The Spend page covers phase 1 only ($0.00 and `unrecorded{pre_schema}`). Rounds 6 and 7 ($31.89 and $68.83) are absent. The headline "≤ $100 for the whole first pass" isn't shown anywhere | `spend.json` derives from phase-1 inputs |
> | S9 | medium | No visualizations beyond one golden `fp-frontier.svg`. HF shows per-harness bars with CI whiskers and tie brackets, cost bars, a Pareto frontier, a ranks heatmap, reliability bars and noise | Generator is stdlib-only with a strict CSP, so charts must be inline SVG built in Python (feasible: `components.interval_svg` and `cost_axis_svg` exist) |
> | S10 | medium | Social/SEO metadata: `og:title` is "Overview", `description` is "Overview", and `og:image` is a *relative* `assets/og.png`, which crawlers won't resolve. No Twitter card. Every page has the same generic title | `pages.shell` |
> | S11 | medium | The vocabulary is internal: "Channels", "Readings", "Calibration block", "packet", ppm, `unrecorded{pre_schema}`, "awaits schema". There's no glossary or "how to read this site" page | Copy |
> | S12 | low | The HF dataset `SteveVitali/harnessharness-archive` (public, rev `65d470e5`) has **no dataset card**: no `README.md` at the repo root. A committed card exists at `docs/build/reports/2026-11-19-fp-dataset-card.md` | Upload never included it |
>
> ### 1.3 Documentation
>
> | # | Severity | Finding |
> |---|---|---|
> | D-a | high | **The README is written for the build record, not for newcomers.** The first screen after the intro is a "Where to start" spine whose first bullet is "Run a useful task — *not yet available*". The spine's wording is pinned by `scripts/check-position.sh`. There's no one-sentence value proposition with a visual, no "why this exists" (the harness as a typed, swappable, content-addressed experimental variable), no results teaser, no badges, and no GIF. The quickstart is a raw JSON-RPC heredoc rather than `hh run start` |
> | D-b | high | **`docs/status.md` is stale and self-contradictory.** It says the P4-C packet "is not on the results site", but it was published under GATE-G38, and the 11-28 completion isn't mentioned. The page is layered "Update …" paragraphs going back to 2026-10-27 ("As checked on 2026-10-27 … Crates.io publication is incomplete"), and a reader has to diff them mentally. `docs/results/README.md` is more current but is a table of gate-record minutiae |
> | D-c | high | **The docs IA mixes reader guides with process artifacts at the same level.** `docs/` top level holds the 1,100–1,900-line founding research reports (`1_…`, `2_…`, `3_…`), `brief.md`, `decomposition-prompt.md`, `OUTLINE_TRACE.md`, all the `experiments-*` program files, `spec-ratification-review.md` and `protocol-resource-review.md`, next to `getting-started.md`. `docs/README.md` is a good map, but it's an edit-mode table for maintainers. Many of these are *frozen*, and historical records cite their paths, so moving them is an operator decision (D7) |
> | D-d | medium | **`docs/experiments.md` is misnamed.** It documents the four *offline example cards* (EX-01..04), while the experiments program lives in `experiments-spec.md` |
> | D-e | high | **Missing reader docs:** a concepts primer (harness, HIR/1, assembly/variants, ledger, receipts, Lab, hosted vs native participants); a "your first experiment" tutorial (EX-02 is the natural base); an explanation of the experiment pipeline (pre-register → quote → gate → window → seal → fold → review → publish); a "reproduce our results" how-to (recompute the site from packets, fetch the dataset); a **glossary of the typed vocabulary** (`withheld{…}`, `unavailable{…}`, `refused{…}`, ppm, packet, fold, gate, HUMAN-H rows, evidence classes); a FAQ ("Is this a leaderboard?", "How does this relate to the HF board?", "Why Ollama/GLM?", "Why so many refusals?") |
> | D-f | medium | **Visuals:** the living docs contain one Mermaid diagram (`architecture.md`). No sequence diagram of a run, no ledger hash-chain figure, no pipeline diagram, no screenshots, no social preview image |
> | D-g | medium | **CHANGELOG** stops at 0.1.0 (2026-10-28). Rounds 5–7 (experiment runner, model proxy, egress relay, results site, P4 machinery) are unreleased and unsummarized |
> | D-h | low | `architecture.md`, `reference.md` and `getting-started.md` are solid and verified. Keep their substance; they mainly need diagrams and links to new concepts and glossary pages |
>
> ### 1.4 First-run UX (measured)
>
> - A clean debug build of `hharness-cli` and `hharness-kernel` took **7 min 28 s** on this Mac. The quickstart then succeeded: `connectivity: ok`, `lifecycle.run.finished` succeeded.
> - `hh --help`, `hh run --help` and `hh lab` emit JSON (`invocation_error`, or `infrastructure_failure: spawn hh-kernel: No such file or directory`). There's no human help text, and help shouldn't need a kernel.
> - `hh` doesn't find the sibling `hh-kernel` in its own directory. `HH_KERNEL_CMD` is always required.
> - All output is JSON envelopes, with no human-readable rendering on a TTY.
> - The README's local-model block depends on a long `--override` JSON pointer. It works, but it's intimidating.
>
> ### 1.5 Repository, GitHub and release hygiene
>
> - GitHub `homepageUrl` points at the repo itself instead of the results site. Discussions are disabled. There's no social preview image. GitHub detects the license as "Other", because dual `LICENSE-MIT` / `LICENSE-APACHE` files aren't recognized. Topics are good; consider adding `llm`, `ai-agents`, `benchmark`, `terminal-bench`, `reproducibility`.
> - **Repository weight:** GitHub reports about 245 MB, and `docs/build/` is about 481 MB on disk with 7,553 tracked files. That includes harvested trial trees containing TB 2.1 task files (e.g. `…/harvest/fp-wc5/…/tests/reference.jpg`). Clones will be slow. The README should offer `--filter=blob:none`. TB 2.1 is Apache-2.0, so attribution in `THIRD_PARTY_NOTICES` or a NOTICE should cover the vendored task material.
> - There are dozens of stale remote branches (`codex/harnessharness-*`, `ci-fix-*`, `backup-pre-elide`, …).
> - The only release is v0.1.0, from before rounds 5–7. Binaries and crates don't contain the experiment apparatus the README and site describe.
> - CI on `main` is green (ci ≈ 22–25 min; pages 35 s).
>
> ### 1.6 Security and legal pre-flight
>
> - **The `hf_` token "exposure" (LEDGER OPEN FINDING, 2026-11-28) is very likely a benchmark fixture, not a credential.** TB 2.1's `sanitize-git-repo` task exists to plant fake AWS, GitHub and **Hugging Face** tokens for the agent to scrub (upstream `instruction.md`). Verify by byte-matching the 34 occurrences against the upstream task tree at `12b75656`. If they match, record that dated disposition and close the operator flag. If they don't, rotate the token and request HF history removal for commit `9a3feaaa`.
> - Run a full-history secret scan (`gitleaks detect --log-opts="--all"`) on the GitHub repo before announcing. CI runs gitleaks on PRs, but a launch warrants one full sweep.
> - Check that terms permit publishing: GATE-G31's verbatim says "I've read hugging face and ollama terms". Also confirm that Claude Code's terms and Anthropic's usage policy permit the published Claude Code-on-GLM numbers (Q-X26 terms).
>
> ---
>
> ## 2. Operator decisions required before execution
>
> The executing session should get these answered first, one `ask_user_question` batch. My recommendation is marked ★.
>
> | ID | Decision | Options |
> |---|---|---|
> | D1 | **Process weight for the last mile** | ★ (a) Register a small **Round-8 "LAUNCH" block** in `docs/tickets/00_MANIFEST.md`: 8–10 tickets plus one publication gate and one launch gate. This keeps the guard, ledger and doc checkers consistent. (b) A lightweight launch branch with ordinary PRs and one ADR, outside the manifest |
> | D2 | **Launch positioning** | ★ "A Rust runtime and lab where the harness is a typed, swappable experimental variable, and every result keeps its receipts." First findings: (1) on GLM-5.3-Flash, mini-swe-agent, Pi and Claude Code are statistically tied on 10 TB 2.1 tasks; (2) a +4.5 pp exploratory winner shrank to −0.5 pp on 37 held-out tasks; (3) low reasoning effort was 40% cheaper at the same accuracy. **Explicitly not a leaderboard.** Alternative: lead with the runtime only and keep results secondary |
> | D3 | **The HF absolute-level gap** | ★ (a) Run a $0 diagnosis from committed records, then publish an "External reference: HF board" panel and a gap-analysis note before launch. (b) In addition to (a), a small funded diagnostic (≤ $25 suggested): the original mini-swe-agent on the 10 P2 tasks with HF's provider route or open egress, to separate serving from network effects. (c) Launch with labels only (not recommended) |
> | D4 | **Site scope** | ★ Evolve the existing generator: stdlib-only, deterministic, strict CSP, checker-gated. Fix S1–S12, add a plain-language layer and an HF-style chart set. Alternative: a new front end (needs ADRs for dependencies and CSP) |
> | D5 | **The typed-token / mandatory-label posture on the site** | ★ ADR "plain-language presentation layer": keep every mandatory label and verbatim token in the markup and data, but show one human sentence per result and fold the labels into one collapsible "scope & caveats" disclosure. This may need a dated note against experiments-spec §9.2's honesty rules and `check-site.sh` claim rules. Alternative: keep the current wall |
> | D6 | **Release** | ★ Cut **v0.2.0**: CHANGELOG for rounds 5–7, binaries, crates.io publish of the 49-crate set (operator-run). Alternative: launch on v0.1.0 binaries plus source build |
> | D7 | **Docs IA moves** | ★ Don't move frozen files. Historical records cite their paths. Restructure navigation only: a reader-first `docs/README.md` plus a `docs/program/README.md` index that *links* the frozen research and spec-process files. Rename only the living `docs/experiments.md` → `docs/examples.md`, with a stub. Alternative: physical moves with redirect stubs |
> | D8 | **Repo weight and branches** | ★ Leave history. Document partial clone. Delete merged stale remote branches. That's destructive, so list them for explicit confirmation. Alternative: move harvest trees to the HF dataset going forward |
> | D9 | **Launch logistics** | Channels (Show HN, X/Twitter thread, r/LocalLLaMA, HF community post, a note to Joel Niklaus as courtesy and cross-reference), timing, who answers comments for the first 6 hours |
>
> ---
>
> ## 3. Workstreams
>
> Order: **W0 → W1 → (W2 ∥ W3 ∥ W4) → W5 → W6 → W7 → W8 → W9**. W2's publication-affecting changes must be **batched into one publication gate** (§6). Every task lists *files*, *done when*, and *verify*.
>
> ### W0: Setup and guardrails
> 1. Fresh worktree from `origin/main`. Run `bash scripts/deferrals-open.sh`. Read the 3–4 open DF rows (DF-R7.3-1, DF-R7.5-2, DF-R7.8-1, …) and note which ones the launch touches. ADR-0455 is `proposed` and pending an operator ruling. Surface it; don't decide it.
> 2. If D1 = (a), register the Round-8 tickets and gates in `00_MANIFEST.md` and `LEDGER.md` through shell writes. Run the supplement guard (`docs/build/tools/check-supplement-guard.sh`) and the external build-memory validator.
> 3. Record the baseline: `cargo fmt --all --check`, `bash scripts/check-living-docs.sh`, `bash scripts/check-site.sh --profile internal|public`, `check-position`, `check-examples`, `check-trace`, `check-contributing` (both modes), `check-bm-tools`, `check-live-evidence`.
>
> ### W1: Results data layer (correctness first, $0)
> 1. **W1-1 Phase-2 public render.** Make the public profile render `/phase-2/` and `/phase-2/fp/*` from the pinned `p2-fp` frozen packet. Retire the fixture-era gates (`FIXTURE_PAGES`, the hard-coded channel states). Fixture inputs (`p2-pilot`, `p2-quote`, `p2-index`) stay fixture-labelled, or are dropped from the phase-2 input set if the operator agrees. Dropping them changes the pinned set and needs the publication gate. *Done when* the public `/phase-2/` shows the three arms with intervals, pass^5/pass@5, Holm result and integrity panel. *Verify:* `check-site.sh` both profiles, add a regression test under `scripts/site/tests/` that fails on the old gating, and rebuild with `python3 scripts/site/build.py --emit && --check`.
> 2. **W1-2 Source commit.** Replace the `.git/HEAD` reader with `git rev-parse HEAD` → `GITHUB_SHA` → typed absent state, where an absent state renders **no link**. Add a test for a worktree `.git` file and one for an absent `.git`.
> 3. **W1-3 Method and Spend pages read every phase.** Wire the prereg packets (P2-FP's frozen protocol, `2026-11-24-fp-p4c-prereg.json`), the L1 pass, `answer-scan/1` and the results packets. The Spend page gets a per-round ledger (R5 / R6 / R7: model billed or WAL-authoritative vs compute estimated, the ≤ $100 envelope). First reconcile how $31.89 and $68.83 compose, citing GATE-G32, GATE-G37 and HUMAN-H21. Don't recompute billing.
> 4. **W1-4 Phase-4 ordering.** Show the amended completion first, labelled "post-hoc completion (GATE-G39); the executed packet is never rewritten", with the 11-26 fold beneath as history. Fix the completion block's metadata so it shows its own `recorded_at` and ticket.
> 5. **W1-5 HF external-reference packet ($0).** A stdlib script (`scripts/site/external/hf_reference.py` or similar) that:
>    - downloads HF board **v0.1.12** `results/index.json`, verifies the per-file sha256 it lists, then fetches the needed `trials.csv`;
>    - computes matched-task rates with a task bootstrap for mini, Pi and CC at high and low, on the P2 10-task set and the P4-C 37-task set;
>    - emits a new committed record, e.g. `hh-external-reference/1`, labelled **"external reference — different serving setup, 3 attempts, HF's harness versions; not an HH measurement"**.
>
>    This needs a schema registered under the site codec and checker. The starting computation is `~/hh-launch/evidence/hf_matched_tasks.py`. Confirm the per-task cell order in the P2 `seed_material` against the window's slot list before any per-task display.
> 6. **W1-6 Gap diagnosis ($0).** Build a committed analysis record from existing slot and window records:
>    - per-task HH vs HF discordance;
>    - rc census: timeouts (−15), `verifier_unavailable`, `reward_absent`;
>    - egress-denial counts from the relay logs in the harvest trees;
>    - agent wall time vs declared timeout;
>    - verifier time vs the 900 s cap;
>    - the Ollama route and quantization as recorded.
>
>    Output a ranked list of candidate causes, each with its evidence and the experiment that would settle it. If D3 = (b), draft the funded-run pre-registration and quote, then stop at the operator's spend gate.
> 7. **W1-7 Hosted-arm cost.** Pi and CC show `w4x_unmetered` and $0 per solve. Check whether WAL or proxy records allow attribution after the fact. If not, the site says "unmetered" as a typed absence, never "$0".
> 8. **W1-8 Token disposition.** Byte-match the `sanitize-git-repo` occurrences against the upstream TB 2.1 task tree. Append a dated disposition to the LEDGER finding.
>
> ### W2: Results site redesign (HF-grade, HH-distinct)
> Constraints: stdlib Python, deterministic output, strict CSP (no external fonts or scripts), inline SVG, `check-site.sh` claims rules, accessible colours (light and dark), golden files updated deliberately.
>
> 1. **W2-1 Plain-language layer** (per the D5 ADR). Each result block gets:
>    - one human headline sentence, generated from packet fields rather than free text, so the claims checker can verify it;
>    - percentages instead of ppm;
>    - a single "Scope & caveats" disclosure holding every mandatory label once, de-duplicating the repeated scope suffix (S5);
>    - verbatim tokens kept in `<code>` with a glossary tooltip.
> 2. **W2-2 Home page rewrite.** Hero: "Same model, same tasks, every call receipted." Three headline findings (P2 tie, P4 winner's-curse shrinkage, effort cost) with sparkline-scale figures. "How we work" in four steps with an icon strip. Cards link into phases. Remove the duplicate confound card and fix overflow (S6).
> 3. **W2-3 Chart set**, as inline-SVG components with tests and goldens:
>    - per-arm rate dot-and-whisker with **HF reference markers** (hollow) on the same task set;
>    - per-task heatmap: task × arm with k = 5 cells, plus HF's 3 attempts alongside;
>    - reliability bars from pass^k to pass@k;
>    - **exploration → confirmation shrinkage chart**: the +4.5 pp exploratory estimate with its optimism band vs the −0.5 pp confirmed Δ with its interval;
>    - P4-C cost-vs-accuracy (baseline vs V1);
>    - per-round spend waterfall against the $100 ceiling;
>    - pipeline diagram on Method (pre-register → quote → gate → window → seal → fold → review → publish).
> 4. **W2-4 "External reference: HF board" panel** on Phase 2 and Phase 4, from W1-5, with the gap analysis from W1-6 linked prominently ("Why our absolute numbers are lower").
> 5. **W2-5 Rendering bugs:** S7 escaping, S11 copy, a `How to read this site` page, and a site glossary shared with the docs glossary.
> 6. **W2-6 Metadata:**
>    - per-page `<title>` and `description`;
>    - absolute `og:image` / `og:url`, plus `twitter:card=summary_large_image`;
>    - a generated 1200×630 OG image (`raster.py` exists) showing the headline finding;
>    - favicon check;
>    - `sitemap.xml`.
> 7. **W2-7 Visual review.** Headless Chrome screenshots of every page at 1440 and 390 widths, in both themes. Read them back and compare against `evidence/hf-board.png`. Run a contrast and axe-style check (REQ-XF accessibility section §9.5).
> 8. **W2-8 Dataset card.** Upload `docs/build/reports/2026-11-19-fp-dataset-card.md`, updated for the R7 archive, as `README.md` on the HF dataset. This is an operator-credentialed act: prepare it and hand it over.
>
> ### W3: README and docs IA
> 1. **W3-1 README rewrite.** Keep the `<!-- quickstart:begin/end -->` and `<!-- spine:begin/end -->` markers and every phrase `check-position.sh` and `check-quickstart.sh` pin. Change the checkers only deliberately, with their mutation self-tests (`scripts/ci/test-check-*.sh`). Structure:
>    - title, one-line value prop, badges (CI, crates.io, license, results site), hero diagram (SVG, committed);
>    - "Why HarnessHarness" (3 bullets);
>    - "What we found so far" (3 findings + one chart image linking to the site, each with its scope caveat);
>    - "Try it in 5 minutes": release binary first, then source build with the measured 7–8 min warning, then the quickstart via `hh run start` if W5 lands, keeping the JSON-RPC version in getting-started;
>    - "Readiness at a glance" (the spine, reworded but still honest);
>    - Docs table, Contributing, License.
> 2. **W3-2 `docs/README.md`.** Reader paths first (New here / Integrate / Run experiments / Reproduce results / Contribute). Move the edit-mode table to a "For maintainers" section. Add `docs/program/README.md`, an index of the frozen research, spec and decomposition records, so the frozen files stay put (D7).
> 3. **W3-3 `docs/status.md` restructure.** A dated "Current state" summary table at the top: runtime, release, experiments, site, known gaps. Move the layered updates into a "History" section, verbatim, so living truth sits above dated history. Fix the stale P4-C sentence (finding D-b) and add the 11-28 completion.
> 4. **W3-4** Rename `docs/experiments.md` → `docs/examples.md`, leaving a one-line stub. Update the links and the `check-examples.sh` references.
> 5. **W3-5** `docs/results/README.md`: add a human summary above the gate-record table, and link the site's phase pages and the gap-analysis note.
>
> ### W4: New docs and diagrams
> All of these are living docs. Verify every command against source, execute every offline example, and run the doc checkers.
>
> 1. `docs/concepts.md`: harness, HIR/1, assembly/variants/slots, sealing and content identity, run/session, ledger and receipts, replay, Lab, hosted vs native participants, evidence classes. Diagrams:
>    - Mermaid component map (an extended version of architecture's);
>    - Mermaid **sequence diagram** of one run (client → kernel → control → gateway/monitor → ledger);
>    - hash-chained ledger figure (SVG).
> 2. `docs/tutorial-first-experiment.md`: EX-02 as a narrative tutorial (2 tasks × 2 arms × 5 reps), ending in reading the analysis.
> 3. `docs/how-experiments-work.md`: the §8.x and §10.1 pipeline in plain words. Gates, sealing, Holm, what "withheld" means, and why negative and inconclusive results are first-class. Mermaid flowchart.
> 4. `docs/reproduce-results.md`: recompute the site byte-for-byte; verify packet digests; fetch the HF dataset at the pinned revision; rerun the HF reference script.
> 5. `docs/glossary.md`: every typed token family and ID prefix (REQ, ADR, DF, BL, GATE, HUMAN, Q-X, CC, C0–C5), evidence classes, card states. Link it from the README, site and status.
> 6. `docs/faq.md`: leaderboard vs instrument; HF relationship and the gap; why Ollama and GLM-5.3-Flash; costs; why so many typed refusals; how to add a harness or variant; Windows support.
> 7. Diagram assets go in `docs/assets/` as committed SVG, not generated at build time, with sources (Mermaid or hand SVG) kept beside them. Plus one asciinema-style animated SVG or GIF of the quickstart (optional).
>
> ### W5: First-run UX (small, test-first code changes in `hh-cli` only; K-2 respected)
> 1. `hh --help`, `hh <noun> --help` and `hh help`: human text, exit 0, **no kernel spawn**. Error usage stays a typed JSON envelope when stdout isn't a TTY, or always if the contract requires it. Check the CLI's contract tests first.
> 2. Kernel discovery: `HH_KERNEL_CMD` → sibling `hh-kernel` next to `current_exe()` → `PATH`. Typed refusal names all three.
> 3. Optional: `--format human` (default on a TTY?) for `run status`, `run events` and `doctor`. Only if the existing contract tests allow it. Otherwise document `jq` recipes.
> 4. Regression tests that fail without each change. Run `cargo test -p hharness-cli` and `cargo clippy -p hharness-cli -- -D warnings`, then update getting-started and the README quickstart. `check-quickstart.sh` reads committed HEAD, so commit before running it.
>
> ### W6: Repo, GitHub and release
> 1. GitHub settings (operator): set homepage → results site; enable Discussions with Q&A, Ideas and Show-and-tell; upload a social preview (reuse the W2-6 OG art); add topics. Optional: a top-level `LICENSE` containing the standard dual-license notice so GitHub renders "MIT OR Apache-2.0" (check that `check-living-docs` and `deny.toml` aren't affected).
> 2. Add issue labels and seed 8–12 `good first issue` items, e.g. CLI human output, Windows notes, a new plugin variant, site a11y, a docs example in TS.
> 3. Release v0.2.0 (D6): CHANGELOG entries from BUILD_INDEX rows for rounds 5–7 (no fabricated entries); `release.yml` binaries; `scripts/publish-order.sh` dry-run; the operator runs the crates.io publish. Update `docs/status.md` "Availability" from the crates.io API.
> 4. List merged stale remote branches for operator-confirmed deletion (D8). Document `git clone --filter=blob:none` in README and getting-started.
> 5. Add TB 2.1 (Apache-2.0) attribution for vendored task material in the harvest trees, via the generator for `THIRD_PARTY_NOTICES.md` or a NOTICE section, following the generated-file rule.
>
> ### W7: Security and legal pre-flight
> 1. W1-8 token disposition (above).
> 2. Full-history gitleaks on the GitHub repo. Scan the HF dataset at the pinned revision with the registered `hh-secret-scan` patterns, now including `hf_`.
> 3. Confirm terms coverage for publishing Claude Code and Pi results on GLM via Ollama (Q-X26 record), and cite it on the site's About page.
> 4. Check `SECURITY.md` and private vulnerability reporting are enabled; CODEOWNERS is correct.
>
> ### W8: Launch kit (drafts for the operator; nothing posted by the agent)
> 1. **Show HN post.** Title options:
>    - "Show HN: HarnessHarness – a Rust lab that treats the agent harness as an experimental variable"
>    - "Show HN: We tried to replicate the HF harness leaderboard with receipts"
>
>    Body of about 250 words: what it is, the three findings with caveats, the HF gap stated up front, links to the repo, site, reproduce guide and FAQ.
> 2. **X thread** (8–10 posts), each with one chart from W2-3. The shrinkage chart and the HF-reference dot plot carry it.
> 3. **Blog-style write-up** (`docs/results/2026-12-first-results.md`, living, dated): method, findings, the gap analysis, limitations, what's next (later-pass routing register).
> 4. **Courtesy note** to the HF board author: cross-reference, matched-task comparison, an invitation to check.
> 5. **Prepared comment answers:**
>    - "Why are your numbers lower than HF's?"
>    - "Is this just a leaderboard?"
>    - "Why Rust?"
>    - "888k lines?"
>    - "Why Ollama?"
>    - "What's 'withheld'?"
>    - "Can I run it with my model or harness?"
>
> ### W9: Final verification and fresh-eyes review
> 1. **Clean-clone timing** on macOS and Linux (GitHub Codespace or a container): release-binary path and source path. Record actual times in getting-started.
> 2. **Cold-reader test:** a subagent with no repo context gets only the README URL and site URL, and must answer "what is this, what did it find, how do I try it, what are the caveats" within 5 minutes of reading. Iterate until it answers correctly.
> 3. **Claims audit:** every number on README, site, blog and HN draft traced to a committed packet field. Run `check-site.sh` and `check-publication.sh`.
> 4. **Full checker suite:** both modes plus `cargo test --workspace` (or the scoped packages touched), `cargo fmt --all --check`, `check-drift`, `check-removability`, `check-ci-gating`. Report pass/fail/skip counts.
> 5. Screenshot the deployed site after the operator's merge. Lighthouse-style performance and accessibility check.
> 6. **GATE-LAUNCH readout:** what's claimed, what isn't, open DF rows, residual risks. The operator signs it.
>
> ---
>
> ## 4. Milestones
>
> | M | Contents | Exit criterion | Operator touchpoint |
> |---|---|---|---|
> | M0 | D1–D9 answered; W0 | Guard PASS, baseline checks recorded | Decisions |
> | M1 | W1-1…W1-8 | Public build renders P2 results; links resolve; HF reference and gap records committed | Spend gate only if D3 = (b) |
> | M2 | W2 + W3 + W4 | Site and docs rewritten; checkers green; screenshots reviewed | **One publication gate** (new `hh-site-publication/1` records for every phase whose input set changed) |
> | M3 | W5 + W6 | CLI help and discovery merged; v0.2.0 released | Crates publish, GitHub settings, branch deletion |
> | M4 | W7 + W9 | Security and claims audits clean; cold-reader test passes | GATE-LAUNCH |
> | M5 | W8 | Launch posts ready | Operator posts |
>
> ---
>
> ## 5. What we claim at launch, and what we don't
>
> **Claim (each with its caveat attached):**
> - The runtime: durable, hash-chained, replayable agent runs; a typed boundary over three bindings; permissioned tool effects; Rust/TS/CLI/MCP/ACP surfaces. Scope: what's in `docs/status.md`.
> - On GLM-5.3-Flash via Ollama Cloud, 10 TB 2.1 held-out tasks, k = 5: mini-swe-agent 58%, Pi 62% and Claude Code 60%, with no difference detected (Holm). Pre-stated as near-zero power, so this is a pipeline demonstration.
> - On 37 held-out tasks, k = 5, pre-registered: lowering reasoning effort on the HH-native mini-swe-agent configuration didn't change accuracy detectably (47.0% vs 46.5%) and was about 40% cheaper per trial. The exploratory +4.5 pp didn't replicate. Amended completion is labelled post-hoc.
> - Every number is recomputable from committed packets.
>
> **Don't claim:**
> - Any ranking.
> - Parity of the HIR port at the verdict level (L2 unavailable).
> - Leaderboard comparability.
> - `staging-verified` or production readiness.
> - That our absolute numbers reflect GLM's or the harnesses' capability under HF's setup.
>
> ---
>
> ## 6. Guardrails for the executing session (from AGENTS.md and the audit)
>
> - **Publication is an operator act.** Any change to a phase's site input set (new HF reference input, dropped fixtures) breaks that phase's publication pin. The public build then *refuses*: see `build.py:load_publications`. Batch every input-set change, mint the new `hh-site-publication/1` records, and hand them to the operator gate together. Don't merge PRs (`mergePolicy: OPERATOR`).
> - **Generated files:** regenerate `site-data/` with `python3 scripts/site/build.py --emit`, never by hand. Same for `schema/*.json`, the generated clients, `THIRD_PARTY_NOTICES.md`, `docs/adr/README.md` and `REVISIT_TRIGGERS.md`.
> - **Frozen and historical records** (`spec/`, `docs/*-spec.md`, research reports, `docs/build/**`, `docs/tickets/**`, ADRs): append dated notes or new ADRs only. The plain-language layer (D5) and any spec §9 rule changes need an ADR.
> - **Pinned phrases:** `check-position.sh`, `check-examples.sh`, `check-trace.sh` and `check-contributing.sh` pin README, evidence and contributing phrases. Their self-tests mutate them. Change a checker only deliberately, with its test. `check-quickstart.sh` reads **committed HEAD**.
> - **Dependencies:** no new crates or Python packages without an ADR. The site stays stdlib-only and CSP-strict.
> - **Build-memory writes** (`LEDGER.md`, `DEFERRALS.md`, `BUILD_INDEX.md`) go through shell or Python with `git diff` verification, because of the known edit-tool stale-view anomaly. After each commit, `git show --stat` must list every claimed file.
> - **Evidence labels:** the HF reference is *external*, never `live-executed` or HH-measured. A fixture stays a fixture.
> - **Secrets:** record only `provided: yes/no`. The HF dataset upload and GitHub settings are operator-credentialed.
>
> ---
>
> ## Appendix A: Evidence index (`~/hh-launch/evidence/`)
>
> - `hh-home.png`, `hh-p2.png`, `hh-p3.png`, `hh-p4.png`: deployed site, 1440 px wide, dark theme, captured 2026-11-29.
> - `hf-board.png`: HF Harness Leaderboard v0.1.12, the visual bar to meet.
> - `hf-api-index-v0.1.12.json`: HF board `/api/index` snapshot (2026-11-29T18:13Z).
> - `{mini-swe-agent,pi,claude-code}-{high,low}.csv`: HF per-trial TB 2.1 rows for GLM-5.3-Flash.
> - `hf_matched_tasks.py`: matched-task computation behind §1.1's table.
>
> ## Appendix B: Useful pointers
>
> - Site generator: `scripts/site/build.py`, `scripts/site/hhsite/{sitepages,project,publication,components,raster}.py`, inputs `scripts/site/config/inputs.json`, records `docs/results/publication/`, checker `scripts/check-site.sh`, deploy `.github/workflows/pages.yml`.
> - Result packets: `docs/build/reports/2026-11-20-fp-w4x-results-{p2-fp,p3-l2,p4-fp}-frozen.json`, `…/2026-11-26-fp-p4c-confirmation.json`, `…/2026-11-28-fp-p4c-confirmation-completion.json`, prereg `…/2026-11-24-fp-p4c-prereg.json`, levels `…/2026-11-20-fp-p4-levels.json` (V1 = `effort_pin=low`), selection `…/2026-11-08-fp-selection.json`, windows `…/2026-11-20-fp-w4x-window.json`, `…/2026-11-26-fp-p4c-window-r4.json`.
> - HF data: `https://huggingface.co/buckets/joelniklaus/harness-leaderboard/resolve/results/` (`index.json`, `cells.csv`, `trials.csv.gz`, per-cell `trials.csv`). Board API: `https://joelniklaus-harness-leaderboard.hf.space/api/index`.
> - Spec anchors: experiments spec §3.1 (TB 2.1 identity), §6.11 (reporting contract), §8.8 (claims language), §9 (site), §10.1 (first pass). Operator decisions Q-X7/Q-X8/Q-X9 (HF board as primary inspiration).
> - Build state: LEDGER `nextTicket: DONE`, `lastCompleted: R7.10`, manifest 344/344. The other session's R7.x chain is merged through PR #430.

## 4. Build-agent reviewer handoff (verbatim)

> Reproduced byte-for-byte apart from the leading `> ` quote markers. Written
> by the round-6/7 build agent on 2026-11-28. Its framing that the build "is not
> a leaderboard replication" and that P4/P4-C is the flagship differs from the
> audit (§3), which identifies the P2 first-pass comparative fold
> (mini-swe-agent / Pi / Claude Code on GLM-5.3-Flash, 10 TB 2.1 held-out tasks)
> as the executed HF-board slice. Row A1 adjudicates from the committed packets.
> Its §1, §3, §6 and §7 operating facts (provenance leg, derive.py registry,
> verbatim-pinned §8.8 language, verification battery) are constraints for
> rows B1, B2 and C1 to verify.

> # HarnessHarness — handoff notes for the launch-readiness reviewer
>
> Written 2026-11-28 by the build agent that ran rounds 6–7 (Devin/SWE-2). The manifest
> chain is fully discharged: **344 tickets, zero open deferrals, zero open PRs, all CI
> green on main tip.** Everything below is verified against committed records, not memory.
>
> ## 1. Where the experimental results actually live
>
> | Layer | Location |
> |---|---|
> | Public site (deployed) | https://stevevitali.github.io/HarnessHarness/ — flagship page is `/phase-4/` |
> | Site source of truth | `docs/results/site-data/` — `hh-site-data/1` packets (committed, generated) |
> | Publication records | `docs/results/publication/` — `hh-site-publication/1` records (append-only) |
> | Site generator | `scripts/site/` — `project.py` emits site-data, `sitepages.py` renders HTML |
> | Validators | `bash scripts/check-site.sh --profile internal` and `--profile public`; `bash scripts/check-publication.sh` |
> | Raw evidence | `docs/build/reports/` — window/fold/archive/compute records, each with a `.sha256` sidecar |
>
> Two render profiles exist: **internal** (full) and **public** (what ships). The public
> profile is deliberately provenance-first: every number displayed on the site sits under
> a `data-src` pointer and must carry the packet's raw value verbatim — the check-suite
> provenance leg enforces this. Typed absences (`not_computed`, `refused{…}`,
> `unavailable{…}`, `withheld{…}`) are rendered as states, never imputed.
>
> ## 2. What the results actually say (the honest frame)
>
> The flagship experiment line is **P4 / P4-C**: a preregistered 370-slot fold comparing
> harness variant V1 against baseline over a held-out task tranche. Outcomes, in order:
>
> - **First pass (GATE-G38, published 2026-11-26):** `inconclusive{unresolved_cell}` —
>   367/370 slots settled, 3 cells unresolved (machinery debts, all since repaired).
> - **Completion window (GATE-G39 → R7.10, landed 2026-11-28):** all 370/370 resolved.
>   **V1 θ̂ 464,865 ppm (46.49%) vs baseline 470,270 ppm (47.03%); Δ̂ = −5,405 ppm
>   (−0.54%); fm interval [−68,863, +59,517] ppm includes 0 → "not confirmed; interval
>   includes 0."** The exploratory +4.5% first-pass estimate was optimistic, as labelled.
>   The executed packet is append-only; the completion fold renders under "Amended fold —
>   completion window (post-hoc)" on `/phase-4/`.
> - **Activation refold (R7.9):** V3 `withheld{inert_predicted}` 81,632 ppm; V4
>   `withheld{inert_predicted}` 185,287 ppm; V5 `admitted{forecast_ok}` 264,246 ppm.
>
> **Important framing correction for launch messaging:** the original intent referenced
> replicating a subset of HuggingFace `joelniklaus/harness-leaderboard`. What the build
> actually ran is an *internal preregistered harness-variant fold* — the task corpus
> (`sanitize-git-repo`, `headless-terminal`, `kv-store-grpc`, `model-extraction-relu-logits`,
> …) derives from that harness-eval task set, but this is not a leaderboard replication or
> scoreboard, and the headline result is a *negative* one. Site claims language in §8.8
> ("Not confirmed… inconclusive{unresolved_cell}") is verbatim-pinned by the check suite —
> don't paraphrase it in README or docs without re-running the checkers.
>
> ## 3. Presentation gaps you'll likely want to close
>
> - The site is text tables + provenance spans — **no diagrams, no visual polish**. Adding
>   visuals means editing `scripts/site/sitepages.py`, re-emitting site-data if the
>   projection changes (`python3 scripts/site/build.py --emit`), and keeping
>   `check-site.sh` green on both profiles. Display math outside registered derivations
>   trips the `test_sitedata` code-audit (D-1…D-8 registry in `derive.py`) — register new
>   display math there.
> - The site audit already landed (PR #427): human-readable units (`0.05 (50000 ppm)`),
>   confirmatory section leads the page, long JSON folds into `<details>`.
> - `docs/results/README.md` has the second-pass table row; it may need a results-narrative
>   pass for public readers (the current docs assume build-memory fluency).
>
> ## 4. Known residual — read before writing launch comms
>
> A task-author HF credential baked into `sanitize-git-repo` store-blobs was exposed in
> the public archive dataset's git history (commit `9a3feaaa` on
> `SteveVitali/harnessharness-archive`, pre-correction). Remediated and verified at
> corrected head `65d470e5`; `hf_token` now registered in `hh-secret-scan` patterns.
> **The pre-correction commit remains fetchable** — the operator's disposition is "flag to
> the task author" (LEDGER OPEN FINDINGS, 2026-11-28). Decide whether launch notes
> disclose this; the token is a third-party credential, not ours.
>
> ## 5. How to read the build memory (don't rebuild my orientation)
>
> - `bash scripts/deferrals-open.sh` — currently **empty** (zero open deferrals).
> - `docs/tickets/00_MANIFEST.md` — 344 rows, the authoritative chain order.
> - `docs/build/LEDGER.md` — machine state: `nextTicket: DONE`, `lastCompleted: R7.10`,
>   OPEN FINDINGS, GATE DECISIONS table (G31…G39), PHASE LOG.
> - `docs/build/BUILD_INDEX.md` — one row per landed ticket with verification evidence.
> - `docs/build/runs/`, `docs/build/pr/`, `docs/build/readouts/` — per-ticket ledgers, PR
>   bodies, gate readouts.
> - Row readers: `bash scripts/bm-row.sh <ID>` — never open the whole register.
>
> ## 6. Verification battery (what "green" means here)
>
> ```sh
> cargo build --workspace --all-targets && cargo test --workspace
> cargo fmt --all --check
> bash scripts/check-drift.sh
> bash scripts/check-site.sh --profile internal && bash scripts/check-site.sh --profile public
> bash scripts/check-publication.sh
> bash scripts/check-living-docs.sh && bash scripts/check-bm-tools.sh
> bash "$AGENT_SKILLS_ROOT/skills/build-memory/scripts/check-build-memory.sh" .
> ```
>
> CI: `ci.yml` {ubuntu,macos} build·test·fmt·drift + cargo-deny + gitleaks. Docs-path
> fast-paths are exact (`docs/`, `research/` only — ADR-0362).
>
> ## 7. Rules you must not trip (repo-enforced)
>
> - **Append-only records:** contracts, LEDGER, DEFERRALS, publication records — correct
>   by dated note or new record, never rewrite.
> - **Generated files are not edit targets:** `schema/*.json`, generated clients,
>   `docs/adr/README.md`, `THIRD_PARTY_NOTICES.md` — use their generators.
> - **mergePolicy: OPERATOR** — PRs stack, never merge your own.
> - **Deferrals-first:** `deferrals-open.sh` at session start; closing an unblocked row is
>   part of any run; never delete rows.
> - **Honest refusal / typed absences:** never fabricate or impute a result state.
> - Gitleaks + `hh-secret-scan` run in CI — real secrets have bitten once already (the
>   `hf_` incident above); `order_key` hex pins are allowlisted, don't widen it.
>
> ## 8. Artifacts outside the repo (this machine only)
>
> `~/hh-retained/` holds retained run-roots and upload staging: `p4c/run-root/` (the
> completion-window run root), `p4c-upload-stage/` (decl + corrected tree + receipts),
> `settle/` (cost-settlement evidence), `r7.9-probe/`. If the reviewer needs to re-derive
> archive members or audit a slot transcript, start there — but none of it is required
> for the repo-facing audit.

## 5. Evidence set (operator machine, not committed)

| file under `~/hh-launch/evidence/` | sha256 |
|---|---|
| `hh-home.png` | `e68769e66a9d7fb7d400d17e88d80ae65f56219c7d0788b5a653d341307e3d23` |
| `hh-p2.png` | `aa08f6b5a5f778688877bacb111e3167112e2140f39ca7cd555a52c3109e8d68` |
| `hh-p3.png` | `46dde7008dd3f2d0dbd5a96c8671ebedd3f5e400c09b443eafdd2e09fccd8508` |
| `hh-p4.png` | `5a3c4bf05f14d299d21c780b9bb4d4c6195dbbfdbc8f98722b7f591f5363fff2` |
| `hf-board.png` | `92601b9ea513508551af56fe9cd33d8ececa33819e3c8268e770895d12ecc4d8` |
| `hf-api-index-v0.1.12.json` | `44840572700dc8e75886a937d5a1a7593fd90ecd55bde3b9a75038d00e2c5c88` |
| `hf_matched_tasks.py` | `de1589959f71e6367df3d435d74c70b6850cccc3ba39c5274fdbe77eb9695d4d` |
| `mini-swe-agent-high.csv` | `e98689741f075417b0960762545a0162d402aabe67461c7e995c06cf6e8dfeaf` |
| `mini-swe-agent-low.csv` | `f93f6fab8d8318eb4b42f2c1056cad36e84dbaada8eb446a632fe723daaed476` |
| `pi-high.csv` | `256324b0986b455e07bbef1b398153270e55ea4a6b15a47d2e760c953c559a5e` |
| `pi-low.csv` | `3d4c6117b43711f17fca8e3dbfe0352664f4803cb1d4a64906224a0f4b562ddb` |
| `claude-code-high.csv` | `64456ca65350400db16c84fe9c8c2edc55ac71b279fb0a848d7c5ffecb211315` |
| `claude-code-low.csv` | `b088bd32b6d27c84f9c317ccdc50a88c3501823df81d8a5ce2fac83b86d03e8f` |

Whether any of this enters the repository (and under what licence for the HF
board's data) is row E1's question.

## 6. Fixed constraints (⚑)

- ⚑ The eight §2.2 decisions bind; the program researches within them.
- ⚑ Repository governance binds unchanged: frozen and historical records are
  corrected only by dated notes/ADRs; generated artifacts only through their
  generators; `mergePolicy: OPERATOR`; no new dependency without an ADR; the
  site stays generated from committed records; publication is an operator gate.
- ⚑ Model or compute spend only behind a pre-registered operator spend gate;
  the funded diagnostic is ≤ $25 unless the operator re-authorizes.
- ⚑ No result is promoted: typed absences, inconclusive and negative outcomes
  keep their verbatim class; the plain-language layer restates, never upgrades.
- ⚑ The launch posts themselves are the operator's acts.

## 7. Addenda

(none)
