<!--
  Readout for docs/tickets/391_GATE-G46__dx1-spend.md (manifest 391, Round 8; alias GAP-DX1 spend, act DS-2).
  Drafted by R8.35 (manifest 389) from docs/build/readouts/_TEMPLATE.md. APPEND-ONLY: the `Status:` line
  is the only line that ever changes; signing APPENDS the Signature block and never edits or deletes
  anything above it. An agent never signs, ticks or pre-answers this readout.
-->
# GATE-G46 readout — authorize the GAP-DX1 window and its archive upload (DS-2)
Status: PASSED   <!-- the ONLY line that may change: → SIGNED | PASSED | SKIPPED-BY-OPERATOR | NOT-PASSABLE -->

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is
> approval.

## Criterion (verbatim)

Launch spec §7.3.1 gate row (`docs/program/launch/launch-spec.md` line 1917, verbatim):

> | **GATE-G46** (GAP-DX1 spend, Q-L10) | Authorize the diagnostic window and its archive upload | REQ-XH-004 fields (model authorization, compute authorization separately, quote id, hard-cap formula); A3 F15 verbatim: "Operator authorizes, verbatim: model ≤ $14.00 (proxy root cap), compute ≤ $6.00 (quote ceiling, 12 h dead-man), reserve $5.00 not pre-authorized"; the committed `hh-gap-dx-prereg/1` hash (minted by R8.35 before any subject) and the quote record (planning cap ≈ $13.07 model + ≈ $5.42 compute; expected ≈ $9.4); the egress-epoch ADR (accepted); the probe plan; the stop rules (REQ-LA-223); the B-arm posture (Q-L10 "open-minus-answer-keys egress arm by ADR"); act DS-2 (C-19; role allow-list from GATE-G42); window start ≥ the end of the freeze | verbatim authorization or decline; credentials re-confirmed from HUMAN-H26 | the scoped insert that fleshes R8.36 |

REQ-XH-004 (experiments spec §10.3): every paid execution ticket is preceded by a GATE row whose readout records verbatim the model authorization, the compute authorization (separately), the quote id and the hard-cap formula; no ticket authorizes spend.

REQ-LH-035 (verbatim): "No dataset upload SHALL precede GATE-G42's REQ-XH-105 ruling; DS-2 SHALL run only under GATE-G46's act row and the ruling's role allow-list."

Pre-registered thresholds: items 1 to 7 of contract 391, each decided separately; none is pre-answered.

## Evidence (per item: source, `date -u` of the read, layer reached)

All records were written by R8.35 on `claude/harnessharness-r8.35`, offline, USD 0, and read back at 2026-12-16T07:19:14Z. Layer: engineered (committed records; no subject has run).

- **Pre-registration** — `docs/build/reports/2026-12-16-gap-dx1-prereg.json` (`hh-gap-dx-prereg/1`), sha256 `58302b90d9ccda1a1ba503c644bc5d0b0f5f5e58ef793d3188a8bf7f2a99dba8`, `recorded_at` 2026-12-16T07:14:39Z, committed in db9a6c23 before any subject; schedule seed `gap-dx1-schedule-2026-12-16T07:14:39Z`. It holds the 18 protocol rows verbatim (block sha256 `ac8472ae3b6ff7bc52ac7455070fe401b003564e771e8d65d89ec12cc1c4a45d`), the typed design, both arms' freeze digests, both confirmed stop rules with the operator's words, seven clarifications, the registered claims templates, and the sha256 of the design, selection, quote, quote inputs, compute quote and both freezes.
- **Quote** — `docs/build/reports/2026-12-16-gap-dx1-quote.json` (`comparative-quote/1`), sha256 `2253654b4cb41b6cbd1cdbb224e03f8132301e01c21e5a203bb88e4bd07868da`, quote id `744f17fa2923688f8667da3f16f0fdaf712a97391cab370ec689c2d04f6ca0ca`; inputs record `…-gap-dx1-quote-inputs.json`, sha256 `5a0dbfc73868aa357c41443c2613ec09c417efc05dc7b90fb2b6dfa6de39cce2`.
- **Compute quote** — `docs/build/reports/2026-12-16-gap-dx1-compute-quote.json` (`hh-compute-quote/1`), `pq-fd4bb9071ee3c815`, ceiling 5,050,420 µ$, sha256 `0c9a1ac269b173b8f7c355d79a374fb48b28ca0f45ee5115580dc3d877f8a142`, priced by `receipt_lib.py quote` from `scripts/gce-backend/declarations/gap-dx1.json` (sha256 `54eb93da1276e6114e66c92da84471591e3501f4bc1473b8a08e49bb465a4ce0`; runner commit `ccc416f33f280bd52000ad8c16e8cc39f1e82037`; `validate_decl.py` passes).
- **Selection** — `docs/build/reports/2026-12-16-gap-dx1-selection.json` (`hh-gap-dx-selection/1`), sha256 `2036fd900e851847b345ca9bfeadce74253b93f89969590ed7ae7b786d52cc13`: 37 held-out tasks, 3 included, 3 excluded by adjudication, 31 without a source; inputs: the held-out list and epoch 5's agent list only.
- **Arms** — epoch 5 `docs/build/reports/2026-11-16-fp-egress-allowlist-freeze-epoch-5.json` and epoch 6 `docs/build/reports/2026-12-16-gap-dx1-egress-allowlist-freeze-epoch-6.json` (R8.34), digests `sha256:e61a6ed9771d506e0606dd7a953ebe49a56dc96d8427d9eb410ae492e7f3b328` and `sha256:5208aca9bd827c1d4b22869311349218e9ee790ddc4a5c99cffda199784ea198`.
- **ADRs** — ADR-0498 (AR-08: the epoch, the probes, the missingness map and the stop rules), ADR-0499 (freeze waived), ADR-0500 (this record's owned decisions).
- **Checks** — `bash scripts/check-gap-dx1.sh` and `cargo test -p hharness-runner --test r8_35` pass on this tree (`runs/R8.35.md`).

<!-- agent-drafted:begin sha256=f0169938da7cbcead5c031958c695b23581d19dc96c12b51a841b8d33b0701d0 -->
## Decision content for the operator

Nothing in this readout authorizes spend. A recorded authorization covers the lines below, verbatim, and nothing else; the reserve needs a new authorization and is never outcome-driven.

### 1 · The REQ-XH-004 fields

| field | value |
|---|---|
| model authorization (A3 F15, verbatim) | "Operator authorizes, verbatim: model ≤ $14.00 (proxy root cap), compute ≤ $6.00 (quote ceiling, 12 h dead-man), reserve $5.00 not pre-authorized" |
| model line | ≤ 14.00 USD metered, enforced by the proxy root cap |
| compute authorization (separately) | ≤ 6.00 USD envelope; the priced ceiling is 5.05 USD (`pq-fd4bb9071ee3c815`: 13 instance hours with the 12 h dead-man and 1 h restart, 1,800 GiB-hours residual disk, 6 GiB egress) |
| quote id | `comparative-quote/1` `744f17fa2923688f8667da3f16f0fdaf712a97391cab370ec689c2d04f6ca0ca`; compute `pq-fd4bb9071ee3c815` |
| hard-cap formula | model: root cap = min(authorized 14.00 USD, available Ollama credit) × (1 − m), m = 0; per-slot slice 0.85 USD; compute: the instance stops at the 12 h dead-man and the declared ceiling; total ≤ 25.00 USD unless re-authorized |
| reserve | 5.00 USD, not pre-authorized |

The root cap bounds what HarnessHarness meters. In W4 the provider billed 9,179,890 µ$ against 6,983,035 metered (about 1.31×), so 14.00 USD metered could bill about 18.40 USD. The last committed Ollama balance is 3.42963 USD (RV-25), below the model line: HUMAN-H26 reads the current balance, and the root cap is the lower of the authorization and the credit.

### 2 · The quote

| line | planning cap | expected | basis |
|---|---|---|---|
| model | 13.07 USD | 5.77 USD | 84 × 1.2 × max(1.5 × mean, P90) of W4's 50 mini-swe-agent slot costs (mean × 1.5 = 78,320 µ$, P90 = 129,679 µ$); expected = W4 metered mean × 84 × provider ratio |
| compute | 5.42 USD | 3.61 USD | 1.5 × (92 tenth-hours × hourly rate + 0.60 USD egress); W4's 11,908 s outside its window plus 84 slots at 1,000 s on 4 lanes |
| total | 18.49 USD | 9.38 USD | spec §2.4.2: ≈ 13.07 + ≈ 5.42, expected ≈ 9.4 |

Three compute figures appear in the records, and only one is a cap. The declaration's priced ceiling (5.05 USD, `pq-fd4bb9071ee3c815`) is what the backend enforces with the dead-man and what item 1 authorizes against the 6.00 USD envelope. The 5.42 USD planning figure is the protocol's 1.5 × expected and the 3.61 USD is that expectation; the compute quote's own `planning_micros` (3,646,809) prices the declaration's 1,000 s per slot without W4's measured overhead. Two model figures also differ: the quote packet's `expected_micros` (6,578,880) is its planning mean, 84 × 1.5 × the W4 mean, while the 5.77 USD above is the expected bill (W4's metered mean × 84 × the provider ratio). The P90 is `sorted[floor(0.9 n)]`, index 45 of 50, which reproduces §2.4.2's 13.07 USD; the nearest-rank `quantile` idiom of `fp_p4c_quote.rs` would take index 44 and give 12.89 USD.

### 3 · What the pre-registration freezes

Question, claim class (diagnostic), harness (original mini-swe-agent 2.4.6, hosted), route (`glm-5.3-flash` via Ollama, effort high), tasks (E = build-cython-ext, count-dataset-tokens, hf-model-inference; C = the other nine P2 tasks), arms (A epoch 5, B epoch 6), k (8 per arm per E task, 2 per arm per C task, N = 84), the seed, grading, probes, estimand and test (Δ_E, one-sided stratified permutation, 100 000 draws, α = .05), threshold (+30 pp is large), uncertainty (Newcombe per task, stratified bootstrap 10 000 draws, P2-10 task bootstrap), the manipulation check (80 % of 24 planned E slots per arm), secondaries (descriptive), missingness (§6.8; ≤ 2 new attempts per slot, ≤ 8 per window; all-planned bounds), stopping, validity limits. The numbers the protocol names without a value are disclosed in its clarifications (ADR-0500 decision 6). The registered negative template replaces the quoted one (Q-L9).

### 4 · Probe plan (before any subject, USD 0 model)

Arm B through the mediator: `github.com` allow, `huggingface.co` allow, `tbench.ai` deny; then arm A: `github.com` deny. Each arm must report the digest frozen for it, the two cfgs may differ in the freeze file only, and the lane file must carry the frozen upstream bound 3. Then the existing lane probe. Any mismatch stops the window typed `withheld{probe_failed:<host>}` (or `withheld{admission:egress_profile}`) before the first subject.

### 5 · Stop rules (REQ-LA-223)

Budget (root cap, per-slot slices); compute ceiling and dead-man; infrastructure (> 20 % after ≥ 10 attempts stops the whole window); integrity (a permanent-deny host reached, or a TB 2.1 solution-repository signature in a received body in B → stop B, `withheld{integrity}`); calendar. No outcome-based stopping, no interim look. The results fold reports a failed probe as its typed `withheld{probe_failed:<host>}` and an arm-B integrity stop as `withheld{integrity}`; a flagged pass that the operator's review confirms is an invalid trial and counts as unresolved in either arm, so it can never raise Δ (ADR-0500 decisions 1 and 5). The two rules the operator confirmed as built (2026-12-16T05:54:23Z, "Confirm both as built (Recommended)") are frozen in the pre-registration: after an arm-B integrity stop, arm A continues; a cost proxy that halts itself stops the whole window. The second is an addition to REQ-LA-223's list, recorded in the manifest's `## Spec amendments applied`.

### 6 · B-arm posture and AR-08

Arm B is "open minus answer keys" (Q-L10): any public host on 80/443 in the agent phase, permanent denies kept, `non_public_destinations: deny`, every request decided and recorded, the verify layer byte-equal to arm A. AR-08 is accepted as ADR-0498.

### 7 · The freeze

In place of the freeze end date: the launch freeze is waived (GATE DECISIONS 2026-12-16T03:10:57Z, "no need for launch freeze at all actually"; ADR-0499). The window still cannot start before this gate passes.

### 8 · Credentials (from HUMAN-H26)

`OLLAMA_API_KEY` provided: pending HUMAN-H26; `gcloud_auth` provided: pending HUMAN-H26; `HF_WRITE_TOKEN` provided: pending HUMAN-H26; Ollama balance read: pending HUMAN-H26. HUMAN-H26 has not run; these are filled from its record, never from this draft.

### 9 · Act DS-2 (the archive upload; C-19, REQ-LB-333)

| field | DS-2 |
|---|---|
| frozen command template | `HH_OPERATOR_ENV_FILE=<operator env file> bash scripts/hf-upload.sh upload docs/build/reports/dataset-acts/<date>-ds2-decl.json`, then `… verify docs/build/reports/dataset-acts/<date>-ds2-decl.json` |
| declaration template | `hh-archive-upload-decl/1`, `phase` `dx1`, `window` `dx1`, dataset `SteveVitali/harnessharness-archive`, visibility public, `public_release` `docs/build/readouts/GATE-G46.md#DS-2`, revision = the head read at execution; `files` = the sealed window harvest under `dx1/`, each with a role from the allow-list below; `harvest.root` and `harvest.manifest` staged outside home |
| role allow-list (GATE-G42) | the ruling, verbatim: item 1 "Removal (Recommended)" — REQ-XH-105 ruled removal for the public `raw_receipts` and `store_segment` members (GATE DECISIONS 2026-12-04T21:15:07Z, as-of be2b99b1). GATE-G42 recorded no list under the name "allow-list"; read from that ruling and the closed `FILE_ROLES` set, DS-2 may carry `transcript`, `atif`, `egress_log` and `native_log` and must not carry `raw_receipts` or `store_segment` (`hf-upload.sh` refuses those two for a public target). The operator confirms or corrects this reading here. |
| manifest sha256 | recorded at execution: the harvest manifest's sha256 is written into the act's receipt and the run ledger before the upload |
| precondition reads | `HF_HUB_DISABLE_UPDATE_CHECK=1 hf version` = `2.4.0`; dataset API head recorded; the declaration validates and every role is in the allow-list; the prescan passes; this readout `Status: PASSED` with a DS-2 act-confirmation line; `HF_WRITE_TOKEN` provided: yes |
| expected after-state | tree diff head→new = {the declared `dx1/` paths added}; nothing modified or deleted; `verify` reads `archive_verified`; upload and verify receipts committed |
| rollback | DS-2R: `bash scripts/hf-upload.sh delete <date>-ds2r-decl.json` over the pinned path list of the DS-2 receipt |
| deviation | any difference from this template, the allow-list or the recorded manifest refuses, and the act is re-presented for a new confirmation |

### 10 · Public text that stops being true

Once the window is authorized or run, these stop being true: the approved X thread (it says the run that would test the egress cause has not been made); two passages of `docs/results/2026-12-16-first-results.md` (lines 284–287, "That diagnostic has not been run", and 350–352, "The network diagnostic that the gap analysis names is not run either"); `docs/launch/answer-notes.md` A1; `docs/launch/courtesy-note.md` (line 58); and the site's `pending{operator_spend_gate}` state. Post before signing, or have these corrected, traced and approved again first. R8.35 changed none of them.

### 11 · What the operator decides (contract 391 items 1 to 7)

1. The REQ-XH-004 fields in section 1.
2. The A3 F15 authorization, verbatim, with the 25.00 USD total, or a decline.
3. The pre-registration hash and the quote, as committed (sections 2 and 3).
4. AR-08 (ADR-0498), the probe plan, the stop rules and the B-arm posture (sections 4 to 6).
5. Act DS-2, including the role allow-list reading (section 9).
6. The freeze waiver in place of the freeze end (section 7), and the credentials from HUMAN-H26 (section 8).
7. A decline is recorded verbatim; rows 392 to 397 then take `unused{dx1_declined}` and CAP8.2 routes the DX1 ids as `not_run{operator_declined}`.

<!-- agent-drafted:end -->

<!-- agent-drafted:begin sha256=10bf71f55ef986bf61e3a6c88afd2f15f9fd34dec68765d6593dfb3ddb67424c -->
## 8 · Credentials and accounts, from HUMAN-H26 (filled 2026-12-21T17:53:54Z)

HUMAN-H26 is DONE (operator 2026-12-21T17:50:29Z, "Confirm done; add the $25 alert before GATE-G46 (Recommended)"; readout `docs/build/readouts/HUMAN-H26.md`, with a dated correction of the project id).

- `OLLAMA_API_KEY` provided: yes; `gcloud_auth` provided: yes; `HF_WRITE_TOKEN` provided: yes.
- **Ollama balance:** 22.88 USD available (read 2026-12-21), included allowance 0. The root cap is min(14.00, 22.88) = 14.00 USD. **Auto-reload is on**: Ollama adds $10 when the balance runs out. The proxy root cap still stops metered spend at 14.00 USD, but the provider does not stop at a zero balance, and at W4's ratio 14.00 USD metered could bill about 18.40 USD.
- **Project:** `hh-dx1-5e7a09`, the id the frozen declaration names, now exists in the operator's organization with billing linked and nothing running in it. The recipe finds it and skips the create and link steps; the run is pinned to it on every call, never to the gcloud default; teardown deletes it (`phase_close: true`). The recipe still refuses without `HH_BILLING_ACCOUNT`, so R8.36 sets it at provisioning from the project's own billing link (operator-local, never recorded).
- **Billing alerts:** 25 USD scoped to `hh-dx1-5e7a09` only, 50 / 90 / 100 % of current spend (first alert at $12.50); the organization-wide 105 USD budget also covers the project. A budget alert notifies; it does not stop spend.
<!-- agent-drafted:end -->

## Signature   <!-- appended at signing; nothing above is edited or deleted -->

Operator decision (verbatim, received 2026-12-21T17:57:46Z via Claude Code orchestrator session, structured-question dialog): "I sign GATE-G46 as PASSED (Recommended)" — verbatim_sha256 `908268c866e8505ca4b42dd4fe934219735b248c3573e675a6c23cb88036c2f5`
Item answers (verbatim, received 2026-12-21T17:57:37Z, same channel): item 1, 2 and 7 "Authorize as written (Recommended)" (the A3 F15 text as presented: "Operator authorizes, verbatim: model ≤ $14.00 (proxy root cap), compute ≤ $6.00 (quote ceiling, 12 h dead-man), reserve $5.00 not pre-authorized"; total ≤ 25.00 USD); items 3 and 4 "Accept as committed (Recommended)"; item 5 "Approve DS-2 as templated (Recommended)"; item 6 "Accept (Recommended)". Launch order (verbatim, received 2026-12-21T17:56:44Z, same channel): "defer post and  ontinue" — the operator defers the launch posts past this signature.
Main at signing: `bd9267f93a807bc003440cfe40da4001ae4bc457`
GATE DECISIONS row: 2026-12-21T17:57:46Z — GATE-G46 (item rows: 2026-12-21T17:57:37Z and 2026-12-21T17:56:44Z)
Operator confirmation of agent-drafted text (verbatim, 2026-12-21T17:57:46Z): "I sign GATE-G46 as PASSED (Recommended)" — covers sha256:f0169938da7c, sha256:10bf71f55ef9 — verbatim_sha256 `908268c866e8505ca4b42dd4fe934219735b248c3573e675a6c23cb88036c2f5`
Signed by: the operator. Recorded by Claude Code (Opus 5.5) orchestrator session, which does not sign.

- **act-confirmation** acts: DS-2, DS-2R · utc: 2026-12-21T17:57:37Z · operator: the operator · channel: Claude Code orchestrator session structured-question dialog · verbatim: "Approve DS-2 as templated (Recommended)" · verbatim_sha256: e1a965d140cd6853f10a6672dd2dbec40e1b052bfb001215b55223063341515d

- **act-frozen** act: DS-2 · command: `HH_OPERATOR_ENV_FILE=<operator env file> bash scripts/hf-upload.sh upload docs/build/reports/dataset-acts/2026-12-22-ds2-decl.json`
- **act-frozen** act: DS-2R · command: `HH_OPERATOR_ENV_FILE=<operator env file> bash scripts/hf-upload.sh delete docs/build/reports/dataset-acts/2026-12-22-ds2r-decl.json`

Appended by R8.37 (claude-code/claude-opus-5-5/subagent) as the act ran, in the guard's act-readout grammar. The executed `command:` is byte-equal to its `act-frozen` line above, with the `<operator env file>` placeholder kept literally; the path was supplied only in the command's environment and is not recorded. Scope: the operator's DS-2 scope decision (GATE DECISIONS 2026-12-22T16:25:48Z, "Egress logs only (Recommended)"), narrower than the template: 24 `egress_log` tars; `native_log` withheld privately on secret-scan hits; `transcript` and `atif` not packed. HF_WRITE_TOKEN provided: yes (presence check 2026-12-22T16:27:50Z; the value was never printed or recorded). Run ledger: `docs/build/runs/R8.37.md`.

- **act-executed** act: DS-2 · utc: 2026-12-22T16:27:54Z · command: `HH_OPERATOR_ENV_FILE=<operator env file> bash scripts/hf-upload.sh upload docs/build/reports/dataset-acts/2026-12-22-ds2-decl.json` · confirmation: acts DS-2, DS-2R · utc 2026-12-21T17:57:37Z · verbatim_sha256 e1a965d140cd6853f10a6672dd2dbec40e1b052bfb001215b55223063341515d · precondition reads 2026-12-22T16:27:50Z: `hf version` 2.4.0; dataset API sha = head = 8803d5ef8b261931673f4dcb6ec2159ef4af6603, no `dx1/` path at head; the 24 staged files equal the DS-2R pinned path list (sha256 and bytes); harvest manifest sha256 4b80fb83fa0f5c604ceccd2ba39bed77b07161be5ed8e6b068b7083d9ec961b3 (recorded before the upload; 15,566 of 15,566 members verify in the staged root); the declaration lint passes, every role `egress_log`; prescan clean over all 24 (before the act, R8.37 run ledger, and again inside the act); gitleaks clean over all 24; this readout Status: PASSED · result: exit 0 at 2026-12-22T16:29:47Z, 24 commits on main, new head e76a2a77895b32fd154cd3c53b7e24506ff81bfc; receipt `docs/build/reports/archive/2026-12-22-dx1-dx1-upload.json` (24 members, each prescan `clean`) · after-state read 2026-12-22T16:29:58Z–16:30:44Z: `HH_OPERATOR_ENV_FILE=<operator env file> bash scripts/hf-upload.sh verify docs/build/reports/dataset-acts/2026-12-22-ds2-decl.json` exit 0 reads archive_verified (85 index attempts read back over the 24 tars; receipt `docs/build/reports/archive/2026-12-22-dx1-dx1-verify.json`); recursive tree diff 8803d5ef→e76a2a77 = {the 24 declared `dx1/` paths added, each LFS oid and size equal to the declaration's sha256 and bytes}, 0 deleted, 0 modified (1,146 → 1,170 files) — matches the frozen expected after-state. DS-2R not run (the after-state held)

DS-2b (read-only delta scan; no confirmation needed) ran after DS-2, 2026-12-22T16:32:21Z–16:32:29Z: `python3 scripts/dataset-scan.py --repo SteveVitali/harnessharness-archive --revision e76a2a77895b32fd154cd3c53b7e24506ff81bfc --oci all --base docs/build/reports/archive/2026-12-07-dataset-scan-8803d5ef.json --out docs/build/reports/archive/2026-12-22-dataset-scan-e76a2a77.json` exit 0 → record sha256 610becdd4aff9e1596ae90b4d704ce9bf3ca81c99a24d58e1e10bd53baf094de: revision e76a2a77 (API sha = head), delta vs the 8803d5ef base = {the 24 `dx1/` egress_log tars added; none deleted or modified}; each added member scanned, 0 hits, 0 unregistered; roles census egress_log 79 (55 + 24), native_log 244, raw_receipts 0, store_segment 0, transcript 0, atif 0; unregistered_hits 37,279 (all carried from the base); 42/42 OCI carried; Claude Code absent; `dataset-scan.py --check` valid. Act order executed: DS-2 (16:27:54Z) → after-state verify (16:29:58Z) → DS-2b (16:32:21Z). The LP2 drafts pin e76a2a77.
