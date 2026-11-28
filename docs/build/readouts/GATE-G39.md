<!--
  Readout for docs/tickets/343_GATE-G39__p4c-completion.md (manifest 343, Round 7 post-tail,
  gate — P4-C unresolved-cell completion window authorization). APPEND-ONLY: the `Status:`
  line is the only line that ever changes; signing APPENDS the Signature block and never
  edits or deletes anything above it.
-->
# GATE-G39 readout — P4C-COMPLETE: run the 3-slot completion window
Status: PASSED   <!-- the ONLY line that may change: → SIGNED | PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE -->

> Completion-envelope gate for the Round-7 P4-C confirmation. The executed record is
> append-only: this window re-executes exactly the slots the sealed manifest never
> resolved; a completion record amends the fold — nothing is rewritten.

## Criterion (verbatim, from the contract)

"Authorize the P4-C completion window: a `--resume` continuation of `p4c-c-r4` that
re-executes exactly the 3 unresolved slots — `p4c-baseline-headless-terminal-r2`,
`p4c-baseline-kv-store-grpc-r5` (both `verifier_unavailable{verifier_timeout}`, rc −15),
`p4c-V1-model-extraction-relu-logits-r4` (`recorded{reward_absent}`, rc 0) — under the
sealed manifest's own schedule rows, arms, and verify machinery. The executed
confirmation record stays append-only; a completion record amends — never rewrites."

## Envelope

- **Scope:** 3 slots (baseline ×2, V1 ×1) under the sealed schedule rows — no new tasks,
  arms, replicates, or members.
- **Spend estimate:** ~$0.30–0.60 model + ~$0.15–0.40 compute (single VM, provision →
  3 slots → teardown). **Declared ceiling: $2.00** — an estimate over ceiling re-presents
  before spend. (The ≤$25 bound `a312b4a9…` is scoped to the probe window and does not
  apply here.)
- **Machinery:** every debt that produced the unresolved cells is repaired since the
  window — verifier timeout handling, memory bounds wired to container limits,
  WAL-reconciled cost, resume-safe artifacts (DF-R7.5-1, DF-R7.5-2, DF-CAP7.1-1/-2).
- **Honesty:** the amended result lands post-hoc labelled — a completion record, not a
  fresh confirmatory envelope; the original `inconclusive{unresolved_cell}` record is
  never rewritten.

## Evidence (per item: source, date read, layer reached)

- `hh-p4-c-confirmation/1` `docs/build/reports/2026-11-26-fp-p4c-confirmation.json`
  sha256 `ebaf0b17…` — `population.unresolved_members` names the 3 slots verbatim —
  read 2026-11-28 — layer: `engineered`.
- `p4c-main-driver.py` `--resume` leg — GATE-G36's amendment-resume machinery:
  settled slot-results seed their committed bytes; unsettled slots re-execute; the
  resume contract's distinct-name rule enforced (`resumed.recorded_at_start`) —
  `engineered` (fixture-verified).
- Confirm fold's `completion_envelope{first, planned, recovered, unresolved}` —
  the fold already carries the recovered-slot member the completion fills —
  `engineered`.
- Operator rulings recorded 2026-11-28: retry shape "Complete standing manifest (rec)"
  verbatim_sha256 `353c72d5…`; round-8 spine "P4-C line continues (rec)" `b2983dab…`.

## Decision content for the operator — verbatim

1. **Run the completion window** — `run` (spend under the $2.00 ceiling, provision +
   teardown same posture as P4-C) or `defer` / narrower verbatim.
2. If `run`: R7.10 executes end-to-end — provision, 3-slot resume window, teardown +
   zero-billables, amended fold, superseding publication record if the disposition
   moves — and reports back with the amended §8.8 statements.

<!-- agent-drafted:begin -->
(decision content above)
<!-- agent-drafted:end -->

## Signature

- Decision 1 (run the completion window): "Run (recommended)" — operator structured
  ruling 2026-11-28; verbatim_sha256 a9922355031f0b8aba6e2da2e3950b1c34dcab44249cfc06f2032b12c47cbb52.
- Scope: provision + 3-slot resume window + teardown + amended fold + superseding
  publication record, end-to-end under the declared .00 ceiling.
- Signed 2026-11-28 (operator CLI session; the readout's lines above are unchanged).
