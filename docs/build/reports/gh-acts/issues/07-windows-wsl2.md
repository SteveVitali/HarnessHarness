## What is missing

The getting-started guide says Windows is outside the release target set ([docs/getting-started.md lines 18–19](https://github.com/SteveVitali/HarnessHarness/blob/694dccd7be3c5242b5fbcabd6b1c9ae205dd44ec/docs/getting-started.md#L18-L19)) and says nothing about running HarnessHarness under WSL2.

## What to do

Add a short getting-started section for Windows users: building from source and running the offline quickstart under WSL2 (Ubuntu), with the prerequisites and any differences you found. Report only what you ran.

## How we will know it works

- The new section's commands were run under WSL2, and the PR says which Windows and distribution versions.
- `bash scripts/check-living-docs.sh` and `bash scripts/check-reader-docs.sh` pass, and the links resolve.

## Where it lands

Lane: **Documentation and examples** in [Where a contribution lands](https://github.com/SteveVitali/HarnessHarness/blob/main/CONTRIBUTING.md#where-a-contribution-lands); follow the [documentation style guide](https://github.com/SteveVitali/HarnessHarness/blob/main/docs/style.md).
