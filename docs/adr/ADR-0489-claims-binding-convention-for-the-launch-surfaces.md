# ADR-0489: Claims-binding convention for the launch surfaces (R8.31a)

- **Status:** Proposed — agent-made engineering inside the R8.31a contract (manifest row 382a) and its dispatch pre-authorization (2026-12-10T07:39:55Z). It applies the operator's rulings of 2026-12-01T21:11:07Z ("Bind all, stay strict"), 2026-12-10T07:03:06Z (insert the fix row; strict; no checker loosening; no L-4 change) and Q1 of 2026-12-10T07:39:55Z ("Allow rewording them out", narrowed to reader docs and to rewording that needs no numeral). Submitted for the operator's acknowledgement at HUMAN-H29.
- **Date:** 2026-12-10
- **Ticket:** R8.31a (manifest 382a, the claims-trace fix row inserted before HUMAN-H29)
- **Requirement ids:** REQ-LA-001, REQ-LE-111, REQ-LE-120, REQ-LE-121, REQ-LH-008, REQ-LH-025, REQ-LH-028, REQ-LH-032
- **Spec:** `docs/launch-spec.md` §7.6.1 (RI-01…RI-16), §7.10; the R8.31a contract `docs/tickets/382a_R8.31a__claims-binding.md`; planning record `docs/build/planning/2026-12-10_R8.31a-insert-review.md`; ADR-0477 (history pins), ADR-0487 (NR-10/NR-11)
- **Rung (ADR-0024 obligation):** an explicit non-contract note — site generator, reader documentation, claims register rows, dated records and one added provenance check (Python and shell, stdlib); no `hh-embed/1`, kernel or Rust contract change.

## Context

R8.32's claims trace at launch candidate 078b5153 read `fail{untraced}`: 159 numerals with no binding, 101 on the public site and 58 in reader docs (`docs/build/reports/launch/2026-12-10-claims-trace-078b5153.json`). The trace treats a numeral as bound only when a generated region, a registered label, a claim marker or a result block accounts for it. The operator ruled that every numeral is bound strictly: no exemption, no change to the checkers' acceptance rules and no change to the L-4 criterion.

## Decision

1. **Six mechanisms, and nothing else.** Each of the 159 numerals is bound by exactly one of these (the run ledger `docs/build/runs/R8.31a.md` holds the per-numeral table):
   - **G (66)** — a generated region that a check-site leg recomputes. G-i (32) is a `class="num"` `data-src` span over a site-data value. G-ii (28) is a `data-src` text span, compared byte for byte. G-iii (3) is a publication record member cited verbatim (`/gate_row`). G-v (2) is a chart-kit axis whose ticks the chart audit recomputes. One (the spend page's re-attempt share) is bound by the provenance check this ADR adds (decision 5).
   - **L (35)** — fixed generator copy registered as a `*_LABEL` constant, which the trace blanks.
   - **M (3)** — a marker to an existing NR row (NR-03, NR-05, NR-06).
   - **N (28)** — a marker to a new NR row (NR-12…NR-31).
   - **X (27)** — a reader-doc numeral that states no record fact, reworded out under Q1 (decision 4).
   - No R (result block) binding was needed.
2. **Labels.** Four constants in `scripts/site/hhsite/sitepages.py` (lines 628–631 at the code head). Each names a position in a record's numbered list or a column, never a value:
   - `T3_BOUND_LABEL` "— bound 1:" (phase-1 tranche-3 subtitle; one place);
   - `HH_ATTEMPT_1_LABEL` "HH cells — attempt 1" (the tasks-grid column header and the prose naming it, plus the 30 trial pages);
   - `BILLING_BOUND_LABEL` "billing was never read (bound 10)" (spend figure exclusions; one place);
   - `BOUND_10_HEADING_LABEL` "Bound 10 — verbatim from the record" (spend page heading; one place).
   The claims-lexicon gained no entries. `scripts/claims/tests/test_claims.py` (leg `r831a`) shows that each label masks only itself: the same phrase with another digit, and the bare numeral, stay untraced.
3. **NR rows and records.** NR-12…NR-31 are `never_headline`, one record each, with the narrowest pointer:
   - NR-12: the crate-count record, `/publish_set/count`.
   - NR-13 and NR-14: the completion record's `/claims/statement_confirmatory` and `/claims/statement_exploratory`, verbatim. They bind the two §8.8 quote blocks by a marker after the block's end comment, so the quoted bytes stay byte-exact.
   - NR-15: the pre-registration's `/design/multiplicity`. It binds the glossary's α example through a generator-emitted marker on the Markdown line only. The site's `/glossary/` `dd` text stays unchanged.
   - NR-16 and NR-17: the reader-limits record's `/svg_max_kb` and `/mermaid_ceiling`.
   - NR-18…NR-31: the fourteen publication records' `/phase`, by the existing phase-number derivation. NR-22 also binds `/gate_row`, verbatim.

   `scripts/launch/claims-records.py` mints two dated records under `docs/build/reports/launch/`. Each is rerunnable, and `check` compares it with its live source:
   - `2026-12-10-crate-count.json` reads `cargo metadata --offline` and `post-publish-verify.tsv` and refuses on a set mismatch.
   - `2026-12-10-reader-limits.json` holds `readerdocs.SVG_MAX` and `MERMAID_CEILING`.

   `test_claims.py` checks that both records equal their live sources.
4. **The X list (Q1).** The 27 numerals are reworded so the sentence needs no number. None is re-expressed as a number word, code span, `Phase N`, ordinal or other tokenizer exclusion. Each reword is listed with its before and after text in the run ledger:
   - `docs/concepts.md` (9): the ledger-figure walk-through names the earlier events, the last event and the original and newer lease generations.
   - `docs/glossary.md` (2): the ppm definition drops its worked example.
   - `docs/style.md` (6): "rule 11" becomes the coexistence section; rules 3, 4 and 10 become the jargon budget, the numbers rule and the diagrams rule; the sentence-length guidance says "short" and "split a long sentence" (no checker constant or record holds 25 or 40).
   - `docs/tutorial-first-experiment.md` (10): step numbers become the steps' names.
5. **One checker addition, adding checking.** `scripts/check-site.sh` leg 6 recomputes every element with `data-derive="D-6"` and two `data-inputs` from the packets, using `derive.DERIVATIONS["D-6"]`, and fails a mismatch. Before this, the page printed the ratio as free text.
   - (a) Every existing case of the four self-tests stays green.
   - (b) A checker-only replay ran the base d3ceff8e with only the new `check-site.sh`. It reports the same 159 untraced rows, the set of the 078b5153 record.
   - (c) The disposition-row-159 case in `scripts/ci/test-check-site.sh` changes the displayed ratio and fails with "is not D-6".
   - (d) This entry.

   No other checker path changed: not `numerals.py`, `histpin.py`, `check-claims-trace.sh`, `trace.py`, `register.py`, `sitekeys.py`, `audit.py`, `derive.py`, `readerdocs.py`, `docblocks.py` or the lexicon.
6. **Generator changes that make G possible.** Each new value reaches the page only through the site-data generator (`build.py --emit`) and is cited by its packet pointer:
   - estimator floors, repairs counts, marker `reason_text`, the gap level;
   - an `rng@0` span over the phase-1 interval drawing;
   - the spend figure rebuilt on the chart kit's existing `usd-log` axis. A recorded value under the axis floor is stated as a cited numeral and not drawn.

   A `Markup` string type lets the figure envelope carry cited spans in its title, subtitle and how-to cells without double escaping. Goldens and site-data changed only by their generators.
7. **NR-04 re-pin.** `phase1.json` re-emitted, so NR-04's sha moved from 311aa342… to 962b1741…. `test_claims.py` checks that its pointer value (`/body/record/title`) is unchanged.
8. **No exemption and no L-4 change.** No exemption, history pin, CL row, `inputs.json` change or skipped `data-src` form was added. The L-4 criterion and REQ-LE-120's leg list are unchanged. R8.32 measures L-4 at the HUMAN-H29 candidate.

## Consequences

- At the code head the trace reads `pass` with 0 untraced. A new site numeral needs a cited span, a chart-kit axis or a registered label, and a new reader-doc numeral needs a marker to a register row. Otherwise CI's claims step fails.
- The 61 table-driven provenance cases (one per G binding) and the 42 NR cases make a silent drift of any bound value a named CI failure.
- Existing debt, not widened: the site's `/glossary/` renders glossary text in a `dd data-src` that check-site leg 6 skips. The α example is bound on the Markdown surface only.

## Alternatives considered

- **Register the site numerals as lexicon labels.** It is quicker, but the labels would mask packet values that can change. G recomputes them instead.
- **Mint a record for every style-guide and tutorial number (Q1 = B).** This was rejected by the Q1 ruling. Step and rule ordinals are structure, not record facts.
- **Widen leg 6 to read the `/glossary/` `dd`.** It is a checker change this row did not need, and it would touch every glossary entry.
- **A new `usd-spend` axis kind.** The existing `usd-log` kind already covers the recorded range, so no axes change was needed.

## Revisit trigger

Reopen this ADR in any of these cases:
- R8.32's launch-commit trace at the HUMAN-H29 candidate reads anything but `pass`.
- A site numeral is bound by a label whose phrase states a packet value.
- The `/glossary/` `dd` skip in check-site leg 6 is closed.
- The operator overrules the Q1 narrowing.
