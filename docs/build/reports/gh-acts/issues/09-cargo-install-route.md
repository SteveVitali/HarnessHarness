## What is missing

The getting-started guide offers release archives and a source build, but no `cargo install` route ([docs/getting-started.md lines 250–256](https://github.com/SteveVitali/HarnessHarness/blob/694dccd7be3c5242b5fbcabd6b1c9ae205dd44ec/docs/getting-started.md#L250-L256)). This becomes checkable once the 0.2.0 crates are published.

## What to do

After the 0.2.0 publication, add a `cargo install --locked` route for `hh` and `hh-kernel` to the getting-started guide, with the matched-version note.

## How we will know it works

- A recorded `cargo install --locked` transcript on a clean machine or container, attached to the PR.
- `bash scripts/check-living-docs.sh` and `bash scripts/check-reader-docs.sh` pass.

## Where it lands

Lane: **Documentation and examples** in [Where a contribution lands](https://github.com/SteveVitali/HarnessHarness/blob/main/CONTRIBUTING.md#where-a-contribution-lands). Open this only after the 0.2.0 release is published.
