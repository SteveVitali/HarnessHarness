## What is missing

`hh-kernel version` prints the kernel identity, but `hh-kernel --version` is refused as an unknown subcommand: the argument match has a `version` arm and no `--version` or `-V` arm ([crates/hh-kernel/src/main.rs lines 75 and 92–94](https://github.com/SteveVitali/HarnessHarness/blob/694dccd7be3c5242b5fbcabd6b1c9ae205dd44ec/crates/hh-kernel/src/main.rs#L75-L94)). The `hh` CLI already accepts `--version` and `-V`.

## What to do

Accept `--version` and `-V` as aliases of the `version` subcommand, with the same output.

## How we will know it works

- A test runs `hh-kernel --version` and `hh-kernel -V` and checks that each output is byte-equal to `hh-kernel version` and the exit code is 0.

## Where it lands

Start with [Propose a change](https://github.com/SteveVitali/HarnessHarness/blob/main/CONTRIBUTING.md#propose-a-change) if anything about the output is unclear; the owning area is `crates/hh-kernel`. The PR runs `cargo test -p hharness-kernel` plus the new test, which fails without the change.
