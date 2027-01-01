# ADR-0519: The Round-9 publication gate — its two units, the signed block of the write-up, three more landing paths, and a rehearsal before the signature

- **Status:** Accepted 2026-12-31T21:55:15Z (GATE-G55 item 11; dated note before the Revisit trigger) — was: Proposed — carries out the operator rulings of GATE DECISIONS 2026-12-30T01:24:26Z ("Leave the write-up as signed (Recommended)"; "Yes, all three (Recommended)"). The rest is agent-made engineering inside R9.18's contract.
- **Date:** 2026-12-30
- **Ticket:** R9.18 (manifest 411b), contract 411's deliverables 4–7 under the split ruling (LEDGER GATE DECISIONS 2026-12-29T23:52:11Z)
- **Requirement ids:** none owned. Cited: REQ-LB-301, REQ-LB-302, REQ-LB-311, REQ-LB-315, REQ-LB-316, REQ-LB-319, REQ-LB-320, REQ-LB-321, REQ-LB-343, REQ-LC-258, RI-01, RI-03.
- **Spec:** launch spec §3.4, §7.6; contracts `docs/tickets/411b_R9.18__round9-drafts-g54-readout.md` and `docs/tickets/418_GATE-G54__publication.md`; ADR-0472 (generated result blocks), ADR-0481 (the landing rehearsal) and ADR-0503 (landing order, listed paths), all cited and unchanged; ADR-0512 (the one status reader); ADR-0517 and ADR-0518 (the inputs and sentences).
- **Rung (ADR-0024 obligation):** an explicit non-contract note. This is results-site, claims-check and test tooling (Python and shell, stdlib). It makes no `hh-embed/1`, kernel or schema-export change.

## Context

Round 9 publishes only through GATE-G54 and R9.11. Three things stood in the way. The mint refused a plan, a gate and a readout it did not know. The phase-2 inputs make block `p2-fp` export `cmp.detail.integrity@2`, while two reader docs hold that block with `@1`, one of them the signed first-results write-up. And marker 418 item 3 puts the rehearsal's result in the readout, but the tool refuses while that readout is PENDING.

## Decision

1. **The gate and its units.** GATE-G54 joins `publication.PHASE_GATES` for `external` and phase-2, and `LAUNCH_GATES`, so its records are strict. It does not join `spend`: Round 9 bills nothing, and a `spend` record that names it is refused. The Round-9 plan is appended to `packets.LANDING_PLANS`.
2. **The frozen-block rule.** `docblocks.FROZEN` names one block, `p2-fp` of `docs/results/2026-12-16-first-results.md`, with the sha256 of its text from the begin marker through the end marker (`e2535cf09ff3dd129f52c659fb4509fd238c4b663c36de36d4a012fba0e88c24`). The block passes only while its bytes match. It is never compared with the export and never rewritten; a removed or repeated marker is a failure. Every other block of the file keeps the export check.
   - Four callers obey this one rule: `build.py --check`, `build.py --result-blocks`, the `results` leg of `scripts/readerdocs.py`, and `trace.py` `generated`.
   - The claims trace renders a frozen line's registered template directly from the block's inputs, because after the landing no block selects `cmp.detail.integrity@1`. That version stays in `sentences.json`, unedited.
   - Claim CL-08 lists both versions from this row on, so the trace holds before and after the landing.
3. **Three more listed paths, each limited to its ruled content.** `LISTED_PATHS` is now five.
   - `docs/status.md`: `block_edits` rewrites its `p2-fp` block from the landed export. A landing that would change any other block of any reader doc refuses.
   - `docs/results/publication/README.md` and `CHECKLIST.md`: `text_edits` applies `<recorded_at>-listed-edits.json`, which sits beside the plan and its drafts. An edit must only insert words that name the batch's gate, into an old text found exactly once. The file is required; a batch with no such edit commits an empty list.
4. **A pre-gate rehearsal.** `rehearse-landing.py --pre-gate` rewrites the readout's status token in the scratch clone only, inside `rehearse()`, before `land()`.
   - It refuses unless the committed readout reads PENDING, has no Signature block, and no GATE DECISIONS row passes the gate.
   - It adds no parameter to `land`, `readme_row`, the mint, `publication.py` or `gate_status.py`, no environment variable and no second status reader.
   - The rewritten status is a clone commit of its own, so the change set's own paths stay readable. Every line about the status, the printed README rows, the last line and both commit messages say "simulated; the gate is PENDING".
   - `--keep-trees DIR` copies the two hashed trees outside the repository, with a marker file beside them, so the scanned tree is the hashed one.
   - No workflow or shell script passes the flag, and a test holds that.
   - It is not a signature. Without the flag a PENDING readout is still refused.

## Consequences

- The site and `docs/status.md` will show the new integrity sentence, and the write-up will keep the signed one. Both trace to CL-08.
- `scripts/ci/landing-state.py` brings a seeded test tree to the state before or after the newest batch's landing, so the batteries test both states at every commit.
- A later batch whose landing changes another reader-doc block refuses until a ruling adds it.
- An addendum elsewhere in the write-up is still possible; only the one block is pinned.

## Alternatives considered

- Regenerating the write-up's block: refused by the operator.
- Exempting the whole write-up from the export check: other blocks could then drift unseen.
- Keeping `@1` selected for the write-up through a second block id: it would add a second export of one result.
- A status parameter on `land` or an environment variable: either could reach a real landing.
- Rehearsing only after the signature, as at LP1 and LP2: the readout could not carry the result marker 418 asks for.

> Status note, 2026-12-31T21:55:15Z (GATE-G55; coordinator records the operator's ruling). This ADR is Accepted: GATE-G55 item 11 (operator verbatim "Accept all eight (Recommended)", Claude Code orchestrator session, structured-question dialog, received 2026-12-31T21:36:46Z; LEDGER GATE DECISIONS 2026-12-31T21:36:46Z). Nothing above is changed except the lead of the Status line.

## Revisit trigger

GATE-G54 refuses a unit, or R9.11's landing needs a path outside the five; or the operator rules that the write-up's block may change; or a later batch needs a second frozen block.
