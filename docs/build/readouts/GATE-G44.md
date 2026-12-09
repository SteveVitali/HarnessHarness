# GATE-G44 — External acts: release + repository, per-act confirmations · readout
Status: PASSED

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

Drafted by R8.25 (claude-code/claude-opus-5-5/subagent) at 2026-12-08T20:51:29Z. No act below has run. An act runs only after a confirmation entry that enumerates its id (REQ-LD-150); a confirmation that names a family (`GH-9`, `BR-M`, `BR-U`) without its sub-ids covers none of them. R8.26 appends the release acts REL-1…REL-4. At presentation the coordinator regenerates the BR-M list with `scripts/branch-select.sh`, commits it and pins its sha256, after HUMAN-H22's merges change the branch set (split review SR-16). Act-id forms and frozen-line timing: [ADR-0484](../../adr/ADR-0484-gate-g44-act-drafts-act-id-forms-and-the-branch-recipe.md). Run ledger: `docs/build/runs/R8.25.md`.

## Criterion (verbatim)

From the marker [`docs/tickets/376_GATE-G44__external-acts.md`](../../tickets/376_GATE-G44__external-acts.md), quoting Spec [§7.3.1](../../launch-spec.md#s7-3) gate row (verbatim):

> | **GATE-G44** (external acts: release + repository, Q-L8) | One readout, one confirmation entry per act id (D2 F20; REQ-LD-150: "Blanket confirmations count only for the act ids they enumerate") | acts REL-1 (`release.yml` dispatch dry run with `--ref main` while `main` is at the merged-main SHA; the record asserts `headSha`; RV-25), REL-2 (annotated tag push), REL-4 (crates publish by the agent under `--confirm`, Q-L66), REL-3 (un-draft, Q-L51 "Draft release, then publish"); GH-1 homepage → the site, GH-2 description, GH-3 topics, GH-4 Discussions, GH-5 social preview (operator UI act; recorded read-back), GH-6 secret scanning + push protection (Q-L18 "Enable before launch"; not declinable, evidenced under L-8 — RV-10, per Q-L72), GH-6b alert triage (`used_in_tests`, E1 disposition ids, values never printed), GH-7 `deleteBranchOnMerge` (Q-L52: "Leave off until verified against the stacked chain-merge tooling" — recorded `not_run{pending_chain_tooling_verification}` with owner and trigger, routed by CAP8.2; RV-10), GH-8 labels incl. `claims`, `reproduce`, `launch-feedback`, `needs-triage` (Q-L61), GH-9 the 8–12 issue seeds, GH-10 the Discussions contact link, GH-11 Dependabot (optional); BR-M merged-branch batches (selection rule REQ-LD-153, TSV sha256 pinned at gate time) and BR-U per unmerged branch (six proposed deletes with backup bundle; `claude/experiments-spec` kept, Q-L53). Preconditions: HUMAN-H22 done; Pages deploy green. `Status: PASSED` when every act id is confirmed or declined | one verbatim confirmation per act id; GitHub auth and crates.io token `provided: yes/no` | R8.27 |

Requirement row this readout discharges (verbatim from the spec body):

> | REQ-LH-040 | GATE-G44 SHALL be the single confirmation gate for the release and repository acts, with one entry per act id, and SHALL reach `PASSED` only when every act id is confirmed or declined. *Basis:* D2 F20; Part 4 · *OL:* OL-18, OL-19 · *Source:* note 57 l.616 | `AC-7.10-40` · det+agt · E — Readout structure check | GATE-G44 |

Pre-registered thresholds: items 1–5 of the marker, each decided separately; none is pre-answered.

## Evidence (per item: source, `date -u` of the read, layer reached)

All reads by R8.25 from `~/MetaHarness-harnessharness-r8` on branch `claude/harnessharness-r8.25`, read-only: `gh` reads with the operator's existing CLI login (GitHub auth provided: yes; no write), anonymous `curl` reads of the site, and a scratch bare clone for the branch snapshot. Layer for every read: recorded read at drafting; the after-state reads are R8.27's.

### Repository state at drafting

- `gh repo view SteveVitali/HarnessHarness --json homepageUrl,description,repositoryTopics,hasDiscussionsEnabled,usesCustomOpenGraphImage,deleteBranchOnMerge,licenseInfo`, read 2026-12-08T20:16:11Z: `homepageUrl` `https://stevevitali.github.io/HarnessHarness` (already the site, without the trailing slash); `description` "Research instrument and reference runtime that makes the agent harness itself a decomposable, comparable experimental variable"; topics `agent-evaluation`, `agent-harness`, `harness-engineering`, `rust`, `sandboxing` (5); `hasDiscussionsEnabled` false; `usesCustomOpenGraphImage` false; `deleteBranchOnMerge` false; `licenseInfo.key` `apache-2.0`.
- `gh api repos/SteveVitali/HarnessHarness --jq .security_and_analysis`, same read: `secret_scanning`, `secret_scanning_push_protection`, `secret_scanning_non_provider_patterns`, `secret_scanning_validity_checks` and `dependabot_security_updates` all `disabled`. `gh api repos/SteveVitali/HarnessHarness/vulnerability-alerts`: HTTP 404 (Dependabot alerts disabled). `gh api repos/SteveVitali/HarnessHarness/automated-security-fixes`: `{"enabled":false,"paused":false}`.
- `gh label list -R SteveVitali/HarnessHarness`, same read: 12 labels — accessibility, bug, documentation, duplicate, enhancement, good first issue, help wanted, invalid, question, wontfix, dependencies, github_actions. None of GH-8's nine exists.
- `.github/ISSUE_TEMPLATE/config.yml` at the base commit `694dccd7`: one contact link (private security advisories); `blank_issues_enabled: true`.
- Results site, read 2026-12-08T20:28:03Z: `curl -sI https://stevevitali.github.io/HarnessHarness/` → `HTTP/2 200`; latest Pages run `48134193206` `success` at `94ac1e0f` (2026-12-08T18:46:24Z). The deployed `assets/og.png` is 1200×630, 7,820 bytes, sha256 `18e3f06618a0b570c3d8add3e795feca5e546fd9f2dfb8a65db37aaeca737167`, byte-equal to the site generator's output at the base commit (`raster.og_png`, the numberless OG card of Q-L39).

### Item 3a — repository acts GH-1…GH-11 (note 54 F17, spec §5.2 act table; resolutions Q-L18, Q-L52, Q-L61, Q-L39)

`R` = `SteveVitali/HarnessHarness`. Every command is frozen verbatim in § Act lines below; this table gives the precondition, the after-state read and the rollback.

| act | what | precondition (read at drafting) | expected after-state · read | rollback |
|---|---|---|---|---|
| GH-1 | homepage → the results site | site deployed: Pages run `48134193206` success; `curl -sI` 200. The homepage already reads the site URL without the trailing slash; GH-1 sets the spec's form | `homepageUrl` = `https://stevevitali.github.io/HarnessHarness/` · `gh repo view R --json homepageUrl` | `gh repo edit R --homepage https://stevevitali.github.io/HarnessHarness` (the recorded previous value) |
| GH-2 (optional) | description | text = `docs/launch/github-description.txt` (sha256 `ae7aad5bd6832eb01ec2694fd4c0c6b3f9fa07c256c8c3128e2e36cd9f5b7583`), the README hero sentence; audited by the claims trace as the `github_description` surface (§ GH-2 below) | `description` equals the file's text · `gh repo view R --json description` | `gh repo edit R --description` with the previous text recorded above |
| GH-3 | topics `llm`, `ai-agents`, `benchmark`, `terminal-bench`, `reproducibility` | 5 topics now; 10 after, ≤ 20 | the 10 topics · `gh repo view R --json repositoryTopics` | `gh repo edit R --remove-topic <each added topic>` |
| GH-4 | Discussions | disabled now; the defaults on enable include Q&A, Ideas and Show and tell. No welcome post is drafted (optional; not an act here); category edits and pins are UI steps, none proposed | `hasDiscussionsEnabled` true · `gh repo view R --json hasDiscussionsEnabled`; `gh api graphql` `discussionCategories` lists Q&A | `gh repo edit R --enable-discussions=false` (content hidden, not deleted) |
| GH-5 (operator UI act) | social preview | the asset is deployed (sha256 above); 1200×630 PNG under 1 MB. The operator uploads it; the agent records the read-back | `usesCustomOpenGraphImage` true · `gh repo view R --json usesCustomOpenGraphImage,openGraphImageUrl` | UI: Social preview → Remove |
| GH-6 (not declinable, Q-L18) | secret scanning, then push protection | E1 full-history scan dispositioned: note 55 F5 (gitleaks 8.30.1, committed config, rc 0, no leaks); the launch-commit re-run is R8.32's (REQ-LE-003). Expected alerts and dispositions in § GH-6 and GH-6b below | `secret_scanning` and `secret_scanning_push_protection` `enabled` · `gh api repos/R --jq .security_and_analysis`; alert count only: `gh api --paginate repos/R/secret-scanning/alerts --jq length` summed over the pages (`awk '{s+=$1} END {print s}'`), never printing `.secret` | `gh api -X PATCH repos/R --input <body>` with both statuses `disabled` |
| GH-6b | alert triage, per alert | GH-6 done; each alert matched to a class below by its type and location, never by printing its value | each alert `resolved` with the class's resolution · alert states by number | `gh api -X PATCH repos/R/secret-scanning/alerts/<n> -f state=open` |
| GH-7 | `deleteBranchOnMerge` | Q-L52: "Leave off until verified against the stacked chain-merge tooling" | recorded `not_run{pending_chain_tooling_verification}`; owner CAP8.2 (routing), trigger: the chain-merge tooling is verified against auto-deleted head branches. No act line | — |
| GH-8 | labels: `cli`, `results-site`, `kernel`, `plugins`, `release` and the triage labels `claims`, `reproduce`, `launch-feedback`, `needs-triage` (Q-L61) | none of the nine exists (`gh label list`, read above) | 21 labels · `gh label list -R R --json name` | `gh label delete <name> -R R --yes` for each created label |
| GH-9-01…GH-9-09 | the nine issue seeds | GH-8 done (the area labels exist); drafts reviewed here (§ GH-9 below). GH-9-09 also needs the 0.2.0 crates published (REL-4) | the nine issues open · `gh issue list -R R --label "good first issue" --json number,title` and `--label "help wanted"` | `gh issue close <n> -R R --reason "not planned"` |
| GH-10 | Discussions Q&A contact link in the issue chooser | GH-4 done. The patch (sha256 `1c6119b1b7d88e39b63f8cd607aaef0060bd2fa3e1af589a91505af87109cd15`) applies to `config.yml` at the base commit; R8.27 commits it in its PR, and the operator's merge puts it on `main` | `config.yml` on `main` lists the Q&A link | revert commit |
| GH-11 (optional) | Dependabot alerts, then automated security fixes | both disabled now; automated security fixes need Dependabot alerts. Each Dependabot PR is an ordinary open PR: reviewed against the dependency-admission rule (no new dependency or widened scope without an ADR) and merged only by the operator (`mergePolicy: OPERATOR`); it is not a chain PR | `gh api repos/R/vulnerability-alerts` → 204; `gh api repos/R/automated-security-fixes` → `enabled: true` | `gh api -X DELETE repos/R/automated-security-fixes && gh api -X DELETE repos/R/vulnerability-alerts` |

#### GH-2 — description text

Text (159 bytes with its newline): "A Rust runtime and lab that treats the agent harness — the code around a model — as an experimental variable, and keeps a checkable receipt for every run.". It repeats the README's hero sentence, which is already a traced surface. `bash scripts/check-claims-trace.sh` reads the file as the `github_description` surface (REQ-LE-117) and reports no finding on it (run ledger § Evidence log). The text has no numeral and no claim beyond the README's.

#### GH-6 and GH-6b — expected alerts and their dispositions (REQ-LD-151, Q-L18)

Read at drafting, without printing any value: `git grep -I -E` over the tracked tree at `694dccd7` for the provider shapes GitHub's default secret-scanning patterns cover (AWS, GitHub, Hugging Face, OpenAI, Anthropic, Slack, Google API and Stripe live keys), then a per-file classification by match count and the sha256 of the matched value. Full history: note 55 F5 (gitleaks 8.30.1 over all history: no leaks with the committed `.gitleaks.toml`; with default rules only, 1,084 findings, `generic-api-key` 1,080 and `private-key` 4, and no provider-rule finding).

| class | type and where | count at HEAD | why it is not a live credential | GH-6b resolution |
|---|---|---|---|---|
| C1 | AWS access key id, AWS's documented example value (ends `EXAMPLE`; 20 characters; value sha256 prefix `1a5d44a2dca1`) in `crates/hh-bundle/tests/codec_roundtrip.rs`, `crates/hh-bundle/tests/r5_27.rs`, `crates/hh-secrets/tests/acceptance.rs`, `crates/hh-secrets/tests/sv.rs` | 5 occurrences in 4 test files | AWS's published example key id, used as a redaction-test literal; it authenticates nothing | `used_in_tests`, comment `C1 (AWS documented example key id; test literal)` |
| C2 | private-key PEM blocks in `crates/hh-tls/fixtures/pki/*.pem`; PEM header strings in TLS sources, conformance tests and `.gitleaks.toml` | 4 fixture files | throwaway test PKI generated for the TLS battery; header strings are parser literals. Alerts only under non-provider patterns, which GH-6 does not enable | if an alert fires: `used_in_tests`, comment `C2 (test PKI fixture)` |
| C3 | R6.55 replay-mode loopback `slot_token` values in history (the `.gitleaks.toml` R6.55 allowlist) | history only | process-lifetime tokens for a 127.0.0.1 replay proxy, dead since that process exited; not a provider shape, so no default-pattern alert is expected | if an alert fires: `revoked`, comment `C3 (dead loopback slot token)` |

Stop rule: an alert whose type and location match no class above is not resolved. It is listed in the execution log by number, type and path only, and goes to the operator. GH-6b's per-alert lines (`GH-6B-<alert number>`, one `gh api -X PATCH repos/SteveVitali/HarnessHarness/secret-scanning/alerts/<n> -f state=resolved -f resolution=<value> -f resolution_comment="<class comment>"` each) are appended after GH-6's count read and need a confirmation that names each id.

#### GH-8 — labels (REQ-LE-141, Q-L61)

| label | colour | description |
|---|---|---|
| `cli` | `1d76db` | hh command-line client |
| `results-site` | `0e8a16` | The results site and its generator |
| `kernel` | `5319e7` | hh-kernel and the runtime crates |
| `plugins` | `fbca04` | Packaged plugin variants |
| `release` | `c5def5` | Release archives, crates.io publication and versioning |
| `claims` | `b60205` | A published number or wording may be wrong; first priority |
| `reproduce` | `006b75` | A reproduction attempt or its result |
| `launch-feedback` | `bfd4f2` | Feedback from the launch |
| `needs-triage` | `ededed` | Not yet triaged |

The existing `good first issue`, `help wanted`, `documentation` and `accessibility` labels are reused, not recreated (REQ-LD-044).

#### GH-9 — issue drafts (REQ-LD-155, REQ-LD-044; note 54 F19)

Each draft names a gap grounded at the base commit `694dccd7` (file and line links pinned to that commit), an acceptance test, its labels and its contribution lane in `CONTRIBUTING.md` (§ Where a contribution lands). The body file is posted verbatim. Note 54 F19's seeds 8, 11 and 12 are not drafted (ADR-0484 decision 5).

| act | title | labels | lane | draft (sha256) |
|---|---|---|---|---|
| GH-9-01 | hh approval leases <run_id> | `good first issue`, `cli` | CLI or run/receipt mismatch | [`01-approval-leases.md`](../reports/gh-acts/issues/01-approval-leases.md) (`01274385d307315e…`) |
| GH-9-02 | hh config show | `good first issue`, `cli` | CLI or run/receipt mismatch | [`02-config-show.md`](../reports/gh-acts/issues/02-config-show.md) (`25fc2bedd37db9cc…`) |
| GH-9-03 | hh completion for bash, zsh and fish, generated from the help table | `help wanted`, `cli` | Propose a change, then CLI or run/receipt mismatch | [`03-completion.md`](../reports/gh-acts/issues/03-completion.md) (`d63665aa1273a4c8…`) |
| GH-9-04 | Opt-in capture of the kernel's stderr | `good first issue`, `cli` | CLI or run/receipt mismatch | [`04-kernel-stderr.md`](../reports/gh-acts/issues/04-kernel-stderr.md) (`c796df946c0b11fb…`) |
| GH-9-05 | Richer human rendering of hh run events | `good first issue`, `cli` | CLI or run/receipt mismatch | [`05-human-run-events.md`](../reports/gh-acts/issues/05-human-run-events.md) (`a06d2cf7273b9b0f…`) |
| GH-9-06 | hh-kernel --version and -V | `good first issue`, `kernel` | Propose a change (owning area crates/hh-kernel) | [`06-kernel-version-flag.md`](../reports/gh-acts/issues/06-kernel-version-flag.md) (`b6c2bb6e30469c5d…`) |
| GH-9-07 | Docs: running HarnessHarness on Windows through WSL2 | `good first issue`, `documentation` | Documentation and examples | [`07-windows-wsl2.md`](../reports/gh-acts/issues/07-windows-wsl2.md) (`6d2b757a9ad68181…`) |
| GH-9-08 | Docs: a local-model definition to shorten the README quickstart | `good first issue`, `documentation` | Documentation and examples | [`08-local-model-definition.md`](../reports/gh-acts/issues/08-local-model-definition.md) (`7e29084c0267eb9a…`) |
| GH-9-09 | Docs: a cargo install route in getting-started, after the 0.2.0 release | `good first issue`, `documentation` | Documentation and examples | [`09-cargo-install-route.md`](../reports/gh-acts/issues/09-cargo-install-route.md) (`0f8fc47063895452…`) |

### Item 3b — branch acts BR-M and BR-U (note 54 F18; REQ-LD-153, REQ-LD-154; Q-L53)

**BR-M selection rule and recipe.** `scripts/branch-select.sh` (self-test `scripts/ci/test-branch-select.sh`) takes one snapshot of the remote's heads from a scratch bare clone. A head is a candidate when it is not `main` and its SHA is an ancestor of `main`'s SHA in that snapshot. Excluded, with the reason written to `excluded.tsv`: open-PR heads and bases (`gh pr list --state open`), every branch checked out in a worktree of the named clones, the LEDGER `chainTip`, explicit `--exclude` names and `gh-pages`. It writes `merged.tsv` (`name<TAB>sha`, sorted) and prints its row count and sha256. With `--emit-acts` it prints one `act-frozen` line per batch of at most 50 rows: a leased atomic push over that slice of the committed TSV, so a branch that moved since the snapshot is refused rather than deleted.

Presentation recipe (the coordinator, after HUMAN-H22):

```sh
T=$(date -u +%Y%m%dT%H%MZ); OUT=$(mktemp -d)
bash scripts/branch-select.sh --out "$OUT" --gh-repo SteveVitali/HarnessHarness \
  --worktrees "$(git rev-parse --show-toplevel)" --ledger docs/build/LEDGER.md \
  --emit-acts docs/build/reports/gh-acts/$T-branches-merged.tsv
cp "$OUT/merged.tsv" docs/build/reports/gh-acts/$T-branches-merged.tsv   # commit it; pin its sha256 and row count here
```

Add one `--worktrees <clone>` per other clone of the repository the operator keeps. The emitted `BR-M-<k>` lines are appended below with the TSV's sha256 and row count. After-state: `git ls-remote --heads origin | wc -l` equals 1 + the excluded + the unmerged heads, and no listed name remains. Rollback for any name: `git push origin <sha>:refs/heads/<name>` from the TSV (the objects stay reachable from `main`).

Dry run at drafting (read-only, 2026-12-08T20:21:44Z–20:22:12Z, `main` `94ac1e0f`; not the list to confirm): 365 heads; 354 merged candidates (`merged.tsv` sha256 `9eec92340282e468d4935e21fd50a402092ed4045d23ceae00a461209b50c7f7`); 2 excluded as worktree-backed (`codex/harnessharness-r6.51`, `svitali/relocate-foreign-specs`); no open PR at the read; 8 unmerged — the seven of note 54 F18 and the chain tip `claude/harnessharness-r8.25`. The emitted act lines parse in the guard's grammar.

**BR-U — one act per unmerged branch (Q-L8 per action).** Ahead/behind against `main` `94ac1e0f` and `git cherry`, recomputed at drafting from local objects (no fetch), match note 54 F18's dispositions:

| act | branch | head SHA | ahead/behind · evidence | disposition |
|---|---|---|---|---|
| BR-U-1 | `codex/harnessharness-epoch5-smoke2` | `8694533db307229b361bc17ab47c8cbab0399e6a` | 1/766, cherry −1: patch-equivalent in main | delete |
| BR-U-2 | `codex/harnessharness-gate-g28g` | `50ff42c8363570ab273fae09168492e7d326aa51` | 1/814, cherry +1: a LEDGER edit and a placeholder `runner.commit` in `fp-wc7.json`, superseded by main's real pin; GATE-G28g PASSED on main | delete |
| BR-U-3 | `codex/harnessharness-ledger-chaintip` | `dc6b0e2ec6f3b325e908dba900c80dcd6fc1ebb2` | 1/906, cherry +1: a one-line LEDGER chainTip edit, superseded | delete |
| BR-U-4 | `codex/harnessharness-r6.2` | `60e840755a24ff6f062a0f6c90b7fa893ca33b11` | 5/906, cherry +5: `.gitleaks.toml`, BUILD_INDEX and LEDGER edits that main later evolved (PR #295 merged) | delete |
| BR-U-5 | `codex/hh-phase4-display` | `cd31828bd15235b637a10156269c1fac22b61aad` | 1/354, cherry −1: patch-equivalent (PR #427) | delete |
| BR-U-6 | `svitali/harnessharness-l4.5` | `9458f5458d4b2c91639d0d14941f76551eb2ad83` | 1/1449, cherry empty: a merge commit only (PR #191 → #192) | delete |
| — | `claude/experiments-spec` | `ffdb14c4f50effbf55edd148978352664996e8c3` | 24/909, cherry +24 | **kept** (Q-L53), no act. Its worktree is not in this repository's `git worktree list` at drafting; retiring the branch needs a new act and confirmation |

Precondition for every BR-U act: one backup bundle outside the repository, taken first from the repository root, its sha256 recorded in the execution log. The six heads are fetched into a private ref namespace, so no local branch or remote-tracking ref moves:

```sh
T=$(date -u +%Y%m%dT%H%MZ); mkdir -p "$HOME/hh-retained"
for b in codex/harnessharness-epoch5-smoke2 codex/harnessharness-gate-g28g codex/harnessharness-ledger-chaintip codex/harnessharness-r6.2 codex/hh-phase4-display svitali/harnessharness-l4.5; do
  git fetch --no-tags origin "+refs/heads/${b}:refs/hh-archive/${b}"
done
git bundle create "$HOME/hh-retained/branch-archive-$T.bundle" --glob=refs/hh-archive
shasum -a 256 "$HOME/hh-retained/branch-archive-$T.bundle"
```

Each fetched ref must equal the head SHA in the table above (`git rev-parse refs/hh-archive/<branch>`); a mismatch stops BR-U. Each frozen command is a leased delete, so a branch that moved is refused. After-state: `git ls-remote --heads origin <branch>` prints nothing. Rollback: `git fetch <bundle> "refs/hh-archive/<branch>:refs/hh-archive/<branch>"` if the ref is gone, then `git push origin refs/hh-archive/<branch>:refs/heads/<branch>`.

### Act order and credentials

1. Preconditions: HUMAN-H22 done; Pages deploy green on the merged `main`.
2. Repository acts in dependency order: GH-6 → GH-6b (after the GH-6B lines are confirmed) → GH-8 → GH-9-01…09 (GH-9-09 after REL-4) → GH-4 → GH-10 → GH-1 → GH-2 → GH-3 → GH-5 → GH-11.
3. Branch acts after the R8 chain merges: BR-M-01… then BR-U-1…6 (bundle first).
4. GitHub auth: `provided: yes/no` only, recorded per execution. No crates.io token is used by these acts. Spend: none.
5. Every command runs from the repository root of a clone at the presentation commit (the GH-9, GH-10 and BR-M lines name repository-relative paths).

### DEFERRALS rule (marker § DEFERRALS rule)

`bash scripts/deferrals-open.sh` at this draft lists 14 OPEN rows. None is scoped to the repository acts: they cover site units, reader docs, the external reference, test flakes, the release-asset member listing (DF-R8.21-1, owner R8.26) and checker temp files. R8.26 re-reads the list when it appends the release acts.

## Act lines (frozen at this readout commit; ADR-0456 Decision 3 grammar)

Not yet frozen: `BR-M-<k>` (appended at presentation with the pinned TSV) and `GH-6B-<alert number>` (appended after GH-6's count read). GH-7 has none (`not_run`).

- **act-frozen** act: GH-1 · command: `gh repo edit SteveVitali/HarnessHarness --homepage https://stevevitali.github.io/HarnessHarness/`
- **act-frozen** act: GH-2 · command: `gh repo edit SteveVitali/HarnessHarness --description "A Rust runtime and lab that treats the agent harness — the code around a model — as an experimental variable, and keeps a checkable receipt for every run."`
- **act-frozen** act: GH-3 · command: `gh repo edit SteveVitali/HarnessHarness --add-topic llm --add-topic ai-agents --add-topic benchmark --add-topic terminal-bench --add-topic reproducibility`
- **act-frozen** act: GH-4 · command: `gh repo edit SteveVitali/HarnessHarness --enable-discussions`
- **act-frozen** act: GH-5 · command: `UI: github.com/SteveVitali/HarnessHarness → Settings → General → Social preview → Edit → Upload an image… → og.png (1200×630, 7,820 bytes, sha256 18e3f06618a0b570c3d8add3e795feca5e546fd9f2dfb8a65db37aaeca737167, downloaded from https://stevevitali.github.io/HarnessHarness/assets/og.png)`
- **act-frozen** act: GH-6 · command: `gh repo edit SteveVitali/HarnessHarness --enable-secret-scanning && gh repo edit SteveVitali/HarnessHarness --enable-secret-scanning-push-protection`
- **act-frozen** act: GH-8 · command: `gh label create cli -R SteveVitali/HarnessHarness --color 1d76db --description "hh command-line client" && gh label create results-site -R SteveVitali/HarnessHarness --color 0e8a16 --description "The results site and its generator" && gh label create kernel -R SteveVitali/HarnessHarness --color 5319e7 --description "hh-kernel and the runtime crates" && gh label create plugins -R SteveVitali/HarnessHarness --color fbca04 --description "Packaged plugin variants" && gh label create release -R SteveVitali/HarnessHarness --color c5def5 --description "Release archives, crates.io publication and versioning" && gh label create claims -R SteveVitali/HarnessHarness --color b60205 --description "A published number or wording may be wrong; first priority" && gh label create reproduce -R SteveVitali/HarnessHarness --color 006b75 --description "A reproduction attempt or its result" && gh label create launch-feedback -R SteveVitali/HarnessHarness --color bfd4f2 --description "Feedback from the launch" && gh label create needs-triage -R SteveVitali/HarnessHarness --color ededed --description "Not yet triaged"`
- **act-frozen** act: GH-9-01 · command: `gh issue create -R SteveVitali/HarnessHarness --title "hh approval leases <run_id>" --body-file docs/build/reports/gh-acts/issues/01-approval-leases.md --label "good first issue" --label "cli"`
- **act-frozen** act: GH-9-02 · command: `gh issue create -R SteveVitali/HarnessHarness --title "hh config show" --body-file docs/build/reports/gh-acts/issues/02-config-show.md --label "good first issue" --label "cli"`
- **act-frozen** act: GH-9-03 · command: `gh issue create -R SteveVitali/HarnessHarness --title "hh completion for bash, zsh and fish, generated from the help table" --body-file docs/build/reports/gh-acts/issues/03-completion.md --label "help wanted" --label "cli"`
- **act-frozen** act: GH-9-04 · command: `gh issue create -R SteveVitali/HarnessHarness --title "Opt-in capture of the kernel's stderr" --body-file docs/build/reports/gh-acts/issues/04-kernel-stderr.md --label "good first issue" --label "cli"`
- **act-frozen** act: GH-9-05 · command: `gh issue create -R SteveVitali/HarnessHarness --title "Richer human rendering of hh run events" --body-file docs/build/reports/gh-acts/issues/05-human-run-events.md --label "good first issue" --label "cli"`
- **act-frozen** act: GH-9-06 · command: `gh issue create -R SteveVitali/HarnessHarness --title "hh-kernel --version and -V" --body-file docs/build/reports/gh-acts/issues/06-kernel-version-flag.md --label "good first issue" --label "kernel"`
- **act-frozen** act: GH-9-07 · command: `gh issue create -R SteveVitali/HarnessHarness --title "Docs: running HarnessHarness on Windows through WSL2" --body-file docs/build/reports/gh-acts/issues/07-windows-wsl2.md --label "good first issue" --label "documentation"`
- **act-frozen** act: GH-9-08 · command: `gh issue create -R SteveVitali/HarnessHarness --title "Docs: a local-model definition to shorten the README quickstart" --body-file docs/build/reports/gh-acts/issues/08-local-model-definition.md --label "good first issue" --label "documentation"`
- **act-frozen** act: GH-9-09 · command: `gh issue create -R SteveVitali/HarnessHarness --title "Docs: a cargo install route in getting-started, after the 0.2.0 release" --body-file docs/build/reports/gh-acts/issues/09-cargo-install-route.md --label "good first issue" --label "documentation"`
- **act-frozen** act: GH-10 · command: `git apply docs/build/reports/gh-acts/gh-10-issue-template-contact-link.patch`
- **act-frozen** act: GH-11 · command: `gh api -X PUT repos/SteveVitali/HarnessHarness/vulnerability-alerts && gh api -X PUT repos/SteveVitali/HarnessHarness/automated-security-fixes`
- **act-frozen** act: BR-U-1 · command: `git push origin --force-with-lease=refs/heads/codex/harnessharness-epoch5-smoke2:8694533db307229b361bc17ab47c8cbab0399e6a :refs/heads/codex/harnessharness-epoch5-smoke2`
- **act-frozen** act: BR-U-2 · command: `git push origin --force-with-lease=refs/heads/codex/harnessharness-gate-g28g:50ff42c8363570ab273fae09168492e7d326aa51 :refs/heads/codex/harnessharness-gate-g28g`
- **act-frozen** act: BR-U-3 · command: `git push origin --force-with-lease=refs/heads/codex/harnessharness-ledger-chaintip:dc6b0e2ec6f3b325e908dba900c80dcd6fc1ebb2 :refs/heads/codex/harnessharness-ledger-chaintip`
- **act-frozen** act: BR-U-4 · command: `git push origin --force-with-lease=refs/heads/codex/harnessharness-r6.2:60e840755a24ff6f062a0f6c90b7fa893ca33b11 :refs/heads/codex/harnessharness-r6.2`
- **act-frozen** act: BR-U-5 · command: `git push origin --force-with-lease=refs/heads/codex/hh-phase4-display:cd31828bd15235b637a10156269c1fac22b61aad :refs/heads/codex/hh-phase4-display`
- **act-frozen** act: BR-U-6 · command: `git push origin --force-with-lease=refs/heads/svitali/harnessharness-l4.5:9458f5458d4b2c91639d0d14941f76551eb2ad83 :refs/heads/svitali/harnessharness-l4.5`

<!-- agent-drafted:begin sha256=b0ed53d7036a3bdde1ae82ceaf766700a39a04f0190fcd129e0736550a52aa13 -->
**Agent-drafted summary (not a decision).** R8.25 drafted the repository acts for this gate; none has run, and R8.26 adds the release acts. Each act runs only after you confirm it by id.

The state read at drafting differs from the design note in three places:
- the homepage already points at the results site (GH-1 only adds the trailing slash);
- the licence already reads Apache-2.0;
- Dependabot alerts are off, so GH-11 turns them on before automated security fixes.

Secret scanning (GH-6) is required before launch. The tracked tree at the base commit holds one provider-shaped value class that could alert: AWS's documented example key, in four test files. The private-key headers in the TLS test fixtures alert only if non-provider patterns are switched on, which GH-6 does not do. Each alert that does fire is resolved by number through a GH-6B line you confirm after GH-6 runs. An alert outside the listed classes stays open for you.

Nine labels (five area, four triage) and nine first-issue drafts are ready. The branch acts delete the merged branches in leased batches, plus six unmerged branches with a backup bundle first; `claude/experiments-spec` stays. The merged-branch list is regenerated after HUMAN-H22 and pinned before you confirm it.
<!-- agent-drafted:end -->

## Decisions requested (each separate)

1. Each repository act by id: GH-1, GH-2, GH-3, GH-4, GH-5 (your UI upload), GH-6, GH-8, GH-9-01 … GH-9-09, GH-10, GH-11 — confirm or decline. GH-6 is not declinable (Q-L18). GH-7 stays `not_run` (Q-L52).
2. GH-6b: accept the alert classes and resolutions in § GH-6 and GH-6b; the per-alert GH-6B lines come to you for one confirmation after GH-6's count read.
3. BR-M: confirm the regenerated list by its pinned sha256 and row count, batch ids BR-M-01 … listed.
4. BR-U-1 … BR-U-6: confirm or decline each; `claude/experiments-spec` is kept.
5. The release acts REL-1 … REL-4, once R8.26 has appended them.
6. ADR-0484 (act-id forms, frozen-line timing, the branch recipe): acknowledge, or redirect.
7. Credentials: GitHub auth `provided: yes/no` for the execution session.


## Release acts REL-1 … REL-4 (appended by R8.26)

Appended by R8.26 (claude-code/claude-opus-5-5/subagent) at 2026-12-08T22:58:51Z. No act below has run, and R8.26 tagged, published, uploaded and released nothing. The rows follow note 54 F12, F13 and F20 and spec REQ-LD-127, REQ-LD-136…138 and REQ-LH-042. Each act runs only under a confirmation that names its id (REQ-LD-150). Frozen forms, the tag-date commit and REL-4's two confirmation records: [ADR-0485](../../adr/ADR-0485-release-acts-rel-1-4-frozen-forms-tag-date-and-cited-gates.md). Run ledger: `docs/build/runs/R8.26.md`.

### Pre-release evidence at the bump (R8.26, REQ-LD-122, REQ-LD-128)

Recorded at the bump commit `9a503db4` (`[workspace.package].version` 0.2.0, the last code change before the tag). The logs are in [`docs/build/reports/2026-12-08-r8.26-prerelease/`](../reports/2026-12-08-r8.26-prerelease/README.md).

- `bash scripts/bump-version.sh 0.1.0 0.2.0` printed: `workspace.package + 423 path-dep reqs in 53 manifests (cross-checked against cargo metadata)`; `Cargo.lock: 55 workspace entries 0.1.0 -> 0.2.0; 0 registry entries changed` (REQ-LD-121's verify leg).
- `bash scripts/check-publish-metadata.sh` → `OK — 50 publishable crates carry the full metadata set at v0.2.0/rust 1.94` (REQ-LD-020's hook).
- `cargo fmt --all --check` clean. `cargo build --workspace --all-targets`, then `cargo test --workspace --no-fail-fast`: 578 test-result lines, **4,933 passed, 0 failed, 47 ignored**, 8 min 52 s (REQ-LD-021, REQ-LD-122). No hard-coded `0.1.0` identity failed; nothing was suppressed.
- `cargo publish --workspace --dry-run` on the committed tree: exit 0, 50 crates packaged and verified, 4 min 12 s (2026-12-08T22:38:35Z–22:42:47Z) (REQ-LD-023, REQ-LD-128).
- `bash scripts/publish-order.sh --check-only --expect-count 50` (real crates.io reads, read-only): 50 publishable crates, 5 `publish = false`; verdicts at v0.2.0: **49 `ours-update`, 1 `free`** (`hharness-runner`), 0 `already-published` (REQ-LD-022, REQ-LD-126 verify legs).
- `bash scripts/check-docsrs.sh`: OK — 48 publishable crates with a library target document clean under their docs.rs settings (the two bin-only publishable crates have no library to document) (REQ-LD-128).

### The release act table (`R` = `SteveVitali/HarnessHarness`; `S` = the merged-main SHA)

Order (REQ-LH-042): VD-1 → the tag-date commit → REL-1 → REL-2 → asset verification → REL-4 → REL-3. Any failure stops the sequence (`blockedOn`), and the tag is never moved after a crate publishes.

**The tag-date commit (not an act id; operator ruling 2026-12-08T21:56:46Z).** The `[0.2.0]` heading takes the tag date when the tag is made. R8.26 does not make the tag, so the change happens in R8.27, as its first commit after HUMAN-H22. It is a docs-only PR that changes only the heading line `## [0.2.0] — 2026-12-08` to `## [0.2.0] — <the planned tag date, UTC>`, and the operator merges it. `S` is the `main` SHA after that merge. VD-1, REL-1 and REL-2 then run on the same UTC day. If the date rolls over before REL-2, REL-2's precondition fails, and the date commit, REL-1 and REL-2 repeat.

| act | what | precondition (read immediately before the act) | expected after-state · read | rollback |
|---|---|---|---|---|
| REL-1 | `release.yml` dispatch dry run on `main` (RV-25) | HUMAN-H22 done; the tag-date commit merged; VD-1 done. `git ls-remote origin refs/heads/main` = `S`. Required checks green on `S` (`gh api repos/R/commits/S/check-runs`). At `S`: `bash scripts/release-steps.sh version` → `0.2.0`; `bash scripts/check-changelog.sh 0.2.0` OK (a cited pending gate fails, DF-R8.25-1) | `gh run list -R R --workflow release.yml --event workflow_dispatch --limit 1 --json databaseId,headSha,status,conclusion`: `headSha` = `S`, `conclusion` success, all four `dist` legs green (`gh run view <id> -R R --json jobs`). `gh run download <id> -R R -D <scratch>`: each archive matches its `.sha256`; `tar -tzf` lists `hh`, `hh-kernel`, `hh-helper` and the five files `LICENSE-MIT`, `LICENSE-APACHE`, `README.md`, `THIRD_PARTY_NOTICES.md`, `CHANGELOG.md`; the glibc floor printed by the Linux legs ≤ 2.35; every member path tested with `claude_code_hit` from `scripts/dataset-scan.py` → 0 hits (DF-R8.21-1, the new release's leg) | none needed: a dispatch run uploads workflow artifacts only (`gh run cancel <id> -R R` while it runs) |
| REL-2 | annotated tag `v0.2.0` on `S`, pushed (REQ-LD-136) | REL-1 green. `git fetch origin main`, then `git rev-parse origin/main` = `S` = REL-1's `headSha`. No tag `v0.2.0` locally or on the remote (`git ls-remote --tags origin v0.2.0` prints nothing). `CHANGELOG.md` at `S` reads `## [0.2.0] — <date -u +%F now>`. The command runs from a clone whose `origin` is `R`, with no fetch between this read and the act | `git ls-remote origin refs/tags/v0.2.0 'refs/tags/v0.2.0^{}'`: the peeled SHA = `S`; `gh api repos/R/git/refs/tags/v0.2.0`. The tag run of `release.yml` is green and creates a **draft** release: `gh release view v0.2.0 -R R --json isDraft,assets` → `isDraft` true, four archives and `SHA256SUMS`. Asset verification: `gh release download v0.2.0 -R R -D <scratch>`, `sha256sum -c SHA256SUMS`, `tar -tzf` listings, and the `claude_code_hit` member check → 0 hits (DF-R8.21-1) | only before the first crate publishes: `gh release delete v0.2.0 -R R --yes && git push origin :refs/tags/v0.2.0 && git tag -d v0.2.0`. After any crate publishes, the tag is never moved or deleted; roll forward with a patch release (ADR-0459 §7) |
| REL-4 | crates publish by the agent under `--confirm` (Q-L66, REQ-LD-127) | REL-2 done and the assets verified. A clean checkout of the tag at `hh-v0.2.0`, a sibling of the records checkout (the ledger's `buildWorktree`), with `HEAD` = the tag's peeled commit (`git worktree add --detach ../hh-v0.2.0 v0.2.0`). This readout holds REL-4's confirmation in both forms (below). `bash scripts/publish-order.sh --check-only --expect-count 50` at the tag → 49 `ours-update` + 1 `free` (re-read now; any exit 3 stops). crates.io token: `provided: yes/no` only | the per-crate log names all 50 crates in topological order, each `published` or `skipped` (already at 0.2.0); `curl -s -A <UA> https://crates.io/api/v1/crates/<name>` → `versions[]` ∋ 0.2.0 for all 50 (the R8.27 release record, REQ-LD-129) | a published version is never replaced: `cargo yank --version 0.2.0 <crate>` is its own confirmed act, plus a patch release (ADR-0459 §7). A stopped run resumes by re-running the same frozen command (crates already at 0.2.0 are skipped) |
| REL-3 | publish the draft release as latest (Q-L51, REQ-LD-138) | REL-4 done: 50 of 50 at 0.2.0. The draft's assets are verified against `SHA256SUMS` (REL-2's after-state) | `gh release view v0.2.0 -R R --json isDraft` → false; `gh api repos/R/releases/latest --jq .tag_name` → `v0.2.0` | `gh release edit v0.2.0 -R R --draft=true`, then `gh release edit v0.1.0 -R R --latest` |

**REL-4's confirmation, in two forms.** The guard checks the execution against an `**act-confirmation**` line (ADR-0456 Decision 3). `publish-order.sh --publish` reads only an F20 entry in a `## Confirmations` section (note 54 F20; ADR-0459 §6). The coordinator records REL-4's confirmation both ways, with the same verbatim words and the same `verbatim_sha256`:
- an `**act-confirmation**` line that enumerates `REL-4`;
- under a `## Confirmations` heading appended to this readout, the entry `- act REL-4 · Operator: <name> · UTC: <date -u> · Channel: <channel> · Verbatim: "<the operator's words>" · verbatim_sha256: <sha256 of the words>`, with no `## ` heading after it before R8.27 runs REL-4.

If the two disagree, REL-4 is not confirmed.

**Credentials and spend.** GitHub auth for REL-1, REL-2 and REL-3, and the crates.io token for REL-4, are recorded as `provided: yes/no` only, per execution. Spend: none (public-repository Actions; crates.io publishing has no fee).

### DEFERRALS rule at the release acts

`bash scripts/deferrals-open.sh` at R8.26's dispatch listed 15 OPEN rows. Two are scoped to the release:
- DF-R8.25-1 (a CHANGELOG citation of a pending gate passed the checker) is DONE in this row (commit `b19d7476`).
- DF-R8.21-1 (release-asset members against the Claude Code package-path rule) is PARTIAL: the v0.1.0 leg is recorded by R8.26 (4 archives, 16 members, 0 hits). The v0.2.0 leg is in REL-1's and REL-2's after-state reads, which R8.27 runs.

The other 13 rows cover site units, reader docs, the external reference, test flakes, the write-up and checker temp files. None is scoped to the release acts.

### Act lines (frozen at this R8.26 commit; ADR-0456 Decision 3 grammar)

- **act-frozen** act: REL-1 · command: `gh workflow run release.yml -R SteveVitali/HarnessHarness --ref main`
- **act-frozen** act: REL-2 · command: `git tag -a v0.2.0 -m "HarnessHarness v0.2.0" origin/main && git push origin refs/tags/v0.2.0`
- **act-frozen** act: REL-4 · command: `bash scripts/publish-order.sh --publish --from-tag v0.2.0 --confirm ../MetaHarness-harnessharness-r8/docs/build/readouts/GATE-G44.md --act REL-4 --expect-count 50`
- **act-frozen** act: REL-3 · command: `gh release edit v0.2.0 -R SteveVitali/HarnessHarness --draft=false --latest`

<!-- agent-drafted:begin sha256=9cec5ac4a5740fbb6a0de311898e87eddff5eb0a09e2213d94cc0e93ea02902f -->
**Agent-drafted summary of the release acts (not a decision).** R8.26 bumped the workspace to 0.2.0 and drafted the four release acts. None has run: there is no tag, no release, no upload and no crates.io publish.

At the bump commit:
- the workspace tests pass at 0.2.0 (4,933 passed, 0 failed, 47 ignored);
- `cargo publish --workspace --dry-run` packages and verifies all 50 crates;
- crates.io reads say 49 of our crates take 0.2.0 as an update and `hharness-runner` is a new name;
- the docs.rs and publish-metadata checks pass.

The release runs in this order: the tag-date commit, then REL-1 (a dry run of the release workflow on `main`), REL-2 (the tag), asset checks, REL-4 (the crates publish) and REL-3 (making the draft release public).

Two forms differ from the design note:
- REL-2 tags `origin/main` rather than a typed SHA. The SHA changes when R8.27 merges the tag-date commit, so it cannot be known when you confirm. The precondition read pins it: `main` must equal the SHA REL-1 built.
- REL-4's confirmation is written twice: once for the guard and once in the form the publish script reads. Both carry the same words and hash.

The tag-date commit needs one merge from you after HUMAN-H22. REL-1 and REL-2 then run on the same UTC day.
<!-- agent-drafted:end -->

### Decisions requested (R8.26 addendum to item 5)

5a. Each release act by id: REL-1, REL-2, REL-4, REL-3. Confirm or decline each. REL-4 is recorded in both confirmation forms (above).
5b. The tag-date commit: R8.27 opens it as a docs-only PR after HUMAN-H22, you merge it, and REL-1 and REL-2 follow on the same UTC day. Acknowledge, or redirect.
5c. ADR-0485 (frozen forms, REL-2 on `origin/main` bound by its precondition read, REL-4's two records, passed-gate citations): acknowledge, or redirect.

## Presentation addendum — BR-M list (coordinator, 2026-12-09T01:03:47Z)

<!-- agent-drafted:begin sha256=d8e5e4f00971da8d5fcdc5107805b07e1fd10954c39db73b5d22705c7d090d69 -->
BR-M list regenerated by the coordinator after HUMAN-H22, with the recipe in Item 3b (`scripts/branch-select.sh`, read-only snapshot from a scratch bare clone; 2026-12-09T01:03:47Z).

- `main` in the snapshot: `94b4c6ca347a89ab9904832d21f76cc01ed791b1` (HUMAN-H22's merged SHA). 367 remote heads.
- **Merged list to confirm:** `docs/build/reports/gh-acts/20261209T0103Z-branches-merged.tsv`, **356 rows**, sha256 `f218e0daf3f685294e702b1f45594a3e48623526e79d9f851487b9dca4ac6973`. Eight leased atomic batches of at most 50: BR-M-01 … BR-M-08.
- **Excluded (2, worktree-backed):** `codex/harnessharness-r6.51` (Devin's checkout) and `svitali/relocate-foreign-specs` (the main MetaHarness checkout). No open PR at the read. The only other clones of the repository on this host are worktrees of the same repository, so one `--worktrees` covered them.
- **Unmerged (8), not in the list:** the six BR-U branches, `claude/experiments-spec` (kept, Q-L53), and the chain tip `claude/harnessharness-r8.27`.
- After-state: `git ls-remote --heads origin | wc -l` = 11 (`main` + 2 excluded + 8 unmerged) before BR-U runs, 5 after; no listed name remains.
<!-- agent-drafted:end -->

### Act lines (frozen at this presentation commit; ADR-0456 Decision 3 grammar)

- **act-frozen** act: BR-M-01 · command: `git push --atomic origin $(sed -n '1,50p' docs/build/reports/gh-acts/20261209T0103Z-branches-merged.tsv | awk '{printf "--force-with-lease=refs/heads/%s:%s ", $1, $2}') $(sed -n '1,50p' docs/build/reports/gh-acts/20261209T0103Z-branches-merged.tsv | awk '{printf ":refs/heads/%s ", $1}')`
- **act-frozen** act: BR-M-02 · command: `git push --atomic origin $(sed -n '51,100p' docs/build/reports/gh-acts/20261209T0103Z-branches-merged.tsv | awk '{printf "--force-with-lease=refs/heads/%s:%s ", $1, $2}') $(sed -n '51,100p' docs/build/reports/gh-acts/20261209T0103Z-branches-merged.tsv | awk '{printf ":refs/heads/%s ", $1}')`
- **act-frozen** act: BR-M-03 · command: `git push --atomic origin $(sed -n '101,150p' docs/build/reports/gh-acts/20261209T0103Z-branches-merged.tsv | awk '{printf "--force-with-lease=refs/heads/%s:%s ", $1, $2}') $(sed -n '101,150p' docs/build/reports/gh-acts/20261209T0103Z-branches-merged.tsv | awk '{printf ":refs/heads/%s ", $1}')`
- **act-frozen** act: BR-M-04 · command: `git push --atomic origin $(sed -n '151,200p' docs/build/reports/gh-acts/20261209T0103Z-branches-merged.tsv | awk '{printf "--force-with-lease=refs/heads/%s:%s ", $1, $2}') $(sed -n '151,200p' docs/build/reports/gh-acts/20261209T0103Z-branches-merged.tsv | awk '{printf ":refs/heads/%s ", $1}')`
- **act-frozen** act: BR-M-05 · command: `git push --atomic origin $(sed -n '201,250p' docs/build/reports/gh-acts/20261209T0103Z-branches-merged.tsv | awk '{printf "--force-with-lease=refs/heads/%s:%s ", $1, $2}') $(sed -n '201,250p' docs/build/reports/gh-acts/20261209T0103Z-branches-merged.tsv | awk '{printf ":refs/heads/%s ", $1}')`
- **act-frozen** act: BR-M-06 · command: `git push --atomic origin $(sed -n '251,300p' docs/build/reports/gh-acts/20261209T0103Z-branches-merged.tsv | awk '{printf "--force-with-lease=refs/heads/%s:%s ", $1, $2}') $(sed -n '251,300p' docs/build/reports/gh-acts/20261209T0103Z-branches-merged.tsv | awk '{printf ":refs/heads/%s ", $1}')`
- **act-frozen** act: BR-M-07 · command: `git push --atomic origin $(sed -n '301,350p' docs/build/reports/gh-acts/20261209T0103Z-branches-merged.tsv | awk '{printf "--force-with-lease=refs/heads/%s:%s ", $1, $2}') $(sed -n '301,350p' docs/build/reports/gh-acts/20261209T0103Z-branches-merged.tsv | awk '{printf ":refs/heads/%s ", $1}')`
- **act-frozen** act: BR-M-08 · command: `git push --atomic origin $(sed -n '351,356p' docs/build/reports/gh-acts/20261209T0103Z-branches-merged.tsv | awk '{printf "--force-with-lease=refs/heads/%s:%s ", $1, $2}') $(sed -n '351,356p' docs/build/reports/gh-acts/20261209T0103Z-branches-merged.tsv | awk '{printf ":refs/heads/%s ", $1}')`

## Signature   <!-- appended at signing; nothing above is edited or deleted -->

Operator decisions (verbatim, received 2026-12-09T01:05:38Z via the Claude Code orchestrator session structured-question dialog), each enumerating its act ids in the question it answers:
- Repository acts GH-1, GH-2, GH-3, GH-4, GH-5 (operator UI upload), GH-6, GH-8, GH-9-01 … GH-9-09, GH-10, GH-11: "Confirm all 19 (Recommended)" (verbatim_sha256 cdb5b2a47fe52ff26ae35bf321a78e5723c4a23de464e2107b19c482e1116058). GH-7 stays `not_run{pending_chain_tooling_verification}` (Q-L52).
- Branch acts BR-M-01 … BR-M-08 (list `docs/build/reports/gh-acts/20261209T0103Z-branches-merged.tsv`, 356 rows, sha256 f218e0daf3f685294e702b1f45594a3e48623526e79d9f851487b9dca4ac6973) and BR-U-1 … BR-U-6 (backup bundle first; `claude/experiments-spec` kept): "Confirm all 14 (Recommended)" (verbatim_sha256 1f02a54e4dc644c468add25b004c9baa1f3a7b0f44bc21c5b05ad4539dfac53f).
- Release acts REL-1, REL-2, REL-4, REL-3, in the order REL-1 → REL-2 → asset verification → REL-4 → REL-3: "All four; I'll add a token (Recommended)" (verbatim_sha256 20df3cf39f8e8b91f8cb37d5886b9b2b2ada589865dbf82934864b729928e111). crates.io token: provided: no at signing; the operator adds it to the operator env file before REL-4, and R8.27 records provided: yes/no at execution. GitHub auth: provided: yes.
- Acknowledgements (decisions 2, 5b, 5c, 6, 7): the GH-6b alert classes and resolutions (per-alert GH-6B lines return for one confirmation after GH-6); ADR-0484; ADR-0485; the docs-only tag-date PR before REL-1: "Acknowledge and confirm (Recommended)" (verbatim_sha256 15225012b0d63ca9cd5c0fe7946e7fe66962c9270dba24da265103f12aa08720).
GATE DECISIONS row: 2026-12-09T01:05:38Z · GATE-G44
Operator confirmation of agent-drafted text (verbatim, 2026-12-09T01:05:38Z): "Acknowledge and confirm (Recommended)" (verbatim_sha256 15225012b0d63ca9cd5c0fe7946e7fe66962c9270dba24da265103f12aa08720) — covers sha256:b0ed53d7036a, sha256:9cec5ac4a574, sha256:d8e5e4f00971
Signed by: the operator. Recorded by claude-code/claude-opus-5-5/orchestrator, which does not sign.

## Act confirmations — appended at signing 2026-12-09T01:06:07Z   <!-- dated append; nothing above is edited or deleted -->

- **act-confirmation** acts: GH-1, GH-2, GH-3, GH-4, GH-5, GH-6, GH-8, GH-9-01, GH-9-02, GH-9-03, GH-9-04, GH-9-05, GH-9-06, GH-9-07, GH-9-08, GH-9-09, GH-10, GH-11 · utc: 2026-12-09T01:05:38Z · operator: the operator · channel: Claude Code orchestrator session structured-question dialog · verbatim: "Confirm all 19 (Recommended)" · verbatim_sha256: cdb5b2a47fe52ff26ae35bf321a78e5723c4a23de464e2107b19c482e1116058
- **act-confirmation** acts: BR-M-01, BR-M-02, BR-M-03, BR-M-04, BR-M-05, BR-M-06, BR-M-07, BR-M-08, BR-U-1, BR-U-2, BR-U-3, BR-U-4, BR-U-5, BR-U-6 · utc: 2026-12-09T01:05:38Z · operator: the operator · channel: Claude Code orchestrator session structured-question dialog · verbatim: "Confirm all 14 (Recommended)" · verbatim_sha256: 1f02a54e4dc644c468add25b004c9baa1f3a7b0f44bc21c5b05ad4539dfac53f
- **act-confirmation** acts: REL-1, REL-2, REL-4, REL-3 · utc: 2026-12-09T01:05:38Z · operator: the operator · channel: Claude Code orchestrator session structured-question dialog · verbatim: "All four; I'll add a token (Recommended)" · verbatim_sha256: 20df3cf39f8e8b91f8cb37d5886b9b2b2ada589865dbf82934864b729928e111

## Confirmations   <!-- note 54 F20 form read by scripts/publish-order.sh; same words and hash as the REL-4 act-confirmation line above -->

- act REL-4 · Operator: the operator · UTC: 2026-12-09T01:05:38Z · Channel: Claude Code orchestrator session structured-question dialog · Verbatim: "All four; I'll add a token (Recommended)" · verbatim_sha256: 20df3cf39f8e8b91f8cb37d5886b9b2b2ada589865dbf82934864b729928e111

### Act executions — appended by R8.27   <!-- dated append inside § Confirmations (a `###` heading, so the REL-4 F20 entry above stays in its section until REL-4 runs; coordinator instruction 2026-12-09); nothing above is edited or deleted -->

Appended by R8.27 (claude-code/claude-opus-5-5/subagent) as each act ran, in the guard's act-readout grammar. Each executed `command:` is byte-equal to its `act-frozen` line above. GitHub auth provided: yes (the operator's existing `gh` CLI login; no token value read or recorded). Run ledger: `docs/build/runs/R8.27.md`; release record: `docs/build/reports/2026-12-09-v0.2.0-release-record.md`.

VD-1 (deploy verification; not an act id, no confirmation needed) ran first, 2026-12-09T02:07:08Z–02:07:22Z, after the tag-date PR #474 merged (`main` = `963dde571b581ac4e43b9b66430eb031d6d773cb`, Pages run 48210271046 push success at that SHA): `python3 scripts/site/verify-deploy.py --commit 963dde571b581ac4e43b9b66430eb031d6d773cb` exit 0 → `verified`, 96 files, 0 mismatches, local tree sha256 = remote tree sha256 = `91eb7b57670400a382592946b317edf25c7e01883d33ff99e5aeaf6502feeb09`; record `docs/build/reports/site/2026-12-09-deploy-verify-963dde57.json` (`hh-site-deploy-verify/1`, mode deploy).

- **act-executed** act: REL-1 · utc: 2026-12-09T02:52:01Z · command: `gh workflow run release.yml -R SteveVitali/HarnessHarness --ref main` · confirmation: acts REL-1, REL-2, REL-4, REL-3 · utc 2026-12-09T01:05:38Z · verbatim_sha256 20df3cf39f8e8b91f8cb37d5886b9b2b2ada589865dbf82934864b729928e111 · precondition reads 2026-12-09T02:51:57Z–02:51:59Z: HUMAN-H22 DONE (GATE DECISIONS 2026-12-09T01:01:41Z); tag-date commit merged (PR #474) and VD-1 verified; `git ls-remote origin refs/heads/main` = S = 963dde571b581ac4e43b9b66430eb031d6d773cb; required checks on S (ruleset contexts build · test · fmt · drift ubuntu-latest and macos-latest, cargo-deny, gitleaks) all completed success in CI run 48210271055, plus the pages check success; at S `bash scripts/release-steps.sh version` (S's Cargo.toml) → 0.2.0; `bash scripts/check-changelog.sh --ref S 0.2.0` → OK (33 bullets, 62 cited ids); S's CHANGELOG heading `## [0.2.0] — 2026-12-09` · result: exit 0, run 48216459578 (workflow_dispatch) · after-state read 2026-12-09T02:58:45Z–02:58:51Z: `gh run list -R SteveVitali/HarnessHarness --workflow release.yml --event workflow_dispatch --limit 1` → databaseId 48216459578, headSha = S, status completed, conclusion success; jobs: the four `dist` legs success, `GitHub Release draft (tag only)` skipped (a dispatch run creates no release); `gh run download 48216459578 -D <scratch>`: 4 archives, each sha256 equals its `.sha256` file (aarch64-apple-darwin 6c41de92bf790b6c…, aarch64-unknown-linux-gnu 0c12b55d6d15b53a…, x86_64-apple-darwin b4a518d20d34d13d…, x86_64-unknown-linux-gnu 166f5943200ffb25…); `tar -t` lists 9 members per archive (the directory, `hh`, `hh-kernel`, `hh-helper`, `LICENSE-MIT`, `LICENSE-APACHE`, `README.md`, `THIRD_PARTY_NOTICES.md`, `CHANGELOG.md`), none missing; glibc floor printed by both Linux legs GLIBC_2.34 (limit 2.35) for each of `hh`, `hh-kernel`, `hh-helper`; smokes `hh --help` ok and sibling-discovery `hh doctor` ok on aarch64-apple-darwin, aarch64-unknown-linux-gnu and x86_64-unknown-linux-gnu, skipped on x86_64-apple-darwin (cross-built on macos-latest, printed by the workflow); `claude_code_hit` from `scripts/dataset-scan.py` over all 36 member paths → 0 hits (DF-R8.21-1, v0.2.0 dry-run leg) — matches the frozen expected after-state
- **act-executed** act: REL-2 · utc: 2026-12-09T02:59:23Z · command: `git tag -a v0.2.0 -m "HarnessHarness v0.2.0" origin/main && git push origin refs/tags/v0.2.0` · confirmation: acts REL-1, REL-2, REL-4, REL-3 · utc 2026-12-09T01:05:38Z · verbatim_sha256 20df3cf39f8e8b91f8cb37d5886b9b2b2ada589865dbf82934864b729928e111 · precondition reads 2026-12-09T02:59:20Z, run from the records checkout whose `origin` is https://github.com/SteveVitali/HarnessHarness.git, no fetch between the read and the act: REL-1 run 48216459578 conclusion success with headSha S; `git fetch origin main` then `git rev-parse origin/main` = 963dde571b581ac4e43b9b66430eb031d6d773cb = S = REL-1's headSha; no tag v0.2.0 locally (`git tag -l v0.2.0` empty) or on the remote (`git ls-remote --tags origin v0.2.0` empty); CHANGELOG at S reads `## [0.2.0] — 2026-12-09` = `date -u +%F` 2026-12-09 · result: exit 0, `[new tag] v0.2.0 -> v0.2.0` · after-state read 2026-12-09T02:59:30Z–03:06:33Z: `git ls-remote origin refs/tags/v0.2.0 'refs/tags/v0.2.0^{}'` → tag object 643c093854d84df793d22d21b4e586c0d94c104c, peeled 963dde571b581ac4e43b9b66430eb031d6d773cb = S; `gh api repos/SteveVitali/HarnessHarness/git/refs/tags/v0.2.0` → object type tag, sha 643c093854d84df793d22d21b4e586c0d94c104c (annotated, message "HarnessHarness v0.2.0", tagger date 2026-12-09T02:59:23Z, target commit S); tag run 48217388153 (push, headSha S): the four `dist` legs and `GitHub Release draft (tag only)` success, glibc floor GLIBC_2.34 on both Linux legs; `gh release view v0.2.0 -R SteveVitali/HarnessHarness` → isDraft true, isPrerelease false, five assets (four archives of 13,594,617 / 14,219,979 / 14,916,910 / 16,250,706 bytes and SHA256SUMS of 444 bytes). Asset verification: `gh release download v0.2.0 -D <scratch>`, `shasum -a 256 -c SHA256SUMS` → 4 × OK; `tar -t` → 9 members per archive, none of the 8 required files missing; `claude_code_hit` over all 36 member paths → 0 hits (DF-R8.21-1, v0.2.0 release leg); release body = `release-steps.sh notes 0.2.0` over S's CHANGELOG (7,492 bytes) plus one trailing newline, no "signed" wording — matches the frozen expected after-state
