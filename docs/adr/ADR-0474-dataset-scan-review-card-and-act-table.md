# ADR-0474: The dataset scan, its hit classes and review, the card lint and the dataset act table (R8.21)

- **Status:** Proposed — agent-made engineering inside what the launch spec (canonical v1.0, Q-L74) fixed for R8.21, plus three operator rulings recorded in GATE DECISIONS at 2026-12-04T17:51:48Z. Submitted for the operator's acknowledgement at GATE-G42.
- **Date:** 2026-12-04
- **Ticket:** R8.21 (manifest 367, dataset scan, card v2 and act table; B4-T6)
- **Requirement ids:** REQ-LB-331, 332, 333, 334, 335; REQ-LE-007, 009; merged aliases REQ-LB-016, REQ-LE-005, REQ-LE-012
- **Spec:** `docs/launch-spec.md` §3.4 (REQ-LB-331…335), §6.1 (REQ-LE-005, 007, 009, 012), §7.3.1 (GATE-G42); note 55 F3, F7, F8, F9, F11; note 49 F9, F10, F17
- **Rung (ADR-0024 obligation):** an explicit non-contract note: Python build tooling (stdlib), one Python codec pair, the upload kit's shell and one `hh-runner` library validator (`validate_upload_receipt`); no `hh-embed/1`, kernel or ledger contract change.

## Context

The spec fixes the scan (read-only, at a pinned revision, every member, the canonical `hh-secret-scan`, every hit dispositioned, binary members counted as skipped), the card's content and the GATE-G42 act order. It does not fix how hits the fixture registry cannot name are reported, how the scan stays within the low-disk rulings, how a card is checked, or how the upload kit's new acts are bounded. DS-0 found 37,279 hits that no registry row names, against GATE-G42's evidence line `unregistered_hits: 0`. The operator ruled "Review, then gate (Recommended)": review the 176 `openai_key` hits and the 96 private-key headers, classify each with evidence and never a value, keep the detectors and the registry as they are (REQ-LE-004), and rule on the threshold at the gate.

## Decision

1. **One streaming producer.** `scripts/dataset-scan.py` writes `hh-dataset-scan/1`. It enumerates the tree API, GETs each file anonymously, checks each file's bytes against the tree's LFS sha256 or git blob id, walks tar members and gzip/zstd layers, and passes every UTF-8 member through `hh-secret-scan scan --fixture-registry`. A non-UTF-8 member counts as `skipped_binary`. At most one large file is on disk at a time, and the scan stops before a download would leave less than 3 GiB free (operator rulings 2026-12-04T03:19:06Z and 03:24:10Z). The codec lives in `hhsite/records.py` beside the other producer codecs (CC1; split review SR-03). `--check` re-derives the sums, the tree listing digest, the role path-list digests and the procedure pin, and runs the repository leg of REQ-LE-009.
2. **Unregistered hits keep their canonical count; a content-free class is attached.** For the PEM, `hf_` and AWS detectors the producer recomputes each occurrence's class from the bytes: `pem_private_key_header`, `pem_non_private_header`, `pem_non_header_text`, `pem_bare_prefix`, `hf_fixture_prefix`, `hf_fixture_case_variant`, `hf_identifier_shape`, `hf_alnum_shape` and `aws_documented_example`. If the recomputed count differs from the scanner's count, the hits read `unclassified`. The record carries no matched value. The detectors and the registry are unchanged.
3. **The reviewed classes.** `dataset-scan.py --review` re-streams only the files that hold `openai_key` hits or private-key headers (24 OCI images). It finds each hit the canonical scanner reports with the same matching rules (`patterns.rs` `find_all`). Its counts must equal both the scanner's and the DS-0 record's per file, or the run refuses. It writes `hh-dataset-scan-review/1`, one row per hit group: file, member path, upstream package and version, class, reason and content-free features. The classes are:
   - `upstream_format_literal`: a private-key header with no key body after it, in format or parser source or documentation;
   - `upstream_placeholder_key`: an `sk-` token that carries placeholder words;
   - `upstream_doc_example`: a key-shaped example value inside an upstream package's API documentation;
   - `upstream_model_identifier`: a Hugging Face model id of the form `<namespace>/sk-…` in a model list;
   - `upstream_sample_code`: one reviewed member, litellm's example custom-auth hook;
   - `upstream_published_example_key`: a key body in published examples, which this dataset does not contain.

   A hit that no rule clears reads `needs_operator`, the run exits 4 and the review does not proceed. The reviewer read only masked context, with every token-like run replaced by its length, in a scratch file that is never committed. The single entry in the reviewed-member table is that reading's decision and names its package-relative path.
4. **The card lint is part of `--check`.** It requires:
   - the Q-L22 front matter exactly: `license: other`, `license_name`, an https `license_link` and `viewer: false`;
   - the canary, Attribution, NOTICE, Sanitization scope and Third-party sections;
   - the harness versions and the TB 2.1 commit;
   - a `Scan record:` line whose sha256 matches a committed record;
   - a REQ-XH-105 status equal to that record's.

   It also refuses any `dataset_banned` phrase and any home path. `dataset_banned` (REQ-LE-007) is a new lexicon list that check-site also applies to every visible string. The lexicon note naming the card check was written before the check existed; this row adds the check.
5. **The upload kit's acts are bounded by declaration.** `hf-upload.sh` refuses:
   - a public target with `raw_receipts` or `store_segment` members (REQ-LB-334, until GATE-G42's ruling);
   - sources, a harvest root or a manifest under a home directory (REQ-LB-335);
   - a cited readout that does not read `Status: PASSED`;
   - a receipt whose recorded strings name a home directory.

   It gains `delete`, which takes a pinned path list (each path with sha256 and bytes, the list's own sha256, no glob character) for DS-1R and a ruled DS-3. Public receipts carry `dataset.public_release`.
6. **The Rust receipt validator (operator note of 2026-11-30T22:53:46Z).** `validate_upload_receipt` admits `visibility: public` only with a repo-relative `dataset.public_release`. A private receipt never carries one. The validator admits kind `delete` and refuses any receipt string that names a home directory.
7. **The act table is drafted, never run.** The GATE-G42 readout drafts DS-1, DS-1R, the conditional DS-3 and DS-0b in that order, with committed declarations under `docs/build/reports/dataset-acts/`. Each act refuses until the readout reads PASSED.

## Consequences

- GATE-G42 receives the canonical count of 37,279 hits that no registry row names. Every hit carries a class, and every `openai_key` hit and every private-key header is reviewed in `docs/build/reports/archive/2026-12-04-dataset-review-65d470e5.json`. The operator rules on the threshold there.
- Upload receipts committed before this row name home staging paths in `commands[].argv_redacted` (for example the smoke1 receipt of 2026-11-16). They are historical and stay as they are (RI-05). Read through the new validator, they would refuse, and no tool re-reads them.
- Reading the release side of REQ-LE-009 (`gh release list` and `gh release view -R SteveVitali/MetaHarness`, which GitHub serves as `SteveVitali/HarnessHarness`; operator ruling 2026-12-04T17:51:48Z, read 2026-12-04T17:57:13Z) shows one release, `v0.1.0`, with four `hharness-0.1.0-<target>.tar.gz` assets and `SHA256SUMS`. The release workflow at that tag stages only `hh`, `hh-kernel` and `hh-helper` into each archive. The asset members were not downloaded (DF-R8.21-1).
- The size budget was re-sized from M to L by the operator (2026-12-04T17:51:48Z).

## Alternatives considered

- **Narrow the detectors or register benign shapes.** Rejected: the registry pins exact fixture bytes by sha256 (REQ-LE-004), identical certificate headers cannot be told apart there, and narrowing a detector would weaken every later scan.
- **Classify inside the Rust scanner.** Rejected: the census is report-only, and the scanner stays the single gate; a second detector table in Rust would be a second implementation of the same thing (CC1).
- **Download every image to a cache once.** Rejected by the low-disk rulings.
- **A separate card-lint script.** Rejected: one `--check` reads the records the card cites.

## Revisit trigger

Reopen when GATE-G42 rules on the threshold or on REQ-XH-105, when a delta scan (DS-0b) finds a new hit kind or a `needs_operator` hit, when the fixture registry or a detector changes, or when a release asset's members can be read (DF-R8.21-1).
