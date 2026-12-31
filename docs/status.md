# Status and limitations

This page is for anyone deciding whether HarnessHarness fits their work. It
gives the current state in one dated table, then what you can evaluate and
how to read the evidence; older dated updates stay unchanged under History.

## Current state

As of 2026-12-31, checked against commit `f784893e`, after Round 9 was
accepted at [GATE-G55](build/readouts/GATE-G55.md). The Release and
distribution row is from the v0.2.0 release record (2026-12-09) and a live
read of 2026-12-31; the Results site row adds the deploy check of
2026-12-31. Each row names the
committed records it rests on; the numbers are in the generated sentences
below the table, never in free text.

| Area | Current state | Source |
|---|---|---|
| Runtime | The kernel, the `hh` CLI and the `hh-embed/1` boundary (in process, stdio and loopback HTTP): durable hash-chained runs, permissions, budgets, inspection, export and replay. The scope is in [What you can evaluate](#what-you-can-evaluate). The default evidence class is fixture-verified, and dated live records cover the listed legs. Neither `staging-verified` nor a production-readiness rating is claimed. | [Evidence classes](../MAINTAINING.md#evidence-classes); `scripts/check-live-evidence.sh` |
| Release and distribution | The latest release is v0.2.0 (tagged 2026-12-09): macOS and Linux archives holding `hh`, `hh-kernel` and `hh-helper`, with `SHA256SUMS`. The Linux binaries need glibc 2.34 or newer, and the macOS binaries are not signed. The 50 crates of the v0.2.0 publish set, `hharness-runner` included, are on crates.io at version 0.2.0. <!-- cl:NR-12 --> The v0.2.0 `hh` finds the `hh-kernel` beside it ([ADR-0458](adr/ADR-0458-cli-help-discovery.md)); the v0.1.0 `hh` does not. Windows is not a release target. A live read on 2026-12-31 found v0.2.0 still the latest release. | [v0.2.0 release record](build/reports/2026-12-09-v0.2.0-release-record.md) (GitHub and crates.io API reads); [live reads of 2026-12-31](build/reports/round9/2026-12-31-cap9.2-live-reads.json) (`LR-3`); [ADR-0459](adr/ADR-0459-v0.2.0-release-binaries-runners-publish-and-rollback.md); [launch record](build/reports/2026-10-28-launch-record.md) (v0.1.0) |
| Experiments | Phase 1 replays the execution surface with an oracle participant; it says nothing about agent quality. Phase 2 compares three harnesses on one model, and the pre-registered test separated none of them. Phase 3's request-level conformance gate passed, which is not parity evidence; verdict-level parity is unavailable. Phase 4's first-pass comparison is unavailable. Its held-out confirmation was completed on 2026-11-28 by an amended run labelled post-hoc, with the outcome `not confirmed; interval includes 0`. Separately, the network-access diagnostic (GAP-DX1), pre-registered to test one candidate cause of the gap with the external Hugging Face board, has been run; its result, frozen on 2026-12-22, is [`inconclusive{unresolved_cell}`](glossary.md#g-inconclusive), so it establishes no cause. Beside that frozen result, which stays the result of record, a dated correction labelled "post hoc correction, not confirmatory" reads the diagnostic under a fixed classifier and a re-bound review as `separated`, a post hoc result; before that review was re-bound, the same correction was refused and gave no result. | [GAP-DX1 results record](build/reports/2026-12-22-gap-dx1-g49-results-disclosed.json) and [GATE-G47 readout](build/readouts/GATE-G47.md); the [post hoc correction](build/reports/2026-12-29-gap-dx1-g49-correction.json) and its [addendum](build/reports/2026-12-29-gap-dx1-g49-correction-addendum.json) of 2026-12-29; site pages: [phase 1](https://stevevitali.github.io/HarnessHarness/phase-1/), [phase 2](https://stevevitali.github.io/HarnessHarness/phase-2/), [phase 3](https://stevevitali.github.io/HarnessHarness/phase-3/), [phase 4](https://stevevitali.github.io/HarnessHarness/phase-4/); [completion packet](build/reports/2026-11-28-fp-p4c-confirmation-completion.json); [GATE-G39](build/readouts/GATE-G39.md) and [GATE-G43](build/readouts/GATE-G43.md) readouts; [publication records](results/publication/) |
| Results site | The public profile renders every phase that a publication record pins, plus the external reference page and the spend page. The latest phase-4 record is `phase-4-2026-12-07.json`, which supersedes the 2026-11-28 completion-window record. The phase-2 record of 2026-12-30 supersedes that of 2026-12-07, and the external record of 2026-12-30 that of 2026-12-22: the phase-2 page now says more about how the flagged attempts were reviewed, and the external reference page shows the post hoc correction beside the GAP-DX1 result. The spend record is still that of 2026-12-22, which includes Round 8. On 2026-12-31 each file of a local build of `main` at `abdbd97b` was found served unchanged. The site is an internal record; not outside-verified. | [phase-4-2026-12-07.json](results/publication/phase-4-2026-12-07.json) ([GATE-G43 readout](build/readouts/GATE-G43.md)); [phase-2-2026-12-30.json](results/publication/phase-2-2026-12-30.json) and [external-2026-12-30.json](results/publication/external-2026-12-30.json) ([GATE-G54 readout](build/readouts/GATE-G54.md)); [spend-2026-12-22.json](results/publication/spend-2026-12-22.json) ([GATE-G47 readout](build/readouts/GATE-G47.md)); [deploy check of 2026-12-31](build/reports/site/2026-12-31-deploy-verify-abdbd97b.json) |
| Dataset | `SteveVitali/harnessharness-archive` is public. The phase-3 and phase-4 records of 2026-12-07 pin revision `8803d5ef…`. The spend record of 2026-12-22 and the phase-2 and external records of 2026-12-30 pin `e76a2a77…`, the dataset revision after the GAP-DX1 egress logs were uploaded. Earlier pins were `a11591e9…`, `9a3feaaa…` and `65d470e5…`. Every current record that pins a revision references the [dataset card](results/dataset/2026-12-07-dataset-card.md) of 2026-12-07. | `phase-4-2026-12-07.json`, `phase-2-2026-12-30.json` and `external-2026-12-30.json` `dataset` |
| Spend | Not stated here. The per-round spend rollup is on the site's [spend page](https://stevevitali.github.io/HarnessHarness/spend/), published under GATE-G43 and, with Round 8 added, under GATE-G47. Round 9 has no billed act on record, so the rollup did not change; no billing export was read for it. | [Spend summary record](build/reports/spend/2026-12-22-spend-summary.json); [spend-2026-12-22.json](results/publication/spend-2026-12-22.json); [Round-9 spend table](build/reports/round9/SPEND_TABLE.md) |
| Open work and known gaps | Round 9 was accepted at GATE-G55 on 2026-12-31, with 505 of 522 launch-readiness requirements satisfied <!-- cl:NR-32 -->. It finished work that Round 8 had left open on the site, in the docs and in the checkers, fixed the classifier behind the GAP-DX1 result, and published that result's post hoc correction. It ran no new diagnostic window: the operator declined one. The requirements that are not satisfied are waived or only partly met, and each has an owner and a trigger. No launch announcement was posted: the operator declined the launch posts (HUMAN-H25), and ADR-0504 waives the requirements that depended on them. `bash scripts/deferrals-open.sh` lists the open rows; each has an owner and a trigger. Later experiment work is routed with an owner and a trigger. There is no useful-task route yet, verdict-level HIR parity is untested, Pi and Claude Code cost is not metered, and the first-pass tests were planned with near-zero power. Resolved since two History entries: the stack-CI repair that the 2026-11-19 entry says awaits was done on 2026-11-19, and the phase-4 confirming read that the 2026-11-26 entry leaves `pending{clock}` was confirmed on 2026-11-28. | [GATE-G55 readout](build/readouts/GATE-G55.md); [Round-9 closure](build/reports/round9/CAPSTONE_CLOSURE.md) and [routing register](build/reports/round9/ROUTING_REGISTER.md); [GATE-G51 readout](build/readouts/GATE-G51.md) (no new window); [launch outcome record](build/reports/launch/2026-12-23-launch-outcome.md); [ADR-0504](adr/ADR-0504-round-8-posting-legs-and-post-day-7-schedule-waived-after-the-human-h25-decline.md); [Deferrals](tickets/DEFERRALS.md); [Round-6 later-pass routing](build/reports/round6/LATER_PASS_ROUTING.md); [evidence and readiness](evidence.md); [first-pass departures](adr/ADR-0439-r6.27-ar33-first-pass-departures.md) (power); [build ledger](build/LEDGER.md) (the stack-CI repair, 2026-11-19); [confirming-read record](build/reports/2026-11-27-fp-p4c-settlement-confirm.json) |

The plain results, generated from the site's registered sentences
(`python3 scripts/site/build.py --result-blocks` rewrites them; drift fails
the checks):

<!-- result:p2-fp:begin -->
- On 10 held-out tasks with 5 attempts each, success rates were 58% for mini-swe-agent, 62% for Pi and 60% for Claude Code; the pre-registered Holm test separated neither Pi nor Claude Code from mini-swe-agent (adjusted p = 1 for both); this does not show that they perform alike.  <!-- p2-fp · cmp.headline.none_separated@1 -->
- Intervals: mini-swe-agent 47–65% (finite-manifest interval), Pi 50–67% (finite-manifest interval) and Claude Code 49–65% (finite-manifest interval); differences against mini-swe-agent were +4 points for Pi and +2 points for Claude Code (no interval is recorded for these differences).  <!-- p2-fp · cmp.detail.intervals@1 -->
- Model spend per attempt was $0.052 for mini-swe-agent ($0.090 per solved task), model spend only; Pi and Claude Code were not metered (w4x_unmetered).  <!-- p2-fp · cmp.detail.cost@1 -->
- 69 automated integrity flags were raised, 34 of them on passing attempts, and 69 were cleared in operator review (69 of 69 cleared — operator mass ruling (docs/build/readouts/HUMAN-H20.md verbatim)), informed by an independent flagged-excerpt analysis (subagent); for mini-swe-agent, 32 flags were cleared (operator-delegated independent re-review — HUMAN-H19's signature records the verbatim delegation ("…I defer to you…") and the protocol-deviation note; the dispositions are the operator's ruling, the analysis record the cited evidence); 0 were confirmed as integrity violations (the confirmed count is a minimum).  <!-- p2-fp · cmp.detail.integrity@2 -->
<!-- result:p2-fp:end -->

<!-- result:p3-l1:begin -->
- L1 precondition gate passed — not parity evidence: the request-level conformance check returned pass on all 8 recorded sequences from a 7-task development corpus.  <!-- p3-l1 · l1.pass@1 -->
<!-- result:p3-l1:end -->

<!-- result:p3-l2:begin -->
- L2 unavailable: the native side's grading failed on all 50 trials (0 of 50 scored; unavailable{h_side_verdicts_absent}), so no parity measurement exists.  <!-- p3-l2 · l2.unavailable_none_scored@1 -->
<!-- result:p3-l2:end -->

<!-- result:p4-fp:begin -->
- On 10 held-out tasks with 5 attempts each, v5 (hh/v5@corrected-seal) had a success rate of 40% (finite-manifest interval 34–52%); its planned comparison with hh_native is unavailable (unavailable{h_side_verdicts_absent}).  <!-- p4-fp · single.headline@1 -->
<!-- result:p4-fp:end -->

<!-- result:p4c-confirm-completion:begin -->
- Held-out confirmation on 37 tasks, 5 attempts per arm (370 trials, pre-registered): not confirmed; interval includes 0 — success was 47% for the baseline and 46% for V1, a difference of −1 point (95% credible interval −7 to +6 points), Holm-adjusted p = 1 (family P4-C1).  <!-- p4c-confirm-completion · p4c.not_confirmed@1 -->
- The exploration estimate that selected V1 was +4.5 points; it was selected from the same data; estimate is exploratory, and such estimates are expected to be optimistic.  <!-- p4c-confirm-completion · p4c.exploration@1 -->
- Recorded model spend per trial was 40% lower for V1 than for the baseline ($0.034 vs $0.057, approximate per-slot snapshots; descriptive — per-level cost/$/solve/tokens/calls carry no confirmatory claim; no admitted method (Q-X44; REQ-XD-224)); it does not show that accuracy was unchanged.  <!-- p4c-confirm-completion · p4c.cost@1 -->
- This is an amended completion, labelled post-hoc: 3 of 370 trials that could not be graded in the original run (inconclusive{unresolved_cell}, recorded 2026-11-26) were re-executed under GATE-G39 (publication record dated 2026-11-28); the original record is unchanged and had already bounded the difference to −1.1 to +0.5 points.  <!-- p4c-confirm-completion · p4c.amended@1 · record-bound -->
<!-- result:p4c-confirm-completion:end -->

In these sentences, V1 is the configuration that exploration selected and
the baseline is the configuration it was compared against; the phase-4
page names both.

## Availability

The [v0.2.0 release](https://github.com/SteveVitali/HarnessHarness/releases/tag/v0.2.0)
provides archives for macOS (Apple silicon and Intel) and Linux (x86_64 and
AArch64), each with `hh`, `hh-kernel` and `hh-helper`, plus `SHA256SUMS`.
The 50 crates of the v0.2.0 publish set, `hharness-runner` included, are on
crates.io at version 0.2.0, verified through the crates.io API on 2026-12-09
(the [v0.2.0 release record](build/reports/2026-12-09-v0.2.0-release-record.md)). <!-- cl:NR-12 --> The earlier
[v0.1.0 release](https://github.com/SteveVitali/HarnessHarness/releases/tag/v0.1.0)
and its crates at version 0.1.0 stay available ([launch record](build/reports/2026-10-28-launch-record.md)).
A release archive or a source build is the simplest way to get the matched
CLI and kernel pair; see [installation](getting-started.md).

The launch record earns the `public` evidence class for the published crate
set, the tagged release, protected `main`, private vulnerability reporting
and the `live-verify` environment. It does not award a production-readiness
rating, and repository visibility upgrades no other claim. The v0.2.0
release record adds the v0.2.0 tag, archives and crates to what is published;
it upgrades no other claim either.

## What you can evaluate

| Area | Implemented surface | Evidence and scope |
|---|---|---|
| Durable agent runs | Definitions, budgets, permissions, events, inspection, resume and replay | [Boundary acceptance tests](../crates/hh-embed/tests/conformance.rs); [recorded ledger replay](build/reports/live/2026-10-23-capstone-ledger-replay.json) |
| Model connections | Local OpenAI-compatible APIs, OpenAI, and Anthropic transports | [Local run](build/reports/live/2026-10-23-capstone-run-local.json), [OpenAI run](build/reports/live/2026-10-23-capstone-run-openai.json), [Anthropic call](build/reports/live/2026-10-21-anthropic-call.json); see replay qualification below |
| Contained tools | Separate helper process and mediated tool effects | [Sandboxed execution record](build/reports/live/2026-10-23-capstone-sandboxed-exec.json), on the recorded macOS backend |
| Client interfaces | CLI, Rust embedding, TypeScript HTTP client, web and ACP | [SDK record](build/reports/live/2026-10-23-embed-sdk-live.json), [web record](build/reports/live/2026-10-23-capstone-web.json), [ACP record](build/reports/live/2026-10-23-surface-acp.json) |
| MCP | Compiled artifact server and a separate Lab MCP surface | [Artifact-server record](build/reports/live/2026-10-23-capstone-mcp.json), [Lab MCP record](build/reports/live/2026-10-23-surface-mcp-lab.json); execution scope below |
| Lab | Experiment plans, evaluation, derived results, comparison and bundles | [Experiment exemplars](../crates/hh-lab/src/exemplars.rs), [bundle reproduction record](build/reports/live/2026-10-23-capstone-bundle-repro.json) |
| Plugins and work sources | Packaged component variants and a GitHub Issues adapter | [Plugin manifests](../plugins/), [sandbox-repository webhook record](build/reports/live/2026-10-23-capstone-fleet-webhook.json) |
| Independent replay implementations | Python and TypeScript implementations of the committed replay corpus | [Python guide](../foreign/e2-python/README.md), [TypeScript guide](../foreign/e3-typescript/README.md); these are conformance implementations, not complete alternate kernels |

Each live record describes a particular environment, revision, and set of
assertions. It is evidence for that scope, not an assurance for every provider,
model, operating system, or deployment. The project has not earned
`staging-verified`; the documented live checks use local, sandbox, or
credential-controlled environments.

## Replay and client compatibility

An early capstone recorded an Anthropic-run replay failure caused by event-ID
allocation during tool-effect dispatch. **The shared replay defect was repaired
in L4.6b**: the [boundary regression test](../crates/hh-embed/tests/l4_6b.rs) and
[later recorded replay](build/reports/live/2026-10-23-l4-6b-replay.json) cover an
effect-dispatching run with a scripted model. That later check made no provider
calls. The [original Anthropic failure record](build/reports/live/2026-10-23-capstone-run-anthropic.json)
remains a failure record; the repair is not a fresh end-to-end Anthropic pass.
Real replay divergences still return `invalid{replay_diverged}`.

`hh-mcp-serve` serves a compiled tool catalog and has no kernel connection.
Ordinary catalog tool calls return the typed refusal `stage_pending`; its
recorded capstone pass verifies negotiation, tool listing, and that refusal.
It does not demonstrate executing arbitrary tools through this binary.
`hh lab serve` is a separate MCP surface for Lab operations, with its own
[execution record](build/reports/live/2026-10-23-surface-mcp-lab.json).

The MCP server's protocol-era pin is `2026-07-28`. The recorded MCP and Lab MCP
checks used the in-repository client because the official SDK used in that
verification refused this pin. Check your client's supported protocol version
before relying on that integration. The ACP evidence used the official SDK
identified in its record.

A model call can complete while the task fails. In particular, the
[local-model quickstart record](build/reports/live/2026-10-23-quickstart-live.json)
passed its transport/lifecycle assertions but the run stopped with
`format_failure`. Inspect the run's terminal outcome and stop reason, rather
than treating receipt of a response or a successful inspection command as task
success.

For reduced Rust builds, also read the
[feature-tier qualification](reference.md#rust-libraries-and-feature-tiers):
disabling facade defaults alone does not remove all transitive tiers.

## How to read the evidence

Per-surface gate states — what is available with scoped evidence, not
yet available, restricted, or unsupported, and why — live in
[Evidence and readiness](evidence.md); those states sit on top of the
evidence classes below.

| Label | Meaning in this repository |
|---|---|
| `fixture-verified` | Exercised against controlled fixtures |
| `live-executed` | A real-environment leg with a cited `hh-live-evidence/1` record |
| `foreign-run-verified` | An independent implementation replayed the committed corpus; a separate kind of conformance evidence |
| `skipped(...)` / `environment-pending` | The leg did not execute or its environment was unavailable |

The [capability account](build/OPERATIONAL_READINESS.md) and
[build index](build/BUILD_INDEX.md) preserve the detailed construction history.
They contain earlier conclusions alongside later amendments. Read the dated
updates and subsequent ticket evidence, including the
[L4.6b replay repair](build/runs/L4.6b.md), when interpreting an old finding.
The [documentation map](README.md) distinguishes current guides from protected
historical records.

For bugs and contributions, see [Contributing](../CONTRIBUTING.md).
For private vulnerability reports, use the [security policy](../SECURITY.md).

## History

Dated updates, oldest first, kept exactly as written. Each was true on its
date; the Current state table above supersedes them.

<!-- history:begin -->
### 2026-10-27 — availability check (superseded 2026-10-28)

As checked on **2026-10-27**, the GitHub repository is public and the
[v0.1.0 release](https://github.com/SteveVitali/HarnessHarness/releases/tag/v0.1.0)
provides archives for macOS (Apple silicon and Intel) and Linux (x86_64 and
AArch64). Each archive contains `hh`, `hh-kernel`, and `hh-helper`; the release
also provides `SHA256SUMS`.

Crates.io publication is incomplete at that check: `hharness-cli` and
`hharness-helper` have version `0.1.0`, while `hharness-kernel` and the
`hharness` facade are unavailable. Use a source build or a release archive
for the CLI/kernel pair. See [installation](getting-started.md) for the
supported routes. The workspace package version alone does not establish
registry availability.

Repository visibility and downloadable binaries are separate from the
project's formal launch acceptance. The recorded
[launch checklist](build/readouts/HUMAN-H7.md) still has pending work, and the
build ledger has not recorded launch closeout. This page does not award the
project's `public` operational evidence class or a production-readiness rating.

### 2026-10-28 — R4.18 launch closeout

*Update 2026-10-28 (R4.18):* crates.io publication is complete — all 49
publishable crates are at `0.1.0` (each verified via the crates.io API),
the launch checklist is COMPLETE, and the build ledger records launch
closeout (`projectStatus: DONE`). The `public` evidence class is now
earned for the published crate set, the tagged release, protected
`main`, private vulnerability reporting, and the `live-verify`
environment — per the
[launch record](build/reports/2026-10-28-launch-record.md). A
production-readiness rating is still not awarded; the qualifications
below stand.

### 2026-11-05 — Round-5 evidence program (GATE-G17)

*Update 2026-11-05:* the round-5 evidence-and-adoption build completed
its fresh acceptance — [GATE-G17](build/readouts/GATE-G17.md) PASSED
(2026-11-05T00:13:07Z), taking the record as-landed: engineering
`executed` (composed 8/8 stages; activation and the bounded ops-live
matrix executed), research `inconclusive` (the admitted
[study report](build/reports/2026-11-06-r5.49-study-report.json)
records `unmet{efficacy_unavailable;s4_partial}` with S1/S4 unmet
and S3 met (parity verified 30/30) verbatim), and portability/public/adoption `withheld` —
`build_status: not_done`. The useful-task execution was attempted and
honestly recorded `failed`; the participant, publication and
value-observation stages stayed withheld or unselected by operator
decision. The full fold lives in the
[round-5 closure report](build/reports/round5/CAPSTONE_CLOSURE.md);
the per-surface reader account is [evidence and readiness](evidence.md).
Three deferrals (DF-R5.1-1, DF-H9-1, DF-CAP5.1-1) remain open and the
chain's PRs merge under `mergePolicy: OPERATOR` only.

### 2026-11-07 — Round-5 phase-1 corrections (R6.3)

*Update 2026-11-07 (R6.3, phase-1 corrections):* the post-R5.59 record
state is corrected append-only — the efficacy contrast's zero is
structural (the oracle participant makes it 0 by construction, not an
efficacy result), the parity tranche's `verified` is its own
exact-agreement rule over `tb` and a reference runner (the landed
`parity_admission` refuses the design), and the S4 300/300 is a
four-epoch composite outside the frozen reattempt bound (dated
[deviation record](build/reports/2026-11-07-s4-protocol-deviations.md)).
The records-in [cross-check](build/reports/2026-11-07-p1-surface-xcheck.json)
agrees with the `tb` verdicts on 14 of 16 first-attempt tasks.
`bash scripts/deferrals-open.sh` reports zero open DF rows. The dated
[phase-1 execution-surface replay record](results/phase1-execution-surface-replay.md)
carries the account as an internal record — not outside-verified.

### 2026-11-19 — Round-6 experiments first pass (GATE-G32, GATE-G31)

*Update 2026-11-19 (GATE-G32):* the round-6 experiments first pass —
the frozen experiments supplement's ≤ $100 pass — closed and was
accepted as recorded:
[GATE-G32](build/readouts/GATE-G32.md) PASSED
(2026-11-19T07:00Z) with engineering 410/456 requirements closed and
satisfied (0 MISSING; 46 PARTIAL — 34 routed to named later-pass
scope, 5 discharged, 4 scope-ended at GATE-G30's recorded
`re-scope{end-first-pass-early}`, 1 unexecuted REQ-XC-325 waived by
the operator, 2 aliases). Recorded spend is **$31.887214 ≤ $100** —
$4.52 model billed (provider console and API agree) plus $27,367,214 µ$
compute *estimated* (GCP billing `unavailable{no_billing_export}`),
under the Σ-authorized ≤ $90 envelope.

The first-pass phases published under
[GATE-G31](build/readouts/GATE-G31.md) (`PASSED — publish`,
presented scope): every phase-3/4 outcome is a typed `withheld{…}`
verbatim — `window_deadline`, `budget`, `admission:AG3`,
`protected_pair_truncated{k<5,R<5}` — so no comparative, parity, or
efficacy claim exists; the [evidence cards](evidence.md) carry the
per-surface states at "internal record; not outside-verified". The
dataset `SteveVitali/harnessharness-archive` flipped to public at
pinned revision `a11591e9…` under [HUMAN-H17](build/readouts/HUMAN-H17.md)
after both committed scans — sanitized derivatives only, transcripts
links-only. REQ-XC-325's R-replay runner check stays
`unexecuted{no_executor}` under the operator's recorded waiver — a
waiver, not an execution.

Every round-6 deferral row carries a dated DONE disposition
(including DF-R6.50-1 discharged by the HUMAN-H17 flip records and
DF-CAP6.1-1…5 discharged at CAP6.2). Owed scope that GATE-G32 routed
verbatim — the `withheld{…}` arms, `protected_pair_truncated` claims,
and BL-50's round-5 publication/value-observation decision — stays
owed under the recorded owner and trigger in
[LATER_PASS_ROUTING](build/reports/round6/LATER_PASS_ROUTING.md);
nothing here promotes a withheld outcome. The stacked PR chain merges
under `mergePolicy: OPERATOR` only; the recorded #414–#418 stack-CI
red span awaits its operator-ruled "Fix with allowlist" repair
(GATE-G32 item I-3) before Phase-B merges.

### 2026-11-26 — Round-7 phase-4 second pass (GATE-G37)

*Update 2026-11-26 (GATE-G37):* the round-7 phase-4 second pass —
the §8.x exploration/confirmation machinery of the frozen
experiments supplement — closed and was accepted as recorded:
[GATE-G37](build/readouts/GATE-G37.md) PASSED `accept`
(operator verbatim "Accept and continue", verbatim_sha256
`ea9ac3e0…`), taking CAP7.1's terminal determination `complete` —
16 satisfied + 2 spec-sanctioned typed terminals (REQ-XD-205
`withheld{inert_at_admissible_window}`, REQ-XD-214
`not_admitted{m_eq_1}`), 0 unsatisfied/pending/absent over the 18
routed §8.x ids. Phase cumulative spend **$68.828421** under
[HUMAN-H21](build/readouts/HUMAN-H21.md)'s signed entries (model
`within` on both windows — WAL-authoritative $21.08 and $16.90 vs
provider reads; compute `unavailable` — recorded estimates stand).

The held-out confirmation outcome stands verbatim in the committed
[P4-C confirmation packet](build/reports/2026-11-26-fp-p4c-confirmation.json)
(`hh-p4-c-confirmation/1`): `inconclusive{unresolved_cell}` —
367/370 slots resolved (3 unresolved, never imputed), the selected
member V1's primary estimate `refused{UnresolvedCell}` (the pairing
refuses rather than pairs absence), Holm α = .05 not rejected.
The §8.8 two-statement claims live packet-side: "Not confirmed on
37 held-out tasks: no selected member was confirmed different from
the baseline at Holm α = .05 (family P4-C1). V1 —
inconclusive{unresolved_cell}". **The packet is not on the results
site** — adding it as a phase-4 input trips the publication pin
(a `hh-site-publication/1` mint is a publication act outside this
chain's authorization, R7.6 verbatim); its site surface is a typed
absence — see [results](results/README.md).

Owed work stays verbatim: 8 open deferral rows (fold-semantics ADR,
V3/V4/V5 activation evidence `unmeasured`, attempt-3 settlement
residuals, harvest run-root derivation, resume-unsafe artifacts,
per-container memory bound, cost-snapshot undercount class, podman
name collision); the [O-3 scope-out record](build/reports/round7/O3-scope-out.md)
dispositions 16 non-§8.x routed ids permanently later/not-v1 under
the GATE-G34 signature; BL-50 closed. The P4-C ≥24 h provider
confirming read stays `pending{clock}` — a confirming check, not a
routed-id dependency. Nothing here promotes an inconclusive or
withheld outcome; the stacked PR chain merges under
`mergePolicy: OPERATOR` only.
<!-- history:end -->
