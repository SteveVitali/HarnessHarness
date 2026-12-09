# Documentation assets

This directory holds the images that the reader documentation shows. It is
for anyone adding or changing a figure: it says what may live here, where
each figure's source is kept and which checks apply. The rules come from
rule 10 of the [documentation style guide](../style.md).

## What lives here

| Kind | Where | Source of truth | How it changes |
|---|---|---|---|
| Hand-drawn figure (for example the README hero and the ledger hash-chain figure) | `docs/assets/<name>-light.svg` and `docs/assets/<name>-dark.svg` | The SVG pair itself; a note per figure in the table below | Edit both halves in the same commit and screenshot the GitHub render in both themes in the ticket's run record |
| Data figure | `docs/assets/generated/` | The committed site data, through `python3 scripts/site/build.py --export-figures` | Regenerate; never hand-edit. `python3 scripts/site/build.py --check` fails when a file there differs from a fresh export, is missing, or is not an export |
| Flow or sequence diagram | Not here: a fenced Mermaid block in the page that shows it | The page | Edit the block in place |

## Rules every committed SVG meets

`bash scripts/check-reader-docs.sh` (its `diagrams` leg) enforces these for
every `*.svg` under this directory:

- it parses as XML, and its root is `<svg role="img">` with `<title>` and
  `<desc>` children that say what the figure shows;
- it holds no `<script>`, no `<foreignObject>`, no event attribute and no
  reference outside the file (no external `href`, `url()` or `@import`);
- every colour is a `tokens.css` colour of its theme
  (`scripts/site/assets/tokens.css`): the `-light` half uses the light
  palette and the `-dark` half the dark palette;
- it is no larger than 60 KB, and it ships as a light and dark pair.

Review also checks what the script cannot: the figure carries no local
paths, names or other personal data, and its title and description match
what it draws.

A page shows a pair through `<picture>` with a `prefers-color-scheme: dark`
source, an `<img>` fallback and alt text.

## Diagram inventory

The documentation's diagram plan has ten entries. Each row says where the
diagram lives, in which format, and its state.

| Id | Diagram | Where | Format | State |
|---|---|---|---|---|
| G1 | The idea in one picture: a definition with swappable slots, the kernel, the hash-chained ledger, the Lab comparison and results with receipts | `hero-light.svg`, `hero-dark.svg` | hand-drawn SVG pair | Committed. The README's first screen shows it through `<picture>` (dark source, light `<img>` fallback, alt text under 300 characters) since the reader-first rewrite |
| G2 | Mental-model map | [concepts](../concepts.md) | Mermaid flowchart, at most 8 nodes | Committed |
| G3 | Extended component map | [architecture](../architecture.md) | Mermaid flowchart, at most 25 nodes | Committed |
| G4 | One run, step by step, labelled with the recorded event classes | [concepts](../concepts.md) | Mermaid sequence diagram | Committed; each class is checked against the ledger's class table |
| G5 | Ledger hash chain and fenced writer | `ledger-chain-light.svg`, `ledger-chain-dark.svg`, shown on [concepts](../concepts.md) | hand-drawn SVG pair | Committed |
| G6 | Experiment pipeline, with the exploration, selection and confirmation branch | [how experiments work](../how-experiments-work.md) | Mermaid flowchart; stage names shared with the site's Method page | Committed |
| G7 | Documentation map (reader paths) | [documentation map](../README.md#reader-paths) | Mermaid flowchart | Committed |
| G8 | Result figures | `generated/` | SVG pairs exported by the site generator, drift-checked | Three pairs are exported. The shrinkage figure (from exploration to held-out confirmation) is shown on [how experiments work](../how-experiments-work.md) and in the [first-results write-up](../results/YYYY-MM-DD-first-results.md), which also shows the phase-2 success rates with the external board's rows (`rates-p2-external-*`) and the phase-4 spend per attempt (`spend-p4c-*`). The per-task grid is a table on the site, not a chart, so the write-up links it instead of showing an image |
| G9 | Social preview image | the site and the repository settings | owned by the site and the release kit | Not here |
| G10 | Terminal recording of the quickstart | — | — | Deferred: no standard-library tool can produce one that can be checked |

## Figure notes

One row per hand-drawn figure: what it shows, the recorded facts it is drawn
from, and the page that uses it.

| Figure | Shows | Drawn from | Used on |
|---|---|---|---|
| `hero-{light,dark}.svg` | A harness definition with three slots (context policy, control strategy, model port; one being swapped), the kernel's context, decide, act and observe loop, a three-event ledger, the Lab comparing five runs of each of two arms, and a results document with a check mark. No measured values | The [fixture definition](../../clients/ts/fixture-definition.json)'s slots, the local-model example's model port in the README, and the component map in [architecture](../architecture.md) | the README (from its reader-first rewrite) |
| `ledger-chain-{light,dark}.svg` | Three ledger events numbered from 0, each with `seq`, `prev_hash`, `hash` and `lease_generation`, each `prev_hash` equal to the previous event's hash (the first reads genesis), a takeover that raises the lease generation, and a stale writer's append refused | The event fields `seq`, `prev_hash`, `hash` and `lease_generation` recorded by every ledger event; the first event is `seq` 0 and the first lease is generation 1 (`crates/hh-ledger/src/store.rs`); the fenced-writer rule in `crates/hh-ledger` | [concepts](../concepts.md#the-ledger-and-receipts) |
