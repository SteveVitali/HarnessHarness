# ADR-0508: REQ-LC-205 is amended to the current README quickstart line; its byte-identity check goes to Round 9 (GATE-G48)

- **Status:** Accepted. The amendment is the operator's ruling at GATE-G48 (GATE DECISIONS 2026-12-23T21:23:07Z, item 3, received 2026-12-23T21:08:48Z: "Accept the new line by ADR (Recommended)"). An agent wrote this record and does not sign.
- **Date:** 2026-12-23
- **Ticket:** GATE-G48 (manifest 400); row DF-CAP8.1-3 (its quickstart part)
- **Requirement ids:** amended: REQ-LC-205 (alias REQ-LC-003, merged-with). Cited: REQ-LC-232 (R8.31).
- **Spec:** `docs/program/launch/launch-spec.md` §4.3 (REQ-LC-205, `AC-4.3-5`; Q-L46) and §4.1 (REQ-LC-003). Manifest `## Spec amendments applied` line of 2026-12-23. CAP8.1 finding 1.
- **Rung (ADR-0024 obligation):** an explicit non-contract note. No README, script or code change follows from this ADR.

## Context

REQ-LC-205: "The `quickstart` and `quickstart-live` blocks SHALL stay byte-identical to `844f199d`". CAP8.1 found that one comment line of the `quickstart` block differs. R8.31 (`466afcf0`, 2026-12-09) changed

`# → {"kind":"result","payload":{"connectivity":"ok", …}}`

to

`# → {"exit_class":"ok","kind":"result","payload":{"connectivity":"ok", …}}`

with no ADR and no byte pin. The `quickstart-live` block is identical, and `check-quickstart.sh`'s assertions are unchanged.

## Decision

1. **REQ-LC-205's reference bytes for the `quickstart` block are the block as it stands at `main` `c1f6aa8d`,** which carries the line above with `"exit_class":"ok"`. The `quickstart-live` block keeps `844f199d` as its reference. Every other clause of REQ-LC-205 and REQ-LC-003 stands.
2. **No README change is made.** The line is not reverted.
3. **The byte-identity check is owed later.** A check that compares both blocks to their reference bytes, in a run record and in CI, is routed to the Round-9 scoped insert. Owner: the operator, who schedules that insert (GATE-G48 items 9 and 12). Trigger: the Round-9 `decompose-spec mode=extend` run. Until it lands, REQ-LC-205 and REQ-LC-003 stay PARTIAL and routed, never satisfied.

## Consequences

- DF-CAP8.1-3's quickstart part is decided; its byte-identity leg and DOC8.1's three reader-doc lines keep the row open.
- `check-quickstart.sh` stays the executed check of the block's assertions.

## Alternatives considered

- **Revert the line to `844f199d`.** Offered at GATE-G48; not chosen.
- **Count the id MET-DIFFERENTLY now.** Rejected: the byte-identity leg is not built.

## Revisit trigger

Reopen this ADR if the README `quickstart` or `quickstart-live` block changes again, or when the Round-9 byte-identity check lands.
