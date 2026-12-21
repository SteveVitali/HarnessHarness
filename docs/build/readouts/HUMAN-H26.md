# HUMAN-H26 readout — GAP-DX1 account readiness
Status: DONE   <!-- the ONLY line that may change: → DONE | DECLINED (Round-8 HUMAN rows; never PARTIAL) -->

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is
> approval.

## Criterion (verbatim)

From the spec, §7.3.2, the HUMAN-H26 row (contract `docs/tickets/390_HUMAN-H26__dx1-accounts.md`): `OLLAMA_API_KEY`, `gcloud_auth`, `HF_WRITE_TOKEN` each `provided: yes/no`; Ollama included-allowance and purchased balance read before the window (the model envelope needs a balance at or above $14 or a recorded consequence); GCP project and billing-alert state.

## Evidence (per item: source, `date -u` of the read, layer reached)
- Credentials — presence by name in the operator's environment file; `gcloud auth list` — read 2026-12-21T16:38:30Z — layer: verified
- GCP project and billing alert — `gcloud projects list`, `gcloud billing projects describe`, `gcloud billing budgets list` (read-only) — read 2026-12-21T16:38:30Z — layer: verified (state found: alert absent, project unsettled)
- Ollama balance — ollama.com billing page, read-only — read 2026-12-21T17:41:50Z — layer: verified

<!-- agent-drafted:begin sha256=bdf86de9c2f8ad4abc0cedc17ca171a0c8b26377f9766259633dfb243b7adeff -->
HUMAN-H26 is triggered: R8.35 landed as #499 (merge `232eea24`, 2026-12-21T16:27:51Z), and the operator resumed the build (2026-12-21T16:32:52Z). These reads are read-only and record presence or state, never a value or an id.

- **Credentials:** `OLLAMA_API_KEY` provided: yes; `HF_WRITE_TOKEN` provided: yes (both present in the operator's environment file, checked by name only); `gcloud_auth` provided: yes (an active gcloud account). Read 2026-12-21T16:38:30Z.
- **GCP project:** not yet settled. No project on the account is named for HarnessHarness. The gcloud default project on this machine is now one that another program's budget covers, and the GAP-DX1 scripts use the gcloud default. The operator names the project (2026-12-21T16:38:06Z); before any window, the run is pinned to it explicitly.
- **Billing alert:** absent. HUMAN-H13's $20 budget with 50/90/100 % thresholds is not among the 8 budgets on the open billing account, and none of them is for HarnessHarness. The operator recreates it at $25 scoped to the experiment's project (2026-12-21T16:38:06Z); the coordinator then verifies amount, thresholds, scope and recipients read-only.
- **Ollama balance:** pending. Last committed observation: purchased 3.42963 USD, included allowance 0 (2026-11-27). The operator tops up to at least $14 and reports the balance; the top-up is the operator's prepayment, not Round-8 spend (spec §7.5).
<!-- agent-drafted:end -->

<!-- agent-drafted:begin sha256=82e0bbddcadba39e6f8d24113f3019659fbbb798bec472ac4991d4f234b67a04 -->
Update 2026-12-21T17:41:50Z. The operator said "ollama balance is fixed. you figure out gcp project to use" (typed message), then chose "New project inside the elabs org (Recommended)" (structured-question dialog), after saying "not yet, find existing one" about the $25 alert.

- **Ollama balance:** read 2026-12-21T17:41:50Z from the operator's ollama.com billing page (read-only): available balance 22.88 USD; pay-as-you-go, so the included allowance is 0. That is at or above the $14 model line. Auto-reload is on: Ollama adds $10 when the balance runs out. The HarnessHarness proxy root cap still bounds metered spend at $14, but the provider does not stop at a zero balance; GATE-G46 states this.
- **GCP project:** `hh-dx1-5e5cee`, created 2026-12-21 by the coordinator at the operator's choice, empty (no API but the defaults enabled, 0 instances), labels `program=harnessharness`, `purpose=gap-dx1`, in the `shared` folder of the operator's organization beside the project that holds the private evidence bucket. Billing linked: provided: yes (`billingEnabled: true`; the account id is not recorded). The run is pinned to this project by its declaration's `project_id`; the recipe names it on every call, so the gcloud default project is never used. Teardown deletes this project only (REQ-XB-212).
- **Billing alert:** the organization-wide budget covers this project (amount $105; alerts at about 92 % and 100 % of current spend and about 92 % of forecast). No alert scoped to this project yet: the operator said "not yet". HUMAN-H13's $20 project alert is gone.
<!-- agent-drafted:end -->

<!-- agent-drafted:begin sha256=10e74999f8287b9273bcc9d358b8e024377f084118bf893e8cf411da93ce79d4 -->
Update 2026-12-21T17:51:04Z. The operator's confirmation (2026-12-21T17:50:29Z) directed the coordinator to add the $25 alert before GATE-G46. Created 2026-12-21 by the coordinator and read back read-only: budget "hh-dx1 GAP-DX1 window — 25 USD (GATE-G46 cap)", amount 25 USD, scoped to project `hh-dx1-5e5cee` only, thresholds 50 / 90 / 100 % of current spend, sent to the billing account's default recipients (recipients provided: yes). The first alert fires at $12.50. The account id is not recorded.
<!-- agent-drafted:end -->

## Signature   <!-- appended at signing; nothing above is edited or deleted -->

Operator decision (verbatim, received 2026-12-21T17:50:29Z via Claude Code orchestrator session, structured-question dialog): "Confirm done; add the $25 alert before GATE-G46 (Recommended)" — verbatim_sha256 `44f30126979527053bc9f0fc4d4f3b94fbdcc6b43dcf36f29dcd0c9e3d520bfa`
GATE DECISIONS row: 2026-12-21T17:50:29Z — HUMAN-H26
Operator confirmation of agent-drafted text (verbatim, 2026-12-21T17:50:29Z): "Confirm done; add the $25 alert before GATE-G46 (Recommended)" — covers sha256:bdf86de9c2f8, sha256:82e0bbddcadb — verbatim_sha256 `44f30126979527053bc9f0fc4d4f3b94fbdcc6b43dcf36f29dcd0c9e3d520bfa`
The block sha256:10e74999f828 records the act that this decision directed; it was written after the confirmation and is not covered by it.
Signed by: the operator. Recorded by Claude Code (Opus 5.5) orchestrator session, which does not sign.

> Correction, 2026-12-21T17:53:54Z (coordinator; no new operator words). R8.35's frozen declaration `scripts/gce-backend/declarations/gap-dx1.json` (sha256 `54eb93da…`, priced in `pq-fd4bb9071ee3c815`) names the project `hh-dx1-5e7a09`, not `hh-dx1-5e5cee`. So that the frozen records stay unchanged, the coordinator created `hh-dx1-5e7a09` in the same folder with the same labels, linked billing (`billingEnabled: true`), moved the 25 USD alert onto it (read back: amount 25 USD, scoped to `hh-dx1-5e7a09` only, 50 / 90 / 100 %), and deleted the empty `hh-dx1-5e5cee` (`DELETE_REQUESTED`; it had no instances and no spend). The organization budget covers the new project as it did the old one. Everything else above stands.

