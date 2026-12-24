# GATE-G51 — GAP-DX1 re-run design decisions (the design note) · readout
Status: PASSED

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim)

From the marker [`docs/tickets/409_GATE-G51__dx1-rerun-design.md`](../../tickets/409_GATE-G51__dx1-rerun-design.md), quoting the operator's Round-9 scope row (LEDGER GATE DECISIONS 2026-12-24T04:04:19Z) and the launch spec §2.4.1 (verbatim):

> (2) a GAP-DX1 re-run opened by one offline diagnosis row for the hf-model-inference arm-A oracle_failure, then a design note with operator decisions, a spec amendment and ADR, and a spend gate; its execution rows stay skeletons until the diagnosis lands.

> No completion window without a new operator authorization.

> Any change after a subject runs is a dated amendment, never silent.

Pre-registered thresholds: items 1–6 of the marker, each decided separately; none is pre-answered. Presented early under the operator's ruling of 2026-12-24T17:03:42Z ("Start R9.2 and draft GATE-G51 alongside (Recommended)"); a decision recorded now lands the gate when the chain reaches it (after R9.6).

## Evidence (per item: source, `date -u` of the read, layer reached)

All reads at 2026-12-24T17:17:27Z at `b2f2b813` (R9.1's PR #520 head `78631688` plus the coordinator's LEDGER rulings commit).

- **Item 1, the diagnosis record:** `docs/build/reports/2026-12-24-gap-dx1-oracle-failure-diagnosis.md` sha256 `f1bebe514a2d12b769b60883e2b1463591b427c83bef72e8868a4d2e57a29f5d`; its index `….json` sha256 `1c943b53a4ca75b2586729925d6f37a68acb03a2a8e5b56e24f2e537406a2659` (equal to its `.sha256` sidecar). Findings as labelled there: grading path (classification producer) **established**; settlement path **established**; regrade **ruled out** as having run; verify-phase network **ruled out** as why the verifier could not grade; agent-phase network **established** (arm A could not reach Hugging Face) and **consistent** with reward 0; the task **ruled out**; something else **not supported** — layer: recorded
- **Frozen records unchanged at read:** window `9e3a2167c054fab95bbc5e073ac83defaa6de96599b1fb712997678a27261eaa`, results `fd2e60cb1c0ae3ae0ac2a392159a212fb53efdf80f277da3e5d7edfb005fc2b8`, results-disclosed `c125122e26f5bf2cc11ed1f30d241b0e1c29ea3491a25543572f41b576953fba`, pre-registration `58302b90d9ccda1a1ba503c644bc5d0b0f5f5e58ef793d3188a8bf7f2a99dba8` — layer: recorded
- **The frozen protocol's Missingness row** (launch spec §2.4.1, l.455): "agent timeout → `budget_exhausted`, graded; verifier failure → regrade from sealed state, else unresolved" — layer: recorded
- **Exposure, record text only:** the classifier module dates from R6.9 (`73c5694c`, 2026-11-07) and is used by `hh_w1`, `harbor`, `reproof` and `verify_hosts`; `2026-11-19-fp-w4-window.json` carries 20 `verifier_unavailable{env_closed_or_unmounted}` dispositions; `2026-11-06-s4-completion.json` carries 10 `inconclusive{verifier_unavailable:no_parseable_verdict}` slots — layer: recorded (not examined beyond the text)

<!-- agent-drafted:begin sha256=974eef916ab5d9d9a985affce98a6aa605d4f6538e046f38aa16f69595c1a67c -->
**GATE-G51 design note (coordinator, Claude Code orchestrator session, Opus 5.5 at xhigh, 2026-12-24T17:17:27Z).** It is drawn from R9.1's committed diagnosis record and the frozen records it cites. It recomputes no frozen value: it does not compute a corrected Δ_E, and it does not state what one would show.

### What the diagnosis changes

The re-run was planned on the premise that eight arm-A slots could not be graded. R9.1 establishes that they were graded. In every slot the verifier wrote `reward.txt` = `0` and a CTRF report with 4 collected tests. Two defects in our own code then turned that graded result into `oracle_failure`:

- **Defect 1, the classifier.** `verdict::ctrf_facts` reads the CTRF report with the strict wire-JSON parser, which refuses non-integer numbers. Every CTRF report in the window carries them, so rule 3 never fired. At reward 0, rule 4 read the one verify-phase deny as bootstrap egress evidence. That deny was to the non-public address `0.0.0.0:5000`, refused by the non-public guard, and it appears in all 16 slots of this task in both arms.
- **Defect 2, settlement.** `gap_dx1::settle` maps any classification other than `decided` to `OracleFailure`, overriding the class it had already computed: `budget_exhausted` for 7 slots and `scored` for 1. The frozen protocol's Missingness row says an agent timeout is `budget_exhausted` and graded.
- **Not the cause:** the task (bytes identical across all 16 slots; arm B passed 8 of 8) and the verify-phase network (it served every public host the verifier needed). The restricted agent-phase network, which is the treatment being measured, is consistent with the reward of 0.

So a re-run would not repair a missing measurement. The measurement exists in the sealed harvest. A re-run would take fresh samples of a cell whose arm-A reward of 0 the diagnosis rates **consistent** (not established) with the designed treatment: arm A's agent could not reach the Hugging Face hub, which the task's instruction names as its download source.

### Options and recommendation, by item

1. **Basis.** Accept the diagnosis record as the basis (recommended), or return it with a named question.
2. **Re-run scope.** (a) the unresolved cell only: 8 arm-A slots in a new window, needing GATE-G53, a quote and new spend; (b) the full 84-trial design again; (c) a new pre-registered study; (d) **no new window**. *Recommended: (d) for now, with item 5(b).* The sealed outputs already hold the graded result. A new window would mostly re-measure a known mechanism, while the Round-8 envelope was model ≤ $14.00 and compute ≤ $6.00. (a) stays available later. Under (d), rows 412–417 take `unused{dx1_rerun_declined}`, and the post-GATE-G51 insert replaces them with the offline fix-and-correction rows below. With 5(b), GATE-G54 and R9.11 remain, because the correction is a record to publish.
3. **How the fix is made.** (a) **fix both defects with the task bytes identical** (recommended): no task file, image, digest or freeze epoch changes. The changes are in `verdict` (CTRF reading, through the canonical codec; CC1 forbids a second JSON parser), whether a `non_public_guard` deny counts as bootstrap evidence, and `settle`'s override order (ADR-0498 decision 6). Each is a code change with a regression test, and the runner pin changes. (b) a disclosed task-byte change: not indicated, since no finding points at the task. (c) no fix exists: not the case.
4. **Pre-registration handling.** Recommended: **a dated amendment of `58302b90…`** that records the two defects, the fix, and the fact that the Round-8 outcome was seen before the defects were found. Its Grading and Missingness rows stay as written: the fix makes the code follow them. A result computed under the fix from the sealed outputs is labelled a **post hoc correction**, not confirmatory. It is reported beside the frozen `inconclusive{unresolved_cell}`, which stays the result of record for Round 8. The alternative, a new pre-registration record, fits only a new window (2a to 2c).
5. **Records and claims.** (a) leave the Round-8 records as published; or (b) **a dated correction record beside the frozen records** (recommended, since R9.1 labels a grading and a settlement cause `established`). The record re-classifies the eight slots' sealed verifier outputs under the fixed code, offline at USD 0. This is a deterministic re-reading of collected bytes (the record's reading (ii) of "regrade from sealed state"), not a new verifier run. In the record's classifier counterfactual, only these 8 of the window's 85 classifications change. The record leaves to this gate whether such a re-reading counts as a completion window or as a recomputation of a frozen outcome. Choosing 5(b) is the new operator authorization the protocol requires for it either way. The frozen outcome stays the result of record. It is published only through GATE-G54. The frozen records stay byte-unchanged (RI-01, RI-05), and the public site's GAP-DX1 sentence changes only through that publication gate.
6. **What follows.** The scoped insert at xhigh, with a fresh-context review, writes the amendment and ADR. Under the recommendation it then fleshes three offline rows in place of the re-run block: (i) the code fix with regression tests; (ii) an exposure check; (iii) the correction record. Each is USD 0, and none needs GATE-G53.

### Open question the recommendation depends on: exposure beyond GAP-DX1

The classifier has existed since R6.9 (2026-11-07) and also ran in the Round-6 windows (`hh_w1`, `harbor`, `reproof`). I checked only record text, read-only:
- W4's 20 `verifier_unavailable` entries carry a different cause, `env_closed_or_unmounted`.
- S4's 10 `inconclusive{verifier_unavailable:no_parseable_verdict}` slots predate R6.9 and were not examined.

Whether defect 1 changed any other published classification is **not established**. The recommended exposure check, step (ii) above, answers it before any correction is published. If it finds more affected records, they join the same correction under GATE-G54.
<!-- agent-drafted:end -->

## Signature   <!-- appended at signing; nothing above is edited or deleted -->
Operator decisions, items 1–4 (verbatim, received 2026-12-24T18:27:21Z via Claude Code orchestrator session, structured-question dialog): "Accept the diagnosis as the basis (Recommended)" · "(d) No new window (Recommended)" · "(a) Fix both defects, task bytes identical (Recommended)" · "Dated amendment of the pre-registration (Recommended)"
Operator decision, item 5 (verbatim, received 2026-12-24T18:27:58Z via Claude Code orchestrator session, structured-question dialog): "(b) Dated correction beside frozen records (Recommended)"
Operator decision (verbatim, received 2026-12-24T18:27:58Z via Claude Code orchestrator session, structured-question dialog): "I sign GATE-G51 as PASSED (Recommended)" — verbatim_sha256 c955b10ec33728dace4d663b19e4bd0a2677a35810632f0ce1d952a37a061306
GATE DECISIONS row: 2026-12-24T18:27:58Z | GATE-G51
Operator confirmation of agent-drafted text (verbatim, 2026-12-24T18:27:58Z): "I sign GATE-G51 as PASSED (Recommended)" — covers sha256:974eef916ab5
Landing: decided early under the operator's ruling of 2026-12-24T17:03:42Z; the gate lands when the chain reaches row 409 (after R9.6), as its marker allows. What follows: the scoped `decompose-spec mode=extend` insert at xhigh with a fresh-context review (item 6), shaped by these answers — rows 412–417 `unused{dx1_rerun_declined}`; offline fix, exposure-check and correction rows in their place; GATE-G54 and R9.11 kept. No spend.
Signed by: the operator. Recorded by Claude Code (Opus 5.5) orchestrator session, which does not sign.
