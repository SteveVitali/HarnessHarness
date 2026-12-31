# CAP9.2 — Round-9 closure (manifest 423)

Closes Round 9's books and drafts the GATE-G55 readout (`Status: PENDING`). Records and one build tool only: no public surface, no signed record, no spend, no crate change. `mergePolicy: OPERATOR`.

- **Both sums: 505/522**, from 496/522 after GATE-G48. Nine ids move, all on CAP9.1's verdicts. The denominator did not change.
- **Spend: nothing billed on record.** The GAP-DX1 re-run is `n/a{dx1_rerun_declined}`.
- **Live site verified at main `7edb7e5a`:** 100 files, 0 mismatches. Release, settings and Pages read as before; GH-7 is off.
- **Routing:** 17 unsatisfied ids and 9 open DEFERRALS rows, each with an owner and a trigger. A routed id is not a satisfied one.
- **New finding:** 44 merged ADRs still read `Proposed`, eight of them from Round 9. GATE-G55 items 11 and 12 ask the operator about them. No status was changed.

**Tool:** `cap5_closure.py` gains `--round 9` in place, with 10 new test cases. The Round-8 outputs reproduce byte for byte at `e36b963b`. The default output reproduces at `20bdd7d0` except for three fields that describe the run.

DF rows routed, none opened or closed: DF-R8.10-1, DF-R8.16-1, DF-CAP8.2-2, DF-R9.15-1, DF-CAP9.1-1 to DF-CAP9.1-5. Requirement ids owned: none.

Report: `docs/build/reports/round9/CAPSTONE_CLOSURE.md` · Readout: `docs/build/readouts/GATE-G55.md` · Run ledger: `docs/build/runs/CAP9.2.md`

🤖 Generated with [Claude Code](https://claude.com/claude-code)
