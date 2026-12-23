# ADR-0509: REQ-LH-028 is met by CAP8.1's whole-round RI re-check for R8.32f, R8.32g and R8.36a (GATE-G48)

- **Status:** Accepted. The reading is the operator's ruling at GATE-G48 (GATE DECISIONS 2026-12-23T21:23:07Z, item 5, received 2026-12-23T21:09:06Z: "Accept the whole-round check by ADR (Recommended)"). An agent wrote this record and does not sign.
- **Date:** 2026-12-23
- **Ticket:** GATE-G48 (manifest 400); row DF-CAP8.1-7
- **Requirement ids:** met differently: REQ-LH-028.
- **Spec:** `docs/program/launch/launch-spec.md` §7.10 (REQ-LH-028, `AC-7.10-28`). `docs/build/reports/round8/CAPSTONE_GAP_ANALYSIS.md` § 5.
- **Rung (ADR-0024 obligation):** an explicit non-contract note. Gate record only.

## Context

REQ-LH-028: "Every Round-8 ticket SHALL re-check RI-01…RI-16 in its gap analysis, and CAP8.1 SHALL re-check them all." 53 of the 56 Round-8 run ledgers carry the per-ticket re-check. The run ledgers of R8.32f, R8.32g and R8.36a do not, and they are historical (RI-05). CAP8.1's § 5 re-checked RI-01…RI-16 over every Round-8 commit, including those three rows: 14 held, RI-05 and RI-15 held with operator-ruled departures, none violated.

## Decision

1. **CAP8.1's whole-round re-check stands in for the per-ticket re-check of R8.32f, R8.32g and R8.36a.** Their run ledgers are not edited and get no addenda.
2. **REQ-LH-028 reads MET-DIFFERENTLY(ADR-0509).** Its CAP8.1 clause is met as written; its per-ticket clause is met for those three rows by the whole-round check.

## Consequences

- DF-CAP8.1-7 closes DONE, citing this ADR.
- Later rounds keep the per-ticket re-check; this reading covers only the three named rows.

## Alternatives considered

- **Dated RI addenda to the three run ledgers.** Offered at GATE-G48; not chosen.

## Revisit trigger

Reopen this ADR if a later read finds an RI violation in R8.32f, R8.32g or R8.36a that CAP8.1's re-check missed.
