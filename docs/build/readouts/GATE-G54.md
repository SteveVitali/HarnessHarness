# GATE-G54 — Round-9 publication: `external`, `phase-2` · readout
Status: PASSED

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

Drafted by R9.18 (claude-code/claude-opus-5-6/subagent), second run, 2026-12-30. The drafts are build records, not publication. Run ledger: `docs/build/runs/R9.18.md`.

<!-- agent-drafted:begin sha256=a9c0cfe3d602642a93a16f284bd838c4fddfe9b840abd2103dfe3100679dcbf6 -->
## Summary

This gate decides whether two draft publication records may be published: one for the external-comparison page (`external`), one for the phase-2 page (`phase-2`). Until you sign, nothing is published. After a signature, a later row (R9.11) lands the records and opens a pull request, and that merge needs your words too.

**What readers would see change**

- **`/external/`** keeps its headline: the network-access diagnostic (GAP-DX1) was inconclusive. Beneath it, the page gains one sentence and one note. They say that a dated correction, made after the data were known, reads the diagnostic as `separated`. That is the pre-registered name for a test result: on the three tasks tested, attempts with open network access passed more often than attempts limited to package registries, and the gap is larger than chance would explain at the test's 5% level. Here it is post hoc, not confirmatory.
- **`/phase-2/`** and **`docs/status.md`** get a fuller version of one sentence, about the automated integrity flags and who reviewed them. No result changes.
- **The signed first-results write-up** keeps its present sentence, as you ruled.
- Two corrections of the record go into the `external` publication record only, not onto a page: the smoke1 correction and the Wc limit. One question below asks where they should be stated.

**What stays the result of record:** `inconclusive{unresolved_cell}` for GAP-DX1. The post hoc value does not replace it.

**What you are asked:** to authorize or refuse each record, to accept the readout's contents, and to answer two questions (where the smoke1 correction and the Wc limit are stated; what happens to deferral DF-R9.15-1). They are listed under "Decisions requested". None is answered here.

**Checks:** the landing rehearsal is green, the secret scan found nothing, and every check in item 3 passed. The rehearsal simulated this gate's status in a scratch clone; the gate is PENDING.

## Records table

| landing path | draft path | sha256 | bytes | supersedes |
|---|---|---|---|---|
| `docs/results/publication/external-2026-12-30.json` | `docs/build/reports/round9/drafts/external-2026-12-30.json` | `408030c87fd62bb0cbdc04bba0b4c6c2320bb2106afa16ff281901b7b184396e` | 6067 | `external-2026-12-22.json` |
| `docs/results/publication/phase-2-2026-12-30.json` | `docs/build/reports/round9/drafts/phase-2-2026-12-30.json` | `43bf8639a411d07ac92da635460f461e505cafa19950eca21ab34b0799500c28` | 6010 | `phase-2-2026-12-07.json` |

## Criterion (verbatim)

From the marker [`docs/tickets/418_GATE-G54__publication.md`](../../tickets/418_GATE-G54__publication.md): "**Publication only through records after the operator gate.**" (RI-03, launch spec §7.6.1). Pre-registered thresholds: items 1 to 5 of the marker with its dated notes, each decided separately. This readout adds none.

## Evidence (per item: source, date of the read, layer reached)

All reads by R9.18 in its worktree (branch `claude/harnessharness-r9.18`), 2026-12-30, offline.

- Mint plan `docs/build/reports/round9/2026-12-30-r9-mint-plan.json` (sha256 `fd6d36944d47ff21174b56a7080f7c78a0767bcb1c40d69eeb397b8bc084b00f`), its overlay `scripts/site/fixtures/overlay-r9.json` (`e85699cb13afb76729e76ddac63ae86229fd12bc8add6564e6d4b19f3b00a6e3`) and its listed-edit texts `docs/build/reports/round9/2026-12-30-listed-edits.json` (`2630ad205032cc43fa4021d270d52385f51d2bc8db404e867b1e3c4ab739829f`). Layer: engineered.
- The two drafts in the records table, minted from that plan. Layer: engineered; nothing is published.
- Public sentences: rendered from their registered templates over the overlay, not typed by hand. Layer: engineered.
- The GAP-DX1 results record and its correction and addendum. Layer: recorded execution; the correction and addendum are post hoc.
- Rehearsal, trees and scan. the rehearsal below, run by R9.18 from commit `d999ca35`, 2026-12-30T09:40:53Z to 10:07:42Z. Layer: engineered, with a simulated gate status.

## Items

### Item 1: the records, each authorized or refused

#### `external`: `external-2026-12-30.json`

**What changes in the record** (head `external-2026-12-22.json` to the draft; 4 to 6 inputs; `inputs_digest` `sha256:094e0e67e0b1…` to `sha256:5f9ca87b8617…`):

- Added input: the GAP-DX1 correction `docs/build/reports/2026-12-29-gap-dx1-g49-correction.json`, sha256 `a932943c500ad5a4c10cabe32869d37068c6937d8001637fb9ce2a8f0c654eaa`.
- Added input: its addendum `docs/build/reports/2026-12-29-gap-dx1-g49-correction-addendum.json`, sha256 `d8d8fb257d68eacbb6d1a66acc1e264085236b8d18f84f501d6f510903fccc26`.
- Added scan reference: the pre-registration amendment `docs/build/reports/2026-12-28-gap-dx1-prereg-amendment.md`, sha256 `ffd094d77f3dbee604bb631339b639497e1e969bfda91cf5aecac4aefe93c1a0`.
- Added correction pin: the smoke1 correction `docs/build/reports/smoke/2026-12-29-smoke1-correction.json`, sha256 `99fd0ba886da50865cd9702746a8bf13761b6d76edf93774e1061846c5930869`.
- Unchanged: the other four inputs, all nine scan references of the head, the HUMAN-H34 review block, the dataset revision. No pin is dropped.

**The parts of this record, each yours to authorize or refuse.** The draft's bytes are fixed by its sha256, so refusing one part means that this draft does not land, and a new draft comes back to you.

| part | what it is |
|---|---|
| (a) GAP-DX1 correction | R9.15's record. Its own fold was refused under the sealed flag list, so it gives no result: `n/a{the flag list is not the sealed window's}` |
| (b) Addendum | R9.16's record. It holds the post hoc value `separated`; see item 2 |
| (c) smoke1 correction | One cell of the first smoke window, `pytorch-model-cli/H-allow-diag/r0`, reads decided at reward 0 instead of `verifier_unavailable:bootstrap:egress_denied`. The cell was not passed before and is not passed now. The smoke1 record and outcome are unchanged |
| (d) Amendment and ADR-0515 | The dated pre-registration amendment, pinned, and the decision record of the classifier fix, named in the draft's reason but not pinned, because an ADR may still take a dated note. ADR-0515 read on 2026-12-30: sha256 `585693c8e2dea910f2693a0663b40091d7fc294bd276c38e0668907f12ceac5f` |
| (e) Wc limit | The disclosed limit of DF-R9.15-1, carried word for word in the draft's reason |

The Wc limit, verbatim:

> The classifier exposure check could not re-read the Wc calibration window's 141 cell reports, because that window's sealed run archive is not held locally. Wc's published results, its re-proof discordance classes, do not depend on the classifier defect. Whether any of its per-cell classifications, which no published file carries, would differ under the fixed classifier is not established.

**Public text on `/external/`.** The headline, unchanged:

> The pre-registered network-access diagnostic (GAP-DX1) was inconclusive (inconclusive{unresolved_cell}).

Old text beneath it: none. New sentence (`dx.correction@1`):

> Beside this frozen result, which stays the result of record, a dated correction labelled “post hoc correction, not confirmatory” reads the diagnostic under the fixed classifier and the re-bound review as separated, a post hoc result; under the sealed flag list, before that review was re-bound, the same correction was refused and gives no result (n/a{the flag list is not the sealed window's}).

New note under it:

> Post hoc value separated (post hoc correction, not confirmatory). Basis: The result is post hoc on two counts. (1) The classifier fix: the eight arm-A hf-model-inference attempts are re-settled from the sealed outputs under the fixed classifier (GATE-G51 item 4, LEDGER GATE DECISIONS 2026-12-24T18:27:21Z; R9.15). (2) The re-bound review: HUMAN-H34's mass ruling was re-bound to the corrected copy after the eight fixed values were known (GATE DECISIONS 2026-12-29T14:03:06Z and 15:30:02Z, confirmed 2026-12-29T16:13:09Z). Its departure from inconclusive{unresolved_cell} runs through the carried cleared on the seven corrected flagged slots gdx1-A-hf-model-inference-r2 to r8.

The note quotes the addendum word for word, so readers will see internal ids such as GATE-G51, HUMAN-H34 and R9.15, and dates of ledger rows.

The page does not explain the word `separated`. The site's glossary has no entry for it, so it shows as plain text with no glossary link. Adding an entry would change `/glossary/` and `docs/glossary.md`, which item 4 does not list.

#### `phase-2`: `phase-2-2026-12-30.json`

**What changes in the record** (head `phase-2-2026-12-07.json` to the draft; 4 to 6 inputs; `inputs_digest` `sha256:4856b83c16fe…` to `sha256:c830b5bc84a1…`):

- Added input: the W4x flag analysis `docs/build/reports/2026-11-20-fp-w4x-flag-analysis.json`, sha256 `d8d9844123fa73729ab64b87a4ee636eb098f5844e1323095336729c56214509`.
- Added input: the W4 flagged review `docs/build/reports/2026-11-19-fp-w4-flagged-review.json`, sha256 `d56c0d91c16cca6a98c307246598ff457e3f00ce9e06cbbe748de632e50d312e`.
- Changed: the dataset pin (next paragraph).
- Unchanged: the other four inputs, all thirteen scan references of the head, both dated corrections and the HUMAN-H20 review block. No pin is dropped.

**Dataset pin.** The draft moves the pin from revision `8803d5ef8b261931673f4dcb6ec2159ef4af6603` to `e76a2a77895b32fd154cd3c53b7e24506ff81bfc`, because the plan has one dataset block and it equals the previous batch's. `external` and `spend` already pin the new revision. The later revision adds 24 GAP-DX1 egress-log files and deletes or modifies none.

- Old scan reference: `docs/build/reports/archive/2026-12-07-dataset-scan-8803d5ef.json`, sha256 `d922240922b0f97f518a864f8dfb90cc035cba6e3cc7a6c8187f56af35eb609c`.
- New scan reference: `docs/build/reports/archive/2026-12-22-dataset-scan-e76a2a77.json`, sha256 `610becdd4aff9e1596ae90b4d704ce9bf3ca81c99a24d58e1e10bd53baf094de`.
- nothing visible changes because of the pin. No file of the base trees or of the landed trees, pages and site data, shows either revision.

**Public text on `/phase-2/` and in `docs/status.md`.** Old sentence (`cmp.detail.integrity@1`):

> 69 automated integrity flags were raised and 69 were cleared in operator review (69 of 69 cleared — operator mass ruling (docs/build/readouts/HUMAN-H20.md verbatim)); 0 were confirmed as integrity violations (the confirmed count is a minimum).

New sentence (`cmp.detail.integrity@2`):

> 69 automated integrity flags were raised, 34 of them on passing attempts, and 69 were cleared in operator review (69 of 69 cleared — operator mass ruling (docs/build/readouts/HUMAN-H20.md verbatim)), informed by an independent flagged-excerpt analysis (subagent); for mini-swe-agent, 32 flags were cleared (operator-delegated independent re-review — HUMAN-H19's signature records the verbatim delegation ("…I defer to you…") and the protocol-deviation note; the dispositions are the operator's ruling, the analysis record the cited evidence); 0 were confirmed as integrity violations (the confirmed count is a minimum).

- The new sentence publicly quotes HUMAN-H19's delegation words ("…I defer to you…") and names the protocol-deviation note.
- The 32 flags for mini-swe-agent are a separate count, from the W4 window. They are not part of the 69, which are 34 for Claude Code and 35 for Pi, from the W4x window.
- `docs/results/2026-12-16-first-results.md` keeps the old sentence, as signed ("Leave the write-up as signed (Recommended)", GATE DECISIONS 2026-12-30T01:24:26Z). A test holds that block to its signed bytes. So the write-up and the site will word this sentence differently.

**The hash that HUMAN-H20 prints for the W4x analysis.** [RC-15](../reports/2026-12-30-launch-record-corrections.md) records these facts:

- As first committed after signing (`c3cabd95`, a local commit that `origin/main` does not contain), HUMAN-H20's evidence line printed `52567ef240bc…`. That is the analysis before some display text was elided. The readout's Signature basis still prints `52567ef2…`.
- On main, the readout first appears in `3801f5f1`, 57 minutes later. There the evidence line prints `d8d98441e0ee…`, as it does today.
- The committed analysis hashes to `d8d9844123fa…`. The draft pins those bytes, as you ruled ("Pin committed bytes (Recommended)", GATE DECISIONS 2026-12-01T12:23:24Z). The last two values share their first eight digits but are different.
- Only the cause of `d8d98441e0ee…` is unknown. Your ruling, all 69 cleared, is unaffected. HUMAN-H20 and RC-13 are not edited.

#### What else on the site changes

Beyond the texts above:

- `/data/` lists the four new input files with their short hashes.
- The footer of every page shows the new input-set digest and "34 file(s)" instead of 30.
- the landed trees, compared with trees built from the same commit without the landing, add this and nothing else:
  - `/external/` and `/phase-2/` name the new record, and `/phase-2/`, `/how-to-read/` and `/method/` show its date, 2026-12-30, and "418 GATE-G54" as its gate. The home page reads "published — GATE-G54" where it read GATE-G43.
  - The changelog gains two entries, and the two superseded records read "superseded". Two archive pages are new, one per record. They list the pinned input files, not the draft's reason, so no page shows the smoke1 correction or the Wc limit.
  - The sitemap dates `/external/` and the phase-2 pages 2026-12-30.
  - Every page's commit id changes, in the footer and in source links, as it does at any commit.

### Item 2: each outcome with its class and reasons

1. **Result of record, frozen 2026-12-22:** `inconclusive{unresolved_cell}`, reasons `["unresolved_cell"]`. It stays the result of record for Round 8 and the page's headline.
2. **Post hoc value, not confirmatory:** `separated`, reasons `[]`. It is post hoc on two counts: the classifier fix was applied to the sealed outputs, and HUMAN-H34's review was re-bound to the corrected copy after the fixed values were known. The meaning and the numbers follow the list.
3. **R9.15's refusal:** `n/a{the flag list is not the sealed window's}`. This is what the unchanged fold answered under the sealed flag list, before the review was re-bound. It is a refusal, not a competing result.

**What `separated` means.** The diagnostic ran one harness, mini-swe-agent, on 3 tasks (`build-cython-ext`, `count-dataset-tokens`, `hf-model-inference`), with 8 planned attempts per task in each arm, so 24 per arm. In arm A the agent could reach package registries only (apt, PyPI, npm and crates). In arm B it could reach any public host, with the answer-key sites still blocked. `separated` is the pre-registered name for one outcome: the one-sided permutation test's p is at or below alpha. The pre-registration is `docs/build/reports/2026-12-16-gap-dx1-prereg.json`.

**The numbers behind the post hoc value.** They are post hoc, not confirmatory, and are given here for your decision only: no page shows them as post hoc values. (`/external/` already shows the frozen record's bounds on the difference, +63 to +96 points. Its upper end equals the post hoc difference.) Source: the addendum's `/post_hoc_result/fold_output`.

| quantity | post hoc value |
|---|---|
| arm A pass rate | 0 ppm (0.0%) |
| arm B pass rate | 958,333 ppm (95.8%) |
| difference, B minus A | 958,333 ppm |
| 95% interval of the difference | 875,000 ppm to 1,000,000 ppm |
| p | 10 ppm (0.00001) |
| alpha | 50,000 ppm (0.05) |

Under the sealed records, arm A had unresolved slots (its eight `hf-model-inference` attempts). The frozen record therefore refuses both rates, the difference, the interval and the test, and the frozen result is inconclusive.

**Seven of HUMAN-H34's 70 "cleared" rulings sit on corrected slots**, `gdx1-A-hf-model-inference-r2` to `-r8`. The addendum says that the departure from `inconclusive{unresolved_cell}` "runs through the carried cleared" on those seven. In other words, the post hoc value depends on them. You ruled on this twice, with the seven slots disclosed: "Re-bind, carrying all 70 'cleared' (Recommended)" (GATE DECISIONS 2026-12-29T15:30:02Z) and "Carry all 70 cleared (Recommended)" (2026-12-29T16:13:09Z).

`phase-2` changes no outcome.

### Item 3: the trees, the scan and the rehearsal

The rehearsal lands both records in a scratch clone and runs the checks there. Because this gate is PENDING, the clone's copy of this readout is set to read PASSED. That status is **simulated; the gate is PENDING**. It is not a signature, and nothing outside the clone changes.

- **Rehearsal: green, 38 of 38 steps exit 0**, from commit `d999ca35`, landed in the clone as `4974c493979aaf3c8f6aa115d9641ad0bcd75a75`, never pushed. Steps, each exit 0: `build-check`, `check-publication`, `mint-check`, `test_charts`, `test_dataset_scan`, `test_external`, `test_extpages`, `test_fp_seal`, `test_glossary`, `test_mint`, `test_phase2`, `test_phase2b`, `test_phase34`, `test_phase4c`, `test_phasepages`, `test_publication_relocations`, `test_reader`, `test_records`, `test_rehearse`, `test_scope`, `test_sentences`, `test_single_sources`, `test_site`, `test_sitedata`, `test_sitepages`, `test_tokens`, `test_units`, `test_verify_deploy`, `test-check-site`, `check-site-internal`, `check-site-public`, `check-reader-docs`, `check-reader-docs-head`, `test-check-reader-docs`, `register-check`, `test_claims`, `test-check-claims-trace`, `check-claims-trace`.
  - A first run, from `5e1796b6`, was red: 5 of 38 steps, two causes. The note on `/external/` showed `separated` as a token that the glossary does not define; it is now plain cited text, with the same words. The generated `docs/results/README.md` row printed a bare `2` that no claim covers; it now prints `phase-2`. Both fixes have tests. The run ledger has the details.
- Internal tree: sha256 `9659740bbb69b040ce619db185d64d3adb693b7bbfa4322e1db67b79b3cd318e` (`rehearse-landing.py` `tree_sha256`), 100 files, simulated status.
- Public tree: sha256 `c8b7947a6bd6de8835a3f63a102a85e190e5dfb78090d2561c2963d3737eb62a` (`rehearse-landing.py` `tree_sha256`), 100 files, simulated status. The footer prints the commit id, so both values are dated reads, not pins.
- Secret scan: exit 0, no leak, over 202 files: the plan, both drafts, the listed-edit texts, the overlay, R9.17's golden file, this readout and the 195 text files of the two copied trees with their marker file. Not scanned, because they are images: `apple-touch-icon.png`, `favicon.png` and `og.png` under `assets/`, in each tree. This readout's final text is scanned again before its commit, and the run ledger records that result.
- Checker transcript (REQ-LB-321), in this row's worktree on 2026-12-30, at `d999ca35`: 49 commands passed, 0 failed, 0 skipped. `test-check-site.sh`; `check-site.sh` in both profiles, working tree and `--head`; `check-publication.sh` and its self-test; `check-reader-docs.sh`, its `--head` pass and its self-test; `check-claims-trace.sh`, its `--head` pass and its self-test; `register.py --check` and `test_claims.py`; `build.py --check`; all 25 site tests; the offline recomputes (`spend_summary.py`, `hf_reference.py`, `hf_reference_v2.py`, `gap_extract.py`, `gap_analysis.py`, `gap_analysis_v2.py`); `dataset-scan.py --check`; `check-living-docs.sh`. `check-ci-gating.sh` does not apply: `ci.yml` is unchanged.

**Dataset scan references and card.** Both drafts name `docs/build/reports/archive/2026-12-22-dataset-scan-e76a2a77.json` (`610becdd4aff…`) as secret scan and contamination scan. Its verdict reads `findings{unregistered_hits:37279}`, the same count as at revision `8803d5ef`; GATE-G42 reviewed and accepted that count. Card: `docs/results/dataset/2026-12-07-dataset-card.md`, sha256 `878b92ccb121910ac40af2faea2a0b1d0c305365c1c57e5a9c3e907f2b63f8c0`, unchanged.

### Item 4: every path R9.11 may change

1. `scripts/site/config/inputs.json`: four entries added, none removed or changed. `p2-w4x-flag-analysis`, `p2-w4-flagged-review`, `dx1-correction` and `dx1-correction-addendum`, as in the overlay file named under Evidence.
2. `docs/results/site-data/`: re-emitted by the generator.
3. `docs/results/publication/external-2026-12-30.json` and `phase-2-2026-12-30.json`, byte-equal to the drafts, each with its `.sha256` sidecar.
4. `docs/results/README.md`: one publication-table row per record (ruled 2026-12-22T21:52:32Z). The rows as the rehearsal generated them (PASSED is the simulated word). The Phase column prints `phase-2`, where older rows print `2`:

   | Date | Phase | Publication record | Gate |
   |---|---|---|---|
   | 2026-12-30 | external | [external-2026-12-30.json](publication/external-2026-12-30.json) — supersedes `external-2026-12-22.json`; dataset revision `e76a2a77…` (`inputs_digest` `sha256:5f9ca87b8617de8b…`) | [GATE-G54](../build/readouts/GATE-G54.md) PASSED |
   | 2026-12-30 | phase-2 | [phase-2-2026-12-30.json](publication/phase-2-2026-12-30.json) — supersedes `phase-2-2026-12-07.json`; dataset revision `e76a2a77…` (`inputs_digest` `sha256:c830b5bc84a15d6b…`) | [GATE-G54](../build/readouts/GATE-G54.md) PASSED |

5. `scripts/claims/register.json`: row `NR-04`'s hash, re-pinned to the re-emitted `docs/results/site-data/phase1.json` (same ruling).
6. `docs/status.md`: the integrity sentence of its generated `p2-fp` block (ruled 2026-12-30T01:24:26Z, "Yes, all three (Recommended)").
7. `docs/results/publication/README.md` and `CHECKLIST.md`: GATE-G54 entries only (same ruling). The exact texts, with ⏎ for a line break:

| file | old text | new text |
|---|---|---|
| `docs/results/publication/README.md` | LP2); phases 2–4 | LP2), and `external` also by GATE-G54 (Round 9); phases 2–4 |
| `docs/results/publication/README.md` | may also be re-minted under GATE-G43; phase-1 | may also be re-minted under GATE-G43, and phase-2 under GATE-G54 ⏎ (Round 9); phase-1 |
| `docs/results/publication/README.md` | `GATE-G47` (batch 2: `external`, `spend`) — a unit | `GATE-G47` (batch 2: `external`, `spend`), `GATE-G54` (Round 9: phase-2, `external`) — a unit |
| `docs/results/publication/README.md` | launch gate (GATE-G43, GATE-G47) is **strict** | launch gate (GATE-G43, GATE-G47, GATE-G54) is **strict** |
| `docs/results/publication/CHECKLIST.md` | GATE-G47 (batch 2: `external`, `spend`) — | GATE-G47 (batch 2: `external`, `spend`) / ⏎       GATE-G54 (Round 9: phase-2, `external`) — |
| `docs/results/publication/CHECKLIST.md` | Launch gates (GATE-G43/G47) | Launch gates (GATE-G43/G47, GATE-G54) |

Nothing else, apart from R9.11's own build-memory records. The rehearsal touched 22 files, all in this list: the inputs file, 12 site-data files, two records with two sidecars, `docs/results/README.md`, the register, `docs/status.md`, and the publication README and checklist. The write-up was not touched.

### Item 5: what a decline does

- **`external` declined:** `/external/` keeps only the frozen result. The correction, the addendum, the smoke1 correction and the Wc limit stay build records in the repository and are not published.
- **`phase-2` declined:** `/phase-2/` keeps the old sentence, and so does `docs/status.md`. The dataset pin stays at `8803d5ef`.
- **Only one declined:** the plan lands both records together, and only that was rehearsed. Landing one alone needs a new plan and a new rehearsal first.
- **Both declined:** R9.11 is recorded as `unused{publication_declined}`.
- In each case your words are recorded verbatim, and the closing row CAP9.2 routes the unpublished records.

### Deferred beyond Round 9

REQ-LA-009 and DF-R8.10-1 (the full baseline name on `/phase-4/`) are deferred beyond Round 9. No draft claims either.

### Rulings relied on

- GATE-G51 items 4 and 5 (2026-12-24T18:27:21Z and 18:27:58Z): the dated amendment, and a dated correction beside frozen records.
- GATE-G52 items 3 and 5 (2026-12-26T17:09:02Z and 17:37:15Z): the two `phase-2` inputs, and who drafts this readout.
- 2026-12-28T16:04:12Z and 16:10:50Z: correct or disclose each exposed record through this gate; a committed build record is not publication.
- 2026-12-29T14:03:06Z, 15:30:02Z and 16:13:09Z: the exposure list, and the re-bound review.
- 2026-12-29T23:52:11Z and 2026-12-30T01:24:26Z: this row, the write-up, the three paths, RC-15 and the DF-R8.10-1 trigger.
- 2026-12-01T12:23:24Z (RC-13) and 2026-12-22T21:52:32Z (two landing paths).

## Decisions requested (each separate, none answered)

1. **`external`:** authorize or refuse the record, with its parts (a) to (e).
2. **`phase-2`:** authorize or refuse the record, with the dataset pin moved to `e76a2a77`.
3. **Outcomes (item 2):** publish the frozen class as the result of record, with the post hoc value beside it as worded above, or redirect.
4. **Trees, scan and rehearsal (item 3):** accept as presented, or ask for more.
5. **Paths (item 4):** confirm that R9.11 changes these paths and nothing else.
6. **Question: where are the smoke1 correction and the Wc limit stated?** Neither appears on a page. smoke1's frozen window record is already public, in the archive dataset (`smoke1/run-root/smoke1-window-record.json`). As drafted, neither the dataset nor any page will carry the correction. Choose one:
   - in the publication record only, as drafted; or
   - also as one line on `/limits/` or in `docs/results/README.md`. This needs a further listed path or a site change before R9.11.

   A change to the dataset card would be a separate external act.
7. **Question: what happens to DF-R9.15-1?** This gate does not pass while an open deferral scoped to it remains, unless you disposition it with an owner, a trigger and the withheld claim. The row reads:
   - Owner: "R9.7 carries the disclosed limit into the drafts; publication through GATE-G54." A dated note names R9.18 instead of R9.7. The row names no owner for the time after this gate.
   - Trigger: "A local, sha-checked copy of the Wc run-root archive (sha256 equal to the receipt's `run_root_tar.sha256`) under `~/hh-retained/` or `docs/build/reports/compute/harvest/`, obtained under an operator authorization (trigger)".
   - Withheld claim: "that no Wc cell-report classification changed under the fix."

   The other open rows on 2026-12-30 are DF-R8.10-1, DF-R8.16-1 and DF-CAP8.2-2. You deferred each beyond Round 9 with an owner and a trigger, and no draft here depends on them. DF-R8.10-2 is PARTIAL; R9.11 closes it when it lands the `phase-2` inputs.
<!-- agent-drafted:end -->

## Signature   <!-- appended at signing; nothing above is edited or deleted -->
Operator decisions, items 1–4 of "Decisions requested" (verbatim, received 2026-12-30T11:52:45Z via Claude Code orchestrator session, structured-question dialog): 1 `external` "Authorize external (Recommended)" · 2 `phase-2` "Authorize phase-2 (Recommended)" · 3 outcomes "Accept as worded (Recommended)" · 4 trees, scan and rehearsal "Accept as presented (Recommended)"
Operator decisions, items 5–7 (verbatim, received 2026-12-30T11:53:01Z via Claude Code orchestrator session, structured-question dialog): 5 paths "Confirm these paths only (Recommended)" · 6 smoke1 correction and Wc limit "Publication record only (Recommended)" · 7 DF-R9.15-1 "Defer past Round 9, you own it (Recommended)"
Operator decision (verbatim, received 2026-12-30T19:23:33Z via Claude Code orchestrator session, structured-question dialog): "I sign GATE-G54 as PASSED (Recommended)" — verbatim_sha256 ed7d1a2c4333952c8096f4f9f810eab3afd11967a495e9ab29810c5837701dae
GATE DECISIONS row: 2026-12-30T19:23:33Z | GATE-G54
Operator confirmation of agent-drafted text (verbatim, 2026-12-30T19:23:33Z): "I sign GATE-G54 as PASSED (Recommended)" — covers sha256:a9c0cfe3d602. Recorder's note: the signing question printed this prefix with one character dropped, as `a9c0cfe3602d…`. It named this file and its marked block, which holds the only agent-drafted text here, and the block's bytes still hash to `a9c0cfe3d602642a…`.
Item 6 means that neither the smoke1 correction nor the Wc limit goes on a page; both stay in the `external` record. Item 7 means that DF-R9.15-1 is deferred beyond Round 9: owner, the operator; trigger, the operator authorizes a local, sha-checked copy of the Wc run-root archive; withheld, that no Wc cell-report classification changed under the fix.
What follows: R9.11 (manifest 419) is fleshed and lands both records, changing only item 4's paths and its own build-memory records. Its pull request needs the operator's own words to merge.
Signed by: the operator. Recorded by Claude Code (Opus 5.6) orchestrator session, which does not sign.
