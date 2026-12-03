# Documentation assets

This directory holds the images that the reader documentation shows. It is
for anyone adding or changing a figure: it says what may live here, where
each figure's source is kept and which checks apply. The rules come from
rule 10 of the [documentation style guide](../style.md).

## What lives here

| Kind | Where | Source of truth | How it changes |
|---|---|---|---|
| Hand-drawn figure (for example the README hero and the ledger hash-chain figure) | `docs/assets/<name>-light.svg` and `docs/assets/<name>-dark.svg` | The SVG pair itself; a note per figure in the table below | Edit both halves in the same commit and screenshot the GitHub render in both themes in the ticket's run record |
| Data figure | `docs/assets/generated/` | The committed site data, through `python3 scripts/site/build.py --export-figures` | Regenerate; never hand-edit. R8.20 commits the export and adds its drift check |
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

## Figure notes

One row per hand-drawn figure: what it shows, the recorded facts it is drawn
from, and the page that uses it. There are no hand-drawn figures yet.

| Figure | Shows | Drawn from | Used on |
|---|---|---|---|
