# Changelog

All notable changes to this project are documented here. The format
follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the
project adheres to [Semantic Versioning](https://semver.org/).

The authoritative record of what shipped is the build record itself:
`docs/build/BUILD_INDEX.md` (one row per landed ticket) and the ticket
chain `docs/tickets/00_MANIFEST.md`. This file is the human-facing
summary, updated per release.

## [Unreleased]

## [0.2.0] — 2026-12-08

The first release since 0.1.0. It covers build rounds 5–8: the experiment
runner and its isolation machinery, the published results site, a CLI that
answers help and finds its kernel on its own, and the release tooling. Each
bullet cites the build tickets that landed it and, where one exists, the
pull request; [`docs/build/BUILD_INDEX.md`](docs/build/BUILD_INDEX.md) holds
the record of each ticket. The 0.1.0 source tree carried a reworded Apache-2.0
licence file; this release ships the canonical text (see Changed).

### Highlights

- Experiments now run from the repository: the new `hharness-runner` crate drives
  experiment windows, with a model proxy and mediated network access for agent
  cells (R6.8, #302; R6.10, #304; R6.15; R6.16, #310).
- A results site publishes the experiments from committed records, with plain
  language, charts and stated caveats at https://stevevitali.github.io/HarnessHarness/
  (R6.31, #329; R8.9, #443; R8.10, #444; R8.14, #449; R8.15, #450; R8.23, #468).
- `hh` answers `--help` and `--version` without starting the kernel, and finds
  `hh-kernel` in the same directory as itself (R8.4, #438).
- Mixed versions do not work together: use `hh` and `hh-kernel` from the same
  release (R6.38, #349; R8.5, #439).

### Breaking

- The `hh-embed/1` schema hash changed. An `hh` and an `hh-kernel` from different
  releases are refused with a typed `SchemaMismatch` error, so mixed 0.1.0/0.2.0
  pairs are unsupported: upgrade both together (R6.38, #349). A 0.1.0 client is now
  reported as `kernel_newer` rather than `client_newer` (R8.5, #439).
- `OpenSessionParams` in `hharness-embed-schema` gained the public field
  `exec`, which breaks code that builds the struct literally (R6.38, #349).
- `--help`, `-h` and `help` print help text on stdout and exit 0 without
  starting the kernel; they were a usage error before. Unknown nouns and missing
  verbs are refused before the kernel starts (R8.4, #438).

### Added

- `hharness-runner` and the `hh-runner` binary: a window coordinator and
  per-attempt slot workers over the experiment engine, with packing, schedule
  kinds and a reattempt policy (R6.8, #302; R6.16, #310).
- `hh-model-proxy` in `hharness-hosting`: a token-gated model proxy with a
  declared field policy, release modes, crash recovery and record/replay
  (R6.10, #304; R6.11, #305; R6.12, #306).
- Cell isolation for agent runs: working directory, CPU and memory limits,
  kernel-mediated copy-in and copy-out, digest-only images, and the
  `allowlist_mediated` egress posture with the static `hh-cell-relay`
  (R6.9, #303; R6.15; R6.45k, #395).
- Experiment records and checks: the integer micro-dollar money unit and
  pricing table, compute-cost records, seeded task selection, harness admission
  records, agent-log capture and comparative statistics with Holm families
  (R6.7, #301; R6.14; R6.18, #312; R6.22, #316; R6.25, #319; R6.19, #313).
- The results-site generator and its checkers: the `hh-site-data/1` layer,
  `check-site.sh`, publication records and units, plain-language layers,
  charts, reader pages and the external-reference pages
  (R6.4, #297; R6.5; R6.6, #300; R8.8, #442; R8.9, #443; R8.10, #444; R8.11, #445; R8.13, #447; R8.14, #449; R8.15, #450; R8.16, #451; R8.17, #452).
- A claims register and a claims-trace audit that checks every numeral on the
  public surfaces against the published records (R8.12, #446; R8.21d, #462).
- Release tooling: `bump-version.sh`, the CHANGELOG candidates join and
  `check-changelog.sh`, ownership- and version-aware `publish-order.sh`
  verdicts with a confirm-guarded publish mode, and a release-workflow linter
  (R8.5, #439).
- Reader documentation: concepts, glossary, how experiments work, a first
  tutorial, an FAQ, a rewritten README and a reader-docs checker
  (R8.19, #454; R8.20, #455; R8.24, #469).
- Evidence and analysis machinery from round 5: dispatcher durability, sealed
  submissions, Account cap admission, required-grade pending, planned-slot
  populations, finite-manifest Bayesian efficacy, retained-context replay and
  native evidence profiles (R5.8–R5.27).
- A supported native recipe with exact CLI forwarding, offline examples with
  CI modes, and the contribution and failure-report routes in `CONTRIBUTING.md`
  (R5.28, #242; R5.29, #243; R5.30, #244; R5.31, #245).

### Changed

- `LICENSE-APACHE` is now the canonical Apache-2.0 text. The `v0.1.0` tag's
  source tree carried a reworded copy, and its crates and archives carried no
  licence file. Each publishable crate and each release archive now ships both
  licence files (R8.5, #439).
- Crate metadata names this repository and the results site (R8.5, #439).
- `hh` looks for `hh-kernel` with `--kernel-cmd`, then `HH_KERNEL_CMD`, then
  beside itself, then on `PATH`; a kernel path that contains a space now starts;
  `config explain` runs without a kernel; `version` and `doctor` honour
  `--format` (R8.4, #438).
- `release.yml` builds Linux binaries on Ubuntu 22.04 (glibc 2.35 or older),
  puts the licence texts in each archive, checks the tag, takes its notes from
  this file and creates a draft release (R8.5, #439).
- Program records moved under `docs/program/`, with redirect stubs at the
  old paths (R8.6, #440; R8.7, #441).
- The gitleaks allowlists were narrowed, and a benchmark-fixture registry
  dispositions planted test tokens by hash (R8.3, #437).

### Fixed

- The site's CI checks are hardened and several site defects are fixed
  (R8.8, #442).
- The macOS loopback test fixtures are hardened (R8.21a, #457).
- The repository's checkers remove their temporary files (R8.24a, #471).
- Build records carry dated corrections where earlier records were wrong
  (R8.2, #436).

### Experiments and evidence

The [results site](https://stevevitali.github.io/HarnessHarness/) carries
these findings with their caveats; the sentences below are the generated ones.
The held-out confirmation in the second was completed by an amended run
labelled post-hoc.

- On 10 held-out tasks with 5 attempts each, success rates were 58% for mini-swe-agent, 62% for Pi and 60% for Claude Code; the pre-registered Holm test separated neither Pi nor Claude Code from mini-swe-agent (adjusted p = 1 for both); this does not show that they perform alike. (R6.56, #424; R6.57, #424)
- Held-out confirmation on 37 tasks, 5 attempts per arm (370 trials, pre-registered): not confirmed; interval includes 0 — success was 47% for the baseline and 46% for V1, a difference of −1 point (95% credible interval −7 to +6 points), Holm-adjusted p = 1 (family P4-C1). (R7.6; R7.10, #429)
- Recorded model spend per trial was 40% lower for V1 than for the baseline ($0.034 vs $0.057, approximate per-slot snapshots; descriptive — per-level cost/$/solve/tokens/calls carry no confirmatory claim; no admitted method (Q-X44; REQ-XD-224)); it does not show that accuracy was unchanged. (R7.10, #429)

### Process records

- 48 gates, 12 HUMAN rows, 8 capstones, 3 reconcile rows and 4 docs rows of
  rounds 5–8 are recorded in [`docs/build/BUILD_INDEX.md`](docs/build/BUILD_INDEX.md)
  and their readouts (GATE-G8 … GATE-G43; HUMAN-H8 … HUMAN-H21; CAP5.1 … CAP7.2;
  REC5.1 … REC5.3; DOC5.1 … DOC7.1).

### Known limitations

- Windows is not a release target; the archives cover macOS and Linux on ARM64
  and x86-64 (R8.5, #439).
- A 0.1.0 `hh` does not look for `hh-kernel` beside itself; set
  `--kernel-cmd` or `HH_KERNEL_CMD`, or put both on `PATH` (R8.4, #438).

## [0.1.0] — 2026-10-28

Released 2026-10-28 — annotated tag `v0.1.0` on merged-main
`d1325a63bab7bf0836250d9df871e2bfdd76dea2` (CI + gitleaks green, run
`40525512308`), the four-archive GitHub Release live at
`…/releases/tag/v0.1.0`, and **all 49 publishable crates on crates.io at
`0.1.0`** (each verified via the crates.io API). The full verified
record — tag proof, asset checksums, publish incidents, protection
state — is `docs/build/reports/2026-10-28-launch-record.md`.

First public release. Publication mechanics landed at L4.4 / L4.5:
every workspace crate carries the `hharness-*` name and full crates.io
metadata at version `0.1.0`; the umbrella `hharness` facade crate
re-exports the public API crates; `scripts/publish-order.sh` derives
the topological publish order over the 49-crate publish set and
dry-runs it (49/49 names free); the `release.yml` workflow builds `hh` /
`hh-kernel` / `hh-helper` for the ADR-0380 target set (macOS arm64 +
x86_64, Linux x86_64 + aarch64 — Windows excluded, see the ADR) with a
`SHA256SUMS` manifest attached to the GitHub Release. The build record
closed at **GATE-G6 PASSED** (2026-10-23): zero OPEN deferrals, zero
open backlog debt, coverage 61 MET / 5 MET-DIFFERENTLY / 0 PARTIAL =
66/66, and 34 committed `hh-live-evidence/1` records at USD 25.26 of
the round-4 USD 100 live-spend cap — see
`docs/build/readouts/GATE-G6.md`.

### Added

- The E1 reference kernel + Laboratory for harness engineering: a
  54-crate pure-std Rust workspace (modulo the ADR-0359 `ring` pin and
  the ADR-0365 rustls graph) — `hh-embed/1` typed boundary over three
  bindings (in-process, stdio JSON-RPC 2.0, loopback HTTP), the `hh`
  CLI, `hh-kernel`, `hh-helper`, `hh-web`, `hh-mcp-serve`.
- Kernel spine: canonical JSON/SHA-2 (`hharness-wire`), the formal model +
  canonicalizer (`hharness-ontology`/`hharness-identity`), the provenance label
  lattice (`hharness-provenance`), HIR/1 (`hharness-hir`), the append-only
  hash-chained event store with blob-pool AEAD (`hharness-ledger`), budget /
  registry / secrets / telemetry / monitor (Π) / containment / env /
  gateway / context / control / verification slices.
- Lab tier: experiment engine, results store, estimator, eval, the
  hermetic `benchset/stage3_v1` corpus, run bundles, hosting ABI,
  subagent / orchestrator / fleet / evolution / debt services.
- `hh-xcheck` cross-implementation replay (E1 self-check + E2/E3
  foreign-answers verify); round 4 extended the bundle with the
  HIR-documents and ledger-scenario arms and added the E3 TypeScript
  foreign implementation (`foreign/e3-typescript`).
- Packaged plugin variants under `plugins/` served out of process over
  `plugin_abi/1`.
- Gateway-backed live model path (round 4): `ModelPort` on the run path
  over HTTP transports — local Ollama, Anthropic Messages and OpenAI
  through the broker `CredentialPort`; the ADR-0365 rustls graph gives
  `hharness-tls` HTTPS/mTLS transport and honours `tls.terminate`;
  `probe_profile` live-signal routing arms.
- Live perimeter (round 4): the `hh-live-evidence/1` framework
  (`live-verify.sh` + spend ledger), GitHub Issues `work_source_adapter`
  with signed webhook ingress, OAuth device flow + the mTLS
  `CallerCredential` mediator, provider-backed `Embedder`/`Summarizer`/
  `ProviderCompaction` adapters, a live observability-sink seam, the
  live judge binding (`CriticDeclaration{kind=judge}`), remote `fetch`
  transports with adopted trust fields, and signer-key custody with
  signed checkpoints.
- The committed build record: `docs/build/` build memory, the manifest
  ticket chain, `docs/adr/` decision records, `research/` program
  ledger.
- Launch hardening (round 4): dual MIT/Apache-2.0 licensing with the
  generated `THIRD_PARTY_NOTICES.md`; CI supply-chain legs (cargo-deny,
  gitleaks, dependabot, the protected `live-verify` workflow); the
  docs-only CI fast path; and the publish-readiness set described
  above.

### Notes

- `fixture-verified` is the verified floor; `live-executed` legs are
  earned where a committed `hh-live-evidence/1` record exists
  (`docs/build/reports/live/` — 34 records, ADR-0363); the E2/E3 foreign
  replays are a distinct `foreign-run-verified` class (57/57 each over
  the eight `hh-xcheck` arms). `staging-verified` and `public` remain
  unearned — R4.18 owns the publish decision. See `README.md` → *Status
  — honesty ceiling* and `docs/build/OPERATIONAL_READINESS.md`.
  *(2026-10-28 update — R4.18: `public` is now earned for the published
  crate set, the tagged release, protected `main`, PVR and the
  `live-verify` environment, per the launch record; `staging-verified`
  stays unearned — no staging environment exists.)*

For the current capability and evidence summary, see [project status](docs/status.md).
The README status-heading reference in the original notes above is historical.

### Post-release availability notes

Moved verbatim from `[Unreleased]` in 0.2.0. In the note, "the entry below"
means the `[0.1.0]` entry above.

#### Availability note — 2026-10-27

The [v0.1.0 GitHub Release](https://github.com/SteveVitali/HarnessHarness/releases/tag/v0.1.0)
is available with four platform archives and `SHA256SUMS`. The entry below is
the original prepublication summary, retained as recorded. Archive availability
does not establish complete crates.io publication or close the engineering
launch gate; see [project status](docs/status.md) for the current distinction.

*Update 2026-10-28:* publication is complete — all 49 publishable crates are
on crates.io at `0.1.0` and the launch gate closed at `HUMAN-H7`; the verified
record is `docs/build/reports/2026-10-28-launch-record.md`.
