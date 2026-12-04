# ADR-0473: The reader pages, the diagram plan's delivery and the glossary's docs entry set (R8.20)

- **Status:** Proposed — agent-made engineering inside what the launch spec (canonical v1.0, Q-L74) fixed for R8.20. Submitted for the operator's acknowledgement; decision 2 records a scoped deferral of part of REQ-LC-234.
- **Date:** 2026-12-03
- **Ticket:** R8.20 (manifest 366, concepts, glossary, how experiments work, tutorial, diagrams)
- **Requirement ids:** REQ-LC-213, 220, 221, 222, 223, 224, 228, 234, 235, 236, 238; merged alias REQ-LC-026
- **Spec:** `docs/launch-spec.md` §4.1 and §4.3; design note 52 §D3.1–D3.3, §D3.5, §D4, F7, F11
- **Rung (ADR-0024 obligation):** an explicit non-contract note — documentation, documentation tooling (Python, stdlib) and one integration test's opt-in output; no `hh-embed/1`, kernel or library contract change.

## Context

The spec fixes the pages, their outlines, the diagram plan G1–G10 and the glossary entry set. It does not fix where the new mechanical checks sit among the reader-docs legs, how the EX-02 test reads its opt-in variable without disturbing parallel tests, how the generated glossary block is grouped, what a figure export the docs do not yet use should do, or which records illustrate pipeline stages that the phase-4 confirmation did not produce.

## Decision

1. **Checks inside existing legs.** The event-class check (REQ-LC-220: every class a sequence diagram's message label names is in `crates/hh-ledger/src/classes.rs`, CC10) sits in the `diagrams` leg; the defined-term check (each bold term of `docs/concepts.md` is a glossary entry the page links) sits in the `anchors` leg. That check proves each term has an entry and that the page links it; it does not compare the page's wording with the entry's short. The concepts definitions were compared with the shorts by hand in this row's review (all 29 agree in substance; the glossary's `cell` short was split into its two senses as a result), and a wording comparison stays a review step until a reader page needs it mechanically. The checker keeps its ten legs, so ADR-0472's leg boundaries hold. `theme_palettes` strips CSS comments first: a brace inside a `tokens.css` comment ended the light block early and rejected every later light token (found while drawing the ledger figure).
2. **G8 is delivered for the figure a page shows.** `build.py --export-figures` exports the shrinkage pair that `docs/how-experiments-work.md` shows, and `build.py --check` fails on an edited, missing or stray file in `docs/assets/generated/` (REQ-LC-238); `--figures-dir` lets the test run `--check` itself against a mutated copy. The other three G8 figures (dot-whisker with the external board's markers, per-task grid, cost) serve the dated write-up. The external markers need the external unit, which is published at the GATE-G43 pin (DF-R8.15-2), and the per-task grid has an open content residual (DF-G41-1). Exporting them now would put unpublished values in a public directory, so they are deferred to the write-up (DF-R8.20-1).
3. **The hero ships as a committed pair; the README places it.** G1 is committed under `docs/assets/`; the README shows it through `<picture>` in its reader-first rewrite, which the README row owns (§D1.1 section 3; REQ-LC-201). Until then no page shows it, so REQ-LC-213's `<picture>`, fallback and alt-text clauses are owed to that row (DF-R8.20-2).
4. **Glossary.** A `concept` family holds the concepts terms, first in the site's family order; both senses of "slot" are separate entries (`slot-assembly`, `slot-experiment`). `REQUIRED_DOCS` makes the §D3.5 set a lint requirement, and the lint applies `docs_banned` to every short and long, because `docs/glossary.md` shows both. The generated block is grouped under one H3 per family, in the site's order. Two R8.11 texts that carried results numerals (a zero-dollar amount and a percentage definition of ppm) are reworded, so the generated block passes the `numbers` leg with no exemption.
5. **The EX-02 report hook lives in the test.** `write_report_if_requested` takes the variable's value as an argument; the EX-02 test passes `HH_EXAMPLE_REPORT`, and the regression test calls the helper with and without a path, so no test mutates the shared process environment. Its name starts `ex02_`, so the card's own command runs it: the tutorial's expected count is six tests, not the five note 52 F7 measured.
6. **Stage records.** `docs/how-experiments-work.md` cites the phase-4 confirmation's own records where they exist (pre-registration, quote, operator readout, window, completion packet, publication record). The phase-4 confirmation has no seal or flagged-review record of its own, so those two stages cite the first pass's records and say so.

7. **Evidence-class names on the site glossary are labels.** The §D3.5 entry set puts `fixture-verified`, `staging-verified` and `foreign-run-verified` on the site's `/glossary/` page, which renders every entry (R8.11). `test_sitepages`'s adjacency rule refused any "verified" away from bound 1's descriptive label and admitted only the `outside-` label form. The rule now admits the prefix of each evidence-class glossary term that ends in `-verified`, read from `scripts/glossary.json`, and a bare "verified" still fails (both cases are asserted). The one bare use in an R8.11 text ("the default verified ceiling") is reworded to "the default ceiling for a capability claim's evidence class". The verdict word keeps its rule; class names are not verdicts, as the existing `outside-` exemption already recognised.

## Consequences

- The reader-docs self-test gains four cases (an unregistered event class, a bold term with no entry, an unlinked bold term, a late light token) and the examples self-test three (a drifted, an absent and a card-only change of the tutorial block). `test_phasepages` gains the `figdrift` leg and `test_glossary` three refusal cases and the family-order check.
- REQ-LC-234 is met for G1–G7 and for the shrinkage member of G8; the rest of G8 is owed with a named owner and exit, and `docs/assets/README.md` lists every diagram's state.
- The site's `/glossary/` page gains the new entries and the concepts family; the all-absent golden manifest changes in exactly that page.

## Alternatives considered

- **New `classes` and `terms` legs.** Rejected: both are rules of existing legs (diagram validity, link resolution), and a leg-count change would ripple through ADR-0472's records.
- **Exempt the glossary block from the `numbers` leg.** Rejected: rewording two definitions keeps the rule without an exemption.
- **Set the variable inside the regression test.** Rejected: the tests of one binary share the environment and run in parallel.
- **Export all four G8 figures now.** Rejected for the reasons in decision 2.
- **Keep evidence classes off the site glossary** (a docs-only family). Rejected: R8.11 renders every entry on `/glossary/` and its test requires it; a second entry set would split the one glossary source (CC1).

## Revisit trigger

Reopen when the external unit is published (the dot-whisker figure can then be exported), when the dated write-up lands (DF-R8.20-1), when the README rewrite places the hero (DF-R8.20-2), or when another reader page needs the defined-term check or a wording comparison.
