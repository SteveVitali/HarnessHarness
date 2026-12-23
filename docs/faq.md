# Frequently asked questions

This page answers the questions people ask most often when they first see
HarnessHarness and its results. Each answer is short and links the
committed record or page that supports it, so you can check it yourself.
For the vocabulary, see the [glossary](glossary.md); for the method, see
[how experiments work](how-experiments-work.md).

## Is this a leaderboard?

No. HarnessHarness is a measuring instrument for agent harnesses: it holds
the model and the tasks fixed, changes one part of the harness, and records
every run in a hash-chained ledger. Each experiment states its question,
its arms, its tasks and its analysis plan before any outcome exists, and
reports what that plan allows. It does not rank harnesses, and a result
that a pre-registered test could not separate is reported as exactly that,
never as an order.

The first experiments were a small first pass with near-zero power to
detect modest effects
([what this method does not give you](how-experiments-work.md#what-this-method-does-not-give-you)):
the phase 2 comparison of three harnesses shows that the pipeline works end
to end at a small scale, not which harness is stronger. The
[results index](results/README.md) lists every published record.

## How does this relate to the Hugging Face harness leaderboard?

Phase 2 ran three harnesses that the
[HF harness leaderboard](https://huggingface.co/spaces/joelniklaus/harness-leaderboard)
also evaluates — mini-swe-agent, Pi and Claude Code — with the same open
model, on ten of the same Terminal-Bench 2.1 tasks. The board is external
context for those runs, not a target we tried to reproduce.

The setups differ in ways the records list: the board serves the model
through the HF router rather than Ollama Cloud, its agents have the open
internet, it scores three attempts per task rather than five, and two of
its three harness versions are newer. The site's
[external reference page](https://stevevitali.github.io/HarnessHarness/external/)
shows the board's figures beside ours, each labelled as an external
reference from a different serving setup, from the committed
[external-reference record](build/reports/2026-12-05-hf-external-reference.json).
Our numbers are a separate measurement, not a re-run of that board.

## Why are your numbers lower than the HF board's?

On the matched tasks our success rates are lower than the board's. The
[gap-analysis record](build/reports/2026-12-02-gap-analysis.json) measures
that difference and lists candidate causes in its own order — descriptive;
not causal:

1. our agents could reach only package registries, where the board's had
   the open internet;
2. a harness process that ran out of memory, scored as a failure;
3. small-sample uncertainty;
4. reaching the agent time limit more often;
5. for the phase 4 tasks, an HH-native port of mini-swe-agent whose agent
   had no network;
6. the serving route;
7. the harness-version differences.

The record rules out verifier timeouts and the number of attempts per task.
None of them is established as a cause. The record names a network
diagnostic that would test the first, and as of 2026-12-23 that run has
been made: the pre-registered network-access diagnostic (GAP-DX1) was
inconclusive
([`inconclusive{unresolved_cell}`](glossary.md#g-inconclusive)). It
compares agents on a restricted network with agents on a wider one. In
the arm with the restricted network, none of the trials of one task could be
graded, so the pre-registered rule refuses to compute the comparison
between the two arms, and the diagnostic establishes no cause. The
[external reference page](https://stevevitali.github.io/HarnessHarness/external/)
shows each cause with its evidence class, and the diagnostic's result from
its frozen
[results record](build/reports/2026-12-22-gap-dx1-g49-results-disclosed.json);
the [gap analysis of 2026-12-22](build/reports/2026-12-22-gap-analysis.json),
which supersedes the 2026-12-02 record named above, carries the same
result.

## The live leaderboard shows different numbers. Why?

The external reference is pinned to one release of the board, recorded
with its date and commit in the
[external-reference record](build/reports/2026-12-05-hf-external-reference.json).
The board can re-run trials and correct its settings after that release,
and the record notes corrections it already contained, such as trials
re-run after agents were not stopped at their time limit. A later release
is not read automatically: the site shows the pinned release, labelled
with its version and date, until a new record pins a later one.

## Why Ollama Cloud and glm-5.3-flash?

The experiments hold one open model constant so that only the harness
changes between arms. The operator funded the runs with Ollama Cloud
credit, and glm-5.3-flash is a model the HF board also evaluates, which
makes the external context possible. Every model call went through the
HarnessHarness model proxy, which recorded it. The model's identity is the
name the provider's catalogue reports: it is not fingerprinted, so we make
no claim about the served weights, quantization or prompt template. The
choice is recorded in the
[experiments brief](program/experiments/experiments-brief.md) (decisions
A-3 and A-4), and the
[external reference page](https://stevevitali.github.io/HarnessHarness/external/)
lists how the board's serving route differs.

## What did the experiments cost, and what does trying it cost?

Trying HarnessHarness costs nothing beyond your own machine: the
[offline example](../README.md#try-an-offline-run) and the
[first-experiment tutorial](tutorial-first-experiment.md) run without a
model, an API key or a GPU.

The experiments' recorded spend is published on the site's
[spend page](https://stevevitali.github.io/HarnessHarness/spend/), generated
from the committed
[spend summary](build/reports/spend/2026-11-30-spend-summary.json). Model
spend comes from the provider's billing; compute is a rate-card estimate,
and the page says which is which. Pi and Claude Code were not metered, so
their model spend is unknown and never shown as zero. We do not quote
spend figures outside the site's generated pages.

## Why are there so many refusals and `withheld{…}` or `unavailable{…}` tokens?

They are typed absences. When a value cannot be shown honestly, the site
and the records name why instead of filling in a guess or a zero:
`withheld{…}` means the value exists but is not shown here,
`unavailable{…}` means the record could not produce it, and `refused{…}`
means a generator declined because a stated precondition did not hold. The
part in braces names the reason. A negative or inconclusive outcome is
reported the same way, as it came out.

The [glossary](glossary.md#g-withheld) defines every token, and
[how experiments work](how-experiments-work.md) shows where each kind
arises in the pipeline.

## Can I use my own model?

Yes, through a local server that implements the OpenAI-compatible Chat
Completions API. Set `HH_LOCAL_BASE_URL` and `HH_LOCAL_MODEL` and run the
[local-model block](../README.md#connect-a-local-model) after the source
build; [getting started](getting-started.md#connect-a-local-model) explains
the settings.

A model that does not produce the tool-call shape the fixture expects can
finish with `format_failure`. That is an honest outcome, not a crash: the
run ended and its ledger records why. The committed
[local-model example](build/reports/live/2026-10-23-quickstart-live.json)
made a real provider call and ended that way.

## Can I add a harness or a variant?

Some of the machinery exists: packaged variants in `plugins/` fill a
harness's slots, and hosted-participant adapters run the three admitted
external harnesses inside isolated cells. Adding a new external harness
needs its own admission record and adapter.

The route for contributing a packaged component is not open yet; the
[contributing guide](../CONTRIBUTING.md#two-routes-that-are-not-open-yet)
says what it waits for. If you want to propose one, open an issue first so
that the scope and the evidence it needs can be agreed before any code.

## Does it run on Windows?

Not as a release target. The prebuilt archives cover macOS and Linux only,
because the helper's containment backends are seatbelt on macOS and podman
on Linux; a Windows build would ship without that containment. The decision
is recorded in
[ADR-0380](adr/ADR-0380-l4.5-publish-set-rust-version-v0.1.0-targets-and-docsrs-readiness.md),
section (c). Running under WSL has not been tested.

For what is supported today and what has been checked, see
[status and limitations](status.md).

## You ran Claude Code on a non-Claude model — is that allowed or endorsed?

Phase 2 ran Claude Code 2.1.50 unmodified as published by Anthropic,
against a non-Claude model through the HarnessHarness model proxy — a use
Anthropic does not support. The harness's admission record quotes
Anthropic's [LLM gateway page](https://code.claude.com/docs/en/llm-gateway.md),
whose retrieval the [terms record](results/terms-record.json) dates:

<!-- quote:crates/hh-runner/tests/fixtures/r6_22/claude-code.json#/harness/legal/qx26/disclosure:begin -->
> "Anthropic doesn't support routing Claude Code to non-Claude models through any gateway"
<!-- quote:end -->

The results are kept as recorded. HarnessHarness is not affiliated with or
endorsed by Anthropic, Ollama, Hugging Face, the authors of Pi or
mini-swe-agent, the Terminal-Bench maintainers or the author of the HF
harness leaderboard; their names appear in plain text only, to identify
what was measured. HarnessHarness does not ship or host Claude Code: anyone
who runs it supplies and credentials it themselves. The site's
[about page](https://stevevitali.github.io/HarnessHarness/about/#claude-code)
carries the full disclosure.

## Was a credential leaked?

No. A string starting with `hf_` appears in some archived trial files. It
is a planted Terminal-Bench 2.1 fixture token: the upstream
`sanitize-git-repo` task's test file defines it on purpose, as a fake
Hugging Face token. It is not a credential of anyone
involved, so nothing was rotated or purged. The dated correction in the
[build ledger](build/LEDGER.md) records its source and how the archived
copies were matched against the upstream fixture, and the
[run record of that correction](build/runs/R8.2.md) shows the check.

## Why is the clone so large?

The repository keeps its whole build history in the tree. The run
records, reports and evidence packets under `docs/build/` are most of the
download; ticket contracts and decision records live in `docs/tickets/`
and `docs/adr/`. If you only want the code, a
code-only clone leaves `docs/build/` out and is much smaller; it still
builds the CLI and kernel and runs the offline example.
[Getting started](getting-started.md#choose-how-to-clone) gives the two
clone commands and their measured sizes.

## Why Rust, and why so much code and so many records?

The language was chosen by a recorded decision procedure that compared
ecosystems against weighted criteria and picked a compiled, memory-safe
systems language for the kernel
([ADR-0050](../research/decisions/ADR-0050.md)). The contracts stay
language-neutral: a generated TypeScript client speaks the same
`hh-embed/1` interface, and independent Python and TypeScript
implementations replay the committed conformance corpus
([status](status.md)).

The code and the records are large because the project was built through
many small, gated and recorded tickets, each with its contract, its tests
and its evidence. Coding agents carried out those tickets; the maintainer
set each one's scope and passed or held it at its gate. Keeping that record is deliberate, so that readers can
audit how each part was built; the
[documentation map](README.md) explains how each part is maintained. We
do not quote line counts here without a committed measurement.
