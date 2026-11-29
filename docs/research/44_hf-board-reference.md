# 44_hf-board-reference — HF board ground truth and matched-task reference
Stream: A
Researched: 2026-11-29 (UTC; fetches 19:13:57Z–19:24:33Z)
Author: Devin fresh-context subagent (launch program row A2)
Ledger rows covered: A2
Repository baseline: 844f199d (worktree `claude/launch-spec`; untracked launch brief/ledger/outline files only; no other working-tree changes)
Confidence overall: medium — high for the data model, pins, scoring rules and recomputed numbers; medium for the method-difference table (HH-side settings partly inferred from records); low for reuse terms (no data licence found)

## Scope and sources

This note answers ledger row A2. It covers the HF Harness Leaderboard's public data at release v0.1.12, its scoring rules, the method differences from HH's P2 and P4-C windows, a stdlib recomputation of HF's rates on HH's two task sets, reuse terms, and a proposed `hh-external-reference/1` record. Everything below was read during this session. The free read-only GETs were:

| id | source | retrieved (UTC) |
|---|---|---|
| H1 | Space metadata `https://huggingface.co/api/spaces/joelniklaus/harness-leaderboard` (main `sha` `7f728dcad72d8ed2b78de6953daf914d6559659e`, lastModified 2026-11-29T18:20:30Z) and tree `…/tree/main?recursive=true` (742 entries) | 19:14:17Z |
| H2 | Space refs `…/api/spaces/joelniklaus/harness-leaderboard/refs`: tag `v0.1.12` → commit `ea66bea761dd57ab90c6649290acdd891c92cfdb` | ~19:22Z |
| H3 | Space raw files at `main`: `README.md`, `CHANGELOG.md`, `hlb/scoring.py`, `hlb/config.py`, `hlb/worker.py`, `hlb/data/{harnesses,benchmarks,models,harness_settings}.json`, `hlb/data/locks/pi/package.json`, `docs/harness-settings.md`, `space/static/board.html`, `space/static/logos/SOURCES.md` | 19:14:29Z–19:22Z |
| H4 | The same `README.md`, `hlb/scoring.py`, `hlb/data/{harnesses,benchmarks,models}.json` at tag commit `ea66bea7…` (`/resolve/<sha>/…`) | ~19:22Z |
| H5 | Bucket `results/README.md` (`last-modified: Sat, 28 Nov 2026 14:55:45 GMT`), `results/index.json` (`last-modified … 14:55:46 GMT`, xet etag `5b0c3c98…`), `results/cells.csv`, the six GLM-5.3-Flash TB 2.1 cell `trials.csv` + `summary.json` files and the six setup `summary.json` files | 19:14:32Z–19:14:53Z |
| H6 | Bucket API: `…/api/buckets/joelniklaus/harness-leaderboard` (no licence field), `…/tree?recursive=false` (9 top-level entries), `…/tree/results?recursive=true` (494 files) | 19:21:54Z–19:22Z |
| H7 | Live app API `https://joelniklaus-harness-leaderboard.hf.space/api/index` (`generated_at` 2026-11-29T19:17:43Z) | 19:19:07Z |
| H8 | HF Terms of Service `https://huggingface.co/terms-of-service` (effective 2022-09-15), "Your Content" section | 19:22:51Z |
| L1 | Operator evidence set `~/hh-launch/evidence/` (brief §5), inspected and hashed locally | 19:14Z |

Repository sources read at `844f199d`: [launch brief](../launch-brief.md) §1.1/§3/§5; [ledger](../launch-research-ledger.md) row A2; [CONVENTIONS](CONVENTIONS.md); [outline trace](../launch-OUTLINE_TRACE.md); [25_tb21-harbor](25_tb21-harbor.md) F2/F10/F17; [26_ollama-glm](26_ollama-glm.md) F4/F5/F11/F16; [27_harness-survey](27_harness-survey.md) F1 and the version rows; [29_reference-sites](29_reference-sites.md) F1–F2 headers; [35_comparative-method](../design/35_comparative-method.md) F14; [experiments spec](../experiments-spec.md) §3.1 (L384–410), §6–§6.11 (L1199–1400), §10.1–10.1.3 (L1949–2010); the committed records `docs/build/reports/2026-11-20-fp-w4x-results-p2-fp-frozen.json` (sha256 `1b011728…eb3`), `2026-11-24-fp-p4c-prereg.json` (`1d55d48a…722d`), `2026-11-28-fp-p4c-confirmation-completion.json` (`5eb05b37…bf9f`), `2026-11-20-fp-w4x-admission-{pi,claude-code}.json`, the windows `2026-11-19-fp-w4-window.json`, `2026-11-20-fp-w4x-window.json`, `2026-11-26-fp-p4c-window.json`, `2026-11-28-fp-p4c-window-r5c.json`, `2026-11-16-fp-egress-allowlist-freeze-epoch-5.json`; and the admission fixtures `crates/hh-runner/tests/fixtures/r6_22/{mini-swe-agent,pi,claude-code}.json`.

## Findings

### F1 — v0.1.12 is pinnable only by content hash; `results/` is rebuilt in place
Claim: The bucket's `results/` folder holds exactly the trials of the live release (v0.1.12, dated 2026-11-28) and is overwritten on every board change, so a reproducible HH snapshot must pin `index.json`'s sha256 plus the per-file sha256s it lists, together with the Space tag commit for the scoring code.
Status: VERIFIED
Evidence kind: source inspection
Evidence: H5 `results/README.md`: "holds exactly the trials the live Harness Leaderboard counts at release **v0.1.12** … It is rebuilt from the same scan and scoring code as the board every time the public board changes … 196 cells, 68632 trials"; §Consistency: "`index.json` is written last and lists the sha256 of every other file: a reader who checks the hashes never mixes two releases. Each `summary.json` carries the release it belongs to." `index.json` top-level keys: `board, bucket, cells (196), files (493), layout, release ("0.1.12"), runs, schema_version (1), setups (98)`. The H6 listing has 494 files under `results/`: the 493 in `files` plus `index.json` itself; all 493 byte sizes match. H6: no versioned path (no `results/v0.1.12/`, no `releases/` prefix); top level is `audits, capacity.json, endpoints, experiments, index, results, reviews, runs, scrubber`. The bucket API object has no revision or licence field. H2: the Space git repo is versioned and tagged (`v0.1.0` … `v0.1.12`; `v0.1.12` → `ea66bea7…`; `main` → `7f728dca…`, already ahead of the tag with Unreleased work). H4 vs H3: `README.md` and `hlb/data/benchmarks.json` are byte-identical at tag and main; `hlb/scoring.py` differs only in meter handling for the Unreleased "proxy refuses calls after the attempt ends" change (tag sha256 `ec054c8d…0ece`, main `29598c2a…6dd81`); `BOOTSTRAP_RESAMPLES = 2000` and `BOOTSTRAP_SEED = 20261020` are present in both.
Pins observed (all sha256): `results/index.json` `5242cc6fd92dbd3156ea3d0c232e91deab8df3c6bec4e11ba11152432c80d2d2` (483,155 bytes); `results/README.md` `76fac1eb910cbea15906e910d44830345bf6737916c81d88c3609b03d11b2959`; `results/cells.csv` `746d671b749dc3aa839f535ca87a9e316395483f42a8686f56d09652382da7a4`; `results/trials.csv.gz` (per index, not downloaded) `0d4452c20e22299245332afdb7e2ef11be51497a6ce5875122adcee7fb96e794` (6,239,819 bytes); per-cell files in F8.
Retrieved: 2026-11-29T19:14:32Z–19:22Z
Implication for the spec: A committed HH record cannot pin a URL; it must pin `release`, the `index.json` sha256, every consumed file's sha256 (checked against `index.json` and against the bytes fetched), and the Space tag commit for the scoring/method code. The fetch script must refuse when the fetched `index.json` has a different `release` or sha256 than the record expects. After the next release the URLs will serve different bytes, so the record (or a retained copy of the consumed files, subject to F12) is the only durable snapshot.
Outline delta: EXTENDS OL-11 (external-reference record needs a content pin, not a URL pin); CONFIRMS OL-24 (external-reference labelling).
Limitations: Whether HF keeps older `results/` builds anywhere (for example under `index/` or `experiments/`) was not explored beyond the top-level listing. `trials.csv.gz` was not downloaded, so its contents are not cross-checked against the per-cell files.

### F2 — No drift: the audit evidence set equals the v0.1.12 bucket bytes and today's board
Claim: The brief §5 hashes, the local evidence files, the `index.json` hashes and freshly downloaded cell files all agree, and the live `/api/index` equals the audit snapshot except for its `generated_at` stamp.
Status: VERIFIED
Evidence kind: recorded execution
Evidence: `shasum -a 256` over `~/hh-launch/evidence/` (19:14Z): the six `{mini-swe-agent,pi,claude-code}-{high,low}.csv`, `hf_matched_tasks.py` (`de158995…5d4d`) and `hf-api-index-v0.1.12.json` (`44840572…5c88`) equal the brief §5 values. Each local CSV hash equals the `results/<h>/GLM-5.3-Flash_<e>/terminal-bench-2.1/trials.csv` sha256 in `index.json`. Fresh downloads of the six `trials.csv`, six cell `summary.json`, six setup `summary.json` and `cells.csv` all printed `MATCH` against `index.json` (19:14:53Z). The live `/api/index` (19:19:07Z, sha256 `0a661edf…92b9`) has top-level keys `generated_at, leaderboard, runs, alerts, config, version, debug`; deep equality with the snapshot fails only for `generated_at` (`2026-11-29T19:17:43Z` vs `2026-11-29T18:13:24Z`); `version` is `0.1.12` in both. Running the brief's `hf_matched_tasks.py` reproduces the brief §1.1 table exactly (output in §Recomputation).
Retrieved: 2026-11-29T19:14Z–19:23:28Z
Implication for the spec: The brief §1.1 HF figures stand as v0.1.12 facts. The fetch script's first check (REQ-LA-104) can be tested against these known hashes.
Outline delta: CONFIRMS OL-04, OL-11.
Limitations: Equality holds today; the board's Unreleased changes (F14) will change these bytes at the next release.

### F3 — Data model: one row per trial, verdicts typed, exactly three scored attempts per task in all six cells
Claim: `trials.csv` has 26 columns with a typed verdict (`pass`/`fail`/`infra-excluded`) and reason, and each of the six GLM-5.3-Flash TB 2.1 cells has exactly 3 scored attempts on each of 87 tasks.
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence: H5 README §trials.csv column list: `harness, model, effort, benchmark, task, attempt, verdict, verdict_reason, reward, cost_usd, input_tokens, cached_tokens, output_tokens, tokens, calls, model_s, agent_s, trial_s, harness_version, provider, refill, trial_id, trial, run_id, reused_from, trial_path` (matches the CSV header). `attempt` is "1, 2 or 3 … empty for infra-excluded trials". §Verdicts: `pass` = reward 1; `fail` = reward < 1 or none, or an `invalid_rule`, or `answer_key`, or `provider_exhausted`; `infra-excluded` = `infra_failure` or `invalid_rule`, "Shown in the board's error rate, not scored." "A cell's pass rate (`rate`) is the mean over its tasks of each task's share of passed attempts; the setup's score (`macro`) is the mean of its benchmarks' rates." Tallies over the six CSVs (stdlib): `attempt` counts are 87/87/87 for 1/2/3 in every cell; rows 273/275/310/297/312/300 (mini h/l, pi h/l, CC h/l); verdict/reason counts, for example mini high `pass/reward 175, fail/reward 84, fail/invalid_rule 2, infra-excluded/infra_failure 4, infra-excluded/invalid_rule 8`. `model` is `zai-org/GLM-5.3-Flash` and `effort` matches the folder in every row. `refill` is empty in every row. A cell `summary.json` `board` object carries `rate, ci, n_tasks, n_tasks3, n_tasks_expected, n_trials, n_scored, n_pass, n_infra, pass_all3, pass_all3_ci, pass_any3, pass_mean3, rerun_flip, cost_*, tokens_per_trial, calls_per_trial, agent_s_per_trial, model_s_per_trial, efforts_requested, versions` plus `release`. `hlb/data/benchmarks.json`: TB 2.1 `commit d49e28f1e4ddd13d289e85a5f312a66750951932`, `n_upstream 89`, `excluded` = `qemu-startup`, `qemu-alpine-ssh` ("Needs a patched QEMU image …"), so 87 tasks.
Retrieved: 2026-11-29T19:14:32Z–19:16Z
Implication for the spec: The HH ingester can rely on a fixed schema with `release` per summary, but must verify `attempt` completeness (3 scored per task) and refuse a cell where a task has fewer than 3 or zero scored attempts. Infra-excluded rows are never scored; their per-task counts are reported beside the rate.
Outline delta: EXTENDS OL-11.
Limitations: Column semantics are HF's own statements; HH did not audit HF's verdict assignments beyond tallying them.

### F4 — Scoring: equal-task mean, Wilson cell interval, Agresti–Coull macro interval, seeded paired bootstrap for ties
Claim: HF's cell rate is the mean over tasks of passed/scored; its displayed cell CI is a Wilson interval on fractional passes over n_tasks (not a bootstrap); ties use a seeded 2,000-resample paired task bootstrap.
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence: H3/H4 `hlb/scoring.py`: `cell()` — "Each task scores the mean over its scored attempts; the cell rate is the mean over scored tasks", `lo, hi = wilson(passed, n)`; `wilson(k, n, z=1.96)`; `macro()` — "Macro-average over benchmarks; CI from Agresti-Coull variances per benchmark"; `paired_diff()` — "95% paired bootstrap CI; tied = the CI covers 0 … resamples tasks with replacement within each benchmark … (BOOTSTRAP_RESAMPLES resamples, fixed seed)"; `_resamples()` seeds `random.Random(f"{BOOTSTRAP_SEED}:{benchmark}:{n}")`; `_ci95()` uses `statistics.quantiles(…, n=40, method="inclusive")`; `tie_groups()` builds groups around the best harness not yet grouped; `pass_all3 = C(k,3)/C(n,3)`, `pass_any3 = 1 − C(n−k,3)/C(n,3)`, `rerun_flip = 2k(n−k)/(n(n−1))`. `outcome()`: answer-key receipt → fail; cancellation → cancelled; no agent start, death before first call, provider failure (429/5xx/599, unfinished last stream), account refusal (402), sandbox failures, negative reward → infra; "an agent timeout is never 'died before its first call' … The reward decides"; otherwise reward ≥ 1 passes. `exhausted()`: with ≥ `PROVIDER_FAILURE_LIMIT = 6` provider failures and fewer than 3 scored attempts, the earliest provider failures fill the open attempts as fails. `config.ATTEMPTS = {"smoke": 1, "pilot": 1, "full": 3}`. README §Method: "Cheating counts as a fail … Access is enough … Every trajectory is checked with atif-scan, and every flagged pass is read before it counts … the confirmed count is a minimum." My recomputation reproduces `summary.json` `rate` for all six cells from the CSVs (F8 output, "check" lines), and Wilson(58.33, 87) gives mini-high's published `ci` `[0.5664, 0.7602]`.
Retrieved: 2026-11-29T19:14:29Z–19:22Z
Implication for the spec: An HH external-reference record should carry two interval families and say which is which: HF's own rule (Wilson on fractional passes, reproduced from published code) and HH's task bootstrap. It must not present HF's Wilson interval as a bootstrap. "Tied" is a property of HF's full 87-task (or macro) comparison, not of HH's subsets; a matched-subset tie claim needs its own paired computation.
Outline delta: EXTENDS OL-11; CONFIRMS 29_reference-sites F2 ("explicit, seeded" uncertainty).
Limitations: Wilson on fractional passes over tasks treats tasks as Bernoulli and ignores within-task attempt variance; that is HF's choice, recorded here, not endorsed.

### F5 — HF's serving and run conditions for the GLM-5.3-Flash cells
Claim: HF's GLM cells ran mostly on 18 October 2026 through the HF router on Z.ai's provider (a few trials on Novita), at effort enforced on every call, with open internet, the benchmark's declared time limits, and — for the original trials — harness-default context and reply limits; agents were not stopped at their time limit before 19 November, and affected trials were re-run.
Status: VERIFIED (each item quoted or tallied); the effect of each on scores is UNVERIFIED
Evidence kind: source inspection + recorded execution
Evidence:
- Provider and dates: CSV tallies over scored rows — `provider` is `zai-org` except 2–6 `novita` rows per cell; `run_id` dates: mini high 256 rows from `20261018-…`, 3 `20261109`, 2 `20261119`; pi high 225 `20261018`, 28 `20261109`, 3 `20261111`, 1 `20261119`, 4 `20261121`; CC high 224 `20261018`, 34 `20261109`, 1 `20261119`, 2 `20261122` (low cells similar). `models.json` GLM entry: `default_provider "zai-org"`, `reasoning_efforts ["low","high","max"]`, note "Unset = provider default (about 2x high)"; `limits.zai-org` context 1,048,576, max output 131,072. CHANGELOG v0.1.12: "Since 25 November the Hugging Face inference router no longer serves GLM-5.3-Flash through Z.ai or Novita … Baseten now serves GLM-5.3-Flash", so future GLM re-runs will be on another provider.
- Effort: README "one reasoning effort, set through every harness's own option and enforced on every model call by a metering proxy inside each sandbox"; `harnesses.json` commands (mini `model_kwargs.reasoning_effort`, Pi `--thinking <effort>`, CC `--effort <effort>` with an in-sandbox Messages→Chat Completions translator "because the router's Messages route ignores reasoning effort"); cell `summary.json` `efforts_requested` e.g. `{"high": 9152}` for mini high.
- Network: README "Terminal-Bench tasks need the internet and keep it." `hlb/worker.py` `harbor_job_config` passes `"network": run["benchmark_setups"][bench]["network"]` (None for TB per `config.py` "as the tasks declare").
- Time limits: README "the benchmark's time limit … nothing caps steps, tokens or cost per task"; `worker.py` sets `agent_setup_timeout_multiplier 3.0`, `environment_build_timeout_multiplier 3.0` (setup only), `retry.max_retries 0` (infra handled by board re-runs); no agent or verifier timeout override for TB. Matched-set `agent_s` maxima are 900.0–912.2 s (consistent with declared band-A agent timeouts ≤ 900 s).
- Late agents: CHANGELOG v0.1.12 "Until 19 November our test machine did not stop an agent whose time was up, so it could go on calling the model and changing files while the tests ran … 1,131 recorded a model answer more than 2 seconds after the agent's time was up. 1,130 … ran once more with the agent stopped"; Unreleased (2026-11-29): 432 more such attempts re-run, including "Claude Code … 1" on the board, effective at the next corrections release.
- Context and reply limits (`docs/harness-settings.md` §Context window, §Output limit sent): Claude Code gets the model's window "from the next run on; the board's trials assumed 200,000" and max output 128,000 since 2026-11-22, "the board's earliest trials: 32,000"; Pi "the board's trials assumed 128,000" context and "16,384 on every agent call"; mini-swe-agent "not given: none … no output limit", LiteLLM timeout 3,600 s, step and cost limits off. CHANGELOG v0.1.12 (2026-11-21 entry): 1,487 board trials whose longest prompt came within 3% of the old default window "ran again with the real window".
- Sampling: none of the three sends temperature or top_p (§Sampling sent).
- Concurrency: `models.json` capacity for zai-org `max_concurrent_trials 16` (measured 2026-11-14).
Retrieved: 2026-11-29T19:14:29Z–19:22Z
Implication for the spec: The external-reference record must list these conditions as HF's, with the trial date span derived from `run_id`, the provider mix, and the statement that the GLM cells mix original October trials with November re-runs under changed settings. The gap analysis (A3) can use them as candidate causes but not as measured effects.
Outline delta: EXTENDS OL-11 (method-difference inventory); CONFIRMS 26_ollama-glm F16.
Limitations: The per-trial context/reply settings of re-run trials are not in `trials.csv`; the share of trials run under each setting is not derivable from the files read. Z.ai's serving stack details come from 26_ollama-glm F16, not re-read here.

### F6 — Harness versions differ for Pi and Claude Code; only mini-swe-agent matches
Claim: HF ran mini-swe-agent 2.4.6, Pi 1.2.0 (`@earendil-works/pi-coding-agent`, with its libraries resolved at 1.3.0/1.4.0) and Claude Code 2.1.300; HH ran mini-swe-agent 2.4.6, Pi 0.52.3 and Claude Code 2.1.50.
Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence: HF — `hlb/data/harnesses.json` (main and tag identical for these): mini `version 2.4.6`, Pi `version 1.2.0` with deviation "Pi 1.2.0 takes its own libraries … at any 1.x from 1.2.0 on … the board's Pi trials ran them at 1.3.0 (99.5% of the GLM-5.3-Flash trials …) or 1.4.0", CC `version 2.1.300`; `hlb/data/locks/pi/package.json` `"@earendil-works/pi-coding-agent": "1.2.0"`; every matched-cell CSV row has `harness_version` 2.4.6 / 1.2.0 / 2.1.300. HH — `crates/hh-runner/tests/fixtures/r6_22/*.json`: mini `version 2.4.6` (litellm pinned 1.103.5; `UV_EXCLUDE_NEWER` at freeze 2026-11-08), pi `version 0.52.3` ("npm package pinned at 0.52.3 with a lockfile"), claude-code `version 2.1.50` (Q-X26 unmodified pinned binary, `binary_sha256 bb62409a…a9b`); the P2 packet `counts.served` `hh/mini-swe-agent@2.4.6`, `hh/pi@0.52.3`, `hh/claude-code@2.1.50` (50 each); `docs/build/reports/2026-11-20-fp-w4x-admission-{pi,claude-code}.json` `declaration.harness.version` 0.52.3 and 2.1.50.
Retrieved: 2026-11-29T19:14:29Z–19:20Z (HF); repository files inspected 19:17–19:30Z
Implication for the spec: Labels must name both version sets; "HF's harness versions" is not a figure of speech for Pi and Claude Code — they are different releases (for Pi apparently a different major line). P2 vs HF comparisons for Pi and Claude Code therefore mix serving and version differences.
Outline delta: EXTENDS OL-04, OL-11.
Limitations: Whether HH's Pi 0.52.3 is the same npm package as `@earendil-works/pi-coding-agent` was not established (the fixture records `version_source npm` without the package name in the lines read). 35_comparative-method F14 recommended "latest stable at freeze"; why 0.52.3 was frozen when 27_harness-survey records "pi v1.5.0" as latest on 2026-11-06 is not explained by the records read (open question).

### F7 — Method differences between HF's cells and HH's P2 and P4-C windows
Claim: HF's GLM-5.3-Flash TB 2.1 cells and HH's windows share the task trees, the model family, the efforts and mini-swe-agent's version, and differ in at least fifteen recorded respects.
Status: PARTIALLY VERIFIED (each HF cell and each HH cell is sourced; cells marked "inferred" or "not recorded" are not verified)
Evidence kind: source inspection
Evidence: HF side F3–F6. HH side: experiments spec §3.1 (pin `12b75656`, "task tree identical to the HF board's pin `d49e28f1`"; 39 tasks declare verifier timeouts above HH's 900 s cap), §6.2 (band A = agent timeout ≤ 900 s; 37 held-out band-A tasks; 1 band-A task with verifier timeout > 900 s), §6.8 (infra retries ≤ 2 per plan; agent timeout = `budget_exhausted`, verifier still runs), §6.9 (allowlisted agent phase, `answer-scan/1`, flagged pass = veto unless cleared), §6.10 (effort `high` pinned at the proxy), §6.11 REQ-XD-092/REQ-XC-014 (labels; HF = different serving setup), §10.1.2 (arms; 10 tasks × k = 5; hosted HH cell + proxy; CC via Anthropic messages); 26_ollama-glm F4/F5/F11 (Ollama `glm-5.3-flash`, FP8 metadata, default effort `max`, unrecognised names → `max`, 3 concurrent requests on Pro); P2 packet (`tranche {k 5, tasks 10}`; labels `allowlisted_network`, `hf_context`, `hosted_participant`; 69/69 flags cleared under HUMAN-H20); windows (`W4` 2026-11-19T11:23:06Z–17:40:12Z, arms mini/hh_native/v5, concurrency 4; `W4x` 2026-11-20T03:18:46Z–10:35:00Z, arms pi/claude-code/v5, concurrency 4); `2026-11-16-fp-egress-allowlist-freeze-epoch-5.json` (agent hosts = Debian/Ubuntu/PyPI/npm/crates registries; `permanent_denies` `hub.harborframework.com`, `tbench.ai`; a wider verify list incl. `github.com`); P4-C prereg (`k 5`, `tasks 37`, `total_slots 370`, seed `p4-c-schedule-r7.4-2026-11-24`, members baseline and V1 = "reasoning effort · declared lane parameter, proxy pin"); P4-C completion record (rc census baseline −15:8, 1:12; V1 −15:13, 1:7; 370/370 resolved); `2026-11-28-fp-p4c-window-r5c.json` slot verifier objects (`deadline_s` 900 for 35 tasks, 360 `overfull-hbox`, 1800 `query-optimize`, all `deadline_source task_toml`).

| dimension | HF GLM-5.3-Flash TB 2.1 cells (v0.1.12) | HH P2 (W4/W4x) | HH P4-C (confirmation + completion) |
|---|---|---|---|
| task tree | TB 2.1 `d49e28f1` (87 tasks; QEMU pair excluded) | TB 2.1 `12b75656` (tree identical, spec §3.1; 25_tb21 F1–F2); 10 band-A held-out tasks | same pin; 37 band-A held-out tasks (⊇ the P2 10) |
| attempts per task | 3 scored (infra retried until 3) | k = 5 replicate slots | k = 5 per arm (185 slots per arm) |
| model / serving | `zai-org/GLM-5.3-Flash` via HF router, provider `zai-org` (2–6 Novita trials per cell); Z.ai stack (26 F16) | Ollama Cloud `glm-5.3-flash` (catalog identity reported, not fingerprinted; FP8 metadata, 26 F4) | same Ollama route |
| effort | `high` and `low` cells; set by harness option and enforced per call by in-sandbox meter | `high`, pinned at HH proxy (REQ-XD-082) | baseline `high`, V1 `low`, proxy pin |
| harnesses | mini 2.4.6, Pi 1.2.0, CC 2.1.300 | mini 2.4.6 (original, hosted), Pi 0.52.3, CC 2.1.50 | HH-native HIR port of mini-swe-agent (not the original) |
| Claude Code wire | Anthropic Messages → in-sandbox translator → Chat Completions on the router | Anthropic messages through the HH proxy (spec §10.1.2 "HH cell + proxy (Anthropic messages)") | — |
| network | open internet for agent and verifier (TB tasks keep it) | allowlisted agent egress (Q-X55; registries only, TB/Harbor hosts denied) | allowlisted (same machinery; exact epoch not checked) |
| agent time limit | benchmark-declared; before 2026-11-19 agents not stopped at the limit (affected trials re-run) | band A: declared ≤ 900 s; timeout = `budget_exhausted`, grade counts | same; rc −15 in 8/185 baseline and 13/185 V1 slots |
| verifier time limit | benchmark-declared (no override for TB) | HH cap `min(declared, 900 s)` per spec/25 F10; W4/W4x slot records carry no verifier deadline field (not recorded) | r5c records `deadline_source task_toml` with 1800 s for `query-optimize` (so no 900 s cut there); 360 s `overfull-hbox` |
| context / reply limits | original trials: CC context 200k, max output 32k; Pi 128k / 16,384; mini none; some trials re-run with the real 1M window | not recorded in the records read (inferred: harness defaults behind the proxy) | not recorded in the records read |
| sampling | no temperature/top_p sent by the three | not recorded in the records read | not recorded |
| infra handling | retry until 3 scored; infra-excluded unscored; provider exhaustion → fail after 6 failures | ≤ 2 retries per plan, ≤ 10 % of plans; unresolved cell refuses inference | same; completion window resolved the last 3 cells (post-hoc, GATE-G39) |
| integrity rule | access to answer = fail; atif-scan; flagged passes read | `answer-scan/1`; 69/69 flags cleared (HUMAN-H20) | same scan |
| estimator / interval | equal-task mean; Wilson cell CI; paired bootstrap 2,000 for ties | finite-manifest equal-task mean; FM credible interval (8,000 draws); Holm | same; Holm family P4-C1 |
| concurrency / load | up to 16 trials per provider; HF Sandbox, one sandbox per trial | 3 concurrent Ollama requests (26 F11); window concurrency 4 | window concurrency (not checked) |
| execution environment | HF Sandbox via Harbor | HH cell (podman, hh-runner) on a GCE VM | same |
| run dates | 2026-10-18 (+ re-runs 2026-11-09 … 11-22) | 2026-11-19 (mini), 2026-11-20 (Pi, CC) | 2026-11-25/26 (+ completion 2026-11-28) |
| cost basis | metered tokens × cheapest checked provider's list price | Ollama billing (model spend only); Pi/CC unmetered in P2 | per-slot `cost_micros` from window record |

Retrieved: 2026-11-29T19:14Z–19:30Z
Implication for the spec: The external-reference panel and FAQ must show this table (or its plain-language summary) next to any HF number, and P4-C comparisons must say the HH arm is the HH-native port, not the original mini-swe-agent. The `query-optimize` 1800 s deadline is a discrepancy with the brief's "900 s verifier cap" wording and is handed to A3 (F11).
Outline delta: EXTENDS OL-04, OL-11; CORRECTS the brief's implied universal "900 s verifier cap" for P4-C (see F11).
Limitations: HH's context/reply limits, sampling and the egress epoch used in P4-C were not read; they are marked so. Run conditions on HF re-runs are aggregated, not per trial.

### F8 — HF's matched-task rates (recomputed, v0.1.12)
Claim: On HH's P2 10-task set HF's GLM-5.3-Flash rates are mini 73.3% / 63.3%, Pi 86.7% / 83.3%, Claude Code 73.3% / 83.3% (high / low); on the P4-C 37-task set 72.1% / 67.6%, 73.0% / 73.0% and 71.2% / 75.7%.
Status: VERIFIED
Evidence kind: recorded execution
Evidence: `/tmp/hh-A2/hf_reference_recompute.py` (sha256 `9e4d05c221e6d238708a15145007d93f8951013cc26171e4d6b02db6226efdd9`), Python 3.15.2, run 2026-11-29T19:23:28Z, inputs = the six sha256-verified cell CSVs and `index.json`; the P4-C set is read from `held_out` in the committed prereg (37 tasks, superset of the P2 10). Full script and output in §Recomputation. Summary (rate, task-bootstrap 95% [10,000 draws], HF-rule Wilson 95%, infra-excluded trials in the set):

| set | harness | high | low |
|---|---|---|---|
| P2 10 | mini-swe-agent | 73.3% [50.0, 93.3]; W [42.7, 91.0]; infra 0 | 63.3% [43.3, 83.3]; W [34.0, 85.3]; infra 0 |
| P2 10 | Pi | 86.7% [66.7, 100.0]; W [55.9, 97.1]; infra 3 | 83.3% [66.7, 96.7]; W [52.4, 95.8]; infra 4 |
| P2 10 | Claude Code | 73.3% [50.0, 93.3]; W [42.7, 91.0]; infra 4 | 83.3% [70.0, 96.7]; W [52.4, 95.8]; infra 2 |
| P4-C 37 | mini-swe-agent | 72.1% [59.5, 83.8]; W [56.1, 83.9]; infra 5 | 67.6% [55.0, 79.3]; W [51.5, 80.4]; infra 6 |
| P4-C 37 | Pi | 73.0% [60.4, 84.7]; W [57.0, 84.6]; infra 8 | 73.0% [61.3, 83.8]; W [57.0, 84.6]; infra 8 |
| P4-C 37 | Claude Code | 71.2% [58.6, 83.8]; W [55.1, 83.2]; infra 9 | 75.7% [64.9, 85.6]; W [59.9, 86.6]; infra 12 |

The P2 set used here equals the `schedule_rows` task set of both `2026-11-19-fp-w4-window.json` and `2026-11-20-fp-w4x-window.json` (checked; the script hard-codes it from the ledger row, which REQ-LA-108 would replace with a record read). No task in either set is missing or unscored on HF (every matched task has 3/3 scored attempts in every cell). Infra-excluded trials concentrate on `gcode-to-text` (Pi h/l 3/4, CC h/l 3/2), `chess-best-move` (Pi h/l 3/3, CC h/l 3/3), `make-doom-for-mips` (mini low 6, CC low 3), `adaptive-rejection-sampler` (mini high 4, CC low 2). In the 37-task set the non-reward verdicts are mini high: 2 `infra_failure` + 3 `invalid_rule` infra, 1 `invalid_rule` fail (`db-wal-recovery`); all other cells only infra (`invalid_rule` and/or `infra_failure`). Validation: the same code reproduces each cell's published all-87 `rate` (0.6705, 0.6398, 0.7088, 0.6360, 0.6513, 0.6475). The brief's `hf_matched_tasks.py` gives identical point rates.
Retrieved: 2026-11-29T19:23:28Z (execution)
Implication for the spec: These are the numbers an `hh-external-reference/1` record would carry at v0.1.12. A deterministic re-run of the committed script must reproduce them byte-for-byte from the pinned inputs.
Outline delta: CONFIRMS OL-04, OL-11 (brief §1.1 HF figures reproduced).
Limitations: The bootstrap resamples tasks only (attempts within a task are fixed), at T = 10 the percentile interval is coarse (steps of 1/30) and clamps at 100%. Wilson-on-fractional-passes intervals are HF's rule applied to a subset HF never published.

### F9 — HF's own low→high effort difference on these tasks is not distinguishable from zero
Claim: HF's mini-swe-agent "+4.5 pp from low to high" on the 37 tasks has a paired task-bootstrap 95% interval of [−2.7, +12.6] pp, and on the same tasks Pi shows +0.0 pp and Claude Code −4.5 pp, so HF's data do not establish an effort effect that HH's −0.5 pp "diverges" from.
Status: VERIFIED (computation); the interpretation is inference
Evidence kind: recorded execution + inference
Evidence: §Recomputation output, "paired high-low" lines (paired via a shared seeded index stream): P4-C 37 — mini +4.5 [−2.7, +12.6], Pi +0.0 [−10.8, +9.9], CC −4.5 [−15.3, +6.3]; P2 10 — mini +10.0 [+0.0, +20.0], Pi +3.3 [−16.7, +20.0], CC −10.0 [−30.0, +13.3]. On HF's full 87 tasks the published cell rates are mini 67.05% vs 63.98%, Pi 70.88% vs 63.60%, CC 65.13% vs 64.75% (cells.csv). HH P4-C: baseline 470,270 ppm vs V1 464,865 ppm, Δ −5,405 ppm, FM credible [−68,863, +59,517] ppm (completion record `estimand.contrast.members[0]`).
Retrieved: 2026-11-29T19:23:28Z; completion record inspected ~19:24Z
Implication for the spec: Claims language for the effort finding should say both sources' intervals include zero on these 37 tasks and HF's point estimate is larger. It should not say "HH diverges from HF". This corrects the brief §1.1 reading "The effort result diverges from HF's" (brief is frozen; the correction belongs in the spec and site copy). HH's arm is the HH-native port while HF's is original mini-swe-agent (F7).
Outline delta: CORRECTS OL-04 framing of the effort comparison (audit §1.1 bullet "The effort result diverges from HF's").
Limitations: Different estimators (HF bootstrap here vs HH FM credible); descriptive only, not a test of HH vs HF.

### F10 — Descriptive HH-vs-HF levels on the matched sets
Claim: On the P2 tasks HH's rates are 13–25 pp below HF's high-effort rates; on the 37 P4-C tasks HH's HH-native mini-swe-agent is about 25 pp (high) and 21 pp (low) below HF's original mini-swe-agent.
Status: VERIFIED (arithmetic on verified inputs); descriptive only
Evidence kind: recorded execution + source inspection
Evidence: HH P2 packet `theta`: mini 580,000 ppm FM [467,714, 646,419]; Pi 620,000 [499,415, 667,488]; CC 600,000 [486,232, 654,284]. HF high (F8): 73.3 [50.0, 93.3], 86.7 [66.7, 100.0], 73.3 [50.0, 93.3]. Point gaps (HF − HH): mini +15.3, Pi +24.7, CC +13.3 pp. HH P4-C baseline 47.03% vs HF mini high 72.1% (+25.1 pp); V1 46.49% vs HF mini low 67.6% (+21.1 pp). The P2 intervals overlap for mini and CC and touch for Pi (HF lower 66.7 vs HH upper 66.7).
Retrieved: 2026-11-29T19:23–19:25Z
Implication for the spec: The site may show HF markers beside HH arms on the same tasks with this "descriptive; different setup" label; it must not compute or display a significance test between HH and HF, and must name the different estimators, attempts (3 vs 5) and interval families.
Outline delta: CONFIRMS OL-04; feeds A3 (OL-11).
Limitations: Different estimators, attempt counts, versions, serving, network and windows (F7); no causal reading.

### F11 — Record facts that bear on the gap (handed to A3)
Claim: HF's matched-task trials often ran to the agent limit, the P4-C windows applied `query-optimize`'s declared 1800 s verifier deadline (not 900 s), and the P2 window records do not record verifier deadlines.
Status: VERIFIED (counts and record fields); their bearing on the gap is UNVERIFIED
Evidence kind: recorded execution + source inspection
Evidence: Scored HF trials with `agent_s ≥ 895` (a lower bound on agent-limit hits; it only detects 900 s limits): P4-C 37 — mini h/l 36/23 of 111, Pi 26/15, CC 23/13; P2 10 — mini 13/7 of 30, Pi 6/4, CC 7/5. Mean HF cost per scored trial on the 37 tasks: mini $0.0252 / $0.0191, Pi $0.0147 / $0.0113, CC $0.0254 / $0.0262 (HF price basis, F7). HH: P4-C rc −15 census 8/185 (baseline) and 13/185 (V1); `2026-11-28-fp-p4c-window-r5c.json` verifier `deadline_s` 1800 for all 10 `query-optimize` slots (`deadline_source task_toml`), 360 for `overfull-hbox`, 900 for the rest; the 2026-11-26 window has 222 `slot_results` entries without a verifier deadline (some entries lack a `task` key). W4/W4x `slot_results` have no `verifier.deadline_s` field. `query-optimize` is 0/3 in all six HF cells.
Retrieved: 2026-11-29T19:20Z–19:25Z
Implication for the spec: A3 should (a) compare per-trial agent wall time against declared limits on both sides, (b) reconcile the 900 s-cap statement with the r5c record, and (c) treat `query-optimize` as uninformative for the gap (0% on HF).
Outline delta: EXTENDS OL-11 (gap-analysis inputs).
Limitations: `agent_s` on HF and rc −15 on HH measure different things; `agent_s ≥ 895` misses limits below 900 s.

### F12 — Reuse terms: Space code is Apache-2.0 by front matter; no licence is stated for the bucket data
Claim: The Space declares `license: apache-2.0` only in its README front matter (no LICENSE file); the bucket and its `results/README.md` declare no licence or terms; HF's Terms grant users a licence to public Repository content "through our Services and functionalities", which does not clearly cover redistributing data in a GitHub repository.
Status: UNVERIFIED (licence for data reuse; no grant found) — the facts read are VERIFIED
Evidence kind: source inspection
Evidence: H1/H3 README front matter `license: apache-2.0`; Space API `cardData.license "apache-2.0"`, top-level `license null`; the Space tree has no `LICENSE*` file. H6 bucket API object has no licence field; GETs for `README.md`, `LICENSE`, `LICENSE.md`, `results/LICENSE` at the bucket root returned 404; `results/README.md` (H5) has no licence, citation or terms text; `board.html` has no licence/citation text (grep). `space/static/logos/SOURCES.md`: "Trademarks of their owners, shown only to identify each harness." H8 "Your Content": "If you decide to set your Repository **public**, you **grant each User** a perpetual, irrevocable, worldwide, royalty-free, non-exclusive license to use, display, publish, reproduce, distribute, and make derivative works of your Content through our Services and functionalities"; "Repository" is defined as "a data structure which contains all of the project files and the entire revision history" (a bucket has no revision history in the API read); "Any Content you download … is at your own risk and subject to these Terms and/or the terms accompanying such Content."
Retrieved: 2026-11-29T19:14:29Z–19:22:51Z
Implication for the spec: Until E1 (or the author) settles terms, the HH record should commit derived values (per-task pass/scored/infra counts, rates, intervals) plus pins and attribution, not copies of HF's CSVs; retaining raw CSVs in the repository waits on an explicit grant or an operator decision. Attribution text should name the board, its author, the release and the URLs. Logos stay out (HH policy is name-only; HF itself flags trademarks).
Outline delta: EXTENDS OL-20 (licence of the HF data); EXTENDS OL-11.
Limitations: Not legal advice. Whether derived per-task counts are protectable was not assessed. The author's intent may be stated elsewhere (e.g. Space discussions, LAB_NOTEBOOK.md, docs/decisions.md — not read).

### F13 — What an `hh-external-reference/1` record must carry (design proposal)
Claim: A committed external-reference record can be fully reproducible and honestly labelled if it carries source pins, the consumed-file hashes, the task sets with their provenance, the estimator and seed, per-task counts, typed refusals and fixed labels.
Status: UNVERIFIED (design proposal resting on F1–F12)
Evidence kind: design proposal
Evidence: F1 (pins), F3 (schema), F4 (HF's rules), F6–F7 (differences), F8 (computation), F12 (terms); experiments spec REQ-XC-014 ("HF figures appear only as labelled external priors (version, provider, date)") and REQ-XD-092.
Proposed shape (field names indicative):
```text
schema: hh-external-reference/1
source: {board: "joelniklaus/harness-leaderboard", author: "Joel Niklaus",
         release: "0.1.12", release_date: "2026-11-28",
         space_tag: "v0.1.12", space_commit: "ea66bea761dd57ab90c6649290acdd891c92cfdb",
         bucket: "joelniklaus/harness-leaderboard",
         index: {url: ".../resolve/results/index.json",
                 sha256: "5242cc6f…d2d2", bytes: 483155, fetched_at: <UTC>},
         files: [{path: "results/<h>/GLM-5.3-Flash_<e>/terminal-bench-2.1/trials.csv",
                  sha256: <from index, re-verified>, bytes}, …],
         benchmark: {name: "terminal-bench-2.1", hf_commit: "d49e28f1…",
                     hh_commit: "12b75656…", identity_basis: "spec §3.1; research/25 F1"},
         licence: {space: "apache-2.0 (README front matter)", data: "none stated" | <grant ref>},
         attribution: <fixed sentence>}
task_sets: [{id: "P2-FP-10", tasks: [...], source: {path, sha256, field}},
            {id: "P4-C-37", tasks: [...], source: {path: "docs/build/reports/2026-11-24-fp-p4c-prereg.json",
             sha256: "1d55d48a…722d", field: "held_out"}}]
computation: {script: {path, sha256}, python: ">=3.x stdlib",
              estimator: "equal-task mean of passed/scored; infra-excluded unscored",
              interval_primary: {kind: "task_bootstrap_percentile", draws: 10000, level: 0.95,
                                 seed: "<string>:<set>:<T>", quantile_rule: "statistics.quantiles n=40 inclusive"},
              interval_hf_rule: {kind: "wilson_fractional_passes", z: 1.96},
              paired: "shared index stream per task set"}
cells: [{harness, harness_version_hf, effort, provider_mix, run_id_span, task_set,
         per_task: [{task, passes, scored, infra_excluded}],
         rate_ppm, interval_ppm, wilson_ppm, pass_all3_ppm, pass_any3_ppm, state}]
method_differences: [<F7 rows as {dimension, hf, hh_p2, hh_p4c, source}>]
labels: [fixed strings, below]
refusals: [typed states, below]
recorded_at, ticket
```
Labels (verbatim candidates): "external reference — different serving setup, 3 attempts, HF's harness versions; not an HH measurement" (brief W1-5); "HF Harness Leaderboard v0.1.12 (2026-11-28), provider zai-org via the HF router, efforts low/high, open internet"; "harness versions differ: Pi 1.2.0 vs HH 0.52.3; Claude Code 2.1.300 vs HH 2.1.50; mini-swe-agent 2.4.6 on both"; "P4-C's HH arm is the HH-native port of mini-swe-agent, not the original"; "descriptive; no test between HH and HF".
Typed refusals/states: `refused{index_sha256_mismatch}`, `refused{file_sha256_mismatch:<path>}`, `refused{release_mismatch:<got>}` (fetched index not the pinned release), `refused{schema_drift}` (missing columns), `unavailable{task_absent_on_hf:<task>}` (task not in the cell; e.g. `qemu-startup`/`qemu-alpine-ssh` if ever in an HH set), `unavailable{task_unscored_on_hf:<task>}` (all attempts infra-excluded), `partial{attempts_lt_3:<task>}`, `unavailable{cell_absent:<harness>/<model>_<effort>}`, `withheld{licence_unresolved}` for any raw-row copy. A set with a refused or unavailable task refuses its aggregate (no silent re-weighting), mirroring HH's unresolved-cell rule.
Retrieved: n/a (proposal)
Implication for the spec: B4 registers the schema and checker; A3 consumes `cells[].per_task` for discordance; the site renders only from this record.
Outline delta: EXTENDS OL-11, OL-24.
Limitations: Field names are illustrative; codec registration and checker integration are B4's.

### F14 — The board will change: Unreleased corrections and a provider switch
Claim: HF's Unreleased changelog lists corrections (re-runs of late-agent attempts including one on-board Claude Code attempt, answer-key verdict fixes, overload re-runs) that ship in a later release, and GLM-5.3-Flash is now served by Baseten instead of Z.ai/Novita, so v0.1.12's matched numbers will not be what the live board shows later.
Status: VERIFIED (statements read); size of future changes on HH's sets UNVERIFIED
Evidence kind: source inspection
Evidence: H3 CHANGELOG `## Unreleased` entries dated 2026-11-29 ("432 more attempts whose agent kept working after its time was up run again … Claude Code … 1 each … The re-runs replace the old attempts with the next corrections release"; "12 sanitize-git-repo attempts no longer count as answer-key fails" — 11 Ripple, 1 Flint, none GLM; "Attempts cut short by our own overload of a provider run again" — Baseten GLM) and v0.1.12 (Baseten join, 2026-11-27). Space `main` (`7f728dca…`, 18:20:30Z) is already ahead of tag `v0.1.12`.
Retrieved: 2026-11-29T19:14:29Z
Implication for the spec: Pin v0.1.12 for launch; a later re-pin is a new record (append-only), never an in-place update, and the site should date the reference.
Outline delta: EXTENDS OL-11.
Limitations: Which of HH's 37 tasks the future re-runs touch is unknown.

## Recomputation (script and exact output)

Environment: macOS host, `python3` 3.15.2, stdlib only, scratch directory `/tmp/hh-A2/` (inputs fetched 2026-11-29T19:14:53Z, verified against `index.json`). Command: `python3 /tmp/hh-A2/hf_reference_recompute.py`, run 2026-11-29T19:23:28Z. Script sha256 `9e4d05c221e6d238708a15145007d93f8951013cc26171e4d6b02db6226efdd9`; output sha256 `0333e795480029806714f4cf87bab728454c159c7a4534bc96b143eae45c024f`. The seed is the string `hh-A2:hf-v0.1.12:task-bootstrap:<set>:<T>` (Python's `random.Random(str)` seeds from SHA-512 of the string, independent of `PYTHONHASHSEED`).

```python
"""A2 recomputation: HF Harness Leaderboard v0.1.12 matched-task rates (stdlib only).

Inputs (all under /tmp/hh-A2/): index.json and the six per-cell trials.csv files
fetched from https://huggingface.co/buckets/joelniklaus/harness-leaderboard/resolve/results/
<harness>/GLM-5.3-Flash_<effort>/terminal-bench-2.1/trials.csv, saved as cells/<h>-<e>-trials.csv.
Every input is checked against the sha256 that index.json lists before use (refuse on mismatch).

Estimator: per task, passes/scored over verdict in {pass, fail} (infra-excluded rows are not
scored, as on the board); aggregate = equal-weight mean over the tasks of the set (HF's cell
`rate` rule restricted to the set). Interval: task bootstrap, 10,000 draws, 95% percentile
(statistics.quantiles n=40 inclusive, as HF's _ci95), one seeded index stream per task set
shared by all six cells so high-low differences are paired. Also HF's own cell CI rule
(Wilson on passed-task-equivalents over n_tasks) for comparison.
"""
import csv, hashlib, json, random, statistics, sys

BASE = "/tmp/hh-A2"
DRAWS = 10_000
SEED = "hh-A2:hf-v0.1.12:task-bootstrap"
HARNESSES = ("mini-swe-agent", "pi", "claude-code")
EFFORTS = ("high", "low")
P2_10 = ["overfull-hbox", "write-compressor", "fix-code-vulnerability", "regex-log", "build-cython-ext",
         "headless-terminal", "multi-source-data-merger", "largest-eigenval", "gcode-to-text", "sanitize-git-repo"]
PREREG = "docs/build/reports/2026-11-24-fp-p4c-prereg.json"
P4C_37 = json.load(open(PREREG))["held_out"]


def wilson(k, n, z=1.96):  # HF hlb/scoring.py wilson()
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n)
    h = z * (p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5
    return max(0.0, (c - h) / d), min(1.0, (c + h) / d)


def ci95(xs):
    q = statistics.quantiles([round(x, 12) for x in xs], n=40, method="inclusive")
    return q[0], q[-1]


index = json.load(open(f"{BASE}/index.json"))
assert index["release"] == "0.1.12", index["release"]
tally, infra = {}, {}
for h in HARNESSES:
    for e in EFFORTS:
        key = f"results/{h}/GLM-5.3-Flash_{e}/terminal-bench-2.1/trials.csv"
        path = f"{BASE}/cells/{h}-{e}-trials.csv"
        raw = open(path, "rb").read()
        got = hashlib.sha256(raw).hexdigest()
        if got != index["files"][key]["sha256"]:
            sys.exit(f"REFUSE sha256 mismatch {key}: {got}")
        t, x = {}, {}
        for r in csv.DictReader(raw.decode().splitlines()):
            assert r["model"] == "zai-org/GLM-5.3-Flash" and r["effort"] == e and r["benchmark"] == "terminal-bench-2.1"
            k, n = t.get(r["task"], (0, 0))
            if r["verdict"] in ("pass", "fail"):
                t[r["task"]] = (k + (r["verdict"] == "pass"), n + 1)
            else:
                assert r["verdict"] == "infra-excluded"; t.setdefault(r["task"], (0, 0))
                x[r["task"]] = x.get(r["task"], 0) + 1
        tally[h, e], infra[h, e] = t, x
        summ = json.load(open(f"{BASE}/cells/{h}-{e}-summary.json"))["board"]
        full = sum(k / n for k, n in t.values() if n) / sum(1 for k, n in t.values() if n)
        print(f"check {h:14s} {e:4s} sha256 ok; all-87 recomputed rate {full:.4f} vs summary.json rate {summ['rate']} "
              f"(n_tasks {sum(1 for k,n in t.values() if n)} vs {summ['n_tasks']})")

print(f"\nbootstrap: {DRAWS} draws, seed string {SEED!r}:<set>:<T>, 95% percentile")
for name, tasks in (("P2-10", P2_10), ("P4C-37", P4C_37)):
    T = len(tasks)
    rng = random.Random(f"{SEED}:{name}:{T}")
    draws = [[rng.randrange(T) for _ in range(T)] for _ in range(DRAWS)]
    print(f"\n=== {name} (T={T}) ===")
    missing = {(h, e): [t for t in tasks if tally[h, e].get(t, (0, 0))[1] == 0] for h in HARNESSES for e in EFFORTS}
    print("tasks missing/unscored on HF:", {f"{h}/{e}": m for (h, e), m in missing.items() if m} or "none")
    hdr = "task".ljust(28) + "".join(f"{h[:4]}-{e[:1]}".rjust(10) for h in HARNESSES for e in EFFORTS)
    print(hdr + "   (passes/scored [infra-excluded])")
    for t in tasks:
        row = t.ljust(28)
        for h in HARNESSES:
            for e in EFFORTS:
                k, n = tally[h, e].get(t, (0, 0)); xi = infra[h, e].get(t, 0)
                row += (f"{k}/{n}" + (f"[{xi}]" if xi else "")).rjust(10)
        print(row)
    per = {}
    for h in HARNESSES:
        for e in EFFORTS:
            x = [tally[h, e][t][0] / tally[h, e][t][1] for t in tasks]
            per[h, e] = x
            m = sum(x) / T
            lo, hi = ci95([sum(x[i] for i in d) / T for d in draws])
            wl, wh = wilson(sum(x), T)
            all3 = sum(1 for t in tasks if tally[h, e][t] == (3, 3)) / T
            any3 = sum(1 for t in tasks if tally[h, e][t][0] >= 1) / T
            nx = sum(infra[h, e].get(t, 0) for t in tasks)
            print(f"{h:14s} {e:4s} rate {m*100:5.1f}%  boot95 [{lo*100:5.1f}, {hi*100:5.1f}]  "
                  f"HF-rule Wilson [{wl*100:5.1f}, {wh*100:5.1f}]  pass^3 {all3*100:5.1f}%  pass@3 {any3*100:5.1f}%  "
                  f"scored {sum(tally[h,e][t][1] for t in tasks)}  infra-excluded {nx}")
    for h in HARNESSES:
        d = [a - b for a, b in zip(per[h, "high"], per[h, "low"])]
        lo, hi = ci95([sum(d[i] for i in dr) / T for dr in draws])
        print(f"paired high-low {h:14s} {sum(d)/T*100:+5.1f} pp  boot95 [{lo*100:+5.1f}, {hi*100:+5.1f}]")
```

Exact output:

```text
check mini-swe-agent high sha256 ok; all-87 recomputed rate 0.6705 vs summary.json rate 0.6705 (n_tasks 87 vs 87)
check mini-swe-agent low  sha256 ok; all-87 recomputed rate 0.6398 vs summary.json rate 0.6398 (n_tasks 87 vs 87)
check pi             high sha256 ok; all-87 recomputed rate 0.7088 vs summary.json rate 0.7088 (n_tasks 87 vs 87)
check pi             low  sha256 ok; all-87 recomputed rate 0.6360 vs summary.json rate 0.636 (n_tasks 87 vs 87)
check claude-code    high sha256 ok; all-87 recomputed rate 0.6513 vs summary.json rate 0.6513 (n_tasks 87 vs 87)
check claude-code    low  sha256 ok; all-87 recomputed rate 0.6475 vs summary.json rate 0.6475 (n_tasks 87 vs 87)

bootstrap: 10000 draws, seed string 'hh-A2:hf-v0.1.12:task-bootstrap':<set>:<T>, 95% percentile

=== P2-10 (T=10) ===
tasks missing/unscored on HF: none
task                            mini-h    mini-l      pi-h      pi-l    clau-h    clau-l   (passes/scored [infra-excluded])
overfull-hbox                      3/3       2/3       3/3       2/3       3/3       3/3
write-compressor                   1/3       1/3       3/3       2/3       1/3       2/3
fix-code-vulnerability             3/3       3/3       3/3       3/3       3/3       3/3
regex-log                          2/3       2/3       3/3       3/3       3/3       3/3
build-cython-ext                   3/3       3/3       3/3       3/3       3/3       3/3
headless-terminal                  3/3       2/3       2/3       1/3       3/3       1/3
multi-source-data-merger           3/3       3/3       3/3       3/3       3/3       3/3
largest-eigenval                   1/3       1/3       3/3       3/3    0/3[1]       2/3
gcode-to-text                      0/3       0/3    0/3[3]    2/3[4]    1/3[3]    2/3[2]
sanitize-git-repo                  3/3       2/3       3/3       3/3       2/3       3/3
mini-swe-agent high rate  73.3%  boot95 [ 50.0,  93.3]  HF-rule Wilson [ 42.7,  91.0]  pass^3  60.0%  pass@3  90.0%  scored 30  infra-excluded 0
mini-swe-agent low  rate  63.3%  boot95 [ 43.3,  83.3]  HF-rule Wilson [ 34.0,  85.3]  pass^3  30.0%  pass@3  90.0%  scored 30  infra-excluded 0
pi             high rate  86.7%  boot95 [ 66.7, 100.0]  HF-rule Wilson [ 55.9,  97.1]  pass^3  80.0%  pass@3  90.0%  scored 30  infra-excluded 3
pi             low  rate  83.3%  boot95 [ 66.7,  96.7]  HF-rule Wilson [ 52.4,  95.8]  pass^3  60.0%  pass@3 100.0%  scored 30  infra-excluded 4
claude-code    high rate  73.3%  boot95 [ 50.0,  93.3]  HF-rule Wilson [ 42.7,  91.0]  pass^3  60.0%  pass@3  90.0%  scored 30  infra-excluded 4
claude-code    low  rate  83.3%  boot95 [ 70.0,  96.7]  HF-rule Wilson [ 52.4,  95.8]  pass^3  60.0%  pass@3 100.0%  scored 30  infra-excluded 2
paired high-low mini-swe-agent +10.0 pp  boot95 [ +0.0, +20.0]
paired high-low pi              +3.3 pp  boot95 [-16.7, +20.0]
paired high-low claude-code    -10.0 pp  boot95 [-30.0, +13.3]

=== P4C-37 (T=37) ===
tasks missing/unscored on HF: none
task                            mini-h    mini-l      pi-h      pi-l    clau-h    clau-l   (passes/scored [infra-excluded])
prove-plus-comm                    3/3       3/3       3/3       3/3       3/3       3/3
fix-git                            3/3       3/3       3/3       3/3       3/3       3/3
overfull-hbox                      3/3       2/3       3/3       2/3       3/3       3/3
configure-git-webserver            3/3       3/3       1/3       3/3       2/3       2/3
make-doom-for-mips              0/3[1]    0/3[6]       0/3    0/3[1]       0/3    0/3[3]
model-extraction-relu-logits       0/3       1/3       0/3       2/3       0/3       2/3
sparql-university                  1/3       1/3       3/3       1/3       2/3       2/3
torch-tensor-parallelism           3/3       3/3       2/3       1/3       3/3       1/3
write-compressor                   1/3       1/3       3/3       2/3       1/3       2/3
password-recovery                  3/3       1/3    3/3[1]       2/3       3/3       3/3
gpt2-codegolf                      1/3       0/3       0/3       3/3       2/3       2/3
fix-code-vulnerability             3/3       3/3       3/3       3/3       3/3       3/3
build-cython-ext                   3/3       3/3       3/3       3/3       3/3       3/3
count-dataset-tokens               3/3       3/3       2/3       1/3       3/3       3/3
multi-source-data-merger           3/3       3/3       3/3       3/3       3/3       3/3
kv-store-grpc                      2/3       2/3       3/3       3/3       3/3       2/3
headless-terminal                  3/3       2/3       2/3       1/3       3/3       1/3
git-leak-recovery                  3/3       3/3       3/3       3/3       3/3       3/3
polyglot-c-py                      3/3       3/3       3/3       3/3       3/3       3/3
regex-log                          2/3       2/3       3/3       3/3       3/3       3/3
vulnerable-secret                  3/3       3/3       3/3       3/3       3/3       3/3
adaptive-rejection-sampler      1/3[4]       2/3       1/3       2/3       0/3    3/3[2]
chess-best-move                    3/3       0/3    1/3[3]    0/3[3]    1/3[3]    1/3[3]
hf-model-inference                 3/3       3/3       3/3       3/3       3/3       3/3
raman-fitting                      0/3       1/3    0/3[1]       1/3    0/3[2]    0/3[2]
sanitize-git-repo                  3/3       2/3       3/3       3/3       2/3       3/3
git-multibranch                    3/3       3/3       3/3       3/3       3/3       3/3
db-wal-recovery                    1/3       1/3       2/3       1/3       3/3       2/3
nginx-request-logging              3/3       3/3       3/3       3/3       3/3       2/3
tune-mjcf                          2/3       2/3       1/3       1/3       1/3       1/3
query-optimize                     0/3       0/3       0/3       0/3       0/3       0/3
merge-diff-arc-agi-task            2/3       3/3       3/3       2/3       1/3       3/3
log-summary-date-ranges            3/3       3/3       3/3       3/3       3/3       3/3
sqlite-db-truncate                 3/3       3/3       3/3       3/3       3/3       3/3
pypi-server                        3/3       3/3       3/3       3/3       3/3       3/3
largest-eigenval                   1/3       1/3       3/3       3/3    0/3[1]       2/3
gcode-to-text                      0/3       0/3    0/3[3]    2/3[4]    1/3[3]    2/3[2]
mini-swe-agent high rate  72.1%  boot95 [ 59.5,  83.8]  HF-rule Wilson [ 56.1,  83.9]  pass^3  59.5%  pass@3  86.5%  scored 111  infra-excluded 5
mini-swe-agent low  rate  67.6%  boot95 [ 55.0,  79.3]  HF-rule Wilson [ 51.5,  80.4]  pass^3  48.6%  pass@3  86.5%  scored 111  infra-excluded 6
pi             high rate  73.0%  boot95 [ 60.4,  84.7]  HF-rule Wilson [ 57.0,  84.6]  pass^3  62.2%  pass@3  83.8%  scored 111  infra-excluded 8
pi             low  rate  73.0%  boot95 [ 61.3,  83.8]  HF-rule Wilson [ 57.0,  84.6]  pass^3  54.1%  pass@3  91.9%  scored 111  infra-excluded 8
claude-code    high rate  71.2%  boot95 [ 58.6,  83.8]  HF-rule Wilson [ 55.1,  83.2]  pass^3  59.5%  pass@3  83.8%  scored 111  infra-excluded 9
claude-code    low  rate  75.7%  boot95 [ 64.9,  85.6]  HF-rule Wilson [ 59.9,  86.6]  pass^3  54.1%  pass@3  91.9%  scored 111  infra-excluded 12
paired high-low mini-swe-agent  +4.5 pp  boot95 [ -2.7, +12.6]
paired high-low pi              +0.0 pp  boot95 [-10.8,  +9.9]
paired high-low claude-code     -4.5 pp  boot95 [-15.3,  +6.3]
```

Cross-check with the brief's starting script (`~/hh-launch/evidence/hf_matched_tasks.py`, sha256 `de158995…5d4d`, run 19:23:28Z):

```text
mini-swe-agent  high  HF on P2 10-task set: 0.733 (missing 0)   HF on P4-C 37-task set: 0.721 (missing 0)
mini-swe-agent  low   HF on P2 10-task set: 0.633 (missing 0)   HF on P4-C 37-task set: 0.676 (missing 0)
pi              high  HF on P2 10-task set: 0.867 (missing 0)   HF on P4-C 37-task set: 0.730 (missing 0)
pi              low   HF on P2 10-task set: 0.833 (missing 0)   HF on P4-C 37-task set: 0.730 (missing 0)
claude-code     high  HF on P2 10-task set: 0.733 (missing 0)   HF on P4-C 37-task set: 0.712 (missing 0)
claude-code     low   HF on P2 10-task set: 0.833 (missing 0)   HF on P4-C 37-task set: 0.757 (missing 0)
```

## Answer and completion assessment

1. **Data model and pinning (F1–F3).** The live release is v0.1.12 (2026-11-28; 196 cells, 68,632 trials). `results/` is rebuilt in place on each release; there is no versioned bucket path and the bucket API exposes no revisions. A reproducible HH snapshot pins `release`, `index.json` sha256 `5242cc6f…d2d2`, each consumed file's sha256 (re-verified), and the Space tag commit `ea66bea7…` for the scoring code. The audit evidence set shows no drift (all hashes match; live `/api/index` equals the snapshot apart from `generated_at`).
2. **Scoring and conditions (F4–F6).** Rate = equal-task mean of passed/scored; infra-excluded unscored; three scored attempts per task (all six cells complete); cell CI = Wilson on fractional passes; macro CI = Agresti–Coull; ties = paired task bootstrap, 2,000 resamples, seed 20261020; cheating = access to answer → fail; provider exhaustion after 6 failures → fails. Effort set via each harness and enforced per call by an in-sandbox meter; provider `zai-org` (few Novita); open internet; benchmark-declared time limits (agents not stopped at the limit before 2026-11-19; re-runs since); original trials used harness-default context/reply limits for CC (200k/32k) and Pi (128k/16,384), mini none. Versions: HF mini 2.4.6 / Pi 1.2.0 / CC 2.1.300 vs HH 2.4.6 / 0.52.3 / 2.1.50.
3. **Method differences (F7)** are tabulated: serving route and provider, attempts (3 vs 5), harness versions (Pi, CC), CC wire translation, network (open vs allowlisted), agent-time enforcement history, verifier limits, context/reply settings, infra and integrity rules, estimator and intervals, concurrency, environment, dates, cost basis; for P4-C also the HH-native port.
4. **Recomputation (F8–F10).** HF on P2 10: mini 73.3% [50.0, 93.3] / 63.3%, Pi 86.7% [66.7, 100] / 83.3%, CC 73.3% [50.0, 93.3] / 83.3% (high / low); on P4-C 37: mini 72.1% [59.5, 83.8] / 67.6% [55.0, 79.3], Pi 73.0% / 73.0%, CC 71.2% / 75.7% (task bootstrap, 10,000 draws, seeded). No matched task is missing on HF. HH sits 13–25 pp lower (descriptive). HF's own low→high effort difference on the 37 tasks (+4.5 pp mini) has an interval of [−2.7, +12.6], so "diverges from HF" overstates it.
5. **Licence (F12).** Space: Apache-2.0 by front matter only. Bucket data: no licence or terms stated (UNVERIFIED for redistribution). HF ToS public-Repository grant is scoped to HF's services. Recommend committing derived values with attribution and pins, not raw CSVs, pending E1/operator.
6. **Record (F13)** specified with pins, computation, labels and typed refusals.

Settled: the numbers, pins, rules and version facts. Not settled (acceptable for this row): HH-side context/reply/sampling settings and the P4-C egress epoch (A3 territory); the Pi package identity question; data reuse terms (E1). No technical blocker for building the record at $0.

## Open questions

| id | question | owner | affects | operator decision? |
|---|---|---|---|---|
| OQ-A2-1 | May HH commit copies of HF's per-cell `trials.csv` (raw rows), or only derived per-task counts and rates? No data licence is stated (F12). Options: derived-only (recommended default), ask the author (courtesy note, E2), or treat HF ToS as sufficient. | E1 → operator | B4, E2, H1 | yes |
| OQ-A2-2 | Is HH's Pi 0.52.3 the same npm package line as HF's `@earendil-works/pi-coding-agent` 1.2.0, and why was 0.52.3 frozen when 1.x existed (F6)? Affects how the Pi comparison is labelled. | A3 (record read) | A3, B3, E2 | no |
| OQ-A2-3 | Did P2 (W4/W4x) apply a 900 s verifier cap, and why does the P4-C r5c record show 1800 s for `query-optimize` (F11)? | A3 | A3, C3 copy | no |
| OQ-A2-4 | Which interval does the site show for the HF marker: HH's task bootstrap (recommended, comparable to HH's descriptive bootstrap) or HF's own Wilson rule (reproduces HF's method)? Record carries both. | B3 | B3, B4 | no |
| OQ-A2-5 | Pin policy after launch: does the site keep v0.1.12 or re-pin when HF ships the corrections release (F14)? A re-pin is a new record and a publication-gate batch. | H1 | B4, H1 | yes (publication gate) |
| OQ-A2-6 | Should the effort framing in launch copy be corrected from "diverges from HF" to "neither source separates low from high on these tasks" (F9)? | E2 / A1 claims register | A1, C3, E2 | no (claims accuracy) |

## Spec requirements emitted

| id | requirement (candidate) | rationale / findings | OL | acceptance |
|---|---|---|---|---|
| REQ-LA-101 | The HF external reference SHALL be a committed `hh-external-reference/1` record carrying `release`, release date, Space tag and commit, bucket, `index.json` URL, sha256, bytes and fetch time, and every consumed file's path, sha256 and bytes. | F1, F13 | OL-11, OL-24 | Schema test: a record missing any pin fails the site checker. |
| REQ-LA-102 | The fetch script SHALL verify each fetched file's sha256 against both the fetched `index.json` and the record's pins, and SHALL refuse (`refused{index_sha256_mismatch}`, `refused{file_sha256_mismatch}`, `refused{release_mismatch}`) rather than compute on unpinned bytes. | F1, F2 | OL-11 | Tamper fixtures (one changed byte; a different `release`) each yield the typed refusal. |
| REQ-LA-103 | The record SHALL be produced by a stdlib-only, deterministic script committed in the repository; re-running it on the pinned inputs SHALL reproduce the record byte-for-byte. | F8 | OL-11, OL-24 | Recompute-equality test in the site check suite. |
| REQ-LA-104 | The script SHALL reproduce HF's published all-87 cell `rate` for every consumed cell from the per-trial rows before computing any subset, and SHALL refuse on disagreement. | F4, F8 | OL-11 | Fixture with a perturbed row fails the self-check. |
| REQ-LA-105 | Per task the record SHALL carry passes, scored attempts and infra-excluded count for each harness × effort cell and task set; infra-excluded trials SHALL NOT be scored. | F3, F8 | OL-11 | Golden per-task table for v0.1.12 equals the §Recomputation output. |
| REQ-LA-106 | The aggregate SHALL be the equal-task mean over the HH task set; the primary interval SHALL be a seeded task-bootstrap 95% percentile interval with ≥ 10,000 draws and the seed and quantile rule recorded; HF's own Wilson-on-fractional-passes interval MAY be carried, labelled as HF's rule. | F4, F8 | OL-11 | Recompute test; label check distinguishes the two interval kinds. |
| REQ-LA-107 | High–low differences SHALL use a paired bootstrap over a shared index stream and SHALL be labelled descriptive; launch copy SHALL NOT state that HH's effort result diverges from HF's unless an interval supports it. | F9 | OL-04, OL-23 | Claims check rejects "diverges" wording without a cited interval. |
| REQ-LA-108 | Task sets SHALL be read from committed HH records (the P2 packet/window task list; P4-C prereg `held_out`) with path, sha256 and field recorded, never hand-typed. | F8, F13 | OL-11 | Changing the prereg hash refuses the record. |
| REQ-LA-109 | A task absent or wholly unscored on HF, a cell absent, or a task with fewer than 3 scored attempts SHALL produce a typed state (`unavailable{task_absent_on_hf}`, `unavailable{task_unscored_on_hf}`, `unavailable{cell_absent}`, `partial{attempts_lt_3}`) and SHALL make the affected set aggregate refuse, never re-weight silently. | F3, F13 | OL-11, OL-24 | Fixture removing one task's rows yields the refusal. |
| REQ-LA-110 | Every surface showing HF figures SHALL carry the label "external reference — different serving setup, 3 attempts, HF's harness versions; not an HH measurement" plus release, date, provider and effort, and SHALL name the version differences (Pi 1.2.0 vs 0.52.3; Claude Code 2.1.300 vs 2.1.50). | F5, F6, REQ-XC-014 | OL-04, OL-11, OL-24 | Claims/label checker; mutation self-test. |
| REQ-LA-111 | The record SHALL carry a method-differences list (dimension, HF value, HH P2 value, HH P4-C value, source) covering at least the F7 dimensions, with `not_recorded` where HH's value is not in a committed record. | F7 | OL-04, OL-11 | Schema test requires the dimensions; no empty cells without a typed state. |
| REQ-LA-112 | P4-C comparisons with HF SHALL state that HH's arm is the HH-native port of mini-swe-agent while HF's is the original harness. | F7, F10 | OL-04 | Label check on P4-C external-reference panel. |
| REQ-LA-113 | No surface SHALL present a significance test, p-value or "tied/different" verdict between HH and HF numbers; HH–HF gaps are descriptive. | F10 | OL-04, OL-23 | Claims checker bans test language in the external-reference panel. |
| REQ-LA-114 | Pending a recorded licence decision, the repository SHALL commit only derived values (per-task counts, rates, intervals), pins and an attribution sentence for the HF data, not copies of HF's CSV rows; logos SHALL NOT be used. | F12 | OL-20, OL-11 | Repository check: no `trials.csv` content from HF under version control; E1/operator record cited. |
| REQ-LA-115 | A newer HF release SHALL be adopted only as a new, separately pinned record through the publication gate; an existing record SHALL never be updated in place. | F1, F14 | OL-11, OL-24 | Append-only check on `hh-external-reference/1` records. |
| REQ-LA-116 | The record SHALL carry HF's trial date span and provider mix derived from `run_id` and `provider`, and the statement that the cells mix original and re-run trials. | F5 | OL-11 | Recompute test over the pinned CSVs. |

## Handoff

- **Dependencies resolved:** none were required (wave 1). This note supplies A3 (gap diagnosis) with per-task HF counts, timeout counts, the method-difference table and three record discrepancies (OQ-A2-2, OQ-A2-3); B3/B4 with the record shape, labels, refusals and interval choices; E1 with the licence facts (F12); E2/A1 with the effort-framing correction (F9).
- **Proposed follow-up:** A3 should read HH-side context/reply/sampling settings and the P4-C egress epoch to fill the `not_recorded` cells of F7, and resolve the verifier-deadline discrepancy. No new row is proposed.
- **Conflicts with other notes:** the brief §1.1 reading "The effort result diverges from HF's" is not supported as stated (F9); the brief's "HH's 900 s verifier cap" candidate cause does not hold for `query-optimize` in the P4-C r5c record (F11). 26_ollama-glm F16 is confirmed and extended (dates, versions, context settings). 27_harness-survey's HF pins (Pi 1.2.0, CC 2.1.300, mini 2.4.6) are confirmed for v0.1.12.
- **Capability/portfolio disposition changes:** none. The HF numbers are an external reference only, never `live-executed` or HH-measured.
- **Scratch:** all fetched files, the script and its output are under `/tmp/hh-A2/` (not committed). No spend, no external writes, no git commands beyond `git status`/`git log`.

> 2026-11-29 (coordinator): the inline script's absolute checkout path for `PREREG` was replaced by the repository-relative path so this file passes `scripts/check-living-docs.sh` (the experiments-ledger precedent); no other byte changed.
