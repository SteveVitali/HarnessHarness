# ADR-0482: The README findings block is the home's findings cards — registered titles, picked sentences and a registered caption (R8.24)

- **Status:** Proposed — agent-made engineering inside what the launch spec (canonical v1.0, Q-L74) fixed for R8.24. Supersedes ADR-0472 decision 3 in part: the `findings` block's content only; `result:<id>` blocks are unchanged. Submitted for the operator's acknowledgement.
- **Date:** 2026-12-08
- **Ticket:** R8.24 (manifest 372, README, docs map reader copy and FAQ)
- **Requirement ids:** REQ-LC-208 (owner), REQ-LC-201 (the gloss caption of `## What we've measured so far`); preserves REQ-LB-129 and REQ-LB-130 (the home's cards) and REQ-LC-016/258 (the `results` leg)
- **Spec:** `docs/launch-spec.md` §4.3; design note 52 §D1.1 section 6, F10; ADR-0472 decision 3; ADR-0468 (the copy table)
- **Rung (ADR-0024 obligation):** an explicit non-contract note — documentation tooling (Python and shell, stdlib), the generator-copy table and living docs; no `hh-embed/1`, kernel or Rust contract change.

## Context

REQ-LC-208 requires the README findings to be a `<!-- findings:begin -->`…`<!-- findings:end -->` block written from the site-data plain sentences "and registered titles and caption", with acceptance "README sentences equal the site home's". ADR-0472 decision 3 made the `findings` block hold every line of the `build.py --readme-findings` export: twelve lines, one of them record-bound, most of which the home does not show, and no titles or caption. Neither the export nor the register had a caption, and the home's card titles lived only in the copy table (`scripts/site/config/copy.json`, `findings.cards`).

## Decision

1. **Content.** The `findings` block holds, for each `findings.cards` entry of the copy table in its order, the card's registered title as a bold line (`**<title>**`) and the one export line the card picks — its block's first line that is not record-bound when `pick` is `headline`, otherwise the line whose template id equals `pick` — verbatim. A registered caption, the copy table's new `findings.caption`, follows. Groups are written one blank line apart; drift is compared on non-blank lines.
2. **One implementation.** `docblocks.findings_groups` / `findings_lines` compute it. `sync` takes the root so it can read the copy table; `build.py --result-blocks`, `build.py --check`, `check-reader-docs.sh`'s `results` leg and the claims trace (`trace.py export_lines(None)`) all use it (CC1). A card whose pick matches no export line, or a missing caption, is a named problem: the block is left as it was and `build.py --result-blocks` refuses.
3. **Registered copy in the trace.** In a `findings` block the claims trace treats lines that are the copy table's titles and caption as registered copy: they pass through the lexicon and gap-language checks, not the recompute and stateable checks, which apply to the picked sentences as before. The copy table and `docblocks.py` join the trace record's input list.
4. **The caption.** It names the second and third cards' arms without numerals: the baseline is the HH-native HIR configuration modelled on mini-swe-agent 2.4.6 at reasoning effort high, with verdict-level parity with the original untested, and V1 is the same configuration at reasoning effort low. The copy table's lint (banned and site-banned words, no numerals, HF-label rule) covers it.

## Consequences

- The README shows what the home shows, and a self-test (`test_reader.py` leg `home`) asserts the README's titles and sentences equal the public home's cards, in order, then the registered caption.
- The block keeps what the home's sentences carry, including their internal ids ("family P4-C1", "Q-X44; REQ-XD-224") and no record-bound amendment line; a reader-facing variant without them would be a registered sentence change, outside R8.24. A copy-table title edit drifts the README until `build.py --result-blocks` runs.
- Export lines the home does not show (phase 3, phase-1 receipts and the rest) appear in no `findings` block; they remain available as `result:<id>` blocks.
- The claims-trace self-test's "non-kit generated block in the kit" case now copies the `p3-l1` result block, because the findings block holds only kit-stateable cards.

## Alternatives considered

- **Keep every export line in the block and add titles beside it.** Rejected: the README would show sentences the home does not, failing "README sentences equal the site home's".
- **A caption registered in the sentence registry.** Rejected: the caption is generator copy, not a sentence with slots; the copy table already holds the cards' titles and is linted by the same rules.
- **Hand-written titles in the README outside the block.** Rejected: they would not be drift-checked against the home.

## Revisit trigger

Reopen when the home's findings cards change in number or kind (a fourth card, a card without a pick), or when R8.28's reproduce-results page or R8.29's launch kit needs the full export in a reader doc.
