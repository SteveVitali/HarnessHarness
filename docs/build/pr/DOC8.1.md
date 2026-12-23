# DOC8.1 — post-launch docs refresh (manifest 401, Round 8's last row)

PR [#518](https://github.com/SteveVitali/HarnessHarness/pull/518), opened 2026-12-23T22:16:34Z on the content commit `f9e2d4a2`. It is stacked on #517 (head `35c64a3d`: CAP8.1, CAP8.2 and the GATE-G48 records).

- Contract: `docs/tickets/401_DOC8.1__docs.md`, with its dated GATE-G48 note.
- Run ledger: `docs/build/runs/DOC8.1.md`.

**Requirement and ruling ids:**

- The row owns no REQ-L id (spec §7.1 "REQ-LH").
- It contributes to REQ-LC-229, REQ-LC-231, REQ-LC-256 and REQ-LC-019 (the DOC8.1 part), and to REQ-LH-028 and REQ-LH-032. It touches RI-01…RI-16.
- Rulings: GATE-G48 PASSED, 2026-12-23T21:23:07Z. Item 9: "Reader docs to DOC8.1, rest to Round 9 (Recommended)".
- No ADR.

## What changes

- **`docs/status.md`, Current state:**
  - the LP2 records of 2026-12-22;
  - GAP-DX1 `inconclusive{unresolved_cell}`, establishing no cause;
  - Round 8 accepted at GATE-G48;
  - no launch (HUMAN-H25; ADR-0504);
  - the 2026-12-23 live read (LR-3) and deploy check (VD-2).
- **`docs/results/README.md`, narrative:** the gap analysis v2, the GAP-DX1 result, and both dataset pins.
- **The GATE-G48 reader-doc lines:**
  - the FAQ answer: 227 → 149 words, with its spend link fixed;
  - the `docs/evidence.md` [results-site] and [config-sweep] cards;
  - the tutorial's last-executed line, now at `35c64a3d` (executed).
- **agent-docs:** `AGENTS.md` and `docs/AGENTS.md`.

## Verification (at `f9e2d4a2`)

- All doc checkers are green in working-tree and `--head` modes. The claims trace reports 256 numerals and 0 findings; its record is `docs/build/reports/launch/2026-12-23-claims-trace-f9e2d4a2.json`.
- `check-site.sh` is green in both profiles, and the checker self-tests are green.
- The public site build is byte-identical to `c1f6aa8d` after commit-id normalization (98 of 98 files).
- An independent review returned accept with fixes; the fixes were applied and re-confirmed.

Never merge (`mergePolicy: OPERATOR`).
