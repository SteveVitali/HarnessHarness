# ADR-0514: The `disclosures` member of `hh-gap-dx-results/1`, recorded as built

- **Status:** Accepted as built. This is a retrospective record of a member R8.37 added (commit `9d583e25`, 2026-12-22) without an ADR (DF-CAP8.1-6 item g). It records the member and does not change it: the member is in records that GATE-G47 accepted, and R9.5's contract keeps it. An agent wrote this record and does not sign.
- **Date:** 2026-12-25
- **Ticket:** R9.5 (manifest 407), recording R8.37 (manifest 394)
- **Requirement ids:** REQ-LA-227 (the GAP-DX1 class published verbatim), REQ-LA-229. DF row DF-CAP8.1-6 (item g).
- **Spec:** `docs/tickets/407_R9.5__script-hygiene.md` deliverable 1g. `crates/hh-runner/src/bin/gap_dx1.rs` (`results`; read only, Rust is R9.6's). R8.37's contract 394. The GATE-G47 readout.
- **Rung (ADR-0024 obligation):** an explicit non-contract note. This ADR records a lab record schema member, not the canonical kernel contract ladder.

## Context

`hh-gap-dx-results/1` is the GAP-DX1 results record that `gap_dx1 results` writes. R8.35 (`ccc416f3`) defined it without a `disclosures` member. Its sibling `hh-gap-dx-prereg/1` already kept `design/disclosures` from the declaration. R8.37 added an optional sixth argument to `gap_dx1 results`. It names an `hh-gap-dx-disclosures/1` record, and the emitter copies that record's items into the results record and pins it. No ADR recorded the schema change. CAP8.1 found the gap.

## Decision

The member stands as R8.37 built it.

1. **Shape.** `disclosures` is a list of `{id, text}` items copied verbatim from a committed `hh-gap-dx-disclosures/1` record: `{schema, ticket, window, recorded_at, items}`. The emitter refuses a record of another schema, an empty item list, or any item with an empty `id` or `text`. `pins.disclosures` pins the source record by path and sha256, as the other pins work.
2. **Optional and analysis-free.** Without the argument the record has no `disclosures` member and no such pin, which keeps R8.35's shape. The disclosures are facts about the window and the archive, never analysis. `crates/hh-runner/tests/r8_37.rs` asserts that the record minus `disclosures` and its pin equals the undisclosed record.
3. **As committed.** `docs/build/reports/2026-12-22-gap-dx1-g49-results-disclosed.json` carries three items (`request_fingerprint_not_supplied`, `archive_scope`, `freeze_order`) from `docs/build/reports/2026-12-22-gap-dx1-g49-disclosures.json`. The site's `dx1-results` input is this disclosed record (GATE-G47 readout, records table).

## Consequences

- A reader of `hh-gap-dx-results/1` must accept an optional `disclosures` member and an optional `pins.disclosures`. The site builds from the disclosed record today. No consumer treats the member as an outcome.
- A later version that changes the member's shape needs a new schema version and its own ADR, because signed records carry this one.

## Alternatives considered

- **Remove the member.** Rejected: GATE-G47 accepted the records that carry it, and the contract keeps it.
- **Version the schema to `hh-gap-dx-results/2` retroactively.** Rejected: the frozen records would then misname their schema.

## Revisit trigger

Reopen this ADR when another GAP-DX run writes results with disclosures, or when a consumer starts reading the disclosures as analysis.
