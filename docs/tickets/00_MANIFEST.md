<!-- docs/tickets/00_MANIFEST.md (BM-MANIFEST-01..04). Written by decompose-spec. COMPLETE ON ITS OWN:
     a human with a terminal can drive the chain from it without the ledger. -->
# harnessharness manifest — the ticket chain

> **Committed contract record.** These ticket docs are a derived build artifact; they *cite*
> the spec and its requirement ids, they do not copy the design. This chain table is
> authoritative if it and a filename ever disagree.
> **Cite, don't copy — the spec amendment protocol.** To change a requirement: amend
> `spec/CANONICAL_SPEC.md`; bump its version/delta; requirement ids are append-only; add a
> `## Spec amendments applied` line (date · section · before/after or pointer · approver · ADR);
> write an ADR when a design decision changes; then update the affected tickets' Load/AC lines.
> **Deferrals companion.** `DEFERRALS.md` in this directory — read it first every run.

companions: DEFERRALS.md, _TEMPLATE.md
req_id_pattern: R-2\.[0-9]+\.[0-9]+[a-z]?

## How to build
Stacked-PR chain. Rules: (1) go in table order; (2) between tickets, stay on the previous
ticket's branch so PRs stack; (3) STOP at every GATE row (GATE-G1/G2/G3, GATE-ACCEPT, GATE-G4) until the
operator reads it out — never guessed past; (4) HUMAN rows (HUMAN-H1/H2, Round-2's H3/H4) are operator work —
start them when the table reaches them and never let a code ticket silently block on one (open a
`DEFERRALS.md` row and continue). Run line, per row:
`implement-spec spec=docs/tickets/<file> <per-ticket flags>`. `orchestrate-build` drives this from
`docs/build/LEDGER.md`; a human can drive it by hand from this table alone.

The spine is the spec's **§9 staged build ladder** (Stage 0 → 6d), core-first (C0 → C4): every
ticket is one scope-item **slice at one stage** (§4.4 both DAG tables), cut on the weakest-coupling
subsystem seam. Ordering follows the §4.4 topological order (`tier_violations=[]`, `cycles=[]`).

## Human prerequisites
**HUMAN-H1 — Bind the surface (E3) ecosystem for generated clients (OQ-130 / WS-K2)** (Stage 4). Blocks: S4.10 (read-only web instrument), S5.7 (web-surface editing), S5.8 (surface ecosystem + compat). A code ticket reaching these before the binding records a `DEFERRALS.md` row (proxy = the SDK generated client) and reports 'gate pending' — never a failure. Exit: The surface ecosystem is bound (an ADR-0050 amendment-log row exists) and the read-only web instrument's generated clients build under the drift check.

**HUMAN-H2 — Provision a real issue-tracker + signed webhook for the Stage-5 fleet adapter** (Stage 5). Blocks: S5.6 (fleet adapters). If not provisioned, S5.6 runs against the Stage-4 fixture adapter and opens a `DEFERRALS.md` row (proxy = fixture adapter) — never a fabricated pass. Exit: The real tracker + signed webhook are provisioned and the fleet adapter's capability probe succeeds; credentials are broker-held (never in a ledger).

**HUMAN-H3 — Provision the foreign-verification environment** (Round 2). Blocks: R2.21's foreign
cells only (the offline packaging proceeds regardless). If unprovisioned when the chain reaches row
129, R2.21 lands its offline half and the named DF rows carry dated 'environment pending' notes —
the foreign-verification claims stay withheld, never fabricated.

**HUMAN-H4 — R2 cross-camp reviewer signature** (Round 2). Blocks: the DF-S0.3-3 residual (BL-02);
gates no code ticket. Carried through GATE-ACCEPT's accepted-deviations set — a second deferral
needs the operator's explicit words; dispositioned at GATE-G4.

**HUMAN-H5 — Rule the crypto-dependency posture** (Round 3). Blocks: R3.7/R3.8 (skeletons — BL-19
`dpop` PoP verify + `wrapped_long_lived`; BL-45 per-event AEAD + the R-2.8.6 legs). The legs need
an asymmetric verifier / AEAD construction the pure-std workspace lacks; the ruling picks
in-workspace construction, a deps-contract amendment (by ADR), or permanently typed-refused.
Withheld until ruled: any proof-of-possession or encryption claim — the typed refusals stand as
the honest answer. Exit: a recorded disposition; the skeletons fleshed or dispositioned.
**RULED 2026-10-14 (operator): disposition (b) — a vetted external crypto crate
(ring/aws-lc/rustls family) is admitted.** The dep-choice ADR lives inside R3.7's contract
(names the crate + a ≥7-days-published pinned version + the admitted scope); R3.8 consumes or
extends by sibling ADR. R3.7/R3.8 fleshed to real tickets same-day; this marker is the ruling's
record, no longer a pending gate.

**HUMAN-H4 — decline recorded 2026-10-20 (operator): "Record a decline instead"** — supersedes the 14:21Z
"I'll name a reviewer"; R4.15 records the decline verbatim and closes DF-S0.3-3 / BL-02 waived-by-ADR.

**HUMAN-H6 — Live-leg provisioning** (Round 4, row 149b). Blocks: every live leg (R4.5a…L4.6a). Owner: operator; scheduled
before R4.5a (ruling: provisioning "Now, interactively"). NAMES only in `~/.config/harnessharness/live.env` (a symlink to a
gitignored `.env` in the operator's main checkout); records
say `provided: yes/no`. Round-4 override: a live ticket finding a NAME unprovisioned STOPS and asks — no D-row.
**Orchestrator pre-flight (amend (b), 2026-10-20):** once H6 is ticked, before dispatching R4.5a the orchestrator runs one
names-only yes/no check over every NAME the round needs — `scripts/live-verify.sh --check-names --all` if it exists, else
the literal shell check spelled out in `149b_HUMAN-H6__live-provisioning.md` — and any `provided: no` stops and asks.

**HUMAN-H7 — Public launch acts** (Round 4, row 167a). Blocks: R4.18. Trigger: R4.17 after GATE-G6 PASSED. Merge the
stack, protect `main`, tag `v0.1.0` → release, `cargo publish` in order, repo metadata, the DONE flip. Amend (b): protect
first, merge bottom-up via checks-required merges only, wait for the full CI matrix + gitleaks green on `main` HEAD, record
the merged-main SHA, then tag it; any gitleaks finding → rotate first, history-rewrite decision recorded verbatim.


**Round 6 HUMAN rows (experiments first pass)** — owner: the operator; each marker names its trigger, exit and withheld claims; credentials are recorded `provided: yes/no` only.
- **HUMAN-H12** (`285_HUMAN-H12__pages-enable.md`): Enable GitHub Pages (Source: GitHub Actions)
- **HUMAN-H13** (`288_HUMAN-H13__billing-alert.md`): GCP billing alert (default $20; 50/90/100 %); billing account and controller `gcloud` auth `provided: yes`; recipients `provided: yes`
- **HUMAN-H14** (`299_HUMAN-H14__account-setup.md`): Pre-FP-S account setup, one operator batch with three items: (1) Ollama automatic usage billing off (or meter-only recorded), exclusivity per window, `OLLAMA_API_KEY provided: yes` in `HH_OPERATOR_ENV_FILE`; (2) HF data…
- **HUMAN-H15** (`311_HUMAN-H15__credit-purchase.md`): Ollama credit purchase (≤ $10) only if the FP-E quote needs it; A_eff re-declared; readout `Status: NOT_NEEDED` otherwise
- **HUMAN-H16** (`315_HUMAN-H16__flagged-review.md`): Flagged-pass review: dispositions with excerpt hashes before the results freeze; `Status: DEFERRED` + DF id withholds the freeze claim
- **HUMAN-H17** (`318_HUMAN-H17__dataset-flip.md`): HF dataset visibility flip after both scans; revision pinned; `Status: DEFERRED` + DF id withholds the viewer claim
- **HUMAN-H18** (`320_HUMAN-H18__billing-reconcile.md`): Consolidated billing reconciliation: one dated entry per window (W1, W2, W3, Wc, W4), each a billing read ≥ 24 h after that window’s teardown, appended as soon as it is due; W3/Wc entries `N/A` when the window did not r…

**Round 7 HUMAN rows (§8.x second pass)** — owner: the operator.
- **HUMAN-H21** (`334_HUMAN-H21__r7-billing.md`): Round-7 billing/settlement reconciliation — one dated entry per executed window ≥ 24 h post-teardown (the H18 consolidated pattern); billed-figure claims withheld until the entries land

**Round 8 HUMAN rows (launch readiness)** — owner: the operator; each marker names its owner, trigger, exit and withheld claims verbatim from the [launch spec](../launch-spec.md) §7.3.2; credentials are recorded `provided: yes/no` only; merges happen only at the three merge-checkpoint rows or at the operator's discretion (NQ-2, RI-15).
- **HUMAN-H22** (`375_HUMAN-H22__merge-checkpoint-1.md`): Merge checkpoint 1: stack through R8.26; Pages deploys
- **HUMAN-H23** (`382_HUMAN-H23__merge-checkpoint-2.md`): Merge checkpoint 2: launch candidate
- **HUMAN-H24** (`384_HUMAN-H24__pre-launch-acts.md`): Human cold reader + courtesy note (≥ 72 h before posting) + operator day-0 texts traced (per Q-L73)
- **HUMAN-H25** (`386_HUMAN-H25__posts-triage.md`): Dating-only commit (per Q-L69) + operator posts + first-week triage; freeze to day 7
- **HUMAN-H26** (`390_HUMAN-H26__dx1-accounts.md`): DX1 account readiness
- **HUMAN-H27** (`393_HUMAN-H27__dx1-integrity.md`): DX1 integrity review
- **HUMAN-H28** (`397_HUMAN-H28__dx1-reconcile.md`): DX1 billing reconciliation + merge checkpoint 3

## The chain

| # | file | phase | kind | scope | gate |
|---|---|---|---|---|---|
| 1 | `001_S0.1__toolchain-codegen.md` | Stage 0 | ticket | Bind the E1 kernel/helper ecosystem and stand up the repository layout, CI, and the sche… | — |
| 2 | `002_S0.2__hand-authored-baseline.md` | Stage 0 | ticket | A hand-authored `react/minimal` definition runs one headless coding task end-to-end thro… | — |
| 3 | `003_S0.3__stage0-spikes.md` | Stage 0 | ticket | Run the S1/S2 measurement spikes — fan-out/footprint (C5/C7) and boundary-crossing cost… | — |
| 3a | `003a_S0.3b__cross-candidate-online-spike.md` | Stage 0 | ticket | Cross-candidate / MCP-ACP **online** measurement spike — closes the machine cells of DF-S0.3-1/-3 (inserted 2026-09-15) | — |
| 4 | `004_GATE-G1__stage0-ecosystem-revalidation.md` | Stage 0 | gate | Stage-0 acceptance & ecosystem-decision revalidation | STOP |
| 5 | `005_S1.1__ontology-formal-model.md` | Stage 1 | ticket | Land the ontology and formal model: the seven-plane home-plane rule, the policy-stack fo… | — |
| 6 | `006_S1.2__identity-versioning.md` | Stage 1 | ticket | Land the identity/versioning/artifact-identity schemas in the single schema source: `idp… | — |
| 7 | `007_S1.3__provenance-authority.md` | Stage 1 | ticket | Land the provenance & authority model: one `ProvenanceRecord`, the seven `AuthorityClass… | — |
| 8 | `008_S1.4__harness-ir-dialect.md` | Stage 1 | ticket | Land the Harness IR: the HIR/1 schema with `validate`/`canonicalize`/`identity`/`seal`/`… | — |
| 9 | `009_S1.5__run-ledger.md` | Stage 1 | ticket | Land the event store / run ledger: the envelope and id model, `open_run`/`append`/`read`… | — |
| 10 | `010_S1.6__budgets-accounting.md` | Stage 1 | ticket | Land the resource-economics & accounting model: the kernel dimension list, budget/cost p… | — |
| 11 | `011_S1.7__effect-model-durability-slice.md` | Stage 1 | ticket | Land the effect & transaction model and the Stage-1 durability slice: the effect family… | — |
| 12 | `012_S1.8__registry-store-slice.md` | Stage 1 | ticket | Land the registry store slice `R-2.10.2⁰`: the store, `hh/` + `local/` namespaces, `regi… | — |
| 13 | `013_S1.9__config-composition.md` | Stage 1 | ticket | Land the configuration & composition model: the assembly grammar, `ClassRecord`/`Variant… | — |
| 14 | `014_S1.10__compilation-model.md` | Stage 1 | ticket | Land the compilation model: compiler stages 0–2 and 5, `RuntimePlan/1`, lowering, `deriv… | — |
| 15 | `015_S1.11__reference-monitor.md` | Stage 1 | ticket | Land the reference-monitor security kernel & capability model: the `AuthorityHandle` tab… | — |
| 16 | `016_S1.12__egress-network.md` | Stage 1 | ticket | Land the egress / network policy & sandbox boundaries: `ContainmentPolicy/1`, `effective… | — |
| 17 | `017_S1.13__credential-broker.md` | Stage 1 | ticket | Land the credential mediation & secret isolation: `SecretRef`/`SecretChannel`, the broke… | — |
| 18 | `018_S1.14__telemetry.md` | Stage 1 | ticket | Land telemetry, tracing & cost/latency instrumentation: scope kinds M1–M12, `TokenVector… | — |
| 19 | `019_S1.15__audit-trail.md` | Stage 1 | ticket | Land the deep audit trail & tamper-evident logging: the audit-grade class list with Rule… | — |
| 20 | `020_S1.16__environment-and-sandboxed-exec.md` | Stage 1 | ticket | Land the execution-environment abstraction and sandboxed tool execution: the `local_host… | — |
| 21 | `021_S1.17__tool-registry-and-exposure.md` | Stage 1 | ticket | Land the tool registry & typed capabilities plus the C0 exposure/surface slices: `ToolCa… | — |
| 22 | `022_S1.18__model-gateway-and-profile-slices.md` | Stage 1 | ticket | Land the model adapter / gateway and the C0 model-plane slices: closed stop-reason/error… | — |
| 23 | `023_S1.19__context-builder-and-memory-slices.md` | Stage 1 | ticket | Land the context builder / policy engine and the C0 memory slices: context-plan schemas… | — |
| 24 | `024_S1.20__control-strategy-and-envelope.md` | Stage 1 | ticket | Land the full C0 control strategy and control envelope: the `control_strategy` contract… | — |
| 25 | `025_S1.21__verification-substrate.md` | Stage 1 | ticket | Land the claim-ledger substrate and the C0 verification slices: `Claim`, `Reconciliation… | — |
| 26 | `026_S1.22__eval-framework.md` | Stage 1 | ticket | Land the eval framework: `MetricDeclaration`, `OracleDeclaration`, `Factor`/`Design`/`Ar… | — |
| 27 | `027_S1.23__approvals-and-extension-trust-slices.md` | Stage 1 | ticket | Land the C0 approvals and extension-trust slices: the `R-2.8.7⁰` Π floor rows with `Unat… | — |
| 28 | `028_S1.24__measurement-and-lab-schemas.md` | Stage 1 | ticket | Land the C0 measurement/Lab schema slices: `R-2.9.4⁰ᵃ` (`EnvironmentFamily`, task/suite/… | — |
| 29 | `029_S1.25__sdk-embed-contract.md` | Stage 1 | ticket | Land the `hh-embed/1` contract: Groups H/S/W/R, the frame model, the closed error sum, b… | — |
| 30 | `030_S1.26__attended-cli.md` | Stage 1 | ticket | Land the C0 attended CLI slice `R-2.11.1⁰ᵇ`: attended terminal mode with per-effect appr… | — |
| 31 | `031_S1.27__extensibility-plugin-architecture.md` | Stage 1 | ticket | Land the extensibility / plugin architecture: `PluginManifest/1`, `ContractRef`, `Contra… | — |
| 32 | `032_S2.1__helper-and-container.md` | Stage 2 | ticket | Move execution out of the kernel process: the helper binary (ADR-0050 helper layer), tok… | — |
| 33 | `033_S2.2__variant-host.md` | Stage 2 | ticket | Land the variant host with `subprocess_confined`: host callbacks, V1–V6, `GuardVerdict`,… | — |
| 34 | `034_S2.3__durable-execution.md` | Stage 2 | ticket | Land the durable execution & recovery item (C1): effect/resource leases, the four lease… | — |
| 35 | `035_S2.4__egress-mediation-and-credentials.md` | Stage 2 | ticket | Land egress mediation with attribution and the credential broker's mediation: `mediate`,… | — |
| 36 | `036_S2.5__audit-checkpoints.md` | Stage 2 | ticket | Land signed audit checkpoints: tree heads, signed `security.audit.checkpoint`, `prove_*`… | — |
| 37 | `037_S2.6__approvals-and-hooks.md` | Stage 2 | ticket | Land the HITL approvals/hooks item (C1) and the approval-basis handles: `approval`-basis… | — |
| 38 | `038_S2.7__ifc-taint-labeling.md` | Stage 2 | ticket | Land information-flow control & taint labeling (C2 item at S2): `FlowContract`, the pros… | — |
| 39 | `039_S2.8__context-label-and-memory.md` | Stage 2 | ticket | Land the kernel-stamped `context_label`, memory labels and the memory C0/C2 slices: memo… | — |
| 40 | `040_S2.9__branch-model.md` | Stage 2 | ticket | Land the branch model (`R-2.2.4⁰ᵃ`): `coherent_fork_points`, inter-run `fork`, `fs_tree`… | — |
| 41 | `041_S2.10__tool-scaling.md` | Stage 2 | ticket | Land tool scaling (C1 item): `lexical_regex`/`bm25`/`hierarchical` indexes, `discover_su… | — |
| 42 | `042_S2.11__steerable-control-and-nudges.md` | Stage 2 | ticket | Land `react/steerable` (`R-2.6.1¹`) and the Stage-2 control/verification slices: nudges… | — |
| 43 | `043_S2.12__attended-cli-item-and-registry-enforcement.md` | Stage 2 | ticket | Land the CLI item (C1) attended mode and the registry-enforcement slices: `run resume/fo… | — |
| 44 | `044_S3.1__lab-embed-groups-and-bundle.md` | Stage 3 | ticket | Cross the kernel↔lab boundary: Groups M and L for the Lab with `ContractIdentity` in bun… | — |
| 45 | `045_S3.2__compiler-full.md` | Stage 3 | ticket | Land the full compiler: `opacity`, `ablate`; compiler stage 3 with the two minimal profi… | — |
| 46 | `046_S3.3__metric-catalogue-and-compare.md` | Stage 3 | ticket | Land the metric catalogue as distributions, compliance metrics, the loss-report export;… | — |
| 47 | `047_S3.4a__experiment-engine.md` | Stage 3 | ticket | Land the single-worker experiment engine (`R-2.10.3⁰ᵇ`): `register`/`expand` with the fu… | — |
| 48 | `048_S3.4b__results-store.md` | Stage 3 | ticket | Land the results store (`R-2.10.5⁰`): `ResultsRow/1`, `project_row`, row versions, `buil… | — |
| 49 | `049_S3.4c__estimator-kernel.md` | Stage 3 | ticket | Land the estimator kernel (`R-2.10.4⁰ᵇ`): A1/A2/A3 `contrast`/A8/A12, transfer rows, KA-… | — |
| 50 | `050_S3.4d__hosting-abi-schemas.md` | Stage 3 | ticket | Land the Hosting ABI schemas (`R-2.10.6⁰`): `HostedEvent`, `proj_ABI`, `ConformanceRecor… | — |
| 51 | `051_S3.5__assembly-service.md` | Stage 3 | ticket | Land the assembly service (C1): `AssemblySource` + D1–D5, `assemble/plan/apply/validate_… | — |
| 52 | `052_S3.6__replay-fault-and-counterfactual.md` | Stage 3 | ticket | Land the replay driver and fault battery: both replay modes (`R-2.2.4⁰ᵇ`), `ReplayValidi… | — |
| 53 | `053_S3.7__model-plane-eval.md` | Stage 3 | ticket | Land the Stage-3 model-plane executables: golden streams and drift probes; the static ro… | — |
| 54 | `054_S3.8__context-memory-eval.md` | Stage 3 | ticket | Land the Stage-3 context/memory executables: `clear_tool_results`, the two-arm `lab/comp… | — |
| 55 | `055_S3.9__tool-protocol-edges.md` | Stage 3 | ticket | Land the protocol edges (`R-2.5.4⁰`): `import_listing`/`refresh` for `mcp_listing`, `syn… | — |
| 56 | `056_S3.10__control-verification-eval.md` | Stage 3 | ticket | Land the Stage-3 control/verification executables: the T-LCD-03 round trip; `lab/control… | — |
| 57 | `057_S3.11a__security-eval-monitor-ifc.md` | Stage 3 | ticket | Land the Stage-3 monitor/IFC security executables (§5g.1–§5g.2): AC-R-2.1.5-3/-4/-7/-10/… | — |
| 58 | `058_S3.11b__security-eval-broker-audit-trust.md` | Stage 3 | ticket | Land the Stage-3 credential/egress/audit/trust/approval security executables (§5g.3–§5g.… | — |
| 59 | `059_S3.12__bundle-and-plugin-conformance.md` | Stage 3 | ticket | Land the run-bundle completeness and plugin conformance: `BundleManifest` members, `chec… | — |
| 59a | `059a_S3.12b__gate-g2-gap-closure.md` | Stage 3 | ticket | GATE-G2 gap closure — hermetic benchmarkSet, real-suite legs, exemplar→compare, hosting-absent run, DEFERRALS sweep (inserted 2026-09-25) | — |
| 60 | `060_GATE-G2__stage3-first-claim.md` | Stage 3 | gate | Stage-3 evaluation-first acceptance — the first claim about a harness may exist | STOP |
| 61 | `061_HUMAN-H1__bind-surface-ecosystem.md` | Stage 4 | human | Bind the surface (E3) ecosystem for generated clients (OQ-130 / WS-K2) | — |
| 62 | `062_S4.1__registry-service.md` | Stage 4 | ticket | Land the component-variation registry service (C1): the multi-namespace service with sig… | — |
| 63 | `063_S4.2__experiment-service.md` | Stage 4 | ticket | Land the experiment & sweep engine service (C1): multi-worker `claim`, pools, `pause/res… | — |
| 64 | `064_S4.3__analysis-engine-surfaces.md` | Stage 4 | ticket | Land the comparison & analysis engine C1 surfaces (`R-2.10.4¹`): A4 frontier, A5/A6, A9… | — |
| 65 | `065_S4.4__results-leaderboard-publication.md` | Stage 4 | ticket | Land the results-store publication item (C1): `arm`/`experiment`/`lineage` bundle kinds… | — |
| 66 | `066_S4.5a__hosting-abi.md` | Stage 4 | ticket | Land the Hosting ABI proper (C2): baseline and capability-declared verbs, session-ABI li… | — |
| 67 | `067_S4.5b__protocol-edges-and-acp.md` | Stage 4 | ticket | Land the protocol edges item (C1) and the ACP session transport: `R-2.5.4` C1 (`Protocol… | — |
| 68 | `068_S4.6__subagent-orchestrator.md` | Stage 4 | ticket | Land the sub-agent orchestrator (C3) and its C1 kernel slice: `spawn` steps 1–8, SP-1…SP… | — |
| 69 | `069_S4.7__value-of-compute-scheduler.md` | Stage 4 | ticket | Land the value-of-compute scheduler (C3): `compute_policy` with `static` + `rules`, `com… | — |
| 70 | `070_S4.8__coordination.md` | Stage 4 | ticket | Land multi-agent coordination & consistency (C3): `scoped_subtree`/`share` with `resourc… | — |
| 71 | `071_S4.9__fleet-reconciler.md` | Stage 4 | ticket | Land the human-agent organizational layer (C4) fleet reconciler: `run_kind = fleet`, `Wo… | — |
| 72 | `072_S4.10__read-only-web-instrument.md` | Stage 4 | ticket | Land the C1 read-only web instrument (`R-2.11.2¹`): V1, V2, V3-scrub, V5-monitor, V6 sco… | — |
| 73 | `073_S4.11__mcp-server-lab-groups.md` | Stage 4 | ticket | Land the C1 `hh-lab/1` MCP server slice (`R-2.11.3¹`): the read/launch/experiment/result… | — |
| 74 | `074_S4.12__sdk-full-and-serve.md` | Stage 4 | ticket | Land the SDK / embedding API item (C1) and `serve`/`acp`: `R-2.11.4` full item; the CLI'… | — |
| 75 | `075_S4.13__hosted-lineage-and-durability.md` | Stage 4 | ticket | Land the hosted/subagent durability slices: subagent events and lineage, hosted ingestio… | — |
| 76 | `076_S4.14a__supply-chain-trust-and-third-party-install.md` | Stage 4 | ticket | Land extension supply-chain trust (C1) and third-party install: `TrustRootPolicy`, signa… | — |
| 77 | `077_S4.14b__security-enrichments-subagent-hosted.md` | Stage 4 | ticket | Land the subagent/hosted security enrichments: `user_space_kernel`/`microvm` with `attes… | — |
| 78 | `078_S4.15__measurement-c1-and-hosted.md` | Stage 4 | ticket | Land the C1 measurement depth: stratum B once its `SuiteValidityRecord` exists, F profil… | — |
| 79 | `079_S4.16a__router-c1.md` | Stage 4 | ticket | Land the C1 model router depth (§5b.2): the router policy family with retry-vs-reroute,… | — |
| 80 | `080_S4.16b__retrieval-and-memory-c1c2.md` | Stage 4 | ticket | Land the C1/C2 retrieval and memory depth (§5c): the ranker family, out-of-process store… | — |
| 81 | `081_S4.16c__verification-c1c2.md` | Stage 4 | ticket | Land the C1/C2 verification depth (§5f): judged validators, hosted `end_state` verdicts… | — |
| 82 | `082_HUMAN-H2__provision-real-tracker.md` | Stage 5 | human | Provision a real issue-tracker + signed webhook for the Stage-5 fleet adapter | — |
| 83 | `083_S5.1__profile-compiler-and-router.md` | Stage 5 | ticket | Land the Profile Compiler rule family and the router bandit family: probes, chains, rend… | — |
| 84 | `084_S5.2__compaction-and-tool-surfaces.md` | Stage 5 | ticket | Land the full compaction family and split/composite tool surfaces: the compaction family… | — |
| 85 | `085_S5.3__analysis-c2.md` | Stage 5 | ticket | Land the comparison & analysis engine C2 depth: A7 `fit_surface` with `factorial_glmm`/`… | — |
| 86 | `086_S5.4__designed-ablation-and-live-debt.md` | Stage 5 | ticket | Land M1 designed ablation, live debt, provider-drift compatibility and R2 reproduction:… | — |
| 87 | `087_S5.5__orchestration-c3-depth.md` | Stage 5 | ticket | Land the C3 orchestration depth that needs Stage-4 data: T3 recursive full harness with… | — |
| 88 | `088_S5.6__fleet-adapters.md` | Stage 5 | ticket | Land the C4 fleet adapters: signed-webhook ingress with capability probes; one real trac… | — |
| 89 | `089_S5.7__web-surface-editing.md` | Stage 5 | ticket | Land the C2 web surface and MCP write/analysis groups: V4, V5-launcher, V3-operations, V… | — |
| 90 | `090_S5.8__surface-ecosystem-and-compat.md` | Stage 5 | ticket | Land the surface ecosystem and compatibility machinery: generated clients in the surface… | — |
| 91 | `091_GATE-G3__stage6-preconditions.md` | Stage 6 | gate | Stage-6 evolution preconditions (all mandatory) | STOP |
| 92 | `092_S6.1a__evolution-pipeline-recipe.md` | Stage 6 | ticket | Land sub-stage 6a — the pipeline as a Lab recipe (`instrument-grade`): human-proposed ca… | — |
| 93 | `093_S6.1b__assumption-debt-manager.md` | Stage 6 | ticket | Land sub-stage 6a — the assumption-debt manager service (R-2.9.6): `schedule_removal_tes… | — |
| 94 | `094_S6.2__automated-family-one-class.md` | Stage 6 | ticket | Land sub-stage 6b — one automated family, one component class (`instrument-grade` candid… | — |
| 95 | `095_S6.3a__multi-family-code-search.md` | Stage 6 | ticket | Land sub-stage 6c — multi-family code search and hosted coordinates (`research-grade`):… | — |
| 96 | `096_S6.3b__causal-attribution-and-judge-integrity.md` | Stage 6 | ticket | Land sub-stage 6c — designed causal attribution and judge integrity (`research-grade`):… | — |
| 97 | `097_S6.4__co-evolution-interface.md` | Stage 6 | ticket | Land sub-stage 6d — the co-evolution interface (`research-grade`, conditional): `export_… | — |
| 98 | `098_CAP.1__capstone-gap-analysis.md` | capstone | capstone | capstone gap analysis | — |
| 99 | `099_CAP.2__capstone-composed-verification.md` | capstone | capstone | capstone composed verification | — |
| 100 | `100_CAP.3__capstone-closure.md` | capstone | capstone | capstone closure | — |
| 101 | `101_GATE-ACCEPT.md` | capstone | gate | operator signs accepted deviations | STOP |
| 102 | `102_REC.1__backlog-and-readiness.md` | reconcile | reconcile | backlog + operational readiness | — |
| 103 | `103_REC.2__spec-reconciliation.md` | reconcile | reconcile | spec reconciliation | — |
| 104 | `104_REC.3__integration-plan.md` | reconcile | reconcile | integration plan | — |
| 105 | `105_DOC.1__repo-docs-refresh.md` | docs | docs | repo-docs refresh | — |
| 106 | `106_DOC.2__agent-docs-refresh.md` | docs | docs | agent-docs refresh | — |

### Round 2 — 2026-10-06 · carried-forward backlog discharge (decompose-spec mode=extend)

Rows 107–136 append below Round-1 history unchanged. Sources: `docs/build/planning/2026-10-06_decision-memo.md`,
`docs/build/BACKLOG.csv` (BL-01…BL-43), `docs/tickets/DEFERRALS.md` open/residual set. The ten
GATE-ACCEPT signed deviations are accepted, not owed — out of scope. `DF-S2.8-1`'s steer-delivery leg
is assigned to R2.6 (single owner of the durable steer-cue seam; `*` on row 111).

| # | file | phase | kind | scope | gate |
|---|---|---|---|---|---|
| 107 | `107_R2.1__round2-hygiene.md` | Round 2 | ticket | Round-2 hygiene: fix the `assembly_ms` ledger-parity flake, rule + fix `hh-kernel doctor` (DF-DOC.1-1), verify-and-flip unflipped discharges (DF-S1.3-2/-9-4/-26-2; BL-29) | — |
| 108 | `108_R2.2__ledger-retention-gc.md` | Round 2 | ticket | Ledger producer legs: tiered retention (hot/warm/cold), compression at rest, gc/escalation emitters (DF-S1.5-1, DF-S2.9-1; BL-11) | — |
| 109 | `109_R2.3__durable-execution-legs.md` | Round 2 | ticket | Durable-execution producers: suspend/compensate/heal entry points, healing_policy_ref, remaining wakeup producers (DF-S2.3-1; BL-12) | — |
| 110 | `110_R2.4__env-ops-snapshot-cadence.md` | Round 2 | ticket | Environment lifecycle boundary ops + automatic fs_tree/memory snapshot cadence (DF-S2.9-3, DF-S2.10-1; BL-13) | — |
| 111 | `111_R2.5__context-memory-producers.md` | Round 2 | ticket | Context/memory producer legs + §5c battery: driver call sites, resume_set consumers, detectors, OOP corpus (DF-S2.8-1*, DF-S1.19-1/-2; BL-15) | — |
| 112 | `112_R2.6__control-steer-interpreters.md` | Round 2 | ticket | Control-plane legs: durable steer-cue transport (OQ-316 arm), queue_next_turn, steerable/plan_execute interpreters, OOP suite, env kill (DF-S2.11-1, DF-S1.20-1; BL-14) | — |
| 113 | `113_R2.7__model-plane-legs.md` | Round 2 | ticket | Model-plane producer legs (machine cells): model.* emitters, non-static routing arms, WireDialect corpus, K4/K5 (DF-S1.18-1; BL-31 partial) | — |
| 114 | `114_R2.8__tool-exposure-residual.md` | Round 2 | ticket | Tool-exposure residual: C1 bindings/ids/indexes/renderers, C2 control + runtime emitters, ≥200-surface battery (DF-S1.17-1/-2/-3; BL-16) | — |
| 115 | `115_R2.9__egress-containment-legs.md` | Round 2 | ticket | Egress/containment residual: amend(), T-CON members, tls.terminate enforcement + inspect_hooks, ask-endorsement ingress, fork rebind, leak-scan surfaces (DF-S1.12-*, DF-S2.4-1/-3; BL-18) — **superseded-by-split 2026-10-07 → R2.9a + R2.9b** (## Plan extensions
- 2026-11-02 · **split** `R5.16` (row 185, `185_R5.16__beta.md`) → leg (a) rescoped on row 185 (method contract: `finite_manifest` estimator + dialect member + `n/a` arm + eval battery) + new row **185a** `185a_R5.16b__beta-routing.md` (analysis kind/report routing + embed strict decode). Documented seam: Packet D D.2 admitted owner map (estimator → hh-eval / persisted report → hh-analysis) + decomposition line-150 "numerical math vs already-fixed report routing". Boundary as proposed. Review: `docs/build/planning/2026-11-02_R5.16b-split-review.md`.
- 2026-11-02 · **split** `R5.15` (row 184, `184_R5.15__population.md`) → leg (a) rescoped on row 184 (sole contract owner: whole `hh-eval::population` contract incl. bounds/metadata) + new row **184a** `184a_R5.15b__population-adapter.md` (hh-analysis `planned_population` consumer adapter). Documented seam: M-A packet contingency + decomposition line-150 "population contract vs consumer wiring"; review corrected the proposed seam (bounds/metadata are contract). Review: `docs/build/planning/2026-11-02_R5.15b-split-review.md`.
- 2026-11-02 · **split** `R5.14` (row 183, `183_R5.14__pending.md`) → leg (a) rescoped on row 183 (owner model: `plan_disposition_at` + grade_pending/pending mechanics) + new row **183a** `183a_R5.14b__pending-consumers.md` (all scored consumers compose the one contract). Documented seam: partition X7's own contingency ("add a support-only owner model ticket before consumer wiring; never give each consumer a divergent predicate"). Review: `docs/build/planning/2026-11-02_R5.14b-split-review.md`; ruling commit `07b6be09`.) | — |
| 116 | `116_R2.10__credential-broker-legs.md` | Round 2 | ticket | Credential-broker legs: audience sender-constraint verify, honest dpop, canary channel in every Stage-3 env image (DF-S1.13-1/-3; BL-19) | — |
| 117 | `117_R2.11__approvals-monitor-acceptance.md` | Round 2 | ticket | Approval UX + Π acceptance: ApprovalOption.modify, ApproverGrant + label.endorsed call site, check_write@prepare, depth-3 (DF-S1.23-1, DF-S1.11-2; BL-22+23) | — |
| 118 | `118_R2.12__ifc-residual.md` | Round 2 | ticket | IFC residual: labels_leaves per-leaf walk, remedy-ingress consume path, shape_endorsed produce-time caller (DF-S2.7-1; BL-20) | — |
| 119 | `119_R2.13__audit-residual.md` | Round 2 | ticket | Audit residual: witness cosignatures, receiver receipts, gc/redaction emitters (DF-S1.15-3, DF-S1.15-1 non-custody; BL-21) | — |
| 120 | `120_R2.14__telemetry-exporter-seam.md` | Round 2 | ticket | Telemetry emitters + live exporter seam: M5/M6/M13-15 classes, turn_phase_profile, subscriber runtime + egress-mediated sinks (DF-S1.14-1/-2/-4; BL-24) | — |
| 121 | `121_R2.15__verification-plane-legs.md` | Round 2 | ticket | Verification-plane legs: postconditions, diff_sanity, OOP validator suite, computed metrics, judge binding, belief probes (DF-S1.21-*; BL-17) | — |
| 122 | `122_R2.16__eval-residual-battery.md` | Round 2 | ticket | Eval residual ops + fault battery: declare_* semantics, combined-failure fixture, unknown budget, LeakedSplit, HAL levels (DF-S1.22-1/-2; BL-25) | — |
| 123 | `123_R2.17__bench-measurement-legs.md` | Round 2 | ticket | Bench/measurement legs: resolver-backed validate_removal_test, DebtPolicy consumers, task_id round-trip (DF-S1.24-1/-2 machine cells; BL-26) | — |
| 124 | `124_R2.18__assembly-residual.md` | Round 2 | ticket | Assembly residual: §5b profile_binding constraint grammar, C2 organisation layers, AC-CC-11 corpus gate (DF-S1.9-2; BL-10) | — |
| 125 | `125_R2.19__embed-mcp-surface-legs.md` | Round 2 | ticket | Embed/MCP surface: DefinitionInput::Ref publishing, Streamable-HTTP SSE (GET /mcp, push, Last-Event-ID), WS-H3 credential mediator seam (DF-S1.25-1, DF-S4.11-1/-2; BL-27) | — |
| 126 | `126_R2.20__extension-trust-producers.md` | Round 2 | ticket | Extension-trust producers: DeclaredSource scanners, LegCrossing/L3 runtime checks, TextHygieneReport consumers (DF-S1.23-2; BL-28) | — |
| 127 | `127_HUMAN-H3__foreign-verification-env.md` | Round 2 | human | Provision the foreign-verification environment — E2/E3 toolchains, online corpus + budget (blocks R2.21's foreign cells) | — |
| 128 | `128_HUMAN-H4__r2-cross-camp-signature.md` | Round 2 | human | R2 cross-camp reviewer signature on the Stage-0 measurement sheet (DF-S0.3-3 residual; BL-02) | — |
| 129 | `129_R2.21__cross-impl-verification.md` | Round 2 | ticket | Cross-implementation verification: golden-corpus/transcript/plugin/snapshot replays vs E2/E3, polyglot-CI leg, live foreign-manifest import + LT-03 live arm (BL-01) — Live stage: operator-gated on H3 | — |
| 130 | `130_R2.22__revalidate-adr-0212-0216.md` | Round 2 | reconcile | Register revalidation: ADR-0212 Stage 0–1 + ADR-0216 fixer packages (12 OQs + ADR-0242 legs; OQ-465/467/468; BL-35, BL-39) | — |
| 131 | `131_R2.23__revalidate-adr-0213.md` | Round 2 | reconcile | Register revalidation: ADR-0213 Stage 2–3 package (23 OQs + ADR-0278's OQ-363; BL-36) | — |
| 132 | `132_R2.24__revalidate-adr-0214.md` | Round 2 | reconcile | Register revalidation: ADR-0214 Stage 4–6 package (34 OQs + ADR-0306; BL-37) | — |
| 133 | `133_R2.25__spec-debt-first-sweep.md` | Round 2 | reconcile | Spec-debt register first revalidation — RK-06 sweep over 216 AssumptionDebtRecords (BL-40) | — |
| 134 | `134_R2.26__round2-closure.md` | Round 2 | reconcile | Round-2 closure: backlog refresh, coverage recompute, OPERATIONAL_READINESS, carried-set accounting for the gate (BL-30/-41/-42/-43) | — |
| 135 | `135_GATE-G4__round2-discharge.md` | Round 2 | gate | Round-2 discharge review — operator dispositions every still-OPEN scoped row | STOP |
| 136 | `136_R2.27__round2-docs-refresh.md` | Round 2 | docs | Round-2 docs refresh — repo docs + agent docs honest-status pass (combined DOC template) | — |

### Round 3 — 2026-10-14 · in-build residual cluster (decompose-spec mode=extend)

Rows 137–149 append below Round-2 history unchanged. Scope: the GATE-G4 `in-build`/`dep`-coded
carried rows — BL-44, BL-14, BL-15, BL-16, BL-10 plus the LEDGER flake findings and the G4
bookkeeping flags. `dep` rows were seeded as skeletons gated on HUMAN-H5 (the crypto-dependency
ruling) and CF-489's conform as a skeleton gated on the WS-I6/OQ-441 ruling (BL-30);
**amended same-day 2026-10-14 by operator rulings — H5 answered (external crypto crate
admitted; R3.7/R3.8 fleshed to real tickets) and CF-489 directed (conform code to spec;
R3.9 fleshed)** — the three rows now run as ordinary tickets in chain order. Environment (`env`),
`human`, `ruling`, `window`, `standing`, and gate-`accepted` rows are NOT scheduled — they carry
forward on their GATE-G4 dispositions. Sources: `docs/build/readouts/GATE-G4.md` §2/§8/§9,
`docs/build/BACKLOG.csv` (BL-01…BL-46), `docs/tickets/DEFERRALS.md` owed set, LEDGER OPEN
FINDINGS.

| # | file | phase | kind | scope | gate |
|---|---|---|---|---|---|
| 137 | `137_R3.1__round3-hygiene.md` | Round 3 | ticket | Round-3 hygiene: root-cause the oauth timing + `ac5` view_hash + `r2_14` loopback flakes; sweep stale `OPEN` prefixes (G4-4), DF-S2.4-2 dated note (G4-5), BACKLOG.md counts (G4-6) | — |
| 138 | `138_R3.2__durable-execution-residual.md` | Round 3 | ticket | DF-S2.3-1 residual producers: `resume_set`, `defer`, child-lease, non-fleet ingress, `heal(env_handle)` surface (BL-44) | — |
| 139 | `139_R3.3__control-delegation-legs.md` | Round 3 | ticket | DF-S1.20-1 legs: `delegation_reason` real-run refusal path, `woken{peer_message}` interpretation, `workflow`/`program` real-run semantics (BL-14) | — |
| 140 | `140_R3.4__context-memory-residual.md` | Round 3 | ticket | §5c residuals: DF-S1.19-1 producer/wiring members + DF-S1.19-2 battery cells (BL-15) — pre-registered split R3.4a/b in its Notes | — |
| 141 | `141_R3.5__tool-exposure-residual.md` | Round 3 | ticket | DF-S1.17-1 members: `provider_tool_api` flags, `surface_rejection_rate` computation, ADR-0272 `sync_source`/`retrieval_eval` legs (BL-16) | — |
| 142 | `142_R3.6__assembly-emitter-adjudication.md` | Round 3 | ticket | BL-10: emitter-vs-exemption adjudication for the 11 no-producer diagnostic codes (DF-S1.9-2 residual) | — |
| 143 | `143_HUMAN-H5__crypto-dependency-ruling.md` | Round 3 | human | Crypto-dependency posture — RULED 2026-10-14 (operator): disposition (b), external vetted crypto crate admitted; dep-choice ADR owned inside R3.7 | — |
| 144 | `144_R3.7__credential-broker-dep-legs.md` | Round 3 | ticket | BL-19: dep-choice ADR (crate+version pin, deps-contract amendment) + `dpop` verify + `wrapped_long_lived` delivery (DF-S1.13-1/-4) | — |
| 145 | `145_R3.8__audit-event-encryption.md` | Round 3 | ticket | BL-45: per-event blob encryption (AEAD, consumes R3.7's pinned crate or sibling ADR) + R-2.8.6 residual legs (DF-S1.15-3) | — |
| 146 | `146_R3.9__debtpolicy-cf489-conform.md` | Round 3 | ticket | CF-489 conform: `DebtPolicy::default()` → §5h.6 proposed 60d/30d (operator ruling — code conforms to spec; constants + comment + caller/test sweep + dated CF note) | — |
| 147 | `147_R3.10__round3-closure.md` | Round 3 | reconcile | Round-3 closure: backlog refresh, coverage recompute, OPERATIONAL_READINESS, carried-set accounting for GATE-G5 | — |
| 148 | `148_GATE-G5__round3-discharge.md` | Round 3 | gate | Round-3 discharge review — operator dispositions every still-OPEN scoped row + the carried set | STOP |
| 149 | `149_R3.11__round3-docs-refresh.md` | Round 3 | docs | Round-3 docs refresh — repo docs + agent docs honest-status pass | — |

### Round 4 — 2026-10-20 · H1/H2/H3 discharge + WS-L6 window packages (decompose-spec mode=extend)

Rows 150–167 append below Round-3 history unchanged. Scope: the 2026-10-20 operator rulings
(GATE DECISIONS — H1 "Confirm TypeScript", H2 "GitHub Issues + tunnel", H3 "Toolchains +
online corpus", H4 "I'll name a reviewer") + the charter's reopening of the GATE-G4 `window`
set: R4.1 hygiene (ac5 derived-wall class, helper-spawn deadline machinery, the G5-1
warning-count flag), R4.2 the E3=TypeScript bind (H1 discharge), R4.3–R4.5 the H3 toolchain
legs (xcheck extension arms → `foreign/e3-typescript` → the C12/two-toolchain measurement,
incl. the verbatim `foreign/e2-python` import from main), R4.7 the H2 GitHub Issues adapter +
webhook/tunnel legs (live legs `gate pending` on row 082), R4.8–R4.14 the WS-L6 window
packages (BL-33–BL-39 — spec/OQ closure engineering: dated cells + proposed dispositions +
briefs; rulings are the operator's), R4.15 the BL-30 adjudication prep, tail R4.16 closure +
GATE-G6 + R4.17 docs refresh (+ adopted-ruling conform). Skeletons R4.6 (H3 online legs —
gated on account/key provisioning) and R4.9 (BL-32 — gated on the BL-33 trust rulings +
remote env). Environment rows BL-17/BL-27/BL-31 are NOT scheduled (live provider/model spend
is not covered by the corpus authorization — flagged for a future ruling); BL-02's H4 marker
carries forward; BL-05/BL-41/BL-42/BL-43 standing accepted. Sources: `docs/build/readouts/
GATE-G5.md`, `docs/build/BACKLOG.csv` (BL-01…BL-46), the owed DEFERRALS set (19 rows mapped
in the planning record), `docs/build/LEDGER.md`, the 2026-10-20 rulings.

**Amended 2026-10-20 (launch re-charter — `decompose-spec mode=extend` amendment, precedent `75d61ab`):** the
operator re-chartered round 4 as the **launch round** — "so that we can be certain that by the end of this next
orchestrate-build drive we have a fully ready public open-source GitHub repo launch, with no remaining deferred work and
deep end to end live verification and so on" — plus 15+ structured rulings (LEDGER GATE DECISIONS `### Round 4`). The
unexecuted rows 150–167 were rewritten in place (dated `> Amended` banners; no file renamed — BM-COMPAT-05) and 31 suffix
rows inserted: R4.0 main→chain sync, HUMAN-H6 provisioning, R4.4a (pre-split), the live track R4.5a–e, R4.7a–f, the
pre-split briefs R4.12a/R4.13a, the rulings gate GATE-G7 ("GATE-R4R"), the post-gate conform skeletons R4.15a–e, the
launch track L4.1–L4.7, HUMAN-H7 and R4.18. **Round objective (GATE-G6):** zero OPEN DEFERRALS rows, zero open BL rows,
every coverage row MET (or MET-DIFFERENTLY only as a permanent design decision with its ADR), `live-executed` evidence on
every live leg within the $100 cap, OSS launch hardening green, the ten GATE-ACCEPT deviations discharged or confirmed
permanent — then HUMAN-H7 and the launch record. The earlier paragraph above is the seed's scope, kept as history.

| # | file | phase | kind | scope | gate |
|---|---|---|---|---|---|
| 149a | `149a_R4.0__main-chain-sync.md` | Round 4 | ticket | main → chain sync: merge origin/main (PR #136 e2 tree + corrected CHECKER.md + main-only fixes) into the tip; the one `in_process.rs` conflict → main's derivation-aware ac5 rule; regenerate; suite green | — |
| 149b | `149b_HUMAN-H6__live-provisioning.md` | Round 4 | human | Live-leg provisioning by NAME (provider keys, local model, sandbox token/secret, OAuth App client id, cloudflared, collector, `live-verify` Environment) — `provided: yes/no` only | — |
| 150 | `150_R4.1__round4-hygiene.md` | Round 4 | ticket | Hygiene: context-economy tools (`bm-row.sh`, `deferrals-open.sh`, `spec-section.sh` + self-test) + tool-first read rule; ac5 class post-merge; helper-spawn machinery; G5-1 count | — |
| 151 | `151_R4.2__e3-typescript-surface-bind.md` | Round 4 | ticket | H1 discharge: E3=TypeScript ADR-0050 row + generated TS client under drift + live E3 node smoke vs `hh-kernel serve --http` (DF-S4.10-1; BL-03; R-2.11.2) | — |
| 151a | `151a_R4.2a__ci-fast-path-and-full-run-cadence.md` | Round 4 | ticket | CI cost/wait insert (phase 1): one `pull_request` run per head (branch `push` runs dropped), fail-closed docs-only fast path with repo-wide artifact anchors, S2 spike on `workflow_dispatch` full runs only, full run per gate + `full-run.sh` reader, step-mode lint; ADR (operator rows `CI insert` D1–D7) | — |
| 152 | `152_R4.3__xcheck-bundle-extension-arms.md` | Round 4 | ticket | `hh-xcheck-bundle/1` HIR/ledger extension arms + checker + regenerated bundle (DF-S1.2-2/-S1.5-3 prerequisite legs; BL-01) | — |
| 153 | `153_R4.4__e3-typescript-foreign-impl.md` | Round 4 | ticket | `foreign/e3-typescript` part 1 — core + identity/ledger/registry/canonical-parse arms + verify (DF-S1.5-3, DF-S1.8-1 E3 legs) | — |
| 153a | `153a_R4.4a__e3-typescript-foreign-impl-part2.md` | Round 4 | ticket | `foreign/e3-typescript` part 2 — plugin-manifest + ledger-scenarios arms + verify-pending closeout (DF-S1.2-2, DF-S1.27-1 progress notes) — **run-time split 2026-10-21 (## Plan extensions): `hir-documents` + all-arms closeout → row 153b/R4.4b; this row rescoped by appended dated note** | — |
| 153b | `153b_R4.4b__e3-typescript-foreign-impl-part3.md` | Round 4 | ticket | `foreign/e3-typescript` part 3 — `hir-documents` arm (`lib/hir.ts`) + full-bundle verify closeout (DF-S1.2-2, DF-S1.27-1 DONE flips) | — |
| 154 | `154_R4.5__c12-polyglot-ci-measurement.md` | Round 4 | ticket | Two-toolchain CI leg + C12 measurement + ADR-0050 trigger-5 measured row (DF-S0.3-2; BL-01; GATE-ACCEPT 2/8/9) | — |
| 154a | `154a_R4.5a__live-evidence-framework.md` | Round 4 | ticket | Live-evidence framework: `live-executed` class ADR, evidence records (+ provider request ids), $100 spend ledger + allocation, `live-verify.sh` (+ `--check-names`), gating convention, gitleaks staged-diff gate + full-history baseline (`.gitleaks.toml`, 7 fixture hits allowlisted); local proof leg (live, USD 0) | — |
| 154b | `154b_R4.5b__gateway-model-port-local-live.md` | Round 4 | ticket | Gateway-backed `ModelPort` on the run path + one HTTP codec home + HTTP transport; first live run on local Ollama (DF-S1.18-1 member; live, USD 0) | — |
| 154c | `154c_R4.5c__rustls-tls-transport.md` | Round 4 | ticket | rustls-over-ring admission ADR + HTTPS/mTLS + `tls.terminate` honoured + LT-02/05 over TLS (DF-S2.4-2; R-2.8.3/2.8.4; live, USD 0) | — |
| 154d | `154d_R4.5d__provider-transports-anthropic-openai.md` | Round 4 | ticket | Anthropic + OpenAI dialects + live broker `CredentialPort` + AC-R-2.3.1-11 live OOP variant (DF-S1.18-1 members; live, USD 5) | — |
| 154e | `154e_R4.5e__probe-profile-live-routing-arms.md` | Round 4 | ticket | `probe_profile` against real providers + live-signal routing arms — closes DF-S1.18-1 (live, USD 5) | — |
| 155 | `155_R4.6__h3-online-live-legs.md` | Round 4 | ticket | H3 online legs: LT-03 live-corpus injection arm + live foreign-manifest import (DF-S1.24-2; BL-05/BL-26; live, USD 15) | — |
| 156 | `156_R4.7__github-issues-tracker-webhook.md` | Round 4 | ticket | GitHub Issues adapter + signed webhook via cloudflared quick tunnel — live legs on the private sandbox repo (DF-S5.6-1; BL-04; R-2.12.6; live, USD 0) | — |
| 156a | `156a_R4.7a__oauth-mtls-credential-mediator.md` | Round 4 | ticket | OAuth (GitHub OAuth App device flow — operator present) + mTLS mediator (DF-S4.11-2; BL-27; live, USD 0) | — |
| 156b | `156b_R4.7b__provider-context-adapters.md` | Round 4 | ticket | Provider-backed Embedder/Summarizer/ProviderCompaction adapters (BL-31; ADR-0253; live, USD 5) | — |
| 156c | `156c_R4.7c__observability-live-sink.md` | Round 4 | ticket | Live observability sink to a local collector (BL-31; ADR-0346 trigger a; live, USD 0) | — |
| 156d | `156d_R4.7d__verification-reference-corpus-acs.md` | Round 4 | ticket | Verification reference-corpus AC fixture halves (DF-S1.21-2 hermetic remainder; BL-05) | — |
| 156e | `156e_R4.7e__live-judge-binding.md` | Round 4 | ticket | Live judge binding at `link` + calibration + independence (DF-S1.21-3, DF-S1.21-2; BL-17; R-2.7.2b; live, USD 15) | — |
| 156f | `156f_R4.7f__audit-link-obligations.md` | Round 4 | ticket | Audit `subagent_anchor` + `producer_resolution` obligations graduate (DF-S1.15-1 link members) | — |
| 157 | `157_R4.8__bl33-ws-l6-package.md` | Round 4 | ticket | BL-33 brief: record the ruled launch postures (license, naming, distribution, provenance) + naming market check over the explicitly enumerated publish set (dated per-name); final proposals for the rest + trust-field section | — |
| 158 | `158_R4.9__bl32-remote-fetch-foreign-vocab.md` | Round 4 | ticket | BL-32 hermetic half: four foreign import/export vocabularies (DF-S4.2-2); remote fetch moved to R4.15d | — |
| 159 | `159_R4.10__bl34-adr-0211-package.md` | Round 4 | ticket | BL-34 brief: D-1..D-6 entry tests + OQ-461/462/463 — final proposals | — |
| 160 | `160_R4.11__bl35-bl39-adr-0212-0216-packages.md` | Round 4 | ticket | BL-35+BL-39 brief: ADR-0212 (12 OQs) + ADR-0216 (3 OQs) + CF-488 note — final proposals | — |
| 161 | `161_R4.12__bl36-adr-0213-package.md` | Round 4 | ticket | BL-36 brief part 1: ADR-0213 OQ-030…OQ-273 (OQ-170 cell → R4.15) — final proposals | — |
| 161a | `161a_R4.12a__bl36-adr-0213-package-part2.md` | Round 4 | ticket | BL-36 brief part 2: ADR-0213 OQ-307…OQ-407 — final proposals | — |
| 162 | `162_R4.13__bl37-adr-0214-package.md` | Round 4 | ticket | BL-37 brief part 1: ADR-0214 OQ-116…OQ-417 (OQ-388 cell → R4.15) — final proposals | — |
| 162a | `162a_R4.13a__bl37-adr-0214-package-part2.md` | Round 4 | ticket | BL-37 brief part 2: ADR-0214 OQ-418…OQ-458 incl. the OQ-441 re-pin — final proposals | — |
| 163 | `163_R4.14__bl38-adr-0215-package.md` | Round 4 | ticket | BL-38 brief: ADR-0215 (15 OQs incl. OQ-440, HIR/2 backlog) + the 24 READINESS_REPORT §10 minors — final proposals | — |
| 164 | `164_R4.15__bl30-adjudication-prep.md` | Round 4 | ticket | BL-30 brief (7 CFs + concrete OQ-170 custody + OQ-388 ratification) + H4 decline → DF-S0.3-3 waived-by-ADR + CF-490 fix | — |
| 164a | `164a_GATE-G7__round4-rulings.md` | Round 4 | gate | Round-4 rulings gate ("GATE-R4R"): operator adopts/amends/declines every brief proposal; scoped extend fleshes R4.15a–e | STOP |
| 164b | `164b_R4.15a__conform-records-packages-a.md` | Round 4 | ticket | Adopted-ruling records conform part 1 — BL-33 (WS-L6 records) + BL-34 (ADR-0211 descope ADR) — fleshed at GATE-G7 | — |
| 164c | `164c_R4.15a2__conform-records-packages-a2.md` | Round 4 | ticket | Adopted-ruling records conform part 2 — BL-35/39 (ADR-0212/0216) + BL-36 (ADR-0213) — GATE-G7 insert | — |
| 164e | `164e_R4.15b__conform-records-packages-b.md` | Round 4 | ticket | Adopted-ruling records conform part 3 — BL-37 (ADR-0214) + BL-30 records + OQ-388 ratification (DF-S4.13-1) — fleshed at GATE-G7 | — |
| 164f | `164f_R4.15b2__conform-records-packages-b2.md` | Round 4 | ticket | Adopted-ruling records conform part 4 — BL-38 (ADR-0215 + §10 minors) + the adopted spec-text legs — GATE-G7 insert | — |
| 164h | `164h_R4.15c__conform-code-adopted-legs.md` | Round 4 | ticket | Adopted-ruling code conform — OQ-468, OQ-430, CF-492, CF-493, OQ-173 legal_hold — fleshed at GATE-G7 | — |
| 164k | `164k_R4.15d__remote-fetch-trust-fields.md` | Round 4 | ticket | Remote fetch transports with the adopted trust fields (DF-S4.2-1, OQ-332) — fleshed at GATE-G7 | — |
| 164m | `164m_R4.15e__signer-key-custody.md` | Round 4 | ticket | Signer-key custody per the adopted OQ-170 ruling (DF-S2.5-1, DF-S1.15-1 custody; R-2.8.6) — fleshed at GATE-G7 | — |
| 164p | `164p_L4.1__oss-repo-files-licensing.md` | Round 4 | ticket | OSS files: LICENSE-MIT/APACHE + per-crate license + notices + SECURITY/CONTRIBUTING/CoC/CHANGELOG + templates + CODEOWNERS + living-doc scrub (R-2.12.4) | — |
| 164q | `164q_L4.2__maintainer-policy.md` | Round 4 | ticket | MAINTAINING/GOVERNANCE + generated revisit-trigger catalogue; BL-41/42/43 closed converted-to-policy | — |
| 164r | `164r_L4.3__ci-supply-chain-hardening.md` | Round 4 | ticket | CI: ubuntu+macOS matrix, cargo-deny, gitleaks (reusing R4.5a's `.gitleaks.toml`), `cargo doc -D warnings`, dependabot, protected dispatch-only `live-verify` workflow | — |
| 164s | `164s_L4.4__crate-rename-hharness.md` | Round 4 | ticket | Scripted crate rename `hh-*` → `hharness-*` (+ umbrella) behind a first-step crates.io availability check (stop-and-ask on collision), binaries unchanged; lib-name + directory decision ADR | — |
| 164t | `164t_L4.5__publish-readiness-release-workflow.md` | Round 4 | ticket | Publish readiness: metadata (deliberate `rust-version`, CI-verified), `hharness` facade, publish=false set, dry-run order script (name collision = stop-and-ask), docs.rs readiness, v0.1.0, release workflow (ADR target set — macOS arm64/x86_64, linux x86_64/aarch64; Windows excluded — + checksums) | — |
| 164u | `164u_L4.6__live-e2e-capstone.md` | Round 4 | ticket | Live E2E capstone: reference tasks via `hh` over (a)(b)(c) × local/Anthropic/OpenAI, sandboxed exec, judged, verify+replay, hh-web, MCP (`hh-mcp`), fleet webhook, bundle reproduce (live, USD 30); surface/plugin sweep split to L4.6a | — |
| 164x | `164x_L4.6b__replay-effect-runs-contract.md` | Round 4 | ticket | Run-time insert: replay of effect-dispatching runs — the shared-allocator ceremony/divergence contract fix (L4.6 surfaced blocker; live re-verify, USD 5) | — |
| 164v | `164v_L4.7__clean-clone-quickstart.md` | Round 4 | ticket | Clean-clone quickstart: README quickstart executed verbatim as a CI test (+ local-model live block, USD 0) | — |
| 164w | `164w_L4.6a__live-e2e-surface-plugin-sweep.md` | Round 4 | ticket | Live E2E capstone part 2 — surface & plugin sweep: `hh-acp` via the official ACP SDK client (in-tree client fallback, stated), `hh-mcp-lab` Lab ops over MCP, SDK/embed library-API consumer (binding (a)), packaged plugins out of process (live, USD 0) | — |
| 165 | `165_R4.16__round4-closure.md` | Round 4 | reconcile | Round-4 closure: zero-deferral accounting, BL flips, coverage recompute, readiness (every public surface/binding/plugin `live-executed` or operator `n/a{reason}`), origin/main containment, DF-S1.15-1 full enumeration, spend + GATE-ACCEPT discharge table | — |
| 165a | `165a_R4.16a__e2-python-extension-arms.md` | Round 4 | ticket | Run-time insert (GATE-G6 finding ruling): e2-python `hir-documents` + `ledger-scenarios` extension arms — foreign-run-verified, discharges DF-S1.2-2 + DF-S1.5-3 (USD 0) | — |
| 166 | `166_GATE-G6__round4-discharge.md` | Round 4 | gate | Round-4 discharge + launch-readiness review — the charter's zero-deferral / live / launch thresholds | STOP |
| 167 | `167_R4.17__round4-docs-refresh.md` | Round 4 | docs | Public-facing docs final — README/docs/AGENTS refresh for launch (no conform leg) | — |
| 167a | `167a_HUMAN-H7__launch.md` | Round 4 | human | Operator launch acts: protect main, checks-required bottom-up merges, main CI + gitleaks green → record merged-main SHA, tag v0.1.0 → release, `cargo publish` in order, repo metadata, DONE flip | — |
| 167b | `167b_R4.18__launch-record.md` | Round 4 | reconcile | Launch record: merged-main SHA = tag commit, release URL + published versions verified; OPERATIONAL_READINESS → public | — |

### Round 5 — evidence and adoption (79 rows; decomposition pending review)

Source: [ratified supplemental specification](../evidence-and-adoption-spec.md); supplemental pattern `REQ-[A-H]-[0-9]+`. This adds no mixed canonical matcher. [Partition](../build/planning/2026-10-30_evidence-decomposition.md), [exact supplemental owners](../build/planning/2026-10-30_evidence-coverage.md), [common clauses](../build/planning/2026-10-30_evidence-invariants.md). No new row is landed or gate pre-signed.

| # | file | phase | kind | scope | gate |
|---|---|---|---|---|---|
| 168 | `168_GATE-G8__bootstrap.md` | Round 5 | gate | Review partition and authorize the bounded tooling bootstrap | STOP |
| 169 | `169_R5.1__guard.md` | Round 5 | ticket | Retained supplemental coverage and routing guard | — |
| 170 | `170_R5.2__dispatch.md` | Round 5 | ticket | Prove the actual guarded native dispatch and resume path | — |
| 171 | `171_R5.3__adr-exec.md` | Round 5 | ticket | Prepare execution, effect and Account amendment dossier | — |
| 172 | `172_R5.4__adr-receipt.md` | Round 5 | ticket | Prepare native profile and producer-reference admission dossier | — |
| 173 | `173_R5.5__adr-methods.md` | Round 5 | ticket | Prepare method, encoding and numerical-validation admission dossier | — |
| 174 | `174_GATE-G9__admit.md` | Round 5 | gate | Admit exact architecture and method contracts | STOP |
| 175 | `175_R5.6__launch.md` | Round 5 | ticket | Recoverable launch and subject funding binding | — |
| 175 note | | | | | size-deviation ruling 2026-11-02 — appended dated note on the contract (AMEND, scoped-split review verdict) |
| 176 | `176_R5.7__adopt.md` | Round 5 | ticket | Adopt a launched subject through the existing runtime | — |
| 176 note | | | | | size-deviation ruling 2026-11-02 — appended dated note on the contract (AMEND, scoped-split review verdict) |
| 177 | `177_R5.8__effect.md` | Round 5 | ticket | Bridge Dispatcher durability to the task runtime | — |
| 177 note | | | | | size-deviation ruling 2026-11-02 — appended dated note on the contract (AMEND, scoped-split review verdict; post-hoc — ticket already closed) |
| 178 | `178_R5.9__selection.md` | Round 5 | ticket | Shared first-valid grade selection and immutable revisions | — |
| 178 note | | | | | size-deviation ruling 2026-11-02 — appended dated note on the contract (AMEND, scoped-split review verdict) |
| 179 | `179_R5.10__seal.md` | Round 5 | ticket | Seal submission and persist actual created-to-finished time | — |
| 179 note | | | | | size-deviation ruling 2026-11-02 — appended dated note on the contract (AMEND, scoped-split review verdict) |
| 180 | `180_R5.11__oracle.md` | Round 5 | ticket | Execute and retain isolated instrument oracle attempts | — |
| 180 note | | | | | size-deviation ruling 2026-11-02 — appended dated note on the contract (AMEND, scoped-split review verdict) |
| 181 | `181_R5.12__reserve.md` | Round 5 | ticket | Atomic whole-vector Account cap admission | — |
| 181 note | | | | | size-deviation ruling 2026-11-02 — appended dated note on the contract (AMEND, scoped-split review verdict) |
| 182 | `182_R5.13__physical.md` | Round 5 | ticket | Deduplicated incurred-use and unknown-exposure views | — |
| 182 note | | | | | size-deviation ruling 2026-11-02 — appended dated note on the contract (AMEND, scoped-split review verdict) |
| 183 | `183_R5.14__pending.md` | Round 5 | ticket | Required-grade pending across every scored consumer | — |
| 183 note | | | | | run-time split 2026-11-02 (## Plan extensions): owner-model leg rescoped by appended dated note; consumer wiring → row 183a/R5.14b |
| 183a | `183a_R5.14b__pending-consumers.md` | Round 5 | ticket | Required-grade pending: consumer wiring (hh-results withhold/export, hh-eval compare, hh-embed analysis) — run-time split 2026-11-02 leg (b) of row 183 | — |
| 183a note | | | | | size-deviation ruling 2026-11-02 — appended dated note on the contract (AMEND, scoped-split review verdict) |
| 184 | `184_R5.15__population.md` | Round 5 | ticket | Planned-slot population and historical analysis coordinates | — |
| 184 note | | | | | run-time split 2026-11-02 (## Plan extensions): whole eval contract leg rescoped by appended dated note (sole contract owner per M-A); hh-analysis consumer adapter → row 184a/R5.15b |
| 184a | `184a_R5.15b__population-adapter.md` | Round 5 | ticket | Planned-population consumer adapter (hh-analysis planned_population over ExperimentView × EvalRun.disposition) — run-time split 2026-11-02 leg (b) of row 184 | — |
| 185 | `185_R5.16__beta.md` | Round 5 | ticket | Early routed finite-manifest Bayesian efficacy | — |
| 185 note | | | | | run-time split 2026-11-02 (## Plan extensions): method-contract leg rescoped by appended dated note (Packet D D.2 owner map); analysis/embed routing → row 185a/R5.16b |
| 185a | `185a_R5.16b__beta-routing.md` | Round 5 | ticket | finite_manifest_contrast routing (hh-analysis kind/report + hh-embed strict decode) — run-time split 2026-11-02 leg (b) of row 185 | — |
| 186 | `186_R5.17__early-numeric.md` | Round 5 | ticket | Verify the early offline efficacy route | — |
| 187 | `187_GATE-G10__offline-gate.md` | Round 5 | gate | Accept the narrow offline analysis evidence | STOP |
| 188 | `188_R5.18__retained.md` | Round 5 | ticket | Persist retained context and replay its selection | — |
| 188 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND, scoped-split review verdict) |
| 189 | `189_R5.19__gateway.md` | Round 5 | ticket | Prepared gateway reservations and persistent deadline | — |
| 189 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND, scoped-split review verdict) |
| 190 | `190_R5.20__wire.md` | Round 5 | ticket | Prove retained treatment reaches exact provider bytes | — |
| 190 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND, scoped-split review verdict) |
| 191 | `191_R5.21__profile.md` | Round 5 | ticket | Native evidence profile and immutable snapshot coordinates | — |
| 191 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND, scoped-split review verdict) |
| 192 | `192_R5.22__closure.md` | Round 5 | ticket | Owner-typed reference closure and materialization | — |
| 192 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND, scoped-split review verdict) |
| 193 | `193_R5.23__population-receipt.md` | Round 5 | ticket | Assemble all-planned evidence from owning projections | — |
| 193 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND, scoped-split review verdict) |
| 194 | `194_R5.24__r0.md` | Round 5 | ticket | Repair R0 lifecycle and prove clean-recipient verifyfixed | — |
| 195 | `195_R5.25__recompute.md` | Round 5 | ticket | Recompute frozen analysis through the native owner | — |
| 195 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND, scoped-split review verdict) |
| 196 | `196_R5.26__replay.md` | Round 5 | ticket | Isolated replay and fresh-execution admission cards | — |
| 196 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND, scoped-split review verdict) |
| 197 | `197_R5.27__rights.md` | Round 5 | ticket | Rights, losses, quotas and recipient handoff validation | — |
| 197 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND, scoped-split review verdict) |
| 198 | `198_R5.28__recipe.md` | Round 5 | ticket | One supported native recipe and exact CLI forwarding | — |
| 198 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND, scoped-split review verdict) |
| 199 | `199_R5.29__offline.md` | Round 5 | ticket | Early offline examples and informative Lab lesson | — |
| 199 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND, scoped-split review verdict; ~3.0× new high-water mark) |
| 200 | `200_R5.30__ci.md` | Round 5 | ticket | Example CI modes and bounded refresh workflow | — |
| 201 | `201_R5.31__contrib.md` | Round 5 | ticket | Ordinary contribution and failure-report routes | — |
| 201 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND, scoped-split review verdict; smallest-margin case ~1.0–1.1×) |
| 202 | `202_R5.32__observer.md` | Round 5 | ticket | Confined observer apparatus and Kp4 controls | — |
| 202 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND, scoped-split review verdict; apparatus/battery cut rejected as impl-vs-battery) |
| 203 | `203_R5.33__permission.md` | Round 5 | ticket | Real permission wait, answer and resume matrix | — |
| 203 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND, scoped-split review verdict; fold gate is the O4 cell's own precondition) |
| 204 | `204_R5.34__operations.md` | Round 5 | ticket | Account refusal, exhaustion and operational reporting machinery | — |
| 204 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND, scoped-split review verdict; apparatus/battery cut rejected as impl-vs-battery) |
| 205 | `205_R5.35__position.md` | Round 5 | ticket | Reader spine, evidence cards and portfolio positioning | — |
| 206 | `206_R5.36__metrics.md` | Round 5 | ticket | Mechanism joins and versioned denominator definitions | — |
| 206 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND, scoped-split review verdict; M-C keep-together rule) |
| 207 | `207_R5.37__taskstats.md` | Round 5 | ticket | Task-mixture sensitivity, sharp-null families and tails | — |
| 207 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND, scoped-split review verdict; M-D keep-together rule; both legs over) |
| 208 | `208_R5.38__kl.md` | Round 5 | ticket | Directional KL and correctly labelled bounded equivalence | — |
| 208 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND; M-E keep-together + F.2 seam non-curative; ~3.0× ties high-water) |
| 209 | `209_R5.39__parity-admission.md` | Round 5 | ticket | Authentic paired records and policy applicability | — |
| 209 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND; one-function admit predicate; ~3.0× ties high-water) |
| 210 | `210_R5.40__numerics.md` | Round 5 | ticket | Composed numerical validation and independent method evidence | — |
| 210 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND; M-G keep-together; DF-R5.17-1 discharge bound to this ticket) |
| 211 | `211_R5.41__protocol.md` | Round 5 | ticket | Deterministic central protocol materialization | — |
| 211 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND; materialize+validate one compound predicate) |
| 212 | `212_R5.42__quote.md` | Round 5 | ticket | Per-stage readiness and full exposure quote | — |
| 212 note | | | | | size-deviation ruling 2026-11-03 — appended dated note on the contract (AMEND; one closed predicate; ~3.4× NEW high-water mark) |
| 213 | `213_HUMAN-H8__inputs.md` | Round 5 | human | Bind actual backend, inputs, rights and stage resources | — |
| 214 | `214_GATE-G18__backend-gate.md` | Round 5 | gate | Authorize narrowly quoted backend feasibility preflight | STOP |
| 215 | `215_R5.42a__backend-preflight.md` | Round 5 | ticket | Earn bounded native backend feasibility evidence | — |
| 215 note | | | | | fleshed 2026-11-03 — skeleton → ticket under GATE-G18 PASSED (operator verbatim "passed. proceed" 23:19:09Z); contract rewritten with Run line, concrete pins/probes/stops and numbered ACs bound to the admitted scope (AC-1 anchor retained); decision rows for HUMAN-H8/GATE-G18 appended verbatim to LEDGER GATE DECISIONS |
| 216 | `216_GATE-G11__execute-gate.md` | Round 5 | gate | Authorize exact S1 and S4 executions | PASSED 2026-11-04T01:13:12Z |
| 216 note | | | | | PASSED per the presented option (operator verbatim "Confirm, please resume and continue autonomously"; block sha256 `9bdf5c27d044`): surviving-observer proof accepted for confinement/observer/probe; backend verified on the real podman handshake; carried unmet predicate = instrument `probe()` verb live at S1/S4 bind before any cell's probe evidence counts (compensating control: probe evidence withheld until the verb verifies; ENOENT-on-both-lanes machinery repair recorded, never simulated); GATE DECISIONS row appended verbatim |
| 217 | `217_R5.43__useful.md` | Round 5 | ticket | Execute two fixed useful-task subjects | — |
| 217 note | | | | | fleshed 2026-11-04 — skeleton → ticket under GATE-G11 PASSED; contract rewritten with Run line, frozen binds (subject-1 → a-hello, subject-2 → a-sum, first two in committed suite order), podman backend, concrete pins/legs/stops and numbered ACs bound to the admitted scope (AC-1 anchor retained; NC-1…NC-9 incl. the carried probe predicate + ≤1 retry bound + §9.2 worksheet); GATE DECISIONS row for GATE-G11 appended verbatim to LEDGER |
| 218 | `218_R5.44__ops-live.md` | Round 5 | ticket | Execute the confined operational proof matrix | GATE-G11 PASSED |
| 219 | `219_R5.45__trace.md` | Round 5 | ticket | Actual task trace, bounded edit and example integration | — |
| 219 note | | | | | size-deviation ruling 2026-11-04 — appended dated note on the contract (AMEND; one shared card-runner slice; ~1.17× smallest crossing) |
| 220 | `220_GATE-G12__activation-gate.md` | Round 5 | gate | Authorize activation then fixed pilot | STOP |
| 221 | `221_R5.46__pilot.md` | Round 5 | ticket | Collect bounded activation evidence (pilot leg withheld pending GATE-G12 Reading 2) | GATE-G12 Reading 1 PASSED |
| 222 | `222_GATE-G13__parity-gate.md` | Round 5 | gate | Freeze and fund authentic original-runner parity | STOP |
| 223 | `223_R5.47__parity-live.md` | Round 5 | ticket | Record the declared N=0 parity disposition (tranche withheld) | GATE-G13 PASSED — N=0 declared |
| 223 note | | | | | fleshed 2026-11-04 — skeleton → ticket under GATE-G13 PASSED — N=0 declared (operator verbatim "confirm, proceed" 07:12:23Z; block sha256 `29be1faa6511`); contract rewritten with Run line + numbered ACs bound to the N=0 scope (AC-1 anchor retained): the skeleton's execute-at-frozen-N scope has nothing to execute at N=0 — the honest record is a typed withheld/N=0 packet (`hh-parity-n0/1`), never a fabricated tranche; tranche absent, machinery exercised without execution, parity quote `not_requested`, S3 unmet, dependent confirmation blocked; GATE-G13 decision row appended verbatim to LEDGER GATE DECISIONS |
| 224 | `224_GATE-G14__confirm-gate.md` | Round 5 | gate | Preregister and authorize held-out confirmation | STOP |
| 225 | `225_R5.48__confirm.md` | Round 5 | ticket | Record the withheld confirmation disposition (tranche absent) | GATE-G14 PASSED — quote-only confirmation |
| 225 note | | | | | fleshed 2026-11-04 — skeleton → ticket under GATE-G14 PASSED — quote-only confirmation (operator verbatim "confirmed, please continue fully autonomously" 08:04:17Z; block sha256 `640d68742873`); contract rewritten with Run line + numbered ACs bound to the withheld scope (AC-1 anchor retained): the skeleton's execute-fixed-cohort scope has nothing to execute — quote-only admission, parity absent at G13 N=0 → dependent blocked + H8 worksheet quote-only — the honest record is a typed withheld/blocked packet (`hh-confirm-withheld/1`), never a fabricated cohort; frozen 30-task manifest re-materialized (`protocol_id` recompute), machinery exercised without execution, confirmation quote `not_requested`/`blocked{prerequisite:parity}`, partials retained-empty, no retrospective smaller manifest, S4 unmet; GATE-G14 decision row appended verbatim to LEDGER GATE DECISIONS |
| 226 | `226_R5.49__study-report.md` | Round 5 | ticket | Report and recompute admitted study results | GATE-G14 PASSED — quote-only confirmation |
| 226 note | | | | | fleshed 2026-11-04 — skeleton → ticket under GATE-G14 PASSED — quote-only confirmation (operator verbatim "confirmed, please continue fully autonomously" 08:04:17Z; block sha256 `640d68742873`); contract rewritten with Run line + numbered ACs bound to the recompute scope (AC-1 REQ-D-009 anchor retained): the report recomputes admitted results from the nine committed packets — activation/pilot/ops-live executed, pre-flight inconclusive probe, s1-useful failed, parity/confirmation withheld — refolded dispositions, re-derived denominators/tails/bounds/ids with byte/consistency equality, never re-picked or fabricated; unavailable families stay unavailable (no confirmation evidence to report); `hh-study-report/1` legs `freeze_identities|pre_flight|useful_s1|ops_live|activation|pilot|parity|confirmation|families|costs`; USD $0.00; S1/S3/S4 unmet |
| 227 | `227_HUMAN-H9__participants.md` | Round 5 | human | Authorize recipient, optional exercises and formative participation | — |
| 228 | `228_GATE-G15__participation-gate.md` | Round 5 | gate | Admit cleared recipient and participant procedures | STOP |
| 229 | `229_R5.50__plugin.md` | Round 5 | ticket | Record the unselected existing-component disposition (stage voided) | GATE-G15 PASSED — out-of-scope disposition |
| 229 note | | | | | fleshed 2026-11-04 — skeleton → ticket under GATE-G15 PASSED — out-of-scope disposition (operator verbatim "accept, continue" 14:32:29Z; block sha256 `0e5bd136858c`); contract rewritten with Run line + numbered ACs bound to the unselected scope (AC-1 anchor retained): the participation stage is voided this round — the plugin package is NOT selected, the honest record is a typed `unselected{stage_voided}` packet (`hh-plugin-unselected/1`), never a fabricated walkthrough; manifest template pin-verified/decoded/admitted, typed refusals exercised without execution, every walkthrough phase absent zero-count, participant/outreach claims withheld (DF-H9-1 stays open); GATE-G15 decision row already in LEDGER GATE DECISIONS |
| 230 | `230_R5.51__interchange.md` | Round 5 | ticket | Record the unselected native-to-external consumer disposition (stage voided) | GATE-G15 PASSED — out-of-scope disposition |
| 230 note | | | | | fleshed 2026-11-04 — skeleton → ticket under GATE-G15 PASSED — out-of-scope disposition (operator verbatim "accept, continue" 14:32:29Z; block sha256 `0e5bd136858c`); contract rewritten with Run line + numbered ACs bound to the unselected scope (AC-1 REQ-B-102 anchor retained): the participation stage is voided this round — no consumer/direction is selected, the honest record is a typed `unselected{stage_voided}` packet (`hh-interchange-unselected/1`), never a fabricated artifact→format→reader exercise; ten pins (nine H8 artifacts + committed `inspect_eval_log` fixture — S6's preferred consumer format), `ForeignFormat` closed-sum/direction-table decls asserted verbatim, direction/unknown refusals exercised through the real machinery, every exercise phase absent zero-count, participant/outreach/compatibility claims withheld (DF-H9-1 stays open) |
| 231 | `231_R5.52__outside.md` | Round 5 | ticket | Record the withheld outside clean-recipient verify/recompute disposition (stage voided) | GATE-G15 PASSED — out-of-scope disposition |
| 231 note | | | | | fleshed 2026-11-04 — skeleton → ticket under GATE-G15 PASSED — out-of-scope disposition (operator verbatim "accept, continue" 14:32:29Z; block sha256 `0e5bd136858c`); contract rewritten with Run line + numbered ACs bound to the withheld scope (AC-1 anchor retained): the participation stage is voided this round — NO outside reviewer exists (HUMAN-H9 withheld, DF-H9-1 stays open) and no outside verify/recompute executes; the honest record is a typed `withheld{stage_voided}`/reviewer-absent packet (`hh-outside-withheld/1`), never an invented outside run; ten pins (nine H8 artifacts + committed cross-impl `bundle.json` — the cleared-artifact substrate), §6.3 procedure vocabulary asserted verbatim (noncumulative R levels, FreshLevel spellings, closed card refusal codes, six prior-engineering record schemas, replay marker prefix, frozen tolerance), reviewer-absent/independence gates exercised through the real admit_fresh/admit_replay/compute_independence machinery, every procedure phase absent zero-count, participant/outreach/procedure claims withheld (DF-H9-1 stays open) |
| 232 | `232_R5.53__formative.md` | Round 5 | ticket | Record the withheld formative evaluator/contributor observation disposition (stage voided) | GATE-G15 PASSED — out-of-scope disposition |
| 232 note | | | | | fleshed 2026-11-04 — skeleton → ticket under GATE-G15 PASSED — out-of-scope disposition (operator verbatim "accept, continue" 14:32:29Z; block sha256 `0e5bd136858c`); contract rewritten with Run line + numbered ACs bound to the withheld scope (AC-1 anchor retained): the participation stage is voided this round — NO cohort exists (HUMAN-H9 withheld, DF-H9-1 stays open) and no formative session/branch/observation runs; the honest record is a typed `withheld{stage_voided}`/cohort-absent packet (`hh-formative-withheld/1`), never a fabricated session; eleven pins (nine H8 artifacts + committed ex-03/ex-04 family cards — the cleared checked-task artifacts), §7/§8 formative-surface vocabulary asserted verbatim (schema/runner decls, four-family case set, closed examples/recipe refusal codes, pass|fail|expected_refusal verdicts, twelve contrib check ids + seven lanes, six trace legs, frozen §8.4 rubric/measures/session/cohort shape), typed refusals + the two real static checkers + a real ex-03 scratch run exercised through the landed `examples`/`recipe` machinery (facade home — env cannot reach them without a dev-graph cycle), every cohort/participant/measure phase absent zero-count, participant/outreach/usefulness/adoption/causal/pooled claims withheld (DF-H9-1 stays open) |
| 233 | `233_GATE-G16__publication-gate.md` | Round 5 | gate | Disposition capability and scientific publication scope | STOP |
| 234 | `234_HUMAN-H10__publish.md` | Round 5 | human | Perform explicitly approved publication and outreach | — |
| 235 | `235_R5.54__publication-record.md` | Round 5 | ticket | Record the withheld publication disposition (stage voided) | GATE-G16 PASSED — out-of-scope disposition |
| 235 note | | | | | fleshed 2026-11-04 — skeleton → ticket under GATE-G16 PASSED — out-of-scope disposition (operator verbatim "confirm and proceed" 18:53:32Z; block sha256 `1b88c0ef16ba`); contract rewritten with Run line + numbered ACs bound to the withheld scope (AC-1 anchor retained): the publication stage is voided this round — NO public acts/contacts/content were authorized (HUMAN-H10/H11 WITHHELD, DF-H9-1 stays open) and nothing published; the honest record is a typed `withheld{stage_voided}`/`no_publication` packet (`hh-publication-withheld/1`), never a fabricated publication record; ten pins (nine H8 artifacts + the committed `hh-study-report/1` spine; the GATE-G16/H10/H11 readouts echoed verbatim as leg facts — living append-only records, never pinned), §8.3 spine/claim/correction vocabulary asserted verbatim (ten-leg study decls, `reported\|failed\|inconclusive` codec, nine-family statuses incl. adverse `failed{s1_useful}`, four rights schemas, closed `AuthorityClass` order, six-stage order, nine release-note fields, seven report-spine groups, eight channel rules), the adverse + unmet study results carried verbatim (`check_echo` + `unmet{efficacy_unavailable;parity_withheld}` + s1/s3/s4 unmet — no promotional inflation), typed refusals exercised through the real `evaluate_families`/`evaluate_useful`/`evaluate_parity_stage`/`evaluate_costs`/`check_echo`/`AuthorityClass::parse` machinery, every public act absent zero-count, all claims withheld (DF-H9-1 stays open) |
| 236 | `236_HUMAN-H11__value-dates.md` | Round 5 | human | Perform bounded manual day-30 and day-90 review | — |
| 237 | `237_R5.55__value.md` | Round 5 | ticket | Record the withheld bounded adoption/contribution follow-up disposition (stage voided) | GATE-G16 PASSED — out-of-scope disposition |
| 237 note | | | | | fleshed 2026-11-04 — skeleton → ticket under GATE-G16 PASSED — out-of-scope disposition (operator verbatim "confirm and proceed" 18:53:32Z; block sha256 `1b88c0ef16ba`) + HUMAN-H11 recorded WITHHELD (no day-30/+90 dates exist — the calendar derives from actual publication, which did not occur); contract rewritten with Run line + numbered ACs bound to the withheld scope (AC-1 anchor retained): the publication stage is voided this round — NOTHING published, NO review dates exist, NO observation is compiled and NO contacts/raw observations were ever created (nothing to delete; no earlier-withdrawal evidence exists); the honest record is a typed `withheld{stage_voided}`/`no_observation` packet (`hh-value-withheld/1`), never a fabricated review; eleven pins (nine H8 artifacts + the committed `hh-study-report/1` and `hh-publication-withheld/1` packets — byte-copy fixtures; the GATE-G16/H10/H11 readouts echoed verbatim as leg facts — living append-only records, never pinned), §8.3/§8.4 review/rubric vocabulary asserted verbatim (six-stage order ending `manual_day30_day90_value_review`; seven-measure denominator table; `continue\|repair\|narrow\|stop` outcomes; ≤24h maintainer ceiling; deletion rule + separate receipt retention; missing-follow-up/no-inference/no-population/tiny-strata honesty rules), predecessor packets' adverse + unmet + absent members carried verbatim (`study:unmet{efficacy_unavailable;parity_withheld}` + `adoption:unavailable{not_started}` — absence of adoption remains an observed outcome, never hidden success; the pinned publication packet re-folded `verified` through the real predecessor evaluators), typed refusals exercised through the real `evaluate_families`/`check_echo`/`evaluate_costs`/`evaluate_publication`/`AuthorityClass::parse` machinery, every review/observation/funnel/contact/deletion/withdrawal phase absent zero-count, all claims withheld (DF-H9-1 stays open) |
| 238 | `238_CAP5.1__cap1.md` | Round 5 | capstone | Independent whole-scope gap hunt | — |
| 238 note | | | | | fleshed 2026-11-04 — capstone contract bound to twelve concrete records-in gap-hunt checks NC-1…NC-12 (dated note on the contract): packet inventory/fold-consistency re-folds, gate↔record verbatim checks (G18/G11/G12 readings/G13-N0/G14/G15/G16 + H8–H11 readouts), deferral-reference integrity (every cited DF-id resolves in DEFERRALS.md), coverage-register uniqueness/anchor/contributor checks over all 180 literal rows, BUILD_INDEX/PHASE-LOG consistency, withheld-claim over-claim scan, coverage-anchor⇄contributing-record binding, owed-work-home check, readout completeness; REQ anchors unmoved (contributing slice only); artifacts `docs/build/reports/round5/{COVERAGE_MATRIX.csv,CAPSTONE_GAP_ANALYSIS.md}` + packet `reports/2026-11-04-cap5.1-gap-hunt.json` + checker `docs/build/tools/cap5_gap_hunt.py` |
| 239 | `239_CAP5.2__cap2.md` | Round 5 | capstone | Composed execution, methods and recipient verification | — |
| 240 | `240_CAP5.3__cap3.md` | Round 5 | capstone | Close layers and prepare fresh acceptance | — |
| 240 note | | | | | fleshed 2026-11-04 — capstone contract bound to ten concrete records-in closure checks CL-1…CL-10 (dated note on the contract): matrix recompute (engineering-closed vs requirement-satisfied + highest evidence/domain ceiling), five-layer fold (engineering/research/portability/public/adoption from committed packet dispositions), per-ID evidence citations, unique owed-work homes (DEFERRALS.md rows / GATE-G17 contract / landed ids), CAP5.1 finding reconciliation + LEDGER OPEN FINDINGS adjudication, withheld-never-promoted and no-old-signature negative scans, three-part signature list (accepted deviations / scoped owed legs / waiver requests), build-never-DONE guard, GATE-G17 acceptance prep with artifact digests; REQ-C-005/REQ-H-009 primary anchors unmoved; artifacts `docs/build/reports/round5/CAPSTONE_CLOSURE.md` + packet `reports/2026-11-04-cap5.3-closure.json` (`hh-cap5-closure/1`) + checker `docs/build/tools/cap5_closure.py` |
| 241 | `241_GATE-G17__accept.md` | Round 5 | gate | Fresh round-5 acceptance (GATE-ACCEPT role) | STOP |
| 242 | `242_REC5.1__rec1.md` | Round 5 | reconcile | Reconcile backlog and current readiness | — |
| 243 | `243_REC5.2__rec2.md` | Round 5 | reconcile | Reconcile landed code, ADRs and supplemental coverage | — |
| 244 | `244_REC5.3__rec3.md` | Round 5 | reconcile | Prepare integration recommendation from actual branch and CI state | — |
| 245 | `245_DOC5.1__doc1.md` | Round 5 | docs | Refresh reader documentation from accepted evidence | — |
| 246 | `246_DOC5.2__doc2.md` | Round 5 | docs | Refresh agent ownership and verification guidance | — |
| 247 | `247_R5.56__egress-variant.md` | Round 5 | ticket | S4-completion extension (## Plan extensions): admit the scoped `bridge`-network cell profile as a first-class `PodmanBackend` variant — declared `declared_deps` egress admission (`cell_network: bridge`, `policy_net_mode: public` + `residual_channels[host_bridge]`); `none` stays default | — |
| 248 | `248_R5.57__verifier-bound.md` | Round 5 | ticket | S4-completion extension (## Plan extensions): scoped machinery admission relaxing `swe-bench-astropy-2`'s declared verifier bound — recorded verbatim, never a silent bound change — so its real apt+venv+`pip install -e` bootstrap can run (10 `verifier_unavailable` slots) | — |
| 249 | `249_R5.58__s4-completion.md` | Round 5 | ticket | S4-completion extension (## Plan extensions): re-execute the 50 inconclusive frozen-cohort slots (40 `image_unavailable:client_build_failed` + 10 `verifier_unavailable`) on the provisioned GCE podman backend, `egress_profile: declared_deps` verbatim per slot — fold the completed cohort into the S4 record; fix-git stays `inconclusive{upstream_deleted}` | — |
| 250 | `250_GATE-G19__efficacy-ruling.md` | Round 5 | gate | S4-completion extension (## Plan extensions): rule the efficacy-inference admission — complete-cohort vs bounded-inference on the executed base (~290/300 ceiling given fix-git) | STOP |
| 251 | `251_R5.59__efficacy-closure.md` | Round 5 | ticket | S4-completion extension (## Plan extensions): efficacy verdict + study recompute over the completed cohort + deprovision the GCE backend (mandatory tracked AC, teardown receipt) + round closure | — |


### Round 6 — 2026-11-07 · experiments first pass (decompose-spec mode=extend; tail=minimal)

Source: [ratified experiments supplement](../experiments-spec.md) (canonical v0.3, Q-X20) and its [frozen hand-off](../experiments-decomposition-prompt.md); supplemental pattern `REQ-X[A-H]-[0-9]+` (a second supplement beside round 5's `REQ-[A-H]-[0-9]+`; no mixed matcher). [Partition, Phase-4 review, operator re-partition and tail split](../build/planning/2026-11-07_round6-decomposition.md) · [REQ-X owner register](../build/planning/2026-11-07_round6-coverage.md) ([json](../build/planning/2026-11-07_round6-coverage.json); checker `docs/build/tools/check_round6_coverage.py`) · [Round-6 contract invariants](../build/planning/2026-11-07_round6-invariants.md). 74 rows: 45 tickets + 4 tail runs = 49 implement-spec rows; 5 window skeletons; 13 gates; 7 HUMAN rows. The whole first pass is capped at $100 (model ≤ $70, compute ≤ $20, $10 unauthorized reserve); no row authorizes spend — only the recorded spend/provisioning gates do. No row is landed and no gate is pre-signed.

| # | file | phase | kind | scope | gate |
|---|---|---|---|---|---|
| 252 | `252_GATE-G20__bootstrap.md` | Round 6 | gate | Review the re-partitioned plan and coverage register; operator decides Q-X46 (A recommended, B′ offered), the W1 upload deviation (now hosted as W2’s first step) and the… | STOP |
| 253 | `253_R6.1__guard-x.md` | Round 6 | ticket | GUARD-X (a): Extend `hh-supplement-guard/1`: second frozen source, REQ-X register legs over this JSON (Appendix A id source; § anchors + Appendix-A hook resolution), Rou… | — |
| 254 | `254_R6.2__p1-provenance-hardening.md` | Round 6 | ticket | P1-A: Commit the scratch archive (operator-disk input, manifest sha256 pinned; typed refusal if absent), raw records, content digests and `p1_records.py` with its battery | — |
| 255 | `255_R6.3__p1-corrections-record.md` | Round 6 | ticket | P1-C + P1-D: Dated corrections, S4 deviation record, AR-01 (+AR-02/AR-03 records; Q-X25 default) and the dated study recompute folding DF-CAP5.1-1; R5.59 bytes unchanged | — |
| 256 | `256_R6.4__site-shell.md` | Round 6 | ticket | Instrument design system, tokens test, glyph rasterizer, shell and all-absent site | — |
| 257 | `257_GATE-G21__mock-review.md` | Round 6 | gate | Operator views the rendered mock (both themes, four viewports); approve "Instrument" or redirect (Q-X43) | STOP |
| 258 | `258_R6.5__site-generator-phase1.md` | Round 6 | ticket | F2-b: Stdlib generator core, `hh-site-data/1`, named inputs, derivations D-1…D-8, drift | — |
| 259 | `259_R6.6__site-claims-pages.md` | Round 6 | ticket | F2-f: `claims-lexicon.json` (C-25 byte-identical refactor), `check-site.sh` legs, mutation battery, ci step | — |
| 260 | `260_R6.7__price-lane.md` | Round 6 | ticket | PRICE: `PricingTable.rate_unit`; the integer-µ$ money unit and the one rounding rule (shared owner); `NoPrice{unrepresentable_rate}` (AR-09) | — |
| 261 | `261_R6.8__runner-core.md` | Round 6 | ticket | RUNNER-CORE (a): `hharness-runner` crate, engine drive, K-2 edge check, `hh-experiment-slot/1` with the closed `withheld{…}` member set, outcome map (AR-04) | — |
| 262 | `262_R6.9__cell-deadline-verdict.md` | Round 6 | ticket | CELL-SPEC: Helper WORKDIR, cpu/memory limits, kernel-mediated copy-in/out, digest-only images (AR-06) | — |
| 263 | `263_R6.10__proxy-core-canon.md` | Round 6 | ticket | PROXY-CORE-a: `hh-model-proxy` server, Json control channel, token gate, surfaces, field policy, `GenParamPolicy`, durable receipts (AR-08, AR-10) | — |
| 264 | `264_R6.11__proxy-release-budget.md` | Round 6 | ticket | PROXY-CORE-b: Release modes, non-stream deadline, failure taxonomy, crash recovery, catalog identity stop | — |
| 265 | `265_R6.12__replay-archive-index.md` | Round 6 | ticket | REPLAY: Proxy record/replay modes, `RequestCanonicalizer` (identity, json_canonical, `hh-l1-canon`), `RecordedTransport` | — |
| 266 | `266_R6.13__recipe.md` | Round 6 | ticket | RECIPE-a: `gce-backend.sh` quote (declaration quantities only, labelled `pre-quote`) / provision / verify, declaration schema, receipts, fake-shim battery (AR-15) | — |
| 267 | `267_R6.14__cost-reconcile.md` | Round 6 | ticket | COST-RECORD: `hh-compute-cost/1`, `hh-live-pricing/2` compute rows, phase spend ledger, the §3.10 ceiling formula in µ$ (sole compute pricing; AR-14) | — |
| 268 | `268_R6.15__egress.md` | Round 6 | ticket | EGRESS (a): `allowlist_mediated` admission, model socket, static-musl `hh-cell-relay`, residuals (AR-05) | — |
| 269 | `269_R6.16__runner-schedule-supervision.md` | Round 6 | ticket | RUNNER-CORE (c): Packing, schedule kinds (k-round, pair-coupled), reattempt policy, admission cut-off, C rule | — |
| 270 | `270_R6.17__harbor-reproof.md` | Round 6 | ticket | HARBOR-O: Harbor pin (Q-X41 rule at dispatch, S-4), job-config writer, read-only ingest, image-drift, host venv | — |
| 271 | `271_R6.18__select-protocol.md` | Round 6 | ticket | SELECT: `task-selection/1` materializer in hh-eval; seeded split; outcome-field refusals | — |
| 272 | `272_R6.19__estimators.md` | Round 6 | ticket | Single-arm FM rate, flips, $/solve, tied-with-leader route, Holm family, `hh-comparative-results/1` (C-33) | — |
| 273 | `273_R6.20__site-leaderboard.md` | Round 6 | ticket | Leaderboard and frontier components over `hh-comparative-results/1` fixtures | — |
| 274 | `274_R6.21__site-noise-grid-viewer.md` | Round 6 | ticket | F2-c (b): Noise, pilot/smoke, quote and refusal views over fixtures | — |
| 275 | `275_R6.22__admit.md` | Round 6 | ticket | ADMIT-CORE (a): `hh-harness-admission/1` record + validator (AG1–AG9), terms, versions, declarations (AR-18) | — |
| 276 | `276_R6.23__binary-sets-upload-kit.md` | Round 6 | ticket | BINARY-SETS: Carried artifacts: infrastructure and H binary sets plus layers and bundles — pinned-container build recipe, export with sha256 into `artifacts`, IAP load p… | — |
| 277 | `277_R6.24__adapters.md` | Round 6 | ticket | ADAPT-CHAT-PY + ADAPT-CHAT-NODE: Golden renderers for original mini-swe-agent and Pi; closed env; effort; instruction pre-check | — |
| 278 | `278_R6.25__capture-smoke.md` | Round 6 | ticket | CAPTURE: `/logs/agent` copy-out, post-hoc ATIF, integrity bundle, receipt reconciliation, self-modification flag | — |
| 279 | `279_R6.26__ps0-legs-runner-check.md` | Round 6 | ticket | PS0 + LEGS: PS0 probe driver (≤ $0.05 plan: one call per dialect + seed, `tool_choice`, `cache_control`) and `live-verify.sh` legs `ps0`, `pp0`, `corpus`, `w4-main` | — |
| 280 | `280_R6.27__method-dossier-answer-scan.md` | Round 6 | ticket | D1-b (b): Comparative battery incl. first-pass T = 10 / H = 3 / H = 2 grid; review record; AR-17, AR-33 dossier | — |
| 281 | `281_GATE-G23__method-admission.md` | Round 6 | gate | Admit or refuse the protocol, quote, estimators, schedule randomization and AR-33 departures | STOP |
| 282 | `282_R6.28__l1-corpus-runner.md` | Round 6 | ticket | K2 + K3: Observation-replay executor (original run in a cell), synthetic fixtures M1–M19, turn-1 census generator, recorded-response driver | — |
| 283 | `283_R6.29__fp-continuation-holds.md` | Round 6 | ticket | FP runner rules: Cost-only continuation, projection formulas, per-arm caps (expected-cost admission), wall-time rule, stop rules | — |
| 284 | `284_R6.30__fp-seal-select.md` | Round 6 | ticket | FP seal: Outcome seal: sealed projections for readouts, checkpoint, dev partition and internal site profile | — |
| 285 | `285_HUMAN-H12__pages-enable.md` | Round 6 | human | Enable GitHub Pages (Source: GitHub Actions) | — |
| 286 | `286_GATE-G22__pub-p1.md` | Round 6 | gate | Phase-1 publication: `hh-site-publication/1` pinning the phase-1 input set; labels; card transition | STOP |
| 287 | `287_R6.31__pub-p1-record.md` | Round 6 | ticket | Commit the phase-1 publication record; README site link; `[results-site]` transition; deploy read | — |
| 288 | `288_HUMAN-H13__billing-alert.md` | Round 6 | human | GCP billing alert (default $20; 50/90/100 %); billing account and controller `gcloud` auth `provided: yes`; recipients `provided: yes` | — |
| 289 | `289_GATE-G25__prov-w1.md` | Round 6 | gate | PROV-W1: compute quote, dead-man + restart, network posture (Q-X55), re-proof scope, export estimate, Q-X39b | STOP |
| 290 | `290_R6.32__w1-run.md` | Round 6 | ticket | W1 window body: infrastructure-set + bundle + layer builds and export, observe/freeze/prove re-proof, census, smokes, R-replay, teardown, harvest manifest verified (W1’s… | — |
| 290 note | | | | | fleshed 2026-11-09 — skeleton → ticket under GATE-G25 PASSED (operator verbatim "authorized, continue" 20:16Z; the gate readout's agent-draft sha256 e67778fa2c62 confirmed); contract rewritten with Run line, the verbatim_sha256-stamped declaration bounds (quote pq-3e4ad6c78a564b77, ceiling 5,050,420 µ$), the window acts as numbered ACs (AC anchors retained, rule O2); verbatim_sha256 a8428147… stamped into fp-w1.json |
| 290a | `290a_R6.32a__w1-decl-repair.md` | Round 6 | ticket | W1 declaration repair — resolvable package pins + startup-script landing (DF-R6.32-1 stage 1) | — |
| 290b | `290b_GATE-G33__prov-w1-rerun.md` | Round 6 | gate | PROV-W1 re-presented on the corrected declaration — W1 re-authorization (DF-R6.32-1 stage 2) | STOP |
| 290c | `290c_R6.32b__w1-rerun.md` | Round 6 | ticket | W1 window re-execution under the re-authorized declaration (DF-R6.32-1 discharge; fleshes after GATE-G33) | — |
| 290c note | | | | | fleshed 2026-11-09 — skeleton → ticket under GATE-G33 PASSED (operator verbatim "authorized, continue" 23:55Z; the gate readout's agent-draft sha256 959314c5d9c4 confirmed); contract rewritten with Run line, the re-authorized declaration bounds (sha fd13cec601fcc338, verbatim_sha256 a8428147…, quote pq-3e4ad6c78a564b77, ceiling 5,050,420 µ$), the window acts as numbered ACs (AC anchors retained, rule O2); the committed hh_w1 driver + run_leg_reproof wiring carry over; DF-R6.32-1 + DF-R6.28-1 discharge on execution |
| 291 | `291_R6.33__fp-prereg.md` | Round 6 | ticket | Post-replacement list frozen; pre-registration packet hashed (V5 declaration, fallback trigger); W2 quote; FP-S readiness record (Q-X62 clock) | — |
| 292 | `292_R6.34__e2-adr-wire.md` | Round 6 | ticket | E2-T0: Docs-only ADR bundle AR-21, AR-22, AR-23 and the AR-24 §5e.1 amendment text | — |
| 293 | `293_R6.35__tmpl-surface.md` | Round 6 | ticket | E2-T3: `hh-tmpl/1` engine, strict undefined, whitespace control, ledgered uname probe | — |
| 294 | `294_R6.36__surface-tools-renderers.md` | Round 6 | ticket | E2-T2 (b): Extends R6.35's renderer: `tools[]` verbatim, completion surface, `tool_choice` only when declared | — |
| 295 | `295_R6.37__observation-plumbing.md` | Round 6 | ticket | G18: durable model-view rendering of exec observations, replay re-serves it | — |
| 296 | `296_GATE-G24__ar24-amendment.md` | Round 6 | gate | AR-24 canonical amendment `stop_rule.submit{marker, line, require_returncode}`: approve or refuse | STOP |
| 297 | `297_R6.38__strategy-exec.md` | Round 6 | ticket | E2-T5: Strategy params from slots, submit marker detection, format-error semantics, retry policy | — |
| 298 | `298_R6.39__exec-defaults-topology.md` | Round 6 | ticket | E2-T6 (b): `exec_defaults`, helper merged stdio, in-cell process-tree kill, `returncode = -1` rendering | — |
| 299 | `299_HUMAN-H14__account-setup.md` | Round 6 | human | Pre-FP-S account setup, one operator batch with three items: (1) Ollama automatic usage billing off (or meter-only recorded), exclusivity per window, `OLLAMA_API_KEY pro… | — |
| 300 | `300_GATE-G26__fp-s.md` | Round 6 | gate | FP-S first-pass spend: verbatim A ≤ $70, m, A_eff, caps, wall-time rule, fallback trigger, W2 quote, prereg hash, upload authorization (covers every window’s ARCHIVE-UPL… | STOP |
| 301 | `301_R6.40__w2-run.md` | Round 6 | ticket | W2 window body: first, ARCHIVE-UPLOAD-W1 from the controller under the FP-S upload authorization (operator-accepted deviation; read-back verify, index commit), refusing… | — |
| 301 note | | | | | fleshed 2026-11-10 — skeleton → ticket under GATE-G26 PASSED (operator verbatim "PASSED — authorize now" 22:17:29Z; the gate readout's agent-draft sha256 37b320bf9a24 confirmed); contract rewritten with Run line, the verbatim_sha256-stamped declaration bounds (quote pq-89f25ab8f891d511, ceiling 2,408,510 µ$, verbatim_sha256 e92a8f33…), the blocked-freeze predicate typed (subject slots admit only on a frozen list — `withheld{un_reproofed_successor}`/`withheld{no_adjacent_donor}`, never scored refusals), the window acts as numbered ACs (AC anchors retained, rule O2) |
| 302 | `302_R6.41__compaction-participant.md` | Round 6 | ticket | E2-T7: `compaction_strategy` slot wiring; absent slot byte-identical | — |
| 303 | `303_R6.42__partition-mini-hir.md` | Round 6 | ticket | FP-RECORD-PARTITION: Partition the W2 corpus by task (dev/gate-A/gate-B); commit digests; sealed dev projection | — |
| 304 | `304_R6.43__sweep-d3fp.md` | Round 6 | ticket | E2-T10: Enumerate → sealed levels → `LevelSpec.ref_`; declared-delta and liveness refusal | — |
| 305 | `305_GATE-G27__prov-w3.md` | Round 6 | gate | PROV-W3: compute quote incl. H-set build/export and load; frozen H record named; disposition `run` \ | STOP |
| 306 | `306_R6.44__w3-run.md` | Round 6 | ticket | W3 window body: load, H-set build + export, L1.0/L1.1/L1.2 on gate-A, teardown, harvest, ARCHIVE-UPLOAD-W3 (FP-S upload authorization); or fleshed in place to `unused{…}… | — |
| 306 note | | | | | fleshed 2026-11-11 — skeleton → ticket under GATE-G27 PASSED — disposition `run` (operator verbatim "you're authorized to proceed" 2026-11-11T08:00:03Z; the gate readout's agent-draft sha256 7f2502c40d0f5c59 confirmed); contract rewritten with Run line, the verbatim_sha256-stamped declaration bounds (quote pq-c0890eab0910fbc0, ceiling 2,408,510 µ$, verbatim_sha256 be8c1ebb…, model_line none — $0 model, no deliver-secret), the H-set build/export + frozen-digest mechanics (set_digest frozen at G-L1), the blocked-freeze predicate typed (the L1 corpus leg admits only on a frozen list — `withheld{un_reproofed_successor}`/`withheld{no_adjacent_donor}`, never scored refusals), the window acts as numbered ACs (AC anchors retained, rule O2) |
| 307 | `307_GATE-G28__prov-wc.md` | Round 6 | gate | PROV-Wc (at most once): `triggered{W1′\ | STOP |
| 308 | `308_R6.45__wc-run.md` | Round 6 | ticket | Wc contingency body (W1′ repair re-proof, W3′ L1 rerun on gate-B, or restart overflow) with its harvest and ARCHIVE-UPLOAD-Wc; not triggered → fleshed in place to a tick… | — |
| 308 note | | | | | fleshed 2026-11-11 — skeleton → ticket under GATE-G28 PASSED — disposition `triggered{W1′}` (operator verbatim "triggered{W1′}" 2026-11-11T13:09:23Z; the gate readout's agent-draft sha256 cad0ffd70323f4bc confirmed); contract rewritten with Run line, the verbatim_sha256-stamped declaration bounds (quote pq-556b0a0f5d853edb, ceiling 1,937,300 µ$ ~$1.94, verbatim_sha256 a2b84b81…, model_line none — $0 model, deliver-secret ABSENT), the W1′ body typed (the O-surface machinery repair — the Harbor-oracle-through-local-podman path that `o_fail`ed all 20 W1 re-proofs — + the re-proof on the 14 `needs: wc_reproof` members ≤ ~42 oracle trials at C = 4; `reproofed` verdicts → `task_lists.state: frozen`, a second `o_fail` → `blocked` verbatim, never fabricated; the rebuilt carried artifact's REQ-XC-330 new-version record), the window acts as numbered ACs (no owned ids — contributing rows retain owners, rule O2) |
| 308b | `308b_GATE-G28b__prov-wc2.md` | Round 6 | gate | PROV-Wc2 (scope amendment — the second repair window): the GATE-G28b scope-decision's compute authorization for the mediated-egress re-proof; dispositions `run` \| `not_run` | — |
| 308b note | | | | | inserted 2026-11-11 — run-time gate insert under the GATE-G28b scope-decision (LEDGER GATE DECISIONS row; operator verbatim "New repair window" 2026-11-11T19:23:10Z): a second repair window beyond the declared at-most-once Wc (discharged at R6.45) for the O-surface machinery's third defect (mediated-egress leg — H-allow 0/R on all 14). Decision recorded **PASSED — run** (operator verbatim "okay sounds good. i authorize all the above." 2026-11-11T21:00:36Z; readout GATE-G28b Status PASSED under `docs/build/readouts/`, agent-draft sha256 38b8eee326c2374a; verbatim_sha256 `e8dd362b…` stamps `fp-wc2.json`; Σ-exceed authorized verbatim "that's okay if it exceeded by a little" — 21,416,790 µ$ ≈ $21.42). Sequenced `308b` (308a was allocated to the window body at construction); the row precedes `308a` in chain order — the gate authorizes its body |
| 308a | `308a_R6.45b__wc2-run.md` | Round 6 | ticket | Wc2 window body (second repair window — scope amendment under the GATE-G28b scope-decision): LOAD, the mediated-egress re-proof on the repaired runner (`hh-w1` sha256:f9b6ad05…), the frozen-list outcome, teardown, harvest, ARCHIVE-UPLOAD-Wc2 (cites Wc's archive_verified index) + SETTLE-Wc2 | — |
| 308a note | | | | | inserted + fleshed 2026-11-11 — scope amendment beyond the declared at-most-once Wc (spec §10.1.4 row Wc, discharged at R6.45): the GATE-G28b scope-decision (LEDGER GATE DECISIONS row; operator verbatim "New repair window" 2026-11-11T19:23:10Z) authorized a second repair window for the O-surface machinery's third defect (mediated-egress leg — H-allow 0/R on all 14, `verifier_unavailable:reward_missing`, `denied_hosts: []`); the repair merged `5b8e8f28` → `hh-w1` sha256:f9b6ad05… (REQ-XC-330 version record `wc2-repair-record.json`); the Σ-exceed is authorized verbatim — "that's okay if it exceeded by a little" (Σ declared ceilings 19,793,630 + Wc2 1,623,160 = 21,416,790 µ$ ≈ $21.42). Machinery committed this insert: `fp-wc2.json` (gate PROV-Wc2, quote pq-95bf3c1ff646a476, ceiling 1,623,160 µ$ ~$1.62, model_line none, D 3 h / in-guest 195 min, C = 4, h_r 6 h, egress 1 GiB, verbatim_sha256 + runner.commit all-zeros pending the gate/PROV stamps) + `2026-11-11-fp-wc2-quote.json` (hh-compute-quote/1 — planning 732,994, bound 2,096,465) + the fleshed contract (Run line, the window acts as numbered ACs — no owned ids, contributing rows retain owners, rule O2). **PROV-Wc2 presentation owed** — the GATE-G28b readout stamps the verbatim at PASS; dispatch holds on it. |
| 308d | `308d_GATE-G28c__prov-wc3.md` | Round 6 | gate | PROV-Wc3 (scope amendment — the third repair window): the GATE-G28c scope-decision's compute authorization for the longer-D re-proof on the twice-repaired runner (mediated-egress fix + the `pkill` fix); dispositions `run` \| `not_run` | — |
| 308d note | | | | | inserted 2026-11-12 — run-time gate insert under the GATE-G28c scope-decision (LEDGER GATE DECISIONS row; operator authorization "a longer-D window + the pkill fix", 2026-11-12T03:30Z): a third repair window beyond the declared at-most-once Wc (discharged at R6.45) and the recorded Wc2 amendment (discharged at R6.45b — inconclusive at the 3 h dead-man at 28/30 surfaces) for the debts Wc2 recorded — DF-R6.45b-1 (pace) + DF-R6.45b-2 (`pkill` absent). Decision recorded **PASSED — run** (operator verbatim "i authorize to proceed" 2026-11-12T04:49:05Z; readout GATE-G28c Status PASSED under `docs/build/readouts/`, agent-draft sha256 6da9f848d09ac539; verbatim_sha256 `c32505f3…` stamps `fp-wc3.json`; Σ-exceed recorded — 23,668,230 µ$ ≈ $23.67 under the operator's authorization). Sequenced `308d` (308c was allocated to the window body at construction); the row precedes `308c` in chain order — the gate authorizes its body. |
| 308c | `308c_R6.45c__wc3-run.md` | Round 6 | ticket | Wc3 window body (third repair window — scope amendment under the GATE-G28c scope-decision): LOAD, the longer-D re-proof on the twice-repaired runner (mediated-egress fix + the `pkill` fix), the frozen-list outcome, teardown, harvest, ARCHIVE-UPLOAD-Wc3 (cites Wc2's archive_verified index) + SETTLE-Wc3 | — |
| 308c note | | | | | inserted + fleshed 2026-11-12 — scope amendment beyond the declared at-most-once Wc (spec §10.1.4 row Wc, discharged at R6.45) and the recorded Wc2 amendment (discharged at R6.45b — inconclusive at the 3 h dead-man at 28/30 surfaces): the GATE-G28c scope-decision (LEDGER GATE DECISIONS row; the longer-D + `pkill`-fix authorization, 2026-11-12) authorized a third repair window for the debts Wc2 recorded — DF-R6.45b-1 (the re-proof's real-work pace exceeds 3 h at R=3 — D → 5 h / in-guest 315 min covers held-30's ~3.3 h pace + dev-4's ~8 surfaces) + DF-R6.45b-2 (`pkill` absent in task env PATH → `cell-terminate` machinery exceptions on 3 members; the `terminate_group` `/proc`-cmdline-walk repair is landed `b25adc21` on `codex/harnessharness-o-repair-4` with its REQ-XC-330 record `wc3-repair-record.json` (`hh-w1` `sha256:c8184fed…`, helper `sha256:ed4e132a…`) — its merge is a recorded window prerequisite, the runner carries BOTH fixes); the Σ-exceed is recorded — Σ declared ceilings 21,416,790 + Wc3 2,251,440 = 23,668,230 µ$ ≈ $23.67 under the operator's authorization. Machinery committed this insert: `fp-wc3.json` (gate PROV-Wc3, quote pq-55417e3bc7a1f673, ceiling 2,251,440 µ$ ~$2.25, model_line none, D 5 h / in-guest 315 min, C = 4, h_r 6 h, egress 1 GiB, verbatim_sha256 + runner.commit all-zeros pending the gate/PROV stamps) + `2026-11-12-fp-wc3-quote.json` (hh-compute-quote/1 — planning 732,994, bound 2,096,465) + the fleshed contract (Run line, the window acts as numbered ACs — no owned ids, contributing rows retain owners, rule O2). **PROV-Wc3 presentation owed** — the GATE-G28c readout stamps the verbatim at PASS; dispatch holds on it. |
| 308f | `308f_GATE-G28d__prov-wc4.md` | Round 6 | gate | PROV-Wc4 (scope amendment — the fourth repair window): the GATE-G28d scope-decision's compute authorization for the D = 6 h re-proof on the thrice-repaired runner (mediated-egress fix + the `pkill` fix + the verifier `reward_missing` fix); dispositions `run` \| `not_run` | — |
| 308f note | | | | | inserted 2026-11-12 — run-time gate insert under the GATE-G28d scope-decision (LEDGER GATE DECISIONS row; operator authorization "a Wc4 window — the verifier fix + a longer D", 2026-11-12T15:45Z): a fourth repair window beyond the declared at-most-once Wc (discharged at R6.45) and the recorded Wc2/Wc3 amendments (discharged at R6.45b/R6.45c) for the debts Wc3 recorded — DF-R6.45b-1 (pace — the 5 h bound hit at 28/30 surfaces) + the H-allow `verifier_unavailable:reward_missing` verifier-side machinery defect (repaired in parallel under the scope-decision — merged `fe87c637` + REQ-XC-330 record `wc4-repair-record.json`, `hh-w1` `sha256:b1ba7ffdc…`). Decision recorded **PASSED — run** (operator verbatim "authorized, continue" 2026-11-12T17:09:25Z; readout GATE-G28d Status PASSED under `docs/build/readouts/`, agent-draft sha256 a687d50492056d8f; verbatim_sha256 `a8428147…` stamps `fp-wc4.json`; Σ-exceed recorded — 26,233,810 µ$ ≈ $26.23 under the operator's authorization). Sequenced `308f` (308e was allocated to the window body at construction); the row precedes `308e` in chain order — the gate authorizes its body. |
| 308e | `308e_R6.45d__wc4-run.md` | Round 6 | ticket | Wc4 window body (fourth repair window — scope amendment under the GATE-G28d scope-decision): LOAD, the D = 6 h re-proof on the thrice-repaired runner (mediated-egress fix + the `pkill` fix + the verifier `reward_missing` fix), the frozen-list outcome, teardown, harvest, ARCHIVE-UPLOAD-Wc4 (cites Wc3's archive_verified index) + SETTLE-Wc4 | — |
| 308e note | | | | | inserted + fleshed 2026-11-12 — scope amendment beyond the declared at-most-once Wc (spec §10.1.4 row Wc, discharged at R6.45), the recorded Wc2 amendment (discharged at R6.45b) and the recorded Wc3 amendment (discharged at R6.45c — both carried repairs verified live but the held leg again ran to the dead-man at 5 h / 28/30 surfaces and every H-allow surface recorded `exited{0}` → `verifier_unavailable:reward_missing`): the GATE-G28d scope-decision (LEDGER GATE DECISIONS row; the D = 6 h + verifier-repair authorization, 2026-11-12) authorized a fourth repair window for the debts Wc3 recorded — DF-R6.45b-1 standing (the re-proof's real-work pace exceeded 5 h at R=3 — two ~1 h+ slow-member stretches, the dev leg never launched; D → 6 h / in-guest 375 min gives headroom, the recorded held/dev split-leg option stays a later-gate fallback) + the H-allow `verifier_unavailable:reward_missing` outcome as a verifier-side machinery defect repaired **in parallel** under the scope-decision (its REQ-XC-330 record `wc4-repair-record.json` + merge are the recorded window prerequisite — the runner carries ALL THREE fixes: `f9b6ad05…` egress + `c8184fed…` pkill-free + the verifier fix); the Σ-exceed is recorded — Σ declared ceilings 23,668,230 + Wc4 2,565,580 = 26,233,810 µ$ ≈ $26.23 under the operator's authorization. Machinery committed this insert: `fp-wc4.json` (gate PROV-Wc4, quote pq-78f1e79eeb33f575, ceiling 2,565,580 µ$ ~$2.57, model_line none, D 6 h / in-guest 375 min, C = 4, h_r 6 h, egress 1 GiB, verbatim_sha256 + runner.commit all-zeros pending the gate/PROV stamps) + `2026-11-12-fp-wc4-quote.json` (hh-compute-quote/1 — planning 732,994, bound 2,096,465) + the fleshed contract (Run line, the window acts as numbered ACs — no owned ids, contributing rows retain owners, rule O2). **PROV-Wc4 presentation owed** — the GATE-G28d readout stamps the verbatim at PASS; dispatch holds on it. |
| 309b | `309b_GATE-G28e__prov-wc5.md` | Round 6 | gate | PROV-Wc5 (scope amendment — the fifth repair window): the GATE-G28e scope-decision's compute authorization for the re-proof on the thrice-repaired runner under the widened allowlist (the declared-data amendment covering the Ubuntu apt hosts); dispositions `run` \| `not_run` | — |
| 309b note | | | | | inserted 2026-11-13 — run-time gate insert under the GATE-G28e scope-decision (LEDGER GATE DECISIONS row; operator authorization "a Wc5 re-proof window — the thrice-repaired runner + the widened allowlist", 2026-11-13T01:10Z): a fifth repair window beyond the declared at-most-once Wc (discharged at R6.45) and the recorded Wc2/Wc3/Wc4 amendments (discharged at R6.45b/R6.45c/R6.45d) for the deficit Wc4 recorded — the re-proof ran to COMPLETION at D = 6 h with ALL THREE repairs verified live, yet 0/14 covering verdicts: 13 `exclude:runner_infeasible:allowlist_gap{…}` — the frozen `fp-w1-q-x55` epoch-1 allowlist is Debian-family, the task env images are Ubuntu noble, the verifier's apt bootstrap legitimately denied (a declared-data property, never machinery) — + query-optimize `repair:machinery`; the widened allowlist (the declared-data amendment's epoch-2 `hh-egress-allowlist-freeze/1` record `sha256:86def07e…` under `protocol_id fp-w1-q-x55`, covering the Ubuntu noble apt hosts) is amended in parallel — landed committed `28617cb0`, the recorded window prerequisite. Decision recorded **PASSED — run** (operator verbatim "authorized, continue" 2026-11-13T06:00:17Z; readout GATE-G28e Status PASSED under `docs/build/readouts/`, agent-draft sha256 be7aa37f4ac8a6d8; verbatim_sha256 `a8428147…` stamps `fp-wc5.json`; Σ-exceed recorded — 28,799,390 µ$ ≈ $28.80 under the operator's authorization). Sequenced `309b` (309a was allocated to the window body at construction); the row precedes `309a` in chain order — the gate authorizes its body. |
| 309a | `309a_R6.45e__wc5-run.md` | Round 6 | ticket | Wc5 window body (fifth repair window — scope amendment under the GATE-G28e scope-decision): LOAD, the re-proof on the thrice-repaired runner under the widened allowlist (the declared-data amendment covering the Ubuntu apt hosts), the frozen-list outcome, teardown, harvest, ARCHIVE-UPLOAD-Wc5 (cites Wc4's archive_verified index) + SETTLE-Wc5 | — |
| 309a note | | | | | inserted + fleshed 2026-11-13 — scope amendment beyond the declared at-most-once Wc (spec §10.1.4 row Wc, discharged at R6.45), the recorded Wc2 amendment (discharged at R6.45b), the recorded Wc3 amendment (discharged at R6.45c) and the recorded Wc4 amendment (discharged at R6.45d — the re-proof ran to COMPLETION at D = 6 h in ~4.6 h with ALL THREE repairs verified live, yet 0/14 covering verdicts: 13 `exclude:runner_infeasible:allowlist_gap{…}` — the frozen `fp-w1-q-x55` epoch-1 allowlist is Debian-family, the task env images are Ubuntu noble, the verifier's apt bootstrap legitimately denied — + query-optimize `repair:machinery`): the GATE-G28e scope-decision (LEDGER GATE DECISIONS row; the re-proof-under-the-widened-allowlist authorization, 2026-11-13) authorized a fifth repair window — the deficit is a declared-data allowlist property, never machinery; the widened allowlist (the declared-data amendment's new-epoch `hh-egress-allowlist-freeze/1` record under `protocol_id fp-w1-q-x55` covering the Ubuntu apt hosts) is amended in parallel — its landed freeze record + merge are the recorded window prerequisite, the runner stays the thrice-repaired `b1ba7ffdc…` lineage (all three repairs verified live in Wc4); the Σ-exceed is recorded — Σ declared ceilings 26,233,810 + Wc5 2,565,580 = 28,799,390 µ$ ≈ $28.80 under the operator's authorization. Machinery committed this insert: `fp-wc5.json` (gate PROV-Wc5, quote pq-4183fe9dc342aa10, ceiling 2,565,580 µ$ ~$2.57, model_line none, D 6 h / in-guest 375 min — the pace Wc4 proved, C = 4, h_r 6 h, egress 1 GiB, verbatim_sha256 + runner.commit all-zeros pending the gate/PROV stamps) + `2026-11-13-fp-wc5-quote.json` (hh-compute-quote/1 — planning 732,994, bound 2,096,465) + the fleshed contract (Run line, the window acts as numbered ACs — no owned ids, contributing rows retain owners, rule O2). **PROV-Wc5 presentation owed** — the GATE-G28e readout stamps the verbatim at PASS; dispatch holds on it. |
| 309d | `309d_GATE-G28f__prov-wc6.md` | Round 6 | gate | PROV-Wc6 (scope amendment — the sixth repair window): the GATE-G28f scope-decision's compute authorization for the D = 8 h re-proof on the thrice-repaired runner under the epoch-2 widened allowlist; dispositions `run` \| `not_run` | — |
| 309d note | | | | | inserted 2026-11-13 — run-time gate insert under the GATE-G28f scope-decision (LEDGER GATE DECISIONS row; operator authorization "a Wc6 re-proof window — D = 8 h on the proven machinery + the widened allowlist", 2026-11-13T20:45Z): a sixth repair window beyond the declared at-most-once Wc (discharged at R6.45) and the recorded Wc2/Wc3/Wc4/Wc5 amendments (discharged at R6.45b/R6.45c/R6.45d/R6.45e) for the deficit Wc5 recorded — the re-proof under the epoch-2 widened allowlist ran REAL trials to 29/30 held surfaces (the widened allowlist **verified live per-cell** — zero denied hosts, real `reward.txt` on every completed H-allow cell) yet the 6 h dead-man fired with query-optimize's H-allow `inconclusive{backend_terminated}`, the dev leg unlaunched and no packet landed → `blocked` verbatim; the residual deficit is a **window-bound property** (the real apt bootstrap pace ~12 min/surface needs ~6.5–7 h for both legs), never machinery, never declared data; D → 8 h / in-guest 495 min covers it with margin — no new machinery repair, no declared-data amendment (the runner stays the thrice-repaired `b1ba7ffdc…` lineage, the epoch-2 freeze `sha256:86def07e…` is carried verbatim). Decision recorded **PASSED — run** (operator verbatim "authorized, continue" 2026-11-13T21:42:46Z; readout GATE-G28f Status PASSED under `docs/build/readouts/`, agent-draft sha256 66c10e78556c2409; verbatim_sha256 `a8428147…` stamps `fp-wc6.json`; Σ-exceed recorded — 31,993,250 µ$ ≈ $32.00 under the operator's authorization). Sequenced `309d` (309c was allocated to the window body at construction); the row precedes `309c` in chain order — the gate authorizes its body. |
| 309c | `309c_R6.45f__wc6-run.md` | Round 6 | ticket | Wc6 window body (sixth repair window — scope amendment under the GATE-G28f scope-decision): LOAD, the D = 8 h re-proof on the thrice-repaired runner under the epoch-2 widened allowlist (landed `28617cb0`, verified live per-cell in Wc5 — zero denied hosts, real `reward.txt`), the frozen-list outcome, teardown, harvest, ARCHIVE-UPLOAD-Wc6 (cites Wc5's archive_verified index) + SETTLE-Wc6 | — |
| 309c note | | | | | inserted + fleshed 2026-11-13 — scope amendment beyond the declared at-most-once Wc (spec §10.1.4 row Wc, discharged at R6.45), the recorded Wc2 amendment (discharged at R6.45b), the recorded Wc3 amendment (discharged at R6.45c), the recorded Wc4 amendment (discharged at R6.45d) and the recorded Wc5 amendment (discharged at R6.45e — the re-proof under the epoch-2 widened allowlist ran REAL trials to 29/30 held surfaces: the widened allowlist **verified live per-cell** — zero denied hosts, real `reward.txt` digests on every completed H-allow cell — yet the 6 h dead-man fired with query-optimize's H-allow `inconclusive{backend_terminated}`, the dev leg unlaunched and no `hh-reproof-packet/1` landed → `blocked` verbatim): the GATE-G28f scope-decision (LEDGER GATE DECISIONS row; the D = 8 h re-proof authorization, 2026-11-13) authorized a **sixth repair window** — the residual deficit is a window-bound property (the real apt bootstrap pace ~12 min/surface → held-30 ~6 h + dev-4 ~0.8 h ≈ 6.5–7 h, more than D = 6 h allows; D → 8 h / in-guest 495 min covers it with margin), never machinery and never declared data; the runner stays the thrice-repaired `b1ba7ffdc…` lineage (all three repairs verified live) and the epoch-2 freeze `sha256:86def07e…` is carried verbatim — no new machinery repair, no declared-data amendment; the Σ-exceed is recorded — Σ declared ceilings 28,799,390 + Wc6 3,193,860 = 31,993,250 µ$ ≈ $32.00 under the operator's authorization. Machinery committed this insert: `fp-wc6.json` (gate PROV-Wc6, quote pq-2866041059397e91, ceiling 3,193,860 µ$ ~$3.19, model_line none, D 8 h / in-guest 495 min — the pace Wc5 measured, C = 4, h_r 6 h, egress 1 GiB, verbatim_sha256 + runner.commit all-zeros pending the gate/PROV stamps) + `2026-11-13-fp-wc6-quote.json` (hh-compute-quote/1 — planning 732,994, bound 2,096,465) + the fleshed contract (Run line, the window acts as numbered ACs — no owned ids, contributing rows retain owners, rule O2). **PROV-Wc6 presentation owed** — the GATE-G28f readout stamps the verbatim at PASS; dispatch holds on it. |
| 309f | `309f_GATE-G28g__prov-wc7.md` | Round 6 | gate | PROV-Wc7 (scope amendment — the seventh repair window): the GATE-G28g scope-decision's compute authorization for the D = 8 h re-proof on the four-times-repaired runner under the epoch-3 widened allowlist; dispositions `run` \| `not_run` | — |
| 309f note | | | | | inserted 2026-11-15 — run-time gate insert under the GATE-G28g scope-decision (LEDGER GATE DECISIONS row; operator authorization "a Wc7 re-proof window — the duplicate-Host repair + the epoch-3 allowlist", 2026-11-15T03:25Z): a seventh repair window beyond the declared at-most-once Wc (discharged at R6.45) and the recorded Wc2/Wc3/Wc4/Wc5/Wc6 amendments (discharged at R6.45b/R6.45c/R6.45d/R6.45e/R6.45f) for the deficit Wc6 recorded — the re-proof under the epoch-2 widened allowlist ran to COMPLETION inside D = 8 h (held 30/30 + dev 8/8 surfaces, both `hh-reproof-packet/1`s landed ~4.8 h wall — the Wc5 window-bound deficit discharged) yet 0/14 covering verdicts: every member's H-allow cell produced `reward.txt = 0` (rolled up `allowlist_gap{unknown}` with `denied_hosts` empty — every request was *allowed*) → diagnosed live as a SIXTH machinery defect (the mediated-egress transports injected `Host:` then relayed the client's headers verbatim → duplicate `Host:` → origin `400` → the verifier's apt/curl/uvx bootstrap failed → pytest never ran) repaired at `b8310b68`, plus the declared-data gap the diagnosis exposed (uv's `install.sh` 302 target `release-assets.githubusercontent.com`) amended by the dated epoch-3 freeze `sha256:787db9e1…` (verify only, `protocol_id fp-w1-q-x55` unchanged). Decision recorded **PASSED — run** (operator verbatim "continue" 2026-11-15T07:56:22Z; readout GATE-G28g Status PASSED under `docs/build/readouts/`, agent-draft sha256 7948c52349a3ef3d; verbatim_sha256 `e256ee8e…` stamps `fp-wc7.json`; Σ-exceed recorded — 35,187,110 µ$ ≈ $35.19 under the operator's authorization). Sequenced `309f` (309e was allocated to the window body at construction); the row precedes `309e` in chain order — the gate authorizes its body. |
| 309e | `309e_R6.45g__wc7-run.md` | Round 6 | ticket | Wc7 window body (seventh repair window — scope amendment under the GATE-G28g scope-decision): LOAD, the D = 8 h re-proof on the four-times-repaired runner under the epoch-3 widened allowlist (the duplicate-Host repair `b8310b68` + the verify-phase `release-assets.githubusercontent.com` grant `sha256:787db9e1…` — carried verbatim), the frozen-list outcome, teardown, harvest, ARCHIVE-UPLOAD-Wc7 (cites Wc6's archive_verified index) + SETTLE-Wc7 | — |
| 309e note | | | | | inserted + fleshed 2026-11-14 — scope amendment beyond the declared at-most-once Wc (spec §10.1.4 row Wc, discharged at R6.45), the recorded Wc2 amendment (discharged at R6.45b), the recorded Wc3 amendment (discharged at R6.45c), the recorded Wc4 amendment (discharged at R6.45d), the recorded Wc5 amendment (discharged at R6.45e) and the recorded Wc6 amendment (discharged at R6.45f — the re-proof under the epoch-2 widened allowlist ran to COMPLETION inside D = 8 h: held 30/30 + dev 8/8 surfaces, both `hh-reproof-packet/1`s landed ~4.8 h wall — the Wc5 window-bound deficit discharged — yet 0/14 covering verdicts: every member's H-allow cell produced `reward.txt = 0`, rolled up `allowlist_gap{unknown}` with `denied_hosts` empty): the GATE-G28g scope-decision (LEDGER GATE DECISIONS row; the repaired-runner + epoch-3 re-proof authorization, 2026-11-14) authorized a **seventh repair window** — the residual deficit is a SIXTH machinery defect: `LocalHttpTransport`/`LocalTlsTransport` (`crates/hh-env/src/egress.rs`) injected `Host:` then relayed the client's headers verbatim → duplicate `Host:` → origin `400 Bad Request` (RFC 7230 §5.4) → apt/curl/uvx failed → pytest never ran → `reward.txt = 0` — repaired at `b8310b68` (mediated forward drops the closed hop-by-hop/authority set + the verifier streams land as evidence); plus a second, declared-data gap the diagnosis exposed — uv's `install.sh` 302s to `release-assets.githubusercontent.com`, absent from the epoch-2 verify set — amended by the dated epoch-3 freeze `sha256:787db9e1…` (verify only — REQ-XB-116 versioned successor, epoch-2 untouched); the Σ-exceed is recorded — Σ declared ceilings 31,993,250 + Wc7 3,193,860 = 35,187,110 µ$ ≈ $35.19 under the operator's authorization. Machinery committed this insert: `fp-wc7.json` (gate PROV-Wc7, quote pq-5bea73a4613ebdad, ceiling 3,193,860 µ$ ~$3.19, model_line none, D 8 h / in-guest 495 min — the bound Wc6 proved, C = 4, h_r 6 h, egress 1 GiB, verbatim_sha256 + runner.commit all-zeros pending the gate/PROV stamps) + `2026-11-14-fp-wc7-quote.json` (hh-compute-quote/1 — planning 732,994, bound 2,096,465) + the epoch-3 freeze record `2026-11-14-fp-egress-allowlist-freeze-epoch-3.json` (+ `.sha256` + the dated `2026-11-14-fp-w1-q-x55-amendment-epoch3` record + `check-fp-allowlist-amendment-epoch3.sh`) + the fleshed contract (Run line, the window acts as numbered ACs — no owned ids, contributing rows retain owners, rule O2). **PROV-Wc7 presentation owed** — the GATE-G28g readout stamps the verbatim at PASS; dispatch holds on it. |
| 309g | `309g_GATE-G28h__prov-wc8.md` | Round 6 | gate | PROV-Wc8 (scope amendment — the eighth repair window): the GATE-G28h scope-decision's compute authorization for the D = 8 h re-proof on the seven-defect-repaired runner under the epoch-3 widened allowlist; dispositions `run` \| `not_run` | — |
| 309g note | | | | | inserted 2026-11-15 — run-time gate insert under the GATE-G28h scope-decision (readout GATE-G28h Status PASSED — run under `docs/build/readouts/`; operator verbatim "authorized, continue", interactive, 2026-11-15T19:40:00Z — the machinery was constructed in advance of the scope-decision at manifest `309h`, and this row lands the gate in chain order preceding its body): an eighth repair window beyond the declared at-most-once Wc (discharged at R6.45) and the recorded Wc2/Wc3/Wc4/Wc5/Wc6/Wc7 amendments (discharged at R6.45b/R6.45c/R6.45d/R6.45e/R6.45f/R6.45g) for the deficit Wc7 recorded — the re-proof under the epoch-3 widened allowlist ran to COMPLETION inside D = 8 h (held 30/30 + dev 8/8 surfaces, both `hh-reproof-packet/1`s landed ~5.4 h wall — the duplicate-Host repair **verified live**: single `Host:` on the wire, zero denied hosts, the verifier streams landed as evidence → `bootstrap:signature` classified honestly) yet 0/14 covering verdicts: every member's H-allow cell produced `reward.txt = 0` → diagnosed live as a SEVENTH machinery defect (the mediated forward's 8 MiB `max_body` cap `read_response_full` rejected Ubuntu `noble/universe`'s `Packages` index ~15 MB xz → `502 Bad Gateway` on the *allowed* request → the verifier's apt bootstrap dead → curl/uvx/pytest never ran — `denied_hosts` empty, rolled up `allowlist_gap{unknown}` by table rule) repaired at `abc8d850` (`FORWARD_MAX_BODY = 128 MiB` on both mediated transports, ~4–8× headroom, fixture-verified — this window's re-proof is its live verification act); the epoch-3 freeze `sha256:787db9e1…` is carried verbatim — no new declared-data amendment. Decision recorded **PASSED — run** (operator verbatim "authorized, continue" 2026-11-15T19:40:00Z; readout GATE-G28h Status PASSED under `docs/build/readouts/`, agent-draft sha256 27bdda6e3b96ced8; verbatim_sha256 `a8428147…` stamps `fp-wc8.json`; Σ-exceed recorded — 38,380,970 µ$ ≈ $38.38 under the operator's authorization). Sequenced `309g` (309h was allocated to the window body at construction — the reserved gate slot); the row precedes `309h` in chain order — the gate authorizes its body. |
| 309h | `309h_R6.45h__wc8-run.md` | Round 6 | ticket | Wc8 window body (eighth repair window — scope amendment under the GATE-G28h scope-decision): LOAD, the D = 8 h re-proof on the seven-defect-repaired runner under the epoch-3 widened allowlist (the `max_body` repair `abc8d850` — `FORWARD_MAX_BODY = 128 MiB` — carried verbatim), the frozen-list outcome, teardown, harvest, ARCHIVE-UPLOAD-Wc8 (cites Wc7's archive_verified index) + SETTLE-Wc8 | — |
| 309h note | | | | | inserted + fleshed 2026-11-15 — scope amendment beyond the declared at-most-once Wc (spec §10.1.4 row Wc, discharged at R6.45), the recorded Wc2 amendment (discharged at R6.45b), the recorded Wc3 amendment (discharged at R6.45c), the recorded Wc4 amendment (discharged at R6.45d), the recorded Wc5 amendment (discharged at R6.45e), the recorded Wc6 amendment (discharged at R6.45f) and the recorded Wc7 amendment (discharged at R6.45g — the re-proof on the four-times-repaired runner under the epoch-3 widened allowlist ran to COMPLETION inside D = 8 h: held 30/30 + dev 8/8 surfaces, both `hh-reproof-packet/1`s landed ~5.4 h wall — the duplicate-Host repair **verified live** and `bootstrap:signature` classified honestly — yet 0/14 covering verdicts: every member's H-allow cell produced `reward.txt = 0` → the SEVENTH machinery defect diagnosed: the mediated forward's 8 MiB `max_body` cap `502`d Ubuntu `noble/universe` `Packages` (~15 MB xz) → the verifier's apt bootstrap dead → curl/uvx/pytest never ran): an **eighth repair window** — the seventh defect's repair is merged `abc8d850` (`FORWARD_MAX_BODY = 128 MiB` on both mediated transports so the index forwards → apt's bootstrap installs — its live verification act is this window's re-proof); the epoch-3 freeze `sha256:787db9e1…` is carried verbatim — no new declared-data amendment; the Σ-exceed is recorded — Σ declared ceilings 35,187,110 + Wc8 3,193,860 = 38,380,970 µ$ ≈ $38.38 (the GATE-G28h scope-decision's authorization is owed — **no GATE DECISIONS row exists yet; this machinery is constructed in advance of it**, never a fabricated authorization). Machinery committed this insert: `fp-wc8.json` (gate PROV-Wc8, quote pq-b14f50e9fd44e669, ceiling 3,193,860 µ$ ~$3.19, model_line none, D 8 h / in-guest 495 min — the bound Wc6/Wc7 proved, C = 4, h_r 6 h, egress 1 GiB, verbatim_sha256 all-zeros pending the gate stamp, `runner.commit` declared `abc8d8503225156b2cdfbefc814e6ac56aa4baeb` — the seven-defect-repaired runner) + `2026-11-15-fp-wc8-quote.json` (hh-compute-quote/1 — planning 732,994, bound 2,096,465) + the fleshed contract (Run line, the window acts as numbered ACs — no owned ids, contributing rows retain owners, rule O2). **PROV-Wc8 presentation + the GATE-G28h scope-decision owed** — the scope-decision records the eighth-window authorization, then the readout stamps the verbatim at PASS; dispatch holds on it. Sequenced `309h` — `309g` is reserved for the GATE-G28h gate row at landing; the gate row precedes `309h` in chain order — the gate authorizes its body.  **2026-11-16 append (R6.45i, records):** Wc8 executed under operator ruling R-1's early-inspection rule — the window was killed once its first H-allow cells all showed the machinery signature (`verifier_unavailable:bootstrap:signature`, the allowed-CONNECT starve — D8/D9 observed live) → `early_stop:operator_ruling R-1`, `task_lists.state` `blocked` verbatim (run `docs/build/runs/R6.45h`; the GATE DECISIONS R-1 row records it exercised). **No further window of the Wc8 shape will be proposed** — the re-proof line continues through the R-2 hardening insert (R6.45j/R6.45k → the R-3 smokes → GATE-G28j → R6.45m's Wc9 on the hardened runner, carrying R-8's early-inspection checkpoint as a declared term). |
| 309i | superseded stub (see the 309i note — the in-flight Wc9 pending-machinery contract `309i_R6.45i__wc9-run` was deleted at the post-#391 rebase per the recorded reconciliation; Wc9's real body is `309o_R6.45m__wc9-run.md`) | Round 6 | ticket | Wc9 window body stub — SUPERSEDED by the H-allow hardening insert (R-2): the real R6.45i is `309i_R6.45i__intervention-records.md`; the stub's repair-then-reproof premise was replaced by R-2's hardening-first course | — |
| 309i | `309i_R6.45i__intervention-records.md` | Round 6 | ticket | Intervention records (H-allow hardening insert, operator ruling R-2): the R-1…R-9 + addendum rulings' verbatim residence in GATE DECISIONS; experiments-spec §10.5 amendment-register rows A1–A7 + their ADRs (smoke window class, compute accounting, gate content + stop rule, conditional epoch-4, classifier, fidelity correction, harvest footprint); dated amendment notes on affected unexecuted contracts (R6.46, GATE-G30, HUMAN-H18, FP-9-citing rows); the R6.45h manifest note — records, $0 | — |
| 309i note | | | | | inserted 2026-11-16 — the H-allow hardening insert under operator ruling R-2 (decompose-spec mode=extend, orchestrate-build §2.4; insert spec `docs/build/planning/2026-11-15_hallow-hardening-insert` sha256 `ff39c66f…`; diagnosis `a9ea310f…`). The insert follows R6.45h (309h, Wc8 — `early_stop:operator_ruling R-1`, `blocked` verbatim) and precedes GATE-G29 (309). **309i-stub reconciliation:** the in-flight Wc9 pending-machinery stub `309i_R6.45i__wc9-run` (the R6.45h closeout's guard-legality row, unmerged at insert time) is superseded — the real R6.45i is this intervention-records ticket and Wc9's body is `309o_R6.45m__wc9-run.md`; the stub file is renamed/deleted in favor of the 309o skeleton at the post-#391 rebase, its repair-then-reproof premise replaced by R-2's hardening-first course. |
| 309j | `309j_R6.45j__cell-fidelity.md` | Round 6 | ticket | Cell fidelity (diagnosis D15/D17/D18/D19): per-task agent/verifier deadlines from `task.toml` under the pinned Harbor semantics; kill the lapsed exec's own in-cell process tree with confirmed death before the next attempt/copy-out, keeping lapsed streams; per-slot cpu/memory audit vs declared `cpus`/`memory_mb`; the A5 classifier (`allowlist_gap` requires a named denied host) + appended dated re-classification — $0 code | — |
| 309j note | | | | | inserted 2026-11-16 — H-allow hardening insert under R-2 (insert spec sha256 `ff39c66f…` §2). Independent of R6.45k; runs first because it is small and clears `query-optimize`. Every regression fails on pre-fix code (XO-05). |
| 309k | `309k_R6.45k__egress-hardening.md` | Round 6 | ticket | Egress hardening + the real-client conformance leg (D8–D14 + D16): concurrent mediator serving under the ordering contract; tunnel half-close/idle/true-cause; response-header hygiene + bodiless codec + declared timeouts + streaming + Host-port; the `egress-real-clients` registered leg (R-4, $0) with a recorded pre-fix red baseline; the D16 allowlist scan check / conditional epoch-4 (R-6) — $0 code + $0 live leg | — |
| 309k note | | | | | inserted 2026-11-16 — H-allow hardening insert under R-2 (insert spec sha256 `ff39c66f…` §3). Independent of R6.45j; pre-declared split seam k(a) conformance+baseline+D8+D9 / k(b) D10–D14+D16. Both j and k must land (PRs open, CI green) before smoke 1. |
| 309l | `309l_GATE-G28i__prov-smoke.md` | Round 6 | gate | PROV-SMOKE envelope (R-3, amended): the non-evidence smoke envelope's compute authorization — up to 3 smoke windows on the exact recipe, $0 model, each ceiling ≤ 1 250 000 µ$, Σ ≤ 3 500 000 µ$; each smoke's declaration + quote appended as minted before that window's PROV; dispositions `envelope_authorized` \| `not_run` | — |
| 309l note | | | | | inserted 2026-11-16 — run-time gate insert under R-2 + R-3 (insert spec sha256 `ff39c66f…` §4). The readout records R-3 verbatim as the authorization + the A1 label rule (non-evidence smoke, never re-proof evidence) + the prediction-track table + §6 ladder; its status is set from the operator's words — the agent signs nothing. Sequenced `309l` preceding its smoke loop `309m` in chain order — the gate authorizes its body. |
| 309m | `309m_R6.45l__smoke-loop.md` | Round 6 | ticket | H-allow smoke loop: ≤ 3 non-evidence smoke windows on the exact window recipe (H-allow r=1 on prove-plus-comm / torch-tensor-parallelism / query-optimize / pytorch-model-cli-if-epoch-4 + query-optimize H-pub r=1), in-window iteration permitted, exit on SMOKE-PASS; labelled non-evidence, never re-proof evidence | — |
| 309m note | | | | | inserted 2026-11-16 — H-allow hardening insert under R-2 (insert spec sha256 `ff39c66f…` §5). Runner built from the chain tip that includes R6.45j + R6.45k. Envelope exhausted without SMOKE-PASS → `blockedOn: H-allow smoke envelope exhausted` + §6 diagnosis readout. |
| 309n | `309n_GATE-G28j__prov-wc9.md` | Round 6 | gate | PROV-Wc9: the Wc9 evidence re-proof's compute — a normal gate presented to the operator (not pre-answered); the readout carries the Wc8 outcome, SMOKE-PASS evidence, the conformance-leg run URL, the D sizing, the quote, the A2 budget table, the §6 re-scope ladder and the prediction-track table; dispositions `run` \| `not_run` \| `re-scope{…}` | — |
| 309n note | | | | | inserted 2026-11-16 — run-time gate insert under R-2 (insert spec sha256 `ff39c66f…` §7). The early-inspection checkpoint is operator-preauthorized by R-8 as the readout records it; post-Wc9 a machinery discordance or `verifier_unavailable:*` stops the line — no Wc10 drafted, `blockedOn` + scope-decision readout. Sequenced `309n` preceding `309o` in chain order — the gate authorizes its body. |
| 309o | `309o_R6.45m__wc9-run.md` | Round 6 | ticket | Wc9 evidence re-proof (fleshed in place after GATE-G28j PASSED — `run`): R6.45h's window shape plus the R-8 early-inspection checkpoint on the hardened runner at declared pinned `27ac8db9` (all R6.45j/k repairs) under epoch-5 `sha256:e61a6ed9…` at D = 8 h; evidence rules unchanged — the ONE declared commit, no in-window fixes, `retry_trials: 0`, typed outcomes | — |
| 309o note | | | | | inserted 2026-11-16 — H-allow hardening insert under R-2 (insert spec sha256 `ff39c66f…` §7). Supersedes the in-flight `309i_R6.45i__wc9-run` stub (see the 309i note — renamed/deleted at the post-#391 rebase). Fleshes in place after GATE-G28j's recorded disposition; D sized from smoke-measured walls; UPLOAD cites Wc8's `archive_verified` index (DF-R6.23-1 share). |
| 309p | `309p_GATE-G28k__prov-diag-smoke.md` | Round 6 | gate | PROV-SMOKE post-repair diagnostic envelope (under GATE-G30's recorded `re-scope{harden-again}`): the non-evidence diagnostic smoke envelope's compute authorization — up to 2 smoke windows on the diagnostic recipe (pypi-server + make-doom-for-mips, H-allow r=1 + H-pub r=1 — the recorded `agent_timeout` signature's members and planes), $0 model, each ceiling ≤ 1 250 000 µ$, Σ ≤ 2 500 000 µ$; each smoke's declaration + quote appended as minted before that window's PROV; dispositions `envelope_authorized` \| `not_run` | — |
| 309p note | | | | | inserted 2026-11-16 — run-time gate insert under GATE-G30's recorded `re-scope{harden-again}` disposition (LEDGER GATE DECISIONS row; operator verbatim "I authorized, proceed" 2026-11-16): the bounded post-repair verification the diagnosis prescribed — the records-only diagnosis already discriminated the residual as reparable machinery (`exec_guarded` undrained exec pipes, repaired `0c4e0547`/`4679635d` on `codex/harnessharness-exec-drain`, PR #404). Sequenced `309p` preceding its smoke body `309q` in chain order — the gate authorizes its body. |
| 309q | `309q_R6.45n__diag-smoke.md` | Round 6 | ticket | Post-repair diagnostic smoke (harden-again under GATE-G30): ≤ 2 non-evidence smoke windows on the diagnostic recipe — pypi-server + make-doom-for-mips, H-allow r=1 + H-pub r=1 — on the repaired runner (the exec-drain tip); verifies the drained exec streams against the recorded `agent_timeout` signature; labelled non-evidence, never re-proof evidence | — |
| 309q note | | | | | inserted 2026-11-16 — under GATE-G30's `re-scope{harden-again}` disposition; the diagnosis record's prescribed verification ("a post-repair smoke leg on pypi-server + make-doom-for-mips verifies against the recorded signature"). Fleshes in place after GATE-G28k's recorded disposition; envelope exhausted or a newly named defect class → `blockedOn` + a §6-shaped readout. |
| 309r | `309r_GATE-G28l__prov-wc10.md` | Round 6 | gate | PROV-Wc10: authorize the Wc10 evidence re-proof's compute (under GATE-G29's recorded re-proof routing) — the re-proof on the verified machinery at pinned `b3f72ab7`, epoch-5, D = 8 h, `model_port` in the dynamic/private band; $0 model, ceiling 3,193,860 µ$; dispositions `run` \| `not_run` \| `re-scope{harden-again}` \| `re-scope{exclude-and-replace}` \| `re-scope{end-first-pass-early}` | — |
| 309s | `309s_R6.45o__wc10-run.md` | Round 6 | ticket | Wc10 evidence re-proof (fleshed after GATE-G28l PASSED — run): the 14 `needs: wc_reproof` members at committed R (38 trials, retry_trials 0) on the verified runner `b3f72ab7`, epoch-5 verbatim, `model_port` 49152/49153, the R-8-shaped early-inspection checkpoint, the frozen-list outcome verbatim, teardown/harvest/upload/settle | — |
| 309r note | | | | | inserted 2026-11-16 — run-time gate insert under GATE-G29's recorded operator ruling (G-L1 readout `GATE-G29` Status PASSED under `docs/build/readouts/` — the operator's own ruling: route to a re-proof PROV gate; neither `full` nor `fallback` recorded — `full` unearned absent `hh-l1-conformance/1`, `fallback` declined; `full` stays reachable through re-proof → frozen list → withheld L1 legs before the Q-X62 trigger 2026-11-24T21:42:46Z): a tenth repair window beyond the declared at-most-once Wc (discharged at R6.45) and the recorded Wc2–Wc9 amendments (discharged at R6.45b–R6.45m) — the re-proof on the verified machinery (declared pinned commit `b3f72ab7`, PR #407; both named defect classes carry repair + live verification — smoke4 exec-pipe, smoke5 model-port). Machinery committed this insert: `fp-wc10.json` (gate PROV-Wc10, quote pq-a2d99ef16c6c3814, ceiling 3,193,860 µ$ ~$3.19, model_line none, D 8 h / in-guest 495 min, C = 4, h_r 6 h, egress 1 GiB, verbatim_sha256 all-zeros pending the gate stamp) + `2026-11-16-fp-wc10-quote.json` (hh-compute-quote/1 — planning 732,994, bound 2,096,465). Sequenced `309r` preceding its window body `309s` in chain order — the gate authorizes its body. **PROV-Wc10 presentation owed** — GATE-G28l's readout is presented PENDING for the operator's answer; dispatch holds on it. |
| 309s note | | | | | inserted + fleshed 2026-11-16 — under GATE-G29's recorded re-proof routing; fleshed in place after GATE-G28l's recorded PASSED — run (verbatim "ok, run and continue"), exactly as 309o fleshed after GATE-G28j. The window's declared-data change is machinery-side: `model_port` held `8080` → `49152` / dev `8090` → `49153` (the dynamic/private band the model-port guard mandates; `egress_port` unchanged 3128/3130); `frozen` is earned only if every subject slot gets a covering verdict — the dev-leg `incomplete{dead_man}` cells and the A5 `allowlist_gap` exclusion record as they land. A machinery discordance or `verifier_unavailable:*` after the window → `blockedOn` + a §6-shaped readout; no Wc11 is drafted. |
| 309t | `309t_GATE-G28m__prov-wcs1.md` | Round 6 | gate | PROV-Wcs1: authorize the bounded successor re-proof's compute (under GATE-G30 post-Wc10's recorded own-ruling — directed successor re-proof) — the uncovered-slot members at pinned `b3f72ab7`, epoch-5 verbatim, `model_port` band; $0 model, bound 996,975 µ$ / ceiling 3,193,860 µ$; dispositions `run` \| `not_run` \| `re-scope{harden-again}` \| `re-scope{exclude-and-replace}` \| `re-scope{end-first-pass-early}` | — |
| 309u | `309u_R6.45p__wcs1-run.md` | Round 6 | ticket | Wcs1 bounded successor re-proof (fleshes after GATE-G28m): the covering candidates for every coverable uncovered slot — `query-optimize` + `merge-diff-arc-agi-task` @ R=3 (held, epoch-5), `cobol-modernization` + `extract-elf` + `openssl-selfsigned-cert` + `sqlite-with-gcov` @ R=2 (dev, epoch-5) = 14 trials, retry_trials 0 — the frozen-list outcome verbatim, teardown/harvest/upload/settle | — |
| 309t note | | | | | inserted 2026-11-17 — run-time gate insert under GATE-G30 post-Wc10's recorded operator ruling (readout `GATE-G30-postwc10-scope` Status PASSED — the operator's own ruling, verbatim "use your best judgement. what happened exactly and why do you need my ruling? I just want you to finish all of the benchmarks and stuff": a directed successor re-proof to cover the remaining subject slots; a bounded successor window, not the same-shape Wc11 the stop rule forbids). Machinery committed this insert: `fp-wcs1.json` (gate PROV-Wcs1, quote pq-f3e244a6a0ed750c, bound 996,975 µ$ / ceiling 3,193,860 µ$, model_line none, D 8 h / in-guest 495 min, C = 4, h_r 6 h, egress 1 GiB, verbatim_sha256 stamped `1136cf8b79…` — the operator's verbatim directive recorded as the `run` authorization) + `2026-11-17-fp-wcs1-quote.json` (hh-compute-quote/1). Sequenced `309t` preceding its window body `309u` in chain order — the gate authorizes its body. |
| 309u note | | | | | inserted + fleshed 2026-11-17 — under GATE-G30 post-Wc10's recorded own-ruling; the window shape is the Wc-line evidence recipe bounded to the covering candidates: query-optimize retry (`o_fail:flaky` second reading) + merge-diff-arc-agi-task (the medium committed-order successor — covers held-medium slot 6 either way) @ R=3; cobol-modernization (the easy slot's drawn member — covers it with no donor needed) + extract-elf + openssl-selfsigned-cert + sqlite-with-gcov (the three medium-cell drawn members — `blocked{no_adjacent_donor}` is a donor absence, not a member impossibility) @ R=2. pytorch-model-cli is deliberately not re-run (deterministic agent-phase `allowlist_gap` under epoch-5; an agent-phase epoch amendment is beyond the verify-phase delegation). `frozen` only if every slot covers — else `blocked` verbatim; a `machinery{…}` or `verifier_unavailable:*` after the window → `blockedOn` + §6 readout; no further same-shape window drafted. |
| 309v | `309v_GATE-G28n__prov-ws1.md` | Round 6 | gate | PROV-Ws1: authorize the withheld subject-legs window's compute + metered model (under the GATE-G30 post-Wc10 recorded own-ruling — directed completion) — W2's withheld PP0 (3 dev tasks × 3 hosted arms) + L1 RECORD corpus (7 dev tasks × 4 = 28, metered ≈ $12.64 binding) + W3's withheld L1.0/L1.1/L1.2 on gate-A over the frozen H-set (`sha256:c451ed97…`, $0 replay) — the `task_lists.state: frozen` discharge of both windows' `withheld{un_reproofed_successor}` predicates; dispositions `run` \| `not_run` \| `re-scope{…}` \| `end-first-pass-early` | — |
| 309w | `309w_R6.45q__ws1-run.md` | Round 6 | ticket | Ws1 withheld-subject-legs window (fleshes after GATE-G28n): provision + `deliver-secret` → LOAD full set (infra + 3 harness bundles + 7 dev-task layers + H-set) → PP0 (AG3/AG5/AG6/AG8 evidence + $/trial + wall measurements — the FP-E inputs) → corpus-precondition → corpus (the REQ-XH-114 natural corpus) → L1.0/L1.1/L1.2 on gate-A → `hh-l1-conformance/1` (the G-L1 input); teardown/harvest/upload/settle | — |
| 309v note | | | | | inserted 2026-11-17 — run-time gate insert under GATE-G30 post-Wc10's recorded operator ruling (the directed-completion directive, verbatim "use your best judgement. what happened exactly and why do you need my ruling? I just want you to finish all of the benchmarks and stuff") + the follow-up "continue": the Wcs1 fold minted `task_lists.state: frozen` (17/17 covering), discharging the `withheld{un_reproofed_successor:task_lists_state=blocked}` predicate that suppressed W2's PP0/corpus legs (R6.40) and W3's L1 corpus + L1.0/L1.1/L1.2 legs (R6.44). The owed legs are the G-L1 and FP-E inputs — PP0's AG evidence + W2-measured $/trial/wall feed GATE-G30's quote; the corpus feeds L1 and serves the later pass under fallback; the conformance record is GATE-G29's `full` input before the Q-X62 trigger (2026-11-24T21:42:46Z). One window runs the whole dependency chain (PP0 → corpus-precondition → corpus → L1) since corpus → L1 is an in-guest data dependency and each leg emits its own typed records; `model_line: authorized` covers the metered legs within the FP-S-authorized envelope (the same ≈ $12.64 binding presented at GATE-G26, deferred only by the withhold — never new scope). First metered window under the directive: the basis is recorded verbatim in the readout. Machinery committed this insert: `fp-ws1.json` (gate PROV-Ws1; verbatim_sha256 + quote all-zeros pending the gate/PROV stamps) + `2026-11-17-fp-ws1-quote.json` (hh-compute-quote/1). Sequenced `309v` preceding its window body `309w` in chain order — the gate authorizes its body. |
| 309w note | | | | | inserted 2026-11-17 — under GATE-G30 post-Wc10's recorded own-ruling + "continue": the window shape is W2's + W3's suppressed subject legs in dependency order on the repaired machinery (the exec-drain/transcript/model-port lineage — agent trials produce the traffic the original defect hung on): PP0 on the dev partition's three covering members (cancel-async-tasks, build-pmars, openssl-selfsigned-cert) × 3 hosted arms with AG3/AG5/AG6/AG8 admission evidence (never verdict — REQ-XH-121) + REQ-XH-127 hold dispositions; corpus-precondition (W2's passed `hh-ps0-stage/1` + the PP0 evidence — no PS0 re-run); the L1 RECORD corpus on all 7 dev tasks × 4 (28 trajectories through the metered proxy); then L1.0/L1.1/L1.2 on the gate-A partition (sqlite-with-gcov + cobol-modernization) over the frozen H-set `set_digest sha256:c451ed97…` (carried verbatim from the W3 export — a rebuild is a new participant, REQ-XC-330) → `hh-l1-conformance/1` pass-or-fail only, bound `l1_pass_id`; a held original-mini → corpus `withheld{admission:pp0_infra_hold}` chain → the REQ-XH-127(b) scope decision stands; L1 fail → `hh-l1-diff/1` per divergence, never relabelled (§7.4); `retry_trials` = REQ-XH-016's same-window allowance (4), never carried. |
| 309 | `309_GATE-G29__g-l1.md` | Round 6 | gate | G-L1 decision gate: `full` (pass for the exact H, frozen by digest) \ | STOP |
| 310 | `310_R6.46__fp-quote-e-l2.md` | Round 6 | ticket | FP-E quote: FP-E quote for the recorded G-L1 disposition (`full`: five arms; `fallback`: three hosted arms + `withheld{l1_not_passed}`); W2 measurement packet; D_max, ca… | — |
| 311 | `311_HUMAN-H15__credit-purchase.md` | Round 6 | human | Ollama credit purchase (≤ $10) only if the FP-E quote needs it; A_eff re-declared; readout `Status: NOT_NEEDED` otherwise | — |
| 312 | `312_GATE-G30__fp-e.md` | Round 6 | gate | FP-E main window: arm inclusion by priority, D_max, caps, m, A_eff, W4 quote, holds; `run{full\ | STOP |
| 313 | `313_R6.47__w4-run.md` | Round 6 | ticket | W4 window body: load, lane probe, rounds 1–2, checkpoint, rounds 3–5, teardown, GCP project deletion (last window), harvest, ARCHIVE-UPLOAD-W4 + SETTLE-W4; fleshed per s… | — |
| 313 note | | | | | fleshed 2026-11-19 — `313_R6.47__w4-run.md` skeleton → ticket under GATE-G30 PASSED — `re-scope{end-first-pass-early}` (operator verbatim 2026-11-19T01:54Z; readout `docs/build/readouts/GATE-G30.md`): the FP-E quote (`hh-fp-e/1` sha256 `d6fa1dab…`) admits zero executable work → the contract's end-early arm taken verbatim — `unused{scope_end}`; dated flesh note appended to the ticket (no PROV/LOAD/lane probe/rounds/checkpoint/VM; no `R6.47a`… suffix rows); the single production act is the phase-close project deletion (§3.9 step 7) — `gcloud projects delete hh-fp-a1b2c3` → post `projects describe` `DELETE_REQUESTED` (receipt `docs/build/reports/compute/2026-11-19-fp-w4-teardown.json`); typed `n/a{scope_end}` upload + settlement records committed; outcome fields stay `withheld{sealed_until_results}` (REQ-XH-121) |
| 314 | `314_R6.48__fp-results.md` | Round 6 | ticket | FP-RESULTS (a): Seal opens; answer-scan; P2-FP packet; P4-FP packet, or typed `withheld{l1_not_passed}` under `fallback` | — |
| 315 | `315_HUMAN-H16__flagged-review.md` | Round 6 | human | Flagged-pass review: dispositions with excerpt hashes before the results freeze; `Status: DEFERRED` + DF id withholds the freeze claim | — |
| 316 | `316_R6.49__site-phase34-freeze.md` | Round 6 | ticket | F2-h: `/phase-3/` and `/phase-4/` pages on fixtures; first-pass labels; §8.8 phrases; typed `withheld` renderings | — |
| 317 | `317_GATE-G31__pub-fp.md` | Round 6 | gate | First-pass publication: `hh-site-publication/1`; flip as separate HUMAN act; terms read (Q-H1-6) | STOP |
| 318 | `318_HUMAN-H17__dataset-flip.md` | Round 6 | human | HF dataset visibility flip after both scans; revision pinned; `Status: DEFERRED` + DF id withholds the viewer claim | — |
| 319 | `319_R6.50__pub-fp-record.md` | Round 6 | ticket | Commit the first-pass publication record; pinned dataset revision; deploy read | — |
| 320 | `320_HUMAN-H18__billing-reconcile.md` | Round 6 | human | Consolidated billing reconciliation: one dated entry per window (W1, W2, W3, Wc, W4), each a billing read ≥ 24 h after that window’s teardown, appended as soon as it is… | — |
| 321a | `321a_R6.51__verify-host-derivation.md` | Round 6 | ticket | Closure insert (GATE-G30 2026-11-19): transitive verify-host derivation from runtime evidence — discharges DF-R6.45l-1 (acceptance: retroactively emits smoke1's three observed hosts unaided) | — |
| 321 | `321_CAP6.1__cap1.md` | Round 6 | capstone | Independent whole-round gap analysis (fresh-context verdicts over the REQ-X `COVERAGE_MATRIX.csv` before any run ledger; seam hunt over the shared-decision table) plus t… | — |
| 322 | `322_CAP6.2__closure.md` | Round 6 | capstone | Closure capstone: two sums, the $100 recompute from billed figures (HUMAN-H18), spend per kind and phase, `compute-open.sh` empty, `DELETE_REQUESTED`; then `reconcile-bu… | — |
| 323 | `323_CAP6.3__reconcile.md` | Round 6 | capstone | Reconciliation capstone: `reconcile-build` spec reconciliation (landed code, ADRs, REQ-X coverage, §0.3 history), then the integration plan from actual stack CI and bran… | — |
| 324 | `324_GATE-G32__accept.md` | Round 6 | gate | Round-6 acceptance (GATE-ACCEPT role) over the minimal tail: CAP6.1’s verdicts, CAP6.2’s closure, live reads and routing register, and CAP6.3’s reconciliation and integr… | STOP |
| 325 | `325_DOC6.1__docs.md` | Round 6 | docs | Docs refresh: `refresh-repo-docs` (reader docs from accepted evidence), then `agent-docs` (agent docs from the landed implementation) | — |
| 325a | `325a_R6.52__w4-resurrect.md` | Round 6 addendum | ticket | W4 resurrection window (ADR-0452 operator amendment): undelete `hh-fp-a1b2c3`, provision+declare, run protected pair + V5, Pi/CC `not_run{admission}`, teardown+receipts | GATE-G32, ADR-0452 |
| 325b | `325b_R6.53__w4-results-refold.md` | Round 6 addendum | ticket | W4 results re-fold: superseding P2-FP/P3-L2/P4-FP packets + publication records over executed evidence | 325a |
| 325c | `325c_R6.54__w4-reconcile-addendum.md` | Round 6 addendum | ticket | W4 reconcile addendum: H18 billing entry superseding `N/A{scope_end}` + SETTLE-W4 confirming reads | 325b |
| 325d | `325d_R6.55__w4x-adapters-pp0.md` | Round 6 addendum | ticket | W4-extension prep (ADR-0453): corrected V5 sealed doc (new vid, supersession recorded) + Pi/Claude-Code real adapters (harness configs, install wiring, headless invocation) + PP0 $0 smoke battery → AG3/AG5/AG6/AG8 admission evidence + BL-49 facade exception (offline, $0) | 325c, ADR-0453 |
| 325e | `325e_R6.56__w4x-window.md` | Round 6 addendum | ticket | W4-extension window (ADR-0453, $100 ceiling): undelete `hh-fp-a1b2c3` → provision+declare → run Pi (50) + Claude-Code (50) + corrected-V5 (50) → teardown → receipts → settle → archive | 325d |
| 325f | `325f_R6.57__w4x-fold.md` | Round 6 addendum | ticket | W4-extension fold + reconcile: outcomes/packets supersession, phase-2 `hh-site-publication/1` (publish — same terms as G31, verbatim ADR-0453), flagged review routing as needed, H18/settlement addenda, closure bookkeeping | 325e |

### Round 7 — 2026-11-20 · §8.x exploration/confirmation second pass (decompose-spec mode=extend; tail=minimal)

Scope ruling: GATE-G34 PASSED 2026-11-20 (`docs/build/readouts/GATE-G34.md`), recorded as
ADR-0454 — operator verbatim "O1 approve, O-2 i'm not sure, O-3 approved, yes fold in
BL-50. go". O-1 = the bounded second pass over CAP6.2's 18 routed §8.x ids
(`docs/build/reports/round6/LATER_PASS_ROUTING.md`); O-3 = the conditional permanent
scope-out minting at the pass's honest terminal state; BL-50 folded into the closure.
Registration authorizes no spend, provisioning, publication or merge — every window
declares its envelope up front and stops at its own gate (the R6.45x skeleton→flesh
pattern; REQ-XD-221's recorded-verbatim authorizations). Partition + decisions:
`docs/build/planning/2026-11-20_round7-decomposition.md`.

| # | file | phase | kind | scope | gate |
|---|---|---|---|---|---|
| 326 | `326_R7.1__p4-admissibility.md` | Round 7 | ticket | Level-admissibility machinery (offline): the pass's frozen sweep-registry record (new exploration identity), tier-2 admission (REQ-XD-225), effort lane + proxy pin (REQ-XD-204), W-rule derivation from non-outcome token records (REQ-XD-205 + REQ-XE-127), activation fold (REQ-XD-208), inert forecast (REQ-XD-209) | — |
| 327 | `327_R7.2__p4-prereg-selection.md` | Round 7 | ticket | Exploration pre-registration + frozen selection machinery (offline): declared X0/X1 design (REQ-XD-206), stop rules (REQ-XD-210), packet labels (REQ-XD-207), frozen selection rule (REQ-XD-211), deterministic selection packet (REQ-XD-212), optimism labels (REQ-XD-213), combination (REQ-XD-214) | — |
| 328 | `328_GATE-G35__p4-x.md` | Round 7 | gate | G-P4-X: authorize the X0+X1 exploration envelope — declared slots/arms/ceiling, verbatim model+compute authorizations outside the pilot authorization (REQ-XD-221 leg 1) | STOP |
| 329 | `329_R7.3__x0x1-window.md` | Round 7 | ticket | X0+X1 exploration window body — declared envelope upfront; fleshes only after GATE-G35 PASSED | — |
| 330 | `330_R7.4__x1-fold-confirm-prereg.md` | Round 7 | ticket | X1 fold (offline): exploration packet, selection packet minted (hash predates the confirmation pre-registration), confirmation pre-registration frozen (REQ-XD-217), confirmation quote (REQ-XD-218) | — |
| 331 | `331_GATE-G36__p4-c.md` | Round 7 | gate | G-P4-C: authorize the held-out confirmation envelope — frozen member list, T=37 census, hash-before-subjects (REQ-XD-221 leg 2) | STOP |
| 332 | `332_R7.5__confirm-window.md` | Round 7 | ticket | Held-out confirmation window body — declared envelope upfront; fleshes only after GATE-G36 PASSED | — |
| 333 | `333_R7.6__confirm-fold-claims.md` | Round 7 | ticket | Confirmation fold + claims packet (offline): Holm estimation (REQ-XD-216), null/inconclusive dispositions (REQ-XD-219), §8.8 two-statement claims | — |
| 334 | `334_HUMAN-H21__r7-billing.md` | Round 7 | human | Round-7 billing/settlement reconciliation — one dated entry per executed window ≥ 24 h post-teardown (H18 pattern) | — |
| 335 | `335_CAP7.1__gap-analysis.md` | Round 7 | capstone | Pass terminal-state gap analysis: per-id verdicts over the 18 routed §8.x ids; honest terminal-state determination; DF-R6.45l-1 discharge verification | — |
| 336 | `336_CAP7.2__closure-scope-out.md` | Round 7 | capstone | Closure: O-3 disposition record mint (per-id verbatim, conditional on the terminal state), BL-50's 40 rows dispositioned, register/lead-token reconciliation | — |
| 337 | `337_GATE-G37__accept.md` | Round 7 | gate | Round-7 acceptance — terminal state + minted O-3 record + BL-50 + reconciliation verified; an incomplete pass re-presents the O-3 ruling here | STOP |
| 338 | `338_DOC7.1__docs.md` | Round 7 | docs | Docs refresh over accepted Round-7 evidence (§8.x surfaces, claims checks, bookkeeping) | — |
| 339 | `339_GATE-G38__pub-p4c.md` | Round 7 | gate | PUB-P4-C: authorize phase-4 second-pass publication — pinned `hh-p4-c-confirmation/1` input set, packet-only transcript surface | — |
| 340 | `340_R7.7__pub-p4c-land.md` | Round 7 | ticket | Publication leg: `p4c-confirm` site input + `hh-p4-c-confirmation/1` renderer + `hh-site-publication/1` mint (gate_row GATE-G38) + site-data regen + claims checks | — |
| 341 | `341_R7.8__df-sweep.md` | Round 7 | ticket | Machinery-debt sweep: DF-R7.5-1/-2, DF-CAP7.1-1/-2, DF-R7.3-4(a) repairs; DF-R7.3-2 disposition; DF-R7.3-1 ADR draft; compute-open receipt; PR-424 conflict resolution | — |
| 342 | `342_R7.9__probe-v345.md` | Round 7 | ticket | DF-R7.1-2 unblock: usage/activation-metric machinery + conditional operator probe window — pre-authorized ≤ $25; estimate over ceiling re-presents before spend | — |
| 343 | `343_GATE-G39__p4c-completion.md` | Round 7 | gate | P4-C completion envelope: authorize re-executing the 3 unresolved slots under an amendment envelope — post-hoc labelled amended fold, executed record append-only | STOP |
| 344 | `344_R7.10__p4c-completion-run.md` | Round 7 | ticket | P4-C completion run: provision + resume-seeded re-execution of the 3 cells + amended fold + republication input | — |

### Round 8 — 2026-11-30 · launch readiness (decompose-spec mode=extend; tail=minimal)

Source: [ratified launch spec](../launch-spec.md) (canonical v1.0, ratified under Q-L74; sha256 `326d89f3c24b…`) and its [frozen hand-off](../launch-decomposition-prompt.md); supplemental pattern `REQ-L[A-H]-[0-9]+` (a third supplement beside round 5's `REQ-[A-H]-[0-9]+` and Round 6's `REQ-X[A-H]-[0-9]+`; no mixed matcher). [Partition, deviations, overflow judgments and the Phase-4 review record](../build/planning/2026-11-30_round8-decomposition.md) · [REQ-L owner register](../build/planning/2026-11-30_round8-coverage.md) ([json](../build/planning/2026-11-30_round8-coverage.json)). 57 rows (345–401): 38 R8 tickets (R8.36, the GAP-DX1 window, a skeleton) + CAP8.1, CAP8.2 + DOC8.1 = 41 implement-spec rows; nine gates GATE-G40…G48; seven HUMAN rows HUMAN-H22…H28. Only GATE-G46 authorizes spend (GAP-DX1 ≤ $25: model ≤ $14.00, compute ≤ $6.00, reserve $5.00 not pre-authorized); every other row is $0. GATE-G40 authorizes R8.1 only. No row is landed and no gate is pre-signed. If GATE-G46 records a decline, rows 392–397 take `unused{dx1_declined}` in their gate cells.

| # | file | phase | kind | scope | gate |
|---|---|---|---|---|---|
| 345 | `345_GATE-G40__bootstrap.md` | Round 8 | gate | Round-8 registration review: partition, coverage register, split review, ADR/amendment register, LIC-1, dispatch posture; authorizes R8.1 only | STOP |
| 346 | `346_R8.1__guard-l.md` | Round 8 | ticket | Guard 1.2.0 for Round 8 + GATE-G39 decision restatement + baseline amendments + fixture batteries green | — |
| 347 | `347_R8.2__record-corrections.md` | Round 8 | ticket | Record corrections (RC-1…RC-12, LEDGER `hf_`, dated notes) + `hh-spend-summary/1` | — |
| 348 | `348_R8.3__secret-legal-hygiene.md` | Round 8 | ticket | Secret-scan and legal hygiene + gitleaks narrowing ADR + TB 2.1 attribution + terms record | — |
| 349 | `349_R8.4__cli-help-discovery.md` | Round 8 | ticket | CLI help, discovery, minimal human output + CLI ADR | — |
| 350 | `350_R8.5__release-tooling.md` | Round 8 | ticket | Release tooling, compat hash, metadata, canonical licence, `release.yml` + release ADR | — |
| 351 | `351_R8.6__relocation-machinery.md` | Round 8 | ticket | Docs relocation machinery (empty map) + relocation ADR | — |
| 352 | `352_R8.7__docs-move.md` | Round 8 | ticket | Docs move: pure-rename commit, stubs, rewrites, program index (merge commit) | — |
| 353 | `353_R8.8__site-ci-hardening.md` | Round 8 | ticket | Site CI hardening + S1–S4, S6, S7 fixes, units, text-span provenance | — |
| 354 | `354_R8.9__publication-units.md` | Round 8 | ticket | Publication units, strict validator, gating, overlay, origins, deploy verifier + site IA ADR | — |
| 355 | `355_R8.10__plain-language-1.md` | Round 8 | ticket | Plain-language layer I + plain-language ADR | — |
| 356 | `356_R8.11__plain-language-2.md` | Round 8 | ticket | Plain-language layer II (disclosure, labels-once, glossary, tooltips) | — |
| 357 | `357_R8.12__claims-trace.md` | Round 8 | ticket | Claims register + claims-trace tool | — |
| 358 | `358_R8.13__chart-kit.md` | Round 8 | ticket | Chart kit + identity tokens | — |
| 358a | `358a_R8.13a__deferrals-reconciliation.md` | Round 8 | ticket | Run-time insert (GATE DECISIONS 2026-12-02T05:40:01Z): DEFERRALS.md format reconciliation (additive dated edits) so agent-skills PR #16's widened validator reads HarnessHarness clean | — |
| 359 | `359_R8.14__phase-pages.md` | Round 8 | ticket | Phase 2–4 pages and charts | — |
| 360 | `360_R8.15__home-ia-meta.md` | Round 8 | ticket | Home, IA, reader pages, metadata, disclosures | — |
| 361 | `361_R8.16__external-gap-records.md` | Round 8 | ticket | External-reference and gap records | — |
| 362 | `362_R8.17__external-spend-renders.md` | Round 8 | ticket | External, per-task, method, spend renders behind absent states | — |
| 363 | `363_R8.18__review-run-1.md` | Round 8 | ticket | Review tool + review run 1 | — |
| 364 | `364_GATE-G41__mock-review.md` | Round 8 | gate | Identity mock review (REQ-XF-101) | STOP |
| 365 | `365_R8.19__reader-docs-machinery.md` | Round 8 | ticket | Reader-docs machinery + current-state docs | — |
| 366 | `366_R8.20__concepts-tutorial.md` | Round 8 | ticket | Concepts, glossary, how experiments work, tutorial, diagrams | — |
| 367 | `367_R8.21__dataset-scan-card.md` | Round 8 | ticket | Dataset scan (DS-0), card v2, dataset act table | — |
| 368 | `368_GATE-G42__dataset-acts.md` | Round 8 | gate | Dataset acts: REQ-XH-105 ruling + DS-1 confirmation | STOP |
| 368a | `368a_R8.21a__loopback-fixture-hardening.md` | Round 8 | ticket | Run-time insert (GATE DECISIONS 2026-12-04T21:21:23Z): macOS loopback test-fixture hardening (lt02, r4_7c; the identical r2_14 copy on a confirmed cause), no retry (DF-R8.5-1) | — |
| 368b | `368b_R8.21b__external-reference-v2.md` | Round 8 | ticket | Run-time insert (GATE DECISIONS 2026-12-03T19:19:05Z): external-reference record v2, low − high and two reworded cells; chart (k) and matrix in the LP1 preview (DF-R8.17-1) | — |
| 368c | `368c_R8.21c__public-specimen-site-residuals.md` | Round 8 | ticket | Run-time insert (GATE DECISIONS 2026-12-03T17:27:22Z, 2026-12-03T19:19:05Z): public /how-to-read/ specimen from a published figure + REQ-LB-238 ADR; the four G41 site residuals (DF-R8.15-3, DF-G41-1) | — |
| 368d | `368d_R8.21d__claims-trace-history.md` | Round 8 | ticket | Run-time insert (GATE DECISIONS 2026-12-03T22:40:02Z): claims trace exempts sha256-pinned history; unpinned results-index record rows bound by markers (DF-R8.12-1 part) | — |
| 369 | `369_R8.22__lp1-prep.md` | Round 8 | ticket | LP1 prep: DS-1, DS-0b, five draft records, readout | — |
| 369a | `369a_R8.22a__dataset-card-correction.md` | Round 8 | ticket | Run-time insert (GATE DECISIONS 2026-12-07T17:58:55Z): dataset card correction — ruled REQ-XH-105 status from a committed source, corrected card, confirmed upload act DS-4, delta scan, five LP1 drafts re-minted (DF-R8.22-1) | — |
| 370 | `370_GATE-G43__lp1-publication.md` | Round 8 | gate | LP1 publication: five records | STOP |
| 370a | `370a_R8.22b__landed-state-readiness.md` | Round 8 | ticket | Run-time insert (GATE DECISIONS 2026-12-08T00:37:43Z): landed-state readiness before R8.23 — landing rehearsal, per-trial generator guard, eleven site batteries made state-aware, four check-site findings (HF label rule, /spend/ availability, sitemap lastmod, specimen fixture); no pinned input or authorized draft changed | — |
| 371 | `371_R8.23__lp1-landing.md` | Round 8 | ticket | LP1 landing commit (commit C) | — |
| 372 | `372_R8.24__readme-faq.md` | Round 8 | ticket | README, docs map reader copy, FAQ | — |
| 372a | `372a_R8.24a__checker-temp-cleanup.md` | Round 8 | ticket | Run-time insert (GATE DECISIONS 2026-12-08T13:41:19Z): checker temp-file cleanup — re-measure the ci.yml script set with private TMPDIRs; cleanup in check-claims-trace --head, check-site, test-check-site, four site batteries, publish-order, check-docsrs, the supplement guard and two gce-backend batteries; one leg per leaker through one helper; ci.yml script commands wrapped in place; no verdict, input, record or site output changed | — |
| 373 | `373_R8.25__changelog-gh-drafts.md` | Round 8 | ticket | CHANGELOG `[0.2.0]`, counts, repository-act drafts | — |
| 374 | `374_R8.26__version-bump.md` | Round 8 | ticket | Version bump + pre-release evidence + release act rows | — |
| 375 | `375_HUMAN-H22__merge-checkpoint-1.md` | Round 8 | human | Merge checkpoint 1: stack through R8.26; Pages deploys | — |
| 376 | `376_GATE-G44__external-acts.md` | Round 8 | gate | External acts: release + repository, per-act confirmations | STOP |
| 377 | `377_R8.27__execute-acts.md` | Round 8 | ticket | Execute confirmed acts; release record; VD-1 | — |
| 378 | `378_R8.28__reproduce-writeup.md` | Round 8 | ticket | Reproduce guide + dated write-up draft | — |
| 379 | `379_R8.29__launch-kit.md` | Round 8 | ticket | Launch kit + clean-clone timing + review run 2 | — |
| 380 | `380_R8.30__launch-files-relocation.md` | Round 8 | ticket | Launch-program files relocation | — |
| 381 | `381_R8.31__closing-docs-refresh.md` | Round 8 | ticket | Closing reader/agent-docs refresh | — |
| 382 | `382_HUMAN-H23__merge-checkpoint-2.md` | Round 8 | human | Merge checkpoint 2: launch candidate | — |
| 382a | `382a_R8.31a__claims-binding.md` | Round 8 | ticket | Run-time insert (GATE DECISIONS 2026-12-10T07:03:06Z): bind all 159 numerals the claims trace found untraced at launch candidate 078b5153 (101 public-site numerals by a recomputed generated region or a registered label, 58 reader-doc numerals by claim markers or NR register rows; a reader-doc numeral stating no record fact is reworded out only if the operator answers Q1 = A); no exemption, no tokenizer, lexicon-list or leg weakening, L-4 unchanged; the trace reads pass at the row's final commit | — |
| 382b | `382b_HUMAN-H29__merge-checkpoint-2b.md` | Round 8 | human | Run-time insert (GATE DECISIONS 2026-12-10T07:03:06Z): merge checkpoint 2b, HUMAN-H23's exit cell applied to the stack through R8.31a; the new launch-commit candidate SHA and its Pages run recorded | — |
| 382c | `382c_R8.31b__start-page-reader-fixes.md` | Round 8 | ticket | Run-time insert (GATE DECISIONS 2026-12-10T18:54:40Z): docs fix after cold-reader round 1 failed at launch candidate 4c5ccd9c. The Phase 2 caveat (does not show the harnesses perform alike) goes into the registered Phase 2 title (or a registered copy field rendered with that card before its sentence) that the README findings block and the site home share, with a check that fails if it is removed. The reader gaps (typed absences, platforms, own harness, total spend and the cost of trying it) are answered on a start page by true, sourced statements; the total is on the home only through the registered spend sentence. No registered sentence changes, no key or question copied, no question-shaped line. Start pages grow 100 fetched-equivalent words at most (operator Q1), with trims. The reader prompt and grader template are fixed artifacts (sha256 in the contract). No reader or grader run | — |
| 382d | `382d_HUMAN-H30__merge-checkpoint-2c.md` | Round 8 | human | Run-time insert (GATE DECISIONS 2026-12-10T18:54:40Z): merge checkpoint 2c, HUMAN-H23's exit cell applied to the stack through R8.31b; the new launch-commit candidate SHA and the Pages run that deployed it recorded | — |
| 382e | `382e_R8.31c__spend-floor-note-fit-and-terms-reread.md` | Round 8 | ticket | Run-time insert (GATE DECISIONS 2026-12-11T20:50:40Z): site fix after S-8 review run 3 read red at launch candidate 5c686543. The /spend/ floor note (R8.31a, SPEND_FLOOR_NOTE) stays inside the chart at 390 and 320 px: the chart kernel's below-floor branch wraps the note onto a second line inside the track (an extension beside REQ-LB-214's placer) or refuses, with a kernel test that fails without the fix and a chart-audit check (landed only if it flags nothing but the five notes); the note's text, the data table, the wide render and the claims binding unchanged. Folds in the REQ-LE-017 terms re-read (one appended retrieval per terms-record entry, observed equal to date_text as the codec requires; the gateway entry's label per operator Q2; a material update stops for the operator). README and site home byte-identical (commit stamp excepted), so L-5 round 2 can carry. Local S-8 diagnostic over the public profile on the branch build, no review record. No reader run, no cargo | — |
| 382f | `382f_HUMAN-H31__merge-checkpoint-2d.md` | Round 8 | human | Run-time insert (GATE DECISIONS 2026-12-11T20:50:40Z): merge checkpoint 2d, HUMAN-H23's exit cell applied to the stack through R8.31c; the new launch-commit candidate SHA and the Pages run that deployed it recorded | — |
| 382g | `382g_R8.31d__removability-facade-carve-out-and-hf-token-shape.md` | Round 8 | ticket | Run-time insert (GATE DECISIONS 2026-12-14T17:52:44Z): checker fixes after R8.32 attempt 4 found B15 check-removability failing (rc 1, only on the published facade hharness's edges, present since L4.5) and the new-record hh-secret-scan failing (rc 1, two hf_token hits on CI step labels) at launch candidate 09e64b2c. check-removability.sh gains the facade carve-out REQ-XC-101 describes: one constant naming exactly the ten facade edges (keyed on the facade's name and manifest path; the C4 edges only while optional; a stale entry fails), a metadata-only --edges-only mode and a self-test whose mutations prove that any other crate's edge to each carved target still fails; the edge legs and the self-test proposed for CI in one full-mode step (Q1 pending), the full script staying local battery command B15. The hf_token row requires a real token shape: a body that starts with at least 20 alphanumerics, HF's documented hf_oauth_ spelling on today's rule, or one lower-case word and _ before at least 20 alphanumerics; prefix, boundary, minimum and spans of kept matches unchanged; the labels no longer match; a differential test against today's matcher, the five registry fixtures re-derived and still caught, a tracked-tree corpus diff with no gained hit, an independent review leg, the existing hh-secrets tests unedited, and the dataset-scan census mirror in lockstep. README, site generator and site output unchanged. Scoped cargo at 20 GiB free or more; the full removability run only after the relayed 30 GiB confirmation (wait and ask, never skip) | — |
| 382h | `382h_HUMAN-H32__merge-checkpoint-2e.md` | Round 8 | human | Run-time insert (GATE DECISIONS 2026-12-14T17:52:44Z): merge checkpoint 2e, HUMAN-H23's exit cell applied to the stack through R8.31d; the new launch-commit candidate SHA (absorbing main's 43c65d5b, Dependabot #492) and the Pages run that deployed it recorded | — |
| 383 | `383_R8.32__launch-acceptance.md` | Round 8 | ticket | Launch acceptance run + GATE-G45 readout | — |
| 383a | `383a_R8.32f__kit-authorship-correction.md` | Round 8 | ticket | Run-time insert (GATE DECISIONS 2026-12-15T18:37:49Z): launch-kit authorship correction — seven sentences in docs/launch/ README, hn-brief and x-thread now say an agent drafted the day-0 HN title, HN body and X thread and the operator approved and posts them; the Hacker News guideline quoted from the live page; ADR for the departure from REQ-LE-102/104; no claim, number, README, script or site change | — |
| 383b | `383b_HUMAN-H33__merge-checkpoint-2f.md` | Round 8 | human | Run-time insert (GATE DECISIONS 2026-12-15T18:37:49Z): merge checkpoint 2f, HUMAN-H23's exit cell applied to the stack through R8.32f; the new launch commit and the Pages run that deployed it recorded | — |
| 383c | `383c_R8.32g__reopened-item-remeasurement.md` | Round 8 | ticket | Run-time insert (GATE DECISIONS 2026-12-15T18:26:06Z, 2026-12-15T18:37:49Z): re-measure the GATE-G45 items the kit correction reopens at the new launch commit (L-4, L-9, L-11; parts of L-1, L-3 and L-8; L-7 per operator Q1), check the carries, and append the results to the PENDING GATE-G45 readout | — |
| 384 | `384_HUMAN-H24__pre-launch-acts.md` | Round 8 | human | Human cold reader + courtesy note (≥ 72 h before posting) + operator day-0 texts traced (per Q-L73) | — |
| 385 | `385_GATE-G45__launch.md` | Round 8 | gate | LAUNCH (sixteen pre-registered criteria) | STOP |
| 388 | `388_R8.34__dx1-machinery-1.md` | Round 8 | ticket | GAP-DX1 machinery I + egress-epoch ADR | — |
| 389 | `389_R8.35__dx1-machinery-2.md` | Round 8 | ticket | GAP-DX1 machinery II + minted prereg and quote | — |
| 390 | `390_HUMAN-H26__dx1-accounts.md` | Round 8 | human | DX1 account readiness | — |
| 391 | `391_GATE-G46__dx1-spend.md` | Round 8 | gate | DX1 spend gate (+ DS-2 act) | STOP |
| 392 | `392_R8.36__dx1-window.md` | Round 8 | ticket | DX1 window body (fleshed after GATE-G46 PASSED) | — |
| 393 | `393_HUMAN-H27__dx1-integrity.md` | Round 8 | human | DX1 integrity review | — |
| 393a | `393a_R8.36a__dx1-lane-probe-fix.md` | Round 8 | ticket | Run-time insert (GATE DECISIONS 2026-12-22T01:39:06Z): GAP-DX1 lane-probe fix (DF-R8.36-2) — an offline test runs the lane file gap-dx1-setup.sh stages and the driver's probe slice through hh-model-proxy's reservation and fails when the reservation exceeds the slice; the fix, keeping the reservation a model-cap worst case and the pre-registration unchanged; a sweep of the W4-copied and GATE-G46-bound values a probe, a slice or a second window depends on; the GATE-G49 readout drafted PENDING. Offline, USD 0 | — |
| 393b | `393b_GATE-G49__dx1-second-window-spend.md` | Round 8 | gate | Run-time insert (same ruling): GAP-DX1 second-window spend gate — the remainder of GATE-G46's envelope (model ≤ $14.00 at the proxy root cap, compute ≤ about $5.18, reserve $5.00 not pre-authorized, total ≤ $25.00 across both windows); quote re-use or fresh quote, the pre-registration unchanged, the project (fresh or restored) and the stamped sibling declaration | STOP |
| 393c | `393c_R8.36b__dx1-second-window.md` | Round 8 | skeleton | Run-time insert (same ruling): DX1 second window body (fleshes after GATE-G49 PASSED) | — |
| 393d | `393d_HUMAN-H34__dx1-second-integrity.md` | Round 8 | human | Run-time insert (same ruling): DX1 integrity review of the second window | — |
| 394 | `394_R8.37__dx1-fold.md` | Round 8 | ticket | DX1 fold, v2 records, LP2 drafts | — |
| 395 | `395_GATE-G47__lp2-publication.md` | Round 8 | gate | LP2 publication: `external`, `spend` | STOP |
| 396 | `396_R8.38__lp2-landing.md` | Round 8 | ticket | LP2 landing commit | — |
| 397 | `397_HUMAN-H28__dx1-reconcile.md` | Round 8 | human | DX1 billing reconciliation + merge checkpoint 3 | — |
| 386 | `386_HUMAN-H25__posts-triage.md` | Round 8 | human | Dating-only commit (per Q-L69) + operator posts + first-week triage; freeze to day 7 | — |
| 387 | `387_R8.33__day7-closeout.md` | Round 8 | ticket | Day-7 closeout | — |
| 398 | `398_CAP8.1__gap-analysis.md` | Round 8 | capstone | Round-8 gap analysis | — |
| 399 | `399_CAP8.2__closure.md` | Round 8 | capstone | Closure: sums, VD-2, live reads, routing register | — |
| 400 | `400_GATE-G48__accept.md` | Round 8 | gate | Round-8 acceptance (`400_GATE-G48__accept.md`) | STOP |
| 401 | `401_DOC8.1__docs.md` | Round 8 | docs | Post-launch docs refresh | — |

## Milestone gates
**GATE-G1 — Stage-0 acceptance & ecosystem-decision revalidation** (Stage 0). Criterion (verbatim): S1/S2 gates pass and the revalidation rule is evaluated: any C5/C7/C12 score outside the assumed ±1 band, or a gate failure on the winning candidate, re-runs ADR-0009 steps 5–7 (§10.6; OQ-131).

Thresholds: G1–G4 pass; M-S1-1…9 and M-S2-1…7 within the pre-registered bands (M-S2-6 pass, M-S2-7 = 100 %); ADR-0009 score bands per `synthesis/l1-spike-spec.md` §5; the ecosystem decision (ADR-0050) holds or the re-run is triggered.

**GATE-G2 — Stage-3 evaluation-first acceptance — the first claim about a harness may exist** (Stage 3). Criterion (verbatim): The Stage-3 suite is green: the automated gates and executable tests of §10.7 pass; `removability(0…3)` holds and the hosting-absent build passes the native suite (AC-R-2.10.6-5; AC-R-2.11.4-12; AC-R-2.12.2-12). After this stage a claim about a harness may exist (§10.0).

Thresholds: §10.7 automated gates + executable tests (T-LCD-03/-04/-11/-13 executable; T-05/-08/-09/-14/-15 complete); `tier_violations=[]`, `cycles=[]`, `hosting_edges=[]`; both exemplars produce `ComparisonReport{budget_match.status}`; `removability(0…3)` unchanged; the hosting-absent build passes the native suite. OQ-338/OQ-342 block headline eligibility, not Stage-3 acceptance (stratum A carries it).

**GATE-G3 — Stage-6 evolution preconditions (all mandatory)** (Stage 6). Criterion (verbatim): All mandatory preconditions hold before the governed evolution pipeline runs (§9.7): Stage 3 complete; AT-H1-05 passing (the evolution service's handle set, ADR-0053 D-5); the ADR-0135 counterfactual hook and factual arm; `exp/` namespaces; the `retirement` kind and the ADR-0126 removal test; `plugin_abi/1` `subprocess_confined` for evolution-service plugins (ADR-0182 D8); the debt schemas and Stage-3 retirement fixtures (`R-2.9.6⁰ᵃ`, `R-2.9.6⁰ᵇ`; ADR-0209 D2).

Thresholds: Every precondition above is demonstrably met (each cites its landed ticket/AC). No evolution claim runs until all hold; every Stage-6 claim is a `ComparisonReport{benefit_kind: artifact_benefit, label: confirmatory}` at `matched_total` with a complete `SearchBudgetRecord`, `transfer` with sign and interval, no veto regression, `retention` within margin (§10.2 gates 1–6).

**GATE-ACCEPT — operator signs the accepted-deviations list** (capstone). Every row in the CAP.3 ACCEPTED-deviations list is signed or returned to closure; no proposed deviation is left unsigned.

**GATE-G4 — Round-2 discharge review** (Round 2). Criterion: every DEFERRALS row and backlog source
the Round-2 tickets were chartered to discharge is DONE with dated evidence, or carried forward with
an explicit operator disposition (carry / accept / waive by ADR). The environment-gated and human
rows are dispositioned as a named set — 'gate pending' is a valid recorded state, a silent drop is
not. Thresholds: zero undispositioned OPEN scoped rows; check-build-memory 0 violations;
check-backlog exit 0; R2.26's carried-set accounting exists; the 10 GATE-ACCEPT deviations
re-confirmed unchanged.

**GATE-G5 — Round-3 discharge review** (Round 3). Criterion: every DEFERRALS row and backlog
source the Round-3 tickets were chartered to discharge is DONE with dated evidence, or carried
forward with an explicit operator disposition (carry to Round 4 / accept / waive by ADR). The
carried set — HUMAN-H5's record (ruled 2026-10-14, disposition (b)) and whatever residual the
un-gated R3.7/R3.8/R3.9 tickets report — plus the still-open human/env rows are dispositioned as
a named set: 'gate pending' is a valid recorded state, a silent drop is not.
Thresholds: zero undispositioned R3-chartered OPEN rows; the three flake families repaired or
adjudicated; the G4-4/5/6 bookkeeping swept; check-build-memory 0 violations; check-backlog
exit 0; R3.10's carried-set accounting exists; the 10 GATE-ACCEPT deviations + GATE-G4
dispositions re-confirmed unchanged.

**GATE-G6 — Round-4 discharge review** (Round 4). Criterion: every DEFERRALS row and backlog
source the Round-4 tickets were chartered to discharge is DONE with dated evidence, or
carried forward with an explicit operator disposition (carry / accept / waive by ADR). The
named set — the H3-authorized online legs (R4.6's items), the env-pending rows
(BL-17/BL-26 legs/BL-27/BL-31/BL-32), the human rows (H1/H2/H3 exit states + H4's pending
reviewer), and the standing set (BL-05/BL-41/BL-42/BL-43) — is dispositioned as a named
set: 'gate pending' is a valid recorded state, a silent drop is not. Additionally the gate
dispositions every proposed ruling assembled in the round's brief files
(`docs/build/planning/round4-*-briefs.md`): adopt / amend / decline per row; un-dispositioned
proposals carry forward as a named set, never silently adopted.
Thresholds: zero undispositioned R4-chartered OPEN rows; the G5-7/G5-1 hygiene flags swept;
the C12 cells + the H1/H2 landable legs landed or honestly dated; check-build-memory 0
violations; check-backlog exit 0; `^||` empty; R4.16's accounting + the proposed-rulings
inventory exist; the 10 GATE-ACCEPT deviations + GATE-G4/G5 dispositions re-confirmed
unchanged; the H3 pre-authorization row dispositioned.

> Amended 2026-10-20 (launch re-charter) — the criterion above is the seed's; the binding criterion is now: the
> operator's charter verbatim ("…a fully ready public open-source GitHub repo launch, with no remaining deferred work
> and deep end to end live verification…"). Thresholds: zero OPEN DEFERRALS rows (DONE with dated evidence or closed
> waived/descoped by an ADR carrying the operator's ruling); zero open BL rows; every coverage row MET or MET-DIFFERENTLY
> only as a permanent design decision with its ADR; `live-executed` evidence on every scheduled live leg, spend ≤ USD 100;
> CI matrix + cargo-deny + gitleaks + quickstart + publish dry-run + release dry-mode green; the ten GATE-ACCEPT deviations
> discharged or confirmed permanent; validators clean. Ruling conforms are no longer carried here (GATE-G7). Full text:
> `166_GATE-G6__round4-discharge.md`.
>
> Amended 2026-10-20 (b) (before the gated work): added thresholds — every public surface/binding/plugin `live-executed`
> with a cited record or operator-recorded `n/a{reason}`; the chain tip contains origin/main (`git merge-base
> --is-ancestor origin/main HEAD`); DF-S1.15-1 full-membership enumeration marked; readout spot-audit + console-billing
> reconciliation.

**GATE-G7 — Round-4 rulings gate ("GATE-R4R")** (Round 4, row 164a). Criterion (operator, verbatim): "Mid-round rulings
gate". Thresholds: every brief file present with its batch-adoptable table; every in-scope OQ/CF/D-n/§10 minor carries one
FINAL proposed disposition (resolve-with-evidence · adopt-interim-as-final · descope-by-ADR · needs-code-leg) — zero
keep-open proposals; OQ-170 custody proposal concrete; OQ-388 ratification text drafted; R4.8's trust-field section exists.
The operator's adopt/amend/decline rows drive a scoped `mode=extend` that fleshes R4.15a–e. Never pre-answered.


**Round 6 gates (experiments first pass)** — each marker quotes its criterion and pre-registered thresholds verbatim from the [experiments spec](../experiments-spec.md) §10.3; none is pre-answered; a pending gate is RETURN PASS.
- **GATE-G20** (`252_GATE-G20__bootstrap.md`): Review the re-partitioned plan and coverage register; operator decides Q-X46 (A recommended, B′ offered), the W1 upload deviation (now hosted as W2’s first step) and the consolidated reconcile placement, and accepts ver…
- **GATE-G21** (`257_GATE-G21__mock-review.md`): Operator views the rendered mock (both themes, four viewports); approve "Instrument" or redirect (Q-X43)
- **GATE-G23** (`281_GATE-G23__method-admission.md`): Admit or refuse the protocol, quote, estimators, schedule randomization and AR-33 departures
- **GATE-G22** (`286_GATE-G22__pub-p1.md`): Phase-1 publication: `hh-site-publication/1` pinning the phase-1 input set; labels; card transition
- **GATE-G25** (`289_GATE-G25__prov-w1.md`): PROV-W1: compute quote, dead-man + restart, network posture (Q-X55), re-proof scope, export estimate, Q-X39b
- **GATE-G24** (`296_GATE-G24__ar24-amendment.md`): AR-24 canonical amendment `stop_rule.submit{marker, line, require_returncode}`: approve or refuse
- **GATE-G26** (`300_GATE-G26__fp-s.md`): FP-S first-pass spend: verbatim A ≤ $70, m, A_eff, caps, wall-time rule, fallback trigger, W2 quote, prereg hash, upload authorization (covers every window’s ARCHIVE-UPLOAD, W1’s included as W2’s first step); waits for…
- **GATE-G27** (`305_GATE-G27__prov-w3.md`): PROV-W3: compute quote incl. H-set build/export and load; frozen H record named; disposition `run` \
- **GATE-G28** (`307_GATE-G28__prov-wc.md`): PROV-Wc (at most once): `triggered{W1′\
- **GATE-G29** (`309_GATE-G29__g-l1.md`): G-L1 decision gate: `full` (pass for the exact H, frozen by digest) \
- **GATE-G30** (`312_GATE-G30__fp-e.md`): FP-E main window: arm inclusion by priority, D_max, caps, m, A_eff, W4 quote, holds; `run{full\
- **GATE-G31** (`317_GATE-G31__pub-fp.md`): First-pass publication: `hh-site-publication/1`; flip as separate HUMAN act; terms read (Q-H1-6)
- **GATE-G32** (`324_GATE-G32__accept.md`): Round-6 acceptance (GATE-ACCEPT role) over the minimal tail: CAP6.1’s verdicts, CAP6.2’s closure, live reads and routing register, and CAP6.3’s reconciliation and integration plan; accepted deviations listed
- **GATE-G35** (`328_GATE-G35__p4-x.md`): G-P4-X — authorize the X0+X1 exploration envelope (declared slots/arms/ceiling; verbatim model + compute authorizations outside the pilot authorization — REQ-XD-221 leg 1)
- **GATE-G36** (`331_GATE-G36__p4-c.md`): G-P4-C — authorize the held-out confirmation envelope (frozen member list, T = 37 census, hash-before-subjects — REQ-XD-221 leg 2)
- **GATE-G37** (`337_GATE-G37__accept.md`): Round-7 acceptance — the pass's terminal state, the minted O-3 record, BL-50's dispositions and the reconciliation verified; an incomplete pass re-presents the O-3 ruling

**Round 8 gates (launch readiness)** — each marker quotes its criterion and pre-registered content verbatim from the [launch spec](../launch-spec.md) §7.3.1 (GATE-G45 also §6.4.1, note 56 F14 as resolved by Q-L70, Q-L72 and Q-L73); none is pre-answered; a pending gate is RETURN PASS; the notes' names survive only as `Alias:` bullets (C-11, RI-14).
- **GATE-G40** (`345_GATE-G40__bootstrap.md`; alias: Round-8 registration (bootstrap)): Round-8 registration review: partition, coverage register, split review, ADR/amendment register, LIC-1, dispatch posture; authorizes R8.1 only — unblocks R8.1 only
- **GATE-G41** (`364_GATE-G41__mock-review.md`; alias: identity mock review (Q-L34)): Identity mock review (REQ-XF-101) — unblocks R8.19 onward in the linear chain; R8.22 in the DAG
- **GATE-G42** (`368_GATE-G42__dataset-acts.md`; alias: dataset acts (Q-L16, Q-L8); act rows HUMAN-L(ds)): Dataset acts: REQ-XH-105 ruling + DS-1 confirmation — unblocks R8.22
- **GATE-G43** (`370_GATE-G43__lp1-publication.md`; alias: LP1, publication batch 1 (GATE-LP1)): LP1 publication: five records — unblocks R8.23
- **GATE-G44** (`376_GATE-G44__external-acts.md`; alias: external acts: release + repository (Q-L8); act rows HUMAN-L(gh)): External acts: release + repository, per-act confirmations — unblocks R8.27
- **GATE-G45** (`385_GATE-G45__launch.md`; alias: LAUNCH (GATE-LAUNCH)): LAUNCH (sixteen pre-registered criteria) — unblocks HUMAN-H25 (the posting window opens)
- **GATE-G46** (`391_GATE-G46__dx1-spend.md`; alias: GAP-DX1 spend (GATE-DX1, Q-L10); act DS-2): DX1 spend gate (+ DS-2 act) — unblocks the scoped insert that fleshes R8.36
- **GATE-G47** (`395_GATE-G47__lp2-publication.md`; alias: LP2, publication batch 2 (GATE-LP2)): LP2 publication: `external`, `spend` — unblocks R8.38
- **GATE-G48** (`400_GATE-G48__accept.md`; alias: Round-8 acceptance (GATE-ACCEPT role)): Round-8 acceptance (`400_GATE-G48__accept.md`) — unblocks DOC8.1

## Phase gates & ownership notes
- **Removability** (CC6): from Stage 2, every stage gate runs `removability(0…3)` — the build with
  tiers > n absent passes the tier-n acceptance suite unchanged; the hosting-absent, C3-absent and
  C4-absent builds are the executable forms of T-LCD-06 and ADR-0182 X4. This is a per-ticket AC at
  Stages 2–6, not a separate marker.
- **Evaluation-first** (GATE-G2): Stage 3 is the first stage at which a claim about a harness may
  exist; no Stage-4+ service/hosting/surface/orchestration/evolution work begins until it passes.
- **Matched-budget & maturity** (CC9): C3/C4 items are specified unconditionally but their *value* is
  matched-budget conditional; a `research-grade` result never enters a C0–C3 acceptance decision or a
  leaderboard without independent reproduction (ADR-0209 D3).
- **Shared decisions owned by the earliest ticket:** schemas land once (S1.2 identity, S1.3
  provenance, S1.6 budgets, S1.24 measurement/Lab schemas, S1.27 plugin arch); later tickets *cite*
  them and never redefine (CC1/CC7/CC10; propose a CF row instead).
- **Out-of-chain / informational:** the Hosting ABI (S4.5) and hosted slices depend informationally on
  external participants; the surface ecosystem (HUMAN-H1) and real tracker (HUMAN-H2) are operator
  prerequisites with fixture-adapter proxies.

- **Round 8 shared decisions owned by the earliest ticket** (the [decomposition record](../build/planning/2026-11-30_round8-decomposition.md#shared-decision-ownership) is the full table): the guard's Round-8 legs and act-readout semantics (R8.1); the single Python codec `scripts/site/hhsite/records.py` and `hh-spend-summary/1` (R8.2); the fixture registry (R8.3); the relocation map and `Guard.path()` (R8.6); units and text-span provenance helpers (R8.8); publication units, overlay and `hh-site-deploy-verify/1` (R8.9); `hh-site-sentences/1` and the D-2 functions (R8.10); `scripts/glossary.json` (R8.11); the claims tokenizer and `hh-claims-trace/1` (R8.12); the chart kit and tokens (R8.13); `hh-external-reference/1` and `hh-gap-analysis/1` (R8.16); `check-reader-docs.sh` and `docs/style.md` (R8.19); `hh-dataset-scan/1` (R8.21); the egress epoch (R8.34). Later rows cite them and never redefine (CC1, CC7, CC10).

## Cross-cutting invariants
Every ticket's gap-analysis re-checks these; the capstone re-checks all.
- **CC1 — one scheme per concern (§8 rule 1)** — One `ProvenanceRecord` + `Label` lattice, one dimension taxonomy, one identity model, one `plugin_abi/1`. A second class/label/dimension/id-kind/extension-protocol anywhere is a defect (ADR-0033/0039/0036/0181; ADR-0008).
- **CC2 — authority is conferred, never read from content, never widened (§8 rule 2 / X6)** — Authority is derived by the runtime, never declared; narrow-or-preserve; endorsement basis closed; `authority_delta ∈ {none,narrowing}`, `budget_delta ∈ {none,tightening}`; authority never flows up the DAG; `SelfModificationRefused` (ADR-0034/0035/0181 D4/0182 D7).
- **CC3 — nothing unaccounted, unpinned, or silently lost (§8 rule 3)** — Every accountable event posts a charge; every sealed/executed/published form contains only pinned ids; every lowering that cannot carry provenance/cost/foreign-digest records the loss (ADR-0039/0036/0034 P7/0038; T-LCD-11).
- **CC4 — operations over canonical records, language-neutral (§8 rule 4 / ADR-0050 §8)** — No contract, data model, criterion or stage names any language, runtime, library, API or build tool; ecosystems appear only by candidate id (E1/E2/E3) and layer. Implementable out of process (T-LCD-12).
- **CC5 — contract-only reach (X1/X3/X5)** — `depends_on` names only `ContractRef`; extensions interact only through ledger records / HIR entities / effects / registry records; a `substitutable` swap changes no other item's `depends_on`; a class-contract change is a new `contract_version`, never an in-place edit.
- **CC6 — tier monotonicity + removability (X2/X4)** — A C(n) item depends only on contracts of defining tier ≤ n; the item graph is acyclic (`tier_violations=[]`, `cycles=[]`); every C0 class ships its trivial Stage-1 variant; from Stage 2 every gate runs `removability(0..3)` unchanged.
- **CC7 — single schema source (V6)** — Every class-document and `plugin_abi/1` schema is exported from the kernel's single schema source and shared with the §7 kernel↔surfaces binding; plugin/client bindings are generated and CI-checked; schema drift is a build failure, never a runtime negotiation.
- **CC8 — additive / back-compat discipline** — Additive changes never bump `contract_version` (tri-state `hello` capabilities SUPPORTED/UNSUPPORTED/UNKNOWN, T-LCD-07); a breaking change is a new `contract_version` with a dated sunset window; adding an enum/dimension/placement value is an HIR dialect bump with migration; a rename keeps `semantic_id`, changes `version_id`; results pool by `configuration_id`.
- **CC9 — matched-budget-or-refuse; research-grade is walled off (§8.2 / ADR-0002)** — Every comparison arm carries `MatchSpec` + `search_budget` + `eval_budget`; a result without a `MatchSpec` is refused (typed), never warned or made comparable retroactively; a `research-grade` result never enters a C0–C3 acceptance decision or a leaderboard without independent reproduction (ADR-0209 D3).
- **CC10 — home-plane / ownership boundaries** — Every entity kind, class, plane operator and event family declares exactly one home plane; a section that fixes records does not own the services (Π owned by §5g, `StopReason` by §5e, bundle format by §5h, `role_map` a §5b surface). Cite shared schemas by name+ADR; never redefine locally — propose a CF row.
- **Round 8 — RI-01…RI-16** ([launch spec §7.6.1](../launch-spec.md#s7-6), by reference): no promotion; claims only from the register; publication only through records after the operator gate; generated files via generators; frozen and historical records append-only; pins preserved or re-pinned with self-tests; no new dependency; shell/Python writes for build memory; doc-surface checkers in both modes; secrets `provided: yes/no`; external acts only from frozen act rows; external-reference labelling; evidence labels require evidence; marker aliases never ids; `mergePolicy: OPERATOR`; deferrals-first. The spec's table governs; every Round-8 ticket's gap analysis re-checks them (REQ-LH-028) and CAP8.1 re-checks all. CC1–CC10 and XO-01…XO-06 continue wherever their machinery is touched.

## Operating rules

### Round 5 scope

[Round-5 common clauses](../build/planning/2026-10-30_evidence-invariants.md#operating-clauses) O-01–O-08 apply, with a gap-table disposition per clause. Root is single state writer; fresh worker context; actual clock; bounded reads; no living-record pins; shell/Python writes plus diff/show verification. Each branch defaults `codex/` and forks from/targets the preceding implementation branch; marker rows inherit tip. Keep `mergePolicy: OPERATOR`.

No previous-round provider/model/harness/budget/production authority carries forward. GATE-G8 first reviews this exact plan and can authorize only the named bounded tooling bootstrap and admission dossiers. R5.1/R5.2 must establish retained supplemental checks and actual native stub launch/resume evidence before any product dispatch. Every later boundary invokes the retained guard plus stock checks and real current-head/ancestor CI. Pending gates use RETURN PASS; failed technical checks use blockedOn; skeletons never dispatch. No unguarded orchestrator loop or implied readiness from documentation checks.

Full-target D/E/R/P closure is distinct from bounded ticket completion: at an early owner close, create/update exact owed DF predicates naming later contributors and withheld claims. The coverage map's forward **evidence** references are not dispatch/branch dependencies. Use explicit operator scope disposition for unmet research/participant outcomes; optional or skipped work earns no positive claim. Read current inputs and require a new review if admitted semantics materially change the unexecuted contract.

### Round 6 scope

[Round-6 contract invariants](../build/planning/2026-11-07_round6-invariants.md) X-01–X-08 and XO-01–XO-06 apply to every Round-6 row (the round-5 clauses continue wherever round-5 machinery is touched). Dispatch: GATE-G20 authorizes R6.1 only, with the retained guard's ROUTE computed in `--no-checker` mode plus the stock validator at 0 violations (GATE-G8 precedent); from R6.2 on, `check-supplement-guard.sh` → `PASS` with `DISPATCH — <id>` before and after each dispatch boundary. Paid/provisioning window bodies are skeletons fleshed by a scoped `decompose-spec` insert after their gate. Merges remain `mergePolicy: OPERATOR`.

### Round 7 scope

The §8.x second pass is bounded to CAP6.2's 18 routed §8.x ids plus the conditional O-3/BL-50 records closure under GATE-G34/ADR-0454. The Round-6 contract invariants XO-01–XO-06 continue wherever Round-6 machinery is touched. Dispatch: `check-supplement-guard.sh` → `PASS` with `DISPATCH — <id>` before and after each dispatch boundary; the guard's round-6-keyed marker/window legs are inert under `round: 7` (a recorded limitation — the skeleton discipline still binds through the contracts and the stock validator's skeleton/no-`Run` check). Paid window bodies are skeletons fleshed by scoped `decompose-spec` inserts after their gates (the R6.45x pattern). Registration authorizes no spend, provisioning, publication or merge. Merges remain `mergePolicy: OPERATOR`.

### Round 8 scope

> Round 8 is the launch-readiness round under the ratified launch spec (`REQ-L[A-H]-[0-9]+`, a third supplement; no mixed matcher). The canonical CC1–CC10 and the Round-6 invariants XO-01–XO-06 continue wherever their machinery is touched; the Round-8 invariants RI-01–RI-16 bind every row. Dispatch: GATE-G40 authorizes R8.1 only, dispatched with the retained guard's route computed in `--no-checker` mode plus the stock validator at 0 violations (the GATE-G8/GATE-G20 precedent; the baseline red diagnostics are listed in the GATE-G40 readout); from R8.2 on, `check-supplement-guard.sh` → `PASS` with `DISPATCH — <id>` before and after each dispatch boundary. Gate and HUMAN aliases (LP1, LP2, DX1, LAUNCH, merge checkpoints) never appear as ids. Only GATE-G46 authorizes spend (GAP-DX1 ≤ $25: model ≤ $14.00, compute ≤ $6.00, reserve $5.00 not pre-authorized); every other row is $0. Input-set changes land only in R8.23 and R8.38 after their gates. External acts run only from frozen act rows with per-act confirmations (Q-L8). The GAP-DX1 window body is a skeleton fleshed by a scoped `decompose-spec` insert after GATE-G46. From the GATE-G45 signature to day 7 (Q-L63: seven days, correction-only publication allowed): no publication gate except correction-only, no README findings change except corrections, no experiment window (REQ-LE-140), no HF re-pin (Q-L26). Merges remain `mergePolicy: OPERATOR` at HUMAN-H22, HUMAN-H23 and HUMAN-H28 or at the operator's discretion; R8.7's PR is merged with a merge commit.

## Out of scope
No ticket builds any of these (the scope-creep guard; ADR-0006 D3):
- N1 — not a general-purpose framework for others' core loops (the LCD trap)
- N2 — not a universal Harness ABI treating hosted participants as decomposable (ours is thin/observational)
- N3 — not a hosted collaboration / managed multi-device hosting product
- N4 — not a public leaderboard *service* (the Lab's own leaderboard definition + snapshot exports ARE in scope)
- N5 — not a new tool/agent/client protocol (MCP/A2A/ACP are lowering targets, not inventions)
- N6 — not behavioural interchangeability of models (one definition compiled per Model Profile)
- N7 — not a claim that generic beats bespoke (the Lab measures the gap)
- N8 — not autonomous self-deployment (evolution proposes; governance deploys)
- N9 — not a model-training stack (HarnessHarness never trains)
- N10 — not an IDE / chat product / end-user assistant surface
- N11 — not merely an evaluation harness (runtime harnesses are the object of study)
- N12 — not a language/runtime/framework commitment before WS-L1 (discharged by ADR-0050)
- N13 — not a benchmark author (benchmarks are integrated, never invented)
- Widening into N1, N2, N5, N6 or N12 requires a superseding ADR amending ADR-0006 — no ticket does it.

Inherited spec-level deferrals (tickets inherit; they do not re-decide):
- The 24 open contract-level minors — spec/READINESS_REPORT.md §10 (C-11, C-16, C-17, C-20, C-21, C-26, C-27, DAG-10 second half, DAG-11, DAG-12, TR-06, TR-07/TR2-04, LCD-04/05/06/08, LCD-R2-05, r2 C-12/C-16, E2-05/09/11/17). None changes a contract, data model, criterion or stage; each names its owning workstream. A ticket touching one of these loci inherits the readiness-report ruling and does not re-decide it; a change needs the named workstream's ruling by ADR.
- Stage deferral ADRs (each carries an assumption-debt record + a MUST-data default / interim rule in force until its OQ closes): ADR-0212 (Stage 0–1), ADR-0213 (Stage 2–3, incl. OQ-256 routed here), ADR-0214 (Stage 4–6), ADR-0215 (program-level / promotion test OQ-440), ADR-0211 (D-1…D-6 entry + OQ-461/462), ADR-0216 (OQ-465/467/468). A ticket at a gated stage applies the interim rule; it never guesses past a MUST-data placeholder.
- Evolution deferrals D-1…D-6 (ADR-0207/0211; §11.3) sit OUTSIDE the build ladder and enter only by an ADR passing the entry test: D-1 human directory/rotations, D-2 multi-tenant fleets, D-3 value-at-risk pricing of irreversibility, D-4 dispatch prioritization by expected value, D-5 reconciler-side source mirroring, D-6 cross-item shared-state coordination. Interim proxies are in force; no Stage 0–6 ticket builds them.
- R-2.12.3 (language/ecosystem selection) is ratified by ADR-0050 (polyglot split, late-bound surface layer); GATE-G1 evaluates the Stage-0 revalidation trigger. R-2.12.4 (packaging/licensing/OSS governance/docs/community) is the one `deferred(ADR-0210)` scope row — WS-L6, out of build scope; ADR-0210 holds its interim rule + entry tests. R-2.12.5 (novelty/naming thesis, §1) is program-level, no code.

- **Round 6:** everything the [experiments spec](../experiments-spec.md) §10.6 assigns to later passes (tranches beyond the 10-task first pass, the full L2, explore → confirm sweeps, the remaining harnesses, Terminus-2) — routed by CAP6.2's later-pass register, never implemented in Round 6.

- **Round 8:** everything [launch spec §7.6.2](../launch-spec.md#s7-6) lists (no row builds these); a proposal to build one is a new operator decision recorded before the row is decomposed (REQ-LH-048).

## Requirement-ID → ticket index
Authoritative for coverage. Each base R-id maps to the ticket(s) that land its slices across stages.

| requirement id | owning ticket(s) |
|---|---|
| `R-2.1.1` | S1.1 |
| `R-2.1.2` | S0.2, S1.4, S3.2 |
| `R-2.1.3` | S1.10, S3.2, S4.5b, R2.18, R3.6 |
| `R-2.1.4` | S1.9, S3.2, S5.1, R2.18, R3.6 |
| `R-2.1.5` | S0.2, S1.3, S3.11a, S4.14b |
| `R-2.1.6` | S0.2, S1.6, S4.6, S6.1a |
| `R-2.2.1` | S1.5, S2.9, S3.6, S4.13, R2.2, R4.15b |
| `R-2.2.2` | S1.7, S2.3, S3.6, S4.13, R2.3 |
| `R-2.2.3` | S1.7, S2.3, S3.6, S4.13, S5.8, R2.3, R3.2, R3.3 |
| `R-2.2.4` | S2.9, S3.6, S4.13, R2.2 |
| `R-2.2.5` | S0.2, S0.3, S1.16, S2.1, S4.13, S5.8, R2.4 |
| `R-2.3.1` | S0.2, S1.18, S3.7, R2.7, R4.5b, R4.5d |
| `R-2.3.2` | S0.2, S3.7, S4.16a, S5.1, R2.7, R4.5b, R4.5e |
| `R-2.3.3` | S1.18, S5.1, R2.7, R4.5d, R4.5e |
| `R-2.3.4` | S1.18, S2.10, S2.12, S3.7, S4.16a, S5.1, R2.7 |
| `R-2.4.1` | S0.2, S1.19, S2.8, S3.8, S5.2, S6.2, R2.5, R3.4 |
| `R-2.4.2` | S2.8, S4.16b, S5.2, S6.2, R2.5, R3.4 |
| `R-2.4.3` | S1.19, S2.8, S4.16b, S5.2, R2.5, R3.2, R3.4 |
| `R-2.4.4` | S1.19, S2.8, S4.16b, S6.2, R2.5, R3.4 |
| `R-2.4.5` | S2.8, S3.8, S4.16b, S5.2, R2.5, R3.4 |
| `R-2.5.1` | S1.17, S2.11, R2.8 |
| `R-2.5.2` | S1.17, S3.9, S5.2, R2.8, R3.5 |
| `R-2.5.3` | S1.17, S2.10, S3.9, R2.8, R3.5 |
| `R-2.5.4` | S3.9, S4.5b, R2.8, R3.5 |
| `R-2.5.5` | S0.2, S0.3, S1.16, S2.1, R3.2 |
| `R-2.6.1` | S0.2, S1.20, S2.11, S3.10, S6.1a, R2.6, R3.3 |
| `R-2.6.2` | S0.2, S1.20, S2.11, S3.10, S4.8, S5.5, R2.6 |
| `R-2.6.3` | S4.6, S5.5, R3.2, R3.3 |
| `R-2.6.4` | S4.7, S5.5, S6.2 |
| `R-2.6.5` | S4.8, S5.5, S6.2 |
| `R-2.7.1` | S1.21, S2.11, S3.10, S4.16c, R2.15, R4.7d, R4.7e |
| `R-2.7.2a` | S1.21, S3.10, R2.15 |
| `R-2.7.2b` | S4.16c, R2.15, R4.7e |
| `R-2.7.3` | S1.21, S3.10, S4.16c, S6.3b, R2.15, R4.7d, R4.7e |
| `R-2.8.1` | S1.11, S2.6, S3.11a, S4.14b, R2.11 |
| `R-2.8.2` | S2.7, S3.11a, S4.14b, R2.9, R2.12 |
| `R-2.8.3` | S0.2, S1.13, S2.4, S3.11b, S4.14b, R2.9, R2.10, R3.7, R4.5c |
| `R-2.8.4` | S1.12, S2.4, S3.11b, S4.14b, R2.9, R4.5c |
| `R-2.8.5` | S1.23, S3.11b, S4.14a, S6.3a, R2.11, R2.20 |
| `R-2.8.6` | S1.15, S2.5, S3.11b, S4.14b, R2.13, R3.8, R4.7f, R4.15e |
| `R-2.8.7` | S1.23, S2.6, S3.11b, S4.14a, R2.11, R3.2 |
| `R-2.9.1` | S0.2, S1.14, S4.15, R2.14, R4.7c |
| `R-2.9.2` | S1.22, S3.3, S4.15, R2.16 |
| `R-2.9.3` | S3.1, S4.2, S5.4, R4.15d (R4.9's remote-fetch half moved here 2026-10-20) |
| `R-2.9.4` | S1.24, S3.3, S4.15, S6.1a, R2.17, R4.6 |
| `R-2.9.5` | S6.1a, S6.2, S6.3a, S6.4 |
| `R-2.9.6` | S1.24, S3.12, S5.4, S6.1b, S6.4, R3.9, R4.6 |
| `R-2.9.7` | S5.4, S6.3b |
| `R-2.9.8` | S1.24, S5.4, S6.4, R2.17 |
| `R-2.10.1` | S3.5, S4.5a, S5.3 |
| `R-2.10.2` | S1.8, S2.12, S3.4a, S4.1, S5.3, R2.19 |
| `R-2.10.3` | S1.24, S3.4a, S4.2, S4.5a, S5.3, S6.1a, S6.2, R2.17, R4.9, R4.15d |
| `R-2.10.4` | S1.24, S3.4c, S4.3, S5.3, S6.3b |
| `R-2.10.5` | S1.24, S3.4b, S4.3, S4.4, S5.3, R4.9 |
| `R-2.10.6` | S3.4d, S4.5a, S5.3 |
| `R-2.11.1` | S0.2, S1.26, S2.12, S3.1, S4.5a, S4.12, R2.1, L4.6 |
| `R-2.11.2` | S4.10, S5.7, S6.1a, R4.2, L4.6 |
| `R-2.11.3` | S3.1, S4.11, S5.7, R2.19, R4.7a |
| `R-2.11.4` | S0.1, S0.2, S1.25, S3.1, S4.12, S5.8, R2.4, R2.19, R4.2 |
| `R-2.12.1` | S1.2, S2.12, S3.12, S4.15, S5.4, S6.3b, R2.21, R4.3, R4.4, R4.5, R4.0, R4.4a, R4.15 |
| `R-2.12.2` | S1.27, S2.2, S3.12, S4.14a, S6.1a, R2.20, R2.21 |
| `R-2.12.3` | S0.1, S0.3 — program/toolchain slice; language/ecosystem *selection* ratified by ADR-0050, revalidated at GATE-G1 · R2.21 (Round-2 verification leg), R4.5 |
| `R-2.12.6` | S4.9, S5.6, S6.4, R2.21, R3.2, R4.7, L4.6 |
| `R-2.12.4` | deferred(ADR-0210) — WS-L6 package · R4.8 (window opened by the round-4 charter 2026-10-20) · amended 2026-10-20: R4.8 (ruled postures recorded), L4.1, L4.2, L4.3, L4.5, R4.15a |
| `R-2.12.5` | program-level (novelty/naming thesis, §1); no code · amended 2026-10-20: R4.8 (naming market check), L4.4 (ruled crate scheme applied) |

### Round 5 supplemental requirement ownership

The original canonical source and legacy matcher/index above remain unchanged. Supplemental canonical source: `docs/evidence-and-adoption-spec.md`; literal ERE: `REQ-[A-H]-[0-9]+`. [180-row literal owner/alias table](../build/planning/2026-10-30_evidence-coverage.md) and [machine-readable literal companion](../build/planning/2026-10-30_evidence-coverage.json) bind all 167 adopted targets to exactly one primary contract/numbered AC/layer, retaining 12 merged and one superseded alias, original row hashes, legacy relations, contributors and 24 OL links. No full-target acceptance has been earned. This is explicit supplemental coverage; do not enable mixed-namespace `req_index_literal_from`.

### Round 6 supplemental requirement ownership

Supplemental canonical source: `docs/experiments-spec.md` (canonical v0.3); literal ERE `REQ-X[A-H]-[0-9]+`. The [456-row owner/alias register](../build/planning/2026-11-07_round6-coverage.md) and its [machine-readable companion](../build/planning/2026-11-07_round6-coverage.json) bind all 370 adopted ids to exactly one primary Round-6 row (336 first-pass; 34 routed to later passes by CAP6.2), retaining 81 merged and 5 superseded aliases with their literal predicates. No acceptance is earned by this table.

### Round 7 supplemental requirement ownership

Round-7 implementation mapping (the Round-6 registers stay append-only — primary owner of record remains CAP6.2's routing row; contributing rows retain owners, rule O2): REQ-XD-204, REQ-XD-205 (+REQ-XE-127), REQ-XD-208, REQ-XD-209, REQ-XD-225 → R7.1; REQ-XD-206, REQ-XD-207, REQ-XD-210, REQ-XD-211, REQ-XD-212, REQ-XD-213, REQ-XD-214 → R7.2 machinery + R7.3/R7.4 execution legs; REQ-XD-217, REQ-XD-218 → R7.4; REQ-XD-215, REQ-XD-216, REQ-XD-219 → R7.5/R7.6; REQ-XD-221 → the GATE-G35/GATE-G36 readout legs. The conditional O-3 remainder set (15 non-§8.x routed ids + any unsatisfied §8.x member) is CAP7.2's verbatim disposition record, never a new engineering owner. No acceptance is earned by this table.

### Round 8 supplemental requirement ownership

Supplemental canonical source: `docs/launch-spec.md` (canonical v1.0, Q-L74); literal ERE `REQ-L[A-H]-[0-9]+` (the round-5 and Round-6 registers and this manifest's `req_id_pattern:` line are untouched; mixed-namespace literal indexing stays disabled). The [522-row owner register](../build/planning/2026-11-30_round8-coverage.md) and its [machine-readable companion](../build/planning/2026-11-30_round8-coverage.json) bind every id — 446 adopted, 76 merged-with aliases (literal predicates retained at their targets) — to exactly one primary Round-8 row (spec Appendix A owner, verbatim): 0 unowned, 0 double-owned; 46 ids carry 50 `verify_at` legs. The compact index below lists every id under its one owner (`→` marks a merged-with alias and its target). No acceptance is earned by this table.

| owner | ids | count |
|---|---|---|
| GATE-G40 | REQ-LC-120, REQ-LC-253, REQ-LD-156, REQ-LD-170, REQ-LE-138, REQ-LE-148, REQ-LH-001, REQ-LH-002, REQ-LH-007, REQ-LH-010, REQ-LH-011, REQ-LH-024, REQ-LH-027, REQ-LH-032, REQ-LH-036, REQ-LH-046 | 16 |
| R8.1 | REQ-LC-027, REQ-LC-028→REQ-LH-002, REQ-LD-150, REQ-LH-003, REQ-LH-004, REQ-LH-005, REQ-LH-006, REQ-LH-012, REQ-LH-026 | 9 |
| R8.2 | REQ-LA-010→REQ-LB-310, REQ-LA-011→REQ-LB-314, REQ-LB-305, REQ-LB-310, REQ-LB-326, REQ-LB-328, REQ-LE-001 | 7 |
| R8.3 | REQ-LE-004, REQ-LE-006, REQ-LE-011, REQ-LE-015, REQ-LE-017, REQ-LE-018 | 6 |
| R8.4 | REQ-LD-001→REQ-LD-101, REQ-LD-002→REQ-LD-102, REQ-LD-003→REQ-LD-101, REQ-LD-004→REQ-LD-107, REQ-LD-005→REQ-LD-108, REQ-LD-006→REQ-LD-109, REQ-LD-007→REQ-LD-113, REQ-LD-008→REQ-LD-112, REQ-LD-009→REQ-LD-110, REQ-LD-101, REQ-LD-102, REQ-LD-103, REQ-LD-104, REQ-LD-105, REQ-LD-106, REQ-LD-107, REQ-LD-108, REQ-LD-109, REQ-LD-110, REQ-LD-112, REQ-LD-113, REQ-LD-114, REQ-LD-115, REQ-LD-116 | 24 |
| R8.5 | REQ-LD-022→REQ-LD-126, REQ-LD-024→REQ-LD-130, REQ-LD-025→REQ-LD-123, REQ-LD-028→REQ-LD-135, REQ-LD-029→REQ-LD-132, REQ-LD-040→REQ-LD-125, REQ-LD-041→REQ-LD-124, REQ-LD-120, REQ-LD-121, REQ-LD-123, REQ-LD-124, REQ-LD-125, REQ-LD-126, REQ-LD-127, REQ-LD-130, REQ-LD-131, REQ-LD-132, REQ-LD-135, REQ-LD-139, REQ-LH-041 | 20 |
| R8.6 | REQ-LC-008→REQ-LC-105, REQ-LC-010→REQ-LC-121, REQ-LC-104, REQ-LC-105, REQ-LC-106, REQ-LC-107, REQ-LC-108, REQ-LC-113, REQ-LC-123 | 9 |
| R8.7 | REQ-LC-005→REQ-LC-116, REQ-LC-006→REQ-LC-117, REQ-LC-007→REQ-LC-102, REQ-LC-009→REQ-LC-109, REQ-LC-011→REQ-LC-111, REQ-LC-012→REQ-LC-114, REQ-LC-013→REQ-LC-118, REQ-LC-014, REQ-LC-023→REQ-LC-232, REQ-LC-101, REQ-LC-102, REQ-LC-103, REQ-LC-109, REQ-LC-110, REQ-LC-111, REQ-LC-112, REQ-LC-114, REQ-LC-115, REQ-LC-116, REQ-LC-117, REQ-LC-118, REQ-LC-121, REQ-LC-122, REQ-LC-124, REQ-LC-125, REQ-LH-023 | 26 |
| R8.8 | REQ-LA-006→REQ-LB-007, REQ-LB-001, REQ-LB-002, REQ-LB-003, REQ-LB-004, REQ-LB-005, REQ-LB-006, REQ-LB-007, REQ-LB-008, REQ-LB-010, REQ-LB-011, REQ-LB-017, REQ-LB-018, REQ-LB-019, REQ-LB-020, REQ-LB-022, REQ-LB-026 | 17 |
| R8.9 | REQ-LB-021→REQ-LB-337, REQ-LB-311, REQ-LB-312, REQ-LB-313, REQ-LB-314, REQ-LB-315, REQ-LB-316, REQ-LB-317, REQ-LB-320, REQ-LB-329, REQ-LB-330, REQ-LB-336, REQ-LB-337, REQ-LB-340, REQ-LH-021, REQ-LH-034 | 16 |
| R8.10 | REQ-LA-004, REQ-LA-007, REQ-LA-008, REQ-LA-009, REQ-LA-012→REQ-LB-131, REQ-LA-014, REQ-LA-015, REQ-LA-017, REQ-LA-113, REQ-LA-226, REQ-LB-023, REQ-LB-024→REQ-LB-107, REQ-LB-101, REQ-LB-102, REQ-LB-103, REQ-LB-104, REQ-LB-105, REQ-LB-106, REQ-LB-107, REQ-LB-108, REQ-LB-109, REQ-LB-110, REQ-LB-111, REQ-LB-112, REQ-LB-113, REQ-LB-114, REQ-LB-127, REQ-LB-130, REQ-LB-131, REQ-LB-132, REQ-LB-133, REQ-LB-134, REQ-LB-135, REQ-LB-137 | 34 |
| R8.11 | REQ-LA-016, REQ-LB-009→REQ-LB-115, REQ-LB-115, REQ-LB-116, REQ-LB-117, REQ-LB-118, REQ-LB-119, REQ-LB-120, REQ-LB-121, REQ-LB-122, REQ-LB-123, REQ-LB-124, REQ-LB-125, REQ-LB-126, REQ-LB-128, REQ-LB-138, REQ-LH-022 | 17 |
| R8.12 | REQ-LA-001, REQ-LA-013→REQ-LB-134, REQ-LA-018→REQ-LE-116, REQ-LE-002→REQ-LE-113, REQ-LE-111, REQ-LE-112, REQ-LE-113, REQ-LE-114, REQ-LE-115, REQ-LE-116, REQ-LE-117, REQ-LE-118, REQ-LE-119, REQ-LE-120, REQ-LE-121, REQ-LE-122, REQ-LE-123, REQ-LE-124, REQ-LH-044 | 19 |
| R8.13 | REQ-LB-013→REQ-LB-210, REQ-LB-210, REQ-LB-211, REQ-LB-212, REQ-LB-213, REQ-LB-214, REQ-LB-215, REQ-LB-216, REQ-LB-218, REQ-LB-219, REQ-LB-220, REQ-LB-221, REQ-LB-222, REQ-LB-239, REQ-LB-240, REQ-LB-241 | 16 |
| R8.14 | REQ-LA-003→REQ-LB-105, REQ-LA-005→REQ-LB-106, REQ-LB-136, REQ-LB-204, REQ-LB-223, REQ-LB-224, REQ-LB-227, REQ-LB-228, REQ-LB-229, REQ-LB-230, REQ-LB-234, REQ-LB-236 | 12 |
| R8.15 | REQ-LB-014→REQ-LB-243, REQ-LB-015, REQ-LB-025, REQ-LB-129, REQ-LB-201, REQ-LB-202, REQ-LB-203, REQ-LB-205, REQ-LB-206, REQ-LB-207, REQ-LB-208, REQ-LB-209, REQ-LB-238, REQ-LB-243, REQ-LB-244, REQ-LB-245, REQ-LB-248, REQ-LE-008, REQ-LE-010 | 19 |
| R8.16 | REQ-LA-101, REQ-LA-102, REQ-LA-103, REQ-LA-104, REQ-LA-105, REQ-LA-106, REQ-LA-107, REQ-LA-108, REQ-LA-109, REQ-LA-111, REQ-LA-114→REQ-LE-013, REQ-LA-115→REQ-LB-325, REQ-LA-116, REQ-LA-201, REQ-LA-202, REQ-LA-203, REQ-LA-204, REQ-LA-205, REQ-LA-206, REQ-LA-207→REQ-LB-339, REQ-LA-208, REQ-LA-209, REQ-LA-210, REQ-LA-211, REQ-LA-212, REQ-LA-213, REQ-LA-214, REQ-LA-215, REQ-LB-306, REQ-LB-307, REQ-LB-325, REQ-LB-341, REQ-LB-342, REQ-LE-013 | 34 |
| R8.17 | REQ-LA-002→REQ-LB-303, REQ-LA-110, REQ-LA-112, REQ-LA-230→REQ-LB-322, REQ-LB-012→REQ-LB-232, REQ-LB-217, REQ-LB-225→REQ-LB-303, REQ-LB-226, REQ-LB-231, REQ-LB-232, REQ-LB-233, REQ-LB-235, REQ-LB-237, REQ-LB-249, REQ-LB-250, REQ-LB-251, REQ-LB-303, REQ-LB-304, REQ-LB-322, REQ-LB-338, REQ-LB-339 | 21 |
| R8.18 | REQ-LB-246, REQ-LB-247 | 2 |
| GATE-G41 | REQ-LB-242 | 1 |
| R8.19 | REQ-LC-004→REQ-LC-206, REQ-LC-015→REQ-LC-216, REQ-LC-016→REQ-LC-255, REQ-LC-017→REQ-LC-243, REQ-LC-018, REQ-LC-019→REQ-LC-256, REQ-LC-020, REQ-LC-021, REQ-LC-022→REQ-LC-240, REQ-LC-025, REQ-LC-203, REQ-LC-204, REQ-LC-209→REQ-LE-118, REQ-LC-216, REQ-LC-217, REQ-LC-218, REQ-LC-219, REQ-LC-225, REQ-LC-231, REQ-LC-237, REQ-LC-239, REQ-LC-240, REQ-LC-241, REQ-LC-242, REQ-LC-243, REQ-LC-244, REQ-LC-245, REQ-LC-246, REQ-LC-254, REQ-LC-255, REQ-LC-256, REQ-LC-257, REQ-LC-258, REQ-LE-014 | 34 |
| R8.20 | REQ-LC-026→REQ-LC-234, REQ-LC-213, REQ-LC-220, REQ-LC-221, REQ-LC-222, REQ-LC-223, REQ-LC-224, REQ-LC-228, REQ-LC-234, REQ-LC-235, REQ-LC-236, REQ-LC-238 | 12 |
| R8.21 | REQ-LB-016→REQ-LB-332, REQ-LB-331, REQ-LB-332, REQ-LB-333, REQ-LB-334, REQ-LB-335, REQ-LE-005→REQ-LB-331, REQ-LE-007, REQ-LE-009, REQ-LE-012→REQ-LB-332 | 10 |
| GATE-G42 | REQ-LH-035 | 1 |
| R8.22 | REQ-LB-321, REQ-LB-327, REQ-LB-343 | 3 |
| GATE-G43 | REQ-LB-318 | 1 |
| R8.23 | REQ-LB-301, REQ-LB-302, REQ-LB-319, REQ-LB-324 | 4 |
| R8.24 | REQ-LC-001→REQ-LC-201, REQ-LC-002, REQ-LC-003→REQ-LC-205, REQ-LC-201, REQ-LC-202, REQ-LC-205, REQ-LC-206, REQ-LC-208, REQ-LC-210, REQ-LC-211, REQ-LC-212, REQ-LC-214→REQ-LC-201, REQ-LC-215, REQ-LC-229→REQ-LE-110, REQ-LC-233, REQ-LD-010 | 16 |
| R8.25 | REQ-LC-247, REQ-LC-248, REQ-LD-030→REQ-LD-134, REQ-LD-031→REQ-LD-133, REQ-LD-044→REQ-LD-155, REQ-LD-045, REQ-LD-134, REQ-LD-155, REQ-LE-016, REQ-LE-141 | 10 |
| R8.26 | REQ-LD-020→REQ-LD-121, REQ-LD-021→REQ-LD-122, REQ-LD-023→REQ-LD-128, REQ-LD-122, REQ-LD-128 | 5 |
| HUMAN-H22 | REQ-LH-047 | 1 |
| GATE-G44 | REQ-LH-040 | 1 |
| R8.27 | REQ-LC-024→REQ-LC-254, REQ-LC-207, REQ-LD-026→REQ-LD-129, REQ-LD-027→REQ-LD-137, REQ-LD-032, REQ-LD-042→REQ-LD-151, REQ-LD-043→REQ-LD-153, REQ-LD-129, REQ-LD-133, REQ-LD-136, REQ-LD-137, REQ-LD-138, REQ-LD-151, REQ-LD-152, REQ-LD-153, REQ-LD-154, REQ-LD-157, REQ-LD-158, REQ-LH-042 | 19 |
| R8.28 | REQ-LC-226, REQ-LC-227, REQ-LC-230→REQ-LE-107 | 3 |
| R8.29 | REQ-LD-011, REQ-LE-101, REQ-LE-102, REQ-LE-103, REQ-LE-104, REQ-LE-105, REQ-LE-106, REQ-LE-107, REQ-LE-108, REQ-LE-110, REQ-LE-128, REQ-LE-129, REQ-LE-143, REQ-LE-145 | 14 |
| R8.30 | REQ-LC-119, REQ-LH-020, REQ-LH-038, REQ-LH-039 | 4 |
| R8.31 | REQ-LC-232, REQ-LC-251, REQ-LC-252, REQ-LH-030 | 4 |
| HUMAN-H23 | — (none as primary) | 0 |
| R8.32 | REQ-LC-249→REQ-LE-125, REQ-LE-003, REQ-LE-125, REQ-LE-126, REQ-LE-127, REQ-LE-130, REQ-LE-131, REQ-LE-132, REQ-LE-133, REQ-LE-136, REQ-LH-019, REQ-LH-029, REQ-LH-045 | 13 |
| HUMAN-H24 | REQ-LE-109 | 1 |
| GATE-G45 | REQ-LC-250, REQ-LE-134, REQ-LE-135, REQ-LE-139, REQ-LH-016 | 5 |
| HUMAN-H25 | REQ-LE-137, REQ-LE-142, REQ-LE-144 | 3 |
| R8.33 | REQ-LE-140, REQ-LE-146, REQ-LE-147, REQ-LH-017, REQ-LH-031 | 5 |
| R8.34 | REQ-LA-218, REQ-LA-219, REQ-LA-222, REQ-LA-223, REQ-LA-228 | 5 |
| R8.35 | REQ-LA-216, REQ-LA-217, REQ-LA-220, REQ-LA-221, REQ-LA-224, REQ-LB-308, REQ-LB-309 | 7 |
| HUMAN-H26 | — (none as primary) | 0 |
| GATE-G46 | REQ-LA-225, REQ-LH-013 | 2 |
| R8.36 | REQ-LH-043 | 1 |
| HUMAN-H27 | — (none as primary) | 0 |
| R8.37 | REQ-LA-227, REQ-LA-229 | 2 |
| GATE-G47 | REQ-LB-323 | 1 |
| R8.38 | — (none as primary) | 0 |
| HUMAN-H28 | REQ-LH-015 | 1 |
| CAP8.1 | REQ-LH-008, REQ-LH-009, REQ-LH-025, REQ-LH-028, REQ-LH-033, REQ-LH-048 | 6 |
| CAP8.2 | REQ-LH-014, REQ-LH-037 | 2 |
| GATE-G48 | REQ-LH-018 | 1 |
| DOC8.1 | — (none as primary) | 0 |

## Spec amendments applied
(none — the spec is ratified v1.0-rc2, gate-passed PASS 7/7; amend via the protocol above.)

- 2026-10-06 · §7.1 (`run` verb row §2.2, `Exit classes` row §2.5, `ResultRecord` row §3; R-2.11.1) · before: `result.exit_class` authoritative, no detach member declared (`detached:"parked"` a build interim) · after: `ResultRecord` declares `detached?: "parked"` — a parked detach answers `ok` + `detached:"parked"`, the run stays live/resumable, opens no turn, takes no `ExitClass` row; closed `ExitClass` sum unchanged · approver: operator tick (SPEC_RECONCILIATION_PLAN A-1) · ADR-0331 D2
- 2026-10-06 · §7.1 `[[DEFERRED ADR-0214: OQ-388]]` marker + AC-R-2.11.2-13, §5a AC-R-2.2.1-16 (R-2.2.1/R-2.11.2) · before: bound's shape stated without a value · after: dated S4.13 measurement note — `by_event_id`/`by_class`/`ir_index` incremental at append, every other projection a shared-fold rebuild, 100-of-10⁵ filtered `read` ≈15 ms (`ac_r_2_2_1_16_latency_1e5_fixture`, CI-enforced); bound value + policy ratification remains WS-B1/K2's · approver: operator tick (A-2) · ADR-0331 D4 (measurement ADR-0305 D1)
- 2026-10-06 · spec Appendix B header prose · before: appendix indexes only the pre-build ratified set ADR-0001…ADR-0216 · after: appended paragraph indexing the build-phase set ADR-0217–ADR-0330 (`docs/adr/` + generated `docs/adr/README.md`) by reference, Sections column n/a · approver: operator tick (A-3) · ADR-0331 D5
- 2026-10-22 · §7.1/§7.2 + §05d/§03/§05c (OQ-383, OQ-384, OQ-389, OQ-394/OQ-068, OQ-218; R-2.12.4) · before: `[[DEFERRED ADR-0210: …]]` markers and the `<hh-prefix>`/`<hh-hir-uri>`/`hh/hir`/`_meta.hh` interim spellings · after: the adopted records — `hharness` umbrella + `hharness-<component>`; `<hh-prefix>` = `hharness` (`hharness/hir`, `hharness/account`; carried `hharness/semantic_id`,`hharness/version_id`,`hharness/authority`,`hharness/provenance_ref`); `_hh/` methods; `hh://` scheme; A2A `AgentExtension.uri` = `https://github.com/SteveVitali/HarnessHarness/a2a/hir`; binaries `hh`/`hh-kernel`/`hh-helper` + flat Lab nouns + precedent-style flags; `ExitClass::code()` numerals `ok`=0 + the BSD-sysexits band 64–73 (success-with-veto distinct only on request); the ADR-0301 D8 token-delivery set · approver: GATE-G7 "Adopt all" (GATE DECISIONS `### Round 4`, 2026-10-22) · ADR-0210 amendment log
- 2026-10-22 · §05g (OQ-162) · before: `[[DEFERRED ADR-0210: OQ-162 — signing infrastructure and trust-root custody …]]` · after: the custody rule — key-based `accepted_signers` + keyless trusted-publishing class; maintainer-held roots under the L4.2 policy; two-key rotation bridge on the ADR-0036 D4 checkpoint; registry self-signs `hh/` `NameHistoryEntry` rows · approver: GATE-G7 "Adopt all" · ADR-0210 amendment log
- 2026-10-22 · §05a (OQ-173) · before: "Durations and legal hold are OQ-173 (WS-L6)." · after: `RetentionPolicy` MUST-data — audit envelopes indefinite; experiment-ledger envelopes below audit envelopes and above ordinary rows; `legal_hold` set/clear only at `authority ≥ principal`; every gc path incl. the lab-wide record refuses `Refused{gc = legal_hold}` (the gc-enforcement code arm rides R4.15c) · approver: GATE-G7 "Adopt all" · ADR-0068 R2 authorization row + ADR-0210 amendment log
- 2026-10-22 · §08 (OQ-093, OQ-411, OQ-463) · before: "governance is C1 (OQ-093)", the `[[DEFERRED ADR-0210 (OQ-411)]]` and `[[DEFERRED ADR-0211 (D-3; OQ-463)]]` markers · after: `hh/` publication by the instrument release process only + `max_age` 90 days + superseded-`version_id` retirement + USD/provider-unit rows; `ContractVersionPolicy` sunset ≥ 2 minor cycles per kind (schema/dialect ≥ 4) with `authority_cap` narrowing; `ext.effects.external_irreversible` stays registered `ext.*` (consumer count = 1) · approver: GATE-G7 "Adopt all" · ADR-0210 amendment log + ADR-0372
- 2026-10-22 · §05h + §11.6 (OQ-445) · before: `params{evidence_max_age}` unset; "Post-Phase-5 ownership … is open (OQ-445)" · after: `evidence_max_age` = one model generation (the register-header field — not `DebtPolicy.evidence_max_age`, 180 d, OQ-441/R4.15b); revalidation owner = the maintainer per the L4.2 maintainer policy (the policy document rides 164q); a refuted `provisional` source flags `expiring`, never auto-reopens · approver: GATE-G7 "Adopt all" · ADR-0210 amendment log + the `spec-debt.md` register header
- 2026-10-22 · §11.3/§11.4 + §05i (D-1…D-6, OQ-461, OQ-462; R-2.12.6) · before: the ADR-0211 deferral set table + §11.4.2 interim cells · after: dated descope notes — the six entry tests evaluated verbatim at R4.10 all FAIL; D-1…D-6 + OQ-462 descoped at launch with the re-entry tests preserved verbatim in ADR-0372; OQ-461's interim ratified verbatim as the answer · approver: GATE-G7 "Adopt all" · ADR-0372 + ADR-0211 amendment log
- 2026-10-22 · CANONICAL front matter · before: the status line named amendments A-1–A-3 as the latest · after: names amendments R4.15a as applied · approver: GATE-G7 "Adopt all" · ADR-0210 amendment log + ADR-0372
- 2026-10-22 · §7.1 OQ-468 marker placement clause + §7.4 Groups S/W/R tables (CF-488; R-2.11.4) · before: `list_leases`/`revoke_lease`/`grant` named in Group W, `archive` in Group S (the ADR-0216 interim's pre-landing placement) · after: the landed grouping — `amend` in Group W; `list_leases` added to Group R; `archive`/`grant`/`revoke_lease` added to Group S (staged `Refused{stage_pending}`); the marker's interim quote conformed in place · approver: GATE-G7 "Adopt all" · ADR-0216 amendment log + `crates/hh-embed-schema/src/ops.rs:485-493, 825-827, 866-880`
- 2026-10-22 · CANONICAL front matter · before: the status line named amendments R4.15a as the latest · after: names amendments R4.15b as applied · approver: GATE-G7 "Adopt all" · ADR-0216 amendment log
- 2026-10-22 · §7.4 `HookInvocation`/`HookResult` record row (C-26; R-2.11.4) · before: `{hook_point: DecisionPoint, …}` — wrong-typed (hook points are not `DecisionPoint` values) · after: `{hook_point: HookSite, …}` — the closed hook-site kind `{before_turn, before_model_call, before_tool, after_tool, before_compaction, before_run_end, on_recovery}`, never a `DecisionPoint` member · approver: GATE-G7 "Adopt all" · ADR-0215 amendment log (BL-38 conform; READINESS §10 minor C-26)
- 2026-10-22 · §4.4 second table + §4.3 (iii) convention + §4.4 verification statement + §9.6 Stage-5 row + §9.8 (DAG-12; `R-2.8.4²`, `R-2.12.2²`) · before: `C2 · —` unstaged stage cells; both nodes absent from the ladder "until a stage note is ratified" and excluded from the stage check · after: `C2 · S5` per the ADR-0374 stage note (`component_model` stays bound to ADR-0050 trigger 3, OQ-410); §9.6's Stage-5 slice list names both slices; both take part in the stage check · approver: GATE-G7 "Adopt all" · ADR-0374
- 2026-10-22 · §1.1 (TR-07/TR2-04) · before: "(ADR-0003 decision 1)" and "(ADR-0003 decision 4)" · after: cite-by-quote — the thesis sentence quoted from ADR-0003's first decision bullet; "opinionated and minimal"/no-third-party-loops quoted from its fourth, "instrument validity" cited to ADR-0003's (c)(i) and "event-sourced" to ADR-0005's "The run ledger (WS-B1) is native and typed" · approver: GATE-G7 "Adopt all" · ADR-0215 amendment log (READINESS §10 minors TR-07/TR2-04)
- 2026-10-22 · §1.4 (TR2-04) · before: "(ADR-0010 decision 3; …)" · after: cite-by-quote — the C0/Stage-1 class-aware prerequisites bullet quoted verbatim from ADR-0010 · approver: GATE-G7 "Adopt all" · ADR-0215 amendment log
- 2026-10-22 · §1.5 (TR2-04) · before: "(WS-A1 §6.3; ADR-0003 decision 3)" · after: cite-by-quote — the `precedent | renamed | novel` annotation bullet quoted verbatim from ADR-0003 · approver: GATE-G7 "Adopt all" · ADR-0215 amendment log
- 2026-10-22 · §5b.1/§5b.3/§5b.4 + §5e ×5 + §5h.1 + §7.4 dependency paragraphs (r2 C-12; ten wildcard `R-2.n.x` plane shorthands) · before: `R-2.1.x`, `R-2.3.x`, `R-2.4.x` ×3, `R-2.6.x`, `R-2.7.x` ×3, `R-2.8.x` ×3, `R-2.9.x` ×4, `R-2.10.x` ×3, `R-2.11.x` ×2 (21 wildcards in ten paragraphs) · after: each expanded to its exact R-id list from the owning sections (e.g. `R-2.9.x` → `R-2.9.8`/`R-2.9.7`, `R-2.11.x` → `R-2.11.1/R-2.11.4`, `R-2.10.x` → `R-2.10.3`/`R-2.10.4`) · approver: GATE-G7 "Adopt all" · ADR-0215 amendment log
- 2026-10-22 · §3.2.8 (r2 C-16; R-2.1.3) · before: `probe_profile(profile, model_adapter)` (×2) and `ConformanceRecord{profile_version, declaration_field, declared, probed, verdict, probe_run_id}` · after: `probe_profile(profile, gateway, budget)` and `ConformanceRecord{profile_version, capability, declared, probed, verdict ∈ {SUPPORTED, UNSUPPORTED, PARTIAL, NOT_APPLICABLE, UNKNOWN, SKIPPED, DRIFT}, probe_run_id}` — matching §5b.3 and the landed profile-side record (`crates/hh-compiler/src/profile_test.rs`); the hosted `ConformanceRecord` of `crates/hh-registry/src/records.rs` is the distinct `subject_kind: participant` record the minor's basis names · approver: GATE-G7 "Adopt all" · ADR-0215 amendment log
- 2026-10-22 · §1.4 + §3.0 (E2-05) · before: "ADR-0208 §5" / "ADR-0208 §4" · after: "ADR-0208 §C" (the evidence-bearing evolution loop) / "ADR-0208 §B" (the control seam) — verified against ADR-0208's §A–§F · approver: GATE-G7 "Adopt all" · ADR-0215 amendment log
- 2026-10-22 · §2.11 AC-A2-2 row (E2-11) · before: "every symbol used elsewhere (κ, B, β, Δ, Ψ, θ, M, J) resolves to §2" · after: "(θ, M, E, D, B, κ, β, Δ, 𝒟, Ψ, J, π_M, π_system)" — the declared spellings of §2's symbol-resolution row · approver: GATE-G7 "Adopt all" · ADR-0215 amendment log
- 2026-10-22 · §9.0 conventions table (DAG-10) · before: no grammar row for "(Stage-N rules)" tags · after: a conventions row recording the content-vs-node convention verbatim — a parenthesised tag annotates *rule content* landing at stage N while the item proper lands at its §4.4 node's stage · approver: GATE-G7 "Adopt all" · ADR-0215 amendment log
- 2026-10-22 · CANONICAL front matter · before: the status line named amendments R4.15b as the latest · after: names amendments R4.15b2 as applied · approver: GATE-G7 "Adopt all" · ADR-0215 amendment log + ADR-0373/ADR-0374
- 2026-10-22 · §3.3.5 `AssemblyDiagnostic.stage` closed set + §06 `AssemblyDiagnostic` row (CF-492; R-2.1.4) · before: `stage ∈ {desugar, compose, resolve, validate:1..7, link, lower, instantiate, resume}` — no `seal` spelling, so the stage-5 seal self-check's `C-SEAL-1` could only borrow `validate:6b` · after: `seal` minted in the closed set; the producing check reports `stage: "seal"` · approver: GATE-G7 "Adopt all" · `docs/build/planning/round4-bl30-adjudication-briefs.md` (CF-492) + `crates/hh-assembly/src/diagnostics.rs` `Stage::Seal`
- 2026-10-22 · §7.1 `[[DEFERRED ADR-0216: OQ-468]]` marker + §7.4 `amend`/`list_leases`/`archive`/`grant`/`revoke_lease` rows (OQ-468; R-2.11.1, R-2.11.4) · before: the five ops `experimental`-tier carrying `AssumptionDebtRecord{removal_test: promoted_to_stable | zero_uses}`, gated `ExperimentalRequired` · after: `stable` tier in the CF-488-adopted grouping — `amend` W, `list_leases` R, `archive`/`grant`/`revoke_lease` S (staged `Refused{stage_pending}`); marker flipped `[[ANSWERED OQ-468]]`; the frozen error sums publish the named refusals · approver: GATE-G7 "Adopt all" · ADR-0176/0177/0216 amendment logs + `crates/hh-embed-schema/src/ops.rs`
- 2026-10-22 · CANONICAL front matter · before: the status line named amendments R4.15b2 as the latest · after: names amendments R4.15c as applied · approver: GATE-G7 "Adopt all" · CF-492/OQ-468 conforms above
- 2026-11-07 · experiments spec §10.6 (decomposition handoff) · before: "First-cut size ≈ 100–110 rows, of which about 85–90 are implement-spec rows"; "`tail = full` per round"; pre-split RECIPE (a/b) · after: Round 6 = 74 rows / 49 implement-spec rows; tail = minimal + a reconciliation capstone (CAP6.1, CAP6.2, CAP6.3, GATE-G32 accept, DOC6.1); RECIPE merged with B3's seam kept as an in-row stage boundary (accepted deviation listed at GATE-G20) · approver: the operator, planning conversation 2026-11-07 — "~45 tickets (Recommended)", "3-run tail (Recommended)", then "Split into 4-run tail (Recommended)" · no ADR (process sizing, no design change); dated note appended to the spec §10.6
- 2026-11-10 · canonical §5e.1 Parameters + `react/minimal` variant (`spec/sections/05e-control-orchestration.md` ~l.59/~l.71 + the inline copies `spec/CANONICAL_SPEC.md` ~l.3894/~l.3906; R-2.6.1) · before: `stop_rule ∈ {no_action, submit, either}` and `react/minimal`'s `stop_rule = submit` (a marker with no declared literal home — G10) · after: `stop_rule ∈ {no_action, submit{marker, line, require_returncode}, either}` — `submit{marker, line, require_returncode}` detected by the dispatch gate on the settled raw output (`marker` a declared `Text` leaf at `authority = definition`, `line ∈ {first}`, `require_returncode` the settled `returncode` integer; the marker literal is harness data, never a kernel constant); `react/minimal`'s spelling gains `submit{marker: <the variant's declared Text leaf>, line: first, require_returncode: 0}` with detection semantics unchanged; the bare `submit` spelling stays the shorthand · approver: GATE-G24 — "yes, authorized, proceed" (verbatim 2026-11-10, GATE DECISIONS row, `docs/build/LEDGER.md`; readout `docs/build/readouts/GATE-G24.md`) · applied verbatim from `docs/build/planning/2026-11-10_ar-24-amendment-draft.md` (sha256 `3168f50898d6d4448b5dd6f8533de3c81e256fdfe5f84aff513f31061de138bb`) by R6.38 Stage 1 · CANONICAL front matter status line notes the application

- 2026-11-16 · experiments spec §10.5 register row **A1** — non-evidence `smoke` window class ($0 model; gate-envelope compute; in-window code changes on the smoke branch under R-10's rebuild rules; results labelled "non-evidence smoke (internal; never re-proof evidence)", never `hh-reproof-packet/1`/`hh-reproof-register/1`, never re-proof or parity evidence; evidence windows unchanged) · pointer: §10.5 "First-pass intervention amendments" row A1 · approver: operator rulings R-3 (amended) + R-10 (verbatim, interactive, 2026-11-15 — LEDGER `## GATE DECISIONS` `intervention-2026-11-15`) · ADR-0443
- 2026-11-16 · experiments spec §10.5 register row **A2** — compute accounting · before: FP-9/REQ-XH-110/REQ-XH-118/REQ-XH-126(b)/CAP6.2/X-02 — compute ≤ $20 as Σ of declared ceilings, completed unbilled windows at ceilings, total ≤ $100 · after: compute ≤ $30; completed windows at HUMAN-H18 billed figures where present else recorded `cost_lib` estimates (PHASE_SPEND), never ceilings; authorized-but-unrun at ceilings; model ≤ $70; $10 reserve; total ≤ $110; the ≈ $38.38 Σ-exceed history superseded, never erased · approver: operator ruling R-5 (amended) (verbatim, interactive, 2026-11-15 — LEDGER `## GATE DECISIONS` `intervention-2026-11-15`) · ADR-0444
- 2026-11-16 · experiments spec §10.5 register row **A3** — PROV readout content + the post-Wc9 stop rule · before: repair/re-proof PROV readouts offered `run | not_run` only · after: every repair/re-proof PROV readout lists the re-scope ladder (`re-scope{harden-again}` / `re-scope{exclude-and-replace}` / `re-scope{end-first-pass-early}`) and carries the prediction-track table; Wc9's early-inspection checkpoint preauthorized as GATE-G28j records it; post-Wc9 a `machinery{…}`/`verifier_unavailable:*` outcome stops the line — no Wc10 drafted · approver: operator ruling R-8 (verbatim, interactive, 2026-11-15 — LEDGER `## GATE DECISIONS` `intervention-2026-11-15`) · ADR-0445
- 2026-11-16 · experiments spec §10.5 register row **A4** — conditional epoch-4 · pointer: §10.5 row A4 — authority to mint an epoch-4 freeze under `protocol_id fp-w1-q-x55` iff R6.45k's `scan_hosts_in_text` check confirms a derivation gap (verify-phase additions only, REQ-XB-116/X-06); else the `allowlist_gap{download.pytorch.org}` exclusion stands (S-3) · approver: operator ruling R-6 (verbatim, interactive, 2026-11-15 — LEDGER `## GATE DECISIONS` `intervention-2026-11-15`) · ADR-0446
- 2026-11-16 · experiments spec §10.5 register row **A5** — classification · before: `allowlist_gap{unknown}` admitted on H-allow < R/R with `denied_hosts: []` · after: `allowlist_gap` requires a non-empty `denied_hosts`; H-allow < R/R with empty `denied_hosts` is `machinery{h_allow}` — repaired, never excluded; Wc4–Wc8 member verdicts re-fold as an appended dated re-classification record · approver: operator ruling R-7 (verbatim, interactive, 2026-11-15 — LEDGER `## GATE DECISIONS` `intervention-2026-11-15`) · ADR-0447
- 2026-11-16 · experiments spec §10.5 register row **A6** — H-surface fidelity correction (D15/D17) · pointer: §10.5 row A6 — agent/verifier deadlines derive from each task's `task.toml` exactly as the pinned Harbor version (`cfg.*_deadline_ms` fallbacks only); a lapsed exec's own in-cell process tree is terminated, confirmed dead, before any further attempt or copy-out; implements §3.8's existing "same verification semantics" — not a method change · approver: the intervention rulings' authority under R-2's insert (diagnosis D15/D17 — CONFIRMED; insert spec §1 A6) · ADR-0448
- 2026-11-16 · experiments spec §10.5 register row **A7** — harvest footprint · before: raw run trees committed per window · after: from Wc9 on, commits carry harvest summaries, digests and the small evidence excerpts a verdict cites (incl. R-11's `run-root/verifier-first-errors.txt`); raw trees stay on the controller and in the private archive upload; a REQ-XB-220 conflict keeps current behavior and surfaces · approver: operator ruling R-9 (+R-11) (verbatim, interactive, 2026-11-15 — LEDGER `## GATE DECISIONS` `intervention-2026-11-15`) · ADR-0449
- 2026-12-01 · Appendix F **F-13** relocation (no section) · `docs/1_harness_engineering_frontier_report.md` → `docs/program/founding/1_harness_engineering_frontier_report.md`, bytes unchanged (107,371 bytes), mode frozen, sha256 `353bc2daf1196bc13735d2081ea1da81b6c2f42c9ba1ab938329b3eaf8566510`; link-faithful permalink `844f199d` · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0460 + `docs/program/relocations.jsonl` + the generated stub (R8.7)
- 2026-12-01 · Appendix F **F-14** relocation (no section) · `docs/2_Harness_Engineering_Genealogy_Anatomy_2026_Frontier_v2.md` → `docs/program/founding/2_Harness_Engineering_Genealogy_Anatomy_2026_Frontier_v2.md`, bytes unchanged (200,967 bytes), mode frozen, sha256 `cec0bafee88c99a6134162b1b87ba344e235642ae7cbd22c06dedf6289cd6ff5`; link-faithful permalink `844f199d` · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0460 + `docs/program/relocations.jsonl` + the generated stub (R8.7)
- 2026-12-01 · Appendix F **F-15** relocation (no section) · `docs/3_MetaHarness_Meta_Plan_and_Research_Ledger.md` → `docs/program/founding/3_MetaHarness_Meta_Plan_and_Research_Ledger.md`, bytes unchanged (56,626 bytes), mode frozen, sha256 `aad3583fb71884a538c27a09454c1687e02e95d60087dedab9f780eb24e1b1cd`; link-faithful permalink `844f199d` · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0460 + `docs/program/relocations.jsonl` + the generated stub (R8.7)
- 2026-12-01 · Appendix F **F-16** relocation (no section) · `docs/brief.md` → `docs/program/evidence-adoption/brief.md`, bytes unchanged (15,969 bytes), mode frozen, sha256 `fbc2daa2ce3078f57d36b772dfc4293d81408b93794201a0a819fd69766d04e8`; link-faithful permalink `844f199d` · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0460 + `docs/program/relocations.jsonl` + the generated stub (R8.7)
- 2026-12-01 · Appendix F **F-17** relocation (no section) · `docs/research-ledger.md` → `docs/program/evidence-adoption/research-ledger.md`, bytes unchanged (71,623 bytes), mode frozen, sha256 `796421dc1385db5fcf24f1c0d47b02d2bff72250e9f1a912ed5d3a4e8a9e8f1a`; link-faithful permalink `844f199d` · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0460 + `docs/program/relocations.jsonl` + the generated stub (R8.7)
- 2026-12-01 · Appendix F **F-18** relocation (no section) · `docs/OUTLINE_TRACE.md` → `docs/program/evidence-adoption/OUTLINE_TRACE.md`, bytes unchanged (27,718 bytes), mode frozen, sha256 `55c451b6b3e951477254f85d0316d1ba597cad0d8fae73ce849bb0375e7e82e1`; link-faithful permalink `844f199d` · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0460 + `docs/program/relocations.jsonl` + the generated stub (R8.7)
- 2026-12-01 · Appendix F **F-19** relocation (no section) · `docs/evidence-and-adoption-spec.md` → `docs/program/evidence-adoption/evidence-and-adoption-spec.md`, bytes unchanged (229,074 bytes), mode frozen, sha256 `8f540171dd38711ad563459d1721277b84100b66a207379668f0efe6db8b208f`; link-faithful permalink `844f199d` · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0460 + `docs/program/relocations.jsonl` + the generated stub (R8.7)
- 2026-12-01 · Appendix F **F-20** relocation (no section) · `docs/decomposition-prompt.md` → `docs/program/evidence-adoption/decomposition-prompt.md`, bytes unchanged (17,779 bytes), mode frozen, sha256 `bbfb72b22c1dee80924ec40562605c9d57238b1ea4a61c6dc6a53692143725ca`; link-faithful permalink `844f199d` · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0460 + `docs/program/relocations.jsonl` + the generated stub (R8.7)
- 2026-12-01 · Appendix F **F-21** relocation (no section) · `docs/spec-ratification-review.md` → `docs/program/evidence-adoption/spec-ratification-review.md`, bytes unchanged (7,161 bytes), mode historical, sha256 `37604b3913b5f7c257d7fb6bbdc4fb6744756744801696de2dd55310c4543e99`; link-faithful permalink `844f199d` · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0460 + `docs/program/relocations.jsonl` + the generated stub (R8.7)
- 2026-12-01 · Appendix F **F-22** relocation (no section) · `docs/protocol-resource-review.md` → `docs/program/evidence-adoption/protocol-resource-review.md`, bytes unchanged (13,350 bytes), mode historical, sha256 `e57f805a002e3623c6ca07b898b5895cebaf3650c44f8e4378201b1ca0dccc92`; link-faithful permalink `844f199d` · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0460 + `docs/program/relocations.jsonl` + the generated stub (R8.7)
- 2026-12-01 · Appendix F **F-23** relocation (no section) · `docs/experiments-brief.md` → `docs/program/experiments/experiments-brief.md`, bytes unchanged (15,977 bytes), mode frozen, sha256 `3882b2112f084e96bbdb86e6f00091bac885c192676213e772e906bafd5f9b06`; link-faithful permalink `844f199d` · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0460 + `docs/program/relocations.jsonl` + the generated stub (R8.7)
- 2026-12-01 · Appendix F **F-24** relocation (no section) · `docs/experiments-spec.md` → `docs/program/experiments/experiments-spec.md`, bytes unchanged (456,139 bytes), mode frozen, sha256 `1879824c5fe556424ed01b083bd4edb8853f41a7c0db1cd68c6cd7f1ed62aebd`; link-faithful permalink `844f199d` · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0460 + `docs/program/relocations.jsonl` + the generated stub (R8.7)
- 2026-12-01 · Appendix F **F-25** relocation (no section) · `docs/experiments-research-ledger.md` → `docs/program/experiments/experiments-research-ledger.md`, bytes unchanged (50,729 bytes), mode frozen, sha256 `a79ed088fe1153c6261a6e39b894637c782c3bbf8a5f572acebc4a60ae3dfda8`; link-faithful permalink `844f199d` · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0460 + `docs/program/relocations.jsonl` + the generated stub (R8.7)
- 2026-12-01 · Appendix F **F-26** relocation (no section) · `docs/experiments-OUTLINE_TRACE.md` → `docs/program/experiments/experiments-OUTLINE_TRACE.md`, bytes unchanged (4,659 bytes), mode frozen, sha256 `210adebfda872db3bc5512eee556232069074735aca3e46a67689921f0ea0547`; link-faithful permalink `844f199d` · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0460 + `docs/program/relocations.jsonl` + the generated stub (R8.7)
- 2026-12-01 · Appendix F **F-27** relocation (no section) · `docs/experiments-decomposition-prompt.md` → `docs/program/experiments/experiments-decomposition-prompt.md`, bytes unchanged (5,925 bytes), mode frozen, sha256 `fd7fe273d559ec1eef544d812b57e2ee6352e80c8651fc32644a64299e1edfa5`; link-faithful permalink `844f199d` · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0460 + `docs/program/relocations.jsonl` + the generated stub (R8.7)
- 2026-12-01 · Appendix F **F-01** · REQ-XF-114 (experiments §9.2, URL map) · pointer: experiments spec, the named requirement · after: adds `/external/`, `/how-to-read/`, `/glossary/`, `/404.html` and the `external`/`spend` unit pages (REQ-LB-201, REQ-LB-311; C-01; note 47 F15 `/glossary/`) (Appendix F verbatim) · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0462 decisions 1 and 8 (R8.9; AR-06, projected ADR-0461)
- 2026-12-01 · Appendix F **F-02** · REQ-XF-129 (§9.6) · pointer: experiments spec, the named requirement · after: "phase" includes the publication units `external` and `spend` (REQ-LB-311; Q-L20) (Appendix F verbatim) · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0462 decisions 1 and 7 (R8.9)
- 2026-12-01 · Appendix F **F-03** · REQ-XC-014 (§6.11) · pointer: experiments spec, the named requirement · after: the External reference page presents HF figures as labelled external context, never a replication target or an HH result (REQ-LA-012, REQ-LB-131; note 43 OQ-3) (Appendix F verbatim) · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0462 decisions 7 and 8 (R8.9)
- 2026-12-01 · Appendix F **F-04** · REQ-XF-009 / REQ-XF-132 (§9.5, §9.2) — one interpretation line · pointer: experiments spec, the named requirement · after: declared outbound `reference_links` are not fetch origins; `dataset_origins` stays empty (REQ-LB-021, REQ-LB-337; Q-L21) (Appendix F verbatim) · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0462 decision 9 (R8.9)
- 2026-12-01 · Appendix F **F-05** · REQ-XF-116 (§9.2) · pointer: experiments spec, the named requirement · after: header labels are carried by one "Scope & caveats" disclosure, label-once, with the evidence class in the summary (REQ-LB-009, REQ-LB-115…119; Q-L33) (Appendix F verbatim) · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0463 decision 5 (R8.10; AR-07, projected ADR-0462; the disclosure lands in R8.11)
- 2026-12-01 · Appendix F **F-06** · REQ-XF-118 (§9.3) · pointer: experiments spec, the named requirement · after: the closed derivation list becomes D-1…D-13 (D-9 relative change; D-10…D-13 text transforms; integer-exact D-2 functions) (REQ-LB-024, REQ-LB-104, REQ-LB-107, REQ-LB-108) (Appendix F verbatim) · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0463 decision 2 (R8.10)
- 2026-12-01 · Appendix F **F-07** · REQ-XF-121 (§9.3) · pointer: experiments spec, the named requirement · after: extended: text-span compare with registered transforms, plus sentence recomputation — a strengthening (REQ-LB-019, REQ-LB-109, REQ-LB-122) (Appendix F verbatim) · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0463 decisions 6 and 8 (R8.10)
- 2026-12-01 · Appendix F **F-08** · REQ-XF-134 (§9.4) · pointer: experiments spec, the named requirement · after: the lexicon gains `plain_banned` and `class_words`, and the curated `docs_banned` list over the reader set (decided by ADR-0462; created by R8.19, REQ-LC-240; RV-25); `check-position.sh` behaviour unchanged; existing lists not amended (REQ-LB-110, REQ-LC-240; Q-L9, Q-L47) (Appendix F verbatim; "ADR-0462" there is AR-07's projected number) · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0463 decision 9 (R8.10)
- 2026-12-01 · Appendix F **F-09** · REQ-XF-135 (§9.4) · pointer: experiments spec, the named requirement · after: legs 15 → 18 plus `verbatim88`; the mutation battery extends beyond (w) (REQ-LB-128, REQ-LB-138) (Appendix F verbatim) · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0463 decision 8 (R8.10: leg 16 `sentences` + `verbatim88`; legs 17–18 `labels-once`/`gloss` land in R8.11)
- 2026-12-01 · Appendix F **F-10** · REQ-XD-222 (§8.8) · pointer: experiments spec, the named requirement · after: a plain restatement is permitted adjacent to, never replacing, the two-statement form (REQ-LB-121; note 47 F12) (Appendix F verbatim) · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0463 decision 6 (R8.10)
- 2026-12-07 · §3.3 **REQ-LB-238** · before: "`/how-to-read/` SHALL contain the F16 annotated specimen (fixture-labelled), …" (and note 48 F16 item 2 with its provenance-exclusion line) · after: an annotated specimen drawn from a figure of a published record, cited like any other published value (a typed absence while its phase is not live); REQ-XF-142 unchanged · approver: operator, GATE DECISIONS 2026-12-03T17:27:22Z ("Real published figure (Recommended)") · ADR-0476 (R8.21c; supersedes ADR-0468 decision 6 / ADR-0469 decision 1 for the specimen)
- 2026-12-07 · Appendix B.1 **CL-20, CL-21, CL-22, CL-23** (amendment-line CL rows; `docs/launch-spec.md` bytes unchanged, REQ-LH-024) · before: B.1 holds CL-01…CL-19, none of which binds the dated P4-C record text in the results index's GATE-G38 history region · after: four rows read verbatim from `docs/build/reports/2026-11-26-fp-p4c-confirmation.json` — CL-20 its §8.8 confirmatory statement, CL-21 its §8.8 exploratory statement, CL-22 its slot counts (resolved, planned, unresolved per arm), CL-23 its descriptive per-arm cost totals; reader surface only, no template, stated only as that dated record · may state Y-label · approver: operator, GATE DECISIONS 2026-12-07T08:50:24Z ("Amendment-line CL rows (Recommended)") · ADR-0477 (R8.21d; `scripts/claims/register.py` derives these rows from this line)
- 2026-12-09 · Appendix F **F-28** relocation (no section) · `docs/launch-brief.md` → `docs/program/launch/launch-brief.md`, bytes unchanged (60,788 bytes), mode frozen, sha256 `4e9cca9baf07298c88a064355f174e9fe74eccd8fecd9866dbc7cdb4851619b4`; link-faithful permalink `d015888a` · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0460 + `docs/program/relocations.jsonl` + the generated stub (R8.30)
- 2026-12-09 · Appendix F **F-29** relocation (no section) · `docs/launch-research-ledger.md` → `docs/program/launch/launch-research-ledger.md`, bytes unchanged (49,382 bytes), mode frozen, sha256 `cd5910fac3e660c0ac115f4a2b9a205d1806f81efb9df0216ccba134c6baee16`; link-faithful permalink `d015888a` · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0460 + `docs/program/relocations.jsonl` + the generated stub (R8.30)
- 2026-12-09 · Appendix F **F-30** relocation (no section) · `docs/launch-OUTLINE_TRACE.md` → `docs/program/launch/launch-OUTLINE_TRACE.md`, bytes unchanged (4,995 bytes), mode frozen, sha256 `89be9f8d90944d171c13073314640920ac7738d181074a8a147335cbcbf912d4`; link-faithful permalink `d015888a` · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0460 + `docs/program/relocations.jsonl` + the generated stub (R8.30)
- 2026-12-09 · Appendix F **F-31** relocation (no section) · `docs/launch-spec.md` → `docs/program/launch/launch-spec.md`, bytes unchanged (593,034 bytes), mode frozen, sha256 `326d89f3c24b6323a3a7bfe273768d9dc4320532aa6b5efc87e653b89bf10565`; link-faithful permalink `d015888a` · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0460 + `docs/program/relocations.jsonl` + the generated stub (R8.30)
- 2026-12-09 · Appendix F **F-32** relocation (no section) · `docs/launch-decomposition-prompt.md` → `docs/program/launch/launch-decomposition-prompt.md`, bytes unchanged (6,637 bytes), mode frozen, sha256 `98376fe79180e4f502167fbd0836b01aa29744f1f06304e0ed2a34c938bedf01`; link-faithful permalink `d015888a` · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0460 + `docs/program/relocations.jsonl` + the generated stub (R8.30)
- 2026-12-16 · Appendix F **F-11** · REQ-XB-116 (§3.5) + §3.5 later-pass posture pointer · pointer: experiments spec, the named requirement · after: a new allowlist epoch "open minus answer keys" for GAP-DX1 arm B: permanent denies kept, `non_public_destinations: deny`, verify layer unchanged (REQ-LA-218; Q-L10) (Appendix F verbatim) · approver: operator — O3 ratification (NQ-1 "Ratification approves all", Q-L74); re-listed in GATE-G40's readout · ADR-0498 (R8.34; expected there as "ADR-0463")

- 2026-12-16T07:19:36Z · §2.4 (REQ-LA-223, its closed list of stop causes) · before: budget, compute ceiling/dead-man, infrastructure, integrity and calendar · after: also a cost proxy that halts itself, which stops the whole window typed `withheld{infra}` (cause `proxy_stopped`), as R8.34 built it; after an arm-B integrity stop arm A continues, as the frozen protocol already reads · approver: operator, LEDGER GATE DECISIONS 2026-12-16T05:54:23Z, row "GAP-DX1 stop rules (ADR-0498 decisions 8 and 9)" ("Confirm both as built (Recommended)") · ADR-0500 decision 10 (R8.35); the GAP-DX1 pre-registration freezes both rules

## Decomposition decisions
- **Grain:** one ticket per scope-item **slice at one stage** (subagent dispatch ceiling — each ticket
  must fit one non-compacting fresh context). Tiny co-located schema slices are merged into the owning
  subsystem's stage ticket (e.g. the C0 model-plane schema slices `R-2.3.3⁰`/`R-2.3.4⁰` ride with the
  gateway ticket S1.18; the five Lab/measurement schema slices are one ticket S1.24). Over-factoring is
  avoided by keeping a shared implicit decision inside one ticket; under-factoring by never bundling two
  subsystems that share no decision.
- **Spine:** the §9 build ladder is the dependency spine, core-first C0 → C4; the build is **stage-major**
  because a subsystem's later-stage slice depends on other subsystems' earlier-stage slices (the ladder is
  stage-major for exactly this reason). Within a stage, cuts fall on subsystem seams.
- **Partition boundaries:** the §4.4 tier DAG (both tables) and Appendix A coverage matrix; ADR-0050 §8
  governs language use (CC4). The 24 open contract-level minors (READINESS §10) and the deferral ADRs
  0210–0216 are inherited, not re-decided.
- **Gates:** GATE-G1 (Stage-0 spike / ecosystem-decision revalidation, §10.6), GATE-G2 (Stage-3
  evaluation-first — first claim, §10.7), GATE-G3 (Stage-6 evolution preconditions, §9.7), GATE-ACCEPT
  (operator signs deviations). No skeleton tickets: the spec is fully written, so every ticket body is an
  executable-grade citation now (gates are acceptance pauses, not design-unknown points).
- **Revisability:** this plan is a starting point, not a contract in stone. `orchestrate-build` may split
  an overflowing ticket (Stage-1 kernel tickets and the Stage-3 Lab kernel are the likeliest split
  candidates) or merge trivial ones at run time and write the change back to `## Plan extensions`.
- **Phase-4 adversarial review record (fresh-context critique, 2026-09-11).** A fresh subagent re-read the
  §4.4 DAG tables, the §9 ladder and the plan and hunted for fragmented decisions, overflow, orphan seams,
  coverage/scope, ordering and over-factoring. **Clean:** single-schema-ownership (identity S1.2, provenance
  S1.3, budgets/MatchSpec S1.6, plugin S1.27, measurement/Lab S1.24, `StopReason` S1.20, `HostedEvent`
  schema S3.4d vs service S4.5a, `hh-embed/1` codegen S0.1 vs groups S1.25) — no schema introduced twice;
  ordering — every Depends-on backward, no stage slice before a slice it consumes (registry store S1.8 kept
  early because R-2.1.4 consumes R-2.10.2⁰); load-bearing cross-subsystem seams are owned tickets, not left
  to the capstone (kernel↔lab S3.1, hosting boundary S4.5a, kernel↔surfaces S5.8, the C4→C2 edge
  R-2.9.5→R-2.10.6 S6.3a); no material over-factoring. **Findings resolved in this seed:** (1) MAJOR
  coverage gap — R-2.8.2's Stage-4 slice / AC-R-2.8.2-6 was unowned → assigned to **S4.14b**; (2–7) MAJOR
  overflow — the whole-§5g/§5h/multi-subsystem bundles were **pre-split** on the seams the reviewer named:
  S3.11→S3.11a/S3.11b (§5g.1–2 / §5g.3–7), S4.5→S4.5a/S4.5b (Hosting ABI / R-2.5.4+ACP), S4.14→S4.14a/S4.14b
  (supply-chain / subagent-hosted security), S4.16→S4.16a/S4.16b/S4.16c (router / retrieval-memory /
  verification, with R-2.1.3¹ moved to S4.5b), S6.1→S6.1a/S6.1b (pipeline recipe / debt manager),
  S6.3→S6.3a/S6.3b (code-search / attribution-judge-integrity); (11) index blemishes — the R-2.12.3 double
  row was collapsed and the R-2.10.5⁰ Stage-1 row-key fields were folded into **S1.24**. **Consciously
  retained:** (8) S3.2 compiler-full kept as one ticket (borderline §3 ~96KB) with the §3.2/§3.3 split seam
  recorded in its Notes for run-time split if it overflows; (9) S4.6 keeps the C1 `spawn` slice with the C3
  orchestrator (the orchestrator is the slice's only consumer) with the `removability(1)` lint boundary
  noted. Verdict: sound to build from.

- 2026-09-25 · **inserted** `059a_S3.12b__gate-g2-gap-closure.md` (id `S3.12b`, row `59a`) between S3.12 and GATE-G2. Reason: the operator's GATE-G2 Reading-1 disposition (PENDING) authorized a gap-closure ticket to close the machine-achievable cells — the hermetic `benchmarkSet` + deferred real-suite legs (AC-I2-6, AC-I4-3/-11), the exemplar→`ComparisonReport` wiring, the hosting-absent native-suite run, and the Stage-3-scoped DEFERRALS sweep. Foreign-toolchain rows and the R2 human signature are explicitly NOT pulled in. GATE-G2 stays PENDING until S3.12b lands and the operator re-reads the evidence.

### Round 2 — 2026-10-06 (decompose-spec mode=extend)

- **Grain:** one ticket per owed-work *package* on subsystem seams — the round discharges carried
  backlog, not a build ladder. Each ticket must fit one non-compacting fresh-context subagent run;
  the two largest (R2.9 egress/containment, R2.15 verification) carry pre-recorded split seams
  (`R2.9a/b`, `R2.15a/b`) for run-time splitting via `## Plan extensions`.
- **BL-05 is dissolved, not scheduled:** its gate-accepted bundle members distribute to their owning
  subsystems (canary/env-image → R2.10; audit emitters → R2.13; exposure battery → R2.8;
  verification cells → R2.15; eval ops → R2.16; measurement → R2.17; exporter seam → R2.14; the
  live-corpus/foreign legs → R2.21). No shared-decision ticket needed — each member's home subsystem
  owns it.
- **Shared-decision rulings made here:** (1) the durable steer-cue transport (OQ-316 admission arm +
  `queue_next_turn` durability) has ONE owner — **R2.6**; DF-S2.8-1(a)'s steer leg is reassigned
  there, R2.5 keeps `mark_scope_ended` sequencing + the emitters. (2) The remedy-ingress/approval-
  consumption surface is owned by **R2.11**; R2.12 consumes it. (3) The `postconditions` binding is
  R2.8's (tool surface); the reconciliation *consumer* is R2.15's. (4) DF-S1.18-1 splits along its
  own seam: offline-decidable machine cells → **R2.7**; live transports/adapters stay BL-31.
- **Environment-gated posture:** R2.21 is a real ticket (its offline packaging + E1 self-check are
  landable hermetically) with Live stage `operator-gated` on HUMAN-H3 — if the environment is absent
  it lands the packaging and re-records the DF rows 'environment pending'; nothing fabricates a
  foreign pass. `tls.terminate` (R2.9) enforces-or-refuses without a TLS stack; `dpop` (R2.10) and
  oauth/mTLS (R2.19) take the same enforce-or-refuse posture.
- **Not scheduled this round (deferral-backed, recorded):** BL-31's live cells (real provider
  transports, DF-S2.4-2 TLS transport — needs endpoints + a TLS stack decision); BL-32 (remote fetch
  + foreign vocabularies DF-S4.2-1/-2 — WS-L6 trust fields); BL-33/BL-34/BL-38 (the WS-L6
  program-resume window — the operator reopens it); BL-30's ruling legs (OQ-170 signer custody,
  OQ-388 ratification, CF-476/CF-487 — named workstreams own, R2.23/R2.24/R2.26 re-validate but never
  re-decide); BL-41 (standing debt — re-issued, never closed); BL-42/BL-43 (ADR revisit triggers —
  they fire on future tickets, not schedulable). HUMAN-H1/H2 persist as chain rows 61/82.
- **Already-DONE rows excluded:** DF-S1.3-2 (vouched mint landed S4.5a — flip verify at R2.1),
  DF-S1.13-4 (S4.14b), DF-S1.26-1 (S2.10), DF-S3.5-1 (S4.12), DF-S4.11-3 (CAP.3), DF-S5.4-1
  (S6.1b), DF-S1.24-3 (REC.2/ADR-0331), DF-S3.9-1, DF-S2.9-2, DF-S2.10-2, DF-S3.12b-1/-2.
- **Ordering:** chain order is the dependency spine; specific backward edges — R2.10 after R2.9
  (mediator seam), R2.11 after R2.9 (ingress plumbing), R2.12 after R2.11 (remedy ingress), R2.13
  after R2.2 (gc machinery), R2.14 after R2.2+R2.9 (`read` tail, mediated sinks), R2.15 after R2.8
  (postconditions binding), R2.21 after HUMAN-H3 + the corpus-owning rows, revalidation rows
  (R2.22–25) after all implementation rows (they re-check landed state), R2.26 after all, GATE-G4
  after closure, R2.27 after the gate.
- **Phase-4 adversarial review record (explicit reread-and-argue pass, 2026-10-06 — no fresh-context
  subagent was invoked; the decomposer re-read the registers and argued the plan down):**
  **Fragmented decisions found + fixed:** the durable steer-cue seam was claimed by both DF-S2.8-1
  and DF-S2.11-1 → single-owner ruling above; the "turn-loop call-site" residual appeared in four
  source rows (DF-S2.8-1, DF-S1.19-1, DF-S1.17-3, DF-S1.20-1) → verified the driver loop already
  exists (`EmbedService::drive` + `AssemblerPort` landed), so each residual is a subsystem-specific
  emission/consumer leg, not a shared new decision — distributed by owning plane with the ownership
  notes above. **Overflow risk:** R2.9 and R2.15 are L-sized; both carry pre-registered split seams
  (Notes fields) so a run-time split does not re-decompose the round. **Orphan seams audited:** the
  custody-gated audit cells (DF-S2.5-1), TLS transport (DF-S2.4-2), and WS-L6 packages are NOT
  orphaned — they are deferral-backed with named external triggers, re-validated by R2.22–R2.26.
  **Coverage check:** every OPEN/PARTIAL DEFERRALS row and every machine-achievable BL row maps to
  exactly one R2 owner or to the not-scheduled list above; the `hh-kernel doctor` defect
  (DF-DOC.1-1, post-dates BACKLOG.csv) and the CI flake found on PR #104's failing run are R2.1's.
  **Double-ownership check:** DF-S1.20-1 and DF-S2.8-1 each split across two tickets with named
  members per side; no cell is claimed by two tickets. **Ordering check:** every Depends-on points
  backward; no cycles; gates never pre-answered (GATE-G4's criterion is a review, not a result).
  **Over-factoring check:** BL-22+BL-23 merged (same hh-monitor decide-path working set);
  BL-35+BL-39 merged (two small register packages); BL-28 kept standalone (distinct seam — merging
  with assembly would bundle unrelated subsystems). **External prerequisites:** HUMAN-H3/H4 are
  markers, not tickets; R2.21's honest withhold posture is written into its ACs.
  **Verdict:** the 30-row partition is dependency-clean and honesty-preserving; residual risk is
  ticket-level overflow on R2.9/R2.15, mitigated by the pre-registered splits.

### Round 3 — 2026-10-14 (decompose-spec mode=extend)

- **Grain:** one ticket per GATE-G4 `in-build`-coded carried row on its own subsystem seam — the
  round discharges the residual cluster GATE-G4 dispositioned `CARRY`. Six implementable tickets
  (R3.1–R3.6), one HUMAN marker (H5), three skeletons (R3.7–R3.9), the minimal tail
  (R3.10 closure + GATE-G5 + R3.11 docs).
- **`dep` rows are skeletons, not tickets:** BL-19 (`dpop` PoP verify + `wrapped_long_lived`,
  hh-secrets) and BL-45 (per-event AEAD, hh-ledger) are blocked on primitives the pure-std
  workspace does not carry and the hermetic-deps contract forbids importing. Scheduling
  implementation would either fabricate a claim or require a forbidden dep — so they are
  `Kind: skeleton` rows gated on **HUMAN-H5** (the operator's crypto-dependency ruling: in-workspace
  construction / deps-contract amendment by ADR / permanently typed-refused). Each carries only
  header + scope + spec §§ + REQ coverage; a later mode=extend insert fleshes or dispositions
  them when H5 lands.
- **CF-489 is a skeleton gated on WS-I6/OQ-441 (BL-30), not a small ticket:** the conform
  direction is not determinable in-build — CF-489's record states both sides are provisional
  placeholders pending the Stage-5 `DebtIndex` re-pin, and the ruling is a BL-30 `ruling` cell the
  operator ACCEPT'd at GATE-G4. The code-side conform (`hh-ontology::debt` constants + comment)
  becomes a small mechanical ticket only once the ruling names a side.
- **Shared-decision rulings made here:** (1) the R-2.6.3 child-lease/delegation substrate has ONE
  owner — **R3.2** (BL-44's child-lease producers); R3.3's `delegation_reason` legs consume it
  (ordering edge R3.2 → R3.3). (2) `resume_set` splits on its own seam: the *producer* is R3.2's
  (DF-S2.3-1); the *consumers* landed at R2.5 and R3.4 keeps only §5c consumer/fixture legs — no
  double ownership. (3) Flake + bookkeeping sweep is one hygiene ticket (R3.1, the R2.1 pattern)
  — small disjoint fixes sharing one verification pass; merging the flakes into subsystem tickets
  would delay them behind unrelated working sets.
- **Not scheduled this round (recorded):** every GATE-G4 `env` row (BL-01/BL-17/BL-26/BL-27/
  BL-31/BL-32 — foreign toolchains, live judge, oauth/mtls exchange legs, live transports, remote
  fetch), every `human` row (BL-02/BL-03/BL-04 — H4/H1/H2 persist as chain rows 128/61/82), the
  `ruling`/`window`/`standing`/`accepted` set (BL-30, BL-33–BL-39, BL-41/BL-42/BL-43, BL-05 —
  governance/standing obligations the operator dispositioned at GATE-G4, not implementation), and
  DF-S1.15-1's custody/`subagent_anchor`/`producer_resolution` legs (BL-05/BL-30 homed).
  DF-S2.4-2's bare cell gets a dated residual note under R3.1, not a ticket (its work is BL-31's
  TLS transport — `env`).
- **Ordering:** chain order is the dependency spine; specific backward edges — R3.3 after R3.2
  (the child-lease substrate), skeletons after the implementable rows and adjacent to their H5
  gate, R3.10 after all round-3 rows (it accounts them), GATE-G5 after closure, R3.11 after the
  gate.
- **Phase-4 adversarial review record (explicit reread-and-argue pass, 2026-10-14 — no
  fresh-context subagent was invoked; the decomposer re-read the registers and argued the plan
  down):** **Fragmented decisions found + fixed:** R-2.6.3 appears in both BL-44 (child-lease
  producers) and BL-14 (`delegation_reason`) → single-owner ruling above with the ordering edge;
  `resume_set` appears in both DF-S2.3-1 (producer) and DF-S1.19-1 (consumers) → verified the
  consumers landed at R2.5, producer-only assignment recorded on both tickets. **Overflow risk:**
  R3.4 is the round's largest (two DF rows' worth of §5c members) — carries a pre-registered
  R3.4a/R3.4b split seam in its Notes so a run-time split never re-decomposes the round; all
  other rows sized ≤1400 changed lines. **Orphan seams audited:** BL-19/BL-45's primitives and
  CF-489's direction are deliberately gated, not orphaned — each skeleton names its gate and its
  fleshing path. **Coverage check:** every GATE-G4 `in-build`/`dep` row maps to exactly one R3
  row (BL-44→R3.2, BL-14→R3.3, BL-15→R3.4, BL-16→R3.5, BL-10→R3.6, BL-19→R3.7, BL-45→R3.8);
  the LEDGER flake findings + G4 flags → R3.1; CF-489 → R3.9. **Double-ownership check:** the two
  shared-locus seams (`resume_set`, R-2.6.3) name producer vs consumer per side; no cell claimed
  twice. **Ordering check:** every Depends-on points backward; skeletons carry no Run line;
  GATE-G5's criterion is a review, never pre-answered. **Over-factoring check:** the three flakes
  + bookkeeping merged into one R3.1 (reclaiming fixed cost); BL-19 and BL-45 kept as two
  skeletons (different subsystems — a per-primitive ruling may land for one and not the other).
  **Verdict:** the 13-row partition is dependency-clean and honesty-preserving; residual risk is
  R3.4's size, mitigated by the pre-registered split. The plan is a starting point, not a
  contract in stone — `orchestrate-build` may split/merge at run time and write the change back
  here.
- **Amendment — operator rulings applied 2026-10-14 (same-day, post-seed commit `89584c8`):**
  (1) **HUMAN-H5 ruled — disposition (b): a vetted external crypto crate (ring/aws-lc/rustls
  family) is admitted.** R3.7 and R3.8 flip skeleton → ticket (full contracts, Run lines, size
  budgets); the crate+version choice is owned by the dep-choice ADR inside R3.7 (≥7-days-published
  supply-chain rule; ADR-0050 C11 vetting posture; hermetic-deps note amended by the ADR, never
  silently). The R3.7 → R3.8 edge is now a real dependency — R3.8 consumes the pinned crate for
  its AEAD surface where the ADR's scope covers it, else authors a sibling ADR. (2) **CF-489
  direction ruled — conform code to spec:** `DebtPolicy::default()` goes to §5h.6's proposed
  60 d/30 d; R3.9 flips skeleton → ticket (constants + comment + caller/test sweep + dated CF
  resolution; the OQ-441 deferred markers stand for WS-I6's re-pin — the conform removes the
  divergence, it does not retire the question). (3) **Environment path is live:** the operator
  states HUMAN-H1/H2/H3 are provisionable — the env-gated rows (BL-01/17/26/27/31/32) stay
  excluded/skeleton-coded *until provisioning lands*; they unblock on the H-rows completing, and a
  future `mode=extend` round schedules them once the environment exists.
  **Ordering (recorded call):** rows keep positions 144–146 — renumbering would break the
  filename convention; R3.7→R3.8 is the only new ordering edge (the dep pin); R3.9 has no code
  coupling and stays a small ticket ahead of closure; R3.1 hygiene-first and R3.2→R3.3 unchanged.
  Row numbering stable; no row deleted; the skeleton texts stand as history in commit `89584c8`.

### Round 4 — 2026-10-20 (decompose-spec mode=extend)

- **Charter:** the 2026-10-20 operator rulings (H1 TypeScript · H2 GitHub Issues + tunnel ·
  H3 toolchains + online corpus · H4 reviewer to be named) plus the decomposition charter's
  reopening of the GATE-G4 `window` set — BL-33–BL-39 spec/OQ closure engineering is the
  round's core. Records-only pass; no implementation.
- **Grain:** one ticket per coherent engineering cluster — the toolchain cluster splits on
  its natural seams (bundle extension → foreign impl → measurement/CI); the register
  packages run one ticket per ADR package at the R2.22–R2.24 grain, with BL-35+BL-39 merged
  (the R2.22 pairing — same Stage-0–1/fix context, each too small alone for its context
  cost). Two skeletons only — both genuinely gated; env rows got dated residual notes
  instead of placeholder rows (scheduling them would pretend a ruling exists).
- **Shared-decision ownership (one owner each):** OQ-388 + OQ-170 ruling legs → **R4.15**
  (the DF-S4.13-1/DF-S2.5-1 cells are BL-30's per the GATE-G5 mapping; the BL-37/BL-36
  packages record cells + pointers, never second dispositions). CF-488's adjudication brief
  → **R4.15** (R4.11 records the BL-39 register note). The trust-field rulings R4.9 gates on
  → **R4.8**'s brief. The `foreign/e2-python` verbatim import → **R4.5** (R4.4 does not
  import it).
- **Packages produce briefs, not rulings:** package tickets land dated engineering cells +
  evidence-complete recording closures only; every genuine ruling is a *proposed*
  disposition in `docs/build/planning/round4-*-briefs.md` for the operator's GATE DECISIONS
  (at GATE-G6 or whenever they arrive); **R4.17** conforms what was adopted (register flips,
  ADR amendment logs, spec amendments per protocol — approver = the recorded decision row).
- **Skeletons:** R4.6 gates on H3's *remaining* provisioning (the LEDGER carries a scoped
  `pre-authorization` row — corpus access + verification budget authorized in principle,
  accounts/keys + actual spend are operator steps; expires: GATE-G6). R4.9 gates on the
  BL-33 trust-field rulings + the remote-fetch environment (dep+env, ordered behind R4.8).
- **Environment exclusions recorded:** BL-17 (live judge binding — provider/model spend),
  BL-31 (live transports + TLS-terminating transport), BL-27 (OAuth/mTLS exchange legs) —
  none covered by the corpus authorization; dated residual notes + flagged for a future
  operator ruling. BL-02's H4 marker carries forward (reviewer pending). BL-05/BL-41/BL-42/
  BL-43 standing accepted — no tickets.
- **Ordering:** R4.3→R4.4→R4.5 is the only strict engineering chain; skeletons adjacent to
  their gates; packages in ADR order; R4.15 after the packages (its briefs cite their
  outcomes); the tail mirrors round 3 (closure → gate → docs) with R4.17's added conform
  leg. No forward Depends-on.
- **Tail choice (recorded):** minimal extended-shape tail = closure reconcile + discharge
  gate + docs-refresh-with-conform — mirrors round 3; the conform leg exists because the
  round's packages produce operator-dispositioned rulings that need a post-gate landing.
- **Phase-4 adversarial review:** the decomposer's fresh-context reread argued the plan
  down — full findings/resolutions recorded in
  `docs/build/planning/2026-10-20_round4-decomposition.md` §Phase 4 (8 findings: the e2-tree
  absence → verbatim import in R4.5; the CHECKER.md merge hazard → append-only contract
  edits; the OQ-388/OQ-170/CF-488 single-owner seam; the R4.13/R4.12 overflow seams
  pre-registered; the BL-35+39 merge; no forward deps; the env-honesty cut; the 19-row
  coverage audit).
- **DEFERRALS coverage:** all 19 owed rows mapped to exactly one round-4 row or a dated
  residual note — the mapping table lives in the planning record; the seven rows carried on
  env/standing/human homes (DF-S0.3-3, DF-S1.15-1, DF-S1.18-1, DF-S1.21-2, DF-S1.21-3,
  DF-S2.4-2, DF-S4.11-2) got fresh dated round-4 notes appended.

### Round 4 — amendment 2026-10-20 (launch re-charter; decompose-spec mode=extend)

- **Charter:** the operator's launch charter (verbatim in GATE DECISIONS `### Round 4`) + the 2026-10-20 rulings (H1
  TypeScript · H2 GitHub Issues + tunnel · H3 toolchains + online corpus · rustls over ring · Anthropic + OpenAI + local
  Ollama · $100 cap · MIT OR Apache-2.0 · BL-41/42/43 → policy · keep provenance · crates.io under `hharness`/`hharness-*` ·
  local + protected dispatch live CI · H4 decline · GitHub OAuth App device flow · mid-round rulings gate · provisioning now ·
  private sandbox repo). Planning only — no code. The drive runs on a 256k-token, non-compacting subagent.
- **Hard objective (GATE-G6):** zero OPEN DEFERRALS, zero open BL, every coverage row MET (MET-DIFFERENTLY only as a
  permanent design decision with its ADR), `live-executed` evidence on every live leg, launch hardening green, GATE-ACCEPT's
  ten deviations discharged or confirmed permanent. "Carry" is not an allowed disposition anywhere in the plan.
- **Residuals verified from dated markers (deviation from the brief's assumptions):** DF-S1.18-1's residual is only the
  live halves (live Transport/CredentialPort, real-provider `probe_profile`, live-signal arms, AC-R-2.3.1-11 live OOP) — the
  routing arms/K5/corpus/turn-loop wiring landed at S2.10/S3.7/R2.7, so the brief's "154d hermetic gateway remainder" is
  not needed; DF-S1.21-3's C2 detectors landed at S4.16c (residual = live judge at `link`); DF-S1.21-2's residual = the
  reference-corpus AC fixture halves + judge consumption on real bindings; DF-S1.15-1's residual = custody +
  `subagent_anchor` + `producer_resolution`; BL-26's resolver leg (DF-S1.24-1) and BL-27's Ref/SSE legs are DONE; BL-05's
  live members reduce to LT-03 live corpus + DF-S1.21-2 + DF-S1.15-1. **Main's** ac5 rule (not the chain's) is the
  derivation-aware one — R4.0 resolves to main's.
- **Context economy (shared decision, owned by R4.1):** `scripts/bm-row.sh`, `scripts/deferrals-open.sh`,
  `scripts/spec-section.sh` land first; every later contract's Load lines name ids, not files; whole-file reads of the
  LEDGER/DEFERRALS/BACKLOG/registers/spec/manifest are forbidden in every contract. R4.0/R4.1 carry literal grep forms.
- **Pre-splits (charter):** R4.4 → R4.4/R4.4a at the reference tree's seam (≈1.2k lines of foreign code over two tickets);
  R4.12 → R4.12/R4.12a and R4.13 → R4.13/R4.13a by register id order (independent rows; R4.8 owns the brief convention).
- **Live track ordering:** framework (R4.5a) → model port + HTTP codec home on local Ollama (R4.5b) → TLS (R4.5c) →
  hosted providers (R4.5d) → probes/live-signal arms (R4.5e) → every other live leg. No live leg precedes its TLS /
  credential prerequisites. Spend allocation (R4.5a): R4.5d 5 · R4.5e 5 · R4.6 15 · R4.7b 5 · R4.7e 15 · L4.6 30 · reserve 25.
- **Rulings venue:** briefs (R4.8, R4.10–R4.15) propose FINAL dispositions only (resolve-with-evidence / adopt-interim-as-final
  / descope-by-ADR / needs-code-leg) in batch-adoptable tables; GATE-G7 ("GATE-R4R" — `GATE-G<n>` is the only gate-id form the
  validator admits) takes the operator's acts; R4.15a–e are skeletons fleshed by a scoped `mode=extend` at the gate.
- **Launch track last:** OSS files → policy → CI/supply chain → scripted rename (after every engineering row) → publish
  readiness + release workflow → live capstone on the shipped names → quickstart test → closure → GATE-G6 → docs → HUMAN-H7
  → launch record.
- **Single owners:** OQ-170 custody proposal → R4.15 (implementation R4.15e); OQ-388 ratification proposal → R4.15
  (records R4.15b); CF-492/CF-493 code → R4.15c; trust fields → R4.8 (implementation R4.15d); HTTP codec home → R4.5b; TLS
  home crate → R4.5c; evidence schema + spend ledger → R4.5a; foreign core → R4.4; brief convention → R4.8.
- **Operator stops in the drive:** HUMAN-H6 (provisioning, before R4.5a); R4.7a's device-code entry (operator present);
  GATE-G7; GATE-G6; HUMAN-H7. Any spend-cap or unprovisioned-NAME stop pauses and asks.
- **Phase-4 review:** fresh-context critic findings + resolutions in
  `docs/build/planning/2026-10-20_round4-decomposition.md` §Amendment → Phase 4.

### Round 5 decomposition decisions

- Full tail is required because the program combines native execution, methods, portable receipts, actual studies and human evidence. Role mapping: CAP.1→CAP5.1; CAP.2→CAP5.2; CAP.3→CAP5.3; GATE-ACCEPT→GATE-G17; REC.1→REC5.1; REC.2→REC5.2; REC.3→REC5.3; DOC.1→DOC5.1; DOC.2→DOC5.2. New round reports use `docs/build/reports/round5/`, not historical same-named targets.
- REC5.1 **reads current artifact access and claimed service state** because access/availability can expire. REC5.2 **reads actual landed code, ADRs and coverage** so reconciliation describes what landed. REC5.3 **reads actual stack CI, branches and release conditions** before an operator integration recommendation. These reads confer no collection/production/merge authority.
- Dispatch target `subagent`; context estimates plus 10k verification reserve must be ≤40% of selected worker context. Line/context trigger requires reviewed split, with one owner for every shared decision. The plan is revisable by scoped decompose-spec before execution; executed contracts gain dated amendments only.
- Initial architecture/method admission, earned numerical verification, and actual study authorization are distinct gates. EX-02 receives its early routed finite-task method and does not wait for paid collection or parity. Actual external pins/authority yield skeletons with no Run line. The complete default chain includes manual day-30/day-90 follow-up; it is not an uninterrupted unattended build. An earlier capability release requires explicit scoped gate/plan disposition retaining S3.
- [Partition and conscious tradeoffs](../build/planning/2026-10-30_evidence-decomposition.md); fresh independent review/dispositions will be linked there before handoff. Source maps are analysis, not new design authority or runtime evidence.

### Round 6 decomposition decisions

- Round 6 is the experiments program's first pass (≤ $100); later passes are decomposed only after their gates. Tail: the operator chose a minimal tail, then split its closure for the per-run ceiling — CAP.1→CAP6.1; CAP.3+REC.1→CAP6.2 (closure, live reads, later-pass routing register); REC.2+REC.3→CAP6.3; GATE-ACCEPT→GATE-G32; DOC.1+DOC.2→DOC6.1. The retained guard honours the banner's declared `tail=minimal` (contiguous capstone, capstone, gate, docs), added 2026-11-07 in the same change as this round.
- Granularity: the operator judged 97 implement-spec runs too fine for SWE-2 (High, 256k) and chose ~45; rows are sized ≤ 95k focused + 10k verification reserve, merged along shared code and decisions, with the record-only rows folded into the work they record and HUMAN rows consolidated by trigger. The plan is revisable at run time by a scoped `decompose-spec` insert; a measured overflow stops at its next boundary for a scoped re-plan.
- G-L1 (GATE-G29) is a decision gate with pre-registered `full` | `fallback` dispositions, each recorded PASSED with its basis, so the hosted-only fallback is routable in a linear chain; results rows land honestly under either.
- [Partition, Phase-4 independent review record, re-partition merge map and tail split](../build/planning/2026-11-07_round6-decomposition.md).

### Round 7 decomposition decisions

- Round 7 is the experiments program's bounded §8.x second pass under GATE-G34/ADR-0454 (13 rows, 326–338): two offline machinery legs → G-P4-X → the X0/X1 skeleton → fold + confirmation pre-registration → G-P4-C → the confirmation skeleton → fold → H21 → the minimal tail (capstone, capstone, gate, docs). Tail: `tail=minimal` declared in the banner, matching the operator's Round-6 tail decision.
- Two spend gates, not one — §8.7's order is load-bearing (selection over committed X1 records; the confirmation pre-registration frozen and gated before any subject; REQ-XD-212's hash-predates rule; REQ-XD-221's two-leg authorization).
- No DF-R6.45l-1 derivation ticket: its dated DONE discharge (R6.51, PR #413 on `main`) is recorded at CAP7.1/CAP7.2 instead — minting new work would fabricate it. Deviation from the suggested partition, justified in the planning record.
- The ruling's "15 ids" reconciles to the register's 18 routed §8.x ids (the contiguous XD-204…XD-225 range minus the first-pass-owned REQ-XD-220/222/224 and the merged alias REQ-XD-223); all 18 are covered, and any unsatisfied member joins the O-3 remainder verbatim.
- The guard's round-6-keyed checks (`check_markers6`, `check_window6`, `LATER_ROUND_ID6`) do not fire under `round: 7`; skeleton discipline binds via contract + stock validator. A Round-7 guard extension is out of this registration's scope (recorded as an OPEN FINDING).
- [Partition, Phase-4 self-review record, deviations](../build/planning/2026-11-20_round7-decomposition.md).

### Round 8 decomposition decisions

- Round 8 is the launch-readiness round under the ratified launch spec: the spec §7.1–§7.3 plan adopted unchanged — 57 rows 345–401 in §7.2.2's linear chain order with its proposed sequence numbers (no re-partition at authoring; Q-L6 lets the decomposer re-partition only with a reason recorded in the Phase-4 review). Dispatch target: a fresh top-level Opus-class session, 1M context, headless (Q-L7); sizes S ≤ 600, M ≤ 1,500, L ≤ 3,000 changed source/test lines; a measured overflow stops at its next boundary for a scoped split (REQ-LH-032). The plan is revisable at run time.
- Tail: `tail=minimal`, for spec §7.9's three reasons — (1) the operator's Round-6/7 precedent and the guard's banner parse; (2) R8.32's acceptance run is a stronger composed check than `CAP.2`; (3) the full tail's `REC.1`/`REC.3` roles are covered by the merge checkpoints, the release record and CAP8.2's live reads and routing register. Role mapping: CAP.1 → CAP8.1; CAP.3 + live reads → CAP8.2 (the CAP6.2 precedent); GATE-ACCEPT → GATE-G48 (`400_GATE-G48__accept.md`); DOC.1 + DOC.2 → DOC8.1. The tail is contiguous and last (REQ-LH-036).
- Two acceptance-style gates (C-14): GATE-G45 authorizes posting; GATE-G48 accepts the round. Merges are operator acts at HUMAN-H22, HUMAN-H23 and HUMAN-H28 (NQ-2). GAP-DX1 sits after the freeze as a post-launch block; R8.36 is a skeleton until GATE-G46 passes; a decline routes rows 392–397 to `unused{dx1_declined}`.
- Coverage: owners are spec Appendix A's, verbatim; per-id AC lines in each contract are derived from the spec's acceptance cells (hook, kind, layer, method excerpt) and the spec row governs. 15 merged-with aliases are owned at a row other than their target's owner (register table); R8.1's alias legs must not import the Round-6 "alias inherits the target's owner" rule unchanged.
- Guard: red at registration for reasons independent of the launch work (spec §7.8); R8.1 owns the Round-8 legs, the GATE-G39 restatement and the baseline amendments; until it lands, the documented alternative posture applies to R8.1 alone.
- **Phase-4 adversarial split review (fresh context):** the [split review](../build/planning/2026-11-30_round8-split-review.md), written 2026-11-30T02:50:47Z by a worker that did not author the plan — 23 findings (0 blocker, 10 major SR-01…SR-10, 13 minor SR-11…SR-23), verdict *revise*, four operator questions. Fold-back at 2026-11-30T05:15:08Z: **16 accept, 7 adapt, 0 rebut** (table below). No new row, no re-partition and no Appendix A owner change — 15 build-contributor legs over 13 ids are recorded in the coverage register instead; spec amendment candidates are noted, not applied, in the [Phase-4 review record](../build/planning/2026-11-30_round8-decomposition.md#phase-4-review-record). The plan is revisable at run time: orchestrate-build may split an overflowing row at the seam written in its contract, or merge trivial rows, through a scoped `decompose-spec mode=extend` written back to the ledger and `## Plan extensions`.
- **AC layer words (binding; split review SR-22):** contracts tag ACs with the spec's D/E/R/P letters (§0.5); a PR states the BM-STATUS-01 word reached — D, E → `engineered` or `fixture-verified` as observed; R → the GAP-DX1 window's recorded execution, never `live-executed` without an `hh-live-evidence/1` record (ADR-0363); P → `public` or `human-completed` by after-state read.

#### Operator rulings at decomposition (OQ-1…OQ-4)

Received 2026-11-30T04:45:12Z in the Claude Code coordinator session through the structured-question dialog: per question, the selected label verbatim, then the option description shown (question text abridged in parentheses). sha256 of the four lines below (UTF-8, each newline-terminated): `2a1dc5d403d9d1488a4dc71ec88686b84d5e1f7176fe13435cdae3b8862ad6a4`. They bind the Round-8 plan as operator rulings at decomposition; they are **not gate decisions** — no GATE DECISIONS row is written, and GATE-G40 does not re-decide them.

```text
OQ-1 (where Round 8 runs; when GATE-G40 is presented) → "New dedicated worktree (Recommended)" — orchestrate-build SETUP creates a new local worktree from main after the Round-8 registration PR merges; GATE-G40 is presented only after that merge. Must be local (R8.16 gap extract and R8.29 clone timing run on your machine).
OQ-2 (dispatch posture under Q-L7) → "Headless, guard authoritative (Recommended)" — An ADR (AR-01) records that Round-8 boundaries dispatch headless via orchestrate-build drive-build, with the guard route (PASS + DISPATCH — <id> before and after) as the authority. dispatch_driver.py stays the Round-5 subagent proof; its fixtures pin subagent.
OQ-3 (freeze-period corrections) → "385a… inserts with own gate (Recommended)" — Freeze-period corrections are scoped decompose-spec inserts numbered 385a… (after GATE-G45, before HUMAN-H25), each with its own correction gate. No guard change needed; fixes that can wait go in as 387a….
OQ-4 (public site after a GATE-G46 decline) → "Correction-only re-mint (Recommended)" — A decline routes a conditional correction-only publication insert (its own gate) that re-mints the external and spend pages with the declined wording; until it lands, CAP8.2 lists the stale state with owner and trigger.
```

Applied: OQ-1 → LEDGER `buildWorktree` holds a SETUP placeholder and GATE-G40 is presented only after the registration PR merges (GATE-G40 threshold 1); OQ-2 → R8.1 deliverables 6–7 (AR-01; the driver stays subagent-only), `dispatchTarget: headless` kept; OQ-3 → `385a…` freeze-period correction inserts with their own gate, `387a…` for waitable fixes (R8.33, HUMAN-H25); OQ-4 → the conditional correction-only re-mint after a GATE-G46 decline (GATE-G46 threshold 7, CAP8.2).

#### Phase-4 dispositions (SR-01…SR-23)

| finding | severity | reviewer | disposition | change applied |
|---|---|---|---|---|
| SR-01 | major | accept | adapt | R8.1 deliverables 6–7, AC-5, AC-14: the true baseline (dispatch 17/5 of 22; guard 46/18 of 64 with the `x-paid-body` patch abort) plus a fifth measured cause — the dispatch runner omits `docs/experiments-spec.md` (`missing-input`); era syntheses pin `round` and `dispatchTarget: subagent`; driver unchanged and AR-01 records the headless posture (OQ-2); GATE-G40 threshold 7 lists both failing sets |
| SR-02 | major | accept | accept | R8.35 deliverable 4 + AC: GATE-G46 readout drafted `PENDING` (REQ-XH-004 fields, prereg hash, quote, probe plan, stop rules, B-arm posture, AR-08, freeze end, DS-2 act row per C-19); out-of-scope reads signing/presenting; GATE-G46 Readout line; REQ-LH-035 contributor |
| SR-03 | major | adapt | adapt | R8.2 AC-1 narrowed to its build leg; R8.2 follows REQ-LB-306 through a shared producer helper and joins the REQ-LB-341 step; R8.16 and R8.21 add their codecs (deliverable + AC); contributors LB-305 (R8.16, R8.21), LB-306 and LB-341 (R8.2); `hh-gap-extract/1` → R8.16 in the shared-decision table; Appendix A owner unchanged |
| SR-04 | major | accept | accept | R8.8 deliverable 4 + AC own the F19 key shape; Load/Notes lines in R8.10, R8.11, R8.13, R8.14 and notes in R8.9, R8.17; REQ-LB-338 contributor R8.8; shared-decision row |
| SR-05 | major | adapt | adapt | R8.28 deliverable 3 + AC: `scripts/launch/date-writeup.sh` (inbound links discovered, `--dry-run`, `--check`, self-test), CI mode full; R8.29 AC dry-runs it over the kit (the kit lands after R8.28); HUMAN-H25 item-1 decomposition note (coordinator prepares on instruction, operator merges, L-4/L-9 evidence committed); REQ-LE-107 contributor R8.28 |
| SR-06 | major | adapt (OQ-3) | adapt per OQ-3 | R8.33 Notes and a HUMAN-H25 decomposition note: freeze-period correction-only publications are `385a…` inserts with their own correction gate, waitable fixes `387a…`; no guard change |
| SR-07 | major | accept | accept | R8.1 inputs leg (deliverable 2, AC-13) and R8.8 producer-record leg (deliverable 5 + AC), mutation-tested; CAP8.1 deliverable 3 reads both; contributors LH-008 (R8.1), LH-009 (R8.8) |
| SR-08 | major | accept | adapt | "Overflow seam" + ids by half in the Notes of all 13 L contracts, verified by script against Appendix A (halves disjoint, union = owner set); partitions adapted for R8.10 (LA-007/008/009/014/015 → (b): sentence-test acceptance), R8.16 (LA-214 → (a): an `hh-external-reference/1` field), R8.20 (LC-026, LC-235 → (a): concepts carries G2/G4/G5); no split now |
| SR-09 | major | accept | accept | R8.21 freezes DS-1 → DS-3 → DS-0b in the readout (deliverable + AC); R8.22 goal, deliverables 2–3 and an AC pin the head after the last executed act (Q-L68); GATE-G42 threshold-4 and GATE-G40 threshold-2 decomposition notes |
| SR-10 | major | adapt (OQ-4) | adapt per OQ-4 | GATE-G46 threshold-7 decomposition note (conditional correction-only re-mint insert after the gate, its own gate); CAP8.2 deliverable 3 + AC route the stale state until it lands; R8.10 note (the declined variant) |
| SR-11 | minor | accept | accept | R8.1 AC-4: restated row appended and parsed as `PASSED`; a `round: 7` fixture without the row routes HOLD on GATE-G39 |
| SR-12 | minor | accept | accept | Load `rg` paths → `docs/program/launch/launch-spec.md` in the 10 implement-spec contracts of rows 381–401 (the 11 markers and the skeleton carry no `rg` Load line) |
| SR-13 | minor | accept | accept | GATE-G45 threshold-2 decomposition note: GH-6 not waivable under L-13 (Q-L72, REQ-LE-132) |
| SR-14 | minor | accept | accept | R8.29 AC-1 carries the superseded-by(REQ-LE-129) partial disposition (C-26) |
| SR-15 | minor | accept | accept | CI mode full for R8.27; R8.31 and DOC8.1 full whenever `AGENTS.md`/`CLAUDE.md` outside `docs/` change; R8.28 full (SR-05's script); the §7.1 labels are noted as predictions |
| SR-16 | minor | accept | accept | R8.25 creates `GATE-G44.md` `PENDING` (deliverable 3 + AC); R8.26 appends the REL rows; GATE-G44 Readout line and threshold-3 note (BR-M TSV regenerated and pinned at presentation) |
| SR-17 | minor | accept | accept | R8.32 deliverable 4 leaves a labelled agent-drafted block; HUMAN-H24 and GATE-G45 decomposition notes: the coordinator appends HUMAN-H24's evidence pointers and commits the trace records (BM-GATE-08) |
| SR-18 | minor | accept | adapt | not HUMAN-H26 checklist items (they would hold GATE-G46 to day 30): R8.33 deliverable 4 + AC schedule the weekly readouts to day 30 and the day-14 decision; non-exit notes in HUMAN-H25 and HUMAN-H26; CAP8.2 deliverable 5 + AC verify or route; REQ-LE-144 contributor R8.33 |
| SR-19 | minor | accept | accept | R8.10 deliverable 1 and Notes reserve the `@short` slot; R8.12 Load and Notes add entries only |
| SR-20 | minor | accept | accept | R8.6 note (`hh-site-publication-relocations/1` distinct, helpers reused); CAP8.1 generalises `cap6_gap_hunt.py`, matrix at `docs/build/reports/round8/COVERAGE_MATRIX.csv`, marker legs from readouts, REQ-LH-015 via the HUMAN-H28 readout (CAP8.2 contributor); CAP8.2 names `cap5_closure.py` and the CAP6.2 artifacts |
| SR-21 | minor | accept | accept | R8.1 AC-12: alias legs read `primary` and `target_primary` separately; mutation test |
| SR-22 | minor | accept | accept | R8.2 path `<D>`; the overflow table uses "·" inside cells; coverage `revision` and status updated; the AC layer-word mapping is binding in the manifest |
| SR-23 | minor | accept | accept | GATE-G40 threshold-1 decomposition note: presented only after the registration PR merges, on a base containing rows 345–401 and these dispositions (OQ-1) |

## Plan extensions
(append-only: inserts `NNa_…`, splits `<ID>a`/`<ID>b` with the original marked superseded-by-split, rounds)
- 2026-09-15 · **inserted** `003a_S0.3b__cross-candidate-online-spike.md` (id `S0.3b`, row `3a`) between S0.3 and GATE-G1. Reason: the operator's GATE-G1 disposition authorized an **online** spike budget to close the machine-achievable cells of DF-S0.3-1 (MCP/ACP official SDK round-trip + cross-candidate G1 byte-identity) and DF-S0.3-3 (E2/E3 cross-candidate scoring + E5b/E5c splits). The R2 human cross-camp reviewer signature and the Stage-3 polyglot CI (DF-S0.3-2) are explicitly NOT pulled into this ticket. GATE-G1 stays PENDING until S0.3b lands and the operator re-reads the extended sheet.
- 2026-10-07 · **split** `R2.9` (row 115, `115_R2.9__egress-containment-legs.md`) →
  `R2.9a` + `R2.9b` at the ticket's pre-registered seam (`## Notes`), run-time split under the
  revisability rule — the ticket is the round's largest and overflows a subagent context.
  **R2.9a** (this run, branch `svitali/harnessharness-r2.9`): DF-S1.12-1 verify pass,
  DF-S1.12-2 (`amend()`/`AmendmentDiff`/durable `security.containment.amended` + the
  `containment_amended` results annotation + the `resources → BudgetNode` dimension
  mapping), DF-S2.4-1 producer seams (the `net_egress` effect-surface route, the
  ask-endorsement ingress on resume, the `fork` rebind call site). **R2.9b** (successor —
  runs the same ticket file `115_R2.9__egress-containment-legs.md`; no second ticket
  authored): DF-S1.12-4 T-CON residuals + per-backend `lowering_loss` + the four metrics'
  runtime emission, DF-S1.12-6 `tls.terminate`/`inspect_hooks`/`approved_host_body`,
  DF-S2.4-3 Stage-3 leak-scan surfaces. R2.9's manifest row reads superseded-by-split;
  `nextTicket` advances to `R2.9b` on R2.9a's closeout; R2.9b forks from
  `svitali/harnessharness-r2.9`.
- 2026-10-06 · **round 2 appended** — rows 107–136 (`R2.1`…`R2.27`, `HUMAN-H3`, `HUMAN-H4`,
  `GATE-G4`) by `decompose-spec mode=extend` over the Round-1 closeout. Sources: the 2026-10-06
  decision memo + `docs/build/BACKLOG.csv` (BL-01…BL-43) + the OPEN/PARTIAL DEFERRALS set. Round-1
  rows 1–106 unchanged. See `## Decomposition decisions → Round 2` for the partition and the
  not-scheduled set; `docs/build/planning/2026-10-06_round2-decomposition.md` for the full record.
- 2026-10-14 · **round 3 appended** — rows 137–149 (`R3.1`…`R3.11`, `HUMAN-H5`,
  `GATE-G5`, three `Kind: skeleton` rows) by `decompose-spec mode=extend` over the GATE-G4
  closeout. Sources: the GATE-G4 readout's §2 carried set + §8 flags + §9 dispositions,
  `docs/build/BACKLOG.csv` (BL-01…BL-46), the owed DEFERRALS set, LEDGER OPEN FINDINGS. Round-1/2
  rows 1–136 unchanged. Scope: the `in-build`/`dep` carried rows only — human/env/ruling/window/
  standing/accepted rows carry forward on their G4 dispositions. See `## Decomposition decisions →
  Round 3` for the partition and the not-scheduled set;
  `docs/build/planning/2026-10-14_round3-decomposition.md` for the full record.
- 2026-10-14 · **round-3 amend pass** — same-day operator rulings applied in place: HUMAN-H5
  answered (disposition (b) — external crypto crate admitted; dep-choice ADR inside R3.7),
  CF-489 direction ruled (conform code to spec — `DebtPolicy::default()` → §5h.6's 60 d/30 d), and
  the env-path statement (H1/H2/H3 provisionable; env rows unblock on provisioning). Rows
  144/145/146 flipped `skeleton → ticket` (kind cells + full contracts); row 143 records the
  ruling; no rows renumbered or deleted. See `## Decomposition decisions → Round 3` amendment
  block and `docs/build/planning/2026-10-14_round3-decomposition.md` §Amendment.
- 2026-10-20 · **round 4 appended** — rows 150–167 (`R4.1`…`R4.17`, `GATE-G6`, two
  `Kind: skeleton` rows R4.6/R4.9) by `decompose-spec mode=extend` over the R3.11 closeout +
  the same-day operator rulings (H1 TypeScript; H2 GitHub Issues + tunnel; H3 toolchains +
  online corpus — scoped `pre-authorization` row in the LEDGER; H4 reviewer pending).
  Sources: `docs/build/readouts/GATE-G5.md` owed set, `docs/build/BACKLOG.csv` (BL-01…BL-46),
  the 19-row owed DEFERRALS set, the LEDGER rulings. Round-1/2/3 rows 1–149 unchanged.
  Scope: the H1/H2/H3 discharge legs + the reopened `window` packages (BL-33–BL-39) + BL-30
  adjudication prep + hygiene; env rows (BL-17/BL-27/BL-31) and the standing/human set not
  scheduled. See `## Decomposition decisions → Round 4` for the partition, the shared-decision
  ownership, and the not-scheduled set;
  `docs/build/planning/2026-10-20_round4-decomposition.md` for the full record.
- 2026-10-20 · **round-4 amend pass — launch re-charter** (`decompose-spec mode=extend` amendment; precedent `75d61ab`):
  the operator's launch charter + rulings (LEDGER GATE DECISIONS `### Round 4`) applied. Rows 150–167 rewritten in place
  before execution (R4.6 and R4.9 skeleton → ticket; GATE-G6 criterion → the charter; R4.17's conform leg dropped); 31
  suffix rows **inserted**: `149a_R4.0` (main→chain sync), `149b_HUMAN-H6`, `153a_R4.4a` (pre-split of R4.4),
  `154a`–`154e` (`R4.5a`–`R4.5e` live foundation), `156a`–`156f` (`R4.7a`–`R4.7f`), `161a_R4.12a`, `162a_R4.13a`
  (pre-splits), `164a_GATE-G7` (rulings gate, alias GATE-R4R), `164b`/`164e`/`164h`/`164k`/`164m` (`R4.15a`–`R4.15e` skeletons, fleshed
  at GATE-G7 — letters spaced so their splits have room), `164p`–`164v` (`L4.1`–`L4.7` launch track), `167a_HUMAN-H7`, `167b_R4.18`. No file renamed or deleted; no row
  superseded (every seed row keeps a live scope). See `## Decomposition decisions → Round 4 — amendment` and
  `docs/build/planning/2026-10-20_round4-decomposition.md` §Amendment (zero-deferral matrix, Phase-4 review).
- 2026-10-20 · **round-4 amend (b) — independent critic fixes** (`decompose-spec mode=extend` same-round amendment;
  precedents `75d61ab`, `02e37fe`): 4 MAJOR + 8 MINOR findings applied to unexecuted contracts in place (dated `> Amended
  2026-10-20 (b)` banners; no file renamed): crates.io availability check first in L4.4 / enumerated in R4.8 / stop-and-ask
  in L4.5 (planning baseline: `hharness` + 51 `hharness-<x>` → 404, 2026-10-20T16:31:51Z–16:33:02Z); gitleaks staged-diff
  gate + full-history baseline + `.gitleaks.toml` owned by R4.5a, reused by L4.3; HUMAN-H7 checks-required merges + green
  main SHA before tag, recorded by R4.18; R4.16/GATE-G6 surface-coverage, origin/main-containment and DF-S1.15-1
  enumeration thresholds; L4.5 rust-version / docs.rs / target-set ADR; HUMAN-H6 names-only pre-flight. One suffix row
  **inserted**: `164w_L4.6a` (live capstone part 2 — `hh-acp`, `hh-mcp-lab`, SDK/embed, packaged plugins; split from L4.6
  for the ≲100k working set; USD 0, no allocation change) — round 4 is now 50 rows. See
  `docs/build/planning/2026-10-20_round4-decomposition.md` §Amendment 2026-10-20 (b).
- 2026-10-20 · **inserted** `151a_R4.2a__ci-fast-path-and-full-run-cadence.md` (id `R4.2a`, row `151a`) between R4.2 and
  R4.3 — run-time insert (BM-MANIFEST-03): `decompose-spec mode=extend` scoped to this one ticket, Phase-4
  fresh-context review recorded in `docs/build/planning/2026-10-20_R4.2a-insert-review.md`; operator rows LEDGER GATE
  DECISIONS `### Round 4` `CI insert` D1–D7 (2026-10-20T23:07:26Z). Slot moved per the inject prompt's Case C — R4.2 was
  in flight when the prompt arrived; the operator confirmed "Yes: 151a / R4.2a after R4.2". Reason: measured
  2026-10-01..20 CI — 4,406 job-minutes, 46 % on `push` runs duplicating a PR run, 58 % on docs-only heads that
  each ran the full ≈ 11-min job, ≈ 3.3 min of every full job in the non-gating S2 spike; projected −77 to
  −80 % job-minutes and ≈ 1-min docs-only boundary heads. CI cadence from here (D4): one `workflow_dispatch`
  full run on the chain tip at GATE-G7, at GATE-G6 and before HUMAN-H7's tag — never per ticket. Phase 2
  (test-time levers) is a later, separately ordered insert. No file renamed; no row superseded; round 4 is
  now 51 rows.
- 2026-10-21 · **split** `R4.4a` (row 153a, `153a_R4.4a__e3-typescript-foreign-impl-part2.md`) → rescoped
  `R4.4a` + `R4.4b` (new row 153b, `153b_R4.4b__e3-typescript-foreign-impl-part3.md`), run-time split under
  the contract's own size-budget STOP (orchestrate-build §2.4, BM-MANIFEST-03; precedent R2.9 2026-10-07).
  The R4.4a worker (crash-resume of the 09:00Z renderer crash) measured the remaining work at ≈2.2× the
  900-line budget — `hir-documents`-driven (`lib/hir.ts` ≈650–900 + its battery ≈180 ≈ half the overage;
  projection in `docs/build/runs/R4.4a.md`). **R4.4a (rescoped)** keeps the committed, verified partial —
  plugin-manifests + ledger-scenarios arms, `RegistryReplay.classCatalog()`, `foreign.ts` wiring @ eadd178;
  `hh-xcheck verify` 52 pass / 5 `missing answer` = exactly the hir-documents cells — plus `answers.json`
  over delivered arms, README notes, its `r4_4a.rs` battery, the verify-pending closeout and DF progress
  notes. **R4.4b** takes the `hir-documents` port (E1 spelling `crates/hh-xcheck/src/hir_replay.rs` over the
  `hh-hir` decode/validate/seal spine + `corpus.rs`'s five cases), the eighth-arm wiring, regenerated
  `answers.json`, all-arms `xcheck-e3.sh`, README closeout, and the DF-S1.2-2/DF-S1.27-1 DONE flips; it
  forks from `svitali/harnessharness-r4.4a`; `nextTicket` advances to `R4.4b` on R4.4a's closeout. Contract
  amendment appended to the R4.4a file (executed-contract rule); Phase-4 fresh-context review recorded in
  `docs/build/planning/2026-10-21_R4.4b-split-review.md`. No file renamed; no row superseded; round 4 is
  now 52 rows.

- 2026-10-22 · **GATE-G7 fleshing (scoped `decompose-spec mode=extend`)** — the operator's
  "Adopt all" (GATE DECISIONS `### Round 4`, 2026-10-22) adopted all 146 brief proposals. The
  five R4.15a–e skeletons fleshed; the two records-conform tickets split by their own fleshing
  notes (~146 acts ≫ the ~900 ceiling): **R4.15a** → BL-33/BL-34 + the ADR-0211 descope ADR;
  insert **R4.15a2** (164c) → BL-35/39 + BL-36; **R4.15b** → BL-37 + BL-30 records + OQ-388;
  insert **R4.15b2** (164f) → BL-38 + the eight spec-text legs; **R4.15c** → the five code legs
  (OQ-468, OQ-430, CF-492, CF-493, OQ-173 legal_hold); **R4.15d** → OQ-332 + DF-S4.2-1 (USD-0
  live fetch); **R4.15e** → OQ-170 kernel-held Ed25519 custody. `R4.15a2`/`R4.15b2` use the
  digit suffix because letters a–e were pre-assigned to the skeleton set while the 164c/164f
  row slots were reserved for exactly this split (the 164-letter-spacing note). Phase-4
  fresh-context review applied: M1 (these manifest rows + this entry), M2 (LEDGER correction +
  `nextTicket: R4.15a`), M3 (OQ-445's L4.2 leg amended onto 164q), MINOR-1–11 (contract
  numbering/act-count/spec-mechanics/OQ-170 ownership/evidence_max_age disambiguation/164s's
  OQ-068 Load line/brief-table reconciliation notes). Round 4 is now **54 rows**; the two
  densest tickets (164f, 164h) carry a split-ready note — further suffix splits are sanctioned
  at run time if their budgets trip. Rows are not renumbered (insert convention).

- 2026-10-23 · **inserted** `164x_L4.6b__replay-effect-runs-contract.md` (id `L4.6b`, row `164x`) between
  164u (L4.6) and 164v (L4.7) — run-time insert (BM-MANIFEST-03): `decompose-spec mode=extend` scoped to
  this one ticket; operator ruling on L4.6's surfaced blocker — "I approve inserting the proposed ticket to
  fix the replay-of-effect-runs contract" (operator chat, received 2026-10-23). Reason: L4.6's live E2E
  capstone surfaced a 3/3-reproducible kernel-contract defect — deterministic replay of effect-dispatching
  runs diverges (`invalid{replay_diverged}`) because the live drive mints the dispatch ceremony events
  (security.permission.decided, action.effect.authorized/prepared, verification.claim/completion) that the
  ReplayGate does not re-mint, skewing the shared mc-N/tc-N/ef-N/d-N/e-N allocator (~4-id skew on the
  anthropic lane). Finding: `docs/build/reports/2026-10-23-live-e2e-capstone.md` §SURFACED BLOCKER. No file
  renamed; no row superseded; round 4 is now 55 rows. LEDGER `nextTicket` → L4.6b.

- 2026-10-23 · **inserted** `165a_R4.16a__e2-python-extension-arms.md` (id `R4.16a`, row `165a`) between
  165 (R4.16) and 166 (GATE-G6) — run-time insert (BM-MANIFEST-03): `decompose-spec mode=extend` scoped to
  this one ticket; operator ruling on GATE-G6's surfaced finding — "ok insert and proceed" (operator chat,
  received 2026-10-23). Reason: R4.16's closure surfaced DF-S1.2-2 + DF-S1.5-3 OPEN — the `e2-python`
  `hir-documents.e2-replay`/`ledger-scenarios.e2-replay` extension cells (`verified_by[]` empty), the gate's
  only blocking finding under the zero-deferral charter. The insert implements the two arms in the e2
  foreign tree (the e3 reference arms exist; USD 0, `foreign-run-verified`). No file renamed; no row
  superseded; round 4 is now 56 rows. GATE-G6's signature re-presents after the rows flip DONE.

- 2026-10-30T03:05:43Z · **Round 5 extension (decompose-spec):** operator requested “Ok. Now run the decompose-spec step and continue” in the current Codex chat; append sequences 168–246, 79 rows including full tail. Baseline main/HEAD/origin main `001490c14a6568972d16a663bb04c07a4255d30d`, R4.18 complete, zero open PR/owed legacy rows. No old contract/row/signature renamed or closed. Current state becomes NOT_STARTED at GATE-G8 with RETURN PASS; lastCompleted remains R4.18. This records planning authorization only; no tooling/product implementation, live execution, publication or merge is authorized by it. [Planning ledger](../build/planning/2026-10-30_evidence-planning-ledger.md).

- 2026-10-30T03:15:54Z · **Round-5 partition review closed:** [independent partition rereview](../build/planning/2026-10-30_evidence-partition-rereview.md) and [coverage/layer rereview](../build/planning/2026-10-30_evidence-coverage-rereview.md) are clean at planning scope. Repairs retain 79 rows/167 unique adopted owners; new GATE-G18/R5.42a supplies separately quoted backend proof before GATE-G11. No implementation, gate signature or new evidence class earned; pending-review banner above is historical draft status, superseded by this review closure.

- 2026-11-06 · **Round-5 extension — S4-completion round (run-time insert, BM-MANIFEST-03):** operator
  verbatim authorizations (operator chat, received 2026-11-06): "insert these into the build plan as
  new ticket(s), then continue driving orchestrate-build over them to the end" + "you can provision
  everything. just make sure we don't forget to deprovision at the end. proceed". Rows 247–251
  appended in chain order after row 246 (DOC5.2 — the build's DONE tail): `247_R5.56__egress-variant.md`
  (sanction the scoped `bridge`-network cell profile as a first-class `PodmanBackend` variant — the S4
  egress run used the scratch `/tmp/s4-helper-egress` binary; `network: false` is hardcoded at
  `crates/hh-helper/src/bin/hh_helper.rs:92`), `248_R5.57__verifier-bound.md` (`swe-bench-astropy-2`'s
  declared verifier bound relaxed as a recorded machinery admission — the 10
  `verifier_unavailable` slots), `249_R5.58__s4-completion.md` (re-execute the 50 inconclusive
  frozen-cohort slots — 40 `image_unavailable:client_build_failed` + 10 `verifier_unavailable` — on the
  provisioned GCE backend `podman-s4-backend`, project `harnessharness-evidence-8d7a99`, under
  `egress_profile: declared_deps` verbatim; fix-git stays `inconclusive{upstream_deleted}`),
  `250_GATE-G19__efficacy-ruling.md` (STOP — the operator rules the efficacy-inference admission:
  complete-cohort vs bounded-inference on the executed base), `251_R5.59__efficacy-closure.md`
  (efficacy verdict + study recompute + the mandatory verbatim GCE deprovision receipt + round
  closure). Reason: the S4 confirmation cohort stands partial 250/300 — 50 honest inconclusive slots
  the local backend could not lift (client-build OOM/ENOSPC/deb404/deleted upstream + astropy's
  verifier bound). No file renamed; no row superseded; round 5 is now 87 rows (79 decomposed + 3
  suffix inserts + these 5); the chain's end sequence is 251. LEDGER `nextTicket` → `R5.56` (the DONE
  terminal state re-opens honestly at 247); chainTip → `codex/harnessharness-s4-completion-manifest`
  (branch off `origin/main` `9f952d02`; the cited parity/S4 evidence records land via
  `codex/harnessharness-evidence-s3-s4`, PR #283). Guard `tail-roles` repaired to tail-presence for
  authorized post-tail extension rows (OPEN FINDING, this branch).

- 2026-11-07T05:25:31Z · **Round 6 extension — experiments first pass (decompose-spec mode=extend):** operator authorization verbatim (planning conversation, 2026-11-07): "I want you to continue on until you're totally done, the new tickets are inserted, there's a new PR with the changes, and I can let ~/MetaHarness-harnessharness Devin session know the new tickets and build files and so on have been added and we're safe to resume". Spec ratified under Q-X20 ("Ratify with recorded defaults (Recommended)"). Rows 252–325 (74) appended after row 251 under the `### Round 6` banner; no existing file renamed, no row superseded, no gate pre-signed. LEDGER: round 6, nextTicket GATE-G20 (RETURN PASS until the operator dispositions it), lastCompleted R5.59, chainTip `main` (the round-5 tips no longer resolve locally). This records planning authorization only; no implementation, provisioning, spend, publication or merge is authorized by it.

- 2026-11-16T00:30Z · **inserted** rows `309i`–`309o` (ids `R6.45i`, `R6.45j`, `R6.45k`, `GATE-G28i`, `R6.45l`, `GATE-G28j`, `R6.45m`) between `309h` (R6.45h, Wc8) and `309` (GATE-G29) — the H-allow hardening insert under operator ruling R-2 (decompose-spec mode=extend, orchestrate-build §2.4; insert spec `docs/build/planning/2026-11-15_hallow-hardening-insert` sha256 `ff39c66f9f41cf6ffc6430e340c098c2fbbd3620d7e0b0059bb47c4bb8c22a6b`). Rows: `309i` intervention records ($0), `309j` cell fidelity D15/D17/D18/D19 ($0), `309k` egress hardening D8–D14 + the `egress-real-clients` leg + D16/epoch-4 ($0), `309l` GATE-G28i PROV-SMOKE envelope (R-3), `309m` R6.45l smoke loop (≤ 3 windows, Σ ceilings ≤ $3.50), `309n` GATE-G28j PROV-Wc9, `309o` R6.45m Wc9 skeleton. **309i-stub reconciliation:** the unmerged Wc9-stub `309i_R6.45i__wc9-run` (R6.45h PR #391) is superseded — Wc9's body is `309o_R6.45m__wc9-run.md`; the stub is renamed/deleted at the post-#391 rebase. No other file renamed; no landed row superseded; no gate pre-signed. Reported for operator preview before any dispatch. LEDGER `nextTicket` → `R6.45i`.

- 2026-11-16T19:30Z · **inserted** rows `309p`–`309q` (ids `GATE-G28k`, `R6.45n`) between `309o` (R6.45m, Wc9) and `309` (GATE-G29) — the post-repair diagnostic insert under GATE-G30's recorded `re-scope{harden-again}` disposition (LEDGER GATE DECISIONS row; operator verbatim "I authorized, proceed" 2026-11-16). Rows: `309p` GATE-G28k diagnostic smoke envelope gate (≤ 2 windows, each ≤ 1 250 000 µ$, Σ ≤ 2 500 000 µ$), `309q` R6.45n diagnostic smoke skeleton (fleshes after GATE-G28k). No other file renamed; no landed row superseded; no gate pre-signed — GATE-G28k's readout is presented PENDING for the operator's answer.

- 2026-11-16T23:55Z · **inserted** rows `309r`–`309s` (ids `GATE-G28l`, `R6.45o`) between `309q` (R6.45n, diagnostic smokes — both windows spent) and `309` (GATE-G29) — the re-proof insert under GATE-G29's recorded operator ruling (route to a re-proof PROV gate; neither `full` nor `fallback` recorded). Rows: `309r` GATE-G28l PROV-Wc10 gate (ceiling 3,193,860 µ$, quote `pq-a2d99ef16c6c3814`, `verbatim_sha256` all-zeros pending the stamp), `309s` R6.45o Wc10 skeleton (fleshes after GATE-G28l). No other file renamed; no landed row superseded; no gate pre-signed — GATE-G28l's readout is presented PENDING for the operator's answer.

- 2026-11-20T19:30Z · **Round 7 extension — §8.x second pass (decompose-spec mode=extend):** operator authorization verbatim (GATE-G34 readout, PASSED 2026-11-20; ADR-0454): "O1 approve, O-2 i'm not sure, O-3 approved, yes fold in BL-50. go". Rows 326–338 (13) appended after row 325f under the `### Round 7` banner (`tail=minimal`): `326_R7.1`, `327_R7.2`, `328_GATE-G35` (G-P4-X), `329_R7.3` (X0/X1 skeleton), `330_R7.4`, `331_GATE-G36` (G-P4-C), `332_R7.5` (confirmation skeleton), `333_R7.6`, `334_HUMAN-H21`, `335_CAP7.1`, `336_CAP7.2` (O-3 + BL-50 + reconciliation closure), `337_GATE-G37` (acceptance), `338_DOC7.1`. No existing file renamed, no row superseded, no gate pre-signed. LEDGER: `round` → 7, `nextTicket` → `R7.1`; `chainTip` stays `codex/harnessharness-r6.53`. This records planning authorization only; no implementation, provisioning, spend, publication or merge is authorized by it — the windows' envelopes are declared in their skeletons and stop at GATE-G35/GATE-G36.
- 2026-11-26T09:00Z · **Round-7 post-round extension — publication + backlog closeout (operator-directed):** operator authorizations verbatim in the same CLI session — publish: "We should publish what we have so far and later we can follow up and  publish updated results when they're ready" (verbatim_sha256 `e2773490…`); transcripts: "Perhaps we defer on the sanitized p4c archive in HF and do packet-only for now" (`aa273de7…`); DF-R7.1-2 probe: "I authorize up to $25 of spend in advance. If it's estimated to be more than that, you can raise to me for re-authorization" (`a312b4a9…`); a second confirmation attempt deferred ("Defer decision" — inconclusive stands, no new envelope drafted). Rows 339–342 (4) appended after row 338: `339_GATE-G38` (publication authorization — readout presented and signed by the same rulings), `340_R7.7` (publication leg), `341_R7.8` (machinery-debt sweep), `342_R7.9` (DF-R7.1-2 unblock + conditional probe window). No existing file renamed, no row superseded. The $25 probe authorization is a spend bound, not a new confirmation envelope — GATE-G38 authorizes publication only; the retry decision stays deferred by the operator's verbatim.

- 2026-11-28T20:30Z · **Round-7 post-tail extension — P4-C completion window (operator-directed):** operator structured rulings recorded 2026-11-28 — retry shape "Complete standing manifest (rec)" (verbatim_sha256 `353c72d5…`: re-run the 3 unresolved cells' slots under an amendment envelope; the executed record stays append-only, the contrast recomputes under a completion record — post-hoc labelled); round-8 spine "P4-C line continues (rec)" (`b2983dab…`); transcript upload authorized + landed same-session (PR #429). Rows 343–344 (2) appended: `343_GATE-G39` (completion-envelope gate — spend act, readout presented PENDING for the operator's answer), `344_R7.10` (completion run + fold + republication, fleshes after GATE-G39). No existing file renamed, no row superseded, no gate pre-signed. The ≤$25 probe-window bound (`a312b4a9…`) does NOT cover this envelope — the completion ceiling is declared in GATE-G39's readout. This records planning authorization only; no provisioning or spend is authorized by it.

- 2026-11-30T02:11:22Z · **Round 8 extension — launch readiness (decompose-spec mode=extend; tail=minimal):** spec `docs/launch-spec.md` canonical v1.0, ratified under Q-L74 (sha256 `326d89f3c24b6323a3a7bfe273768d9dc4320532aa6b5efc87e653b89bf10565`); frozen hand-off `docs/launch-decomposition-prompt.md`. Rows 345–401 (57) appended after row 344 under the `### Round 8` banner: 38 R8 tickets (R8.36 a skeleton), CAP8.1, CAP8.2, DOC8.1, GATE-G40…G48, HUMAN-H22…H28. No existing file renamed; no row superseded; no gate pre-signed; no `## Spec amendments applied` line written (Appendix F lines land with their owning units). Coverage register `docs/build/planning/2026-11-30_round8-coverage.{md,json}` (522/522 ids owned once); partition record `docs/build/planning/2026-11-30_round8-decomposition.md`. LEDGER: `round: 8`, `nextTicket: GATE-G40`. Phase-4 fresh-context split review pending.

- 2026-12-02T05:44:35Z · **inserted** `358a_R8.13a__deferrals-reconciliation.md` (id `R8.13a`, row `358a`) between R8.13 (row 358) and R8.14 (row 359) — run-time insert (BM-MANIFEST-03): `decompose-spec mode=extend` scoped to this one ticket; Phase-4 fresh-context review recorded in `docs/build/planning/2026-12-02_R8.13a-deferrals-findings.md` § Phase-4 review record (verdict revise; 9 findings folded into the contract; the DF-R7.1-2 and DF-R6.32-1 rulings re-raised to the operator because their premise misread the row evidence, and the recorded re-ruling is a dispatch precondition in the contract). Authorization: LEDGER GATE DECISIONS rows received 2026-12-01T22:21:39Z ("Reconcile HH first (Recommended)" — agent-skills PR #16 on hold) and 2026-12-02T05:40:01Z ("Insert a ticket after R8.13 (Recommended)"; DF-R7.1-2 "OPEN (Recommended)"; DF-R6.32-1 "WONTFIX (Recommended)"; scope "Same pass (Recommended)"). Reason: PR #16 widens the build-memory validator to judge `DF-` rows and reports 32 `deferrals` violations here (status notes as rows, 6-cell rows, code-span pipes, one non-standard `CLOSED`, three DONE rows read OPEN on passed gates), plus 19 rows read with the wrong status; the fix is additive dated edits only (findings copy `docs/build/planning/2026-12-02_R8.13a-deferrals-findings.md`). Records-only, $0, owns no `REQ-L` id; the coverage register is unchanged. No file renamed; no row superseded; no gate pre-signed; Round 8 is now 58 rows. LEDGER `nextTicket` → `R8.13a`.

- 2026-12-04T21:48:26Z · **inserted** rows `368a`–`368d` (ids `R8.21a`, `R8.21b`, `R8.21c`, `R8.21d`) between GATE-G42 (row 368, PASSED) and R8.22 (row 369) — the GATE-G42 scoped insert (BM-MANIFEST-03): `decompose-spec mode=extend` scoped to four rows: `368a_R8.21a__loopback-fixture-hardening.md` (S; DF-R8.5-1), `368b_R8.21b__external-reference-v2.md` (M; DF-R8.17-1), `368c_R8.21c__public-specimen-site-residuals.md` (M; DF-R8.15-3, DF-G41-1; writes the REQ-LB-238 ADR and its `## Spec amendments applied` line at landing), `368d_R8.21d__claims-trace-history.md` (S; the history-region part of DF-R8.12-1, whose exit stays with R8.32). Partition, order (368a → 368b → 368c → 368d: CI stability first, the two `scripts/site` rows stacked, the trace measured last) and the Phase-4 fresh-context review (verdict revise; 1 blocker, 3 major, 8 minor, all dispositioned): `docs/build/planning/2026-12-04_G42-insert-review.md`. Two operator questions are dispatch preconditions recorded in the contracts: 368b (which HH interval chart (k) draws) and 368d (how result numerals in the results index's GATE-G38 history region are bound). Authorization: LEDGER GATE DECISIONS rows received 2026-12-03T00:37:26Z (Q2, Q3), 2026-12-03T17:27:22Z ("Real published figure (Recommended)"; "One deferral, fix before G43 (Recommended)"), 2026-12-03T19:19:05Z ("Scoped insert before R8.22 (Recommended)"), 2026-12-03T22:40:02Z ("Exempt pinned history only (Recommended)"), 2026-12-04T21:21:23Z ("Add hardening row (Recommended)"; "Insert, then I review (Recommended)"). Records-only, $0; owns no `REQ-L` id (the coverage register is unchanged). No file renamed; no row superseded; no gate pre-signed; no dispatch authorized — the operator reviews the rows first. Round 8 is now 62 rows. LEDGER `nextTicket` → `R8.21a`.

- 2026-12-07T18:39:46Z · **inserted** `369a_R8.22a__dataset-card-correction.md` (id `R8.22a`, row `369a`) between R8.22 (row 369, landed) and GATE-G43 (row 370, pending) — run-time insert (BM-MANIFEST-03): `decompose-spec mode=extend` scoped to this one ticket; Phase-4 fresh-context review recorded in `docs/build/planning/2026-12-07_G43-insert-review.md` § Phase-4 review record (verdict revise; 1 blocker, 3 major, 7 minor, 2 nit, all dispositioned in the contract). Authorization: LEDGER GATE DECISIONS pre-authorization 2026-12-07T17:58:55Z ("Insert row before GATE-G43 (Recommended)"), with the rulings of 2026-12-04T21:15:07Z, 2026-12-07T14:26:06Z and 2026-12-07T14:40:03Z. Scope: the GATE-G42 removal ruling on the live dataset card (DF-R8.22-1, which this row owns and closes); act lines for the new act DS-4 (rollback DS-4R) in a dated append to the GATE-G42 readout (REQ-LD-150 owning gate; the insert's decision, redirectable at dispatch), a review append to the GATE-G43 readout (Status stays PENDING). Proposed size S; CI full; $0; owns no `REQ-L` id (the coverage register is unchanged). No file renamed; no row superseded; no gate pre-signed; no dispatch authorized — the operator reviews the row first, and DS-4 needs its own per-act confirmation inside the ticket. Round 8 is now 63 rows. LEDGER `nextTicket` → `R8.22a`.

- 2026-12-08T01:10:27Z · **inserted** `370a_R8.22b__landed-state-readiness.md` (id `R8.22b`, row `370a`) between GATE-G43 (row 370, PASSED) and R8.23 (row 371) — run-time insert (BM-MANIFEST-03): `decompose-spec mode=extend` scoped to this one ticket; probe reproduction and Phase-4 fresh-context review recorded in `docs/build/planning/2026-12-08_R8.22b-insert-review.md`. Authorization: LEDGER GATE DECISIONS pre-authorization 2026-12-08T00:37:43Z ("Insert R8.22b first (Recommended)"), with the ruling of the same time ("Listed path (Recommended)": the project.py FILES removal stays a listed path of R8.23's commit C). Reason: R8.23 stopped before commit C (docs/build/runs/R8.23.md) — the landed state fails ten site batteries, test_reader and check-site in both profiles, and the generator needs a guard. Scope: a landing rehearsal that applies commit C's change set to a scratch clone and runs the batteries and check-site in both profiles (R8.23 reuses it); the sitepages.py per-trial guard (REQ-LB-302); the eleven batteries tested in both states under one state predicate (BM-TEST-01); check-site findings 1 (HF label rule: page and checker, reading Q1 for the operator), 2 (/spend/ availability: checker), 3 (sitemap lastmod: generator) and 4 (specimen values: fixture). Proposed size M; CI full; $0; owns no `REQ-L` id (the coverage register is unchanged); no pinned input, plan, overlay fixture or authorized draft changed, so the GATE-G43 signature stands. No file renamed; no row superseded; no gate pre-signed; no dispatch authorized — the operator reviews the row and answers Q1 and Q2 first. Round 8 is now 64 rows. LEDGER `nextTicket` → `R8.22b`; `chainTip` → `claude/harnessharness-r8.23-insert`.

- 2026-12-08T15:47:12Z · **inserted** `372a_R8.24a__checker-temp-cleanup.md` (id `R8.24a`, row `372a`) between R8.24 (row 372, done; PR #469 merged as 06193b0a) and R8.25 (row 373) — run-time insert (BM-MANIFEST-03): `decompose-spec mode=extend` scoped to this one ticket; insert-time measurement and Phase-4 fresh-context review recorded in `docs/build/planning/2026-12-08_R8.24a-insert-review.md` (verdict revise; 0 blocker, 6 major, 7 minor, 4 nit, all dispositioned in the contract; M6 kept narrowed and raised as Q1). Authorization: LEDGER GATE DECISIONS pre-authorization 2026-12-08T13:41:19Z ("Insert a fix row now (Recommended)"); the operator declined bulk deletion of the shared temp folder, so no row deletes existing leftovers. Reason: host disk fell to 0.14 GB about 2026-12-08T09:45Z; R8.24 measured checkers that never remove their temp files (`docs/build/runs/R8.24.md`). Scope: L1 check-claims-trace.sh --head (exec loses the EXIT trap; caller --out, Q1), L2 check-site.sh mkdtemp, L3 test-check-site.sh hh-pub-, L4 four site batteries, L5 publish-order.sh .order, L6 check-docsrs.sh per-crate logs (a failing crate's printed log is kept), L7 the supplement guard's stock-checker sidecar, L8 two gce-backend batteries; one helper-observed leg per leaker; the ci.yml script commands wrapped in place; one ADR. Proposed size S (about 280–480 lines); CI full; $0; owns no `REQ-L` id (no spec requirement owns tooling temp hygiene; the coverage register is unchanged). No file renamed; no row superseded; no gate pre-signed; dispatch is pre-authorized by the same row after the coordinator checks the insert. Round 8 is now 65 rows. LEDGER `nextTicket` → `R8.24a`; `chainTip` stays `claude/harnessharness-r8.24a-insert`.

- 2026-12-10T07:28:43Z · **inserted** `382a_R8.31a__claims-binding.md` (id `R8.31a`, row `382a`) between HUMAN-H23 (row 382, DONE; launch candidate 078b5153) and R8.32 (row 383, blocked at L-4) — run-time insert (BM-MANIFEST-03): `decompose-spec mode=extend` scoped to this row and the merge checkpoint after it; insert-time reading and Phase-4 fresh-context review recorded in `docs/build/planning/2026-12-10_R8.31a-insert-review.md` (verdict revise; 1 blocker, 4 major, 7 minor, 3 nit, all accepted and folded into the contracts). Authorization: LEDGER GATE DECISIONS 2026-12-10T07:03:06Z ("Insert a fix row (Recommended)"; planning only, dispatch needs a separate operator answer), with the strict ruling of 2026-12-01T21:11:07Z ("Bind all, stay strict (Recommended)"). Reason: R8.32's claims trace at 078b5153 read fail{untraced}, 159 numerals untraced (101 site, 58 reader docs; record `docs/build/reports/launch/2026-12-10-claims-trace-078b5153.json`). Scope: bind each numeral by a generated region that check-site recomputes or a registered label (site), or by a claim marker or an NR row citing a committed dated record (reader docs); a per-numeral mutation case; checker changes only with a no-loosening proof; no exemption and no L-4 change; `check-claims-trace.sh --head` reads pass at the final commit; one ADR; Q1 (rewording reader-doc numerals that state no record fact) for the operator. Proposed size M (about 700–1,200 lines); CI full; $0; owns no `REQ-L` id (the coverage register is unchanged). No file renamed; no row superseded; no gate pre-signed; no dispatch authorized. LEDGER `nextTicket` → `R8.31a`; `chainTip` stays `claude/harnessharness-r8.32`.

- 2026-12-10T07:28:43Z · **inserted** `382b_HUMAN-H29__merge-checkpoint-2b.md` (id `HUMAN-H29`, row `382b`) between R8.31a (row 382a) and R8.32 (row 383) — run-time insert under the same ruling ("then its PR merges at a merge checkpoint giving a new launch commit, and R8.32 is re-dispatched at that commit"): a HUMAN marker that applies HUMAN-H23's spec exit cell to the stack through R8.31a and records the new launch-commit candidate and its Pages run in `docs/build/readouts/HUMAN-H29.md` (DONE or DECLINED); a new row rather than a re-run inside HUMAN-H23's signed DONE readout, which stays unedited (planning record § The merge-checkpoint row). Dated note on contract 383 (chain order R8.31a → HUMAN-H29 → R8.32; R8.32 runs at the HUMAN-H29 candidate). Round 8 is now 67 rows.

- 2026-12-10T19:06:59Z · **inserted** `382c_R8.31b__start-page-reader-fixes.md` (id `R8.31b`, row `382c`) between HUMAN-H29 (row 382b, DONE; launch candidate 4c5ccd9c) and R8.32 (row 383, blocked at L-5) — run-time insert (BM-MANIFEST-03): `decompose-spec mode=extend` scoped to this row and the merge checkpoint after it; insert-time reading, the reader-prompt derivation, the dry-read decision and the Phase-4 fresh-context review (verdict revise; 0 blocker, 3 major, 7 minor, 4 nit, all accepted and folded in) are in `docs/build/planning/2026-12-10_R8.31b-insert-review.md`. Authorization: LEDGER GATE DECISIONS 2026-12-10T18:54:40Z ("Docs-fix row + new round (Recommended)"; planning only, dispatch needs a separate operator answer), with the same-time rulings on RV-24 ("Fetch-only meets intent (Recommended)") and the next R8.32 attempt ("Measure everything (Recommended)"). Reason: cold-reader round 1 at 4c5ccd9c failed (record `docs/build/reports/launch/2026-12-10-cold-reader.json`): critical question 2 partial in all three valid sessions (the Phase 2 caveat dropped), others correct 2, 3 and 3 of 6. Scope: the Phase 2 caveat in the registered Phase 2 title (or a registered copy field rendered with that card) shared by the README findings block and the site home, pinned by a check with a mutation case; questions 6, 7, 8 and 10 answered on a start page by true, sourced statements (the spend total on the home only through `spend.total@1`); registered sentences, `inputs.json`, the kit and the prompts unchanged; no key, question or question-shaped line copied; start pages grow at most 100 fetched-equivalent words (operator Q1: the word budget); no reader or grader run; one ADR. The fixed prompts were committed by this insert: `docs/build/reports/launch/2026-12-10-cold-reader-prompt-reader-v3.txt` (sha256 aaafbd07…) and `…-grader-template.txt` (sha256 057a5a48…), each with a `.sha256` sidecar. Proposed size S (about 200–450 lines); CI full; $0; owns no `REQ-L` id (the coverage register is unchanged). No file renamed; no row superseded; no gate pre-signed; no dispatch authorized; Q1 (the word budget) and dispatch are for the operator. LEDGER `nextTicket` → `R8.31b`; `chainTip` stays `claude/harnessharness-r8.32b`.

- 2026-12-10T19:06:59Z · **inserted** `382d_HUMAN-H30__merge-checkpoint-2c.md` (id `HUMAN-H30`, row `382d`) between R8.31b (row 382c) and R8.32 (row 383) — run-time insert under the same ruling ("then merge, new launch commit, R8.32 runs round 2"): a HUMAN marker that applies HUMAN-H23's spec exit cell to the stack through R8.31b and records the new launch-commit candidate and the Pages run that deployed it in `docs/build/readouts/HUMAN-H30.md` (DONE or DECLINED); a new numeric row, as HUMAN-H29 was, because marker ids are digits only and HUMAN-H23's and HUMAN-H29's signed readouts stay unedited. Dated note on contract 383: chain order R8.31b → HUMAN-H30 → R8.32; round 2 of 3 at the HUMAN-H30 candidate with new sessions and a new record file; the fixed prompts used verbatim; round 1's validity rule; RV-24 by the fetch-only manifest, recorded as a deviation by ruling; measure every item, draft nothing as passed; a non-critical-only L-5 shortfall stops for the operator. Round 8 is now 69 rows.

- 2026-12-11T21:03:52Z · **inserted** `382e_R8.31c__spend-floor-note-fit-and-terms-reread.md` (id `R8.31c`, row `382e`) between HUMAN-H30 (row 382d, DONE; launch candidate 5c686543) and R8.32 (row 383, blocked at L-1 and L-7) — run-time insert (BM-MANIFEST-03): `decompose-spec mode=extend` scoped to this row and the merge checkpoint after it; root cause, insert-time reading, the terms window and the Phase-4 fresh-context review are in `docs/build/planning/2026-12-11_R8.31c-insert-review.md`. Authorization: LEDGER GATE DECISIONS 2026-12-11T20:50:40Z ("Insert a site-fix row (Recommended)"; planning only, dispatch needs a separate operator answer), with the same-time rulings "Carry round 2 if unchanged (Recommended)" and "Run once ~30 GiB is free (Recommended)" (both bind R8.32 attempt 4). Reason: S-8 review run 3 at the 5c686543 deployment read `red{A2,rubric}` (record `docs/build/reports/site-review/2026-12-11-review-run-3.json`): the five floor notes in the /spend/ compact chart run past its edge at 390 px (4 shots) and 320 px (2 probes). Root cause: the kernel's below-floor branch writes the note at the track start with no width check, bypassing REQ-LB-214's placer and fallback; at 0.6 em × 13 px the 43-character note ends at 345.4 in a 340-wide viewBox. Scope: the note wrapped inside the track (text, data table and wide render unchanged), a kernel test that fails without the fix and a chart-audit check (landed only if clean apart from the five notes); the REQ-LE-017 re-read appended to `docs/results/terms-record.json` (REQ-LE-132's ≤ 14 days before posting; each latest observed equals date_text, as the codec requires; the gateway entry's label per Q2; a material update stops for the operator); README and site home byte-identical; a local S-8 run over the public profile with 0 findings, no review record. Phase-4 review revise (1 blocker, 2 major, 5 minor, 3 nit, all accepted). Proposed size S (about 80–220 lines); CI full; $0; read-only GETs of the seven terms URLs; owns no `REQ-L` id (the coverage register is unchanged). Operator questions Q1 (the gateway quote's form) and Q2 (the gateway entry's label). No file renamed; no row superseded; no gate pre-signed; no dispatch authorized. LEDGER `nextTicket` → `R8.31c`; `chainTip` stays `claude/harnessharness-r8.32c`.

- 2026-12-11T21:03:52Z · **inserted** `382f_HUMAN-H31__merge-checkpoint-2d.md` (id `HUMAN-H31`, row `382f`) between R8.31c (row 382e) and R8.32 (row 383) — run-time insert under the same ruling ("then a merge checkpoint and R8.32 attempt 4"): a HUMAN marker that applies HUMAN-H23's spec exit cell to the stack through R8.31c and records the new launch-commit candidate and the Pages run that deployed it in `docs/build/readouts/HUMAN-H31.md` (DONE or DECLINED); a new numeric row, as HUMAN-H29 and HUMAN-H30 were. Dated note on contract 383 (third): chain order R8.31c → HUMAN-H31 → R8.32 attempt 4; every item measured at the new commit, with the official S-8 run 4 against its deployment; L-5 carries round 2 only on a recorded byte-identity check of the README and the normalized site home against 5c686543, else round 3 with new sessions; the cargo battery starts only at about 30 GiB free confirmed by the factory poller, build then Test first, with the 10 GiB stop guard, and waits and asks rather than skipping; L-8 records the terms posting-window end. Round 8 is now 71 rows.

- 2026-12-14T18:08:33Z · **inserted** `382g_R8.31d__removability-facade-carve-out-and-hf-token-shape.md` (id `R8.31d`, row `382g`) between HUMAN-H31 (row 382f, DONE; launch candidate 09e64b2c) and R8.32 (row 383, blocked at L-7 and L-8) — run-time insert (BM-MANIFEST-03): `decompose-spec mode=extend` scoped to this row and the merge checkpoint after it; root causes, insert-time reading, the token-shape sources, the CI-wiring decision and the Phase-4 fresh-context review are in `docs/build/planning/2026-12-14_R8.31d-insert-review.md`. Authorization: LEDGER GATE DECISIONS 2026-12-14T17:52:44Z ("Carve-out in an insert row (Recommended)", "Tighten the pattern, same row (Recommended)", "Plan the insert (Recommended)"; planning only, dispatch needs a separate operator answer). Reason: R8.32 attempt 4 at 09e64b2c (record `docs/build/reports/launch/2026-12-14-battery-09e64b2c.json`; ADR-0493): B15 `check-removability.sh` rc 1, seven legs failing only on the facade `hharness`'s ten edges (since L4.5, ADR-0380; REQ-XC-101 asked for a carve-out that was never written), and the L-8 new-record `hh-secret-scan` rc 1 on two `hf_token` hits that are CI step labels. Scope: one carve-out constant naming exactly the ten facade edges (keyed on name and manifest path; the C4 edges only while optional; a stale entry fails), an `--edges-only` metadata mode and a self-test whose ten mutations prove every other crate's edge still fails, proposed for CI in one full-mode step (Q1 pending; the full script stays local battery command B15); the `hf_token` row tightened to a body that starts with at least 20 alphanumerics, HF's `hf_oauth_` spelling, or one lower-case word and `_` before at least 20 alphanumerics (today's prefix, boundary, minimum and kept spans unchanged; no gained match), proved by a differential test against today's matcher, the five registry fixtures re-derived and still caught, a tracked-tree corpus diff with no gained hit and an independent review leg, the existing hh-secrets tests unedited, and the dataset-scan census mirror in lockstep; README, site generator and normalized site output unchanged; the scan over files added since v0.2.0 exits 0 and the full `check-removability.sh` passes at the final code commit, the latter only after the relayed 30 GiB confirmation (wait and ask, never skip). Proposed size S (about 350–600 lines, split point named); CI full; $0; one read-only GET of the pinned upstream fixture file; owns no `REQ-L` id (the coverage register is unchanged). Operator questions Q1 (where the removability check runs), Q2 (the published 0.2.0 scanner keeps the old rule) and Q3 (the tenth facade edge, fleet-adapter). No file renamed; no row superseded; no gate pre-signed; no dispatch authorized. LEDGER `nextTicket` → `R8.31d`; `chainTip` stays `claude/harnessharness-r8.32d`.

- 2026-12-14T18:08:33Z · **inserted** `382h_HUMAN-H32__merge-checkpoint-2e.md` (id `HUMAN-H32`, row `382h`) between R8.31d (row 382g) and R8.32 (row 383) — run-time insert under the same ruling ("a merge checkpoint gives a new launch commit that also absorbs Dependabot #492"): a HUMAN marker that applies HUMAN-H23's spec exit cell to the stack through R8.31d and records the new launch-commit candidate (containing main's `43c65d5b`) and the Pages run that deployed it in `docs/build/readouts/HUMAN-H32.md` (DONE or DECLINED); a new numeric row, as HUMAN-H29, HUMAN-H30 and HUMAN-H31 were. Dated note on contract 383 (fourth): chain order R8.31d → HUMAN-H32 → R8.32 attempt 5; every commit-specific item re-measured at the new commit (L-1 deploy verify and S-8 run 5, L-2 in full noting the post-tag `hharness-secrets` change, L-3, L-4, the whole L-7 battery in a new record, L-8 with the scanner built at the launch commit, L-9, L-11, L-12, L-13, L-15, L-16); L-5 carries round 2 on the same byte check against 5c686543 only with the operator's confirmation at the attempt-5 dispatch (the 2026-12-11T20:50:40Z ruling named the next launch commit), else round 3, L-6 re-checked and carried if no documented command changed, S-8 run 4 does not carry without a new ruling; the cargo battery starts only at about 30 GiB free confirmed by the factory poller, build then Test, 10 GiB guard, the poller's stop obeyed, wait and ask rather than skip; the terms window still ends 2026-12-25T21:29:30Z; the schedule risk recorded. Round 8 is now 73 rows.

- 2026-12-15T18:48:27Z · **inserted** `383a_R8.32f__kit-authorship-correction.md` (id `R8.32f`), `383b_HUMAN-H33__merge-checkpoint-2f.md` (id `HUMAN-H33`) and `383c_R8.32g__reopened-item-remeasurement.md` (id `R8.32g`) between R8.32 (row 383, DONE) and HUMAN-H24 (row 384, PENDING) — run-time insert (BM-MANIFEST-03): `decompose-spec mode=extend` scoped to these three rows; reasons, the item-by-item table, the questions and the Phase-4 fresh-context review are in `docs/build/planning/2026-12-15_R8.32f-insert-review.md`. Authorization: LEDGER GATE DECISIONS 2026-12-15T18:33:16Z and 18:37:49Z (the kit's authorship lines "are corrected by PR before GATE-G45 is signed, which makes a new launch commit and reopens the affected items (REQ-LE-136)"); planning only, each dispatch needs a separate operator answer. Reason: the public kit says no agent writes a post, and the day-0 HN title, HN body and X thread were drafted by an agent and approved by the operator. Ids start at `f` because R8.32's attempts used branches `r8.32b` to `r8.32e`. Dated notes on contracts 384 and 385 (chain order, the moved launch commit, the repeated trace). Proposed size XS and XS; CI records; $0; no `REQ-L` id owned (the coverage register is unchanged). Operator questions Q1 (L-7 battery), Q2 (carries), Q3 (the Hacker News guideline), Q4 (kit images) and Q5 (courtesy-note sentence). No file renamed; no row superseded; no gate pre-signed. LEDGER `nextTicket` → `R8.32f`; `chainTip` stays `claude/harnessharness-h24`. Round 8 is now 76 rows.

- 2026-12-16T03:10:57Z · **moved** row 388 (`388_R8.34__dx1-machinery-1.md`, id `R8.34`) from below R8.33 (row 387) to between GATE-G45 (row 385, PASSED) and HUMAN-H25 (row 386, PENDING), by operator approval (LEDGER GATE DECISIONS 2026-12-16T03:10:57Z); the insert rules (BM-MANIFEST-03) do not cover a move. No row is added, renumbered, renamed or superseded, and Round 8 stays 76 rows. Contract 388's `Depends on` changes from `R8.33` to `GATE-G45`, with a dated note. Reason: the operator posts at a time of their choosing, and R8.34 is offline, USD 0 and takes no input from HUMAN-H25 or R8.33. This departs from a placement ratified with the plan (launch spec §2.4, §7.2.3 item 8). R8.35 and every later row keep their places. The merge of R8.34 does not wait for HUMAN-H25, and the launch freeze is waived (same time). A correction insert (`385a…`, OQ-3) goes above the moved row. If HUMAN-H25 lands while R8.34 is not landed, the row moves back and `Depends on` is restored. Record: `docs/build/planning/2026-12-16_R8.34-order-review.md`; its merge-hold wording is replaced by the ruling.

- 2026-12-16T05:54:23Z · **moved** rows 389 to 397 (R8.35, HUMAN-H26, GATE-G46, R8.36, HUMAN-H27, R8.37, GATE-G47, R8.38, HUMAN-H28) from below R8.33 (row 387) to between R8.34 (row 388, landed) and HUMAN-H25 (row 386, PENDING), by operator approval (LEDGER GATE DECISIONS 2026-12-16T05:54:23Z); the insert rules (BM-MANIFEST-03) do not cover a move. Their order among themselves and every `Depends on` line stay. No row is added, renumbered, renamed or superseded, and Round 8 stays 76 rows. This replaces the line above that says R8.35 and every later row keep their places. Reason: the operator does not want the build to wait for the launch posts, and no row of the block takes an input from HUMAN-H25 or R8.33; the launch freeze that held the window back is waived (ADR-0499). Every gate keeps its stop, and spend still needs GATE-G46. **When HUMAN-H25 closes**, the coordinator moves rows 386 and 387 up to the next open position at a ticket boundary, so that the day-7 record is not delayed. **Launch texts:** the approved X thread says that the run that would test the egress cause has not been made. If the operator has not posted when GATE-G46 is presented, the coordinator says so in that presentation, and the affected texts are changed, traced and approved again before they are posted.

- 2026-12-16T06:00:22Z · **added to the line above** after its independent review (one fresh-context sub-agent on `fdd23b4a`; verdict "revise": two major, six minor, one nit; the order and the guard routes were found sound). (1) **Public text that the window makes false**, besides the X thread: the write-up that the posts link to (`docs/results/2026-12-16-first-results.md`, two passages), `docs/launch/answer-notes.md` A1 and `docs/launch/courtesy-note.md`; the site's `pending{operator_spend_gate}` goes stale when GATE-G46 passes (L-15). So the trigger is GATE-G46 being signed. If the operator has not posted by then, the coordinator asks them to post first, or has those surfaces and the texts corrected, checked and approved again before any post. (2) **Every merge of the block that changes a public surface** before the operator has posted (R8.35, R8.38 and any merge at HUMAN-H28) has the same rule as R8.35: the coordinator sets a hold on posting before the merge, repeats the affected launch checks, then clears the hold. (3) **Rows 386 and 387 move up only between tickets**: the guard fails on `nextTicket` if they move while a ticket is in flight. The move was tested at each of eight boundaries. (4) **CAP8.1** now also depends on R8.33, which only its position protected. (5) The freeze wording in contract 391 and in the Round 8 scope paragraph is read with the waiver (ADR-0499). (6) Accepted cost: freezing the pre-registration before launch feedback may mean a dated amendment or a second mint; the operator was told.

- 2026-12-21T18:08:43Z · **fleshed** `392_R8.36__dx1-window.md` (id `R8.36`, row 392) in place, skeleton → ticket, under GATE-G46 PASSED (operator 2026-12-21T17:57:46Z, "I sign GATE-G46 as PASSED (Recommended)", verbatim_sha256 `908268c8…`; LEDGER GATE DECISIONS 2026-12-21T17:57:46Z) — the scoped `decompose-spec` insert that REQ-LH-043 and the §7.3.1 gate row name, on the R7.3 / R7.5 / R6.45o precedent (6211031c, 1d89a5a3, 51cdc71b). Same id, sequence, slug and `Depends on` (GATE-G46); no row is added, renumbered or superseded, and Round 8 stays 76 rows. The body carries the envelope verbatim (A3 F15 words, total ≤ 25.00 USD, reserve not pre-authorized, quotes `744f17fa…` and `pq-fd4bb9071ee3c815`, the hard-cap formula, pre-registration `58302b90…`, project `hh-dx1-5e7a09`, the DS-2 act-confirmation `e1a965d1…`), the run order with its stop points, the operator facts (auto-reload on, alerts notify only, never the gcloud default project, env file for presence and stdin only), the records and evidence classes. Coverage register: REQ-LH-043 `primary_kind` skeleton → ticket (json and the md owner-kind count). Not settled at flesh time and owed before provisioning (contract Stage 0): the declaration form — `gap-dx1.json` has `verbatim_sha256` all zeros and `model_line: "none"`, so `deliver-secret` refuses, and its bytes are pinned by the quote-inputs record — and the DS-2 `act-frozen` lines with the resolved date; both are coordinator rulings, not choices of the run worker. No public launch file changes. Offline, USD 0; nothing provisioned, probed or spent.

- 2026-12-21T19:53:02Z · **moved** the acts DS-2 and DS-2b (not a row) from R8.36 (row 392) to R8.37 (row 394), by operator ruling "After HUMAN-H27 (Recommended)" (LEDGER GATE DECISIONS 2026-12-21T19:50:09Z). R8.36 seals the GAP-DX1 harvest and keeps it private; R8.37 runs DS-2 and then DS-2b once HUMAN-H27 is DONE, under the same GATE-G46 DS-2 template and confirmation, before it mints the LP2 drafts. Narrower than the signed template, never broader. DS-2R's form is confirmed as `HH_OPERATOR_ENV_FILE=<operator env file> bash scripts/hf-upload.sh delete docs/build/reports/dataset-acts/<date>-ds2r-decl.json` (same ruling); the coordinator appends the `act-frozen` lines to the GATE-G46 readout, and `<date>` is fixed when the act runs. No row is added, moved, renumbered or superseded; every `Depends on` stays, and Round 8 stays 76 rows. REQ-LB-333's verify leg stays anchored in contract 392 and is routed to R8.37's receipts. Same revision of contract 392 (independent review of `e1089050`): the stamped sibling declaration `gap-dx1-g46.json` (coordinator ruling, R8.36 review 2026-12-21; `gap-dx1.json` byte-for-byte unchanged), the calendar end equal to the dead-man epoch, the billing-account mask with DF-R8.36-1, detached launch, scan-before-repository writes and early stops that leave nothing billable. Dated notes on contracts 392 and 394.

- 2026-12-22T01:48:08Z · **inserted** `393a_R8.36a__dx1-lane-probe-fix.md` (id `R8.36a`, row `393a`), `393b_GATE-G49__dx1-second-window-spend.md` (id `GATE-G49`, row `393b`), `393c_R8.36b__dx1-second-window.md` (id `R8.36b`, row `393c`, kind skeleton) and `393d_HUMAN-H34__dx1-second-integrity.md` (id `HUMAN-H34`, row `393d`) between HUMAN-H27 (row 393, DONE) and R8.37 (row 394) — run-time insert (BM-MANIFEST-03): `decompose-spec mode=extend` scoped to a second GAP-DX1 window. Authorization: LEDGER GATE DECISIONS 2026-12-22T01:39:06Z, GAP-DX1 new window (DF-R8.36-2), "Fix it and run a new window (Recommended)"; the coordinator's recorded reading: an offline fix ticket, a new spend gate, the window as a skeleton until that gate passes, its own integrity review, a fresh project. Reason: R8.36's window stopped at the lane probe before any subject (`withheld{infra}`, cause `probe`; the proxy reserved 65,873 µ$ against the 50,000 µ$ probe slice), and its contract forbids a restart or completion window (REQ-LA-222). Rows: 393a R8.36a (S, CI full, offline, USD 0) writes the test DF-R8.36-2 names, the fix, the sweep and the GATE-G49 readout `PENDING`; 393b GATE-G49 authorizes, or declines, a second window inside what remains of GATE-G46's envelope (model 14,000,000 µ$, compute 5,184,011 µ$ = 6,000,000 less R8.36's 815,989 µ$ estimate, reserve 5,000,000 µ$ not pre-authorized, total ≤ 25.00 USD across both windows); 393c R8.36b is a skeleton with no Run line until GATE-G49 is recorded PASSED, then fleshed in place as R8.36 was; 393d HUMAN-H34 is HUMAN-H27's exit cell applied to that window (new numeric id; HUMAN-H27's signed readout stays unedited). Ids: `GATE-G49` and `HUMAN-H34` are the next free numbers (the validator's marker ids are digits only); `R8.36a`/`R8.36b` follow R8.36. Recorded departure: §7.5 and `### Round 8 scope` say only GATE-G46 authorizes spend; GATE-G49 authorizes nothing beyond GATE-G46's signed lines less R8.36's consumption, under REQ-LA-222's new-authorization clause and §7.5's scoped-gate form, and REQ-XB-212 permits either a fresh project or a restored `hh-dx1-5e7a09` because GAP-DX1 is one phase. Guard limitation (the Round-7 precedent): its spend-gate readout-field leg reads GATE-G46 only, and its paid-body and window-order legs read the spec's §7.2.2 chain only, so for rows 393b and 393c the contracts, the `skeleton-dispatch` leg and the stock validator's no-`Run` check carry the discipline. Contract 394 (R8.37): `Depends on` changes from `HUMAN-H27` to `HUMAN-H34`, with a dated note; dated notes on contracts 392, 393, 397 (HUMAN-H28), 398 (CAP8.1) and 399 (CAP8.2) for what now reads the second window. HUMAN-H25 (row 386) and R8.33 (row 387) stay after the block. If GATE-G49 records a decline, rows 393c and 393d take `unused{dx1_rewindow_declined}`. Offline, USD 0; owns no `REQ-L` id (the coverage register is unchanged). No file renamed; no row superseded; no gate pre-signed; no GATE DECISIONS row written. Round 8 is now 80 rows (76 + 4). LEDGER `nextTicket` → `R8.36a`.
