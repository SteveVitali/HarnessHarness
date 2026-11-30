# ADR-0456: Round-8 launch-readiness scope, guard 1.2.0 and the marker alias convention (AR-01)

- **Status:** Accepted — the decisions it records were ratified with the launch spec (canonical v1.0, Q-L74; register row AR-01 in spec §7.4), accepted at GATE-G40 (operator verbatim "Accept all; authorize R8.1 only", LEDGER GATE DECISIONS 2026-11-30T07:43:55Z) and, for the dispatch posture, ruled by the operator at decomposition (OQ-2, verbatim "Headless, guard authoritative (Recommended)", 2026-11-30T04:45:12Z; manifest `### Round 8 decomposition decisions`). The act-readout line grammar (Decision 3) is the engineering form R8.1 chose for the ratified semantics.
- **Date:** 2026-11-30
- **Ticket:** R8.1 (manifest 346, GUARD-L)
- **Requirement ids:** REQ-LH-003, REQ-LH-004, REQ-LH-005, REQ-LH-006, REQ-LH-012, REQ-LH-026, REQ-LD-150, REQ-LC-027, REQ-LC-028 (→ REQ-LH-002); contributor leg of REQ-LH-008
- **Spec:** `docs/launch-spec.md` §0.6 (marker alias convention), §7.1 row R8.1, §7.2.2 row 346, §7.4 row AR-01, §7.6.1 (RI-03, RI-14), §7.10
- **Rung (ADR-0024 obligation):** an explicit non-contract note — this ADR governs the
  build-memory guard (`docs/build/tools/supplement_guard.py`) and the Round-8 program
  records, not the canonical kernel contract ladder.

## Context

Round 8 (launch readiness) is the third supplement round: `REQ-L[A-H]-[0-9]+` ids from the
ratified launch spec, owned through a 522-id coverage register. At registration the
retained guard, `hh-supplement-guard/1` 1.1.0, knew two frozen sources (Round 5, Round 6).
It routed Round 8 only by chain position, and its marker, window and spend legs ran for
Round 6 alone. It also misread three states. GATE-G39's readout was signed PASSED, but no
GATE DECISIONS row was ever written, so the gate read as unlanded. Two live stock warnings
had no baseline class. Both fixture batteries had decayed: the dispatch driver passed 17
of 22, and the supplement guard passed 46 of 64, with the run aborting at `x-paid-body`.
Spec §7.1 makes R8.1 the row that turns the guard into the Round-8 dispatch authority.
From R8.2 on, every dispatch boundary must show `PASS` and `DISPATCH — <id>` before and
after (REQ-LH-002, REQ-LC-028).

## Decision

1. **Third frozen source.** Guard 1.2.0 reads `docs/launch-spec.md` (sha256 pinned by the
   register's `supplement_sha256`) and `docs/build/planning/2026-11-30_round8-coverage.{md,json}`.
   It runs register, owner, alias, count and `verify_at` legs: 522 candidates (446 adopted,
   76 merged-with); one primary owner per id, the spec Appendix A owner verbatim; literal
   predicates recomputed; Appendix A's verify legs carried as `verify_at`, each anchored in
   its row's contract. A merged-with alias keeps **its own** owner (register rule R2): the
   guard reads `primary` and `target_primary` separately. The Round-6 "alias inherits the
   target's owner" rule is not imported, because 15 aliases are owned away from their
   target. Every Round-5/6 check and count is unchanged.
2. **Legs generalised to the active round.** `check_markers`/`check_window` (formerly
   `…6`) run for Rounds 6 and 8 with each round's frozen spec. `SPEND_GATES` gains
   GATE-G46. `LATER_ROUND_ID` refuses Round-9+ ids in Round 8 except as skeletons. Round-8
   window bodies come from the frozen §7.2.2 chain (GAP-DX1: GATE-G46 → R8.36 →
   HUMAN-H28), as Round 6's come from its plan. Marker aliases (`GATE-LP1`, `GATE-LP2`,
   `GATE-DX1`, `GATE-LAUNCH`, `HUMAN-L…`) are refused as Round-8 chain ids (spec §0.6,
   RI-14).
3. **Act-readout semantics (REQ-LD-150, REQ-LH-006).** An act record in an active-round
   readout is one line of a fixed grammar:
   `- **act-frozen** act: <ID> · command: \`<cmd>\``;
   `- **act-confirmation** acts: <ID>[, <ID>…] · utc: <UTC> · operator: … · channel: … · verbatim: "<words>" · verbatim_sha256: <hex>`;
   `- **act-executed** act: <ID> · utc: <UTC> · command: \`<cmd>\`[ · …]`.
   The guard applies four rules. A confirmation's `verbatim_sha256` must be the sha256 of
   its words. An executed act must cite a confirmation at or before its UTC (compared as
   times) that enumerates its id; a blanket confirmation counts only for the ids it
   lists, and "all" is not an id. An executed command must equal the act's frozen
   command, and an executed act with no `act-frozen` line fails. An act-like line
   outside the grammar fails rather than being skipped. A Round-8+ HUMAN row lands only
   by its readout at `Status: DONE` or `DECLINED`; `PARTIAL` never lands, and a decision
   row without a readout does not land it.
4. **`unused{<reason>}` disposition (REQ-LH-012).** A manifest gate cell
   `unused{<reason>}` counts its row as dispositioned in landing and dependency checks.
   This covers the GAP-DX1 rows after a GATE-G46 decline.
5. **Inputs leg (REQ-LH-008 contributor; owner CAP8.1).** Within the active round, every
   non-merge commit that touches `scripts/site/config/inputs.json` is checked. The round's
   commits are those reachable from HEAD and not from the parent of the commit that
   introduced its manifest banner, so a branch merged mid-round is included. Each commit
   is attributed to the first chain id in its subject, and that id must be R8.23, R8.38,
   or a correction-only insert whose own correction-only gate is recorded PASSED (OQ-3,
   OQ-4). The leg is skipped, with a note, outside a git checkout or in a shallow clone.
6. **Recorded state, append-only.** GATE-G39's signed ruling is restated as a dated
   GATE DECISIONS row transcribed from its readout's Signature block. The two unexplained
   stock warnings (BUILD_INDEX duplicate seq `325a`; the `p4-p4c-completion/run-root.tar.gz`
   size) are classified by dated, bounded baseline amendments. No existing row is edited.
7. **Dispatch posture (OQ-2).** Round-8 boundaries dispatch **headless** via
   orchestrate-build `drive-build`. The authority is the guard route: `PASS` with
   `DISPATCH — <id>` before and after each boundary, plus the stock validator. R8.1 alone
   dispatched under GATE-G40's `--no-checker` bootstrap. `dispatch_driver.py` stays the
   Round-5 **subagent**-route proof, and its preflight is unchanged: its fixtures' era
   synthesis pins `dispatchTarget: subagent`. LEDGER `dispatchTarget: headless` stands.
8. **Merge checkpoints are HUMAN rows** (HUMAN-H22, HUMAN-H23, HUMAN-H28;
   `mergePolicy: OPERATOR`). The guard lands them only by their readouts (Decision 3).

## Consequences

- The guard is the single Round-8 dispatch authority (CC1: one guard, three sources). A
  register, ownership or alias drift fails before dispatch rather than at CAP8.1.
- Fixture batteries replay recorded boundaries through era syntheses, fixture-side only.
  These are `era.py`, and the dispatch runner's `round`/`dispatchTarget`/`buildWorktree`
  pins. Stale literals are re-anchored with dated notes, and a failing patch no longer
  aborts the run. The supplement battery gains Round-8 and GATE-G39 cases; the dispatch
  battery is green at 22/22.
- Act readouts are machine-checkable, but only in the Decision 3 grammar. A readout that
  records acts in free prose is not checked. GATE-G42/G44/G46 and R8.27 must write the
  grammar, and an act line outside it fails the guard.
- The inputs leg attributes commits by subject. A landing commit must name its row id
  first (the repository's existing `R8.<n>: …` convention). CAP8.1's `git log`
  re-check remains the owner's pass.
- Cost: the guard reads one more ~600 KB spec and a 522-row register (sub-second). The
  inputs leg runs two bounded `git log` calls.

## Alternatives considered

- **Import the Round-6 alias-owner rule unchanged.** It would refuse the 15 cross-owned
  aliases that Appendix A assigns deliberately (split review SR-21), so it was rejected.
- **Give `dispatch_driver.py` a headless leg.** OQ-2 ruled against it. The guard route is
  harness-neutral, and the driver remains the frozen Round-5 proof.
- **Re-baseline the stand-in checker or relax fixture expectations.** Rejected because
  "a retained Round-5/6 fixture that would need its expectation changed" is a stop
  condition. Only stale inputs were repaired; no expected diagnostic changed.
- **Edit GATE-G39's history (or its readout).** Rejected: protected records only gain
  lines.

## Revisit trigger

Reopen when any of these occurs: a Round-9 supplement is registered (a fourth frozen
source, or a generalised source table); an act readout needs a form the Decision 3 grammar
cannot express; the operator changes the Round-8 dispatch posture (`dispatchTarget`, or
the guard as authority); or R8.6 extends the guard to 1.3.0 (`Guard.path()` and the
relocation map). That extension must keep every leg recorded here.
