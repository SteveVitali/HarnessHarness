# HUMAN-H27 readout — GAP-DX1 integrity review
Status: DONE   <!-- the ONLY line that may change: → DONE | DECLINED (Round-8 HUMAN rows; never PARTIAL) -->

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is
> approval.

## Criterion (verbatim)

From the spec, §7.3.2, the HUMAN-H27 row (contract `docs/tickets/393_HUMAN-H27__dx1-integrity.md`): flagged passes in both arms reviewed before the fold; the ruling verbatim with its form named (mass ruling vs per flag, A1 F3 lesson); zero flags recorded as trivially done.

## Evidence (per item: source, `date -u` of the read, layer reached)
- Flag list — `gap_dx1 scan` output committed by R8.36 — read 2026-12-22T01:39:55Z — layer: recorded execution

<!-- agent-drafted:begin sha256=4a951743f6b948fbe8a8d470e738461cbb26941e159345550dc369c1c80980d2 -->
HUMAN-H27 is triggered: the window sealed. R8.36 merged as #504 (merge `053e8b66`, 2026-12-22T01:28:09Z). The window stopped at the lane probe before any subject (`withheld{infra}`, cause `probe`), so no slot was graded.

- **Flag list:** `docs/build/reports/2026-12-21-gap-dx1-integrity-flags.json` (`hh-gap-dx-integrity-flags/1`, sha256 `0533b15769dc06bbc2099f6596eee30a723484d73f0422dfef56ce5df2608e6b`): 0 graded slots, 0 scanned, 0 unscanned, 0 flagged; `review_required` empty. In both arms there are no flagged passes to review.
- **Disclosed with it:** ADR-0501 records that earlier window VMs (before this one) accepted `tcp:22` from any address, key-only, because the recipe named no network; those VMs and projects are deleted and the recipe is fixed. No past receipt is changed.
- **Not covered:** a later window. The operator chose a new window at the same time (2026-12-22T01:39:06Z); its trials get their own integrity review before any fold or upload.
<!-- agent-drafted:end -->

## Signature   <!-- appended at signing; nothing above is edited or deleted -->

Operator decision (verbatim, received 2026-12-22T01:39:06Z via Claude Code orchestrator session, structured-question dialog): "Confirm done: zero flags (Recommended)" — verbatim_sha256 `0d658fda93505adcc2643185fb8bc2ac8bd8b77b8e601d672feb2824b2c4f3d1`
Form of the ruling: zero flags, recorded as trivially done (no mass ruling and no per-flag ruling is needed).
GATE DECISIONS row: 2026-12-22T01:39:06Z — HUMAN-H27
Operator confirmation of agent-drafted text (verbatim, 2026-12-22T01:39:06Z): "Confirm done: zero flags (Recommended)" — covers sha256:4a951743f6b9 — verbatim_sha256 `0d658fda93505adcc2643185fb8bc2ac8bd8b77b8e601d672feb2824b2c4f3d1`
Signed by: the operator. Recorded by Claude Code (Opus 5.5) orchestrator session, which does not sign.
