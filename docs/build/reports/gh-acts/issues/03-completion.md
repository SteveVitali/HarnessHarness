## What is missing

The CLI spec lists `completion` among the program verbs ([spec/sections/07-surfaces.md line 63](https://github.com/SteveVitali/HarnessHarness/blob/694dccd7be3c5242b5fbcabd6b1c9ae205dd44ec/spec/sections/07-surfaces.md#L63)), and it is not implemented. ADR-0458 records that it should be generated from the static `COMMANDS` help table ([docs/adr/ADR-0458-cli-help-discovery.md lines 152–153](https://github.com/SteveVitali/HarnessHarness/blob/694dccd7be3c5242b5fbcabd6b1c9ae205dd44ec/docs/adr/ADR-0458-cli-help-discovery.md#L152-L153)).

## What to do

Add `hh completion <bash|zsh|fish>` that prints a completion script generated from the help table, so a new verb is completed without a second list.

## How we will know it works

- A golden completion script per shell, regenerated from the help table and compared byte for byte.
- A completeness test: every noun and verb in the help table appears in each generated script.

## Where it lands

This is a larger change than a first issue, hence `help wanted`. Start with [Propose a change](https://github.com/SteveVitali/HarnessHarness/blob/main/CONTRIBUTING.md#propose-a-change) to agree the scope (ADR-0458 is the governing decision). Lane: **CLI or run/receipt mismatch** in [Where a contribution lands](https://github.com/SteveVitali/HarnessHarness/blob/main/CONTRIBUTING.md#where-a-contribution-lands); the PR runs `cargo test -p hharness-cli`.
