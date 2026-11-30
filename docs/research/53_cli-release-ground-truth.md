# 53_cli-release-ground-truth — CLI and release ground truth
Stream: D
Researched: 2026-11-29 (UTC; work 19:13Z–19:40Z)
Author: Devin fresh-context subagent (launch program row D1)
Ledger rows covered: D1
Repository baseline: `844f199d` (branch `claude/launch-spec`; working tree carries only the coordinator's untracked launch files and sibling notes — no tracked change). Scratch execution in a detached worktree of `844f199d` at `/tmp/hh-D1/wt` (removed before close) with `CARGO_TARGET_DIR=/tmp/hh-D1/target`.
Confidence overall: high (CLI, release, crates.io and GitHub facts were all read or executed; the v0.2.0 bump consequences are partly inference and are labelled)

This note covers the D1 ground truth: the `hh` CLI's parsing, error and exit contract, kernel spawn path and test pins; the release and publish machinery; crates.io and docs.rs state; what changed since `v0.1.0`; the CHANGELOG sources; and the GitHub repository state. It answers what D2 must design against. It proposes no implementation beyond the candidate requirements at the end.

Execution environment for every recorded run: macOS on Apple M3 Pro (12 cores), `rustc 1.94.1 (e408947bf 2026-03-25)`, host load average ≈ 41–52 during the build (other sessions were running). Binaries came from two places. The prebuilt audit binaries are at `/tmp/hh-audit/target/debug/{hh,hh-kernel}`, built 2026-11-29 13:26–13:28 local time from `887b2ef4`. `git diff --stat 887b2ef4..844f199d -- crates Cargo.toml Cargo.lock` is empty, so they are source-identical to the baseline crates. Fresh binaries were built from `844f199d` in the scratch target dir. Every run used a scratch `HH_STORE_ROOT`/`HH_WORKSPACE_ROOT` under `/tmp/hh-D1/`.

## Findings

### F1 — Bare `hh`, `hh help`, `hh --help` and `hh -h` return a JSON `invocation_error` (exit 64) without spawning a kernel; nothing else gets that far
Claim: The only kernel-free path in `hh` is the noun-position help check in `parse_args`. It returns `InvocationError{code:"usage", path:"hh", remedy:"usage: hh run <verb> | hh approval <verb> | hh version | hh doctor"}`, rendered as one canonical JSON result record with exit code 64.
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence: [`crates/hh-cli/src/cli.rs`](../../crates/hh-cli/src/cli.rs) L364–372 (`parse_args`: `noun.is_empty() || noun == "help" || noun == "--help" || noun == "-h"` → `InvocationError::at("usage","hh", …)`); L87–100 (`run`: `parse_args` first, and only on `Ok` → `ProcessBoundary::spawn`); L118–132 (`finish` with `format = None`) and L166–180 (`emit_result`: anything but `Some(Human)` prints the bare canonical record); L235–241 (`result_record` = `{kind:"result", result_kind, exit_class, payload}`); [`exit_class.rs`](../../crates/hh-cli/src/exit_class.rs) L75–89 (`InvocationError → 64`, `InfrastructureFailure → 70`). Execution (`env -u HH_KERNEL_CMD PATH=/usr/bin:/bin`, prebuilt binary, 2026-11-29T19:16Z; repeated with the fresh `844f199d` build at 19:29Z with identical bytes): `hh`, `hh --help`, `hh -h` and `hh help` each print `{"exit_class":"invocation_error","kind":"result","payload":{"code":"usage","path":"hh","remedy":"usage: hh run <verb> | hh approval <verb> | hh version | hh doctor"},"result_kind":"invocation_error"}` and exit 64.
Retrieved: 2026-11-29T19:15Z (source); 19:16Z and 19:29Z (runs)
Implication for the spec: Human help can be added before the spawn by extending the existing pre-spawn branch. The current usage string lists 4 of the 24 dispatched nouns (F4), so it is already incomplete as documentation.
Outline delta: CONFIRMS OL-17 — the audit's observation reproduces exactly at `844f199d`.
Limitations: Stdout was not a TTY in these runs. With a TTY the same record is still JSON, because `finish` passes `format = None` for parse errors (see F6).

### F2 — Any other `--help` placement spawns the kernel first, and is then ignored or rejected
Claim: `--help` is a declared boolean switch that no command reads. With a noun present, `hh` spawns `hh-kernel serve` before dispatch. Without a kernel this gives `infrastructure_failure` (exit 70). With a kernel, `--help` in verb position is `unknown_command` (64), and after a verb it is silently ignored and the command runs.
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence: `cli.rs` L339–347 (`SWITCHES` contains `"help"`); a grep of `crates/hh-cli/src` finds no `has("help")`. L373–381: a non-single noun takes the next argv word as the verb, so `hh run --help` gives verb `--help`. L1150–1158 is the default dispatch arm `unknown_command`. Runs (prebuilt, 19:16–19:17Z; fresh build 19:29Z):

| invocation | no kernel resolvable | `hh-kernel` on `PATH` (no `HH_KERNEL_CMD`) |
|---|---|---|
| `hh run --help` | `infrastructure_failure` `spawn hh-kernel: No such file or directory (os error 2)`, exit 70 | `invocation_error` `unknown_command` path `run --help`, exit 64 |
| `hh run` | same, exit 70 | — |
| `hh lab` | same, exit 70 | `unknown_command` path `lab ` (trailing space), exit 64 |
| `hh version`, `hh doctor` | same, exit 70 | `ok`, exit 0 |
| `hh run start --help` | same, exit 70 | `invocation_error` `missing_definition`: the switch was ignored and `run start` executed its own checks |
| `hh version --help` | — | `ok`, full version record: the switch was ignored |
| `hh --kernel-cmd x` | `infrastructure_failure` spawning the default `hh-kernel`: `--kernel-cmd` in noun position is taken as the noun | — |

Retrieved: 2026-11-29T19:16Z–19:29Z
Implication for the spec: Help needs to be intercepted in `run()` before `ProcessBoundary::spawn`, wherever `--help`/`-h`/`help` appears. Otherwise `hh <noun> --help` can never be kernel-free. Global flags such as `--kernel-cmd` are only recognised after the noun and verb.
Outline delta: CORRECTS OL-17 — the audit said `hh run --help` and `hh lab` fail on the spawn. That is true only when no kernel resolves. With a kernel they are `unknown_command`, and `--help` after a verb is silently ignored, which also needs fixing.
Limitations: `run start --help` was not run to completion with a valid definition, so whether it starts a run when the definition and prompt are present is inferred from source (the switch is never read).

### F3 — Kernel resolution is `--kernel-cmd` → `HH_KERNEL_CMD` → bare `hh-kernel` on `PATH`; there is no sibling lookup, and paths containing spaces break
Claim: `run()` resolves the kernel command as `--kernel-cmd`, then `HH_KERNEL_CMD` from the environment snapshot, then `"hh-kernel"`, which `Command::new` resolves on `PATH`. There is no `current_exe()` sibling lookup. Any command string containing a space is split on whitespace into program plus arguments, so `HH_KERNEL_CMD` cannot name a path containing a space. Kernel stderr is discarded.
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence: [`main.rs`](../../crates/hh-cli/src/main.rs) L38 (`HH_KERNEL_CMD` or `"hh-kernel"`); `cli.rs` L92–95 (flag → `env_lookup("HH_KERNEL_CMD")` → `io.kernel_cmd`); [`boundary.rs`](../../crates/hh-cli/src/boundary.rs) L128–144 (`if kernel_cmd.contains(' ') { split_whitespace … }`, `.stderr(Stdio::null())`, the spawn error is `Transport("spawn {kernel_cmd}: {e}")`). Runs (prebuilt binaries, 19:17–19:18Z):
- With `hh-kernel` sitting beside `hh` in `/tmp/hh-audit/target/debug/` but not on `PATH`: `hh doctor` → `infrastructure_failure`, exit 70. There is no sibling discovery.
- With `PATH=/tmp/hh-audit/target/debug:…` and `HH_KERNEL_CMD` unset: `doctor` → `connectivity:"ok"`, exit 0.
- With `HH_KERNEL_CMD="/tmp/hh-D1/sp ace/hh-kernel"` (a symlink that exists): `infrastructure_failure`, `spawn /tmp/hh-D1/sp ace/hh-kernel: No such file or directory`, exit 70.
- `hh doctor --kernel-cmd <path>`: `ok`, exit 0.

`hh config explain` reports the layers as `session` (`--kernel-cmd`) > `environment` (`HH_KERNEL_CMD`) > `packaged` (`"hh-kernel"`) (`cli.rs` L1683–1690). That value is pinned by the test `config_explain_renders_layered_precedence` ([`tests/in_process.rs`](../../crates/hh-cli/tests/in_process.rs) L2447–2484), which asserts `precedence == "session > environment > project > user > packaged"` and `kernel_cmd` with `effective "hh-kernel"`, `source "packaged"`. `instrument_record` (L1004–1013) records `io.kernel_cmd`, which is the environment or default value, not the resolved `--kernel-cmd`.
Retrieved: 2026-11-29T19:17Z–19:18Z
Implication for the spec: A sibling-discovery step changes the `kernel_cmd` resolution that `config explain` reports. D2 must choose between a new layer and a discovered value under `packaged`, and update the pinned test deliberately (K-3 allows additive change). The whitespace split is a latent defect for any discovered path, such as `current_exe()` under `~/My Tools/`. Discovery should pass the program path as one argument. The refusal should name every place searched. The recorded instrument value should be the resolved command.
Outline delta: CORRECTS OL-17 / audit §1.4 — "`HH_KERNEL_CMD` is always required" is wrong. `hh-kernel` on `PATH` works today, and [getting-started](../getting-started.md) L188 and [reference](../reference.md) L39–41 document that. Missing sibling discovery is confirmed.
Limitations: Not measured on Linux. Rust's `Command` `PATH` semantics are the same there, but this was not executed.

### F4 — The command surface: 24 nouns and 77 dispatch arms; the only output modes are `json`, `jsonl` and a minimal `human`
Claim: Dispatch covers 24 nouns (`acp analysis approval bundle compact compare config debt definition doctor env eval experiment fleet lab leaderboard model participant profile registry results run serve version`) in 77 `go(...)` arms. `OutputFormat ∈ {human, json, jsonl}` exists, and `human` is the TTY default, but `human` prints `result: <canonical JSON>` on stdout and `  #<seq> <class>` per event on stderr. `version` and `doctor` ignore `--format`.
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence: `cli.rs` L1019–1160 (`dispatch`); `lab.rs` holds the Lab handlers. [`invocation.rs`](../../crates/hh-cli/src/invocation.rs) L123–145 (`resolve_format`: an explicit flag wins, else TTY → `Human`, else `jsonl` for streaming commands and `json` otherwise) and L147–158 (`parse_format`). `cli.rs` L166–180 (`Human` → `writeln!("result: {}", canonical)`), L634–650 (`render_event`: `Human` → stderr `#seq class`), and L2970–3010 (`cmd_version`/`cmd_doctor` call `resolve_format(None, …)`, so `--format` is ignored). Runs: under `script -q /dev/null` (TTY), `hh doctor` printed `result: {"exit_class":"ok",…}` (19:18Z). `hh doctor --format human` with non-TTY stdout printed bare JSON (19:17Z). The ADR is [ADR-0169](../../research/decisions/ADR-0169.md) D1/D2: stdout carries the result and stderr carries messaging; the default is `human` on a TTY; `human` must render `n/a{reason}` distinctly from `0` and blank. [ADR-0167](../../research/decisions/ADR-0167.md) D2 lists a `completion` program command, which is not implemented. Spec [§07.1 §2.1](../../spec/sections/07-surfaces.md) gives K-1 (no CLI-only ledger semantics), K-2 (only `hh-embed/1`), K-3 (additive surface; removal only through a deprecation cycle) and N-1 (no catch-all, no abbreviation matching).
Retrieved: 2026-11-29T19:15Z–19:25Z
Implication for the spec: A human output mode is in the contract but barely implemented. Help text and the human summaries are "terminal chrome" (ADR-0167 D1), which K-1/K-2 allow because they make no ledger effect and need no kernel. Help is also not a catch-all (N-1) if it is an explicit `help`/`--help`. Any change to `human` must keep `json`/`jsonl` byte-stable.
Outline delta: CONFIRMS OL-17 / audit §1.4 ("all output is JSON envelopes") with a correction: there is a `human` mode, and it is nominal.
Limitations: The Lab handlers in `lab.rs` were inspected only for the format resolution (`lab.rs` L30–45); per-verb `human` behaviour there was not executed.

### F5 — Tests: the help/usage path, `run()` and spawn failure have no tests; the human-format prefix, the `config explain` layers and the exit-class table do
Claim: Every CLI acceptance test drives `run_with` over an already-connected boundary. No test calls `run()`, covers kernel resolution or spawn failure, or asserts the `"usage"` code or string. What is pinned: unknown flag/command/format → `invocation_error`; the exit-class table and numerals; the TTY format defaults; the `config explain` kernel layers (F3); and the `result: ` human prefix, through five parse helpers used by 20 TTY call sites.
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence:
- `tests/in_process.rs` L21 imports only `run_with, Io`; the helper `hh()` (L329–360) calls `run_with`.
- Pins: L557–573 `unknown_flag_and_unknown_command_are_invocation_errors`; L575 `unknown_format_is_invocation_error`; L2447 the `config explain` test; `exit_class.rs` L222–346 (6 unit tests, including L325 `numerals_stay_in_the_reserved_band`); `invocation.rs` L340–353 `format_defaults_follow_the_tty`.
- `strip_prefix("result: ")` appears at L368, L1357, L1398, L1481 and L2122, and the `ALL_TTY` fixture at 20 call sites. A grep for `"usage"` in `crates/hh-cli` matches only `cli.rs` L369.
- Spawned-process tests: L1538 `ac1_commands_run_over_the_spawned_process_binding` and L3330 `s31_lab_ops_run_over_the_spawned_process`. Both hard-code `CARGO_MANIFEST_DIR/../../target/debug/hh-kernel`. The ac1 fallback runs `cargo build -p hh-kernel` (L1543), but `hh-kernel` is a binary name, not a package: `cargo pkgid hh-kernel` → `error: package ID specification 'hh-kernel' did not match any packages` (19:33Z).

Execution: `CARGO_TARGET_DIR=/tmp/hh-D1/target cargo test -p hharness-cli` at `844f199d` (scratch worktree, 19:29:17Z–19:30:17Z) gave **lib 24 passed; bin 0; `in_process` 69 passed, 2 failed** (`ac1…` panicked at L1547 on the `cargo build -p hh-kernel` failure; `s31…` failed its assertion at L3332), rc 101. With a symlink `wt/target → /tmp/hh-D1/target` (19:31:25Z–19:31:57Z): **24 + 71 passed, 0 failed, 0 ignored**, doc-tests 0.
Retrieved: 2026-11-29T19:20Z–19:33Z
Implication for the spec: Help and discovery changes need new tests that fail without them. That means testing `run()` or a pre-spawn function with an injectable resolver, because the current suite structurally cannot see spawn behaviour. Changing the `human` rendering breaks the five `result: `-prefix parse sites unless a parseable final record is kept. The two spawned-process tests are a latent defect under any non-default `CARGO_TARGET_DIR`, which matters for scratch-worktree verification in later tickets.
Outline delta: EXTENDS OL-17 — this lists the exact test seams D2 must add or change.
Limitations: `cargo clippy -p hharness-cli -- -D warnings` was not run (UNVERIFIED baseline). The workspace suite was not run.

### F6 — The result envelope and exit-class contract, and which failures are typed
Claim: The single stdout record is `{"exit_class":…,"kind":"result","payload":…,"result_kind":…}` in canonical key order. `result_kind` is one of `invocation_error`, `kernel_error`, `infrastructure_failure`, `run`, or a command name. The closed `ExitClass` set has 11 members with numerals 0 and 64–73. A spawn failure is `infrastructure_failure`/70, by design: "the kernel process itself is infrastructure".
Status: VERIFIED
Evidence kind: source inspection
Evidence: `cli.rs` L133–164 (`err_of`: `Invocation`→`invocation_error`; `Kernel`→`exit_class_for_kernel_error`; `Transport`→`infrastructure_failure`); `exit_class.rs` L14–53 (the enum and its doc comments), L57–89 (spellings and numerals: ok 0, invocation_error 64, validation_error 65, refused_by_kernel 66, budget_exhausted 67, refused 68, cancelled 69, infrastructure_failure 70, oracle_failure 71, approval_denied_unattended 72, tampered 73), L96–124 (kernel-error mapping), L132–157 (terminal derivation). Module header L5–9: the numerals are an interim band (ADR-0210/OQ-384), and "`result.exit_class` is the authoritative channel". [reference.md](../reference.md) L66–71 documents this for users.
Retrieved: 2026-11-29T19:16Z
Implication for the spec: Making `hh --help` exit 0 with human text changes what that invocation returns, but not the closed class set. An unknown command or flag should still be `invocation_error`/64 with a typed record. D2 must state whether help on a non-TTY stays a typed JSON record (for example `result_kind:"help"`, `exit_class:"ok"`) or becomes plain text. Kernel discovery failure should stay `infrastructure_failure`, with a remedy naming every lookup tried.
Outline delta: CONFIRMS OL-17 constraints.
Limitations: The kernel-side mapping of `SchemaMismatch` was not executed (F12 depends on it only as inference).

### F7 — `hh run start` against the offline fixture finishes with `stop_reason: format_failure`, not the quickstart's `completed`
Claim: `hh run start clients/ts/fixture-definition.json hi` (non-TTY, unattended) returned `exit_class "ok"`, `outcome_class "scored"` and `stop_reason {"kind":"format_failure","count":3}`. The README quickstart reaches `completed` only by submitting an `invoke hh.submit` input over raw JSON-RPC.
Status: VERIFIED
Evidence kind: recorded execution
Evidence: prebuilt binaries at 19:24Z, scratch store `/tmp/hh-D1/store2`. Stdout had 52 lines (51 events + result). Its `lifecycle.run.finished` payload: `"outcome_class":"scored","status":"finished","stop_reason":{"count":3,"kind":"format_failure"}`. Event classes included 3× `control.output.rejected`. The README quickstart block is at [README.md](../../README.md) L67–87.
Retrieved: 2026-11-29T19:24Z
Implication for the spec: A `hh run start` quickstart, as the audit's W3/W4 suggestion proposes, would not reproduce the current "finished/completed" evidence with a text prompt on this fixture. D2 or C3 must keep the JSON-RPC block, add a CLI way to submit an `invoke` input, or use a fixture that completes on text. `ok` with a `format_failure` stop also shows that `exit_class` is not task success (reference.md L68–71 already says so).
Outline delta: EXTENDS OL-13/OL-17 — this constrains the "quickstart via `hh run start`" idea.
Limitations: No other fixture or input mode was tried.

### F8 — Build timing at `844f199d`: 10 min 37 s wall for `cargo build -p hharness-cli -p hharness-kernel` on a heavily loaded host
Claim: A clean debug build of the CLI and kernel in a fresh target directory took 637 s wall-clock (user 220 s, sys 19 s, 53 crates compiled, rc 0). The machine had load average ≈ 41–52 on 12 cores. The audit measured 7 min 28 s on the same Mac.
Status: VERIFIED
Evidence kind: recorded execution
Evidence: `/usr/bin/time -p env CARGO_TARGET_DIR=/tmp/hh-D1/target cargo build -p hharness-cli -p hharness-kernel` in `/tmp/hh-D1/wt` (`844f199d`), start 2026-11-29T19:17:32Z (load 41.13), finish 19:28:10Z (load 46.77/51.53/46.15). Cargo reported `Finished 'dev' profile … in 10m 37s`. `hh` was linked at about 6.5 min and `hh-kernel` (90.9 MB debug) at 10.6 min. The crate registry was already warm (36 registry packages in `Cargo.lock`), so no download time is included.
Retrieved: 2026-11-29T19:28Z
Implication for the spec: The README warning should give a range ("about 7–11 minutes on a 2023 laptop; longer under load") and offer release binaries first. A user-CPU of about 220 s suggests an uncontended build closer to the audit's figure.
Outline delta: CONFIRMS OL-17/OL-13 (a slow first build), with a contended upper bound.
Limitations: One contended sample on one host. No Linux and no `--release` timing (release builds are UNVERIFIED). Cold-registry download time is excluded.

### F9 — Release machinery: `release.yml` builds 3 binaries on 4 targets; its only run failed; the release notes call an unsigned list "signed"
Claim: `release.yml` builds `cargo build --release --locked -p hharness-cli -p hharness-kernel -p hharness-helper` for `aarch64-apple-darwin`, `x86_64-apple-darwin` (cross-built on the arm64 runner), `x86_64-unknown-linux-gnu` and `aarch64-unknown-linux-gnu`. It stages only `hh`, `hh-kernel` and `hh-helper` as `hharness-<ver>-<target>.tar.gz` plus `.sha256`, and the tag job runs `gh release create` with a fixed notes string. The workflow has run once, the `v0.1.0` tag run `40527732513`, and that run failed in its release job. The `actions/checkout` fix (PR #204) has never been exercised. The fixed notes say "SHA256SUMS signed list attached", but no signing step exists.
Status: VERIFIED
Evidence kind: source inspection + GitHub API read
Evidence: [`.github/workflows/release.yml`](../../.github/workflows/release.yml) (matrix L36–49; build L66–69; stage L71–88 (version `sed` at L74) reads the version from `[workspace.package]` with `sed`; release job L100–129 with the `--notes "E1 reference build … (SHA256SUMS signed list attached)."` literal). `gh run list --workflow release.yml` (19:35Z) lists one run: `40527732513 push v0.1.0 d1325a63 failure 2026-10-27T15:06:47Z`. [Launch record](../build/reports/2026-10-28-launch-record.md) incident 1: the release was created by hand from that run's verified artifacts, and PR #204 then added `actions/checkout`. Building `-p hharness-helper` compiles every bin target of that package, including `hh-cell-relay` (gnu, not musl), but the workflow stages only the three binaries. [ADR-0380](../adr/ADR-0380-l4.5-publish-set-rust-version-v0.1.0-targets-and-docsrs-readiness.md) (c) is titled and scoped "The v0.1.0 release target set", with Windows excluded because there is no `hh-helper` containment backend.
Retrieved: 2026-11-29T19:19Z (source), 19:35Z (API)
Implication for the spec: Before tagging v0.2.0, run a `workflow_dispatch` dry run of the current `release.yml` (artifacts only, no release) and record it. Replace the fixed notes with the CHANGELOG section, and drop "signed" unless signing is added; signing would need its own ADR, since it is a new mechanism and possibly a new tool. Shipping more binaries changes ADR-0380 (c)'s recorded set and needs a dated ADR (F14).
Outline delta: EXTENDS OL-18 — two release-workflow defects the audit missed: the end-to-end path has never run, and the notes misstate signing.
Limitations: No `workflow_dispatch` run was triggered (that is an external act). Action SHA pins were not re-validated.

### F10 — crates.io: 49 crates at 0.1.0, published from `eb7611d8` rather than the tag; `hharness-runner` is unpublished
Claim: All 49 v0.1.0 publish-set names return 200 with exactly one version, `0.1.0`, none yanked. They were created between 2026-10-27T17:29:35Z (`hharness-tls`) and 2026-10-28T01:31:51Z (`hharness`). Every crate's `repository`/`homepage` is `https://github.com/SteveVitali/MetaHarness`, the old repository name. The `.cargo_vcs_info.json` in the published tarballs names commit `eb7611d8` (PR #205, the description-length fix), not tag `v0.1.0` (`d1325a63`); the two differ by 5 manifest lines. The new member `hharness-runner` and the 5 `publish = false` crates return 404. docs.rs reports `doc_status: true` for 47/49; the two bin-only crates, `hharness-kernel` and `hharness-codegen`, are `false`.
Status: VERIFIED
Evidence kind: crates.io/docs.rs API read
Evidence:
- `GET https://crates.io/api/v1/crates/<name>` for all 55 workspace package names, sent 1.1 s apart with a descriptive User-Agent, 2026-11-29T19:19:05Z–19:20:13Z: 49 × 200, 6 × 404 (`hharness-runner`, `hharness-plugin-fixture`, `hharness-tracker-fixture`, `hharness-compact-evict-oldest`, `hharness-memory-store`, `hharness-github-issues`). Download counts ranged from 11 (`hharness`, `hharness-kernel`, `hharness-codegen`) to 357 (`hharness-wire`).
- `https://static.crates.io/crates/<n>/<n>-0.1.0.crate` for `hharness-cli`, `hharness-kernel` and `hharness` (19:21Z): `.cargo_vcs_info.json` `"sha1": "eb7611d852541675994c7f4fd5b8cc983fc9f11a"` with `path_in_vcs` set to each crate directory. `git diff --stat v0.1.0 eb7611d8 -- crates Cargo.toml` shows 5 files with 5 insertions and 5 deletions (descriptions).
- The `hharness-cli-0.1.0.crate` file list contains no `LICENSE*` file; package metadata gives only the `MIT OR Apache-2.0` expression and the root `README.md` (`readme = "../../README.md"`).
- `https://docs.rs/crate/<n>/0.1.0/status.json` for all 49 (19:29Z–19:30Z).
- The [launch record](../build/reports/2026-10-28-launch-record.md) gives the publish narrative: about 5.5 h, wait-and-retry against crates.io's new-crate limit.

Retrieved: 2026-11-29T19:19Z–19:30Z
Implication for the spec: v0.2.0 publishes 49 updates and 1 new crate (`hharness-runner`). Under the crates.io limits (F13) that is minutes, not hours. The crate metadata `repository`/`homepage` should move to `SteveVitali/HarnessHarness` before publishing; the old URL appears to redirect (F17), but that was not verified for crates.io links. Consider packaging licence texts in each crate (operator and legal decision; see F16). Because every crate's page renders the root README, the C3 README rewrite becomes every crate's crates.io page at v0.2.0.
Outline delta: CORRECTS OL-18 / audit D6 "49-crate set": the publish set is now **50** (49 published plus `hharness-runner`). EXTENDS with the tag/vcs mismatch and the stale repository URL.
Limitations: Crate ownership and owners were not queried. `cargo install hharness-cli`/`hharness-kernel` from crates.io was not executed (UNVERIFIED that the published pair installs and connects).

### F11 — Publish tooling: the publish set and order derive cleanly, but phase 3 stops a re-publish; the metadata checker enforces the version bump on 419 path deps
Claim: `scripts/publish-order.sh --check-only --no-availability-check` at `844f199d` derives 50 publishable crates, 5 `publish = false`, and a 50-step topological order (`hharness-tls` first, `hharness` last). Phase 3 treats any HTTP 200 as `TAKEN` and exits 3, so a default run stops on every crate this project already owns. `MAINTAINING.md` acknowledges this. `scripts/check-publish-metadata.sh` passes at 0.1.0 and requires every normal/build path dependency's `req` to equal the workspace version.
Status: VERIFIED
Evidence kind: recorded execution + source inspection
Evidence: The run (19:19Z, scratch worktree, `TMPDIR=/tmp/hh-D1`) printed "50 publishable crates, 5 publish=false (ADR-0380 (a) set)" and the order list (position 44 `hharness-runner`, 50 `hharness`). [`scripts/publish-order.sh`](../../scripts/publish-order.sh) L152–193 (L181 `200) verdict=TAKEN` → exit 3). L174 sends the User-Agent URL `https://github.com/SteveVitali/MetaHarness`, the stale repository name. L200–202 run `cargo publish --workspace --dry-run`. [MAINTAINING.md](../../MAINTAINING.md) L48–52: "The name-availability check currently treats any existing crate as taken, including one already owned by this project." [`scripts/check-publish-metadata.sh`](../../scripts/check-publish-metadata.sh) L18–23 and L93–104 (dependency `req` ∈ {`^V`, `V`, `=V`}). The run at 19:27Z gave `OK — 50 publishable crates … at v0.1.0/rust 1.94`. Manifests: `version.workspace = true` everywhere; `[workspace.package] version = "0.1.0"` in [Cargo.toml](../../Cargo.toml); there are **423** occurrences of `version = "0.1.0"` across **53** crate manifests, 419 of them single-line `path = "../…", version = "0.1.0"` dependencies. A metadata scan found no publishable crate with a normal/build dependency on a `publish = false` crate, and no `include_str!`/`include_bytes!` reaching outside a crate directory (`../..` in `crates/*/src`: 0 hits). The largest crate directory is `hh-env` at 4.0 MB of tracked bytes, under crates.io's 10 MB limit before compression.
Retrieved: 2026-11-29T19:19Z–19:33Z
Implication for the spec: The v0.2.0 bump is a coordinated edit of 1 workspace line plus about 419 dependency `req`s (`^0.1.0` does not match `0.2.0`), guarded by `check-publish-metadata.sh`. `publish-order.sh` needs an ownership-aware mode: "already ours at an older version" passes, "taken by someone else" or "this version already exists" stops. Without it the documented dry run cannot complete phase 3 on a re-release. D2 should list `cargo publish --workspace --dry-run` at the bumped version as a required pre-check.
Outline delta: EXTENDS OL-18.
Limitations: `cargo publish --workspace --dry-run` (phase 4) was not executed, because it packages and verifies all 50 crates, a long build. The bumped-version dry run is UNVERIFIED.

### F12 — Changes since `v0.1.0`: the boundary schema changed and a public field was added, so 0.2.0 (breaking in 0.x) is the correct semver step
Claim: `v0.1.0..HEAD` spans 1,010 commits (151 merges). Under `crates/` it touches 563 files (+248,677/−1,803). 33 of the 55 crate directories changed and 22 did not. The only new crate is `hh-runner` (`hharness-runner`). The `hh-embed/1` schema hash changed, and `hharness-embed-schema`'s public `OpenSessionParams` gained a public field `exec: Option<ExecArmDecl>` without `#[non_exhaustive]`, which is a breaking Rust API change. Cargo treats 0.1→0.2 as breaking and 0.1.x as compatible.
Status: VERIFIED for the diff facts; the semver judgement is inference on top of them
Evidence kind: source inspection (git)
Evidence: `git rev-list --count v0.1.0..HEAD` gives 1010, of which 151 are merges. Per-crate `git diff --shortstat`:
- Largest changes: `hh-env` (84 files, +72,914), `hh-runner` (150 files, +72,401, new), `hh-eval` (+26,085), `hh-embed` (+13,617), `hh-analysis` (+8,784), `hh-lab` (+8,729), `hh-hosting` (+8,602), `hharness` (tests, +7,704), `hh-bundle` (+7,283).
- `hh-cli`: 3 files, +264/−35.
- Unchanged: `hh-acp`, `hh-codegen`, `hh-containment`, `hh-fleet`, `hh-fleet-adapter`, `hh-identity`, `hh-kernel`, `hh-mcp-lab`, `hh-provenance`, `hh-plugin`, `hh-subagent`, `hh-telemetry`, `hh-tls`, and the 5 `publish = false` crates (plus others).
- `git diff --name-status v0.1.0..HEAD -- 'crates/*/Cargo.toml' | grep ^A` → `crates/hh-runner/Cargo.toml` only. `git show v0.1.0:Cargo.toml` lists 54 members; now there are 55. [crates/AGENTS.md](../../crates/AGENTS.md) still says "The 54 workspace members".
- `EXPECTED_SCHEMA_HASH` in `crates/hh-embed-client-generated/src/generated.rs` L19–20: `sha256:26a5d76a…` at `v0.1.0`, `sha256:c303b342…` at `844f199d`. Commit `2b4a5684` (R6.38, #349) changed the schema.
- `crates/hh-embed-schema/src/types.rs` L1076 `pub struct OpenSessionParams` with the new `pub exec: Option<ExecArmDecl>`. The crate has 0 `non_exhaustive` attributes.
- The `hh` CLI sends `schema_hash: Some(EXPECTED_SCHEMA_HASH)` in `hello` (`boundary.rs` L101–113).

Retrieved: 2026-11-29T19:31Z–19:36Z
Implication for the spec: The release should be `0.2.0` across the workspace, not `0.1.1`. Mixing a 0.1.0 `hh` with a 0.2.0 kernel presents a different schema hash. The kernel's negotiation is expected to refuse, which is why archives keep the binaries together. The CHANGELOG should state that mixed versions are unsupported.
Outline delta: CONFIRMS OL-18 (v0.2.0). EXTENDS it with the reason: schema hash plus public API break.
Limitations: The cross-version `hello` refusal was not executed; it is inferred from the CLI's `hello` sending `schema_hash` and the kernel-side negotiation, which was not executed. A full public-API diff (cargo-semver-checks) was not run, and that tool is not admitted.

### F13 — v0.2.0 version bump: risks from hard-coded `0.1.0` literals, and the rate-limit arithmetic
Claim: Bumping the workspace version changes `KERNEL_VERSION_ID` (`concat!("hh-kernel/", CARGO_PKG_VERSION)`), the CLI's `hh-cli/<ver>` and `ClientDescriptor.version`. Meanwhile 63 test, fixture or script files and several `src` sites hard-code `"hh-kernel/0.1.0"`. Under crates.io's limits (new versions: burst 30, then 1/min; new crates: burst 5, then 1 per 10 min), 50 crates would take about 20 minutes plus build/verify time, compared with about 5.5 h for v0.1.0.
Status: PARTIALLY VERIFIED (literal counts and the limits are verified; the test outcome after a bump is UNVERIFIED)
Evidence kind: source inspection + web primary source
Evidence: `crates/hh-kernel/src/main.rs` L24 (`KERNEL_VERSION_ID`) and L119 (`CARGO_PKG_VERSION`); `cli.rs` L1008 and L2980 (`concat!("hh-cli/", env!("CARGO_PKG_VERSION"))`). `grep -rln 'hh-kernel/0\.1\.0\|hh-cli/0\.1\.0'` over `crates scripts clients schema foreign plugins` gives 63 files, mostly `crates/hh-embed/tests/*`, `crates/hh-mcp-lab/tests/*`, and `src` sites in `hh-embed/src/service.rs` L2592 (test module), `durability_ops.rs` L1074, `bin/hh_l1_drive.rs` L790/L1285, and `hharness/src/{composed.rs L174, examples.rs L961/L2642}`. These construct test identities and are not derived from the package version. There are 0 `0.1.0` literals in `schema/*.json`, `clients/ts/hh-embed.ts` and `generated.rs`. Rate limits: [crates.io Publishing Rate Limits](https://crates.io/docs/rate-limits) (retrieved 2026-11-29T19:32Z): "For new versions of existing crates, allow a burst of 30 … with a rate limit of 1 crate per minute after that burst"; for new crates, "a burst of 5 … 1 crate every 10 minutes".
Retrieved: 2026-11-29T19:32Z–19:36Z
Implication for the spec: The bump ticket should include a scratch-worktree run of the workspace suite at `0.2.0`. A test that compares a hard-coded `"0.1.0"` with the running binary's version, or a committed record embedding the kernel version, may fail. `doctor` already checks the negotiated label against the binary (ADR-0332), so a mismatch must be fixed, never suppressed. The publish step should expect about 1/min pacing after 30 crates. This is the operator's credentialed act (Q-L8).
Outline delta: EXTENDS OL-18.
Limitations: The bump was not trialled, and the blast radius on tests and committed records is unknown.

### F14 — Binaries: 44 bin targets now, 24 added since `v0.1.0`; the experiment apparatus is built from source at a commit, not taken from release archives
Claim: The workspace has 44 bin targets. Since `v0.1.0` it gained 24 bin sources: `hh-runner` with 18 `fp_*`/`p4*` emitters and `hh_w1`, `hh-model-proxy`, `hh-cell-relay`, `hh-egress-mediator`, `hh_l1_drive` and `fp_select`. The committed GCE window setup builds its window binaries from source with `cargo build --release` on the VM. `hh-cell-relay` must be a static musl build because it runs as PID 1 in task images, and its digest is part of the slot identity. The release targets are `-gnu` only.
Status: VERIFIED
Evidence kind: source inspection (cargo metadata + scripts)
Evidence: `cargo metadata --no-deps` at `844f199d` lists bin targets per package. `hharness-runner` has `hh-runner` plus 18 emitters and `hh_w1`; `hharness-helper` has `hh-helper` and `hh-cell-relay`; `hharness-hosting` has `hh-model-proxy`; `hharness-env` has `hh-egress-mediator`; `hharness-embed` has `hh_l1_drive`; `hharness-eval` has `fp_select` and `hh-eval-oracle`. Those plus the rest total 44. Comparing `git ls-tree` bin sources between `v0.1.0` and `HEAD` gives 24 added and 0 removed. [`crates/hh-helper/Cargo.toml`](../../crates/hh-helper/Cargo.toml) L34–40 ("std-only so the `x86_64-unknown-linux-musl` build is statically linked (PID 1 in any task image; its digest lands in the slot identity)"). [`scripts/gce-backend/p4c-setup.sh`](../../scripts/gce-backend/p4c-setup.sh) L118–127 (`cargo build --release -p hharness-runner --bin hh_w1 --bin p4_admissibility`, plus `hh_l1_drive`, `hh-model-proxy`, `hh-helper`) and L35/L44 (musl tools/target). [`scripts/egress-conformance/Dockerfile`](../../scripts/egress-conformance/Dockerfile) L19–29 (relay built `--target <arch>-unknown-linux-musl`). [reference.md](../reference.md) L21–27 lists `hh-runner`, `hh-model-proxy` and `hh-cell-relay` and says "The release archives contain `hh`, `hh-kernel`, and `hh-helper`".
Retrieved: 2026-11-29T19:22Z–19:36Z
Implication for the spec: There is a real choice for D2 and the operator. (a) Keep the archives at the three ADR-0380 binaries; experiment reproduction stays source-at-commit, which matches how the windows actually ran. (b) Add `hh-runner` and `hh-model-proxy` as "experimental apparatus" binaries. (c) Add musl `hh-cell-relay` assets (a new target leg). (b) and (c) amend ADR-0380 (c) by dated ADR. (c) also adds a `musl-tools` and `rustup target` step to `release.yml`, an expanded tool scope to check against the dependency-admission rule. The 18 `fp_*`/`p4*` emitters are record-specific and are poor release-asset candidates. My recommendation (UNVERIFIED design input): option (a) plus a documented "build the apparatus at tag v0.2.0" recipe, because a release asset would not match a window's recorded binary digest unless the window is re-run from that asset.
Outline delta: EXTENDS OL-18 — "binaries contain the experiment apparatus" (audit §1.5) is a choice, not an automatic consequence of cutting v0.2.0.
Limitations: Whether a released `hh-runner` is usable off a GCE host without the setup scripts was not assessed. `cargo publish` packaging of `hharness-runner`'s 19 extra bins was not dry-run.

### F15 — CHANGELOG sources: the CHANGELOG stops at 0.1.0; BUILD_INDEX has 185 rows for rounds 5–7, whose columns drift across rounds
Claim: [`CHANGELOG.md`](../../CHANGELOG.md) (110 lines) has `[Unreleased]`, which holds only 2026-10-27/28 availability notes, and `[0.1.0] — 2026-10-28`. Nothing covers rounds 5–7. [`docs/build/BUILD_INDEX.md`](../build/BUILD_INDEX.md) (540 KB, 378 rows) has 185 rows from R5.1 (seq 169, landed 2026-10-30) through R7.10 (seq 344, 2026-11-28): 153 `ticket`, 16 `gate`, 5 `human`, 5 `capstone`, 3 `docs`, 3 `reconcile`. The header says rows are "appended … at each ticket close … never reconstructed later". The manifest ([`00_MANIFEST.md`](../tickets/00_MANIFEST.md), 260 KB) gives a one-line `scope` per row (truncated with "…") and a per-round scope section.
Status: VERIFIED
Evidence kind: source inspection (bounded reads: header, first 40 rows, last 3 rows, awk field census)
Evidence:
- BUILD_INDEX L1–8 header: `seq | ticket | kind | branch | PR | base | landed | ADRs | deferrals | live verification | evidence`.
- In rounds 6 and 7 the 8th column carries a status narrative (`DONE — …`, `PASSED — …`) instead of ADR IDs. Examples are row seq 342 R7.9 (`PR` = `—`) and seq 344 R7.10 (`[#429](…HarnessHarness/pull/429)`).
- An awk census shows 17 R5–R7 rows with 15–18 fields, caused by unescaped `|` inside cells.
- PR links: 286 → `SteveVitali/HarnessHarness`, 45 → `SteveVitali/MetaHarness` (which `gh api repos/SteveVitali/MetaHarness` resolves to `SteveVitali/HarnessHarness`, a rename redirect).
- Manifest round headings: L362 Round 5 "evidence and adoption", L506 Round 6 "2026-11-07 · experiments first pass", L662 Round 7 "2026-11-20 · §8.x exploration/confirmation second pass". L817–831 give the round scopes. Rows 169–344 cover those rounds; examples are row 169 `R5.1` "Retained supplemental coverage and routing guard" and row 344 `R7.10` "P4-C completion run: …".
- `git log` since `v0.1.0`: 1,010 commits; PRs #204–#431.

Retrieved: 2026-11-29T19:24Z–19:34Z
Implication for the spec: A fabrication-free method exists. Derive candidate entries mechanically from (manifest row → ticket id, round, kind, scope) joined with (BUILD_INDEX row → PR link, landed date, live-verification class). Group them by user-visible surface: CLI/embed boundary changes, new binaries, runner/hosting/egress apparatus, results site, ADRs. Then hand-edit the prose, with every bullet citing its ticket IDs. Rows of kind gate, human, reconcile or docs become a "process records" line, not features. The parser must tolerate the column drift and the in-cell pipes. Spend and evidence classes should be copied verbatim from rows, never summarised upward.
Outline delta: EXTENDS OL-18 — this is the derivation recipe for "CHANGELOG for rounds 5–7 (no fabricated entries)".
Limitations: Only the header, the first 40 rows and the last 3 rows were read in full, plus a field census of all rows. Individual R5–R7 row contents were not reviewed.

### F16 — Licence detection: GitHub says "Other" because `LICENSE-APACHE` is not the Apache-2.0 text; dual-file layout alone does not cause it
Claim: GitHub's licence API selects `LICENSE-APACHE` and reports `{"key":"other","spdx_id":"NOASSERTION"}`. The file's terms differ substantively from the canonical Apache License 2.0: the §4(d), §5, §7, §8 and §9 wording was rewritten, for example §8 "Limitation of Liability. In no event shall Licensor or Contributors be liable…" versus the canonical "In no event and under no legal theory…". `LICENSE-MIT` matches the canonical MIT text apart from whitespace. A control repository with the same two-file layout (`serde-rs/serde`, whose terms section matches canonical Apache 2.0 word for word) is detected as `Apache-2.0`.
Status: VERIFIED
Evidence kind: GitHub API read + text comparison + web primary source
Evidence:
- `gh api repos/SteveVitali/HarnessHarness/license` → `name LICENSE-APACHE`, `path LICENSE-APACHE`, `license.key other`, `spdx_id NOASSERTION` (19:20Z). `gh repo view … licenseInfo` → `{"key":"other","name":"Other"}`. The community profile links `license` to `LICENSE-APACHE`.
- Comparing [`LICENSE-APACHE`](../../LICENSE-APACHE) (193 lines; last changed in `e9893366`, "L4.1: OSS repo files + dual licensing …", 2026-10-22) with `https://www.apache.org/licenses/LICENSE-2.0.txt` (fetched 19:20:51Z) up to "END OF TERMS AND CONDITIONS": **220** word-level diff lines. The same comparison for `serde-rs/serde` `LICENSE-APACHE` gives **0**; serde omits the appendix. `gh api repos/serde-rs/serde/license` → `{"path":"LICENSE-APACHE","license":"Apache-2.0"}` (19:21:27Z).
- `LICENSE-MIT` against choosealicense `mit.txt` with year/name filled: identical modulo leading whitespace (19:21:05Z).
- Licensee `lib/licensee/projects/project.rb` (main branch, fetched 19:21:11Z) L26–34 returns `other` when more than one licence matches. GitHub docs, [Licensing a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) (retrieved 19:22Z): Licensee "compares the repository's LICENSE file to a short list of known licenses", and a repo "may contain multiple licenses or other complexity".
- The serde control shows that GitHub's repository endpoint reports a single file's match, so the decisive fact here is the non-canonical text.

Retrieved: 2026-11-29T19:20Z–19:22Z
Implication for the spec: This is a legal-text defect, not just cosmetics. The repository and the 0.1.0 crates declare `MIT OR Apache-2.0`, but the committed Apache file is a modified licence. The fix is to replace `LICENSE-APACHE` with the verbatim Apache-2.0 text, which is an operator and legal decision and should be routed to E1. A further `LICENSE` notice file is not needed for detection and could itself be scored as "Other". `scripts/gen-third-party-notices.sh` L134 names both files and no checker pins their contents (grep of `scripts/`, `deny.toml`, `.github/`), but D2 should re-run `check-living-docs.sh` after the change.
Outline delta: CORRECTS OL-19 / audit §1.5 — the root cause is the altered Apache text, not the unrecognised dual-file naming. The audit's proposed top-level `LICENSE` is unnecessary and possibly counter-productive.
Limitations: Only the root files were compared. Whether any file headers or `THIRD_PARTY_NOTICES.md` quote the altered text was not checked. No legal interpretation is offered.

### F17 — GitHub repository settings and community files
Claim: The repository `SteveVitali/HarnessHarness` is PUBLIC.
- `homepageUrl` is the repository URL itself, not the site at `https://stevevitali.github.io/HarnessHarness/`.
- Discussions are off, the wiki is off, Projects are on, Issues are on (0 issues ever; 431 PRs, 0 open).
- `usesCustomOpenGraphImage: false`, so there is no social preview.
- Topics: `agent-evaluation`, `agent-harness`, `harness-engineering`, `rust`, `sandboxing`.
- `deleteBranchOnMerge: false`. Merge, squash and rebase merges are all allowed.
- Ruleset `23836544` "main" is active on `~DEFAULT_BRANCH` (deletion, non_fast_forward, 4 required checks, non-strict). There is no classic branch protection (404).
- Pages builds from a workflow, with HTTPS enforced.
- Private vulnerability reporting is on. Secret scanning and push protection are **disabled**, as are Dependabot security updates.
- 12 labels: the 9 GitHub defaults plus `accessibility`, `dependencies`, `github_actions`; `good first issue` exists with 0 issues.
- Issue forms: `bug_report.yml` (label `bug`), `feature_request.yml` (label `enhancement`), and `config.yml` (blank issues enabled; security contact link).
- Community profile health 100%. Root `CODEOWNERS` is present.
- Release list: one release, "HarnessHarness v0.1.0", published 2026-10-27T15:13:52Z, 5 assets (download counts 0/0/0/0 and 1 for `SHA256SUMS`).
- Remote tags: `v0.1.0` only (annotated `93d8f79c` → `d1325a63`).
- Environments: `github-pages` and `live-verify` (required reviewers).

Status: VERIFIED
Evidence kind: GitHub API read
Evidence: `gh repo view SteveVitali/HarnessHarness --json …` (19:19Z, full JSON recorded in the session); `gh api …/rulesets/23836544`, `…/branches/main/protection` (404), `…/pages`, `…/community/profile`, `…/private-vulnerability-reporting` (`{"enabled":true}`), `gh api repos/… --jq .security_and_analysis` (19:23Z–19:36Z); `gh label list`, `gh release list`/`view v0.1.0`, `gh api search/issues …is:issue` → 0 and `…is:pr` → 431, `git ls-remote --tags origin`; `gh api …/environments`. `diskUsage` is 245,177 KB.
Retrieved: 2026-11-29T19:19Z–19:36Z
Implication for the spec: The agent-with-confirm acts for D2 (Q-L8) are: homepage to the site URL; enable Discussions; upload a social preview (there is no API for the image, so this is a web-UI operator act); add topics; consider `deleteBranchOnMerge: true` going forward; enable secret scanning and push protection (free for public repos; route to E1); seed `good first issue` items. Each needs its exact `gh` command or a recorded UI step plus a confirmation record.
Outline delta: CONFIRMS OL-19 (homepage, Discussions, social preview, topics). EXTENDS it with secret scanning disabled and `deleteBranchOnMerge` false; the latter explains the branch accumulation in F18.
Limitations: The social-preview check relies on `usesCustomOpenGraphImage`. The topics API, Actions settings beyond `allowed_actions: all` / `sha_pinning_required: false`, and Discussions category templates were not otherwise inspected.

### F18 — Branches: 323 remote branches; 315 non-`main` branches are merged by ancestry and 7 are not, of which 6 had merged PRs
Claim: After `git fetch --prune origin` at 19:21:45Z (`origin/main` = `844f199d`), the API and the local remote-tracking refs agree on 323 branches. Only `main` is protected. 316 are ancestors of `origin/main` (315 besides `main`), by prefix `svitali` 202, `codex` 109, `dependabot` 2, `claude` 1, `ci` 1. 7 are not ancestors.
Status: VERIFIED
Evidence kind: git + GitHub API read
Evidence: `gh api repos/SteveVitali/HarnessHarness/branches --paginate` → 323 names; `git branch -r --merged origin/main` → 316, `--no-merged` → 7, with the name sets identical across API and git. The unmerged ones, as `ahead/behind origin/main`, `git cherry` result and PR state:

| branch | ahead/behind | unique commits | PR | note |
|---|---|---|---|---|
| `claude/experiments-spec` | 24/572 | 24 `+` | #292 MERGED | checked out in the worktree `~/MetaHarness-harnessharness-experiments` |
| `codex/harnessharness-epoch5-smoke2` | 1/429 | 1 `-` (equivalent in main) | #398 MERGED | |
| `codex/harnessharness-gate-g28g` | 1/477 | 1 `+` | #385 MERGED | |
| `codex/harnessharness-ledger-chaintip` | 1/569 | 1 `+` | none | |
| `codex/harnessharness-r6.2` | 5/569 | 5 `+` | #295 MERGED | |
| `codex/hh-phase4-display` | 1/17 | 1 `-` | #427 MERGED | |
| `svitali/harnessharness-l4.5` | 1/1112 | 0 (merge commit only) | #191 MERGED | |

Merged remote branches also back live local worktrees: `codex/harnessharness-r6.51` (the shared build worktree), `codex/open-source-docs` and `svitali/relocate-foreign-specs` (`git worktree list`, 19:37Z). The audit's examples `ci-fix-*` and `backup-pre-elide` no longer exist (grep of the API names: 0).
Retrieved: 2026-11-29T19:21Z–19:37Z
Implication for the spec: A deletion list can be generated mechanically: merged by ancestry, minus `main`, minus branches backing an active worktree or an open PR. The 5 unmerged branches with `+` commits need individual operator review, since their commits exist nowhere else on the remote. Deletion is a Q-L8 agent-with-confirm act.
Outline delta: CORRECTS OL-19 / audit §1.5 — the scale is 322 non-`main` branches, not "dozens", and the named examples are gone.
Limitations: `git fetch --prune` removed one stale local remote-tracking ref, `origin/codex/hh-closeout`, whose remote branch had already been deleted. It did not move any local branch, but it is recorded here as a side effect. A deletion list snapshot is not committed in this note; it should be regenerated at the gate.

## Answer and completion assessment

**Question:** What is the ground truth that the CLI first-run fixes, v0.2.0 and the GitHub hygiene must be designed against?

**Settled:**
- *CLI.* Only bare `hh`/`help`/`--help`/`-h` are kernel-free, and they produce a JSON usage error with exit 64 (F1). Every other help placement spawns the kernel first, and `--help` after a verb is silently ignored (F2). Kernel resolution is flag → env → `PATH`. There is no sibling lookup, and paths containing spaces break (F3). A `human` mode exists in the contract but only prefixes JSON (F4). The test suite cannot see `run()` or spawn behaviour. The pins to respect are the `config explain` kernel layers, the `result: ` human prefix used by the TTY tests, the exit-class table and the unknown-command, flag and format errors (F5–F6). The baseline is 95/95 CLI tests passing when the kernel sits at the hard-coded path, and 2 failures under a custom `CARGO_TARGET_DIR` (F5). K-1/K-2/K-3/N-1 allow kernel-free help as terminal chrome, provided it is additive and explicit.
- *Release.* The workflow exists but has never completed end to end, and its notes misstate signing (F9). 49 crates are at 0.1.0, published from `eb7611d8` with a stale repository URL. The publish set is now 50 with `hharness-runner` (F10). The publish script's phase 3 stops a re-release. The bump touches about 419 dependency `req`s, and the metadata checker guards them (F11). Semver points to 0.2.0 (F12). The rate limits make the publish a short operation (F13). Shipping the new apparatus binaries is a design choice that amends ADR-0380, not a default (F14). CHANGELOG entries can be derived without fabrication from the manifest and BUILD_INDEX join (F15).
- *GitHub.* The "Other" licence is caused by a modified Apache text (F16). The settings gaps are confirmed, and secret scanning is off (F17). There are 322 non-`main` branches, 315 of them merged (F18).

**Technical blockers for v0.2.0:** (1) `publish-order.sh` phase 3 needs an ownership-aware mode, or a documented `--no-availability-check` path, before a re-publish dry run can pass; (2) the 419-requirement bump; (3) an unexercised release job (do a dispatch dry run first). None needs a new dependency; T8 holds so far. The licence text is a legal blocker for a launch claim of "MIT OR Apache-2.0". **Acceptable uncertainty for this row:** the post-bump test blast radius (F13), the cross-version refusal (F12), release-build timing, and whether crates.io installs the pair cleanly. Each has a proposed validation below.

## Open questions

1. **Ship apparatus binaries in v0.2.0?** Options (a)/(b)/(c) in F14. Owner: D2, then operator. Affects D2, C3 and ADR-0380 (c). Operator decision: **yes**.
2. **Replace `LICENSE-APACHE` with the verbatim Apache-2.0 text?** This also bears on how the published 0.1.0 crates are described. Owner: E1 (legal) plus operator. Affects D2, E1 and the README licence statement. Operator decision: **yes**.
3. **Non-TTY behaviour of `hh --help`:** a typed JSON help record (`exit_class ok`) or plain text, and whether the exit stays 64 for bare `hh`. Owner: D2. Affects C3 docs and scripts. Operator decision: no (design).
4. **Kernel-discovery representation in `config explain`:** a new layer or under `packaged`, given the pinned test (F3). Owner: D2. Operator decision: no.
5. **Update crate `repository`/`homepage` metadata to `HarnessHarness`, and package licence files per crate, at v0.2.0?** Owner: D2. Affects H1. Operator decision: confirm (it changes registry metadata).
6. **Secret scanning and push protection enablement** (F17). Owner: E1/D2 as a Q-L8 act. Operator decision: **yes** (settings-level).
7. **Disposition of the 5 unmerged branches with unique commits** (F18). Owner: D2 deletion list. Operator decision: **yes**, per branch.

## Spec requirements emitted

| id | requirement (candidate) | rationale / source | OL | acceptance |
|---|---|---|---|---|
| REQ-LD-001 | `hh help`, `hh --help`, `hh -h`, bare `hh`, `hh <noun> --help` and `hh <noun> <verb> --help` are answered before any kernel spawn and print human help covering every dispatched noun. | F1, F2, F4 | OL-17 | A new `hh-cli` test drives `run()` with an unresolvable kernel command and asserts a help outcome and no spawn attempt; it fails on `844f199d`. |
| REQ-LD-002 | `--help` anywhere in argv never executes or partially executes a command. An ignored `--help` is a defect. | F2 (`SWITCHES` L339–347, never read) | OL-17 | A test with an in-process boundary asserts no boundary call when `--help` follows a verb. |
| REQ-LD-003 | The help path's exit class and stdout/stderr channel are specified per TTY/non-TTY. Unknown commands, flags and formats keep `invocation_error`/64 with the typed record. | F5, F6; ADR-0169 D1/D2; K-3 | OL-17 | The existing tests at L557 and L575 stay green; a new TTY/non-TTY help test. |
| REQ-LD-004 | Kernel resolution order is `--kernel-cmd` → `HH_KERNEL_CMD` → `hh-kernel` beside `current_exe()` → `hh-kernel` on `PATH`. A failure is `infrastructure_failure` whose remedy names every location tried. | F3; audit W5-2 | OL-17 | A test with an injectable resolver covers each step and the failure remedy text. |
| REQ-LD-005 | A discovered or configured kernel path is spawned as a single program path. Whitespace splitting is limited to an explicit, documented form or removed, and a path containing a space works. | F3 (`boundary.rs` L129–136; executed failure) | OL-17 | A test spawns a kernel symlinked under a directory containing a space. |
| REQ-LD-006 | `hh config explain` and the `InstrumentRecord` report the resolved kernel command and its source layer. The pinned test `config_explain_renders_layered_precedence` is updated deliberately (additive per K-3). | F3 | OL-17 | The updated test asserts the discovered layer; `instrument_record` asserts the resolved value. |
| REQ-LD-007 | The two spawned-process CLI tests locate `hh-kernel` through Cargo's target directory (honouring `CARGO_TARGET_DIR`) or `CARGO_BIN_EXE`-equivalent wiring, and any build fallback uses package `hharness-kernel`. | F5 (69/71 under a custom target dir; `cargo pkgid hh-kernel` error) | OL-17, OL-24 | `CARGO_TARGET_DIR=/tmp/x cargo test -p hharness-cli` passes with no pre-built kernel at `./target`. |
| REQ-LD-008 | If a richer `human` rendering lands, `json`/`jsonl` output stays byte-identical, `n/a{reason}` renders distinctly (ADR-0169 D2), and the TTY tests' parse of the final result record is preserved or replaced deliberately. | F4, F5 | OL-17 | All 95 current CLI tests pass; a new human-render golden. |
| REQ-LD-009 | `version` and `doctor` honour `--format`, or reject it with a typed `invocation_error`, instead of silently ignoring it. | F4 (`resolve_format(None, …)` at L2974/L2996) | OL-17 | A test asserts `doctor --format json` on a TTY emits bare JSON. |
| REQ-LD-010 | The documented quickstart either keeps the JSON-RPC block or provides a CLI path that reaches `stop_reason: completed` on the offline fixture. A text-prompt `hh run start` on the current fixture is not presented as equivalent. | F7 | OL-13, OL-17 | `check-quickstart.sh` (committed HEAD) green with the chosen block. |
| REQ-LD-011 | The build-time warning in the README and getting-started states a measured range (7.5–10.6 min debug CLI+kernel on an M3 Pro, the higher under load) and leads with release binaries. | F8; audit §1.4 | OL-13, OL-17 | A docs review against this note's recorded runs. |
| REQ-LD-020 | The workspace version is bumped to `0.2.0` in `[workspace.package]`, with every intra-workspace normal/build `path` dependency `req` updated in the same change. `check-publish-metadata.sh` passes at 0.2.0. | F11, F12 | OL-18 | `bash scripts/check-publish-metadata.sh` → `OK … at v0.2.0`. |
| REQ-LD-021 | The bump is validated by the workspace test suite at 0.2.0 in a scratch worktree before tagging. Any hard-coded `0.1.0` identity that fails is fixed at its source; doctor and identity checks are never suppressed (ADR-0332). | F13 | OL-18, OL-24 | Recorded `cargo test --workspace` counts at the bumped commit. |
| REQ-LD-022 | `publish-order.sh` gains an ownership- and version-aware availability mode: owned by this project at an older version passes, otherwise or if the version exists it stops (exit 3). Its self-test covers both, and its User-Agent URL names `HarnessHarness`. | F11; MAINTAINING.md L48–52 | OL-18 | `scripts/ci/test-…` self-test with stubbed answers; a real `--check-only` run passes at 0.2.0. |
| REQ-LD-023 | `cargo publish --workspace --dry-run` over the 50-crate set at 0.2.0 passes on a committed tree before the operator publish. | F11 | OL-18 | Recorded dry-run output. |
| REQ-LD-024 | The publish set is 50 crates, including the new `hharness-runner`. The CHANGELOG, status and docs say 50, not 49, for 0.2.0. | F10, F11 | OL-18 | Grep of the living docs; crates.io API verification of 50 × `0.2.0` after publish. |
| REQ-LD-025 | Crate metadata `repository`/`homepage` point at `https://github.com/SteveVitali/HarnessHarness` (and the site, if chosen) before publishing 0.2.0. | F10 | OL-18, OL-19 | `cargo metadata` check in `check-publish-metadata.sh`. |
| REQ-LD-026 | The crates.io publish is an operator-confirmed act (Q-L8) with a recorded command list, expected pacing (about 1/min after a burst of 30), and per-crate post-verification through the crates.io API, recorded like the v0.1.0 launch record. | F10, F13; launch record | OL-18 | A committed release record listing 50 × 200 with `0.2.0` in `versions[]`. |
| REQ-LD-027 | Before tagging `v0.2.0`, a `workflow_dispatch` dry run of `release.yml` at the release commit succeeds on all 4 targets and is recorded. The tag run's release job is then verified end to end. | F9 (only run failed; fix unexercised) | OL-18 | `gh run view` records for the dispatch and tag runs. |
| REQ-LD-028 | Release notes come from the CHANGELOG section for the version, not a fixed string, and make no "signed" claim unless signing exists (any signing mechanism needs its own ADR). | F9 | OL-18, OL-24 | A grep of `release.yml`; the release body equals the CHANGELOG section. |
| REQ-LD-029 | The v0.2.0 binary set is an explicit decision recorded by a dated ADR amending ADR-0380 (c) if it differs from `hh`, `hh-kernel`, `hh-helper`. Musl `hh-cell-relay` assets, if chosen, add a matching target leg. | F14 | OL-18 | ADR present; `release.yml` staging list equals the ADR set. |
| REQ-LD-030 | `CHANGELOG.md` gains a `[0.2.0] — <UTC date>` section for rounds 5–7. Every bullet is derived from manifest plus BUILD_INDEX rows and cites ticket IDs. Gate, human, reconcile and docs rows are summarised as process records, and evidence classes and spend are copied verbatim. | F15; audit W6-3 | OL-18 | A script or recorded procedure reproduces the candidate bullet list from the two files; a reviewer checks the citations. |
| REQ-LD-031 | The CHANGELOG and getting-started state that mixed-version `hh`/`hh-kernel` pairs are unsupported (schema hash changed since 0.1.0). | F12 | OL-18 | Docs review; optionally a test of a schema-hash mismatch refusal. |
| REQ-LD-032 | `docs/status.md` Availability is updated from crates.io and GitHub API reads at release time. Stale "publication is incomplete" text moves under dated history (coordinate with C1/C3). | F10; audit D-b | OL-14, OL-18 | `check-living-docs.sh`; an API transcript in the release record. |
| REQ-LD-040 | `LICENSE-APACHE` contains the verbatim Apache License 2.0 text, subject to an operator and legal decision recorded with E1. GitHub's licence API then reports a recognised SPDX id. | F16 | OL-19, OL-20 | `gh api repos/…/license` → `spdx_id` not `NOASSERTION`; a word-diff against apache.org text gives 0. |
| REQ-LD-041 | Published crates carry the licence texts (per-crate files or an include rule), unless the operator records otherwise. | F10 (no LICENSE in the 0.1.0 tarball) | OL-19, OL-20 | `cargo package --list -p hharness-cli` shows the licence files. |
| REQ-LD-042 | GitHub settings changes run as agent-with-confirm acts (Q-L8), each with its exact command and a confirmation record: homepage → results site; Discussions enabled; topics added; `deleteBranchOnMerge` decision; secret scanning and push protection enabled. The social preview upload is an operator web-UI step with a recorded result. | F17 | OL-19 | `gh repo view`/`gh api` after-state transcript per act. |
| REQ-LD-043 | The stale-branch deletion list is generated at the gate: remote branches that are ancestors of `origin/main`, minus `main`, minus branches backing an active worktree or open PR. Unmerged branches with unique commits are listed separately for per-branch operator decision. | F18 | OL-19 | The list is regenerated from `git branch -r --merged` and API reads at gate time; a post-deletion branch count. |
| REQ-LD-044 | `good first issue` seeds (8–12) are drafted as text for operator confirmation before any `gh issue create`. Labels reuse the existing set (`good first issue`, `help wanted`, `documentation`, `accessibility`), and any new labels are listed explicitly. | F17 | OL-19 | Draft file reviewed; created issues listed with numbers after confirmation. |
| REQ-LD-045 | `crates/AGENTS.md`'s workspace member count and any doc stating "49" crates or listing release binaries are corrected (55 members, 50 publishable). | F10, F12 | OL-01, OL-18 | `cargo metadata` count matches the docs; a `refresh-repo-docs` pass. |

(Allocated range REQ-LD-001…099; gaps 012–019 and 033–039 are intentionally left unused.)

## Handoff

- **Dependencies resolved:** none were required (wave 1). D2 can proceed: F1–F7 constrain the CLI design, F9–F15 the release plan, and F16–F18 the GitHub acts.
- **Proposed follow-up rows or validations for D2/H1:** (i) a scratch-worktree 0.2.0 bump trial with the workspace suite (REQ-LD-021); (ii) a `cargo publish --workspace --dry-run` at 0.2.0 (REQ-LD-023); (iii) a `release.yml` dispatch dry run (an external act, so an operator gate; REQ-LD-027); (iv) a cross-version `hello` refusal check (F12); (v) `cargo install hharness-cli hharness-kernel` from crates.io into a scratch root, to see whether the registry route is viable for the README.
- **Conflicts with other notes and the brief:** the brief's audit §1.5 attributes "Other" to dual files (F16 corrects this); it calls the stale branches "dozens" and names examples that no longer exist (F18 corrects this); it says `HH_KERNEL_CMD` is "always required" (F3 corrects this). The audit's D6 "49-crate set" is now 50 (F10). These need to reach E1 (licence text, secret scanning) and C1/C3 (the README crate page, build-time wording, quickstart constraint F7).
- **Capability or portfolio disposition changes:** none claimed. No evidence class is raised by this note; every execution here is local and offline, and the crates.io and GitHub reads are public read-only API calls.
- **Actions taken outside the note:** these were read-only or scratch-only, but some had local side effects.
  - `git fetch --prune origin` updated the shared remote-tracking refs and pruned `origin/codex/hh-closeout`, whose remote branch was already deleted. No local branch moved.
  - A scratch worktree `/tmp/hh-D1/wt` was created and removed with `git worktree remove`. Scratch artifacts remain under `/tmp/hh-D1/`: the target dir, logs, API JSON and crate tarballs.
  - No repository file other than this note was written.
