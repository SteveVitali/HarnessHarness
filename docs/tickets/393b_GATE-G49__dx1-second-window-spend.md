<!--
  Round-8 contract — run-time insert (decompose-spec mode=extend, scoped GAP-DX1 second-window insert; 2026-12-22).
  Authorization: docs/build/LEDGER.md `## GATE DECISIONS` row 2026-12-22T01:39:06Z, GAP-DX1 new window (DF-R8.36-2):
  "Fix it and run a new window (Recommended)". GATE-G49 is a normal gate, presented to the operator — NOT pre-answered.
  Executed contracts are frozen: amend by appending a dated note.
-->

# GATE-G49 — GAP-DX1 second-window spend gate

- **Sequence:** 393b of 401 · **Phase:** Round 8 · **Kind:** gate
- **Alias:** GAP-DX1 second-window spend (the GATE-G46 envelope's remainder). The alias never appears as an id (C-11, RI-14).
- **base_branch:** current checkout
- **Depends on:** R8.36a
- **Blocks:** the scoped insert that fleshes R8.36b
- **Gate status:** PASSED 2026-12-22 (readout `docs/build/readouts/GATE-G49.md`) — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G49.md` (drafted `Status: PENDING` by R8.36a, deliverable 4; never pre-signed)
- **Spend:** none by itself. It authorizes, or declines, a second GAP-DX1 window inside what remains of GATE-G46's envelope: model ≤ 14.00 USD at the proxy root cap, compute ≤ about 5.18 USD (6.00 USD less R8.36's estimate), reserve 5.00 USD not pre-authorized, GAP-DX1 total ≤ 25.00 USD across both windows (spec §7.5)

> **Revised 2026-12-22T02:04:13Z, before presentation** (coordinator ruling, insert review 2026-12-22; independent review of `c9c2f853`): the departure recorded in R8.36a's ADR and GATE-G49 joining `SPEND_GATES` (items 4, 8); the project act after the operator's answer, deletion by the coordinator on a decline (item 3); the billing read at presentation (item 6); the posting timeline (item 7).

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim from the spec)

The spec has no row for a second GAP-DX1 window. This gate applies GATE-G46's row to what remains of its envelope, under the operator's ruling of 2026-12-22T01:39:06Z and the spec's own provisions for a new operator authorization: REQ-LA-222's completion clause and §7.5's reserve row (a scoped gate). Spec [§7.3.1](../launch-spec.md#s7-3) gate row (verbatim):

> | **GATE-G46** (GAP-DX1 spend, Q-L10) | Authorize the diagnostic window and its archive upload | REQ-XH-004 fields (model authorization, compute authorization separately, quote id, hard-cap formula); A3 F15 verbatim: "Operator authorizes, verbatim: model ≤ $14.00 (proxy root cap), compute ≤ $6.00 (quote ceiling, 12 h dead-man), reserve $5.00 not pre-authorized"; the committed `hh-gap-dx-prereg/1` hash (minted by R8.35 before any subject) and the quote record (planning cap ≈ $13.07 model + ≈ $5.42 compute; expected ≈ $9.4); the egress-epoch ADR (accepted); the probe plan; the stop rules (REQ-LA-223); the B-arm posture (Q-L10 "open-minus-answer-keys egress arm by ADR"); act DS-2 (C-19; role allow-list from GATE-G42); window start ≥ the end of the freeze | verbatim authorization or decline; credentials re-confirmed from HUMAN-H26 | the scoped insert that fleshes R8.36 |

Spec [§2.4](../launch-spec.md#s2-4) (verbatim):

> | REQ-LA-222 | Missingness SHALL follow §6.8 as written, including non-zero agent exits and OOM as `infrastructure_failure` with ≤ 2 new attempts per slot; any unresolved E slot SHALL refuse Δ_E with all-planned bounds; no completion window SHALL run without a new operator authorization. *Basis:* F4, F12 · *OL:* OL-11, OL-24 · *Source:* note 45 l.334 | `AC-2.4-7` · det · E — build leg: Mapping-table test includes exit 134; **verify leg R8.36** · det · R — the window record's slot dispositions follow the mapping table | R8.34 |

Spec [§7.5](../launch-spec.md#s7-5) (verbatim):

> | GAP-DX1 reserve | **$5.00, not pre-authorized** | infrastructure overrun or completion only | a new operator authorization (a scoped gate), never outcome-driven | HUMAN-H28 |

REQ-XH-004 (experiments spec §10.3): every paid execution ticket is preceded by a GATE row whose readout records verbatim the model authorization, the compute authorization (separately), the quote id and the hard-cap formula; no ticket authorizes spend.

**Recorded departure.** §7.5 and the manifest's `### Round 8 scope` say that only GATE-G46 authorizes spend. GATE-G49 authorizes nothing beyond GATE-G46's signed lines: its model and compute lines are those lines less R8.36's recorded consumption, and the total stays ≤ 25.00 USD. It is a new gate because REQ-LA-222 and the R8.36 contract forbid a restart or completion window without a new operator authorization, and because REQ-XH-004 needs a readout with the quote id and hard-cap formula for this window. The departure is recorded in R8.36a's ADR, citing §7.5's reserve-row route, "a new operator authorization (a scoped gate)" (coordinator ruling, insert review 2026-12-22, item 4). R8.36a adds GATE-G49 to the guard's `SPEND_GATES`, so its REQ-XH-004 readout-field leg covers this gate (item 8). The guard's paid-body and window-order legs read the spec's §7.2.2 chain only, so for R8.36b the skeleton kind (`skeleton-dispatch`) and the stock validator's no-`Run` check carry that discipline, as Round 7 recorded for its inert legs.

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered.

1. **REQ-XH-004 readout fields:** model authorization, compute authorization (separately), quote id, hard-cap formula; the reserve stated as not pre-authorized.
2. **The remaining envelope** computed from GATE-G46's lines and R8.36's committed records (readout item 2): model 14,000,000 µ$ less R8.36's 0 µ$ = 14,000,000 µ$; compute 6,000,000 µ$ less R8.36's 815,989 µ$ estimate = 5,184,011 µ$; reserve 5,000,000 µ$ not pre-authorized; total ≤ 25.00 USD across both windows. Unsettled figures (model `pending{clock}`, compute `pending{provider_console_read}`) enter at their recorded upper bound; a larger billed or settled figure read before the window replaces it, and one that leaves less compute than the quoted ceiling, or any provider charge for the R8.36 window, stops the window for the operator before provisioning. The readout requires a read-only billing read of R8.36's project at presentation; if billing has not posted, the window relies on the recorded estimate, which already counts the declared egress, and the readout says so; any posted figure above 949,580 µ$ stops the window (coordinator ruling, insert review 2026-12-22, item 6).
3. **The quote:** re-use of `pq-fd4bb9071ee3c815` (ceiling 5,050,420 µ$) and `comparative-quote/1` `744f17fa…` with the recorded reason, or a fresh quote; a quote that differs from the records the pre-registration pins is a pre-registration change and is not presented under this gate.
4. **The pre-registration unchanged** (`58302b90…`, committed in `db9a6c23`) with the statement that no subject ran in R8.36, so no outcome was observed.
5. **The lane-probe fix and its test** (R8.36a), the probe plan, the stop rules (REQ-LA-223) and the B-arm posture (ADR-0498), otherwise unchanged from GATE-G46.
6. **The project:** a fresh id (the recommended reading) or an undelete of `hh-dx1-5e7a09`, both permitted by REQ-XB-212 because GAP-DX1 is one phase; created or restored, billing-linked and given a scoped budget alert by the coordinator **after the operator's answer to this item** and never before it, as at HUMAN-H26 (coordinator ruling, insert review 2026-12-22, item 3), read back read-only, recorded `provided: yes/no` for billing and never with an account id. The new stamped sibling declaration plan (`gap-dx1-g49.json`).
7. **Credentials re-read at presentation** (`provided: yes/no`) and the current Ollama balance; auto-reload disclosed.
8. **DS-2 scope:** whether GATE-G46's DS-2 confirmation covers the second window's harvest, confirmed or narrowed by the operator; no new act is drafted unless the operator asks.
9. **Public texts and timeline:** the GATE-G46 section 10 list, with the posts deferred; corrected texts come before any post. HUMAN-H25 and R8.33 still come after the GAP-DX1 block, and posting after 2026-12-25T21:29:30Z owes the REQ-LE-017 terms re-read (coordinator ruling, insert review 2026-12-22, item 7).
10. **A decline** is recorded verbatim; rows 393c and 393d then take `unused{dx1_rewindow_declined}` in their gate cells, and R8.37 records GAP-DX1 as not run from R8.36's typed `withheld{infra}` record; CAP8.2 routes the GAP-DX1 ids (REQ-LH-037). The coordinator deletes any project created or restored for this gate and records it.

## REQ coverage

- None as primary (Appendix A assigns this marker no id; the Round-8 coverage register is unchanged). Cited: REQ-LA-222, REQ-LA-225, REQ-LH-013, REQ-LH-043, REQ-XH-004, REQ-XB-212.

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). DF-R8.36-2 is scoped to it: R8.36a's offline test is its first exit leg; its second leg (a later window's lane probe reads `pass`) is R8.36b's, and the readout says so for the operator to accept or not.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the coordinator writes the same words, verbatim, in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes: GATE-G46's signature does not pass this gate (signature-reuse leg). A pending or failed gate stops dependent dispatch.

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 8 scope` and RI-01…RI-16. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10); the project act at presentation is the coordinator's, USD 0, and names the project on every call.
