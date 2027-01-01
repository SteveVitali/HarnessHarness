# ADR-0512: One readout-Status and GATE DECISIONS reader, each caller's accepted tokens, and when a HUMAN row lands in the changelog

- **Status:** Accepted 2026-12-31T21:55:15Z (GATE-G55 item 11; dated note before the Revisit trigger) — was: Proposed — agent-made engineering inside the R9.5 contract (manifest row 407, accepted with the Round-9 partition at GATE-G50, operator 2026-12-24T07:43:11Z). The contract fixes the module's home and leaves its name to build time; this record names it. An agent wrote this record and does not sign.
- **Date:** 2026-12-25
- **Ticket:** R9.5 (manifest 407)
- **Requirement ids:** REQ-LH-006 (a HUMAN row lands at DONE or DECLINED), REQ-LD-134 (the changelog's cited ids). DF rows DF-CAP8.1-6 (item d), DF-R8.26-1. Phase-4 review finding F-04.
- **Spec:** `docs/tickets/407_R9.5__script-hygiene.md` deliverables 1d and 2; CC1; ADR-0456 (the guard's Round-8 extension), ADR-0510 (guard 1.4.0).
- **Rung (ADR-0024 obligation):** an explicit non-contract note. This ADR governs build-memory tooling (`docs/build/tools/`) and repository scripts, not the canonical kernel contract ladder.

## Context

Ten consumers read gate and HUMAN readout `Status:` lines or the LEDGER's `## GATE DECISIONS` rows, and each carried its own regex. They were the supplement guard (three `^Status:` reads and `load_decisions`), the capstone gap hunter, `cap5_closure.py`'s Round-8 recompute, `scripts/changelog-candidates.py`, `scripts/claims/trace.py`, `scripts/claims/register.py`, `scripts/site/hhsite/publication.py`, `scripts/site/rehearse-landing.py`, `scripts/check-gap-dx1.sh` and `scripts/hf-upload.sh`. The regexes disagreed at the edges. The changelog stripped bold markers, the claims trace accepted only PASSED or SIGNED on any `Status:` line, `rehearse-landing.py` wanted exactly one `Status: ` line, and `hf-upload.sh` took `[A-Z-]+`. On the committed readouts they agree: every readout has at most one `^Status:` line, with a plain upper-case token in its first 3,000 characters. Separately, the changelog counted a HUMAN row as landed when its readout merely existed, so WITHHELD checkpoints (HUMAN-H9, H10, H11) counted as landed (DF-R8.26-1).

## Decision

1. **One module, `docs/build/tools/gate_status.py`.** It is stdlib only and is loaded by path, the `relocation.py` pattern, so it works under `python3 -I` and from `scripts/`. It provides `readout_status` (the first `\S+` token after the first `^Status:` line), `status_word` (that token's leading upper-case word after `*` bold markers), `read_head` (the guard's 4,096-character head), `decision_region`, `decision_rows` and `guard_passed`. The grammar is the guard's as it stood at 1.4.0. Every consumer above now reads through it. The guard is now 1.4.1. Its verdict, route, counts, digests and diagnostics are unchanged, and both fixture batteries run unedited (135/0 and 23/0, as before the row).
2. **Each caller states which tokens it accepts.** The module only reads.
   - Supplement guard: a Round-8-or-later HUMAN readout lands at the raw token DONE or DECLINED. An earlier HUMAN lands at any token but PENDING, or with a decision row. The DEFERRED check uses the raw token. A gate passes on its decision row's `guard_passed`.
   - Gap hunter: the raw token, or `NO_STATUS`. Decision rows as the guard indexes them, with `correction` rows skipped.
   - `cap5_closure.py`, `publication.py`, `rehearse-landing.py`, `check-gap-dx1.sh` and `hf-upload.sh`: the raw first token must equal PASSED (DONE for HUMAN-H28 in the closure). `rehearse-landing.py` and `hf-upload.sh` now read the first `Status:` line and no other.
   - `scripts/claims/trace.py`: an `until` gate holds when the first token's leading word is PASSED or SIGNED and is not bolded. A later `Status:` line no longer counts.
   - `scripts/changelog-candidates.py`: the bold-tolerant leading word. A gate passes at PASSED or SIGNED. A HUMAN row follows decision 3.
   - `scripts/claims/register.py`: the stamps are the date cells of the decision rows.
3. **When a HUMAN row lands in the changelog (DF-R8.26-1).** As for a gate, a readout with a `Status:` line decides. A Round-8-or-later row lands only at DONE or DECLINED (REQ-LH-006). An earlier row also lands at the resolved states its readouts used: PASSED, SIGNED, COMPLETE, NOT_NEEDED and SKIPPED-BY-OPERATOR. WITHHELD, NOT-PASSABLE, PARTIAL and PENDING never land. A HUMAN id whose readout has no `Status:` line, or that has no readout, lands only with a GATE DECISIONS row naming it whose kind is neither `pre-authorization` nor `correction`.
4. **Second-copy legs.** `docs/build/tools/test_gate_status.py` pins the grammar and the guard and hunter sets. `scripts/site/tests/test_single_sources.py` (run by CI) pins the `scripts/` callers' sets, and its `status` leg fails when a second `Status:` or GATE DECISIONS reader appears in `scripts/` or `docs/build/tools/`. Each leg fails when any one caller is reverted to its pre-R9.5 bytes.

## Consequences

- The "landed" column of the changelog candidates changes for HUMAN rows only. H9, H10 and H11 (WITHHELD) now read no, and so does H7, whose readout has only a bolded `**Status:**` bullet and no decision row. H3, H4, H5 and H6 now read yes, from their GATE DECISIONS rows. No gate, ticket or merge cell changes. `check-changelog.sh 0.2.0` still passes: 33 bullets and 62 ids.
- The CAP8.1 packet's `tool_sha256` pins the CAP8.1 hunter bytes, which no longer match the file. The sidecar `cap6_gap_hunt.py.sha256` is re-pinned to the R9.5 bytes in the content commit, so its recompute line verifies again (it had not since CAP8.1), and a dated note records the CAP6.1 line it replaced (RI-06). The hunter's outputs are otherwise byte-identical for both rounds.
- The guard counts only Round-8-on HUMAN readouts strictly (DONE/DECLINED). The changelog is now strict for every round. These sets differ on purpose: the guard's early-round rule routes dispatch, and the changelog's rule backs a public claim.

## Alternatives considered

- **One accepted-token set for every caller.** Rejected: the guard's early-round HUMAN rule is fixture-pinned routing (any status but PENDING), and changing it would move verdicts. The contract forbids that here.
- **DONE or DECLINED for every round in the changelog.** Rejected: the released `[0.2.0]` section cites HUMAN-H21, a Round-7 readout at PASSED. `test-changelog-record.sh` pins that section.
- **A decision row always lands a HUMAN id, even beside a readout Status.** Rejected: a WITHHELD readout beside an act confirmation would then land. The gate rule (DF-R8.25-1) already treats a readout Status as decisive.
- **Putting the module in `scripts/`.** Rejected: the contract places it in `docs/build/tools/` beside the guard, where `relocation.py` already sets the pattern that `scripts/` imports.

> Status note, 2026-12-31T21:55:15Z (GATE-G55; coordinator records the operator's ruling). This ADR is Accepted: GATE-G55 item 11 (operator verbatim "Accept all eight (Recommended)", Claude Code orchestrator session, structured-question dialog, received 2026-12-31T21:36:46Z; LEDGER GATE DECISIONS 2026-12-31T21:36:46Z). Nothing above is changed except the lead of the Status line.

## Revisit trigger

Reopen this ADR when a readout gains a second `Status:` line or a new status word, when the LEDGER's GATE DECISIONS table changes shape, or when a new consumer needs a token set outside the ones listed here.
