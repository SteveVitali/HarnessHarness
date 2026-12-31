# docs/build/tools — the retained supplemental coverage/routing guard

`hh-supplement-guard/1` (tool version 1.4.1), landed by R5.1 under the GATE-G8
bounded bootstrap authorization and extended to the Round-6 experiments
supplement by R6.1 (GUARD-X) under GATE-G20's scoped bootstrap authorization
(REQ-XH-001/002/003/004/008/024/025/026, AR-31). It is the guard the
supplemental spec §9.4 and experiments spec REQ-XH-002 require before any
product dispatch; the named bootstrap exceptions cover only the guard's own
implementation rows. R8.1 (GUARD-L, ADR-0456 / AR-01) extended it to the
Round-8 launch spec under GATE-G40's scoped bootstrap authorization
(REQ-LH-003/004/005/006/012/026, REQ-LD-150, REQ-LC-027/028). One guard,
three frozen sources (CC1): the Round-5 evidence-and-adoption register's and
the Round-6 REQ-X register's checks and counts stay byte-for-byte in force
beside the Round-8 REQ-L register. From R8.2 on, every Round-8 dispatch
boundary (headless `drive-build`, operator ruling OQ-2) shows `verdict PASS`
with `route: DISPATCH — <id>` before and after. R9.2 (GUARD-9, ADR-0510, guard
1.4.0) runs the round-keyed legs under `round: 9` and reads the Round-9 plan
source (below); Round 9 adds no supplement, so there is no fourth register.
R9.5 (ADR-0512, guard 1.4.1) moved the guard's readout-`Status:` and GATE
DECISIONS reading into `gate_status.py` (below) with no verdict, count or
fixture expectation changed.

## Round 9 (guard 1.4.0, R9.2)

Under `round: 9` the marker, HUMAN, spend-gate, window, act-readout and inputs
legs run as they do for Round 8, over the launch spec (`SPEC8`, pinned by the
Round-8 register's `frozen-source` leg). The Round-5/6/8 legs, counts and
fixture expectations are unchanged; on the era-6, era-7 and era-8 scratch roots
1.4.0's verdict, route, counts, digests and diagnostics equal 1.3.0's.

- **Plan source.** The frozen base is the four planning files the GATE-G50
  readout's item 1 pins (`PLAN9_BASE`: the decomposition record, the coverage
  register md and json, the Phase-4 review). A byte change to any of them is
  `frozen-source`. The guard reads the frozen § 5 partition table
  (`plan9_rows`) and its fleshing paragraph (each skeleton's fleshing gate;
  `plan-flesh` when it disagrees with the frozen skeleton set).
- **Amendments record.** `docs/build/planning/2026-12-24_round9-amendments.jsonl`
  sits beside the base, absent until the first entry, append-only. The base
  plus the amendments is the effective register (`counts.coverage9`; the
  entry count is `amendments9`). Each line is one JSON object, schema
  `hh-round9-amendment/1`; a defective entry is `plan-amendment` and is not
  applied:

  | member | rule |
  |---|---|
  | `schema` | `hh-round9-amendment/1` |
  | `date` | `date -u +%FT%TZ` at writing; at or after the previous entry's |
  | `authority` | `{"gate": "GATE-Gnn", "decided": "<UTC>"}` — a Round-9 gate with a PASSED, non-correction GATE DECISIONS row at exactly that timestamp and a PASSED latest decision — or `{"insert": "<Round-9 id>", "plan_extension": "<YYYY-MM-DD>"}` — a manifest `## Plan extensions` line of that date naming the id in backticks (the insert is registered, in the same commit as its entry); never later than `date` |
  | `change` | `{"op": …}`: `append-id` (`id`, `owner`: a new id and its Round-9 row), `remap` (`id`, `owner`: a mapped id or DF row to another row), `defer` (`id`, `reason`: to the deferred-beyond-Round-9 table), `shared-decision` (`decision`, `rows`, `owner`: a coupling-map row), `retract` (`line_sha256`, `reason`: an earlier line, by the sha256 of its bytes); every row named is a Round-9 row |
  | `prev_sha256` | the first entry: the base coverage JSON's pinned sha256; later entries: the sha256 of the previous line's bytes without its newline |

  A wrong line is never rewritten: a later `retract` entry with its own sound
  frame (schema, chain, date, authority) names its sha256, and the guard then
  skips that line (a `plan-amendment` note instead of an error, its change
  not applied). Extra members are allowed (an `adr`, the requirement text).
  `test_supplement_guard_r9.py` (`python3 -m unittest
  docs/build/tools/test_supplement_guard_r9.py`) tests each branch. An appended id
  lives only in the record, the ADR and the manifest's `## Spec amendments
  applied` line: the launch spec and the Round-8 register stay frozen, so the
  Round-8 register legs (`check_coverage8`) never see it. The gates' follow-up
  inserts write entries; R9.2 writes none.
- **Skeleton bodies (F-05).** A frozen-plan skeleton's fleshing gate is read
  from its BM-TICKET-03 banner (`the body is written after **GATE-Gnn**`)
  while the contract has one, else from the frozen fleshing paragraph (a
  fleshed body drops the banner); a disagreement is `plan-flesh`. A body is
  fleshed when its manifest or header `Kind` is no longer `skeleton` or it has
  a `Run:` line. Fleshed before its gate is recorded PASSED, it is
  `paid-body` when the gate is a spend gate and the frozen scope names a
  window, or its live stage reads `operator-gated: <that gate>` (R9.9 under
  GATE-G53 — a rewritten live stage cannot drop it), else `skeleton-body`
  (R9.7, R9.8, R9.10, R9.11, R9.12). A row inserted later under a new id —
  a split such as `R9.7a` or an insert such as Round 8's `R8.36a` — is outside
  the frozen plan; the generic skeleton rule and the inserting run's own
  review bind it (a lettered id does not say which of the two it is).
- **Markers.** `SPEND_GATES` gains GATE-G53 (the REQ-XH-004 readout fields);
  HUMAN-H35…H37 carry owner, trigger, exit and withheld markers; Round-10+ ids
  appear only as skeletons. Each `"…"` on a `> "…"` line of a gate's criterion
  section must appear in a GATE DECISIONS row whose timestamp the section
  cites, or in the launch spec (`gate-criterion`; a `> "` line with no closed
  quote fails too). Bare `>` lines and inline
  prose quotes are not checked (a Round-8 marker uses a bare `>` line for a
  note): on the registered tree only GATE-G50's three quotes take the `> "…"`
  form, and a later marker that wants its quotes checked uses it.
- **Window and inputs.** The window body R9.9 sits between GATE-G53 and its
  reconcile row HUMAN-H37 (`window-order`; window token DX1 from the manifest
  scope). `scripts/site/config/inputs.json` changes in Round 9 only in R9.11
  or a correction-only insert whose own correction gate is PASSED
  (`INPUTS_WRITERS`, RI-03 as read for Round 9).
- **Dispatch driver.** `dispatch_driver.py` is unchanged (operator ruling OQ-2,
  ADR-0456): its battery pins the Round-5 subagent route. Its preflight
  compares the whole `dispatchTarget` value with `subagent`, so against the
  live Round-9 ledger (`subagent · worker=… · confirmed`) it would refuse;
  Round 9 dispatches on the guard's `PASS` and `DISPATCH — <id>` instead
  (ADR-0510, a known limit).

## Relocation (guard 1.3.0, R8.6)

Since R8.6 (2026-12-01; ADR-0460, REQ-LC-105/008) every guard read goes
through `Guard.path()`, which resolves a logical path through the committed
`hh-docs-relocation/1` map `docs/program/relocations.jsonl` with
`relocation.py`, the one stdlib resolver (also used by
`check_round6_coverage.py` `P`, both fixture runners, `scripts/gen-redirect-stubs.py`
and `scripts/check-relocations.sh`). Register values, `SPEC6`, `spec_rel` and the
`input_digests` keys stay logical, so a moved record is hashed at its new path;
a missing or wrong map entry fails `frozen-source` (the stub or the wrong record
is hashed), and a malformed map is the fatal `relocation-map` code. With the
empty map R8.6 commits, the guard's diagnostics, route, counts and digests equal
1.2.0's. `relocation.py census` recomputes the per-file outbound-link census
ADR-0460 records. `record_policy/history.policy` declares the map and the moved
records `append-only` for the external `check-history.sh`.

Since R8.7 (2026-12-01) the map is non-empty: the fifteen program records live
under `docs/program/` and the offline examples page is `docs/examples.md`. Each old
path holds a generated `hh-redirect/1` stub (`scripts/gen-redirect-stubs.py`,
never hand-edited), so the guard hashes the moved record, never the stub.
`scripts/check-relocations.sh` (plus `--head`; CI unshallows the checkout
first) checks the map, bytes, stubs and permalinks, and refuses a script line
that names an old path unless `scripts/ci/relocation-literals.allow` lists it.
This tool's `SPEC6`, `SPEC8`, `spec_rel` and the round-6 checker's inputs are
listed there as logical identities.

Since R8.30 (2026-12-09) the five launch-program records live under
`docs/program/launch/` too; their map entries carry permalink `d015888a`, the
last commit before the move. The guard reads the launch spec (`SPEC8`, still
logical) through `Guard.path()`, so its output, route and `input_digests`
equal the pre-move run's; only the JSON `relocations` member gains the pair.
`relocation.py census . --to-prefix docs/program/launch/` recomputes that set's
outbound-link census (ADR-0460's 2026-12-09 addendum).

## Properties

- **Read-only.** It reads existing records and emits digests, counts and
  diagnostics on stdout. It never writes build state and is never a second
  state owner; every mutation in the fixture battery happens in a mktemp
  sandbox it owns.
- **Versioned.** Output carries `schema: hh-supplement-guard/1` and
  `guard_version`. `--version` prints them; `--json` emits the full record.
- **Supplemental, not a replacement.** The stock external build-memory
  validator (`check-build-memory.sh`) and the repo row-tool checks run
  unchanged. The guard consumes the stock checker's `build-memory-check/2`
  JSON sidecar for the scoped-baseline comparison — it does not reimplement it.

## Invocation

```sh
bash docs/build/tools/check-supplement-guard.sh            # runs stock checker via AGENT_SKILLS_ROOT
bash docs/build/tools/check-supplement-guard.sh --json     # machine-readable
python3 docs/build/tools/supplement_guard.py --root DIR \
    --checker-json FILE                                  # consume a captured checker output
python3 docs/build/tools/supplement_guard.py --no-checker  # structural checks only; baseline noted skipped
```

`CHECK_BUILD_MEMORY` may point at an alternate checker script;
`CHECK_BUILD_MEMORY_TIMEOUT` bounds its run in seconds (default 3600 — the stock
validator took 20m50s on a loaded host at R8.1; the former fixed 300 s bound
turned stock mode into a prerequisite error there). Exit codes:
`0` all checks pass (a `HOLD`/`RETURN PASS` route is a legal verdict),
`1` at least one error diagnostic, `2` invocation or missing prerequisite —
a missing prerequisite is never a pass.

## Checks

| Code family | Validates |
|---|---|
| `coverage-*`, `frozen-source` | The 180 literal candidates/aliases: 167 adopted / 12 merged / 1 superseded; frozen supplement sha256; md and json registers agree row-for-row |
| `owner`, `ac-anchor`, `layer` | Exactly one primary owner per adopted target; ticket file + numbered AC anchor resolve; D/E/R/P layer vocabulary; §/AC supplemental hooks resolve; contributors are chain rows |
| `alias-predicate`, `disposition` | Aliases retain literal predicate bytes (source_sha256) and resolve to adopted targets sharing the primary owner |
| `chain-*`, `dependency`, `forward-dependency` | Grammar-valid unique chain ids/files; skeleton contracts carry no Run line; every `Depends on:` resolves backward |
| `tail-roles` | Active-round tail keeps capstone ×3, operator-acceptance gate, reconcile ×3, docs ×2 in order — or, when the round banner declares `tail=minimal` (added 2026-11-07 for Round 6 by operator decision), capstone ×2, operator-acceptance gate, docs ×1 |
| `nextticket`, `old-gate-routing`, `skeleton-dispatch`, `pending-prerequisite`, `failed-gate`, `last-completed`, `legacy-completion` | `nextTicket` is the active round's first row without landed evidence (BUILD_INDEX row for work kinds; PASSED GATE DECISIONS for gates; recorded decision/non-pending readout for human rows); legacy GATE-G1 completion evidence byte-preserved; skeletons and pre-round rows never dispatch |
| `signature-reuse` | Active-round gate verbatims never replay a pre-round signature from GATE DECISIONS or readouts |
| `chain-tip`, `git-ancestry` | `chainTip`/`buildBranchBase` agree; `pinnedBaseSha` is a git ancestor of the chain tip (noted skipped outside a checkout) |
| `unexplained-diagnostic`, `missing-historical-diagnostic`, `stock-violation`, `baseline`, `classified-diagnostic` | Stock checker diagnostics match the reviewed baseline's exact check/path/row classes one-for-one — never an arbitrary warning count; violations are always fatal. Append-only dated `amendments` may classify a bounded warning *family* (check + file + message patterns + `max_emitted`) with recorded provenance: emissions within the bound are explained, a further warning still fails `unexplained-diagnostic`, and an unemitted family never fails `missing-historical-diagnostic` (emission is validator-version dependent). The R6.1 amendment classifies the 46 observed legacy `reqcov` warnings on rows 083–164f (list sha256 `n/a{empty_at_presentation}` at GATE-G20) |
| REQ-X register (same `coverage-*`, `owner`, `ac-anchor`, `alias-predicate`, `disposition`, `layer`, `foreign-id`, `omitted-id`, `duplicate-id`, `coverage-md`, `frozen-source`, `coverage-json` families) | The 456 REQ-X candidates: 370 adopted / 81 merged / 5 superseded; the second frozen-source digest (`docs/experiments-spec.md` sha256 `4329b274…`); ids sourced from spec Appendix A (no `id="req-…"` anchors); `spec_anchor` existence; AC hooks resolved `appendix-a-row` under the widened `AC-\d+(\.\d+)*-\d+`; `literal_row`/`source_sha256` and `literal_source(_sha256)` recompute and verbatim-in-source; one primary owner per adopted id with contract file + `acceptance_anchor`; owner-kind and CAP6.2 routing rules; md owner table + owner index agree with json |
| `plan-*` (table, totals, chain, deps, tail, rows, skeleton, human, size, fold, linearization, owner, shared) | The frozen Round-6 partition plan as a committed planning record — the legs folded from `check_round6_coverage.py` (row table, totals, backward-only deps and the B′ permutation, minimal tail, five gate-dependent skeletons, HUMAN placement, sizes, record-only fold, row-table↔register owner equality, shared-decision ordering) so one implementation remains (SR-23, CC1) |
| `gate-criterion`, `gate-disposition`, `readout-fields` | Every active-round gate contract's `## Criterion (verbatim from the spec)` `> |` quotes appear in the frozen spec (REQ-XH-025); a recorded PASSED disposition-gate decision carries a pre-registered form (G27 `run`/`not_run{…}`, G28 `triggered{…}`/`not triggered; Wc unused`, G29 `full`/`fallback`, G30 `run{…}`/`end_after_w2`; a basis containing `FAILED` or `NOT PASSABLE` stays non-PASSED); the spend gates carry the REQ-XH-004 readout fields (model authorization, compute authorization separately, quote id, hard-cap formula) |
| `human-marker`, `human-deferred` | Each HUMAN contract names owner, trigger, exit and withheld claims (REQ-XH-026); a `DEFERRED` readout must cite an existing DEFERRALS row naming the HUMAN row — `DECLINED`, `NOT_NEEDED` and `N/A` land the row |
| `paid-body`, `window-order` | A paid window body is a skeleton until its gate is PASSED (REQ-XH-001/024); a later-round (7/8) row may appear only as a skeleton; per window the PROV gate → window body → HUMAN-reconcile entry stays an ordered subsequence (consolidated HUMAN-H18; GATE-G20 D-1/D-2) |
| REQ-L register (`coverage-*`, `owner`, `ac-anchor`, `alias-predicate`, `disposition`, `layer`, `foreign-id`, `omitted-id`, `duplicate-id`, `frozen-source`, `verify-at` families) — Round 8, R8.1 | The 522 REQ-L candidates: 446 adopted / 76 merged-with; the third frozen-source digest (`docs/launch-spec.md`, register `supplement_sha256` `326d89f3…`); ids from the spec's Appendix A; one primary owner per id = the Appendix A owner verbatim, with contract file + `acceptance_anchor` and manifest kind; a merged-with alias keeps **its own** owner — `primary` and `target_primary` are read separately (15 aliases are owned away from their target; the Round-6 inherit rule is not imported, SR-21); literal rows, spec-row and target-row digests recompute; `verify_at` present on every id and equal to Appendix A's verify legs, each anchored `ac-<row>-verify-<id>` in its row's contract; contributors = verify rows + build contributors, never the primary; the .md register table, cross-owned alias table and owner index agree with the json |
| Round-8 markers (`gate-criterion`, `readout-fields`, `human-marker`, `paid-body`, `window-order`, `skeleton`, `marker-alias`) | The marker/window legs generalised to the active round (`check_markers`, `check_window`; Rounds 6 and 8): Round-8 gate criteria quote the launch spec verbatim; `SPEND_GATES` gains GATE-G46; Round-9+ ids appear in Round 8 only as skeletons; window bodies come from the frozen §7.2.2 chain (GAP-DX1: GATE-G46 → R8.36 skeleton → HUMAN-H28; REQ-LH-043); marker aliases (`GATE-LP1`/`LP2`/`DX1`/`LAUNCH`, `HUMAN-L…`) are never chain ids (spec §0.6, RI-14) |
| `act-readout`, `act-confirmation`, `act-command` — Round 8 | Act lines in the active round's readouts (REQ-LD-150, REQ-LH-006; grammar below): a confirmation's `verbatim_sha256` is the sha256 of its quoted words; every executed act cites a confirmation at or before its UTC that **enumerates** its id (blanket confirmations count only for the ids they list; `all` is not an id; UTC stamps compare as times, seconds optional); an executed command equals the act's `act-frozen` command — an executed act without one fails, as do conflicting frozen commands; an act-like line outside the grammar (indented, `*` bullet, `**Act executed**`) fails rather than being skipped |
| `last-completed`, routing — Round 8 HUMAN rows | A Round-8+ HUMAN row lands only by its readout at `Status: DONE` or `DECLINED` — `PARTIAL` never lands, and a decision row without a readout does not land it (REQ-LH-006). Note: `readouts/_TEMPLATE.md`'s Status comment lists the gate vocabulary; a HUMAN readout must use DONE/DECLINED (a PASSED HUMAN readout holds the route — fails closed) |
| Round 9 (`frozen-source`, `plan-table`, `plan-flesh`, `plan-amendment`, `coverage-json`, `skeleton-body`, `paid-body`, `gate-criterion`, `readout-fields`, `human-marker`, `window-order`, `act-*`, `inputs-leg`) — R9.2 | The legs above under `round: 9` over the launch spec, plus the Round-9 plan source: the frozen base at its GATE-G50 digests, the amendments record's schema, authority, op and `prev_sha256` chain, the frozen-plan skeleton bodies (`paid-body` for the spend-gated window, `skeleton-body` otherwise) and `> "…"` criterion quotes against their authority — see [Round 9](#round-9-guard-140-r92) |
| routing — `unused{…}` | A manifest gate cell `unused{<reason>}` counts its row as dispositioned in landing and dependency checks (REQ-LH-012; the GAP-DX1 rows after a GATE-G46 decline) |
| `inputs-leg` — Round 8 | Within the active round — every commit reachable from HEAD and not from the parent of the commit that introduced the round's manifest banner, so a branch merged mid-round counts — every non-merge commit touching `scripts/site/config/inputs.json` is attributed to the first chain id in its subject and must be R8.23, R8.38 or a correction-only insert whose own correction-only gate is recorded PASSED (REQ-LH-008 contributor leg; CAP8.1 owns the id; OQ-3/OQ-4); noted skipped outside a git checkout or in a shallow clone |

**Act-readout grammar** (ADR-0456 Decision 3; one line each, in the gate or
HUMAN readout that owns the act):

```text
- **act-frozen** act: REL-2 · command: `<exact command>`
- **act-confirmation** acts: REL-1, REL-2 · utc: 2026-01-01T10:00:00Z · operator: <who> · channel: <channel> · verbatim: "<the operator's words>" · verbatim_sha256: <sha256 of the words>
- **act-executed** act: REL-2 · utc: 2026-01-01T10:05:00Z · command: `<exact command>` · <after-state read, free text>
```

Route verdicts: `DISPATCH <id>` (first unlanded row, deps satisfied, Run line
present), `HOLD` (gate/human pending — RETURN PASS, or round complete),
`REFUSED` (skeleton first-unlanded or unmet prerequisites — recorded as errors).

## Fixtures

`docs/build/fixtures/supplement-guard/run-fixtures.sh` mutates scratch copies
of the inputs per `cases/<name>/patch.sh` and requires the named fatal
diagnostic in `cases/<name>/expected.txt` (or `PASS`; an optional
`route.txt` names a substring the `route:` line must carry). `checker-green.json`
is a stand-in `build-memory-check/2` record of the conforming diagnostic set —
a fixture, not a live validation result.

Since R8.6 (2026-12-01) both runners also copy the relocation map and every
moved record to its new path (`relocation.py copy-moved`); the cases
`x-relocation-{missing-entry,wrong-target,malformed}` must be rejected with
`frozen-source`, `frozen-source` and `relocation-map`, `x-relocation-moved-pass`
must pass, and the dispatch-driver case `relocation-moved` must EMIT (fixture
helper `supplement-guard/relocate.py`; stand-in stubs, never generator output).

Since R8.1 (2026-11-30) the runner copies every input guard 1.2.0 reads and
applies a fixture-only **era synthesis** (`era.py`) so a case replays the
recorded boundary it was written for at any later chain position: `x-*` and
`round6-*` → era 6 (the GATE-G32 presentation boundary; the later
`Round 6 addendum` rows dropped), `g39-*` → era 7 (Round 7 closed — the
GATE-G39 restatement pair), `l-*` → era 8 (the R8.2 dispatch boundary —
Round-8 register, marker, window, act, HUMAN-landing, `unused{…}` and inputs
cases; the inputs cases build a scratch git repository with
`git-scratch.sh`). Round-5 cases pin their own round in `patch.sh`. A patch
that fails its own assertion is that case's failure; the battery no longer
aborts. Stale literals were re-anchored with dated notes (`x-paid-body`,
`x-round7-row`, `x-failed-basis`, `x-gate-disposition`, `round6-skeleton-run`)
and the stand-in drops the BUILD_INDEX column-count class the baseline records
`resolved-by-repair` (2026-11-20); no expected diagnostic changed.

Since R9.2 (2026-12-24) the runner also copies the frozen Round-9 base and,
when present, the amendments record; `r9-*` cases → era 9 (the R9.3 dispatch
boundary: R9.2 landed, later Round-9 decisions and readouts removed, fleshed
rows made skeletons again, the amendments record removed; the frozen base is
never rewritten). A case dir
may hold `absent.txt`, a code the output must not carry, which keeps
`paid-body` and `skeleton-body` distinct. `amend.py` writes a chained
fixture amendments record. The 24 Round-9 cases cover the registration HOLD on
GATE-G50, the positive control, both body codes (frozen-plan and banner
paths, a rewritten live stage, and the pass half after a PASSED gate), the banner mismatch, GATE-G53's readout fields, a HUMAN marker, a
`> "…"` quote and an unclosed one, a Round-10 id, the DX1
window order, an executed act, the inputs leg (outside, R9.11, a gated
correction-only insert), a base byte change and the amendments record
(unauthorized gate, unlanded insert, broken chain, a valid entry, and an
appended id that leaves the Round-8 register legs silent).

## dispatch-driver — the guarded native launch path (R5.2)

`hh-dispatch-driver/1` (tool version 1.0.0), landed by R5.2 under the same
GATE-G8 bootstrap authorization. It performs every step of the coordinator's
launch path **up to the literal spawn** and validates the recorded result —
on this harness the spawn primitive is `run_subagent` (profile
`subagent_general`), callable only by the root coordinator, so the driver
emits the exact envelope and the coordinator executes it.

```sh
bash docs/build/tools/dispatch-driver.sh plan --leg happy --ci-json FILE [--json]
bash docs/build/tools/dispatch-driver.sh validate --envelope FILE --transcript FILE
```

`plan` runs the ordered preflight — `dispatch-target` (ledger must route
`subagent`), `guard` (hh-supplement-guard/1 must PASS with a `DISPATCH` route;
it is invoked, never mocked), `ancestry` (chainTip descends from
buildBranchBase, pinnedBaseSha is an ancestor), `ci` (a recorded
`ci-boundary/1` read for the previous ticket's PR must be green; a missing
record is never green), `resolve`, `emit` — and either emits one
`hh-dispatch-envelope/1` (primitive, profile, title, prompt, recorded guard
digests/counts/versions, expected base sha, transcript contract) inside a
`hh-dispatch-decision/1`, or refuses with named diagnostics and emits nothing.
Each gate is independently load-bearing.

`validate` checks a `hh-dispatch-transcript/1` against the envelope bytes:
`guard.pre` before the spawn and `guard.post` after the boundary/state
transition (pre/post input digests must be identical — build-memory state
untouched), exactly the contracted spawn count, prompt/profile/row identity
by sha, every attempted spawn answered (no-progress is not a launch), zero
spend, writes confined to the allowed report path, `tree_status: clean`, and —
for the resume leg — a `ledger_reread` event before the resumed stub acts.
Diagnostics: `guard-required` (absent/mocked guard), `ordering`,
`envelope-mismatch`, `spawn-count`, `state-mutation`, `product-mutation`,
`provider-budget`, `no-progress`, `stale-state`, `validation-error`.

### dispatch fixtures

`docs/build/fixtures/dispatch-driver/run-fixtures.sh` — plan-mode cases build
a git-initialized scratch input tree and require a named refusal (or `EMIT`);
validate-mode cases pair a committed envelope with a `transcript.json` and
require `VALID` or the named diagnostic. `ci-pass-209-e2b24b8.json` and
`ci-fail-209-ef40a13.json` are the **real recorded** ci-boundary/1 reads for
PR #209 (pass at closeout head; inherited-red record at commit `7b5ac8df`);
`ci-pending.json` and `checker-green.json` are labeled stand-ins
(`capture_kind`). The plan-mode era synthesis replays the recorded R5.2
boundary: besides `nextTicket`/`lastCompleted`/`chainTip`/`buildBranchBase`
it pins `round: 5`, `dispatchTarget: subagent` and `buildWorktree` (the
sandbox root) — R8.1, 2026-11-30. The driver's preflight is unchanged
(operator ruling OQ-2, ADR-0456 Decision 7): it remains the Round-5
**subagent**-route proof while Round-8 boundaries dispatch headless with the
guard route as the authority, so the live ledger's `dispatchTarget: headless`
correctly refuses `plan` with `dispatch-target`. The runner copies the same
inputs as the guard battery and matches through here-strings (a
`printf | grep -q` pipeline under `pipefail` could SIGPIPE a matching case). The stub-leg transcripts returned by the coordinator are
validated against the committed `envelope-*.json`; `transcripts/valid-*.json`
are stand-in contracts, not execution records.

## gate_status.py — the one Status / GATE DECISIONS reader (R9.5, ADR-0512)

Stdlib, read-only, loaded by path beside the guard (the `relocation.py`
pattern; works under `python3 -I`). It reads a readout's first `^Status:`
token (`readout_status`; `read_head` gives the guard's 4096-character head),
reduces a token to its leading word after bold markers (`status_word`), and
reads the LEDGER's `## GATE DECISIONS` rows (`decision_region`,
`decision_rows`, `guard_passed`) with the grammar the guard carried through
1.4.0. Its callers are the guard, the gap hunter, `cap5_closure.py`,
`scripts/changelog-candidates.py`, `scripts/claims/trace.py`,
`scripts/claims/register.py`, `scripts/site/hhsite/publication.py`
(and through it `scripts/site/rehearse-landing.py`),
`scripts/check-gap-dx1.sh` and `scripts/hf-upload.sh`. Which tokens or rows
a caller accepts stays with the caller; ADR-0512 lists each set. Self-tests:
`python3 -m unittest docs/build/tools/test_gate_status.py` (the grammar and
the guard and hunter sets); `scripts/site/tests/test_single_sources.py`
pins the `scripts/` callers' sets and fails on a second `Status:` or GATE
DECISIONS reader in `scripts/` or `docs/build/tools/`.

## p1_records.py — `hh-p1-records-check/1` (R6.2, REQ-XA-106)

Stdlib, read-only records-in verifier for the phase-1 provenance tree. It
verifies archive + raw hashes (RC-1), dataset content digests when a tree is
supplied (RC-2, else `skipped(dataset_absent)`), raw ↔ packet slots (RC-3),
fold histograms + the REQ-XA-006 arm fold (RC-4), fixture ↔ docs byte
equality (RC-5) and committed-emission equality (RC-6). Exit 0/1/2; a
missing input exits 2. Battery: `bash docs/build/fixtures/p1-records/run-fixtures.sh`.

## cap6_gap_hunt.py — the capstone gap hunter (CAP6.1, generalised by CAP8.1 and CAP9.1)

Stdlib, read-only, records-in hunter for a round's capstone gap analysis. It
parses committed records only (the coverage register, BUILD_INDEX, LEDGER,
`deferrals-open.sh`, readouts, reports, publication records, `.sha256`
sidecars, the decomposition record's shared-decision table, landed tests by
`git grep`, and git history) and never reads `docs/build/runs/*`. CAP8.1
(2026-12-23; contract 398 deliverable 1, split review SR-20, CC1) generalised
it in place to round profiles rather than adding a second hunter; CAP9.1
(2026-12-31; contract 422) added the third:

- `--round 9` (default): the Round-9 register's frozen base plus its
  append-only amendments record (26 REQ-L ids, 18 DF rows, 2 doc gaps). It
  writes `docs/build/reports/round9/COVERAGE_MATRIX.csv` and
  `docs/build/reports/2026-12-31-cap9.1-gap-hunt.json`, reads its verdicts from
  `docs/build/reports/round9/2026-12-31-cap9.1-reconciliation.json`, and also
  checks that only R9.11 wrote `inputs.json` and that no signed record changed.
- `--round 8 --out-dir DIR`: the 522-id REQ-L register. Its outputs are frozen
  too, so it writes only under `DIR`. They are
  `docs/build/reports/round8/COVERAGE_MATRIX.csv` and
  `docs/build/reports/2026-12-23-cap8.1-gap-hunt.json`. Its draft verdicts
  are computed from the records; the CAP8.1 reconciliation record
  (`docs/build/reports/round8/2026-12-23-cap8.1-reconciliation.json`) carries
  the writer's reconciliation of the fresh-context checkers, and every final
  row passes the same mechanical BM-VERDICT-01 checks (MET only at the id's
  own layer with evidence; MET-ENGINEERED only naming an open D-row; one live
  home for every non-MET row; `accepted_scope` never raises a verdict). The
  packet lists every draft-to-final change.
- `--round 6 --out-dir DIR`: CAP6.1's REQ-X hunt. Its outputs are frozen
  records, so this mode refuses to write them in place (exit 2) and writes
  only under `DIR`; at CAP8.1 it reproduced `round6/COVERAGE_MATRIX.csv`
  byte for byte.

Self-tests: `python3 -m unittest docs/build/tools/test_cap6_gap_hunt.py`.
`cap6_gap_hunt.py.sha256` pins the CAP9.1 bytes; its dated notes record the
earlier pins (CAP6.1, R9.5) and where the CAP8.1 bytes are pinned.

## cap5_closure.py — the capstone closure recompute (CAP5.3, extended by CAP8.2 and CAP9.2)

Stdlib, records-in closure recompute. Without arguments it is CAP5.3's
Round-5 run, unchanged. CAP8.2 (2026-12-23; contract 399 Notes, split review
SR-20, CC1) added a `--round 8` profile instead of a second closure tool:

- `--round 8` reads CAP8.1's `round8/COVERAGE_MATRIX.csv`, `DEFERRALS.md`
  (with `deferrals-open.sh`'s status rules), the manifest, HUMAN-H28's
  billing-reads record, CAP8.2's live-read record
  (`round8/2026-12-23-cap8.2-live-reads.json`), the VD-2 record and the
  GATE-G46/G47/G49 and HUMAN-H28 readouts. It recomputes the two sums,
  applies CAP8.2's verdict movement only where each id's predicate holds,
  routes every unsatisfied id to a live home with owner and trigger
  (REQ-LH-037), routes every open Round-8 DEFERRALS row and the out-of-chain
  obligations, and folds spend per kind and per row (REQ-LH-014, REQ-LH-015).
  It writes `docs/build/reports/2026-12-23-cap8.2-closure.json`
  (`hh-cap8-closure/1`), `round8/ROUTING_REGISTER.md` and
  `round8/SPEND_TABLE.md`, and exits 1 if any check fails.
- `--round 8 --check` regenerates in memory and fails on any drift from the
  committed outputs.

- `--round 9` (CAP9.2, 2026-12-31) recomputes GATE-G48's sums from the
  Round-8 matrix, CAP8.2's moves and the ruled moves, and fails unless they
  equal the signed readout. It then applies CAP9.1's `round9/COVERAGE_MATRIX.csv`,
  checks the denominator against the amendments record, reconciles lead tokens,
  and routes every unsatisfied id and every open DEFERRALS row of any round. It
  also checks the live-read record (each read at most 24 h before the close),
  the deploy verification at the merged tip and the Round-9 gate rows, and
  gives each row's spend basis. It writes
  `docs/build/reports/2026-12-31-cap9.2-closure.json` (`hh-cap9-closure/1`),
  `round9/ROUTING_REGISTER.md` and `round9/SPEND_TABLE.md`. `--check` works as
  above.

These profiles read living records, so a later `--check` can report drift.
Reproduce frozen outputs in a scratch clone at the commit that wrote them, with
this tool copied in: the default at `20bdd7d0` (only `base`, `generated_at` and
`packet_id` differ) and `--round 8` at `e36b963b` (byte-identical). Do not run
the default or `--round 8` in place: they overwrite frozen records.

Self-tests: `python3 -m unittest docs/build/tools/test_cap5_closure.py`.
