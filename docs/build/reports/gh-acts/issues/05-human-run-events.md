## What is missing

In human output, `hh run events` prints only each event's sequence number and class ([crates/hh-cli/src/cli.rs lines 799–803](https://github.com/SteveVitali/HarnessHarness/blob/694dccd7be3c5242b5fbcabd6b1c9ae205dd44ec/crates/hh-cli/src/cli.rs#L799-L803)). Every other field of the event is left out.

## What to do

Make the human rendering of each event more useful: keep `#seq class` first, then a short summary of the event's main fields, with absent values shown as `n/a`. The `jsonl` output must not change.

## How we will know it works

- A golden test of the human stderr rendering over a fixture run.
- A test that the `jsonl` bytes for the same run are unchanged.

## Where it lands

Lane: **CLI or run/receipt mismatch** in [Where a contribution lands](https://github.com/SteveVitali/HarnessHarness/blob/main/CONTRIBUTING.md#where-a-contribution-lands) (owning area `crates/hh-cli`). The PR runs `cargo test -p hharness-cli` plus the new tests.
