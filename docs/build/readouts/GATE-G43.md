# GATE-G43 — LP1 publication: five records · readout
Status: PENDING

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

## Signature   <!-- appended at signing; nothing above is edited or deleted -->
