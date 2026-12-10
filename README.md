# HarnessHarness

**A Rust runtime and lab that treats the agent harness — the code around a
model — as an experimental variable, and keeps a checkable receipt for
every run.**

[![CI][badge-ci]][ci]
[![crates.io][badge-crates]][crates]
[![License: MIT OR Apache-2.0][badge-license]][license]
[![Results site][badge-site]][site]

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/hero-dark.svg">
    <img src="docs/assets/hero-light.svg" width="820" alt="Diagram: a harness definition with swappable slots runs in the HarnessHarness kernel, which writes every decision to a hash-chained ledger; the Lab compares two arms that differ in one slot and publishes the results with checkable receipts.">
  </picture>
</p>

Hold the model and the tasks fixed, change one part of the harness, and
record every model call and tool effect in a hash-chained ledger. Then
compare the configurations with an analysis plan that was fixed before the
data came in. HarnessHarness is a measuring instrument, not a leaderboard.

## Why HarnessHarness

- **The harness is part of the result.** An agent's score depends on the
  code around the model: prompts, context handling, tools, retries and
  limits. HarnessHarness describes a harness as a typed, versioned
  document ([HIR/1](docs/glossary.md#g-hir-1)) whose parts can be swapped
  one at a time.
- **Every run leaves a receipt.** The kernel records each decision, model
  call and tool effect in an append-only, hash-chained ledger before
  anything reads it, so a run can be inspected, exported, verified and
  replayed.
- **Results keep their caveats.** Experiments are pre-registered, corrected
  for multiple comparisons and published only from committed records.
  Negative and inconclusive outcomes are reported as they came out, and a
  missing number is shown as a named absence rather than filled in.

## What we've measured so far

Small first experiments on one open model, glm-5.3-flash served through
Ollama Cloud, using tasks from Terminal-Bench 2.1. They are internal
records, not outside-verified; each number below is generated from a
committed record and can be recomputed from it.

<!-- findings:begin -->
**Three harnesses on one model: the test separated none**
- On 10 held-out tasks with 5 attempts each, success rates were 58% for mini-swe-agent, 62% for Pi and 60% for Claude Code; the pre-registered Holm test separated neither Pi nor Claude Code from mini-swe-agent (adjusted p = 1 for both); this does not show that they perform alike.  <!-- p2-fp · cmp.headline.none_separated@1 -->

**An exploration estimate that did not hold up on held-out tasks**
- Held-out confirmation on 37 tasks, 5 attempts per arm (370 trials, pre-registered): not confirmed; interval includes 0 — success was 47% for the baseline and 46% for V1, a difference of −1 point (95% credible interval −7 to +6 points), Holm-adjusted p = 1 (family P4-C1).  <!-- p4c-confirm-completion · p4c.not_confirmed@1 -->

**Low effort: less recorded model spend per trial**
- Recorded model spend per trial was 40% lower for V1 than for the baseline ($0.034 vs $0.057, approximate per-slot snapshots; descriptive — per-level cost/$/solve/tokens/calls carry no confirmatory claim; no admitted method (Q-X44; REQ-XD-224)); it does not show that accuracy was unchanged.  <!-- p4c-confirm-completion · p4c.cost@1 -->

In the second and third findings, the baseline is the HH-native HIR configuration modelled on mini-swe-agent 2.4.6 at reasoning effort high, with verdict-level parity with the original untested, and V1 is the same configuration at reasoning effort low.
<!-- findings:end -->

**How this relates to the Hugging Face harness leaderboard.** Phase 2 ran
three harnesses that the [HF harness leaderboard][hf] also evaluates, with
the same open model, on ten of the same tasks. On those tasks our success
rates are lower than the board's. The two setups differ: the board serves
the model through the HF router rather than Ollama Cloud, gives its agents
the open internet where ours could reach only package registries, scores
three attempts per task rather than five, and runs newer versions of two of
the three harnesses. The [external reference page][external] shows the
board's figures as an external reference from a different serving setup,
and the [FAQ](docs/faq.md#why-are-your-numbers-lower-than-the-hf-boards)
lists the candidate causes the records name. Our numbers are a separate
measurement, not a re-run of that board.

**Claude Code.** Phase 2 ran Claude Code 2.1.50 unmodified as published by
Anthropic, against a non-Claude model through the HarnessHarness model
proxy — a use Anthropic does not support. The harness's admission record
quotes Anthropic's
[LLM gateway page](https://code.claude.com/docs/en/llm-gateway.md), whose
retrieval the [terms record](docs/results/terms-record.json) dates:

<!-- quote:crates/hh-runner/tests/fixtures/r6_22/claude-code.json#/harness/legal/qx26/disclosure:begin -->
> "Anthropic doesn't support routing Claude Code to non-Claude models through any gateway"
<!-- quote:end -->

The results are kept as recorded. HarnessHarness does not ship or host
Claude Code: anyone who runs it supplies and credentials it themselves
([details][about-cc]).

[Every result with its caveats][site] ·
[How the experiments work](docs/how-experiments-work.md) ·
[Reproduce our numbers](docs/reproduce-results.md) ·
[Common questions](docs/faq.md)

## Try it

The first example runs offline: no model server, API key or GPU.

### Download a release

The [v0.2.0 release][release] has archives for macOS (Apple silicon and
Intel) and Linux (x86-64 and ARM64), each holding `hh`, `hh-kernel` and
`hh-helper`. Download the archive for your system and the release's
`SHA256SUMS` file, check the archive against it, extract it, and run the two
commands that need nothing else (replace `<target>` with the archive's
target, for example `aarch64-apple-darwin`):

```sh
shasum -a 256 -c SHA256SUMS --ignore-missing   # sha256sum on Linux
tar -xzf hharness-0.2.0-<target>.tar.gz
cd hharness-0.2.0-<target>
./hh --help
./hh doctor   # finds the hh-kernel beside hh: "connectivity":"ok"
```

The macOS binaries are not signed, and the Linux binaries need glibc 2.34 or
newer: [installation](docs/getting-started.md#install-from-a-release) covers
both. The offline example below uses a fixture from the repository, so clone
it to run that example with released binaries.

### Try an offline run

Building from source needs Git, a shell, a platform C compiler and linker,
and [Rust with rustup](https://www.rust-lang.org/tools/install); the
repository pins Rust 1.94. The first build may download the toolchain and
dependencies; the example itself needs no model server or API key. In a
clean-clone timing on 2026-12-09, cloning, building and running the example
took from 1 to 3 minutes with Rust installed, on a busy Mac and in a Linux
container on it, and
the release archives took under a minute from download to `hh doctor`
<!-- cl:NR-10 --> ([timing record](docs/build/reports/launch/2026-12-09-clone-timing.json);
[measurements by platform](docs/getting-started.md#how-long-the-first-build-takes)).

The block below uses the full clone, which carries the build records under
`docs/build/`. To clone only the code, replace its `git clone` and
`cd HarnessHarness` lines with:

```sh
git clone --filter=blob:none --sparse https://github.com/SteveVitali/HarnessHarness.git
cd HarnessHarness && git sparse-checkout set --no-cone '/*' '!/docs/build/'
```

A code-only clone is a much smaller download that builds the CLI and kernel
and runs this example; tests and checks that read the build records need the
full clone ([clone sizes](docs/getting-started.md#choose-how-to-clone)).

This builds the CLI and kernel, checks their connection, and completes a
scripted run using a fixture included in the repository:

<!-- quickstart:begin -->
```sh
# Build the CLI and kernel
git clone https://github.com/SteveVitali/HarnessHarness.git
cd HarnessHarness
cargo build -p hharness-cli -p hharness-kernel

# Check their connection
HH_KERNEL_CMD=./target/debug/hh-kernel ./target/debug/hh doctor
# → {"exit_class":"ok","kind":"result","payload":{"connectivity":"ok", …}}

# Complete a scripted run and read its events
DOC=$(tr -d '\n' < clients/ts/fixture-definition.json)
{
  printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"hello","params":{"contract_major":1,"client":{"name":"quickstart","version":"1","kind":"cli"},"capabilities":{"experimental":true}}}'
  printf '{"jsonrpc":"2.0","id":2,"method":"open_session","params":{"spec":{"kind":"new","definition":{"kind":"document","document":%s},"environment":{"kind":"connection_info","connection_info":{"class":"local_host"}},"attendance":{"value":"async","source":"declared"}},"idempotency_key":"qs-open"}}\n' "$DOC"
  printf '%s\n' '{"jsonrpc":"2.0","id":3,"method":"submit","params":{"session_id":"sess-1","input":[{"kind":"invoke","capability":"hh.submit","args":{}}],"idempotency_key":"qs-submit"}}'
  printf '%s\n' '{"jsonrpc":"2.0","id":4,"method":"read","params":{"session_id":"sess-1","cursor":{"kind":"seq","seq":1},"limit":300}}'
} | ./target/debug/hh-kernel serve
# → …"class":"lifecycle.run.finished"…"status":"succeeded"…
```
<!-- quickstart:end -->

Look for `"connectivity":"ok"`, then a `lifecycle.run.finished` event with
`"status":"succeeded"` and `"stop_reason":{"kind":"completed"}`. The fixture
uses a deterministic model implementation so that you can try the runtime
before configuring a provider. `sess-1` is the first session in this fresh
kernel process; integrations should use the session ID returned by
`open_session`.

The last step talks to the kernel in plain JSON-RPC, the same `hh-embed/1`
protocol every client uses: the fixture's completion is an `invoke` of
`hh.submit`, which `hh run start` with a text prompt does not send. The run
is stored in `.hh/store/`. The [getting started guide](docs/getting-started.md)
explains the requests, how to inspect a run, and installation alternatives.
The offline block above is exercised by the
[clean-clone quickstart check](scripts/check-quickstart.sh). To see what a
harness experiment looks like offline, continue with the
[first-experiment tutorial](docs/tutorial-first-experiment.md).

### Connect a local model

After the source build, you can use a local server that implements the
OpenAI-compatible Chat Completions API. Export `HH_LOCAL_BASE_URL` as its API
base URL, including a prefix such as `/v1` if required, and `HH_LOCAL_MODEL`
as a model ID that server serves. The [setup guide](docs/getting-started.md#connect-a-local-model)
explains these settings.

<!-- quickstart-live:begin -->
```sh
: "${HH_LOCAL_BASE_URL:?set to your OpenAI-compatible base URL, e.g. http://127.0.0.1:11434/v1}"
: "${HH_LOCAL_MODEL:?set to a model id the endpoint serves}"
HH_KERNEL_CMD=./target/debug/hh-kernel \
  ./target/debug/hh run start clients/ts/fixture-definition.json \
    'You have exactly one tool available: hh_submit, which takes no arguments. Call hh_submit now with empty arguments {}. If you cannot call tools, reply with the single word done.' \
    --override '/assembly/slots/model_port={"one":{"enabled":true,"variant":{"class_id":"model_port","variant_id":"hh/gateway_http","version_selector":"latest"},"params":{"dialect":"openai-compatible@1","endpoint":"env:HH_LOCAL_BASE_URL","provider_model_id":"env:HH_LOCAL_MODEL"}}}'
# → …"class":"lifecycle.run.finished"… — inspect status and stop_reason
```
<!-- quickstart-live:end -->

This asks the model to call the completion tool. A terminal event means the
run ended; check its `status` and `stop_reason` to learn whether it succeeded.
A model that does not produce the required tool-call shape can finish with
`format_failure`. The [recorded local-model example](docs/build/reports/live/2026-10-23-quickstart-live.json)
exercised a real provider call and ended with that outcome.

<!-- spine:begin -->
## Readiness at a glance

Each route names its current state before you invest:

- **Run a useful task** — *not yet available*: there is no verified
  useful-task recipe yet. The scripted run above exercises the runtime
  with a fixture model; it does not produce a useful artifact or a
  study result. A bounded round-5 execution attempt was run and
  honestly recorded as failed; the useful-task objective stays open
  until a real, independently checked task receipt lands.
- **Inspect a recorded result** — *available with scoped evidence*:
  the offline example above produces a durable, inspectable run
  (fixture-verified); the
  [phase-1 execution-surface replay record](docs/results/phase1-execution-surface-replay.md)
  is an internal record, not outside-verified; the
  [results site](https://stevevitali.github.io/HarnessHarness/)
  renders the published phase pages, including the phase-4 held-out
  confirmation — internal record, not outside-verified;
  [evidence and readiness](docs/evidence.md) explains what its
  receipt does and does not prove.
- **Learn offline** — *available with scoped evidence*: four versioned
  [example cards](scripts/examples/README.md) run without a provider —
  setup/inspect/replay/verify (EX-01), a two-arm Lab lesson (EX-02),
  a useful-task drive with sealed submission and bounded cap edit
  (EX-03), and the confined-effect matrix (EX-04); all are labelled
  fixtures.

Experienced integrators can enter the [reference](docs/reference.md)
directly. A failure, refusal, or wrong output routes to
[troubleshooting](docs/getting-started.md#troubleshooting) or a
[report](CONTRIBUTING.md) — no successful setup is required to file.
<!-- spine:end -->

## Documentation

| I want to… | Start here |
|---|---|
| Learn the ideas: harness, run, ledger, experiment | [Concepts](docs/concepts.md) · [Glossary](docs/glossary.md) |
| Build, run and inspect my first example | [Getting started](docs/getting-started.md) |
| Run an offline experiment end to end | [Tutorial: your first experiment](docs/tutorial-first-experiment.md) |
| Understand how results are produced and reported | [How experiments work](docs/how-experiments-work.md) |
| Read the published results and their records | [Results index](docs/results/README.md) · [results site][site] |
| Check a number we published | [Reproduce our results](docs/reproduce-results.md) |
| Find answers to common questions | [FAQ](docs/faq.md) |
| Find commands, configuration and integration entry points | [Reference](docs/reference.md) · [Architecture](docs/architecture.md) |
| Check maturity, supported surfaces and known limitations | [Status](docs/status.md) |
| Report a bug or contribute a change | [Contributing](CONTRIBUTING.md) |
| Work on the repository with a coding agent | [Agent instructions](AGENTS.md) |
| Explore the specification and design history | [Documentation map](docs/README.md) |

## Contributing

Bug reports, reproducible examples, and documentation improvements are useful
ways to start. Read [CONTRIBUTING.md](CONTRIBUTING.md) for development setup,
verification, and the change process. Decisions and releases follow
[GOVERNANCE.md](GOVERNANCE.md) and [MAINTAINING.md](MAINTAINING.md).

Report vulnerabilities through the private route in [SECURITY.md](SECURITY.md).
Community participation follows the [Code of Conduct](CODE_OF_CONDUCT.md).

The repository also preserves its research and construction history under
[`research/`](research/), [`docs/adr/`](docs/adr/),
[`docs/tickets/`](docs/tickets/), and [`docs/build/`](docs/build/).
These records explain how the system was built; the guides above provide the
current orientation. The [documentation map](docs/README.md) explains how each
part of the corpus is maintained.

HarnessHarness is not affiliated with or endorsed by Anthropic, Ollama,
Hugging Face, the authors of Pi or mini-swe-agent, the Terminal-Bench
maintainers or the author of the HF harness leaderboard; their names appear
in plain text only, to identify what was measured.

## License

Dual-licensed under [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE), at your
option. Contributions use the same terms. See
[third-party notices](THIRD_PARTY_NOTICES.md) for dependency licenses.

[site]: https://stevevitali.github.io/HarnessHarness/
[release]: https://github.com/SteveVitali/HarnessHarness/releases/tag/v0.2.0
[external]: https://stevevitali.github.io/HarnessHarness/external/
[about-cc]: https://stevevitali.github.io/HarnessHarness/about/#claude-code
[hf]: https://huggingface.co/spaces/joelniklaus/harness-leaderboard
[ci]: https://github.com/SteveVitali/HarnessHarness/actions/workflows/ci.yml
[crates]: https://crates.io/crates/hharness
[license]: #license
[badge-ci]: https://github.com/SteveVitali/HarnessHarness/actions/workflows/ci.yml/badge.svg
[badge-crates]: https://img.shields.io/crates/v/hharness.svg
[badge-license]: https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-blue.svg
[badge-site]: https://img.shields.io/badge/results-site-1E4FC2.svg
