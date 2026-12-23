# ADR-0506: The first X post carries no image (retro-fitted record, GATE-G48)

- **Status:** Accepted. The exception is the operator's ruling of 2026-12-15; GATE-G48 item 2 (GATE DECISIONS 2026-12-23T21:23:07Z, received 2026-12-23T21:08:48Z: "Accept and record them (Recommended)") asks that it be recorded here. An agent wrote this record and does not sign.
- **Date:** 2026-12-23 (records a ruling of 2026-12-15)
- **Ticket:** GATE-G48 (manifest 400); row DF-CAP8.1-4
- **Requirement ids:** departed from, by ruling: REQ-LE-105's "each with exactly one site-chart PNG and alt text", for post 1 only. Cited: ADR-0496 (agent-drafted texts).
- **Spec:** `docs/program/launch/launch-spec.md` §6.2 (REQ-LE-105; RV-09). Records: `docs/build/readouts/GATE-G45.md` (HUMAN-H24 pointers block), `docs/launch/x-thread.md`.
- **Rung (ADR-0024 obligation):** an explicit non-contract note. A retro-fitted record of a gate ruling; no code follows.

## Context

The image assigned to X post 1 showed "undefined — (no site input)" in 13 of its 32 table cells, a typed absence by design (CAP8.1 finding 21). The operator's recorded words:

| Received | Location | Operator's words |
|---|---|---|
| 2026-12-15T23:29:26Z | LEDGER GATE DECISIONS row "GATE-G45 L-11, X post 1 image"; `docs/build/readouts/GATE-G45.md` (HUMAN-H24 pointers block, "L-11, first X post: no image") | "No image on post 1 (Recommended)" |

CAP8.1 found no ADR recording it (finding 12), so REQ-LE-105 stayed PARTIAL under DF-CAP8.1-4.

## Decision

1. **Post 1 of the X thread carries no image**, an exception to `docs/launch/x-thread.md`, which gives every post one image. Posts 2 to 9 keep theirs.
2. **Every other clause of REQ-LE-105 stands.**
3. **REQ-LE-105 reads MET** at GATE-G48, on this ADR and ADR-0496.

## Consequences

- No public surface changed, so the launch commit stayed `167e1fd5` at GATE-G45.
- The thread was not posted (ADR-0504); the exception applies to any later posting of the approved thread.

## Alternatives considered

- **Re-capture the image with site inputs for the 13 cells.** Not chosen by the operator.
- **Leave the id PARTIAL.** Offered at GATE-G48; the operator chose to record the ruling.

## Revisit trigger

Reopen this ADR if post 1's image is re-captured, or if the thread's text or images change.
