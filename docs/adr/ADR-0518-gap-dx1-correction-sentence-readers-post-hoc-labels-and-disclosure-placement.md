# ADR-0518: The GAP-DX1 correction sentence — two overlay inputs, one reader per correction schema, both post hoc labels, and where the smoke1 correction and the Wc limit are stated

- **Status:** Accepted 2026-12-31T21:55:15Z (GATE-G55 item 11; dated note before the Revisit trigger) — was: Proposed
- **Date:** 2026-12-30
- **Ticket:** R9.17 (manifest 411a), contract 411's deliverable 3 under the split ruling (LEDGER GATE DECISIONS 2026-12-29T23:52:11Z)
- **Requirement ids:** none owned. Cited: REQ-LA-227, REQ-LB-103, REQ-LB-134, RI-01, RI-03.
- **Spec:** GATE-G51 item 5(b); GATE-G52 item 5 (signed 2026-12-26T17:37:15Z); contracts `docs/tickets/411_R9.7__record-follow-ups.md` (deliverable 3, AC-4 and its two dated 2026-12-29 notes) and `docs/tickets/411a_R9.17__dx1-correction-sentence.md`; ADR-0517 (the pointer allowlist and the `wants` role; cited, unchanged); ADR-0463 (the sentence engine; cited); ADR-0515 (the fixed classifier; cited).
- **Rung (ADR-0024 obligation):** an explicit non-contract note. This is results-site presentation code (`scripts/site/`) and a site fixture overlay. It makes no `hh-embed/1`, kernel or schema-export change.

## Context

The frozen GAP-DX1 result is `inconclusive{unresolved_cell}` and stays the result of record for Round 8. Two dated records sit beside it: R9.15's correction, whose own fold was refused under the sealed flag list, and R9.16's addendum, which folds the corrected copy under the re-bound review. Publication happens only through GATE-G54 and R9.11; a committed build record is not publication (GATE DECISIONS 2026-12-28T16:10:50Z). ADR-0517 left the sentence to this row. The two records also hold members the site must not show: the addendum's embedded fold output, which is not a results record, and a home-relative archive path in the correction.

## Decision

1. **Input ids, paths and pins.** This row owns them; R9.11 lands them. `scripts/site/fixtures/overlay-r9.json` gains two `external` inputs. `inputs.json` is unchanged.
   - `dx1-correction` → `docs/build/reports/2026-12-29-gap-dx1-g49-correction.json` (`hh-gap-dx-correction/1`), sha256 `a932943c500ad5a4c10cabe32869d37068c6937d8001637fb9ce2a8f0c654eaa`.
   - `dx1-correction-addendum` → `docs/build/reports/2026-12-29-gap-dx1-g49-correction-addendum.json` (`hh-gap-dx-correction-addendum/1`), sha256 `d8d8fb257d68eacbb6d1a66acc1e264085236b8d18f84f501d6f510903fccc26`.
2. **One reader and one allowlist entry per schema.** `unitdata.read_correction` takes `/label_text`, `/post_hoc_result/value`, `/result_of_record/outcome` and `/result_of_record/statement`. `unitdata.read_addendum` takes `/post_hoc_result/value`, `/post_hoc_result/reasons` and `/post_hoc_basis`. `sentences.json`'s `pointer_allowlist` holds templates to the same pointers. Everything a reader takes is emitted to `external.json` as a cited object, so a widened reader shows up in the site data, where the leak test fails it. A member that the hygiene rule refuses is a refusal, not a typed absence.
3. **The sentence.** `dx.correction@1` (K11, detail, exploratory) renders beneath `dx.inconclusive@1`, which stays the headline, unedited. It says that the frozen result stays the result of record, quotes the correction's label, states the addendum's value verbatim with "a post hoc result" and any reasons, and states R9.15's `n/a{…}` only as a refusal under the sealed flag list that gives no result. Its text has no numeral of its own. The addendum's `post_hoc_basis` follows as a verbatim, cited note: it carries both post hoc counts. It is a note and not part of the sentence because it contains "confirmed" (the operator's confirmation), a class word the lattice reserves.
4. **Both labels are enforced at load.** `sentences.post_hoc_errors` refuses a template over either correction schema unless it is exploratory, has the correction's `label_text` as a slot of its string, and restates "post hoc" from the addendum's `post_hoc_basis`.
5. **One outcome check.** The correction renders only beside a results record whose `/outcome` equals the correction's `/result_of_record/outcome`. The template's `when` holds the rule; `unitdata.correction` reads it through `select` and refuses with a message that names both outcomes. The test asserts that message.
6. **No render before the landing.** Without both records as site inputs the diagnostic has no `correction` key, so every committed page and site-data file is unchanged.
7. **Placement of the other two disclosures.** No built page, site-data file or publication record in either profile names smoke1 or a Wc per-cell classification (commands in `docs/build/runs/R9.17.md`). Neither gets a page sentence. R9.18's `external` draft carries both: the smoke1 correction `docs/build/reports/smoke/2026-12-29-smoke1-correction.json` by path and sha256 (`99fd0ba886da50865cd9702746a8bf13761b6d76edf93774e1061846c5930869`), and DF-R9.15-1's "Disclosed limit (verbatim)" text unedited.
8. **An item pointer of `""` is the list item.** The engine's `slot` read an empty pointer as no pointer, so a list of plain strings, such as the addendum's reasons, rendered as "None". `slot` now resolves it as `_Ctx.get` documents. No committed sentence used that form.

## Consequences

- The sentence is stated in the repository, in the golden and through the overlay fixture. Those are build records, not publication.
- The batteries that read the overlay derive both states of the Round-9 batch with `packets.state_config`, the existing derivation over the same reading `overlay_state` uses, so they hold before and after R9.11's landing.
- `check-site.sh` rebuilds from the committed `inputs.json` and cannot take an overlay. Its first run over a tree that renders the correction is R9.18's landing rehearsal; until then `test_extpages.py`'s `correction` leg is the cover.
- A corrected value of class `inconclusive{…}` would refuse to render, because the sentence's clause is A2. The committed value is `separated`.

## Alternatives considered

- Replacing the headline, or a `dx.inconclusive@2`: refused; the frozen result stays of record (RI-01) and a published sentence version is frozen.
- Putting the basis inside the sentence: refused by the class-word lattice, and the text must stay verbatim.
- Registering the correction schemas in `records.SCHEMAS`: its whole-record hygiene rule refuses R9.15's record for the archive path, a member the site never reads.
- Allowlisting only the addendum: a template could then read any member of R9.15's record.
- A second state helper beside `packets.state_config`: it would duplicate the landing derivation (CC1).

> Status note, 2026-12-31T21:55:15Z (GATE-G55; coordinator records the operator's ruling). This ADR is Accepted: GATE-G55 item 11 (operator verbatim "Accept all eight (Recommended)", Claude Code orchestrator session, structured-question dialog, received 2026-12-31T21:36:46Z; LEDGER GATE DECISIONS 2026-12-31T21:36:46Z). Nothing above is changed except the lead of the Status line.

## Revisit trigger

GATE-G54 refuses either correction input or the sentence; or R9.11's landing changes an id, path or pin named in decision 1; or a template needs a correction member outside decision 2; or a page comes to name smoke1 or a Wc per-cell classification.
