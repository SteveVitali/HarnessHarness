# ADR-0502: The GAP-DX1 lane probe gets its own slice; a second window keeps its harvest apart; GATE-G49 is a scoped spend gate (R8.36a)

- **Status:** Accepted for the build (R8.36a's owned decisions; GATE-G49 presents decisions 1 to 4 to the operator, who may decline the window).
- **Date:** 2026-12-22
- **Ticket:** R8.36a (manifest 393a, the GAP-DX1 lane-probe fix)
- **Requirement ids:** none owned. Cited: REQ-LA-222, REQ-LA-223, REQ-LH-043, REQ-XH-004, REQ-XH-120, REQ-XH-124, REQ-XB-212, REQ-XC-113; DF-R8.36-2. Cited ADRs: ADR-0498 (the driver), ADR-0500 decision 6 (the slices), ADR-0501 (the window VM).
- **Spec:** `docs/program/launch/launch-spec.md` §2.4, §7.3, §7.5 and `### Round 8 scope` in `docs/tickets/00_MANIFEST.md`; `docs/program/experiments/experiments-spec.md` §4.4 (reservation), §10.3 (REQ-XH-004).
- **Rung (ADR-0024 obligation):** an explicit non-contract note. These are experiment scripts (`scripts/gce-backend/`, `scripts/gce-backend.sh`, `scripts/check-gap-dx1.sh`) plus one guard constant. No `hh-embed/1`, kernel, proxy, schema-generator or event-class change.

## Context

1. **The probe slice.** R8.36's window stopped at the lane probe before any subject (DF-R8.36-2). `hh-model-proxy` reserves one call's worst case before it queues the call: `ceil(rate_in·(body_bytes + template_overhead) + rate_out·max_output_bound)`. The output bound is the 131,072-token model cap (`reserve_model_cap`; REQ-XC-113, S-14). Over the lane file `gap-dx1-setup.sh` stages, that is 65,873 µ$ for the probe body. The GAP-DX1 driver granted the probe slot W4's `PROBE_SLICE_MICROS`, 50,000 µ$. R6.52 had cut that value from 250,000 µ$ in `bbf71808`, reading REQ-XH-124's "≤ $0.05" as a slice. W4's own probe had run at 250,000 µ$ before that cut. No offline test ran the proxy's reservation against the probe slice.
2. **The harvest path.** `gce-backend.sh` harvests into `harvest/<phase>-<window>`. The window of a second GAP-DX1 window stays `dx1`, because `receipt_lib.py quoteid` reads it and the pre-registration pins the quote. So a second harvest would land on the directory R8.36's harvest was copied from. The teardown re-entry shortcut ("no instance and a standing manifest, so the harvest is already satisfied") would also accept any window's manifest there.
3. **The authorization.** `gap-dx1-setup.sh` wrote the proxy authorization from literals: gate `GATE-G46`, the A3 F15 words, 14,000,000 µ$ and no prior windows.
4. **The gate.** §7.5 and `### Round 8 scope` say only GATE-G46 authorizes GAP-DX1 spend. REQ-LA-222 and R8.36's contract forbid a restart or completion window without a new operator authorization. The operator chose "Fix it and run a new window (Recommended)" (GATE DECISIONS 2026-12-22T01:39:06Z).

## Decision

1. **One GAP-DX1 probe slice, 250,000 µ$.** `gap-dx1-driver.py` sets `PROBE_SLICE_MICROS = 250_000` and uses it for both the session grant (`--slots`) and the `hh-lane-probe/1` record. The record path gets the value through the adapter request (`probe_record_slice`); W4's module is not changed. The driver stops the window `failed{probe_slice_mismatch}` unless the record's slice equals the grant's, following R6.52's one-constant rule.
   - **Why 250,000 µ$.** It is the P4-C and P4-X probe slice over the same lane reservation. It clears the probe's 65,873 µ$ reservation by 184,127 µ$ and a call at the lane's 200,000-byte body bound (95,844 µ$) by 154,156 µ$, so a longer probe body or a changed template bound still fits. It draws from the same 14.00 USD root pool, which the driver's `spent()` counts.
   - **Scope of the old bound.** REQ-XH-124's "≤ $0.05" is W4's HH-native lane probe bound and does not bind GAP-DX1. The `holds.rs` priced plan bound (≤ 0.05 USD, `max_tokens` 8) still holds for the probe's real cost; only the proxy's worst-case reservation needs the larger slice.
   - **What stays the same.** The reservation stays a model-cap worst case. W4, P4-C and P4-X keep their values. Nothing the pre-registration `58302b90…` pins changes.
   - **The test.** `scripts/gce-backend/tests/test_gap_dx1_lane_probe.py` stages the lane through the setup's fakes and runs the driver's `main()` with the real session shim, `hh-model-proxy` and `fp_continuation`. The upstream addresses point at 127.0.0.1. It fails at `c5efa986` with the 65,873 µ$ against 50,000 µ$ refusal, and it checks a subject call at the body bound against the 850,000 µ$ slot slice.
2. **The proxy authorization comes from the window's authorization record.** `gap-dx1-setup.sh --authorization <record>` builds `auth.json` from the record's `gate` and its `model_authorization` member: `verbatim`, `authorized_micros` and `prior_windows`. It refuses a record without that member, which includes GATE-G46's. It also refuses a prior window that is not harvested and verified, and a root pool ≤ 0. The proxy pool is then the cap less the prior windows' consumption (REQ-XH-120's carry-over, applied by analogy). `--run-root <ssh user>` scripts the R6.32b socket-group repair and checks `660:root:hh` and ping `OK`.
3. **A second window's harvest is kept apart.** `receipt_lib.py harvestkey` keeps `<phase>-<window>` for every committed declaration. A declaration that a later gate re-authorizes under its ticket's quote (ticket `GATE-G46`, authorization gate `GATE-G49`) gets `-<gate>`, `dx1-dx1-gate-g49`. That one key names the reports stage, the committed copy and the private mirror (`~/hh-retained/dx1-dx1-gate-g49/`).
   - `harvest_impl` writes `WINDOW_ID` (project, phase, window, gate and signature hash) into the directory.
   - It refuses a directory that holds another window's harvest or an unbound one.
   - The teardown re-entry shortcut accepts only a harvest bound to this window.
   - `check-gap-dx1.sh` holds every committed GAP-DX1 harvest to the bytes its latest harvest receipt pins, and checks the GATE-G49 sibling declaration once it exists.
4. **GATE-G49 is a scoped spend gate: a recorded departure from §7.5 and `### Round 8 scope`.** GATE-G49 authorizes nothing beyond GATE-G46's signed lines less R8.36's recorded consumption: model 14,000,000 µ$, compute 5,184,011 µ$, reserve 5,000,000 µ$ not pre-authorized, total ≤ 25.00 USD across both windows. It is the route §7.5's reserve row names, "a new operator authorization (a scoped gate)", and it satisfies REQ-LA-222's new-authorization clause and REQ-XH-004's readout fields for this window. The guard's `SPEND_GATES` gains `GATE-G49`, so its readout-field leg covers the gate.

## Consequences

- A second window can pass its lane probe; DF-R8.36-2 closes only when one does (R8.36b).
- The probe may reserve up to 0.25 USD of the root pool for the length of one call; its metered cost is cents.
- A GAP-DX1 window cannot start from GATE-G46's authorization record, and a harvest can no longer be overwritten or re-verified across windows. A stage directory reused from R8.36 makes the harvest refuse; it is never silently overwritten.
- The second window's compute-estimate row still meets `spend.window_counted_twice:dx1-dx1`. R8.36b appends it with the refusal noted, as R7.3 did (`sp-b6b1c73acba0e3f9`).
- Two fixture-battery repairs ride along (`era.py`, `git-scratch.sh`): the battery had failed 11 cases at `75636025`, since R8.36's flesh and the insert's mid-line `### Round 8 scope` mentions.

## Alternatives considered

- **Set the slice to the reservation (65,873 µ$ plus a small margin).** Rejected: a 1-byte longer probe body or a changed template bound would refuse again; 250,000 µ$ has a recorded precedent over the same lane.
- **Insert `max_tokens` (lower the output bound) for the probe.** Rejected: the lane's policy is `reserve_model_cap` for the window (S-14). A per-call exception changes the reservation the pre-registration's slices were sized against.
- **Change W4's `PROBE_SLICE_MICROS`, or set it at run time from the GAP-DX1 driver.** Rejected: W4's value is W4's, and the contract forbids changing W4's module.
- **Reuse `p4-p4x-2`-style manual suffixes for the harvest.** Rejected: a manual copy is what R7.3 did, and nothing stopped an overwrite; the key and the binding make it mechanical.

> Addendum, 2026-12-23T21:23:07Z (GATE-G48; coordinator records the operator's ruling; DF-CAP8.2-1). This addendum names **REQ-LH-014** under decision 4. That id says the Round-8 spend is "authorized only by GATE-G46's verbatim record"; the second GAP-DX1 window was authorized by GATE-G49 (operator verbatim "I sign GATE-G49 as PASSED (Recommended)", Claude Code orchestrator session, structured-question dialog, received 2026-12-22T05:08:45Z), inside GATE-G46's signed envelope. The operator accepts GATE-G49 as the second window's spend authority: GATE-G48 item 6 (operator verbatim "Dated ADR-0502 addendum (Recommended)", Claude Code orchestrator session, structured-question dialog, received 2026-12-23T21:09:06Z; LEDGER GATE DECISIONS 2026-12-23T21:23:07Z). The ceilings held: model USD 4.49248 ≤ 14.00, compute USD 1.571529 ≤ 6.00, total USD 6.064009 ≤ 25.00, every other Round-8 row $0 (`docs/build/reports/round8/SPEND_TABLE.md`). REQ-LH-014 reads MET-DIFFERENTLY(ADR-0502). Nothing above is changed.

## Revisit trigger

Reopen this ADR if the lane's reservation policy changes from `reserve_model_cap`, if a GAP-DX1 window needs a third authorization, if the operator declines GATE-G49, or if a probe slice of 250,000 µ$ refuses or drains the pool.
