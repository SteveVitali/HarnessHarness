# CAP9.1 — Round-9 gap analysis (manifest 422)

Independent, fresh-context gap analysis of Round 9. Records and one build tool only: no public surface, no signed record, no spend, no crate change. `mergePolicy: OPERATOR`.

**Verdicts** (written and hashed before any Round-9 run ledger or PR body was opened): 26 REQ-L ids: 7 MET, 2 MET-DIFFERENTLY, 12 WAIVED, 5 PARTIAL. 18 DF rows: 14 MET, 1 PARTIAL, 3 MISSING (deferred by the operator). 2 doc gaps: MET.

**Gaps found, rowed and not repaired**

- DF-CAP9.1-1 (public site): REQ-LB-223's table column for HF's own Wilson interval is missing, and no open row carried it.
- DF-CAP9.1-2 (public docs): the evidence card's dataset pin (REQ-LC-256, REQ-LC-019) and four other reader docs went out of date when Round 9 landed; DOC9.1 owns them.
- DF-CAP9.1-3 (CI): `printf` into `grep -q` under `pipefail` turned main red once at `a2b1733f`; 21 scripts match the form.
- DF-CAP9.1-4 (CI): a site-battery fixture sits at the page-size cap and failed once by one byte.
- DF-CAP9.1-5 (tests): 23 Rust test files leave temporary directories behind.

**Checks:** RI-01…RI-16 hold. Only R9.11 changed `inputs.json`. No signed record changed. ADR-0499's note is present, answered by the hold rule, and was written late. Both frozen matrices (rounds 6 and 8) reproduce byte for byte.

**Tool:** `cap6_gap_hunt.py` gains `--round 9` in place, with tests; `--round 8` now refuses to write its frozen outputs in place.

Report: `docs/build/reports/round9/CAPSTONE_GAP_ANALYSIS.md` · Run ledger: `docs/build/runs/CAP9.1.md`

🤖 Generated with [Claude Code](https://claude.com/claude-code)
