# CAP9.1 — Round-9 capstone gap analysis

Ticket: `422_CAP9.1__gap-analysis.md` · Branch: `claude/harnessharness-cap9` from `748a9e09` (main `3bdc5407` plus three coordinator record commits) · Analysis date: 2026-12-31 · Records: `COVERAGE_MATRIX.csv` (46 rows), `2026-12-31-cap9.1-reconciliation.json` (verdicts), `docs/build/reports/2026-12-31-cap9.1-gap-hunt.json` (machine packet) · Hunter: `docs/build/tools/cap6_gap_hunt.py --round 9`

## 0. Method and order

1. One fresh-context checker, no sub-agents. Evidence: landed code and records, tests, the site built from this head, contracts, readouts, GATE DECISIONS, `git log`, and CI results of named commits.
2. The verdicts were recorded at 2026-12-31T08:36:07Z, sha256 `e5ddf67155996dd486503be0595bdd1a85326a6c825911ce537d79d69cb9d4dc`, **before any Round-9 run ledger or PR body was opened**. The file has not changed since.
3. The run ledgers were read after that, only for the load-test counts and the per-ticket RI clause (§ 4). They changed no verdict.

DEFERRALS status cells, which I read before the verdicts, are the workers' own words. I used them to find evidence, not as evidence. PHASE LOG and BUILD_INDEX summaries were not used.

Vocabulary: BM-VERDICT-01. Every mapped id has layer D or E, so its required layer is `engineered`. For a DF row or doc gap, MET means that its exit was verified, and MISSING that its exit was not run.

## 1. Verdicts

| kind | MET | MET-DIFFERENTLY | WAIVED | PARTIAL | MISSING | total |
|---|---|---|---|---|---|---|
| REQ-L ids | 7 | 2 | 12 | 5 | 0 | 26 |
| DF rows | 14 | 0 | 0 | 1 | 3 | 18 |
| doc gaps | 2 | 0 | 0 | 0 | 0 | 2 |

The 18 DF rows are the base's 17 plus DF-R9.15-1, which amendments line 35 appended.

| not MET | verdict | why | live home |
|---|---|---|---|
| REQ-LB-223 | PARTIAL | HF's own Wilson interval, labelled HF's rule, is in no chart (a) table | DF-CAP9.1-1 (new) |
| REQ-LC-256, REQ-LC-019 (alias) | PARTIAL | the evidence card's dataset pin and two record heads went out of date when Round 9 landed | DF-CAP9.1-2 (new) → DOC9.1 |
| REQ-LA-009, DF-R8.10-1 | PARTIAL | the full baseline name is not on `/phase-4/` or in the docs | DF-R8.10-1, deferred by the operator |
| REQ-LA-206 / DF-R8.16-1 | PARTIAL / MISSING | the P4-C network share is not computed | DF-R8.16-1, deferred by the operator |
| DF-CAP8.2-2 | MISSING | GH-7 stays off | itself, deferred by the operator |
| DF-R9.15-1 | MISSING | the Wc archive is not held locally | itself, deferred by the operator |
| REQ-LC-205, REQ-LC-003 (alias) | MET-DIFFERENTLY | reference bytes moved by the operator's ruling | ADR-0508 |
| 12 ids | WAIVED | freeze (2) and posting legs (10) | ADR-0499, ADR-0504 |

## 2. The four reader-doc ids (AC-2), at the tip

| id | verdict | evidence |
|---|---|---|
| REQ-LC-019, REQ-LC-256 | PARTIAL | `docs/evidence.md` l.295-315 says the phase-2 to phase-4 records pin `8803d5ef`. The current phase-2 record, `phase-2-2026-12-30.json`, pins `e76a2a77`. The clause held at DOC8.1's `f9e2d4a2`; the landing at `3bdc5407` broke it. The State lines, both pinned links and the phase-4 second pass are right. |
| REQ-LC-229 | MET | 14 answers, longest 149 words, each with a committed source; the Claude Code and credential answers carry their disclosures |
| REQ-LC-231 | MET | both "last executed" lines name a date and a commit that exists; first paragraphs state audience and outcome |

## 3. Gaps, most serious first

| # | severity | gap | touches | home |
|---|---|---|---|---|
| 1 | medium | REQ-LB-223's Wilson column is missing, and the row that carried the id closed with no open row left. ADR-0511 did disclose it | public site | DF-CAP9.1-1 |
| 2 | medium | Five reader docs state superseded records or pins since the landing. It was known (contract 425, HUMAN-H37), but no DEFERRALS row carried it | public docs | DF-CAP9.1-2 |
| 3 | medium | `check-gce-backend.sh` l.771 fails at random on a broken pipe. It turned main red at `a2b1733f`. DF-R8.34-2 fixed the same form in one other file only | CI | DF-CAP9.1-3 |
| 4 | low | A site-battery fixture sits at the 12,288-byte page cap and failed once by one byte at `808164f9`; cause not established | CI | DF-CAP9.1-4 |
| 5 | low | 23 Rust test files never remove their temporary directories. This confirms the coordinator's lead for `r6_11.rs`; hh-hosting has it in 4 of 4 such files | tests | DF-CAP9.1-5 |
| 6 | low | ADR-0499's note was owed at #523 (2026-12-25T07:05:38Z) and written at 2026-12-31T08:22:15Z, six merges later. It is present, says so, and lists the right seven merges, so it gets no row | process | none owed |

No gap changes a signed record.

## 4. RI-01…RI-16 over the round (AC-3)

| RI | result | evidence |
|---|---|---|
| RI-01 | holds | `/external/` keeps `inconclusive{unresolved_cell}` as the result of record; `separated` appears only as a post hoc value under its label |
| RI-02 | holds | `check-claims-trace.sh`: 258 numerals, 25 surfaces, none untraced |
| RI-03 | holds | `git log 90a6e5f8..HEAD -- scripts/site/config/inputs.json` gives one commit, `acf51327` (R9.11), after GATE-G54's signature `816d72b3`; both landed records are byte-equal to the signed drafts, and the 22 landed paths are on readout item 4's list |
| RI-04 | holds | CI drift and site steps green at `3bdc5407` |
| RI-05 | holds | `git diff --name-status 90a6e5f8 HEAD` over readouts, publication records, reports and the signed write-up: nothing changed or removed except the publication README and CHECKLIST, which are living indexes GATE-G54 listed. The GAP-DX1 pre-registration, results and window records are untouched. The pre-registration amendment only grew; the re-bind confirmation changed only its Status line when signed. All 17 changed DEFERRALS rows keep their earlier status text |
| RI-06 | holds | quickstart pins landed with their mutations (`0b66895f`); tool pin re-pinned by dated note |
| RI-07 | holds | no Cargo manifest or lock change in the round |
| RI-08 | holds | per-ticket records; this ticket's commits checked with `git show --stat` |
| RI-09 | holds | `check-position.sh` and `check-reader-docs.sh` green in both modes here; living-docs, mode-map and relocations green |
| RI-10 | holds | gitleaks green on every merged head. One earlier R9.11 head (`7e45193c`) was red and was rewritten before merge (GATE DECISIONS 2026-12-31T03:18:19Z) |
| RI-11 | holds | no external act beyond merges and the Pages deploy; GH-7 not run |
| RI-12 | holds | every figure with an HF mark carries A2's label (check-site labels leg; `test_reader` [home]) |
| RI-13 | holds | no live-executed or outside-verified claim added |
| RI-14 | holds | guard PASS; no marker alias used as an id |
| RI-15 | holds | the seven public-surface merges (#523, #524, #525, #531, #532, #533, #534) each have the operator's words dated before the merge; the other Round-9 merges fall under the ruling of 2026-12-24T17:03:42Z |
| RI-16 | holds | open rows match `deferrals-open.sh`; gaps 1 to 5 were the misses, now rowed |

Per-ticket re-check: 12 of the 13 Round-9 ticket ledgers name all sixteen RI ids. R9.7's names eight.

**ADR-0499:** the note is present and answered by the hold rule, late (gap 6).

## 5. Seam hunt (AC-1, deliverable 5)

The amendments record holds 36 lines, hash-chained without a break from the frozen base, whose bytes still match GATE-G50. After retractions, 11 shared decisions are active.

| seam | result |
|---|---|
| Chart (a) spec shared by `/phase-2/`, home card 1 and `/external/` | one builder, `phasefigs.ext_row`; owner R9.3 |
| Site battery target check before new mutations | landed in the same ticket, first part (`b111c949`) |
| One Status / GATE DECISIONS reader | `gate_status.py`; `test_single_sources` [status] scans 273 files; this profile reads through it |
| `disclosures` member | ADR-0514; consumer moved to R9.15 by amendment |
| Reclassify entry point and correction schemas | `hh-w1 reclassify` in `verdict.rs`; one reader per schema (`dx.correction@1`) |
| Frozen DX1 fold | `gap_dx1_records.rs` unchanged since `9d583e25`, as the addendum states |
| `external` and `phase-2` drafts, GATE-G54 binding, frozen write-up block | R9.18 before GATE-G54 before R9.11; the write-up is byte-unchanged |
| Next gap-extract / gap-analysis version | not minted, as GATE-G52 item 1 ruled |
| `inputs.json` | R9.11 only |

No seam disagrees. Every row an active decision names has landed. Where a decision lists rows earlier than its owner, they are its inputs.

## 6. Frozen profiles

| output | result with this ticket's tool |
|---|---|
| round 6 matrix | byte-identical, at `084a41eb` and at HEAD |
| round 6 packet | byte-identical at `084a41eb`, on the seventh run: its token census reads its own earlier output |
| round 8 matrix | byte-identical at `83331473` with the profile's test file untracked, as it was when CAP8.1 ran |
| round 8 packet | differs only in `tool_sha256`, which pins the tool itself |

At HEAD the round-8 profile gives other bytes, because it reads living records; its NC-12 would also call R9.11's landing foreign. `--round 8` therefore now refuses to write in place, as `--round 6` does.

## 7. CI read (AC-4)

`gh pr list --state open` returned no pull request at 2026-12-31T08:28Z, so this ticket's own PR is the only open one; its read is in the run ledger. Main at `3bdc5407`: ci 52897860379 and pages 52897860321, both success. One main push in the round was red: `a2b1733f`, gap 3.

## 8. Limits

- No cargo test ran here; crate-test claims rest on CI at `3bdc5407`. The full site battery is likewise CI only.
- The induced-load counts for DF-R8.29-1 and DF-R8.30-1 exist only in R9.6's run ledger (712 of 712 and 42 of 42 with the fixes). I read the fixes and did not repeat the load runs.
- The live site was not read; CAP9.2 owns that.
- Gap 5's count is a source read, not a run.
