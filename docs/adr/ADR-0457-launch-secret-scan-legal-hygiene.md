# ADR-0457: Launch secret-scan and legal hygiene — fixture registry, hf_token boundary, receipt prescan, narrowed gitleaks allowlists, TB 2.1 attribution (AR-02)

- **Status:** Accepted — register row AR-02 in the ratified launch spec (canonical v1.0, Q-L74; spec §7.4). The gitleaks narrowing is Q-L55 ("Yes, by ADR, narrowing only", operator "Confirm all", 2026-11-29T22:02Z); the alert posture is Q-L18 ("Enable before launch"; known-fixture alerts closed with recorded dispositions). The engineering forms below are R8.3's.
- **Date:** 2026-11-30
- **Ticket:** R8.3 (manifest 348, E1 hygiene)
- **Requirement ids:** REQ-LE-004, REQ-LE-006, REQ-LE-011, REQ-LE-015, REQ-LE-017, REQ-LE-018
- **Spec:** `docs/launch-spec.md` §6.1, §7.1 row R8.3, §7.2.2 row 348, §7.4 row AR-02, §7.6.1 (RI-04, RI-05, RI-10); note 55 F1–F7, F13 (`docs/research/55_security-legal-preflight.md`)
- **Rung (ADR-0024 obligation):** C0 for the `hharness-secrets` detector change and
  the `hh-archive-upload/2` codec (Stage-1 pattern set; receipt codec in `hharness-runner`);
  an explicit non-contract note for the gitleaks configuration, the third-party notices
  generator and the terms record, which are repository and publication hygiene, not
  kernel contracts.

## Context

Note 55 (launch research row E1) established that the `hf_` value that reached the public
HF dataset is a planted Terminal-Bench 2.1 `sanitize-git-repo` fixture, not a credential
(F1, F2). The same task plants HF, GitHub and AWS fakes, and HH's task material, run roots
and archives copy them verbatim (F3, F4, F7). A secret scan over that material therefore
reports provider-shaped strings that are public fixtures, and nothing in the repository
could say so without weakening a scanner. The note also found five gaps:

1. `hh-secret-scan`'s `hf_token` row missed 5 of the 34 occurrences in the p4c record. They
   followed `\n` inside an escaped JSON string: `n` is an identifier byte, and the left
   boundary refused it (F2).
2. The upload receipts record the `hf upload` argv but no prescan result per member, so a
   reader cannot tell what the prescan saw (F7, OQ-E1-6).
3. Two `.gitleaks.toml` allowlists are broad. The harvest-log entry is path plus rule only,
   so any `generic-api-key` match in a harvest log was silent, including six AWS-fixture
   echoes. The p4c `order_key` entry has path and match format but no commit scope (F5).
4. 1,076 tracked harvest files are byte-identical TB 2.1 task files, and nothing attributes
   them. `THIRD_PARTY_NOTICES.md` is generated from Cargo only (F13).
5. The publication terms (Anthropic, Ollama, Hugging Face) were read but not recorded where
   the site's About page can cite them (F8, F10, F11).

## Decision

1. **Benchmark-fixture registry.** `scripts/secret-scan/benchmark-fixtures.json`
   (`hh-benchmark-fixture-registry/1`) lists each known planted fixture by sha256, length
   and detector of its exact bytes, with its upstream locator (repo, commit, path, name),
   derivation, reason and evidence, and never by value. Its home is
   `hharness_secrets::fixtures` (CC1): a closed codec that also sweeps the document's own
   text with the standard detector set and refuses any hit, plus `registry_scan`. A
   `pattern` hit is dispositioned only by a row with the same detector, length and digest.
   A same-shape value with another digest is still a leak. A known-value, encoded or canary
   hit is never a fixture: a mask-set value is the operator's real secret. A row is data,
   never a prefix, glob or regex. `hh-secret-scan scan --fixture-registry FILE` prints
   `<file>: pattern <name> fixture:<row-id>` for a dispositioned hit and exits 0 when no
   other hit remains. Without the flag its behaviour is unchanged. Rows whose detector is
   `gitleaks:<rule>` record a disposition another scanner needs; the scanner does not
   consult them. Rows are added by dated append. The initial eight rows are the five TB 2.1
   `FAKE_*` values and three derived forms of `FAKE_HUGGINGFACE_TOKEN_2` (two byte prefixes
   and the case-folded copy). R8.3 re-derived every digest from the raw upstream file at
   `12b75656`.
2. **`hf_token` dated amendment.** `SecretPattern` gains a `boundary` field. Every row keeps
   `Boundary::Identifier` except `hf_token`, which takes `Boundary::IdentifierOrJsonEscape`
   (dated row comment, 2026-11-30). Under that rule a prefix may also follow the end of a
   JSON string escape: `\b \f \n \r \t` or `\uXXXX`. Any backslash run before the escape
   letter counts, because double-encoded JSON writes `\\n`, and a scanner prefers the false
   positive to the miss. The regression pin `json_escape_before_hf_prefix_pin_2026_11_30`
   reproduces the F2 miss with a synthetic value. The `xhf_…` negative still holds.
3. **Per-member prescan in receipts.** The upload receipt codec moves to
   `hh-archive-upload/2`. Each member of an `upload` receipt carries `prescan` with one of
   three outcomes:
   - `clean`: zero counts.
   - `dispositioned`: `detector_counts`, plus `dispositions[{row: FX-…, count}]` covering
     every hit, and `registry_sha256` pinning the registry.
   - `skipped(binary)`: no counts; never recorded as clean.

   A member without a prescan refuses the receipt. `/2` also admits the provenance members
   `scripts/hf-upload.sh` has always written (`recorded_at`, `ticket`, `phase`, `recipe`),
   which the `/1` codec refused. `scripts/hf-upload.sh` passes the registry to its prescan
   and writes `/2` receipts. A missing registry refuses
   (`Refused{fixture_registry.absent:…}`), as does a prescan or receipt-assembly failure
   (`prescan_record`, `receipt.prescan_missing`). A scanner usage or IO error is now
   `Refused{prescan_error:…}`, no longer mislabelled `live_credential`. A binary member
   still refuses; the script never uploads unscanned bytes. Committed `/1` receipts are
   frozen historical records, and the `/2` codec does not validate them.
4. **gitleaks narrowing (narrowing only).** The harvest-log allowlist keeps its rule and
   paths and adds `regexTarget = "match"` with the boot-key format `^key: [0-9a-f]{40}'$`.
   The six AWS-fixture echoes it also absorbed move to a new entry. That entry is scoped to
   the introducing commit `5a7c936f`, the one file `fp-w4xv/journald.log` and the existing
   fixture match format. Both entries are subsets of the old one. The p4c `order_key`
   allowlist gains `commits` (the introducing commits `43b73b16`, `71db2afb`). No entry was
   widened or added outside that split. The full-history scan with the narrowed config alone, over every ref the
   repository publishes (origin branches, tags, HEAD), is rc 0 (recorded in
   `docs/build/runs/R8.3.md`). CI's full-history job unions the default
   branch's config with the head's, so the narrowing takes effect there once this lands on
   the default branch.
5. **TB 2.1 attribution through the generator.** `scripts/third-party-data.json`
   (`hh-third-party-data/1`) is the committed, hand-authored data-admissions input.
   `scripts/gen-third-party-notices.sh` renders a "Vendored third-party data (non-Cargo)"
   section from it: name, upstream URL, commit `12b75656`, Apache-2.0 with a pointer to the
   licence text, vendored path globs, "unmodified copies", and the canary notice. Its
   `--check` mode fails on drift. Each glob must match tracked files, and that check runs as
   `--check-data` (cargo-free) in the every-head CI self-test step, because the globs name
   tracked build-memory paths. `scripts/ci/test-gen-third-party-notices.sh` proves that
   removing the row is a drift failure. `THIRD_PARTY_NOTICES.md` is never hand-edited.
6. **The terms record.** `docs/results/terms-record.json` (`hh-terms-record/1`) is
   registered in the one Python codec home `scripts/site/hhsite/records.py`. Each of the six
   REQ-LE-017 documents has its URL, its effective or updated date (verbatim), dated
   retrievals (note 55's and R8.3's re-read), and a neutral reading. The codec refuses a
   record whose latest retrieval observed different date wording than the entry carries: an
   unabsorbed material update cannot reach a page. Retrievals are append-only. The About page
   (R8.15) cites the record.
7. **Push-protection posture (Q-L18).** When GitHub secret scanning and push protection are
   enabled (R8.27 under GATE-G44), alerts on registered fixtures are closed citing their
   registry row ids. Alerts on the R6.55 dead replay tokens are closed citing the 2026-11-23
   ruling and the `.gitleaks.toml` entry. Any other alert is a real finding. This ADR
   records the posture only; enabling the settings is not this ticket's act.

## Consequences

- Scans over task-derived material can pass on known fixtures without any scanner losing
  recall, and every disposition names a registry row that cites its upstream source.
- `hf_token` now matches more text: an `hf_` identifier after a JSON escape, such as a
  library identifier in escaped output, is a hit. Existing redaction and leak scans may
  therefore report slightly more. Callers that see such a hit register it (if it is a
  fixture) or treat it as a finding.
- A `/1`-only consumer of upload receipts must read `/2`; no such consumer exists in the
  tree (`check-hf-upload.sh` asserts `/2`).
- The Rust codec still admits only `visibility: private`, while `hf-upload.sh` admits a
  public target with a cited release record and writes `visibility: public` receipts. This
  divergence predates this ADR and is left as is. A public-target receipt (R8.21's DS-1)
  will not validate through `validate_upload_receipt` until its owner extends the codec
  with the release citation.
- `skipped(binary)` is a codec outcome with no producer in the upload kit: `hf-upload.sh`
  refuses a member the text scanner cannot read (`prescan_error`) instead of uploading it
  unscanned. The outcome exists for other records of archive members (e.g. a dataset scan,
  REQ-LE-005) and for a future binary-member policy.
- In a `dispositioned` prescan every counted detector must be `pattern:<registered name>`.
  A known-value hit can never be recorded as dispositioned. The row-id grammar has one
  home, `hharness_secrets::fixtures::is_row_id`.
- Residuals, recorded and not built here:
  - The Rust `pre_upload_scan` (`hh-runner`) does not consult the registry. Only the
    shell kit (`hf-upload.sh`, the operator path) dispositions fixtures.
  - A receipt pins the registry by `registry_sha256`, not by path.
  - The JSON-escape boundary does not cover ANSI colour escapes (`\u001b[32mhf_…`).
- The notices generator now reads `git ls-files`; a sparse or blob-less clone still lists
  every tracked path, so the glob check holds there.

## Alternatives considered

- **Allowlist fixtures by pattern or path** (gitleaks-style). Rejected: REQ-LE-004 forbids
  pattern widening, and a path allowlist would hide a real credential that later lands in the
  same file.
- **Store fixture values (or a prefix) in the registry.** Rejected: RI-10. Digest plus
  length is enough for exact-match disposition, and the registry stays safe to publish.
- **Amend every pattern row's boundary at once.** Rejected for this ticket. REQ-LE-006 names
  `hf_token`, and each row's amendment should carry its own dated pin. The
  `json_escape_boundary_is_scoped_to_its_dated_rows` test makes the scope explicit.
- **Keep `hh-archive-upload/1` and add the member.** Rejected: the receipt's shape changes
  (a required member), and a version bump marks pre-REQ-LE-018 receipts unambiguously.
- **Hand-written NOTICE file.** Rejected: RI-04. A generator with a drift check is the
  project's convention for `THIRD_PARTY_NOTICES.md`.

## Revisit trigger

Reopen when any of these happens:

- A registry row is needed for a value that is not an exact upstream fixture (a variant
  family or encoded form). That would turn the registry into a pattern and needs a new
  decision.
- A second pattern row needs the JSON-escape boundary, or a scan of recorded output misses
  a token after an ANSI colour escape.
- A Rust caller of `pre_upload_scan` must disposition fixtures.
- An upload consumer needs public-target receipts validated in Rust.
- A full-history gitleaks run on the launch commit (REQ-LE-003, R8.32) reports a finding in
  a narrowed class.
