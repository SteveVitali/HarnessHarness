<!--
  Round-8 contract — launch readiness (decompose-spec mode=extend, 2026-11-30).
  Spec: docs/launch-spec.md (canonical v1.0, ratified by the operator under Q-L74; sha256 326d89f3c24b…).
  Hand-off: docs/launch-decomposition-prompt.md (frozen). Partition + coverage:
  docs/build/planning/2026-11-30_round8-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES the spec; it does not copy a design. Executed contracts are frozen:
  amend by appending a dated note.
-->

# HUMAN-H25 — Dating-only commit (per Q-L69) + operator posts + first-week triage; freeze to day 7

- **Sequence:** 386 of 401 · **Phase:** Round 8 · **Kind:** human
- **Alias:** posts and first-week triage
- **base_branch:** current checkout
- **Depends on:** GATE-G45
- **Blocks:** R8.33
- **Owner:** operator (sole responder, Q-L60)   **Scheduled:** trigger — GATE-G45 PASSED (the actual date is recorded `date -u +%F` at the trigger)
- **Withheld until done:** the day-7 outcome record
- **Deferrals so far:** 0
- **Readout:** `docs/build/readouts/HUMAN-H25.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation)

> **Operator work — NOT an `implement-spec` input.** These are actions only the operator can
> take. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.
> Code tickets may proceed past this row only by opening D-rows that cite it and name the claims
> they withhold. The row itself is never skipped by default.

## Source (verbatim from the spec)

Spec [§7.3.2](../launch-spec.md#s7-3) HUMAN row (verbatim):

> | **HUMAN-H25** (posts and first-week triage) | operator (sole responder, Q-L60) | GATE-G45 PASSED | the operator writes the HN and X posts from the fact sheet (Q-L67; the Show HN body states that coding agents built the code through gated, recorded tickets), each passing the claims trace within 24 h before posting (REQ-LE-123): texts changed after the HUMAN-H24 trace or older than 24 h at posting, and the day-2 texts (Q-L59), are re-traced before posting, and R8.33 commits the as-posted texts with their trace rows (RV-01, per Q-L73); before the first post, the operator merges a dating-only commit (write-up filename and dateline), on which L-4 is re-run for the write-up and L-9 CI runs, and which becomes the launch commit of record (RV-13, per Q-L69); HN and X on day 0, r/LocalLLaMA and an HF community post after day 2 (Q-L59), not before the courtesy note + 72 h; as-posted text, URL and UTC time supplied for `docs/launch/as-posted/`; daily triage entries days 0–7 (REQ-LE-144); the freeze observed to day 7 | the day-7 outcome record |

Requirement rows this row's readout discharges (verbatim from the spec body):

> | REQ-LE-137 | Posting, scheduling and replying SHALL be operator acts on the Q-L59 channels — HN and X on day 0, r/LocalLLaMA and an HF community post after day 2, from the same audited kit; the operator supplies the as-posted text, URL and UTC time for `as-posted/`. (per Q-L59; RV-25) *Basis:* F1; brief §6 · *OL:* OL-21, OL-24 · *Source:* note 56 l.463 | `AC-6.5-1` · agt · P — As-posted entries present after launch, per channel (Q-L59) | HUMAN-H25 |

> | REQ-LE-142 | The operator SHALL be the only responder on every public channel; agents MAY prepare private triage notes and evidence lookups and SHALL NOT post replies. (per Q-L60) *Basis:* F1, F20 · *OL:* OL-21 · *Source:* note 56 l.468 | `AC-6.5-6` · det+agt · P — `triage.md` statement; review | HUMAN-H25 |

> | REQ-LE-144 | Days 0–7 (then weekly to day 30) SHALL each have an append-only triage readout `docs/build/reports/launch/<D>-triage.md` with source URL, class and disposition per item. *Basis:* F20 · *OL:* OL-06, OL-07 · *Source:* note 56 l.470 | `AC-6.5-8` · agt · P — Readouts present | HUMAN-H25 |

## Checklist

- [ ] Before the first post: merge the dating-only commit (write-up filename and dateline); L-4 re-run for the write-up and L-9 CI run on it; it becomes the launch commit of record (RV-13, per Q-L69). <!-- tick with `date -u +%F` + readout pointer -->
- [ ] Write the HN and X posts from the fact sheet (Q-L67); each passes the claims trace within 24 h before posting (REQ-LE-123); re-trace texts changed after HUMAN-H24 or older than 24 h, and the day-2 texts (Q-L59). <!-- tick with `date -u +%F` + readout pointer -->
- [ ] HN and X on day 0; r/LocalLLaMA and an HF community post after day 2 (Q-L59), not before the courtesy note + 72 h. <!-- tick with `date -u +%F` + readout pointer -->
- [ ] Supply as-posted text, URL and UTC time for `docs/launch/as-posted/`; daily triage entries days 0–7 (REQ-LE-144); observe the freeze to day 7. <!-- tick with `date -u +%F` + readout pointer -->

## Exit criterion

The spec's exit cell above holds, recorded in the readout with the operator's own words, UTC time and channel, and the readout's `Status:` leaves PENDING. A HUMAN act readout lands only at `DONE` or `DECLINED`, never `PARTIAL` (REQ-LH-006, R8.1's leg); attempted but unconfirmed action is not completion.

## REQ coverage

<a id="ac-human-h25-req-le-137"></a>
<a id="ac-human-h25-req-le-142"></a>
<a id="ac-human-h25-req-le-144"></a>
<a id="ac-human-h25-verify-req-le-107"></a>

- **Primary (discharged by this marker's readout and its recorded words):** REQ-LE-137 (`AC-6.5-1` · agt · P), REQ-LE-142 (`AC-6.5-6` · det+agt · P), REQ-LE-144 (`AC-6.5-8` · agt · P)
- **Verify legs carried here:** REQ-LE-107 (owner R8.29; det · P)

## DEFERRALS rule for tickets that run before this completes

A ticket that depends on this row but runs before it is done opens a `DF-<TICKET>-<n>` row (kind `P`) in `DEFERRALS.md` — why deferred = "HUMAN-H25 pending · withholds: <claim>", unblocked by = "HUMAN-H25 · owner: operator (sole responder, Q-L60) · trigger: GATE-G45 PASSED", how to verify — and reports "gate pending": never a failure, never a fabricated pass, never a claim this row withholds (DEFERRALS rule 5). A second deferral stops the chain for the operator's explicit words. Follow the [manifest operating rules](00_MANIFEST.md#operating-rules) and RI-01…RI-16.
