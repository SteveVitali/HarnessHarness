# ADR-0478: LP1 draft publication records are minted from a committed path-only plan; every pin is derived from committed bytes (R8.22)

- **Status:** Proposed — agent-made engineering choices inside R8.22's contract; the records they produce are decided by the operator at GATE-G43
- **Date:** 2026-12-07
- **Ticket:** R8.22 (manifest 369)
- **Requirement ids:** REQ-LB-318 (the five records; owner GATE-G43), REQ-LB-327, REQ-LB-343 (primary, R8.22); REQ-LB-314…316, REQ-LB-330 (the strict legs the drafts meet before the gate; owner R8.9); REQ-LH-011 (drafts after DS-1 and DS-0b)
- **Spec:** `docs/launch-spec.md` §3.4, §7.1 row R8.22; note 49 F13–F17; RC-1, RC-2, RC-7, RC-8, RC-13 (the dated correction notes)
- **Rung (ADR-0024 obligation):** an explicit non-contract note — site publication tooling (Python, stdlib) and gate records; no `hh-embed/1`, kernel or Rust contract change.

## Context

Note 49 F15 asks for draft records "produced by a deterministic `scripts/site/mint-publication.py`" whose bytes the operator signs at GATE-G43 and R8.23 lands unchanged. The drafts must fix the heads' recorded defects (a 120-hex pin, RC-1; the H20-reviewed instead of the committed flag-analysis bytes, RC-13; scan refs that scan no dataset revision, RC-2; the `hf_` wording, RC-8) and pin the dataset head after the GATE-G42 acts (Q-L43, Q-L68). A hand-typed digest is how RC-1 happened (`runs/R6.57.md:101`).

## Decision

1. **A path-only plan.** `docs/build/reports/lp1/2026-12-07-lp1-mint-plan.json` (`hh-site-mint-plan/1`) names, by path only, what each unit's record carries beyond its inputs: pages, the superseded head, scan, review and correction files, the supersession reason, the overlay and the retired ids. It holds no digest.
2. **Everything else is derived.** The tool loads the post-batch input set through the generator's own `packets.load_inputs` with the plan's overlay and `retire` ids applied in memory (a malformed input refuses), and hashes every input, scan ref, review record, correction note and the card from the committed bytes; `inputs_digest` is `publication.record_digest`. RC-1 and RC-13 are therefore corrected by construction.
3. **Batch rules.** Refused when violated: a unit with a chain head supersedes exactly that head, and a superseding unit carries a supersession block while a first record carries none (REQ-LB-318); the plan's revision equals the scan record's revision and the head that scan read (the head after the last dataset act); the card's git blob id equals the scan's `README.md` entry (the card is that revision's README bytes). By construction: both dataset scan references name the plan's scan record (RC-2); the plan names the DS-0b record there, which the readout cites.
4. **One implementation of every check (CC1).** Each draft passes `publication.validate` at its landing path and the strict legs a draft can meet (shape, pin, card-ref, scan-ref; sidecar and readout belong to the landing commit and the signed readout). The claims trace's own lexicon method (`trace.Audit.lexicon`, kit mode: banned, record_banned, docs_banned, site_banned, kit_banned and the REQ-LE-113 planted-fixture rule) runs over every string of every record, together with a REQ-LB-327 rule the lexicon does not carry (a string naming `hf_` must not say credential, compromised or secret) and the home-path hygiene regex (`values._HYGIENE_RE`).
5. **Drafts outside the publication directory.** Drafts live under `docs/build/reports/lp1/drafts/` with their landing file names, so `check-publication.sh` and the public build never see an unsigned record; R8.23 copies the bytes and writes the sidecars (`records.sidecar_text`). Draft bytes are `json.dumps(indent=2, sort_keys=True, ensure_ascii=True)` plus a newline (the indented, ASCII-escaped form of the latest head); `--write` is write-once and refuses the publication directory; `--check` reports drift (`test_mint.py` runs it in the CI site step's battery loop). After the landing commit the tool reads the landed state: the batch's own records are not heads and an overlay already applied to `inputs.json` is not re-applied, so the re-mint still equals the drafts (the battery simulates that landing).
6. **The act lines.** R8.22's `act-executed` lines are appended to the GATE-G42 readout, under the coordinator's `act-frozen` and `act-confirmation` lines (operator rulings 2026-12-07T14:40:03Z), with the `<operator env file>` placeholder kept literally.

## Consequences

- The operator signs record bytes that any later checkout re-mints byte for byte from the plan; a changed input, scan or note shows as drift, never as a silently re-pinned record.
- A plan edit is reviewable as text: the reasons are the only free text in the records.
- A malformed plan, overlay or record refuses with exit 2, never a traceback.
- The tool cannot preview the batch's rendering: removing the three phase-2 fixture ids refuses in the generator until R8.23's REQ-LB-302 change, and the overlay refuses the public profile (REQ-LB-320). The GATE-G43 readout records what was previewed and what was not (an operator question at the R8.22 boundary).

## Alternatives considered

- **Hand-written drafts.** Rejected: the RC-1 class of defect.
- **Copy the heads and patch fields.** Rejected: it would carry the heads' defects and non-launch members (`dataset_flip`, `gate_verbatim`, `notes`) into launch-gated records.
- **Drafts inside `docs/results/publication/`.** Rejected: an unsigned launch-gated record fails the strict readout leg and would change what the public build publishes before the gate.

## Revisit trigger

Reopen when GATE-G47 (LP2) mints its drafts (a second plan), when the publication validator gains a member the plan cannot express, when R8.23's landing commit needs bytes other than the drafts', or when a later commit changes an input or a scan the LP1 plan names (the battery's check leg then reports drift against frozen gate artifacts).
