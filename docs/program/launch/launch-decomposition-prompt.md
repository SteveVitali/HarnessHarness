# Launch-readiness program — decomposition hand-off (frozen)

- **Written:** 2026-11-30T01:48:51Z by the coordinator at ratification (synthesize-spec `ratify`, O3).
- **Spec:** [`docs/launch-spec.md`](launch-spec.md) — canonical v1.0, ratified by the operator under Q-L74. sha256 at hand-off (with the canonical status line): `326d89f3c24b6323a3a7bfe273768d9dc4320532aa6b5efc87e653b89bf10565`; pre-flip v0.2 draft sha256 `0a0eedc7e4288bb805f539d6aeaf462c90f1e50025564f242006b8f05f964106` (commit `fc079bda`).
- **Upstream record:** [research ledger](launch-research-ledger.md) (frozen; §Q register Q-L1…Q-L74, NQ-1, NQ-2), [founding brief](launch-brief.md), [outline trace](launch-OUTLINE_TRACE.md) (24/24 OL obligations mapped), research index = spec Appendix C (notes `research/43, 44, 46, 50, 53, 55`, `design/45, 47, 48, 49, 51, 52, 54, 56, 57`; review `design/58`).
- **Mode:** frozen. Do not edit; a changed invocation is a new dated hand-off file.

## 1. Invocation

```
decompose-spec spec=docs/launch-spec.md build_name=launch mode=extend \
  tickets_dir=docs/tickets tail=minimal req_id_pattern='REQ-L[A-H]-[0-9]+' \
  dispatch_target='<fresh top-level Opus-class session, 1M context, headless>'
```

This is spec §7.9 (note 57 Part 10.2) with `build_name` and `tickets_dir` made explicit. `mode=extend` appends the banner `### Round 8 — <date -u +%F> · launch readiness (decompose-spec mode=extend; tail=minimal)` to `docs/tickets/00_MANIFEST.md` after row 344 (the manifest tail at `main` `844f199d`; re-check at run time — `main` moves). Round 8 is the plan of spec §7.1–§7.3: 57 rows = 38 R8 tickets (R8.36, the GAP-DX1 window, a skeleton) + CAP8.1, CAP8.2 + DOC8.1, nine gates GATE-G40…G48 and seven HUMAN rows HUMAN-H22…H28. The decomposer may re-partition only with a reason recorded in its Phase-4 fresh-context split review (Q-L6), written to `docs/build/planning/<D>_round8-decomposition.md`.

Run it in the program worktree `~/MetaHarness-harnessharness-launch` (branch `claude/launch-spec` or a branch from it), never in the shared build worktree `~/MetaHarness-harnessharness`. The manifest, contracts and LEDGER registration land through an operator-merged PR (`mergePolicy: OPERATOR`).

## 2. Binding constraints for every Round-8 row

- ⚑ **Founding constraints** (brief §6): the planning decisions bind; repository governance binds unchanged (frozen and historical records corrected only by dated notes/ADRs, generated artifacts only through their generators, `mergePolicy: OPERATOR`, no new dependency without an ADR, the site generated from committed records, publication an operator gate); spend only behind a pre-registered operator spend gate, the funded diagnostic ≤ $25 unless re-authorized; no result promoted; the launch posts are the operator's acts.
- ⚑ **Operator decisions** are the ledger §Q verbatim (Q-L1…Q-L74, NQ-1, NQ-2); spec §1 summarizes them and never replaces them.
- ⚑ **Spend.** Only GATE-G46 authorizes spend: GAP-DX1 ≤ $25 (model ≤ $14.00, compute ≤ $6.00, reserve $5.00 not pre-authorized; Q-L10). Every other row is $0.
- ⚑ **Skeleton rule.** R8.36 (the GAP-DX1 window) is a `Kind: skeleton` row with no Run line until GATE-G46 passes; a scoped `decompose-spec` insert then fleshes it. A pending gate is RETURN PASS, never pre-answered.
- ⚑ **Guard first** (spec §7.7, §7.8). GATE-G40 authorizes R8.1 only, dispatched with the retained guard's route computed in `--no-checker` mode plus the stock validator at 0 violations (the GATE-G8/GATE-G20 precedent). R8.1 makes the guard green (GATE-G39 restatement, dated baseline amendments) and adds the Round-8 legs. From R8.2 on: `check-supplement-guard.sh` → `PASS` with `DISPATCH — <id>` before and after each dispatch boundary.
- **External acts** run only from frozen act rows with per-act confirmations (Q-L8). Input-set changes land only in R8.23 and R8.38 after their gates. Under a GATE-G42 "removal" ruling, DS-3 runs in R8.22 before DS-0b (Q-L68).
- **Merges** at HUMAN-H22 (after R8.26), HUMAN-H23 (after R8.31) and HUMAN-H28 (after R8.38) at minimum (NQ-2); R8.7's PR is merged with a merge commit, never squashed (Q-L44).
- **Launch acceptance:** GATE-G45 carries note 56 F14 verbatim (spec §6.4.1) as resolved by Q-L70, Q-L72 and Q-L73; the write-up is dated by the HUMAN-H25 dating-only commit (Q-L69); a seven-day correction-only freeze follows the signature (Q-L63).
- **Requirement IDs:** `req_id_pattern: REQ-L[A-H]-[0-9]+`, append-only, verbatim; 522 ids. Every adopted id maps to exactly one primary owner unit (spec Appendix A); merged ids keep their literal predicates at the target. The round-5 `REQ-[A-H]-[0-9]+` and experiments `REQ-X[A-H]-[0-9]+` registers are untouched; no mixed matcher.
- **Invariants:** RI-01…RI-16 (spec §7.6) bind every row; the canonical CC1–CC10 and the Round-6 XO-01…XO-06 continue wherever their machinery is touched; the root `AGENTS.md` repository invariants apply (K-2, CC7 regenerate-not-patch, CC10, durable-before-visible, honest refusal, secrets as `provided: yes/no`, build-memory writes via shell/python + `git diff` verification).
- **Marker aliases** (LP1, LP2, DX1, LAUNCH, the merge checkpoints) never appear as ids (C-11; spec §0.6).
- **ADRs and amendments:** the ADR register of spec §7.4 (ADR-0456+, projections allocated at landing). Each spec Appendix F line becomes one manifest `## Spec amendments applied` line with its ADR, written by its owning unit; approver per NQ-1 (O3 ratification for F-01…F-11 and F-13…F-32; the conditional F-12 at GATE-G42).

## 3. Sizing (Q-L7)

The implementation worker is a fresh top-level Opus-class session with a 1M context, headless, auto-compaction as a soft ceiling (spec §7.1): **S** ≤ 600 changed source/test lines, **M** ≤ 1,500, **L** ≤ 3,000, each excluding generated files, goldens, fixtures and records. Phase 4 re-checks every row against this ceiling.

## 4. Registration and scope text

- **LEDGER** (`docs/build/LEDGER.md`) at the extension: `round: 8`, `projectStatus: IN_PROGRESS`, `nextTicket: GATE-G40`, a resolvable `chainTip`/`buildBranchBase`, and `dispatchTarget`/`harness` for the Q-L7 target (spec §7.9).
- **`### Round 8 scope`** in the manifest: spec §7.7's quoted operating-rules text, verbatim.
- **Tail = minimal** for the reasons in spec §7.9; CAP8.2 takes the CAP.3 + live-read role.

## 5. Coverage register

A literal owner table plus a machine-readable companion at `docs/build/planning/<D>_round8-coverage.{md,json}`, sourced from spec Appendix A, written with the decomposition (the round-5 and Round-6 precedent).
