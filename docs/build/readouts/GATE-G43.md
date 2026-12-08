# GATE-G43 — LP1 publication: five records · readout
Status: PASSED

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

Drafted by R8.22 (claude-code/claude-opus-5-5/subagent) at 2026-12-07T16:55:08Z. No record below is in `docs/results/publication/`: the five drafts sit under `docs/build/reports/lp1/drafts/` with their landing file names, and R8.23 lands them byte-equal, with their sidecars, only after this readout reads PASSED. Run ledger: `docs/build/runs/R8.22.md`.

## Criterion (verbatim)

From the marker [`docs/tickets/370_GATE-G43__lp1-publication.md`](../../tickets/370_GATE-G43__lp1-publication.md), quoting Spec [§7.3.1](../../launch-spec.md#s7-3) gate row (verbatim):

> | **GATE-G43** (LP1, batch 1) | Publish every launch input-set change in one decision | B4 REQ-LB-318 verbatim: "GATE-LP1 SHALL authorize exactly five records: phase-2, phase-3 (correction-only), phase-4, `external` and `spend`, each superseding its head where one exists. Phase-1 SHALL NOT be re-minted."; the readout contents of REQ-LB-343 (records table with each draft's path and file sha256, per-unit input diffs, overlay preview tree sha256 for both profiles, the checker transcript of REQ-LB-321, the dataset scan refs and card sha, the rulings relied on: Q-L19, Q-L20, Q-L21, Q-L24, Q-L32, Q-L43, the GATE-G42 ruling) | verbatim decision + `verbatim_sha256`; none | R8.23 |

REQ-LB-318 (verbatim from the spec body):

> | REQ-LB-318 | GATE-G43 (LP1) SHALL authorize exactly five records: phase-2, phase-3 (correction-only), phase-4, `external` and `spend`, each superseding its head where one exists. Phase-1 SHALL NOT be re-minted. *Basis:* F3, F15 · *OL:* OL-05, OL-24 · *Source:* note 49 l.460 | `AC-3.4-18` · det+agt · E — Readout records table; `check-publication.sh` | GATE-G43 |

Pre-registered thresholds: items 1–3 of the marker, each decided separately; none is pre-answered.

## Evidence (per item: source, `date -u` of the read, layer reached)

All reads by R8.22 in its worktree at `8650dcf9` (branch `claude/harnessharness-r8.22`), 2026-12-07.

### Item 1 — REQ-LB-318: exactly five records, each superseding its head

Minted by `python3 scripts/site/mint-publication.py docs/build/reports/lp1/2026-12-07-lp1-mint-plan.json --write docs/build/reports/lp1/drafts` (ADR-0478) from the path-only plan `docs/build/reports/lp1/2026-12-07-lp1-mint-plan.json` (sha256 `493636cc4a82ec805ea58e001b4e0109bdf9a1eb90fc2108a02cf9fe691f3c5c`); `--check` re-mints the same bytes (transcript below). Layer: engineered (drafts; nothing published).

| landing path | draft path | sha256 | bytes | supersedes |
|---|---|---|---|---|
| `docs/results/publication/phase-2-2026-12-07.json` | `docs/build/reports/lp1/drafts/phase-2-2026-12-07.json` | `fa6659b590e3a59f51cbda10118b5dfaa68b2d1366b94d9ff122d00bbf7b799e` | 4787 | `phase-2-2026-11-20-flip.json` |
| `docs/results/publication/phase-3-2026-12-07.json` | `docs/build/reports/lp1/drafts/phase-3-2026-12-07.json` | `8e1815a052cf30df1e691408639201f1847d44bc83f31ada9044eaf9ac4555bf` | 4542 | `phase-3-2026-11-20-flip.json` |
| `docs/results/publication/phase-4-2026-12-07.json` | `docs/build/reports/lp1/drafts/phase-4-2026-12-07.json` | `9e290c3c30a93f5cac52833469b110c8fbb0ac2c23991798fe045a25230838fc` | 6261 | `phase-4-2026-11-28.json` |
| `docs/results/publication/external-2026-12-07.json` | `docs/build/reports/lp1/drafts/external-2026-12-07.json` | `896a961c49f8224d445f6c94d71f31ef6029de7da9c45fec80d4df9919c48b30` | 1964 | none (first record of the unit) |
| `docs/results/publication/spend-2026-12-07.json` | `docs/build/reports/lp1/drafts/spend-2026-12-07.json` | `541e95820dd52d0b1eb2fedfb6714e408bd856a0fbfa6e1bd531826acfbe51ba` | 1635 | none (first record of the unit) |

Phase-1 is not re-minted (its head `phase-1-2026-11-09.json` stays). Every draft passes `publication.validate` at its landing path and the strict legs shape, pin, card-ref and scan-ref; the sidecar leg binds R8.23's landing commit and the readout leg this readout's PASSED status. Each draft carries `gate_row` "370 GATE-G43 (370_GATE-G43__lp1-publication.md)", `readout` this file, `recorded_at` 2026-12-07, labels `recorded execution` / `outside_verified: false`, and `supersession.gate` this file with `ticket` R8.22 where it supersedes.

### Item 2 — REQ-LB-343 readout contents

**Per-unit input diffs** (head → draft; `-` removed, `+` added, sha256 first 12):

- **phase-2** (4 → 4 inputs; `inputs_digest` sha256:4856b83c16fe…; 1 unchanged):
  - `-` `scripts/site/fixtures/phase2-pilot.json` 76b4adc68e1a
  - `-` `scripts/site/fixtures/phase2-quote.json` c4e21d465fd0
  - `-` `scripts/site/fixtures/phase2-receipt-index.json` e17ab334733f
  - `+` `docs/build/reports/2026-11-10-fp-prereg.json` 2e36bf81d3af
  - `+` `docs/build/reports/2026-11-19-fp-w4-outcomes.json` 55e5fa6eb8f9
  - `+` `docs/build/reports/2026-11-20-fp-w4x-outcomes.json` 5a05748a6e10
  - scan_refs: `2026-11-20-fp-w4x-flag-analysis.json` d8d98441e0ee… (64 hex) → d8d9844123fa…; `2026-11-20-fp-w4x-flagged-review.json` 27100660dcb6… (120 hex) → 27100660dcb6…; `2026-12-04-dataset-review-65d470e5.json` absent → e3cd57d4cb35…; `2026-12-04-dataset-scan-65d470e5.json` absent → 43da1387fa07…; `2026-12-07-dataset-scan-18191dc1.json` absent → 97bffb93997a…
  - dataset: revision `a11591e9` → `18191dc1`; both scan refs → the DS-0b record
- **phase-3** (3 → 3 inputs; `inputs_digest` sha256:6fa24e41fc23…; 2 unchanged):
  - `-` `docs/build/reports/compute/2026-11-18-fp-ws1-l1-conformance.json` bdbb0bc93a66
  - `+` `docs/build/reports/l1/2026-11-18-fp-ws1-l1-conformance.json` bdbb0bc93a66
  - scan_refs: `2026-11-20-fp-w4x-flag-analysis.json` d8d98441e0ee… (64 hex) → d8d9844123fa…; `2026-11-20-fp-w4x-flagged-review.json` 27100660dcb6… (120 hex) → 27100660dcb6…; `2026-12-04-dataset-review-65d470e5.json` absent → e3cd57d4cb35…; `2026-12-04-dataset-scan-65d470e5.json` absent → 43da1387fa07…; `2026-12-07-dataset-scan-18191dc1.json` absent → 97bffb93997a…
  - dataset: revision `a11591e9` → `18191dc1`; both scan refs → the DS-0b record
- **phase-4** (3 → 10 inputs; `inputs_digest` sha256:28fba78938e3…; 3 unchanged):
  - `+` `docs/build/reports/2026-11-21-fp-p4-levels-gen3.json` 32effa46f00f
  - `+` `docs/build/reports/2026-11-24-fp-p4c-prereg.json` 1d55d48a803c
  - `+` `docs/build/reports/2026-11-24-fp-p4x-exploration.json` dca30f7c4aa8
  - `+` `docs/build/reports/2026-11-24-fp-p4x-selection.json` a1df9b74b316
  - `+` `docs/build/reports/2026-11-26-fp-p4-activation-refold.json` 730f04d81bbb
  - `+` `docs/build/reports/2026-11-28-fp-p4c-completion-authorization.json` 87e61b3d9ca6
  - `+` `docs/build/reports/2026-11-28-fp-p4c-window-r5c.json` e071c7b226ba
  - scan_refs: `2026-11-20-fp-w4x-flag-analysis.json` d8d98441e0ee… (64 hex) → d8d9844123fa…; `2026-11-20-fp-w4x-flagged-review.json` 27100660dcb6… (120 hex) → 27100660dcb6…; `2026-12-04-dataset-review-65d470e5.json` absent → e3cd57d4cb35…; `2026-12-04-dataset-scan-65d470e5.json` absent → 43da1387fa07…; `2026-12-07-dataset-scan-18191dc1.json` absent → 97bffb93997a…
  - dataset: revision `65d470e5` → `18191dc1`; both scan refs → the DS-0b record
- **external** (0 → 3 inputs; `inputs_digest` sha256:345fcd086b34…; 0 unchanged):
  - `+` `docs/build/reports/2026-12-02-gap-analysis.json` 95ff4be28a2a
  - `+` `docs/build/reports/2026-12-02-gap-extract.json` 75c82dd7970b
  - `+` `docs/build/reports/2026-12-05-hf-external-reference.json` d44204ca149f
- **spend** (0 → 1 inputs; `inputs_digest` sha256:9bd5e0abdc67…; 0 unchanged):
  - `+` `docs/build/reports/spend/2026-11-30-spend-summary.json` c7f578f64a1c

The phase-2 change is the Q-L19 retirement of the three fixture inputs and the REQ-LB-303 additions; phase-3 is correction-only (p3-l1 at `reports/l1/`, same bytes, RC-7); phase-4 adds the seven REQ-LB-304 / Q-L32 / Q-L24 inputs. `external` pins R8.21b's `docs/build/reports/2026-12-05-hf-external-reference.json` (contract dated note 2026-12-04T21:48:26Z), not the 2026-12-02 record. Every draft pins the committed flag-analysis bytes `d8d9844123fa73729ab64b87a4ee636eb098f5844e1323095336729c56214509` (RC-13) and the 64-hex flagged-review pin (RC-1).

**Overlay preview tree sha256** (read between 2026-12-07T16:28:37Z and 16:32:18Z):

- internal: `python3 scripts/site/build.py --inputs-overlay scripts/site/fixtures/overlay-lp1.json --out <scratch>` at `7c1a8e22` → 67 pages, tree sha256 `b64f0b0d9bb9af24710789f3b9de0f70be4d62611f4e8882fabad7046034512a` (overlay sha256 `f9f4e682276ff2c07be31d8211ef1189571731acd5ae79cd1a46bc96cf3e2356`; it adds the 14 LP1 inputs and retires nothing). Layer: engineered (internal preview).
- public: **not produced** — `n/a{the public profile refuses an overlay (REQ-LB-320), and the batch with the three phase-2 fixtures retired refuses to build until R8.23 removes their FILES entries (REQ-LB-302)}`. Read: the overlay with `p2-pilot`, `p2-quote`, `p2-index` removed refuses with `KeyError('p2-pilot')`; a scratch-worktree rehearsal of the landing commit (inputs.json with the overlay applied, the drafts and sidecars in place, `build.py --emit`) refuses in both profiles because `phase-2-2026-12-07.json` does not pin the still-present fixture input. The gap is `DF-R8.22-2` (owner R8.23: its landing commit records both profiles' tree sha256 and appends them here as a dated note). Both profiles' checks pass at the R8.22 head (transcript).

**Dataset scan refs and card sha.** Revision `18191dc166e23f09ebde908c42a244112d084476` (R2, the head after DS-3, the last executed GATE-G42 act; AC-9, Q-L68, Q-L43). `secret_scan_ref` = `contamination_scan_ref` = `docs/build/reports/archive/2026-12-07-dataset-scan-18191dc1.json` (DS-0b, sha256 `97bffb93997a2b72a59bbf311f20a0fa70d2aa57bebb7408bfaf658317e85403`; scans R2 with API head = R2; RC-2). `scan_refs` add the DS-0 record `2026-12-04-dataset-scan-65d470e5.json` (`43da1387fa0756411ada7577def7b27a78fd51dd5086dda306b9f0c71b621b07`), its review `2026-12-04-dataset-review-65d470e5.json` (`e3cd57d4cb35c72bfc698b4477446b936e2da5c34c95dd00670bb7d17bde2803`) and the DS-0b record. `dataset_card_ref` on all five: `docs/results/dataset/2026-12-04-dataset-card.md` sha256 `14ca1e929b4945f2d8c934a81f6950c30d974af42a1d4555381addc6c5e75973` (= the read-back of `README.md` at R1 and R2; git blob b80e4c1a = the scan's README.md entry, checked by the tool).

**Rulings relied on.**

- Q-L19 — drop `p2-pilot`/`p2-quote`/`p2-index` from the phase-2 input set at GATE-LP1 (the plan's `retire`).
- Q-L20 — new publication units `external` and `spend`.
- Q-L21 — outbound `reference_links`, `dataset_origins` empty (the overlay's config; no record member).
- Q-L24 — activation refold and completion authorization as phase-4 inputs.
- Q-L32 — levels-gen3, exploration/selection, W4/W4x outcomes and the P4-C window record pinned in LP1.
- Q-L43 — dataset `revision` re-pinned in the records minted after the upload (read through Q-L68: the head after DS-3).
- GATE-G42 (GATE DECISIONS 2026-12-04T21:15:07Z) — REQ-XH-105 removal; reviewed DS-0 count accepted; DS-1 and DS-3 confirmed. Executed DS-1 → DS-3 → DS-0b (act-executed lines in `docs/build/readouts/GATE-G42.md`).
- RC-13 (GATE DECISIONS 2026-12-01T12:23:24Z, "Pin committed bytes (Recommended)") — the committed flag-analysis bytes `d8d9844123fa…`.
- Q-L54 / RC-8 — the phase-4 reason names the planted TB 2.1 fixture, byte-identical, no rotation, citing the LEDGER dated correction 2026-11-30T18:09:36Z (REQ-LB-327).
- ADR-0463 decisions 3, 10 and 11 (GATE DECISIONS 2026-12-01T16:51:39Z, "Acknowledge at GATE-G43 (Recommended)") — for acknowledgement: 3 record-bound sentences (the amended P4-C sentence) render at page time from the publication record; 10 the plain layer reads recorded inputs only, K6–K11 templates written against contract pointers until their records exist; 11 facts no pinned input carries are omitted, never literal. The registered sentence wording and goldens are `scripts/site/config/sentences.json` and its test goldens.

**Checker transcript (REQ-LB-321).** Run at `8650dcf9` (tool, plan and drafts committed; this readout not yet committed); each line: start UTC, exit, command. `check-ci-gating.sh` is not required (`ci.yml` unchanged).

```
2026-12-07T16:44:13Z exit=0 :: bash scripts/check-site.sh
2026-12-07T16:44:16Z exit=0 :: bash scripts/check-site.sh --head
2026-12-07T16:44:34Z exit=0 :: bash scripts/check-site.sh --profile public
2026-12-07T16:44:38Z exit=0 :: bash scripts/check-site.sh --profile public --head
2026-12-07T16:44:54Z exit=0 :: bash scripts/check-publication.sh
2026-12-07T16:44:55Z exit=0 :: python3 scripts/site/tests/test_charts.py
2026-12-07T16:44:55Z exit=0 :: python3 scripts/site/tests/test_dataset_scan.py
2026-12-07T16:44:56Z exit=0 :: python3 scripts/site/tests/test_external.py
2026-12-07T16:45:00Z exit=0 :: python3 scripts/site/tests/test_extpages.py
2026-12-07T16:45:06Z exit=0 :: python3 scripts/site/tests/test_fp_seal.py
2026-12-07T16:45:06Z exit=0 :: python3 scripts/site/tests/test_glossary.py
2026-12-07T16:45:07Z exit=0 :: python3 scripts/site/tests/test_mint.py
2026-12-07T16:45:15Z exit=0 :: python3 scripts/site/tests/test_phase2.py
2026-12-07T16:45:17Z exit=0 :: python3 scripts/site/tests/test_phase2b.py
2026-12-07T16:45:17Z exit=0 :: python3 scripts/site/tests/test_phase34.py
2026-12-07T16:45:28Z exit=0 :: python3 scripts/site/tests/test_phase4c.py
2026-12-07T16:45:37Z exit=0 :: python3 scripts/site/tests/test_phasepages.py
2026-12-07T16:45:38Z exit=0 :: python3 scripts/site/tests/test_publication_relocations.py
2026-12-07T16:45:39Z exit=0 :: python3 scripts/site/tests/test_reader.py
2026-12-07T16:45:42Z exit=0 :: python3 scripts/site/tests/test_records.py
2026-12-07T16:45:43Z exit=0 :: python3 scripts/site/tests/test_scope.py
2026-12-07T16:45:43Z exit=0 :: python3 scripts/site/tests/test_sentences.py
2026-12-07T16:45:44Z exit=0 :: python3 scripts/site/tests/test_site.py
2026-12-07T16:45:44Z exit=0 :: python3 scripts/site/tests/test_sitedata.py
2026-12-07T16:45:44Z exit=0 :: python3 scripts/site/tests/test_sitepages.py
2026-12-07T16:45:46Z exit=0 :: python3 scripts/site/tests/test_tokens.py
2026-12-07T16:45:47Z exit=0 :: python3 scripts/site/tests/test_units.py
2026-12-07T16:45:50Z exit=0 :: python3 scripts/site/tests/test_verify_deploy.py
2026-12-07T16:45:59Z exit=0 :: python3 scripts/spend/spend_summary.py --check
2026-12-07T16:45:59Z exit=0 :: python3 scripts/external/hf_reference.py --check-offline
2026-12-07T16:45:59Z exit=0 :: python3 scripts/external/hf_reference_v2.py --check-offline
2026-12-07T16:45:59Z exit=0 :: python3 scripts/external/gap_extract.py --check-manifests
2026-12-07T16:46:00Z exit=0 :: python3 scripts/external/gap_analysis.py --check
2026-12-07T16:46:01Z exit=0 :: python3 scripts/dataset-scan.py --check
2026-12-07T16:46:01Z exit=0 :: python3 scripts/site/build.py --check
2026-12-07T16:46:01Z exit=0 :: bash scripts/ci/test-check-publication.sh
2026-12-07T16:46:12Z exit=0 :: bash scripts/ci/test-check-site.sh
2026-12-07T16:54:08Z exit=0 :: python3 scripts/site/mint-publication.py docs/build/reports/lp1/2026-12-07-lp1-mint-plan.json --check docs/build/reports/lp1/drafts
2026-12-07T16:54:08Z exit=0 :: python3 scripts/claims/register.py --check
2026-12-07T16:54:08Z exit=0 :: bash scripts/check-living-docs.sh
2026-12-07T16:54:10Z exit=1 :: target/debug/hh-secret-scan scan docs/build/reports/lp1/drafts/external-2026-12-07.json docs/build/reports/lp1/drafts/phase-2-2026-12-07.json docs/build/reports/lp1/drafts/phase-3-2026-12-07.json docs/build/reports/lp1/drafts/phase-4-2026-12-07.json docs/build/reports/lp1/drafts/spend-2026-12-07.json docs/build/reports/lp1/2026-12-07-lp1-mint-plan.json docs/build/reports/archive/2026-12-07-dataset-scan-18191dc1.json
2026-12-07T16:54:53Z exit=0 :: target/debug/hh-secret-scan scan --fixture-registry scripts/secret-scan/benchmark-fixtures.json docs/build/reports/lp1/drafts/*.json docs/build/reports/lp1/2026-12-07-lp1-mint-plan.json
```

Every line exits 0 except the first secret-scan line (exit 1). Its 45 hits are all in the DS-0b record `docs/build/reports/archive/2026-12-07-dataset-scan-18191dc1.json` and all match detector and class label strings (five distinct label names). These are the same 148 pattern matches the committed DS-0 record `2026-12-04-dataset-scan-65d470e5.json` carries, and no token value. The last line re-scans only the five drafts and the plan, with the fixture registry, and exits 0. `test_mint.py` runs 21 legs (21 ok); the `test-check-site.sh` and `test-check-publication.sh` mutation batteries report OK.

### Item 3 — decision form; DEFERRALS rule

Decision form: verbatim decision + `verbatim_sha256`; credentials: none. `bash scripts/deferrals-open.sh` lists the OPEN rows; two are scoped to this batch and were opened by R8.22: **DF-R8.22-1** (the uploaded card still states `REQ-XH-105 status: pending_ruling` and describes the removed members; REQ-LB-332 asks for the status as ruled at GATE-G42) and **DF-R8.22-2** (the public overlay preview tree sha256 is not producible before R8.23). The operator dispositions each here (owner, trigger, withheld claims) or holds the gate (DEFERRALS rule 4).

<!-- agent-drafted:begin sha256=1aaefd5deb79f3a6dddafcc35df3ea8b49927dc2776b87d02eea215bf9199d4c -->
**Agent-drafted summary (not a decision).** R8.22 ran the GATE-G42 acts in order: DS-1 uploaded the card (R1 `e14c4ccb`, `archive_verified`), DS-3 removed the 362 raw_receipts and store_segment members (R2 `18191dc1`), and DS-0b scanned R2 (README.md clean; census 0 and 0). The five drafts pin R2, cite DS-0b as both scan references and pin the committed card.

The drafts are minted from a path-only plan; every digest comes from committed bytes, so RC-1 (the 120-hex pin) and RC-13 (the elided flag-analysis bytes) are corrected by construction. Phase-2 drops the three fixtures and adds the pre-registration and outcome records; phase-3 only moves the l1 path; phase-4 adds seven inputs and corrects the `hf_` wording to the planted Terminal-Bench 2.1 fixture.

Two gaps are yours to disposition. The public preview tree cannot be built before R8.23's fixture removal (DF-R8.22-2). The uploaded card still says the REQ-XH-105 status is pending and describes the removed files (DF-R8.22-1); fixing it needs a new confirmed upload and a re-mint, so the recommendation is an inserted ticket before R8.23.
<!-- agent-drafted:end -->

## Decisions requested (each separate)

1. REQ-LB-318: authorize the five drafts (the records table above, by sha256) for R8.23 to land byte-equal — or redirect.
2. REQ-LB-343: accept the readout contents with the public preview tree sha256 deferred to R8.23 (DF-R8.22-2) — or redirect.
3. DF-R8.22-1 (the card's REQ-XH-105 status): an inserted card-correction ticket before R8.23 (new card, confirmed upload act, delta scan, re-minted drafts) — or accept the uploaded card with a named later owner and the withheld claim.
4. ADR-0463 decisions 3, 10, 11 and the sentence wording: acknowledge — or redirect.

## Card correction (DF-R8.22-1) — appended by R8.22a 2026-12-07T19:37:40Z   <!-- dated append; nothing above is edited or deleted -->

Appended by R8.22a (claude-code/claude-opus-5-5/subagent; run ledger `docs/build/runs/R8.22a.md`; contract `docs/tickets/369a_R8.22a__dataset-card-correction.md` deliverable 8). `Status:` stays PENDING and nothing above is edited. **For the decision, this section supersedes Item 1's records table and Item 2's "Dataset scan refs and card sha".** Item 1's table lists the same landing paths with R8.22's bytes; those drafts (`docs/build/reports/lp1/drafts/`) are kept as a record and are not landed. R8.23 lands only the bytes in the table below.

### Records (supersedes Item 1's table)

Minted by `python3 scripts/site/mint-publication.py docs/build/reports/lp1/2026-12-07-lp1-mint-plan-r8.22a.json --write docs/build/reports/lp1/drafts-r8.22a` (ADR-0478; ADR-0479 for the retarget) from the path-only plan `docs/build/reports/lp1/2026-12-07-lp1-mint-plan-r8.22a.json` (sha256 `d1683459c7af85a4f72a6cfea638b0c02ce7ad394302b07762a3a266512a43e3`); `--check` re-mints the same bytes (transcript below). Layer: engineered (drafts; nothing published).

| landing path | draft path | sha256 | bytes | supersedes |
|---|---|---|---|---|
| `docs/results/publication/phase-2-2026-12-07.json` | `docs/build/reports/lp1/drafts-r8.22a/phase-2-2026-12-07.json` | `605142948de7ea516a079b45af6077fb0e1bfc70190c22eab209c8a96ed23f9f` | 5291 | `phase-2-2026-11-20-flip.json` |
| `docs/results/publication/phase-3-2026-12-07.json` | `docs/build/reports/lp1/drafts-r8.22a/phase-3-2026-12-07.json` | `f5c1386ee746be37336c87303a7f7275fb6e15a3411536674639ddea7ee56aa4` | 5046 | `phase-3-2026-11-20-flip.json` |
| `docs/results/publication/phase-4-2026-12-07.json` | `docs/build/reports/lp1/drafts-r8.22a/phase-4-2026-12-07.json` | `07ac7307767406fb26122c1f8405d93b677e437d28c6ea9f50649522cab5676f` | 6765 | `phase-4-2026-11-28.json` |
| `docs/results/publication/external-2026-12-07.json` | `docs/build/reports/lp1/drafts-r8.22a/external-2026-12-07.json` | `179a7109560c8af45752174e6b36ebf1962fdb1aaa0f5a704accb06eb031c14e` | 2326 | none (first record of the unit) |
| `docs/results/publication/spend-2026-12-07.json` | `docs/build/reports/lp1/drafts-r8.22a/spend-2026-12-07.json` | `806634a062397e1ac810b36e60467b068d618cb25df0c101459f20bfabd5cb39` | 1997 | none (first record of the unit) |

Phase-1 is not re-minted. Each draft supersedes the same head as R8.22's draft of its unit, carries `gate_row` "370 GATE-G43 (370_GATE-G43__lp1-publication.md)", `readout` this file and `recorded_at` 2026-12-07, and `supersession.ticket` R8.22a where it supersedes.

### The corrected card and DS-4

- Card: `docs/results/dataset/2026-12-07-dataset-card.md` (sha256 `39d675b20d4980139ab8766cdbdb499082efa01e8fe546c1b17243bfd6164b2b`, 8,040 bytes, git blob `ef38943d3d514512b88dc655766cf7b2271e9c16`); its status line reads `removal{GATE-G42 2026-12-04T21:15:07Z}`, the status DS-0c and DS-0d carry. The 2026-12-04 card is unchanged and stays the record of what DS-1 uploaded.
- DS-4 ran 2026-12-07T19:18:32Z under the per-act confirmation of 2026-12-07T19:17:35Z; its act rows and act lines are in `docs/build/readouts/GATE-G42.md` § "Card correction acts DS-4 and DS-4R" (cited here, not repeated). Result: R3 = `a1dc23f6b434b39a9580fbffb47fb3c56229eaae`; `verify` reads `archive_verified` with read-back sha256 `39d675b20d4980139ab8766cdbdb499082efa01e8fe546c1b17243bfd6164b2b`; tree diff R2→R3 = {README.md modified}; `cardData.license` = `other`; receipts `docs/build/reports/archive/2026-12-07-launch-ds4-upload.json` and `docs/build/reports/archive/2026-12-07-launch-ds4-verify.json`. DS-4R not run.

### Dataset scans

- DS-0c (pre-act rescan of R2, the scan the card cites; REQ-LB-331): `docs/build/reports/archive/2026-12-07-ruled-dataset-scan-18191dc1.json` (sha256 `59181e67a04e606a3860a59b80f7cf989bf77de5150ba91e3dfed9e843e870e7`; API head R2 `18191dc1`; base DS-0b; delta {}).
- DS-0d (delta scan after DS-4): `docs/build/reports/archive/2026-12-07-dataset-scan-a1dc23f6.json` (sha256 `4a375088405ee5b4a215f78c2c6eabe990571036e3a4b2e107b68e15071ba2cc`; API head R3 `a1dc23f6`; base DS-0c; delta {README.md modified}; README.md scanned, 0 hits; census raw_receipts 0, store_segment 0).
- Every draft: revision R3, `secret_scan_ref` = `contamination_scan_ref` = DS-0d; `scan_refs` add DS-0c and DS-0d after R8.22's three dataset records; `dataset_card_ref` = the corrected card.
- Ruling record both scans pin: `docs/build/reports/dataset-acts/2026-12-07-req-xh-105-ruling.json` (sha256 `a771f54237c26f0fd1de04be0668ce0ba94812a85c66a9b1a619d80a91c9ce5b`).

### Per-unit change against R8.22's drafts

A member-by-member JSON diff of each new draft against R8.22's draft of the same unit:

- all five units: `dataset.revision` `18191dc1…` → `a1dc23f6…`; `dataset.secret_scan_ref` and `dataset.contamination_scan_ref` DS-0b → DS-0d; `dataset_card_ref` the 2026-12-04 card (`14ca1e92…`) → the corrected card (`39d675b2…`); `scan_refs` gain DS-0c (`59181e67…`) and DS-0d (`4a375088…`) at the end.
- phase-2, phase-3, phase-4 also: `supersession.ticket` R8.22 → R8.22a, and the dataset clause of `supersession.reason`, the rest of each reason byte-unchanged:
  - before: "the dataset pin moves to the revision after the GATE-G42 dataset acts (DS-1 card upload, DS-3 removal of the raw_receipts and store_segment members under the REQ-XH-105 removal ruling), whose DS-0b delta scan is both scan references (RC-2)"
  - after: "the dataset pin moves to revision R3 (a1dc23f6), the head after the card-correction act DS-4 (R8.22a), which followed the GATE-G42 dataset acts DS-1 (card upload) and DS-3 (removal of the raw_receipts and store_segment members under the REQ-XH-105 removal ruling) and replaced the uploaded card with one that states that ruling; its DS-0d delta scan is both scan references (RC-2)"
- external and spend: nothing else. No input, `inputs_digest`, page, label or supersedes value changed.

### Internal overlay preview tree sha256 (re-read)

`python3 scripts/site/build.py --inputs-overlay scripts/site/fixtures/overlay-lp1.json --out <scratch>` at `dbc2fa09` → 67 pages, tree sha256 `3ecbcaf8c77e1ffb178835139cd8e9d77f4155a68c6a5d89ea44fdac50011e33` (read 2026-12-07T19:27:22Z). It differs from Item 2's `b64f0b0d…` only by the source commit the pages stamp (the calibration footer and the packet links): rebuilt at R8.22's `7c1a8e22` the tree reproduces `b64f0b0d…`, and with the 12-hex source-commit stamps normalized the trees at `7c1a8e22` and at this row's `a4a0b007` are equal page for page. The pages do not render the dataset card or the drafts. The public profile's tree stays with R8.23 (DF-R8.22-2, GATE DECISIONS 2026-12-07T17:58:55Z). Layer: engineered (internal preview).

### Checker transcript (REQ-LB-321)

Run at `dbc2fa09` 2026-12-07T19:27:19Z–19:37:18Z (tools, plan, drafts and records committed; this section not yet committed). An earlier run at `a4a0b007` stopped on one red line, `test_sitedata.py` [code-audit], which flagged list addition in the new ruling codec; dbc2fa09 fixed it and this run is complete; each line: start UTC, exit, command. `check-ci-gating.sh` is not required (`ci.yml` unchanged).

```
2026-12-07T19:27:19Z exit=0 :: bash scripts/check-site.sh
2026-12-07T19:27:22Z exit=0 :: bash scripts/check-site.sh --head
2026-12-07T19:27:39Z exit=0 :: bash scripts/check-site.sh --profile public
2026-12-07T19:27:43Z exit=0 :: bash scripts/check-site.sh --profile public --head
2026-12-07T19:27:58Z exit=0 :: bash scripts/check-publication.sh
2026-12-07T19:27:59Z exit=0 :: python3 scripts/site/tests/test_charts.py
2026-12-07T19:28:00Z exit=0 :: python3 scripts/site/tests/test_dataset_scan.py
2026-12-07T19:28:01Z exit=0 :: python3 scripts/site/tests/test_external.py
2026-12-07T19:28:06Z exit=0 :: python3 scripts/site/tests/test_extpages.py
2026-12-07T19:28:12Z exit=0 :: python3 scripts/site/tests/test_fp_seal.py
2026-12-07T19:28:12Z exit=0 :: python3 scripts/site/tests/test_glossary.py
2026-12-07T19:28:13Z exit=0 :: python3 scripts/site/tests/test_mint.py
2026-12-07T19:28:21Z exit=0 :: python3 scripts/site/tests/test_phase2.py
2026-12-07T19:28:23Z exit=0 :: python3 scripts/site/tests/test_phase2b.py
2026-12-07T19:28:24Z exit=0 :: python3 scripts/site/tests/test_phase34.py
2026-12-07T19:28:36Z exit=0 :: python3 scripts/site/tests/test_phase4c.py
2026-12-07T19:28:45Z exit=0 :: python3 scripts/site/tests/test_phasepages.py
2026-12-07T19:28:46Z exit=0 :: python3 scripts/site/tests/test_publication_relocations.py
2026-12-07T19:28:47Z exit=0 :: python3 scripts/site/tests/test_reader.py
2026-12-07T19:28:50Z exit=0 :: python3 scripts/site/tests/test_records.py
2026-12-07T19:28:53Z exit=0 :: python3 scripts/site/tests/test_scope.py
2026-12-07T19:28:53Z exit=0 :: python3 scripts/site/tests/test_sentences.py
2026-12-07T19:28:53Z exit=0 :: python3 scripts/site/tests/test_site.py
2026-12-07T19:28:54Z exit=0 :: python3 scripts/site/tests/test_sitedata.py
2026-12-07T19:28:54Z exit=0 :: python3 scripts/site/tests/test_sitepages.py
2026-12-07T19:28:56Z exit=0 :: python3 scripts/site/tests/test_tokens.py
2026-12-07T19:28:57Z exit=0 :: python3 scripts/site/tests/test_units.py
2026-12-07T19:29:00Z exit=0 :: python3 scripts/site/tests/test_verify_deploy.py
2026-12-07T19:29:12Z exit=0 :: python3 scripts/spend/spend_summary.py --check
2026-12-07T19:29:12Z exit=0 :: python3 scripts/external/hf_reference.py --check-offline
2026-12-07T19:29:12Z exit=0 :: python3 scripts/external/hf_reference_v2.py --check-offline
2026-12-07T19:29:13Z exit=0 :: python3 scripts/external/gap_extract.py --check-manifests
2026-12-07T19:29:13Z exit=0 :: python3 scripts/external/gap_analysis.py --check
2026-12-07T19:29:14Z exit=0 :: python3 scripts/dataset-scan.py --check
2026-12-07T19:29:15Z exit=0 :: python3 scripts/site/build.py --check
2026-12-07T19:29:15Z exit=0 :: bash scripts/ci/test-check-publication.sh
2026-12-07T19:29:26Z exit=0 :: bash scripts/ci/test-check-site.sh
2026-12-07T19:37:15Z exit=0 :: python3 scripts/site/mint-publication.py docs/build/reports/lp1/2026-12-07-lp1-mint-plan-r8.22a.json --check docs/build/reports/lp1/drafts-r8.22a
2026-12-07T19:37:15Z exit=0 :: python3 scripts/claims/register.py --check
2026-12-07T19:37:15Z exit=0 :: bash scripts/check-living-docs.sh
2026-12-07T19:37:18Z exit=1 :: target/debug/hh-secret-scan scan docs/build/reports/lp1/drafts-r8.22a/external-2026-12-07.json docs/build/reports/lp1/drafts-r8.22a/phase-2-2026-12-07.json docs/build/reports/lp1/drafts-r8.22a/phase-3-2026-12-07.json docs/build/reports/lp1/drafts-r8.22a/phase-4-2026-12-07.json docs/build/reports/lp1/drafts-r8.22a/spend-2026-12-07.json docs/build/reports/lp1/2026-12-07-lp1-mint-plan-r8.22a.json docs/build/reports/archive/2026-12-07-ruled-dataset-scan-18191dc1.json docs/build/reports/archive/2026-12-07-dataset-scan-a1dc23f6.json
2026-12-07T19:37:18Z exit=0 :: target/debug/hh-secret-scan scan --fixture-registry scripts/secret-scan/benchmark-fixtures.json docs/build/reports/lp1/drafts-r8.22a/external-2026-12-07.json docs/build/reports/lp1/drafts-r8.22a/phase-2-2026-12-07.json docs/build/reports/lp1/drafts-r8.22a/phase-3-2026-12-07.json docs/build/reports/lp1/drafts-r8.22a/phase-4-2026-12-07.json docs/build/reports/lp1/drafts-r8.22a/spend-2026-12-07.json docs/build/reports/lp1/2026-12-07-lp1-mint-plan-r8.22a.json docs/results/dataset/2026-12-07-dataset-card.md docs/build/reports/dataset-acts/2026-12-07-req-xh-105-ruling.json
```

Every line exits 0 except the first secret-scan line (exit 1). Its 90 hits are 45 in DS-0c and 45 in DS-0d, all pattern `hf_token`, and all match detector and class label strings; both records carry the same five distinct label names, with the same counts, as the DS-0b record Item 2's transcript explains. No token value. The last line scans the five drafts, the plan, the corrected card and the ruling record with the fixture registry and exits 0. `test_mint.py` runs 22 legs (22 ok, the new [ruled] leg among them); the `test-check-site.sh` and `test-check-publication.sh` mutation batteries report OK.

<!-- agent-drafted:begin sha256=17a1050c1e30cc2952928e58af5b86af0cb27ae04af6a42527fb9f3a934f0434 -->
**Agent-drafted summary (not a decision).** R8.22a corrected the dataset card that DF-R8.22-1 named. The scanner now reads REQ-XH-105's status from a committed record of the GATE-G42 removal ruling, so the scans and the card state `removal{GATE-G42 2026-12-04T21:15:07Z}` instead of `pending_ruling`. The new card says the 362 raw_receipts and store_segment files are gone from `main` and that the two earlier revisions still serve them.

After your per-act confirmation, DS-4 uploaded the card as `README.md` (R3 `a1dc23f6`, `archive_verified`, only `README.md` changed); DS-4R was not needed. DS-0d scanned R3 (README.md clean; census 0 and 0).

The five drafts were re-minted from a plan that differs from R8.22's only in the dataset pin, the scan references, the card, the ticket and one clause of three reasons. Decision 1 now refers to the table in this section, not to Item 1's table; R8.23 lands these bytes.
<!-- agent-drafted:end -->

### Decisions requested (supersedes the list above)

1. REQ-LB-318: authorize the five re-minted drafts, by the sha256 in this section's records table, for R8.23 to land byte-equal — or redirect.
2. REQ-LB-343, DF-R8.22-2 (the public preview tree sha256): already ruled, GATE DECISIONS 2026-12-07T17:58:55Z "R8.23 appends it (Recommended)"; listed for completeness.
3. DF-R8.22-1 (the card's REQ-XH-105 status): dispositioned by the 2026-12-07T17:58:55Z pre-authorization "Insert row before GATE-G43 (Recommended)" and discharged by R8.22a (the corrected card above, uploaded by DS-4); listed for completeness.
4. ADR-0463 decisions 3, 10, 11 and the sentence wording: acknowledge — or redirect (unchanged).

## Card marker (DS-5) — appended by R8.22a 2026-12-07T21:33:08Z   <!-- dated append; nothing above is edited or deleted -->

Appended by R8.22a (claude-code/claude-opus-5-5/subagent) under the operator ruling "Bind numbers, DS-5 (Recommended)" (GATE DECISIONS 2026-12-07T20:28:05Z; ADR-0480). `Status:` stays PENDING and nothing above is edited. **For the decision, this section supersedes the records table, card, scans and decisions list of the section "Card correction (DF-R8.22-1) — appended by R8.22a 2026-12-07T19:37:40Z", and with it Item 1's table and Item 2's card and scan lines.** The first R8.22a drafts (`docs/build/reports/lp1/drafts-r8.22a/`) and R8.22's (`docs/build/reports/lp1/drafts/`) stay as records and are not landed. R8.23 lands only the bytes in the table below.

### Records (supersedes every records table above)

Minted by `python3 scripts/site/mint-publication.py docs/build/reports/lp1/2026-12-07-lp1-mint-plan-r8.22a-ds5.json --write docs/build/reports/lp1/drafts-r8.22a-ds5` from the path-only plan `docs/build/reports/lp1/2026-12-07-lp1-mint-plan-r8.22a-ds5.json` (sha256 `53c9686eaafcfc0c383f15fdb897e19e47f95b195a069690a5dd393ef44c083c`); `--check` re-mints the same bytes (transcript below). Layer: engineered (drafts; nothing published).

| landing path | draft path | sha256 | bytes | supersedes |
|---|---|---|---|---|
| `docs/results/publication/phase-2-2026-12-07.json` | `docs/build/reports/lp1/drafts-r8.22a-ds5/phase-2-2026-12-07.json` | `cb75ad09f425d0ef2074f2cebdec540ae096652fe91a1a90c56a561396ef0050` | 5497 | `phase-2-2026-11-20-flip.json` |
| `docs/results/publication/phase-3-2026-12-07.json` | `docs/build/reports/lp1/drafts-r8.22a-ds5/phase-3-2026-12-07.json` | `67c1e235b0d672b855d3018a53e447a87cebd3b1b3f0c53ca1bc81cbc4e626a5` | 5252 | `phase-3-2026-11-20-flip.json` |
| `docs/results/publication/phase-4-2026-12-07.json` | `docs/build/reports/lp1/drafts-r8.22a-ds5/phase-4-2026-12-07.json` | `40b8c05a6d4dd9f88f10133ca28d05a99178cd0f1ba7e73afba9744ba7302039` | 6971 | `phase-4-2026-11-28.json` |
| `docs/results/publication/external-2026-12-07.json` | `docs/build/reports/lp1/drafts-r8.22a-ds5/external-2026-12-07.json` | `dcf890048d37eac9f12b241bc0d0f3dda99ba35ae19faf734e427693e994fb4e` | 2504 | none (first record of the unit) |
| `docs/results/publication/spend-2026-12-07.json` | `docs/build/reports/lp1/drafts-r8.22a-ds5/spend-2026-12-07.json` | `afe390cab293e15670275776922c33bb8d22368bdc1ceeb62fb58f5341c82afb` | 2175 | none (first record of the unit) |

Phase-1 is not re-minted. Each draft supersedes the same head as before, carries `gate_row` "370 GATE-G43 (370_GATE-G43__lp1-publication.md)", `readout` this file and `recorded_at` 2026-12-07, and `supersession.ticket` R8.22a where it supersedes.

### The marked card and DS-5

- Card: `docs/results/dataset/2026-12-07-dataset-card.md` (sha256 `878b92ccb121910ac40af2faea2a0b1d0c305365c1c57e5a9c3e907f2b63f8c0`, 8,070 bytes, git blob `45bdb79c2e468635586c3e5e8d63c5f2dca34879`). It is the DS-4 card (`39d675b2…`, 8,040 bytes) plus one marker, ` <!-- cl:NR-07,NR-08,NR-09 -->`, at the end of paragraph 16. NR-07 reads the DS-0c scan's file count and role census, NR-08 the DS-0 R0 census of the two removed roles, NR-09 the length of the DS-3 receipt's file list (`count` derivation; ADR-0480). `bash scripts/ci/test-check-claims-trace.sh` passes.
- DS-5 ran 2026-12-07T21:03:31Z under the per-act confirmation of 2026-12-07T21:00:01Z; its act rows and act lines are in `docs/build/readouts/GATE-G42.md` § "Card marker act DS-5 and DS-5R" (cited here, not repeated). Result: R4 = `8803d5ef8b261931673f4dcb6ec2159ef4af6603`; `verify` reads `archive_verified` with read-back sha256 `878b92ccb121910ac40af2faea2a0b1d0c305365c1c57e5a9c3e907f2b63f8c0`; tree diff R3→R4 = {README.md modified} (1,146 files); `cardData.license` = `other`; receipts `docs/build/reports/archive/2026-12-07-launch-ds5-upload.json` and `docs/build/reports/archive/2026-12-07-launch-ds5-verify.json`. DS-5R not run.

### Dataset scans

- DS-0e (delta scan after DS-5): `docs/build/reports/archive/2026-12-07-dataset-scan-8803d5ef.json` (sha256 `d922240922b0f97f518a864f8dfb90cc035cba6e3cc7a6c8187f56af35eb609c`; API head R4 `8803d5ef`; base DS-0d; delta {README.md modified}; README.md scanned, 0 hits; census raw_receipts 0, store_segment 0; the ruled status, pinned to the ruling record).
- Every draft: revision R4, `secret_scan_ref` = `contamination_scan_ref` = DS-0e; `scan_refs` add DS-0e after the five dataset records of the first R8.22a set; `dataset_card_ref` = the marked card.

### Per-unit change against the first R8.22a drafts

A member-by-member JSON diff of each new draft against the same unit in `drafts-r8.22a/`:

- all five units: `dataset.revision` `a1dc23f6…` → `8803d5ef…`; `dataset.secret_scan_ref` and `dataset.contamination_scan_ref` DS-0d → DS-0e; `dataset_card_ref.sha256` `39d675b2…` → `878b92cc…` (same path); `scan_refs` gain DS-0e (`d9222409…`) at the end.
- phase-2, phase-3, phase-4 also: the dataset clause of `supersession.reason`, the rest of each reason byte-unchanged:
  - before: "the dataset pin moves to revision R3 (a1dc23f6), the head after the card-correction act DS-4 (R8.22a), which followed the GATE-G42 dataset acts DS-1 (card upload) and DS-3 (removal of the raw_receipts and store_segment members under the REQ-XH-105 removal ruling) and replaced the uploaded card with one that states that ruling; its DS-0d delta scan is both scan references (RC-2)"
  - after: "the dataset pin moves to revision R4 (8803d5ef), the head after the R8.22a card acts: DS-4 replaced the card uploaded by the GATE-G42 dataset acts DS-1 (card upload) and DS-3 (removal of the raw_receipts and store_segment members under the REQ-XH-105 removal ruling) with one that states that ruling, and DS-5 added the claims marker that binds its counts; its DS-0e delta scan is both scan references (RC-2)"
- external and spend: nothing else. No input, `inputs_digest`, page, label, ticket or supersedes value changed.

### Internal overlay preview tree sha256 (re-read)

`python3 scripts/site/build.py --inputs-overlay scripts/site/fixtures/overlay-lp1.json --out <scratch>` at `cb3beb8f` → 67 pages, tree sha256 `36837ecc2748366e54d6d7b292567198a17b43fa6c4d713dd4804dc62ab86219` (read 2026-12-07T21:05:23Z). It differs from the first R8.22a section's `3ecbcaf8…` only by the source commit the pages stamp: rebuilt at `dbc2fa09` the tree reproduces `3ecbcaf8…`, and with the 12-hex source-commit stamps normalized the two trees are equal page for page. The pages do not render the dataset card or the drafts. The public profile's tree stays with R8.23 (DF-R8.22-2). Layer: engineered (internal preview).

### Checker transcript (REQ-LB-321)

Run at `cb3beb8f` 2026-12-07T21:05:21Z–21:33:01Z (tools, plan, drafts and records committed; this section not yet committed). The list is the first R8.22a section's, with the plan and drafts of this section, plus `scripts/claims/tests/test_claims.py` and `scripts/ci/test-check-claims-trace.sh`, which R8.22's list omitted. Each line: start UTC, exit, command.

```
2026-12-07T21:05:21Z exit=0 :: bash scripts/check-site.sh
2026-12-07T21:05:27Z exit=0 :: bash scripts/check-site.sh --head
2026-12-07T21:06:10Z exit=0 :: bash scripts/check-site.sh --profile public
2026-12-07T21:06:18Z exit=0 :: bash scripts/check-site.sh --profile public --head
2026-12-07T21:06:51Z exit=0 :: bash scripts/check-publication.sh
2026-12-07T21:06:53Z exit=0 :: python3 scripts/site/tests/test_charts.py
2026-12-07T21:06:54Z exit=0 :: python3 scripts/site/tests/test_dataset_scan.py
2026-12-07T21:06:57Z exit=0 :: python3 scripts/site/tests/test_external.py
2026-12-07T21:07:17Z exit=0 :: python3 scripts/site/tests/test_extpages.py
2026-12-07T21:07:36Z exit=0 :: python3 scripts/site/tests/test_fp_seal.py
2026-12-07T21:07:36Z exit=0 :: python3 scripts/site/tests/test_glossary.py
2026-12-07T21:07:37Z exit=0 :: python3 scripts/site/tests/test_mint.py
2026-12-07T21:08:03Z exit=0 :: python3 scripts/site/tests/test_phase2.py
2026-12-07T21:08:08Z exit=0 :: python3 scripts/site/tests/test_phase2b.py
2026-12-07T21:08:09Z exit=0 :: python3 scripts/site/tests/test_phase34.py
2026-12-07T21:08:36Z exit=0 :: python3 scripts/site/tests/test_phase4c.py
2026-12-07T21:08:57Z exit=0 :: python3 scripts/site/tests/test_phasepages.py
2026-12-07T21:09:01Z exit=0 :: python3 scripts/site/tests/test_publication_relocations.py
2026-12-07T21:09:04Z exit=0 :: python3 scripts/site/tests/test_reader.py
2026-12-07T21:09:14Z exit=0 :: python3 scripts/site/tests/test_records.py
2026-12-07T21:09:18Z exit=0 :: python3 scripts/site/tests/test_scope.py
2026-12-07T21:09:19Z exit=0 :: python3 scripts/site/tests/test_sentences.py
2026-12-07T21:09:21Z exit=0 :: python3 scripts/site/tests/test_site.py
2026-12-07T21:09:23Z exit=0 :: python3 scripts/site/tests/test_sitedata.py
2026-12-07T21:09:25Z exit=0 :: python3 scripts/site/tests/test_sitepages.py
2026-12-07T21:09:32Z exit=0 :: python3 scripts/site/tests/test_tokens.py
2026-12-07T21:09:32Z exit=0 :: python3 scripts/site/tests/test_units.py
2026-12-07T21:09:45Z exit=0 :: python3 scripts/site/tests/test_verify_deploy.py
2026-12-07T21:10:10Z exit=0 :: python3 scripts/spend/spend_summary.py --check
2026-12-07T21:10:10Z exit=0 :: python3 scripts/external/hf_reference.py --check-offline
2026-12-07T21:10:11Z exit=0 :: python3 scripts/external/hf_reference_v2.py --check-offline
2026-12-07T21:10:13Z exit=0 :: python3 scripts/external/gap_extract.py --check-manifests
2026-12-07T21:10:13Z exit=0 :: python3 scripts/external/gap_analysis.py --check
2026-12-07T21:10:16Z exit=0 :: python3 scripts/dataset-scan.py --check
2026-12-07T21:10:19Z exit=0 :: python3 scripts/site/build.py --check
2026-12-07T21:10:19Z exit=0 :: bash scripts/ci/test-check-publication.sh
2026-12-07T21:10:45Z exit=0 :: bash scripts/ci/test-check-site.sh
2026-12-07T21:31:45Z exit=0 :: python3 scripts/site/mint-publication.py docs/build/reports/lp1/2026-12-07-lp1-mint-plan-r8.22a-ds5.json --check docs/build/reports/lp1/drafts-r8.22a-ds5
2026-12-07T21:31:46Z exit=0 :: python3 scripts/claims/register.py --check
2026-12-07T21:31:46Z exit=0 :: python3 scripts/claims/tests/test_claims.py
2026-12-07T21:31:46Z exit=0 :: bash scripts/ci/test-check-claims-trace.sh
2026-12-07T21:32:58Z exit=0 :: bash scripts/check-living-docs.sh
2026-12-07T21:33:01Z exit=1 :: target/debug/hh-secret-scan scan docs/build/reports/lp1/drafts-r8.22a-ds5/external-2026-12-07.json docs/build/reports/lp1/drafts-r8.22a-ds5/phase-2-2026-12-07.json docs/build/reports/lp1/drafts-r8.22a-ds5/phase-3-2026-12-07.json docs/build/reports/lp1/drafts-r8.22a-ds5/phase-4-2026-12-07.json docs/build/reports/lp1/drafts-r8.22a-ds5/spend-2026-12-07.json docs/build/reports/lp1/2026-12-07-lp1-mint-plan-r8.22a-ds5.json docs/build/reports/archive/2026-12-07-ruled-dataset-scan-18191dc1.json docs/build/reports/archive/2026-12-07-dataset-scan-a1dc23f6.json docs/build/reports/archive/2026-12-07-dataset-scan-8803d5ef.json
2026-12-07T21:33:01Z exit=0 :: target/debug/hh-secret-scan scan --fixture-registry scripts/secret-scan/benchmark-fixtures.json docs/build/reports/lp1/drafts-r8.22a-ds5/external-2026-12-07.json docs/build/reports/lp1/drafts-r8.22a-ds5/phase-2-2026-12-07.json docs/build/reports/lp1/drafts-r8.22a-ds5/phase-3-2026-12-07.json docs/build/reports/lp1/drafts-r8.22a-ds5/phase-4-2026-12-07.json docs/build/reports/lp1/drafts-r8.22a-ds5/spend-2026-12-07.json docs/build/reports/lp1/2026-12-07-lp1-mint-plan-r8.22a-ds5.json docs/results/dataset/2026-12-07-dataset-card.md docs/build/reports/dataset-acts/2026-12-07-req-xh-105-ruling.json
```

Every line exits 0 except the first secret-scan line (exit 1). Its hits are all `hf_token` label strings in the three dataset scan records DS-0c, DS-0d and DS-0e (45 each), the same five label names and counts as DS-0b; no token value. The last line scans the five drafts, the plan, the marked card and the ruling record with the fixture registry and exits 0.

<!-- agent-drafted:begin sha256=a149324a0ea016ff3d09f98564ae49b8c53d22be6d8060322c72860c5652137f -->
**Agent-drafted summary (not a decision).** The first corrected card failed the claims check in CI: its paragraph on the removal states counts (287, 75, 1,146, 244, 55, four 0s, 362) that no claim bound. Under your ruling "Bind numbers, DS-5", three NR rows now read each count from committed records (the DS-0c scan, the DS-0 census and the DS-3 receipt), and one invisible marker at the end of that paragraph binds them; no word of the card changed.

After your per-act confirmation, DS-5 uploaded the marked card (R4 `8803d5ef`, `archive_verified`, only `README.md` changed); DS-5R was not needed. DS-0e scanned R4 (README.md clean; census 0 and 0).

The five drafts were re-minted once more; against the first R8.22a set only the dataset revision, the scan references, the card's sha256 and one clause of three reasons changed. Decision 1 now refers to the table in this section; R8.23 lands these bytes.
<!-- agent-drafted:end -->

### Decisions requested (supersedes both lists above)

1. REQ-LB-318: authorize the five drafts of `drafts-r8.22a-ds5`, by the sha256 in this section's records table, for R8.23 to land byte-equal — or redirect.
2. REQ-LB-343, DF-R8.22-2 (the public preview tree sha256): already ruled, GATE DECISIONS 2026-12-07T17:58:55Z "R8.23 appends it (Recommended)"; listed for completeness.
3. DF-R8.22-1 (the card's REQ-XH-105 status): discharged by R8.22a (DS-4, then DS-5 for the claims marker under the 2026-12-07T20:28:05Z ruling); listed for completeness.
4. ADR-0463 decisions 3, 10, 11 and the sentence wording: acknowledge — or redirect (unchanged).

## Signature   <!-- appended at signing; nothing above is edited or deleted -->

Operator decision (verbatim, received 2026-12-07T22:43:03Z via the Claude Code orchestrator session's structured-question dialog): decision 1 (REQ-LB-318) "Authorize the five (Recommended)" (verbatim_sha256 dcefa0d1c84fb7722691feec0c0809be9a177e045e81405c0bf4f3704ae7a34e) — the five drafts of `docs/build/reports/lp1/drafts-r8.22a-ds5/` by the sha256 in the section "Card marker (DS-5)" records table (phase-2 cb75ad09…, phase-3 67c1e235…, phase-4 40b8c05a…, external dcf89004…, spend afe390ca…) are authorized for R8.23 to land byte-equal; phase-1 is not re-minted. Decision 4 (ADR-0463 decisions 3, 10, 11 and the registered sentence wording) "Acknowledge (Recommended)" (verbatim_sha256 fd3d9ce6ad037f20ed47742b08284c7fc91738fe6ff70bc7e08684f592236c2b).
Decisions 2 and 3 were ruled before signing: DF-R8.22-2 "R8.23 appends it (Recommended)" (GATE DECISIONS 2026-12-07T17:58:55Z); DF-R8.22-1 discharged by R8.22a (DS-4 under 2026-12-07T19:17:35Z, DS-5 under 2026-12-07T21:00:01Z).
GATE DECISIONS row: 2026-12-07T22:43:03Z · GATE-G43
Operator confirmation of agent-drafted text (verbatim, 2026-12-07T22:43:53Z): "Confirm all three (Recommended)" (verbatim_sha256 f5da9f15ff12e1baa173d2f59d8e6dcf2a15d0374a8b43f1c841c0f4ec69632f) — covers sha256:1aaefd5deb79, sha256:17a1050c1e30, sha256:a149324a0ea0
Signed by: the operator. Recorded by claude-code/claude-opus-5-5/orchestrator, which does not sign.

## Dated note — 2026-12-08T07:30:09Z (R8.23 landing commit; DF-R8.22-2)   <!-- dated append below the Signature; nothing above is edited, Status unchanged -->

Appended by R8.23 (claude-code/claude-opus-5-5/subagent; run ledger `docs/build/runs/R8.23.md`) under the ruling "R8.23 appends it (Recommended)" (GATE DECISIONS 2026-12-07T17:58:55Z). The LP1 landing commit is `a882b2afa913b8fc52f1f2c6f06f5728ed68445a` on `claude/harnessharness-r8.23-landing` (PR #468). It carries the five records of the "Card marker (DS-5)" table byte-equal (phase-2 `cb75ad09…`, phase-3 `67c1e235…`, phase-4 `40b8c05a…`, external `dcf89004…`, spend `afe390ca…`), and its paths are widened under GATE DECISIONS 2026-12-08T06:17:55Z. Rendered tree sha256 at that commit: sha256 over the sorted `<file sha256>  <path>` lines of `python3 scripts/site/build.py --out <dir> --profile <p>` (the `rehearse-landing.tree_sha256` reading), computed in a clean clone at `a882b2af` and reproduced for the internal profile in the build worktree:

- internal: `dcff6e24cdb67b401e1d342dba6c92599deb56d519168b3f9baa7f4acfe929e8` (96 files)
- public: `6af873548a1c66acdcb33986ab175163511622ef5e7fbf2cfd1d8a0109f20bd4` (96 files)

The pages embed the source commit (`a882b2afa913`), so a tree built at another commit differs. The replaced first build of commit C (`6d8e19c5`, force-pushed away under GATE DECISIONS 2026-12-08T06:17:55Z "Force-with-lease (Recommended)") is not cited.
