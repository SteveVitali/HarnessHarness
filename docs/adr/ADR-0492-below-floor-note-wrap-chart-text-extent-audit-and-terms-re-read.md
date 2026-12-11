# ADR-0492: The below-floor note wraps inside the track, the chart audit bounds every chart text, and the REQ-LE-017 re-read of 2026-12-11 (R8.31c)

- **Status:** Proposed. The agent made this decision inside the R8.31c contract (manifest row 382e), under its dispatch pre-authorization (GATE DECISIONS 2026-12-11T21:26:55Z, "Dispatch R8.31c (Recommended)") and the operator's rulings Q1 "Record it, residual risk (Recommended)", Q2 "Set to 'undated' (Recommended)" (same row) and "Take it in within R8.31c (Recommended)" (2026-12-11T21:31:12Z, the AUP update). It decides nothing for the operator: L-1, L-8 and GATE-G45 are measured by R8.32 attempt 4 and the operator.
- **Date:** 2026-12-11
- **Ticket:** R8.31c (manifest 382e)
- **Requirement ids:** cited, not owned: REQ-LB-210, REQ-LB-213, REQ-LB-214, REQ-LB-216, REQ-LB-219 (R8.13); REQ-LB-246, REQ-LB-247 (R8.18); REQ-LE-017 (R8.3); REQ-LE-008 (R8.15); REQ-LE-127, REQ-LE-131, REQ-LE-132, REQ-LE-136, REQ-LH-029 (R8.32); REQ-LE-135 (GATE-G45); REQ-LA-001, REQ-LE-118…REQ-LE-120.
- **Spec:** `docs/program/launch/launch-spec.md` §3.3 (the chart kit), §6.1 (REQ-LE-017), §6.4.1 (L-1, L-8), §7.6.1 (RI-01…RI-16); contract `docs/tickets/382e_R8.31c__spend-floor-note-fit-and-terms-reread.md`; planning record `docs/build/planning/2026-12-11_R8.31c-insert-review.md`.
- **Rung (ADR-0024 obligation):** an explicit non-contract note. This is a site-generator and checker change plus a terms-record append. It makes no `hh-embed/1`, kernel or Rust change.

## Context

R8.32's third attempt found L-1 red. S-8 review run 3 (`docs/build/reports/site-review/2026-12-11-review-run-3.json`) read A2 ("No clipped text box") red on `/spend/`. At 390 px and in the 320 px reflow probe, five copies of the floor note "under the log axis floor; stated, not drawn" run past the right edge of the "Spend — inference vs compute" chart.

- **Root cause.** R8.31a's `below_floor` branch in `scripts/site/hhsite/charts/kernel.py` (`56598b26`, ADR-0489 decision 6) wrote the note with one `_text` call at the track start. It made no width check and did not go through REQ-LB-214's placer. The note is 43 characters, which the kit estimates at 335.4 px (0.6 em at 13 px). The compact render's track is 10–330 px in a 340-wide viewBox, so the note ended at 345.4 px.
- **Why CI missed it.** Check-site's chart audit bounded only legend keys (`key_overflow`, R8.17), and the S-8 review runs only at gates.
- **Re-measured at the base `acf65e0c` before any fix** (run ledger AC-1). There are 820 chart texts per profile, and exactly these five lie outside their viewBox. A local `shoot.py` run on `/spend/` read A2 red on the four 390 shots and both 320 probes, and green on the eight 768 and 1440 shots.
- **The ruling folded in the re-read.** Insert ruling of 2026-12-11T20:50:40Z: "Insert a site-fix row (Recommended)". REQ-LE-132 requires the REQ-LE-017 terms re-read "≤ 14 days before posting".

## Decision

1. **The note wraps inside the track.** `_note_lines` (in `kernel.py`, registered in `derive.LAYOUT_FUNCS`) works as follows:
   - It returns the note as one line when the note fits the track.
   - Otherwise it returns two lines. It breaks at the last clause boundary (`; `) where both lines fit, or else at the last word boundary where both lines fit.
   - It raises `GuardError` when no two-line break fits.

   Each line is its own `<text class="ck-note">`, set 17 px apart (`NOTE_STEP`). A wrapped note grows the row by `GROW`, as the kit's other second-line patterns do. If the row's values already fell to the second line, a wrapped note would collide with them, so the kernel raises `GuardError` instead. This extends the kit's width rule; it is not REQ-LB-214's fallback. Moved whole to a second row, the note would still be 335.4 px against a 320 px track. A note never renders clipped. The value labels, `data-src`, axis ticks, marks, `SIZE`, `RENDERS`, the placer and every other row kind are unchanged.
2. **The note's text stays.** `SPEND_FLOOR_NOTE`, the data-table note cell and the wide render are byte-identical. The compact render carries the same words in the same order on two lines ("under the log axis floor;" / "stated, not drawn"); only the whitespace at the break differs. ADR-0489 binds the five values and the `usd-log` ticks, not the note's words. A reword was not needed, so none was made (contract § What the claims binding allows).
3. **The chart audit bounds every chart text.** `audit.text_overflow` reports each `<text>` in an `svg[data-chart]` whose estimated extent leaves the chart's viewBox. The estimate uses REQ-LB-214's 0.6 em at the kit's `SIZE`, through `geom.text_width`. Check-site files these findings under its existing `a11y-static` leg, as it files `key_overflow`.
   - The anchors come from `audit.TEXT_ANCHORS`, one constant copied from `scripts/site/assets/kit.css` l.8–10: `.mono` and `.ck-tick` middle, `.ck-tick.lo` start, `.ck-tick.hi` end, any other text start.
   - That copy is a recorded coupling (CC1). A change to those `kit.css` lines must change the constant.
   - At the base, the check flags exactly the five notes in both profiles. At the fix it flags none, so the contract's precondition held and the check landed.
4. **The pins.**
   - `test_charts.py` leg `floor-note` fails at the base kernel, where the compact note ends at 345.4 px past the 330 px track end. It passes with the fix, which also adds two `GuardError` cases.
   - `test-check-site.sh` case `(r831c)` puts the one-line note back into the compact render of a built public `/spend/`. It expects the named `a11y-static` finding. Without the audit check, the same case reads only a `determinism` byte difference and reports a failure.
5. **The terms re-read (REQ-LE-017, REQ-LE-132).** Each of the seven entries got one read-only `curl -sSL` GET between 2026-12-11T21:29:30Z and 21:29:31Z (`date -u`). Each answered HTTP 200 at its own URL. The date line was found by fixed-string search in the served bytes; no web fetch was needed.

   | Entry | Retrieval (`from`–`to`) | Observed |
   |---|---|---|
   | anthropic-commercial-terms | 21:29:30Z–21:29:30Z | "Effective" `<time>` "Jun 17, 2025" (unchanged) |
   | anthropic-consumer-terms | 21:29:30Z–21:29:30Z | "Effective" `<time>` "Oct 8, 2025" (unchanged) |
   | anthropic-aup | 21:29:30Z–21:29:31Z | "Effective" `<time>` "Dec 8, 2026", the 2026-12-08 "Cryptography Update" (a material update) |
   | claude-code-legal | 21:29:31Z–21:29:31Z | undated; every binding condition note 55 quotes is present verbatim |
   | ollama-terms | 21:29:31Z–21:29:31Z | "Last updated: August 2026" (unchanged) |
   | hf-terms | 21:29:31Z–21:29:31Z | "Effective Date: September 15, 2022" (unchanged) |
   | claude-code-llm-gateway | 21:29:31Z–21:29:31Z | undated; REQ-LE-008's fragment is present inside a longer sentence |

   - **The AUP.** The record changes under the operator's 2026-12-11T21:31:12Z ruling: `date` becomes 2026-12-08, `date_text` becomes "Effective Dec 8, 2026", and one dated `reading` sentence is appended. The 2026-12-08 version adds a "Do Not Develop Cryptographic Attacks" section. The re-read found no benchmarking clause and no clause on publishing evaluation results.
   - **The gateway entry.** Under Q2, `date_text` becomes "undated (no effective or updated date on the page)", and one dated `reading` sentence is appended.
   - **Every entry** gets one appended retrieval whose `observed` equals its `date_text`. No earlier retrieval and no other field changed (RI-05).
   - **The re-read window.** The earliest appended `from` is 2026-12-11T21:29:30Z, so REQ-LE-132's 14 days support posting until 2026-12-25T21:29:30Z (future-ok: real-world: the REQ-LE-132 window end this re-read implies).
6. **The start pages are unchanged.** `README.md` is byte-identical to the base and to `5c686543`. The site home's `index.html` is byte-identical between the base build and the final-commit build once the build's own commit id is normalized (the method of contract 382e deliverable 5; commands and sha256 in the run ledger). The normalized tree diff over both profiles lists only `/spend/` (the fix) and `/about/` and `/method/` (the re-read).
7. **The local S-8 run is a diagnostic.** `shoot.py shoot --profile public` at the final code commit is a profile-only run that the tool marks partial, and it writes no `hh-site-review/1` record. L-1's evidence remains R8.32 attempt 4's official S-8 run against the deployed launch commit (REQ-LE-131).

## Consequences

- At the final code commit, `/spend/` at 390 and 320 px shows the note inside the chart. The compact fig-spend viewBox grows from 422 to 512 px high (five rows, 18 px each).
- Check-site now catches any chart text that leaves its chart, in both profiles, before a deploy. The `kit.css` anchor table has a second, cited reader.
- **GATE-G45 residual risks** (for the readout; recorded here at the operator's direction):
  - **(a) The AUP changed after the 2026-11-30 reading.** The About page now cites "Effective Dec 8, 2026". The 2026-12-08 version was read for benchmarking and publishing clauses only, not given a fuller legal reading.
  - **(b) The gateway quote leaves out a clause without an ellipsis (Q1).** The live page reads "Anthropic doesn't endorse, maintain, or audit third-party gateway products, and doesn't support routing Claude Code to non-Claude models through any gateway." The README, FAQ, About and Method keep the admission record's quote, "Anthropic doesn't support routing Claude Code to non-Claude models through any gateway". REQ-LE-008's verbatim fragment is on the page, and the meaning is the same.
  - **(c) The re-read window ends 2026-12-25T21:29:30Z** (future-ok: real-world: REQ-LE-132 window end). Posting after that needs a further re-read, which would re-open the affected items at a new launch commit (REQ-LE-136, REQ-LH-029).
- A future note too long for two lines, or a wrapped note on a row whose values already fell to the second line, stops the build with a `GuardError` instead of rendering clipped.

## Alternatives considered

- **A shorter compact-only note.** Rejected: the chart and its data table would word the note differently.
- **Dropping the note from the compact render.** Rejected: phone readers would lose why no mark is drawn.
- **Smaller chart text at ≤ 600 px in `kit.css`.** Rejected: it changes every chart, including the home (L-5), and conflicts with F7's ≥ 12 px at 390.
- **A general fit pass in `place.place` for every label.** Rejected: wider than the defect. The audit check covers the class instead.
- **Emitting the second line as a `<tspan>`.** Rejected: the scan and the audit measure each `<text>`, so a `<tspan>` line would escape them.
- **Reading the anchors from `kit.css` at audit time.** Rejected: it adds a CSS parser to the audit for three rules. The cited constant is smaller and reviewable.

## Revisit trigger

Reopen this ADR in any of these cases:
- `kit.css` l.8–10 (the chart text anchors) or the kit's `SIZE` or `MONO_ADVANCE` change.
- A chart needs a note longer than two lines, or a wrapped note on a row whose values fell to the second line.
- An S-8 review finds clipped chart text that `audit.text_overflow` did not flag.
- Posting is planned after 2026-12-25T21:29:30Z (future-ok: real-world: REQ-LE-132 window end), or any terms entry's date wording or binding condition changes before posting.
