<!--
  Round-8 contract — launch readiness (decompose-spec mode=extend, 2026-11-30).
  Spec: docs/launch-spec.md (canonical v1.0, ratified by the operator under Q-L74; sha256 326d89f3c24b…).
  Hand-off: docs/launch-decomposition-prompt.md (frozen). Partition + coverage:
  docs/build/planning/2026-11-30_round8-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES the spec; it does not copy a design. Executed contracts are frozen:
  amend by appending a dated note.
-->

# HUMAN-H22 — Merge checkpoint 1: stack through R8.26; Pages deploys

- **Sequence:** 375 of 401 · **Phase:** Round 8 · **Kind:** human
- **Alias:** merge checkpoint 1
- **base_branch:** current checkout
- **Depends on:** R8.26
- **Blocks:** GATE-G44, R8.27
- **Owner:** operator   **Scheduled:** trigger — R8.26 landed (PR open) (the actual date is recorded `date -u +%F` at the trigger)
- **Withheld until done:** release acts, GH-1, kit images, cold readers
- **Deferrals so far:** 0
- **Readout:** `docs/build/readouts/HUMAN-H22.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation)

> **Operator work — NOT an `implement-spec` input.** These are actions only the operator can
> take. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.
> Code tickets may proceed past this row only by opening D-rows that cite it and name the claims
> they withhold. The row itself is never skipped by default.

## Source (verbatim from the spec)

Spec [§7.3.2](../launch-spec.md#s7-3) HUMAN row (verbatim):

> | **HUMAN-H22** (merge checkpoint 1) | operator | R8.26 landed (PR open) | the stack through R8.26 merged with merge commits (R8.7's PR must not be squashed, Q-L44); the merged `main` SHA and the green Pages run id recorded | release acts, GH-1, kit images, cold readers |

Requirement rows this row's readout discharges (verbatim from the spec body):

> | REQ-LH-047 | R8.7's PR SHALL be merged with a merge commit (no squash), its PR body SHALL state it, and any stack merge that contains R8.7 SHALL preserve its pure-rename first commit. *Basis:* Q-L44; C2 F6 · *OL:* OL-15, OL-20 · *Source:* note 57 l.623 | `AC-7.10-47` · det · E — PR body; `git log --merges` | HUMAN-H22 |

## Checklist

- [x] Merge the stack through R8.26 with merge commits; R8.7's PR is not squashed and its pure-rename first commit survives (Q-L44, REQ-LH-047). — 2026-12-09 · [readout](../build/readouts/HUMAN-H22.md) <!-- tick with `date -u +%F` + readout pointer -->
- [x] Record in the readout the merged `main` SHA and the green Pages run id. — 2026-12-09 · [readout](../build/readouts/HUMAN-H22.md) <!-- tick with `date -u +%F` + readout pointer -->

## Exit criterion

The spec's exit cell above holds, recorded in the readout with the operator's own words, UTC time and channel, and the readout's `Status:` leaves PENDING. A HUMAN act readout lands only at `DONE` or `DECLINED`, never `PARTIAL` (REQ-LH-006, R8.1's leg); attempted but unconfirmed action is not completion.

## REQ coverage

<a id="ac-human-h22-req-lh-047"></a>

- **Primary (discharged by this marker's readout and its recorded words):** REQ-LH-047 (`AC-7.10-47` · det · E)

## DEFERRALS rule for tickets that run before this completes

A ticket that depends on this row but runs before it is done opens a `DF-<TICKET>-<n>` row (kind `P`) in `DEFERRALS.md` — why deferred = "HUMAN-H22 pending · withholds: <claim>", unblocked by = "HUMAN-H22 · owner: operator · trigger: R8.26 landed (PR open)", how to verify — and reports "gate pending": never a failure, never a fabricated pass, never a claim this row withholds (DEFERRALS rule 5). A second deferral stops the chain for the operator's explicit words. Follow the [manifest operating rules](00_MANIFEST.md#operating-rules) and RI-01…RI-16.
