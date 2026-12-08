## What is missing

When `hh` starts the kernel, the kernel's stderr is discarded ([crates/hh-cli/src/boundary.rs line 172](https://github.com/SteveVitali/HarnessHarness/blob/694dccd7be3c5242b5fbcabd6b1c9ae205dd44ec/crates/hh-cli/src/boundary.rs#L172): `.stderr(Stdio::null())`), so kernel diagnostics are lost when something goes wrong.

## What to do

Add an opt-in environment variable, for example `HH_KERNEL_STDERR=inherit` or `HH_KERNEL_STDERR=<path>`, that passes the kernel's stderr through or appends it to a file. With the variable unset nothing changes.

## How we will know it works

- A test proves the default is unchanged: with the variable unset, the kernel's stderr is not visible.
- A test proves each opt-in form: the kernel's stderr appears on the CLI's stderr, or in the named file.

## Where it lands

Lane: **CLI or run/receipt mismatch** in [Where a contribution lands](https://github.com/SteveVitali/HarnessHarness/blob/main/CONTRIBUTING.md#where-a-contribution-lands) (owning area `crates/hh-cli`). The PR runs `cargo test -p hharness-cli` plus the new tests, which fail without the change.
