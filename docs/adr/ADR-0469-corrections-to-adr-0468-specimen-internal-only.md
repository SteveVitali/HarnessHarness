# ADR-0469: Corrections to ADR-0468 — the specimen is internal-only, and where the text differed from the code (R8.15 return pass)

- **Status:** Proposed — the specimen ruling is the operator's (LEDGER GATE DECISIONS 2026-12-02T17:41:14Z); the rest corrects agent-made text and engineering.
- **Date:** 2026-12-02
- **Ticket:** R8.15 (manifest 360, return pass on PR #450)
- **Requirement ids:** REQ-LB-238, REQ-XF-142, REQ-LB-205, REQ-LB-206, REQ-LB-244, REQ-LE-008, REQ-LE-017, REQ-LA-001
- **Spec:** `docs/launch-spec.md` §3.3, §6.1; ADR-0468
- **Rung (ADR-0024 obligation):** an explicit non-contract note — results-site generator and checker code and record text; no `hh-embed/1`, kernel or Rust contract change.

## Context

ADR-0468 decision 6 rendered the fixture-labelled specimen publicly under a label worded to miss the REQ-XF-142 scans. The operator ruled "Internal-only for now (Recommended)". A second review also found ADR-0468 text that the code does not match. An ADR body is immutable (BM-ADR-01), so the corrections are here; ADR-0468 stays Proposed and this ADR governs where they differ.

## Decision

1. **Decision 6 (specimen).** Superseded: the specimen and its callouts render in the internal profile only, labelled "specimen — fixture-labelled values, not a result". The earlier label was worded so that REQ-XF-142's scans would not match it; that was a conflict between REQ-LB-238 and REQ-XF-142 that should have gone to the operator. `_PUBLIC_MARKERS` and the hygiene pattern are unchanged. `FIXTURE_PAGES` (internal only) gains `how-to-read/index.html`, which is excused that label only; the other hygiene scans still read the page. In public, the hygiene leg refuses any specimen mark, row name, citation or value in any site file (`reader.specimen_leaks`). The typed-absence table, reading guide and stamps legend stay public. REQ-LB-238 (`AC-3.3-38`) is therefore not fully met in public: DF-R8.15-3, GATE-G41. The rejected alternative about a path exemption now holds for public only.
2. **Decision 8 (About).** The gateway entry's "undated" is R8.15's label, not an observation; note 55 does not say whether the page carries a date, and R8.15 did not re-fetch it (dated note in the record's `reading`). "no Claude account, a black-box arm only" renders only while the record attests both; the results sentence says "kept as recorded", not "published".
3. **Decision 10 (head set).** The internal-only fixture pages carry `noindex` in the public profile only; internally, pilot and quote are indexed. The meta leg now also requires a `lastmod` on every page its record governs.
4. **Decision 13 (F5).** When written, the checker accepted an uncited stamp and checked only kit figures; it now requires the citation and covers every `figure.fig`.
5. **Decision 15 (shared chrome).** Only the calibration file count (and `/data/`'s count) is a cited span. The packet-set digest is plain text. The verbatim-record rule compared scalars only; a span citing a list, object or boolean member now fails.
6. **Decision 16 (checker).** Leg 20 requires the disclosure on About whenever the checker runs, not only while a Claude Code result renders. The account and black-box clause needs all three record attestations. The figure rule covers `figure.fig` and `fig ck-fig`, not the parity ladder figure. A declared presentation fixture may show an uncited page-head stamp internally. Mutations now run to (r815-ae).

## Consequences

- REQ-LB-238's public half is open (DF-R8.15-3, GATE-G41); the rest of ADR-0468 stands.
- The specimen's values must not equal a real published value: a match fails the public build until the fixture changes.

## Alternatives considered

- **Edit or append to ADR-0468.** Rejected: the validator refuses any appended line but a supersession, and ADR-0468 is not superseded as a whole.
- **Keep the public specimen under a different label.** Rejected by the operator's ruling.

## Revisit trigger

Reopen when GATE-G41 rules on the public specimen, or when a real result equals a specimen value.
