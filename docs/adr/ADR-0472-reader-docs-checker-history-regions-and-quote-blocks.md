# ADR-0472: The reader-docs checker — history regions, quote blocks, result blocks and the leg boundaries (R8.19)

- **Status:** Proposed — agent-made engineering inside what the launch spec (canonical v1.0, Q-L74) fixed for R8.19. Submitted for the operator's acknowledgement; it changes nothing the spec fixed.
- **Date:** 2026-12-03
- **Ticket:** R8.19 (manifest 365, reader-docs machinery and current-state docs)
- **Requirement ids:** REQ-LC-018, 020, 021, 203, 204, 216–219, 225, 237, 239–243, 246, 254–258, REQ-LE-014; merged aliases REQ-LC-015, 016, 017, 019, 022, 209; verify leg REQ-LH-023
- **Spec:** `docs/launch-spec.md` §4.1 and §4.3; design note 52 §D2 and §D5 (rules 1–12), F2, F4, F5, F11; note 50 F3, F4, F19; note 55 F15; AR-07
- **Rung (ADR-0024 obligation):** an explicit non-contract note — documentation tooling (Python, stdlib) and living docs; no `hh-embed/1`, kernel or Rust contract change.

## Context

The spec fixes what the reader docs must say and which legs the checker has. It does not fix how a living page carries a dated record that the lexicon and numbers rules would reject, how a §8.8 quote names its source, how the docs read generated sentences, how the commands parser is shared with `check-contributing.sh`, what "first screen" and "first paragraph" mean to a script, or how a spine entry maps to an evidence card.

## Decision

1. **History regions.** `<!-- history:begin -->` … `<!-- history:end -->` marks a dated record inside a living page (§D5 rule 11). The `lexicon`, `jargon`, `numbers` and `commands` legs and the unmarked-statement check skip it. `docs/status.md` holds its `## History` in exactly one region, directly under that heading, with dated H3 headings (§D2); a second region fails, so no region can exempt new text there. The `history` leg compares the region's paragraphs (blocks split on blank lines and headings) with the twelve paragraphs of `844f199d:docs/status.md` L10–38 and L94–209 by sha256, in order, and re-derives the pin from the blob whenever the commit is present. The results index wraps its phase-record table and its GATE-G38 section the same way, because rule 11 keeps results rows as written.
2. **Quote blocks.** `<!-- quote:<repo path>#<JSON pointer>:begin -->` … `<!-- quote:end -->`. The `quotes` leg strips blockquote markers, joins wrapped lines with single spaces and drops surrounding straight quotes, then requires equality with the packet field. A §8.8 statement is any `/claims/statement_*` string of the site's input packets; such a string, or "Holm α", outside a quote, generated or history block fails.
3. **Result blocks.** `<!-- result:<block id>:begin/end -->` holds the `build.py --readme-findings` lines of one block, verbatim and in export order (`findings` holds every block). `build.py --result-blocks` rewrites them from the export, `build.py --check` reports their drift, and the `results` leg compares them with the export in a subprocess. `scripts/site/hhsite/docblocks.py` is the one implementation. The reader set is read from the claims register's `readme`, `reader` and `write_up` surfaces (ADR-0465 decision 6), never restated.
4. **Shared code.** `scripts/clidispatch.py` is the one parser of `crates/hh-cli/src/cli.rs` dispatch arms for both `check-contributing.sh` and `check-reader-docs.sh`. `hh help [topic]` is a pre-dispatch command (ADR-0458) and is recognised as such. `trace.lexicon_hits` is the one lexicon matcher (with `near` windows) for the claims trace and the reader docs. The numerals tokenizer is `scripts/claims/numerals.py` (REQ-LE-118).
5. **Scope of each leg.** The README's first screen is everything up to the first H2 after `## Why HarnessHarness`. A page's first paragraph is its first paragraph that is neither a heading nor a table. Jargon is an internal id (REQ, ADR, DF, BL, GATE, HUMAN, OL, RV, RI, CL, NR, CC and Q forms), a ticket id, a typed `name{…}` token, ppm or µ$, or a schema id other than HIR/1 and `hh-embed/1`. `commands` reads code spans and fences only. `anchors` checks every link of the reader set and every fragment link of other living markdown (the redirect stubs and the historical trees excluded) with GitHub's slug rules, and pins the inbound anchors of note 52 F4, the new build-time anchor and REQ-LH-023's heading placement.
6. **Diagrams.** A Mermaid block must be a flowchart, graph or sequence diagram with `accTitle` and `accDescr`, no `click`, `href` or init directive, at most its `%% budget: N` nodes (default and ceiling 25, the largest §D4 budget) and a following paragraph. Each SVG under `docs/assets/` must parse, carry `role="img"`, a title and a description, hold no script, foreign object, event attribute or external reference, use only its theme's `tokens.css` colours, stay within 60 KB and ship as a light and dark pair. The generated `shrinkage-{light,dark}.svg` pair passes these rules today. Rendered screenshots stay a manual step.
7. **Position checker.** `check-position.sh` gains a `states` leg with a declared mapping (Run a useful task → `[useful-task]`, Inspect a recorded result → `[receipt]`, Learn offline → `[ex-01]`): the italic state's leading vocabulary label must equal the card's. Its `record` leg requires each publication card to link a committed record of its own phase (`[results-site]` phase 1, `[hir-parity]` phase 3, `[config-sweep]` phase 4). The self-test mutates inside the extracted spine block and asserts each leg id.
8. **Docs lexicon.** `docs_banned` holds the equivalence, no-worse, ranking and HF-replication forms (decided by ADR-0463 decision 9, which Appendix F F-08 projected as ADR-0462) plus "winner" (REQ-LC-257). "perform alike" is not banned, because a registered sentence uses it in the negative ("this does not show that they perform alike"); a self-test invariant keeps every `docs_banned` entry off the export.

## Consequences

- A dated record stays byte-identical in a living page while the page's current text follows every rule. A history region cannot be used to hide new text in status, because its paragraphs are pinned by digest; other regions rely on review and the record protocols, as `docs/style.md` states.
- The claims trace still reads numerals inside history regions as untraced. The status History and the results index's record rows keep their dated numerals, so DF-R8.12-1 cannot close on these surfaces without either a trace exemption for history regions or binding markers in the records (an operator ruling).
- `check-position.sh` reports fifteen legs. A README or evidence edit that changes a spine state now needs the matching card change in the same commit.

## Alternatives considered

- **Quote the dated history in a separate file.** Rejected: REQ-LC-218 moves the paragraphs under `## History` in the page itself.
- **Exempt status.md from the numbers leg.** Rejected: the Current state table must follow rule 4; only the dated paragraphs are exempt.
- **A second dispatch parser inside the reader checker.** Rejected by CC1; the parser moved to `clidispatch.py`.

## Revisit trigger

Reopen when the claims trace exempts history regions or binds their numerals (decision 1 and DF-R8.12-1), or when R8.20 adds a Mermaid diagram above 25 nodes or a new figure kind (decision 6).
