## What is missing

The README's local-model quickstart passes the whole model slot as one long `--override` JSON argument ([README.md lines 174–184](https://github.com/SteveVitali/HarnessHarness/blob/694dccd7be3c5242b5fbcabd6b1c9ae205dd44ec/README.md#L174-L184)), which is hard to read and easy to mistype.

## What to do

Commit a small harness definition that already selects the OpenAI-compatible local model slot (reading `HH_LOCAL_BASE_URL` and `HH_LOCAL_MODEL` from the environment), and shorten the README block to use it.

## How we will know it works

- The README's marked `quickstart-live` block stays valid for its checker, and `bash scripts/check-quickstart.sh` passes on the committed change.
- The new definition is documented in the getting-started guide's local-model section.

## Where it lands

Lane: **Documentation and examples** in [Where a contribution lands](https://github.com/SteveVitali/HarnessHarness/blob/main/CONTRIBUTING.md#where-a-contribution-lands). The PR runs `check-living-docs.sh`, `check-reader-docs.sh` and the quickstart check.
