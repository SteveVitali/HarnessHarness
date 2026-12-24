# Round 9 — coverage register (DF rows, REQ-L ids, doc gaps)

**Status:** registration seed, written 2026-12-24 with the [decomposition record](2026-12-24_round9-decomposition.md); Phase-4 review folded back the same day (rows resequenced; recomputed here: DF-CAP8.2-2 → R9.12 at 421, CAP9.1 at 422). This base is frozen by sha256 at GATE-G50; every later change is an entry in the append-only amendments record `2026-12-24_round9-amendments.jsonl` (R9.2's guard leg reads the two together; absent until the first entry), each citing a PASSED gate or a landed insert. Machine-readable companion: [json](2026-12-24_round9-coverage.json) (`hh-round9-coverage/1`). This register maps Round-9 work; the [Round-8 register](2026-11-30_round8-coverage.md) stays the owner of record for every Round-8 owner (append-only, the Round-7 supplemental-ownership precedent). **A routed id is routed, never satisfied**; this register earns no verdict.

Basis: the GATE-G48 operator rulings (`docs/build/readouts/GATE-G48.md`, 26 ids not satisfied after the rulings), the CAP8.2 routing register `docs/build/reports/round8/ROUTING_REGISTER.md` (37 ids at CAP8.2 time), `bash scripts/deferrals-open.sh` (17 open rows at 2026-12-24) and DOC8.1's run ledger (two doc gaps).

## Rules

- C1 every open DEFERRALS row at registration maps to exactly one Round-9 row (its exit runs there, or is decided at a named gate and run by the follow-up row)
- C2 every REQ-L id not satisfied after the GATE-G48 rulings maps to exactly one Round-9 row, or to deferred_beyond_round9 with a reason
- C3 a routed id is routed, never satisfied; this register earns no verdict (CAP9.1 does)
- C4 the Round-8 register 2026-11-30_round8-coverage.{md,json} stays the owner of record for the Round-8 owners; this register maps Round-9 work only (the Round-7 supplemental-ownership precedent)
- C5 Track 2 owns no Round-8 unsatisfied id; ids appended by the post-GATE-G51 insert's spec amendment are owned at that insert through an amendments-record entry
- C6 the base (this file and its json) is frozen at the GATE-G50 readout sha256; every later change is an entry in the amendments record, never an edit of the base

## 1. REQ-L ids not satisfied after GATE-G48 (26)

| id | verdict after GATE-G48 | Round-8 owner | live home | Round-9 row | role |
|---|---|---|---|---|---|
| REQ-LA-009 | PARTIAL | R8.10 | DF-R8.10-1 | R9.7 (411) | exit as ruled at GATE-G52 item 2 |
| REQ-LA-014 | PARTIAL | R8.10 | DF-R8.10-2 | R9.7 (411) | exit as ruled at GATE-G52 item 3 |
| REQ-LA-206 | PARTIAL | R8.16 | DF-R8.16-1 | R9.7 (411) | exit as ruled at GATE-G52 item 1 |
| REQ-LA-215 | PARTIAL | R8.16 | DF-CAP8.1-2 | R9.3 (405) | fix + site test |
| REQ-LB-207 | PARTIAL | R8.15 | DF-R8.15-2 | R9.3 (405) | fix + site test |
| REQ-LB-223 | PARTIAL | R8.14 | DF-CAP8.1-2 | R9.3 (405) | fix + site test |
| REQ-LB-224 | PARTIAL | R8.14 | DF-CAP8.1-2 | R9.3 (405) | fix + site test |
| REQ-LB-228 | AT-RISK-INTEGRATION | R8.14 | DF-CAP8.1-2 | R9.3 (405) | fix + site test |
| REQ-LC-003 | PARTIAL | R8.24 | DF-CAP8.1-3 | R9.4 (406) | byte-identity leg (alias of REQ-LC-205) |
| REQ-LC-205 | PARTIAL | R8.24 | DF-CAP8.1-3 | R9.4 (406) | byte-identity leg (ADR-0508 reference bytes) |
| REQ-LC-019 | PARTIAL | R8.19 | DF-CAP8.1-3 | CAP9.1 (422) | verdict only: DOC8.1 landed the line at f9e2d4a2 |
| REQ-LC-229 | PARTIAL | R8.24 | DF-CAP8.1-3 | CAP9.1 (422) | verdict only: DOC8.1 landed the line at f9e2d4a2 |
| REQ-LC-231 | PARTIAL | R8.19 | DF-CAP8.1-3 | CAP9.1 (422) | verdict only: DOC8.1 landed the line at f9e2d4a2 |
| REQ-LC-256 | PARTIAL | R8.19 | DF-CAP8.1-3 | CAP9.1 (422) | verdict only: DOC8.1 landed the line at f9e2d4a2 |

### Deferred beyond Round 9 (12)

| id | verdict after GATE-G48 | Round-8 owner | reason |
|---|---|---|---|
| REQ-LE-140 | WAIVED(ADR-0499) | R8.33 | waived with the launch freeze (operator, GATE DECISIONS 2026-12-16T03:10:57Z); revisit trigger a public-surface change merged before the posts, or a new freeze — Round 9's public-surface merges fire it and the manifest's hold rule answers it; Round 9 schedules no freeze and no post |
| REQ-LH-017 | WAIVED(ADR-0499) | R8.33 | waived with the launch freeze (operator, GATE DECISIONS 2026-12-16T03:10:57Z); revisit trigger a public-surface change merged before the posts, or a new freeze — Round 9's public-surface merges fire it and the manifest's hold rule answers it; Round 9 schedules no freeze and no post |
| REQ-LC-230 | WAIVED(ADR-0504) | R8.28 | posting legs waived after the HUMAN-H25 decline (GATE-G48 item 1); revisit trigger any later operator decision to post; Round 9 schedules no post |
| REQ-LE-107 | WAIVED(ADR-0504) | R8.29 | posting legs waived after the HUMAN-H25 decline (GATE-G48 item 1); revisit trigger any later operator decision to post; Round 9 schedules no post |
| REQ-LE-136 | WAIVED(ADR-0504) | R8.32 | posting legs waived after the HUMAN-H25 decline (GATE-G48 item 1); revisit trigger any later operator decision to post; Round 9 schedules no post |
| REQ-LE-137 | WAIVED(ADR-0504) | HUMAN-H25 | posting legs waived after the HUMAN-H25 decline (GATE-G48 item 1); revisit trigger any later operator decision to post; Round 9 schedules no post |
| REQ-LE-142 | WAIVED(ADR-0504) | HUMAN-H25 | posting legs waived after the HUMAN-H25 decline (GATE-G48 item 1); revisit trigger any later operator decision to post; Round 9 schedules no post |
| REQ-LE-143 | WAIVED(ADR-0504) | R8.29 | posting legs waived after the HUMAN-H25 decline (GATE-G48 item 1); revisit trigger any later operator decision to post; Round 9 schedules no post |
| REQ-LE-144 | WAIVED(ADR-0504) | HUMAN-H25 | posting legs waived after the HUMAN-H25 decline (GATE-G48 item 1); revisit trigger any later operator decision to post; Round 9 schedules no post |
| REQ-LE-146 | WAIVED(ADR-0504) | R8.33 | posting legs waived after the HUMAN-H25 decline (GATE-G48 item 1); revisit trigger any later operator decision to post; Round 9 schedules no post |
| REQ-LE-147 | WAIVED(ADR-0504) | R8.33 | posting legs waived after the HUMAN-H25 decline (GATE-G48 item 1); revisit trigger any later operator decision to post; Round 9 schedules no post |
| REQ-LH-031 | WAIVED(ADR-0504) | R8.33 | posting legs waived after the HUMAN-H25 decline (GATE-G48 item 1); revisit trigger any later operator decision to post; Round 9 schedules no post |

## 2. Open DEFERRALS rows at registration (17)

| row | status | ids carried | Round-9 row | note |
|---|---|---|---|---|
| DF-R8.10-1 | OPEN | REQ-LA-009 | R9.7 (411) | GATE-G52 item 2 decides: a p4c.*@2 template slot plus check-site's sentences leg over the already-pinned p4-levels-gen3 input, a rewording by amendment and ADR, or stay PARTIAL (a parity experiment is out of Round 9) |
| DF-R8.10-2 | OPEN | REQ-LA-014 | R9.7 (411) | GATE-G52 item 3 decides: a record change through the Round-9 batch, or stay PARTIAL |
| DF-R8.16-1 | OPEN | REQ-LA-206 | R9.7 (411) | GATE-G52 item 1 decides: authorize the pin of the 220 P4-C r5c stores, or stay PARTIAL |
| DF-CAP8.1-2 | OPEN | REQ-LA-215, REQ-LB-223, REQ-LB-224, REQ-LB-228 | R9.3 (405) | site fix |
| DF-R8.15-2 | OPEN | REQ-LB-207 | R9.3 (405) | site fix (shares chart (a)'s spec with DF-CAP8.1-2) |
| DF-R8.21c-1 | OPEN | — | R9.3 (405) | mutation-harness target check (CAP8.1's proposed fix) |
| DF-R8.29-2 | OPEN | — | R9.3 (405) | review-tool internal-profile overlay |
| DF-CAP8.1-3 | PARTIAL | REQ-LC-003, REQ-LC-205 | R9.4 (406) | the byte-identity part (its DOC8.1 part landed); flips DONE at R9.4 |
| DF-R8.32-1 | OPEN | — | R9.4 (406) | hero caption |
| DF-CAP8.1-6 | OPEN | — | R9.5 (407) | CC1 residuals (shares the Status parser with DF-R8.26-1) |
| DF-R8.26-1 | OPEN | — | R9.5 (407) | changelog-candidates WITHHELD rule |
| DF-R8.24a-1 | OPEN | — | R9.5 (407) | temp-file cleanup in three scripts |
| DF-R8.34-2 | OPEN | — | R9.3 (405) | SIGPIPE-safe match; R9.3 is the first Round-9 ticket that touches scripts/ci/ (the row's earlier trigger) |
| DF-R8.21a-1 | OPEN | — | R9.6 (408) | nine test readers to the shared codec |
| DF-R8.29-1 | OPEN | — | R9.6 (408) | root cause, then a fix or a recorded follow-up |
| DF-R8.30-1 | OPEN | — | R9.6 (408) | root cause, then a fix or a recorded follow-up |
| DF-CAP8.2-2 | OPEN | — | R9.12 (421) | GATE-G52 item 4 decides: keep off, verify and run GH-7 after HUMAN-H37's merge checkpoint, or WONTFIX |

Deferred beyond Round 9: none at registration. A GATE-G52 ruling of "stay PARTIAL", "keep off" or "WONTFIX" moves its row to the deferred table by a dated DEFERRALS disposition and an amendments-record entry, never by an edit of this base.

## 3. Doc gaps DOC8.1 left (2)

| gap | Round-9 row |
|---|---|
| docs/reproduce-results.md still links the 2026-11-30 spend summary | R9.4 (406) |
| docs/results/README.md's phase-records table has no GAP-DX1 results row | R9.4 (406) |

## 4. Counts

| Round-9 row | REQ-L ids | DF rows | doc gaps |
|---|---|---|---|
| R9.3 | 5 | 5 | 0 |
| R9.4 | 2 | 2 | 2 |
| R9.5 | 0 | 3 | 0 |
| R9.6 | 0 | 3 | 0 |
| R9.7 | 3 | 3 | 0 |
| R9.12 | 0 | 1 | 0 |
| CAP9.1 | 4 | 0 | 0 |
| deferred beyond Round 9 | 12 | 0 | 0 |
| **total** | **26** | **17** | **2** |

Track 2 (R9.1, GATE-G51, R9.8…HUMAN-H37) owns no Round-8 unsatisfied id: REQ-LA-216…REQ-LA-229 are MET for the Round-8 window. Requirement ids for a re-run are appended by the spec amendment the post-GATE-G51 insert writes (ids are append-only) and owned at that insert through an amendments-record entry; CAP9.1 verdicts them.
