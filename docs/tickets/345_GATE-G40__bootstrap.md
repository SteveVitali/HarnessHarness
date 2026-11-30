<!--
  Round-8 contract — launch readiness (decompose-spec mode=extend, 2026-11-30).
  Spec: docs/launch-spec.md (canonical v1.0, ratified by the operator under Q-L74; sha256 326d89f3c24b…).
  Hand-off: docs/launch-decomposition-prompt.md (frozen). Partition + coverage:
  docs/build/planning/2026-11-30_round8-{decomposition,coverage}.md (+ coverage .json).
  This contract CITES the spec; it does not copy a design. Executed contracts are frozen:
  amend by appending a dated note.
-->

# GATE-G40 — Round-8 registration review: partition, coverage register, split review, ADR/amendment register, LIC-1, dispatch posture; authorizes R8.1 only

- **Sequence:** 345 of 401 · **Phase:** Round 8 · **Kind:** gate
- **Alias:** Round-8 registration (bootstrap)
- **base_branch:** current checkout
- **Depends on:** R7.10
- **Blocks:** R8.1 only
- **Gate status:** PENDING — never pre-answered; a pending gate is a RETURN PASS row, never `blockedOn`
- **Readout:** `docs/build/readouts/GATE-G40.md` (create from `docs/build/readouts/_TEMPLATE.md` at presentation; no pre-signed readout)
- **Spend:** none — this gate authorizes no spend (spec §7.5)

> **Milestone gate — NOT an `implement-spec` input.** The chain STOPS here until the operator
> dispositions the readout. Never guessed past. An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim from the spec)

Spec [§7.3.1](../launch-spec.md#s7-3) gate row (verbatim):

> | **GATE-G40** (Round-8 registration; bootstrap) | Review the decomposed Round 8 before any dispatch (GATE-G20 precedent) | the partition and chain order (Part 3); the Round-8 REQ-L coverage register (522 ids: 474 note candidates + 48 program; primary owners, aliases, verify legs; RV-19); the Phase-4 fresh-context split-review record with dispositions; the ADR register and the enumerated frozen-spec amendment lines (Part 5) with the approver of record (NQ-1); LIC-1 = Q-L15 verbatim ("Restore canonical", 2026-11-29T22:02Z) (C-17), with note 54 F16's apache.org digest `cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30` (RV-25); the dispatch posture for R8.1 (guard `--no-checker` route + stock validator 0 violations; the five baseline diagnostics of F1 listed); the budget statement (Part 6); the freeze terms (Q-L63) | verbatim approval or redirect; credentials: none | R8.1 only |

Requirement rows this gate's readout discharges (verbatim from the spec body):

> | REQ-LC-120 | Order: O3 → GATE-G40 → R8.1 (guard 1.2.0: PASS, `DISPATCH`) → R8.6 (DOC8.a) → R8.7 (DOC8.b) → the C3 reader-docs tickets (R8.19, R8.20, R8.24, R8.28) → R8.30 (DOC8.c) → final verification (R8.31, R8.32). Each doc-surface checker runs in `--head` mode after its commit. (per C-12; C-16) *Basis:* F14, F9 · *OL:* OL-07, OL-15, OL-22 · *Source:* note 51 l.436 | `AC-4.2-20` · det · E — Manifest order; run records show both modes with timestamps | GATE-G40 |

> | REQ-LC-253 | Reader-docs tickets SHALL follow the §D9 order and dependencies as registered: after R8.7 (DOC8.b); the README and FAQ (R8.24) after the batch-1 records have landed on the stack (R8.23) and A3's records exist; the release subsection after v0.2.0 (R8.27); the closing refresh (R8.31) last. "Landed on the stack" suffices for authoring; only public-URL work waits for a merge checkpoint. (per C-30; C-12) *Basis:* §D9; C2 REQ-LC-120 · *OL:* OL-07, OL-15 · *Source:* note 52 l.1204 | `AC-4.3-53` · det · E — Manifest order | GATE-G40 |

> | REQ-LD-156 | The licence text change is gated by LIC-1 before any commit touches `LICENSE-APACHE`; LIC-1 is Q-L15's verbatim decision ("Restore canonical", 2026-11-29T22:02Z) re-recorded with its receipt date in GATE-G40's readout, and no separate HUMAN row is created. (per C-17; Q-L15) *Basis:* F16 · *OL:* OL-19, OL-20 · *Source:* note 54 l.484 | `AC-5.2-42` · agt · D — readout entry precedes the commit | GATE-G40 |

> | REQ-LD-170 | The D-stream decomposes into R8.4 (R8-CLI), R8.5 (R8-COMPAT + R8-REL-PREP), R8.25 (R8-CHANGELOG + R8-GH-PREP), R8.26 (R8-BUMP) and R8.27 (R8-REL-RECORD + GH execution), with the licence gated by GATE-G40's LIC-1 record and the release and GitHub acts by GATE-G44, ordered per note 54 F21: the release after Round-8 site and docs work, before GATE-G45 (LAUNCH). (per C-12; C-17) *Basis:* F21 · *OL:* OL-07, OL-18, OL-19 · *Source:* note 54 l.487 | `AC-5.2-45` · agt · D — H1 DAG review | GATE-G40 |

> | REQ-LE-138 | Round 8 SHALL follow §7.2.2 from R8.12 (E2-T1) to GATE-G45 (LAUNCH). The departures from note 56 l.464 — VD-1 after merge checkpoint 1 (C-30), DOCS-6 after the release, DOC8.c after the kit (Q-L45) — are discharged under REQ-LH-027 (note 57 §3.3 items 4, 6, 7). (per C-12; RV-17) *Basis:* F15 · *OL:* OL-07 · *Source:* note 56 l.464 | `AC-6.5-2` · det · E — Manifest order; guard | GATE-G40 |

> | REQ-LE-148 | The E2 work SHALL be ticketed as R8.12 (E2-T1), R8.29 (E2-T2 + E2-T3), R8.32 (E2-T4) and R8.33 (E2-T5) plus GATE-G45 (LAUNCH), with F22's dependencies as registered in §7.2; R8.12 can start in stage 0 with fixtures and R8.32 is the last product ticket before the gate. (per C-12) *Basis:* F22 · *OL:* OL-07 · *Source:* note 56 l.474 | `AC-6.5-12` · det · E — Manifest rows | GATE-G40 |

> | REQ-LH-001 | Round 8 SHALL be appended after manifest row 344 under `### Round 8 — <date> · launch readiness (decompose-spec mode=extend; tail=minimal)`, with ticket ids `R8.<n>`, tail ids `CAP8.<n>`/`DOC8.1`, markers `GATE-G40`… and `HUMAN-H22`… *Basis:* F2 · *OL:* OL-07 · *Source:* note 57 l.577 | `AC-7.10-1` · det · E — Stock validator 0 violations; guard chain-id legs green | GATE-G40 |

> | REQ-LH-002 | The first Round-8 row SHALL be GATE-G40, which authorizes R8.1 only; R8.1 SHALL dispatch with the guard's route in `--no-checker` mode plus the stock validator at 0 violations, the baseline diagnostics listed in the readout; from R8.2 on every dispatch boundary SHALL show `PASS` with `DISPATCH — <id>` before and after. (Adopts REQ-LC-028.) *Basis:* F1 · *OL:* OL-07 · *Source:* note 57 l.578 · *Aliases:* REQ-LC-028 (merged-with) | `AC-7.10-2` · det+agt · E — Readout and run records carry the guard output verbatim | GATE-G40 |

> | REQ-LH-007 | Merges to `main` SHALL be operator acts at HUMAN-H22 (after R8.26), HUMAN-H23 (after R8.31) and HUMAN-H28 (after R8.38), or at the operator's discretion; no ticket SHALL depend on a public URL or a merged-main SHA except through one of them. (per NQ-2) *Basis:* F6 · *OL:* OL-18, OL-22 · *Source:* note 57 l.583 | `AC-7.10-7` · det+agt · E — Contracts' `Depends on` lines; readouts record merged SHAs | GATE-G40 |

> | REQ-LH-010 | Record-defect corrections (R8.2) SHALL land before any site or docs ticket that states an affected value. *Basis:* A1 F18; B4 F16; E1 F2 · *OL:* OL-24 · *Source:* note 57 l.586 | `AC-7.10-10` · det · E — Manifest order; R8.2 precedes R8.8 | GATE-G40 |

> | REQ-LH-011 | Every rendering change and GATE-G41 SHALL precede the LP1 drafts; DS-1 and DS-0b SHALL precede them. *Basis:* B4 F15 · *OL:* OL-05 · *Source:* note 57 l.587 | `AC-7.10-11` · det · E — Manifest order; drafts pin R1 | GATE-G40 |

> | REQ-LH-024 | A dated note against a frozen spec requirement SHALL be recorded as its ADR plus one `## Spec amendments applied` line per requirement and the launch spec's amendment register, never inside the frozen file's bytes; its approver SHALL be named per NQ-1. *Basis:* F3 · *OL:* OL-24 · *Source:* note 57 l.600 · *Aliases:* REQ-LB-127 (adopted) | `AC-7.10-24` · det · E — Guard frozen-source legs green; manifest lines present | GATE-G40 |

> | REQ-LH-027 | Ordering requirements (REQ-LC-120, REQ-LC-253, REQ-LD-170, REQ-LE-138, REQ-LE-148, this note's) SHALL be discharged by the registered manifest order, reviewed at GATE-G40 and enforced by the guard's dependency legs. *Basis:* Part 8.2 · *OL:* OL-07 · *Source:* note 57 l.603 | `AC-7.10-27` · det+agt · E — GATE-G40 readout; guard dependency legs | GATE-G40 |

> | REQ-LH-032 | Each Round-8 ticket SHALL declare a size budget (S ≤ 600, M ≤ 1,500, L ≤ 3,000 changed source/test lines excluding generated files, goldens, fixtures and records); a measured overflow SHALL stop at its next boundary for a scoped split. *Basis:* F5; Q-L7 · *OL:* OL-07 · *Source:* note 57 l.608 | `AC-7.10-32` · det · E — Contract header; run records | GATE-G40 |

> | REQ-LH-036 | The Round-8 tail SHALL be minimal and contiguous at the end: CAP8.1, CAP8.2 (closure, live reads incl. VD-2, routing register), GATE-G48 (`…__accept.md`), DOC8.1. *Basis:* §10.2 · *OL:* OL-07 · *Source:* note 57 l.612 | `AC-7.10-36` · det · E — Guard tail-roles leg | GATE-G40 |

> | REQ-LH-046 | The LEDGER registration SHALL set `round: 8`, `nextTicket: GATE-G40`, a resolvable `chainTip`/`buildBranchBase`, and `dispatchTarget`/`harness` for the Q-L7 target, through shell writes with diff verification. *Basis:* F1; Q-L7 · *OL:* OL-07 · *Source:* note 57 l.622 | `AC-7.10-46` · det · E — Stock validator; guard state legs | GATE-G40 |

## Pre-registered thresholds

Fixed before presentation; each item is decided separately; none is pre-answered.

1. **Artifact identity (recomputed at presentation, never pre-filled).** The readout records: `docs/launch-spec.md` sha256 (`326d89f3c24b6323a3a7bfe273768d9dc4320532aa6b5efc87e653b89bf10565` at hand-off) recomputed; `docs/launch-decomposition-prompt.md` sha256; the sha256 of `docs/build/planning/2026-11-30_round8-{decomposition.md,coverage.md,coverage.json}`; `main` `844f199d` as an ancestor of the chain base; the manifest `### Round 8` banner (declaring `tail=minimal`) and rows 345–401; LEDGER `round: 8`, `nextTicket: GATE-G40`, `chainTip`/`buildBranchBase` resolving; `bash scripts/deferrals-open.sh` output verbatim.
   - **Decomposition note (not spec text; split review SR-23; operator ruling OQ-1, 2026-11-30T04:45:12Z):** the gate is presented only after the Round-8 registration PR has merged. The readout also records that `chainTip`/`buildBranchBase` resolve to a commit containing manifest rows 345–401 and the Phase-4 dispositions, and that orchestrate-build SETUP creates the new dedicated local worktree from that `main` (LEDGER `buildWorktree` is a placeholder until SETUP sets it).
2. **Partition and chain order** (spec §7.1, §7.2): 57 rows = 38 R8 tickets (R8.36 a skeleton) + CAP8.1, CAP8.2 + DOC8.1, nine gates GATE-G40…G48, seven HUMAN rows HUMAN-H22…H28 — accept or redirect.
   - **Decomposition note (not spec text; split review SR-09):** REQ-LH-011's "drafts pin R1" acceptance is read through Q-L68 — under a GATE-G42 removal ruling the LP1 drafts pin the post-DS-3 revision (R8.22 deliverable 3); the readout notes this reading.
3. **The Round-8 REQ-L coverage register** (522 ids: 474 note candidates + 48 program; 446 adopted / 76 merged-with; every id to exactly one primary owner row; 46 ids with `verify_at` legs; RV-19) — accept or redirect, including the 15 merged-with aliases Appendix A owns at a row other than their target's owner (decomposition record).
4. **The Phase-4 fresh-context split-review record** with dispositions (Q-L6), in `docs/build/planning/2026-11-30_round8-decomposition.md` — present and every finding dispositioned. The review file is `docs/build/planning/2026-11-30_round8-split-review.md` (SR-01…SR-23); the dispositions are recorded in the decomposition record's Phase-4 review record and in the manifest's `### Round 8 decomposition decisions`.
5. **The ADR register and the enumerated frozen-spec amendment lines** (spec §7.4, Appendix F): AR-01…AR-08 plus the conditional AR-09; eleven requirement amendment lines F-01…F-11, the conditional F-12 (approved at GATE-G42 with its ruling), twenty relocation pointer lines F-13…F-32; approver of record per NQ-1.
6. **LIC-1** = Q-L15 verbatim ("Restore canonical", 2026-11-29T22:02Z) (C-17), with note 54 F16's apache.org digest `cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30` (RV-25) — re-recorded verbatim in the readout for R8.5 to cite (REQ-LH-041).
7. **Dispatch posture for R8.1** (spec §7.2.3 item 1, §7.8): guard route computed with `bash docs/build/tools/check-supplement-guard.sh --no-checker` reading `DISPATCH — R8.1` after this gate's decision row lands, plus the stock validator at 0 violations run separately; the baseline red diagnostics of F1 listed verbatim as observed at presentation. **Expiry:** R8.1 landing; from R8.2 on `PASS` with the stock checker is required. **Void if:** a reviewed artifact's bytes change, the base moves without re-review, or the validator reports a violation.
   - **Decomposition note (not spec text; split review SR-01 and §2 item 10):** the baseline list also carries the legacy stock-validator `nextTicket` warning (rows 1–106; GATE-G1) and both fixture batteries' failing sets verbatim (R8.1 deliverable 6: dispatch driver 5 of 22 — `failed-gate`, `happy`, `pending-gate`, `skeleton`, `stale-signature`; supplement guard 18 of 64, including the `x-paid-body` patch abort).
8. **The budget statement** (spec §7.5: $0 for every row except GAP-DX1 under GATE-G46, ≤ $25) and **the freeze terms** (Q-L63, REQ-LE-140) — quoted, never re-decided.
9. **Operator rulings at decomposition** (OQ-1…OQ-4, received 2026-11-30T04:45:12Z; recorded verbatim in the manifest's `### Round 8 decomposition decisions`; not gate decisions, never GATE DECISIONS rows): OQ-1 "New dedicated worktree (Recommended)" — SETUP creates a new dedicated local worktree from `main` after the registration PR merges, and this gate is presented only after that merge; OQ-2 "Headless, guard authoritative (Recommended)" — AR-01 records the headless route with the guard as the authority, and the driver stays the subagent proof; OQ-3 "385a… inserts with own gate (Recommended)"; OQ-4 "Correction-only re-mint (Recommended)". The readout restates them verbatim for the record; this gate does not re-decide them.
10. **Not authorized by this gate:** any row other than R8.1, product semantics, spend of any kind, provisioning, publication, external writes or merges. It answers no later gate.

## REQ coverage

<a id="ac-gate-g40-req-lc-120"></a>
<a id="ac-gate-g40-req-lc-253"></a>
<a id="ac-gate-g40-req-ld-156"></a>
<a id="ac-gate-g40-req-ld-170"></a>
<a id="ac-gate-g40-req-le-138"></a>
<a id="ac-gate-g40-req-le-148"></a>
<a id="ac-gate-g40-req-lh-001"></a>
<a id="ac-gate-g40-req-lh-002"></a>
<a id="ac-gate-g40-req-lh-007"></a>
<a id="ac-gate-g40-req-lh-010"></a>
<a id="ac-gate-g40-req-lh-011"></a>
<a id="ac-gate-g40-req-lh-024"></a>
<a id="ac-gate-g40-req-lh-027"></a>
<a id="ac-gate-g40-req-lh-032"></a>
<a id="ac-gate-g40-req-lh-036"></a>
<a id="ac-gate-g40-req-lh-046"></a>

- **Primary (discharged by this marker's readout and its recorded words):** REQ-LC-120 (`AC-4.2-20` · det · E), REQ-LC-253 (`AC-4.3-53` · det · E), REQ-LD-156 (`AC-5.2-42` · agt · D), REQ-LD-170 (`AC-5.2-45` · agt · D), REQ-LE-138 (`AC-6.5-2` · det · E), REQ-LE-148 (`AC-6.5-12` · det · E), REQ-LH-001 (`AC-7.10-1` · det · E), REQ-LH-002 (`AC-7.10-2` · det+agt · E), REQ-LH-007 (`AC-7.10-7` · det+agt · E), REQ-LH-010 (`AC-7.10-10` · det · E), REQ-LH-011 (`AC-7.10-11` · det · E), REQ-LH-024 (`AC-7.10-24` · det · E), REQ-LH-027 (`AC-7.10-27` · det+agt · E), REQ-LH-032 (`AC-7.10-32` · det · E), REQ-LH-036 (`AC-7.10-36` · det · E), REQ-LH-046 (`AC-7.10-46` · det · E)

## DEFERRALS rule

This gate does not pass while any `OPEN` row in `DEFERRALS.md` scoped to the work it gates remains, unless the operator dispositions it with owner, trigger and withheld claims (DEFERRALS rule 4). This decomposition is not that disposition.

## Disposition

Recorded only from the operator's own words, never ticked or signed by an agent: the readout (READOUT shape) appends a Signature block with the decision verbatim and its `verbatim_sha256`, and flips its single `Status:` line to PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE (+ what would pass it); the same words, verbatim, go in `docs/build/LEDGER.md` GATE DECISIONS (`kind: decision`). Old acceptance never substitutes; a pending or failed gate stops dependent dispatch. Gate ids are matched as tokens; the alias above never appears as an id (C-11, RI-14).

## Operating clauses

- Cited from `docs/tickets/00_MANIFEST.md § Operating rules` → `### Round 8 scope` and RI-01…RI-16. No code branch is created by a gate; credentials are recorded `provided: yes/no` only (RI-10).
