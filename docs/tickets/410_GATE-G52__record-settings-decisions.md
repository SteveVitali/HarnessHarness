<!--
  Round-9 contract — Round-8 routing-register cleanup + GAP-DX1 re-run (decompose-spec mode=extend, 2026-12-24).
  Authority: docs/build/LEDGER.md GATE DECISIONS 2026-12-24T04:04:19Z (two rows, operator verbatim).
  Partition + coverage: docs/build/planning/2026-12-24_round9-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES its sources (DEFERRALS rows, REQ-L ids, ADRs, spec §§); it does not copy a design.
  Executed contracts are frozen: amend by appending a dated note.
  Phase-4 fold-back 2026-12-24 (review docs/build/planning/2026-12-24_round9-review.md): F-06 (no dependency on
  GATE-G51; GH-7 after the merge checkpoint), F-09 (item 2's premise; item 1's location and spend basis), F-18,
  F-03 (deferred moves through the amendments record), F-12, § 3 item 5.
-->

# GATE-G52 — Record and settings decisions: DF-R8.16-1, DF-R8.10-1, DF-R8.10-2, GH-7

- **Sequence:** 410 of 425 · **Phase:** Round 9 · **Kind:** gate
- **Alias:** Round-9 record and settings decisions
- **base_branch:** current checkout
- **Depends on:** R9.6
- **Blocks:** the scoped `decompose-spec` insert that fleshes R9.7 and R9.12
- **Gate status:** PENDING — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G52.md` (created by the coordinator from `docs/build/readouts/_TEMPLATE.md` at presentation, drafted at xhigh; no pre-signed readout). It does not depend on GATE-G51 and may be presented in the same sitting; item 5 is then ruled conditionally on GATE-G51 item 2
- **Spend:** none — this gate authorizes no spend
- **Effort:** xhigh (readout upstream of dispatch)

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim from the authority)

The operator's Round-9 scope row (LEDGER GATE DECISIONS 2026-12-24T04:04:19Z), its recorded reading of track 1 (verbatim):

> (1) cleanup of the Round-8 routing register (ready items as tickets; one investigation ticket for DF-R8.29-1/DF-R8.30-1; DF-R8.16-1, DF-R8.10-1, DF-R8.10-2 and GH-7 routed to operator gates or HUMAN rows)

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered. Each item quotes its DF row (`bash scripts/bm-row.sh <id>`), states what each option changes — records, site code, site inputs, settings, spend, external acts — and what it withholds.

1. **DF-R8.16-1 (REQ-LA-206):** authorize, or not, a pin of the 220 P4-C r5c stores whose contents have no committed sha256 — a data act that produces a committed manifest of their sha256 values — followed by a later `hh-gap-extract/1` and `hh-gap-analysis/1` version carrying the P4-C network share and its residual (the row's exit; R9.7 mints that version); or leave REQ-LA-206 PARTIAL, deferred beyond Round 9. **Where the stores are, and the spend basis:** the committed records point at local retained copies under `~/hh-retained/` (`p4c/`, `p4c-completion/`) and at the sanitized P4-C archive on the public HF dataset (GATE-G38's upload leg); the readout re-confirms the location by listing paths only, never contents. If the 220 stores are in a local copy, the act is offline and USD 0 (no provider, VM or network call); if they are only in a cloud bucket, a VM or the public dataset, the act needs its own spend or external-read item and this gate does not authorize it.
2. **DF-R8.10-1 (REQ-LA-009):** the P4/P4-C plain sentences cannot yet name the control as REQ-LA-009 requires, and the named form carries the phrase "verdict-level parity with the original untested". The levels record **is** already a site input — `scripts/site/config/inputs.json` pins it as `p4-levels-gen3` → `docs/build/reports/2026-11-21-fp-p4-levels-gen3.json` (R8.23 commit C `a882b2af`, 2026-12-08); what is missing is the template slot and the claims check over it (CAP8.1: "baseline-name template and claims check not built; exit row R8.23 landed without it"). Options: (a) **a `p4c.*@2` template slot and check-site's `sentences` leg over the pinned record** — site code and `sentences.json`, a public surface, no input change (R9.7's body); (b) a rewording of REQ-LA-009 by spec amendment and ADR; (c) stay PARTIAL, deferred beyond Round 9. A parity experiment is out of Round 9 (manifest `## Out of scope`, Round 9): choosing one routes the row to a later round's scoped insert with its own gates.
3. **DF-R8.10-2 (REQ-LA-014):** the integrity counts and review form are not in the published P2 packet; binding them means pinning the flag-analysis/readout input — a record change through a publication batch — or stay PARTIAL, deferred beyond Round 9.
4. **GH-7 / DF-CAP8.2-2 (REQ-LD-042, Q-L52):** keep `deleteBranchOnMerge` off (as recorded at GATE-G48 item 8); or schedule R9.12, which runs **after HUMAN-H37's merge checkpoint**, on a merged stack — verify the out-of-chain chain-merge tooling (agent-skills `pr-chain-merge`) against auto-deleted head branches, then run GH-7 from a frozen act row with its own per-act confirmation and an after-state read (RI-11). The verification is either (i) in a real scratch GitHub repository — creating it, pushing branches, opening and merging stacked PRs and deleting it are external writes, each a frozen act row with its own confirmation — or (ii) a local-only emulation, whose limits the readout states (it cannot exercise GitHub's server-side branch deletion); or record WONTFIX with a reason.
5. **Publication routing** for whatever items 1–3 authorize: their drafts join the Round-9 publication batch (GATE-G54), minted by the re-run fold R9.10 on top of R9.7's records; if GATE-G51 declines the re-run, R9.7 mints the drafts and the GATE-G54 readout itself (ruled conditionally if GATE-G51 is not yet decided); any `inputs.json` change lands only in R9.11 after GATE-G54 (RI-03 as read for Round 9).

A ruling of "stay PARTIAL", "keep off" or "WONTFIX" moves its DF row to the deferred-beyond-Round-9 table by a dated DEFERRALS disposition and an entry in the Round-9 amendments record (citing this gate's PASSED row), and the follow-up skeleton takes `unused{<reason>}` when nothing is left in it. If items 1 and 2(a) are both authorized, the fleshing insert splits R9.7 (`R9.7a`/`R9.7b`): they touch different files, involve different acts and have different acceptance; if R9.7 carries the item-1 data act, the insert may also place it just before R9.10, so the act does not sit on Track 2's path.

## REQ coverage

- **Primary:** none (the ids are owned at R9.7 and R9.12 per the coverage register; this marker decides how).

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). This decomposition is not that disposition.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (RI-14).

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 9 scope` and RI-01…RI-16 as read there. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10).
