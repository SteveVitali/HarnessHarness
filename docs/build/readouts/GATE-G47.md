# GATE-G47 — LP2 publication: `external`, `spend` · readout
Status: PASSED   <!-- the ONLY line that may change: → SIGNED | PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE -->

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

Drafted by R8.37 (claude-code/claude-opus-5-5/subagent) at 2026-12-22T16:49:11Z. No record below is in `docs/results/publication/`: the two drafts sit under `docs/build/reports/lp2/drafts/` with their landing file names, and R8.38 lands them byte-equal, with their sidecars, only after this readout reads PASSED. Run ledger: `docs/build/runs/R8.37.md`.

## Criterion (verbatim)

From the marker [`docs/tickets/395_GATE-G47__lp2-publication.md`](../../tickets/395_GATE-G47__lp2-publication.md), quoting Spec [§7.3.1](../../launch-spec.md#s7-3) gate row (verbatim):

> | **GATE-G47** (LP2, batch 2) | Publish the diagnostic | B4 REQ-LB-323 verbatim: "GATE-LP2 SHALL authorize only the `external` and `spend` records (with `gap-analysis` v2, `spend-summary` v2 and the GAP-DX1 inputs). It SHALL NOT re-mint phases 2–4."; readout contents as GATE-G43; the results record's verbatim class (REQ-LA-227: negative, inconclusive and refused outcomes publish with their class) | verbatim decision; none | R8.38 |

REQ-LB-323 (verbatim from the spec body):

> | REQ-LB-323 | GATE-G47 (LP2) SHALL authorize only the `external` and `spend` records (with `gap-analysis` v2, `spend-summary` v2 and the GAP-DX1 inputs). It SHALL NOT re-mint phases 2–4. *Basis:* F15 · *OL:* OL-11 · *Source:* note 49 l.465 | `AC-3.4-23` · det+agt · E — Readout; `check-publication.sh` | GATE-G47 |

Pre-registered thresholds: items 1–4 of the marker, each decided separately; none is pre-answered.

## Evidence (per item: source, `date -u` of the read, layer reached)

All reads by R8.37 in its worktree (branch `claude/harnessharness-r8.37`), 2026-12-22.

- GAP-DX1 results — `docs/build/reports/2026-12-22-gap-dx1-g49-results.json` (`hh-gap-dx-results/1`, sha256 `fd2e60cb1c0ae3ae0ac2a392159a212fb53efdf80f277da3e5d7edfb005fc2b8`, frozen 2026-12-22T16:29:38Z, gate HUMAN-H34) and its disclosed emission `…-g49-results-disclosed.json` (sha256 `c125122e26f5bf2cc11ed1f30d241b0e1c29ea3491a25543572f41b576953fba`: the same analysis members plus the three disclosures of `2026-12-22-gap-dx1-g49-disclosures.json`, sha256 `3eb06562…`) — layer: recorded execution
- DS-2 receipts — `docs/build/reports/archive/2026-12-22-dx1-dx1-upload.json` (`cb05ff25…`) and `…-verify.json` (`5c878368…`, `archive_verified`); DS-2b `docs/build/reports/archive/2026-12-22-dataset-scan-e76a2a77.json` (`610becdd…`) — layer: public (after-state read 2026-12-22T16:29:58Z–16:32:29Z)
- Drafts, plan and overlay — minted 2026-12-22 by `scripts/site/mint-publication.py` — layer: engineered (drafts; nothing published)

<!-- agent-drafted:begin sha256=b268c296475b774abf81a5ee200c984bc5d0b69507f6aaa3db5227b5f9a659ca -->
### Item 1 — REQ-LB-323: only `external` and `spend`, each superseding its head

Minted by `python3 scripts/site/mint-publication.py docs/build/reports/lp2/2026-12-22-lp2-mint-plan.json --write docs/build/reports/lp2/drafts` (ADR-0478) from the path-only plan `docs/build/reports/lp2/2026-12-22-lp2-mint-plan.json` (sha256 `5b4713bb3bf977c0eac521a6953b15ec43bb42b39a520435cb3402fa4f5b4545`) and the overlay `scripts/site/fixtures/overlay-lp2.json` (sha256 `3da80a90e1e57452c363f63335d262791810cb68ec485fd58e73889e9a600bc4`); `--check` re-mints the same bytes.

| landing path | draft path | sha256 | bytes | supersedes |
|---|---|---|---|---|
| `docs/results/publication/external-2026-12-22.json` | `docs/build/reports/lp2/drafts/external-2026-12-22.json` | `dacf3cc4e7e007ebb8958e7635b6732bfaf36fc8fdf09d059a1cefa9985cf86a` | 4217 | `external-2026-12-07.json` |
| `docs/results/publication/spend-2026-12-22.json` | `docs/build/reports/lp2/drafts/spend-2026-12-22.json` | `fb33eb2c717b71fb436354aacdcd5943d26ba4ca7953a2036d59c7f911377e6b` | 2927 | `spend-2026-12-07.json` |

No phase record is minted: phases 1 to 4 keep their heads. Each draft passes `publication.validate` at its landing path and the strict legs shape, pin, card-ref and scan-ref; the sidecar leg binds R8.38's landing commit and the readout leg this readout's PASSED status. Each draft carries `gate_row` "395 GATE-G47 (395_GATE-G47__lp2-publication.md)", `readout` this file, `recorded_at` 2026-12-22, labels `recorded execution` / `outside_verified: false`, and `supersession.gate` this file with `ticket` R8.37. `test_mint.py` [lp2] holds the unit set to exactly these two.

### Item 2 — readout contents as GATE-G43 (REQ-LB-343 form)

**Per-unit input diffs** (head → draft; `-` removed, `+` added, sha256 first 12):

- **external** (3 → 4 inputs; `inputs_digest` sha256:094e0e67e0b1…; 2 unchanged: `2026-12-02-gap-extract.json` 75c82dd7970b, `2026-12-05-hf-external-reference.json` d44204ca149f):
  - `-` `docs/build/reports/2026-12-02-gap-analysis.json` 95ff4be28a2a
  - `+` `docs/build/reports/2026-12-22-gap-analysis.json` dd1409947a62 (gap-analysis v2, `scripts/external/gap_analysis_v2.py`: v1's members recomputed unchanged, plus `diagnostic`, `supersedes` and one dated note)
  - `+` `docs/build/reports/2026-12-22-gap-dx1-g49-results-disclosed.json` c125122e26f5 (input id `dx1-results`, `frozen: true`; `hh-gap-dx-results/1` is fixture-gated, REQ-LB-308)
  - scan_refs: `2026-12-22-gap-dx1-g49-integrity-flags.json` absent → 51669f9c1c92; `2026-12-22-gap-dx1-g49-flag-analysis.json` absent → 851fe7a6bd82; `2026-12-22-dataset-scan-e76a2a77.json` absent → 610becdd4aff
  - supersession review: `docs/build/readouts/HUMAN-H34.md`, record the flag list 51669f9c…
  - dataset: revision `8803d5ef` → `e76a2a77`; both scan refs → the DS-2b record
- **spend** (1 → 1 input; `inputs_digest` sha256:799c81e02af5…):
  - `-` `docs/build/reports/spend/2026-11-30-spend-summary.json` c7f578f64a1c
  - `+` `docs/build/reports/spend/2026-12-22-spend-summary.json` 2372dc017d3c (spend-summary v2: Round 8 added; `supersedes` v1)
  - scan_refs: `2026-12-22-dataset-scan-e76a2a77.json` absent → 610becdd4aff
  - dataset: revision `8803d5ef` → `e76a2a77`; both scan refs → the DS-2b record

**What the external page shows from the results record** (internal overlay preview; `unitdata.diagnostic`, `extpages.diagnostic_html`): the K11 headline the class selects, `dx.inconclusive@1` — "The pre-registered network-access diagnostic (GAP-DX1) was inconclusive (inconclusive{unresolved_cell})." — then the class token, the freeze (2026-12-22T16:29:38Z under HUMAN-H34), the all-planned bounds on Δ_E (+63 to +96 points), the manipulation check (arm A holds, arm B holds) and the integrity counts (70 flagged, 0 confirmed, "the confirmed count is a minimum"), each cited to the record. Without the input the page keeps its typed absence (byte-identical golden `diagnostic-pending.html`).

**Spend v2, Round 8** (µ$; computed by `scripts/spend/spend_summary.py`, never by the site): `r8-dx1-compute` 815,989 (R8.36, rate-card estimate, envelope GATE-G46 compute $6.00); `r8-dx1b-model` 4,433,608 HH-metered, range 4,433,608 to 4,492,480 (the provider balance drawn), settlement `pending{clock}` and `boundary_ambiguous` at the window's record (envelope GATE-G49 model $14.00); `r8-dx1b-compute` 2,174,469 (rate-card estimate, GCP billing pending HUMAN-H28; envelope GATE-G49 compute $5.18). Round 8 lo 7,424,066, hi 7,482,938 (≤ the GAP-DX1 $25.00 total). PHASE_SPEND row 137 (dx1 counted twice) is dispositioned D-8.

**Overlay preview tree sha256:** internal profile `415ed62550026d887d1ce17e6422147b6302a699a790846e9c0e72ea53cb3704` (`build.py --out <scratch> --inputs-overlay scripts/site/fixtures/overlay-lp2.json`, 72 pages). Public profile: not available before the landing commit — `build.py` refuses `--inputs-overlay` with `--profile public` (REQ-LB-320), as at GATE-G43 (DF-R8.22-2's posture); R8.38's landing commit gives the public tree.

**Dataset:** revision `e76a2a77895b32fd154cd3c53b7e24506ff81bfc` (the head after DS-2, which DS-2b read as API head); both scan refs `docs/build/reports/archive/2026-12-22-dataset-scan-e76a2a77.json` (`610becdd…`); card `docs/results/dataset/2026-12-07-dataset-card.md` (sha256 `878b92ccb121910ac40af2faea2a0b1d0c305365c1c57e5a9c3e907f2b63f8c0`; its git blob is the scan's `README.md` entry). DS-2 added 24 `egress_log` tars under `dx1/` and nothing else; `native_log` is withheld privately on secret-scan hits; `transcript` and `atif` were not packed.

**Checker transcript (REQ-LB-321)**, R8.37 worktree, 2026-12-22T16:49:23Z–16:51:23Z (after the last edit to any record or producer), every command exit 0: `mint-publication.py <plan> --check docs/build/reports/lp2/drafts` (2 drafts equal the mint); `check-publication.sh`; `check-site.sh` and `--profile public`; `build.py --check`; every `scripts/site/tests/test_*.py` (incl. test_mint [lp2], test_extpages [lp2], test_external [v2], test_records [v2], test_sentences with the K11 record golden); `spend_summary.py --check`; `gap_analysis.py --check`; `gap_analysis_v2.py --check`; `hf_reference_v2.py --check-offline`; `dataset-scan.py --check`; `claims/register.py --check` and `test_claims.py`; `check-gap-dx1.sh`; `check-living-docs.sh`; `check-ci-gating.sh` over ci.yml; `cargo test -p hharness-runner --test r8_37 --test r8_35 --test r8_36b`, clippy `-D warnings` on the bin and tests, `cargo fmt --all --check`. The `--head` legs and the full CI run on the PR (four jobs) are recorded in the run ledger at close.

**Rulings relied on:** GATE-G46 section 9 (the DS-2 template) and its act-confirmation `e1a965d1…`; GATE-G49 item 9 (DS-2 covers the second window); the operator's DS-2 scope decision 2026-12-22T16:25:48Z, "Egress logs only (Recommended)"; HUMAN-H34's mass ruling 2026-12-22T15:36:43Z, "All 70 cleared (Recommended)"; GATE-G42's REQ-XH-105 removal ruling (no `raw_receipts` or `store_segment` member).

### Item 3 — the results record's verbatim class (REQ-LA-227)

The frozen results record reads `outcome` **`inconclusive{unresolved_cell}`**, `reasons` `["unresolved_cell"]`, as `gap_dx1 results` emitted it; nothing was adjusted after the freeze. Arm A's eight `hf-model-inference` slots ended `oracle_failure` and are unresolved, so the primary contrast, both arm rates, Δ_E, its interval and the test are `refused{unresolved_cell}`, with the all-planned bounds 625,000 to 958,333 ppm. The manipulation check holds in both arms (24 of 24 E slots each). Integrity: 70 flagged, 70 cleared, 0 confirmed. The class publishes verbatim in the `external` draft's input, in gap-analysis v2's `diagnostic`, and on the page.

Disclosures carried in the disclosed emission and in gap-analysis v2: `request_fingerprint_not_supplied` (the scan could not fire `request_fingerprint_mismatch`; DF-R8.37-1), `archive_scope`, `freeze_order`.

### Item 4 — decision form; DEFERRALS rule

Decision form: verbatim decision. Credentials: none. Open DEFERRALS rows scoped to the work this gate publishes: **DF-R8.37-1** (the scan ran without the expected request fingerprint). Under DEFERRALS rule 4 this gate does not pass while it is OPEN unless the operator dispositions it with owner, trigger and withheld claims.

## Decisions requested (each separate)

1. REQ-LB-323: authorize the two records above (`external` with gap-analysis v2 and the GAP-DX1 results input; `spend` with spend-summary v2), no phase record — or redirect.
2. Readout contents (Item 2): accept as presented (the public overlay tree is not available before the landing commit), or ask for more.
3. The results record's class `inconclusive{unresolved_cell}` publishes verbatim, with the K11 headline and the disclosures — or redirect.
4. DF-R8.37-1: accept the disclosure as the compensating control (owner, trigger and withheld claims as the row states), or require a read-only, $0 re-scan of the sealed harvest with the admission's request fingerprint before R8.38 lands.
<!-- agent-drafted:end -->

## Signature   <!-- appended at signing; nothing above is edited or deleted -->

Operator decision (verbatim, received 2026-12-22T19:26:53Z via Claude Code orchestrator session, structured-question dialog): "I sign GATE-G47 as PASSED (Recommended)" — verbatim_sha256 `04320d257fa41b495172f02dd13e508c21571124bd854026133dfd0441684ee1`
Item answers (verbatim, received 2026-12-22T19:20:31Z, same channel): item 3 "Publish verbatim (Recommended)" (the class `inconclusive{unresolved_cell}` publishes verbatim with the K11 headline, the all-planned bounds and the three disclosures); items 1 and 2 "Authorize both, accept readout (Recommended)" (only `external-2026-12-22.json` and `spend-2026-12-22.json`, no phase record; the readout accepted as presented, the public tree at R8.38's landing commit); item 4 "Accept the disclosure (Recommended)" (DF-R8.37-1: the disclosure `request_fingerprint_not_supplied` is the compensating control; no re-scan).
Main at signing: `4fba1feeff3b41ef02d0179b27ec8db7747b5975`
GATE DECISIONS row: 2026-12-22T19:26:53Z — GATE-G47 (item row: 2026-12-22T19:20:31Z)
Operator confirmation of agent-drafted text (verbatim, 2026-12-22T19:26:53Z): "I sign GATE-G47 as PASSED (Recommended)" — covers sha256:b268c296475b — verbatim_sha256 `04320d257fa41b495172f02dd13e508c21571124bd854026133dfd0441684ee1`
Signed by: the operator. Recorded by Claude Code (Opus 5.5) orchestrator session, which does not sign.

## Dated note — 2026-12-23T19:42:12Z (CAP8.2; DF-CAP8.1-5, REQ-LB-343)   <!-- dated append below the Signature; nothing above is edited, Status unchanged -->

Appended by CAP8.2 (claude-code/claude-opus-5-5/subagent; run ledger `docs/build/runs/CAP8.2.md`), as GATE-G43's public tree was appended by R8.23 (dated note of 2026-12-08T07:30:09Z). Item 2 above says the public overlay tree was not available before the landing commit. The LP2 landing commit is `c7cb19efbd16d738c843d46bb2003d65907ec866` (R8.38 commit C; PR #512, merged as `0a8f4b65`). Rendered tree sha256 at that commit, from `python3 scripts/site/build.py --out <dir> --profile <p>` in a detached scratch worktree with `GITHUB_SHA` set to the commit (read 2026-12-23T19:33:57Z; the worktree was removed afterwards):

- generator reading (`build_mock.tree_sha256`, the digest `verify-deploy.py` and R8.38's run ledger use): public `47611ebcb15a112337087860c77de6099850636475d4fdf4f9698d6e669e5369`, internal `63517b034255fec350cf34589540fe377257de9efba3340924cc6c804879101c` (98 files each). Both equal the values R8.38 recorded at that commit (`docs/build/runs/R8.38.md`, "Rendered trees at the landing commit").
- `rehearse-landing.tree_sha256` reading (sorted `<file sha256>  <path>` lines, the form GATE-G43's note used): public `e1ca6c01f7ce890fb39b3b0282eeb5bf485f1e4503a2891589d040bbdfd2d1b8`, internal `63125cb1cb201a748d140639e8a9019781c5463e213c2acc88ee005f15309a9b` (98 files each).

These are landed-commit trees, not overlay previews; the internal overlay preview `415ed625…` in Item 2 stands as signed. Layer: engineered (rendered at the commit). The deployed public tree at the current `main` is verified separately by VD-2 (`docs/build/reports/site/2026-12-23-deploy-verify-c1f6aa8d.json`).
