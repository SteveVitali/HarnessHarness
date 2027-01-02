# ADR-0522: Rust tests hold their temporary directories in a guard — `tempfile` in hh-varhost, one small guard per crate elsewhere

- **Status:** Proposed — carries out GATE-G56 (GATE DECISIONS 2027-01-02T03:17:04Z; item 3 is option (a)). The rest is agent-made engineering inside R10.2's contract. An agent wrote this record and does not sign.
- **Date:** 2027-01-02
- **Ticket:** R10.2 (manifest 429)
- **Requirement ids:** none owned. DF row: DF-CAP9.1-5.
- **Spec:** `docs/tickets/429_R10.2__rust-temp-dirs.md` deliverables 2–6; ADR-0516 decision 1 (test crates in different packages don't share a module); ADR-0483 (the private-TMPDIR check); CC1.
- **Rung (ADR-0024 obligation):** an explicit non-contract note — test code under `crates/*/tests/` only; no product code, no `hh-embed/1` schema, kernel or default changes.

## Context

DF-CAP9.1-5 lists 23 Rust test files that make a path under the system temp dir and, by a source read, never remove it. GATE-G56 scheduled them as R10.2. Two need no change: `crates/hh-varhost/tests/protocol.rs` only names a path, and `crates/hh-mcp-lab/tests/r4_7a_live.rs` passes two state files from one live leg to the next. The other 21 are in six crates.

Three of the 21 do remove their file, but only as their last step, so they leave it when the test fails: `r4_5c.rs` in hh-tls, and `r4_4.rs` and `r4_4b.rs` in hh-xcheck. Cleanup at the end of a test isn't enough; it has to happen while a panic unwinds too.

Two facts limit the form. `tempfile` is admitted for hh-varhost's tests only, and widening a dependency needs its own decision. Test crates in different packages can't share a module.

## Decision

1. **hh-varhost uses `tempfile::TempDir`,** already its dev-dependency and already used in five of the ten files.
2. **hh-hosting, hh-kernel, hh-xcheck, hh-hir and hh-tls each have one `TempDirGuard`.** It makes a unique directory (tag, process id, counter) under the system temp dir, hands out its path, and removes the directory on drop. In the first three it is the module `tests/temp_dir_guard/mod.rs`; in the other two, where one file uses it, it is in that file. Each copy's doc comment names the other four. Each crate has a test that fails if the `Drop` is removed.
3. **The guard drops last.** A helper that returns a path returns the guard too, and the guard comes first in the tuple or last in a struct, because Rust drops local bindings in reverse order and struct fields in order. It is bound before the sessions, proxies, stores and child processes that use the directory, and never to a bare `_`, which would drop it at once.
4. **One directory per call in hh-hir.** `tmp()` returned files in one directory shared by the whole process. Each file now has its own directory, so one test can't remove another's.
5. **One test also stops its child process.** `control_channel_over_the_binary` in `r6_10.rs` holds the spawned `hh-model-proxy` in a small `KillOnDrop`, because the proxy doesn't exit when its stdin closes. A panicking test used to leave it running.
6. **The kernel tests pass a path inside the guarded directory** as the store root, so the kernel still creates the root itself, as before.

## Consequences

- The 21 files clean up when a test passes and when it fails.
- A process that is killed or aborts still leaves its directory. The guard removes an old one only if it gets the same name again.
- A removal that fails is silent, as with `tempfile`. The private-TMPDIR check is what would show it.
- There are five copies of about 25 lines to keep in step.
- hh-varhost's directories lose their `vh-…` names. Nothing in `scripts/` or `.github/` refers to those names.
- The Rust tests outside these files still leave temporary directories. That claim stays withheld under `DF-R10.2-1`.
- A child process can outlive a panicking test, and the guard then removes the directory under it. With a forced panic while the child ran, the kernel in `codegen_round_trip.rs` was gone when the test process had ended, in 5 of 5 runs. `hh-model-proxy` was still running in 10 of 10, until it was stopped by hand; with decision 5 it was gone in 10 of 10. No run left a directory.

## Alternatives considered

- *`tempfile` in all six crates.* Rejected: five more crates would take a dependency for about 25 lines of test code, and the root `AGENTS.md` admits it for hh-varhost only.
- *One module shared through `#[path]`.* Rejected by ADR-0516: no precedent in the tree, it breaks package isolation, and it ships broken test paths in published crates.
- *A workspace crate for test helpers.* Rejected: a new package, and a dev-dependency in five crates, for one type.
- *Cleanup at the end of each test.* Rejected: it is what the three files above did, and a failing test skips it.
- *Clearing before use,* as some hh-env helpers do. Rejected: the last run's directory always stays.

## Revisit trigger

Reopen this ADR if a sixth crate outside hh-varhost needs the guard, if `tempfile` is admitted for a second crate, or if `DF-R10.2-1` is scheduled.
