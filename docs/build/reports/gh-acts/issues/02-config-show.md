## What is missing

The CLI spec lists `config show/explain` ([spec/sections/07-surfaces.md line 63](https://github.com/SteveVitali/HarnessHarness/blob/694dccd7be3c5242b5fbcabd6b1c9ae205dd44ec/spec/sections/07-surfaces.md#L63)). Only `config explain` exists: one dispatch arm ([crates/hh-cli/src/cli.rs line 1229](https://github.com/SteveVitali/HarnessHarness/blob/694dccd7be3c5242b5fbcabd6b1c9ae205dd44ec/crates/hh-cli/src/cli.rs#L1229)) and one help row ([crates/hh-cli/src/help.rs line 382](https://github.com/SteveVitali/HarnessHarness/blob/694dccd7be3c5242b5fbcabd6b1c9ae205dd44ec/crates/hh-cli/src/help.rs#L382)).

## What to do

Add `hh config show`: the resolved value of each setting without the per-layer explanation, kernel-free like `config explain`.

## How we will know it works

- A test mirroring `config_explain_renders_layered_precedence` checks the resolved values for a layered fixture configuration.
- The help-table completeness tests stay green with the new row.

## Where it lands

Lane: **CLI or run/receipt mismatch** in [Where a contribution lands](https://github.com/SteveVitali/HarnessHarness/blob/main/CONTRIBUTING.md#where-a-contribution-lands) (owning area `crates/hh-cli`). The PR runs `cargo test -p hharness-cli` plus the new test, which fails without the change.
