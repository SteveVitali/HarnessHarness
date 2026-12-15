# L-10 review sheet (spec D7.3), evidence gathered 2026-12-15

The checklist is yours to judge and sign. This sheet lists what I checked and what only you can judge. README.md is byte-identical at launch commit `3d6472a6` and current main `91549f47`.

| # | Item | What I found | Yours to look at |
|---|---|---|---|
| 1 | README first screen: light/dark, desktop/mobile | Holds. Captured from github.com today in all four combinations: all four badges and the hero load, the right hero variant per theme, alt text present, no sideways scroll. **Flaw:** in the hero, "append-only, hash-chained" runs slightly past the edge of the "Run ledger" box | the four PNGs, hashed below |
| 2 | Every diagram renders in both themes | Holds on earlier captures (R8.20, 2026-12, light and dark, each read). Not re-captured today; I found no diagram-line edits in the four pages since R8.24 | [concepts](https://github.com/SteveVitali/HarnessHarness/blob/main/docs/concepts.md), [how experiments work](https://github.com/SteveVitali/HarnessHarness/blob/main/docs/how-experiments-work.md), [architecture](https://github.com/SteveVitali/HarnessHarness/blob/main/docs/architecture.md) |
| 3 | Findings are the same sentences in README, site home and write-up | Holds. Every finding sentence in the README block was found word for word on the live site home and in the write-up. The README's closing note about the baseline is in the write-up but not on the site home; it isn't a finding | - |
| 4 | HF paragraph plain and respectful; no vendor logo | It says our rates are lower in its second sentence and ends "a separate measurement, not a re-run of that board". The no-logo check is part of L-8, which you accepted | tone: README, "How this relates to the Hugging Face harness leaderboard" |
| 5 | Quickstart, code-only clone, tutorial and reproduce steps run on clean macOS and Linux | **Partly.** Release, full-clone and code-only paths: 3 of 3 runs passed on each platform (a fresh work directory on the operator's Mac, a fresh container for Linux). The tutorial's commands are checked against an example card. The reproduce guide ran from a clean clone on macOS only (20 of 21 commands exited 0; the other is a documented refusal). I found no Linux run of it | whether that's enough |
| 6 | status.md Current state dated, sources open | Holds. Dated 2026-12-10; every linked repo file in the table exists. I did not open the five site links one by one. The Dataset row names its source as plain text, not a link | [status](https://github.com/SteveVitali/HarnessHarness/blob/main/docs/status.md) |
| 7 | Nothing reads as promotion; negatives come first | The two headline negatives sit in the finding titles themselves | tone: README and [site home](https://stevevitali.github.io/HarnessHarness/) |
| 8 | CHANGELOG 0.2.0 is a user summary, ids resolve | Ids hold: `check-changelog.sh 0.2.0` OK, 33 bullets, 62 ids | whether it reads as a summary: [CHANGELOG](https://github.com/SteveVitali/HarnessHarness/blob/main/CHANGELOG.md) |
| 9 | Cold-reader record attached and passed | Holds for the agent test (3 of 3 sessions). The human reader is waived, not passed | - |

## Screenshots (not committed)

Headless Chrome on the repository page at main `91549f47`, 1280 and 390 wide, light and dark.

- `readme-desktop-dark.png` sha256 `193901bb2bccde8b356fdc2725ab3e4a109a6b7d2516775bac3fd5e1aade955e`
- `readme-desktop-light.png` sha256 `bd9b25e5481e72ceb9ad54ea7896fc42499a3d31edb369f53778e8a941efd960`
- `readme-mobile-dark.png` sha256 `4f91a414aff783f8856cd88367ed196c5d69b1faebcce55af8fb1f4e3c91bff6`
- `readme-mobile-light.png` sha256 `c8c6395fdf61f6a925e46f85eb5f25e63937d7a7e5684e76ea1e0ebb9561df38`

## Operator decision

Operator 2026-12-15T18:30:28Z, verbatim: "I reviewed all nine and sign L-10 with both notes". The notes are item 5 (no Linux run of the reproduce guide found) and the hero overflow in item 1 (DF-R8.32-1). The GATE-G45 readout carries the signed checklist when the gate is signed. The evidence column was gathered by the coordinator, which signs nothing.
