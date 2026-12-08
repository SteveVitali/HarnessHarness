# GATE-G44 — External acts: release + repository, per-act confirmations · readout
Status: PENDING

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
