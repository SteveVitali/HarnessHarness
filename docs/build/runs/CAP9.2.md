# CAP9.2 — Round-9 closure (manifest 423)

- **Spec:** `docs/tickets/423_CAP9.2__closure.md` (no dated notes)
- **Base:** `claude/harnessharness-cap9.2` @ `ae2dfd12` (CAP9.1's final head; merged to main as `7edb7e5a` by #535) · worktree `/Users/stevenvitali/MetaHarness-harnessharness-r8`
- **Config:** one unit through implement-spec; live reads GET only, USD 0; no sub-agents; no ADR (no deviation from the contract)

Harness: claude-code/claude-opus-5-6/subagent
Skills: agent-skills checkout (validator, guard root); implement-spec from `/Users/stevenvitali/.claude-episteme-2/skills/implement-spec/` (version unknown)
Started: 2026-12-31T10:03:48Z (first dated command)

## Deferrals read

`scripts/deferrals-open.sh` at start: nine rows (DF-R8.10-1, DF-R8.16-1, DF-CAP8.2-2, DF-R9.15-1, DF-CAP9.1-1 to -5). This ticket can close none; it routes all nine.

## Requirements

None owned. Closure over the 26 REQ-L ids and 18 DF rows of the Round-9 register.

## Test matrix

| AC | test |
|---|---|
| AC-1 | `test_cap5_closure.py` Round9 class (S-start, S-universe, S-denominator, S-moves) and the unchanged Round8 class; scratch-clone replays |
| AC-2 | [spend]: SP-declined, SP-rows |
| AC-3 | [probes and deploys]: P-sha256, P-fresh, VD-tip, VD-deploys, VD-gh7; the live reads |
| AC-4 | [routing], [lead tokens]: R-every-id, R-open-rows, R-deferred, T-lead, T-verdicts |
| GATE-G55 threshold 3 | [gates]: G-gates |

Each of the 17 checks has a case that makes it fail.

## Evidence log

- **Merged tip:** main at `7edb7e5a` when read (2026-12-31T10:11:00Z, LR-5); its Pages run succeeded.
- **Deploy verification:** `verify-deploy.py --commit 7edb7e5a…`, exit 0, 100 files, 0 mismatches, fetched 2026-12-31T10:10:57Z. It ran after the tool and tests were written and before the reports.
- **Frozen outputs:** scratch clone, this ticket's tool copied in. `--round 8 --check` at `e36b963b`: in sync. Default at `20bdd7d0`: 10 of 10 checks; differs from the committed packet only in `base`, `generated_at` and `packet_id`, as that commit's own tool does.
- **Passed locally (20):** the Round-9 closure and its `--check`; test_cap5_closure (27 cases), test_cap6_gap_hunt (25), test_gate_status and test_supplement_guard_r9 (8 and 10), test_single_sources; check-living-docs, check-mode-map, check-frozen-refs, check-relocations, check-position, check-reader-docs, check-bm-tools, check-claims-trace (`--out` in scratch), check-publication; the two replays; the deploy verification; the validator.
- **Failed on the way:** two of my new tests had wrong fixture counts on their first run; corrected.
- **CI only:** all crate tests and `test-check-site.sh`.

## Gap table

| item | required | achieved | status | evidence |
|---|---|---|---|---|
| AC-1 | engineered | engineered | met | 505/522 and 505/522 from 496/522, nine cited moves; closure report §§ 1, 7 |
| AC-2 | engineered | engineered | met | 29 rows: 22 at $0, 7 n/a; HUMAN-H37 cited |
| AC-3 | public | public | met | closure report § 3; LR-1 to LR-9 |
| AC-4 | engineered | engineered | met | 17 ids and 9 rows routed; none counted satisfied |
| AC-5 | engineered | engineered | met | RI table below; about 700 changed source and test lines of 1,500 |
| AC-6 | engineered | engineered | met | tests for every check; no ADR owed; CI below |
| Deliverable 5 | engineered | engineered | met | no lead token disagreed; `docs/build/readouts/GATE-G55.md` drafted PENDING |
| Out of scope | — | — | held | nothing signed, merged, spent or written outside the repository |

| RI | this ticket |
|---|---|
| RI-01 | held: no result restated or changed |
| RI-02 | held: check-claims-trace green |
| RI-03 | held: `inputs.json` untouched |
| RI-04 | held: no generated client, schema or site file changed |
| RI-05 | held: no signed or frozen record changed; DEFERRALS cells keep their earlier text |
| RI-06 | held: each new check has a failing case |
| RI-07 | held: no dependency change |
| RI-08 | held: `git show --stat` checked against the file list |
| RI-09 | held: position, reader-docs, living-docs, mode-map, relocations green |
| RI-10 | held: gitleaks run before each push; no credential recorded |
| RI-11 | held: no external act beyond the push and the pull request |
| RI-12 | held: no Hugging Face figure stated |
| RI-13 | held: public-layer words only for the cited reads |
| RI-14 | held: guard PASS; gates named by id |
| RI-15 | held: no merge |
| RI-16 | held: nine open rows here and in `deferrals-open.sh` |

Operating clauses: BM-CLOCK-01 dates from `date -u`; BM-CI-01 below; BM-STATUS-01 layers stated; BM-GATE-05…09 readout PENDING, no signature, agent text labelled with its sha256; BM-PROD-01 no production mutation; BM-TAIL-04 every production statement cites a probe; BM-TEST-01 the new tests pin no living value; BM-HARNESS-01 header above.

## CI (BM-CI-01)

PR #536 on the content head `7a76e57e`, read 2026-12-31T10:55:11Z: pass #536@7a76e57 (gitleaks (full history + PR diff) 52946382819; cargo-deny (licenses · advisories · bans · sources) 52946382819; build · test · fmt · drift (ubuntu-latest) 52946382819; build · test · fmt · drift (macos-latest) 52946382819). No other pull request is open. The close commit's own CI is read after the push and given in the report to the coordinator.

## Close

- 2026-12-31T10:55:11Z: CURRENT STATE `lastCompleted: CAP9.2`, `nextTicket: GATE-G55`; PHASE LOG entry; BUILD_INDEX row 423; trace; operator digest.
- Validator: 0 violations, 75 warnings (the baseline). Guard at close: `verdict PASS, route: HOLD — gate GATE-G55 pending — RETURN PASS`.
- Working set: 221,754 tokens before the live reads (the stop is 350,000); the trace has the peak.
- Not merged. GATE-G55 is the operator's.

ci: pass #536@7a76e57 (gitleaks (full history + PR diff) 52946382819; cargo-deny (licenses · advisories · bans · sources) 52946382819; build · test · fmt · drift (ubuntu-latest) 52946382819; build · test · fmt · drift (macos-latest) 52946382819)
Closed: 2026-12-31T10:55:11Z
