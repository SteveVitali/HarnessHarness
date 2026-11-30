# 47_plain-language-layer — Plain-language presentation layer for the results site (Q-L3)
Stream: B
Researched: 2026-11-29 (inspection, scratch prototypes and builds 2026-11-29T20:35Z–21:20Z)
Author: Devin fresh-context subagent (launch program row B2)
Ledger rows covered: B2
Repository baseline: 844f199d (worktree `claude/launch-spec`; the only working-tree changes are other program rows' untracked notes and the launch program files. Nothing in the repository was written except this note. Scratch prototypes and two site builds went to `/tmp/hh-B2/`. No scratch worktree was created, because builds with `--out` write nothing in the repository, as shown by `git status --porcelain` before and after)
Confidence overall: medium-high. The checker surfaces, data facts and conflicts are verified by source and scratch execution. The grammar, lattice and leg designs are proposals (UNVERIFIED as implementations) whose key computations were prototyped in scratch.

## Scope and method

I read the brief (§2.2 Q-L1/Q-L3, §3 W2-1/W2-5 and §5, §6), the ledger row B2 and its execution contract, CONVENTIONS, the outline trace, root and `docs/` AGENTS.md, and both dependency notes in full ([46](../research/46_site-anatomy.md) B1, [43](../research/43_results-inventory.md) A1). I also read [44](../research/44_hf-board-reference.md) F8–F13 and its requirements, which constrain the external-reference grammar. Repository sources:

- **Site generator:** `scripts/site/hhsite/derive.py` (full), `values.py` (full), `sitepages.py` (bounded: :1–215, :1800–2010, :2100–2440), `pages.shell` (:94–140).
- **Checker and lexicon:** `scripts/check-site.sh` (legs 1–7 and 9 in full), `scripts/claims-lexicon.json`, `scripts/ci/test-check-site.sh` (mutation letters).
- **Producer:** `crates/hh-runner/src/fp_w4x.rs:1045–1070` and `fp_results.rs:60–80`.
- **Experiments spec:** `docs/experiments-spec.md` §8.5–§8.8 and §9.1–§9.4, at :1700–1860.
- **Packets** (opened with stdlib Python): P2-FP, P3-L1, P3-L2, P4-FP, P4-C executed, P4-C completion, R7.9 activation refold, the P2 prereg, publication record `phase-4-2026-11-28.json` and the completion authorization record.

Scratch work:

- `/tmp/hh-B2/proto.py` renders candidate sentences from packet pointers with integer-exact formatting, then runs the lexicon, conditional, ranks and reserved-spelling rules of `check-site.sh` over them.
- `/tmp/hh-B2/dedup.py` and `dedup2.py` run the label de-duplication over the real `/phase-4/` label set.
- `build.py --out /tmp/hh-B2/{pub,int}` builds give the "before" text.

No spend. No network. No external writes.

---

### F1 — The plain layer can be inserted without touching packets, as a projection plus render plus check triple
Claim: Each plain sentence can be generated at projection time from named inputs into site-data, rendered by `sitepages`, and recomputed from the packets by a new checker leg. The packets, the publication pins and the existing provenance semantics stay unchanged.
Status: PARTIALLY VERIFIED (insertion points verified; the triple is a design proposal)
Evidence kind: source inspection + design proposal
Evidence:
- `values.derived(derivation, inputs, out)` (values.py:117) already models a registered-derivation output with its consumed `src` refs. The drift leg pins every site-data byte (check-site.sh build steps; REQ-XF-127).
- The provenance leg (check-site.sh:573–668) resolves `data-src`, checks `data-sha` and compares formatted values for `class="num"` spans only (B1 F4).
- B1 F1 classifies every change as projection, renderer or `inputs.json`. Sentences and the label disclosure are projection plus renderer changes, so no pin changes (B1 F8).

Retrieved: 2026-11-29T20:50Z
Implication for the spec: Sentences are projected into site-data as `plain` objects. Each object holds the template id, the template sha, the slot list with `src` and formatted text, the class and the final text. The renderer emits them. A new `sentences` leg recomputes each sentence **from the packets, not from site-data**, so a stale projection, a hand edit or a renderer paraphrase each fail by name. Projection and renderer only: no publication record is needed for the layer itself.
Outline delta: EXTENDS OL-12 — concrete data path; CONFIRMS thesis T4's feasibility conditional on F9's leg.
Limitations: The checker reuses the registered engine (CC1 forbids a second formatter). Engine correctness is therefore pinned by golden sentence tests (F9), not by an independent reimplementation.

### F2 — A1's and the brief's candidate wording "no difference detected" is itself site-banned; "tie" and "same accuracy" are not caught at all
Claim: `"no difference"` is in `site_banned`, so CL-05 ("No difference between the harnesses was detected") and the brief §5 claim ("with no difference detected (Holm)") fail the lexicon leg on the site. Meanwhile "tie", "same accuracy" and "as accurate" pass every current leg.
Status: VERIFIED
Evidence kind: recorded execution (scratch) + source inspection
Evidence: `scripts/claims-lexicon.json` `site_banned` contains "no difference", "winner", "statistically tied" and bare "leader". `conditional` "tied" requires "95% interval covers 0". Scratch scan (`/tmp/hh-B2/proto.py`, replicating `banned_hits` from check-site.sh:206 and the conditional leg :341) gives:

| Phrase | Hits |
|---|---|
| "No difference between the harnesses was detected" | `site_banned` "No difference" |
| "winner's curse shrinkage" | "winner" |
| "statistically tied" | `site_banned` plus conditional "tied" |
| "…are tied" | conditional "tied" |
| "three-harness tie" | no hit |
| "at the same accuracy" | no hit |

The nine candidate sentences F6 proposes give zero hits on every leg (lexicon, conditional, ranks `#\s*\d+`, reserved `\bS[056789]\b|\bG[1-9]\b`).

Retrieved: 2026-11-29T20:58Z
Implication for the spec:
1. The P2 Holm reading must be phrased as a test outcome: "the pre-registered Holm test separated neither Pi nor Claude Code from mini-swe-agent (adjusted p = 1 for both)". It may not use "no difference detected" unless the lexicon is changed by ADR (not recommended).
2. A `plain_banned` list is needed for the equivalence and no-worse forms that the current lists miss (REQ-LA-004). It is a strengthening, but it changes the REQ-XF-134 lexicon structure, so it needs a dated note.
3. This finding refines A1 OQ-1 (see Open questions).

Outline delta: CORRECTS OL-23 (CL-05 wording as candidate); EXTENDS OL-12, OL-21.
Limitations: `check-position.sh` (README/docs) reads only `banned` and `record_banned`, so "no difference" is legal in docs today. Consistency across surfaces is C3/E2's concern (handoff).

### F3 — REQ-XF-021 (D-2) yields whole-percent display for every interval-governed launch number; A1's one-decimal forms conflict with it
Claim: Under the frozen precision rule, the D-2 decimals for every P2 and P4-C interval-governed value are 0. The rule says a value never shows a digit finer than about one-tenth of its half-width (REQ-XF-021, `derive._decimals` :45). So 58% (47–65%) is compliant, while A1's "58.0 %", "47.0 % vs 46.5 %, Δ −0.5 pp (−6.9 to +6.0)" and REQ-LA-017's goldens ("470 270 → 47.0 %", "−68 863 → −6.9") are finer than the rule allows.
Status: VERIFIED
Evidence kind: recorded execution (scratch, the repository's own `derive` functions)
Evidence: Scratch run of `derive._decimals` and `DERIVATIONS["D-2"]` over packet values:

| Value | Half-width | D-2 decimals | `fmt_interval` |
|---|---|---|---|
| P2 mini θ 580 000 [467 714, 646 419] | 8.9 pp | 0 | 58% (47%, 65%) |
| Pi θ 620 000 | — | 0 | 62% (50–67) |
| Claude Code θ 600 000 | — | 0 | 60% (49–65) |
| P4-FP V5 θ 400 000 [341 027, 518 234] | — | 0 | 40% (34–52) |
| P4-C Δ −5 405, FM credible [−68 863, +59 517] | 6.4 pp | 0 | −1 (−7, +6) |
| P4-C executed all-planned bound [−10 810, +5 406] | 0.81 pp | 1 | −1.1 to +0.5 |
| Exploration Δ 45 455, bootstrap [−45 454, +159 091] (exploration record) | — | 0 | +5 |

The P4-C arm θ values have no interval of their own. Their `bound_ppm` is [470 270, 470 271], so D-2 would fall back to packet precision ("47.0270%"). Rendering arms at one decimal next to a whole-point Δ gives "47.0% vs 46.5%, a difference of −1 point", which visibly fails reader arithmetic.

Retrieved: 2026-11-29T20:55Z
Implication for the spec: The plain layer adopts D-2 strictly, plus a **governing-interval rule**:
- A value is formatted at the D-2 decimals of its own interval.
- A value without an interval of its own that appears in a contrast sentence is formatted at the contrast interval's decimals. Coarsening is always compliant with REQ-XF-021.
- Otherwise, a no-interval value shows at most one decimal, and none when it is an exact whole percent at packet precision (REQ-XF-021's "nor more digits than the packet holds").
- The plain cap is one decimal.

Results:
- **P4-C:** "47% for the baseline and 46% for V1, a difference of −1 point (95% credible interval −7 to +6 points)".
- **P2:** "58% / 62% / 60%; +4 and +2 points".
- **Exploration estimate:** "+4.5 points" (no interval in a pinned input, one-decimal cap). It becomes "+5" if B4 pins the exploration record, which carries the bootstrap interval.

Whether to keep this strict form or amend REQ-XF-021 by ADR for one-decimal plain sentences is an operator question (OQ-2). Strict is recommended: Q-L3 says "checkers extended, not weakened". The README and launch kit must use the same derivation (REQ-LA-017), so A1's one-decimal register forms change. That conflict is recorded for H1.
Outline delta: CORRECTS OL-23 (number forms in CL-04/CL-11/CL-13); EXTENDS OL-12.
Limitations: "About one-tenth" leaves interpretive room. D-2's `floor(log10(10/hw))` is the committed reading and I did not reinterpret it.

### F4 — D-2's percent path uses binary-float formatting and D-1/D-2's dollar paths truncate, so plain numerals need integer-exact rounding
Claim: `derive._fmt` formats ppm through `"%.*f" % (d, v/10000.0)`. That is IEEE-deterministic, but it is not half-up at decimal ties. The micro-USD paths truncate (`_usd_str` whole cents: 57 284 µ$ → "$0.05"). A docs or launch-kit implementation in another tool would round differently from the site.
Status: VERIFIED
Evidence kind: recorded execution (scratch) + source inspection
Evidence:
- derive.py:20–27 (`_usd_str` uses `(m % 1000000) // 10000`) and :57–72 (`_fmt`).
- Scratch values:

| Input | Output |
|---|---|
| 1 250 ppm at 2 dp | "0.12" |
| 3 350 ppm | "0.34" |
| 465 500 ppm at 1 dp | "46.5" |
| 125 500 ppm | "12.6" |
| `usd_str(57284)` | "$0.05" |
| `_fmt(57284, 0, "micros_usd", 3)` | "$0.057" |

The tie rule is inconsistent: half-even for 1 250 ppm and 465 500 ppm, but upward for 3 350 ppm and 125 500 ppm. D-2 prints an ASCII hyphen-minus ("-1%") and puts a `%` on differences.

Retrieved: 2026-11-29T20:55Z
Implication for the spec: New D-2 functions (same derivation id, same precision rule) do integer-only half-away-from-zero rounding:
- percent of ppm;
- signed points for differences, written "points", with U+2212 for minus and "+" for positive;
- en-dash ranges for same-sign intervals, and "lo to hi" when the interval crosses 0;
- p-values;
- USD from micro-USD: 3 decimals below $1, 2 at or above, rounded half-up on the integer.

Existing D-2 and D-1 callers stay byte-identical, so no golden churn.
Outline delta: EXTENDS OL-12, OL-23 (REQ-LA-017 "applied identically on site and docs").
Limitations: Existing tables keep float/truncating behaviour. Whether to migrate them is left to B3.

### F5 — Four packet facts force typed refusals inside sentences: the P2 interval level, the degenerate P2 Δ bound, unmetered zeros, and unavailable members that carry p = 1
Claim: Naive templates would fabricate in four places:
1. The P2 (and P4-FP) θ interval has no `level_ppm`, so "95%" is not in the packet.
2. The P2 Δ `interval` is a degenerate bound (lo = hi) and must not render as an interval (REQ-LA-003).
3. Pi and Claude Code costs are integer `0` with basis `w4x_unmetered…`. The value is not a typed object, so only the sibling basis marks it absent (REQ-LA-005).
4. Unavailable family members carry `adjusted_ppm`/`adjusted_p_ppm` 1 000 000 (worst-case mass, REQ-XD-216) next to status `unavailable`, and must never render as "p = 1".

Status: VERIFIED
Evidence kind: source inspection + recorded execution
Evidence:
- **(1)** P2 `/harnesses/*/theta/interval` = `{hi_ppm, kind:"fm", lo_ppm}`. Committed `tfp.json` projects `level_ppm: {absent_state:"not_computed", reason:"packet interval carries no level_ppm member"}`. The P2 prereg has no level field (scratch regex over `2026-11-10-fp-prereg.json`). The level exists only as code: `crates/hh-eval/src/finite_manifest.rs:55` `LEVEL_PPM = 950_000`. The P4-C completion carries `fm_interval.level_ppm 950000, kind "credible"`.
- **(2)** `/harnesses/pi/delta_vs_ref/interval` = `{kind:"paired_cell_all_planned_bound", lo_ppm:40000, hi_ppm:40000}` (A1 F2). The reference arm has `kind:"degenerate_reference"`.
- **(3)** `/harnesses/pi/cost/per_trial` = `{micros:0, basis:"w4x_unmetered — … never a zero-cost claim"}`.
- **(4)** P4-FP `/family/members/0` = `{status:"unavailable", adjusted_ppm:1000000, raw_p_ppm:null}`. The 11-26 P4-C `/family/members/0` is unavailable with adjusted 1 000 000, and the current public `/phase-4/` renders "adjusted p … 1 (1000000 ppm)" in that row (scratch build text).

Retrieved: 2026-11-29T21:02Z
Implication for the spec: Each template slot declares **absence predicates**:
- a typed object (`state` or `absent_state`);
- a brace token `^(withheld|unavailable|refused|inconclusive|unrecorded|pending|not_applicable|unmeasured)\{`;
- a basis prefix `w4x_unmetered`;
- a member `status != "computed"`;
- an interval with `lo == hi` or `kind ∈ {degenerate_reference, paired_cell_all_planned_bound}` when used as an interval;
- a missing level, which drops the level words.

When a predicate holds, the slot's **absent variant** renders words from a fixed state→phrase table, followed by the verbatim token in glossed `<code>`. Nothing is imputed. The P2 interval renders as "finite-manifest interval 47–65%" with no "95%", until a committed pointer carries the level (OQ-3).
Outline delta: CORRECTS OL-09 and OL-23 (CL-04's "95 % credible" is not packet-sourced for P2); EXTENDS OL-12.
Limitations: I did not enumerate every packet member for other latent zeros-as-absence. The predicate table must be closed against the full projection census (B1 F4: 491 `count`, 109 `ppm`, 51 `micros_usd`).

### F6 — Generated-sentence grammar per result kind (templates, slots, branches, absent variants)
Claim: Every result kind in the row can be expressed by a closed set of registered templates. Each template fills slots only from JSON pointers into named inputs or publication records, through registered formatters, with branches chosen by a closed predicate language. No template carries a packet fact as literal text unless that literal is bound to a registered label it restates.
Status: UNVERIFIED (design proposal; P2, P4-C and integrity templates rendered in scratch from real packets, F16)
Evidence kind: design proposal (+ scratch rendering)
Evidence: The packet pointers below were read at 844f199d (see Scope). The scratch output is quoted in F16.

**Notation and conventions.** `{x}` is a slot. `‹p›` is a pointer relative to the template's input id. Formatter codes:

| Code | Rendering |
|---|---|
| `pct@g` | percent at governing decimals g |
| `pts@g` | signed points |
| `rng@g` | "lo–hi%", or "lo to hi" when the interval crosses 0 |
| `p` | p-value |
| `usd` | US dollars |
| `n` | integer verbatim |
| `txt` | verbatim text |
| `tok` | verbatim token: `<a class="tok"><code>` with a gloss |
| `D-9` | relative change |

Lists join as "A, B and C". A `(s)` suffix pluralizes on the rendered integer ("1 point", "2 points"). Every template string below is the exact registered text.

**Shared absent phrases** (state → words, then " (`{tok}`)"):

| State | Words |
|---|---|
| `not_computed` | "was not computed" |
| `not_yet_available` | "is not yet available" |
| `refused` / `refused{…}` | "was refused" |
| `undefined` | "is undefined" |
| `withheld{…}` | "was withheld" |
| `unavailable{…}` | "is unavailable" |
| `unrecorded{…}` | "was not recorded" |
| `w4x_unmetered` (basis) | "was not metered" |
| `pending{…}` | "is pending" |
| `not_applicable{…}` | "does not apply" |
| `inconclusive{…}` | "was inconclusive" |
| `unmeasured{…}` | "was not measured" |

**Interval phrase map** (by `kind`, level from a pointer only):

| Kind | Phrase |
|---|---|
| `credible` | "{L}% credible interval" |
| `fm` with level | "{L}% finite-manifest credible interval" |
| `fm` without level | "finite-manifest interval" |
| `task_bootstrap` | "{L}% task-bootstrap interval" |
| `all_planned_bound` / `paired_cell_all_planned_bound` with lo ≠ hi | "all-planned bound" |
| lo = hi, or `degenerate_reference` | interval suppressed and the template's "no-interval" clause used |

**K1 — Comparative family (P2-style; input `p2-fp`)**

| Template id | Class | Exact string |
|---|---|---|
| `cmp.headline.none_separated@1` | A3 · confirmatory | `On {T} held-out tasks with {k} attempts each, success rates were {rate_list}; the pre-registered Holm test {holm_none} (adjusted p = {p_list}), and because the test was planned with near-zero power this does not show that the harnesses perform alike.` |
| `cmp.headline.some_separated@1` | A4 · confirmatory | `On {T} held-out tasks with {k} attempts each, success rates were {rate_list}; {sep_list} {was/were} separated from {ref} by the pre-registered Holm test (Holm-adjusted p < .05 (family {fam})){rest_clause}.` |
| `cmp.detail.intervals@1` | A2 | `Intervals: {iv_list}; differences against {ref} were {d_list}{d_iv_clause}.` |
| `cmp.detail.reliability@1` | A2 | `All {k} attempts succeeded on {all_list} of tasks, and at least one attempt succeeded on {any_list} (pass^{k} and pass@{k}).` |
| `cmp.detail.cost@1` | A2 | `{metered_clause}{sep}{unmetered_clause}.` |
| `cmp.detail.integrity@1` | A2 | `{flagged} automated integrity flags were raised and {cleared} were cleared in operator review ({review_disp}); {confirmed} {was/were} confirmed (the confirmed count is a minimum).` |

Slots for K1:

| Slot | Pointer (input `p2-fp`) | Format | Absent rule |
|---|---|---|---|
| T | `/tranche/tasks` | n | — |
| k | `/tranche/k` | n | — |
| ref | `/family/reference` → display name from `config/harnesses.json` | txt | — |
| rate_list item | `"{θ} for {arm}"`; θ = `/harnesses/{arm}/theta/ppm` | pct@g(own `theta/interval`) | `theta/ppm` typed → "{arm}'s rate {absent words} ({tok})" |
| holm_none | 1 member: `did not separate {m} from {ref}`; 2: `separated neither {m1} nor {m2} from {ref}`; ≥3: `separated none of {m_list} from {ref}` | — | branch predicate: every `/family/members/*` has `status == "computed"` and `adjusted_ppm >= /family/alpha_ppm` |
| p_list | `/family/members/*/adjusted_ppm` | p; "{p} for both" or "{p} for all" when all rendered strings are equal | member `status != "computed"` → member moved to `{m} could not be tested ({tok})` |
| fam, α | `/family/id`, `/family/alpha_ppm` | txt, p | — |
| iv_list item | `"{arm} {rng} ({ivphrase})"` from `/harnesses/{arm}/theta/interval/{lo_ppm,hi_ppm,kind,level_ppm}` | rng@g | level absent → phrase without level |
| d_list item | `"{Δ} {point(s)} for {m}"`; Δ = `/harnesses/{m}/delta_vs_ref/ppm` | pts@g(ref θ interval) | typed → `{m}'s difference {absent words} ({tok})` |
| d_iv_clause | `" (no interval is recorded for these differences)"` when every `delta_vs_ref/interval` is lo = hi or degenerate; otherwise `"; {rng} ({ivphrase})"` per member | — | REQ-LA-003 |
| all_list / any_list item | `"{v} for {arm}"`; v = `/harnesses/{arm}/pass_at/{all_ppm,any_ppm}` | pct (no-interval rule) | — |
| metered_clause | `Model spend per attempt was {usd_t} for {arm} ({usd_s} per solved task; model spend only)`; `/harnesses/{arm}/cost/per_trial/micros`, `/cost/per_solve/micros` | usd | basis startswith `w4x_unmetered` → arm moves to unmetered_clause; per-solve with 0 solves → "undefined (0 solves)" (REQ-XF-112) |
| unmetered_clause | `{arm_list} {was/were} not metered ({tok})`; tok = basis head `w4x_unmetered` | tok | — |
| flagged, cleared, confirmed, review_disp | `/review/{flagged,cleared,confirmed}`, `/review/disposition` | n, txt | per-arm integrity is never summed (the mini block is inconsistent, A1 F3) |

**K2 — L1 gate (input `p3-l1`)**

| Template id | Class | Exact string |
|---|---|---|
| `l1.pass@1` | A2 · precondition | `The HarnessHarness-native port passed the request-level conformance gate (L1) — {result_tok} on all {n_seq} recorded sequences from a {T}-task development corpus — {label}.` |
| `l1.not_pass@1` | A0 | `The request-level conformance gate (L1) did not pass ({result_tok}), so the verdict-level parity test was not run.` |

Slots: `result_tok` = `/result`. `n_seq` = D-4 counts over `/legs` keyed `l1_1/result`, rendered only when the count map is exactly `{"pass": n}`. `T` = `/coverage/census_tasks`. `label` = `/label` verbatim ("L1 precondition gate — not parity evidence"). Branch: `/result == "pass"`.

**K3 — L2 parity (input `p3-l2`)**

| Template id | Class | Exact string |
|---|---|---|
| `l2.unavailable@1` | A0 | `The verdict-level parity test (L2) produced no result ({verdict_tok}): the native side has {h_scored} scored trials of {launched} launched, so no parity measurement exists.` |
| `l2.inconclusive@1` | A1 | `The verdict-level parity test (L2) was inconclusive at N = {N}, ε = ±{eps} ({verdict_tok}).` |
| `l2.equivalent@1` | A3 | `L2 KL verdict {verdict_tok} (ε = ±{eps}, N = {N}, family {fam}) — {xh122_label}.` |
| `l2.withheld@1` | A0 | `The verdict-level parity test (L2) was withheld ({verdict_tok}).` |

Slots: `verdict_tok` = `/verdict`. `h_scored` and `launched` = `/kl_report/{h_scored_n,launched_n}`. `N` = `/kl_report/planned_n`. `eps` = `/epsilon_ppm` (as a decimal fraction, `p` format). The `equivalent` form is the lexicon's allowed form. `xh122_label` restates REQ-XH-122's first-pass label.

**K4 — Single-arm descriptive (input `p4-fp`)**

| Template id | Class | Exact string |
|---|---|---|
| `single.headline@1` | A2 | `On {T} held-out tasks with {k} attempts each, {arm} ({served}) had a success rate of {θ} ({ivphrase} {rng}); its planned comparison with {ref} {absent_words} ({tok}).` |

Slots:
- `arm` = the key under `/harnesses/`. `served` = `/harnesses/{arm}/counts/served` (sole key).
- `θ` = `/harnesses/{arm}/theta/ppm`, formatted pct@g using its own interval.
- `tok` = the leading brace token of `/family/members/0/disposition`, via D-13.
- When the member status is computed, use the K1 headline instead. A member with status `unavailable` is never given "p =".

**K5 — P4-C held-out confirmation (inputs `p4c-confirm`, `p4c-confirm-completion`, plus publication record `phase-4-2026-11-28.json`)**

| Template id | Class | Exact string |
|---|---|---|
| `p4c.unresolved@1` (executed 11-26) | A1 · confirmatory | `Held-out confirmation on {T} tasks, {k} attempts per arm ({slots} trials, pre-registered): {member} — {disp_tok}; {unres} of {slots} trials could not be graded, so the success rates and the difference were not computed, and the all-planned bound on the difference is {blo} to {bhi} points.` |
| `p4c.not_confirmed@1` (completion) | A3 · confirmatory | `Held-out confirmation on {T} tasks, {k} attempts per arm ({slots} trials, pre-registered): {disp} — success was {θb} for the baseline and {θm} for {member}, a difference of {Δ} {point(s)} ({ivphrase} {lo} to {hi} points), Holm-adjusted p = {p} (family {fam}).` |
| `p4c.confirmed@1` | A4 · confirmatory | `Confirmed on {T} held-out tasks: {member} − baseline = {Δ} {point(s)}, {ivphrase} {lo} to {hi} points, Holm-adjusted p = {p} (family {fam}).` |
| `p4c.amended@1` (detail on completion) | A2 | `This is an amended completion, labelled post-hoc: {unres} of {slots} trials that could not be graded in the original run ({orig_tok}, recorded {orig_date}) were re-run under {gate}, published {pub_date}; the original record is unchanged and had already bounded the difference to {blo} to {bhi} points.` |
| `p4c.exploration@1` (detail) | A2 · exploratory | `The exploration estimate that selected {member} was {Δx} points; it was {sel_label}, and such estimates are expected to be optimistic.` |
| `p4c.cost@1` (detail) | A2 | `Recorded model spend per attempt was {usd_b} for the baseline and {usd_m} for {member}, {rel} {less/more}; this is descriptive only — no cost claim was pre-registered — and it does not show that accuracy was unchanged.` |

Slots (completion unless noted):
- `T` = `/population/tasks`. `k` = `/prereg/k`. `slots` = `/population/slots`.
- `member` = `/estimand/contrast/members/0/member`. `disp` = `…/disposition`.
- `θb` and `θm` = `/estimand/arms/{i}/theta_ppm` with `arm` = baseline / member, formatted pct@g where g is governed by `…/fm_interval`.
- `Δ` = `…/delta_ppm`. `lo` and `hi` = `…/fm_interval/{lo_ppm,hi_ppm}`. `ivphrase` comes from `kind:"credible"` and `level_ppm 950000`.
- `p` = `…/adjusted_p_ppm`. `fam` = `/family/id`.
- Executed (11-26) packet: `disp_tok` = `/dispositions/0/disposition`. `unres` = `/population/unresolved`. `blo` and `bhi` = `/estimand/contrast/members/0/bound_ppm/{lo_ppm,hi_ppm}`, at their own D-2 decimals (one). `orig_date` = `/recorded_at`.
- Publication record: `gate` = `/gate_row` via the D-13 token extraction `GATE-G[0-9]+`. `pub_date` = `/recorded_at` (D-8 verbatim). The literal "labelled post-hoc" is bound by `restates` to `/supersession/reason` containing "post-hoc" (A1 F13: the packet carries no post-hoc label).
- `Δx` = `/claims/exploratory_estimates/members/0/delta_ppm` (no-interval rule). `sel_label` = `…/label` verbatim ("selected from the same data; estimate is exploratory").
- `usd_b` and `usd_m` = `/claims/cost/rows/{i}/per_executed_slot_micros`. `rel` = D-9(member, baseline). The words "less"/"more" are a branch on sign.

Rules for K5:
- Never "confirmed", "improves" or "better" in A3 or A1 templates.
- The P4-C baseline name stays "the baseline" until the levels record is pinned (F14).

**K6 — Activation refold (input: the R7.9 refold; renders only once publication-pinned, REQ-LA-013)**

| Template id | Class | Exact string |
|---|---|---|
| `act.withheld@1` | A0 | `Before any spend, {level} was predicted to act on {num} of {den} first subjects ({share}), below the {floor} floor, so it was withheld ({tok}); this is an activation share, not an outcome.` |
| `act.admitted@1` | A2 | `Before any spend, {level} was predicted to act on {num} of {den} first subjects ({share}), above the {floor} floor ({tok}); this is an activation share, not an outcome.` |

Slots: `/levels/{i}/{level_id, disposition, floor_ppm}`, `/levels/{i}/fold/{activation_num, activation_den, activation_ppm}`. Percent values use the no-interval rule.

**K7 — Spend (input: the REQ-LA-010 rollup record, schema owned by B4)**

| Template id | Class | Exact string |
|---|---|---|
| `spend.round@1` | A2 | `Round {r}: {model_usd} model spend ({model_basis}) and {compute_usd} compute ({compute_basis}), under {envelope}.` |
| `spend.round_absent@1` | A0 | `Round {r} {component} {absent_words} ({tok}).` |
| `spend.total@1` | A2 | `Across rounds {r_list}, recorded spend was {lo_usd} to {hi_usd} ({total_basis}).` |

The site never sums: totals and ranges are rollup fields (A1 F15, REQ-LA-010). "$68.83" may appear only with its committed basis label, never as a round total.

**K8 — External reference (input: `hh-external-reference/1`, A2 F13; B4 registers it)**

| Template id | Class | Exact string |
|---|---|---|
| `ext.p2@1` | A2 · external | `For reference, the HF Harness Leaderboard (release {rel}, {rel_date}) — {ext_label} — reported {rate} for {harness} at {effort} effort on the same {T} tasks ({ivphrase} {rng}), with {harness} {hf_ver} where HarnessHarness ran {hh_ver}; HarnessHarness measured {θ} on these tasks.` |
| `ext.p4c@1` | A2 · external | the same string, plus `; HarnessHarness's arm here is its native port of mini-swe-agent, not the original harness.` (REQ-LA-112) |

Rules for K8:
- `ext_label` restates A2's fixed label: "external reference — different serving setup, 3 attempts, HF's harness versions; not an HH measurement". It satisfies leg 7's REQ-XC-014 rule ("different serving setup" within 200 characters of "HF … leaderboard").
- No gap numeral appears unless a committed record carries it (K9).
- Test words are banned for this kind (REQ-LA-113; F8).

**K9 — Gap analysis and diagnostic (input: the A3 record, schema pending note 45)**

| Template id | Class | Exact string |
|---|---|---|
| `gap.summary@1` | A2 | `Our absolute success rates on these tasks are below the HF board's; the gap analysis lists {n} candidate causes: {status_counts}.` |
| `gap.cause@1` | per status | `{cause_caption}: {status_tok}{evidence_clause}.` |

Rules for K9:
- `status_counts` is D-4 counts over the record's cause statuses.
- Causal verbs ("caused", "because", "explains", "due to") are allowed only in a `gap.cause` whose status is a diagnosed state from an executed, pre-registered diagnostic (class A3/A4 on the diagnostic's own test). Every other status uses "candidate", "consistent with" or "not tested".
- The diagnostic's own result renders through K1 or K5 grammar on its results packet.

**K10 — Phase-1 instrument replay (existing input, optional template)**

| Template id | Class | Exact string |
|---|---|---|
| `p1.replay@1` | A2 | `With an oracle (gold-script) participant, {agree} of {n} tasks agreed directionally with a reference runner that is not HarnessHarness; this tests the execution surface, not agent quality.` |

The bounds stay verbatim (REQ-XF-141).

**Home page variants.** The three home findings (Q-L1) use the K1 and K5 headlines, plus the `p4c.cost@1` detail, with a "home" layout. The text is identical, so the same checker applies. Each finding links to its block. The home page carries its own Scope & caveats (F10).

Retrieved: 2026-11-29T21:05Z
Implication for the spec: The template registry `scripts/site/config/sentences.json` (`hh-site-sentences/1`) is the single source of plain-sentence wording. Each template records:
- `id@version`, `kind` and `input` ids;
- `string`;
- `slots[]`: name, pointer, formatter, governing pointer, absent rule;
- `branches[]`, as predicates in a closed language (`eq`, `ne`, `ge`, `lt`, `all`, `any`, `is_absent`, `startswith`, `count_eq`) — no `eval`;
- `class`, `class_src`, and `restates[]` label bindings.

Result kinds without a pinned input (K6, K7, K8, K9) render nothing (`not_yet_available` through the existing absent machinery) until B4's input lands.
Outline delta: EXTENDS OL-12, OL-05, OL-11 (K8/K9 grammar).
Limitations: K7/K8/K9 slot pointers depend on schemas owned by B4 and A3 and are given as contracts. The template wording is a proposal for operator review at the ADR (Q-L1 wording, OQ-1).

### F7 — Registered derivations: one new numeric id (D-9) and four registered text transforms (D-10…D-13)
Claim: The plain layer needs exactly one new arithmetic derivation, the relative change for the cost finding (B1 F6/REQ-LB-024), plus closed registered text transforms. Those let the text-span provenance and label-once legs name what was done to a verbatim string.
Status: UNVERIFIED (design proposal)
Evidence kind: design proposal + source inspection
Evidence: `derive.DERIVATIONS`/`EXPECTED_IDS = D-1…D-8` (:149–162). `test_sitedata.leg_registry` fails on any key change (B1 F6). `audit_source` flags non-layout arithmetic. REQ-XF-118 is a closed list.
Proposed entries (in `derive.py`; `EXPECTED_IDS` becomes D-1…D-13):

| Id | Function(s) | Contract | Unit-test goldens |
|---|---|---|---|
| D-2 (extended, same id) | `pct(ppm, d)`, `pts(ppm, d)`, `rng(lo, hi, d, unit)`, `p(ppm)`, `usd(micros)`, `plain_decimals(hw_ppm, cap=1)` | Integer-only, half-away-from-zero rounding at the REQ-XF-021 decimals (governing rule, F3); U+2212 minus; "+" on positive differences; en dash for same-sign ranges, "lo to hi" across 0; `p`: whole number if exact, else 2 dp ("0.84", "1"); `usd`: 3 dp below $1, else 2 dp | 580000@0→"58%"; −5405@0→"−1"; 1250@2→"0.13" (half-up; float gives "0.12"); 3350@2→"0.34"; 57284 µ$→"$0.057"; 10597576→"$10.60"; 843750→"0.84" |
| D-9 | `rel_change(a, b)` | (b − a) / b as integer percent, half-away-from-zero; descriptive, no interval; b = 0 → "undefined"; the caller chooses "less"/"more" from the sign | (34167, 57284)→"40%"; (x, 0)→"undefined" |
| D-10 | `label_split(text, suffixes)` | Returns (head, suffix) iff text == S or text ends with " — " + S for a registered S; else (text, None); never edits bytes | P2 `allowlisted_network` → ("allowlisted", FP suffix) |
| D-11 | `label_merge(items)` | The F10 algorithm: exact de-dup, clause-boundary containment merge, deterministic order; returns entries with source lists | `/phase-4/` 27 items → 17 entries |
| D-12 | `sentence(tpl, packet_view)` | Fills a registered template; each slot only through D-1/D-2/D-4/D-8/D-9/D-13 or verbatim text; no other arithmetic | goldens per template (F9) |
| D-13 | `token_head(text)` / `gloss_key(token)` | Extracts the leading typed token (`^[a-z_]+\{[^}]*\}` or a registered bare token) and maps it to a glossary key; display bytes unchanged | "unavailable{h_side_verdicts_absent} — v5's…" → `unavailable{h_side_verdicts_absent}` |

Retrieved: 2026-11-29T21:05Z
Implication for the spec:
- D-9 amends REQ-XF-118's closed list. D-10…D-13 do no arithmetic, but they are registered so that REQ-XF-121's text comparison can accept "a registered presentation transform" (B1 REQ-LB-019) and the code audit has a closed allowlist.
- The new module `hhsite/sentences.py` is scanned by `audit_source`. Its only numeric work is calls into the registry.
- `LAYOUT_FUNCS` gets no plain-layer entries.

Outline delta: EXTENDS OL-12, OL-24 (frozen REQ-XF-118 amendment by dated note).
Limitations: An alternative, a separate `P-*` presentation registry, would avoid widening the D-list. I chose one closed list because the auditor, `EXPECTED_IDS` and REQ-XF-118's acceptance hook already exist. H1 may prefer the split.

### F8 — No-promotion: a class lattice that the sentence may not exceed
Claim: "No result is promoted" (brief §6) can be checked mechanically. Every template clause gets a class in a product lattice, every packet token maps to a ceiling class through a closed rule table, and the checker asserts clause ≤ ceiling componentwise. Decision words are additionally bound to classes.
Status: UNVERIFIED (design proposal)
Evidence kind: design proposal resting on source facts (packet tokens in F5/F6; REQ-XD-219/222/224, REQ-XC-014, REQ-XH-020)
Evidence: The lattice is **A × E × V × P**.

- **A — outcome license.** A partial order: `A0 absent` < `A1 inconclusive` < `A2 descriptive` < {`A3 tested, not separated`, `A4 tested, separated`} < ⊤ (inconsistent, unreachable). A3 and A4 are **incomparable**, so a separated result cannot be described as "not separated" and vice versa; either may be stated merely descriptively (A2).
- **E — design.** `exploratory` < `confirmatory`. Selection-labelled estimates are exploratory.
- **V — evidence.** `fixture` < `recorded execution (internal; not outside-verified)` < `outside-verified` < `live-executed`.
- **P — provenance.** Not ordered; must match: `hh` or `external`.

Packet ceiling rules (`class_rules` in `sentences.json`, first match wins, applied at each clause's `class_src`):

| Token at `class_src` | Ceiling |
|---|---|
| `withheld{`, `unavailable{`, `refused`, `not_computed`, `undefined`, `unrecorded{`, `w4x_unmetered`, `pending{`, `not_applicable{`, `unmeasured{` | A0 |
| `inconclusive{…}`, L2 `inconclusive` | A1 |
| numeric value present with no test at the source; `executed{…}` arm values; `admitted{…}`; external-record cells | A2 |
| member `status == "computed"` and (`separated == false` or `holm_rejected_at_alpha == false` or disposition `not confirmed; interval includes 0`) | A3 |
| `separated == true` or `holm_rejected_at_alpha == true` or disposition beginning `confirmed` | A4 |
| E = confirmatory iff the packet family is the pre-registered confirmatory family (`/family/id`, P2-FP/P4-FP/P4-C1) and the claims form or estimand `use_as == "confirmatory"`; selection-labelled members → exploratory | — |
| V from `/labels/internal_record` or the publication record's `labels.evidence_class` with `outside_verified:false`, giving `recorded execution`; fixture inputs give `fixture` | — |
| P = `external` iff the input schema is `hh-external-reference/1` | — |

Class words (`class_words` in the lexicon, scanned in each `.plain` element):
- **A4 only:** "confirmed" (not preceded by "not "); "separated" (not preceded by "neither", "not", "none of", "did not"); "improves"/"improvement" (already conditional on "Holm-adjusted p < .05 (family P4-").
- **A3:** "separated neither", "separated none of", "did not separate", "not confirmed".
- **A1:** "inconclusive".
- **V ≥ outside-verified:** "verified", except "not outside-verified".
- **E = confirmatory:** "pre-registered" and "held-out" require E = confirmatory at `class_src`.
- **P = external:** "reported" with "HF".

Retrieved: 2026-11-29T21:08Z
Implication for the spec: The `sentences` leg fails when:
1. a template's class exceeds the ceiling of its `class_src` token;
2. a class word appears in a sentence whose class is below the word's class;
3. the rendered branch differs from the branch the checker's own predicate evaluation selects (token fidelity).

The lattice is also applied when the registry loads, so a mis-classed template fails even when unrendered.
Outline delta: EXTENDS OL-12; CONFIRMS brief §6 "no result is promoted" as a checkable invariant; EXTENDS OL-23.
Limitations: The A axis is about what a sentence asserts, not scientific strength. The rule table must be extended when a new token family appears (revisit trigger).

### F9 — Sentence verification: registry, `sentences` leg, plain lexicon, goldens and mutations
Claim: Sentence-to-packet consistency can be pinned byte-for-byte by recomputing each rendered sentence from its data-src pointers and the registry, independently of site-data. A lexicon and class pass plus goldens complete the pin.
Status: UNVERIFIED (design proposal; recomputation prototyped in scratch)
Evidence kind: design proposal + recorded execution (scratch recomputation of nine sentences, F16)
Evidence: The existing provenance leg pattern (check-site.sh:630–664) uses `sp._fmt_value`, the same code path, so the precedent for "reuse the registered engine" exists. The determinism-only detection of §8.8 paraphrase is B1 F5. The mutation harness `expect_leg` asserts the failing leg by name (test-check-site.sh:321–324). Letters (a)–(w) are taken.

Markup contract:
- `<p class="plain" data-role="headline|detail" data-tpl="cmp.headline.none_separated@1" data-tpl-sha="<sha256 of the template's canonical JSON>">…</p>`.
- Slots are `<span class="num" data-slot="θ_1" data-src="path#ptr" data-sha="…" data-fmt="pct@0">58%</span>` (derived slots add `data-inputs="path#ptr …"`) and `<a class="tok" …><code data-src data-sha>…</code></a>`.
- Result blocks are `<section data-result="<input-id>[:<sub>]">`.

Leg 16, `sentences`:
- **(a) Registry.** Every `.plain` names a registered `data-tpl` and a matching `data-tpl-sha`.
- **(b) Recompute.** The checker loads the named inputs (`packets.load_inputs`) and the publication records, re-selects the branch, recomputes every slot (governing decimals and absence predicates included), reassembles the expected string and compares it byte-for-byte with the element's text after whitespace normalization. A mismatch fails, naming the template and slot.
- **(c) Lattice.** As in F8.
- **(d) Coverage.** Every `section[data-result]` has exactly one `data-role="headline"` plain sentence and at most three details (Q-L3 "one sentence per result").
- **(e) No free text.** In `.plain-region`, text outside `.plain` elements is whitespace only.
- **(f) Adjacency.** Every K5 sentence has the §8.8 verbatim pair in the same result block (F12).

Plain lexicon: new `plain_banned` list in `claims-lexicon.json`:
- "tie", "ties", "same accuracy", "as accurate", "no worse", "equally good", "equally well", "as good as", "better", "worse", "best", "beats", "outperform", "replicat" (prefix), "diverge" (prefix);
- for the external kind: "significant", "different from", "gap is".

It applies word-bounded to `.plain` text, home headline copy, glossary `short` strings and every registry template string at load. Existing legs 1–2 still apply to all visible text.

Goldens: `scripts/site/tests/test_sentences.py` pins the exact text of every template rendered from the committed packets (the F16 strings after OQ resolution) and every absent variant from fixtures (Pi/CC unmetered, P4-FP unavailable member, P2 level-absent interval, 11-26 unresolved). It joins the CI battery set (B1 REQ-LB-018).

Mutations (named B2-M1…M12; letters assigned at H1). Each asserts its leg by name:

| Id | Mutation | Failing leg |
|---|---|---|
| M1 | Edit a numeral in a plain sentence | `sentences` |
| M2 | Swap two slot values | `sentences` |
| M3 | Render `cmp.headline.some_separated` on P2 | `sentences` (lattice) |
| M4 | Insert "tie" into a template | `sentences` (plain_banned at load) |
| M5 | Render "$0.000" for Pi | `sentences` (absence predicate) |
| M6 | Render "95% … interval" on P2 θ | `sentences` (level absent) |
| M7 | Render a P2 Δ interval | `sentences` (REQ-LA-003) |
| M8 | Drop or paraphrase a §8.8 statement | `provenance` text-span plus `verbatim88` |
| M9 | Duplicate a disclosure entry | `labels-once` |
| M10 | Drop a label component | `labels-once` |
| M11 | Token without a glossary entry, or a title ≠ glossary short | `gloss` |
| M12 | Free text in `.plain-region` | `sentences` |

Retrieved: 2026-11-29T21:10Z
Implication for the spec: The legs grow from 15 to 18: `sentences`, `labels-once` and `gloss`. A `verbatim88` sub-check sits under `provenance`. This amends REQ-XF-135's leg count and battery by dated note.
Outline delta: EXTENDS OL-12, OL-24.
Limitations: Recomputation shares the engine with the generator. A wrong engine plus wrong goldens would pass, so the goldens need human review at the ADR and the operator's publication gate.

### F10 — Label de-duplication: display-time, packet-preserving, checkable (prototyped on the real `/phase-4/` set: 27 → 17 entries, suffix 7 → 1)
Claim: A display-time split and merge over every label source removes the repeated first-pass suffix and duplicate heads without changing any byte of any packet label. It leaves every distinct label component visible exactly once.
Status: VERIFIED (prototype over committed data) / UNVERIFIED (as implementation)
Evidence kind: recorded execution (scratch) + source inspection
Evidence: The sources on `/phase-4/` today are:
- `claims.json` `/labels/always`, `card_state`, `evidence_class` and `results` (6 items);
- P4-FP `/labels/*` (6 items, each ending " — " + `FP_CLAIM_LABEL`; fp_w4x.rs:1063, fp_results.rs:69);
- site constants `FIRST_PASS_LABEL`, `PIPELINE_LABEL`, `OFAT_LABEL`, `W_LABEL` and `CATALOG_WINDOW_LABEL` (sitepages.py:1805–1817, :2408–2411);
- both P4-C packets' `/claims/labels/*` (5 + 5).

That is 27 items. The public build shows 7 occurrences of "capability demonstration on 10 held-out" in `/phase-4/` text and 15 "(N ppm)" annotations (scratch build `/tmp/hh-B2/pub`, at 844f199d tree identical to B1 F2). `/tmp/hh-B2/dedup2.py` gives "label items before: 27, distinct entries after split: 21, after containment merge: 17". Merged by containment: "internal record; not outside-verified", "catalog identity reported, not fingerprinted", "not outside-verified" and "not leaderboard-comparable". Missing components: none. The suffix appears once (8 sources).

**Algorithm (D-10 then D-11):**
1. **Collect.** Gather the ordered list of `(text, source)` for the page. Each source is a site-data `{text, src}` pointer, `claims.json` path or `const:<NAME>`.
2. **Split (D-10).** For each item, against the registered suffix set `SUFFIXES`: if the text equals S, it is a pure suffix item; if it ends with `" — " + S`, it yields `head = text[:-len(" — "+S)]` and suffix S; otherwise it yields head = text. `SUFFIXES` comes from one source: `claims-lexicon.json` `site_required.first_pass.label`, which equals `FIRST_PASS_LABEL` and `FP_CLAIM_LABEL`. A unit test asserts the three are equal byte-for-byte.
3. **Exact de-dup.** Group components by exact byte equality, with no normalization. Each group accumulates its sources and keeps first-appearance order.
4. **Clause-boundary containment merge.** Process components by descending length (ties by first appearance). A component t merges into an already-kept longer component u only when t occurs in u preceded by start-of-string, `"; "`, `" — "` or `": "`, and followed by end-of-string, `";"`, `" —"`, `","` or `"."`. Otherwise it is kept. The boundary rule prevents a negation flip, so "parity verified" can never merge into "not parity verified". Word-boundary merging is rejected for that reason.
5. **Order.** Emit entries in first-appearance order of kept components. Page-level `claims.json` items come first, then the suffix, then packet and constant heads.
6. **Annotate.** Each entry carries `data-label-srcs` (space-separated sources), `data-xform="D-10:head|D-10:suffix|none"` and an "applies to" tag listing the result blocks whose sources contributed. It may also carry a caption from a registered key→caption table (e.g. `allowlisted_network` → "Agent network"). The caption is generator copy, lexicon-checked; the entry text stays a verbatim span.

Packets and site-data label strings are untouched. Full verbatim label strings remain in site-data and in each block's "Full record" (`data-region="record"`, the existing `_tree_table(… "mandatory labels (verbatim)")`).

Retrieved: 2026-11-29T21:12Z
Implication for the spec: S5 is fixed in presentation only, with no pin change (B1 F14). The `test_phase34` header goldens change deliberately. Dispositions and stamps never move into the disclosure (REQ-XF-105).
Outline delta: CORRECTS OL-10 (S5); EXTENDS OL-12.
Limitations: The prototype ran on the phase-4 set only. Phase-2 and phase-3 sets are smaller subsets of the same sources. The "applies to" tagging and captions were not prototyped.

### F11 — The single "Scope & caveats" disclosure and the `labels-once` leg
Claim: One `<details>` disclosure per page can carry every mandatory label once while keeping all existing label checks green. A new leg proves that no label is lost, none is duplicated and none is paraphrased.
Status: UNVERIFIED (design proposal); checker facts VERIFIED
Evidence kind: source inspection + design proposal
Evidence: `TextParse` (check-site.sh:123–151) reads all text nodes, including collapsed `<details>` content, plus `title`/`aria-*` attributes. So leg 7's substring checks (`"internal record; not outside-verified"`, `RESULT_LABELS`, `site_required`) are satisfied by the disclosure body. `<details class="howto">` is an existing precedent (components.py:271). Print CSS expands `details` (site.css:183–188). REQ-XF-116 requires the labels in the page **header**. REQ-XD-092 requires them on every results surface.

Structure, placed in the header banner slot of `pages.shell`:
```html
<details class="scope" id="scope">
  <summary>Scope &amp; caveats · <span data-label-srcs="claims.json#/labels/always">internal record; not outside-verified</span> · 17 notes</summary>
  <ul class="scope-list">
    <li data-label-srcs="…" data-xform="D-10:suffix" data-applies="p4-fp"><span class="cap">First pass</span> <span data-src="…p4-fp…#/labels/allowlisted_network" data-sha="…">first pass — capability demonstration on …</span></li>
    …
  </ul>
  <dl class="terms">…per-page glossary terms (F13)…</dl>
</details>
```

The summary always shows the evidence-class entry, so the most important caveat is visible while collapsed. The disclosure is collapsed by default (Q-L3 "collapsible").

`labels-once` leg (17):
1. **Component presence.** For every label source on the page (recomputed independently from the inputs and a page→sources map in `sentences.json`), each D-10 component (head and suffix) occurs as a substring of the disclosure text.
2. **Once.** Every disclosure entry text occurs exactly once in the page's visible text outside `[data-region="record"]`, and no two entries are byte-equal.
3. **No paraphrase.** Each entry's text equals a full source string, or its D-10 head or suffix, for at least one of its `data-label-srcs`. With `data-xform`, the provenance text-span compare applies the transform.
4. **Existing presence checks** (leg 7) stay unchanged.
5. **Header placement.** The disclosure precedes `<main>` content.
6. **One per page.** Exactly one `details.scope` per results page.

Retrieved: 2026-11-29T21:13Z
Implication for the spec: REQ-XF-116's "page header SHALL carry" is met by the disclosure in the header. A dated note records that "carry" includes a collapsed disclosure whose summary shows the evidence class. Whether assistive technology treats collapsed content as carried (B1 F14 limitation) is answered by exposing the summary (always read) and the disclosure's accessible name. `RESULT_LABELS` on home, phase-1 and limits move into the same disclosure.
Outline delta: EXTENDS OL-12; CORRECTS OL-10 (S5 presentation).
Limitations: No browser or assistive-technology test here; B3's screenshot protocol must cover expanded and collapsed states.

### F12 — Coexistence with the verbatim-pinned §8.8 statements
Claim: The plain sentence and the verbatim two-statement block can coexist under REQ-XD-222 if the plain sentence restates statement 2's status with the same class and never replaces either statement. The verbatim text needs its own pin, because today only the determinism leg and an out-of-CI test catch a paraphrase (B1 F5).
Status: PARTIALLY VERIFIED (current pin state verified by B1; design proposed)
Evidence kind: source inspection + design proposal
Evidence:
- `_p4c_section` renders `_span(cl["statement_confirmatory"])` and `_span(cl["statement_exploratory"])` as text spans (sitepages.py:2291 area). The text spans are not compared (B1 F4).
- REQ-XD-222 (spec :1751): "'Which configurations perform best' SHALL be rendered only as the two-statement form of §8.8".
- §8.8's confirmatory template is "Not confirmed: the 95% interval [l, u] includes 0" (spec :1733–1739).
- The completion statement is "Not confirmed on 37 held-out tasks: … V1 — not confirmed; interval includes 0" (A1 F12).

Placement in every P4-C result block, in order:
1. the plain headline (K5);
2. "As recorded (§8.8 two-statement form, verbatim):" with two `<blockquote class="verbatim" data-src=… data-sha=…>` holding `statement_confirmatory` and `statement_exploratory` byte-exact;
3. plain details (amended, exploration, cost);
4. charts (B3);
5. `<details data-region="record">` Full record (the existing tables).

The completion block leads, and the 11-26 executed block follows as history (REQ-LB-007).

Pins:
- (i) The provenance text-span compare (B1 REQ-LB-019): a `data-src` element without `class="num"` displays its site-data text byte-for-byte.
- (ii) A `verbatim88` sub-check: in the public and internal profiles, `/phase-4/` contains, for each P4-C input rendered, both statements as `blockquote.verbatim` with the right pointers.
- (iii) The `sentences` (f) adjacency check.
- (iv) The plain sentence's class equals statement 2's class (A3 "not confirmed"), and its disposition slot is the verbatim `disposition` token.

Retrieved: 2026-11-29T21:14Z
Implication for the spec: A dated note against REQ-XD-222 states that a generated restatement of the same class, adjacent to the verbatim pair, is permitted and never substitutes for it. The exploratory figure in plain text always carries its selection label.
Outline delta: EXTENDS OL-08 (handoff §2 verbatim pin corrected by B1), OL-12.
Limitations: The P2 packet has no §8.8 statements (it is not phase 4). Its "pipeline demonstration" label plays the caveat role.

### F13 — Glossary tooltips under the strict CSP, with one source shared by the site and docs
Claim: A no-JS, CSP-neutral tooltip mechanism exists, and a single JSON glossary can feed the site's tooltips, the `/glossary/` page and a generated block in `docs/glossary.md`. The existing lexicon legs then automatically police the definitions.
Status: UNVERIFIED (design proposal); mechanism facts VERIFIED
Evidence kind: source inspection + design proposal
Evidence:
- CSP: `default-src 'self'; script-src 'self' 'sha256-…'; style-src 'self'` (B1 F25). Inline `style` is barred; `title` attributes and anchors need nothing.
- `TextParse` scans `title` (ATTR_TEXT, check-site.sh:113), so glossary shorts in `title` fall under legs 1, 2, 4 and 7.
- `components.monogram` already uses `title` + `aria-label` (components.py:149).
- No `docs/glossary.md` exists today. C3 plans one (brief W4-5; C1 REQ-LC-022 extends the docs lexicon scan to it).
- `scripts/claims-lexicon.json` is the precedent for one machine source read by several checkers (REQ-XF-134).

Options compared:

| Option | Accessibility | Inline in a sentence | CSP | Verdict |
|---|---|---|---|---|
| `<abbr title>` only | Hover only; not keyboard or touch | Yes | Fine | Insufficient alone |
| `<details>` inline | Good | No: `<details>` inside `<p>` closes the paragraph | Fine | Rejected for inline use |
| CSS `::after {content: attr(data-gloss)}` | Not reliably exposed to assistive technology; `data-gloss` not scanned by the lexicon unless ATTR_TEXT grows | Yes | Fine (`site.css`) | Rejected |
| **Anchor to the glossary entry, with `title` and `aria-describedby` to a per-page term list** | Keyboard and touch via the link; native tooltip on hover; description via `aria-describedby` | Yes | Fine | **Chosen** |

Markup:
- In the plain layer: `<a class="tok" href="{prefix}glossary/#g-unavailable" title="{short}" aria-describedby="gl-unavailable"><code data-src=… data-sha=…>unavailable{h_side_verdicts_absent}</code></a>`.
- In Full-record tables: `<code class="tok" title="{short}">` with no link (byte budget).
- Each page's Scope & caveats holds `<dl class="terms">` with `<dt id="gl-…">`/`<dd>` for the terms used on the page. `aria-describedby` may reference collapsed content.

Single source `scripts/glossary.json` (`hh-glossary/1`). Entries are `{id, term, family, match, short, long, see_also[], sources[]}`:
- `family`: token | unit | interval | method | id-prefix | evidence-class | label.
- `match`: an exact token, or `{"prefix": "unavailable{"}`; specific reason entries override families.
- `short`: ≤ 200 characters, plain, lexicon-clean, no "#n", no bare `G<n>`/`S<n>`.
- `long`: Markdown for docs.
- `sources`: spec, REQ or ADR references.

Required entries:
- token families `withheld{…}`, `unavailable{…}`, `refused{…}`, `inconclusive{…}`, `not_computed`, `not_yet_available`, `undefined`, `unrecorded{…}`, `w4x_unmetered`, `pending{…}`, `not_applicable{…}`, `unmeasured{…}`, `executed{…}`, `admitted{…}`, `selected{…}`;
- units ppm and µ$;
- intervals: fm (finite-manifest) interval, credible interval, task-bootstrap interval, all-planned bound;
- methods: Holm, family, α, pass^k, pass@k, finite-manifest, first pass, pipeline demonstration, one-factor-at-a-time, post-hoc completion;
- evidence classes: internal record / not outside-verified, fixture, live-executed, external reference;
- ID prefixes GATE-, HUMAN-, ADR-, REQ-, DF-, BL-, Q-X.

Generation:
- `python3 scripts/site/build.py --glossary-md` rewrites only the block between `<!-- glossary:begin -->` and `<!-- glossary:end -->` in `docs/glossary.md`, so C3's prose around it stays living. `--check` fails on drift.
- The site `/glossary/` page is rendered from the same file.

Leg 18, `gloss`:
- every `.tok` token resolves to an entry;
- `title` equals that entry's `short` byte-for-byte;
- every `aria-describedby` id exists on the page;
- glossary shorts pass `plain_banned` and the reserved-spelling rule;
- `docs/glossary.md`'s block is current.

Retrieved: 2026-11-29T21:16Z
Implication for the spec: The glossary is one source of truth across site and docs (Q-L3, brief W2-5). It needs a `/glossary/` URL (REQ-XF-114 dated note, shared with B3). A docs-side `check-glossary` step (or `build.py --check`) runs in the same `ci-mode: both` step.
Outline delta: EXTENDS OL-12, OL-16 (glossary), OL-01.
Limitations: Native `title` tooltips are not shown on touch devices. The link plus the term list is the accessible path, and the tooltip is a convenience. Placing `scripts/glossary.json` versus a `docs/` path interacts with C2's IA; I chose `scripts/` by the lexicon precedent.

### F14 — Several desirable slots have no pinned pointer today; the grammar refuses rather than imputes, and B4 decides the pins
Claim: Three slots the launch wording assumes are not in any publication-pinned input:
1. "11 development tasks" exists only inside `statement_exploratory` prose.
2. The baseline name "HH-native HIR configuration modelled on mini-swe-agent 2.4.6, reasoning effort high" (REQ-LA-009) lives in `2026-11-21-fp-p4-levels-gen3.json` and the prereg. Neither is a site input.
3. The exploration interval lives in `2026-11-24-fp-p4x-exploration.json`, which is not a site input.

The completion's own date and ticket are absent, but the publication record supplies the date and gate.
Status: VERIFIED
Evidence kind: source inspection
Evidence: The completion packet keys `claims, counting_rule, determinism, dispositions, estimand, exchangeability, exploratory_family, family, input_manifest, packet_disposition, population, prereg, recorded_at "2026-11-26", schema, selection_labelled_estimates, terminal_state, ticket "333_R7.6"` contain no task count for exploration and no baseline identity beyond `baseline_label`. The publication record `phase-4-2026-11-28.json` has `recorded_at "2026-11-28"`, `gate_row "343 GATE-G39 (…)"` and `supersession.reason` containing "post-hoc-labelled". B1 F1: `config/inputs.json` has 18 inputs and no levels, selection or exploration record.
Retrieved: 2026-11-29T21:17Z
Implication for the spec: Until B4 pins them in the batched publication gate, templates omit those clauses: "the baseline" rather than the full name, and no "11". This is template-level refusal, never literal text. With the pins:
- REQ-LA-009's baseline name becomes a slot.
- The exploration estimate gains its bootstrap interval. It then formats at whole points ("+5"), which changes the shrinkage reading's numerals (F3).

Outline delta: EXTENDS OL-11/OL-24 (B4 input-set batch); CORRECTS OL-23 (CL-12/CL-13 depend on unpinned records for some words).
Limitations: Whether REQ-LA-009's naming obligation can be met by the disclosure (`baseline_label`) instead of a slot is a judgement for H1.

### F15 — The ADR, and the frozen requirements that need dated notes
Claim: The layer needs one ADR plus dated notes against six frozen experiments-spec requirements, and one conditional note. All other §9 requirements bind unchanged.
Status: VERIFIED (requirement texts read); amendment needs are inference
Evidence kind: source inspection + inference
Evidence: `docs/experiments-spec.md`:
- REQ-XF-116 (:1810), REQ-XF-118 (:1838), REQ-XF-121 (:1841), REQ-XF-134 (:1903), REQ-XF-135 (:1904), REQ-XF-114 (:1808), REQ-XF-021 (:1811), REQ-XF-105 (:1776);
- REQ-XD-222 (:1751), REQ-XD-092 (:1397), REQ-XD-219 (:1721), REQ-XD-224 (:1752), REQ-XC-014 (:1398).

B1 F24's table. The ADR template is `docs/adr/_TEMPLATE.md` ("Revisit trigger is mandatory"). The latest ADR is ADR-0455.

**ADR outline** (number allocated by H1; "ADR-04xx: Plain-language presentation layer for the results site"):
- **Status / Ticket / Requirement ids:** Proposed; the Round-8 site ticket; REQ-LB-101…138, REQ-XF-116/118/121/134/135/114, REQ-XD-222, (REQ-XF-021 conditional).
- **Rung:** non-contract site presentation (C0 note).
- **Context:**
  - Q-L3 and the audit (S4, S5, S11).
  - The label wall: B1 F14, and the 27 → 17 count in F10.
  - ppm clutter (B1 F22).
  - Checker gaps: text spans unpinned (B1 F4/F5).
  - Wording conflicts (F2, F3, F5).
- **Decision:**
  1. One generated headline sentence per result block, from `sentences.json` templates only, with slots by JSON pointer and registered derivations.
  2. Strict REQ-XF-021 precision with the governing-interval rule and integer-exact D-2 functions.
  3. Typed absence rendered in words plus the verbatim token; never imputed.
  4. The no-promotion lattice A×E×V×P and class words.
  5. One Scope & caveats disclosure per page in the header, with D-10/D-11 de-dup; packets never rewritten.
  6. The §8.8 verbatim pair adjacent to every K5 sentence, with a text-span pin.
  7. Glossary single source `scripts/glossary.json`, with anchor + `title` + term-list tooltips.
  8. Legs 16–18 plus the `verbatim88` sub-check and mutations B2-M1…M12.
  9. `plain_banned` and `class_words` lexicon lists.
- **Consequences:**
  - (+) The layer is legible and checkable, with no packet or pin change and no new dependency.
  - (−) Whole-percent numerals differ from A1's and the brief's one-decimal forms.
  - (−) More checker legs and longer CI time.
  - (−) Goldens must be reviewed by humans.
  - (−) Template wording changes need ADR-level review.
  - The README and launch kit must quote the generated sentences.
- **Alternatives considered:**
  - (a) Keep the label wall (rejected by Q-L3).
  - (b) Hand-written prose reviewed by humans: free text cannot be recomputed and breaks REQ-LA-001.
  - (c) JS tooltips or a client-rendered layer: CSP and determinism cost.
  - (d) Amend the lexicon to allow "no difference detected" or "tie": weakens checkers.
  - (e) Amend REQ-XF-021 for one-decimal sentences: weakens a frozen honesty rule (OQ-2).
  - (f) Rewrite packet labels to drop the suffix: frozen records.
  - (g) Word-boundary containment merge: negation-flip risk.
- **Revisit trigger:**
  - a new result kind or packet token family without a template or class rule;
  - any A4 (separated or confirmed) result;
  - an outside-verified or live-executed graduation;
  - a second producer suffix;
  - a cold-reader test failure on the plain layer (E2);
  - an operator request to amend REQ-XF-021 or the lexicon;
  - a non-English edition.

**Dated notes needed:**

| Requirement | Note |
|---|---|
| REQ-XF-116 | Header labels are carried by one Scope & caveats disclosure, label-once, with the evidence class in the summary |
| REQ-XF-118 | The closed list becomes D-1…D-13 (D-9 relative change; D-10…D-13 text transforms; D-2 integer-exact functions) |
| REQ-XF-121 | Extended: text-span compare with registered transforms, plus sentence recomputation; a strengthening |
| REQ-XF-134 | The lexicon gains `plain_banned` and `class_words`; `check-position.sh` behaviour unchanged |
| REQ-XF-135 | Legs 15 → 18; the mutation battery extends beyond (w) |
| REQ-XF-114 | New `/glossary/` page (shared with B3's new pages) |
| REQ-XD-222 | Plain restatement permitted adjacent to, never replacing, the two-statement form |
| REQ-XF-021 (conditional) | Only if the operator chooses OQ-2 option (b) |

**Bind unchanged, restated in the ADR:**
- REQ-XF-105: dispositions and stamps are never inside the collapsed disclosure;
- REQ-XD-092 (via the XF-116 note), REQ-XD-219, REQ-XD-224, REQ-XC-014 (A1 OQ-3's note is separate), REQ-XH-020, REQ-XH-119;
- REQ-XF-109, REQ-XF-120, REQ-XF-127.

Retrieved: 2026-11-29T21:18Z
Implication for the spec: The site tickets cannot merge the layer before the ADR and dated notes are accepted. The notes are appended to the frozen spec by its amendment protocol (brief §6).
Outline delta: EXTENDS OL-12, OL-24.
Limitations: Note wording is H1's and the operator's. I listed only the requirements this layer touches.

### F16 — Worked example: P2 and P4-C blocks, before and after (text mock)
Claim: Applied to the committed packets, the grammar produces the blocks below. The sentences were rendered in scratch from packet pointers and pass the current lexicon, conditional, ranks and reserved-spelling rules. The "before" text is quoted from builds at 844f199d.
Status: VERIFIED (scratch rendering of the after-sentences; before-text from builds); layout is a mock
Evidence kind: recorded execution (`/tmp/hh-B2/proto.py`, `build.py --out /tmp/hh-B2/{pub,int}`)
Evidence:

**P2 — before.** Public `/phase-2/`: "Phase 2 — comparative overview · Not yet available · reason not_yet_available · awaits schema comparative-quote/1 · gate FP-S". Internal `/phase-2/fp/` opens with 17 banner lines, the suffix 7 times:
```text
internal record; not outside-verified
card: Available — internal record; not outside-verified
…
allowlisted — first pass — capability demonstration on 10 held-out TB 2.1 tasks at k = 5; below the declared precision target; not leaderboard-comparable
finite-manifest; not the 89-task benchmark — first pass — capability demonstration … not leaderboard-comparable
… (×6 more)
Phase 2 — first pass
claim P2-FP · packet disposition executed{adr-0453} · metric capability.task_success
…then tree tables: "θ — finite-manifest rate", raw ppm "(580000 ppm)", leader_group, flips…
```

**P2 — after** (`section data-result="p2-fp"`):
```text
[Scope & caveats · internal record; not outside-verified · 13 notes ▸]

Phase 2 — three harnesses on the same model
[stamps: mini-swe-agent executed · pi executed · claude-code executed]

On 10 held-out tasks with 5 attempts each, success rates were 58% for mini-swe-agent,
62% for Pi and 60% for Claude Code; the pre-registered Holm test separated neither Pi
nor Claude Code from mini-swe-agent (adjusted p = 1 for both), and because the test was
planned with near-zero power this does not show that the harnesses perform alike.

  Intervals: mini-swe-agent 47–65% (finite-manifest interval), Pi 50–67% (finite-manifest
  interval) and Claude Code 49–65% (finite-manifest interval); differences against
  mini-swe-agent were +4 points for Pi and +2 points for Claude Code (no interval is
  recorded for these differences).
  All 5 attempts succeeded on 40% of tasks for mini-swe-agent, 40% for Pi and 50% for
  Claude Code, and at least one attempt succeeded on 90%, 70% and 80% (pass^5 and pass@5).
  Model spend per attempt was $0.052 for mini-swe-agent ($0.090 per solved task; model
  spend only); Pi and Claude Code were not metered (w4x_unmetered ⓘ).
[figures (B3)]  [Full record ▸ (existing tables, ppm with tooltips)]
```
The scratch-rendered integrity detail is "69 automated integrity flags were raised; 69 were cleared in operator review and 0 confirmed (the confirmed count is a minimum)". The registered form adds the `review_disp` clause and "{was/were}". The scratch headline printed "adjusted p = 1 and 1" and "−1 points". The registered rules ("for both", "(s)" pluralization) give the text shown here.

**P4-C — before** (public `/phase-4/`): 17 banner lines (suffix ×7) → P4-FP claim line → baseline label. Then "Second pass — P4-C held-out confirmation" (the 11-26 inconclusive fold first), meta "recorded 2026-11-26 · ticket 333_R7.6", the §8.8 statements, "mandatory labels (verbatim)" table, "α 0.05 (50000 ppm)", the unavailable member shown with "adjusted p 1 (1000000 ppm)". Only then "Amended fold — completion window (post-hoc)", again "recorded 2026-11-26 · ticket 333_R7.6" (the inherited packet fields).

**P4-C — after** (completion block first, `data-result="p4c-confirm-completion"`):
```text
[Scope & caveats · internal record; not outside-verified · 17 notes ▸]

Held-out confirmation (amended completion, post-hoc · published 2026-11-28 · GATE-G39)
[stamp: V1 — not confirmed; interval includes 0]

Held-out confirmation on 37 tasks, 5 attempts per arm (370 trials, pre-registered):
not confirmed; interval includes 0 — success was 47% for the baseline and 46% for V1,
a difference of −1 point (95% credible interval −7 to +6 points), Holm-adjusted
p = 1 (family P4-C1).

As recorded (§8.8 two-statement form, verbatim):
 ❝Not confirmed on 37 held-out tasks: no selected member was confirmed different from
  the baseline at Holm α = .05 (family P4-C1). V1 — not confirmed; interval includes 0❞
 ❝In exploration on 11 development tasks, the level(s) with the highest estimated
  contrast vs the baseline were V1 (+0.0455, reasoning effort · declared lane parameter,
  proxy pin). These estimates are descriptive, selected from the same data, and expected
  to be optimistic (expected optimism ≈ +.03 to +.10 by design simulation).❞

  This is an amended completion, labelled post-hoc: 3 of 370 trials that could not be
  graded in the original run (inconclusive{unresolved_cell} ⓘ, recorded 2026-11-26) were
  re-run under GATE-G39, published 2026-11-28; the original record is unchanged and had
  already bounded the difference to −1.1 to +0.5 points.
  The exploration estimate that selected V1 was +4.5 points; it was selected from the
  same data; estimate is exploratory, and such estimates are expected to be optimistic.
  Recorded model spend per attempt was $0.057 for the baseline and $0.034 for V1, 40%
  less; this is descriptive only — no cost claim was pre-registered — and it does not
  show that accuracy was unchanged.
[shrinkage + cost figures (B3)]  [Full record ▸ — packet fields incl. recorded_at
 "2026-11-26" / ticket "333_R7.6" labelled "packet field (inherited emitter constant)"]

History — original held-out run (2026-11-26, GATE-G38)        data-result="p4c-confirm"
Held-out confirmation on 37 tasks, 5 attempts per arm (370 trials, pre-registered):
V1 — inconclusive{unresolved_cell} ⓘ; 3 of 370 trials could not be graded, so the success
rates and the difference were not computed, and the all-planned bound on the difference
is −1.1 to +0.5 points.
[verbatim pair ❝…V1 — inconclusive{unresolved_cell}❞ …] [Full record ▸]

First pass — single arm                                       data-result="p4-fp"
On 10 held-out tasks with 5 attempts each, v5 (hh/v5@corrected-seal) had a success rate
of 40% (finite-manifest interval 34–52%); its planned comparison with hh_native is
unavailable (unavailable{h_side_verdicts_absent} ⓘ).
```

"ⓘ" marks a glossed token (link plus title). In the scratch output (2026-11-29T20:58Z) the confirmatory, cost and amended sentences matched the text above, except the plural fix. They produced 0 lexicon, 0 conditional, 0 ranks and 0 reserved-spelling hits. The heading line "published 2026-11-28 · GATE-G39" draws on the publication record (A1 REQ-LA-006).

Retrieved: 2026-11-29T20:58Z (scratch render), 2026-11-29T21:00Z (builds)
Implication for the spec: These strings, after OQ-1/OQ-2 resolution, become the `test_sentences.py` goldens and the C3/E2 quotation source.
Outline delta: EXTENDS OL-05, OL-09, OL-10 (S4/S5), OL-12.
Limitations: Layout, headings and stamps are mock. Heading copy is B3's. The "13 notes" count for phase 2 is estimated from the source set; it was not run.

---

## Answer and completion assessment

**Settled:**
- **Feasibility.** The plain-language layer is fully specifiable inside the frozen governance. Sentences come from registered templates over JSON pointers, are projected into site-data and are recomputed from the packets by a new `sentences` leg. A new class lattice enforces no-promotion, and the lexicon is extended by `plain_banned` and `class_words` (F1, F6–F9).
- **Labels.** One disclosure per page carries every mandatory label once. A display-time, packet-preserving split and merge does this, cutting `/phase-4/` from 27 label items to 17 entries and the suffix from 7 to 1. A `labels-once` leg proves no loss, duplication or paraphrase (F10, F11).
- **§8.8.** The verbatim pair stays adjacent to every P4-C sentence under a new text-span pin (F12).
- **Glossary.** Tooltips are CSP-neutral (anchor + `title` + term list) from one JSON source shared with `docs/glossary.md` (F13).
- **Governance.** The ADR outline and the dated-note list are in F15. The worked example is in F16.

**Conflicts surfaced for synthesis:**
1. A1's and the brief's "no difference detected" is site-banned (F2).
2. Strict REQ-XF-021 gives whole-percent numerals ("47% vs 46%, −1 point (−7 to +6)"), against A1's one-decimal register and REQ-LA-017 goldens (F3).
3. The P2 interval carries no level, so "95%" is unsourced (F5).
4. Several launch-wording words depend on unpinned records (F14).

None is a technical blocker. Conflicts 1 and 2 are operator wording and precision decisions, conflict 3 is a record-annotation choice for B4, and conflict 4 is B4's pin batch. Uncertainty acceptable for this row: K7/K8/K9 depend on schemas owned elsewhere; engine correctness rests on reviewed goldens; assistive-technology behaviour is untested.

## Open questions

- **OQ-1 — Headline wording (extends A1 OQ-1).** Owner: operator. Affects B3, C3, E2. Operator decision: yes.
  - A1's replacement "No difference … was detected" itself fails `site_banned`.
  - **Recommendation:** adopt the test-outcome form "the pre-registered Holm test separated neither Pi nor Claude Code from mini-swe-agent (adjusted p = 1 for both) … this does not show that the harnesses perform alike", plus CL-15's cost form.
  - Do not use "tie", "winner's curse" or "same accuracy" on the site. Use "no difference detected" in docs only if the operator accepts cross-surface inconsistency (not recommended).
- **OQ-2 — Precision of plain numerals.** Owner: operator, at the ADR. Affects B3, C3, E2, A1's register. Operator decision: yes.
  - (a) Strict REQ-XF-021: "58% (47–65%)", "47% vs 46%, −1 point (95% credible interval −7 to +6)", exploration "+4.5" (or "+5" if its interval is pinned).
  - (b) Amend REQ-XF-021 by dated note for plain sentences to one decimal: "47.0% vs 46.5%, −0.5 points (−6.9 to +6.0)".
  - **Recommendation:** (a). It needs no amendment and honours "checkers extended, not weakened". The launch kit then quotes the generated sentences.
- **OQ-3 — P2 interval level.** Owner: B4, with operator ratification at the publication gate. Affects B3, E2. Operator decision: only if a companion record is minted.
  - Option: a dated companion annotation record carrying `level_ppm 950000`, sourced to `hh-eval` `LEVEL_PPM` at the emitting commit.
  - Option: show "finite-manifest interval" without a level.
  - **Recommendation:** render without the level now, and let B4 decide on the companion record in the batch.
- **OQ-4 — Pins for the slots in F14** (levels-gen3 for the baseline name, the exploration record for the interval and "11 development tasks"). Owner: B4. Affects H1. Operator decision: yes, as part of the batched publication gate. **Recommendation:** pin them; they unlock REQ-LA-009's naming.
- **OQ-5 — Default state of Scope & caveats.** Owner: B3 and the operator at the mock-review gate (REQ-XF-101). **Recommendation:** collapsed, with the evidence class in the summary, and expanded in print.
- **OQ-6 — Glossary file location** (`scripts/glossary.json` versus a `docs/` path). Owner: C2/C3. No operator decision.

## Spec requirements emitted

| ID | Requirement (candidate) | Rationale / source | OL | Acceptance |
|---|---|---|---|---|
| REQ-LB-101 | `scripts/site/config/sentences.json` (`hh-site-sentences/1`) SHALL be the single source of plain-sentence wording. Every plain sentence SHALL render from a registered template `id@version`. No other generator text may appear inside a plain region. | F6, F9 | OL-12 | Registry schema test; leg 16 (a), (e); mutation M12 |
| REQ-LB-102 | Every result block (`section[data-result]`) SHALL carry exactly one generated headline sentence and at most three generated detail sentences. | Q-L3; F9 | OL-12, OL-05 | Leg 16 (d) |
| REQ-LB-103 | Each slot SHALL resolve by JSON pointer to a named input or a publication record. It SHALL carry `data-src`/`data-sha` (derived slots also `data-inputs`). Template literal text SHALL carry no packet fact except phrases bound by `restates` to a registered label present in the page's disclosure. | F1, F6 | OL-12, OL-23 | Leg 16 (b); registry lint |
| REQ-LB-104 | Plain numerals SHALL use the integer-exact D-2 functions (`pct`, `pts`, `rng`, `p`, `usd`) at REQ-XF-021 decimals under the governing-interval rule, capped at one decimal, with U+2212 minus, signed differences in "points", en-dash or "lo to hi" ranges, and "(s)" pluralization on rendered integers. | F3, F4 | OL-12, OL-23 | `test_sitedata` derivation goldens (incl. the 1 250 ppm tie case); leg 16 (b) |
| REQ-LB-105 | Interval wording SHALL come from the kind→phrase map. The level SHALL appear only when a pointer supplies it. A degenerate or lo = hi interval SHALL never render as an interval. | F5; REQ-LA-003 | OL-09, OL-12 | Mutations M6, M7 |
| REQ-LB-106 | When a slot's absence predicate holds (typed object, brace token, `w4x_unmetered` basis, member status ≠ computed, degenerate interval), the slot SHALL render the state→phrase words plus the verbatim token, never a numeral. An unavailable family member's worst-case p SHALL never render as a p-value. | F5; REQ-XF-122, REQ-LA-005 | OL-09, OL-12 | Mutation M5; absent-variant goldens |
| REQ-LB-107 | D-9 `rel_change` SHALL be registered and unit-tested. It is the only new arithmetic derivation of the layer. REQ-XF-118 SHALL be amended by dated note. | F7; B1 REQ-LB-024 | OL-12, OL-24 | `leg_registry` with the D-1…D-13 set; goldens |
| REQ-LB-108 | The text transforms D-10 `label_split`, D-11 `label_merge`, D-12 `sentence` and D-13 `token_head`/`gloss_key` SHALL be registered in `derive.py`, with `EXPECTED_IDS` = D-1…D-13. `hhsite/sentences.py` SHALL pass `audit_source`. | F7 | OL-12 | `test_sitedata` registry + code audit |
| REQ-LB-109 | `check-site.sh` SHALL add leg `sentences`. It reselects each branch, recomputes every slot from the packets (not site-data), reassembles the template and compares it byte-for-byte with the rendered text, failing with the template and slot named. | F9 | OL-12, OL-24 | Mutations M1, M2 fail `sentences` by name |
| REQ-LB-110 | `claims-lexicon.json` SHALL gain `plain_banned` (equivalence, no-worse, ranking, replication and divergence forms, plus test words for the external kind) and `class_words`. They apply to plain sentences, home headlines, glossary shorts and every registry template at load. `check-position.sh` behaviour stays unchanged. A dated note SHALL be filed against REQ-XF-134. | F2, F8 | OL-12, OL-21, OL-23 | Mutation M4; `test-check-position.sh` unchanged-green |
| REQ-LB-111 | No-promotion: every template clause SHALL declare a class in A×E×V×P (A0 < A1 < A2 < {A3 ∥ A4}). The checker SHALL fail any clause whose class exceeds the ceiling of its `class_src` token under the closed `class_rules`, any class word above the sentence's class, and any branch other than the one the packet selects. | F8; brief §6 | OL-12, OL-23 | Mutation M3; lattice unit tests |
| REQ-LB-112 | Registry templates SHALL be linted at load: slot names resolve, the lexicon and `plain_banned` are clean, `restates` labels exist, and the class is consistent with its words. | F8, F9 | OL-12 | Fixture with a bad template fails at load |
| REQ-LB-113 | `scripts/site/tests/test_sentences.py` SHALL pin the exact text of every template rendered from the committed packets, and of every absent variant from fixtures. It SHALL run in CI. | F9, F16 | OL-12, OL-24 | Goldens; CI log |
| REQ-LB-114 | Site-data SHALL carry each sentence as a `plain` derived object (template id and sha, slots with src and fmt and text, class, text) under the drift leg. | F1 | OL-12 | Drift leg; schema test |
| REQ-LB-115 | Each results page SHALL have exactly one `details.scope` "Scope & caveats" disclosure in the header. Its summary SHALL show the evidence-class entry. Entries SHALL carry `data-label-srcs`, `data-xform` and "applies to" tags, and optional registered captions. | F11; Q-L3 | OL-10, OL-12 | Leg 17 (5), (6) |
| REQ-LB-116 | De-duplication SHALL follow the F10 algorithm: split by the registered suffix set, exact byte de-dup, a clause-boundary containment merge processed by descending length, and a deterministic order. Word-boundary merging SHALL NOT be used. | F10 | OL-10, OL-12 | D-11 unit tests incl. a negation fixture ("parity verified" vs "not parity verified") |
| REQ-LB-117 | The suffix set SHALL come from `claims-lexicon.json` `site_required.first_pass.label`. A test SHALL assert it equals `sitepages.FIRST_PASS_LABEL` and `hh-runner` `FP_CLAIM_LABEL` byte-for-byte. | F10 | OL-10 | Unit test |
| REQ-LB-118 | `check-site.sh` SHALL add leg `labels-once`. It checks component presence for every recomputed label source, that each entry occurs exactly once outside `[data-region="record"]`, that no entry is a paraphrase, and that existing leg-7 presence still holds. | F11 | OL-10, OL-12 | Mutations M9, M10 |
| REQ-LB-119 | De-duplication SHALL be display-time only. Packet and site-data label strings SHALL be unchanged, and full verbatim strings SHALL remain in each block's Full record. | F10; brief §6 | OL-24 | Drift leg; provenance |
| REQ-LB-120 | Disposition stamps and verdict text SHALL never be placed inside the collapsed disclosure or the Full record only (REQ-XF-105). | F11 | OL-12 | a11y-static plus a placement check |
| REQ-LB-121 | Every P4-C result block SHALL render, in order: the plain headline, then the two §8.8 statements byte-exact as `blockquote.verbatim` with `data-src`, then details, figures and the Full record. The completion block comes first; the executed 11-26 block follows as history. | F12; REQ-XD-222 | OL-08, OL-10, OL-12 | `verbatim88` sub-check; leg 16 (f); mutation M8 |
| REQ-LB-122 | The provenance leg SHALL compare non-`num` `data-src` text byte-for-byte with site-data text, or with a `data-xform`-named registered transform of it. This refines B1 REQ-LB-019. | F12, F7 | OL-08, OL-12 | Mutation M8 fails `provenance` by name |
| REQ-LB-123 | `scripts/glossary.json` (`hh-glossary/1`) SHALL be the single glossary source. It SHALL generate the site `/glossary/` page and the `<!-- glossary:begin/end -->` block of `docs/glossary.md`, with a drift check. | F13 | OL-12, OL-16 | `build.py --check`; leg 18 drift sub-check |
| REQ-LB-124 | Typed tokens in plain regions SHALL render as an anchor to their glossary entry, with `title` = the entry's `short` and `aria-describedby` pointing to the page's term list. Tokens elsewhere SHALL carry `title`. No script SHALL be added. | F13 | OL-12 | Leg 18; no-third-party and CSP unchanged |
| REQ-LB-125 | `check-site.sh` SHALL add leg `gloss`. It checks token coverage (exact or family entry), that `title` equals the glossary short, that `aria-describedby` targets exist, and that glossary shorts pass `plain_banned` and the reserved-spelling rule. | F13 | OL-12 | Mutation M11 |
| REQ-LB-126 | The glossary entry set SHALL cover at least the F13 required list. Each `short` SHALL be ≤ 200 characters, with no "#n" and no bare `G<n>`/`S<n>`. | F13; S11 | OL-10, OL-16 | Schema test |
| REQ-LB-127 | An ADR (F15 outline) and dated notes against REQ-XF-116, -118, -121, -134, -135, -114 and REQ-XD-222 SHALL be accepted before the layer ships. REQ-XF-021 gets a note only if OQ-2(b) is chosen. | F15 | OL-12, OL-24 | ADR presence; frozen-spec notes appended |
| REQ-LB-128 | `test-check-site.sh` SHALL add mutations B2-M1…M12, each asserting its leg by name (`expect_leg`). Letters are assigned after (w). | F9 | OL-24 | `bash scripts/ci/test-check-site.sh` |
| REQ-LB-129 | The home page's findings SHALL use the K1/K5 headlines and the `p4c.cost` detail from the registry, each linking to its result block. Home carries its own disclosure. | F6; Q-L1 | OL-05, OL-12 | Leg 16 on home; links leg |
| REQ-LB-130 | The generated sentences SHALL be exportable from site-data for docs and launch text. C3/E2 surfaces quoting a result SHALL quote the generated sentence verbatim, checked by the claims-traceability audit. | F3; REQ-LA-017, REQ-LA-001 | OL-21, OL-23 | E2 audit compares quotes to site-data |
| REQ-LB-131 | External-reference sentences (K8) SHALL carry A2's fixed label inline, release and date, and the version differences. They SHALL contain no test or verdict words and no HH–HF arithmetic. P4-C variants SHALL name the native-port distinction. | F6; REQ-XC-014, REQ-LA-110/112/113 | OL-04, OL-11 | Leg 7 HF rule; `plain_banned` external list |
| REQ-LB-132 | Gap-analysis sentences (K9) SHALL use causal verbs only for causes whose status is a diagnosed state from an executed pre-registered diagnostic. Other causes SHALL use candidate or consistent-with wording. | F6 | OL-11 | Class-word fixture |
| REQ-LB-133 | Spend sentences (K7) SHALL draw every amount and total from the committed rollup record. The site SHALL perform no summation. | F6; REQ-LA-010 | OL-10 | Leg 16; code audit |
| REQ-LB-134 | Templates over records with no publication pin (R7.9 refold, exploration and levels records) SHALL NOT render until pinned. Clauses that need unpinned slots SHALL be omitted, never filled with literals. | F14; REQ-LA-013 | OL-24 | Leg 16 with an unpinned-input fixture |
| REQ-LB-135 | Branch predicates SHALL be a closed declarative language (`eq`, `ne`, `ge`, `lt`, `all`, `any`, `is_absent`, `startswith`, `count_eq`). No `eval` or code SHALL appear in the registry. | F6 | OL-12 | Schema test |
| REQ-LB-136 | Plain sentences SHALL be real text in `<p>`, read in the order headline → verbatim → details → figures. They stay within the F13 budgets, and the disclosure expands in print. | F11, F12; B1 REQ-LB-025 | OL-05 | Budgets; a11y-static; B3 screenshot protocol |
| REQ-LB-137 | P2's Holm outcome SHALL be phrased with "separated neither/none of … (adjusted p = …)", never with "no difference", "tie(d)" or equivalence forms. | F2; REQ-LA-004 | OL-09, OL-23 | Lexicon plus `plain_banned` over the built site |
| REQ-LB-138 | Legs 16–18 and `verbatim88` SHALL run in both profiles inside the `ci-mode: both` site step, with the public profile added to CI (B1 REQ-LB-018). | F9; F3 of B1 | OL-24 | `check-ci-gating.sh` OK; CI log |

## Handoff

- **Dependencies resolved.** B1 (checker anatomy, F4/F5/F6/F7/F14/F22/F24) and A1 (claims register, labels, wording constraints) were consumed. A2 F13's record shape drives K8.
- **For B3:**
  - Headings, stamps and layout around the F16 mocks.
  - The `/glossary/` and how-to-read pages (REQ-XF-114 note shared).
  - Screenshot review in both disclosure states.
  - The shrinkage chart must use the same D-2 numerals as the sentences. Under OQ-2(a) that is "+4.5 → −1 (−7 to +6)".
  - No P2 Δ whiskers (REQ-LA-003).
- **For B4:**
  - Pins in the batched gate for F14 (levels-gen3, exploration and selection records), the OQ-3 companion level record, the K7 rollup schema and the K8 record codec.
  - The class-rule entries for each new schema.
- **For C3/E2:**
  - Quote generated sentences (REQ-LB-130).
  - The docs lexicon lacks `site_banned` ("no difference" is legal in docs today). Decide whether `plain_banned` and the relevant `site_banned` phrases extend to README and launch text (C1 REQ-LC-022).
  - The glossary block in `docs/glossary.md` is generated from `scripts/glossary.json`.
- **For A3:** The K9 slot contract (cause id, caption, status token, evidence class) should be reflected in the gap-analysis record schema.
- **For H1:**
  - Allocate the ADR number and mutation letters.
  - Resolve the conflicts with A1's register: one-decimal forms and REQ-LA-017 goldens (F3); CL-05's banned wording (F2); CL-04's unsourced "95 %" for P2 (F5).
  - Order the tickets: B1's REQ-LB-017/018/019 land before or with this layer.
- **Proposed follow-up rows:** none.
- **Capability/portfolio disposition changes:** none. No evidence class or token is raised or lowered.
- **Scratch:** `/tmp/hh-B2/proto.py`, `dedup.py`, `dedup2.py`, `pub/`, `int/` (site builds). No worktree was created. Nothing outside this note was written in the repository.
