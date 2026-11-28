<!--
  Round-7 post-tail contract — completion-envelope gate (operator-directed extension, 2026-11-28).
  Authorization verbatim recorded in the manifest's 2026-11-28T20:30Z extension note.
-->
# GATE-G39 — P4C-COMPLETE: unresolved-cell completion window authorization

- **Sequence:** 343 of 344 · **Phase:** Round 7 post-tail · **Kind:** gate
- **Block:** records · **Alias:** G39 p4c-completion
- **base_branch:** current checkout
- **Depends on:** GATE-G38
- **Gate status:** presented PENDING 2026-11-28
- **Live stage:** envelope-only — provider + compute spend under the declared ceiling
- **Production mutations:** a new GCP VM (provision → window → teardown, same posture as P4-C)

## Goal

Authorize the P4-C completion window: a `--resume` continuation of `p4c-c-r4` that
re-executes exactly the 3 unresolved slots — `p4c-baseline-headless-terminal-r2`,
`p4c-baseline-kv-store-grpc-r5` (both `verifier_unavailable{verifier_timeout}`, rc −15),
`p4c-V1-model-extraction-relu-logits-r4` (`recorded{reward_absent}`, rc 0) — under the
sealed manifest's own schedule rows, arms, and verify machinery. The executed
confirmation record stays append-only; a completion record amends — never rewrites.

## Decision content (verbatim rulings recorded in the readout)

- Retry shape (2026-11-28, `353c72d5…`): "Complete standing manifest (rec)".
- Spend ceiling: declared in the readout's envelope section — the ≤$25 probe bound
  (`a312b4a9…`) is a different scope; estimate lands before provision.

## Out of scope

Any slot outside the 3 unresolved cells; any claim beyond the amended §8.8 forms; a
fresh prereg (this is an amendment envelope, not a new family); publication of the
amended result (a separate record, same GATE-G38 mechanism).

## Requirement IDs

- Contributing: REQ-XD-021 (schedule evidence), REQ-XD-215 (fresh baseline in-window),
  REQ-XD-216 (unresolved stays in family), REQ-XD-224 (claims forms), the X1 counting rule.
