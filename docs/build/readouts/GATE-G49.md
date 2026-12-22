<!--
  Readout for docs/tickets/393b_GATE-G49__dx1-second-window-spend.md (manifest 393b, Round 8; alias GAP-DX1
  second-window spend). Drafted by R8.36a (manifest 393a, deliverable 4) from docs/build/readouts/_TEMPLATE.md.
  APPEND-ONLY: the `Status:` line is the only line that ever changes; signing APPENDS the Signature block and
  never edits or deletes anything above it. An agent never signs, ticks or pre-answers this readout.
-->
# GATE-G49 readout — authorize, or decline, a second GAP-DX1 window inside GATE-G46's remaining envelope
Status: PASSED   <!-- the ONLY line that may change: → SIGNED | PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE -->

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is
> approval.

## Criterion (verbatim)

From contract 393b (`docs/tickets/393b_GATE-G49__dx1-second-window-spend.md`, section "Criterion (verbatim from the spec)"): the spec has no row for a second GAP-DX1 window. This gate applies GATE-G46's row to what remains of its envelope, under the operator's ruling of 2026-12-22T01:39:06Z and the spec's own provisions for a new operator authorization: REQ-LA-222's completion clause and §7.5's reserve row (a scoped gate).

Launch spec §7.3.1 gate row (`docs/program/launch/launch-spec.md`, verbatim):

> | **GATE-G46** (GAP-DX1 spend, Q-L10) | Authorize the diagnostic window and its archive upload | REQ-XH-004 fields (model authorization, compute authorization separately, quote id, hard-cap formula); A3 F15 verbatim: "Operator authorizes, verbatim: model ≤ $14.00 (proxy root cap), compute ≤ $6.00 (quote ceiling, 12 h dead-man), reserve $5.00 not pre-authorized"; the committed `hh-gap-dx-prereg/1` hash (minted by R8.35 before any subject) and the quote record (planning cap ≈ $13.07 model + ≈ $5.42 compute; expected ≈ $9.4); the egress-epoch ADR (accepted); the probe plan; the stop rules (REQ-LA-223); the B-arm posture (Q-L10 "open-minus-answer-keys egress arm by ADR"); act DS-2 (C-19; role allow-list from GATE-G42); window start ≥ the end of the freeze | verbatim authorization or decline; credentials re-confirmed from HUMAN-H26 | the scoped insert that fleshes R8.36 |

Launch spec §2.4 (verbatim):

> | REQ-LA-222 | Missingness SHALL follow §6.8 as written, including non-zero agent exits and OOM as `infrastructure_failure` with ≤ 2 new attempts per slot; any unresolved E slot SHALL refuse Δ_E with all-planned bounds; no completion window SHALL run without a new operator authorization. *Basis:* F4, F12 · *OL:* OL-11, OL-24 · *Source:* note 45 l.334 | `AC-2.4-7` · det · E — build leg: Mapping-table test includes exit 134; **verify leg R8.36** · det · R — the window record's slot dispositions follow the mapping table | R8.34 |

Launch spec §7.5 (verbatim):

> | GAP-DX1 reserve | **$5.00, not pre-authorized** | infrastructure overrun or completion only | a new operator authorization (a scoped gate), never outcome-driven | HUMAN-H28 |

REQ-XH-004 (experiments spec §10.3): every paid execution ticket is preceded by a GATE row whose readout records verbatim the model authorization, the compute authorization (separately), the quote id and the hard-cap formula; no ticket authorizes spend.

Pre-registered thresholds: items 1 to 10 of contract 393b, each decided separately; none is pre-answered. The departure from §7.5 and `### Round 8 scope` (only GATE-G46 authorizes spend) is recorded in ADR-0502 decision 4.

## Evidence (per item: source, `date -u` of the read, layer reached)

Read by R8.36a on `claude/harnessharness-r8.36a`, offline, USD 0, at 2026-12-22T02:43Z unless stated. Layer: engineered (committed records and offline tests; nothing was provisioned, probed or spent).

- **GATE-G46's signed lines** — `docs/build/readouts/GATE-G46.md`, Signature (verbatim_sha256 `908268c866e8505ca4b42dd4fe934219735b248c3573e675a6c23cb88036c2f5`): model ≤ 14.00 USD, compute ≤ 6.00 USD, reserve 5.00 USD not pre-authorized, total ≤ 25.00 USD.
- **R8.36's consumption** — `docs/build/reports/2026-12-21-gap-dx1-settlement.json` (model metered 0 µ$, status `pending{clock}`; the probe's reservation refused before any upstream dispatch), `docs/build/reports/compute/2026-12-21-dx1-dx1-cost.json` (estimate 815,989 µ$, billed `pending`), `docs/build/reports/live/PHASE_SPEND.jsonl` (one `dx1` compute-estimate row, no model row). The window record `docs/build/reports/2026-12-21-gap-dx1-window.json`: 84 of 84 slots `withheld{infra}`, 0 attempts.
- **The envelope command** — `docs/build/runs/R8.36a.md` § Envelope recompute; its output is quoted in section 2.
- **The quote** — `docs/build/reports/2026-12-16-gap-dx1-compute-quote.json` (`pq-fd4bb9071ee3c815`, ceiling 5,050,420 µ$) and `docs/build/reports/2026-12-16-gap-dx1-quote.json` (`comparative-quote/1` `744f17fa2923688f8667da3f16f0fdaf712a97391cab370ec689c2d04f6ca0ca`), both pinned by the pre-registration; `bash scripts/check-gap-dx1.sh` → 16 pins, the quote and the selection hold.
- **The fix** — R8.36a (`docs/build/runs/R8.36a.md`, ADR-0502): `scripts/gce-backend/tests/test_gap_dx1_lane_probe.py` runs the staged lane file and the driver's probe slice through `hh-model-proxy`; at `c5efa986` it fails ("hh-model-proxy reserved 65873 µ$ for the lane probe against the 50000 µ$ probe slice the driver granted"), and it passes on the fix with the lane probe reading `pass` against a fake upstream on 127.0.0.1 (fixture-verified, not a live probe).
- **Credentials and balance** — not read by R8.36a (offline); pending the coordinator's read-only re-read at presentation (section 8).

<!-- agent-drafted:begin sha256=f622193c3c02a496ab2f13851dac1810011a308e8874a2f7690dad2f787b9e7c -->
## Decision content for the operator

Nothing in this readout authorizes spend. A recorded authorization covers the lines below, verbatim, and nothing else. GATE-G49 authorizes nothing beyond GATE-G46's signed lines less R8.36's recorded consumption; the reserve still needs its own authorization and is never outcome-driven.

### 1 · The REQ-XH-004 fields

Each line is for the operator to authorize verbatim or decline.

| field | value |
|---|---|
| model authorization (proposed words, for verbatim authorization or decline) | "Operator authorizes, verbatim: a second GAP-DX1 window, model ≤ $14.00 (proxy root cap, less R8.36's metered $0.00), compute ≤ $5.18 (quote ceiling $5.05, 12 h dead-man), reserve $5.00 not pre-authorized; GAP-DX1 total ≤ $25.00 across both windows" |
| model line | ≤ 14,000,000 µ$ metered, enforced by the proxy root cap and pool (hard-cap formula below) |
| compute authorization (separately) | ≤ 5,184,011 µ$ (6,000,000 less R8.36's 815,989 µ$ estimate); the backend enforces the priced ceiling 5,050,420 µ$ (`pq-fd4bb9071ee3c815`: 13 instance hours with the 12 h dead-man and 1 h restart, residual disk, 6 GiB egress) |
| quote id | `comparative-quote/1` `744f17fa2923688f8667da3f16f0fdaf712a97391cab370ec689c2d04f6ca0ca`; compute `pq-fd4bb9071ee3c815` (re-used, section 3) |
| hard-cap formula | model: root cap = min(authorized 14.00 USD, available Ollama credit) × (1 − m), m = 0; the proxy's root pool = root cap − Σ prior windows' harvested consumption (R8.36: 0 µ$), REQ-XH-120's carry-over applied by analogy; per-slot slice 0.85 USD; lane-probe slice 0.25 USD (R8.36a); compute: the instance stops at T0 + 12 h (dead-man) and the declared ceiling; GAP-DX1 total ≤ 25.00 USD across both windows unless re-authorized |
| reserve | 5.00 USD, not pre-authorized |

The root cap bounds what HarnessHarness meters. In W4 the provider billed about 1.31× the metered amount, so 14.00 USD metered could bill about 18.40 USD; auto-reload is on (section 8).

### 2 · The remaining envelope

Recomputed from GATE-G46's lines and R8.36's committed records by the command in `docs/build/runs/R8.36a.md` § Envelope recompute (output, 2026-12-22T02:42Z):

| line | GATE-G46 signed | R8.36 used (upper bound) | state | remaining |
|---|---|---|---|---|
| model | 14,000,000 µ$ | 0 µ$ metered, 0 orphaned calls at `bounded.hi` | `pending{clock}` | 14,000,000 µ$ |
| compute | 6,000,000 µ$ | 815,989 µ$ estimate (prices the declared 6 GiB egress) | `pending{provider_console_read}` | 5,184,011 µ$ |
| reserve | 5,000,000 µ$, not pre-authorized | 0 | never drawn | 5,000,000 µ$, not pre-authorized |
| total | 25,000,000 µ$ | 815,989 µ$ (0.82 USD, estimate) | | 24,184,011 µ$ (24.18 USD) |

**How an unsettled figure is treated.** Each enters at its recorded upper bound: model, metered consumption plus orphaned calls at `bounded.hi` (both 0); compute, the cost estimate, which prices the declared 6 GiB egress. A billed or settled figure read before the window replaces it when larger. If that would leave less compute than the quoted ceiling (R8.36 billed above 949,580 µ$), or a provider charge appears for the R8.36 window, the window does not start: it is `blockedOn` the operator. A figure settled after the window goes to HUMAN-H28 (`settled_discrepant` allowed, never recomputed).

**Billing read at presentation.** The coordinator makes a read-only billing read of R8.36's project, `hh-dx1-5e7a09`, when this gate is presented, and records it here by an agent-drafted append. If billing has not posted (it lags), the window relies on the recorded estimate above, which already counts the declared 6 GiB egress, and the append says so. Any posted figure above 949,580 µ$ stops the window. Read: pending (presentation).

### 3 · The quote: re-use

The recommendation is to re-use `pq-fd4bb9071ee3c815` (ceiling 5,050,420 µ$ ≤ the 5,184,011 µ$ remaining) and `comparative-quote/1` `744f17fa…`. The reasons:

- The pre-registration pins both quote records by sha256, so a fresh quote that differs is a pre-registration change. Such a quote stops for the operator and is not presented under this gate.
- `receipt_lib.py quoteid` does not read `project_id`. At insert time a copy of `gap-dx1-g46.json` with a changed project id still gave `pq-fd4bb9071ee3c815`.
- `quoteid` does read `phase`, `window` and `ticket`, so the GATE-G49 sibling keeps `dx1`, `dx1` and `GATE-G46` as `gap-dx1.json` has them. `check-gap-dx1.sh` checks that the sibling prices the byte-identical quote.
- No subject ran, so the planning basis (W4's 50 mini-swe-agent slot costs and its measured overhead) is unchanged.

### 4 · The pre-registration, unchanged

`docs/build/reports/2026-12-16-gap-dx1-prereg.json`, sha256 `58302b90d9ccda1a1ba503c644bc5d0b0f5f5e58ef793d3188a8bf7f2a99dba8`, committed in `db9a6c23`. No subject ran in R8.36: 84 of 84 slots are `withheld{infra}` and there were 0 attempts. No outcome exists or was read, so nothing was observed that could inform the pre-registration. The second window runs the full 84-slot schedule with the same schedule seed (`gap-dx1-schedule-2026-12-16T07:14:39Z`) and slot plan. It is a new window, not a restart or completion of R8.36 (REQ-LA-222).

### 5 · The project

REQ-XB-212 requires a fresh project per phase and fresh VMs, and lets one project serve every window of a phase (S-11; REQ-XH-120's one project for W1 to W4). GAP-DX1 is one phase (`phase: dx1`), so both options below are permitted.

- **(a) A fresh project (recommended; the coordinator's recorded reading).** The id `hh-dx1-3e17de` was minted offline by R8.36a at 2026-12-22T02:41:50Z. After the operator's answer to this item, and never before it, the coordinator creates it in the same folder and links billing, as at HUMAN-H26. The coordinator then sets a budget alert scoped to it (25.00 USD, or the 24.18 USD remaining) and reads it back read-only. Billing is recorded `provided: yes/no`, never with an account id.
- **(b) Undelete `hh-dx1-5e7a09`.** It has been `DELETE_REQUESTED` since 2026-12-21T22:25Z and is inside the provider's restore period. Its residual firewall rule `hh-iap-ssh` is inventoried before provisioning.

Either way, teardown deletes the project at the end (`phase_close: true`), and every call names it, never the gcloud default. The project section is filled by an agent-drafted append after the project act. On a decline, the coordinator deletes any project created or restored for this gate and records it.

### 6 · The stamped sibling declaration and what R8.36b's Stage 0 writes

- **`scripts/gce-backend/declarations/gap-dx1-g49.json`**, written by R8.36b's Stage 0 (not by R8.36a). It is identical to `gap-dx1.json` except: `project_id` (option a only); `model_line` and `authorization.model_line` = `authorized`; `authorization.gate` = `GATE-G49`; `authorization.readout_path` = `docs/build/readouts/GATE-G49.md`; `authorization.verbatim_sha256` = this readout's Signature; and `runner.commit`. `gap-dx1.json` and `gap-dx1-g46.json` stay byte-for-byte. `check-gap-dx1.sh` (R8.36a) checks `validate_decl.py`, the byte-identical quote, these differences and no others, and this readout recorded PASSED with the matching Signature. The leg passes once the sibling exists.
- **The authorization record**, `hh-fp-authorization/1`, with the members R8.36's record has, plus `model_authorization`:
  - `verbatim`: the operator's words for item 1;
  - `authorized_micros`: 14,000,000;
  - `prior_windows`: the R8.36 window, proxy run `gap-dx1-main`, with its consumed micros and orphaned calls folded from R8.36's retained proxy ledger (expected 0 and 0) and `harvested`/`verified` read from that fold.

  `gap-dx1-setup.sh --authorization <record>` builds the proxy authorization from it and refuses a record without `model_authorization`, so GATE-G46's record cannot stage this window. It also refuses an unharvested or unverified prior window, and a root pool ≤ 0.
- **The harvest key `dx1-dx1-gate-g49`** (ADR-0502 decision 3) applies to the fresh reports stage, the committed copy `docs/build/reports/compute/harvest/dx1-dx1-gate-g49/` and the private mirror `~/hh-retained/dx1-dx1-gate-g49/`. R8.36's `docs/build/reports/compute/harvest/dx1-dx1/` and `~/hh-retained/dx1/` are never written. `gce-backend.sh` refuses a harvest into a directory holding another window's harvest, and its teardown re-entry accepts only a harvest bound to this window.
- **The run-root step** is `gap-dx1-setup.sh --run-root <ssh user>`. It creates the run root and its marker, puts the ssh user in `hh`, restarts `podman.socket`, applies `chgrp hh` to the socket, and stops unless the socket reads `660:root:hh` and ping `OK` (the R6.32b repair, scripted).
- **The compute-estimate spend row.** `cost_lib.py spend-append` refuses a second `dx1`/`dx1` compute estimate (`spend.window_counted_twice`). R8.36b runs teardown with a fresh stage spend file and appends its estimate to the committed ledger with the refusal noted in-row, as R7.3 did (`sp-b6b1c73acba0e3f9`).

### 7 · The probe plan and the stop rules

These are unchanged from GATE-G46 sections 4 and 5:

- Arm B's probes run through the mediator, then arm A's.
- Each arm reports its frozen digest, and the lane file carries upstream bound 3.
- The existing lane probe runs next, and any mismatch stops the window typed before the first subject.
- The stop rules are budget, compute ceiling and dead-man, infrastructure (> 20 % after ≥ 10 attempts), integrity (arm B) and calendar, with no outcome-based stopping and no interim look. The two operator-confirmed rules stand as built.
- The B-arm posture and AR-08 (ADR-0498) are unchanged.

**What changed (R8.36a; ADR-0502).** The lane probe's slot slice is now 250,000 µ$: one GAP-DX1 value for the session grant and the `hh-lane-probe/1` record. The driver stops the window `failed{probe_slice_mismatch}` if the two differ. The proxy's reservation stays a worst case (output bound = the 131,072-token model cap; REQ-XC-113, S-14): 65,873 µ$ for the probe body and 95,844 µ$ at the lane's 200,000-byte body bound. The probe sends `max_tokens` 8, so its real cost stays within the `holds.rs` priced bound (≤ 0.05 USD). The regression test is `scripts/gce-backend/tests/test_gap_dx1_lane_probe.py` (runs in CI through `check-gce-backend.sh`).

**DF-R8.36-2.** Its first exit leg, the offline test, landed in R8.36a. Its second leg, a later window's lane probe reading `pass`, is R8.36b's. The row stays OPEN and is scoped to this gate. The operator accepts that routing or not (contract 393b, DEFERRALS rule).

### 8 · Credentials and accounts

`OLLAMA_API_KEY` provided: pending; `gcloud_auth` provided: pending; `HF_WRITE_TOKEN` provided: pending; Ollama balance: pending. These await the coordinator's read-only re-read at presentation and are never filled from memory or from HUMAN-H26's record. Disclosed fact (HUMAN-H26): **auto-reload is on**, so Ollama adds $10 when the balance runs out. The proxy root cap still stops metered spend at 14.00 USD, but the provider does not stop at a zero balance. A budget alert notifies; it does not stop spend.

### 9 · DS-2 scope

There is no new act. GATE-G46's DS-2 template and its act-confirmation (`e1a965d140cd6853f10a6672dd2dbec40e1b052bfb001215b55223063341515d`) already cover the GAP-DX1 harvest. R8.37 runs DS-2, then DS-2b, after HUMAN-H34, over the second window's sealed harvest (roles only from {`transcript`, `atif`, `egress_log`, `native_log`}). That is narrower than the signed template, never broader. For the operator: does GATE-G46's DS-2 confirmation cover the second window's harvest? Confirm it, or narrow it.

### 10 · Public texts the window would make untrue, and the timeline

Once a second window is authorized or run, these stop being true (the GATE-G46 section 10 list, re-confirmed 2026-12-22):

- the approved X thread (it says the run that would test the egress cause has not been made);
- `docs/results/2026-12-16-first-results.md`, lines 284–287 ("That diagnostic has not been run", now at lines 286–287) and 350–352 ("The network diagnostic that the gap analysis names is not run either", now at lines 350–351);
- `docs/launch/answer-notes.md` A1;
- `docs/launch/courtesy-note.md` (lines 58–59);
- the site's `pending{operator_spend_gate}` state.

The operator has deferred the posts (GATE DECISIONS 2026-12-21T17:56:44Z, "defer post and  ontinue"). Corrected texts are brought, traced and approved again before any post. R8.36a changed none of them.

**Timeline.** HUMAN-H25 and R8.33 still come after the GAP-DX1 block (R8.36b, HUMAN-H34, R8.37 and the rows after it). Posting after 2026-12-25T21:29:30Z owes the REQ-LE-017 terms re-read first.

### 11 · What the operator decides (contract 393b items 1 to 10)

1. The REQ-XH-004 fields in section 1: the proposed model authorization words, verbatim, or the operator's own, or a decline.
2. The remaining envelope in section 2, including the treatment of unsettled figures and the billing read at presentation.
3. The quote re-use in section 3.
4. The pre-registration unchanged in section 4.
5. The R8.36a fix and its test, the probe plan, the stop rules and the B-arm posture in section 7, with DF-R8.36-2's second leg routed to R8.36b.
6. The project in section 5: (a) fresh `hh-dx1-3e17de` (recommended) or (b) an undelete of `hh-dx1-5e7a09`. The project act follows this answer.
7. The credentials and balance as re-read at presentation (section 8), with auto-reload disclosed.
8. The DS-2 scope in section 9: confirmed, or narrowed.
9. The public texts and the timeline in section 10.
10. **A decline** is recorded verbatim. Rows 393c (R8.36b) and 393d (HUMAN-H34) then take `unused{dx1_rewindow_declined}` in their gate cells, and R8.37 records GAP-DX1 as not run from R8.36's typed `withheld{infra}` record: no results record is frozen, and the LP2 drafts carry the not-run wording. CAP8.2 routes the GAP-DX1 ids (REQ-LH-037). The coordinator deletes any project created or restored for this gate and records it.

<!-- agent-drafted:end -->

## Signature   <!-- appended at signing; nothing above is edited or deleted -->

Operator decision (verbatim, received 2026-12-22T05:08:45Z via Claude Code orchestrator session, structured-question dialog): "I sign GATE-G49 as PASSED (Recommended)" — verbatim_sha256 `a257d10d33ae95f44ee9373325553dc2bcdd3d58da34d6ccabb4fcee9d662da9`
Item answers (verbatim, received 2026-12-22T05:08:25Z, same channel): items 1 and 2 "Authorize as written (Recommended)" (the section 1 text as presented: "Operator authorizes, verbatim: a second GAP-DX1 window, model ≤ $14.00 (proxy root cap, less R8.36's metered $0.00), compute ≤ $5.18 (quote ceiling $5.05, 12 h dead-man), reserve $5.00 not pre-authorized; GAP-DX1 total ≤ $25.00 across both windows"); items 3 to 5 "Accept (Recommended)" (quote and pre-registration re-used; the R8.36a fix, probe plan and stop rules; DF-R8.36-2's second leg and DF-R8.36a-1 routed to R8.36b); item 6 "Fresh project hh-dx1-3e17de (Recommended)"; items 7 to 9 "Accept all three (Recommended)" (credentials and balance as re-read in section 13; DS-2 covers this window's sealed harvest after HUMAN-H34; posts stay deferred, with the REQ-LE-017 terms re-read owed after 2026-12-25T21:29:30Z).
Main at signing: `7043449d07a3c60142b2347a4505dc998f38a3fb`
GATE DECISIONS row: 2026-12-22T05:08:45Z — GATE-G49 (item row: 2026-12-22T05:08:25Z)
Operator confirmation of agent-drafted text (verbatim, 2026-12-22T05:08:45Z): "I sign GATE-G49 as PASSED (Recommended)" — covers sha256:f622193c3c02, sha256:c7dd9045df36, sha256:d40d64064dca — verbatim_sha256 `a257d10d33ae95f44ee9373325553dc2bcdd3d58da34d6ccabb4fcee9d662da9`
Signed by: the operator. Recorded by Claude Code (Opus 5.5) orchestrator session, which does not sign.

<!-- agent-drafted:begin sha256=c7dd9045df36e16e883efd802ebfac5b10a9230255b530db430d1709b4d3a942 -->
## 12 · Addendum after R8.36a's independent review (2026-12-22T03:14:08Z)

Sections 1 to 11 above stand. A fresh-context review of R8.36a's diff raised three points that bear on this gate; R8.36a's commit `4e0babd2` answers them as follows.

- **The run-root step's delivery (section 6).** `gap-dx1-setup.sh --run-root <ssh user>` runs at Stage 1 step 3, before `verify` and before the source tree is staged. R8.36b therefore copies that one file to the VM first and checks its sha256 against the file at `runner.commit`. The script's header says so.
- **The prior-window fold (sections 1 and 6).** No committed command folds R8.36's retained proxy ledger into a `prior_windows` row yet. `hh-runner`'s `fold_prior_window` and `hh-hosting`'s `harvest_window_spend` are library functions only. Until such a command exists, the setup checks what the authorization record claims (`harvested`, `verified`, consumed micros) but does not fold the ledger itself. DF-R8.36a-1 (owner R8.36b) records the gap: R8.36b's Stage 0 runs such a fold over the retained store (run `gap-dx1-main`) and records its output in the authorization record before provisioning. If the fold cannot verify the ledger, the window does not start. The row is OPEN and scoped to this gate (contract 393b, DEFERRALS rule): the operator accepts that routing, or not.
- **The root pool (section 1).** The setup now refuses a pool below 0, exactly as the proxy's own `pool_micros` does. It no longer applies a stricter second rule.
- **The Signature section (R8.36a close, before presentation).** The template's commented signature placeholder was removed from the empty Signature section. The guard's signature-reuse leg read its placeholder quote as a replayed pre-round signature (verdict FAIL). That text was template boilerplate outside every agent-drafted block; the operator never saw it and no hash covered it. The section now waits empty for the operator's words, as GATE-G46's draft did.
<!-- agent-drafted:end -->

<!-- agent-drafted:begin sha256=d40d64064dca3db2e11cab77f17a9ffac7f8f07b9d642bbff988c2a754cbbc34 -->
## 13 · Presentation reads (coordinator, read-only, 2026-12-22T05:07:44Z)

Section 2's billing read and section 8's re-read, made when this gate was presented. Nothing here changes sections 1 to 12.

- **R8.36's posted bill.** Read from the billing export (BigQuery `billing_export` in `elabs-tools`; export last written 2026-12-22T04:49:53Z) for project `hh-dx1-5e7a09`: Compute Engine 0.001077 USD, Cloud Logging 0.00 USD, credits 0, usage hours 2026-12-21T22:00Z to 23:00Z. Billing lags, so this is a partial posting. It is far below the 949,580 µ$ stop line and no other charge appears, so the window is not stopped by section 2's rule. The recorded estimate (815,989 µ$) stays the upper bound used in the envelope; the remaining envelope stays 24,184,011 µ$.
- **R8.36's project.** `DELETE_REQUESTED`, billing unlinked (`billingEnabled: False`).
- **Credentials.** `OLLAMA_API_KEY` provided: yes; `HF_WRITE_TOKEN` provided: yes; `gcloud_auth` provided: yes (an access token minted).
- **Ollama.** The usage dashboard reads 0.00 USD spent this month and 0 requests since 2026-12-01, so no model spend has drawn the balance the operator reported at HUMAN-H26 (22.88 USD). The dashboard does not show the balance itself; the operator confirms it at this gate. Auto-reload is on (section 8).
<!-- agent-drafted:end -->

<!-- agent-drafted:begin sha256=aeb109f8d2e04b32c7f3ce2c8e97e0c93ab3f3e2e043b4b171ac1d5e7d5204ef -->
## 14 · The project act (coordinator, after the operator's item 6 answer, 2026-12-22T05:13:04Z)

Item 6 was answered "Fresh project hh-dx1-3e17de (Recommended)" at 2026-12-22T05:08:25Z and the gate signed at 05:08:45Z; the act followed both.

- **Project `hh-dx1-3e17de`.** Created in the organization's `shared` folder (the folder holding `elabs-tools`), labels `program=harnessharness`, `purpose=gap-dx1`; `ACTIVE`; billing linked: provided: yes (`billingEnabled: True`; no account id recorded). 0 instances; the compute API is not enabled yet (the recipe enables it at provisioning). USD 0.
- **Budget alert.** The 25 USD alert set at HUMAN-H26, last scoped to the deleted `hh-dx1-5e7a09`, is re-scoped to `hh-dx1-3e17de` only and renamed "hh-dx1 GAP-DX1 window 2 — 25 USD (GATE-G49)". Read back: 25 USD, thresholds 50 / 90 / 100 % of current spend, default billing recipients. It notifies; it does not stop spend. The organization-wide `elabs-portfolio` alert also covers the project.
- **Not used.** `hh-dx1-5e7a09` stays `DELETE_REQUESTED` and is not restored.
<!-- agent-drafted:end -->
