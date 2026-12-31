# `docs/results/publication/` — `hh-site-publication/1` records

Append-only publication records for the results site (design/39 F10,
REQ-XF-128/129, REQ-XH-018). The directory holds the committed records
of every published phase (phase 1 under GATE-G22; phases 2–4 under GATE-G31,
the phase-4 second pass under GATE-G38 and its completion window under
GATE-G39). Each unit's operative record is the head of its supersession
chain; superseded records stay as committed. `bash scripts/check-publication.sh`
validates them (corrected by R8.8, REQ-LB-022).

**Publication units (R8.9, ADR-0462).** Besides `phase-1` … `phase-4`, two
units publish: `external` (the External reference page `/external/` and
the External-reference panels on `/phase-2/` and `/phase-4/`) and `spend`
(the program spend rollup on `/spend/`). Both are released only by the
launch gates GATE-G43 (batch 1, alias LP1) and GATE-G47 (batch 2, alias
LP2), and `external` also by GATE-G54 (Round 9); phases 2–4 may also be re-minted under GATE-G43, and phase-2 under GATE-G54
(Round 9); phase-1 is never
re-minted. A record's `phase` member names its unit (Appendix F F-02).

## Record schema — `hh-site-publication/1`

One JSON object per file, named `<unit>-<YYYY-MM-DD>.json`, or `<unit>-<YYYY-MM-DD>-flip.json`
for a superseding HUMAN-H17 visibility-flip record (CAP6.2 / DF-CAP6.1-5):

| Field | Rule |
|---|---|
| `schema` | `"hh-site-publication/1"` |
| `phase` | the unit: `phase-1` … `phase-4`, `external` or `spend`; must match the filename prefix |
| `pages` | URL prefixes the record publishes; must cover `/<unit>/` (or `/` for the home readings) |
| `inputs` | `[{path, sha256}]` — the phase's exact input set, one entry per named generator input for that phase |
| `inputs_digest` | `sha256:` + sha256 over the canonical inputs list (sorted keys, compact separators — the same construction as `hh-site-data/1` provenance) |
| `gate_row` | the manifest gate row id authorizing the publish: `GATE-G22` (phase-1), `GATE-G31` (first pass — phases 2–4), `GATE-G38` (phase-4 second pass), `GATE-G39` (phase-4 completion window), `GATE-G43` (batch 1: phases 2–4, `external`, `spend`), `GATE-G47` (batch 2: `external`, `spend`), `GATE-G54` (Round 9: phase-2, `external`) — a unit without a manifest gate cannot publish. Gate ids match as **tokens**: `GATE-G4` never inside `GATE-G40` (REQ-LB-313) |
| `readout` | repo-relative path of the gate readout under `docs/build/`; the file must exist and name the gate (as a token). The operator's decision lives there — never copied into the record |
| `labels` | `{evidence_class, outside_verified: false}` — `outside_verified` stays `false` until a graduation record exists |
| `dataset` | `{visibility, revision, secret_scan_ref, contamination_scan_ref}` — while `private`, the three refs are `null`; `public` requires all three plus a superseding record (HUMAN-H17) |
| `recorded_at` | Ordinary record: exact filename date. A `-flip` record: string beginning with that date, retaining its flip-act annotation |
| `supersedes` | Optional for ordinary records, required for `-flip`; full publication path or basename of the earlier same-unit record. Basenames resolve inside this directory and use the same canonical identity in the archive graph |
| `scan_refs`, `supersession`, `dataset_card_ref` | Optional pins (`{path, sha256}`; `supersession.review` is `{readout, record, sha256}`) — checked on strict records (below) |

Example (illustrative shape; the committed records above are the real ones):

```json
{
  "schema": "hh-site-publication/1",
  "phase": "phase-1",
  "pages": ["/", "/phase-1/"],
  "inputs": [{"path": "docs/build/reports/<packet>.json", "sha256": "…"}],
  "inputs_digest": "sha256:…",
  "gate_row": "286_GATE-G22__pub-p1",
  "readout": "docs/build/readouts/GATE-G22.md",
  "labels": {"evidence_class": "recorded execution",
             "outside_verified": false},
  "dataset": {"visibility": "private", "revision": null,
              "secret_scan_ref": null, "contamination_scan_ref": null},
  "recorded_at": "2026-11-08"
}
```

## Strict records (R8.9 — REQ-LB-314…316, REQ-LB-330)

The head of every unit's chain and every record whose `gate_row` names a
launch gate (GATE-G43, GATE-G47, GATE-G54) is **strict**. `check-publication.sh`
runs six named legs over it:

| Leg | Rule |
|---|---|
| `shape` | every member named `sha256` or ending `_sha256` is 64 lowercase hex |
| `scan-ref` | public records: `secret_scan_ref` and `contamination_scan_ref` resolve to a committed `hh-dataset-scan/1` whose `dataset.revision` equals the record's |
| `pin` | every `scan_refs[]` entry and `supersession.review` exists and hashes to its pin |
| `card-ref` | `dataset_card_ref` exists and hashes to its pin |
| `sidecar` | launch-gated records: `<name>.json.sha256` reads `<sha>  docs/results/publication/<name>.json` (the repository-root form) and matches the record bytes |
| `readout` | launch-gated records: the readout's `Status:` line is `PASSED` and one row of its records table lists the record path with its exact file sha256 |

Historical sidecars are never renamed or added (REQ-LB-330); superseded
records are not strict — their defects are dated corrections. Until batch
1 supersedes them, the current phase-2/3/4 heads' known defects print as
`note` lines: a violation is a note only when a dated
`docs/build/reports/*-launch-record-corrections.md` machine block lists
that record's exact bytes and that pointer (RC-1, RC-2, RC-13) — for a
`pin`/`card-ref` violation, only while the pinned file still hashes to the
entry's correct value — never for a launch-gated record (`DF-R8.9-1`).

## Semantics

- **Append-only.** Records are never edited or deleted; a correction is
  a new record naming its predecessor in `supersedes`.
- **Pin, don't launder.** A record pins *exactly* the input set it
  published. If a named packet's current bytes no longer match the
  pinned sha256, the public build **refuses** — it never re-pins the
  changed bytes silently (REQ-XF-129). Republishing drifted inputs is a
  new record, a new operator gate.
- **Derived surfaces.** Changelog entries and `/archive/<version>/`
  markers render deterministically from the record set
  (REQ-XF-140); superseded versions stay reachable and marked.
- **Verification** is the generator's `run_check` over the pinned
  packets plus the site checker — the record does not restate expected
  values.
- **Validate** with `bash scripts/check-publication.sh`; the checklist
  for an operator publish is [`CHECKLIST.md`](CHECKLIST.md).
- **Preview, don't change.** An input-set change refuses every build until
  its record lands (note 49 F1); preview one with
  `python3 scripts/site/build.py --inputs-overlay <hh-site-inputs-overlay/1 file> --out <dir>`
  — internal only, every page marked INTERNAL PREVIEW, refused with
  `--profile public`, `--check`, an `--emit` into the committed
  site-data directory and an `--out` at, inside or above it (REQ-LB-320).
- **Verify the deploy.** After a merge deploys, an agent runs
  `python3 scripts/site/verify-deploy.py --commit <merge sha>` and commits
  its `hh-site-deploy-verify/1` record; a mismatch is
  `refused{deploy_mismatch:<n>}`, never a pass (REQ-LB-336).

## Hash-bound input relocations

A dated `hh-site-publication-relocations/1` manifest under `relocations/`
may resolve the recorded `reports/compute/` to `reports/l1/` move for exact
pin comparison. This policy extension requires operator review of the exact
manifest and implementation; it is not a new publication gate. Existing
CAP6.2 metadata formats remain authoritative: no second filename/date
correction system is introduced.

Each entry names an immutable original publication record by full path and
SHA-256, and lists exact same-name old/new input paths and the original pin
hash. That hash, the manifest hash and actual destination bytes must agree;
if the old file is present, its bytes must also be identical. The original
input digest is validated before comparison, and the unchanged exact pin
predicate still checks every current input and hash. Original record files,
signed references, dates, archive versions and archived input pins stay
unchanged. No gate, dataset, evidence class, measurement or pin hash can be
changed through this manifest.

Unsupported fields, duplicate JSON keys/targets/mappings, missing files,
wrong hashes, changed bytes and arbitrary path substitutions fail closed.
Other relocation kinds are unsupported. The original publication validator
continues to check filename/date, gate, readout, dataset, labels and predecessor
existence/phase. Basename predecessors are qualified for the archive graph,
using the same identity already accepted by that validator.

**Enforcement boundary:** runtime checks bind original record/packet bytes to
the reviewed manifest, but do not attest operator approval or enforce the
manifest's own Git history. The current external build-memory history guard
does not cover `docs/results/publication/`, and this repository has no history
policy extending it to relocation manifests. Their append-only handling
remains an operator/review requirement, not an automatically enforced history
gate. New corrections must not silently rewrite existing manifests or signed
records.

Run `python3 scripts/site/tests/test_publication_relocations.py` for positive,
rejection and actual-public-render checks. CI runs it alongside the unchanged
site mutation battery. Synthetic passes do not close the real-data coverage
deferral in the build ledger.
