# ADR-0495: Launch acceptance at 3d6472a6: the L-5 carry by ruling, the battery under disk rules with kept re-runs, and the GATE-G45 readout drafted PENDING (R8.32)

- **Status:** Proposed. These decisions were made by the agent inside the R8.32 contract (manifest row 383, with its four dated notes) and the dispatch pre-authorization (GATE DECISIONS 2026-12-15T06:17:52Z). The battery started under the operator's override (GATE DECISIONS row received 2026-12-15T06:44:12Z, "Override: start at 20 GiB"). The ADR records how R8.32's fifth attempt applied those rulings. It decides nothing for the operator: GATE-G45 is the operator's.
- **Date:** 2026-12-15
- **Ticket:** R8.32 (manifest 383), fifth attempt
- **Requirement ids:**
  - R8.32's own: REQ-LE-003, REQ-LE-125, REQ-LE-126, REQ-LE-127 (build leg), REQ-LE-130, REQ-LE-131, REQ-LE-132, REQ-LE-133, REQ-LE-136, REQ-LH-019, REQ-LH-029 and REQ-LH-045.
  - REQ-LC-249, merged with REQ-LE-125.
  - The verify leg of REQ-LE-121.
  - Cited for the readout: REQ-LE-134, REQ-LE-135, REQ-LE-139, REQ-LE-140 and REQ-LH-016.
- **Spec:** `docs/program/launch/launch-spec.md` §6.4.1 (the GATE-G45 criterion), §6.4, Appendix B.2. Contracts `docs/tickets/383_R8.32__launch-acceptance.md` and `docs/tickets/385_GATE-G45__launch.md`. ADR-0491, ADR-0493 and ADR-0494.
- **Rung (ADR-0024 obligation):** an explicit non-contract note. This is an acceptance run that writes records, a readout draft and a dated deferral note. It changes no `hh-embed/1`, kernel, Rust, script or site-generator code.

## Context

The launch-commit candidate is `3d6472a67527f756e2babd10a69bc505d18bc981`. It is merged `main` after #493 (R8.31d, which absorbs #492), recorded by HUMAN-H32. The fourth dated note asks for every commit-specific item to be measured again there. That includes a fresh official S-8 run, a new battery record and a new-record scan with `hh-secret-scan` built at the launch commit.

Several things during the attempt needed a recorded reading:
- **Disk.** Free disk was about 8 to 9 GiB at the start, and the coordinator stopped all new clones and builds. Later an operator-approved cleanup freed 47 GiB, and the operator moved the start line from 30 to 20 GiB. Free disk fell during the cargo battery.
- **Step 22 (Test), attempt 1.** It failed, rc 101, with `r6_11::crash_recovery_settles_orphans_bounded` as the only failure: `Ledger(Fenced … "lease expired")` at load average about 50. DF-R8.30-1 says a local failure of this test alone "is re-run and recorded, never counted as a pass".
- **Step 42 (Compute anchor), attempt 1.** It failed, rc 1: `scripts/ci/fast-path.sh: line 58: RUNNER_OS: unbound variable`. Every GitHub runner sets `RUNNER_OS`, but the replay tool did not.
- **B02 (the guard).** It failed in a plain `git clone --shared`. The chain branches existed there only as remote-tracking refs.
- **Step numbering.** `ci.yml` at `3d6472a6` has one more run step than at `09e64b2c`: R8.31d's removability edge legs and self-test.

## Decision

1. **L-5 is carried by ruling.** `README.md` is byte-identical to `5c686543`, and so is the commit-normalised public home: four 12-hex substitutions each, normalised sha256 `4f43f0df…`. So round 2's record `docs/build/reports/launch/2026-12-11-cold-reader.json` stands, under the operator's "Carry if unchanged (Recommended)" (2026-12-15T06:17:52Z). No reader session ran. RV-24 stays met by ruling (ADR-0491), which is a deviation recorded as such. The readout states that the record was produced at `5c686543`.
2. **The S-8 review is a fresh run 5.** Nothing is carried from run 4. Its PNGs carry the 2026-12-15 date, so no earlier file name is reused.
3. **Every disk stop was honoured.** Under the coordinator's stop, the mirror scan and the S-8 render were allowed to finish. Then their clones were deleted by exact path, with `df` read before and after each delete. No new clone or build started until the coordinator relayed the go-ahead. The battery's guard stopped any step below 15 GiB free. It never fired: the lowest sample was 25.0 GiB.
4. **The steps are numbered 00 to 42 at `3d6472a6`.** Attempt 4's 30 to 41 are 31 to 42 here, so the compute anchor is 42. The battery record carries a mapping to F10 in this numbering.
5. **Stricter cargo grouping.** Every step that runs cargo, including `cargo metadata` and `cargo tree`, waited for the cargo go-ahead. Those steps are 18 to 24, 26 to 30, 33 to 37, 42, L8 and B08, and B15 to B17. The coordinator accepted this reading.
6. **The publish set before cargo came from `tomllib`.** It was read from the 55 member manifests, because no cargo could run before the go-ahead. It gives the same 50 names as attempt 4. B08 checked it with cargo later, rc 0.
7. **Failed attempts are kept, and each re-run is its own entry:**
   - step 22, attempt 1: DF-R8.30-1's rule, approved by the coordinator. A third attempt was allowed only if the same test was again the sole failure;
   - step 42, attempt 1: a replay-environment gap. Attempt 2 set `RUNNER_OS=macOS`, the host's value;
   - B02: a clone artefact. B02b ran after creating the two local branches from their remote-tracking refs.

   None of the failed attempts counts as a pass. Each re-run passed. CI run `49477777019` independently shows Test and Compute anchor green on both legs. DF-R8.30-1 gets a dated note. Its exit is unchanged, and the row is not closed.
8. **Process notes, none of which changes a verdict:**
   - At the coordinator's instruction, `target/debug/incremental` was deleted by exact path at a safe gap: once, 4.83 GiB, at 09:41:15Z.
   - After step 22 attempt 1 failed, the parent runner script was stopped and a second script ran the remaining invocations in the recorded order. Every cargo invocation in that script ran with `CARGO_INCREMENTAL=0`.
   - Afterwards, `cargo build -p hharness-helper` ran (gotcha 9). Then the clone's `target/` and the whole short path were deleted by exact path, freeing 20.51 GiB.
9. **The GATE-G45 readout is drafted at `Status: PENDING`, because no blocking item fails.**
   - It carries F14's criterion verbatim and the marker's thresholds.
   - Each item has its evidence: path, sha256 and read time.
   - It includes the do-not-claim list verbatim, the thirteen open rows with dispositions, seven residual risks, the freeze terms (REQ-LE-140, Q-L63), a hashed agent summary, and an empty labelled block for HUMAN-H24's pointers.
   - Items that wait on a human are marked pending, never passed: L-10, L-14, L-11's audit and L-5's human sub-item.

## Consequences

- Measured at `3d6472a6`:
  - Met: L-1, L-2, L-3, L-4, L-6, L-7, L-8, L-9, L-12, L-15 and L-16.
  - Met by ruling: L-5.
  - Partial: L-11 (the freeze is met; the operator-text audit is owed at HUMAN-H24).
  - Pending: L-10 and L-14.
  - For the operator: L-13 (GH-7 `not_run` by Q-L52).
- The next row is HUMAN-H24. GATE-G45 is presented only after it.
- Posting must begin before 2026-12-25T21:29:30Z (future-ok: real-world: REQ-LE-132 window end; ADR-0492).
- REQ-LE-136: any later merge to `main` that touches a public surface, release inputs or a documented command moves the launch commit and reopens the affected items.

## Alternatives considered

- **Counting step 22 or 42 as passed because CI is green.** The criterion is the local battery's record. A failed attempt stays failed, and CI is cited as corroboration, not as a substitute.
- **Running a third Test attempt pre-emptively.** Attempt 2 passed, so a third attempt would add nothing. The coordinator's limit allowed one only on the same sole failure.
- **Patching the replay tool to set every runner variable and dropping attempt 1 of step 42.** That would erase a measured failure. The record keeps it and explains it instead.
- **Waiting for the 30 GiB start line.** The operator overrode it in verbatim words. The 15 GiB stop guard was kept.

## Revisit trigger

Reopen this ADR in any of these cases:
- The operator dispositions GATE-G45, or rules on any item it names.
- `main` moves past `3d6472a6` with a change to a public surface, release inputs or a documented command before posting.
- DF-R8.30-1 or DF-R8.29-1 fails in CI, or its hardening row lands.
- GATE-G45 is presented after 2026-12-25T21:29:30Z (future-ok: real-world: REQ-LE-132 window end).
