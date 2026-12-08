# ADR-0483: Checkers remove their temp files, and CI runs every script command under one private-TMPDIR check (R8.24a)

- **Status:** Proposed — agent-made engineering inside the R8.24a contract and the operator rulings of 2026-12-08T13:41:19Z ("Insert a fix row now (Recommended)", pre-authorization) and 2026-12-08T16:02:08Z ("Yes, honour --out (Recommended)", Q1). Submitted for the operator's acknowledgement.
- **Date:** 2026-12-08
- **Ticket:** R8.24a (manifest 372a, checker temp-file cleanup)
- **Requirement ids:** none owned (the contract owns no `REQ-L` id); binding clauses RI-04…RI-09, RI-15, RI-16, REQ-LH-025, REQ-LH-028, REQ-LH-032; preserves REQ-LE-115…124 (ADR-0465), REQ-LD-120…139 (ADR-0459) and ADR-0380 (d) apart from L1's `--out` handling
- **Spec:** `docs/launch-spec.md` §7.6.1, §7.7, §7.10; contract `docs/tickets/372a_R8.24a__checker-temp-cleanup.md`; planning record `docs/build/planning/2026-12-08_R8.24a-insert-review.md`; root `AGENTS.md` gotcha 11; ADR-0362
- **Rung (ADR-0024 obligation):** an explicit non-contract note — repository tooling (shell and Python, stdlib and POSIX tools), CI wiring and test batteries; no `hh-embed/1`, kernel or Rust contract change.

## Context

The host disk fell to 0.14 GB about 2026-12-08T09:45Z. R8.24 measured, with a private `TMPDIR` per CI command, that several checkers and test batteries never remove their temp files or clones. The R8.24a re-measurement (run ledger `docs/build/runs/R8.24a.md`, § Re-measurement) confirmed the eight leakers the contract names (L1–L8). The static read and the fresh-context review found three more, all in commands CI runs after the `Build` step:
- L9: `scripts/gce-backend/test_p4c_main_driver.py` takes `tempfile.TemporaryDirectory().name`. The directory is deleted at once, then recreated by the test's own `makedirs`, and nothing removes it.
- L10: `scripts/run-examples.sh` runs the `r5_29` and `r5_45` crate batteries, whose `temp_dir()` directories are cleared before use but never after.
- L11: `scripts/xcheck-foreign.sh` runs `hh-xcheck selfcheck`, which keeps its plugin-manifest store in `temp_dir()` for the life of the process ("cleaned by the OS").

It also found that macOS `/usr/bin/mktemp` called with no template ignores `TMPDIR` (it uses `_CS_DARWIN_USER_TEMP_DIR`), while GNU `mktemp` on the ubuntu runner honours it. A private-`TMPDIR` check therefore sees every temp site on Linux, but on macOS only the sites with an explicit `${TMPDIR:-/tmp}/…` template or Python `tempfile`. The insert-time measurement ran on macOS without allowing for this; the R8.24a measurement used a GNU-semantics `mktemp` shim (scratch only, never committed) so that macOS saw what the ubuntu runner sees.

## Decision

1. **Every checker removes what it creates** on every exit path its runtime already unwinds: a bash `EXIT` trap (success, a failing verdict, a usage error, a `set -e` abort, SIGINT), and in Python `try/finally`, `atexit`, `TemporaryDirectory` or `unittest` `addCleanup` (normal return, `sys.exit`, an exception, `KeyboardInterrupt`). No new signal handler is added.
   - L1 `check-claims-trace.sh --head`: the Python no longer replaces the shell in `--head` mode; its exit code is captured and the script exits with it, so the `EXIT` trap removes the clone. Work mode still `exec`s.
   - L2 `check-site.sh`: `atexit.register(shutil.rmtree, tmp, True)` right after the `mkdtemp`, which covers every `sys.exit` in the 2,400-line heredoc without restructuring it. A caller-built `SITE_DIR` is never under `tmp` and is never removed.
   - L3 `test-check-site.sh`: the `hh-pub-` build is made under the battery's trapped `$TMP`.
   - L4 four site batteries, L8 two gce-backend batteries and L9 the p4c driver battery: `TemporaryDirectory` spanning the legs, or `addCleanup` after each `mkdtemp`/`mkstemp`. No test logic changes.
   - L5 `publish-order.sh`: the exit trap also removes `"$DERIVE_FILE.order"`, so every `exit 5` of `--publish` removes it.
   - L6 `check-docsrs.sh`: a crate's log is removed as soon as the crate documents clean, and the exit trap removes the log of a crate still being documented when the script is interrupted.
   - L10 `run-examples.sh` and L11 `xcheck-foreign.sh`: the script points `TMPDIR` into its own trapped scratch before it runs the Rust battery or binary, so the trap removes what they leave. The Rust code is unchanged (out of scope).
   - L7 the supplement guard: the guard passes the stock checker `--json <path>` inside a `TemporaryDirectory` it owns and reads the report from there; the stock checker is unchanged, and so are the guard's verdict, route, output and `guard_version` (1.3.0).
2. **The only retained temp file is a failure artifact the output names:** the log of a crate that fails `check-docsrs.sh`, at exactly the path its FAIL line prints. Under the CI helper that path is inside the private directory, which the helper removes when the step's command ends; the FAIL line's `tail -20` in the step log is what CI keeps. A local run keeps the file.
3. **One assertion form (CC1):** `scripts/ci/lib-temp-hygiene.sh`. `run <label> <cmd…>` makes a private directory under `$TMPDIR` (or `/tmp`), runs the command with `TMPDIR` set to it, lists what is left with sizes, removes only that directory, and exits with the command's code, or 3 when the command passed but left something. Sourced, `temp_hygiene_observe` sets `TH_RC` and `TH_LEFT` for a battery's seeded legs, which always observe the leaker from outside. The helper contains no `docs/` or `research/` literal, because gated steps read it (the readers scan).
4. **CI wraps the script commands in place.** Every `bash`/`python3` script command line of `ci.yml` runs under the helper where it already runs, in both-mode and gated steps alike, and nothing runs twice; each step keeps its `ci-mode` comment or `if:`. The site-test loop wraps each battery. `scripts/ci/test-check-docsrs.sh` (L6's leg) joins the `CI scripts self-test` step.
5. **Left unwrapped, with the reason:**
   - `fast-path.sh decide` in `id: path`: its output is parsed, and its `|| decide_out=full` fallback would turn a leak failure into a silent full run. It needs the GitHub API, so it was not measured locally.
   - `cargo`, `rustup`, `git`, `gitleaks`, `curl`, `sed` and `tar` lines: they are not repository script commands.
6. **L1's `--out` (Q1, operator 2026-12-08T16:02:08Z).** In `--head` mode a caller's `--out` is honoured; without it, the record lands in the caller's `docs/build/reports/launch/` as before. Work mode is unchanged.

## Consequences

- On the ubuntu leg, CI fails any script command that leaves a file or directory in its `TMPDIR`, and names it with its size. On the macOS leg, it catches only the explicit-template and Python sites; a bare `mktemp` there writes to the per-user temp directory, where the helper cannot see it.
- L3's "changelog/archive fixture wrong (site: …)" diagnostic still names a directory that exists when it prints: the `hh-pub-` build now lives under the battery's `$TMP`, which is removed only when the battery exits.
- With `TMPDIR` unset, `check-docsrs.sh` still writes its fixed `/tmp/hh-docsrs-<crate>.log` names. Clean crates' logs are now removed, and a failing crate's log is overwritten by the next run, as before.
- The helper costs one `mktemp`, one `find` and one `rm -rf` per command.
- Some temp sites leak but are not reached from CI. `live-verify.sh` live legs make `mktemp` files outside their trapped directory, `egress-conformance/run.sh` uses a literal `/tmp` template, and `live-github.sh` never removes the `GH_DIR` it makes itself. These were recorded at R8.24a and not changed.

## Alternatives considered

- **An aggregate step that re-runs the leaking batteries.** Rejected (insert review M4): it would re-run a 13-minute battery and cover only a fixed list.
- **A Python-side self-check in each battery.** Rejected (review M3, CC1): it would be a second leftover-listing scheme, and a battery cannot observe its own leak.
- **Sweeping a shared temp directory by name pattern or age.** Rejected: other sessions keep files there, and the operator declined bulk deletion.
- **Signal handlers so that SIGTERM also cleans up.** Rejected: the contract allows none, and the runtimes already unwind on SIGINT.
- **Putting a GNU-semantics `mktemp` shim on the macOS leg.** Rejected for now: it would change the scripts' runtime environment in CI. The ubuntu leg already sees every site.

## Revisit trigger

Reopen when a CI step must keep a temp artifact across steps (it needs a declared exception here), when a new CI command cannot run under the helper, when the macOS runner's `mktemp` honours `TMPDIR` (the macOS note then lapses), or when a live-only script listed under Consequences joins CI.
