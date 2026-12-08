# Maintaining HarnessHarness

This guide covers releases, verification claims, and the design/build records
maintainers keep current. Contributor instructions are in
[CONTRIBUTING.md](CONTRIBUTING.md); decision authority is in
[GOVERNANCE.md](GOVERNANCE.md).

These policies implement the
2026-10-20 standing-rows ruling ("Convert to maintainer policy" —
`docs/build/LEDGER.md` decision table): what were the BACKLOG rows BL-41
(write integrity) and BL-42/BL-43 (the ADR revisit-trigger catalogues) are
maintainer policy here; the three rows closed `converted-to-policy`
([ADR-0377](docs/adr/ADR-0377-l4.2-standing-rows-converted-to-maintainer-policy.md)).

## Releasing

Releases are operator acts. The agent may run a release step only under a
signed confirmation entry for that act id in the gate's readout (for v0.2.0,
GATE-G44: REL-1, REL-2, REL-4, REL-3). The checks below support that
decision. Publishing an archive does not by itself earn the `public`
evidence class. [Project status](docs/status.md) distinguishes available
artifacts from recorded readiness. The v0.2.0 binary set, runners, archive
contents, publish set and rollback rules are recorded in
[ADR-0459](docs/adr/ADR-0459-v0.2.0-release-binaries-runners-publish-and-rollback.md).

1. **Version.** `Cargo.toml` `[workspace.package].version` is the single
   version source; every member inherits it. Bump it with
   `bash scripts/bump-version.sh <old> <new>`. The script edits the workspace
   version and exactly the intra-workspace path-dependency requirements
   counted by `cargo metadata`. It refuses on a count mismatch, runs
   `cargo update --workspace --offline`, refuses a lock change outside the
   workspace entries, and prints the counts. Then
   `bash scripts/check-publish-metadata.sh` must pass at the new version. The
   bump is the last code change before the tag.
2. **CHANGELOG.md.** Keep a Changelog format: work accumulates under
   `## [Unreleased]`; at release, the section becomes `## [x.y.z] —
   <YYYY-MM-DD>` (UTC date). `python3 scripts/changelog-candidates.py
   <from-tag> <to-ref> <rounds>` lists the ticket-keyed candidates; the
   prose is hand-written and cites ticket ids. `bash scripts/check-changelog.sh
   <x.y.z>` checks the header form and that every bullet cites ids that
   landed; a cited gate must have passed (a readout at `PASSED`, or
   `SIGNED` for an acceptance gate; for an early readout without a
   `Status:` line, a GATE DECISIONS row that records `PASSED`). That
   section, verbatim, becomes the release notes.
3. **Publish readiness.** `bash scripts/publish-order.sh --check-only
   --expect-count 50` derives the publish set (50 crates for 0.2.0,
   including `hharness-runner`) and its topological order, then reads
   crates.io for each name. Verdicts at the target version: `free`,
   `ours-update` (an existing crate owned by the recorded owner set, version
   absent), `already-published` (only with `--resume`), `VERSION_EXISTS` and
   `TAKEN`. The last two, and any inconclusive read, stop with exit 3 for an
   operator decision. Run `cargo publish --workspace --dry-run` (the script's
   default last phase), `scripts/check-publish-metadata.sh` and
   `scripts/check-docsrs.sh` on the committed release tree before the
   publish act.
4. **Release dry run (REL-1).** `gh workflow run release.yml --ref main`
   while `main` is at the merged-main SHA. [release.yml](.github/workflows/release.yml)
   builds `hh`, `hh-kernel` and `hh-helper` for macOS arm64/x86_64 and
   Linux x86_64/aarch64 (Linux on `ubuntu-22.04`/`ubuntu-22.04-arm`;
   Windows excluded). It fails if a Linux binary needs a glibc newer than
   2.35 and prints the floor. Each archive carries `LICENSE-MIT`,
   `LICENSE-APACHE`, `README.md`, `THIRD_PARTY_NOTICES.md` and
   `CHANGELOG.md`, and the native legs smoke `hh --help` and a
   sibling-discovery `hh doctor`. A dispatch run uploads workflow artifacts
   only.
5. **Tag (REL-2).** An annotated `v<x.y.z>` on the merged `main` SHA whose
   required checks and REL-1 run are green. The tag run fails unless the tag
   equals `v<workspace version>`, then creates a **draft** GitHub Release
   whose notes are the CHANGELOG section. Verify the assets against
   `SHA256SUMS` before going on.
6. **Crates (REL-4).** From a clean worktree whose `HEAD` is the tag's
   commit: `bash scripts/publish-order.sh --publish --from-tag v<x.y.z>
   --confirm <readout> --act REL-4`, where `<readout>` is the absolute path
   of the readout in the records checkout (it gains the REL-4 entry after
   the tag). It refuses without a signed confirmation entry for the act and
   stops on any crate not owned by the project. It publishes crate by crate
   in topological order, skips crates already at the version, backs off on
   HTTP 429/5xx,
   never uses `--allow-dirty`, and writes a dated per-crate log. Install the
   runner with `cargo install --locked hharness-runner --bin hh-runner`; it
   is published but not re-exported by the `hharness` facade.
7. **Publish the release (REL-3).** After the assets are verified and the
   crates are published: `gh release edit v<x.y.z> --draft=false --latest`.

**Rollback.** A published crate version is never replaced: rollback is a
confirmed `cargo yank --version <x.y.z> <crate>` plus a patch release. A
draft release can be deleted before it is published. The tag can be deleted
only before the first crate publishes and is never moved after that.

## Evidence classes

The claims ladder is `engineered` → `fixture-verified` → `staging-verified`
→ `live-executed` → `public`, plus `human-completed` for legs only a person
did and `foreign-run-verified` (a foreign toolchain's recorded replay of
the committed `hh-xcheck` bundle — a distinct class below the in-tree
ceiling, never conflated with `fixture-verified` or `live-executed`).

- The default verified ceiling is `fixture-verified` — exercised
  end-to-end against fixtures, never a live service.
  `staging-verified`/`public` stay forbidden until the L4.6/R4.18 legs earn
  them; `docs/build/OPERATIONAL_READINESS.md` is the capability account.
- `live-executed` is claimable only with a cited `hh-live-evidence/1`
  record under `docs/build/reports/live/` produced by
  `scripts/live-verify.sh` (ADR-0363). A leg that did not execute records
  `skipped(<reason>)`/`environment-pending` — never a pass.

**When a live leg must be re-run.** A live evidence record attests to its
recorded pins — the code commit, the upstream corpus/toolchain revision,
the provider surface, and dated declared pricing (ADR-0367). Re-run the leg
and record a fresh `hh-live-evidence/1` when:

- the code path it evidences changed;
- a recorded pin moved — an upstream corpus/toolchain rev, a provider API
  surface, or the declared pricing;
- the register's `evidence_max_age` horizon passed (one model generation —
  the RK-06 rule below);
- an RK-06 revalidation sweep or an ADR revisit trigger names the leg.

A lapsed leg is never quietly dropped: it is re-run, or its claim is
downgraded with a dated note.

## Example checks and refresh

The committed `example-card/1` records under `scripts/examples/` (R5.29,
ADR-0407) are verified by three separate checks (R5.30, REQ-F-106/107/108):

| Check | What it proves |
|---|---|
| `scripts/check-examples.sh` | Working tree: card contract, recomputed `sha256:` pins, runner check-id mapping, displayed↔canonical command equivalence with `docs/getting-started.md`'s `<!-- examples:begin -->` block, resolving links. |
| `scripts/check-examples.sh --head` | Committed HEAD: the same check inside a clean clone of `HEAD` — uncommitted edits are reviewed statically, never counted as a tested head (the `check-quickstart.sh` precedent). |
| `scripts/run-examples.sh` | Full-offline execution: the committed cards' checked battery on scratch stores, no credentials/services; the live lane records `skipped(<reason>)` — ADR-0363 legs only, the unset allowance is zero. |

In CI (`ci.yml`) the static check runs in both path modes — it reads the
committed `docs/` displayed block, so its step carries `# ci-mode: both`;
the offline lane is gated `mode != 'fast'` on one Linux leg; the live
lane has no routine PR calls. A docs-only head that drifts the displayed
block or a card fails the fast path.

**Refresh triggers and supersession.** A change refreshes or supersedes a
card by its own kind — never a blanket docs edit:

| Trigger | Required action |
|---|---|
| Command/schema/runtime/checker/toolchain/feature change | Scoped regressions plus the affected offline cards; a new runnable revision lands only after they pass. |
| Artifact access/expiry/redaction change | New closure/loss/supersession record; dependent procedures become restricted or unavailable — never silently refreshed. |
| Provider/model/price/environment drift | Fresh-run claims go stale; only a separately authorized diagnostic proposal may run — connectivity never renews useful-task or study claims. |
| Oracle/grade/method/cohort error | Follow the spec §2.2 correction path; a material change needs a new protocol or cohort, not a documentation refresh. |

Cards carry `card_version`; a re-pin or recipe change is a card-version
amendment, not an in-place edit — superseded versions stay in history and
historical negative results are preserved. At release and the 30-day
launch metadata review, live-dependent "current" cards older than 30 days
become **refresh due** — not false and not permission to spend; no
automatic collection or schedule is created by this rule.

## Write integrity

Two standing rules — formerly BL-41 / LEDGER-OF-1…6 (the findings behind
them are all discharged; the rules remain):

1. **Write via shell/python and verify with `git diff`.** The agent `edit`
   tool has a confirmed stale-overlay anomaly — it can report a write that
   never landed. Write through the shell or a script and diff-verify before
   committing; `git show --stat` must list every file the commit claims.
   (Confirmed on the build-memory files; the rule covers every file.)
2. **The lead-token / machine-readable re-sweep at round closure**
   (LEDGER-OF-6). `DEFERRALS.md` status cells are token-led and
   marker-governed: a dated `**DONE**` marker can leave a stale leading
   `OPEN`/`PARTIAL` (the G4-4 class — swept at R3.1 and R3.10), and
   machine-readable pending sets (`hh-xcheck-bundle` `pending_cells[]` /
   `arms[].status`) understate partial foreign discharge. Owed state is
   always read from the dated markers (`scripts/deferrals-open.sh`), never
   from lead tokens alone.

The resolved findings behind the rules, kept for provenance: the
concurrent-writer and foreign-writer claims were runner re-read artifacts
resolved at the same sweep; the G1 operator deviations were discharged at
GATE-ACCEPT; the CC4 report-prose nit was adjudicated out-of-scope at
CAP.3. The full mapping lives at `docs/build/BACKLOG.md` §"Findings
mapping".

## Build-memory tools

The committed build records use scripts from the separate
[agent-skills repository](https://github.com/SteveVitali/agent-skills). They are
maintainer tooling, not Cargo dependencies. With a checkout of that repository
at `$HOME/agent-skills`, run these from the HarnessHarness root:

```sh
AGENT_SKILLS_ROOT="$HOME/agent-skills"
bash "$AGENT_SKILLS_ROOT/skills/build-memory/scripts/check-build-memory.sh" .
bash "$AGENT_SKILLS_ROOT/skills/reconcile-build/scripts/check-backlog.sh"
```

Adjust `AGENT_SKILLS_ROOT` to your checkout. Record the tooling revision with
verification results. The same checkout supplies
`skills/build-memory/scripts/adr-index.sh` for the generated ADR index and
`skills/reconcile-build/scripts/merge-dryrun.sh` for dry-running a stacked
PR set against a target with its CI reads;
`bash scripts/gen-revisit-triggers.sh` regenerates the separate revisit catalogue.

The retained supplemental coverage/routing guard and the guarded dispatch
driver live in this repository under `docs/build/tools/` — see its
`README.md`. Product dispatch requires the guard's `PASS` + `DISPATCH` route
recorded before/after the boundary; the stock validator and row tools run
unchanged alongside it.

## Round-closure sweeps

Before a round's closure gate reads counts:

- Re-sweep `DEFERRALS.md` lead tokens and the machine-readable pending sets
  against the dated markers (the rule above) — flip stale leads with the
  dated evidence preserved.
- Re-run `check-backlog` — every owed id homed exactly once on a
  non-closed row.
- Regenerate `docs/adr/REVISIT_TRIGGERS.md` and triage the delta (below).
- The `docs/build/COVERAGE_MATRIX.csv` verdict flips are the closure's own
  accounting act, applied there.

The `## Current state` table at the top of
[docs/status.md](docs/status.md#current-state) is updated, with its date
and commit, by each release record and by each publication gate that
changes what the site shows; a round closure confirms that it matches the
latest of both. Earlier states stay unchanged under the page's `## History`,
and `bash scripts/check-reader-docs.sh` keeps that history byte-identical.

## ADR revisit triggers

Every `docs/adr/ADR-*.md` carries a mandatory `## Revisit trigger`. The
generated catalogue is `docs/adr/REVISIT_TRIGGERS.md` — regenerate with
`scripts/gen-revisit-triggers.sh`; CI drift-checks it (`--check`), so the
catalogue is produced, never hand-copied. The `BACKLOG.csv` `sources` cells
remain the classification authority; this file is the readable projection.

Classes and their triage:

- **quiet-conditional** (index home BL-47) — the condition is unmet; the
  decision stands and re-fires on its own text. When the condition lands,
  record a dated re-check at `docs/build/reports/<date>-<adr>-trigger.md`
  (ADR bodies are frozen — the re-check never appends to the ADR), re-home
  the id (BL-47 → BL-48 when answered, or onto the row that owns the
  residual), and regenerate the catalogue.
- **fired-answered** (index home BL-48) — the condition landed during the
  build and was discharged with dated evidence; the trigger re-arms per its
  own text.
- **fired-unanswered / row-bound** — the condition met and a residual is
  owed; the named backlog row owns it. Triage is reading that row.
- A new ADR is catalogued by placing its id in exactly one `sources` cell
  (its trigger's verdict decides which) and regenerating; an unplaced ADR
  fails the generator and `check-backlog` alike.

Never answer a quiet trigger by editing the catalogue — the answer is a
dated record plus the re-home.

## Spec-debt revalidation (RK-06)

The [spec-debt register](research/registers/spec-debt.md)'s post-Phase-5 revalidation rides this policy
(OQ-445's adopted disposition — GATE-G7 "Adopt all", 2026-10-22; ADR-0210
amendment log; spec §11.6):

- **Owner: the maintainer** — the revalidation review is a maintainer act
  on the RK-06 cadence.
- **`evidence_max_age` = one model generation** — the register-header
  MUST-data (distinct from `DebtPolicy.evidence_max_age` = 180 d,
  OQ-441/R4.15b). When the model generation a record's evidence assumes
  rolls, the record is due for re-grading at the next sweep.
- **A refuted `provisional` source flags `expiring`, never auto-reopens**
  the ADR — re-opening stays a decision act (a new ADR or a recorded
  re-check), never a silent state change.

A revalidation sweep re-grades each `AssumptionDebtRecord`'s evidence
against its recorded generation, flips `expiring` where a cited provisional
source is refuted, and appends a dated sweep summary plus a Log row to the
register.
