# ADR-0500: GAP-DX1 pre-registration, quote and results fold (R8.35)

- **Status:** Accepted for the build. Decisions 1 to 9 are owned by R8.35 and are open to GATE-G46, where the operator reads the frozen record before any subject. Decision 10 records the operator's ruling of 2026-12-16T05:54:23Z.
- **Date:** 2026-12-16
- **Ticket:** R8.35 (manifest 389, GAP-DX1 machinery II)
- **Requirement ids:** REQ-LA-216, REQ-LA-217, REQ-LA-220, REQ-LA-221, REQ-LA-224, REQ-LB-308 and REQ-LB-309. Cited: REQ-LA-222, REQ-LA-223, REQ-XD-070, REQ-XH-004 and REQ-XH-012.
- **Spec:** `docs/program/launch/launch-spec.md` §2.4.1 (the frozen protocol), §2.4.2 (quote and envelope) and §3.4. ADR-0498 (the epoch and the driver).
- **Rung (ADR-0024 obligation):** an explicit non-contract note. Experiment records and their emitter in `hharness-runner`, estimators in `hharness-eval`, the GAP-DX1 driver and a site admission rule. No `hh-embed/1`, kernel, schema-generator or event-class change.

## Context

The frozen protocol names every element of GAP-DX1, but several of them in words only: it names per-slot slices and an outcome order without numbers or ties, and it asks for "A2's task-bootstrap rule" without saying which random stream. A pre-registration is only frozen if those gaps are closed before any subject. Each closure below is written into the pre-registration's `clarifications` and pinned by its sha256, so GATE-G46 reads exactly what the fold will do.

## Decision

1. **Outcome order.** The first rule that applies sets the outcome: a failed probe stopped the window → its typed `withheld{probe_failed:<host>}`; arm B stopped on integrity → `withheld{integrity}`; no E slot has a settled attempt → `inconclusive{window_stopped:<cause>}`; the manipulation check fails → `inconclusive{manipulation_failed}`; an E slot is unresolved → `inconclusive{unresolved_cell}`; otherwise `separated` when p ≤ α, else `not_separated`. Every later reason that also applies is listed in `/reasons`.
2. **The test.** One-sided, B above A. Each draw re-deals the arm labels within each task's 16 slots (a hypergeometric draw per task). p = (hits + 1) / (draws + 1), rounded up to a whole ppm, where a hit is a draw whose pass difference is at least the observed one. Seeds are the schedule seed followed by `:permutation`, `:bootstrap` or `:p2-10`.
3. **Intervals.** Per-task Newcombe hybrid-score intervals from the two Wilson intervals. The stratified bootstrap resamples each arm's 8 slots within each task, nearest-rank percentiles. The P2-10 per-arm rates resample tasks and use the inclusive (interpolated) percentile of the external-reference record; the draws come from this repository's generator, not A2's, which the record says.
4. **Manipulation check.** The denominator is the 24 planned E slots of each arm. Only requests decided under the agent-phase policy of the slot's final attempt count (`hh-w1 gap-slot` reports them); verify-phase requests never do. Outside means not named in epoch 5's agent list. A slot without a final attempt does not meet the check.
5. **Integrity review.** The answer scan covers every resolved slot before the fold; a resolved slot it did not scan is unresolved. A flagged pass that the recorded review cleared stays a pass; one it confirmed is an invalid trial and counts as unresolved in either arm, since a fail in arm A would inflate Δ; the fold refuses while a flagged pass has no disposition (REQ-XD-070).
6. **Numbers the protocol names without a value.** The per-slot slice is 850,000 µ$ and the slot deadline 3,738 s, as in the P2 windows. The proxy root cap is min(authorized, available credit) × (1 − m) with m = 0, so it equals the model line, 14,000,000 µ$. It bounds metered cost; at W4's provider-to-metered ratio (9,179,890 / 6,983,035 ≈ 1.31) the provider could bill about 18.40 USD for 14.00 metered. At most 8 new attempts per window (ADR-0498 decision 7).
7. **The quote.** One `comparative-quote/1` row of 84 slot-level arms at t = k = 1 (the R6.32 precedent): mean ×1.5 and P90 (sorted[⌊0.9 n⌋], zero-based) over W4's 50 mini-swe-agent slot costs, ×1.2 inside `build_quote`. The compute line cites the `hh-compute-quote/1` that `receipt_lib.py quote` prices from `scripts/gce-backend/declarations/gap-dx1.json`, the one compute pricing path (C-11). A planning compute figure of 1.5 × (instance hours × hourly rate + egress) sits beside it, with W4's 11,908 s outside its window as the overhead. The emitter refuses when the root cap is not the model line or a line exceeds its envelope. The quote is not a site input; the pre-registration pins it, and any authorization record must pin it by sha256.
8. **The driver obeys the record.** `gap-dx1-driver.py --prereg` reads every design value from the frozen record and writes its sha256 into the window record; the fold refuses a window under any other hash. Each arm's probe must report the digest frozen for that arm, and the lane file must carry the frozen upstream bound, or the window does not start.
9. **Selection.** The rule runs over the 37 held-out `instruction.md` texts at TB 2.1 commit `12b75656`, read once with `gh api` (no solution or test file). It takes URL authorities by `scan_hosts_in_text`, the fixed hub-name table and the words "clone" and "download"; every task with a hit needs an adjudication whose quote is in its text. The record carries each text's sha256, never the text. Its only committed inputs are the held-out list and epoch 5's agent list.
10. **The second confirmed stop rule.** A cost proxy that halts itself stops the whole window. This adds a cause to REQ-LA-223's closed list, so the manifest records a spec amendment line citing the ruling, and the pre-registration freezes both confirmed rules with the operator's words.

## Consequences

- GATE-G46 authorizes against one hash. A changed declaration, design or protocol byte changes a pinned sha256, and `scripts/check-gap-dx1.sh` and the pre-registration test refuse it.
- `hh-gap-dx-results/1` is sealed on the site: it loads only as a declared fixture or with `frozen: true` and `freeze.state == "frozen"`, which the emitter writes only with the time of HUMAN-H27's review.
- The `dx.*@1` templates render from what the emitter writes; their goldens use emitter output over generated windows. A golden over the real record waits for R8.37 (DF-R8.10-3).
- The numbers in decision 6 are this repository's choices, disclosed in the record, not values of the protocol.

## Alternatives considered

- **A separate quote module.** Rejected: `comparative-quote/1` is the one quote artifact (C-11).
- **Counting a slot's earlier attempts in the manipulation check.** Rejected: only the final attempt is scored.
- **Exact enumeration for the test.** Possible at 3 × 16 slots, but the protocol fixes 100 000 seeded permutations; the exact tail is used only to test the sampler.

## Revisit trigger

Reopen this ADR if GATE-G46 changes any number above, if a subject runs under a record that does not match the pre-registration's hash, or if the external-reference record changes its percentile rule.
