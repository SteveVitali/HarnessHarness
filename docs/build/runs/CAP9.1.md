# CAP9.1 — Round-9 gap analysis (manifest 422)

- **Spec:** `docs/tickets/422_CAP9.1__gap-analysis.md` with its dated notes of 2026-12-28 and 2026-12-30
- **Base:** `claude/harnessharness-cap9` @ `748a9e09` · **Branch:** the same, in `/Users/stevenvitali/MetaHarness-harnessharness-r8`
- **Config:** one unit through implement-spec; offline, USD 0; no sub-agents; no ADR (no deviation from the contract)

Harness: claude-code/claude-opus-5-6/subagent
Skills: ca89962 (agent-skills checkout: validator, guard root); implement-spec from `/Users/stevenvitali/.claude-episteme-2/skills/implement-spec/` (version unknown)
Started: 2026-12-31T08:22:39Z (first dated command)

## Deferrals read

`scripts/deferrals-open.sh` at start: DF-R8.10-1, DF-R8.16-1, DF-CAP8.2-2, DF-R9.15-1, all deferred beyond Round 9 by the operator. None is closable here.

## Requirements

Verdict only: REQ-LC-019, REQ-LC-229, REQ-LC-231, REQ-LC-256. Every other mapped id is verdicted here and owned elsewhere.

## Plan

Load the register and amendments; gather evidence from landed state; write and hash the verdicts; only then open the run ledgers; row the gaps; add the round-9 hunter profile with tests; replay the frozen profiles; write the records.

## Test matrix

| AC | test |
|---|---|
| AC-1 | `test_cap6_gap_hunt.py` Round9 and Round6Frozen classes; the hunter's own NC-11, NC-8, AC-1 checks; replays of rounds 6 and 8 |
| AC-2 | `check-position.sh`, `check-reader-docs.sh`, their batteries, and a read of the four docs |
| AC-3 | hunter NC-12, NC-15, NC-17 and the RI table |

## Evidence log

- **Order of work:** verdict file written 2026-12-31T08:36:07Z, sha256 `e5ddf67155996dd486503be0595bdd1a85326a6c825911ce537d79d69cb9d4dc`. Run ledgers opened after that, in the same command. The first 12 lines of `docs/build/pr/R9.11.md` were read once, later still and only for their format; no other Round-9 PR body was opened.
- **Site:** public profile built to scratch, 76 pages, tree sha256 `78eae2b6…`.
- **Passed locally (34):** ten site tests (phasepages, phase4c, extpages, reader, sentences, sitepages, external, single_sources, records, mint); test-check-changelog, test-check-release-workflow, test-live-verify, test-check-reader-docs, test-check-position; check-reader-docs and check-position in both modes; check-publication, check-claims-trace, check-living-docs, check-frozen-refs, check-relocations, check-mode-map, check-ci-gating; test_gate_status, test_shoot, test_cap6_gap_hunt (25 cases); the round-9 hunter (9 checks); the four frozen outputs' replays (counted as two runs, rounds 6 and 8); the hero capture; the site build.
- **Repeats:** check-claims-trace (first run wrote into the tree, below); check-position `--head` (first run failed because my scratch TMPDIR did not exist); check-frozen-refs (first run skipped, AGENT_SKILLS_ROOT unset).
- **Failed, not a defect:** `check-publication.sh --head`: the script has no such mode; my mistake, its normal run passed. The round-8 profile at HEAD exits 1, as gap analysis § 6 explains.
- **CI only, not run here:** the site battery `test-check-site.sh`, all crate tests and `check-quickstart.sh`: run 52897860379 on `3bdc5407`, success.

### Deviations from the brief

1. **A cargo build ran.** `scripts/ci/test-live-verify.sh` calls `live-verify.sh selftest`, which built `hharness-secrets` at about 08:27Z, without `CARGO_INCREMENTAL=0` (`target/debug/incremental` was written). The brief ruled out cargo builds, and I had not checked the script first. The coordinator reported it; the test passed and was not run again.
2. **Several self-tests ran side by side** until the coordinator's load rule arrived. After it, one at a time, each checked for cargo calls first.
3. **A stray file.** `check-claims-trace.sh` without `--out` wrote `docs/build/reports/launch/2026-12-31-claims-trace-748a9e09.json`. My log named that path. I removed it by exact path, reran with `--out` in scratch, and never committed it.

## Gap table

| item | required | achieved | status | evidence |
|---|---|---|---|---|
| AC-1 | engineered | engineered | met | 46 of 46 rows, one verdict each; both frozen matrices byte-identical (gap analysis § 6) |
| AC-2 | engineered | engineered | met | gap analysis § 2 |
| AC-3 | engineered | engineered | met | gap analysis § 4; hunter NC-12, NC-15, NC-17 |
| AC-4 | engineered | engineered | met | no other PR open; this PR's read is under CI below |
| AC-5 | engineered | engineered | met | working set 309K at the records step; about 450 changed source and test lines |
| AC-6 | engineered | engineered | met | tests for each new function; five gaps rowed; no ADR owed |
| Out of scope | — | — | held | no closure sum, no repair in place, no spend, no merge, no public-surface file |
| RI-01…RI-16 | — | — | held | gap analysis § 4; this ticket adds no dependency, touches no signed record and no `inputs.json` |

One contract line per operating clause: BM-CLOCK-01 dates from `date -u`; BM-CI-01 below; BM-STATUS-01 layers stated; BM-GATE-05…09 no gate touched; BM-PROD-01 no production mutation; BM-TEST-01 the new tests pin no living value; BM-HARNESS-01 header above.

## CI (BM-CI-01)

PR #535 on the content head `dc3a7632`, read 2026-12-31T09:16:08Z: pass #535@dc3a763 (gitleaks (full history + PR diff) 52932980247; cargo-deny (licenses · advisories · bans · sources) 52932980247; build · test · fmt · drift (ubuntu-latest) 52932980247; build · test · fmt · drift (macos-latest) 52932980247). No other pull request is open. The close commit's own CI is read after the push and given in the report to the coordinator.

## Close

- 2026-12-31T09:16:08Z: CURRENT STATE `lastCompleted: CAP9.1`, `nextTicket: CAP9.2`; PHASE LOG entry; BUILD_INDEX row 422; trace; operator digest.
- Validator: 0 violations, 75 warnings (the baseline). Guard at close: `verdict PASS`, `route: DISPATCH — CAP9.2`.
- Working set at the close: 336,981 tokens (the stop is 350,000).
- Not merged. CAP9.2 routes the five new rows.

Closed: 2026-12-31T09:16:08Z
