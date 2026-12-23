# HUMAN-H28 readout — GAP-DX1 billing reconciliation + merge checkpoint 3
Status: DONE   <!-- the ONLY line that may change: → DONE | DECLINED (Round-8 HUMAN rows; never PARTIAL) -->

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is
> approval.

## Criterion (verbatim)

From the spec, §7.3.2, the HUMAN-H28 row (contract `docs/tickets/397_HUMAN-H28__dx1-reconcile.md`): Ollama after-window balance read; GCP billed amount or `pending{clock}`; discrepancy class recorded (`settled_discrepant` allowed, never recomputed); the stack through R8.38 merged so Pages deploys LP2.

## Evidence (per item: source, `date -u` of the read, layer reached)
- GCP billed amounts: billing export, read 2026-12-23T11:5xZ. Layer: provider billing.
- Ollama after-window balance: settlement read 2026-12-22T11:33:09Z (USD 18.38954), confirmed by the operator 2026-12-23T14:40:15Z. Layer: provider account.
- Merge and deploy: main `0a8f4b65` / `82b80f15` push runs, plus the live site read 2026-12-23T07:0xZ. Layer: deployed.

<!-- agent-drafted:begin sha256=21094f5a1d2461bcdeb89ad894e00749935eff3e6df8bc56090713c58c67faf9 -->
HUMAN-H28 is triggered: R8.38 landed (#512, merge `0a8f4b65`, 2026-12-23T06:29:21Z) and both GAP-DX1 windows are more than 24 h past teardown (R8.36: 2026-12-21T22:25:17Z; R8.36b: 2026-12-22T11:30:03Z).

| window | compute (billed) | model (provider vs metered) | class |
|---|---|---|---|
| R8.36 (`hh-dx1-5e7a09`, GATE-G46) | **USD 0.086774** billed, credits 0; recorded upper bound 815,989 µ$ | 0 µ$ metered, no provider usage (the window stopped at the lane probe) | compute `within` · model `within` |
| R8.36b (`hh-dx1-3e17de`, GATE-G49) | **USD 1.484755** billed, credits 0; recorded estimate 2,174,469 µ$ | provider **USD 4.49248** vs metered 4,433,608 µ$ (+58,872 µ$); balance 22.88202 → 18.38954, no reload | compute `within` · model `settled_discrepant` (recorded as read, never recomputed) |

- **Sources:** compute from the GCP billing export (read-only; export last updated 2026-12-23T07:39:04Z; the billing account id is not recorded). Model from the Ollama balance and usage reads in `docs/build/reports/2026-12-22-gap-dx1-g49-settlement.json`, with the after-window balance confirmed by the operator at 2026-12-23T14:40:15Z.
- **GAP-DX1 total billed:** USD 6.063981 (compute 1.571529 + model 4.49248), within the USD 25.00 envelope of GATE-G46/GATE-G49. CAP8.2's spend sums cite this record: `docs/build/reports/2026-12-23-gap-dx1-billing-reads.json` (sha256 `86e9ea61e91b595af92a98f8ab91911ad840c4f7126bb8bf219d711306e8d3e5`).
- **Merge checkpoint 3:** the stack through R8.38 is merged and deployed. #512 (LP2 landing) merged as `0a8f4b65`, with ci 51266259580 and pages 51266259487 both passing; the live site was checked at that commit (/external/ GAP-DX1 block, /spend/ Round 8 rows, home $137.08 to $142.62). The inserted R8.38a (#513, launch-text corrections) merged as `82b80f15`, with ci 51293612323 and pages 51293612090 passing.
- **Not covered:** the `docs/results/README.md` narrative and the `docs/status.md` Results row still describe the 2026-12-07 records (DOC8.1).
<!-- agent-drafted:end -->

## Signature   <!-- appended at signing; nothing above is edited or deleted -->

Operator decision, merge (verbatim, received 2026-12-23T06:28:52Z via Claude Code orchestrator session, structured-question dialog): "Merge now (Recommended)" — verbatim_sha256 `675245b4bbb0895e31643dbc28fa3929b1cc79189b1daa8070f21515c744ad8e`
Operator decision, Ollama read (verbatim, received 2026-12-23T14:40:15Z, same channel): "About $18.39 (matches)" — verbatim_sha256 `b203fb54d9f489a2f76cdab089900d107b82a9e1c8d53a3be1962a6d073b5271`
GATE DECISIONS row: 2026-12-23T14:41:24Z — HUMAN-H28
Operator confirmation of agent-drafted text (verbatim, 2026-12-23T14:40:15Z): "About $18.39 (matches)" — covers sha256:21094f5a1d24 — verbatim_sha256 `b203fb54d9f489a2f76cdab089900d107b82a9e1c8d53a3be1962a6d073b5271`
Signed by: the operator. Recorded by Claude Code (Opus 5.5) orchestrator session, which does not sign.

## Dated note — 2026-12-23T19:44:33Z (CAP8.2; REQ-LH-015)   <!-- dated append below the Signature; nothing above is edited, Status unchanged -->

Appended by CAP8.2 (claude-code/claude-opus-5-5/subagent; run ledger `docs/build/runs/CAP8.2.md`) when its spend sums cited this record.

- **Arithmetic slip in the printed total.** The block above, and `docs/build/reports/2026-12-23-gap-dx1-billing-reads.json` (`totals.gap_dx1_billed_upper_usd`), print the GAP-DX1 total as USD 6.063981. The record's own components add to **USD 6.064009**: compute 0.086774 + 1.484755 = 1.571529, plus model 4.49248. The printed total is 0.000028 USD (28 µ$) short. Every component stands as recorded, and the model figure stays `settled_discrepant`, never recomputed. CAP8.2's sums use the component sum. Both values are within the USD 25.00 envelope. The JSON record is not edited (RI-05); this note is its correction.
- **Compute settlement.** CAP8.2 re-read the GCP billing export read-only on 2026-12-23 (probes LR-8 and LR-9 in `docs/build/reports/round8/2026-12-23-cap8.2-live-reads.json`; the billing account id is not recorded). Both projects read the same billed figures: `hh-dx1-5e7a09` 0.086774 and `hh-dx1-3e17de` 1.484755, credits 0. The export table was last updated 2026-12-23T16:56:08Z, which is 29 h after R8.36b's teardown and 42 h after R8.36's. Neither project gained a line item after 2026-12-22T18:11:20Z. CAP8.2 records the compute figures as **settled**, not `pending{clock}`. The month's invoice close could still adjust them; that would be a later dated note.
