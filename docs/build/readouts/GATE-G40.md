# GATE-G40 — Round-8 registration review; authorizes R8.1 only · readout
Status: PASSED

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim)

From the marker [`docs/tickets/345_GATE-G40__bootstrap.md`](../../tickets/345_GATE-G40__bootstrap.md), quoting Spec [§7.3.1](../../launch-spec.md#s7-3) gate row (verbatim):

> | **GATE-G40** (Round-8 registration; bootstrap) | Review the decomposed Round 8 before any dispatch (GATE-G20 precedent) | the partition and chain order (Part 3); the Round-8 REQ-L coverage register (522 ids: 474 note candidates + 48 program; primary owners, aliases, verify legs; RV-19); the Phase-4 fresh-context split-review record with dispositions; the ADR register and the enumerated frozen-spec amendment lines (Part 5) with the approver of record (NQ-1); LIC-1 = Q-L15 verbatim ("Restore canonical", 2026-11-29T22:02Z) (C-17), with note 54 F16's apache.org digest `cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30` (RV-25); the dispatch posture for R8.1 (guard `--no-checker` route + stock validator 0 violations; the five baseline diagnostics of F1 listed); the budget statement (Part 6); the freeze terms (Q-L63) | verbatim approval or redirect; credentials: none | R8.1 only |

Pre-registered thresholds: items 1–10 of the marker, each decided separately; none is pre-answered.

## Evidence (per item: source, `date -u` of the read, layer reached)

All reads at 2026-11-30T07:01:58Z in `~/MetaHarness-harnessharness-r8` at `b83755e9` (merge of PR #433), plus the ledger SETUP edit in the same commit as this readout.

### Item 1 — artifact identity (recomputed at presentation)

- `docs/launch-spec.md` sha256 `326d89f3c24b6323a3a7bfe273768d9dc4320532aa6b5efc87e653b89bf10565` — **equals** the hand-off value — layer: recorded
- `docs/launch-decomposition-prompt.md` sha256 `98376fe79180e4f502167fbd0836b01aa29744f1f06304e0ed2a34c938bedf01`
- `docs/build/planning/2026-11-30_round8-decomposition.md` `0a844088e90eb2f5f37e9238f6957feb68d9d43b45c1176e26ae94f9e3231167` · `…-coverage.md` `88f2bc7a957510250a8cbdaf10b63af22dfa1080b51bdae5d0baba0c96f46e4a` · `…-coverage.json` `0605b0a3b963db451f0b855c5a940f858f4b3e3002ef2425e8caf4ba94e72dc9` · `…-split-review.md` `81eb4d8a90272fe42c66aa0b33ecc61201324aa1137a64e5bc9e67d1cc9b94bc`
- `844f199d` is an ancestor of the chain base `b83755e9`: **yes**. The chain base contains rows 345–401 and the Phase-4 dispositions (SR-23 note): **yes** — the registration PR #433 merged at `b83755e9` (merge commit, 2026-11-30T06:46:24Z).
- Manifest `### Round 8 — 2026-11-30 · launch readiness (decompose-spec mode=extend; tail=minimal)` at line 705; 57 chain rows numbered 345–401.
- LEDGER: `round: 8` · `nextTicket: GATE-G40` · `lastCompleted: R7.10` · `dispatchTarget: headless` · `harness: claude-code/opus-1m/headless` · `buildWorktree`/`buildBranchBase`/`chainTip` → `~/MetaHarness-harnessharness-r8` / `claude/harnessharness-r8` / `claude/harnessharness-r8` (resolves to `b83755e9`) — set at SETUP; the registered `main` resolved locally to the stale local ref `844f199d`, which lacks rows 345–401 (that ref is checked out by another worktree and was not moved). See the PHASE LOG SETUP entry.
- `bash scripts/deferrals-open.sh` verbatim: **empty output** (rc 0).

### Item 2 — partition and chain order

- 57 rows = 38 R8 tickets (R8.36 a skeleton, no Run line) + CAP8.1, CAP8.2 + DOC8.1, nine gates GATE-G40…G48, seven HUMAN rows HUMAN-H22…H28; order and sequence numbers are spec §7.2.2's (decomposition record: no deviation). SR-09 reading of REQ-LH-011 through Q-L68 as the marker states.

### Item 3 — coverage register

- 522 ids (474 note + 48 program; 446 adopted / 76 merged-with), each with exactly one primary owner row — re-counted by the coordinator from the ticket files' Primary and merged-alias lines: 522 owned, 0 missing, 0 double-owned; 46 ids with verify legs; the 15 merged-with aliases owned at a row other than their target's owner are listed in the decomposition record.

### Item 4 — Phase-4 split review

- `docs/build/planning/2026-11-30_round8-split-review.md` (SR-01…SR-23: 0 blocker, 10 major, 13 minor) — every finding dispositioned in the manifest's `### Round 8 decomposition decisions` and the decomposition record: 16 accept, 7 adapt, 0 rebut.

### Item 5 — ADR register and amendment lines

- AR-01 ADR-0456 (Round-8 scope, guard 1.2.0, marker aliases; also the OQ-2 headless posture) · AR-02 ADR-0457 · AR-03 ADR-0458 · AR-04 ADR-0459 · AR-05 ADR-0460 · AR-06 ADR-0461 · AR-07 ADR-0462 · AR-08 ADR-0463 · AR-09 conditional (REQ-XH-105 deviation). Appendix F: F-01…F-11 and F-13…F-32 approved at O3 ratification (NQ-1 "Ratification approves all (Recommended)", 2026-11-30T01:44:41Z; Q-L74); the conditional F-12 at GATE-G42. ADR numbers are projections allocated at landing.

### Item 6 — LIC-1

- Q-L15 verbatim: "Restore canonical" — verbatim Apache-2.0 text; CHANGELOG notes the 0.1.0 artifacts carried the reworded file (received ≈2026-11-29T22:02Z, Devin CLI planning session, structured-question dialog; ledger §Q). apache.org digest (note 54 F16): `cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30`. Re-recorded here for R8.5 to cite (REQ-LD-156, REQ-LH-041).

### Item 7 — dispatch posture for R8.1, and the baseline

- `check-supplement-guard.sh` (stock checker): `verdict FAIL` · `route: HOLD — gate GATE-G40 pending — RETURN PASS` · `✗ [unexplained-diagnostic] stock warning not in the reviewed baseline classes: index|docs/build/BUILD_INDEX.md|BUILD_INDEX.md: 1 duplicate seq value(s) (BM-INDEX-01) (first: line 398 (325a))` · `✗ [unexplained-diagnostic] stock warning not in the reviewed baseline classes: size|docs/build/reports/compute/harvest/p4-p4c-completion/run-root.tar.gz|… exceeds 5 M…`
- `check-supplement-guard.sh --no-checker`: `verdict PASS` · `route: HOLD — gate GATE-G40 pending — RETURN PASS`. After a PASSED decision row lands, the route must read `DISPATCH — R8.1`.
- Stock validator `check-build-memory.sh .`: **0 violations, 71 warnings** (incl. the legacy `nextTicket` warning on rows 1–106).
- Fixture batteries (run at presentation): dispatch driver `run-fixtures: 17 passed, 5 failures` — `failed-gate`, `happy`, `pending-gate`, `skeleton`, `stale-signature`; supplement guard stock runner 27 ✓ and 10 failing cases (`round6-skeleton-run`, `round6-tail-minimal`, `x-disposition-tokens-pass`, `x-failed-basis`, `x-gate-criterion`, `x-gate-disposition`, `x-human-deferred`, `x-human-deferred-df-pass`, `x-human-marker`, `x-human-tokens-pass`, each also emitting a `BUILD_INDEX.md: 2 row(s) do not have the header's column count` diagnostic), then `AssertionError` at the `x-paid-body` patch — as R8.1's contract deliverable 6 records (its 46/18-of-64 figure is the run past the abort).
- **Baseline build/test — CI-verified, local env-blocked:** the tree of `b83755e9` (`20844bdcc987e134…`) is identical to PR #433 head `e94e5163`, whose CI run 46364922177 concluded **success** (build · test · fmt · drift on ubuntu-latest and macos-latest; cargo-deny; gitleaks). The local `cargo build --workspace --all-targets` failed with `No space left on device` (linker failure, `hharness-embed` test `r3_4`) when the volume reached 592 MiB free; the 13 GB target dir was removed (20 GiB free after). Recorded `skipped(disk-full)` — **not** a local pass. CI on `main` `b83755e9` itself was in progress at presentation.

### Item 8 — budget and freeze (quoted, never re-decided)

- Spec §7.5: GAP-DX1 model ≤ **$14.00**, compute ≤ **$6.00**, reserve **$5.00 not pre-authorized**, total **≤ $25.00**, all only under GATE-G46; **everything else in Round 8: $0**.
- Q-L63 verbatim: "Seven days; correction-only publication allowed"; REQ-LE-140 (no experiment window in the freeze); freeze-period corrections are `385a…` inserts with their own gate (OQ-3).

### Item 9 — operator rulings at decomposition (restated, not re-decided)

- OQ-1 "New dedicated worktree (Recommended)" · OQ-2 "Headless, guard authoritative (Recommended)" · OQ-3 "385a… inserts with own gate (Recommended)" · OQ-4 "Correction-only re-mint (Recommended)" — received 2026-11-30T04:45:12Z; verbatim in the manifest's `### Round 8 decomposition decisions`.

### Item 10 — not authorized by this gate

- Any row other than R8.1; product semantics; spend of any kind; provisioning; publication; external writes; merges. It answers no later gate.

<!-- agent-drafted:begin sha256=42c7c09bb75eb714dfc98dddea59ffa1dd1f1deb77fd3e6e878335146dde4076 -->
**Agent-drafted summary (not a decision).** SETUP is done: a new dedicated local worktree `~/MetaHarness-harnessharness-r8` (branch `claude/harnessharness-r8`, base `b83755e9` = merged PR #433) per OQ-1. Every pre-registered artifact digest recomputes to its hand-off value, the 57 Round-8 rows are present after row 344 under a `tail=minimal` banner, coverage is 522/522 with one primary owner each, the split review is dispositioned (16 accept / 7 adapt / 0 rebut), no deferral is open, and the stock validator reports 0 violations. The guard is red only for the two diagnostics R8.1 owns and routes `HOLD — gate GATE-G40 pending`; with `--no-checker` it passes on the same route. Both fixture batteries fail exactly as R8.1's contract records. Two things differ from the registered plan and are flagged for the operator: (1) `chainTip`/`buildBranchBase` now name `claude/harnessharness-r8` instead of `main`, because the local `main` ref is stale at `844f199d` (it lacks rows 345–401) and is checked out by another worktree; (2) the local baseline build was env-blocked by a full disk, so the baseline is CI evidence on the identical tree, not a local pass — and each Round-8 ticket build needs ≈ 13 GB of target space, so disk headroom is a dispatch risk for R8.1. Passing this gate authorizes R8.1 only.
<!-- agent-drafted:end -->

## Decisions requested (each separate)

1. Item 1 artifact identity incl. the SETUP change of `chainTip`/`buildBranchBase` to `claude/harnessharness-r8` — accept or redirect.
2. Item 2 partition and chain order — accept or redirect.
3. Item 3 coverage register — accept or redirect.
4. Item 4 split-review dispositions — accept or redirect.
5. Item 5 ADR register and amendment lines with approver of record — accept or redirect.
6. Item 6 LIC-1 re-recorded — confirm.
7. Item 7 scoped bootstrap authorization: **R8.1 only**, guard `--no-checker` route `DISPATCH — R8.1` + stock validator 0 violations; baseline = CI on the identical tree (local build `skipped(disk-full)`). Expiry: R8.1 landing. Void if: a reviewed artifact's bytes change, the base moves without re-review, or the validator reports a violation.
8–9. Items 8–9 quoted for the record — acknowledge.

## Signature   <!-- appended at signing; nothing above is edited or deleted -->

Operator decision (verbatim, received in the structured-question dialog between the readout commit 144dbfbf (2026-11-30T07:05:58Z) and the session's resume after an interruption; exact receipt time lost, recorded at resume 2026-11-30T07:43:55Z, via the Claude Code orchestrator session's structured-question dialog): "Accept all; authorize R8.1 only" — PASSED: items 1–9 accepted as presented, including both flagged deviations; scoped bootstrap authorizes R8.1 only (guard --no-checker route DISPATCH — R8.1 + validator 0 violations), expiring at R8.1's landing.
GATE DECISIONS row: 2026-11-30T07:43:55Z | GATE-G40
Operator confirmation of agent-drafted text: none given separately; the decision accepts the evidence items as presented. The agent-drafted block (sha256:42c7c09bb75e) is not represented as hash-confirmed.
Signed by: the operator. Recorded by claude-code/claude-opus-5-5/orchestrator, which does not sign.
