<!--
  Documentation map with edit modes (BM-DOCS-02). refresh-repo-docs reads
  the mode column: generated entries require their generator;
  frozen/historical/append-only entries are report-only during a refresh, and
  so are redirect entries (generated stubs at moved paths; ADR-0460).
-->
# Documentation

Start with the guides below for the current project: what HarnessHarness
is, how to try it, how its experiments work and what they found. The
specification, decisions, research, and build records provide the detailed
contracts and history behind it.

## Reader paths

```mermaid
flowchart LR
    %% budget: 12
    accTitle: Documentation map
    accDescr: Three reader paths through the documentation. A newcomer goes from the README to getting started and then the first-experiment tutorial. Someone learning the design goes from concepts to architecture and then the reference. An evaluator goes from status and the results index to how experiments work and the evidence cards. Every path can look up a term in the glossary, and the README also leads to the FAQ.
    README[README] --> GS[Getting started]
    GS --> TUT[First-experiment tutorial]
    README --> CON[Concepts]
    CON --> ARCH[Architecture]
    ARCH --> REF[Reference]
    README --> STATUS[Status]
    STATUS --> RES[Results index]
    RES --> HEW[How experiments work]
    STATUS --> EVID[Evidence cards]
    TUT --> HEW
    CON --> GLOSS[Glossary]
    README --> FAQ[FAQ]
```

Text description: there are three paths. To try the project, read the
[README](../README.md), then [getting started](getting-started.md), then
the [first-experiment tutorial](tutorial-first-experiment.md). To learn
the design, read [concepts](concepts.md), then
[architecture](architecture.md), then the [reference](reference.md). To
judge the results, read [status](status.md), the
[results index](results/README.md), [how experiments work](how-experiments-work.md)
and the [evidence cards](evidence.md). The tutorial also leads to how
experiments work, any term can be looked up in the
[glossary](glossary.md), and the [FAQ](faq.md) answers the questions people
ask most often.

## New here

| Task | Document |
|---|---|
| Learn the ideas | [Concepts](concepts.md) — harnesses, definitions, runs, the ledger, replay and the Lab |
| Look up a term | [Glossary](glossary.md) — terms, labels and identifiers, including the typed absences such as `withheld{…}` |
| Try the runtime | [Getting started](getting-started.md) — build, run an offline example, inspect the result, connect a local model |
| Run a first experiment offline | [Tutorial: your first experiment](tutorial-first-experiment.md) — a two-arm comparison on a fixture, with no model or API key |
| Find a quick answer | [FAQ](faq.md) — the leaderboard question, the HF comparison, cost, Windows, Claude Code and more |
| Understand the design | [Architecture](architecture.md) — kernel, Laboratory, components, and contracts |

## Use HarnessHarness

| Task | Document |
|---|---|
| Find a command or integration surface | [Reference](reference.md) — CLI, configuration, APIs, and source entry points |
| Inspect a recorded run | [Inspect a run](inspect-a-run.md) — the annotated trace: six excerpts with event/cause coordinates, prerequisites and recovery |
| Run the example families | [Offline examples](examples.md) — the four example cards: jobs, pins, costs, commands, semantic checks and failure routes |

## Results and evidence

| Task | Document |
|---|---|
| See every published result with its caveats | [Results site](https://stevevitali.github.io/HarnessHarness/) — the phase pages, the external reference and the recorded spend, generated from committed records |
| Learn how a result is produced | [How experiments work](how-experiments-work.md) — the method stage by stage, with one committed example record per stage |
| Read a phase record | [Results](results/README.md) — dated phase records, starting with the phase-1 execution-surface replay record |
| Read the first results in one place | [First-results write-up](results/2026-12-16-first-results.md) — method, findings, the Hugging Face board, spend and limitations; dated at the launch signature |
| Check a number we published | [Reproducing the results](reproduce-results.md) — verify a packet, rebuild the site and compare it with the deployed copy, recompute a rate and fetch the archived dataset, with no model calls |
| Check evidence and the portfolio | [Evidence and readiness](evidence.md) — per-surface cards, gate states, the selected job, and the capability catalogue |
| Assess readiness | [Status and limitations](status.md) — the dated current state, available distribution, evidence, and known limits |

## Contribute and maintain

| Task | Document |
|---|---|
| Contribute | [Contributing](../CONTRIBUTING.md) — development workflow and verification |
| Work with a coding agent | [Agent instructions](../AGENTS.md) — repository rules and scoped guidance |
| Maintain or release the project | [Maintaining](../MAINTAINING.md) and [governance](../GOVERNANCE.md) |
| Read the behavioral contract | [Canonical specification](../spec/CANONICAL_SPEC.md) and its [source sections](../spec/sections/) |
| Understand a design decision | [ADR index](adr/README.md). An older ADR, up to ADR-0503, whose status there still begins with `Proposed` is in force; it was not individually accepted ([GATE-G55](build/readouts/GATE-G55.md)) |
| Trace the build | [Build records](build/README.md), [ticket manifest](tickets/00_MANIFEST.md), and [build index](build/BUILD_INDEX.md) |

Start each work session with `bash scripts/deferrals-open.sh` from the repository
root to list outstanding work. For a build ticket, then read the relevant rows,
the current state at the head of [the build ledger](build/LEDGER.md), and the
ticket contract. Follow the row-wise navigation rules in
[AGENTS.md](../AGENTS.md); the historical registers are large.

## Project history and program records

| Program | Records |
|---|---|
| Founding | [Founding program records](program/README.md#founding) — the frontier survey, genealogy and anatomy study, and meta-plan (the three founding documents); the MetaHarness program ledger is the root [research/](../research/) tree |
| Evidence and adoption | [Evidence and adoption records](program/README.md#evidence-and-adoption) — founding brief, research/design ledger, outline trace, ratified supplement, decomposition handoff, ratification guide and protocol/resource review; [Round-5 partition](build/planning/2026-10-30_evidence-decomposition.md) and [ownership trace](build/planning/2026-10-30_evidence-coverage.md) |
| Experiments (harness evaluations, HIR parity, sweeps, results site) | [Experiments records](program/README.md#experiments) — founding brief, research/design ledger, outline trace, ratified experiments supplement and decomposition hand-off; [Round-6 partition](build/planning/2026-11-07_round6-decomposition.md) and [REQ-X ownership register](build/planning/2026-11-07_round6-coverage.md) |
| Round-7 phase-4 second pass | [Decision memo](build/planning/2026-11-19_round7-decision-memo.md), [decomposition](build/planning/2026-11-20_round7-decomposition.md), [acceptance readout](build/readouts/GATE-G37.md), [O-3 scope-out record](build/reports/round7/O3-scope-out.md), [gap analysis](build/reports/2026-11-26-round7-gap-analysis.md), [P4-C confirmation packet](build/reports/2026-11-26-fp-p4c-confirmation.json) (`inconclusive{unresolved_cell}`; published on the site under GATE-G38, then completed under GATE-G39 by the [completion packet](build/reports/2026-11-28-fp-p4c-confirmation-completion.json), which amends its fold; the packet itself is unchanged — see [results](results/README.md#phase-4-completion--published-under-gate-g39)) |
| Launch readiness | [Launch-readiness records](program/README.md#launch-readiness) — founding brief, research/design ledger, outline trace, ratified launch spec and decomposition hand-off, under `docs/program/launch/`; [Round-8 partition](build/planning/2026-11-30_round8-decomposition.md) and [REQ-L ownership register](build/planning/2026-11-30_round8-coverage.md); [Round-9 partition](build/planning/2026-12-24_round9-decomposition.md) and [coverage register](build/planning/2026-12-24_round9-coverage.md). Not the operator's launch kit, which is [docs/launch/](launch/README.md) |
| Behavioral contract | The frozen [specification](../spec/) the programs build on |
| Research and design notes | [research/](research/) and [design/](design/), under the [note conventions](research/CONVENTIONS.md) |

Every moved record is listed in the [program index](program/README.md); its
old path keeps a redirect stub.

## For maintainers

### How documentation changes

Each entry has a **mode**. Living guides can be edited for accuracy and
clarity. Generated files must be regenerated from their source. Historical
records retain the facts and language of their date; corrections are new
entries under the applicable record protocol.

Reader-facing pages follow the [documentation style guide](style.md): voice,
numbers, evidence citations, links, diagrams and the honesty rules.
`bash scripts/check-reader-docs.sh` (and `--head` after a commit) checks its
mechanical rules over the reader set.

| Mode | Meaning | How it changes |
|---|---|---|
| generated | Derived by a script | Regenerate; never hand-edit |
| frozen | A preserved document | Immutable; any permitted amendment follows its named protocol |
| append-only | Entries accumulate | Add entries; never remove or rewrite landed ones |
| historical | A record of what happened | Correct with a new dated entry, not an in-place edit |
| living | Current guidance | Edit in place |
| redirect | A generated stub at a moved path | Regenerate from the relocation map; never hand-edit; never reuse the path |

An entry whose mode reads `living, then historical` changes mode at a
named event: it is living until then and historical after it. The six
modes above and such a transition between two of them are the only mode
values. `bash scripts/check-mode-map.sh` (and `--head`) checks that every
human-facing Markdown file has a row of its own or a directory row here.

### This directory

| Entry | Mode | Purpose / how to change it |
|---|---|---|
| [getting-started.md](getting-started.md) | living | The first-run tutorial and installation guide |
| [architecture.md](architecture.md) | living | An explanation of the system and its main contracts, with the component map |
| [concepts.md](concepts.md) | living | The explanation of the model: harnesses, definitions, runs, the ledger, replay and the Lab |
| [tutorial-first-experiment.md](tutorial-first-experiment.md) | living | The first-experiment tutorial over the EX-02 card; its marked command block is checked against the card by `scripts/check-examples.sh` |
| [how-experiments-work.md](how-experiments-work.md) | living | The experiment method, stage by stage, with one committed example record per stage |
| [faq.md](faq.md) | living | Short answers to common questions, each linking its committed source; any number in it comes only from a generated block |
| [glossary.md](glossary.md) | living | Terms, labels and identifiers; the prose head is living, the `glossary:begin/end` block is **generated** from `scripts/glossary.json` by `python3 scripts/site/build.py --glossary-md` |
| [reference.md](reference.md) | living | Commands, configuration, and integration entry points |
| [status.md](status.md) | living | A dated current-state table, availability, evidence, and limitations; its `## History` keeps the twelve dated updates of commit `844f199d` byte-identical, a closed set that `scripts/check-reader-docs.sh` pins |
| [style.md](style.md) | living | The documentation style guide for reader docs; checked by `scripts/check-reader-docs.sh` |
| [assets/README.md](assets/README.md) | living | Diagram and figure assets: the SVG rules, the diagram inventory, sources and how generated figures are produced |
| [assets/](assets/) `*-light.svg` / `*-dark.svg` | living | Hand-drawn figure pairs; each SVG is its own source |
| [assets/generated/](assets/generated/) | generated | Data figures exported by `python3 scripts/site/build.py --export-figures`; drift-checked by `build.py --check`; never hand-edit |
| [evidence.md](evidence.md) | living | Per-surface evidence cards, readiness states, the selected job, and the capability portfolio |
| [inspect-a-run.md](inspect-a-run.md) | living | The annotated run trace: six excerpts, event/cause coordinates, prerequisites/recovery, the bounded cap-edit recipe |
| [examples.md](examples.md) | living | The four offline example families — jobs, versions/pins, costs, commands, checks, failure routes |
| [results/README.md](results/README.md) | living | Index of dated phase records |
| [Reproducing the results](reproduce-results.md) | living | How to check the published results from a clean full clone; each command is executed, with its output, in the run record of the ticket that changes it |
| [First-results write-up](results/2026-12-16-first-results.md) | living, then historical | The dated results write-up: living until the launch signature, when `scripts/launch/date-writeup.sh` sets its file name and dateline; historical after it, with dated addenda only |
| [launch/README.md](launch/README.md) | living | The launch kit's index: what each file is, its mode and how the kit is checked (`scripts/launch/check-kit.sh`, the claims trace). The launch program's frozen records are elsewhere, under [program/launch/](program/launch/) |
| [launch/hn-brief.md](launch/hn-brief.md) · [launch/x-thread.md](launch/x-thread.md) · [launch/courtesy-note.md](launch/courtesy-note.md) · [launch/answer-notes.md](launch/answer-notes.md) · [launch/triage.md](launch/triage.md) | living, then historical | The operator's launch kit (facts, constraints and checklists, no posts): living until the launch signature; historical after it, with dated addenda only |
| [launch/github-description.txt](launch/github-description.txt) | living | The repository's one-line description; a claims-trace surface |
| [launch/as-posted/](launch/as-posted/) | append-only | The launch posts as the operator posted them, with URL and UTC time; one file per post, never edited |
| [results/phase1-execution-surface-replay.md](results/phase1-execution-surface-replay.md) | historical | The phase-1 execution-surface replay record — internal record; dated addenda only |
| [results/site-data/](results/site-data/) | generated | `hh-site-data/1` — the results site's generated data layer; regenerate with `python3 scripts/site/build.py --emit`, drift-check with `--check`; never hand-edit |
| [results/publication/README.md](results/publication/README.md) | living | `hh-site-publication/1` record schema and semantics; validate with `scripts/check-publication.sh` |
| [results/publication/CHECKLIST.md](results/publication/CHECKLIST.md) | living | Operator publication-gate checklist (GATE-G22, GATE-G31, GATE-G38, GATE-G43, GATE-G47 and GATE-G54; HUMAN-H12/H17) |
| [results/publication/](results/publication/) | append-only | Committed `hh-site-publication/1` records — supersede only by a new record's `supersedes` field |
| [results/dataset/](results/dataset/) | historical | The Hugging Face dataset cards as uploaded, one dated file per card; a later card is a new dated file. The claims trace checks them |
| [program/README.md](program/README.md) | living | The program-record index: each program's dates, gate, summary, records, permalinks and notes |
| [program/founding/](program/founding/) · [program/evidence-adoption/](program/evidence-adoption/) · [program/experiments/](program/experiments/) | frozen | The founding, evidence-and-adoption and experiments program records, moved byte-for-byte under ADR-0460; amended only by each program's dated-note and manifest protocol |
| [program/evidence-adoption/spec-ratification-review.md](program/evidence-adoption/spec-ratification-review.md) · [program/evidence-adoption/protocol-resource-review.md](program/evidence-adoption/protocol-resource-review.md) | historical | The two checkpoint summaries of the evidence and adoption program (Q-3–Q-7) |
| [program/relocations.jsonl](program/relocations.jsonl) | append-only | The `hh-docs-relocation/1` relocation map; checked by `scripts/check-relocations.sh` |
| The old path of every entry in the relocation map | redirect | Stubs generated by `python3 scripts/gen-redirect-stubs.py` from [the map](program/relocations.jsonl); never hand-edit; a stub path is never reused for new content |
| [program/launch/launch-spec.md](program/launch/launch-spec.md) | frozen | The ratified launch-readiness supplement (canonical v1.0, Q-L74), moved byte-for-byte under ADR-0460 (R8.30); amended only through its Appendix F register and the manifest protocol |
| [program/launch/launch-brief.md](program/launch/launch-brief.md) · [program/launch/launch-research-ledger.md](program/launch/launch-research-ledger.md) · [program/launch/launch-OUTLINE_TRACE.md](program/launch/launch-OUTLINE_TRACE.md) · [program/launch/launch-decomposition-prompt.md](program/launch/launch-decomposition-prompt.md) | frozen | The launch-readiness program's founding brief, research/design ledger, outline trace and decomposition hand-off, moved byte-for-byte under ADR-0460 (R8.30); later changes are dated addenda. These records are not the launch kit (`docs/launch/`) |
| [research/CONVENTIONS.md](research/CONVENTIONS.md) | living | Research and design note conventions |
| [research/](research/) | frozen | Accepted research notes of the evidence-and-adoption, experiments and launch programs; a draft note is reviewed before acceptance under the note conventions. Distinct from the frozen root `research/` tree |
| [design/](design/) | frozen | Accepted design notes: evidence/adoption portfolio, execution and protocol design, experiments and launch design; same conventions |
| [README.md](README.md) | living | This navigation and edit-mode map |
| [AGENTS.md](AGENTS.md) | living | Agent instructions for editing guides and preserving historical records |
| [adr/](adr/) | append-only | Build decision records. `adr/README.md` is **generated** with `build-memory adr-index`; `adr/REVISIT_TRIGGERS.md` is **generated** with `scripts/gen-revisit-triggers.sh`. |
| [tickets/](tickets/) | historical | Ticket contracts and the manifest chain. `DEFERRALS.md` is **append-only**. |
| [build/](build/) | historical | Build ledger and index, per-ticket runs and PR records, gate readouts, planning, reports, backlog and coverage registers, and the dated capability account. `logs/` is gitignored; CI-boundary records are added explicitly with `git add -f`. |

The historical build tree includes `LEDGER.md`, `BUILD_INDEX.md`, `runs/`,
`pr/`, `readouts/`, `planning/`, `reports/`, `BACKLOG.md` / `BACKLOG.csv`,
`COVERAGE_MATRIX.csv`, `OPERATIONAL_READINESS.md`, `INTEGRATION_PLAN.md`, and
the `CAPSTONE_*.md` reports. Read their dates and later amendments when
interpreting a claim. [Status](status.md) connects relevant evidence to the
current user-facing account.

### Elsewhere in the repository

| Entry | Mode | Purpose / how to change it |
|---|---|---|
| [../README.md](../README.md) | living | Project introduction and executable quickstarts |
| [../CHANGELOG.md](../CHANGELOG.md) | living | Human-facing release summaries |
| [../CONTRIBUTING.md](../CONTRIBUTING.md) | living | Contribution policy and development workflow |
| [../SECURITY.md](../SECURITY.md) | living | Vulnerability-reporting policy |
| [../CODE_OF_CONDUCT.md](../CODE_OF_CONDUCT.md) | living | Community standards and reporting route |
| [../MAINTAINING.md](../MAINTAINING.md) | living | Release process, evidence classes, write integrity, and review cadence |
| [../GOVERNANCE.md](../GOVERNANCE.md) | living | Decision authority and amendment process |
| [../.github/pull_request_template.md](../.github/pull_request_template.md) | living | The pull-request description template |
| [../LICENSE-MIT](../LICENSE-MIT) · [../LICENSE-APACHE](../LICENSE-APACHE) | frozen | Dual license texts |
| [../THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md) | generated | Dependency notices; regenerate with `scripts/gen-third-party-notices.sh` |
| [../AGENTS.md](../AGENTS.md) · [../crates/AGENTS.md](../crates/AGENTS.md) · [../clients/AGENTS.md](../clients/AGENTS.md) · [../foreign/AGENTS.md](../foreign/AGENTS.md) · [../CLAUDE.md](../CLAUDE.md) | living | Root and scoped agent instructions; `CLAUDE.md` is the `@AGENTS.md` bridge. Refresh with `agent-docs`, separately from human guides. |
| [../foreign/](../foreign/) | living | Python and TypeScript replay candidates and their usage guides |
| [../foreign/e2-python/answers.json](../foreign/e2-python/answers.json) · [../foreign/e3-typescript/answers.json](../foreign/e3-typescript/answers.json) | generated | The committed foreign answer corpora (evidence), written by each candidate's replay script; a ticket regenerates them over a changed corpus (R5.10 did), never by hand |
| [../clients/ts/hh-embed.ts](../clients/ts/hh-embed.ts) | generated | TypeScript `hh-embed/1` client; regenerate through the schema pipeline |
| [../clients/](../clients/) | living | Client fixtures and the smoke test around the generated client |
| [../scripts/examples/README.md](../scripts/examples/README.md) | living | The offline example cards and how `scripts/run-examples.sh` executes them |
| [../scripts/site/README.md](../scripts/site/README.md) | living | The results-site builder, data layer and checks |
| [../scripts/egress-conformance/README.md](../scripts/egress-conformance/README.md) | living | The real-client egress conformance harness |
| [../crates/hh-xcheck/CHECKER.md](../crates/hh-xcheck/CHECKER.md) | living | The `hh-xcheck-bundle/1` cross-implementation checker contract; its copy under `fixtures/cross-impl/` is a test input |
| [../spec/](../spec/) | frozen | `CANONICAL_SPEC.md`, source sections, and the readiness report; amend the contract through the manifest protocol and an ADR |
| [../research/](../research/) | frozen | The MetaHarness program ledger, research ADRs, registers, dossiers, and briefs |
| [../spikes/README.md](../spikes/README.md) | living | Index of the experimental measurement trees, which are outside the workspace |
| [../spikes/s0.3b-online-spike/](../spikes/s0.3b-online-spike/) | historical | The S0.3b online spike (throwaway measurement tree) and its record |

Preserving the build record is deliberate: it allows readers to audit how
the system evolved. Update the living explanation when it becomes stale;
record historical corrections through the rules in
[GOVERNANCE.md](../GOVERNANCE.md).
