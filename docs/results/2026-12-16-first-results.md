# First results from HarnessHarness

*Dateline: 2026-12-16, the date of the launch signature. This page is historical from that date: corrections are dated addenda at the end.*

This write-up is for readers who want the whole story of our first
experiments in one place: what we set out to measure, how we measured
it, what we found, and what the results cannot tell you. Every result
sentence on this page is generated from a committed record, and the
[results site](https://stevevitali.github.io/HarnessHarness/) shows the
same numbers with their charts and receipts. These are internal records
that no one outside the project has verified.

## Summary

We ran three small experiments with one open model held fixed. The three
findings below are the ones the results site leads with; their titles,
sentences and caption are generated, not written for this page.

<!-- findings:begin -->
**Three harnesses on one model: the test separated none, which does not show that they perform alike**
- On 10 held-out tasks with 5 attempts each, success rates were 58% for mini-swe-agent, 62% for Pi and 60% for Claude Code; the pre-registered Holm test separated neither Pi nor Claude Code from mini-swe-agent (adjusted p = 1 for both); this does not show that they perform alike.  <!-- p2-fp · cmp.headline.none_separated@1 -->

**An exploration estimate that did not hold up on held-out tasks**
- Held-out confirmation on 37 tasks, 5 attempts per arm (370 trials, pre-registered): not confirmed; interval includes 0 — success was 47% for the baseline and 46% for V1, a difference of −1 point (95% credible interval −7 to +6 points), Holm-adjusted p = 1 (family P4-C1).  <!-- p4c-confirm-completion · p4c.not_confirmed@1 -->

**Low effort: less recorded model spend per trial**
- Recorded model spend per trial was 40% lower for V1 than for the baseline ($0.034 vs $0.057, approximate per-slot snapshots; descriptive — per-level cost/$/solve/tokens/calls carry no confirmatory claim; no admitted method (Q-X44; REQ-XD-224)); it does not show that accuracy was unchanged.  <!-- p4c-confirm-completion · p4c.cost@1 -->

In the second and third findings, the baseline is the HH-native HIR configuration modelled on mini-swe-agent 2.4.6 at reasoning effort high, with verdict-level parity with the original untested, and V1 is the same configuration at reasoning effort low.
<!-- findings:end -->

None of these findings ranks a harness or confirms an effect. The first
is a test that separated nothing; the second is an exploration estimate
that the held-out confirmation did not confirm; the third is a
descriptive cost observation with no claim about accuracy.

## What we set out to do

HarnessHarness treats the agent harness, the software around a model that
decides what the model sees and which tools it may use, as the variable
under study. It holds the model and the tasks fixed, changes one part of
the harness, and records every run in a hash-chained
[ledger](../glossary.md#g-ledger). The first experiments asked whether
that instrument works end to end on real coding tasks, and what it shows
when it does.

Recording everything is the point of the instrument, not a side effect.
Each model call passes through a recording proxy, each run's events land
in its ledger, and each result traces back through a packet that names
its input files by hash. A reader who doubts a number can follow that chain down to the
attempt that produced it, without asking us; the last section of this
page shows how.

The operator's starting question was a comparison with the
[Hugging Face harness leaderboard](https://huggingface.co/spaces/joelniklaus/harness-leaderboard),
which evaluates the same three harnesses on the same open model. We
chose to keep that board as external context rather than as a target.
Our runs differ from the board's in serving route, network access,
attempts per task and harness versions, so our numbers are a separate
measurement, not a re-run of that board. The section on the board below
says what the comparison can and cannot support.

The experiments were also a first pass. The design says so in advance:
the confirmatory tests were planned with near-zero power to detect
modest effects, as a
[pipeline demonstration](../glossary.md#g-pipeline-demonstration). They
show the method running on real tasks at a small scale. They do not
settle which harness or configuration is stronger.

## Method

**Tasks.** Phase 2 and phase 4 use tasks from Terminal-Bench 2.1;
phase 1, a probe of the execution surface, used an earlier edition,
Terminal-Bench core 0.1.1. Phase 2 and the phase-4 first pass ran on ten
held-out tasks. Phase 4's exploration used
eleven development tasks, and its held-out confirmation used thirty-seven
tasks that the exploration never saw. Every task count, task list and
draw is fixed in the experiment's pre-registration.

**Model.** One open model, glm-5.3-flash, served through Ollama Cloud at
reasoning effort high unless a variant changed it. The model's identity
is the name the provider's catalogue reports; we did not fingerprint the
served weights. Every model call passed through the HarnessHarness model
proxy, which recorded it.

**Harnesses.** Phase 2 compared mini-swe-agent 2.4.6, Pi 0.52.3 and
Claude Code 2.1.50, each run unmodified as a
[hosted participant](../glossary.md#g-hosted-participant) inside an
isolated [cell](../glossary.md#g-cell) that could reach only package
registries. Phase 3 and phase 4 used an HH-native configuration written in
the project's harness format, [HIR/1](../glossary.md#g-hir-1), and
modelled on mini-swe-agent 2.4.6.

**Attempts.** In phase 2 and phase 4, each task ran five times per arm,
so a rate is a share of attempts, and each task contributes the same
number of attempts to it. Phase 1 and phase 3 used other designs,
described on their site pages.

**Analysis.** Rates carry a
[finite-manifest interval](../glossary.md#g-fm-interval), which treats
the tasks as the population of interest rather than a sample of all
coding work. Comparisons between arms use the pre-registered
[Holm](../glossary.md#g-holm) correction across their
[family](../glossary.md#g-family). The phase-4 confirmation compares the
selected candidate with a fresh run of the baseline, task by task, with
a [credible interval](../glossary.md#g-credible-interval).

**Gates.** Each experiment passed the same eight stages:
pre-registration, a cost [quote](../glossary.md#g-quote), an operator
gate, a bounded execution [window](../glossary.md#g-window), a seal on
outcomes, a deterministic [fold](../glossary.md#g-fold) into a results
[packet](../glossary.md#g-packet), a review of flagged trials and a
[publication record](../glossary.md#g-publication-record). A person
authorized every spend and every publication.
[How experiments work](../how-experiments-work.md) walks through each
stage with a committed example.

## Findings

Each finding below is a block of generated sentences. The block is copied
from the results site's export and checked against it, so its wording is
the site's own and is never rewritten for this page. Three conventions
recur in it. A rate is the share of attempts that succeeded, shown with
a finite-manifest interval; for phase 2 no confidence level is recorded
for that interval. An arm is "separated" only when the pre-registered
test, after the Holm correction, found a difference; a test that
separates nothing says nothing about whether the arms perform alike. A
value that the records could not produce appears as a typed absence,
such as [`unavailable{…}`](../glossary.md#g-unavailable), with its reason
in the braces, rather than as a guess or a zero. The
[glossary](../glossary.md) defines every token.

### Phase 2: three harnesses on one model

Phase 2 ran the three external harnesses on the same ten held-out tasks.
The pre-registered test separated none of them, and the sentences below
say so before any rate is read as an order:

<!-- result:p2-fp:begin -->
- On 10 held-out tasks with 5 attempts each, success rates were 58% for mini-swe-agent, 62% for Pi and 60% for Claude Code; the pre-registered Holm test separated neither Pi nor Claude Code from mini-swe-agent (adjusted p = 1 for both); this does not show that they perform alike.  <!-- p2-fp · cmp.headline.none_separated@1 -->
- Intervals: mini-swe-agent 47–65% (finite-manifest interval), Pi 50–67% (finite-manifest interval) and Claude Code 49–65% (finite-manifest interval); differences against mini-swe-agent were +4 points for Pi and +2 points for Claude Code (no interval is recorded for these differences).  <!-- p2-fp · cmp.detail.intervals@1 -->
- Model spend per attempt was $0.052 for mini-swe-agent ($0.090 per solved task), model spend only; Pi and Claude Code were not metered (w4x_unmetered).  <!-- p2-fp · cmp.detail.cost@1 -->
- 69 automated integrity flags were raised and 69 were cleared in operator review (69 of 69 cleared — operator mass ruling (docs/build/readouts/HUMAN-H20.md verbatim)); 0 were confirmed as integrity violations (the confirmed count is a minimum).  <!-- p2-fp · cmp.detail.integrity@1 -->
<!-- result:p2-fp:end -->

With this many tasks and attempts, the test could not tell modest
differences apart, as the design expected. Model spend was
recorded for mini-swe-agent only: the streaming responses of Pi and
Claude Code carried no usage data, so their cost is not metered and is
never shown as zero. The integrity scan flagged trials for a person to
review; none was confirmed as an integrity violation, and a scan can miss
things, so that count is a minimum. The site's
[per-task grid](https://stevevitali.github.io/HarnessHarness/phase-2/fp/tasks/)
shows each task's attempts for each arm.

### Phase 4: exploration, then a held-out confirmation

Phase 4 asks whether changing one setting of the HH-native configuration
changes its success rate. Its first pass ran one variant on the ten
held-out tasks; the comparison it planned was not possible, because the
baseline produced no graded results:

<!-- result:p4-fp:begin -->
- On 10 held-out tasks with 5 attempts each, v5 (hh/v5@corrected-seal) had a success rate of 40% (finite-manifest interval 34–52%); its planned comparison with hh_native is unavailable (unavailable{h_side_verdicts_absent}).  <!-- p4-fp · single.headline@1 -->
<!-- result:p4-fp:end -->

The second pass separated exploration from confirmation. Exploration
tried single-setting changes on eleven development tasks and selected
the one with the highest estimate, lowering reasoning effort from high
to low. That estimate was selected from the same data, so it is
optimistic by construction. A pre-registered confirmation then ran the
selected setting, V1, against a fresh run of the baseline on
thirty-seven held-out tasks:

<!-- result:p4c-confirm-completion:begin -->
- Held-out confirmation on 37 tasks, 5 attempts per arm (370 trials, pre-registered): not confirmed; interval includes 0 — success was 47% for the baseline and 46% for V1, a difference of −1 point (95% credible interval −7 to +6 points), Holm-adjusted p = 1 (family P4-C1).  <!-- p4c-confirm-completion · p4c.not_confirmed@1 -->
- The exploration estimate that selected V1 was +4.5 points; it was selected from the same data; estimate is exploratory, and such estimates are expected to be optimistic.  <!-- p4c-confirm-completion · p4c.exploration@1 -->
- Recorded model spend per trial was 40% lower for V1 than for the baseline ($0.034 vs $0.057, approximate per-slot snapshots; descriptive — per-level cost/$/solve/tokens/calls carry no confirmatory claim; no admitted method (Q-X44; REQ-XD-224)); it does not show that accuracy was unchanged.  <!-- p4c-confirm-completion · p4c.cost@1 -->
- This is an amended completion, labelled post-hoc: 3 of 370 trials that could not be graded in the original run (inconclusive{unresolved_cell}, recorded 2026-11-26) were re-executed under GATE-G39 (publication record dated 2026-11-28); the original record is unchanged and had already bounded the difference to −1.1 to +0.5 points.  <!-- p4c-confirm-completion · p4c.amended@1 · record-bound -->
<!-- result:p4c-confirm-completion:end -->

In these sentences the baseline is the HH-native HIR configuration
modelled on mini-swe-agent 2.4.6 at reasoning effort high, with
verdict-level parity with the original untested, and V1 is the same
configuration at reasoning effort low.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/generated/shrinkage-dark.svg">
  <img src="../assets/generated/shrinkage-light.svg" alt="Chart from exploration to held-out confirmation for candidate V1: the exploratory estimate sits above zero with no interval, while the held-out estimate against the baseline sits near zero with an interval that crosses zero, and the all-planned bound also spans zero.">
</picture>

The figure shows candidate V1 twice: first its exploratory estimate,
then its held-out estimate against the baseline with an interval that
includes zero. The exploratory estimate did not hold up on held-out
tasks, as the design warned. The design expected an estimate chosen
from the same data to be optimistic; we report the drop as that, not as
a measured property of the setting.
The [phase-4 page](https://stevevitali.github.io/HarnessHarness/phase-4/#fig-sh-p4c)
draws the same figure with its data table.

The confirmation is an amended completion, labelled
[post-hoc](../glossary.md#g-post-hoc-completion). A few trials could not
be graded in the original run, so that run's outcome was
[inconclusive](../glossary.md#g-inconclusive). The operator authorized a
separate completion window that re-ran only those trials. The original
record stays unchanged beside the completion, and the last sentence above
gives the bound it had already recorded.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/generated/spend-p4c-dark.svg">
  <img src="../assets/generated/spend-p4c-light.svg" alt="Chart of recorded model spend per attempt for the baseline and V1 on a log scale: V1's mark sits to the left of the baseline's, showing lower recorded spend per attempt.">
</picture>

V1 used less recorded model spend per attempt than the baseline, as the
chart shows. That observation is descriptive. No cost claim was
pre-registered, the per-attempt figures are approximate snapshots, and
the confirmation does not show that accuracy was unchanged. The
[phase-4 page](https://stevevitali.github.io/HarnessHarness/phase-4/#fig-ca-p4c)
shows the spend panel beside the success panel.

### Phase 3: the HIR port of mini-swe-agent

Phase 3 asked whether the HH-native configuration behaves like the
mini-swe-agent it was modelled on. Its first gate checks the requests the
two make on recorded sequences; its second was meant to compare their
verdicts on real tasks:

<!-- result:p3-l1:begin -->
- L1 precondition gate passed — not parity evidence: the request-level conformance check returned pass on all 8 recorded sequences from a 7-task development corpus.  <!-- p3-l1 · l1.pass@1 -->
<!-- result:p3-l1:end -->

<!-- result:p3-l2:begin -->
- L2 unavailable: the native side's grading failed on all 50 trials (0 of 50 scored; unavailable{h_side_verdicts_absent}), so no parity measurement exists.  <!-- p3-l2 · l2.unavailable_none_scored@1 -->
<!-- result:p3-l2:end -->

The request-level gate is a precondition, not evidence of parity.
Verdict-level parity is untested: the native side's grading step failed,
so no parity measurement exists. This is also why phase 4 calls its
baseline an HH-native configuration modelled on mini-swe-agent, never
mini-swe-agent itself.

### Phase 1, briefly

Phase 1 replayed the Terminal-Bench execution surface with an oracle
participant that runs each task's reference solution. It shows that the
runner executes tasks and records their outcomes. It says nothing about
agent quality. The
[phase-1 record](phase1-execution-surface-replay.md) gives its bounds.

## Our numbers and the Hugging Face board

On the ten phase-2 tasks, the Hugging Face board's success rates are
higher than ours. The figure below draws both on one scale: our arms
first, then the board's rows in outline, each marked as external.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/generated/rates-p2-external-dark.svg">
  <img src="../assets/generated/rates-p2-external-light.svg" alt="Chart of success rate on phase 2's ten held-out tasks: the three HarnessHarness arms with their finite-manifest intervals, then three external reference rows from the Hugging Face board in outline, with hollow markers; the external rows sit further right than the HarnessHarness rows on the same scale.">
</picture>

The board's rows are an external reference from a different serving
setup, with three attempts per task and the board's own harness
versions; they are not a HarnessHarness measurement. They come from
the committed
[external-reference record](../build/reports/2026-12-05-hf-external-reference.json),
which pins one release of the board with its date and content hashes.
The [external reference page](https://stevevitali.github.io/HarnessHarness/external/#fig-ext-p2-10)
draws the same figure with its data table and the release it pins. Nothing
in the figure joins one of our marks to one of the board's, and no test
compares them.

The setups differ in ways the records list. The board serves the model
through the Hugging Face router rather than Ollama Cloud. Its agents have
the open internet, where ours could reach only package registries. It
scores three attempts per task rather than five, and two of its three
harness versions are newer than ours.

The [gap-analysis record](../build/reports/2026-12-02-gap-analysis.json)
measures the difference and lists candidate causes in its own order.
The order is descriptive, not causal: the restricted network of our
agents comes first, then a harness process that ran out of memory and
was scored as a failure, then small-sample uncertainty, then reaching the
agent time limit more often, and then the HH-native port, the serving
route and the version differences. The record rules out verifier
timeouts and the number of attempts per task. It also names a network
diagnostic that would test the first cause. That diagnostic has not
been run, so none of these causes is established.

## Spend

The experiments' recorded spend is on the site's
[spend page](https://stevevitali.github.io/HarnessHarness/spend/),
generated from the committed
[spend summary](../build/reports/spend/2026-11-30-spend-summary.json). It
lists spend by round, and each row names its basis, for example billed
model spend or a rate-card estimate for compute. We
quote no spend figure on this page, because a total without its basis
would mislead. Pi and Claude Code were not metered, so part of the model
spend is unknown, and the page says so rather than counting it as zero.

## Limitations

The results have limits that matter more than any single number.

- **No ranking.** Nothing here ranks the harnesses or names a strongest
  configuration. The phase-2 test separated none of the arms, which is
  not evidence that they perform alike.
- **Small first pass.** Ten held-out tasks with five attempts each give
  near-zero power for modest effects. A test that separates nothing is
  the expected outcome at this scale.
- **These tasks only.** The rates describe these tasks under our setup.
  They are not a Terminal-Bench score and cannot be compared with a
  leaderboard.
- **No confirmed effect.** The phase-4 confirmation did not confirm the
  selected setting, and its exploration estimate did not hold up on
  held-out tasks, as the design warned. The confirmation's completion is
  labelled post-hoc.
- **Cost is descriptive.** Lower recorded spend for V1 is an
  observation, not a pre-registered claim, and it does not show that
  accuracy was unchanged.
- **Parity untested.** The HH-native configuration passed a request-level
  gate only. Verdict-level parity with mini-swe-agent is untested.
- **Unmetered harnesses.** Pi and Claude Code cost is not metered and is
  never zero.
- **The board is context.** The Hugging Face figures come from a
  different serving setup. They are not a re-run, and our absolute
  numbers do not show what the model or the harnesses achieve under the
  board's setup.
- **Model identity.** We report the provider's catalogue name for the
  model; we did not fingerprint what was served.
- **Internal records.** Every result is an internal record; not
  outside-verified. None is a live service result.

Phase 2 ran Claude Code unmodified as published by Anthropic, against a
non-Claude model through our model proxy, which is a use Anthropic does
not support; the
[FAQ](../faq.md#you-ran-claude-code-on-a-non-claude-model--is-that-allowed-or-endorsed)
quotes Anthropic's statement and its source. HarnessHarness is not
affiliated with or endorsed by Anthropic, Ollama, Hugging Face, the
authors of Pi or mini-swe-agent, the Terminal-Bench maintainers or the
author of the Hugging Face harness leaderboard; their names appear in
plain text only, to identify what was measured.

## What comes next

We make no promises here. The acceptance items that this first pass left
to a later, full-target pass are listed in the committed
[later-pass routing register](../build/reports/round6/LATER_PASS_ROUTING.md),
each with its trigger and owner; a routed item is routed, never
satisfied. The network diagnostic that the gap analysis names is not
run either. Any new run needs its own pre-registration and an
operator's decision to spend.

## How to check us

You can check every result on this page without running a model.
[Reproducing the results](../reproduce-results.md) shows how to verify a
packet's hash, rebuild the site and compare it with the deployed copy,
recompute a headline rate from the outcome records, and fetch the
archived dataset at its pinned revision. The
[results index](README.md) lists every record and the publication record
that put it on the site.

## Addenda

After the dateline is set, corrections appear here as dated
addenda; the text above stays as written.

<a id="addendum-2026-12-23-network-diagnostic"></a>

### 2026-12-23: the network diagnostic has been run

The pre-registered network-access diagnostic (GAP-DX1) has been run since
the dateline, and its result is inconclusive:
[`inconclusive{unresolved_cell}`](../glossary.md#g-inconclusive). In the
arm with the restricted network, none of the trials of one task could be
graded, so the pre-registered rule refuses to compute the comparison
between the two arms. The diagnostic therefore establishes no cause. The
restricted network of our agents stays a candidate cause, and none of the
candidate causes is established.

This corrects two passages above, which were true at the dateline: the
last paragraph of
[Our numbers and the Hugging Face board](#our-numbers-and-the-hugging-face-board),
which says that the diagnostic has not been run, and
[What comes next](#what-comes-next), which says that it is not run
either. The
[external reference page](https://stevevitali.github.io/HarnessHarness/external/)
shows the result from its frozen
[results record](../build/reports/2026-12-22-gap-dx1-g49-results-disclosed.json),
which the [publication record](publication/external-2026-12-22.json) of
2026-12-22 pins.
