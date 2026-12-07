# ADR-0479: REQ-XH-105's ruled status is read from a committed ruling source; the card correction is uploaded by DS-4 under a GATE-G42 dated append (R8.22a)

- **Status:** Proposed — agent-made engineering choices inside R8.22a's contract (run-time insert 369a); the corrected card and the re-minted drafts are decided by the operator at GATE-G43, the upload act DS-4 by its own per-act confirmation
- **Date:** 2026-12-07
- **Ticket:** R8.22a (manifest 369a)
- **Requirement ids:** REQ-LB-331, REQ-LB-332 (with REQ-LB-016, REQ-LE-012), REQ-LB-333, REQ-LB-335, REQ-LE-007 (owner R8.21); REQ-LB-318, REQ-LB-321, REQ-LB-343 (owner R8.22); REQ-LD-150 (owner R8.1); REQ-LH-033. DF-R8.22-1.
- **Spec:** `docs/launch-spec.md` §3.4, §6.1, §7.10; rulings GATE DECISIONS 2026-12-04T21:15:07Z (GATE-G42 item 1 "Removal (Recommended)"), 2026-12-07T14:40:03Z, 2026-12-07T17:58:55Z, 2026-12-07T18:51:55Z
- **Rung (ADR-0024 obligation):** an explicit non-contract note — dataset tooling (Python, stdlib), its codec in `scripts/site/hhsite/records.py` and gate records; no `hh-embed/1`, kernel or Rust contract change.

## Context

`scripts/dataset-scan.py` wrote `roles.req_xh_105: pending_ruling` as a constant, so the DS-0b scan of the dataset after DS-3 still read `pending_ruling`, and the card uploaded by DS-1 still stated it (DF-R8.22-1). The card lint requires a card's status line to equal the cited scan record's status, so a corrected card needs a scan record that carries the ruled status. A card cannot cite a scan of the revision that holds the card itself (its own bytes would be circular), so the corrected card cites a new scan of R2, the revision it replaces the card of. The codec already admitted `removal{…}` with the characters `[A-Za-z0-9_.:#/ -]`, which cannot hold the operator's words.

## Decision

1. **One committed ruling source.** `docs/build/reports/dataset-acts/2026-12-07-req-xh-105-ruling.json`, schema `hh-dataset-ruling/1` (codec in `records.py`, next to `hh-dataset-scan/1`; a REQ-LH-009 producer schema). Members: `ruling` (`removal` or `deviation`), `gate`, `decided_at`, `readout`, `verbatim` (the operator's words), `verbatim_sha256`, `roles`, and for a removal `executed_by` = the DS-3 receipt `{path, sha256, path_list_sha256}`. Canonical bytes with a sidecar, like every producer record.
2. **The status is derived, never typed.** The scanner globs `docs/build/reports/dataset-acts/*-req-xh-105-ruling.json`. No source keeps `pending_ruling`, so DS-0 and DS-0b stay valid byte for byte. More than one source, a source that is not committed as read (tracked and equal to HEAD), a codec failure, a non-canonical byte, a `verbatim_sha256` that is not the sha256 of the words, a role outside REQ-XH-105's two, or an `executed_by` receipt whose bytes or path list do not recompute refuses. The value is `<ruling>{<gate> <decided_at>}`, here `removal{GATE-G42 2026-12-04T21:15:07Z}`; the words stay in the source.
3. **The pin.** A scan record pins the source in the new optional codec member `roles.ruling` = `{path, sha256}`. `--check` (and the scan before it writes) requires a ruled status to carry the pin, the pin to match the file, and the status to equal the source's.
4. **Removal is enforced.** Under a removal, a scan whose tree counts a removed role above 0 refuses before any fetch, and `--check` refuses such a record. It is never recorded as compliant.
5. **Scan names.** DS-0c is the pre-act rescan of R2 with the DS-0b record as its base, written to `docs/build/reports/archive/2026-12-07-ruled-dataset-scan-18191dc1.json` (a name distinct from DS-0b's that still ends `-dataset-scan-<rev8>.json`). DS-0d is the delta scan of R3, the head after DS-4, with DS-0c as its base, at `docs/build/reports/archive/<D>-dataset-scan-<R3[:8]>.json`. Neither is an act.
6. **Act placement.** DS-4 (upload the corrected card as `README.md`) and its rollback DS-4R (re-upload the 2026-12-04 card bytes) are defined in one dated append to `docs/build/readouts/GATE-G42.md`, the owning readout of dataset acts (REQ-LD-150, REQ-LB-333), confirmed by the operator ruling "Dated append to GATE-G42 (Recommended)" (GATE DECISIONS 2026-12-07T18:51:55Z). The append says that the acts are new, that their authority is the per-act confirmation row recorded inside R8.22a, and that GATE-G42's `PASSED` status is only what `hf-upload.sh` reads. `hf-upload.sh` and the guard's act grammar are unchanged. The GATE-G43 append cites these lines and carries no act-grammar line.
7. **The mint battery follows the landed plan.** `scripts/site/tests/test_mint.py` targets R8.22a's plan and `docs/build/reports/lp1/drafts-r8.22a/`, takes the draft names from the plan's `recorded_at`, and gains a leg that the plan's scan carries a pinned ruled status and the card states it. R8.22's plan and `drafts/` stay as records of what GATE-G43 first presented and are no longer battery-checked.

## Consequences

- A later ruling (for example a deviation at another gate) is a new source file plus the removal of none: two sources refuse, so a second ruling needs a recorded decision on which one stands.
- The scanner now reads git state when a source exists; a scan from an uncommitted source refuses rather than recording a status nobody committed.
- DS-0c re-reads R2 with every file carried from DS-0b, so it adds no new detector evidence; it exists so the corrected card cites a scan of the base revision that carries the ruled status (REQ-LB-331).
- R8.22's plan would refuse after R8.23 lands the R8.22a drafts; that is why the battery moves.

## Alternatives considered

- **A `--ruling` command-line flag.** Rejected: the status would depend on what the operator of the scan typed, and DS-0d's command (frozen in the contract) names no flag.
- **The operator's words inside the status value.** Rejected: the codec's brace alphabet cannot hold them, and widening it widens every scan record's status.
- **Editing DS-0b's status.** Rejected: DS-0b is a committed record (RI-05), and its procedure pin binds the scanner version that wrote it.
- **Act lines in GATE-G43, a ticket readout or a new act gate.** Rejected in the insert's planning record (`docs/build/planning/2026-12-07_G43-insert-review.md` § Act placement): each needs a weaker `hf-upload.sh` rule or a new gate row.

## Revisit trigger

Reopen when a second REQ-XH-105 ruling is recorded, when GATE-G46's DS-2 needs a ruled status of its own, or when the guard's act grammar gains a placement rule for acts added to a passed readout.
