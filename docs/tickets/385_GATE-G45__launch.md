<!--
  Round-8 contract — launch readiness (decompose-spec mode=extend, 2026-11-30).
  Spec: docs/launch-spec.md (canonical v1.0, ratified by the operator under Q-L74; sha256 326d89f3c24b…).
  Hand-off: docs/launch-decomposition-prompt.md (frozen). Partition + coverage:
  docs/build/planning/2026-11-30_round8-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES the spec; it does not copy a design. Executed contracts are frozen:
  amend by appending a dated note.
-->

# GATE-G45 — LAUNCH (sixteen pre-registered criteria)

- **Sequence:** 385 of 401 · **Phase:** Round 8 · **Kind:** gate
- **Alias:** LAUNCH (GATE-LAUNCH)
- **base_branch:** current checkout
- **Depends on:** HUMAN-H24
- **Blocks:** HUMAN-H25 (the posting window opens)
- **Gate status:** PENDING — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G45.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation; no pre-signed readout)
- **Spend:** none — this gate authorizes no spend (spec §7.5)

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim from the spec)

Spec [§7.3.1](../launch-spec.md#s7-3) gate row (verbatim):

> | **GATE-G45** (LAUNCH) | Authorize posting at the launch commit | the E2 F14 criterion verbatim, which the marker quotes in full: "GATE-LAUNCH passes when, at a single launch commit on `main`: (L-1) GATE-LP1 is PASSED, its records are merged, and an `hh-site-deploy-verify/1` record for the last site-changing commit reads `verified`; (L-2) the v0.2.0 release record exists, …; (L-16) the dataset card is uploaded with a licence key, or declined with its consequence recorded. Items L-1 to L-9, L-11, L-12 (for a row that blocks a stated claim) and L-15 are blocking. Items L-10, L-13, L-14 and L-16, the crates sub-item of L-2 and a non-critical shortfall in L-5 may be waived only by the operator's verbatim words …" — with GATE-LP1 read as GATE-G43 and GATE-LP2 as GATE-G47 (C-11); Q-L62 "critical cold-reader failures cannot be waived"; the cold-reader thresholds of REQ-LE-125 ("3 of 3 valid sessions; each 5/5 critical answers graded correct (partial = fail); ≥ 4/6 others correct; 0 must-not violations"); the human reader (Q-L49) recorded `human-completed` under L-5, never as the agent pass; the do-not-claim list verbatim; residual risks; the freeze terms of Q-L63 and REQ-LE-140 | signature with verbatim words; any waiver in verbatim words per item | HUMAN-H25 (posting window opens) |

Spec [§6.4.1](../launch-spec.md#s6-4-1) (verbatim; note 56 F14, read through §0.6):


> **Frozen sub-section.** The criterion and item table below are note 56 F14 verbatim (lines 212–231). Read through §0.6: GATE-LAUNCH = **GATE-G45**, GATE-LP1 = GATE-G43, GATE-LP2 = GATE-G47, R8-REL-RECORD = R8.27, HUMAN-L(gh) and HUMAN-L(ds) = the act rows of the GATE-G44 and GATE-G42 readouts (C-11; REQ-LH-016). Q-L62 confirms the blocking/waivable split as written, verbatim: "As proposed in note 56 F14; critical cold-reader failures cannot be waived". The human reader (Q-L49) is recorded `human-completed` under L-5 and never counted as the agent pass; it is required evidence but informational — its answers never decide L-5, and its absence blocks unless waived in verbatim words (REQ-LE-127; RV-15, per Q-L70). **Resolutions (O2).** L-11's operator-text audit is evidenced by the day-0 texts the operator writes and traces in HUMAN-H24 before the gate; later or changed texts are re-traced in HUMAN-H25 (RV-01, per Q-L73). GH-6 (secret scanning and push protection, Q-L18 "Enable before launch") is evidenced under blocking L-8 (REQ-LE-132) and is excluded from L-13's per-act decline (RV-10, per Q-L72). Posting begins only after the readout's `Status: PASSED`.

> "GATE-LAUNCH passes when, at a single launch commit on `main`: (L-1) GATE-LP1 is PASSED, its records are merged, and an `hh-site-deploy-verify/1` record for the last site-changing commit reads `verified`; (L-2) the v0.2.0 release record exists, the tag's peeled commit is a merged-main SHA with green required checks, the release is published, `SHA256SUMS` verifies on fresh download, and the archive smoke passes on macOS and Linux; (L-3) the reader documentation tickets are merged and `check-reader-docs.sh` passes in both modes; (L-4) an `hh-claims-trace/1` record at the launch commit reads `pass` over README, the reader set, the write-up, the kit and the public build, with zero untraced numerals; (L-5) the cold-reader record reads pass: 3 of 3 valid sessions, each 5/5 critical correct, at least 4/6 others correct, 0 must-not violations; (L-6) the clean-clone timing record shows every documented path completing on macOS and Linux with three samples per cell, and the published ranges bracket the recorded medians; (L-7) the checker battery record shows every command passing, with any skip carrying a recorded reason; (L-8) the security items pass: the dated `hf_` correction landed, the mirror full-history gitleaks scan at the launch commit exits 0, new records scan clean, the Claude Code disclosure renders, no vendor logo appears, the TB 2.1 attribution is generated; (L-9) CI on the launch commit is green on every required job; (L-10) the human review checklist (C3 §D7.3) is completed; (L-11) the kit files are frozen by sha256 in the readout and every operator-authored post text has passed the claims trace; (L-12) the open deferral rows are listed with dispositions and none is marked as blocking a launch claim; (L-13) the GitHub settings acts are done or declined per act; (L-14) the courtesy note is sent or declined; (L-15) the GAP-DX1 state is rendered truthfully — `pending{operator_spend_gate}`, or GATE-LP2 PASSED with a verified deploy; (L-16) the dataset card is uploaded with a licence key, or declined with its consequence recorded. Items L-1 to L-9, L-11, L-12 (for a row that blocks a stated claim) and L-15 are blocking. Items L-10, L-13, L-14 and L-16, the crates sub-item of L-2 and a non-critical shortfall in L-5 may be waived only by the operator's verbatim words, which are recorded; a waived item stays listed with its state and is never reported as passed. The readout also carries the do-not-claim list verbatim, the residual risks, and the launch freeze terms."

> | item | evidence the readout cites | class |
> |---|---|---|
> | L-1 publication + deploy | `GATE-LP1.md` (PASSED), five records, `docs/build/reports/site/<D>-deploy-verify-<sha8>.json` | blocking |
> | L-2 release | R8-REL-RECORD, fresh `gh release view`/download transcript, archive smoke transcript | blocking (crates sub-item waivable; README/status must then say so) |
> | L-3 reader docs | merged ticket list; `check-reader-docs.sh` + `--head` transcript | blocking |
> | L-4 claims trace | `hh-claims-trace/1` record | blocking |
> | L-5 cold reader | cold-reader record | blocking for critical questions and must-not; a non-critical shortfall may be waived |
> | L-6 timing | timing record | blocking (paths complete); numbers are measurements, not thresholds |
> | L-7 battery | battery transcript record | blocking |
> | L-8 security | E1 records, mirror-scan summary, site legs | blocking |
> | L-9 CI | run ids | blocking |
> | L-10 human checklist | signed checklist in the readout | waivable (recommended not) |
> | L-11 kit frozen + operator texts audited | kit sha256 table; trace rows for operator texts | blocking for the audit; the freeze itself is mechanical |
> | L-12 deferrals | `deferrals-open.sh` output and dispositions | blocking if a row blocks a stated claim; otherwise listed |
> | L-13 GitHub settings | HUMAN-L(gh) execution log | waivable per act |
> | L-14 courtesy note | operator's note of the send (date, channel; no content beyond the kit file) | waivable |
> | L-15 GAP-DX1 state | site absent block or GATE-LP2 + VD-2 | blocking (truthful state, not the run) |
> | L-16 dataset card | HUMAN-L(ds) log, dataset API read | waivable with B4's consequence |


Requirement rows this gate's readout discharges (verbatim from the spec body):

> | REQ-LC-250 | The §D7.3 human checklist SHALL be completed and signed in the GATE-G45 (LAUNCH) readout. *Basis:* §D7.3 · *OL:* OL-01, OL-02, OL-22 · *Source:* note 52 l.1201 | `AC-4.3-50` · agt · D — Readout signature | GATE-G45 |

> | REQ-LE-134 | GATE-G45 (LAUNCH) SHALL be a template-conformant readout whose criterion is F14's text verbatim (§6.4.1), with GATE-LP1/GATE-LP2 read as GATE-G43/GATE-G47, per-item evidence (path, sha256, read time), the agent-drafted summary hashed, the do-not-claim list verbatim, open deferral rows, residual risks and the freeze terms; the operator signs; an agent never signs. (per C-11) *Basis:* F14; readout template · *OL:* OL-22, OL-24 · *Source:* note 56 l.460 | `AC-6.4-10` · det+agt · E — Readout review; supplement guard | GATE-G45 |

> | REQ-LE-135 | Items L-1…L-9, L-11, L-12 (blocking rows) and L-15 SHALL NOT be waivable; L-10, L-13, L-14, L-16, the crates sub-item of L-2 and a non-critical L-5 shortfall MAY be waived only by recorded verbatim operator words; critical cold-reader failures cannot be waived; a waived item SHALL stay listed with its state and SHALL NOT be reported as passed. (per Q-L62) *Basis:* F14 · *OL:* OL-22, OL-24 · *Source:* note 56 l.461 | `AC-6.4-11` · det+agt · E — Readout structure check | GATE-G45 |

> | REQ-LE-139 | GAP-DX1 SHALL NOT gate the launch. In the registered chain GATE-G47 (LP2) follows the launch freeze, so at R8.32 (E2-T4) the site SHALL show `pending{operator_spend_gate}`, and the diagnostic SHALL run only after the freeze (Q-L63's seven days; REQ-LE-140's no-experiment-window term). (per Q-L11; Q-L63; RV-25) *Basis:* F15; A3 REQ-LA-230 · *OL:* OL-11, OL-22 · *Source:* note 56 l.465 | `AC-6.5-3` · det · E — L-15 evidence | GATE-G45 |

> | REQ-LH-016 | GATE-G45 SHALL carry E2 F14's criterion verbatim with GATE-LP1/LP2 read as GATE-G43/G47; posting SHALL begin only after its `Status: PASSED`. (Refines REQ-LE-134.) *Basis:* E2 F14; C-11 · *OL:* OL-22 · *Source:* note 57 l.592 | `AC-7.10-16` · agt · D — Readout review | GATE-G45 |

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered.

1. Note 56 F14's criterion verbatim (spec §6.4.1, quoted above) with GATE-LP1 read as GATE-G43 and GATE-LP2 as GATE-G47 (C-11, REQ-LH-016): L-1…L-16 at a single launch commit on `main`.
2. Blocking: L-1 to L-9, L-11, L-12 (for a row that blocks a stated claim) and L-15. Waivable only by the operator's verbatim words per item: L-10, L-13, L-14, L-16, the crates sub-item of L-2 and a non-critical shortfall in L-5; a waived item stays listed with its state and is never reported as passed.
   - **Decomposition note (not spec text; split review SR-13):** GH-6 (secret scanning + push protection) is evidenced under blocking L-8 and excluded from L-13's per-act decline, so it is not waivable under L-13 (Q-L72, REQ-LE-132).
3. Q-L62 verbatim: "As proposed in note 56 F14; critical cold-reader failures cannot be waived".
4. Cold-reader thresholds (REQ-LE-125): "3 of 3 valid sessions; each 5/5 critical answers graded correct (partial = fail); ≥ 4/6 others correct; 0 must-not violations"; the human reader (Q-L49) recorded `human-completed` under L-5, informational, never the agent pass (REQ-LE-127; RV-15, per Q-L70).
5. The readout also carries the do-not-claim list verbatim (spec Appendix B.2), the residual risks and the freeze terms of Q-L63 and REQ-LE-140. Posting begins only after `Status: PASSED` (REQ-LH-016).

## REQ coverage

<a id="ac-gate-g45-req-lc-250"></a>
<a id="ac-gate-g45-req-le-134"></a>
<a id="ac-gate-g45-req-le-135"></a>
<a id="ac-gate-g45-req-le-139"></a>
<a id="ac-gate-g45-req-lh-016"></a>

- **Primary (discharged by this marker's readout and its recorded words):** REQ-LC-250 (`AC-4.3-50` · agt · D), REQ-LE-134 (`AC-6.4-10` · det+agt · E), REQ-LE-135 (`AC-6.4-11` · det+agt · E), REQ-LE-139 (`AC-6.5-3` · det · E), REQ-LH-016 (`AC-7.10-16` · agt · D)

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). This decomposition is not that disposition.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (C-11, RI-14).

**Decomposition note (not spec text; split review SR-17):** before presentation the coordinator appends HUMAN-H24's evidence pointers (L-5 human sub-item, L-11, L-14) to this readout in R8.32's labelled agent-drafted block (BM-GATE-08) and commits the operator-supplied trace records.

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 8 scope` and RI-01…RI-16. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10).

> Amended 2026-12-15 (run-time insert; GATE DECISIONS 2026-12-15T18:26:06Z and 18:37:49Z). The criterion and thresholds above are unchanged.
>
> - **Launch commit.** The kit correction (row 383a) changes `docs/launch/`, so the launch commit moves from `3d6472a6` to the commit HUMAN-H33 (row 383b) records (REQ-LE-136). R8.32g (row 383c) re-measures the reopened items there and appends a dated section to this gate's readout. The evidence already in the readout stays as `3d6472a6`'s.
> - **Presentation.** The gate is presented after R8.32g and HUMAN-H24. Its record names the agent as the drafter of the day-0 texts and the operator as their approver.
