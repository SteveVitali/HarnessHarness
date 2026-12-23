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

- [ ] Before the first post: merge the dating-only commit (write-up filename and dateline); L-4 re-run for the write-up and L-9 CI run on it; it becomes the launch commit of record (RV-13, per Q-L69). *Decomposition note (not spec text; split review SR-05):* the coordinator prepares the commit with R8.28's `scripts/launch/date-writeup.sh` on the operator's instruction; the operator merges it; the L-4 re-run record and the L-9 run id are committed as this readout's evidence. <!-- tick with `date -u +%F` + readout pointer -->
- [ ] Write the HN and X posts from the fact sheet (Q-L67); each passes the claims trace within 24 h before posting (REQ-LE-123); re-trace texts changed after HUMAN-H24 or older than 24 h, and the day-2 texts (Q-L59). <!-- tick with `date -u +%F` + readout pointer -->
- [ ] HN and X on day 0; r/LocalLLaMA and an HF community post after day 2 (Q-L59), not before the courtesy note + 72 h. <!-- tick with `date -u +%F` + readout pointer -->
- [ ] Supply as-posted text, URL and UTC time for `docs/launch/as-posted/`; daily triage entries days 0–7 (REQ-LE-144); observe the freeze to day 7. <!-- tick with `date -u +%F` + readout pointer -->

## Freeze-period corrections and post-day-7 obligations

- **Decomposition note (not spec text; operator ruling OQ-3, 2026-11-30T04:45:12Z; split review SR-06):** a correction-only publication during the freeze is a scoped `decompose-spec mode=extend` insert numbered `385a…` (after GATE-G45, before HUMAN-H25) with its own correction gate, so the guard routes it while HUMAN-H25 is open — no guard change; reader-path fixes that can wait go in as `387a…`. Each insert carries a fresh-context review (REQ-LH-031, REQ-LE-146); a freeze-period insert's landing that touches `scripts/site/config/inputs.json` is the gated correction-only landing REQ-LH-008 admits.
- **Decomposition note (not spec text; split review SR-18):** the weekly triage readouts after day 7 (to day 30, REQ-LE-144) and the day-14 Round-9 route decision (REQ-LE-146) are not part of this row's exit; R8.33 schedules them, they are recorded as they fall due, and CAP8.2 verifies them or routes them with owner and trigger.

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

## Dated note — 2026-12-23T07:28:46Z (run-time insert R8.38a)

- Row 396a, R8.38a (`396a_R8.38a__post-lp2-text-corrections.md`; GATE DECISIONS 2026-12-23T07:21:39Z, "Insert a correction ticket now (Recommended)"), corrects the public passages that GAP-DX1's run made untrue: the write-up gains a dated addendum (its text above the addenda and its dateline are unchanged), `docs/faq.md` is corrected in place, and `docs/launch/answer-notes.md` and `docs/launch/courtesy-note.md` gain dated addenda.
- These are surfaces the posts link or the operator answers from, so every claims-trace record made before R8.38a's content commit is invalidated for them (REQ-LE-123). The texts are traced again against the corrected surfaces within 24 h before posting, and a corrected day-0 text needs the operator's approval again. The coordinator drafts the corrected X post outside the repository; the posting hold stays until the operator approves it (ruling 2026-12-23T07:21:39Z).
- The courtesy note stays declined (HUMAN-H24, 2026-12-15T17:08:04Z; L-14 waived 2026-12-15T18:26:06Z), so the checklist's "courtesy note + 72 h" clause is unchanged. The launch commit of record (`c32cbf5f`) is unchanged.
