<!--
  Round-8 contract — launch readiness (decompose-spec mode=extend, 2026-11-30).
  Spec: docs/launch-spec.md (canonical v1.0, ratified by the operator under Q-L74; sha256 326d89f3c24b…).
  Hand-off: docs/launch-decomposition-prompt.md (frozen). Partition + coverage:
  docs/build/planning/2026-11-30_round8-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES the spec; it does not copy a design. Executed contracts are frozen:
  amend by appending a dated note.
-->

# HUMAN-H28 — DX1 billing reconciliation + merge checkpoint 3

- **Sequence:** 397 of 401 · **Phase:** Round 8 · **Kind:** human
- **Alias:** GAP-DX1 reconciliation + merge checkpoint 3
- **base_branch:** current checkout
- **Depends on:** R8.38
- **Blocks:** CAP8.1, CAP8.2
- **Owner:** operator   **Scheduled:** trigger — ≥ 24 h after the window's teardown (H18/H21 pattern), and R8.38 landed (the actual date is recorded `date -u +%F` at the trigger)
- **Withheld until done:** CAP8.2's spend sums; VD-2
- **Deferrals so far:** 0
- **Readout:** `docs/build/readouts/HUMAN-H28.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation)

> **Operator work — NOT an `implement-spec` input.** These are actions only the operator can
> take. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.
> Code tickets may proceed past this row only by opening D-rows that cite it and name the claims
> they withhold. The row itself is never skipped by default.

## Source (verbatim from the spec)

Spec [§7.3.2](../launch-spec.md#s7-3) HUMAN row (verbatim):

> | **HUMAN-H28** (GAP-DX1 reconciliation + merge checkpoint 3) | operator | ≥ 24 h after the window's teardown (H18/H21 pattern), and R8.38 landed | Ollama after-window balance read; GCP billed amount or `pending{clock}`; discrepancy class recorded (`settled_discrepant` allowed, never recomputed); the stack through R8.38 merged so Pages deploys LP2 | CAP8.2's spend sums; VD-2 |

Requirement rows this row's readout discharges (verbatim from the spec body):

> | REQ-LH-015 | HUMAN-H28 SHALL record the DX1 billing reads ≥ 24 h after teardown, and CAP8.2's sums SHALL cite it or `pending{clock}`. *Basis:* H18/H21 precedent · *OL:* OL-24 · *Source:* note 57 l.591 | `AC-7.10-15` · det · P — CAP8.2 record | HUMAN-H28 |

## Checklist

- [x] 2026-12-23 (readouts/HUMAN-H28.md) ≥ 24 h after the window's teardown: Ollama after-window balance read; GCP billed amount or `pending{clock}`; discrepancy class recorded (`settled_discrepant` allowed, never recomputed) (REQ-LH-015). <!-- tick with `date -u +%F` + readout pointer -->
- [x] 2026-12-23 (readouts/HUMAN-H28.md) Merge the stack through R8.38 so Pages deploys LP2. <!-- tick with `date -u +%F` + readout pointer -->

## Exit criterion

The spec's exit cell above holds, recorded in the readout with the operator's own words, UTC time and channel, and the readout's `Status:` leaves PENDING. A HUMAN act readout lands only at `DONE` or `DECLINED`, never `PARTIAL` (REQ-LH-006, R8.1's leg); attempted but unconfirmed action is not completion.

## REQ coverage

<a id="ac-human-h28-req-lh-015"></a>

- **Primary (discharged by this marker's readout and its recorded words):** REQ-LH-015 (`AC-7.10-15` · det · P)

## DEFERRALS rule for tickets that run before this completes

A ticket that depends on this row but runs before it is done opens a `DF-<TICKET>-<n>` row (kind `P`) in `DEFERRALS.md` — why deferred = "HUMAN-H28 pending · withholds: <claim>", unblocked by = "HUMAN-H28 · owner: operator · trigger: ≥ 24 h after the window's teardown (H18/H21 pattern), and R8.38 landed", how to verify — and reports "gate pending": never a failure, never a fabricated pass, never a claim this row withholds (DEFERRALS rule 5). A second deferral stops the chain for the operator's explicit words. Follow the [manifest operating rules](00_MANIFEST.md#operating-rules) and RI-01…RI-16.

> **Dated note 2026-12-22T01:48:08Z (coordinator insert; GATE DECISIONS 2026-12-22T01:39:06Z, "Fix it and run a new window (Recommended)").** GAP-DX1 now has two windows. This row's trigger reads "≥ 24 h after the **second** window's teardown (R8.36b), and R8.38 landed"; if GATE-G49 records a decline, it reads R8.36's teardown (2026-12-21T22:25:17Z). Its reads cover both windows and both projects: the Ollama after-window balance against the pre-window reads of each; the GCP billed amount or `pending{clock}` for `hh-dx1-5e7a09` (R8.36: 815,989 µ$ estimate) and for R8.36b's project (or the restored `hh-dx1-5e7a09`, if GATE-G49 chooses it, with the two windows' charges told apart by date); one discrepancy class per window (`settled_discrepant` allowed, never recomputed); and the GAP-DX1 total against the ≤ 25.00 USD envelope.

> **Dated note 2026-12-23T07:28:46Z (run-time insert R8.38a; GATE DECISIONS 2026-12-23T07:21:39Z, "Insert a correction ticket now (Recommended)").** Row 396a, R8.38a (`396a_R8.38a__post-lp2-text-corrections.md`), now sits between R8.38 and this row. It corrects the public passages that still say the GAP-DX1 diagnostic has not been run (the write-up's two passages, `docs/faq.md`, `docs/launch/answer-notes.md` A1, `docs/launch/courtesy-note.md`), offline and at USD 0. This row's trigger and reads are unchanged. Its merge checkpoint now also covers R8.38a's PR (R8.38's #512 is already merged, as `0a8f4b65`). That PR changes public surfaces before the operator has posted, so the coordinator's rule (2) of the manifest line of 2026-12-16T06:00:22Z applies to its merge: a posting hold before the merge, the affected launch checks repeated, then the hold cleared.
