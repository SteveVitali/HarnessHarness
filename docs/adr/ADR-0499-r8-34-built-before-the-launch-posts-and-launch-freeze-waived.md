# ADR-0499: R8.34 is built before the launch posts, and the launch freeze is waived (R8.34)

- **Status:** Accepted. Both departures are the operator's rulings (GATE DECISIONS 2026-12-16T03:10:57Z). An agent recorded them.
- **Date:** 2026-12-16
- **Ticket:** R8.34 (manifest 388)
- **Requirement ids:** departed from: REQ-LE-140 and REQ-LH-017, with Q-L63. Cited: REQ-LE-136, REQ-LE-139 and REQ-LH-013.
- **Spec:** `docs/program/launch/launch-spec.md` §2.4, §6.5 and §7.2.3 item 8. Planning record `docs/build/planning/2026-12-16_R8.34-order-review.md`. The contract's dated note of 2026-12-16.
- **Rung (ADR-0024 obligation):** an explicit non-contract note. Order and process only; no code follows from this ADR.

## Context

The ratified plan put row 388 after HUMAN-H25 and the day-7 record R8.33, so that nothing experimental was built during the launch week. Q-L63 set a seven-day launch freeze, and REQ-LE-140 and REQ-LH-017 apply it from the GATE-G45 signature. GATE-G45 passed on 2026-12-16. The operator has not posted yet and plans to on 2026-12-23.

> Correction, 2026-12-16T05:51:05Z (coordinator). The Context above says that the operator plans to post on 2026-12-23. That plan was withdrawn before this ADR was written (GATE DECISIONS 2026-12-16T02:12:38Z): the operator posts at a time of their choosing, before the terms window ends. The decisions do not depend on the date.

## Decision

1. **Order.** R8.34 runs directly after GATE-G45 and before HUMAN-H25 and R8.33. The operator's words: "Approve the move and start R8.34 (Recommended)". None of its inputs comes from those two rows. Its id, file name and sequence 388 stay.
2. **Merge timing.** The pull request may merge before or after the launch posts: "no need to block on the HN post".
3. **Launch freeze.** It is waived from 2026-12-16T03:10:57Z: "no need for launch freeze at all actually". R8.33 reports the freeze as waived, not as observed.
4. **What the waiver does not open.** No spend, provisioning, experiment window or publication. Spend still needs GATE-G46, and publication its own gate. REQ-LE-136 still holds: a change to a public surface reopens launch items, so R8.34 changes none, and the launch commit of record stays `c32cbf5f`.

## Consequences

- GAP-DX1's $0 machinery exists earlier. R8.35 keeps its place after R8.33.
- The 2.4 text "every DX1 window falls after day 7" no longer follows from a freeze. A window still cannot start before GATE-G46.
- If HUMAN-H25 closes while this row is open, the coordinator moves the row back, as the contract's note says.

> Addendum, 2026-12-16T06:00:22Z (coordinator; operator ruling GATE DECISIONS 2026-12-16T05:54:23Z, "Move the whole experiment ahead and start R8.35 (Recommended)"). The consequence above that R8.35 keeps its place after R8.33 no longer holds: manifest rows 389 to 397 now come before HUMAN-H25 and R8.33. The revisit trigger on public surfaces is expected to fire, because R8.35 and R8.38 change some and may merge before the posts. It is answered by the rule in the manifest: posting is held, the affected launch checks are repeated, and the hold is then cleared.

> Addendum, 2026-12-31T08:22:15Z (coordinator; Round 9). **Written late:** the Round-9 plan (planning record 2026-12-24, F-22) has the coordinator write this note at Round 9's first public-surface merge. That merge was #523 (R9.3), 2026-12-25T07:05:38Z, and no note was written then. The revisit trigger fired at that merge and again at #524, #525, #531, #532, #533 and #534. Each merged on the operator's own words for that pull request (GATE DECISIONS). The answer is the hold rule in the manifest's `### Round 9 scope`: Round 9 posts nothing (HUMAN-H25 DECLINED; ADR-0504), so no launch post stands on a changed surface. A later post first needs the affected launch checks repeated. Both decisions above are unchanged.

## Alternatives considered

- **Keep the ratified order.** The agent dispatch would have waited until seven days after the posts for no input it needs.
- **Shorten the freeze.** Offered as a choice of end date; the operator waived it instead.

## Revisit trigger

Reopen this ADR if a change merged before the posts touches a public surface, or if the operator sets a new freeze.
