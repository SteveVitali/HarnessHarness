<!--
  docs/program/README.md — the program-record index (living; REQ-LC-115,
  ADR-0460). Every entry of the relocation map (relocations.jsonl) appears
  below. The records themselves are frozen or historical: never edit them or
  their redirect stubs (scripts/gen-redirect-stubs.py writes the stubs).
-->
# Program records

HarnessHarness was specified through a series of programs. The founding
program left the three reports that produced the canonical specification.
The evidence-and-adoption, experiments and launch-readiness programs each
left a founding brief, a research ledger, a ratified specification and a
decomposition hand-off, and the build then ran from that hand-off. This
directory keeps those records, grouped by program.

The records moved here under
[ADR-0460](../adr/ADR-0460-relocate-the-frozen-program-corpus-behind-redirect-stubs.md):
the founding, evidence-and-adoption and experiments records on 2026-12-01,
the launch-readiness records on 2026-12-09. Their bytes did not change. Each
old path under `docs/` holds a generated redirect stub that points here and
forwards deep links.

[Founding](#founding) · [Evidence and adoption](#evidence-and-adoption) ·
[Experiments](#experiments) · [Launch readiness](#launch-readiness) ·
[Reading a moved record](#reading-a-moved-record) ·
[The relocation map](#the-relocation-map)

## Founding

- **Dates:** imported 2026-09-09; doc 2 revised 2026-09-10.
- **Gate:** none of its own. These are the founding inputs to the
  [canonical specification](../../spec/CANONICAL_SPEC.md), frozen as imported.
- **Summary:** a survey of the harness-engineering frontier ("doc 1"), a
  genealogy and anatomy study that is the source of the seven-plane model
  ("doc 2"), and the meta-plan that produced the specification ("doc 3").
- **Notes and planning:** the MetaHarness program ledger, research ADRs,
  registers and dossiers in the root [`research/`](../../research/) tree;
  the [specification](../../spec/) and its readiness report.

| Record | Mode | sha256 | Link-faithful view |
|---|---|---|---|
| [1_harness_engineering_frontier_report.md](founding/1_harness_engineering_frontier_report.md) | frozen | `353bc2daf119…` | [at 844f199d](https://github.com/SteveVitali/HarnessHarness/blob/844f199da1eaba0e3d93f18c63a8b5225499a81d/docs/1_harness_engineering_frontier_report.md) |
| [2_Harness_Engineering_Genealogy_Anatomy_2026_Frontier_v2.md](founding/2_Harness_Engineering_Genealogy_Anatomy_2026_Frontier_v2.md) | frozen | `cec0bafee88c…` | [at 844f199d](https://github.com/SteveVitali/HarnessHarness/blob/844f199da1eaba0e3d93f18c63a8b5225499a81d/docs/2_Harness_Engineering_Genealogy_Anatomy_2026_Frontier_v2.md) |
| [3_MetaHarness_Meta_Plan_and_Research_Ledger.md](founding/3_MetaHarness_Meta_Plan_and_Research_Ledger.md) | frozen | `aad3583fb718…` | [at 844f199d](https://github.com/SteveVitali/HarnessHarness/blob/844f199da1eaba0e3d93f18c63a8b5225499a81d/docs/3_MetaHarness_Meta_Plan_and_Research_Ledger.md) |

## Evidence and adoption

- **Dates:** ratified 2026-10-30 (operator decision Q-7); decomposed into
  build Round 5 the same day.
- **Gate:** Q-7 ratification, then GATE-G8 (passed 2026-10-30) for the
  Round-5 plan.
- **Summary:** which audiences and jobs HarnessHarness serves first, the
  evidence each claim needs, the demonstration and study portfolio, and the
  supplemental requirements that Round 5 built. The supplement adds to the
  canonical contract and does not replace it.
- **Notes:** [`docs/research/`](../research/) and [`docs/design/`](../design/)
  notes 01–23, under the [note conventions](../research/CONVENTIONS.md).
- **Planning:** the [Round-5 partition](../build/planning/2026-10-30_evidence-decomposition.md)
  and the [ownership trace](../build/planning/2026-10-30_evidence-coverage.md).

| Record | Mode | sha256 | Link-faithful view |
|---|---|---|---|
| [brief.md](evidence-adoption/brief.md) | frozen | `fbc2daa2ce30…` | [at 844f199d](https://github.com/SteveVitali/HarnessHarness/blob/844f199da1eaba0e3d93f18c63a8b5225499a81d/docs/brief.md) |
| [research-ledger.md](evidence-adoption/research-ledger.md) | frozen | `796421dc1385…` | [at 844f199d](https://github.com/SteveVitali/HarnessHarness/blob/844f199da1eaba0e3d93f18c63a8b5225499a81d/docs/research-ledger.md) |
| [OUTLINE_TRACE.md](evidence-adoption/OUTLINE_TRACE.md) | frozen | `55c451b6b3e9…` | [at 844f199d](https://github.com/SteveVitali/HarnessHarness/blob/844f199da1eaba0e3d93f18c63a8b5225499a81d/docs/OUTLINE_TRACE.md) |
| [evidence-and-adoption-spec.md](evidence-adoption/evidence-and-adoption-spec.md) | frozen | `8f540171dd38…` | [at 844f199d](https://github.com/SteveVitali/HarnessHarness/blob/844f199da1eaba0e3d93f18c63a8b5225499a81d/docs/evidence-and-adoption-spec.md) |
| [decomposition-prompt.md](evidence-adoption/decomposition-prompt.md) | frozen | `bbfb72b22c1d…` | [at 844f199d](https://github.com/SteveVitali/HarnessHarness/blob/844f199da1eaba0e3d93f18c63a8b5225499a81d/docs/decomposition-prompt.md) |
| [spec-ratification-review.md](evidence-adoption/spec-ratification-review.md) | historical | `37604b3913b5…` | [at 844f199d](https://github.com/SteveVitali/HarnessHarness/blob/844f199da1eaba0e3d93f18c63a8b5225499a81d/docs/spec-ratification-review.md) |
| [protocol-resource-review.md](evidence-adoption/protocol-resource-review.md) | historical | `e57f805a002e…` | [at 844f199d](https://github.com/SteveVitali/HarnessHarness/blob/844f199da1eaba0e3d93f18c63a8b5225499a81d/docs/protocol-resource-review.md) |

The two reviews were checkpoint summaries. They describe the program at its
Q-3–Q-7 checkpoints and are now historical records.

## Experiments

- **Dates:** ratified 2026-11-07 (operator decision Q-X20); built in Rounds
  6 and 7. The spec carries dated amendment notes from 2026-11-15
  (register rows A1–A7).
- **Gate:** Q-X20 ratification, then GATE-G20 for the Round-6 plan.
- **Summary:** harness evaluations, HIR parity, configuration sweeps and the
  results site, run as a first pass of at most $100.
- **Notes:** [`docs/research/`](../research/) and [`docs/design/`](../design/)
  notes 24–42.
- **Planning:** the [Round-6 partition](../build/planning/2026-11-07_round6-decomposition.md),
  the [REQ-X ownership register](../build/planning/2026-11-07_round6-coverage.md),
  and for Round 7 the [decision memo](../build/planning/2026-11-19_round7-decision-memo.md)
  and [decomposition](../build/planning/2026-11-20_round7-decomposition.md).

| Record | Mode | sha256 | Link-faithful view |
|---|---|---|---|
| [experiments-brief.md](experiments/experiments-brief.md) | frozen | `3882b2112f08…` | [at 844f199d](https://github.com/SteveVitali/HarnessHarness/blob/844f199da1eaba0e3d93f18c63a8b5225499a81d/docs/experiments-brief.md) |
| [experiments-spec.md](experiments/experiments-spec.md) | frozen | `1879824c5fe5…` | [at 844f199d](https://github.com/SteveVitali/HarnessHarness/blob/844f199da1eaba0e3d93f18c63a8b5225499a81d/docs/experiments-spec.md) |
| [experiments-research-ledger.md](experiments/experiments-research-ledger.md) | frozen | `a79ed088fe11…` | [at 844f199d](https://github.com/SteveVitali/HarnessHarness/blob/844f199da1eaba0e3d93f18c63a8b5225499a81d/docs/experiments-research-ledger.md) |
| [experiments-OUTLINE_TRACE.md](experiments/experiments-OUTLINE_TRACE.md) | frozen | `210adebfda87…` | [at 844f199d](https://github.com/SteveVitali/HarnessHarness/blob/844f199da1eaba0e3d93f18c63a8b5225499a81d/docs/experiments-OUTLINE_TRACE.md) |
| [experiments-decomposition-prompt.md](experiments/experiments-decomposition-prompt.md) | frozen | `fd7fe273d559…` | [at 844f199d](https://github.com/SteveVitali/HarnessHarness/blob/844f199da1eaba0e3d93f18c63a8b5225499a81d/docs/experiments-decomposition-prompt.md) |

The offline example families page that used to be `docs/experiments.md` is
now [examples.md](../examples.md). It is a living guide, not a program record.

## Launch readiness

- **Dates:** ratified 2026-11-30 (operator decision Q-L74, canonical v1.0);
  decomposed into build Round 8 the same day; moved here 2026-12-09 (R8.30).
- **Gate:** Q-L74 ratification, then GATE-G40 for the Round-8 plan.
- **Summary:** what the public launch needs: results truth and the gap
  diagnostic, the results site, the documentation and its layout, the
  product surface and release, the security and legal checks, and the
  launch kit.
- **Notes:** [`docs/research/`](../research/) and [`docs/design/`](../design/)
  notes 43–58.
- **Planning:** the [Round-8 partition](../build/planning/2026-11-30_round8-decomposition.md)
  and the [REQ-L ownership register](../build/planning/2026-11-30_round8-coverage.md).
- **Not the launch kit:** these are the program's frozen records. The
  operator's launch kit (fact sheet, post drafts, checklists and the posts as
  posted) is a separate, living directory, [`docs/launch/`](../launch/README.md).

| Record | Mode | sha256 | Link-faithful view |
|---|---|---|---|
| [launch-brief.md](launch/launch-brief.md) | frozen | `4e9cca9baf07…` | [at d015888a](https://github.com/SteveVitali/HarnessHarness/blob/d015888a153095d9bdc7313cc5578571b1062588/docs/launch-brief.md) |
| [launch-research-ledger.md](launch/launch-research-ledger.md) | frozen | `cd5910fac3e6…` | [at d015888a](https://github.com/SteveVitali/HarnessHarness/blob/d015888a153095d9bdc7313cc5578571b1062588/docs/launch-research-ledger.md) |
| [launch-OUTLINE_TRACE.md](launch/launch-OUTLINE_TRACE.md) | frozen | `89be9f8d9094…` | [at d015888a](https://github.com/SteveVitali/HarnessHarness/blob/d015888a153095d9bdc7313cc5578571b1062588/docs/launch-OUTLINE_TRACE.md) |
| [launch-spec.md](launch/launch-spec.md) | frozen | `326d89f3c24b…` | [at d015888a](https://github.com/SteveVitali/HarnessHarness/blob/d015888a153095d9bdc7313cc5578571b1062588/docs/launch-spec.md) |
| [launch-decomposition-prompt.md](launch/launch-decomposition-prompt.md) | frozen | `98376fe79180…` | [at d015888a](https://github.com/SteveVitali/HarnessHarness/blob/d015888a153095d9bdc7313cc5578571b1062588/docs/launch-decomposition-prompt.md) |

These records were first committed after `844f199d`, so their link-faithful
view is the last commit before their move, `d015888a`.

## Reading a moved record

- **Links inside a record** are written relative to its old location, so many
  of them do not resolve here. Use the link-faithful view in the tables above:
  it shows the same bytes at the commit before the move (`844f199d`, or
  `d015888a` for the launch-readiness records), where every link works. In a
  clone, `git show <commit>:<old path>` prints the same bytes.
- **Deep links to an old path** land on its redirect stub. The stub repeats
  every `<a id>` anchor and heading of the record, and each one links to the
  same anchor here.
- **Tools** read the old paths as logical names. The supplemental guard and
  the coverage checkers resolve them through the relocation map, so registers
  and dispatch envelopes keep their original paths and digests.
- **Changes:** never edit a moved record or a stub. A record is amended only
  through its program's own protocol: dated notes and a line under the
  manifest's `## Spec amendments applied`. A stub changes only by re-running
  `python3 scripts/gen-redirect-stubs.py`, and a stub path is never reused.

## The relocation map

[`relocations.jsonl`](relocations.jsonl) (`hh-docs-relocation/1`) is the
append-only record of every move: one JSON line per file with its old and new
path, sha256, byte count, mode, move date, ADR and permalink commit.
`bash scripts/check-relocations.sh` checks the map, the moved bytes, the stubs,
the permalinks, living links, code literals and the mode map, in working-tree
and `--head` modes.

The map holds the twenty records above and one living rename:

| Old path | New path | Mode |
|---|---|---|
| `docs/experiments.md` | [`docs/examples.md`](../examples.md) | living |
