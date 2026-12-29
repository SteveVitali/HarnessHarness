# Round 9 H34 re-bind insert — ruling, the binding the code imposes, the confirmation form, one row, notes and coverage

Run-time insert (BM-MANIFEST-03), drafted from 2026-12-29T14:05:36Z (`date -u`): `decompose-spec mode=extend`, scoped to the operator's decision at R9.15's close boundary, Phases 0–3 and 5, at xhigh. Planning only: no code change, no build, no harvest read, offline, USD 0. Phase 4 (a fresh-context review of this plan) is done later by a reviewer who did not write it. This record does not review itself. Branch `claude/harnessharness-r9-insert2`, from `6c540035`.

## Authorization (verbatim words in LEDGER `## GATE DECISIONS`)

| Received | Item | Words (operator verbatim, Claude Code orchestrator session, structured-question dialog) | Used for |
|---|---|---|---|
| 2026-12-29T14:03:06Z | R9.15 close boundary, item 1 | "Accept the list as found (Recommended)" | GATE-G54 carries the g49 correction, the smoke1 one-cell correction and the DF-R9.15-1 limit (dated note on 418) |
| 2026-12-29T14:03:06Z | R9.15 close boundary, item 2 | "Re-bind H34 to the corrected copy (Recommended)" | row 410c R9.16; dated notes on 411 and 418 |

The question the operator answered for item 2, as the coordinator's insert brief quotes it (the GATE DECISIONS row records the answer and the recorder's consequence, not the question): "A small records-only insert before R9.7: a flag-list record for the corrected copy, carrying H34's dispositions unchanged, which you confirm in one question. The unchanged calculation then produces a post hoc GAP-DX1 result, labelled post hoc, beside the frozen inconclusive one."

Standing rulings applied unchanged: GATE-G51 (LEDGER 2026-12-24T18:27:21Z, 18:27:58Z; items 4 and 5(b)); the insert-review rulings (2026-12-28T16:04:12Z, 16:10:50Z: later inserts do not void a pre-authorization; a committed build record is not publication); the Round-9 non-public merge rule.

## Phase 0 — worker and ground truth

- **Worker** (reused from the LEDGER, not re-asked): `subagent · worker=claude-code/claude-opus-5-5[1m]/high · window=1M · confirmed`. The new row runs at high; this insert ran at xhigh (the Round-9 rule for scoped inserts).
- **Deferrals** (`scripts/deferrals-open.sh`, 2026-12-29T14:05Z): DF-R8.10-1, DF-R8.10-2, DF-R8.16-1, DF-CAP8.2-2, DF-R9.15-1 OPEN. None is unblocked or touched here; DF-R9.15-1's limit is carried by R9.7 (dated note on 411).
- **Read** (committed records, by member): R9.15's run ledger (§ Reads fold block, § Frozen records, § Close); its correction record `2026-12-29-gap-dx1-g49-correction.json` (`a932943c…`) `post_hoc_result` in full (fold, invocation, `scratch_window`, `method_validation`, both refusals verbatim, `why`) and `corrections[]`; its reader note § 4; the flag list `2026-12-22-gap-dx1-g49-integrity-flags.json` (`51669f9c…`); `docs/build/readouts/HUMAN-H34.md` § Signature; the sealed window `2026-12-22-gap-dx1-g49-window.json` (`9e3a2167…`), structure and the eight corrected finals only; `crates/hh-runner/src/gap_dx1_records.rs` (`review_gate`, `FOLD_INPUTS`, `results`, `Inputs`) and `crates/hh-runner/src/bin/gap_dx1.rs` (`fold`, `write`); `scripts/gap-dx1-inputs.txt`; manifest rows 410b–425, `### Round 9 scope`, `## Plan extensions`; the amendments record and `supplement_guard.py` (`check_amendments9`, `_frame9`, `_apply9`, `check_routing`, `landed`, `check_markers`); contracts 410b, 411 and 418; R8.22a's contract § Act STOP (the in-ticket confirmation precedent).
- **Open stack CI** (`gh pr view 529`, 2026-12-29T14:2xZ, read-only): PR #529 (R9.15) OPEN at head `808164f9`; cargo-deny, gitleaks and ubuntu pass; **macos-latest FAILURE** (run 52523695928): `test-check-site: FAIL — seeded first-pass fixture tree: expected pass, got rc=1: check-site: FAIL [budgets] phase-2/fp/trial/fp-kappa-pi/index.html: page class over budget (12289 gz > 12288)`. The prior head `776ba526` passed all four (run 52516025366, R9.15's recorded read); `808164f9` touched only `docs/build/`. Not this insert's scope; reported to the coordinator. The new row's CI mode is records.

## The binding the unchanged code imposes

`gap_dx1 results` passes the readout, the flag list and the window to `review_gate` (`gap_dx1_records.rs` ~l.433), which refuses unless (in order): the readout's first line reads `# <id> readout…` with a one-token id; its first `Status:` line reads `DONE`; the text after its first `\n## Signature` has a line beginning `Operator decision (verbatim` and one beginning `Signed by: the operator`; that text's line beginning `Form of the ruling: ` starts `mass ruling.` and carries, by first occurrence, ``Disposition `<cleared|confirmed>` ``, `for all <n>` and ``sha256 `<64 hex>` ``; the cited sha256 equals the given flag list's file sha256; the flag list's schema is `hh-gap-dx-integrity-flags/1`; its `window.sha256` equals the given window's file sha256; `n` equals its `flags[]` length. It then emits one `{slot_ref, disposition}` per flag.

So R9.15's two refusals follow from the bytes: HUMAN-H34 cites `51669f9c…`, which names `9e3a2167…`, and a re-settled copy is another file. Re-binding needs three new files, not one: (a) the copy; (b) a flag list whose `window.sha256` is the copy's; (c) a readout in that grammar citing (b)'s sha256. HUMAN-H34.md cannot be (c): it is signed and append-only, and its form line cites `51669f9c…`. The operator's one-question confirmation therefore lands as a readout-shaped record, (c), whose Signature carries HUMAN-H34's disposition unchanged and cites (b). With no code change, the expected outcome-blind refusals are, verbatim from the code: copy + sealed list + HUMAN-H34 → `gap_dx1: the flag list is not the sealed window's`; copy + re-bound list + HUMAN-H34 → `gap_dx1: HUMAN-H34 reviewed another flag list (sha256 51669f9c1c9206c0ab801a9d5afebc32706c2dc05e0719f64ae57454818715dd)`; copy + re-bound list + the PENDING confirmation → `gap_dx1: R9.16 does not read Status: DONE`. `review_gate` runs before `results`, so none of the three computes an outcome.

**A template trap.** `templates/READOUT.md` pre-writes a `## Signature` heading with commented placeholder lines beginning `Operator decision (verbatim` and `Signed by: the operator`. A draft built from it would satisfy `review_gate`'s line search once its `Status:` read DONE. Contract 410c rule 5 forbids the heading and every placeholder until the coordinator appends the real block.

**Facts from committed records** (re-verified by the row): the flag list has 70 distinct `slot_ref`s, 35 per arm, each a `finals[]` slot of the window; `review_required` is empty; 84 scanned. The eight corrected attempts (`gdx1-A-hf-model-inference-r1-a1` … `-r8-a1`) all carry `pass: null` and `doc.outcome.pass: null` with `oracle_failure` / `verifier_unavailable:bootstrap:egress_denied`, so the copy differs in exactly 32 leaves. Seven of the eight slots (`-r2` … `-r8`) are flagged, as non-passes in both windows, and HUMAN-H34's `cleared` carries to them unchanged; `-r1` is scanned and not flagged. The window is written with sorted keys, one-space indent, ASCII escapes and no trailing newline; the flag list as canonical compact JSON with one newline (both round-trip byte-exactly under Python's `json.dumps` in those forms). `git log 9d583e25..HEAD` is empty for `gap_dx1_records.rs`, `bin/gap_dx1.rs` and `fp_w4x.rs` (the disposition reader).

## Ruling → rows map

| Ruling | Rows | What the row does with it |
|---|---|---|
| Item 1, accept the list as found | 418 (dated note); 411 (dated note) | GATE-G54 item 1 names the g49 correction, the smoke1 correction and the DF-R9.15-1 limit; R9.7's drafts read them verbatim |
| Item 2, re-bind H34 to the corrected copy | 410c R9.16; 411 `Depends on` + note; 418 note | the copy, the re-bound list and the confirmation record; the one-question STOP; the unchanged fold into an addendum; R9.7 reads the addendum; GATE-G54 carries it |

## Partition: one row, two stages, one STOP

| Row | File | Scope | Size | CI | Depends on |
|---|---|---|---|---|---|
| 410c | `410c_R9.16__dx1-h34-rebind-posthoc.md` | commit 1: the copy, the re-bound list, the PENDING confirmation record, v1–v4; STOP; stage 2: the unchanged fold, commit 2: the addendum | S (0 source lines expected; 80–150K tokens) | records | R9.15 |

R9.16 is the next Round-9 id (R9.1–R9.15 are taken); 410c keeps lexical order equal to chain order between 410b and 411. Not split: the copy, the re-bound list, the confirmation record and the fold share one decision (what the confirmation binds), and the STOP is the natural seam if a split is ever needed.

## The confirmation form: the ticket's own STOP, not a HUMAN row

**Chosen:** an in-ticket Confirmation STOP. The worker pushes commit 1, sets `blockedOn` with the re-bound list's sha256 and stops. The coordinator asks the one question, records the words in a GATE DECISIONS `confirmation` row (item cell `R9.16 H34 re-bind confirmation`, never a bare id), appends the `## Signature` block to the confirmation record (the operator's words, the proposed form line verbatim, `Signed by: the operator. Recorded by …, which does not sign.`), flips its `Status:` to DONE or DECLINED and clears `blockedOn`. The row then resumes.

**Why it is the lighter form the guard and manifest accept:**
1. A HUMAN row cannot sit inside a ticket. The fold must follow the confirmation, so the HUMAN form needs a second ticket after the marker: three rows (ticket, `HUMAN-H38`, ticket), two PRs and two bootstraps for one confirmation. That is the over-factoring cost (b) of the skill's objective, with no decision the rows would not share.
2. The guard routes the one row unchanged. `check_routing` routes the first unlanded row by the manifest, BUILD_INDEX and the contract's `Depends on`, and reads `blockedOn` only for the key's presence. The route is `DISPATCH — R9.16` at dispatch, at the STOP and at resume (this insert's run: PASS, `DISPATCH — R9.16`). A HUMAN row would add the Round-9 marker fields (`Owner`, a trigger, `## Exit criterion`, `Withheld until done`), a new HUMAN id and a readout-landing rule, with a HOLD in the chain.
3. The ruling calls the confirmation a dated decision recorded verbatim, not a review of content. A `confirmation` row is the BM-GATE-05 kind for that, and R8.22a § Act STOP is the precedent: stop after a pushed commit, the coordinator records a `confirmation` row, then resume.
4. Nothing an operator must do outside the conversation is involved: no account, procurement or outreach, the HUMAN row's purpose.

**What the HUMAN form would have bought:** the signed record would sit in `docs/build/readouts/HUMAN-H38.md`, the layout's home for operator-signed readouts, and the guard would show a HOLD. Here the confirmation record sits under `docs/build/reports/` as a ticket record, readout-shaped only because the unchanged `review_gate` parses that grammar. Keeping it out of `readouts/` also keeps it out of the guard's signature-reuse scan and the layout's readout naming (`{GATE-G<k>, GATE-ACCEPT, HUMAN-H<k>}.md`). Its heading id is the row's own id `R9.16`; the fold writes that id only into a frozen record's `freeze.gate`, and this fold runs unfrozen.

**Who writes the Signature:** the coordinator, never the worker (BM-GATE-07: no agent enters a signature for the operator; the layout gives readout Signatures to the recorder, with the operator's words only; HUMAN-H34's own Signature was recorded that way). The worker verifies it on resume.

**Outcome-blind confirmation (a rule the plan adds):** before the confirmation row exists, the only `gap_dx1` invocations are v1–v4, which reproduce the frozen records or refuse before `results` runs. The confirmation request carries no post hoc value, so the operator confirms the record, not the result it will produce.

## Is a committed corrected window copy needed? Yes

The fold reads `<repo>/<path>` and pins each input by its file sha256, so in principle it could run on a scratch copy, as R9.15's did. The copy is committed all the same, because three committed things name its sha256: the re-bound list's `window.sha256`, the operator's confirmation (through the re-bound list's sha256) and the addendum's pins. A scratch-only copy would leave committed pins that no one can re-check from the tree. It is derived from committed records only (the sealed window and R9.15's `corrections[]`; contract rule 2), keeps the sealed window's serialization so `diff` shows only the changed lines, carries an in-band `post_hoc_copy` label, and is about 156 KB. The sealed window stays byte-unchanged and of record.

## The fold, its invocation and checks

R9.15's invocation shape, `gap_dx1 results <scratch-repo> <window> <flags> <readout> - <out>` (unfrozen, no disclosures argument), over the copy, the re-bound list and the signed confirmation record. The scratch repository holds byte copies (`cmp`-equal) of the inputs manifest, the `FOLD_INPUTS` records (`prereg epoch_5 w4_outcomes external`), both windows, both flag lists, HUMAN-H34.md, the disclosures record and the confirmation record at their repository paths. The fold writes `<repo>/<out>` relative to the repository, so the scratch repository (not the worktree) is required. Checks: v1 (sealed window, sealed list, HUMAN-H34, frozen-at 2026-12-22T16:29:38Z → `fd2e60cb…`; with disclosures → `c125122e…`) at both stages; v2–v4 refusals at stage 1; the post hoc fold twice, byte-identical. A refusal is recorded verbatim as `n/a{<refusal>}` and never worked around. The output is embedded in the addendum, not committed as a second `hh-gap-dx-results/1` file. That follows R9.15's rule that the post hoc output lives only inside the correction record, under the post hoc label.

## Shared decisions (amendments record lines 23–25)

Authority `{insert: R9.16, plan_extension: 2026-12-29}`, the form ADR-0510 and the 2026-12-28 F-18 fold-back use for a planner's decisions. Dated 2026-12-29T14:25:21Z, chained from line 22.

| Line | Owner | Rows | Decision |
|---|---|---|---|
| 23 | R9.16 | R9.16, R9.7, GATE-G54 | the addendum schema `hh-gap-dx-correction-addendum/1` beside R9.15's unchanged correction record (label, `addendum_to`, result of record verbatim, post hoc value or `n/a{…}` or `not_computed{rebind_declined}`, the fold output embedded with its sha256, pins) |
| 24 | R9.16 | R9.16, R9.7 | the three re-bind inputs (the copy, the re-bound list, the readout-shaped confirmation record), reached by R9.7 only through the addendum's pins, never as site inputs |
| 25 | R9.7 | R9.7, R9.16, R9.11 | the addendum as a site input beside R9.15's correction record for the correction sentence; R9.7 fixes the binding, R9.11 lands `inputs.json` after GATE-G54 |

## Dated notes

- **411 R9.7** (not executed; `Depends on` gains R9.16 in its header, the 2026-12-28 precedent for 418, plus `> Amended 2026-12-29`): R9.7 runs after R9.16 closes, whatever the addendum's value. Its correction sentence reads the addendum and states the post hoc value verbatim with its label beside `dx.inconclusive@1`; it carries no number when the value is `n/a{…}` or `not_computed{…}`. Its `affected_published` clause is applied to smoke1's correction, and DF-R9.15-1's "Disclosed limit (verbatim)" text is carried unedited. The external draft and GATE-G54 item 1 carry the addendum, the smoke1 correction and the limit.
- **418 GATE-G54** (`> Amended 2026-12-29`): item 1's batch names R9.15's g49 correction (with the amendment record and ADR-0515), R9.16's addendum (the post hoc result), the smoke1 correction (joining by this note, as the operator's row directs) and the DF-R9.15-1 limit, each authorized or refused per record; R9.7 appends the pins; items 2–5 stand.

## Coverage before and after

The frozen register is unchanged (the guard pins its bytes). Effective register `coverage9`: ids 13, DF rows 15, deferred 15, all unchanged; `shared_decisions_added` 7 → 10; `amendments9` 22 → 25. No id appended, no `## Spec amendments applied` line (the launch spec's text does not change), no DF row opened or closed. Active Round-9 rows 26 → 27.

## Guard and validator

- Validator `check-build-memory.sh .`: 0 violations (75 warnings), before and after; `--staged` history mode before the commit: 0 violations (272 changed protected lines judged); range mode over `808164f9..HEAD` runs after the commit and is reported to the coordinator.
- Guard (`TMPDIR` scratch): before `verdict PASS`, `route: DISPATCH — R9.7`; after `verdict PASS`, `route: DISPATCH — R9.16`, amendments 25, the six retracted lines noted as before. `nextTicket` → R9.16 and `blockedOn` → `(none)` were written only after the guard read `DISPATCH — R9.16`.
- Constraints that shaped the writes: the `{insert, plan_extension}` authority needs a `## Plan extensions` line dated 2026-12-29 naming `R9.16` in backticks, registered in the same commit; `nextTicket` must equal the first unlanded active row; a GATE DECISIONS item cell is the guard's key, hence the non-bare item cell for the confirmation row.

## Disk

Planning wrote text only; free space 35 GiB at the start. The row builds two binaries bins-only into one scratch target per stage: start at 20 GiB or more, stop at 18 GiB, floor 15 GiB, removal by exact path before the STOP and at close. B was about 0.77 GiB for R9.15's wider `--bins` build.

## Open questions for the reviewer (not pre-answered)

1. **`attempts[]` in the copy** stays as sealed: the fold reads `finals[]`, and R9.15's scratch copy changed only the four `finals[]` fields. Updating `attempts[].stop_facts` too would make the copy self-consistent but would depart from the copy R9.15 described. Which is right?
2. **In-band labels** (`post_hoc_copy` in the copy, `rebind` in the re-bound list) are extra members the fold ignores (`results` reads named paths; `review_gate` reads schema, `window.sha256` and `flags`). Do they create a risk for any other reader, or would filename-and-note labels alone be better?
3. **The confirmation record's home and heading:** it is under `reports/` with heading `# R9.16 readout — …`, not a `readouts/HUMAN-H38.md`. Is a readout-shaped ticket record acceptable, or is the HUMAN form worth its two extra rows?
4. **Signature writer:** the coordinator appends the Signature and flips `Status:`. R8.22a had the worker append its act-confirmation line on resume, checked against the GATE DECISIONS row. Is the coordinator form right here, given that `review_gate` reads `Signed by: the operator`?
5. **No disclosures argument** in the post hoc fold (R9.15's shape). The frozen record was published in its disclosed form (`c125122e…`). Should the post hoc fold also run with the disclosures record, for parity in R9.7's draft?
6. **No operator look at the post hoc value before R9.7.** The value goes into R9.7's drafts and is authorized per record at GATE-G54. The operator's words did not ask for another stop. Is that the intent?
7. **The seven flagged corrected slots:** HUMAN-H34 ruled on answer-scan signals, outcome-blind, and those signals are unchanged; only `pass` moves, from null to false. Carrying `cleared` is one to one by slot. Does the reviewer agree that this is "dispositions unchanged" and not a new ruling?
8. **Rebuilding at stage 2** rather than keeping the scratch target across the STOP (no scratch survives a stop of unknown length). Is the cost worth it?
9. **PR #529's red macOS check** at `808164f9` (a fixture page 1 byte over its gzip budget): should R9.16 wait for it to be resolved, or is it independent? The coordinator owns it.

## Phase-4 review dispositions (2026-12-29)

Review: `~/hh-launch/drafts/insert-h34-rebind-review.md` (operator-local, not committed; fresh context, xhigh), over `d2141a67`. 15 findings: 1 blocker, 3 major, 6 minor, 5 nit. Verdict: accept with fixes. The operator ruled on F-01 at LEDGER GATE DECISIONS 2026-12-29T15:30:02Z ("Re-bind, carrying all 70 'cleared' (Recommended)", operator verbatim), recorded by the coordinator at `4b099463`. Every other finding is applied as the reviewer proposed; none conflicts with a recorded decision. Contract 410c is revised in place (not executed); 411 takes a second dated note; 418 and amendments lines 23–25 are unchanged (the contract is the shape's source; line 23 and 24 still describe it).

| Finding | Disposition |
|---|---|
| F-01 blocker | Ruled at 15:30:02Z; R9.16 proceeds. 410c cites the row (header, Goal, sources). Rule 3 names the seven corrected flagged slots (`gdx1-A-hf-model-inference-r2` … `-r8`), records the 39/24/7 split, checks their `flags[]` and `records[]` entries canonical-equal, and stops on any other set. Rule 4 adds `rebind.corrected_flagged` (the seven, the split, the effect). Rule 5's Evidence and agent-drafted block state the split, the outcome-blind basis, the effect, the corrected background and the mass-ruling-only choice; the form line names the seven after its three first-occurrence fields. The question carries the disclosure in its own text and offers exactly "Carry all 70 cleared (Recommended)" or "Decline"; a per-slot ruling is a stop (code change). Background note below. |
| F-02 major | Applied. "Outcome-blind" is replaced by "no post hoc value is computed before the confirmation" (deliverable 2, AC-3, rule 5); the question says the value is derivable but not computed; the addendum's `post_hoc_basis` says the result is post hoc on two counts; the record, the reader note and R9.7's sentence never call the confirmation outcome-blind (411 note). This record's § Confirmation form paragraph "Outcome-blind confirmation (a rule the plan adds)" is superseded by this row: what holds is only that no value is computed before the confirmation. |
| F-03 major | Applied. Resume checks 2–6 added (received UTC after the `blockedOn` commit; words equal a recorded label; `verbatim_sha256` recomputes and differs from `034c490c…` and every earlier quote; the `covers` prefix equals the block's hash; `Status:` matches the words). The § Confirmation form sentence presenting the record's absence from the signature-reuse scan as a benefit is withdrawn: it is a compensated loss, covered by those checks. |
| F-04 major | Applied. On "Decline" the Signature carries `Form of the ruling: none (declined).`, never a `mass ruling.` line. |
| F-05 minor | Applied. v5 (a scratch PENDING copy flipped to `DONE`, with the sealed list → `gap_dx1: R9.16 carries no operator Signature`) and a check that `\n## Signature` occurs nowhere in the commit-1 file. |
| F-06 minor | Applied. The stop list gains: an answer that is neither label; two post hoc runs not byte-identical; exit 0 with `pins.{window, scan, review}` not naming the three committed files; `hh-secret-scan` non-zero. |
| F-07 minor | Applied. Every `<out>` is a fixed scratch path (`scratch/r9.16-<check>.json`); `realpath(<repo>)` is checked not to be the worktree before every invocation; deliverable 5's frozen-sha check runs after every invocation. |
| F-08 minor | Applied (OQ1). `attempts[]` and `delta_e_refusal` stay as sealed; `post_hoc_copy.unchanged_members` names them with the reason "fold input only; not a self-consistent window record"; only `gap_dx1 results` may read the copy. |
| F-09 minor | Applied (OQ5). Deliverable 3 says why there is no disclosures argument; the addendum pins the disclosures record (`3eb06562…`) and names `request_fingerprint_not_supplied` and `archive_scope` as still describing the window and `freeze_order` as not. |
| F-10 minor | Applied by the second dated note on 411: AC-4's label mutation covers the addendum; R9.15's `n/a{…}` is presented as its refusal under the sealed list, never a competing result. |
| F-11 nit | Applied. `fold_output_label` "the fold's output, embedded; not a results record"; the reader note says so; R9.7 reads only `post_hoc_result.{value, reasons}`. No new file. |
| F-12 nit | Applied. `rebind.dispositions` kept, labelled informational, checked equal to `review_gate`'s rows (and the fold output's `integrity` 70/70/0). |
| F-13 nit | Confirmed: 14:24:21Z, 14:25:21Z and 14:26:21Z are each the printed output of a separate `date -u +%FT%TZ` call made just before the write it stamps (BM-CLOCK-01); the 60 s spacing is coincidence. |
| F-14 nit | Applied. The flag analysis `851fe7a6…` joins deliverable 5; `post_hoc_copy` and `rebind` are ASCII-only. |
| F-15 nit | No change: this record carries 9 open questions; the brief's count of 7 was the report's selection. All 9 are answered below. |

**Answers to the open questions, adopted:** (1) keep `attempts[]` as sealed, with `unchanged_members` (F-08). (2) Keep the in-band labels, plus F-08's and F-12's. (3) Keep the readout-shaped record under `reports/`, compensated by F-03's checks; the validator's history mode protects `readouts/*`, not `reports/*.md`, so the coordinator's `Status:` flip and Signature append on a `reports/` file added earlier in the same PR are not judged as edits of a protected record (layout.md § History mode). (4) The coordinator writes the Signature; the worker verifies it (resume checks 1–8). (5) No disclosures argument (F-09). (6) No extra stop; the coordinator reports the value at R9.16's close as information, not a question (410c Notes). (7) Per slot the dispositions are unchanged and no new ruling is made, but their effect changes on seven slots; F-01 makes the confirmation informed. (8) Rebuild at stage 2, recording the `gap_dx1` binary sha256 at both stages. (9) Independent for dispatch; R9.16's PR stacks on #529 and merges only after it, and a #529 fix commit is merged forward, never rebased (410c Notes).

**Dated note (F-01 d), 2026-12-29.** The background the operator received with the 14:03:06Z question, as the review quotes it, was true but incomplete: "Only the 8 reward-0 arm-A slots changed" and "The flagged passes H34 ruled on are byte-identical" (true of the 39 flagged passes). It omitted that 7 of HUMAN-H34's 70 `cleared` dispositions sit on corrected slots, where they move from no effect to deciding the arm-A `hf-model-inference` cell. The coordinator corrected it before the operator's 15:30:02Z ruling. The row's consequence cell records it: "H34 cleared all 70 flagged slots whatever their outcome (39 passes, 24 fails, 7 nulls); the 7 nulls are gdx1-A-hf-model-inference-r2 to r8, which the correction makes graded fails, so their carried cleared rulings now settle the unresolved cell". The coordinator also told the operator that a per-slot ruling needs a code change and that no post hoc value has been computed. This record's "Facts from committed records" paragraph named the seven but did not carry them into the question; the fold-back does.

## Change log

- 2026-12-29T14:26:21Z — insert written: row 410c R9.16 (contract), manifest chain row, `### Round 9 decomposition decisions` bullet and `## Plan extensions` line (2026-12-29T14:24:21Z), dated notes on 411 and 418, amendments lines 23–25 (2026-12-29T14:25:21Z), LEDGER `nextTicket: R9.16`, `blockedOn: (none)`, PHASE LOG bullet (2026-12-29T14:32:07Z), `updatedAt` 2026-12-29T14:32:27Z. Phase-4 review pending.
- 2026-12-29T15:34:39Z — Phase-4 fold-back (same planner, claude-opus-5-5, xhigh) over `4b099463`: 15 findings dispositioned in `## Phase-4 review dispositions (2026-12-29)`; F-01 as ruled at 2026-12-29T15:30:02Z; contract 410c revised in place; second dated note on 411. Superseded here, not rewritten: § Confirmation form's "Outcome-blind confirmation" paragraph (F-02) and its signature-reuse "benefit" sentence (F-03); § The fold's "v1–v4" now reads v1–v5 (F-05).
