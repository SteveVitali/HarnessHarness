## What is missing

The CLI spec ratifies `hh approval leases <run_id>` as a CLI verb ([spec/sections/07-surfaces.md line 67](https://github.com/SteveVitali/HarnessHarness/blob/694dccd7be3c5242b5fbcabd6b1c9ae205dd44ec/spec/sections/07-surfaces.md#L67)), and the boundary operation it lowers to, `list_leases`, is stable and dispatched by the service ([crates/hh-embed/src/service.rs line 701](https://github.com/SteveVitali/HarnessHarness/blob/694dccd7be3c5242b5fbcabd6b1c9ae205dd44ec/crates/hh-embed/src/service.rs#L701)). The CLI dispatches only `approval list`, `approval show` and `approval respond` ([crates/hh-cli/src/cli.rs lines 1230–1232](https://github.com/SteveVitali/HarnessHarness/blob/694dccd7be3c5242b5fbcabd6b1c9ae205dd44ec/crates/hh-cli/src/cli.rs#L1230-L1232); help table rows in [crates/hh-cli/src/help.rs lines 160–165](https://github.com/SteveVitali/HarnessHarness/blob/694dccd7be3c5242b5fbcabd6b1c9ae205dd44ec/crates/hh-cli/src/help.rs#L160-L165)).

## What to do

Add `hh approval leases <run_id>`: a help-table row and a dispatch arm that open the run and call `list_leases`, printing the result like the other `approval` verbs.

## How we will know it works

- An in-process test drives `hh approval leases` over a fixture run and checks that its `result:` line is byte-equal to the raw `list_leases` result for the same run.
- The existing help-table completeness tests stay green with the new row.

## Where it lands

Lane: **CLI or run/receipt mismatch** in [Where a contribution lands](https://github.com/SteveVitali/HarnessHarness/blob/main/CONTRIBUTING.md#where-a-contribution-lands) (owning area `crates/hh-cli`). The PR runs `cargo test -p hharness-cli` plus the new test, which fails without the change.
