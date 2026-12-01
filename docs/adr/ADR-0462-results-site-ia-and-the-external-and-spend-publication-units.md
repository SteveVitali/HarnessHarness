# ADR-0462: Results-site IA and the `external` and `spend` publication units — token gates, strict records, reference links, the inputs overlay and deploy verification (R8.9)

- **Status:** Accepted — the site-IA / units ADR AR-06 of the ratified launch spec (canonical v1.0, Q-L74; spec §7.4 row AR-06, projected there as "ADR-0461"); engineering choices R8.9 made inside it. No operator ruling is restated or replaced. **Decision 4 is agent-made and narrows when REQ-LB-314/315 bite the three current pre-launch heads; it is submitted for the operator's explicit acknowledgement (R8.9 PR, run ledger question Q-1) and is re-listed for the GATE-G43 readout.**
- **Date:** 2026-12-01
- **Ticket:** R8.9 (manifest 354, B4-T1 + T2)
- **Requirement ids:** REQ-LB-311, REQ-LB-312, REQ-LB-313, REQ-LB-314, REQ-LB-315, REQ-LB-316, REQ-LB-317, REQ-LB-320, REQ-LB-329, REQ-LB-330, REQ-LB-336, REQ-LB-337, REQ-LB-340, REQ-LH-021, REQ-LH-034; REQ-LB-021 (merged-with REQ-LB-337)
- **Spec:** `docs/launch-spec.md` §3.4 (B4), §3.1 REQ-LB-021, §7.10 REQ-LH-021/034, §7.1 row R8.9, §7.4 row AR-06, Appendix F F-01…F-04, decisions Q-L20, Q-L21, C-01, C-11; design note 49 F1–F8, F14, F18, F19
- **Rung (ADR-0024 obligation):** an explicit non-contract note — results-site generator, validator, checker and tooling decisions; no `hh-embed/1`, kernel or Rust contract changes.

## Context

The launch spec publishes the HF external reference, the gap analysis and the program spend rollup as two new publication units, `external` and `spend` (Q-L20), each released by a launch gate: GATE-G43 (alias LP1) and GATE-G47 (alias LP2; C-11 keeps the aliases out of `PHASE_GATES`). Note 49 found that the validator could not name a non-phase unit, matched gate ids as substrings (a `GATE-G4` would match inside `GATE-G40`), and never read `scan_refs`, `supersession`, the dataset card or the sidecars (F2). Five records carry a 120-hex pin (F3), and no public record's scan refs scan the dataset revision it pins (F4). Three sidecar spellings exist (F6). `manifest.json` restates stale publication state (F7). Any `inputs.json` change refuses every build until its record lands (F1), so a gate cannot be previewed. Nothing verifies a deploy (F8, F18). The external-reference page path was settled as `/external/` (C-01). Outbound HF links need a declared home that is not a fetch origin (Q-L21).

## Decision

1. **Units.** `hhsite/publication.py` accepts `external` and `spend`: the filename grammar is `<unit>-<YYYY-MM-DD>[-flip].json`, `PHASES` lists both, and the unchanged `pages[]` rule now reads "covers `/<unit>/`". `PHASE_GATES` gives each unit `GATE-G43` and `GATE-G47`. Phases 2–4 gain `GATE-G43` (batch 1 re-mints them, REQ-LB-318). Phase-1 gains no gate: it is never re-minted. A record's `phase` member names its unit (Appendix F **F-02**). The changelog and the `/archive/<v>/` markers already render `doc["phase"]`, so a unit record shows by its unit name.
2. **Token gate matching, first.** A gate id matches only as a token in `gate_row`, in the readout and in the manifest-row lookup: not after a letter, digit or hyphen, and not before a letter, a digit or a `.<digit>` suffix (`publication.gate_token_re`). This landed in its own commit, before `GATE-G43`/`GATE-G47` entered `PHASE_GATES` (REQ-LH-034; the contract's Stop clause). The mutation battery `scripts/ci/test-check-publication.sh` proves `GATE-G3X` ≠ `GATE-G3`, `GATE-G40` ≠ `GATE-G4` both ways, `GATE-G4.1` ≠ `GATE-G4`, and a readout naming only `GATE-G40`. Four of its cases fail on the substring validator.
3. **Strict records.** A strict record is the head of a unit's supersession chain or any record whose `gate_row` names a launch gate (`publication.strict_rels`). `check-publication.sh` runs six named legs over each one (`publication.strict_errors`):
   - `shape`: every member named `sha256` or ending in `_sha256`, at any depth, is 64 lowercase hex.
   - `scan-ref`: on a public record, both dataset scan refs resolve to a committed `hh-dataset-scan/1` whose `dataset.revision` equals the record's 40-hex revision.
   - `pin`: every `scan_refs[]` entry and `supersession.review` exists and hashes to its pin.
   - `card-ref`: the same check for `dataset_card_ref`.
   - `sidecar` (launch-gated records only): the sidecar is `<sha>  docs/results/publication/<name>`, matching the record bytes, via `records.sidecar_text`.
   - `readout` (launch-gated records only): the readout's first `Status:` token is `PASSED`, and one row of its records table (a `|` line) lists the record path together with the record's exact file sha256.

   A superseded historical record is not strict. Its defects stay dated corrections (F16).
4. **Pre-launch heads: disclosed, not exempted wholesale.** The legs bind the current heads now, and those heads carry defects that batch 1 repairs: RC-1 (the 120-hex value) and RC-2 (the scan refs) in the R8.2 note. R8.9 also found one defect the note does not list, RC-13 below. A strict violation prints as a `note`, not a failure, only when all of these hold:
   - the record is not launch-gated;
   - the leg is `shape`, `scan-ref`, `pin` or `card-ref`;
   - a dated `*-launch-record-corrections.md` machine block lists the record's exact current sha256 as a `frozen` record of a `correction` entry whose pointers name that exact JSON pointer. The note's `<…>#/ptr` placeholder form binds every record the entry lists.

   For a `pin` or `card-ref` violation, the pinned file must also still hash to the entry's `correct` value: the disclosed defect is the wrong pin, never a later change to the pinned file. Changing the bytes, a different pointer, an unlisted defect, or a changed pinned file fails. The exemption ends when a launch-gated record supersedes the head. The `pin` leg also found that `/scan_refs/5` of the three current heads (and of two historical records) pins `d8d98441e0ee…`. That is the sha the HUMAN-H20 readout lists for the flag analysis it reviewed. The committed analysis hashes to `d8d9844123fa…`, as its own sidecar says, after a display-text elision. R8.9 records this forward as **RC-13** in a successor note, `docs/build/reports/2026-12-01-launch-record-corrections.md` with its sidecar. DF-R8.8-1 already anticipates a successor note. The note modifies no record.
5. **The scan-record interface.** The `scan-ref` leg reads only the schema id and `/dataset/revision` of `hh-dataset-scan/1`. The full codec is R8.21's (CC1), and the leg calls it through `records.SCHEMAS` once it is registered.
6. **`supersession.review`** keeps its committed R6.57 shape `{readout, record, sha256}`, and the `pin` leg reads `record` as its path. A `{path, sha256}` review is read by `path`.
7. **Unit gating and fragments.**
   - `sitepages.UNIT_INPUT_SETS` holds F14 (6)'s sets: `external` = {`ext-hf-ref`, `gap-extract`, `gap-analysis`}; `spend` = {`spend-summary`}.
   - A unit renders live when its set is declared and, in the public profile, a committed record of that unit exists (`units_live`), the phase rule.
   - Fragments are `<section … data-unit="<unit>">` blocks with no nested section. The External-reference panel renders on `/phase-2/` and `/phase-4/`, and the rollup section of the `spend` unit on `/spend/`. While its unit is not live, a fragment renders its typed absent block (`not_yet_available` internally, "publication gate pending" in public, awaiting `hh-external-reference/1` or `hh-spend-summary/1` at GATE-G43).
   - Page-level checks read a page with its fragments removed (`strip_unit_fragments`), so B1's REQ-LB-002 rule exempts other-unit fragments (REQ-LB-312).
   - The availability leg derives unit states from the records and the declared inputs, never from the renderer. It fails a fragment whose state disagrees with its unit, a live `/phase-2/`, `/phase-4/` or `/spend/` page without its fragment, and a unit page in the wrong state.
   - The claims lexicon's `site_required` entries gain an optional `units` list. The new `external_reference` entry carries A2's REQ-LA-110 label and binds `/external/` and every live `external` fragment (REQ-LB-340). The renderer's `EXTERNAL_LABEL` is asserted equal to it.
   - The live renders are minimal: the label, the way to `/external/`, and the publishing record. R8.17 renders the reference and the rollup values.
8. **IA.** `/external/` is the `external` unit's page, labelled "External reference" in the navigation (after Phase 4) and in its heading (REQ-LH-021, C-01). Its URL-map absent tuple awaits `hh-external-reference/1` at GATE-G43. It renders only while live, which in public means only with a record. `/spend/` keeps its path; its phase-1 sections stay on the phase-1 record. Appendix F **F-01** amends REQ-XF-114's URL map for `/external/`, `/how-to-read/`, `/glossary/`, `/404.html` and the unit pages. Of those, R8.9 renders `/external/`; the other three pages land with their owning rows (R8.11, R8.15, R8.19) under this line. **F-03** amends REQ-XC-014: the External reference page presents HF figures as labelled external context, never a replication target or an HH result.
9. **Reference links (Q-L21).** `config/origins.json` declares `reference_links`: the HF board Space, its results bucket pages and the dataset page. `dataset_hosts` gains `hf.co` (the short host serves the same paths). `dataset_origins` stays empty, and the validator refuses it non-empty. One module, `hhsite/origins.py`, holds the matcher for `_public_scan`, the hygiene leg and the no-third-party leg (CC1). A dataset-host mention is allowed only inside a URL that starts with a declared prefix at a `/`, `?`, `#` or end boundary and carries no `.`/`..` path segment (raw or `%2e`). Another path on the host, a bare host, `http://`, a look-alike subdomain, a dot-segment escape, or a dataset-host URL placed in front of a declared one fails.
   **REQ-LB-317** rides the hygiene leg: a 7–40 hex token with a digit within 80 characters after the word "revision" (raw markup or visible text) or in an HF dataset URL's `/tree|/blob|/resolve` segment must prefix a revision some committed record names; a `dataset-scan`/`dataset-card` path or a `docs/results/dataset/` path must be one a record names (`publication.unnamed_dataset_refs`). Reference links never enter `connect-src`; they are not fetch origins (**F-04**, REQ-XF-009/REQ-XF-132).
10. **The inputs overlay (REQ-LB-320).** `build.py --inputs-overlay FILE` reads an `hh-site-inputs-overlay/1` document (`add` / `replace` / `remove` by id; anything else refuses) and applies it in memory, so the committed config is never written.
    - It refuses `--profile public`, `--check`, an `--emit` into the committed site-data directory or a path inside it, and an `--out` at, inside or above that directory (the renderer replaces its `--out` tree).
    - Every page carries the `INTERNAL PREVIEW — inputs overlay sha256:<…>` banner marker that `_public_scan` refuses. A scratch `--emit` writes `INTERNAL-PREVIEW.txt`.
    - The renderer refuses a public preview on its own.
    - Only under a preview is the head pin comparison skipped: the preview shows the input set a gate would decide (F1).
11. **`manifest.json` (REQ-LB-329).** The `phases` map is gone (RC-10's disposition), and `site_files` derives from `project.FILES` plus the two derived files.
12. **Deploy verification (REQ-LB-336).** `scripts/site/verify-deploy.py --commit <merge sha>` works as follows:
    - It builds the public profile in a detached scratch worktree at that commit, which it removes afterwards.
    - It fetches every file from the Pages origin, retrying failing files for up to `--attempts` rounds `--interval` seconds apart.
    - It compares bytes and both `build_mock.tree_sha256` digests, and reads the Pages run through `gh`; when that read fails, the run is recorded as a typed absent.
    - It writes `docs/build/reports/site/<D>-deploy-verify-<sha8>.json` (`hh-site-deploy-verify/1`) plus its sidecar.

    Verdicts and exit codes:
    - `verified` (exit 0) requires zero mismatches and equal tree sha256s.
    - `refused{deploy_mismatch:<n>}` (exit 1): n files differ or are missing. This is never a pass.
    - `inconclusive{pages_unreachable}` (exit 3): only transport failures remain after every retry.

    The codec in `records.py` checks the shape and that the verdict agrees with the counts. Each record states `mode` (`deploy` | `self-test`) and `local_tree` (`built_at_commit` | `supplied`); the codec admits `mode: "deploy"` only with an `https://` base and a tree built at the commit. `--local-tree`, a non-https base and `--no-pages-run` make a run a self-test, which refuses to write without an explicit `--out` outside `docs/build/reports/`, so an offline run can never pose as a deploy attestation. The scratch worktree is removed with `git worktree remove`; a failed removal is reported, never pruned repo-wide. `pages.yml` is unchanged. The recorded acts are VD-1 (R8.27) and VD-2 (CAP8.2), never this row.
13. **ADR number.** The spec projected AR-06 as ADR-0461. R8.8 took that number, so AR-06 is ADR-0462, allocated at landing (REQ-LH-025). Later projections shift; for example, R8.10's plain-language ADR is no longer ADR-0462.

## Consequences

- Batch 1 (R8.22 drafts, GATE-G43 readout, R8.23 landing) has its validator. Draft records must use the root-form sidecar, pin committed bytes everywhere, and name `hh-dataset-scan/1` refs at their revision. The GATE-G43 readout must list each record path with its file sha256 on one line, and it must read `Status: PASSED` before the records land. `--inputs-overlay` gives the readout its internal preview without touching `inputs.json`.
- Until batch 1 lands, `check-publication.sh` prints one `note` per disclosed defect on the current phase-2/3/4 heads. An undisclosed new defect, or any change to those records, fails. `DF-R8.9-1` tracks the discharge at R8.23.
- Every page gains the "External reference" navigation link. The phase-3 page goldens and the all-absent golden manifest were regenerated by their generators. `/phase-2/`, `/phase-4/` and `/spend/` gain one absent fragment each.
- The checker gained no leg: the 15 legs hold. Units live inside `availability` and `labels`; reference links inside `hygiene` and `no-third-party`.

## Alternatives considered

- **Strict legs on launch-gated records only, until batch 1.** Rejected: the spec binds heads, and the RC-13 defect would have stayed invisible. Disclosure by exact bytes and pointer keeps every head under the legs while it stays honest about known defects.
- **Failing the current heads now.** Rejected: every chain PR would be red until R8.23, and the legs exist to make batch 1 safe, not to block the work before it.
- **Recording RC-13 by appending to the R8.2 note.** Rejected: that note is a sidecar-pinned dated record. A successor note is a new dated record, and DF-R8.8-1 names that form.
- **A unit→path map separate from the unit name** (B3's `/reference/`). Rejected per C-01: the existing `pages[]` rule covers `/<unit>/`.
- **Overlay as a complete replacement config.** Rejected: an `add`/`replace`/`remove` diff states exactly what a gate would change, which is the per-unit input diff the GATE-G43 readout needs.
- **Fetching and comparing only the pages.** Rejected: F8 compared the whole tree, including assets, site-data and robots.txt, and so does this verifier.

## Revisit trigger

Revisit when any of these happens:

- R8.21 registers `hh-dataset-scan/1` with a revision member other than `/dataset/revision`;
- R8.17 needs a fragment that nests a section, or a unit fragment on a page other than `/phase-2/`, `/phase-4/` and `/spend/`;
- a corrections note needs a record class other than `frozen` to disclose a head defect;
- GitHub Pages starts serving files outside the built tree, so an orphan file could pass unseen;
- the operator wakes the transcript viewer by declaring a `dataset_origins` entry.
