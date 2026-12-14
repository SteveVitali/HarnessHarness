# ADR-0493: Launch acceptance at 09e64b2c — the L-5 carry by ruling, the resumed battery, the factory stop, and two blocking findings left to the operator (R8.32)

- **Status:** Proposed — agent-made inside the R8.32 contract (manifest row 383, with its three dated notes) and its dispatch pre-authorization (GATE DECISIONS 2026-12-11T23:46:27Z, "Dispatch R8.32 attempt 4 (Recommended)"), resumed on the operator's go-ahead of 2026-12-14T16:56:18Z ("there's 31GB free, please continue"). It records how R8.32's fourth attempt applied the rulings of 2026-12-11T20:50:40Z. It decides nothing for the operator: both findings below are the operator's, and GATE-G45 is the operator's.
- **Date:** 2026-12-14
- **Ticket:** R8.32 (manifest 383), fourth attempt
- **Requirement ids:** REQ-LE-003, REQ-LE-125, REQ-LE-126, REQ-LE-127 (build leg), REQ-LE-130, REQ-LE-131, REQ-LE-132, REQ-LE-133, REQ-LE-136, REQ-LH-019, REQ-LH-029, REQ-LH-045; REQ-LC-249 (merged-with REQ-LE-125); verify leg of REQ-LE-121. Cited: REQ-LE-004, REQ-LE-006 (R8.3), REQ-XC-101.
- **Spec:** `docs/program/launch/launch-spec.md` §6.4.1 (the GATE-G45 criterion), §6.1, §6.4; contract `docs/tickets/383_R8.32__launch-acceptance.md` and its three dated notes; ADR-0491 (attempt 3), ADR-0492 (R8.31c).
- **Rung (ADR-0024 obligation):** an explicit non-contract note — an acceptance run that writes records; no `hh-embed/1`, kernel, Rust, script or site-generator change.

## Context

The fourth attempt measured every non-cargo item at the launch-commit candidate `09e64b2c96f24abdefdbfdc41937152982657586` on 2026-12-11/12 and paused before the cargo battery, waiting for disk (run ledger, fourth-attempt section). It resumed on 2026-12-14 in the same kept `git clone --shared` (still at `09e64b2c`, clean). Five points needed a recorded reading:

- **L-5.** The third dated note carries round 2's cold-reader pass by ruling when the README and the commit-normalised site home are byte-identical to `5c686543`. Both were byte-identical (run ledger, item 3).
- **Disk.** About 29 GiB was free at the resume. The workspace build left a 13 GB `target/`, and free space fell to 16 GiB, near the factory poller's 15 GiB stop line, before Test.
- **`hh-secret-scan` over the new records (L-8).** Over the 134 text files added between the v0.2.0 tag (`963dde57`) and `09e64b2c`, the scanner exits 1 with two `hf_token` hits. Both are in `docs/build/reports/launch/2026-12-11-battery-5c686543.json`, attempt 3's battery record, which quotes `ci.yml` step 15. The matched text is the CI step labels `hf_reference-check-offline` and `hf_reference_v2-check-offline` after a JSON `\n` escape. The same scanner exits 1 on `.github/workflows/ci.yml` itself (two hits, the same labels). gitleaks found no leak in that record.
- **`check-removability.sh` (battery B15, L-7).** It exits 1 at its hosting leg: `hharness -> hharness-hosting`. The facade crate `hharness` has carried that edge since L4.5 (`af0ec6e0`, 2026-10-22, ADR-0380). R6.10's run ledger and note 41 recorded the leg failing on `main`. REQ-XC-101 asked the PROXY-CORE ticket to reconcile it, and no carve-out or deferral row exists. The script is not in `ci.yml`, and attempt 3 never reached it.
- **The factory stop.** At about 2026-12-14T17:18Z the factory poller reported free disk under 15 GiB (13.75 GB, falling about 6 GB in 15 minutes). At about 17:24Z the coordinator stopped the runner during clippy (B17) and deleted the clone's `target/` by exact path. Rustdoc (32), docs.rs (35) and the compute anchor (41) had not started.
- **Draft only on a pass.** The second dated note says the GATE-G45 readout is drafted only when no blocking item fails. L-7 and L-8 are blocking (§6.4.1).

## Decision

1. **L-5 is carried by ruling, not measured at the launch commit.** The byte-identity check is recorded. Round 2's record `docs/build/reports/launch/2026-12-11-cold-reader.json` (produced at `5c686543`) stands as round 2 of 3, passed. No reader session ran. RV-24 stays met by ruling (ADR-0491).
2. **The battery runs in one clone across two windows.** The non-cargo window (2026-12-11/12) and the cargo window (2026-12-14) ran at the same commit, in the same clean clone, with the same runner (job and step env, a per-step TMPDIR, a free-space guard every 30 s that stops a step below 10 GiB). The one battery record, `docs/build/reports/launch/2026-12-14-battery-09e64b2c.json`, merges both and marks each entry's window. Attempt 3's record is unchanged.
3. **Disk handling keeps each step's inputs.** `target/debug/incremental` (3.9 GB, a compiler cache and no step's input) was deleted by exact path after the build. Every step that uses the debug build ran next: Test, 23, 24, 26, 27, 28, 36, then B15 and B16. Only then was the whole `target/` deleted. The steps with their own artefacts then started on a fresh target: MSRV check (33) passed; clippy (B17) was stopped by the factory stop; rustdoc (32), docs.rs (35) and the compute anchor (41, due last) did not run. The order differs from the brief's list only among steps with no dependency on each other. B15, B16 and B17 ran with the `build-test-drift` job env, so they reuse the build's artefacts.
4. **The secret-scan hits are classified, not dispositioned.** The run ledger names both hits, their location and why they are not credentials. They are recorded as a failed L-8 sub-item ("new records scanned clean"). The benchmark-fixture registry is for planted fixtures (REQ-LE-004), and using it for CI labels would be pattern widening by another name, so no registry row is written. The scanner is not changed (REQ-LE-006 owns the JSON-escape boundary). The new battery record quotes `ci.yml` step 15 as attempt 3's did, and the run ledger says so. No text was reworded to get past the scanner.
5. **The removability failure is a failed battery command.** B15 is recorded `fail` (rc 1). A diagnostic copy of the script, with every Python leg made to continue, ran in the clone and was deleted afterwards. It is not counted as a command and not as a pass. It shows that every cargo build and test leg passes, and that seven legs (hosting, S4.6, S4.9, S6.1a, S6.1b, S4.11, S4.12) flag only edges from the `hharness` facade.
6. **The stopped and unstarted steps are recorded as not run.** B17 is `stopped(factory stop …)`; 32, 35 and 41 are `not run(factory stop …)`. None is recorded as skipped for disk, and none counts as a pass. No cargo step was restarted. The battery resumes only after the poller confirms at least 30 GiB free (ruling 2026-12-11T20:50:40Z).
7. **No GATE-G45 readout is drafted.** With L-7 incomplete and failing, and L-8 failing, the row closes blocked: `blockedOn` is set, the branch is pushed, and no PR is opened, as attempts 1 to 3 did. Every other item is measured and listed with its evidence in the run ledger. The operator gets the options below.

## Consequences

- L-5, L-1, L-2, L-3, L-4, L-6, L-9 and L-15 are met at `09e64b2c` (L-5 by ruling). Every `ci.yml` step that ran passed locally (36 of the 40 that apply to a push; 00 skipped as tool-absent with its CI job green; 32, 35 and 41 not run), Test first time (4,933 passed, 0 failed, 47 ignored). B17, 32, 35 and 41 still owe a run at `09e64b2c`. The two failures are not product defects. Neither can be waived (L-7 and L-8 are blocking under REQ-LE-135), so each needs a ruling or a fix.
- A fix to `scripts/check-removability.sh` (a facade carve-out) or to the scanner's `hf_token` pattern touches no public surface in REQ-LH-029's list. Under REQ-LE-136 the launch commit is still the merged-main SHA at which the records were produced, so a fix merged to `main` means a new launch commit. Re-running items there is the operator's to scope.
- Time: posting must begin before 2026-12-25T21:29:30Z (REQ-LE-132 terms window, ADR-0492), and HUMAN-H24's courtesy note must go at least 72 h before posting.

## Alternatives considered

- **Calling the scanner hits "clean" because they are visibly not credentials.** The criterion is the scan's result, and the decision is the operator's. Self-dispositioning would be a waiver an agent may not make.
- **Writing the new battery record without the step-15 text, so that it scans clean.** That rewords a record to pass a check. The dispatch brief forbids it.
- **Registering the two labels in the benchmark-fixture registry.** REQ-LE-004 limits the registry to planted fixtures, and an edit there would change `scripts/` after the launch commit.
- **Skipping B15 as "not in CI".** F10 names it, and REQ-LE-130 blocks on any failure.
- **Drafting the readout PENDING with both failures listed.** The second dated note forbids it.

## Revisit trigger

Reopen this ADR in any of these cases:
- The operator rules on either finding.
- `check-removability.sh` gains a facade carve-out, or the facade drops an edge.
- The `hf_token` pattern or its boundary changes.
- A later attempt finds the carried round-2 cold-reader record no longer matches the README or the normalised site home.
- GATE-G45 is presented after 2026-12-25T21:29:30Z (future-ok: real-world: REQ-LE-132 window end).
