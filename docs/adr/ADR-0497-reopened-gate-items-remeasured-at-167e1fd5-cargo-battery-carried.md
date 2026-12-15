# ADR-0497: The reopened GATE-G45 items at 167e1fd5: the no-cargo battery is re-run and the cargo entries are carried (R8.32g)

- **Status:** Proposed. The carry is the operator's ruling (GATE DECISIONS 2026-12-15T19:00:44Z). An agent recorded it and applied it inside the R8.32g contract (manifest row 383c), under the pre-authorization of 2026-12-15T21:05:26Z. It decides nothing for the operator: GATE-G45 stays `PENDING`.
- **Date:** 2026-12-15
- **Ticket:** R8.32g (manifest 383c, reopened-item re-measurement)
- **Requirement ids:** none owned. Cited: REQ-LE-121, REQ-LE-123, REQ-LE-127, REQ-LE-130, REQ-LE-131, REQ-LE-132, REQ-LE-135, REQ-LE-136 and REQ-LH-029.
- **Spec:** `docs/program/launch/launch-spec.md` §6.4. Contract `docs/tickets/383c_R8.32g__reopened-item-remeasurement.md`. Planning record `docs/build/planning/2026-12-15_R8.32f-insert-review.md`. ADR-0495 and ADR-0496.
- **Rung (ADR-0024 obligation):** an explicit non-contract note. This row writes records only: no `hh-embed/1`, kernel, Rust, script, workflow or site change.

## Context

R8.32 measured GATE-G45's items at `3d6472a6`. R8.32f then changed four files under `docs/launch/`, a public surface, and its merge `167e1fd5cd9eb9b292902168b422962d8696fd90` became the launch commit (HUMAN-H33). REQ-LE-136 reopens "the affected items". It does not say which those are, and it does not say whether a documentation-only change reopens the whole checker battery of REQ-LE-130. The planning record sets out both readings.

The two commits have the same content outside `docs/`: `bash scripts/ci/fast-path.sh nondocs-tree` prints `13b3859ad9cc5339e24d25f11e36701561ff08ce8128b3ae4fa9315dc68d1a4f` for each.

## Decision

1. **What counts as affected.** An item is reopened if its evidence reads a changed file, or if its requirement names the launch commit. By that test L-4, L-9 and L-11 are reopened in full, and L-1, L-3, L-7 and L-8 in part. L-12's list is read again because a row was added to it.
2. **L-7 is split by the operator's ruling** (2026-12-15T19:00:44Z, "Re-run non-cargo checks, carry the cargo ones (Recommended)"). This is a reading of REQ-LE-136, not a waiver: REQ-LE-135 does not allow L-7 to be waived.
   - Every battery entry that runs no cargo is run again at `167e1fd5`.
   - Every entry that runs cargo is carried from `docs/build/reports/launch/2026-12-15-battery-3d6472a6.json`: steps 18 to 24, 26 to 30 and 33 to 37, and extras B08 and B15 to B17. The condition is the equal fingerprint above.
   - The new record marks each entry `run`, `carried` or `not run`. A carried entry shows the result measured at `3d6472a6` and is never counted as run at `167e1fd5`.
   - B08, B15, B16 and B17 have no run at `167e1fd5` anywhere, locally or in CI.
3. **CI corroborates; it does not substitute** (ADR-0495). Push run `49640425930` at `167e1fd5` is full mode and green, with Build and Test on Linux and macOS. It matters for one gap in the fingerprint: some Rust tests read committed records under `docs/`, and CI ran those tests at the launch commit. CI does not close a second gap: B08 also reads crates.io live, so its carried result is the state of 2026-12-15T10:08Z.
4. **Step 42 is re-run, not carried.** ADR-0495 decision 5 grouped it with the cargo steps, but it runs no cargo. It is run with `RUNNER_OS=macOS`, which every GitHub runner sets.
5. **The earlier decisions carry on a byte check** (2026-12-15T19:00:44Z, "Carry if README and site home are unchanged (Recommended)"). `README.md` and the commit-normalised public home are byte-identical at `5c686543` and `167e1fd5`, so L-5's round 2 and the item decisions of 18:26:06Z and 18:30:28Z carry. Carried and waived items are listed as carried and waived, never as re-run or passed.
6. **The nine kit images are captured again** at `167e1fd5` (Q4 = A; ADR-0496 decision 7). The first attempt was refused by the tool because slot 4 did not reproduce between its two passes: 72 of 3,161,088 pixels differed, by at most 16 of 255 per channel. The second attempt reproduced all nine. The failed attempt is kept in the run ledger.
7. **The readout grows by one dated section** above `## Signature`. Nothing already in it is edited.

## Consequences

- GATE-G45 can be presented at `167e1fd5` after HUMAN-H24. The operator accepts the re-measured items at signing.
- This row's own merge changes only `docs/build/`, `docs/tickets/` and `docs/adr/`, so the launch commit stays `167e1fd5` (REQ-LH-029).
- The battery evidence for the launch commit is in two records. A reader needs both, and the new one says which entries come from where.

## Alternatives considered

- **Run all 66 entries again (Q1 option B).** This is the literal reading of REQ-LE-130. It costs about three hours and 20 to 30 GiB of disk to rebuild inputs that are byte-identical. The operator chose A.
- **Treat L-7 as unaffected (Q1 option C).** Rejected: several battery steps read the kit, which changed.
- **Cite CI in place of the carried entries.** Rejected, as in ADR-0495. CI also does not run B08, B15, B16 or B17.

## Revisit trigger

Reopen this ADR in any of these cases:
- `main` moves past `167e1fd5` before posting with a change to a public surface, or with any change outside `docs/`. The dating-only commit of Q-L69 is expected and reopens L-4 and L-9 only.
- The operator rejects the carry when GATE-G45 is presented.
- A carried entry fails at `167e1fd5` or later on the same non-docs tree.
