# HUMAN-H26 readout — GAP-DX1 account readiness
Status: PENDING   <!-- the ONLY line that may change: → DONE | DECLINED (Round-8 HUMAN rows; never PARTIAL) -->

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is
> approval.

## Criterion (verbatim)

From the spec, §7.3.2, the HUMAN-H26 row (contract `docs/tickets/390_HUMAN-H26__dx1-accounts.md`): `OLLAMA_API_KEY`, `gcloud_auth`, `HF_WRITE_TOKEN` each `provided: yes/no`; Ollama included-allowance and purchased balance read before the window (the model envelope needs a balance at or above $14 or a recorded consequence); GCP project and billing-alert state.

## Evidence (per item: source, `date -u` of the read, layer reached)
- Credentials — presence by name in the operator's environment file; `gcloud auth list` — read 2026-12-21T16:38:30Z — layer: verified
- GCP project and billing alert — `gcloud projects list`, `gcloud billing projects describe`, `gcloud billing budgets list` (read-only) — read 2026-12-21T16:38:30Z — layer: verified (state found: alert absent, project unsettled)
- Ollama balance — pending: operator act

<!-- agent-drafted:begin sha256=bdf86de9c2f8ad4abc0cedc17ca171a0c8b26377f9766259633dfb243b7adeff -->
HUMAN-H26 is triggered: R8.35 landed as #499 (merge `232eea24`, 2026-12-21T16:27:51Z), and the operator resumed the build (2026-12-21T16:32:52Z). These reads are read-only and record presence or state, never a value or an id.

- **Credentials:** `OLLAMA_API_KEY` provided: yes; `HF_WRITE_TOKEN` provided: yes (both present in the operator's environment file, checked by name only); `gcloud_auth` provided: yes (an active gcloud account). Read 2026-12-21T16:38:30Z.
- **GCP project:** not yet settled. No project on the account is named for HarnessHarness. The gcloud default project on this machine is now one that another program's budget covers, and the GAP-DX1 scripts use the gcloud default. The operator names the project (2026-12-21T16:38:06Z); before any window, the run is pinned to it explicitly.
- **Billing alert:** absent. HUMAN-H13's $20 budget with 50/90/100 % thresholds is not among the 8 budgets on the open billing account, and none of them is for HarnessHarness. The operator recreates it at $25 scoped to the experiment's project (2026-12-21T16:38:06Z); the coordinator then verifies amount, thresholds, scope and recipients read-only.
- **Ollama balance:** pending. Last committed observation: purchased 3.42963 USD, included allowance 0 (2026-11-27). The operator tops up to at least $14 and reports the balance; the top-up is the operator's prepayment, not Round-8 spend (spec §7.5).
<!-- agent-drafted:end -->
