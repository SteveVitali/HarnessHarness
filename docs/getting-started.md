# Getting started

This guide takes you from a source checkout to a completed offline run, then
to a local model. Start with the offline example to check the runtime and
learn how to inspect its output. For the readiness state of each route —
what is available, gated, or restricted — see
[evidence and readiness](evidence.md).

## What you need

- **Git and a shell** for the commands in the [README quickstart](../README.md#try-an-offline-run).
- **A platform C compiler and linker** for native dependencies and executable linking.
- **Rust installed through rustup.** The repository's
  [toolchain file](../rust-toolchain.toml) selects Rust 1.94 and `rustfmt`.
- **Network access for the first build** if the toolchain or pinned Cargo
  dependencies are not cached. The offline run itself makes no model API calls.

The release platforms are macOS and Linux on ARM64 and x86-64. Windows is
outside the v0.2.0 release target set. See [release installation](#install-from-a-release)
if you prefer prebuilt binaries.

## Choose how to clone

The [README quickstart](../README.md#try-an-offline-run) uses the full clone.
A code-only clone is a much smaller download that still builds the CLI and
kernel and runs the offline example: in the
[clean-clone timing record](build/reports/launch/2026-12-09-clone-timing.json)
of 2026-12-09, every code-only sample completed the quickstart on macOS and
in a Linux container. The sizes are the medians of that record's macOS
samples at commit `530b17f0` (the Linux samples are within a few MiB):

| Path | Commands | Measured size | What it leaves out |
|---|---|---|---|
| Full clone | `git clone https://github.com/SteveVitali/HarnessHarness.git` | 259 MiB of `.git`, 832 MiB on disk; a median clone of 18 s <!-- cl:NR-11 --> | Nothing. The full check battery needs it. |
| Code-only clone | `git clone --filter=blob:none --sparse https://github.com/SteveVitali/HarnessHarness.git`, then, inside the clone, `git sparse-checkout set --no-cone '/*' '!/docs/build/'` | 26 MiB of `.git`, 104 MiB on disk; a median clone of 5 s <!-- cl:NR-11 --> | `docs/build/`: the build records, reports and evidence packets. Tests and checks that read those records can fail. |

Do not use `--filter=blob:none` on its own as a speed-up: the current
commit's build records dominate the download, so it saves nothing.

## How long the first build takes

The first debug build of the CLI and kernel compiles about fifty crates, and
its time depends mostly on how busy the machine is. The
[clean-clone timing record](build/reports/launch/2026-12-09-clone-timing.json)
of 2026-12-09 timed each way of getting the binaries three times from cold:
a new clone, an empty Cargo registry and a new target directory every time,
at commit `530b17f0` and release v0.2.0. A source time covers the clone, the
build and the offline example of the README, and leaves out installing the
Rust toolchain; a release time covers the download, the checksum, extracting
the archive and `hh doctor`. The Mac was busy with other work throughout, and
the Linux container ran on the same Mac and shared its processors, so read
these as one loaded machine's figures, not a benchmark.

| Platform | Path | Median | Fastest to slowest sample | Host load average during the samples |
|---|---|---|---|---|
| macOS | release archive | 2 s | 1 to 2 s | 27 to 28 <!-- cl:NR-10 --> |
| macOS | full clone | 138 s | 126 to 152 s | 28 to 38 <!-- cl:NR-10 --> |
| macOS | code-only clone | 133 s | 106 to 138 s | 33 to 44 <!-- cl:NR-10 --> |
| Linux container | release archive | 1 s | 1 s for all three | 27 to 33 <!-- cl:NR-10 --> |
| Linux container | full clone | 67 s | 62 to 67 s | 20 to 29 <!-- cl:NR-10 --> |
| Linux container | code-only clone | 66 s | 52 to 67 s | 29 to 45 <!-- cl:NR-10 --> |

So expect from 1 to 3 minutes for a first source build on a similar
machine with Rust installed, and under a minute for the release archives.
<!-- cl:NR-10 --> For a native x86-64 Linux reference, the quickstart step of
the project's CI on GitHub's ubuntu-latest runner took 48 s on the cited run,
with a warm registry. <!-- cl:NR-10 -->

## 1. Build and complete the offline example

Run the complete [offline quickstart block](../README.md#try-an-offline-run)
from a directory where you want to clone the repository. It builds two
executables:

| Executable | Role |
|---|---|
| `target/debug/hh` | The command-line client |
| `target/debug/hh-kernel` | The service that owns the run and its durable state |

`hh doctor` starts the kernel and checks the connection. A healthy result
includes `"connectivity":"ok"` and a `kernel_resolution` member that names the
kernel it started. The quickstart sets `HH_KERNEL_CMD` explicitly; without it,
`target/debug/hh` finds the `hh-kernel` built beside it.

`hh help` lists every command, and `hh <noun> --help` or
`hh <noun> <verb> --help` describes one. Help never starts the kernel, so it
works before the kernel is built or found.

The rest of the example sends four JSON-RPC requests to `hh-kernel serve`:

1. **`hello`** negotiates the `hh-embed/1` interface.
2. **`open_session`** creates a run from the included
   [fixture definition](../clients/ts/fixture-definition.json).
3. **`submit`** supplies an explicit invocation of the `hh.submit` completion
   capability to the scripted model.
4. **`read`** retrieves the run's events.

The fixture is a small harness definition, including its agent, permissions,
control strategy, context policy, and a budget. It uses the runtime's
deterministic model implementation, so the example needs no model weights or
provider credentials. Its purpose is to exercise the run lifecycle.

A successful result includes a `lifecycle.run.finished` event whose payload
contains:

```json
{"status":"succeeded","stop_reason":{"kind":"completed"}}
```

This is an excerpt from the event payload, not the entire response.
The preceding `hello` and `open_session` responses contain connection and
session metadata. In particular, keep the **`run_id`** returned by
`open_session` if you want to inspect this run again. The example's
`sess-1` is a session handle within the fresh kernel process; it is different
from the durable run ID.

## 2. Inspect the recorded run

Keep the same repository working directory. The kernel stores the run in
`.hh/store/`, which is ignored by Git. Restarting the CLI can read that store.

`./target/debug/hh` finds `./target/debug/hh-kernel` beside it, so this step
is optional. Setting the kernel command makes the choice explicit for
subsequent CLI invocations:

```sh
export HH_KERNEL_CMD="$PWD/target/debug/hh-kernel"
```

Use the commands below, replacing `<run_id>` with the ID from the
`open_session` response:

| Command | What you get |
|---|---|
| `./target/debug/hh run status <run_id>` | A summary of the run |
| `./target/debug/hh run events <run_id>` | Its recorded event stream |
| `./target/debug/hh run inspect <run_id> context_view` | Its context projection |

Look for the terminal event and its `stop_reason` when diagnosing an outcome.
The CLI command's success in reading a run is separate from that run's own
success or failure.

Three environment variables control where the CLI and kernel operate:

| Variable | Default | Use |
|---|---|---|
| `HH_KERNEL_CMD` | Unset: `hh-kernel` beside `hh`, then on `PATH` | Choose the kernel executable the CLI starts; an explicit value is never replaced by a discovered one |
| `HH_STORE_ROOT` | `.hh/store` under the kernel's working directory | Choose the durable store |
| `HH_WORKSPACE_ROOT` | The kernel's working directory | Choose the workspace for `local_host` sessions |

To keep the same store across working directories, export `HH_STORE_ROOT`
as an absolute path before starting either executable, and reuse that path
when inspecting a run. The [reference](reference.md)
covers additional commands and configuration.

## Learn offline: the checked example cards

Four committed `example-card/1` records under
[scripts/examples](../scripts/examples/) teach the lifecycle above plus a
two-task offline Lab lesson, a scripted-lane useful-task drive with a
sealed submission and bounded cap-field edit, and the confined
effect/refusal matrix — checked runners with semantic verdicts,
pinned inputs, and stated costs and limitations on the record itself.
They are fixture-verified teaching evidence only: no live provider, task
efficacy, or study claim. The executed packets two of them pin retain
their own honest dispositions (including a recorded failure).

<!-- examples:begin -->
```sh
cargo test -p hharness --test r5_29 ex01
cargo test -p hharness --test r5_29 ex02
cargo test -p hharness --test r5_45 ex03
cargo test -p hharness --test r5_45 ex04
```
<!-- examples:end -->

The displayed commands are the cards' recorded `run` members;
[check-examples.sh](../scripts/check-examples.sh) fails when they drift
from the canonical cards, and [MAINTAINING.md](../MAINTAINING.md) documents
when a change must refresh or supersede a card.

For a guided walk through the two-task Lab lesson (`ex02`), including its
analysis report and a deliberate refusal, follow the
[first-experiment tutorial](tutorial-first-experiment.md).

## Connect a local model

The [README's local-model block](../README.md#connect-a-local-model) uses the
same fixture definition with a `model_port` override. That override selects
`hh/gateway_http` and the `openai-compatible@1` dialect, which sends a Chat
Completions request to your server.

Have the server running and a model available before proceeding. Export these
variables in the shell where you will run the command:

| Variable | Value |
|---|---|
| `HH_LOCAL_BASE_URL` | The server's **API base URL**, including any required path prefix |
| `HH_LOCAL_MODEL` | A model ID served by that endpoint |

For example, if the server accepts requests at
`http://127.0.0.1:11434/v1/chat/completions`, the base URL is
`http://127.0.0.1:11434/v1`. The transport appends `/chat/completions`; it does
not add `/v1` for you. Use your server's actual port and API path.

The model should support tool calls. The example asks it to call `hh_submit`
with empty arguments. The names `env:HH_LOCAL_BASE_URL` and
`env:HH_LOCAL_MODEL` in the override tell the kernel to resolve those settings
from its environment.

Run the [local-model block](../README.md#connect-a-local-model) from the
repository root. Inspect both the model-call events and the terminal event:

- `model.call.completed` records a completed provider call.
- `lifecycle.run.finished` records the run's terminal state.
- `status` and `stop_reason` tell you whether the task completed successfully
  or stopped for another reason, such as `format_failure`.

The [2026-10-23 recorded run](build/reports/live/2026-10-23-quickstart-live.json)
made a real provider call and finished with `format_failure`. This example
therefore demonstrates connecting a model and recording its outcome; a
successful completion still depends on the model producing the required
response. See [status and limitations](status.md) for the evidence behind
other provider and integration claims.

## Install from a release

The [v0.2.0 release](https://github.com/SteveVitali/HarnessHarness/releases/tag/v0.2.0)
contains these archives. Each holds `hh`, `hh-kernel` and `hh-helper`, plus
`LICENSE-MIT`, `LICENSE-APACHE`, `README.md`, `THIRD_PARTY_NOTICES.md` and
`CHANGELOG.md`:

| System | Archive |
|---|---|
| macOS, Apple silicon | `hharness-0.2.0-aarch64-apple-darwin.tar.gz` |
| macOS, Intel | `hharness-0.2.0-x86_64-apple-darwin.tar.gz` |
| Linux, x86-64 | `hharness-0.2.0-x86_64-unknown-linux-gnu.tar.gz` |
| Linux, ARM64 | `hharness-0.2.0-aarch64-unknown-linux-gnu.tar.gz` |

Download the archive for your system and the release's `SHA256SUMS` file.
Check the archive against that file (`shasum -a 256 -c SHA256SUMS
--ignore-missing` on macOS, `sha256sum -c SHA256SUMS --ignore-missing` on
Linux), then extract it. The `hh` in the archive finds the `hh-kernel` beside
it, so from the extracted directory run:

```sh
./hh doctor
```

To run the binaries from anywhere, put the three executables in one directory
on your `PATH`. The CLI looks for the kernel in this order: `--kernel-cmd`,
then a non-empty `HH_KERNEL_CMD`, then `hh-kernel` beside `hh` (and beside the
file a symlinked `hh` points to), then the first `hh-kernel` on `PATH`. A
`--kernel-cmd` or `HH_KERNEL_CMD` value that does not start is reported; it is
never replaced by a discovered kernel. `hh config explain --key kernel_cmd`
shows the choice without starting anything. Keep the binaries from the same
release together: the kernel refuses a client built from a different schema
with a `SchemaMismatch` error, so a v0.1.0 `hh` and a v0.2.0 `hh-kernel` (or
the reverse) do not work together. The v0.1.0 `hh` does not look
beside itself for the kernel; with those binaries, put them on your `PATH` or
set `HH_KERNEL_CMD`.

**Linux.** The Linux binaries are built on Ubuntu 22.04 and need glibc 2.34
or newer, the highest `GLIBC_` symbol version that the release workflow reads
from any of the three binaries.

**macOS.** The binaries are not signed or notarized. An archive downloaded in
a browser carries the quarantine attribute, and Gatekeeper then blocks the
binaries. After checking the archive against `SHA256SUMS`, clear the attribute
on the extracted directory with `xattr -dr com.apple.quarantine
hharness-0.2.0-<target>`. A download with `curl` or `gh release download`
carries no quarantine attribute.

The offline example's fixture (`clients/ts/fixture-definition.json`) is in
the source repository, so clone the repository if you want to run that
example with released binaries. Replace `./target/debug/hh` and
`./target/debug/hh-kernel` with your installed executable paths. The
[first-experiment tutorial](tutorial-first-experiment.md) runs a test, so it
needs a source checkout and the Rust toolchain.

The 50 crates of the v0.2.0 publish set, `hharness-runner` included, are on
crates.io at version 0.2.0, verified through the crates.io API on 2026-12-09
(the [v0.2.0 release record](build/reports/2026-12-09-v0.2.0-release-record.md)). <!-- cl:NR-12 --> To install the CLI and
kernel from there, run `cargo install --locked hharness-cli hharness-kernel`:
it builds `hh` and `hh-kernel` into Cargo's `bin` directory, side by side,
and does not install `hh-helper`. A release archive or a source build is
still the simplest way to get the matched CLI and kernel pair. The [status page](status.md#current-state) tracks
distribution availability.

## Troubleshooting

| Symptom | What to check |
|---|---|
| `hh` cannot start the kernel | Run `hh config explain --key kernel_cmd`: its `resolution` names the kernel `hh` would start, or every place it looked. Build both packages from the README command, keep `hh-kernel` beside `hh` or on `PATH`, or set `HH_KERNEL_CMD` to it. |
| The fixture file cannot be read | Run the example from the repository root, where `clients/ts/fixture-definition.json` exists. |
| A saved run cannot be found | Use its `run_id`, not its `session_id`, and the same `HH_STORE_ROOT` or working directory as the original run. |
| The local-model command stops before sending a request | Ensure both `HH_LOCAL_BASE_URL` and `HH_LOCAL_MODEL` are exported in the current shell. |
| The server returns a missing-route error | Check the API base path; the kernel appends `/chat/completions` to the base you supplied. |
| The run finishes with `format_failure` | Inspect the terminal reason and model-call events. The model's answer did not satisfy the required response shape. |

If the problem persists, include the command, operating system, version or
commit, and observed output in a [bug report](../CONTRIBUTING.md).
Use the private route in [SECURITY.md](../SECURITY.md) for vulnerabilities.

## Next steps

Run the [first-experiment tutorial](tutorial-first-experiment.md) next.
Read [concepts](concepts.md) and the [architecture](architecture.md) to
understand definitions, runs, permissions, and the Lab. Use the [reference](reference.md) to find CLI,
Rust, TypeScript, MCP, and ACP entry points. For source changes, follow
[CONTRIBUTING.md](../CONTRIBUTING.md).
