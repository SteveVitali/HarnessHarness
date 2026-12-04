# GATE-G42 scoped insert — partition, order and Phase-4 review (2026-12-04)

Run-time insert (BM-MANIFEST-03): `decompose-spec mode=extend`, scoped to four rows between manifest 368 (GATE-G42, PASSED) and 369 (R8.22). Records-only: this insert writes contracts, manifest rows, this record, dated DEFERRALS notes and LEDGER state; it implements and dispatches nothing.

## Authorization and rulings (verbatim words in LEDGER `## GATE DECISIONS`)

| Received | Item | Words | Used for |
|---|---|---|---|
| 2026-12-03T00:37:26Z | R8.17 chart (k) sign (Q2); record cells (Q3) | "Token now, fix record (Recommended)"; "Withhold now, fix record (Recommended)" | R8.21b scope |
| 2026-12-03T17:27:22Z | DF-R8.15-3 public specimen (GATE-G41 item) | "Real published figure (Recommended)" | R8.21c part A |
| 2026-12-03T17:27:22Z | R8.18 content residuals (GATE-G41 item) | "One deferral, fix before G43 (Recommended)" | R8.21c part B |
| 2026-12-03T19:19:05Z | DF-R8.15-3, DF-G41-1, DF-R8.17-1 owners | "Scoped insert before R8.22 (Recommended)" | one site row, one record row |
| 2026-12-03T22:40:02Z | DF-R8.12-1 history regions in the claims trace | "Exempt pinned history only (Recommended)" | R8.21d |
| 2026-12-04T21:21:23Z | DF-R8.5-1 recurrence | "Add hardening row (Recommended)" | R8.21a |
| 2026-12-04T21:21:23Z | Scoped insert before R8.22 | "Insert, then I review (Recommended)" | this insert only; no dispatch |

## Partition

| Row | File | Scope | Size | CI | DF rows |
|---|---|---|---|---|---|
| 368a | `368a_R8.21a__loopback-fixture-hardening.md` | macOS loopback fixture hardening (three copies of one test fixture) | S | full | DF-R8.5-1 (closes) |
| 368b | `368b_R8.21b__external-reference-v2.md` | new `hh-external-reference/1` version (low − high, two reworded cells) from a second producer module + chart (k) / matrix read it in the LP1 overlay preview; CL-19 re-pointed | M | full | DF-R8.17-1 (closes) |
| 368c | `368c_R8.21c__public-specimen-site-residuals.md` | public `/how-to-read/` specimen from a published figure + REQ-LB-238 ADR amendment (A); the four G41 residuals (B) | M | full | DF-R8.15-3, DF-G41-1 (close) |
| 368d | `368d_R8.21d__claims-trace-history.md` | claims trace exempts sha256-pinned history regions; unpinned results-index record rows bound by `cl:NR-nn` markers | S | full | DF-R8.12-1 (history-region part; exit stays R8.32) |

Decisions:

1. **Claims-trace change is its own row (368d), not part of the site row.** Coupling: it shares no file, helper or decision with the site generator — it changes `scripts/claims/`, `scripts/readerdocs.py`'s pin table, `register.json` and `docs/results/README.md`; the site row changes `scripts/site/` and `check-site.sh`. It extends a different ADR line (ADR-0465/0472, not ADR-0468/0469). Size: the site row is already the largest insert (M, two parts); adding ≈ 100–200 trace lines and a third ADR topic would push one worker across three checker families. Cost of the cut: one more fixed bootstrap and one more PR — accepted for a clean single-concern review.
2. **The site row keeps parts A and B together** as the 2026-12-03T19:19:05Z ruling names "one site row (DF-R8.15-3, DF-G41-1)": both edit the site generator, share one two-profile check-site pass and one review re-shoot, and DF-G41-1's exit names "the next row that edits the site generator". Merging or splitting rows the rulings name is the operator's call; the contract only pre-marks the A/B seam for an overflow split.
3. **The hardening row covers three copies of the fixture**, not two: `crates/hh-embed/tests/r2_14.rs` carries the identical copy-pasted reader and listener pattern that failed in lt02 and r4_7c (the R3.1 repair, LEDGER l.118–123, fixed `r2_14.rs` and `egress_mediation.rs` together for the earlier defect). Fixing two of three known copies would leave the same defect in place. Flagged for the operator's review of the rows.
4. **Size classes** follow Q-L7 (REQ-LH-032) from insert-time estimates (below); each contract stops at its next boundary on a measured overflow.

## Order (dependencies)

368a → 368b → 368c → 368d → 369 (R8.22).

- **368a first.** No code dependency on the others; every later inserted row runs CI `full`, and green stack CI (macos-latest included) is a dispatch precondition at each boundary. Fixing the flake first stops it from blocking or muddying the next three boundaries.
- **368b before 368c.** Both change `scripts/site` (368b: `extpages`/`unitdata` chart (k), the overlay; 368c: reader, sitepages, CSS, check-site). Stacking 368c on 368b avoids parallel edits and lets 368c's two-profile check-site, its blank-cell classification (which includes the chart (k) table `fig-ext-effort`) and its review re-shoot read the final `/external/` state.
- **368b before 368d.** 368b settles CL-19 (`scripts/claims/register.json`, which pins the 2026-12-02 external record) and the trace's `unpinned` leg for the new version; 368d then edits the same register's `nr` array without a conflicting choice.
- **368d last.** Its deliverable-6 before/after trace measurement is taken after every inserted surface change, so the counts it hands R8.32 are the post-insert counts.
- **All before R8.22.** R8.22 drafts the `external` publication record (needs 368b's version) and the LP1 overlay tree; DF-R8.15-3, DF-G41-1 and DF-R8.17-1 are due before GATE-G43 (manifest 370).

## Row evidence at insert time (hypotheses; each contract re-confirms at build time)

- **368a.** Both fixtures set the listener non-blocking before `accept()`; on BSD/macOS the accepted socket inherits `O_NONBLOCK` (not on Linux); the fixture reader treats `Err(_)` (incl. `WouldBlock`) as end of request, answers and drops the socket with request bytes in flight → RST → EPIPE on the forwarder's next `write_all`. The TLS fixture (`egress_mediation.rs` ≈ l.2080–2083) and `r4_7_live.rs` (≈ l.807) already reset blocking mode. CI logs: run 46549592438 panicked at `egress_mediation.rs:672:10` at 2026-12-01T01:14:55Z; run 47410660637 at `r4_7c.rs:332:44` at 2026-12-04T20:08:04Z — both write-side, within milliseconds. Estimate ≈ 100–200 lines, all under `crates/*/tests/`.
- **368b.** Producer `scripts/external/hf_reference.py` emits `high − low` (R8.16's contract asked for low − high); `ci95` is symmetric, so low − high is the producer's exact negation; write-once `emit` refuses a rewrite; the validator's key set is closed and does not check `contrast`; `ext-hf-ref` is pinned only in the internal overlay `overlay-lp1.json`, so the record row re-points the preview without touching `inputs.json`; the matrix cells are already data-driven (`_cell` withholds only on a lexicon hit). The producer pins its own sha256 in the record (`producer_ref`), so the 2026-12-02 producer must stay byte-unchanged (Phase-4 finding 1). Open point raised to the operator: which HH interval chart (k) draws. Estimate ≈ 300–500 lines.
- **368c.** The specimen is `reader.py` over `fixtures/specimen.json`, public-refused by `specimen_leaks`, `FIXTURE_PAGES`, `SPEC_RE`/`FIX_SRC`. Candidate published figure: chart (a) `fig-dw-p2` from the published phase-2 head; it has no instance of callouts ②, ④, ⑧, so the contract makes those reading-guide entries rather than invented values. The noise-table blanks come from `kernel.table_rows` padding; the same padding leaves blanks in four other tables, which the row classifies. Estimate ≈ 300–550 lines.
- **368d.** `numerals.paragraphs()` blanks non-`cl:` comments, so the trace cannot see history regions; the status History pins live in `readerdocs.py` (`HISTORY_AT`, 12 `HISTORY_SHA`), and `readerdocs` imports `trace` (a shared pin module avoids a cycle); `cl:NR-nn` markers and `nr` register rows already exist (NR-01, NR-02). Two traps the contract names: phase-number cells whose record value is `"phase-4"` resolve to no numeral, and a marker inside a `quote:` block would break the `quotes` leg. Estimate ≈ 100–200 lines.

## Out of scope for every row

The dataset acts DS-1, DS-3, DS-0b (R8.22) and DF-R8.21-1 (owner R8.26); any spend, external write, `inputs.json` edit or merge.

## Phase-4 review record

Fresh-context review (one sub-agent given only the rulings, the DF rows, the four draft contracts, this record, the model contracts 367 and 358a, R8.22 and GATE-G43, the spec rows, RI-01…RI-16 and the code; read-only), 2026-12-04. **Verdict: revise** — 1 blocker, 3 major, 8 minor. Checked and confirmed: the partition, the order 368a → 368b → 368c → 368d → R8.22, backward-only dependencies, CI modes, the out-of-scope lists (DS-1, DS-3, DS-0b; DF-R8.21-1), most code anchors, `hharness-wire` already a normal dependency of both crates, `ext-hf-ref` pinned only in `overlay-lp1.json`, `ci95` symmetric (low − high is an exact negation), `not_applicable` already in `absent_phrases`.

| # | Sev | Row | Finding | Disposition |
|---|---|---|---|---|
| 1 | blocker | 368b | The record pins its producer by sha256 (`records.producer_ref`; 2026-12-02 record `producer` = `hf_reference.py` 38fc7115…) and `--check-offline` compares bytes, so any edit to `hf_reference.py` breaks the committed record's recompute; "any other byte difference is a stop" also fires on `recorded_at`, `ticket`, `producer`. | Fixed: deliverable 2 now requires a second producer module reusing `hf_reference`/`extlib` by import, `hf_reference.py` byte-unchanged (AC-2 checks the empty diff), a stop if that is impossible; deliverable 1 lists the metadata a new version carries; size S → M. |
| 2 | major | 368d | Binding result numerals (GATE-G38 section: 37, α = .05, +0.0455, +.03 to +.10, 367/370, µ$ costs) to NR rows contradicts spec Appendix B.4 (NR rows are non-result numerals) and skips the CL claim/caveat checks. | Raised to the operator as a dispatch precondition (§ Pending operator question in the contract): options (a) CL rows for results (recommended), (b) NR rows under an ADR reading, (c) digest-pin the results-index regions, (d) leave them for R8.32. |
| 3 | major | 368b | CL-19 choice left open; `trace.pinned` fails CL-19 at LP1 if R8.22 publishes the new version while CL-19 points at the old file; the gap record also pins the old file. | Fixed: decided at the insert — CL-19 re-points to the new version; the gap record keeps its pinned input; the ADR records the mixed citation; the dated note on contract 369 says so. |
| 4 | major | 368b | The HH-interval stop would fire mid-run: the packet carries `fm_interval` (credible, pre-registered), `task_bootstrap_interval` ("conditional secondary … not the pre-registered target") and `bound_ppm`; REQ-LB-237 does not choose. | Raised to the operator as a dispatch precondition: (a) credible interval labelled (recommended), (b) task bootstrap, (c) point only. |
| 5 | minor | 368b | Reading DF-R8.17-1's "with it pinned" as the preview pin is an interpretation that flips a deferral. | Kept (the only pin possible before GATE-G43); AC-6 names it and defers to any recorded operator objection; listed for the operator's review. |
| 6 | minor | 368c | Typing blanks in `fig-ext-effort` (chart (k), R8.21b's) is creep; a fix in `kernel.table_rows` padding changes every table. | Fixed: the noise-table fix is local to `phasefigs.noise_p2`; `table_rows` unchanged (AC-5); other blanks classified only; a confirmed absent value gets a DEFERRALS row. |
| 7 | minor | 368d | A marker on the line after `quote:end` starts its own paragraph and fails as an orphan. | Fixed: same-line placement only. |
| 8 | minor | 368d | "Every paragraph matches" is ambiguous: `history_paras` hashes paragraphs, not dated H3 headings. | Fixed: exempt = paragraph digests equal `HISTORY_SHA` in order and every heading passes the dated-H3 rule; the ADR states the heading-numeral treatment. |
| 9 | minor | 368a | The third copy (`r2_14.rs`) is justified but beyond the ruling's two named tests. | Kept, now conditional on AC-1 confirming the same cause; listed for the operator's explicit OK (a recorded objection drops it). |
| 10 | minor | 368c | "GATE-G41 is not reopened" was asserted unilaterally; REQ-LB-242 put the identity review on the specimen page this row replaces. | Fixed: the operator's recorded acknowledgement of the `/how-to-read/` review shots is a precondition for DF-R8.15-3 DONE; no new gate row. |
| 11 | minor | all | "Acceptance (dominant): D" while the ACs are mostly E; 368b AC-5 public-profile sentence garbled; 368b Load omits `test_sentences.py` `EXT_REC`. | Fixed: E on all four; AC-5 says the public build is byte-identical (no external input in `inputs.json`); `test_sentences.py` added to Load and deliverable 8. |
| 12 | minor | 369 | R8.22 has no note of its new predecessors. | Fixed: the insert appends a dated note to contract 369. |

Re-review: the dispositions were checked against the revised contracts from disk by the insert session (the fixes are textual and each is verifiable by the cited line); no new partition or order change resulted.

## Questions for the operator (with the inserted rows)

1. **368d — result numerals in the results index's GATE-G38 history region** (dispatch precondition): (a) CL rows for results, NR only for non-results — recommended; (b) NR rows under an ADR reading of B.4; (c) digest-pin the results-index regions; (d) leave them for R8.32.
2. **368b — HH interval on chart (k)** (dispatch precondition): (a) `fm_interval`, labelled credible — recommended; (b) `task_bootstrap_interval` with its label; (c) point only.
3. **368a — include `r2_14.rs`** (the identical third fixture copy): include once AC-1 confirms the same cause — recommended; or limit to the two named tests.
4. **368b — DF-R8.17-1 "with it pinned"** read as the LP1 overlay preview pin — recommended; or hold the row OPEN until R8.23 lands `inputs.json`.
5. **Size classes** as assigned (S, M, M, S) — confirm, or re-size.
