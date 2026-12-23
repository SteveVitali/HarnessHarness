# ADR-0504: Round 8's posting-dependent legs and post-day-7 schedule are waived after the HUMAN-H25 decline (GATE-G48)

- **Status:** Accepted. The waiver is the operator's ruling at GATE-G48 (GATE DECISIONS 2026-12-23T21:23:07Z, item 1, received 2026-12-23T21:08:48Z: "Waive by an ADR (Recommended)"). An agent wrote this record and does not sign.
- **Date:** 2026-12-23
- **Ticket:** GATE-G48 (manifest 400); row DF-CAP8.1-1
- **Requirement ids:** waived (posting-dependent clauses and verify legs only): REQ-LC-230, REQ-LE-107, REQ-LE-136, REQ-LE-137, REQ-LE-142, REQ-LE-143, REQ-LE-144, REQ-LE-146, REQ-LE-147, REQ-LH-031, and REQ-LE-123's R8.33 leg. Cited: REQ-LE-140, REQ-LH-017 (ADR-0499).
- **Spec:** `docs/program/launch/launch-spec.md` §6.2, §6.5 and §7.10. Records: `docs/build/readouts/HUMAN-H25.md` (Signature), `docs/build/reports/launch/2026-12-23-launch-outcome.md`, `docs/build/reports/round8/CAPSTONE_GAP_ANALYSIS.md` § 2 and § 11 item 1.
- **Rung (ADR-0024 obligation):** an explicit non-contract note. Gate record only; no code follows from this ADR.

## Context

The operator declined the launch posts at HUMAN-H25. The readout's Signature records, verbatim:

- typed instruction, received 2026-12-23T15:55:42Z: "skip posts stepp and just continue build" (verbatim_sha256 `97f5d14af708b6c3abef4504c6ae5e7a6c6e45ce2136eacde2633ecc1f4cd8af`);
- decision, received 2026-12-23T15:56:47Z, structured-question dialog: "Decline the posts; continue (Recommended)" (verbatim_sha256 `49efaa87b2f828bc4d80b92d112778420e8322ef5613e65e7237e429efef0013`; GATE DECISIONS 2026-12-23T15:57:16Z).

R8.33 then wrote a no-launch outcome record in which every posting leg and every day of the post-day-7 schedule (days 14, 21, 28 and 30, and the day-14 Round-9 decision) is `not_run{operator_declined}`. CAP8.1 left the ten ids whose engineering is built but whose posting clauses never ran at MET-ENGINEERED, with DF-CAP8.1-1 as their home.

## Decision

1. **The posting-dependent clauses and verify legs of the ids above are waived for Round 8.** The ten MET-ENGINEERED ids become WAIVED(ADR-0504). Their engineering clauses stay as verified; no post, as-posted text, triage readout, launch-week count, target, correction or routed item is claimed.
2. **REQ-LE-123's R8.33 leg is waived on the same basis.** Its HUMAN-H24 leg rests on ADR-0496 (accepted at GATE-G48 item 2), so the id reads MET.
3. **The post-day-7 schedule is waived for Round 8.** The four triage readouts and the day-14 Round-9 decision stay `not_run{operator_declined}` in the outcome record. The Round-9 route is recorded separately, at GATE-G48 item 12.
4. **Nothing is posted or scheduled by this ADR.** The posting kit stays outside the repository under the posting hold.

## Consequences

- Engineering-closed falls by ten, because WAIVED counts toward neither sum. Requirement-satisfied is unchanged.
- DF-CAP8.1-1 closes DONE, citing this ADR.
- A later post would need its own as-posted records and triage, and would re-open REQ-LE-136's launch items.

## Alternatives considered

- **Schedule the posts as later work.** Offered at GATE-G48; the operator chose the waiver.
- **Leave the ids MET-ENGINEERED.** Rejected: the ids would stay routed with no live trigger.

## Revisit trigger

Reopen this ADR on any later operator decision to post the launch on any channel.
