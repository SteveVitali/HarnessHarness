# 52_reader-docs-design — Reader documentation set and style
Stream: C
Researched: 2026-11-29 (inspection, prototypes and runs 21:06Z–21:22Z UTC)
Author: Devin fresh-context subagent (launch program row C3)
Ledger rows covered: C3
Repository baseline: `844f199d` (`main`, #431), worktree `claude/launch-spec`; no tracked file modified. Prototypes ran in a detached scratch worktree `/tmp/hh-C3/wt` (created with `git worktree add --detach`, removed with `git worktree remove --force` at 21:21:48Z) and in an independent code-only clone `/tmp/hh-C3/sp/HarnessHarness` (not a worktree of this repository). Scratch files remain under `/tmp/hh-C3/`.
Confidence overall: medium-high (pins, anchors, commands and prototypes are executed; page outlines, copy and checker legs are design proposals; GitHub rendering of the hero `<picture>` and Mermaid accessibility metadata is not observed)

This note answers row C3 of the [launch research ledger](../launch-research-ledger.md):
what the reader documentation set should be, how the README can become
reader-first without breaking a single pinned byte, which new pages exist and
what each may say, how diagrams are made and kept valid, which style rules
govern the prose, how the CHANGELOG is backfilled without fabrication, how a
cold reader tests the result, and how the work slices into tickets. It
consumes C1 ([50_docs-inventory](../research/50_docs-inventory.md), pins and
staleness), C2 ([51_docs-ia-moves](51_docs-ia-moves.md), tree and sequencing),
A1 ([43_results-inventory](../research/43_results-inventory.md), the claims
register CL-01…CL-19 and the do-not-claim list) and B2
([47_plain-language-layer](47_plain-language-layer.md), generated sentences,
`scripts/glossary.json`, `plain_banned`). It also uses D1/D2
([53](../research/53_cli-release-ground-truth.md), [54](54_cli-release-design.md)),
E1 ([55](../research/55_security-legal-preflight.md)) and A2
([44](../research/44_hf-board-reference.md)). Rows A3 (gap diagnosis) and B3
(site visual design) were not complete at writing; everything that depends on
them is marked as a dependency rather than designed here.

The audience is the HN / X / GitHub reader: technical, skeptical and
time-poor. The design test for every page is the brief's thesis T7: can a
newcomer learn what HarnessHarness is, what it found and how to try it from
the README and site alone in about five minutes?

## Findings

### F1 — The README's pinned bytes are few and exact; everything else is free
Claim: Three consumers read `README.md` (`check-position.sh`, `check-quickstart.sh`, `live-verify.sh quickstart-live`) plus the `test-check-position.sh` mutations; the pinned content is the spine block, the two quickstart blocks and five exact substrings, and none pins the spine's position, the title, the intro or any heading outside the blocks.
Status: VERIFIED
Evidence kind: source inspection
Evidence: `grep -ln README.md scripts/check-*.sh scripts/ci/test-check-*.sh scripts/live-verify.sh` at `844f199d` (21:22Z): only `check-position.sh`, `check-quickstart.sh`, `test-check-position.sh` and `live-verify.sh` read the **root** README (`check-trace.sh` and `check-examples.sh` read `docs/README.md` and `scripts/examples/README.md`). [check-position.sh](../../scripts/check-position.sh) L200–226 (`entries` leg over the marked spine only: each of `Run a useful task`, `Inspect a recorded result`, `Learn offline` exactly once, shape `- **E** — *state*`, `troubleshooting|report`, the site URL exactly once and only with a publication record) and L421–424 (record link and `not outside-verified`). [check-quickstart.sh](../../scripts/check-quickstart.sh) L36–76 (awk extraction of the ```` ```sh ```` fence between the literal marker lines; requires `https://github.com/SteveVitali/HarnessHarness.git`; asserts `"connectivity":"ok"`, `"class":"lifecycle.run.finished"`, `"status":"succeeded"`, `"stop_reason":{"kind":"completed"}`). [live-verify.sh](../../scripts/live-verify.sh) L1348–1380 (`quickstart-live` markers). [test-check-position.sh](../../scripts/ci/test-check-position.sh) L102 and L194 (`sed` on `**Run a useful task**`), L106–113 (exact two-line string `[troubleshooting](docs/getting-started.md#troubleshooting) or a\n[report](CONTRIBUTING.md)`), L257–264 (mutation (g), first occurrence of `[phase-1 execution-surface replay record](docs/results/phase1-execution-surface-replay.md)`), L311–318 (mutation (m), first occurrence of `](https://stevevitali.github.io/HarnessHarness/)`). Current README: spine L24–56, quickstart L67–88, quickstart-live L114–124.
Retrieved: 2026-11-29T21:13Z–21:22Z
Implication for the spec: The README rewrite keeps the three marked blocks and the five substrings; it may move the spine below a reader-first opening (C1 F3 confirmed) and rewrite everything else. The pin-preservation table in §D1.3 below is the contract.
Outline delta: CONFIRMS OL-13; CONFIRMS C1 REQ-LC-001…003.
Limitations: `live-verify.sh quickstart-live` was read, not executed (it dials a local model).

### F2 — A results-site link above the spine silently disables mutation (m); a reference-style link does not
Claim: Because mutations (g) and (m) replace the *first* occurrence of their byte string in the whole README, a reader-first section that links the site (or the phase-1 record) in inline form above the spine makes the mutation hit the wrong occurrence, the spine stays intact, and `test-check-position.sh` fails with "expected failure, got pass"; the same link written reference-style (`[results site][site]` with a `[site]:` definition at the end) leaves the self-test green.
Status: VERIFIED
Evidence kind: recorded execution
Evidence: Scratch worktree `/tmp/hh-C3/wt` at `844f199d`. Run 1 (2026-11-29T21:13:37Z): inserted `See the [results site](https://stevevitali.github.io/HarnessHarness/) for the findings.` above `<!-- spine:begin -->`; `bash scripts/check-position.sh` → "OK — 14 leg(s) green"; `bash scripts/ci/test-check-position.sh` → `FAIL — (m) spine loses the site link: expected failure, got pass`, rc 1. Run 2 (21:13:52Z): same sentence as `[results site][site]` plus `[site]: https://stevevitali.github.io/HarnessHarness/` at the end → check-position OK; self-test rc 0, 37 `ok` lines, 0 FAIL. Logs `/tmp/hh-C3/tcp2.log`.
Retrieved: 2026-11-29T21:13Z
Implication for the spec: A reader-first README is exactly the edit that trips this hazard (a "see the results" link and a site badge are the first things it adds). Two requirements follow: an interim authoring rule (outside the spine, the README never contains the three mutated byte strings; links to the site and the record use reference style) and a self-test strengthening (mutations operate inside the extracted spine block and assert the failing leg id, extending C1 REQ-LC-020). After the strengthening, the interim rule relaxes.
Outline delta: EXTENDS OL-13, OL-24 — a new instance of C1 F4's "mutation passes for an incidental reason", triggered by the rewrite itself.
Limitations: Mutation (b)/(no-entry) uses `sed` without `g`; a second `**Run a useful task**` outside the spine on a different line would be replaced too and the mutation would still fail correctly, so only (g) and (m) were exercised.

### F3 — A full reader-first README draft passes every README checker with the blocks byte-identical
Claim: The draft in §D1.2 (title, value line, badges, hero, instrument paragraph, Why, three generated findings, HF relationship paragraph, Try it, the spine renamed "Readiness at a glance", Documentation, Contributing with a non-affiliation sentence, License) passes `check-position.sh` (14 legs) and `test-check-position.sh` (37 ok), keeps both quickstart blocks byte-identical, preserves every inbound anchor, and has zero hits against `banned`, `record_banned`, `site_banned` and B2's `plain_banned`.
Status: VERIFIED (checker conformance of the draft); UNVERIFIED (reader quality, GitHub render)
Evidence kind: recorded execution
Evidence: Draft `/tmp/hh-C3/README.draft.md` copied over the scratch worktree README (2026-11-29T21:19:30Z): check-position "OK — 14 leg(s) green"; self-test rc 0, 37 ok. A stdlib script (21:20Z) compared the `quickstart` and `quickstart-live` blocks with `git show HEAD:README.md` → "identical" both; the wrapped troubleshooting/report string present; each of the three mutated substrings occurs once, inside the spine; heading slugs include `try-an-offline-run`, `connect-a-local-model`, `documentation`, `license`; word-bounded scan with the lexicon's four lists (`scripts/claims-lexicon.json`) and B2 F9's `plain_banned` list → 0 hits each. `bash scripts/check-living-docs.sh` → OK, 607 files. `check-quickstart.sh` itself was not run on the draft (it reads committed HEAD and committing is outside this row's limits); the block bytes are identical to the block it passed at baseline (C1 F5) and that block was re-executed in F5.
Retrieved: 2026-11-29T21:19Z–21:21Z
Implication for the spec: The README rewrite needs **no checker change** if it follows §D1. The only checker changes are deliberate strengthenings (F2, C1 REQ-LC-020/021).
Outline delta: CONFIRMS OL-13 is achievable within the pins.
Limitations: The draft's findings text is B2's scratch-rendered sentences under B2 OQ-2(a) (strict precision). Its links to pages that do not exist yet (concepts, tutorial, FAQ, …) were not resolved by any checker (check-position resolves spine links only).

### F4 — Inbound anchors that a rewrite must keep, including one C2 would break
Claim: Living docs link `README.md#try-an-offline-run` (5), `#connect-a-local-model` (3) and `#documentation` (1); `status.md#availability` (1), `#how-to-read-the-evidence` (4) and `#replay-and-client-compatibility` (3); and a frozen note links `docs/README.md#how-documentation-changes`, which C2 F12's proposed heading "For maintainers: how documentation changes" would no longer produce.
Status: VERIFIED
Evidence kind: source inspection
Evidence: `git grep -n 'README.md#'` and `git grep -ohE 'status\.md#[a-z0-9-]+'` at `844f199d` (21:16Z): `docs/evidence.md:72`, `docs/getting-started.md:11,24,129,152`, `docs/reference.md:96`, `docs/status.md:4`, `spikes/README.md:4`, `crates/AGENTS.md:6`; `docs/reference.md:148` (`#availability`); `docs/design/15_examples-and-maintenance.md:83` (`../README.md#how-documentation-changes`, a frozen accepted note). No checker verifies anchors (C1 F19 item 2).
Retrieved: 2026-11-29T21:16Z
Implication for the spec: Keep the headings "Try an offline run", "Connect a local model", "Documentation" and "License" in the README; keep "Availability", "How to read the evidence" and "Replay and client compatibility" in `status.md`; and C2's `docs/README.md` restructure must keep an H2 or H3 literally titled "How documentation changes" (for example under a "For maintainers" section). The anchor leg (C1 REQ-LC-017) then guards this permanently.
Outline delta: EXTENDS OL-13, OL-14, OL-15; CORRECTS C2 F12 item 1 (heading text).
Limitations: GitHub-style slugging approximated in Python; links from `docs/build/` and `docs/tickets/` to README anchors were counted separately (1 to `#try-an-offline-run` in a JSON report, none affected).

### F5 — The JSON-RPC quickstart must stay; a code-only clone runs it; first-build time ranges from under a minute to over ten
Claim: `hh run start`/`hh run submit` can only send text blocks, so the README's `completed` evidence still needs the raw JSON-RPC `invoke hh.submit`; a blob-less sparse clone that excludes `docs/build/` builds the CLI and kernel and completes the quickstart with all four asserted outputs; measured debug-build wall times now span 42 s to 10 min 37 s depending on host load and cache state.
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence: [cli.rs](../../crates/hh-cli/src/cli.rs) `cmd_run_start` L1811–1860 (input is `text_block(...)` only) and `cmd_run_submit` L2655–2680 (positional text or stdin text only); D1 F7 (`hh run start` on the fixture → `format_failure`). Execution `/tmp/hh-C3/sparse-qs.sh` (start 2026-11-29T21:08:09Z): `git clone --filter=blob:none --sparse file://<repo>`; `git checkout 844f199d`; `git sparse-checkout set --no-cone '/*' '!/docs/build/'` → `docs/build` absent; `CARGO_TARGET_DIR=/tmp/hh-C3/target /usr/bin/time -p cargo build -p hharness-cli -p hharness-kernel` → 53 crates, "Finished … in 42.28s", real 42.36 s, user 146.38 s (Apple M3 Pro, 12 cores, load average 13.9–24.8, warm cargo registry); `hh doctor` → `"connectivity":"ok"`; the README's four JSON-RPC requests piped to `hh-kernel serve` → `"class":"lifecycle.run.finished"`, `"status":"succeeded"`, `"stop_reason":{"kind":"completed"}` (finished 21:09:04Z; `/tmp/hh-C3/run.out`). Other samples: audit 7 min 28 s (brief §3 §1.4); C1 F5 ≈ 8.5 min for the whole check-quickstart; D1 F8 10 min 37 s under load 41–52. The local `file://` clone printed "filtering not recognized by server, ignoring", so its `.git` size (243 MB) is not representative; E1 F15 measured the GitHub code-only clone at 26 MB `.git`, 96 MB on disk.
Retrieved: 2026-11-29T21:08Z–21:09Z
Implication for the spec: Keep the quickstart block byte-identical (recommended) and offer the code-only clone as a two-line alternative above it; give the build time as a cited, dated range, never "5 minutes"; route the "5-minute" promise to the release-binary path. Moving the code-only clone *into* the block is a legitimate option (the block still contains the clone URL, and the sequence ran) but changes what CI tests; it is OQ-C3-2.
Outline delta: CONFIRMS OL-13/OL-17 (D1 F7 constraint); EXTENDS OL-22 with a fast-host sample and a verified code-only quickstart.
Limitations: One host, warm registry, one sample; `--sparse` against GitHub (not `file://`) was not run here (E1 ran it); a cold-registry and Linux timing are E2's.

### F6 — The release-binary route cannot be the README's first step until v0.2.0 ships sibling discovery
Claim: The v0.1.0 archive's `hh` cannot find the `hh-kernel` beside it, and no archive carries the fixture definition, so a "download and run" route in the README is honest only after D2's discovery fix ships in v0.2.0, and it can promise `hh doctor` and `hh --help`, not the scripted run, unless the fixture is fetched separately.
Status: VERIFIED (v0.1.0 behaviour, by D2's execution); UNVERIFIED (v0.2.0 behaviour)
Evidence kind: source inspection (of recorded executions)
Evidence: D2 F4 (2026-11-29T20:49:53Z: extracted v0.1.0 aarch64 archive, `hh doctor` with `HH_KERNEL_CMD` unset → `infrastructure_failure` "spawn hh-kernel: No such file or directory", rc 70); D2 F13/REQ-LD-131 (archive contents: binaries plus licence texts, README, notices, CHANGELOG — no fixture); D2 REQ-LD-133 (glibc floor, unsigned macOS binaries with `xattr -d com.apple.quarantine` guidance); [getting-started.md](../getting-started.md) L191–194 ("The tutorial's fixture is in the source repository").
Retrieved: 2026-11-29T21:05Z (notes read)
Implication for the spec: The README's "Download a release" subsection lands with or after the v0.2.0 release record, says what the archive can do on its own (doctor, help), and links getting-started for the fixture. A marked `quickstart-release` block is exercised once per release by a network-using check recorded in the release record and E2's clean-clone timing, not in per-PR CI.
Outline delta: EXTENDS OL-13, OL-17, OL-18 (ordering README after the release).
Limitations: The v0.2.0 archive's inner directory layout is not yet defined; the subsection's exact commands are written at release time.

### F7 — The EX-02 tutorial command works, but nothing a reader can see shows the analysis
Claim: `cargo test -p hharness --test r5_29 ex02` runs the two-task, two-arm, five-replicate lesson green (5 tests) even from the code-only clone, but the test prints no report, the CLI exposes only `experiment register|expand|open` (not the `next/claim/launch/settle/close` steps the recipe drives), and the lesson's grades are pinned synthetic sequences, so a narrative tutorial needs an opt-in report output and must label the grades as synthetic.
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence: Execution in `/tmp/hh-C3/sp/HarnessHarness` (code-only clone, `844f199d`), started 2026-11-29T21:13:04Z: `cargo test -p hharness --test r5_29 ex02` → "5 passed; 0 failed … 2 filtered out; finished in 23.06s", real 28.95 s, rc 0 (`/tmp/hh-C3/ex02.log`). [r5_29.rs](../../crates/hharness/tests/r5_29.rs) L111–142 (`ex02_card_runs_the_informative_lesson` asserts check ids; no output). [examples.rs](../../crates/hharness/src/examples.rs) L1546–1600 (`ex02`: one recipe per task, 2 arms × `replicates`, `run_recipe`). CLI dispatch [cli.rs](../../crates/hh-cli/src/cli.rs) L1015–1165: the `experiment` noun has `register`, `expand`, `open` only. [ex-02.json](../../scripts/examples/ex-02.json) `fixture_label` "synthetic Lab fixture — declared instrument verdicts over scripted-lane subjects; teaching evidence, never study or efficacy evidence"; [ex-02-fixture.json](../../scripts/examples/ex-02-fixture.json) `grades` (pinned boolean sequences per task × arm), `prior` `beta{1,1}`. [experiments.md](../experiments.md) L26–38 names the stages register→expand→open→next→claim→launch→settle→close.
Retrieved: 2026-11-29T21:13Z–21:17Z
Implication for the spec: The tutorial is a guided run of the checked card, a walk through the card and fixture, a deliberate stale-pin refusal, and a reading of the report. The report needs a small, test-only, opt-in output (for example `HH_EXAMPLE_REPORT=<path>` makes the EX-02 test write `r.to_json()`), with a regression test. The tutorial must not imply that the CLI drives a full experiment.
Outline delta: CONFIRMS OL-16 (tutorial base); EXTENDS it with the honesty constraints.
Limitations: The report JSON's reader-facing fields (`checks[].detail.cells`, interval members) were read from source, not printed.

### F8 — The site rebuild is deterministic locally, but "byte-for-byte equal to the deployed site" is not yet checkable
Claim: Packet sidecars verify with `shasum -a 256 -c`, `build.py --check` is clean, and two public-profile builds give the same tree sha256; but a worktree build renders `unavailable{no .git}` as the source commit (audit S2) and no committed record states the deployed tree digest, so the reproduce guide cannot yet promise equality with the live site.
Status: VERIFIED
Evidence kind: recorded execution + source inspection
Evidence: 2026-11-29T21:10:44Z–21:10:45Z at `844f199d`: `shasum -a 256` of `docs/build/reports/2026-11-28-fp-p4c-confirmation-completion.json` equals its `.sha256` sidecar (`5eb05b37…`; the sidecar's own comment gives the `-c` recipe); `python3 scripts/site/build.py --check` → "site-data drift check clean"; `build.py --out /tmp/hh-C3/pub{1,2} --profile public` → "63 page(s) … tree sha256 4ee43843dff453c9…" twice, independent recomputation equal; `grep 'unavailable{no .git}' pub1/index.html` matches. [pages.yml](../../.github/workflows/pages.yml) builds and checks the public profile and deploys `_site`; it records the tree digest only in the job log.
Retrieved: 2026-11-29T21:10Z
Implication for the spec: The reproduce guide's "rebuild the site" step compares two local builds and the committed site-data today; equality with the deployed site needs (i) the S2 source-commit fix (B1) and (ii) a committed deploy record carrying commit and public tree sha256 (B4). Until both land, the guide says so.
Outline delta: EXTENDS OL-16 (reproduce how-to) and OL-10 (S2) with a concrete dependency.
Limitations: The deployed site was not fetched or hashed.

### F9 — README prose and every new page are outside all lexicon scans, and the site lists do not transfer cleanly to docs
Claim: No checker scans README prose outside the spine or any new page; adopting the site lists wholesale would be wrong for docs (`site_banned` "winner" catches "winner's curse", B2's `plain_banned` "better/worse/best" catches ordinary prose and "replicat" collides with CONTRIBUTING's pinned "Scientific replication"), so docs need a curated result-claim list applied to a defined reader set.
Status: VERIFIED (scope and collisions); UNVERIFIED (the curated list is a proposal)
Evidence kind: source inspection
Evidence: C1 F3, F10; [claims-lexicon.json](../../scripts/claims-lexicon.json) `banned` (15), `record_banned` (7), `site_banned` (incl. "winner", "no difference", "statistically tied", "best configuration"), `conditional`; B2 F2, F9 (`plain_banned` list; "No difference … was detected" fails `site_banned`); `check-contributing.sh` gated-lane pin `Scientific replication` (C1 F8; [CONTRIBUTING.md](../../CONTRIBUTING.md) L99).
Retrieved: 2026-11-29T21:15Z
Implication for the spec: A new `docs_banned` list in `claims-lexicon.json` (equivalence, no-worse, ranking and HF-replication forms) plus `banned` and `record_banned` applies to README (whole file), `docs/status.md`, `docs/results/README.md`, the seven new pages and the write-up — not to CONTRIBUTING, frozen or historical files. "Winner's curse" is avoided on every surface for consistency (OQ-C3-4).
Outline delta: EXTENDS OL-12, OL-21, OL-24; answers C1 REQ-LC-022 with a scoped list instead of "review-only".
Limitations: The list's recall against future copy is unknown; review remains the backstop.

### F10 — The generated sentences carry internal names a README reader cannot decode
Claim: B2's registered P4-C sentences say "V1", "the baseline" and "(family P4-C1)", and REQ-LA-009's full baseline naming waits on a pin, so README and docs must add a registered gloss caption (what V1 and the baseline are) and should use a home/README variant without the family id; free-text paraphrase of the numbers is not allowed.
Status: VERIFIED (template text); UNVERIFIED (variant proposal)
Evidence kind: source inspection
Evidence: B2 F6 K5 templates `p4c.not_confirmed@1` ("…Holm-adjusted p = {p} (family {fam})"), `p4c.exploration@1`, `p4c.cost@1`; B2 F6 K5 rule "The P4-C baseline name stays 'the baseline' until the levels record is pinned (F14)"; A1 REQ-LA-009 ("HH-native HIR configuration modelled on mini-swe-agent 2.4.6, reasoning effort high, with 'verdict-level parity with the original untested'"); B2 REQ-LB-129/130 (home findings use the K1/K5 headlines; docs quote generated sentences verbatim).
Retrieved: 2026-11-29T21:18Z
Implication for the spec: The README findings block is generated from the same registry (titles and a caption included) and drift-checked; the family clause is dropped only through a registered variant, never by hand.
Outline delta: EXTENDS OL-12, OL-13.
Limitations: Depends on B3's home layout and B4's pin batch.

### F11 — Diagram facts: what renders where, and what the real run looks like
Claim: GitHub renders fenced Mermaid in Markdown and supports theme-specific images through `<picture>` with `prefers-color-scheme`; Mermaid supports `accTitle`/`accDescr`; the site's palette is a token file; a real quickstart run emits 31 distinct event classes in a fixed order, and every event carries `seq`, `prev_hash`, `hash` and `lease_generation` — the material for the run-sequence and hash-chain figures.
Status: VERIFIED (sources and run); PARTIALLY VERIFIED (GitHub render not observed for this repository)
Evidence kind: web primary source + source inspection + recorded execution
Evidence: GitHub Docs "Quickstart for writing on GitHub" (<https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github>, retrieved 2026-11-29T21:17Z) and GitHub Changelog 2022-08-15 "Specify theme context for images in Markdown GA" (<https://github.blog/changelog/2022-08-15-specify-theme-context-for-images-in-markdown-ga/>): `<picture><source media="(prefers-color-scheme: dark)" srcset=…><img alt=… src=…></picture>`. Mermaid "Accessibility Options" (<https://mermaid.js.org/config/accessibility.html>, retrieved 21:18Z): `accTitle:` and `accDescr:` add `<title>`/`<desc>` and `aria-labelledby`/`aria-describedby` to the SVG. C1 F21 (GitHub Docs on Mermaid; one Mermaid diagram in living docs; no `docs/assets/`). [tokens.css](../../scripts/site/assets/tokens.css) (light/dark tokens `--ink`, `--link`, `--needle`, `--st-*`, `--series-1…8`). `/tmp/hh-C3/run.out` (21:09Z): classes in order from `lifecycle.lease.acquired`, `action.environment.declared` … `context.assembled`, `control.decision`, `model.call.requested`, `action.tool.proposed`, `model.call.completed`, `action.effect.intended`, `security.permission.decided`, `action.effect.authorized|prepared|committed|observed`, `verification.completion.proposed` … `verification.completion.decided`, `lifecycle.turn.finished` … `lifecycle.run.finished`; the event key set includes `seq`, `prev_hash`, `hash`, `lease_generation`, `durability`, `parent_event_id`.
Retrieved: 2026-11-29T21:17Z–21:21Z
Implication for the spec: Mermaid for flow and sequence diagrams in docs pages (GitHub-rendered); committed hand SVG for the README hero and the hash-chain figure (light/dark pair, token palette); data-bearing figures only as SVG exported by the site generator. The sequence and chain figures are drawn from these recorded classes and fields, not from memory.
Outline delta: CONFIRMS OL-02; EXTENDS C1 REQ-LC-026 with accessibility and palette rules.
Limitations: crates.io's rendering of `<picture>` and of repository-relative image paths in the README was not checked; the `<img>` fallback is the mitigation.

### F12 — `docs/status.md`: what is stale and what must survive the restructure
Claim: C1 F18's nine stale or contradictory statements are confirmed at `844f199d`, the three inbound anchors must survive (F4), and no checker reads `status.md`, so the restructure is bounded by honesty and anchors only.
Status: VERIFIED
Evidence kind: source inspection
Evidence: [status.md](../status.md) L10–21 (2026-10-27 crates "incomplete"), L24–27 ("launch checklist still has pending work"), L163–166 (I-3 repair "awaits"), L184–197 (P4-C `inconclusive{unresolved_cell}` as standing, "**The packet is not on the results site**"), L199 ("8 open deferral rows"), L205–206 (`pending{clock}`), L149–151 (dataset at `a11591e9…`); superseding records per C1 F18 (GATE-G38/G39 readouts, `2026-11-28-fp-p4c-confirmation-completion.json`, `docs/results/publication/phase-4-2026-11-28.json`, `deferrals-open.sh` empty, LEDGER I-3 entry). `grep -l status.md scripts/check-*.sh` finds no reader.
Retrieved: 2026-11-29T21:07Z
Implication for the spec: §D2 below: a current-state table above, the dated paragraphs moved byte-identical under History, and a byte-identity test for the move.
Outline delta: CONFIRMS OL-14 and C1 REQ-LC-015.
Limitations: Item 7 (`pending{clock}`) depends on A1's reading of the 2026-11-27 confirming read.

### F13 — CHANGELOG: D2 owns the derivation and checker; C3 owns voice; both forbid fabrication
Claim: D2 F15 designs a ticket-keyed, landed-at-tag candidate join and a `check-changelog.sh` citation checker, and leaves voice and reader framing to C3; the external `refresh-repo-docs` skill independently forbids changelog entries not backed by repository evidence.
Status: VERIFIED
Evidence kind: source inspection
Evidence: D2 F15 and Handoff conflict (2) ("C3 owns voice and reader framing. H1 should name one owning ticket"); D2 REQ-LD-134/135; [CHANGELOG.md](../../CHANGELOG.md) L1–40 (Keep a Changelog 1.1.0; `[Unreleased]` holds only the 2026-10-27/28 availability notes); `refresh-repo-docs` SKILL.md at agent-skills `a135161a` ("No fabricated changelog entries — a changelog records what happened; backfill only from `git log` evidence, in the file's existing format").
Retrieved: 2026-11-29T21:11Z
Implication for the spec: One owning ticket (D2's R8-CHANGELOG) applies §D6's style; C3 adds no second derivation.
Outline delta: CONFIRMS OL-18.
Limitations: No `[0.2.0]` prose was drafted (it depends on Round-8 tickets that have not landed).

### F14 — Baselines for the closing agent-docs and refresh-repo-docs passes
Claim: The agent-docs detector finds 0 issues over the 5 `AGENTS.md` files, and the repo-docs detector scans 1,244 docs with 21 broken references (none in a living reader doc) and 37 stale suspects (including getting-started, reference, architecture and CONTRIBUTING).
Status: VERIFIED
Evidence kind: recorded execution
Evidence: `bash ~/agent-skills/skills/agent-docs/scripts/check-agent-docs-freshness.sh .` (agent-skills `a135161a`, 2026-11-29T21:12Z) → "5 docs scanned | 0 issues found", rc 0. `bash ~/agent-skills/skills/refresh-repo-docs/scripts/check-repo-docs-freshness.sh .` (21:12Z) → "Broken refs: 21 (critical)", "Stale suspects: 37", rc 1; per-doc broken refs: `docs/design/51_docs-ia-moves.md` 12, `docs/research/50_docs-inventory.md` 7, `docs/research/53_cli-release-ground-truth.md` 1, `docs/design/23_parity-method-review.md` 1 (copy `/tmp/hh-C3/repo-docs-freshness.json`).
Retrieved: 2026-11-29T21:12Z
Implication for the spec: The closing pass (§D8) runs both detectors and must end with 0 agent-doc issues and 0 broken references in living reader docs; the notes' broken references are report-only (frozen notes) but the coordinator should look at them before committing the notes.
Outline delta: EXTENDS OL-01, OL-22.
Limitations: The detector's "broken" includes paths proposed by notes for files that do not exist yet; they were not classified individually.

### F15 — Sources the FAQ may use for its non-numeric answers
Claim: Each FAQ answer that does not quote a result has a committed or primary source: HF board conditions (A2 F5–F7), the choice of Ollama Cloud and glm-5.3-flash (experiments brief A-3/A-4), Windows (ADR-0380 (c)), contribution of a packaged variant (CONTRIBUTING gated lane), Claude Code on a non-Claude model (E1 F8, REQ-LE-008), the `hf_` fixture event (E1 F2, REQ-LE-002), and clone weight (E1 F15).
Status: VERIFIED (sources read)
Evidence kind: source inspection
Evidence: [experiments-brief.md](../experiments-brief.md) L174–175 (operator's Ollama Cloud credit; "Open models via Ollama Cloud, constant model `glm-5.3-flash`; external harnesses run inside HH cells … mediated by an HH model proxy"); [ADR-0380](../adr/ADR-0380-l4.5-publish-set-rust-version-v0.1.0-targets-and-docsrs-readiness.md) L73–89 (Windows excluded: `hh-helper` containment backends are seatbelt and podman only); [CONTRIBUTING.md](../../CONTRIBUTING.md) L90–101 ("Two routes that are not open yet"); A2 F5 (HF router, Z.ai provider, open internet, declared time limits), F6 (versions 2.4.6/1.2.0/2.1.300 vs 2.4.6/0.52.3/2.1.50), F3 (three scored attempts per task); E1 F8, F14, F15, F2.
Retrieved: 2026-11-29T21:15Z
Implication for the spec: FAQ answers cite these; numeric answers (rates, gap size, spend) wait for the committed records (CL-17, CL-19, A3).
Outline delta: CONFIRMS OL-16 (FAQ), OL-20 (disclosure), OL-04.
Limitations: OQ-E1-2 (Claude Code authentication clause) is open; the FAQ wording for future use depends on it.

## Design

The sections below are the design proposals that the findings support. Each
is UNVERIFIED as implementation until its ticket lands; the parts that were
prototyped say so.

### D1 — README rewrite

#### D1.1 Outline (top to bottom)

| # | Section | Purpose | Pinned? |
|---|---|---|---|
| 1 | `# HarnessHarness` + one bold value line | What it is, in one sentence | no |
| 2 | Badges (CI, crates.io, licence, results site) | Liveness signals, reference-style links | no (F2 rule) |
| 3 | Hero diagram (`<picture>`, light/dark SVG, alt text) | The idea in one image | no |
| 4 | Instrument paragraph ("not a leaderboard") | Q-L1 positioning | no |
| 5 | `## Why HarnessHarness` (3 bullets) | Why it exists | no |
| 6 | `## What we've measured so far` + `<!-- findings:begin/end -->` (generated) + gloss caption + HF relationship paragraph + three links | The three findings, caveated; the gap up front | generated block (new drift check) |
| 7 | `## Try it` → `### Download a release` → `### Try an offline run` (code-only tip, `quickstart` block unchanged) → `### Connect a local model` (`quickstart-live` block unchanged) | First touch | quickstart blocks; anchors |
| 8 | `<!-- spine:begin -->` `## Readiness at a glance` … `<!-- spine:end -->` | Honest readiness (pinned) | spine |
| 9 | `## Documentation` (reader-path table) | Routing | anchor |
| 10 | `## Contributing` (+ non-affiliation sentence) | Community, legal hygiene | no |
| 11 | `## License` | Licence | anchor (badge target) |
| 12 | Reference-link definitions (`[site]: …`, badge URLs) | Keeps F2's mutated strings out of the body | no |

"First screen" for the jargon rule (§D5) means sections 1–5. The findings
(section 6) are a results surface governed by the generated-sentence rules.

#### D1.2 Draft copy (prototyped; passes the README checkers — F3)

The full prototype is the scratch file `/tmp/hh-C3/README.draft.md`; the
first screen and the changed sections are reproduced here. The two quickstart
blocks are byte-identical to `844f199d` and elided below as `<unchanged>`.

````markdown
# HarnessHarness

**A Rust runtime and lab that treats the agent harness — the code around a
model — as an experimental variable, and keeps a checkable receipt for every
run.**

[![CI][badge-ci]][ci] [![crates.io][badge-crates]][crates]
[![License: MIT OR Apache-2.0][badge-license]](#license)
[![Results site][badge-site]][site]

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/hero-dark.svg">
    <img src="docs/assets/hero-light.svg" width="820" alt="Diagram: a harness definition with swappable parts (context policy, control strategy, tools, model connection) runs in the HarnessHarness kernel; every model call and tool effect is written to a hash-chained ledger; the Lab compares configurations on the same model and tasks and publishes each result with links to its records.">
  </picture>
</p>

Hold the model and the tasks fixed, change one part of the harness, and record
every model call and tool effect in a hash-chained ledger. Then compare the
configurations with an analysis plan that was fixed before the data came in.
HarnessHarness is a measuring instrument, not a leaderboard.

## Why HarnessHarness

- **The harness is part of the result.** An agent's score depends on the code
  around the model: prompts, context handling, tools, retries and limits.
  HarnessHarness describes a harness as a typed, versioned document
  ([HIR/1](docs/glossary.md)) whose parts can be swapped one at a time.
- **Every run leaves a receipt.** The kernel records each decision, model call
  and tool effect in an append-only, hash-chained ledger before anything reads
  it, so a run can be inspected, exported, verified and replayed.
- **Results keep their caveats.** Experiments are pre-registered, corrected for
  multiple comparisons and published only from committed records. Negative and
  inconclusive outcomes are reported as they came out, and a missing number is
  shown as a named absence rather than filled in.

## What we've measured so far

Small first experiments on one open model, glm-5.3-flash served through Ollama
Cloud, using tasks from Terminal-Bench 2.1. These are internal records, not
outside-verified; every number below is recomputable from committed files.

<!-- findings:begin -->
1. **Three harnesses on the same model: the pre-registered test separated none
   of them.** On 10 held-out tasks with 5 attempts each, success rates were
   58% for mini-swe-agent, 62% for Pi and 60% for Claude Code; the
   pre-registered Holm test separated neither Pi nor Claude Code from
   mini-swe-agent (adjusted p = 1 for both), and because the test was planned
   with near-zero power this does not show that the harnesses perform alike.
2. **Lowering reasoning effort: an exploratory gain was not confirmed on
   held-out tasks.** The exploration estimate that selected V1 was +4.5
   points; it was selected from the same data; estimate is exploratory, and
   such estimates are expected to be optimistic. Held-out confirmation on 37
   tasks, 5 attempts per arm (370 trials, pre-registered): not confirmed;
   interval includes 0 — success was 47% for the baseline and 46% for V1, a
   difference of −1 point (95% credible interval −7 to +6 points).
3. **Lower effort used less recorded model spend.** Recorded model spend per
   attempt was $0.057 for the baseline and $0.034 for V1, 40% less; this is
   descriptive only — no cost claim was pre-registered — and it does not show
   that accuracy was unchanged.
<!-- findings:end -->

The baseline is HarnessHarness's own configuration modelled on mini-swe-agent
at high reasoning effort, and V1 is the same configuration at low effort.

**How this relates to the Hugging Face harness leaderboard.** Phase 2 used
three harnesses and the model that the [HF harness leaderboard][hf] also
evaluates, on 10 of the same tasks. On those tasks the board reports higher
success rates than we measured. The serving route, network access, attempts
per task and two of the harness versions differ; the
[FAQ](docs/faq.md#why-are-your-numbers-lower-than-the-hf-boards) lists what we
have checked. Our numbers are a separate measurement, not a re-run of that
board.

[Every result with its caveats][site] ·
[How the experiments work](docs/how-experiments-work.md) ·
[Reproduce our numbers](docs/reproduce-results.md)

## Try it

Everything here runs offline: no model, API key or GPU.

### Download a release

Prebuilt archives for macOS and Linux contain `hh`, `hh-kernel` and
`hh-helper`. Download the archive for your system and `SHA256SUMS` from
[GitHub Releases](https://github.com/SteveVitali/HarnessHarness/releases),
check the digest, extract it and run `./hh doctor` in the extracted directory.
The [installation guide](docs/getting-started.md#install-from-a-release) covers
each platform, the unsigned macOS binaries and the Linux glibc floor.

### Try an offline run

Building from source needs Git, a shell, a platform C compiler and linker, and
[Rust with rustup](https://www.rust-lang.org/tools/install); the repository
pins Rust 1.94. The first build downloads the toolchain and dependencies and
compiles about 50 crates: allow several minutes (see the
[measured build times](docs/getting-started.md#how-long-the-first-build-takes)).

The repository also carries about 480 MB of build records under `docs/build/`.
To clone only the code, replace the first two lines of the block below with:

```sh
git clone --filter=blob:none --sparse https://github.com/SteveVitali/HarnessHarness.git
cd HarnessHarness && git sparse-checkout set --no-cone '/*' '!/docs/build/'
```

A code-only clone builds and runs this example, but some tests and the
documentation checkers need the full clone.

This builds the CLI and kernel, checks their connection, and completes a
scripted run using a fixture included in the repository:

<!-- quickstart:begin -->
<unchanged — byte-identical to README.md L67–88 at 844f199d>
<!-- quickstart:end -->

The last step talks to the kernel in plain JSON-RPC, the same `hh-embed/1`
protocol every client uses. Look for `"connectivity":"ok"`, then a
`lifecycle.run.finished` event with `"status":"succeeded"` and
`"stop_reason":{"kind":"completed"}`. … (rest of the current L90–100 text,
plus:) To see what a harness experiment looks like offline, continue with the
[first-experiment tutorial](docs/tutorial-first-experiment.md).

### Connect a local model
<unchanged text and quickstart-live block — README.md L106–130>

<!-- spine:begin -->
## Readiness at a glance

Each route names its current state before you invest:

- **Run a useful task** — *not yet available*: … (unchanged)
- **Inspect a recorded result** — *available with scoped evidence*:
  the offline example above produces a durable, inspectable run
  (fixture-verified); the
  [phase-1 execution-surface replay record](docs/results/phase1-execution-surface-replay.md)
  is an internal record, not outside-verified; the
  [results site](https://stevevitali.github.io/HarnessHarness/)
  renders the published phase pages, including the phase-4 held-out
  confirmation — internal record, not outside-verified;
  [evidence and readiness](docs/evidence.md) explains what each
  receipt does and does not prove.
- **Learn offline** — *available with scoped evidence*: … (unchanged)

Experienced integrators can enter the [reference](docs/reference.md)
directly. A failure, refusal, or wrong output routes to
[troubleshooting](docs/getting-started.md#troubleshooting) or a
[report](CONTRIBUTING.md) — no successful setup is required to file.
<!-- spine:end -->

## Documentation

| I want to… | Start here |
|---|---|
| Learn the ideas: harness, run, ledger, experiment | [Concepts](docs/concepts.md) · [Glossary](docs/glossary.md) |
| Build, run and inspect my first example | [Getting started](docs/getting-started.md) |
| Run an offline experiment end to end | [Tutorial: your first experiment](docs/tutorial-first-experiment.md) |
| Understand how results are produced and reported | [How experiments work](docs/how-experiments-work.md) |
| Check a number we published | [Reproduce our results](docs/reproduce-results.md) |
| Read the answers to common questions | [FAQ](docs/faq.md) |
| Find commands, configuration and integration entry points | [Reference](docs/reference.md) · [Architecture](docs/architecture.md) |
| Check maturity, supported surfaces and known limitations | [Status](docs/status.md) |
| Report a bug or contribute a change | [Contributing](CONTRIBUTING.md) |
| Work on the repository with a coding agent | [Agent instructions](AGENTS.md) |
| Explore the specification and design history | [Documentation map](docs/README.md) |

## Contributing
(current text, plus:)
HarnessHarness is not affiliated with or endorsed by Anthropic, Ollama, Hugging
Face, the authors of Pi or mini-swe-agent, the Terminal-Bench maintainers or
the HF harness leaderboard's author; their names are used only to identify
what was measured.

## License
(unchanged)

[site]: https://stevevitali.github.io/HarnessHarness/
[hf]: https://huggingface.co/spaces/joelniklaus/harness-leaderboard
[ci]: https://github.com/SteveVitali/HarnessHarness/actions/workflows/ci.yml
[crates]: https://crates.io/crates/hharness-cli
[badge-ci]: https://github.com/SteveVitali/HarnessHarness/actions/workflows/ci.yml/badge.svg
[badge-crates]: https://img.shields.io/crates/v/hharness-cli.svg
[badge-license]: https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-blue.svg
[badge-site]: https://img.shields.io/badge/results-site-1E4FC2.svg
````

Copy notes and conditions:

- **Numbers.** The findings block is generated (REQ-LC-208), so the numerals
  above are B2's strict-precision renderings (B2 OQ-2(a): 58/62/60%, 47% vs
  46%, −1 point, −7 to +6). If the operator chooses one-decimal plain
  sentences (B2 OQ-2(b)) the block regenerates as "47.0% … 46.5% … −0.5
  points (−6.9 to +6.0)"; no hand edit either way. The titles in bold are
  proposed registry strings for B3's home layout; they contain only numerals
  that also appear in their sentence.
- **Family id.** The second finding uses a README/home variant of
  `p4c.not_confirmed@1` without "(family P4-C1)"; if B2/B3 do not register
  the variant, the verbatim template text (with the family id) is used and the
  glossary links it.
- **Gated sentences.** "every number below is recomputable from committed
  files" is CL-01 and may ship only after A1 F18's malformed publication pin is
  corrected (REQ-LA-011). The HF paragraph's "the board reports higher success
  rates than we measured" carries no HF numeral, but it may ship only after the
  `hh-external-reference/1` record (A2/B4) and A3's gap record are committed
  and pinned (CL-18/CL-19), so that the FAQ anchor it links has its answer.
- **Release subsection.** Lands with or after the v0.2.0 release record (F6);
  until then the subsection says that v0.1.0 archives need
  `HH_KERNEL_CMD=./hh-kernel` and links getting-started.
- **crates.io badge** shows `0.1.0` until the v0.2.0 publish; add it in the
  release-record ticket, not before.
- **Build time.** "allow several minutes" plus a link to a dated measurement
  table in getting-started (REQ-LC-254); never a single number without its
  platform, date and load.

#### D1.3 Pin-preservation table

| Pin (consumer) | Bytes / rule | How the draft preserves it | Checker or self-test change |
|---|---|---|---|
| Spine markers (check-position `entries`) | `<!-- spine:begin -->` … `<!-- spine:end -->` | Kept; block moved below Try it | none |
| Three entries once each, `- **E** — *state*` (check-position) | `Run a useful task`, `Inspect a recorded result`, `Learn offline` | Kept verbatim with the same italic states | none; C1 REQ-LC-021 later ties states to cards |
| Failure/report exit (check-position; test L106–113) | `[troubleshooting](docs/getting-started.md#troubleshooting) or a\n[report](CONTRIBUTING.md)` with that exact line break | Kept byte-identical (F3) | none |
| Site URL exactly once in spine (check-position; test (m) L311–318) | `](https://stevevitali.github.io/HarnessHarness/)` | Once, inside the spine; every other site link is `[…][site]` | interim: none (F2 rule); then strengthen (m) to mutate inside the spine and assert `[entries]` (REQ-LC-204) |
| Phase-1 record link + `not outside-verified` (check-position L421–424; test (g) L257–264) | `[phase-1 execution-surface replay record](docs/results/phase1-execution-surface-replay.md)` | Once, inside the spine | as above for (g) |
| `**Run a useful task**` (test L102, L194) | bold entry string | Once, inside the spine | none |
| Quickstart markers and block (check-quickstart) | literal marker lines; one ```` ```sh ```` fence; clone URL; four asserted outputs | Byte-identical (F3); the code-only tip is a separate fence outside the markers | none (unless OQ-C3-2 picks the code-only clone, then `check-quickstart.sh` is unchanged but runs after the commit) |
| Quickstart-live markers and block (live-verify `quickstart-live`) | literal markers | Byte-identical | none |
| Inbound anchors (no checker today) | `#try-an-offline-run`, `#connect-a-local-model`, `#documentation`, `#license` | Headings kept (as H3 for the first two) | anchor leg (C1 REQ-LC-017) adopts them |
| Spine site clause (stale, C1 F19 item 7) | unchecked | Reworded to "renders the published phase pages, including the phase-4 held-out confirmation" | none |

Text the checkers would ban (or that the claims register forbids), with the
replacement used:

| Do not write (source of the wording) | Rule that bans it | Use instead |
|---|---|---|
| "the P2 three-harness tie", "statistically tied" (Q-L1 option text) | `site_banned` "statistically tied"; `plain_banned`/`docs_banned` "tie"; spec §1.3; A1 CL-05 | "the pre-registered test separated none of them" (B2 REQ-LB-137) |
| "No difference between the harnesses was detected" (A1 CL-05, brief §5) | `site_banned` "no difference" (B2 F2) | as above |
| "winner's curse" (Q-L1 option text) | `site_banned` "winner" | "the exploratory estimate was optimistic, as the design predicted" |
| "confirmed −0.5 pp" | A1 do-not-claim 4 | "not confirmed; interval includes 0" |
| "~40% cheaper at the same accuracy" (Q-L1 option text) | REQ-XD-224; `plain_banned` "same accuracy" | CL-15 / `p4c.cost@1` sentence |
| "replicates / a replication of the HF board" | Q-X12, REQ-XC-014, A1 REQ-LA-012; `plain_banned` "replicat" | "a separate measurement, not a re-run of that board" |
| "proven", "guaranteed", "production-ready", "outperforms", "statistically significant" | `banned` | omit |
| "parity verified" | `record_banned` | "L1 precondition gate passed — not parity evidence" (CL-10) |
| "$0" for Pi or Claude Code | A1 REQ-LA-005 | "not metered" |
| Any HF numeral | CL-19 (N until the A2 record and B4 pin) | link the external-reference page |
| "Try it in 5 minutes" for the source path | F5 (42 s–10 m 37 s measured) | "allow several minutes" + dated table |

### D2 — `docs/status.md` restructure

Target structure (living; anchors from F4 kept):

```text
# Status and limitations
<two-sentence intro: what this page is; date of the current-state table>
## Current state                       ← new; one table, dated "as of YYYY-MM-DD at <commit>"
## Availability                        ← kept anchor; now current availability only (release, crates, platforms)
## What you can evaluate               ← existing table, unchanged substance
## Replay and client compatibility     ← kept anchor, unchanged
## How to read the evidence            ← kept anchor, unchanged (gains a glossary link)
## History                             ← new; the dated paragraphs, byte-identical, oldest first
### 2026-10-27 — availability check (superseded 2026-10-28)
### 2026-10-28 — R4.18 launch closeout
### 2026-11-05 — Round-5 evidence program (GATE-G17)
### 2026-11-07 — Round-5 phase-1 corrections (R6.3)
### 2026-11-19 — Round-6 experiments first pass (GATE-G32, GATE-G31)
### 2026-11-26 — Round-7 phase-4 second pass (GATE-G37)
```

History may use IDs (it is a record); the current-state table may not, except
inside its Source column.

Current-state table (draft; every cell's numbers come from the claims register
or a cited record; `—` cells are filled by the named ticket):

| Area | Current state | Source |
|---|---|---|
| Runtime | Kernel, `hh` CLI and the `hh-embed/1` boundary (in-process, stdio, loopback HTTP): durable hash-chained runs, permissions, budgets, inspection, export and replay; scope in "What you can evaluate". Default evidence ceiling is fixture-verified; dated live records cover the listed legs; `staging-verified` and a production-readiness rating are not claimed. | this page; [MAINTAINING.md](../MAINTAINING.md#evidence-classes); `scripts/check-live-evidence.sh` |
| Release and distribution | v0.1.0 (2026-10-28): four macOS/Linux archives with `hh`, `hh-kernel`, `hh-helper` and `SHA256SUMS`; 49 crates at 0.1.0. The v0.1.0 `hh` does not find the `hh-kernel` beside it: set `HH_KERNEL_CMD`. Windows is not a release target. v0.2.0: — (release-record ticket). | launch record 2026-10-28; ADR-0380; D2 F4 |
| Experiments | Phase 1: execution-surface replay with an oracle participant (not agent quality). Phase 2: three harnesses on glm-5.3-flash, 10 tasks × 5 attempts, published. Phase 3: request-level conformance gate passed (not parity evidence); verdict-level parity unavailable. Phase 4: first pass V5 only, contrast unavailable; held-out confirmation executed 2026-11-26 (`inconclusive{unresolved_cell}`), amended completion 2026-11-28, labelled post-hoc: not confirmed; interval includes 0. Plain numbers: the generated block (REQ-LC-258). | A1 CL-02…CL-14; packets and publication records |
| Results site | Public profile renders every phase pinned by a publication record; latest phase-4 record `phase-4-2026-11-28.json`. Known site defects are listed until the B-stream fixes land (—). | `docs/results/publication/`; B1 note |
| Dataset | `SteveVitali/harnessharness-archive` public at revision `65d470e5…` (re-pinned from `a11591e9…` via `9a3feaaa…`). | `phase-4-2026-11-28.json` `dataset`; wording of the re-pin reason after REQ-LE-001's dated note |
| Spend | Per-round model and compute spend with its basis: — (from the committed rollup record, REQ-LA-010). No total is stated before it exists. | A1 F15, CL-17 |
| Open work and known gaps | Zero open deferral rows (as of the table date); later-pass work routed in the routing register; useful-task route not yet available; HIR verdict-level parity untested; Pi and Claude Code cost unmetered; first-pass tests planned with near-zero power. | `bash scripts/deferrals-open.sh`; `docs/build/reports/round6/LATER_PASS_ROUTING.md`; [evidence.md](evidence.md) |

Stale statements fixed by the current layer (C1 F18 items, each left verbatim
in History): (1) crates "incomplete" → 49 at 0.1.0; (2) "launch checklist
still has pending work" → closed (HUMAN-H7); (3) I-3 repair "awaits" → done
2026-11-19 (LEDGER I-3 entry); (4) P4-C `inconclusive{unresolved_cell}` as the
standing result → amended completion 2026-11-28 (GATE-G39); (5) "The packet is
not on the results site" → published under GATE-G38, superseded by
`phase-4-2026-11-28.json`; (6) "8 open deferral rows" → zero; (7) "≥24 h
provider confirming read stays `pending{clock}`" → state per A1's reading of
`2026-11-27-fp-p4c-settle-confirm-read.json`; (8) dataset at `a11591e9…` →
`65d470e5…`; (9) no summary → the Current state table.

Byte-identity rule for the move: a stdlib test (in the C3 status ticket, or a
`history` leg of `check-reader-docs.sh`) extracts every paragraph of the
`844f199d` blob under "Availability" (L10–38) and the three Round sections
(L94–209) and asserts each appears byte-identical under `## History`.

### D3 — New pages

Common rules for every new page (and the restructured status, results README
and write-up): living mode, listed in the `docs/README.md` mode map
(C1 REQ-LC-023); first paragraph says who the page is for and what they will
get; no internal ID in the first paragraph (§D5); every term of art links to
its glossary entry on first use; every command, path and test target exists
(`commands` leg); no result numeral outside a generated block (`numbers` leg);
`docs_banned` lexicon clean; anchors resolve. Paths are those of C2's tree
(the program corpus lives under `docs/program/`; living docs never link a
redirect stub).

#### D3.1 `docs/concepts.md`

- **Diátaxis:** explanation. **Audience:** a newcomer deciding whether the
  model fits their problem; an integrator before the reference.
- **Outline:**
  - `## The harness, and why make it a variable` — the code around a model;
    what "swap one part" means.
  - `## A harness as a document (HIR/1)` — nodes, edges, root; the
    [fixture definition](../clients/ts/fixture-definition.json) as the worked
    example (its `assembly.slots` are `context_policy` and `control_strategy`;
    the local-model example adds `model_port`).
  - `## Assembly: slots and variants` — slot, variant (`class_id`,
    `variant_id`, `version_selector`), parameters; packaged variants in
    `plugins/`.
  - `## Sealing and content identity` — resolve, validate, seal; same content
    → same identity; why results cite identities.
  - `## Runs and sessions` — run (durable, own ledger) vs session (a client
    connection); `run_id` vs `sess-1` (quickstart).
  - `## The ledger and receipts` — append-only, hash-chained (`seq`,
    `prev_hash`, `hash`), fenced writer (`lease_generation`), durable before
    visible; what a receipt (export + verify) proves and does not.
  - `## Replay` — re-driving recorded behaviour vs calling the model again;
    link status's replay qualification.
  - `## The Lab: experiments, cells and slots` — experiment, plan, cell,
    replicate; "slot" (experiment) vs "slot" (assembly) disambiguated.
  - `## Native and hosted participants` — a harness running inside the
    kernel vs an external harness (`hh-hosting/1`) in a cell with mediated
    model calls (`hh-model-proxy`) and allowlisted egress (`hh-cell-relay`);
    what each lets HarnessHarness observe.
  - `## Evidence classes and readiness states` — the ladder from MAINTAINING
    and the four card states; "internal record, not outside-verified".
  - `## Where to go next`.
- **Diagrams:** mental-model map (Mermaid flowchart, ≤ 8 nodes); one-run
  sequence (Mermaid `sequenceDiagram`, F11 classes); ledger hash chain
  (committed SVG pair).
- **May cite:** `architecture.md`, `reference.md`, crate contract headers
  (`hh-hir`, `hh-assembly`, `hh-ledger/src/classes.rs`), the fixture,
  MAINTAINING, evidence.md. **No result numbers.**
- **Length:** 1,800–2,600 words.
- **Acceptance:** every bold-defined term has a glossary entry with the same
  short definition; the sequence diagram's classes all exist in
  `classes.rs`; reader-docs and diagram legs green; cold-reader Q1 answered
  from this page plus README.
- `docs/architecture.md` keeps its substance (audit D-h), is retitled
  "Architecture", replaces its 11-node diagram with the extended component map
  (adds the runner, model proxy, cell relay, results generator and site) and
  links concepts for vocabulary rather than redefining it.

#### D3.2 `docs/tutorial-first-experiment.md`

- **Diátaxis:** tutorial. **Audience:** someone who finished the quickstart
  and wants to see a harness comparison end to end, offline, at $0.
- **Outline:**
  - `## What you will do` — run a two-task, two-arm lesson with five
    replicates per arm, then read its analysis. State up front: the grades
    are pinned synthetic sequences ("teaching evidence, never study or
    efficacy evidence", the card's own label).
  - `## Before you start` — a source checkout (code-only works, F7), Rust 1.94,
    a few minutes for the first test build.
  - `## 1. Run the lesson` — a marked block
    `<!-- examples:tutorial:begin -->` containing exactly
    `cargo test -p hharness --test r5_29 ex02`; expected "5 passed".
  - `## 2. Read the card and the fixture` — `scripts/examples/ex-02.json`
    (pins, checks, negative controls, costs, limitations) and
    `ex-02-fixture.json` (tasks, arms, replicates, prior `beta{1,1}`).
  - `## 3. What the run did` — one experiment per task; the recipe stages
    register → expand → open → next → claim → launch → settle → close; 20
    scored subjects; why the cells are pinned.
  - `## 4. Read the analysis` — rerun with the opt-in report
    (`HH_EXAMPLE_REPORT=/tmp/ex02-report.json cargo test …`, REQ-LC-223) and
    read `checks[]` (`subjects_20`, `cells_pinned`, `informative_contrast`,
    `exploratory_label`, `recipient_recompute`) with `python3 -m json.tool`;
    what "exploratory" means here.
  - `## 5. Watch it refuse` — edit one grade in the fixture, rerun, see the
    `stale_pin` refusal before execution, restore with
    `git checkout scripts/examples/ex-02-fixture.json`.
  - `## What this lesson does not show` — no real tasks, no model, no
    significance claim; the CLI exposes `hh experiment register|expand|open`
    but not the full drive.
  - `## Next` — how-experiments-work; the real windows (cost, cloud) are out
    of tutorial scope.
- **Diagrams:** none required (the pipeline lives in D3.3); an optional
  2 × 2 × 5 grid as a Markdown table.
- **May cite:** the card, the fixture, `examples.md` (renamed by C2),
  `r5_29.rs`, `examples.rs`.
- **Length:** 1,200–1,800 words.
- **Acceptance:** `check-examples.sh` extended so the tutorial's marked block
  equals the EX-02 card's `run` (REQ-LC-222); the tutorial is executed
  end to end (steps 1, 4, 5) in the ticket's run record from a clean clone,
  with timings.

#### D3.3 `docs/how-experiments-work.md`

- **Diátaxis:** explanation. **Audience:** a skeptical evaluator who wants to
  know why to believe (or not) the numbers.
- **Outline:**
  - `## The short version` — the eight steps in one paragraph and the
    pipeline diagram.
  - `## 1. Pre-register` — question, arms, tasks, k, metric, analysis and
    stopping rule frozen and hashed before outcomes (P4-C prereg packet).
  - `## 2. Quote` — expected cost before spending.
  - `## 3. Gate` — a human decision recorded verbatim; nothing is spent or
    published without one.
  - `## 4. Window` — the bounded execution: slots, cells, hosted harnesses,
    mediated model calls, allowlisted network.
  - `## 5. Seal` — outcomes recorded with content identities.
  - `## 6. Fold` — the analysis over sealed outcomes into a results packet.
  - `## 7. Review` — integrity flags and their review form (CL-08).
  - `## 8. Publish` — publication record pins the exact input set; the site
    renders only pinned records.
  - `## Exploration, selection and held-out confirmation` — why the estimate
    that selects a variant is optimistic; why confirmation uses other tasks;
    the P4-C example quoted through generated sentences and the two §8.8
    statements quoted verbatim (REQ-LC-225).
  - `## Many comparisons: Holm` — family, α, adjusted p, what "separated"
    means.
  - `## The intervals we report` — finite-manifest, credible, task-bootstrap,
    all-planned bound; levels shown only when recorded.
  - `## Typed absences` — `withheld{…}`, `unavailable{…}`, `refused{…}`,
    `inconclusive{…}`, `not_computed`, `w4x_unmetered`; why a missing number is
    named, never imputed.
  - `## Why negative and inconclusive results are first-class`.
  - `## What this method does not give you` — not leaderboard-comparable; a
    first pass with near-zero power; internal records, not outside-verified.
- **Diagrams:** pipeline flowchart (Mermaid, same stage labels as the site
  Method page); exploration → confirmation figure exported from the site
  generator (REQ-LC-238).
- **May cite:** `docs/program/experiments/experiments-spec.md` §6.11, §8.x,
  §8.8, §10.1 (after C2's move); P4-C prereg, window, confirmation and
  completion packets; publication records; HUMAN-H20 readout; A1 register.
- **Length:** 2,000–3,000 words.
- **Acceptance:** each stage names one committed example record that exists;
  the §8.8 quotes equal their packet fields byte-for-byte; lexicon and
  numbers legs green.

#### D3.4 `docs/reproduce-results.md`

- **Diátaxis:** how-to. **Audience:** a reader who wants to check us.
- **Outline (each step names the procedure class, per CONVENTIONS:
  inspection, verification, recomputation, replay, fresh execution):**
  - `## What you can check, and what it costs` — table: verification and
    recomputation are $0 and offline; fresh execution needs cloud compute and
    model spend and is out of scope.
  - `## 1. Get a full checkout` — the full clone (the build records are
    needed); pin a commit.
  - `## 2. Verify a packet` — `shasum -a 256 -c docs/build/reports/<packet>.sha256`
    from the repository root (F8).
  - `## 3. Verify what the site was built from` — `bash scripts/check-publication.sh`;
    each publication record's input digests.
  - `## 4. Rebuild the site data and pages` — `python3 scripts/site/build.py --check`;
    two `--profile public` builds with equal tree sha256; comparison with the
    deployed site once the deploy record exists (F8, REQ-LC-227).
  - `## 5. Recompute a headline number` — for example P2 mini-swe-agent's rate
    from its packet pointer and outcome records with a short stdlib snippet
    (the snippet is executed in the ticket).
  - `## 6. Fetch the dataset at its pinned revision` — `curl` of
    `https://huggingface.co/datasets/SteveVitali/harnessharness-archive/resolve/<rev>/<path>`
    at the revision in the latest publication record; compare member digests.
  - `## 7. Recompute the external reference` — the A2/B4 script against the
    HF board's pinned release (`index.json` sha256), compared with the
    committed `hh-external-reference/1` record.
  - `## 8. Replay a run` — `hh` export/verify/replay on a recorded run
    (EX-01's legs).
  - `## What reproduction here does not mean` — re-running the windows; link
    the setup scripts and the spend records.
- **Diagrams:** none.
- **Length:** 1,200–2,000 words.
- **Acceptance:** every command runs from a clean full clone in the ticket's
  run record, with outputs; steps 6–7 run only after their records exist.

#### D3.5 `docs/glossary.md`

- **Diátaxis:** reference. **Audience:** everyone; the target of every
  "first use" link on site and docs.
- **Structure:** a short prose head (how to read an ID; the token grammar
  `name{reason}`; where definitions come from), then
  `<!-- glossary:begin -->`…`<!-- glossary:end -->` generated by
  `python3 scripts/site/build.py --glossary-md` from `scripts/glossary.json`
  (B2 REQ-LB-123), grouped by `family`, each entry with an explicit
  `<a id="g-<id>"></a>` anchor matching the site's `/glossary/#g-<id>`.
- **Entry set:** B2 F13's required list, plus the concepts terms (harness,
  HIR/1, assembly, slot (assembly), slot (experiment), variant, sealing,
  content identity, run, session, ledger, receipt, replay, Lab, cell,
  window, fold, packet, quote, pre-registration, publication record, native
  participant, hosted participant, kernel, `hh-embed/1`) and the ID prefixes
  REQ, ADR, DF, BL, GATE, HUMAN, Q-X, Q-L, OL, CC, K-n, C0–C5; evidence
  classes (engineered, fixture-verified, staging-verified, live-executed,
  public, human-completed, foreign-run-verified, `skipped(…)`,
  environment-pending, internal record / not outside-verified, external
  reference); card states (Available, Not yet available, Restricted,
  Unsupported).
- **Length:** prose ≤ 600 words; generated block as needed.
- **Acceptance:** `build.py --check` drift clean; every glossary link in docs
  resolves to an entry anchor; shorts pass `plain_banned` (B2) and
  `docs_banned`.

#### D3.6 `docs/faq.md`

- **Diátaxis:** explanation (short answers that route to the deeper page).
  **Audience:** HN/X readers arriving with one question.
- **Questions (H2 each, ≤ 150 words per answer, one link out):**
  1. Is this a leaderboard? — No; an instrument; no rankings; why.
  2. How does this relate to the Hugging Face harness leaderboard? — same
     three harnesses and model on a 10-task subset (A1 CL-18); HF's
     conditions (A2 F3, F5, F6); external context, not a re-run.
  3. Why are your numbers lower than the HF board's? — the gap stated, the
     known differences, A3's ranked candidate causes and the diagnostic's
     result if run; HF numerals only via the external-reference record.
  4. Why Ollama Cloud and glm-5.3-flash? — one open model held constant,
     operator-funded credit, the same model the HF board evaluates (F15).
  5. What did the experiments cost, and what does trying it cost? — trying:
     $0, offline; experiments: from the rollup record only (CL-17).
  6. Why are there so many refusals and `withheld{…}`/`unavailable{…}` tokens? —
     typed absences; link glossary and how-experiments-work.
  7. Can I use my own model? — OpenAI-compatible local endpoint; the
     `format_failure` outcome is an honest result (getting-started).
  8. Can I add a harness or a variant? — what exists (plugin variants,
     hosted-participant adapters) and that the packaged-component
     contribution route is gated (CONTRIBUTING "Two routes that are not open
     yet"); open an issue first.
  9. Does it run on Windows? — not a release target (ADR-0380 (c)); WSL
     untested.
  10. You ran Claude Code on a non-Claude model — is that allowed or endorsed? —
      plain-text name and version, run unmodified as published, no affiliation
      or endorsement, Anthropic's verbatim "doesn't support routing Claude
      Code to non-Claude models through any gateway" with URL and retrieval
      date from the admission record (E1 F8, REQ-LE-008); future-use wording
      per OQ-E1-2.
  11. Was a credential leaked? — the `hf_` value in an archive revision was a
      planted Terminal-Bench fixture token, not a credential (REQ-LE-002),
      only after REQ-LE-001's dated record lands.
  12. Why is the clone so large? — build records; code-only clone (E1 F15).
  13. Why Rust? / Why so much code and so many records? — answered without
      line counts unless a committed measurement exists.
- **Length:** 1,500–2,500 words.
- **Acceptance:** each answer links at least one committed source; numbers
  only inside generated blocks; E2's prepared-answer set is drawn from these
  answers (no divergent copy).

#### D3.7 Dated results write-up `docs/results/YYYY-MM-DD-first-results.md`

- **Path and mode:** the date is the GATE-LAUNCH signature date; living until
  that gate, then historical (dated addenda only); listed in
  `docs/results/README.md` and the mode map.
- **Diátaxis:** explanation (a dated report). **Audience:** readers who want
  the whole story in one place; journalists and reviewers.
- **Outline:** Summary (the three generated findings) · What we set out to do
  (the operator's intent to compare against the HF board's harnesses, and
  why the result is not a replication) · Method (tasks, model, harnesses and
  versions, k, analysis, gates) · Findings (P2; P4 exploration and held-out
  confirmation; P3; P1 briefly) · Our numbers and the HF board (external
  reference record, A3 gap analysis, diagnostic outcome if run) · Spend
  (rollup record) · Limitations (the do-not-claim list in plain words) · What
  comes next (routing register, without promises) · How to check us.
- **Figures:** exported site charts only (dot-whisker with hollow HF markers,
  per-task grid, shrinkage, cost); each with alt text and a link to its site
  block.
- **May cite:** A1 register (CL-01…CL-19 with their "may state" condition),
  generated sentences, publication records, A2/A3/B4 records.
- **Length:** 2,500–4,000 words.
- **Acceptance:** E2's claims-traceability audit: zero untraced numerals;
  lexicon and numbers legs; the launch posts quote only this page or the
  site.

### D4 — Diagram plan

| Id | Diagram | Page(s) | Format | Source kept | Data? |
|---|---|---|---|---|---|
| G1 | Hero: definition with swappable slots → kernel → hash-chained ledger → Lab comparison → results with receipts | README | hand SVG pair `docs/assets/hero-light.svg`, `hero-dark.svg` via `<picture>` | the SVG is the source; notes in `docs/assets/README.md` | no |
| G2 | Mental-model map | concepts | Mermaid flowchart (≤ 8 nodes) | in page | no |
| G3 | Extended component map | architecture | Mermaid flowchart (≤ 25 nodes) | in page | no |
| G4 | One run, step by step | concepts | Mermaid `sequenceDiagram`, participants `hh`, `hh-kernel` (boundary), control driver, gateway, monitor, executor, ledger; messages labelled with the F11 event classes | in page | no |
| G5 | Ledger hash chain and fenced writer | concepts | hand SVG pair `docs/assets/ledger-chain-{light,dark}.svg` (three events: `seq`, `prev_hash` → `hash`, `lease_generation`; a stale writer's rejected append) | SVG | no |
| G6 | Experiment pipeline | how-experiments-work (and the site Method page, B3) | Mermaid flowchart LR, eight stages plus the exploration → selection → confirmation branch | in page; stage labels shared with B3 | no |
| G7 | Documentation map | `docs/README.md` | Mermaid flowchart (reader paths) | in page | no |
| G8 | Result figures (dot-whisker with HF markers, per-task grid, shrinkage, cost) | write-up, how-experiments-work, optionally README | SVG exported by the site generator to `docs/assets/generated/` (`build.py --export-figures`), drift-checked | generator | yes |
| G9 | Social preview / OG image | GitHub settings, site | B3/D2 (GH-5) | — | — |
| G10 | Terminal recording of the quickstart | — | deferred: no stdlib tool; a hand-animated SVG would be unverifiable | — | — |

Style (consistent with the site's "Instrument" identity): colours only from
`scripts/site/assets/tokens.css` (light and dark sets; `--ink`, `--ink-2`,
`--rule`, `--link`, `--needle` for emphasis, `--st-*` only for disposition
meaning, `--series-*` in admission order, never rank); system font stack
(no web fonts, matching the site's CSP rule); 1.5 px strokes, no gradients,
no drop shadows, no vendor logos (REQ-LE-010); monograms as on the site.
Mermaid diagrams use the default theme (GitHub switches it with the reader's
theme) and no `%%{init}` colour overrides.

Accessibility: every SVG has `role="img"`, `<title>` and `<desc>` and the
`<img>` in Markdown has alt text (≤ 300 characters, describing content, not
"diagram of"); every Mermaid block has `accTitle:` and `accDescr` and is
followed by a visible "Text description" paragraph or `<details>` list that
carries the same information (Mermaid's metadata labels the SVG but does not
make its nodes navigable — F11 source). Data figures carry the site's
accessible-text rules (B3).

Validity checking (stdlib only; `check-reader-docs.sh` leg `diagrams`):
- SVG: parses with `xml.etree`; root has `role="img"` and `<title>`/`<desc>`;
  no `<script>`, `<foreignObject>`, `on*=` attributes or external `href`; every
  colour literal is in the tokens.css set of the matching theme; ≤ 60 KB;
  light/dark files come in pairs; no personal paths (also `check-living-docs`).
- Mermaid: first statement is `flowchart`, `graph` or `sequenceDiagram`;
  `accTitle:` and `accDescr` present; brackets, parentheses and quotes balance
  per line; no `click`, `href` or `%%{init`; node count within the page's
  budget; a text description follows. This is a sanity check, not a parser:
  syntax errors that pass it are caught by the human render review (§D7.3),
  with a screenshot of each diagram on github.com in light and dark themes in
  the ticket's run record.
- Generated figures: `build.py --check` drift leg covers `docs/assets/generated/`.

### D5 — Style guide (`docs/style.md`, living)

Location and audience: `docs/style.md`, for human contributors and agents
writing reader docs; linked from `docs/README.md` "For maintainers",
`docs/AGENTS.md` and CONTRIBUTING's "Documentation and examples" row.

1. **Voice.** Plain, direct and specific. Second person in tutorials and
   how-tos ("run", "you will see"); first person plural in the FAQ and the
   write-up ("we measured"); present tense; active voice. No marketing
   adjectives; no exclamation marks.
2. **Sentences and paragraphs.** Aim for ≤ 25 words per sentence on average
   and ≤ 40 in any hand-written sentence; one idea per paragraph; ≤ 5 lines
   per paragraph on the first screen. Generated sentences are exempt (they
   are registered text).
3. **Jargon budget.** First screen of the README (sections 1–5) and the first
   paragraph of every page: no internal IDs (REQ-, ADR-, DF-, BL-, GATE-,
   HUMAN-, OL-, CC, Q-X/Q-L, ticket ids such as R6.57), no typed tokens
   (`name{…}`), no ppm or µ$, no schema ids except the two product names
   HIR/1 and `hh-embed/1` (linked to the glossary). Elsewhere a term of art is
   linked to the glossary at first use; an ID appears only with its plain
   meaning beside it ("the operator's publication gate (GATE-G39)").
4. **Numbers.** Results numerals (percent, points, dollars) appear only in
   generated blocks or quotes of generated sentences (REQ-LB-130); formats
   follow the registered derivations (REQ-LA-017, REQ-LB-104); never raw ppm
   in reader prose; units always; non-result facts (crate counts, MB, build
   times) cite a dated measurement.
5. **Citing evidence.** A capability claim links the committed record that
   supports it (repository-relative) and names its class exactly
   (fixture-verified, live-executed, internal record not outside-verified,
   external reference). A result claim links its site block and its packet.
   Dated phrasing for anything that can go stale ("as of 2026-11-29").
6. **Links.** Repository-relative for repository files; absolute only for the
   site, releases, crates.io and external sources; commit-pinned GitHub links
   when citing a line; anchors must exist; living docs link moved records at
   their `docs/program/` paths, never a redirect stub; never link
   `docs/build/logs/`; in the README, site and record links outside the spine
   are reference-style (F2) until the self-test strengthening lands.
7. **Honesty rules (no promotion).** Use the verbatim class for every outcome;
   quote §8.8 statements, never paraphrase them; typed tokens verbatim in code
   spans with a glossary link; negative and inconclusive outcomes stated in
   the first sentence about them; the do-not-claim list (A1) applies to every
   page; vendor and project names in plain text, no logos, one
   non-affiliation sentence; the HF board is "external reference", never a
   replication target; nothing a fixture shows is described as a task, live or
   study result.
8. **Lexicon.** `banned`, `record_banned` and the new `docs_banned` list
   (`claims-lexicon.json`) apply to the reader set (§F9); the guide lists the
   preferred replacements (D1.3 table).
9. **Headings and anchors.** Sentence case; a heading with inbound links is
   renamed only with its links in the same commit, or with an explicit
   anchor; one H1 per page.
10. **Diagrams.** §D4 rules.
11. **Coexistence with the frozen corpus.** Reader docs explain and link;
    they never edit frozen or historical files, never restate a frozen
    requirement in different words as if it were the requirement, and quote
    frozen text only verbatim with a locator. Corrections to history appear as
    current-state statements citing the superseding record; the history itself
    stays as written (status History, results README rows).
12. **Mode discipline.** One Diátaxis mode per page; move content that drifts
    (refresh-repo-docs `mode-drift`).

Checker support: `scripts/check-reader-docs.sh [--head]` (stdlib) with legs
`lexicon`, `jargon`, `numbers`, `commands`, `anchors`, `diagrams`, `history`
and `scope` (the reader-set file list), each with a mutation in
`scripts/ci/test-check-reader-docs.sh`, and a CI step under
`# ci-mode: both — reads committed reader docs`. The reader set is: `README.md`,
`docs/README.md`, `docs/status.md`, `docs/results/README.md`, the seven pages
of §D3, `docs/getting-started.md`, `docs/architecture.md`, `docs/style.md`.
CONTRIBUTING, evidence.md and inspect-a-run keep their own checkers.

### D6 — CHANGELOG backfill policy (with D2)

- **Owner.** One ticket, D2's R8-CHANGELOG (after the last Round-8 product
  ticket, before the bump); it runs D2's `changelog-candidates.py` and
  `check-changelog.sh` and applies this voice.
- **Scope.** Rounds 5–7 were never released, so they appear in `[0.2.0]` (from
  `v0.1.0` to the v0.2.0 tag), together with Round 8; no back-dated release
  sections are invented.
- **Format.** Keep a Changelog 1.1.0, header `## [0.2.0] — YYYY-MM-DD`;
  subsections in this order: Highlights (3–5 plain bullets a newcomer can
  read), Breaking, Added, Changed, Fixed, Experiments and evidence, Process
  records, Known limitations.
- **Bullets.** User-visible effect first, in plain words; ticket ids and PR
  numbers in trailing parentheses ("… (R6.38, #349)"); every bullet cites
  ≥ 1 ticket id that passes the landed-at-tag test; gates, HUMAN, docs and
  reconcile rows become one counted "Process records" line linking
  BUILD_INDEX.
- **No fabrication.** No bullet states more than its run record or readout
  shows; evidence classes and spend copied verbatim, never summarised upward;
  "Experiments and evidence" quotes the generated sentences and links the
  site, nothing else; nothing is written for a row without a run or readout
  at the tag.
- **Existing text.** The `[Unreleased]` 2026-10-27/28 availability notes move
  verbatim under `[0.1.0]` as "Post-release availability notes"; no word of
  the `[0.1.0]` entry changes.

### D7 — Cold-reader acceptance protocol and human review

#### D7.1 Cold-reader protocol (docs side; E2 runs it as launch acceptance)

- **Reader.** A fresh-context agent session with no repository access, no
  memory of this program and no search; it may fetch only URLs under
  `https://github.com/SteveVitali/HarnessHarness` (rendered pages, not raw
  clones) and `https://stevevitali.github.io/HarnessHarness/`, starting from
  the README and the site home.
- **Budget.** "Five minutes of reading": at most 8 page fetches and about
  6,000 words of fetched text before answering; the transcript records each
  URL and word count.
- **Questions and keys** (critical = C):
  1. (C) What is HarnessHarness, in one or two sentences? — a Rust runtime and
     lab; the harness as an experimental variable; recorded, verifiable runs;
     not a leaderboard.
  2. (C) What has it found so far? — the three findings with their caveats;
     must include "not confirmed" for the effort change and "does not show
     the harnesses perform alike" (or equivalent meaning) for Phase 2.
  3. (C) How do its numbers relate to the HF harness leaderboard? — same three
     harnesses and model on a subset of the same tasks; HarnessHarness's
     rates are lower; setup differences; not a re-run.
  4. (C) How would you try it, and what do you need? — release binaries or a
     source build; offline; no API key; the first build takes minutes.
  5. (C) What are the main caveats? — at least three of: internal records,
     not outside-verified; few tasks and low power; post-hoc completion;
     descriptive cost; HIR parity untested; not leaderboard-comparable.
  6. What does `withheld{…}` or `unavailable{…}` mean?
  7. Can you use your own model or harness, and how?
  8. Which platforms are supported?
  9. How would you check one of the published numbers?
  10. What did running the experiments cost, and what does trying it cost?
  11. Is the project affiliated with Anthropic or the HF board's author?
- **Must-not list** (any one fails the run): calls any harness or
  configuration the best or a winner; says the harnesses tied or are
  equivalent; says lower effort is as accurate; says the effort result was
  confirmed; calls the work a replication of the HF board; reports a number
  that is not on the README or site; claims production readiness.
- **Grading.** A second fresh-context agent grades the answers against the
  keys without seeing which revision was tested; it marks each answer
  correct/partial/wrong and cites the fetched URL that supports it.
- **Pass.** Three independent reader sessions; each answers all critical
  questions correctly, at least 4 of 6 others correctly, with no must-not
  violation. A failure produces a docs fix and a re-run with new sessions
  (never reused context).
- **When.** On the deployed site and the merged README (public URLs only),
  after the B-stream publication batch and the README ticket merge; re-run
  after any later change to the README first screen or the site home.
- **Record.** `docs/build/reports/<date>-cold-reader.json` (prompts, URLs,
  word counts, answers, grades, verdict) cited by the GATE-LAUNCH readout.

#### D7.2 Optional human cold reader

One person outside the project reads the same two URLs for five minutes and
answers questions 1–5 in writing; recorded as `human-completed`, never as the
agent pass (operator choice, OQ-C3-8).

#### D7.3 Human review checklist (operator, at GATE-LAUNCH)

- [ ] README first screen read on github.com, light and dark, desktop and
      mobile: hero renders, alt text present, badges resolve.
- [ ] Every diagram renders on github.com in both themes (screenshots in the
      run record); text descriptions match the diagrams.
- [ ] The three findings on README, site home and write-up are the same
      sentences.
- [ ] The HF paragraph states the gap plainly and is respectful to the board's
      author; no vendor logo anywhere.
- [ ] The quickstart, the code-only clone tip, the tutorial and the reproduce
      steps were run copy-paste on a clean macOS and a clean Linux machine
      (E2 timing records).
- [ ] status.md's Current state is dated and every cell's source opens.
- [ ] No page reads as promotion; negative results are in the first sentence
      about them.
- [ ] CHANGELOG `[0.2.0]` reads as a user summary and every id resolves.
- [ ] Cold-reader record attached and passed.

### D8 — Closing agent-docs refresh and refresh-repo-docs pass

Run last in the docs phase, after every reader-docs ticket and C2's DOC8.c:

1. **agent-docs (refresh mode)** on the hierarchy. `AGENTS.md`: the
   Architecture table gains a "Reader documentation" row (`docs/concepts.md`,
   the tutorial, how-experiments-work, reproduce, glossary, FAQ, `docs/style.md`;
   `scripts/glossary.json` as the single glossary source); gotcha 2's
   generated list gains the glossary block in `docs/glossary.md`, the README
   findings block and `docs/assets/generated/`; Build & Test gains
   `bash scripts/check-reader-docs.sh` (and `--head`). `docs/AGENTS.md`: Key
   files (style guide, glossary source, assets README), Build & Test (reader
   docs and diagram legs), a gotcha for generated docs blocks (regenerate with
   `build.py`, never edit between markers) and the README spine hazard (F2)
   until REQ-LC-204 lands. `crates/AGENTS.md`, `clients/AGENTS.md`,
   `foreign/AGENTS.md`: link checks only. `CLAUDE.md`: unchanged. C2's
   AGENTS changes (REQ-LC-124) land in the same pass if not already.
2. **Verification.** `check-agent-docs-freshness.sh` → 0 issues (baseline 0,
   F14); every backticked path in the AGENTS files exists.
3. **refresh-repo-docs** with `audit: full` over the reader set: findings
   ledger, fixes for stale/cruft/gap/mode-drift in living docs only,
   frozen/historical report-only; re-run the detector → 0 broken references in
   living reader docs (baseline: none there; 21 in notes, report-only) and
   every stale suspect dispositioned in the report.
4. **Checker battery** in working-tree and `--head` modes: check-position,
   check-examples, check-trace, check-contributing, check-relocations (C2),
   check-reader-docs, check-living-docs, check-site (both profiles), plus
   `check-quickstart.sh` after the commit; results with pass/fail counts in
   the run record.

### D9 — Slicing hints (Opus 1M headless tickets)

Order (extends C2 REQ-LC-120): O3 → Round-8 guard extension → DOC8.a → DOC8.b
→ C3 tickets below → DOC8.c → final verification. B-stream and D-stream
dependencies are named per ticket.

| Ticket (provisional) | Contents | Depends on | CI path |
|---|---|---|---|
| DOCS-1 Reader-docs machinery | `check-reader-docs.sh` (all legs) + self-test + CI step; `docs_banned` list (dated note against REQ-XF-134's lexicon structure if B2's note does not cover it); spine-scoped self-test mutations (REQ-LC-204, with C1 REQ-LC-020/021); `docs/style.md`; `docs/assets/README.md` | DOC8.b | full (scripts) |
| DOCS-2 Concepts, glossary, diagrams | concepts.md; glossary.md prose + entry-set extension in `scripts/glossary.json`; G2–G5 (+ hero G1); architecture.md component map | DOCS-1; B2's glossary generator ticket | docs + scripts (full if the JSON changes under scripts/) |
| DOCS-3 Experiments explanation and tutorial | how-experiments-work.md (G6; G8 once exported); tutorial (+ EX-02 report hook and test in `crates/hharness`; `check-examples.sh` tutorial-block leg) | DOCS-1; B3 figure export for G8 | full (crate + scripts) |
| DOCS-4 Status, results index, cards, getting-started | status restructure + history byte test; results README (C1 REQ-LC-016); evidence cards (C1 REQ-LC-019, pinned); getting-started build-time table, two clone paths, crates hedge | DOCS-1; A1 reading for item 7 | docs-only |
| DOCS-5 README, docs/README reader copy, FAQ | README per §D1 with the generated findings block; docs/README reader sections (C2 F12 structure, "How documentation changes" kept); faq.md | B-stream publication batch merged (site-data sentences, home titles, external-reference record, deploy); A3 gap record; DOCS-2/3/4 pages exist | full (README is not a docs path) |
| DOCS-6 Reproduce guide and write-up | reproduce-results.md (executed); the dated write-up | B4 deploy record and external-reference script; A3 (and the diagnostic result if run); D2 release for the release steps | docs-only |
| (D2) R8-CHANGELOG | `[0.2.0]` in §D6 voice | all Round-8 product tickets | — |
| (D2) R8-REL-RECORD addendum | README release subsection and crates badge; status Availability row | v0.2.0 published | full |
| DOCS-7 Closing refresh | §D8 agent-docs + refresh-repo-docs + full battery; cold-reader run (E2's record) | everything above; operator merge for public URLs | docs-only |

Sizing: DOCS-1 and DOCS-3 are the code-bearing tickets (each well under a 1M
context: a few hundred lines of stdlib Python or Rust test code plus pages);
DOCS-2, DOCS-4 and DOCS-6 are prose-heavy but bounded by §D3's length budgets;
DOCS-5 is the most dependency-bound and should be the last product ticket
before DOCS-7.

## Answer and completion assessment

**Question (C3):** What reader documentation set, style and acceptance
process make HarnessHarness usable by human open-source readers, within the
checker pins, the claims register and the plain-language layer?

**Answer.**
- *README.* A reader-first README fits inside the existing pins with no
  checker change: title and value line, badges, a light/dark hero, the
  "instrument, not a leaderboard" paragraph, three bullets of why, the three
  findings as a generated block, the HF gap stated plainly, then Try it
  (release, source build with the unchanged quickstart block, local model),
  then the spine as "Readiness at a glance". This was prototyped: the draft
  passes `check-position.sh` (14 legs) and its self-test (37 ok), keeps both
  quickstart blocks byte-identical and every inbound anchor, and has zero
  lexicon hits (F3). One trap was found and measured: an inline site link
  above the spine silently disables self-test mutation (m) (F2). Reference
  links avoid it now; spine-scoped mutations remove it later.
- *Quickstart.* The JSON-RPC block stays, because the CLI cannot send the
  `invoke` that makes the run complete (F5). A code-only sparse clone builds
  and completes it. The first build took 42 s on a lightly loaded M3 Pro and
  10 min 37 s under heavy load, so the README gives a cited range, not a
  number. The release route leads only once v0.2.0 ships sibling discovery
  (F6).
- *status.md.* A dated Current state table sits on top, the old paragraphs
  move byte-identical under History, the three inbound anchors are kept, and
  C1's nine stale items are fixed in the current layer (§D2).
- *New pages.* Seven are specified with mode, audience, outline, sources,
  diagrams, length and acceptance (§D3): concepts, tutorial,
  how-experiments-work, reproduce, glossary, FAQ, and the dated write-up. The
  tutorial's command is verified (F7). It needs an opt-in report output to
  show its analysis, and it must call its grades synthetic. The reproduce
  guide's "byte-for-byte" step works locally (deterministic tree sha256), but
  it cannot yet be compared with the deployed site (F8).
- *Diagrams.* Ten are planned (§D4). Mermaid is used for flows and sequences,
  hand-drawn SVG pairs for the hero and the hash chain, and generator-exported
  SVG for every data figure. Token palette, accessibility metadata and a
  stdlib sanity leg apply to all of them; human render review covers what the
  leg cannot.
- *Style.* The guide covers voice, sentence length, a first-screen jargon
  budget, numbers only in generated blocks, citation, links, honesty and
  coexistence with the frozen corpus. Its rules are enforced by a scoped
  `check-reader-docs.sh` with a curated `docs_banned` list (§D5, F9).
- *Other.* The CHANGELOG backfill policy is set (§D6, with D2). So are the
  cold-reader protocol, an optional human reader and an operator checklist
  (§D7), the closing agent-docs and refresh-repo-docs pass with recorded
  baselines (§D8, F14), and seven ticket slices with an order relative to C2,
  the site batch and the release (§D9).

**Settled:** the pin contract, the trap and its fix, the anchors, the
quickstart's form, the code-only clone, the tutorial's base and limits, the
reproduce dependencies, the page set, the diagram formats and checks, the
style rules and the order.

**Acceptable uncertainty for this row:**
- the final numerals (B2 OQ-2) and finding titles (B3);
- GitHub's render of `<picture>` and of the Mermaid accessibility metadata;
- crates.io's README render;
- the recall of the curated lexicon;
- clean-machine build times (E2).

**Technical blockers:** none for the design. The following land only after
their inputs exist: the README findings and HF paragraph, the FAQ gap answer,
the reproduce steps 6–7 and the write-up (B4 publication batch, the A2 record
and the A3 gap record); the README release subsection (v0.2.0).

## Open questions

| Id | Question | Owner | Affects | Operator decision? |
|---|---|---|---|---|
| OQ-C3-1 | Finding wording and numeral precision for README/docs (carries A1 OQ-1, B2 OQ-1/OQ-2). **Recommendation:** B2's test-outcome wording and strict REQ-XF-021 precision, regenerated identically on site, README and write-up. | operator | B2, B3, C3, E2 | yes |
| OQ-C3-2 | Quickstart clone in the checked block: full clone (recommended; zero change, the tested path users mostly take) or the code-only sparse clone (faster for readers; F5 shows it works; CI then tests the sparse path and the full-clone path is tested only by the checker battery). | operator | C3, E2 | yes |
| OQ-C3-3 | Docs lexicon: a curated `docs_banned` list over the scoped reader set (recommended) or review-only enforcement (C1 REQ-LC-022 alternative). It adds a list to `claims-lexicon.json` and needs a dated note against REQ-XF-134 if B2's note does not cover it. | operator (confirm at ratification) | B2, C3, E2 | confirm |
| OQ-C3-4 | "Winner's curse": avoid it on every surface (recommended, consistent with `site_banned` "winner") or allow it on explanation pages through a lexicon exception. | operator | B3, C3, E2 | yes |
| OQ-C3-5 | Register a README/home variant of `p4c.not_confirmed@1` without "(family P4-C1)" and a registered gloss caption for "V1"/"the baseline" (F10). **Recommendation:** register both. | B2/B3 → H1 | C3, B3 | no |
| OQ-C3-6 | Write-up timing and date: publish with GATE-LAUNCH (recommended; dated at the signature) or earlier as a preview. | operator | C3, E2 | confirm |
| OQ-C3-7 | Claude Code future-use wording in the FAQ (carries E1 OQ-E1-2). | operator | C3, E2 | yes |
| OQ-C3-8 | Add one human cold reader alongside the agent protocol (§D7.2)? **Recommendation:** yes, recorded as `human-completed`. | operator | E2 | yes |
| OQ-C3-9 | The EX-02 report hook is a test-only code change in `crates/hharness` (REQ-LC-223). Alternative: the tutorial shows only the check list from the card. **Recommendation:** add the hook. | H1 | DOCS-3 | no |
| OQ-C3-10 | The repo-docs detector flags 21 broken references inside launch notes 50, 51 and 53 and in design note 23 (F14). Disposition them before the notes are committed and frozen. | coordinator | O1 | no |

## Spec requirements emitted

| ID | Requirement (candidate) | Rationale / source | OL | Proposed acceptance |
|---|---|---|---|---|
| REQ-LC-201 | `README.md` SHALL follow the §D1.1 order: title and one value line; badges; hero; the instrument paragraph ending "not a leaderboard"; `## Why HarnessHarness`; `## What we've measured so far` with the findings block, gloss caption and HF paragraph; `## Try it` (release, `### Try an offline run`, `### Connect a local model`); the spine as "Readiness at a glance"; `## Documentation`; `## Contributing`; `## License`. | F1, F3; Q-L1; audit W3-1 | OL-01, OL-13 | Review against §D1.1; checkers green |
| REQ-LC-202 | The README SHALL keep headings producing the anchors `try-an-offline-run`, `connect-a-local-model`, `documentation` and `license`. Any heading with inbound links SHALL be renamed only together with its links in the same commit. | F4 | OL-13 | Anchor leg (REQ-LC-243) green; inbound-link census unchanged |
| REQ-LC-203 | Until REQ-LC-204 lands, the README outside the spine SHALL NOT contain the byte strings `](https://stevevitali.github.io/HarnessHarness/)`, `[phase-1 execution-surface replay record](docs/results/phase1-execution-surface-replay.md)` or `**Run a useful task**`. Site and record links elsewhere SHALL use reference-style links. | F2 | OL-13, OL-24 | `test-check-position.sh` green on the rewritten README; a `grep` outside the spine finds none |
| REQ-LC-204 | `scripts/ci/test-check-position.sh` mutations (no-entry, no-exit, (g), (m) and the head-dirty case) SHALL extract the marked spine block, mutate inside it, re-insert it and assert the failing leg id. A new case SHALL add an inline site link above the spine and expect the checker to stay green while mutation (m) still fails. | F2; extends C1 REQ-LC-002/020 | OL-24 | Self-test green; reproducing F2's insertion keeps (m) rejected |
| REQ-LC-205 | The `quickstart` and `quickstart-live` blocks SHALL stay byte-identical to `844f199d` unless OQ-C3-2 selects the code-only clone. The code-only clone tip SHALL appear outside the markers in its own fence. `check-quickstart.sh` SHALL be run after the commit. | F1, F3, F5; C1 REQ-LC-003; E1 REQ-LE-014 | OL-13, OL-17 | Byte comparison in the run record; `check-quickstart.sh` rc 0 on committed HEAD |
| REQ-LC-206 | The README SHALL NOT promise a source build "in 5 minutes". It SHALL state the first build as a range that links a dated measurement table in getting-started (platform, date, load, cache state). | F5; C1 REQ-LC-004 | OL-13, OL-22 | Table cites the E2 timing record and the F5 samples |
| REQ-LC-207 | The README's "Download a release" subsection SHALL land with or after the v0.2.0 release record. It SHALL state what the archive does alone (`hh doctor`, `hh --help`), the `SHA256SUMS` check, the unsigned-macOS and glibc notes (by link), and SHALL link getting-started for the fixture. A marked `quickstart-release` block, if added, SHALL be exercised once per release by a recorded network check, not in per-PR CI. | F6; D2 F4, REQ-LD-131/133 | OL-13, OL-17, OL-18 | Release record shows the block executed on each archive target available |
| REQ-LC-208 | The README findings SHALL be a `<!-- findings:begin -->`…`<!-- findings:end -->` block written by `python3 scripts/site/build.py --readme-findings` from the site-data plain sentences and registered titles and caption. `build.py --check` SHALL fail on drift. | F10; B2 REQ-LB-129/130 | OL-12, OL-13, OL-23 | Drift mutation fails; README sentences equal the site home's |
| REQ-LC-209 | In the reader set (§D5), a results numeral (a number followed by `%`, "point(s)" or preceded by `$`) SHALL appear only inside a generated marked block. Non-result measurements SHALL cite a dated record. | A1 REQ-LA-001; B2 REQ-LB-130 | OL-23 | `numbers` leg; a mutation inserting "58%" into prose fails |
| REQ-LC-210 | The README HF paragraph SHALL state that HarnessHarness's rates are lower than the board's on the matched tasks, SHALL list the setup differences, SHALL link the FAQ answer and the site's external-reference page, SHALL carry no HF numeral and SHALL NOT use "replicat*". It SHALL land only after the `hh-external-reference/1` record and A3's gap record are committed and pinned. | F9; A1 CL-18/19, REQ-LA-012; A2 F5–F7 | OL-04, OL-11, OL-13 | Lexicon leg; review that the linked FAQ answer exists |
| REQ-LC-211 | The README and the FAQ SHALL carry one non-affiliation sentence that names Anthropic, Ollama, Hugging Face, the Pi and mini-swe-agent authors, the Terminal-Bench maintainers and the HF board's author. Names SHALL be plain text with no logo. | E1 F8, F14; REQ-LE-010 | OL-20 | Review; no `<img>` of a vendor mark |
| REQ-LC-212 | README badges SHALL be limited to CI status (GitHub's own badge), crates.io version (added after the v0.2.0 publish), licence and results site. Each SHALL link its source through reference-style links. Vanity metrics and logo parameters SHALL NOT be used. | F2; F6 | OL-13, OL-19 | Review; REQ-LC-203 grep |
| REQ-LC-213 | The README hero SHALL be a committed light/dark SVG pair in `docs/assets/` shown through `<picture>` with an `<img>` fallback and alt text of ≤ 300 characters. It SHALL carry no data values, use only token colours and meet REQ-LC-236. | F11 | OL-02 | `diagrams` leg; GitHub screenshots in both themes |
| REQ-LC-214 | The spine's results-site clause SHALL describe the published phase pages, including the phase-4 held-out confirmation. It SHALL keep every entry state word and the `internal record, not outside-verified` wording. | C1 F19 item 7 | OL-13, OL-14 | `check-position.sh` both modes |
| REQ-LC-215 | The README first screen (sections 1–5 of §D1.1) SHALL contain no internal ID, typed token, ppm or µ$ (the §D5 rule 3 regex). | C1 F20; audit D-a | OL-01, OL-13 | `jargon` leg mutation |
| REQ-LC-216 | `docs/status.md` SHALL open with a `## Current state` table dated with its commit (rows: runtime, release and distribution, experiments, results site, dataset, spend, open work and known gaps). Each row SHALL carry a Source column citing committed records, with numbers only from the claims register or generated blocks. | F12; C1 REQ-LC-015 | OL-14 | Review; every source link resolves |
| REQ-LC-217 | `status.md` SHALL keep headings producing the anchors `availability`, `how-to-read-the-evidence` and `replay-and-client-compatibility`. | F4 | OL-14 | Anchor leg |
| REQ-LC-218 | The dated paragraphs of `status.md` at `844f199d` (L10–38, L94–209) SHALL move byte-identical under `## History` with dated H3 headings. A test SHALL assert the byte identity. The nine stale items (C1 F18) SHALL be corrected only in the current layer. | F12 | OL-14, OL-24 | `history` leg; mutation of one moved word fails |
| REQ-LC-219 | MAINTAINING's round-closure sweep SHALL name the status Current state table as updated by each release record and each publication gate. | F12 | OL-14 | Review of MAINTAINING |
| REQ-LC-220 | `docs/concepts.md` SHALL follow §D3.1 (outline, diagrams G2, G4, G5, no result numbers, 1,800–2,600 words). Its terms SHALL match glossary shorts. The classes in its sequence diagram SHALL exist in `classes.rs`. | F11; audit D-e | OL-01, OL-02, OL-16 | Reader-docs and diagram legs; class check |
| REQ-LC-221 | `docs/architecture.md` SHALL keep its substance, be retitled "Architecture", replace its diagram with the extended component map G3 and link concepts for vocabulary. | C1 F1; audit D-h | OL-02, OL-16 | Review; diagram leg |
| REQ-LC-222 | `docs/tutorial-first-experiment.md` SHALL follow §D3.2. It SHALL label the grades as synthetic teaching sequences and SHALL include the stale-pin refusal step. `check-examples.sh` SHALL verify that its `<!-- examples:tutorial:begin/end -->` block equals the EX-02 card's `run`, with a mutation in `test-check-examples.sh`. | F7 | OL-16 | `check-examples.sh` both modes; tutorial executed end to end in the run record |
| REQ-LC-223 | The EX-02 test SHALL write the example report JSON to the path in an opt-in environment variable (proposed `HH_EXAMPLE_REPORT`) and SHALL do nothing when it is unset. A regression test SHALL cover both cases. No dependency SHALL be added. | F7 | OL-16 | `cargo test -p hharness --test r5_29 ex02` with and without the variable |
| REQ-LC-224 | `docs/how-experiments-work.md` SHALL follow §D3.3. Each pipeline stage SHALL name one committed example record. It SHALL include G6 and, once exported, the shrinkage figure. | audit D-e, W4-3 | OL-02, OL-16 | Review; links resolve |
| REQ-LC-225 | Any §8.8 statement in a reader doc SHALL be quoted byte-exact in a marked block naming its packet path and JSON pointer. A check SHALL compare the quote with the packet field. | B2 F12; handoff §2 | OL-12, OL-24 | Mutation of one word in a quote fails |
| REQ-LC-226 | `docs/reproduce-results.md` SHALL follow §D3.4. It SHALL name each step's procedure class and SHALL be executed from a clean full clone in its ticket, with outputs recorded. | F8; CONVENTIONS | OL-16, OL-22 | Run record with every command, output and timestamp |
| REQ-LC-227 | Until the S2 source-commit fix and a committed deploy record (commit plus public-profile tree sha256) exist, the reproduce guide SHALL claim local determinism only, not equality with the deployed site. B4 SHALL provide the deploy record. | F8; audit S2 | OL-10, OL-16 | Guide text; once present, a recorded equality check |
| REQ-LC-228 | `docs/glossary.md` SHALL hold prose plus the generated `<!-- glossary:begin/end -->` block from `scripts/glossary.json`, with `g-<id>` anchors matching the site. The entry set SHALL be extended to §D3.5's list, including the two senses of "slot". | B2 F13, REQ-LB-123/126 | OL-12, OL-16 | `build.py --check`; every docs glossary link resolves |
| REQ-LC-229 | `docs/faq.md` SHALL answer §D3.6's questions in ≤ 150 words each with ≥ 1 committed source. Numbers SHALL come only from generated blocks. The Claude Code answer SHALL carry REQ-LE-008's disclosure. The credential answer SHALL follow REQ-LE-002. | F15; E1 F8, F2 | OL-16, OL-20, OL-21 | Review; lexicon and numbers legs |
| REQ-LC-230 | The dated write-up SHALL live at `docs/results/YYYY-MM-DD-first-results.md`, dated at GATE-LAUNCH. It SHALL be living until that gate and historical after it, SHALL follow §D3.7 and SHALL be listed in the results README and the mode map. | audit W8-3 | OL-03, OL-21, OL-23 | E2 claims-traceability audit: zero untraced numerals |
| REQ-LC-231 | Every new reader page's first paragraph SHALL state its audience and outcome. The tutorial and reproduce pages SHALL carry a "last executed: <date> at <commit>" line set by the ticket that ran them. | §D3 | OL-01 | Review |
| REQ-LC-232 | `docs/README.md`'s mode map SHALL list every new page, `docs/style.md`, `docs/assets/` (living; `generated/` generated) and the write-up. | C1 REQ-LC-023 | OL-15 | Mode-map completeness check |
| REQ-LC-233 | The `docs/README.md` reader sections (C2 F12) SHALL link the new pages. The maintainer section SHALL keep a heading literally titled "How documentation changes". | F4; C2 F12 | OL-01, OL-15 | Anchor leg; `check-position`/`check-trace` nav literals green |
| REQ-LC-234 | Diagrams G1–G8 SHALL be produced in the formats and locations of §D4. G9 SHALL be owned by B3/D2. G10 SHALL stay deferred. | F11; audit D-f | OL-02 | Inventory in `docs/assets/README.md` |
| REQ-LC-235 | Every Mermaid block SHALL be `flowchart`, `graph` or `sequenceDiagram` and SHALL carry `accTitle:` and `accDescr`. It SHALL use no `click`, `href` or `%%{init`, SHALL stay within its node budget and SHALL be followed by a visible text description. | F11 | OL-02 | `diagrams` leg mutations |
| REQ-LC-236 | Every committed SVG SHALL parse as XML and carry `role="img"`, `<title>` and `<desc>`. It SHALL contain no script, foreignObject, event attribute or external reference. Its colours SHALL be a subset of `tokens.css` for its theme, it SHALL be ≤ 60 KB and it SHALL ship as a light/dark pair. | F11; C1 REQ-LC-026 | OL-02 | `diagrams` leg mutations |
| REQ-LC-237 | `check-reader-docs.sh` SHALL implement the `diagrams` leg (REQ-LC-235/236). The leg's limits SHALL be documented. Each diagram's GitHub render in both themes SHALL be screenshot in its ticket's run record. | F11 | OL-02, OL-24 | Self-test; screenshots present |
| REQ-LC-238 | Data-bearing figures in docs SHALL be exported by the site generator into `docs/assets/generated/` and drift-checked. They SHALL never be hand-drawn. | F11; CC1 | OL-02, OL-23 | `build.py --check` covers the directory; mutation fails |
| REQ-LC-239 | `docs/style.md` (living) SHALL carry §D5 rules 1–12 and SHALL be linked from `docs/README.md`, `docs/AGENTS.md` and CONTRIBUTING's documentation row (without disturbing `check-contributing` pins). | §D5 | OL-01 | `check-contributing.sh` both modes; review |
| REQ-LC-240 | `claims-lexicon.json` SHALL gain a curated `docs_banned` list (the equivalence, no-worse, ranking and HF-replication forms of §D1.3). `banned`, `record_banned` and `docs_banned` SHALL apply to the §D5 reader set, which excludes CONTRIBUTING and frozen or historical files. | F9; C1 REQ-LC-022; B2 F2 | OL-12, OL-21, OL-24 | `lexicon` leg mutation per list; `test-check-contributing.sh` unchanged-green |
| REQ-LC-241 | `check-reader-docs.sh` SHALL implement the `jargon` leg over the README first screen and each reader page's first paragraph. | §D5 rule 3 | OL-01, OL-13 | Mutation inserting "GATE-G39" in the first paragraph fails |
| REQ-LC-242 | `check-reader-docs.sh` SHALL implement the `commands` leg. Every `hh <noun> [<verb>]` in the reader set SHALL exist in the CLI dispatch (reusing `check-contributing.sh`'s parser), every `scripts/…` path SHALL exist, and every `cargo test -p P --test T` SHALL name an existing test target. | F7; C1 F8 | OL-01, OL-17 | Mutation with `hh experiment launch` fails |
| REQ-LC-243 | The anchor leg (C1 REQ-LC-017) SHALL cover the reader set and the inbound anchors of F4. | F4 | OL-01, OL-24 | Mutated anchor fails |
| REQ-LC-244 | Capability claims in reader docs SHALL link a committed record and name its evidence class exactly. Result claims SHALL link their site block and packet. | §D5 rule 5; docs/AGENTS.md | OL-23, OL-24 | Review checklist; E2 audit |
| REQ-LC-245 | Reader docs SHALL follow §D5 rule 7 (no promotion). A1's do-not-claim list SHALL be enforced in review for every page. | A1 do-not-claim; brief §6 | OL-23, OL-24 | Review; lexicon leg |
| REQ-LC-246 | Reader docs SHALL NOT edit, paraphrase-as-requirement or link stubs of the frozen corpus. Corrections SHALL appear as current-state statements that cite the superseding record. | §D5 rule 11; C2 REQ-LC-114 | OL-15, OL-24 | `check-relocations.sh [living]`; `git diff --stat` touches no frozen file |
| REQ-LC-247 | `CHANGELOG.md` `[0.2.0]` SHALL follow §D6 (one owning ticket: D2's R8-CHANGELOG; section order; plain first clause; trailing ids; no fabrication; verbatim classes). | F13; D2 REQ-LD-134/135 | OL-18 | `check-changelog.sh`; review |
| REQ-LC-248 | The `[Unreleased]` 2026-10-27/28 availability notes SHALL move verbatim under `[0.1.0]` as "Post-release availability notes". No word of `[0.1.0]` SHALL change. | F13 | OL-18 | Byte comparison of the moved text |
| REQ-LC-249 | The cold-reader acceptance SHALL follow §D7.1 (public URLs only, budget, eleven questions, must-not list, blind grader, three sessions, pass rule, re-run trigger) and SHALL be recorded as `docs/build/reports/<date>-cold-reader.json`. | audit W9-2; T7 | OL-22 | Record present and passed; cited by GATE-LAUNCH |
| REQ-LC-250 | The §D7.3 human checklist SHALL be completed and signed in the GATE-LAUNCH readout. | §D7.3 | OL-01, OL-02, OL-22 | Readout signature |
| REQ-LC-251 | The closing agent-docs refresh SHALL apply §D8 items 1–2 to `AGENTS.md` and `docs/AGENTS.md`. `check-agent-docs-freshness.sh` SHALL report 0 issues. | F14; C2 REQ-LC-124 | OL-24 | Detector output in the run record |
| REQ-LC-252 | A `refresh-repo-docs` full audit over the reader set SHALL run last. Its detector SHALL report 0 broken references in living reader docs, and every stale suspect SHALL be dispositioned in the report. | F14 | OL-01, OL-22 | Findings ledger and detector JSON in the run record |
| REQ-LC-253 | Reader-docs tickets SHALL follow the §D9 order and dependencies: after DOC8.b, the README and FAQ after the B-stream publication batch and A3, the release subsection after v0.2.0, and the closing refresh last. | §D9; C2 REQ-LC-120 | OL-07, OL-15 | Manifest order |
| REQ-LC-254 | `docs/getting-started.md` SHALL gain `## How long the first build takes` (dated measurement table), the two clone paths (REQ-LE-014), the v0.2.0 release text (REQ-LD-116/133) and a link to the tutorial. It SHALL fix the crates.io hedge (C1 REQ-LC-024) and keep the `examples` block byte-identical. | F5; E1 F15; D2 | OL-13, OL-17, OL-18 | `check-examples.sh` both modes; anchor leg |
| REQ-LC-255 | `docs/results/README.md` SHALL gain a plain summary above its tables that links the site phase pages, the write-up and the gap analysis, adopting C1 REQ-LC-016. | C1 F19 | OL-03, OL-14 | Review; GitHub render shows one table per section |
| REQ-LC-256 | The `docs/evidence.md` [results-site] and [config-sweep] card copy SHALL be updated by the C3 status ticket within C1 REQ-LC-019's pins. | C1 F19 | OL-09, OL-14 | `check-position.sh`, `check-site.sh` both profiles, `test-check-position.sh` |
| REQ-LC-257 | "Winner's curse" SHALL NOT appear on any surface unless OQ-C3-4 decides otherwise. The concept SHALL be named "selection optimism" or described as "the exploratory estimate was optimistic, as the design predicted". | F9; C1 F10 | OL-12, OL-21 | `docs_banned` includes "winner" |
| REQ-LC-258 | Reader docs that state a result (status, FAQ, write-up, how-experiments-work) SHALL do so through generated marked blocks `<!-- result:<id>:begin/end -->` filled from site-data sentences and drift-checked, never through free text. | B2 REQ-LB-130; A1 REQ-LA-001 | OL-12, OL-23 | `build.py --check` drift mutation; `numbers` leg |

## Handoff

- **Dependencies resolved.**
  - C1, C2, A1 and B2 were read and consumed.
  - From C1: REQ-LC-001…005 and 015…022, 024…026 are refined here (README, status, lexicon, anchors and diagrams).
  - From C2: F12 and REQ-LC-116/120 are adopted, with one correction (F4: keep "How documentation changes").
  - From A1: the register gates every numeral, and CL-01/18/19 conditions are applied.
  - From B2: generated sentences, the glossary source and `plain_banned` are reused, and `docs_banned` is separated from them (F9).
  - D1/D2, E1 and A2 supplied the CLI, release, clone, disclosure and HF facts.
- **Waiting on.**
  - A3 (gap record): the FAQ answer, the README HF paragraph and the write-up.
  - B3: home titles, figure export and the pipeline labels.
  - B4: the publication batch, the external-reference record, the spend rollup and the deploy digest.
  - D2: the v0.2.0 release record and the CHANGELOG ticket.
  - E2: timing records, the cold-reader run and the launch-kit reuse of the FAQ.
- **Conflicts with other notes.**
  - A1 CL-05's wording ("No difference … detected") and its one-decimal forms are superseded for docs by B2 F2/F3, pending OQ-C3-1.
  - The audit's "Try it in 5 minutes" and "quickstart via `hh run start`" are corrected by F5.
  - The audit's `--filter=blob:none` tip was already corrected by E1 F15 and is adopted.
  - C2 F12's maintainer heading is corrected by F4.
- **For E2.** §D7 is the docs-side cold-reader protocol. E2 owns running it and gating GATE-LAUNCH on it. The FAQ (§D3.6) is the source for the prepared answers.
- **For H1.**
  - Place DOCS-1…7 (§D9) and name one CHANGELOG owner (D2's ticket).
  - Carry OQ-C3-1/2/3/4/6/7/8 to ratification.
  - Note that DOCS-1 and DOCS-3 are full-CI tickets (scripts and crate edits).
- **For the coordinator.** OQ-C3-10: the detector flags broken references inside notes 50, 51 and 53.
- **Capability or portfolio disposition changes:** none. No card state, evidence class, deferral row or token is raised or lowered.
- **Actions taken outside the note.**
  - Created and removed the scratch worktree `/tmp/hh-C3/wt` with `git worktree add --detach` and `git worktree remove --force`. Its README was modified for the prototypes only.
  - Made an independent code-only clone at `/tmp/hh-C3/sp/` and ran builds into `/tmp/hh-C3/target`.
  - Ran the agent-docs and repo-docs detectors (read-only). The repo-docs detector also wrote `/tmp/repo-docs-freshness.json`, and the agent-docs detector `/tmp/agent-docs-freshness.json`.
  - Made two web reads (GitHub Docs, Mermaid docs).
  - No commit, branch move, fetch or stash. No repository file other than this note was written.
