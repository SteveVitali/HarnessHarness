# ADR-0517: Round-9 integrity inputs — their pointer allowlist, and a superseding sentence version over optional block inputs

- **Status:** Accepted 2026-12-31T21:55:15Z (GATE-G55 item 11; dated note before the Revisit trigger) — was: Proposed
- **Date:** 2026-12-29
- **Ticket:** R9.7 (manifest 411), commit (a) of the contract's Notes seam (deliverables 0–2)
- **Requirement ids:** REQ-LA-014 (owned in Round 9 by R9.7; DF-R8.10-2); REQ-LA-009 (DF-R8.10-1: Stage 0 fired, so no binding is made). Cited: REQ-LB-103, REQ-LB-134, RI-01, RI-03.
- **Spec:** GATE-G52 readout item 3(a) (signed 2026-12-26T17:37:15Z); contract `docs/tickets/411_R9.7__record-follow-ups.md` deliverables 0–2; ADR-0463 (the sentence engine; cited, unchanged).
- **Rung (ADR-0024 obligation):** an explicit non-contract note. This is results-site presentation code (`scripts/site/`) and a site fixture overlay. It makes no `hh-embed/1`, kernel or schema-export change.

## Context

GATE-G52 item 3(a) binds REQ-LA-014's extra integrity counts ("34 on passes", "mini 32 cleared") and its review form through GATE-G54 and R9.11. It sets a content rule: the slots read counts and fixed fields only. Two records carry those counts. Both are large, and both hold excerpt previews of task files: the W4x flag analysis in its `resolution` block and `flags[*].excerpts`, the W4 review in `records[*]`. The contract makes the input ids, paths and sha256 a decision this row owns, and R9.11 lands the `inputs.json` change after the gate. The sentence engine renders a block only when every one of its inputs is pinned. `@1` sentences may not be edited.

## Decision

1. **Input ids, paths and pins.** This row owns them; R9.11 lands them. The Round-9 overlay `scripts/site/fixtures/overlay-r9.json` (`hh-site-inputs-overlay/1`) adds two phase-2 inputs. `inputs.json` is unchanged by R9.7.
   - `p2-w4x-flag-analysis` → `docs/build/reports/2026-11-20-fp-w4x-flag-analysis.json` (`hh-fp-w4x-flag-analysis/1`), sha256 `d8d9844123fa73729ab64b87a4ee636eb098f5844e1323095336729c56214509`, equal to its committed sidecar. HUMAN-H20's evidence line prints `d8d98441e0ee…` for this file. The pin is taken from the file's bytes. The run ledger records the difference as found, and the signed readout is unchanged.
   - `p2-w4-flagged-review` → `docs/build/reports/2026-11-19-fp-w4-flagged-review.json` (`hh-flagged-review/1`), sha256 `d56c0d91c16cca6a98c307246598ff457e3f00ce9e06cbbe748de632e50d312e`, equal to its sidecar.
2. **A pointer allowlist by schema.** `sentences.json` gains `pointer_allowlist`:
   - for the W4x flag analysis: `/coverage/flagged_passes` and `/analyst`;
   - for the W4 review: `/coverage/cleared` and `/delegation`.

   The lint refuses any other `role#pointer` in a template over those schemas, whether in a slot, a restates entry or a predicate. The renderer sees only the allowlisted view (`sentences.allowed_view`), so no other byte of those records reaches a sentence or site-data. `/analyst` is a build-time re-confirmation beyond the contract's list. It is a fixed 175-character field that carries no excerpt text. It is read only as the `restates` binding of "independent flagged-excerpt analysis (subagent)", the review form that REQ-LA-014 names; that form has no other home.
3. **A superseding version over optional block inputs.** A block may declare `optional` roles. A template that `wants` those roles is omitted while any of them is unpinned (REQ-LB-134). A template may declare that it `supersedes` an earlier version of its role and kind in the same alternatives group; `select` then drops the earlier version. `cmp.detail.integrity@2` supersedes `cmp.detail.integrity@1` on `p2-fp` only once both integrity records are inputs. Until then `@1` stays registered, unedited and rendered.

## Consequences

- The committed site and site-data are unchanged (`build.py --check` is clean). `integrity@2` renders only in the overlay preview, in the rehearsal, and after GATE-G54 in R9.11's landing.
- A later template over these schemas cannot read an excerpt or a record text unless the allowlist changes, and that is a reviewed registry change.
- Deliverables 3–7 (the GAP-DX1 correction sentence, the Round-9 drafts, the overlay trees and rehearsal, the GATE-G54 readout and their DEFERRALS) are not decided here. They are the contract's seam (b) and return for a scoped insert under a new id.

## Alternatives considered

- Editing `cmp.detail.integrity@1` in place: refused, because a published sentence version is frozen.
- Making the integrity records block inputs: the whole `p2-fp` block would then stop rendering until R9.11.
- Reading the counts through a Python-produced summary record: that would add a second store of the same counts (CC1).

> Status note, 2026-12-31T21:55:15Z (GATE-G55; coordinator records the operator's ruling). This ADR is Accepted: GATE-G55 item 11 (operator verbatim "Accept all eight (Recommended)", Claude Code orchestrator session, structured-question dialog, received 2026-12-31T21:36:46Z; LEDGER GATE DECISIONS 2026-12-31T21:36:46Z). Nothing above is changed except the lead of the Status line.

## Revisit trigger

GATE-G54 refuses either integrity input; or R9.11's landing changes an input id, path or pin named in decision 1; or a template needs a pointer outside `pointer_allowlist`.
