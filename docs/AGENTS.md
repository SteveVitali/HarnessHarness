# AGENTS.md — documentation

## Purpose

- Apply the root `AGENTS.md` plus this guide to `docs/`. The [documentation map](README.md) assigns each surface its edit mode.
- Help readers use the current project while preserving the contracts and evidence that explain its history.

## Key files

| File | Lines (approx) | Purpose |
|---|---|---|
| `docs/README.md` | ~225 | Navigation and authoritative documentation mode map |
| `docs/style.md` | ~165 | The reader-docs style guide; `scripts/check-reader-docs.sh` checks its mechanical rules |
| `scripts/glossary.json` | ~105 | The one glossary source; `docs/glossary.md`'s generated block and the site's glossary come from it |
| `docs/assets/README.md` | ~65 | Diagram and figure rules, the diagram inventory, and how `docs/assets/generated/` is produced |
| `docs/program/README.md` | ~160 | Index of the moved program records; `relocations.jsonl` beside it is the append-only relocation map |
| `scripts/bm-row.sh` | ~180 | Read a single register row or its status |
| `scripts/spec-section.sh` | 71 | Read one named spec section |
| `scripts/check-live-evidence.sh` | ~215 | Validate committed live-evidence records |

## Build & Test

- Run from the repository root:

```sh
bash scripts/check-living-docs.sh
bash scripts/check-position.sh
bash scripts/check-reader-docs.sh
bash scripts/check-mode-map.sh
bash scripts/check-examples.sh
bash scripts/check-trace.sh
bash scripts/check-contributing.sh
bash scripts/check-relocations.sh
bash scripts/check-site.sh --profile internal
bash scripts/check-site.sh --profile public
bash scripts/check-bm-tools.sh
bash scripts/check-live-evidence.sh
bash scripts/gen-revisit-triggers.sh --check
```

- The four doc-surface checkers pin the reader spine (`check-position.sh`: evidence-card states, unmet and honesty legs), the example cards (`check-examples.sh`: card contract, recomputed pins, displayed-block equivalence), the annotated trace and four families (`check-trace.sh`), and the contribution lanes (`check-contributing.sh`: routes, gated lanes, `no_ritual`). Each also takes `--head` to validate committed HEAD in a clean clone — run that mode after committing a docs change that touches its surface. `scripts/check-quickstart.sh` exercises README's marked quickstart block on committed HEAD; `scripts/run-examples.sh` executes the committed offline cards on scratch stores.
- `scripts/check-reader-docs.sh` (plus `--head`) checks the reader set — the claims register's `readme`, `reader` and `write_up` surfaces — against the [documentation style guide](style.md): the lexicon (including `docs_banned`), the jargon budget, results numerals only in generated `result:` blocks (`python3 scripts/site/build.py --result-blocks` rewrites them), cited commands, anchors, diagrams, the byte-identical status History, README quickstart blocks (ADR-0508) and §8.8 quote blocks. Follow the style guide when you write a reader page; its review checklist covers what the script cannot.
- `scripts/check-claims-trace.sh` (plus `--head`) traces every numeral on the claims register's surfaces to a `scripts/claims/register.json` row and a value recomputed from a publication-pinned record; prefer stating no new numeral. It writes a dated `hh-claims-trace/1` record into `docs/build/reports/launch/` unless `--out DIR` is given, so send exploratory runs to scratch. `python3 scripts/claims/register.py --check` and `python3 scripts/claims/tests/test_claims.py` check the register itself.
- `scripts/check-mode-map.sh` (plus `--head`) checks that the [documentation map](README.md) is complete: every mode is one of the six or a `living, then historical`-style transition, every linked path exists, every tracked human-facing Markdown file (test inputs aside) has a row or a directory row, and each reader page has its own row. Add a row when you add a page. `scripts/check-frozen-refs.sh` compares the `refresh-repo-docs` detector's broken references with the frozen-note classification (launch spec Appendix H and the R8.6 and R8.30 censuses); it needs `--detector REPORT` or `AGENT_SKILLS_ROOT`, and `scripts/ci/doc-refs.allow` dispositions a hit only in an append-only, historical or generated file or a test input.
- `scripts/check-relocations.sh` (plus `--head`) checks the program-record move: the `hh-docs-relocation/1` map `docs/program/relocations.jsonl`, the moved bytes, the generated `redirect` stubs at the old paths, the permalinks, that no living page links a stub, that scripts name old paths only on `scripts/ci/relocation-literals.allow` lines, and the mode map. Regenerate stubs with `python3 scripts/gen-redirect-stubs.py`; `--check` reports drift. Link a moved record at its `docs/program/` path, never its stub. The supplemental guard (1.3.0 and later) and the coverage checkers resolve historical register paths through the map, so registers keep their logical paths.
- `scripts/check-site.sh --profile internal|public` (plus `--head`) renders the results site and validates its claims, per-member provenance, availability states, publication-record gating, and dataset-link rules against the committed `hh-site-data/1` layer and `hh-site-publication/1` records. Run it when `docs/results/` or `scripts/site/` changes; regenerate `docs/results/site-data/` with `python3 scripts/site/build.py --emit`, never by hand. `scripts/check-publication.sh` validates publication records.

- For build-ticket records, run the external build-memory and backlog checks described in [MAINTAINING.md](../MAINTAINING.md#build-memory-tools). Repo-local row-tool checks are not substitutes.
- Check relative links and anchors in every changed living document. Execute documented offline examples before claiming they work; record prerequisites and actual results. Live examples follow ADR-0363's evidence workflow.

## Code conventions

| Mode | Correct ✓ | Wrong ✗ |
|---|---|---|
| Living | Edit the current guide; verify its commands against source | Repeat an old build report as current capability |
| Generated | Change the source and regenerate | Patch the rendered index or catalogue |
| Historical / append-only | Append a dated correction or new record | Rewrite the old decision or delete a discharged row |
| Frozen | Follow the explicit amendment protocol | Reword the original record during a docs refresh |
| Redirect | Append a map entry (under an ADR) and regenerate with `gen-redirect-stubs.py` | Edit a stub, or reuse its path for new content |

- The research reports, build ADRs, ticket contracts, and build evidence keep their assigned modes. A human-facing summary can explain a later correction without modifying the original report.
- Cite the exact dated evidence when describing a tested capability. Label a fixture, foreign replay, skipped run, and live-service run distinctly.
- Use repository-relative links. Keep local checkout paths, credentials, and service tokens out of living docs; secret presence is `provided: yes/no` in records.
- Regenerate the ADR index with `bash "$AGENT_SKILLS_ROOT/skills/build-memory/scripts/adr-index.sh" docs/adr`; use the external-tool checkout setup in [MAINTAINING.md](../MAINTAINING.md#build-memory-tools). Revisit triggers use `bash scripts/gen-revisit-triggers.sh`; third-party notices use `bash scripts/gen-third-party-notices.sh`.

## Critical gotchas

1. Start with `bash scripts/deferrals-open.sh`, then read named rows with `scripts/bm-row.sh`. Do not open the whole deferrals, backlog, coverage, or build ledger to orient yourself.
2. A build report describes its recorded commit and environment. Repository visibility, a release tag, or a newly edited README does not discharge HUMAN-H7/R4.18 or raise an evidence class.
3. A closed row may contain older OPEN text. Use the dated disposition and preserve its history.
4. `docs/build/logs/` is ignored. Force-add only the specific evidence record intentionally being committed.
5. For README examples, `scripts/check-quickstart.sh` extracts the marked block from committed HEAD in a fresh clone. Running it before committing an edited README checks the old version.
6. Closed card states, marked example blocks, `unmet` clauses and gated-lane phrases are pinned by the checkers above, and their self-tests under `scripts/ci/test-check-*.sh` mutate those exact phrases. Preserve the mutation points: never weaken an `unmet` clause, promote a closed card state, or drop a marked `<!-- -->` block to make an edit fit.
7. Generated blocks inside living pages are not edited by hand: the `glossary:begin/end` block of `glossary.md` (source `scripts/glossary.json`; `python3 scripts/site/build.py --glossary-md`), the README `findings:begin/end` block and the `result:<id>:begin/end` blocks (`build.py --result-blocks`, from the committed site data), and `assets/generated/` (`build.py --export-figures`). Change the source, regenerate, and run `python3 scripts/site/build.py --check`, which reports their drift. One block is frozen instead: `p2-fp` in the dated first-results write-up keeps its signed text (ADR-0519), so never regenerate or reword it.

## Terminology

| Term | Meaning |
|---|---|
| Living | Current guidance that may be revised in place |
| Historical | A record of what happened, corrected by a new dated entry |
| Evidence class | A scoped assertion backed by the required record; see `MAINTAINING.md` |

## Do

- Keep the navigation map and human/agent instructions consistent; verify facts against source and dated records.

## Don't

- Do not rewrite contracts or evidence for readability, infer a human approval, or turn an unexecuted check into a pass.
