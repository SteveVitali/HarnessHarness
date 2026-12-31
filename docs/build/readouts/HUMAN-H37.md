# HUMAN-H37 readout — GAP-DX1 re-run billing reconciliation + merge checkpoint
Status: DONE   <!-- the ONLY line that may change: → DONE | DECLINED (HUMAN rows; never PARTIAL) -->

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is
> approval.

## Criterion (verbatim)

From contract `docs/tickets/420_HUMAN-H37__dx1-rerun-reconcile.md`, "Checklist":

- After-window provider balance and settlement read ≥ 24 h after teardown; compute billing read; the totals reconciled against the GATE-G53 envelope (settled, or `pending{clock}` with its date) — or `n/a{dx1_rerun_declined}`.
- Merge checkpoint: the operator merges the open Round-9 stack (each public-surface PR on its own words), and the merged `main` SHA and the Pages run that deployed it are recorded. GH-7 (R9.12), if GATE-G52 scheduled it, runs only after this item.

## Evidence (per item: source, `date -u` of the read, layer reached)
- Billing: LEDGER GATE DECISIONS 2026-12-24T18:27:58Z (GATE-G51) — read 2026-12-31T04:02:16Z — layer: n/a.
- Merges: GitHub pull-request and run records — read 2026-12-31T04:01:55Z — layer: deployed.
- Deploy verification: `python3 scripts/site/verify-deploy.py --commit 3bdc5407` — fetched 2026-12-31T04:01:16Z — layer: public.
- Live read of the changed sentences and the disclosure check: https://stevevitali.github.io/HarnessHarness/ — read 2026-12-31T04:01:55Z — layer: public.

<!-- agent-drafted:begin sha256=39666150eb526e30c129734fe5432c03cdcb1cb5d108b1f11064c22db58e5baf -->
HUMAN-H37 is triggered: R9.11 landed as PR #534, and there was no re-run, so there is no teardown to count 24 hours from.

- **Item 1, billing: `n/a{dx1_rerun_declined}`.** The operator declined the GAP-DX1 re-run at GATE-G51 (item 2, "(d) No new window (Recommended)", received 2026-12-24T18:27:21Z). No window ran, so there is no provider balance, settlement or compute bill to read.
- **Item 2, merge checkpoint.** All fifteen Round-9 pull requests, #519 to #525 and #527 to #534, are merged, and no pull request is open (read 2026-12-31T04:01:55Z). #526, a dependency bump, also merged in this period.
  - Merged `main`: `3bdc540700b68408c67278a9d19f2bfa2b917ec6` (#534, 2026-12-31T03:59:42Z), on the operator's words for that pull request.
  - Pages run 52897860321 deployed it with conclusion `success`. The push CI run on `main`, 52897860379, was still running when this was written; all four jobs had passed on the pull request's head `0b6ed74a` (run 52892860814).
- **Deploy verification (REQ-LB-336): `verified`.** 100 files, 0 mismatches. Record `docs/build/reports/site/2026-12-31-deploy-verify-3bdc5407.json`, sha256 `9876fb600784e1120970126d5b581ce08b1dcd742a926d88dd80678d7082ada8`. The coordinator's separate byte comparison also found 100 of 100 files identical.
- **The two changed sentences, read on the live site (R9.11's owed public legs, contract 419 AC-12).**
  - `/external/`: the headline still reads `inconclusive{unresolved_cell}`. Beside it, the sentence starting "Beside this frozen result, which stays the result of record" reads the corrected diagnostic as separated, labelled "post hoc correction, not confirmatory".
  - `/phase-2/`: "69 automated integrity flags were raised, 34 of them on passing attempts, and 69 were cleared in operator review", followed by the review form, and 32 flags cleared for mini-swe-agent.
- **Disclosures kept to the publication record.** None of the 42 pages in the live sitemap and none of the 12 site-data files names the smoke1 correction or the Wc limit (GATE-G54 item 6).
- **Not covered.** Statements in five reader docs stay out of date until DOC9.1: `docs/status.md`, `docs/evidence.md`, `docs/reproduce-results.md`, `docs/README.md` and `docs/results/README.md`. CAP9.2 runs its own deploy verification at the final merged tip.
<!-- agent-drafted:end -->

## Signature   <!-- appended at signing; nothing above is edited or deleted -->
Operator decision, merge of #534 (verbatim, received 2026-12-31T03:18:19Z via Claude Code orchestrator session, structured-question dialog): "Merge #534 when CI is green (Recommended)" — verbatim_sha256 03f9bad7d8bda3e83c683eee283bc39182d092a13034ea4ccaa0441cccc939fb
Operator decision (verbatim, received 2026-12-31T08:18:56Z via Claude Code orchestrator session, structured-question dialog): "I sign HUMAN-H37 as DONE (Recommended)" — verbatim_sha256 0a1d1a974b51aeefb0eb053ca94fa80653ac248c9ecbab8f210329803e4004ba
GATE DECISIONS row: 2026-12-31T08:18:56Z | HUMAN-H37
Operator confirmation of agent-drafted text (verbatim, 2026-12-31T08:18:56Z): "I sign HUMAN-H37 as DONE (Recommended)" — covers sha256:39666150eb52
Signed by: the operator. Recorded by Claude Code (Opus 5.6) orchestrator session, which does not sign.
