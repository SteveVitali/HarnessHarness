# ADR-0498: GAP-DX1's "open minus answer keys" egress epoch and the two-arm driver rules (R8.34)

- **Status:** Accepted. The epoch is AR-08 of the launch spec, ratified with it (O3 NQ-1 "Ratification approves all", Q-L10, Q-L74). Decisions 5 to 10 are owned by R8.34 and are open to GATE-G46.
- **Date:** 2026-12-16
- **Ticket:** R8.34 (manifest 388, GAP-DX1 machinery I)
- **Requirement ids:** REQ-LA-218, REQ-LA-219, REQ-LA-222, REQ-LA-223 and REQ-LA-228. Cited: REQ-XB-116, REQ-XD-060, REQ-XD-061 and REQ-XD-070.
- **Spec:** `docs/program/launch/launch-spec.md` §2.4.1 and §7.4 (AR-08, expected there as ADR-0463, a number allocated elsewhere since). `docs/program/experiments/experiments-spec.md` §3.5 and §6.8.
- **Rung (ADR-0024 obligation):** an explicit non-contract note. The change is experiment machinery in `hharness-env`, `hharness-runner` and `scripts/gce-backend/`. No `hh-embed/1`, kernel, schema or event-class change.

## Context

GAP-DX1 compares two network postures for the same harness, model, tasks and grading. Arm A is P2's allowlist (epoch 5 of protocol `fp-w1-q-x55`). Arm B opens the agent phase to any public host except the answer-key sites. The spec asks for arm B to stay a mediated, recorded posture and to be admitted as a new allowlist epoch by an ADR before any spend.

The existing freeze could not express arm B. The layer builder also writes the list digest into every rule's justification, so a new list would have changed the bytes of the verify layer even with the same hosts.

## Decision

1. **Epoch 6 is the open posture.** `AllowlistFreeze::open_minus_answer_keys` derives it from a closed freeze. The list gains one optional member, `agent_open{basis_digest, mirror_denies}`. It is written only when present, so every earlier freeze keeps its bytes and digest. The named agent hosts, verify hosts, permanent denies and withheld hosts are copied unchanged.
2. **What the agent layer allows.** The named grants, then one explicit any-host rule on ports 80 and 443. Deny rules are evaluated first, so a permanent deny beats it. `non_public_destinations: deny`, `--network none` and per-request decisions do not change. `git.harbor-framework.org`, the one dedicated TB 2.1 mirror host the answer scanner knows, is denied in this layer only.
3. **The verify layer is byte-equal across arms.** The setup and verify layers of an open freeze render under the basis freeze's digest.
4. **A freeze is checked when read.** `hh-w1` refuses a freeze whose recorded digest is not its list's own. The re-proof packet reader refuses an open list as an unknown member: open cells are not re-proof evidence. An open cell's record carries its own result label, because "no github.com" would be false.
5. **Probes run first.** The driver runs arm B's probes, then arm A's, through the real mediator and each arm's own cfg, before the proxy session exists. An expected allow needs the recorded allow and an established tunnel. Arm B must also name arm A's digest as its basis, and the two arms' cfgs may differ in `freeze_file` only.
6. **§6.8 governs missingness, not §3.3.** The two tables disagree when an agent exits non-zero but the verifier still produced a reward: §3.3 scores it, §6.8 calls it `infrastructure_failure`. The frozen protocol says "§6.8 as written", including exit 134, so `gap_dx1::settle` is a separate map and `facts::map_slot_facts` is untouched. Where causes overlap the order is: no cell report; no receipt; a proxy that halted itself (key leak, changed catalog, broken cost bound, spent root); premature budget refusal; then timeout, spent slot budget or context exhaustion (graded); then a call without a receipt; a provider failure on the last call; a non-zero exit. A provider error the harness recovered from is not a cause.
7. **Retries.** A new attempt gets its own id, directory, grant and slice, and the failed attempt stays. At most 2 per slot and 10 % of planned slots, rounded down (8 of 84). A verifier failure is regraded inside the cell by the existing bounded regrade and otherwise stays unresolved. No completion window exists in the driver.
8. **Stop rules read a closed record.** `StopFacts` has twelve members and none is a graded result. A unit starts only if its slot deadline plus a 900 s closing reserve fits before the dead-man, the compute ceiling and the calendar end. A proxy that halted itself serves no further call, so the window stops at once with cause `proxy_stopped` and disposition `withheld{infra}` instead of waiting for the 20 % rule. The window record is replaced after the probes and after every booked attempt, without outcomes, so a lost host does not lose the decisions. The graded result sits apart from the stop facts and is read only after the window ended. A launch that fails is booked as an infrastructure attempt.
9. **Arm-B integrity.** The stop fires on an allowed request to a denied host, on the scanner's `repo_solution` signature in a received body, or on the repository path `harbor-framework/terminal-bench-2-1` under any host. The last one covers GitHub's raw and API hosts, which `answer-scan/1` does not name; that detector is not changed. A received body includes the model's own earlier words, so a model that only names the repository also stops arm B. That is the literal rule and errs towards stopping. The canary flags a pass for review and does not stop the arm, because the spec names the repository signature only. An attempt that cannot be scanned counts as a stop cause. Pending arm-B slots become `withheld{integrity}`, running slots finish, and arm A continues, as the protocol is written. Flagged passes, and passes with a call nobody could read, are listed under `review_required` for HUMAN-H27.
10. **Slot grants are dynamic.** A slot slice is held against the proxy root cap from registration. Registering all 84 slots and their possible retries up front would need far more than the 14 USD cap. The session shim gains `--grant-dir`, which registers a slot at launch and returns its unspent slice at the end. Both members of a pair get their grants before either starts. The proxy answers control requests between model calls, and one call may run for 300 s, so the driver waits up to 900 s and then ends the window. The proxy's budget code is unchanged and stays the enforcer.

`withheld{probe_failed:<host>}` and `withheld{integrity}` are window dispositions of the launch spec. They are not added to the experiments supplement's closed `WithheldReason` set.

## Consequences

- The freeze record is `docs/build/reports/2026-12-16-gap-dx1-egress-allowlist-freeze-epoch-6.json`. Epoch 5 and earlier stay byte-identical.
- R8.35 freezes the seed string, the quote and the pre-registration over these rules. R8.36 owes the recorded legs of REQ-LA-219, REQ-LA-222, REQ-LA-223 and REQ-LA-228.
- **What the deny list cannot do.** It works on host names. It does not stop a request by IP address, domain fronting, an unknown mirror, or a copy on `github.com` or `huggingface.co`, which arm B must reach. The received-body scan is the control, and it sees only what reaches the model.
- The in-window scan reads received bodies and egress decisions. The full `answer-scan/1` over every scored trial, with fingerprints and tamper checks, still has to run before the fold.

## Alternatives considered

- **The alternative B′ (registries, GitHub and instruction-named hosts).** Closed by Q-L10.
- **Adding the mirror to `permanent_denies`.** Rejected: every layer carries those denies, so the verify bytes would differ between the arms.
- **Reusing the W4 scheduler.** Rejected: it is bound to the five-arm continuation rule, which reads outcomes of earlier rounds by design. Its launch, receipt, lane-probe and teardown functions are reused.
- **Terminating running arm-B slots at an integrity stop.** Rejected: it would turn slots that may be clean into missing ones, and the breach is already recorded.

## Revisit trigger

Reopen this ADR in any of these cases:
- GATE-G46 or the R8.35 pre-registration changes an arm, a retry bound or a stop rule.
- A TB 2.1 solution mirror on a dedicated host becomes known.
- A probe or a recorded window shows a request to a denied host that was allowed.
