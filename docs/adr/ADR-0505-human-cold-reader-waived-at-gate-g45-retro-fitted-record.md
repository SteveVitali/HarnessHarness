# ADR-0505: The human cold reader is waived at GATE-G45 (retro-fitted record, GATE-G48)

- **Status:** Accepted. The waiver is the operator's ruling of 2026-12-15; GATE-G48 item 2 (GATE DECISIONS 2026-12-23T21:23:07Z, received 2026-12-23T21:08:48Z: "Accept and record them (Recommended)") asks that it be recorded here. An agent wrote this record and does not sign.
- **Date:** 2026-12-23 (records rulings of 2026-12-15)
- **Ticket:** GATE-G48 (manifest 400); row DF-CAP8.1-4
- **Requirement ids:** departed from, by ruling: REQ-LE-127's human-reader clause (alias REQ-LC-249). Cited: REQ-LE-126 (ADR-0491).
- **Spec:** `docs/program/launch/launch-spec.md` §6.4 (REQ-LE-127; Q-L49, Q-L70, RV-15). Records: `docs/build/readouts/GATE-G45.md`, `docs/build/readouts/HUMAN-H24.md`.
- **Rung (ADR-0024 obligation):** an explicit non-contract note. A retro-fitted record of a gate ruling; no code follows.

## Context

REQ-LE-127 asks for one human reader recorded `human-completed` at HUMAN-H24, and says "its absence blocks unless the operator waives it in verbatim words". No human reader was run. The operator's recorded words:

| Received | Location | Operator's words |
|---|---|---|
| 2026-12-15T17:08:04Z | LEDGER GATE DECISIONS row "HUMAN-H24 act 1 human cold reader" | "Waive it at GATE-G45" |
| 2026-12-15T18:26:06Z | LEDGER GATE DECISIONS row "GATE-G45 L-5 human sub-item"; `docs/build/readouts/GATE-G45.md` (HUMAN-H24 pointers block) | "I waive the human cold reader for GATE-G45 (Recommended)" |

The first row says it "is not itself the waiver"; the second is. CAP8.1 found no ADR recording it (finding 12), so REQ-LE-127 stayed PARTIAL under DF-CAP8.1-4.

## Decision

1. **The human cold-reader sub-item of L-5 is waived** in the operator's words of 2026-12-15T18:26:06Z. It stays listed as waived and is never reported as passed; there is no `human-completed` record.
2. **The agent leg is unaffected.** Round 2's three valid sessions passed and carried (ADR-0491).
3. **REQ-LE-127 reads MET** at GATE-G48, on this ADR and ADR-0491.

## Consequences

- No claim of a human reader's result appears on any surface.
- DF-CAP8.1-4 closes with the other rulings of GATE-G48 item 2.

## Alternatives considered

- **Run a human reader now.** Not asked for; the launch was not posted.
- **Leave the id PARTIAL.** Offered at GATE-G48; the operator chose to record the ruling.

## Revisit trigger

Reopen this ADR if a human cold reader is run, or if a later launch round needs the L-5 human sub-item.
