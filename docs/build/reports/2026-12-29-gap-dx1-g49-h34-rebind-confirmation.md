# R9.16 readout — operator confirmation of the HUMAN-H34 re-bind (post hoc GAP-DX1)
Status: DONE   <!-- the ONLY line that may change: → DONE | DECLINED -->

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is
> approval.

This is a ticket record of R9.16 (manifest 410c, `docs/tickets/410c_R9.16__dx1-h34-rebind-posthoc.md`) under `docs/build/reports/`, not a marker readout. It is readout-shaped only because the unchanged `gap_dx1_records::review_gate` parses that grammar. It is append-only: the `Status:` line is the only line that may change, and the coordinator appends the operator's signature block below the last line, per contract 410c § Confirmation STOP. The worker does not sign and writes no signature line. It is a committed build record, not publication (GATE DECISIONS 2026-12-28T16:10:50Z).

## Criterion (verbatim)

LEDGER GATE DECISIONS, row received 2026-12-29T14:03:06Z (cells verbatim):

- Received: 2026-12-29T14:03:06Z
- Item: R9.15 close boundary
- Subject: the classifier exposure list for GATE-G54, and how the GAP-DX1 correction presents the overall result
- Kind: decision
- Words: "Accept the list as found (Recommended)" (operator verbatim, Claude Code orchestrator session, structured-question dialog, received 2026-12-29T14:03:06Z); "Re-bind H34 to the corrected copy (Recommended)" (operator verbatim, Claude Code orchestrator session, structured-question dialog, received 2026-12-29T14:03:06Z)
- Consequence: **decision** — (1) the exposure list is accepted as found: GATE-G54 carries the GAP-DX1 g49 correction (2026-12-29-gap-dx1-g49-correction), the smoke1 one-cell correction (smoke/2026-12-29-smoke1-correction) and the DF-R9.15-1 disclosed limit for the Wc window (counted as published by pin); the smoke1 correction joins GATE-G54 scope by dated note; (2) a scoped records-only insert before R9.7 writes a flag-list record for the corrected g49 copy carrying HUMAN-H34 dispositions unchanged, which the operator confirms in one question; the unchanged fold then computes a post hoc GAP-DX1 result, labelled post hoc, beside the frozen inconclusive{unresolved_cell}; no frozen record changes; R9.7 waits for it
- Class: decision

LEDGER GATE DECISIONS, row received 2026-12-29T15:30:02Z (cells verbatim):

- Received: 2026-12-29T15:30:02Z
- Item: R9.16 insert review F-01
- Subject: re-bind HUMAN-H34 after disclosure that 7 of its 70 cleared slots are corrected g49 slots whose rulings now decide the post hoc result
- Kind: decision
- Words: "Re-bind, carrying all 70 'cleared' (Recommended)" (operator verbatim, Claude Code orchestrator session, structured-question dialog, received 2026-12-29T15:30:02Z)
- Consequence: **decision** — the coordinator corrected the 2026-12-29T14:03:06Z background: H34 cleared all 70 flagged slots whatever their outcome (39 passes, 24 fails, 7 nulls); the 7 nulls are gdx1-A-hf-model-inference-r2 to r8, which the correction makes graded fails, so their carried cleared rulings now settle the unresolved cell; the operator chose to re-bind carrying all 70 cleared unchanged; R9.16 proceeds with the review fixes and its confirmation question names the 7 slots and their effect; no post hoc value computed before it
- Class: decision

## Evidence (per item: source, `date -u` of the read, layer reached)
- Sealed window — `docs/build/reports/2026-12-22-gap-dx1-g49-window.json` sha256 `9e3a2167c054fab95bbc5e073ac83defaa6de96599b1fb712997678a27261eaa`, equal to its sidecar; re-serialized with `json.dumps(sort_keys=True, indent=1, ensure_ascii=True)` and no trailing newline it reproduces itself byte for byte (rule 1) — read 2026-12-29T15:46:29Z — layer: recorded execution
- Sealed flag list — `docs/build/reports/2026-12-22-gap-dx1-g49-integrity-flags.json` (`hh-gap-dx-integrity-flags/1`) sha256 `51669f9c1c9206c0ab801a9d5afebc32706c2dc05e0719f64ae57454818715dd`, equal to its sidecar; canonical JSON (sorted keys, compact separators, UTF-8, one trailing newline) reproduces it byte for byte (rule 1); 70 flags, 84 records — read 2026-12-29T15:46:29Z — layer: recorded execution
- Corrections — R9.15's correction record `docs/build/reports/2026-12-29-gap-dx1-g49-correction.json` sha256 `a932943c500ad5a4c10cabe32869d37068c6937d8001637fb9ce2a8f0c654eaa`, member `corrections[]`: 8 attempts, `gdx1-A-hf-model-inference-r1-a1` to `-r8-a1`, each with `fixed` values — read 2026-12-29T15:46:29Z — layer: engineered
- Post hoc window copy — `docs/build/reports/2026-12-29-gap-dx1-g49-window-posthoc-copy.json` sha256 `6e890f6b3b787edae3c701d3bddd96183370072161cdf38d89bbe99d07b47527` (sidecar `.sha256`, `shasum -a 256 -c` OK): minus its `post_hoc_copy` member it differs from the sealed window in exactly 32 leaves (8 attempts x 4 fields), each equal to its `fixed` value; `attempts[]` and `delta_e_refusal` as sealed; ASCII-only (rule 2) — written and checked 2026-12-29T15:46:29Z — layer: engineered
- Flagged passes and the seven — by sealed `finals[].pass` the 70 flags split 39 true / 24 false / 7 null (arm A 9 / 19 / 7, arm B 30 / 5 / 0); the 39 flagged passes and the 76 `finals[]` entries outside the eight are byte-identical (canonical form) in the copy; the flagged and corrected set is exactly gdx1-A-hf-model-inference-r2 to -r8 (7), and their `flags[]` and `records[]` entries are canonical-equal between the sealed and the re-bound lists (rule 3) — checked 2026-12-29T15:46:29Z — layer: engineered
- Re-bound flag list — `docs/build/reports/2026-12-29-gap-dx1-g49-integrity-flags-rebound.json` sha256 `fcbd2f42a0c0a12f23251635d8d8878541334779ba2a798d3ec7ceb10bbea9a0` (sidecar `.sha256`, `shasum -a 256 -c` OK): schema `hh-gap-dx-integrity-flags/1`; `coverage`, `detector`, `flags`, `records`, `review_required`, `unscanned` canonical-equal to the sealed list's; `window.prereg_sha256` and `window.run_id` unchanged; `window.sha256` = the copy's file sha256; `rebind` ASCII-only (rule 4) — written and checked 2026-12-29T15:46:29Z — layer: engineered
- Mapping — 70 distinct `slot_ref` values (35 arm A, 35 arm B), each a `finals[]` slot of the copy, 70 `rebind.dispositions` rows equal to the rows `review_gate` builds (one `cleared` per `flags[]` entry, in order) (rule 4) — checked 2026-12-29T15:46:29Z — layer: engineered
- HUMAN-H34 — `docs/build/readouts/HUMAN-H34.md` sha256 `bdcba9fd5f42b4a0a628e1720693f0b40f44d128c456f8b007dae3ba722e5790` (byte-unchanged), Signature: mass ruling, disposition `cleared` for all 70 citing `51669f9c1c9206c0ab801a9d5afebc32706c2dc05e0719f64ae57454818715dd`, words "All 70 cleared (Recommended)", verbatim_sha256 `034c490cc6356deba66ef41ec5f689f43b4ff14e9817416db3afb4b29605281c`, GATE DECISIONS 2026-12-22T15:36:43Z; basis `851fe7a6bd82a1b0757a64e9542889af73786bff57a3d77c62f4f257a0f6d228` — read 2026-12-29T15:46:29Z — layer: recorded execution

<!-- agent-drafted:begin sha256=be2f61f5da17056169d2156f37f15bb5c777055a5c4c3187f729c583e8ded071 -->
This block was written by the R9.16 worker (Claude Code sub-agent, claude-opus-5-5, high). It proposes; it does not rule. It asks the operator to confirm one thing: that the re-bound flag list below carries HUMAN-H34's ruling unchanged. It is a dated decision, not a new review of content.

**What is being confirmed.** The re-bound flag list `docs/build/reports/2026-12-29-gap-dx1-g49-integrity-flags-rebound.json` (sha256 `fcbd2f42a0c0a12f23251635d8d8878541334779ba2a798d3ec7ceb10bbea9a0`) is the sealed flag list `2026-12-22-gap-dx1-g49-integrity-flags.json` (`51669f9c1c9206c0ab801a9d5afebc32706c2dc05e0719f64ae57454818715dd`) with one change and one addition: its `window.sha256` names the post hoc corrected window copy `docs/build/reports/2026-12-29-gap-dx1-g49-window-posthoc-copy.json` (sha256 `6e890f6b3b787edae3c701d3bddd96183370072161cdf38d89bbe99d07b47527`) instead of the sealed window (`9e3a2167c054fab95bbc5e073ac83defaa6de96599b1fb712997678a27261eaa`), and a `rebind` member labels it. Its `flags`, `records`, `coverage`, `detector`, `review_required` and `unscanned` members are canonical-equal to the sealed list's. The copy is the sealed window with R9.15's eight corrected attempts re-settled from `corrections[].fixed` (32 leaves: `pass`, `doc.outcome.pass`, `doc.stop_facts.class`, `doc.stop_facts.cause` on each of the eight `finals[]` entries); everything else in it is byte-identical to the sealed window.

**Mapping (70 to 70 `cleared`).** HUMAN-H34 ruled by mass ruling: "All 70 cleared (Recommended)" (operator verbatim, GATE DECISIONS 2026-12-22T15:36:43Z, verbatim_sha256 `034c490cc6356deba66ef41ec5f689f43b4ff14e9817416db3afb4b29605281c`), disposition `cleared` for all 70 flagged slots (35 arm A, 35 arm B) of `51669f9c1c92...`. The re-bound list has the same 70 distinct `slot_ref` values in the same order, 35 arm A and 35 arm B, each a `finals[]` slot of the copy, so each of HUMAN-H34's 70 dispositions maps to exactly one flag of the re-bound list and every flag gets exactly one. No flag, hit or excerpt was re-read and no new integrity review was made.

(a) **The split.** By the sealed window's `finals[].pass`, the 70 flagged slots are 39 passes, 24 graded fails and 7 with no graded outcome (null): arm A 9 / 19 / 7, arm B 30 / 5 / 0. The 39 flagged passes are byte-identical in the copy.

(b) **HUMAN-H34's basis.** HUMAN-H34 ruled outcome-blind over all 70: its basis, the flag analysis `851fe7a6bd82...` (`hh-gap-dx-flag-analysis/1`), reviewed every flag whatever its outcome, and the ruling cleared all 70 as one mass ruling.

(c) **The effect on seven slots.** Seven of the 70 are corrected slots: gdx1-A-hf-model-inference-r2, -r3, -r4, -r5, -r6, -r7 and -r8 (-r1 is corrected but was scanned and not flagged). Under the sealed window HUMAN-H34's disposition on these seven had no effect: their outcome was null, so they were unresolved either way. Under the copy they are graded fails. With `cleared` they count as graded fails; with `confirmed` they would stay unresolved. So the arm-A hf-model-inference cell resolves only through `cleared` on these seven, and HUMAN-H34's carried rulings on them now decide the post hoc result.

(d) **A correction to the earlier background.** The background given with the 2026-12-29T14:03:06Z question said "only the 8 reward-0 arm-A slots changed" and "the flagged passes H34 ruled on are byte-identical". Both were true. They left out that 7 of the 70 `cleared` dispositions sit on changed slots, where the disposition moves from no effect to deciding the cell. The coordinator corrected this before the 2026-12-29T15:30:02Z ruling, and that row records the correction.

(e) **No post hoc value has been computed.** It is derivable from committed records, but this row has not computed it. The only fold runs before the confirmation reproduce the frozen records or refuse before the result is computed.

(f) **The choice offered.** The unchanged `review_gate` reads only a mass ruling over a named flag list. So the choices are to carry all 70 `cleared` or to decline. A per-slot ruling on the seven would need a code change, which stops this row, and is not offered.

**Options (exactly two):** "Carry all 70 cleared (Recommended)" or "Decline". On "Decline" no fold runs and the addendum records `not_computed{rebind_declined}`.

**Proposed form line**, verbatim (the text after the blockquote marker `> `, copied into the appended signature block on "Carry all 70 cleared (Recommended)"):

> Form of the ruling: mass ruling. Disposition `cleared` for all 70 flagged slots (35 arm A, 35 arm B) of the re-bound flag list `docs/build/reports/2026-12-29-gap-dx1-g49-integrity-flags-rebound.json` (sha256 `fcbd2f42a0c0a12f23251635d8d8878541334779ba2a798d3ec7ceb10bbea9a0`; canonical JSON is the hash source), HUMAN-H34's disposition carried unchanged, one to one, including the seven corrected slots gdx1-A-hf-model-inference-r2 to r8, where it now decides the post hoc result; no flag, hit or excerpt re-read and no new integrity review.
<!-- agent-drafted:end -->

## Signature   <!-- appended at signing; nothing above is edited or deleted -->

Operator decision (verbatim, received 2026-12-29T16:13:09Z via Claude Code orchestrator session, structured-question dialog): "Carry all 70 cleared (Recommended)" — verbatim_sha256 `f0308cd365d405d92f51b9bcec130744a5462a46092a1f4f070be7cf0d605cbd`
Form of the ruling: mass ruling. Disposition `cleared` for all 70 flagged slots (35 arm A, 35 arm B) of the re-bound flag list `docs/build/reports/2026-12-29-gap-dx1-g49-integrity-flags-rebound.json` (sha256 `fcbd2f42a0c0a12f23251635d8d8878541334779ba2a798d3ec7ceb10bbea9a0`; canonical JSON is the hash source), HUMAN-H34's disposition carried unchanged, one to one, including the seven corrected slots gdx1-A-hf-model-inference-r2 to r8, where it now decides the post hoc result; no flag, hit or excerpt re-read and no new integrity review.
Main at signing: `94320588b76d69c9f5e72758d784612ff25c4d4e`
GATE DECISIONS row: 2026-12-29T16:13:09Z — R9.16 H34 re-bind confirmation
Operator confirmation of agent-drafted text (verbatim, 2026-12-29T16:13:09Z): "Carry all 70 cleared (Recommended)" — covers sha256:be2f61f5da17 — verbatim_sha256 `f0308cd365d405d92f51b9bcec130744a5462a46092a1f4f070be7cf0d605cbd`
Signed by: the operator. Recorded by Claude Code (Opus 5.5) orchestrator session, which does not sign.
