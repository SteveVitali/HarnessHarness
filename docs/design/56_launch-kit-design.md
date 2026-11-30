# 56_launch-kit-design — Launch kit and launch acceptance
Stream: E
Researched: 2026-11-29 (UTC; inspection, free reads and scratch executions 21:31Z–21:50Z)
Author: Devin fresh-context subagent (launch program row E2)
Ledger rows covered: E2
Repository baseline: 844f199d (`main`, #431); worktree `claude/launch-spec` at `21b0dc28` (program notes only — no product, record or checker file differs from `844f199d`); no tracked file modified by this row
Confidence overall: medium-high — high for the platform rules, the record facts and the executed timing pilot; medium for the tool and gate designs (proposals, prototyped only in scratch); the operator-facing choices (authorship, SLAs, waivers) are recommendations

> Scope note. This row designs the launch kit (what the operator posts), the
> claims-traceability audit, the launch acceptance battery and the GATE-LAUNCH
> readout, the sequencing into and out of the launch, and the post-launch triage.
> It consumes A1 ([43](../research/43_results-inventory.md)), A2 ([44](../research/44_hf-board-reference.md)),
> A3 ([45](45_gap-diagnosis-design.md)), B2 ([47](47_plain-language-layer.md)),
> B3 ([48](48_site-visual-design.md)), B4 ([49](49_site-data-publication.md)),
> C3 ([52](52_reader-docs-design.md)), D2 ([54](54_cli-release-design.md)) and
> E1 ([55](../research/55_security-legal-preflight.md)). Scratch work is under
> `/tmp/hh-E2/` (stdlib Python and bash; §Scratch). Free reads only: GitHub API
> reads via `gh`, the public HN and X documentation pages, a Docker Hub image pull
> and anonymous GitHub clones. No spend, no post, no write outside this note, no
> branch-moving git command. Inspection time is not run time; run times are the
> ones the scratch logs carry. Every launch-post act remains the operator's
> (brief §6 ⚑).

## Findings

### F1 — Hacker News forbids generated or AI-edited text in posts and comments, so the HN part of the kit cannot be agent-drafted copy
Claim: HN's guidelines say "Please don't put generated text in HN posts. Write your text yourself" and "Don't post generated text or AI-edited text"; the audit's W8-1 ("Body of about 250 words") and W8-5 ("Prepared comment answers") therefore cannot be delivered as paste-ready agent text for HN — the kit must be a fact sheet the operator writes from, plus a checker that audits the operator's own words.
Status: VERIFIED (rule text); the design consequence is a proposal
Evidence kind: source inspection (web, primary)
Evidence: `https://news.ycombinator.com/newsguidelines.html` "In Submissions": "Please don't put generated text in HN posts. Write your text yourself—HN is for sharing between humans. For the same reason, please don't automate posting."; "In Comments": "Don't post generated text or AI-edited text. HN is for conversation between humans." `https://news.ycombinator.com/showhn.html`: "The project must be something you've worked on personally and which you're around to discuss." Brief §3 W8-1/W8-5 (verbatim audit) and §6 "⚑ The launch posts themselves are the operator's acts".
Retrieved: 2026-11-29T21:37Z
Implication for the spec: (1) The HN deliverable is `hn-brief.md`: constraints, the approved claim table (F5), the link list, title constraints (F2) and the answer notes (F15) — facts and caveats, not sentences to paste. (2) The operator writes the title, body and every comment; the claims audit (F6) runs over the operator's text as a checker and never rewrites it. (3) Agents never post, schedule or automate posting on any channel. X has no equivalent rule in the sources read, but the same operator-voice default is recommended so the two channels say the same thing in the same voice (OQ-E2-1).
Outline delta: CORRECTS OL-21 — "Show HN post" and "prepared answers" become an operator-authored post and comment set supported by a fact sheet and answer notes; CONFIRMS brief §6.
Limitations: HN moderation practice beyond the published text was not researched; whether running a checker over an operator's draft counts as "AI-edited" is an interpretation — the design keeps the tool read-only (it reports, it never suggests replacement text).

### F2 — Title constraints: the HN form limit is 80 characters; both audit title options fail
Claim: A Show HN title must begin "Show HN", should not editorialize or use emphasis, and must fit the submit form's 80-character limit; the audit's option 1 is 94 characters and option 2 says "replicate", which the plain lexicon bans and the frozen spec forbids for the HF board.
Status: PARTIALLY VERIFIED (the 80-character limit is from secondary sources quoting the news.arc source and HN users; the guideline and lexicon facts are VERIFIED)
Evidence kind: source inspection (web) + recorded execution (character counts)
Evidence: showhn.html "To post, submit a story whose title begins with "Show HN""; newsguidelines.html "Please don't do things to make titles stand out, like using uppercase or exclamation points … don't editorialize"; web search (21:38Z) — `https://news.ycombinator.com/item?id=40677110` ("HN has an 80 character title max length") and `https://launchloop.dev/tools/show-hn-title-checker` ("HN's submit form rejects titles longer than 80 characters. That comes from HN's published news.arc source"). Counted in scratch (21:39Z, `len()` over the strings): "Show HN: HarnessHarness – a Rust lab that treats the agent harness as an experimental variable" = 94; "Show HN: We tried to replicate the HF harness leaderboard with receipts" = 71 but contains `replicat` (B2 F9 `plain_banned`; A1 F16 / Q-X12 / REQ-XC-014 "replication" banned for HF) and editorializes; examples that satisfy the constraints: "Show HN: HarnessHarness – a Rust lab for testing agent harnesses as variables" = 77; "Show HN: HarnessHarness – A Rust runtime that makes the agent harness a variable" = 80.
Retrieved: 2026-11-29T21:36Z–21:39Z
Implication for the spec: The title is operator-written under machine-checked constraints: begins `Show HN: `, ≤ 80 characters including the prefix, names the project and what it is, no number, no superlative or exclamation, no uppercase emphasis, no "replicat*", no HF board or leaderboard comparison, and no "not a leaderboard" (a negation in a title reads as editorializing; it belongs in the first line of the body). The examples above are constraint checks, not copy.
Outline delta: CORRECTS OL-21 (both audit title options).
Limitations: The live form was not tested (it requires a login and would be an external act).

### F3 — Show HN is for something people can try; the dated write-up is "reading material", so the Show HN URL is the repository
Claim: Show HN's own page puts "blog posts … and other reading material" off topic for Show HN and asks that the thing be easy to try without barriers; the post's URL is therefore the repository (offline quickstart, no key), and the write-up is linked from the body and from the X thread, not submitted as the Show HN.
Status: VERIFIED
Evidence kind: source inspection (web)
Evidence: showhn.html: "Show HN is for something you've made that other people can play with"; "Off topic: blog posts, sign-up pages, newsletters, lists, and other reading material. Those can't be tried out, so can't be Show HNs. Make a regular submission instead."; "Please make it easy for users to try your thing out, ideally without barriers such as signups or emails."; newsguidelines.html "Please don't use HN primarily for promotion." C3 F5 (the offline JSON-RPC quickstart completes from a code-only clone) and F6 (the release route needs v0.2.0's sibling discovery).
Retrieved: 2026-11-29T21:36Z
Implication for the spec: The write-up's launch role is the canonical long-form record (F13), dated at GATE-LAUNCH, linked from the HN body and the final X post; a separate HN submission of the write-up is an operator choice for later, never on launch day alongside the Show HN (one story per launch, no duplication). The README's "Try it" must work for an HN reader before posting: the release-binary path after v0.2.0 (D2) and the source path with its measured time range (F8).
Outline delta: EXTENDS OL-21 (write-up role); CONFIRMS OL-17/OL-18 as launch prerequisites.
Limitations: None material.

### F4 — X counts 280 weighted characters with URLs at 23 and media at 0; the registered sentences are too long, so short registered variants are needed
Claim: An X post holds 280 weighted characters, every URL counts 23, attached media counts 0, and some Unicode counts 2; B2's P2 headline sentence is 341 characters and its P4-C confirmatory sentence 271, so neither fits a post with a link and a caveat, and free paraphrase is forbidden (B2 REQ-LB-130, C3 REQ-LC-258).
Status: VERIFIED (counting rules; sentence lengths); the per-code-point weights beyond the documented classes are UNVERIFIED here
Evidence kind: source inspection (web) + recorded execution
Evidence: `https://docs.x.com/fundamentals/counting-characters`: "Posts on X can contain up to **280 characters**"; "All URLs are wrapped with `t.co` shortener and count as **23 characters**"; "Media (via official clients) counts as 0 characters"; "Other Unicode | 2 (default)"; it points to the twitter-text config file for the exact ranges. Scratch `len()` (21:44Z) of B2 F16's rendered P2 headline = 341 and of its P4-C confirmatory sentence = 271.
Retrieved: 2026-11-29T21:38Z (X page); 21:44Z (counts)
Implication for the spec: (1) B2's registry gains registered `@short` variants of the launch sentences (K1 P2 headline, K5 P4-C headline, the cost detail, the external-reference sentence), each ≤ 230 weighted characters so a link and a caveat fit, lexicon-linted and pinned by goldens like every template; the kit quotes either the full or the short registered form verbatim. (2) The audit's X leg implements the weighted count in stdlib from the twitter-text config table, read and cited at ticket time (no dependency); U+2212 (the minus B2 prescribes) may weigh 2 and is counted, not substituted.
Outline delta: EXTENDS OL-21, OL-12 (registry variants).
Limitations: The exact range table was not read in this row; the X alt-text length limit was not read either and is recorded as a ticket-time check.

### F5 — The approved claim table for launch copy: every result statement the kit may carry, its CL source, its form, and when it becomes stateable
Claim: After A1, B2, B3, C3 and A3's corrections, the kit can carry thirteen statements K1–K13; ten are stateable from today's publication pins (K9 names its control "the baseline" until GATE-LP1 pins the levels record), and three — HF figures, gap causes and spend by round — only after GATE-LP1 pins their records; no program spend total is stateable except as the rollup's range.
Status: VERIFIED (each row's source and constraint read in the cited notes); the table itself is a design consolidation
Evidence kind: source inspection + design proposal
Evidence: A1 register CL-01…CL-19 and do-not-claim list (43 §Launch claims register); B2 F2 ("no difference" is `site_banned`; "tie"/"same accuracy" pass today's lists), F3 (strict REQ-XF-021 precision → whole points), F5 (P2 interval has no `level_ppm`, so no "95%" for P2), REQ-LB-137; B3 F6/F21 ("every call receipted" and "did not replicate" unsafe; "winner" banned); C3 F9/REQ-LC-257 ("winner's curse" avoided); A2 F9/REQ-LA-107 (no "diverges from HF"); A3 REQ-LA-208/209/212/226 (descriptive gap wording; no "900 s cap", "slow serving", "explains the gap"); E1 REQ-LE-002 (`hf_` fixture framing); B4 F15 (what renders before and after GATE-LP1); `scripts/claims-lexicon.json` lists read 21:41Z.

| K | statement (approved form; numerals as the site renders them under B2 OQ-2(a)) | CL | stateable | mandatory adjacent caveat (short) |
|---|---|---|---|---|
| K1 | What it is: a Rust runtime and lab where the harness is a typed, swappable variable; runs are recorded and verifiable; "not a leaderboard" | CL-01 basis | now | "internal records, not outside-verified" when any result follows |
| K2 | P2 setup: mini-swe-agent 2.4.6, Pi 0.52.3, Claude Code 2.1.50 on glm-5.3-flash via Ollama Cloud (effort high), 10 held-out Terminal-Bench 2.1 tasks, 5 attempts each | CL-03 | now | "these 10 tasks" — never "TB 2.1 accuracy" |
| K3 | P2 rates 58% / 62% / 60% (finite-manifest intervals 47–65%, 50–67%, 49–65%) — no "95%" | CL-04 | now | "small first pass" |
| K4 | "The pre-registered Holm test separated neither Pi nor Claude Code from mini-swe-agent (adjusted p = 1 for both); planned with near-zero power, so this does not show they perform alike" | CL-05 | now | the power clause itself |
| K5 | Same harness trio and model as part of the HF Harness Leaderboard, on 10 of the same tasks; not a re-run of the board | CL-18 | now | "different serving setup, network, attempts and versions" |
| K6 | HF matched-task figures (from `hh-external-reference/1` only) | CL-19 | after GATE-LP1 | "external reference — different serving setup, 3 attempts, HF's harness versions; not an HH measurement" (REQ-LA-110) |
| K7 | Ranked candidate causes of the lower absolute level (agent network restriction; a Pi crash scored as fail; small-sample noise; …) | A3 `hh-gap-analysis/1` | after GATE-LP1 | "descriptive; not causal" (REQ-LA-208); diagnostic `pending{operator_spend_gate}` unless GATE-LP2 |
| K8 | Exploration +4.5 points for low effort, selected from the same data and expected to be optimistic | CL-12 | now | "exploratory" |
| K9 | Held-out (37 tasks, 370 trials, pre-registered): not confirmed; 47% vs 46%, −1 point (95% credible −7 to +6) | CL-13 | now | "not confirmed"; baseline named per REQ-LA-009 after GATE-LP1 pins levels-gen3, "the baseline" until then |
| K10 | Amended completion, labelled post-hoc; the original record is unchanged | CL-14 | now | — (it is the caveat) |
| K11 | Low effort used about 40% less recorded model spend per attempt ($0.057 vs $0.034); descriptive; does not show accuracy was unchanged | CL-15 | now | "descriptive" |
| K12 | Pi and Claude Code cost: not metered (never "$0") | CL-09 | now | — |
| K13 | Spend by round with its basis column and a range total | CL-17 | after GATE-LP1 (`spend` unit) | "compute is a rate-card estimate" |

Not stateable in any kit surface: rankings or "best"; "tie(d)", "equivalent", "no difference", "same accuracy", "no worse", "as accurate"; "confirmed −0.5"; "winner" or "winner's curse"; "replicat*" for the HF relation; "every call receipted"; HIR verdict-level parity; "$0" for Pi/CC; "$68.83" as a round total; "diverges from HF"; "900 s verifier cap"/"rc −15 timeouts" as causes; "slow serving"; any unpinned record (R7.9 refold until pinned, F19 cross-window counts); `live-executed`, `staging-verified`, production-ready; served-model identity beyond the catalog name; describing the `hf_` event as a credential exposure.
Retrieved: 2026-11-29T21:31Z–21:45Z (notes and lexicon read)
Implication for the spec: The kit's claim table is generated from the committed machine-readable claims register (F6), not hand-maintained; the brief §5 claim list is superseded in three places — "no difference detected (Holm)" (site-banned), "didn't change accuracy detectably" (a no-worse reading REQ-XD-224 forbids; the allowed form is K11's "does not show accuracy was unchanged") and the one-decimal forms "47.0% vs 46.5%" (B2 F3 strict precision; operator OQ-2).
Outline delta: CORRECTS OL-23 (brief §5 claim wording); CONFIRMS OL-21 "claims only from the A1 register; the gap stated up front".
Limitations: Numerals depend on B2 OQ-2 (precision) and A1 OQ-1/B2 OQ-1 (wording); if the operator chooses one-decimal plain sentences, every K row re-renders from the registry — the kit carries no literal of its own.

### F6 — Claims-traceability audit: a stdlib checker that resolves every numeral on every public surface to a recomputed packet value, prototyped in scratch
Claim: A stdlib tool can extract result numerals from paragraph-normalized Markdown, bind each to a claim id, recompute the claim's rendered values from the pinned packets and fail on any mismatch; the scratch prototype resolved all 18 result numerals of C3's README draft and caught two seeded edits, and showed that line-based extraction silently misses soft-wrapped numerals and that global matching is ambiguous without per-sentence binding.
Status: PARTIALLY VERIFIED (prototype executed; the full tool is a design proposal)
Evidence kind: recorded execution (scratch) + design proposal
Evidence: `/tmp/hh-E2/trace_proto.py` (sha256 `4221e697…60b5`), run 2026-11-29T21:41Z over `/tmp/hh-C3/README.draft.md` (C3's prototype README) against the committed `2026-11-20-fp-w4x-results-p2-fp-frozen.json` and `2026-11-28-fp-p4c-confirmation-completion.json`, with integer-exact half-up rounding: line mode → `numerals=16 resolved=16`; paragraph-normalized → `numerals=18 resolved=18 untraced=0` (the two wrapped numerals line mode missed); mutation (`62%`→`62.0%`, `$0.034`→`$0.03`) → `numerals=18 resolved=16 untraced=2`, both reported `UNTRACED`. Ambiguity observed in the value set: "40%" is both P2 pass^5 (mini, Pi) and the P4-C cost change; "5 attempts" is both P2 and P4-C. Existing machinery to reuse, read at `844f199d`: `scripts/claims-lexicon.json` (`banned` 15, `record_banned` 7, `site_banned` incl. "winner", "no difference", "statistically tied", `{phrase: "leader", not_preceded_by: "observed-"}`, `conditional`); `scripts/site/hhsite/derive.py` `DERIVATIONS` and `audit_source`; `scripts/site/hhsite/packets.py`; publication records under `docs/results/publication/`. C3 F9: README prose and new pages are outside every lexicon scan today; C3's proposed `check-reader-docs.sh` `numbers` leg confines numerals to generated blocks but does not resolve them; check-site's provenance leg covers only the site.
Retrieved: 2026-11-29T21:41Z
Implication for the spec (tool design, `scripts/check-claims-trace.sh [--head] [--surface <path>…] [--render <path>]`, logic in `scripts/claims/trace.py`, stdlib only):
1. **Register.** A committed `scripts/claims/register.json` (`hh-claims-register/1`, A1 REQ-LA-018) holds each CL row: `may_state` (Y / Y-label / N), its stateability condition (publication unit and record that must pin it), the registry template ids it maps to, each value source `{path, sha256, json_pointer, derivation_id}`, the short caveat phrase, the surfaces where it may appear; plus `NR-*` rows for non-result facts (crate count, line census, clone sizes, build-time ranges, release assets), each citing a committed dated record. It references B2's sentence registry; it never duplicates template text (CC1).
2. **Surfaces.** README.md; C3's reader set; the write-up; every file under the kit directory; operator-authored post texts passed with `--surface`; the public-profile site built at the commit (`build.py --out <tmp> --profile public`, visible text and SVG text); the dataset card; the GitHub description text (D2 GH-2).
3. **Extraction.** Paragraph-normalized text (soft-wrapped lines joined, Markdown links and emphasis reduced to text, fenced code excluded unless declared); a numeral grammar (percent, "points"/"pp", `$` amounts, ranges and "a to b", p-values, "k = n", counts with units such as tasks/attempts/trials/harnesses/crates/lines/MB/minutes/seconds, multiplicative "×"); an exclusion grammar (versions `\d+\.\d+\.\d+`, ID families REQ-/ADR-/GATE-/DF-/BL-/HUMAN-, ticket ids, ISO dates, commit shas, port numbers). One tokenizer module serves this tool and C3's `numbers` leg.
4. **Binding.** In non-generated Markdown surfaces every claim-bearing sentence ends with a marker `<!-- cl:CL-nn[,NR-nn…] -->`; generated blocks bind through their `data-tpl`/`result:<id>` markers; `--render` strips markers and prints the paste-ready plain text with character and weighted counts. A numeral resolves only against the values of the claims bound to its sentence.
5. **Recompute.** Values are recomputed from the packets with the registered integer-exact derivations (B2 REQ-LB-104) — never a second formatter — and the packet's sha256 must equal a 64-hex pin in a head publication record (REQ-LA-011, REQ-LA-013).
6. **Legs.** `untraced`, `recompute`, `may-state`, `unpinned`, `caveat` (the bound claim's short caveat present in the same paragraph or post), `external-label` (REQ-XC-014 proximity, as check-site leg 7: an HF figure within 200 characters of the fixed label), `lexicon` (the union in F7), `quote` (result statements equal a registered full or short form byte-for-byte), `length` (HN title ≤ 80; HN body ≤ 300 words; X ≤ 280 weighted), `marker` (orphan or unknown ids), `drift` (generated README/docs blocks equal site-data).
7. **Record.** `docs/build/reports/launch/<D>-claims-trace-<sha8>.json` (`hh-claims-trace/1`): commit, each surface's path and sha256, one row per numeral (surface, paragraph, token, bound ids, source pointer, packet sha, derivation, verdict), per-leg counts, verdict `pass | fail{<legs>}`.
8. **Self-test.** `scripts/ci/test-check-claims-trace.sh` with at least one mutation per leg (e.g. `62%`→`62.0%`; `$0.034`→`$0.03`; insert "tied"; HF figure without its label; cite CL-16 before its pin; an 81-character title; a 281-weighted-character post; "95%" on a P2 interval; "winner's curse"; "replicate the HF board"; a marker naming CL-99), each asserting its leg by name; a CI step marked `# ci-mode: both — reads committed docs/launch, docs/results and README`.
Outline delta: EXTENDS OL-22 ("claims audit") and OL-23 (register made machine-checkable); CONFIRMS A1 REQ-LA-001/018 feasibility.
Limitations: The prototype used a hand-built value table for two packets and a simple regex; recall against free prose written later is unknown, so review stays the backstop; the site surface is covered more strongly by check-site's provenance leg, which the audit calls rather than re-implements.

### F7 — The kit needs the strictest lexicon of any surface, applied with sentence scope
Claim: The launch posts are the most-read surface, so the kit should apply the union of `banned`, `record_banned`, `site_banned`, C3's proposed `docs_banned`, the A3/A2/E1 phrase bans and B2's `plain_banned` — the last only to claim-bearing sentences, because its ordinary-prose words ("better", "best", "worse") would otherwise block normal writing.
Status: VERIFIED (lists and collisions read); the scoping is a proposal
Evidence kind: source inspection
Evidence: `claims-lexicon.json` (read 21:41Z); B2 F9 `plain_banned` ("tie", "ties", "same accuracy", "as accurate", "no worse", "equally good", "equally well", "as good as", "better", "worse", "best", "beats", "outperform", "replicat", "diverge"; external kind "significant", "different from", "gap is"); C3 F9 (collisions: "winner" catches "winner's curse"; "replicat" collides with CONTRIBUTING's pinned "Scientific replication"; "better/worse/best" catch ordinary prose); A3 REQ-LA-209/212/226; A2 REQ-LA-107; E1 REQ-LE-002; B3 F21 ("every call receipted").
Retrieved: 2026-11-29T21:41Z
Implication for the spec: Kit lexicon = whole-text union of `banned`, `record_banned`, `site_banned`, `docs_banned` and a kit list ("winner's curse", "every call receipted", "replicat*" within 200 characters of "HF"/"Hugging Face"/"leaderboard", "matches HF", "explains the gap", "closes the gap", "HH would score", "diverges from", "900 s cap", "slow serving", "Ollama latency", "leaked"/"exposed" within 200 characters of `hf_`, "SOTA", "first-ever"); `plain_banned` applies to sentences carrying a `cl:` marker. "Leaderboard" stays legal (word-bounded `leader` does not match it).
Outline delta: EXTENDS OL-12, OL-21.
Limitations: The kit list is curated; additions need the same mutation discipline as the site lists.

### F8 — Clean-clone timing pilot on macOS and Linux: every path completed; build time is dominated by host load, so the protocol needs repeated samples and recorded load
Claim: From anonymous GitHub clones at `844f199d`, the README's offline quickstart (build CLI + kernel, `hh doctor`, scripted run) completed on macOS arm64 and in a Linux arm64 container in 63–143 s end to end, with builds of 41–120 s under a host load of about 15–29 on 12 cores; CI's Linux leg runs the same block in 63 s; earlier samples range to 10 min 37 s, so a single number is not publishable.
Status: VERIFIED (recorded execution, single samples per cell)
Evidence kind: recorded execution (scratch) + source inspection (CI run read)
Evidence: Scripts `/tmp/hh-E2/clone-timing.sh` (macOS; sha256 `5d5431a3…63ceb7`) and `/tmp/hh-E2/linux-timing.sh` (container; `fd72c68e…decc0`): fresh `CARGO_HOME` (macOS) or a fresh container (Linux) so the crate registry is cold, a fresh target directory, the README's four JSON-RPC requests verbatim, asserted outputs `"connectivity":"ok"`, `"class":"lifecycle.run.finished"`, `"stop_reason":{"kind":"completed"}` (all four runs `rc=0`). Host: Apple M3 Pro, 12 cores, macOS (Darwin 23.4.0), rustc 1.94.0 preinstalled; container: Docker 29.1.3 on the same host, image `rust:1.94` (digest `sha256:652612f0…b165c`), Linux aarch64, 12 vCPU, 15 GB, `rust-toolchain.toml` resolved to 1.94.1 on first use.

| cell (start UTC) | clone | `.git` / tree | toolchain | build (cargo "Finished") | run | total | host load (1-min) before → after |
|---|---|---|---|---|---|---|---|
| macOS code-only (21:34:27Z) | 22.2 s | 25 M / 95 M incl. `.git` | preinstalled | 88.9 s (1m 28s) | 4.0 s | 115.0 s | 15.5 → 15.4 |
| macOS full (21:40:17Z) | 35.8 s | 243 M / 794 M incl. `.git` | preinstalled | 105.1 s (1m 44s) | 1.6 s | 142.5 s | 19.4 → 28.6 |
| Linux container code-only (21:37:36Z) | 3.9 s | 24 M / 72 M excl. `.git` | 13.4 s | 120.4 s (2m 00s) | 0.4 s | 138.2 s | host ≈ 15–19 |
| Linux container full (21:42:40Z) | 11.9 s | 243 M / 564 M excl. `.git` | 8.2 s | 40.7 s (40.67s) | 2.4 s | 63.1 s | host ≈ 19–28 |

Code-only = `git clone --filter=blob:none --sparse` then `git sparse-checkout set --no-cone '/*' '!/docs/build/'` (E1 F15, C3 F5). CI: `gh run view 46295451937` (push of `844f199d`, read 21:33Z): ubuntu-latest "Quickstart (clean clone, verbatim)" 18:50:27Z → 18:51:30Z (63 s; a local clone of the checkout, warm registry from the Build step, fresh target in the clone); the macOS leg does not run it (`.github/workflows/ci.yml:287` `matrix.os == 'ubuntu-latest'`). Other recorded samples: C3 F5 build 42.28 s (lightly loaded), audit 7 min 28 s, D1 F8 10 min 37 s (load 41–52); E1 F15 clones 20.5 s full, 2.4 s + 7.0 s code-only.
Retrieved: 2026-11-29T21:33Z (CI read); runs 21:34:27Z–21:43:43Z (logs `/tmp/hh-E2/{mac-code,mac-full,linux-code,linux-full}.log`)
Implication for the spec: (1) The acceptance protocol (REQ-LE-127) runs three samples per cell, records host load, toolchain time separately, and reports median and range. (2) Linux needs no spend: a local container on the operator's machine (arm64) plus the CI ubuntu-latest quickstart step's recorded duration (x86_64) already cover it; a workflow dispatch would be an external act and is not required. (3) The README and getting-started state a range that brackets the recorded medians and cite the record, never "5 minutes" for the source path; the 5-minute promise belongs to the release-binary path and is stated only if its measured maximum is ≤ 5 min on both platforms. (4) The container used the host's own CPUs, so "Linux" and "macOS" samples taken concurrently interfere; the protocol runs cells sequentially.
Outline delta: CONFIRMS OL-22 (clean-clone timing executable at $0); CORRECTS the audit's single "7 min 28 s" figure as a launch number (it is one loaded sample).
Limitations: One sample per cell, a loaded shared host, arm64 only for the local Linux leg; the release-binary path could not be timed (v0.2.0 does not exist; v0.1.0 cannot reach its kernel, C3 F6); the macOS `du` figure includes `.git` (BSD `du` lacks `--exclude`).

### F9 — The cold-reader test: C3's protocol is adoptable as written; it needs validity rules, a numeric check on the answers and an escalation rule
Claim: C3 §D7.1 already fixes the reader, budget, eleven questions with keys, must-not list, blind grader and pass rule (three sessions; all five critical correct; ≥ 4 of 6 others; no must-not); launch acceptance adds what makes a run valid, how partial answers count, how numbers in answers are checked, and what happens after repeated failure.
Status: VERIFIED (C3 protocol read); additions are proposals
Evidence kind: source inspection + design proposal
Evidence: C3 §D7.1 (reader: fresh context, no repository access, no search, only `https://github.com/SteveVitali/HarnessHarness` rendered pages and `https://stevevitali.github.io/HarnessHarness/`; ≤ 8 fetches and ≈ 6,000 words; questions 1–5 critical; must-not list; second fresh-context grader; record `docs/build/reports/<date>-cold-reader.json`), §D7.2 (optional human reader, `human-completed`), §D7.3 (operator checklist); brief §3 W9-2 ("Iterate until it answers correctly").
Retrieved: 2026-11-29T21:35Z
Implication for the spec: Thresholds (pre-registered, quoted in GATE-LAUNCH): **pass = 3 of 3 valid sessions, each with 5/5 critical answers graded "correct" (a "partial" on a critical question is a failure), ≥ 4/6 non-critical "correct", and 0 must-not violations.** Validity: a session that exceeds the budget, fetches a URL outside the two origins, or has repository/search access is void and re-run, never counted. Numbers: every numeral in an answer is passed through the claims-trace tokenizer and must appear on a page the session fetched (must-not "reports a number that is not on the README or site" becomes mechanical). Records name the reader and grader harness and model and confirm that no context was reused. A failure produces a docs or site fix and a re-run with three new sessions; after three failed rounds the readout escalates to the operator with the transcripts — thresholds never change. Preconditions: GATE-LP1 merged and its deploy verified, the README merged, the release published (question 4 depends on it). Any later change to the README first screen or the site home re-opens the item. The sessions run as the build harness's own subagents; a paid API call for them would be spend and needs the operator (OQ-E2-8).
Outline delta: CONFIRMS OL-22 (cold-reader test); EXTENDS it with validity and escalation rules.
Limitations: Agent readers are a proxy for HN readers; the optional human reader is the only human evidence.

### F10 — The full checker battery: what exists at the baseline and what the launch notes add
Claim: The launch battery is the union of the root and docs AGENTS lists, the CI-only checks, and the checkers the launch notes add; at `844f199d` every existing command named below exists, and seven named checkers are still proposals.
Status: VERIFIED (existence by listing `scripts/`, `scripts/ci/`, `docs/build/tools/` and the agent-skills scripts at 21:33Z); the additions are proposals of the cited notes
Evidence kind: source inspection
Evidence: `ls scripts/*.sh scripts/ci/ docs/build/tools/` (21:33Z); `~/agent-skills/skills/*/scripts/` at `a135161a` (`check-build-memory.sh`, `check-agent-docs-freshness.sh`, `check-repo-docs-freshness.sh`, `check-backlog.sh`); root AGENTS.md "Build & Test"; docs/AGENTS.md "Build & Test"; `.github/workflows/ci.yml` (gitleaks, cargo-deny, matrix build/test/fmt/drift, quickstart).

| group | commands (each with rc and pass/fail/skip counts in the battery record) | state at baseline |
|---|---|---|
| Rust | `cargo build --workspace --all-targets`; `cargo test --workspace`; `cargo fmt --all --check`; `cargo clippy -p <each touched package> -- -D warnings` | exist |
| Contracts | `bash scripts/check-drift.sh`; `bash scripts/check-removability.sh` (then `cargo build -p hharness-helper`, gotcha 9) | exist |
| Build memory | `bash scripts/check-bm-tools.sh`; `bash scripts/deferrals-open.sh`; `bash docs/build/tools/check-supplement-guard.sh`; `bash "$AGENT_SKILLS_ROOT/skills/build-memory/scripts/check-build-memory.sh" .`; `bash "$AGENT_SKILLS_ROOT/skills/reconcile-build/scripts/check-backlog.sh"` (per MAINTAINING) | exist |
| Docs (each working tree and `--head`) | `check-living-docs.sh`; `check-position.sh`; `check-examples.sh`; `check-trace.sh`; `check-contributing.sh`; `check-quickstart.sh` (committed HEAD); `run-examples.sh`; `check-live-evidence.sh`; `gen-revisit-triggers.sh --check`; `gen-third-party-notices.sh --check` | exist |
| Site | `check-site.sh --profile internal` and `--profile public` (+ `--head`); `check-publication.sh`; `python3 scripts/site/build.py --check`; `scripts/ci/test-check-site.sh` | exist |
| CI and self-tests | `scripts/ci/check-ci-gating.sh .github/workflows/ci.yml`; every `scripts/ci/test-check-*.sh` | exist |
| Release | `check-publish-metadata.sh`; `publish-order.sh --check-only`; `check-docsrs.sh`; `check-licenses.sh` | exist (D2 extends `publish-order.sh`) |
| Security | `gitleaks git --redact --log-opts=--all -c .gitleaks.toml` on a `--mirror` clone (E1 REQ-LE-003); `hh-secret-scan scan` over new records | exist |
| Added by launch notes | `check-reader-docs.sh` (C3), `check-relocations.sh` (C2), `check-changelog.sh` (D2), `scripts/site/verify-deploy.py` and `dataset-scan.py --check` (B4), `check-claims-trace.sh` (this note), `check-agent-docs-freshness.sh` → 0 issues (C3 D8) | proposed |

Retrieved: 2026-11-29T21:33Z
Implication for the spec: The battery runs once at the launch commit (after the last merge that touches code, docs, site or kit) and its transcript is a committed record; a failing command blocks; an unavailable prerequisite is recorded `skipped(<reason>)` and is never a pass (AGENTS.md); the CI run on the launch commit (both matrix legs, gitleaks, cargo-deny) is cited by run id.
Outline delta: CONFIRMS OL-22 ("full checker suite").
Limitations: Wall-clock of `cargo test --workspace` at 0.2.0 is unmeasured (D2 F21).

### F11 — Deployed-site verification composes three existing designs; a performance score is optional
Claim: B4's `verify-deploy.py` (byte equality of the deployed tree with a public build at the merge commit), B3's S-8 screenshot and DOM probe protocol with its rubric, and B3's metadata leg together verify the deployed site; a Lighthouse-style score would add a tool the repository does not use and is not needed as a threshold.
Status: VERIFIED (B4 F8 executed the equality check at `844f199d`: 84 files, 0 differences, tree sha256 `4ee43843…edca`); composition is a proposal
Evidence kind: source inspection (of recorded executions) + design proposal
Evidence: B4 F8/F18/REQ-LB-336 (`hh-site-deploy-verify/1`, verdict `verified | refused{deploy_mismatch:<n>} | inconclusive{pages_unreachable}`); B3 F19 (criteria A1–A12 at 390/768/1440 × themes × disclosure states; rubric "every HH dimension ≥ the HF baseline and = 2 on the last five"), F18 (meta leg; numberless OG image); brief §3 W9-5.
Retrieved: 2026-11-29T21:36Z
Implication for the spec: GATE-LAUNCH requires a `verified` deploy record whose commit is the last commit that changed the site inputs or generator at or before the launch commit, a passing S-8 run against that deployment, and the social-preview act (D2 GH-5) read back `usesCustomOpenGraphImage: true` or waived. Lighthouse is an optional operator check, never a threshold.
Outline delta: CONFIRMS OL-22 ("deployed-site review").
Limitations: B3 F19's CSP-console capture (A10) is unexecuted.

### F12 — Security and legal pre-flight at launch: E1 settled the substance; five acts must happen at or near the launch commit
Claim: E1 found nothing that blocks the launch (token residual is a TB 2.1 fixture; full-history gitleaks clean at `844f199d`; no terms clause against publishing), but its dispositions only hold for the launch if the LEDGER correction lands, the mirror scan is re-run at the launch commit, the Claude Code disclosure renders, the TB 2.1 attribution is generated and the terms record is fresh; private vulnerability reporting is already on.
Status: VERIFIED (E1 findings read; PVR read)
Evidence kind: source inspection + GitHub API read
Evidence: E1 Answer and REQ-LE-001…018; `gh api repos/SteveVitali/HarnessHarness/private-vulnerability-reporting` → `{"enabled":true}` (21:34:46Z); `SECURITY.md` "Acknowledge: within 7 days … Triage and severity: within 30 days"; `CODEOWNERS` `* @SteveVitali`; E1 OQ-E1-2 (Claude Code authentication-method clause interpretation), OQ-E1-3 (secret scanning), OQ-E1-5 (REQ-XH-105 vs public `raw_receipts`).
Retrieved: 2026-11-29T21:34Z–21:45Z
Implication for the spec: GATE-LAUNCH security items: REQ-LE-001 dated note landed; REQ-LE-003 mirror scan at the launch commit `rc 0` (re-run if any commit follows); `hh-secret-scan` clean over every new record; REQ-LE-008 disclosure present on About/Method whenever a Claude Code result renders; REQ-LE-010 no vendor logo on site, OG image, README or kit images; REQ-LE-011 attribution generated; REQ-LE-012 dataset card uploaded with `cardData.license` non-null (or waived with B4's consequence); REQ-LE-017 terms record re-read within 14 days before posting; OQ-E1-3's settings decision recorded. Kit answer notes carry REQ-LE-002's framing and REQ-LE-008's disclosure.
Outline delta: CONFIRMS OL-20 completion criteria at launch time.
Limitations: Legal reading is E1's, not legal advice; OQ-E1-2 stays an operator interpretation.

### F13 — Release verification and the write-up's launch role are fixed by D2 and C3; GATE-LAUNCH re-reads them at the gate
Claim: D2 defines the release record (tag proof, checksums, crate table, "what this does not claim") on the 2026-10-28 launch-record pattern, and C3 defines the write-up (dated at GATE-LAUNCH, living until the gate, historical after); the gate re-verifies the release by fresh reads and treats the write-up as the long-form source the posts link.
Status: VERIFIED (sources read)
Evidence kind: source inspection
Evidence: D2 F21 rows 6–8 (R8-BUMP, HUMAN-L(rel): tag → assets → crates → un-draft; R8-REL-RECORD); `docs/build/reports/2026-10-28-launch-record.md` (tag peeled commit = merged-main SHA with green run; assets and `SHA256SUMS` verbatim); C3 §D3.7, REQ-LC-230, OQ-C3-6.
Retrieved: 2026-11-29T21:36Z
Implication for the spec: GATE-LAUNCH release items: the release record exists; `v0.2.0^{}` equals a merged-main SHA whose required checks are green; the release is published (not draft); `SHA256SUMS` re-downloaded and verified at acceptance time; archive smoke on macOS and Linux (`hh --help` exits 0 without a kernel, `hh doctor` finds the sibling kernel — D2 F1/F4); crates.io shows 0.2.0 for the publish set from an API read, or the waived state is recorded and README/status say so. The write-up is linked by the HN body and the final X post; corrections after the gate are dated addenda.
Outline delta: CONFIRMS OL-18, OL-21.
Limitations: The 0.2.0 archive layout and the crates count are D2's to finalize.

### F14 — GATE-LAUNCH: one readout, pre-registered criteria, and a fixed split between blocking items and operator-waivable items
Claim: The launch gate can be expressed as sixteen criteria in the existing readout template, each citing a committed record; twelve are blocking because they protect honesty, safety or the reader path, four are operator-waivable with a verbatim reason (plus two waivable sub-items), and nothing waived is reported as passed.
Status: UNVERIFIED (design proposal)
Evidence kind: design proposal resting on the template and prior gates
Evidence: `docs/build/readouts/_TEMPLATE.md` (single mutable `Status:` line; criterion verbatim; evidence per item with `date -u`; agent-drafted block with sha256; operator signature appended; "an agent must not sign or assume silence is approval"); GATE-G39 readout shape; D2 F20 (per-act confirmations); B4 REQ-LB-343 (records table, verbatim decision with `verbatim_sha256`).

Proposed criterion text (to be quoted verbatim by the gate's ticket contract):

> "GATE-LAUNCH passes when, at a single launch commit on `main`: (L-1) GATE-LP1 is PASSED, its records are merged, and an `hh-site-deploy-verify/1` record for the last site-changing commit reads `verified`; (L-2) the v0.2.0 release record exists, the tag's peeled commit is a merged-main SHA with green required checks, the release is published, `SHA256SUMS` verifies on fresh download, and the archive smoke passes on macOS and Linux; (L-3) the reader documentation tickets are merged and `check-reader-docs.sh` passes in both modes; (L-4) an `hh-claims-trace/1` record at the launch commit reads `pass` over README, the reader set, the write-up, the kit and the public build, with zero untraced numerals; (L-5) the cold-reader record reads pass: 3 of 3 valid sessions, each 5/5 critical correct, at least 4/6 others correct, 0 must-not violations; (L-6) the clean-clone timing record shows every documented path completing on macOS and Linux with three samples per cell, and the published ranges bracket the recorded medians; (L-7) the checker battery record shows every command passing, with any skip carrying a recorded reason; (L-8) the security items pass: the dated `hf_` correction landed, the mirror full-history gitleaks scan at the launch commit exits 0, new records scan clean, the Claude Code disclosure renders, no vendor logo appears, the TB 2.1 attribution is generated; (L-9) CI on the launch commit is green on every required job; (L-10) the human review checklist (C3 §D7.3) is completed; (L-11) the kit files are frozen by sha256 in the readout and every operator-authored post text has passed the claims trace; (L-12) the open deferral rows are listed with dispositions and none is marked as blocking a launch claim; (L-13) the GitHub settings acts are done or declined per act; (L-14) the courtesy note is sent or declined; (L-15) the GAP-DX1 state is rendered truthfully — `pending{operator_spend_gate}`, or GATE-LP2 PASSED with a verified deploy; (L-16) the dataset card is uploaded with a licence key, or declined with its consequence recorded. Items L-1 to L-9, L-11, L-12 (for a row that blocks a stated claim) and L-15 are blocking. Items L-10, L-13, L-14 and L-16, the crates sub-item of L-2 and a non-critical shortfall in L-5 may be waived only by the operator's verbatim words, which are recorded; a waived item stays listed with its state and is never reported as passed. The readout also carries the do-not-claim list verbatim, the residual risks, and the launch freeze terms."

| item | evidence the readout cites | class |
|---|---|---|
| L-1 publication + deploy | `GATE-LP1.md` (PASSED), five records, `docs/build/reports/site/<D>-deploy-verify-<sha8>.json` | blocking |
| L-2 release | R8-REL-RECORD, fresh `gh release view`/download transcript, archive smoke transcript | blocking (crates sub-item waivable; README/status must then say so) |
| L-3 reader docs | merged ticket list; `check-reader-docs.sh` + `--head` transcript | blocking |
| L-4 claims trace | `hh-claims-trace/1` record | blocking |
| L-5 cold reader | cold-reader record | blocking for critical questions and must-not; a non-critical shortfall may be waived |
| L-6 timing | timing record | blocking (paths complete); numbers are measurements, not thresholds |
| L-7 battery | battery transcript record | blocking |
| L-8 security | E1 records, mirror-scan summary, site legs | blocking |
| L-9 CI | run ids | blocking |
| L-10 human checklist | signed checklist in the readout | waivable (recommended not) |
| L-11 kit frozen + operator texts audited | kit sha256 table; trace rows for operator texts | blocking for the audit; the freeze itself is mechanical |
| L-12 deferrals | `deferrals-open.sh` output and dispositions | blocking if a row blocks a stated claim; otherwise listed |
| L-13 GitHub settings | HUMAN-L(gh) execution log | waivable per act |
| L-14 courtesy note | operator's note of the send (date, channel; no content beyond the kit file) | waivable |
| L-15 GAP-DX1 state | site absent block or GATE-LP2 + VD-2 | blocking (truthful state, not the run) |
| L-16 dataset card | HUMAN-L(ds) log, dataset API read | waivable with B4's consequence |

Retrieved: n/a (proposal)
Implication for the spec: H1 allocates the readout id (`GATE-LAUNCH` or `GATE-L<n>`, not a prefix of another gate id — B4 REQ-LB-313), places it as the last Round-8 manifest gate, and makes the posting window open only after its `Status: PASSED`.
Outline delta: EXTENDS OL-22 ("GATE-LAUNCH readout") with pre-registered thresholds; CONFIRMS OL-24 (operator signs; agent never signs).
Limitations: The split between blocking and waivable is a recommendation (OQ-E2-9); L-12 depends on what is open at the time.

### F15 — Sequencing: GATE-LP1, the release and the docs gate the launch; GAP-DX1 should not, and a launch freeze protects the discussion window
Claim: Every launch statement that mentions HF figures, the gap causes, the full P4-C baseline name or spend depends on GATE-LP1, and the "try it" path depends on v0.2.0, so both precede GATE-LAUNCH; GAP-DX1 (GATE-LP2) is not needed for an honest launch, its preparation adds an ADR, two to four build tickets, a spend gate and five HUMAN rows, and running it during the launch window would change published numbers mid-discussion.
Status: PARTIALLY VERIFIED (dependencies read in A3, B4, C3, D2; the recommendation is a judgment)
Evidence kind: source inspection + inference
Evidence: B4 F15 (stage 0 → DS-0/DS-1 → GATE-LP1 five records → merge → VD-1; GATE-LP2 conditional; "if it is approved after launch, batch 2 is a post-launch gate"), OQ-B4-9 ("Launch after batch 1"); A3 F14 (X1–X7; X1 needs an ADR before the spend gate), F15 (GATE-DX1 + five HUMAN rows), OQ-A3-7 ("Launch with the $0 record; the panel shows `pending{operator_spend_gate}`"), REQ-LA-230; A3 F10 (the $0 record already attributes most of the P4-C gap and ≥ 75 % of the P2 Pi/CC point gap, descriptively); C3 §D9 (DOCS-5/6 after the B-stream batch and A3; release subsection after v0.2.0; DOCS-7 closing refresh last); D2 F21 ("the release lands after the site and docs Round-8 work … and before E2's launch acceptance"); C2 REQ-LC-119 (DOC8.c moves the launch-program files before GATE-LAUNCH final verification); A2 F14 (HF corrections release pending; keep v0.1.12, OQ-B4-11).
Retrieved: 2026-11-29T21:31Z–21:45Z
Implication for the spec: Order into the launch —
1. Stage 0 (no gate): B1/B2/B3 renderer work, A2/A3 producers, spend rollup, corrections note, claims register and trace tool (E2-T1), reader-docs machinery and early pages (DOCS-1…4), R8-CLI.
2. Dataset acts DS-0 → DS-1 → DS-0b (B4) → **GATE-LP1** → merge → VD-1.
3. DOCS-5 (README findings, FAQ) and DOCS-6 (reproduce guide, write-up draft).
4. R8-CHANGELOG → R8-BUMP → **HUMAN-L(rel)** (tag, assets, crates, un-draft) → R8-REL-RECORD → README release subsection.
5. DOC8.c (launch-program files moved, C2) and HUMAN-L(gh) acts (GH-1 after VD-1, GH-5 after B3's art, GH-6 after E1).
6. E2-T2 kit (needs the deployed, verified site for images and the release for links) and E2-T3 timing (needs the release).
7. DOCS-7 closing refresh → E2-T4 acceptance run at the launch commit → **GATE-LAUNCH** → operator posts.
GAP-DX1: not a launch gate. If GATE-DX1 is approved early enough that GATE-LP2 and VD-2 land before E2-T4 starts, the acceptance run covers that state; otherwise GAP-DX1 runs after the launch freeze and publishes through GATE-LP2 with a site changelog entry and, at the operator's choice, a follow-up post. **Launch freeze:** from the GATE-LAUNCH signature to launch day + 7, no publication gate other than correction-only, no change to the README findings block except corrections (REQ-LE-145), no experiment window, and no HF re-pin.
Outline delta: EXTENDS OL-07 (Round-8 order), OL-11 (diagnostic placement), OL-22.
Limitations: Calendar durations are unknown; whether the operator wants the diagnostic result at launch is a positioning preference (OQ-E2-3).

### F16 — The courtesy note to the HF board's author: content, channel, timing and what it must not do
Claim: The note presents HarnessHarness's use of the board's public data (derived values only, pinned to v0.1.12, attributed), the matched-task external reference and the gap analysis, and invites correction — before the public posts, from the operator, without asking for endorsement.
Status: VERIFIED (inputs read); the note's requirements are a proposal
Evidence kind: source inspection + design proposal
Evidence: A2 F12/F13 (bucket data has no stated licence; Space code Apache-2.0 by front matter; attribution should name the board, author, release and URLs; derived-only until a grant), F14 (Unreleased corrections; Baseten serving), OQ-A2-1 ("ask the author (courtesy note, E2)"); A3 F10 (ranked causes; descriptive), F12 (GAP-DX1); E1 F12, REQ-LE-013, OQ-E1-1 (optional FYI to the TB 2.1 task author); brief §3 W8-4 ("cross-reference, matched-task comparison, an invitation to check"); A1 F16 / REQ-LA-012 (not a replication).
Retrieved: 2026-11-29T21:40Z
Implication for the spec: `docs/launch/courtesy-note.md` (a draft the operator rewrites in their voice) SHALL: name the board, release v0.1.12 and its date, and the files used, with their sha256 values in the external record; say HarnessHarness commits only derived per-task counts and rates with attribution (REQ-LE-013); describe P2 as three harnesses the board also evaluates, on the same model and 10 of the same tasks, run in HarnessHarness under a different serving setup, network and attempt count — not a re-run of the board; state that HarnessHarness's rates are lower and link the gap analysis, ranked and labelled descriptive; mention the pending diagnostic; invite corrections, including any v0.1.12 facts the record gets wrong, and say a correction lands as a new record, never an edit; ask about a data licence only if the operator wants to commit raw rows (default: no ask; OQ-A2-1); carry no request for endorsement, ranking or co-promotion, no claim about the board's quality, and no numbers outside the claim table. Channel and timing are the operator's: private email or message at least 72 hours before the posts is recommended so the author is not surprised; a public Space discussion is the fallback. An optional separate FYI to the Terminal-Bench maintainers about the `sanitize-git-repo` fixture reaching a public dataset is listed (OQ-E1-1), framed per REQ-LE-002. A reply that identifies an error in HarnessHarness's record re-opens L-4/L-14 before posting and follows the correction protocol (REQ-LE-145).
Outline delta: CONFIRMS OL-21 (courtesy note); EXTENDS OL-11 (data-licence route).
Limitations: The author's preferred contact route was not researched (a public-profile read would be needed; no external write was made).

### F17 — Prepared answers: thirteen answer notes, each a set of facts, sources and things not to say, routed to the FAQ
Claim: Every likely question in the row (and four more the record makes likely) has a committed or primary source, so the answer notes can be complete without inventing anything; the "888k lines" figure is real (888,020 lines in tracked `.rs` files) but has no committed record, and the agent-driven build is the honest context for the size question.
Status: VERIFIED (sources read; line census executed); the notes are a proposal
Evidence kind: source inspection + recorded execution
Evidence: C3 §D3.6 (FAQ questions 1–13, ≤ 150 words each, numbers only from generated blocks; "E2's prepared-answer set is drawn from these answers (no divergent copy)"), F15 (non-numeric sources); line census (scratch, 2026-11-29T21:35Z, `git ls-files '*.rs'` at `844f199d`, physical lines): 888,020 lines in 1,254 files — 575,903 in 816 files under `src/` (including inline unit-test modules), 303,442 in 434 files under `tests/`, 8,537 in 2 generated files, 138 in 2 others; `crates/` holds 55 crate directories; `git grep` (21:35Z) finds no committed living-doc statement of a line count; [ADR-0217](../adr/ADR-0217-s0.1-repo-layout-and-e1-toolchain.md) Context ("E1 is the 'compiled, memory-safe systems ecosystem' (Rust)"; "CC4 keeps the spec/contracts language-neutral"; stdlib-first workspace); brief header ("manifest 344/344") and §2.1 message 2 ("drive … orchestrate-build over them as we did for all work upstream"); [CONTRIBUTING.md](../../CONTRIBUTING.md) "Two routes that are not open yet"; E1 F8 (Anthropic "doesn't support routing Claude Code to non-Claude models through any gateway"); A2 F14 (the live board will differ from v0.1.12).

| # | question | facts and sources (claim ids) | do not say |
|---|---|---|---|
| A1 | Why are your numbers lower than HF's? | K5–K7; A3 ranked causes; HF figures only with the external label; diagnostic state | "HF is wrong"; "explains/closes the gap"; "900 s cap"; "slow serving"; any HF−HH arithmetic as a test |
| A2 | Is this a leaderboard? | K1; no ranks; P2 pre-stated near-zero power (K4); FAQ "Is this a leaderboard?" | "best", "winner", "tied" |
| A3 | Why Rust? | ADR-0217/ADR-0050: compiled, memory-safe systems language for the kernel; contracts language-neutral (TS client, foreign conformance, `hh-embed/1`); stdlib-first dependency policy | performance claims without a measurement |
| A4 | 888k lines? | NR census (needs a committed record before any number is posted): about two thirds under `src/` including inline tests, one third integration tests; 55 crates; built through 344 gated, recorded tickets by coding agents under operator gates (OQ-E2-2) | an unrecorded number; "hand-written" |
| A5 | Why Ollama and GLM-5.3-Flash? | one open model held constant; operator-funded Ollama Cloud credit; the model the HF board also evaluates; "catalog identity reported, not fingerprinted" (REQ-LA-016) | served-weight or quantization claims |
| A6 | What does `withheld{…}` mean? | typed absence: a value not produced, with its reason; glossary link; CL-16 example only after its pin | "missing data" |
| A7 | Can I bring my own model? | OpenAI-compatible local endpoint (getting-started, `quickstart-live` block); `format_failure` is an honest outcome | "any model works" |
| A8 | Can I bring my own harness? | plugin variants exist; hosted-participant adapters exist for the three admitted harnesses; adding a new one needs an admission record and adapter; the packaged-component route is gated (CONTRIBUTING); open an issue first | "drop-in" |
| A9 | Claude Code on a non-Claude model? | plain-text name and version 2.1.50; run unmodified as published; no affiliation or endorsement; Anthropic's verbatim "doesn't support routing Claude Code to non-Claude models through any gateway" with URL and retrieval date (REQ-LE-008); Pi/CC unmetered | legal conclusions; implied endorsement; OQ-E1-2 future-use wording until decided |
| A10 | What did it cost? | trying it: $0 offline; experiments: per-round from the rollup (K13); mini $0.052 per attempt model spend (CL-09); Pi/CC not metered; GAP-DX1 envelope ≤ $25 only if approved | "$68.83"; "under $100" without scope |
| A11 | The live HF board shows other numbers | the reference is pinned to v0.1.12 (2026-11-28); HF's corrections and provider switch (A2 F14); a re-pin is a new record | "HF changed their numbers to …" |
| A12 | Was a token leaked? | the `hf_` value was a planted TB 2.1 fixture (REQ-LE-002) — only after REQ-LE-001's record lands | "credential", "rotated" |
| A13 | Windows? / Is it production-ready? | not a release target (ADR-0380 (c)); status.md; no `staging-verified` claim | "production-ready" |

Retrieved: 2026-11-29T21:35Z (census), 21:45Z (sources)
Implication for the spec: `docs/launch/answer-notes.md` holds these rows with claim ids and an FAQ anchor per row; the FAQ is the long form and the only prose an operator links; a note never carries a claim the FAQ does not; the operator writes every reply (F1). Any number in a reply comes from the claim table or an `NR-*` row with a committed record — the line census is committed as a dated record if the operator wants to use it (REQ-LE-111).
Outline delta: CONFIRMS OL-21 ("prepared answers"); EXTENDS it with A4's disclosure and A11–A13.
Limitations: The census counts physical lines (comments and blanks included) and classifies by path only.

### F18 — The X thread: nine posts, one verified site chart each, the gap by post 4, links last
Claim: The eleven B3 chart components cover a nine-post thread in which every post carries one deployed-site figure and at most one claim group; X cannot render SVG, so images are captured as PNGs from the verified deployment with headless Chrome, which B3 already uses for review.
Status: PARTIALLY VERIFIED (chart inventory and gating read; image capture not executed in this row)
Evidence kind: source inspection + design proposal
Evidence: B3 F8–F15 (charts (a)–(k)), F19/F22 S-8 (`scripts/site/review/shoot.py`, iframe harness, headless Chrome), F20 (which charts render before GATE-LP1), OQ-B3-8 ("JSON + hashes; at most four PNGs"); F4 (media counts 0; URLs 23).

| post | purpose | claims | figure (B3 id) | stateable |
|---|---|---|---|---|
| 1 | what it is; "not a leaderboard"; offline try | K1 | hero diagram G1 (C3) or pipeline (g) | now |
| 2 | the P2 setup | K2 | (a) dot-and-whisker, HH arms | now |
| 3 | the P2 result and its power caveat | K3, K4 | (c) reliability dumbbell or (h) rerun-vs-swap noise | now |
| 4 | how this relates to the HF board; the gap stated plainly | K5, K6 | (a) with hollow external markers | after GATE-LP1 |
| 5 | why our numbers are lower | K7 | (i) gap ledger | after GATE-LP1 |
| 6 | exploration estimate vs held-out result | K8–K10 | (d) shrinkage | now (minimal mode) |
| 7 | the cost observation | K11, K12 | (e) paired readout | now |
| 8 | what we do not claim; HIR parity untested | CL-10 | (j) parity ladder | now |
| 9 | try it, check us: repo, site, write-up, reproduce guide, FAQ | — | (g) pipeline or per-task grid (b) | (b) after GATE-LP1 |

Retrieved: 2026-11-29T21:40Z
Implication for the spec: Each PNG is an element capture of the deployed, verified page at the launch commit (2× device pixel ratio, light theme, no crop beyond the element), recorded in the kit record as `{page URL, selector, commit, deploy-verify record, sha256, alt text}`; the alt text is the chart's own text alternative; no image is edited; PNGs are regenerable and committed only by hash unless the operator chooses otherwise (B3 OQ-B3-8). Post texts are operator-written or operator-approved, each ≤ 280 weighted characters, numerals only from K rows with their short caveat, no vendor @-mentions, no hashtags beyond one project tag at the operator's choice.
Outline delta: CONFIRMS OL-21 ("X thread, each with one chart"); EXTENDS OL-02 (charts reused as launch images).
Limitations: Whether X preserves PNG text legibility at feed size is a visual check at kit time.

### F19 — Where the kit lives and in which mode
Claim: The kit is product communication, not program history and not reader documentation, so it needs its own directory with a mode that is living until GATE-LAUNCH and historical after it, plus an append-only as-posted record; `docs/launch/` fits the documentation map and the CI docs fast path.
Status: VERIFIED (mode vocabulary and placement constraints read); the location is a proposal
Evidence kind: source inspection + design proposal
Evidence: `docs/README.md` mode table (generated, frozen, append-only, historical, living); C2 F14/REQ-LC-119 (`docs/launch-*.md` program files move to `docs/program/launch/` in DOC8.c); `scripts/check-living-docs.sh` (living set excludes `docs/build/`, `docs/tickets/`, `docs/adr/`, `research/`); AGENTS.md gotcha 11 (only `docs/` and `research/` are docs paths for ADR-0362's fast path).
Retrieved: 2026-11-29T21:43Z
Implication for the spec: `docs/launch/README.md` (living index and mode statement); `hn-brief.md`, `x-thread.md`, `courtesy-note.md`, `answer-notes.md`, `triage.md` (living until GATE-LAUNCH, then historical with dated addenda); `docs/launch/as-posted/<D>-<channel>.md` (append-only: the operator-supplied as-posted text, URL and UTC time); acceptance records under `docs/build/reports/launch/` (claims trace, timing, battery, cold reader — C3 named `docs/build/reports/<date>-cold-reader.json`; H1 picks one directory). The mode map in `docs/README.md` lists the directory. Kit edits are docs-only CI; the trace tool and its self-test are full CI.
Outline delta: EXTENDS OL-21, OL-15 (mode map).
Limitations: `docs/launch/` sits beside the moved `docs/program/launch/`; H1 may prefer another name to avoid confusion.

### F20 — Post-launch triage: one responder, labels that route claims first, first-week response targets, and a defined path from feedback to tickets
Claim: The repository has one maintainer, ten default labels plus two Dependabot labels, bug and feature templates, a security contact link and SECURITY.md response targets, but no launch-week triage labels, no public response commitments for issues, and no route from public feedback to manifest tickets; decompose-spec's scoped extend and BACKLOG.csv provide that route without new machinery.
Status: VERIFIED (state read); the triage design is a proposal
Evidence kind: GitHub API read + source inspection + design proposal
Evidence: `gh label list` (21:34:46Z): accessibility, bug, documentation, duplicate, enhancement, good first issue, help wanted, invalid, question, wontfix, dependencies, github_actions; `.github/ISSUE_TEMPLATE/{bug_report.yml (labels ["bug"]), feature_request.yml (["enhancement"]), config.yml (security contact link; blank issues enabled)}`; [GOVERNANCE.md](../../GOVERNANCE.md) (maintainer @SteveVitali approves and merges; "Post-launch the maintainer holds the same acts"); [SECURITY.md](../../SECURITY.md) targets; D2 F17 GH-4 (Discussions with Q&A, Ideas, Show and tell), GH-8 (labels `cli`, `results-site`, `kernel`, `plugins`, `release`), GH-10 (Q&A contact link), F19 (12 good-first-issue drafts); `~/agent-skills/skills/decompose-spec/SKILL.md` (a135161a) l.104–117 ("A run-time insert is a scoped extend … lands as a suffix-letter file (`16a_…`) under the current round banner"; `mode=extend` opens the next round from LEDGER, DEFERRALS, §Q and BACKLOG); `docs/build/BACKLOG.csv` header `bl_id,title,type,sources,req_ids,package,blocks,landing,gate,size,status`; brief §3 D9 ("who answers comments for the first 6 hours").
Retrieved: 2026-11-29T21:34Z–21:44Z
Implication for the spec:
- **Labels** (added to D2's GH-8 act list, confirmed per act): `claims` (a published number or wording may be wrong — first priority), `reproduce` (a reproduction attempt or result), `launch-feedback`, `needs-triage`; Discussions Q&A for questions (GH-4/GH-10).
- **Owner:** the operator answers on HN, X, GitHub issues and Discussions; agents may prepare private triage notes and evidence lookups, never post (F1).
- **First-week targets** (recommended, ratified by the operator and published in `docs/launch/triage.md`): present in the HN thread for the first 6 hours; first response on GitHub issues ≤ 24 h during days 0–7 and ≤ 72 h after; `claims` acknowledged ≤ 12 h and dispositioned (correction or evidence-backed answer) ≤ 72 h; security per SECURITY.md, with acknowledgement ≤ 72 h in week one.
- **Daily triage readout** (days 0–7, then weekly to day 30): `docs/build/reports/launch/<D>-triage.md`, append-only; each item has a source URL, class (claims / defect / docs / reproduce / feature / question / duplicate) and disposition (answered with link; BL row id; scoped-extend insert; declined with reason).
- **Feedback → tickets:** a defect on a reader path (README, quickstart, release, site) or a wrong claim becomes a scoped `decompose-spec mode=extend` insert (suffix-letter ticket under the Round-8 banner with its fresh-context review), never an ad hoc contract; everything else becomes a BACKLOG.csv row (shell write, `git diff` verified); at day 14 the operator decides whether the accumulated rows go to a `decompose-spec mode=extend` Round 9 directly or need a short `synthesize-spec` pass first.
- **Claims-correction protocol:** never edit a posted text silently; (1) a dated correction record names the wrong statement, the right one and the evidence; (2) generated surfaces are fixed through their generator; a packet-level error goes through a correction-only publication gate (allowed during the freeze); (3) the claims trace re-runs; (4) the operator posts a correction reply where the statement was made; (5) the write-up gets a dated addendum.
- **Day-7 outcome record:** counts by class, targets met or missed, corrections issued, items routed; no adoption or popularity claims.
Outline delta: EXTENDS OL-06 ("fully ready to share") to include the first week; CONFIRMS OL-19 (labels, Discussions).
Limitations: Response targets are commitments only the operator can make (OQ-E2-6).

### F21 — Conflicts with the brief and other notes, surfaced for synthesis
Claim: Nine conflicts affect the kit or the gate; each has a recommended resolution.
Status: VERIFIED (each located in its source)
Evidence kind: source inspection
Evidence: the cited notes and brief sections, with resolutions —
1. **Brief W8-1/W8-5 agent-drafted HN body and comment answers vs HN's generated-text rule** (F1): fact sheet + answer notes; operator writes.
2. **Audit title options vs the 80-character limit and the `replicat` ban** (F2): both rejected; constraints instead.
3. **Brief §5 claim wording** ("no difference detected", "didn't change accuracy detectably", "47.0% vs 46.5%", "about 40% cheaper") vs B2 F2/F3, REQ-XD-224 and CL-15 (F5): K4, K9, K11 forms.
4. **Q-L1 "winner's-curse shrinkage" and "same accuracy"** vs `site_banned` "winner" and REQ-XD-224 (A1 OQ-1, B2 OQ-1, C3 OQ-C3-4): "the exploratory estimate was optimistic, as the design predicted" — the operator ratifies the wording.
5. **B3's `/reference/` page path vs B4's `/external/` page and `external` unit**: kit and docs links must use the one H1 settles; the claims trace checks link targets against the built site.
6. **C3's cold-reader record path `docs/build/reports/<date>-cold-reader.json` vs this note's `docs/build/reports/launch/`**: H1 picks one directory for all acceptance records.
7. **Brief W9-1 "Codespace or a container"** vs no-spend: a local container plus the CI run's recorded step (F8); Codespaces not used.
8. **Brief W9-5 "Lighthouse-style" check** vs no new tooling: optional, not a threshold (F11).
9. **The X thread's "shrinkage chart and HF dot plot carry it"** (brief W8-2) vs B4 gating: the HF dot plot is post-LP1; the thread is assembled only after GATE-LP1's deploy is verified.
Retrieved: 2026-11-29T21:45Z
Implication for the spec: H1 records 1–3 and 7–9 as resolved design choices and routes 4 to the operator and 5–6 to its own conflict resolution.
Outline delta: CORRECTS brief W8-1, W8-2, W8-5, W9-1, W9-5 wording; EXTENDS OL-21/OL-22.
Limitations: None beyond the individual findings.

### F22 — Slicing for headless Opus 1M tickets
Claim: The E2 work splits into four implementation tickets, one gate and a post-launch closeout, each far inside a 1M-context session; the critical path is wall-clock (workspace tests, release, deploy propagation, cold-reader sessions), not context.
Status: UNVERIFIED (planning proposal for H1)
Evidence kind: design proposal
Evidence: slicing precedents D2 F21, C3 §D9, B3 F22 and B4 F20; this note's F6–F20 for contents and dependencies.

| ticket | contents | depends on | CI mode | size |
|---|---|---|---|---|
| E2-T1 claims register + trace tool | `scripts/claims/register.json` from A1's register (after OQ wording/precision), `trace.py`, `check-claims-trace.sh`, shared tokenizer with C3's `numbers` leg, self-test with per-leg mutations, CI step | B2 registry and `plain` site-data objects (REQ-LB-101/114) or fixtures; DOCS-1 for the tokenizer owner | full | M (≈ 600–900 lines Python + fixtures) |
| E2-T2 launch kit | `docs/launch/` files (F19), claim table generated from the register, `hn-brief.md`, `x-thread.md` skeleton, `courtesy-note.md`, `answer-notes.md`, `triage.md`, image capture via B3's S-8 harness, kit record | GATE-LP1 + VD-1; DOCS-5/6 merged; release record (links); E2-T1 | docs (+ full if `shoot.py` changes) | M (prose-bound) |
| E2-T3 timing | `scripts/launch/clone-timing.sh` (+ container leg), three samples per cell on macOS and Linux for release, full and code-only paths, record, getting-started table and README range | v0.2.0 published; C3 DOCS-4 (table section exists) | full (scripts) | S–M |
| E2-T4 acceptance run and readout | battery at the launch commit; mirror gitleaks; claims trace incl. operator texts; cold reader (3 + grader); security and release re-reads; GATE-LAUNCH readout `Status: PENDING` with evidence table | all Round-8 tickets incl. DOCS-7 and HUMAN-L(gh) | docs + records | M (wall-clock heavy) |
| GATE-LAUNCH | operator readout and signature | E2-T4 | — | — |
| E2-T5 day-7 closeout | outcome record; triage summary; scoped-extend inserts already made; Round-9 decision prompt | launch + 7 days | docs | S |

Retrieved: n/a (proposal)
Implication for the spec: H1 maps E2-T1…T5 into Round 8 after B4-T8 and D2's release chain; E2-T1 can start in stage 0 with fixtures; E2-T4 is the last product ticket before the gate.
Outline delta: EXTENDS OL-07.
Limitations: Sizes are estimates by analogy with B3/C3/D2 slices.

## Answer and completion assessment

**Question (E2):** What must the launch kit contain and how is the launch accepted — the posts, the write-up's role, the courtesy note and prepared answers (claims only from the A1 register, the gap stated up front), the claims-traceability audit, the cold-reader test, clean-clone timing, the GATE-LAUNCH thresholds, sequencing and post-launch triage?

**Answer.**
- *Kit.* Five artifacts under `docs/launch/` (F19): an HN brief (title constraints, ≤ 300-word body requirements, the claim table, links), an X-thread skeleton (nine posts, one verified site chart each, gap by post 4), the courtesy note, thirteen answer notes routed to the FAQ, and the triage runbook; the dated write-up is the long-form record the posts link (F3, F13). The decisive platform fact is HN's ban on generated and AI-edited text (F1): the operator writes the HN title, body and comments; the kit supplies facts and the checker. Both audit title options fail (F2). Registered short sentence variants are needed for X (F4).
- *Claims.* Thirteen approved statements K1–K13, each tied to a CL row, a stateability condition and a short caveat; ten are stateable now and three (HF figures, gap causes, spend by round) only after GATE-LP1; the brief §5 wordings are superseded in three places (F5). The kit lexicon is the strictest union, with `plain_banned` scoped to claim sentences (F7).
- *Audit tool.* `check-claims-trace.sh` resolves every numeral on README, the reader set, the write-up, the kit, operator post texts and the public build to a recomputed, publication-pinned packet value through per-sentence claim markers, with eleven legs, a committed `hh-claims-trace/1` record and per-leg mutations; the scratch prototype resolved 18/18 numerals in C3's README draft and caught both seeded edits, and showed why paragraph normalization and binding are required (F6).
- *Acceptance.* C3's cold-reader protocol with explicit validity, partial-credit and escalation rules (F9); a timing protocol whose $0 pilot completed on macOS and Linux (builds 41–120 s under load; CI Linux quickstart 63 s), proving that ranges, not single numbers, are publishable (F8); the full battery (F10); deployed-site verification from B4 and B3 (F11); E1's launch-time security acts (F12); D2's release re-reads (F13).
- *Gate.* GATE-LAUNCH has sixteen pre-registered criteria quoted verbatim, twelve blocking and four waivable (plus two waivable sub-items), in the existing readout template (F14).
- *Sequencing.* GATE-LP1 and v0.2.0 precede the kit and acceptance; GAP-DX1 does not gate the launch; a seven-day launch freeze follows the signature (F15).
- *Triage.* One responder (the operator), four triage labels, first-week targets, daily append-only triage readouts, scoped-extend inserts for reader-path defects and wrong claims, BACKLOG rows for the rest, a day-14 Round-9 decision and a correction protocol (F20).

**Settled:** the platform constraints, the claim table and its gating, the tool's design and feasibility, the timing protocol and its feasibility at $0, the battery list, the gate's criteria and classes, the order, the triage route.

**Acceptable uncertainty for this row:** final numerals and wordings (operator OQ via A1/B2/C3), the X weight table and alt-text limit (ticket-time reads), the release-binary timing (no v0.2.0 yet), single-sample pilot timings, recall of the numeral grammar on future prose, and the blocking/waivable split (operator ratification).

**Technical blockers:** none. Everything here uses stdlib Python, bash, `git`, `gh` reads, headless Chrome (already used by B3) and a local container; no new dependency.

## Open questions

| id | question | owner | affects | operator decision? | recommendation |
|---|---|---|---|---|---|
| OQ-E2-1 | Working mode for posts: operator writes HN title/body/comments (required by HN's rule) and also the X posts, from the kit's fact sheet? | operator | E2-T2, F1 | yes (confirm) | Yes for both channels; agents supply facts and run the checker only. |
| OQ-E2-2 | Disclose in the Show HN body that the code was built by coding agents through 344 gated, recorded tickets? | operator | E2-T2, A4 answer | yes | Yes — one plain sentence linking the build record; the "888k lines" question will be asked. |
| OQ-E2-3 | Launch after GATE-LP1 without waiting for GAP-DX1 (carries A3 OQ-A3-7, B4 OQ-B4-9)? | operator | H1, E2-T4 | yes | Yes; the site says `pending{operator_spend_gate}`; if run, publish after the freeze. |
| OQ-E2-4 | Courtesy note: channel, lead time, and whether to ask for a data licence (carries A2 OQ-A2-1); optional TB maintainers FYI (carries E1 OQ-E1-1)? | operator | E2-T2 | yes | Private message ≥ 72 h before posting; no licence ask (derived-only); FYI optional, framed per REQ-LE-002. |
| OQ-E2-5 | Launch-day channels beyond HN and X (r/LocalLLaMA, HF community post — brief D9)? | operator | E2-T2 | yes | HN and X on day 0; others after day 2 from the same kit, each audited. |
| OQ-E2-6 | First-week response targets and responder (F20 values)? | operator | E2-T2 `triage.md` | yes | As in F20; the operator is the only responder. |
| OQ-E2-7 | Add the triage labels `claims`, `reproduce`, `launch-feedback`, `needs-triage` to D2's GH-8 act? | operator | D2 R8-GH-PREP | yes (per-act confirm) | Yes. |
| OQ-E2-8 | Cold-reader sessions run as the build harness's own subagents (no paid API); add one human reader (carries C3 OQ-C3-8)? | operator | E2-T4 | yes (confirm) | Yes and yes. |
| OQ-E2-9 | Ratify GATE-LAUNCH's blocking/waivable split (F14), including that critical cold-reader failures cannot be waived? | operator | H1, gate contract | yes | Ratify as proposed. |
| OQ-E2-10 | Launch freeze length and exceptions (F15)? | operator | H1 | yes | Seven days; correction-only publication allowed. |
| OQ-E2-11 | X images: commit PNGs or record hashes only (extends B3 OQ-B3-8)? | operator | E2-T2 | yes | Hashes and capture recipe only; regenerable from the verified deploy. |
| OQ-E2-12 | Use the line census in public at all, and if so commit it as a dated record? | operator | A4 answer | yes | Only as a committed record with the src/tests split; never as a headline. |
| OQ-E2-13 | Kit directory name `docs/launch/` vs another name beside `docs/program/launch/` (C2)? | H1 | E2-T2, C2 | no | `docs/launch/`, unless H1 sees a guard glob collision. |
| OQ-E2-14 | One acceptance-record directory (`docs/build/reports/launch/`) for claims trace, timing, battery and cold reader (C3 named `docs/build/reports/`)? | H1 | C3, E2 | no | `docs/build/reports/launch/`. |
| OQ-E2-15 | Page path for the external reference: B3 `/reference/` or B4 `/external/`? | H1 | B3, B4, C3, E2 | no | Settle once; the kit links whichever lands. |

Carried operator decisions that change kit text (not re-asked here): A1 OQ-1 / B2 OQ-1 / C3 OQ-C3-1 (wording), B2 OQ-2 (precision), A1 OQ-2 / B4 OQ-B4-6 (spend basis), B3 OQ-B3-2 (HF markers on home card 1), B3 OQ-B3-6 (OG image), C3 OQ-C3-4 ("winner's curse"), C3 OQ-C3-6 (write-up date), C3 OQ-C3-7 / E1 OQ-E1-2 (Claude Code future-use wording), E1 OQ-E1-3 (secret scanning), D2 OQ-1 (archive binary set), D2 OQ-4 (crates publisher).

## Spec requirements emitted

| id | requirement (candidate) | rationale / findings | OL | acceptance |
|---|---|---|---|---|
| REQ-LE-101 | The launch kit SHALL live under `docs/launch/`: `README.md` (living index), `hn-brief.md`, `x-thread.md`, `courtesy-note.md`, `answer-notes.md`, `triage.md` (living until GATE-LAUNCH, historical after, dated addenda only) and `as-posted/` (append-only). `docs/README.md`'s mode map SHALL list them. | F19 | OL-21, OL-15 | Mode-map entry present; living-docs check green |
| REQ-LE-102 | Agents SHALL NOT produce paste-ready text for Hacker News posts or comments. The HN deliverable SHALL be a fact sheet (constraints, claim table, links) from which the operator writes; agents SHALL NOT post, schedule or automate posting on any channel. | F1; HN guidelines; brief §6 | OL-21, OL-24 | Review of `hn-brief.md` (no body copy); readout records the operator as author |
| REQ-LE-103 | The Show HN title SHALL begin `Show HN: `, be ≤ 80 characters including the prefix, name the project and what it is, and contain no number, superlative, exclamation, uppercase emphasis, "replicat*", HF board or leaderboard comparison, or negation slogan. | F2 | OL-21 | Trace leg `length`/`lexicon` on the operator's title; mutations (81 chars; "replicate") fail |
| REQ-LE-104 | The Show HN URL SHALL be the repository. The body SHALL be ≤ 300 words and SHALL contain, in order: what it is and "not a leaderboard"; how to try it offline (no key; release binaries; code-only clone; measured time range); the HF relationship and the lower absolute level, stated before or with the first result numeral; the three findings in K-table forms with their caveats; links to the site, write-up, FAQ and reproduce guide; the maintainer's availability. | F3, F5; showhn.html | OL-21, OL-04 | Trace legs over the operator's body; human checklist |
| REQ-LE-105 | The X thread SHALL have 8–10 posts, each ≤ 280 weighted characters (twitter-text weights, stdlib implementation citing the config file), each with exactly one site-chart PNG and alt text; post 1 SHALL say "not a leaderboard"; the HF relationship SHALL be stated by post 4; links SHALL close the thread; no vendor @-mention SHALL appear. | F4, F18 | OL-21, OL-02 | Trace `length` leg (weighted); kit record lists one image per post |
| REQ-LE-106 | Kit images SHALL be element captures of the deployed, verified site at the launch commit (headless Chrome via B3's S-8 harness, 2× DPR), recorded as {URL, selector, commit, deploy-verify record, sha256, alt text}; alt text SHALL be the chart's text alternative; images SHALL NOT be edited and SHALL carry no vendor logo. | F18; REQ-LE-010 | OL-02, OL-21 | Kit record; recapture reproduces the sha256 at the same commit |
| REQ-LE-107 | The dated write-up SHALL be the long-form launch record: linked from the HN body and the final X post, not submitted as the Show HN, dated at the GATE-LAUNCH signature, historical after it with dated addenda for corrections. | F3, F13; C3 REQ-LC-230 | OL-21, OL-03 | Links present; mode-map entry; trace record covers it |
| REQ-LE-108 | `courtesy-note.md` SHALL meet F16's content list (board, release, files and hashes; derived-only use and attribution; P2 framed as not a re-run; lower levels with the gap analysis link and diagnostic state; invitation to correct and how corrections land), SHALL contain no endorsement request, ranking, quality judgement or number outside the claim table, and SHALL be sent by the operator before any public post or explicitly declined. | F16; A2 F12; REQ-LE-013 | OL-21, OL-11 | Trace record over the file; L-14 in the readout |
| REQ-LE-109 | An optional FYI to the Terminal-Bench maintainers about the `sanitize-git-repo` fixture in the public dataset MAY be sent by the operator, framed per REQ-LE-002. | F16; E1 OQ-E1-1 | OL-20 | Operator's record of send or decline |
| REQ-LE-110 | `answer-notes.md` SHALL hold one row per F17 question (A1–A13) with facts, claim/NR ids, an FAQ anchor and a do-not-say list; it SHALL carry no claim absent from the FAQ and no paste-ready HN reply. | F17; C3 §D3.6 | OL-21, OL-16 | Anchor check; trace record; review |
| REQ-LE-111 | Non-result facts in launch surfaces (crate counts, line counts, clone sizes, build-time ranges, release assets) SHALL come from `NR-*` register rows that cite a committed dated record; the line census SHALL be committed as such a record before any line count is published. | F6, F17 | OL-23 | Trace `untraced` leg on an NR numeral without a record fails |
| REQ-LE-112 | Any launch surface stating a Claude Code result SHALL carry or link REQ-LE-008's disclosure and a non-affiliation sentence, with names in plain text and no logo. | F12, F17; E1 F8 | OL-20, OL-21 | Trace `caveat` leg for CL rows naming Claude Code |
| REQ-LE-113 | Launch surfaces SHALL describe the `hf_` event only as a planted TB 2.1 fixture token and only after REQ-LE-001's record lands. | F12; REQ-LE-002 | OL-20, OL-23 | Kit lexicon ("leaked"/"exposed" near `hf_`) mutation |
| REQ-LE-114 | B2's sentence registry SHALL gain registered `@short` variants (≤ 230 weighted characters) of the P2 headline, the P4-C headline, the cost detail and the external-reference sentence, linted and golden-pinned like every template; kit result statements SHALL quote a registered full or short form byte-for-byte. | F4; B2 REQ-LB-101/130 | OL-12, OL-21 | `test_sentences.py` goldens; trace `quote` leg |
| REQ-LE-115 | A stdlib tool `scripts/check-claims-trace.sh [--head] [--surface …] [--render …]` with logic in `scripts/claims/trace.py` SHALL implement the claims-traceability audit, reusing `claims-lexicon.json`, the registered derivations in `derive.py` and the packet and publication loaders; it SHALL add no dependency and no second formatter. | F6; CC1 | OL-22, OL-23 | `derive.audit_source`-style import check; no new package |
| REQ-LE-116 | `scripts/claims/register.json` (`hh-claims-register/1`) SHALL be the machine-readable claims register (A1 REQ-LA-018): CL rows with may-state, stateability condition, template ids, value sources {path, sha256, pointer, derivation}, short caveat and allowed surfaces; NR rows with their records. It SHALL reference, not copy, the sentence registry. | F5, F6 | OL-23 | Schema test; a CL row without a source fails |
| REQ-LE-117 | The audit's surfaces SHALL be README.md, C3's reader set, the write-up, every file under `docs/launch/`, operator post texts passed by `--surface`, the public-profile build at the commit, the dataset card and the GitHub description text. | F6 | OL-22 | Record lists each surface with sha256 |
| REQ-LE-118 | Extraction SHALL run on paragraph-normalized text with the F6 numeral and exclusion grammars; one tokenizer module SHALL serve this tool and C3's `numbers` leg. | F6 (wrapped-numeral miss) | OL-22, OL-12 | Fixture with a soft-wrapped numeral is extracted; single module imported by both |
| REQ-LE-119 | Every claim-bearing sentence in a non-generated surface SHALL carry a `<!-- cl:… -->` marker; a numeral SHALL resolve only against values of the claims bound to its sentence; `--render` SHALL emit marker-free paste text with character and weighted counts. | F6 (ambiguity) | OL-23 | Fixture where "40%" is bound to the wrong claim fails |
| REQ-LE-120 | The audit SHALL pass only with zero findings on each leg: `untraced`, `recompute`, `may-state`, `unpinned` (64-hex head-record pin), `caveat`, `external-label` (200-character proximity), `lexicon`, `quote`, `length`, `marker`, `drift`. | F6, F7 | OL-22, OL-24 | Per-leg mutations (REQ-LE-122) |
| REQ-LE-121 | Each run SHALL write `docs/build/reports/launch/<D>-claims-trace-<sha8>.json` (`hh-claims-trace/1`: commit, surfaces with sha256, per-numeral rows, per-leg counts, verdict); GATE-LAUNCH SHALL cite a passing record at the launch commit. | F6, F14 | OL-22 | Record present; verdict `pass` |
| REQ-LE-122 | `scripts/ci/test-check-claims-trace.sh` SHALL hold at least one mutation per leg (F6 item 8), each asserting its failing leg by name, and SHALL run in a CI step marked `# ci-mode: both`. | F6; gotcha 11 | OL-24 | Self-test green; `check-ci-gating.sh` OK |
| REQ-LE-123 | A claims-trace record SHALL be invalidated by any later change to a surface, packet, publication record, lexicon or registry; operator post texts SHALL be audited within 24 h before posting, and the as-posted texts SHALL be audited again when committed to `as-posted/`. | F6, F14 | OL-22 | Readout compares record commit with launch commit; as-posted rows present |
| REQ-LE-124 | The kit lexicon SHALL be the union of `banned`, `record_banned`, `site_banned`, `docs_banned` and the F7 kit list over whole texts, plus `plain_banned` over claim-bearing sentences. | F7 | OL-12, OL-21 | Mutation per added phrase |
| REQ-LE-125 | The cold-reader test SHALL follow C3 §D7.1 with these thresholds: 3 of 3 valid sessions; each 5/5 critical answers graded correct (partial = fail); ≥ 4/6 others correct; 0 must-not violations. A session exceeding the budget, leaving the two origins or having repository/search access SHALL be void and re-run. | F9; C3 REQ-LC-249 | OL-22 | Record with per-session validity and grades |
| REQ-LE-126 | Every numeral in a cold-reader answer SHALL be checked by the claims tokenizer against the pages that session fetched; the record SHALL name reader and grader harness and model; after three failed rounds the readout SHALL escalate to the operator with unchanged thresholds. | F9 | OL-22 | Record fields; escalation note when applicable |
| REQ-LE-127 | The cold-reader run SHALL start only after GATE-LP1's deploy is verified, the README is merged and v0.2.0 is published; a later change to the README first screen or the site home SHALL re-open it. An optional human reader SHALL be recorded `human-completed`, never as the agent pass. | F9; C3 §D7.2 | OL-22 | Preconditions cited in the record |
| REQ-LE-128 | Clean-clone timing SHALL cover macOS and Linux × {release binary, full clone, code-only clone} with the committed `scripts/launch/clone-timing.sh` (container leg for local Linux; CI quickstart step duration cited by run id for x86_64), cold registry and fresh target, toolchain time separate, three sequential samples per cell, host load before and after, and every asserted output; no workflow dispatch or paid environment. | F8 | OL-22 | Timing record (`docs/build/reports/launch/<D>-clone-timing.json`) |
| REQ-LE-129 | README and getting-started SHALL state build time as a range bracketing the recorded medians and cite the record; a "5 minutes" promise SHALL apply only to the release-binary path and only if its measured maximum is ≤ 5 min on both platforms. | F8; C3 F5 | OL-13, OL-22 | Trace NR leg against the timing record |
| REQ-LE-130 | The checker battery of F10 SHALL run at the launch commit with every command's rc and pass/fail/skip counts in a committed transcript; any failure SHALL block; a skip SHALL carry `skipped(<reason>)`. | F10; AGENTS.md | OL-22 | Battery record |
| REQ-LE-131 | Deployed-site verification for the launch SHALL be a `verified` `hh-site-deploy-verify/1` record for the last site-changing commit at or before the launch commit, a passing B3 S-8 run against that deployment, and the GH-5 social-preview read-back (or its recorded waiver); a performance score SHALL NOT be a threshold. | F11 | OL-22, OL-05 | Records cited in L-1 |
| REQ-LE-132 | At launch time the security items of F12 SHALL be evidenced: REQ-LE-001 landed; REQ-LE-003 re-run at the launch commit `rc 0`; new records scanned clean; REQ-LE-008/010/011 legs green; REQ-LE-012 done or waived; REQ-LE-017 terms re-read ≤ 14 days before posting; OQ-E1-3 decision recorded. | F12 | OL-20, OL-22 | L-8 evidence rows |
| REQ-LE-133 | Release verification at the gate SHALL re-read: tag peeled commit = merged-main SHA with green required checks; published (not draft); `SHA256SUMS` verified on fresh download; archive smoke (`hh --help` kernel-free exit 0, `hh doctor` sibling discovery) on macOS and Linux; crates.io 0.2.0 for the publish set by API read or a recorded waiver reflected in README/status. | F13; D2 | OL-18, OL-22 | L-2 transcript |
| REQ-LE-134 | GATE-LAUNCH SHALL be a template-conformant readout whose criterion is F14's text verbatim, with per-item evidence (path, sha256, read time), the agent-drafted summary hashed, the do-not-claim list verbatim, open deferral rows, residual risks and the freeze terms; the operator signs; an agent never signs. | F14; readout template | OL-22, OL-24 | Readout review; supplement guard |
| REQ-LE-135 | Items L-1…L-9, L-11, L-12 (blocking rows) and L-15 SHALL NOT be waivable; L-10, L-13, L-14, L-16, the crates sub-item of L-2 and a non-critical L-5 shortfall MAY be waived only by recorded verbatim operator words; a waived item SHALL stay listed with its state and SHALL NOT be reported as passed. | F14 | OL-22, OL-24 | Readout structure check |
| REQ-LE-136 | The launch commit SHALL be the merged-main SHA at which the acceptance records were produced; any later commit touching README, `docs/`, `scripts/site/`, `docs/results/` or the kit SHALL re-open the affected items before posting. | F14 | OL-22 | Readout compares record commits |
| REQ-LE-137 | Posting, scheduling and replying are operator acts; the operator supplies the as-posted text, URL and UTC time for `as-posted/`. | F1; brief §6 | OL-21, OL-24 | As-posted entries present after launch |
| REQ-LE-138 | Round 8 SHALL order: stage-0 work and E2-T1 → dataset acts → GATE-LP1 → VD-1 → DOCS-5/6 → release chain → DOC8.c and GH acts → E2-T2/T3 → DOCS-7 → E2-T4 → GATE-LAUNCH. | F15 | OL-07 | Manifest order; guard |
| REQ-LE-139 | GAP-DX1 SHALL NOT gate the launch. If GATE-LP2 and VD-2 land before E2-T4 starts, acceptance SHALL cover that state; otherwise the site SHALL show `pending{operator_spend_gate}` and the diagnostic SHALL run only after the freeze. | F15; A3 REQ-LA-230 | OL-11, OL-22 | L-15 evidence |
| REQ-LE-140 | A launch freeze SHALL hold from the GATE-LAUNCH signature to day 7: no publication gate except correction-only, no README findings change except corrections, no experiment window, no HF re-pin. | F15 | OL-24 | Day-7 outcome record lists no violating merge |
| REQ-LE-141 | D2's GH-8 act SHALL add the labels `claims`, `reproduce`, `launch-feedback` and `needs-triage`, each confirmed per act under Q-L8. | F20 | OL-19 | HUMAN-L(gh) log; `gh label list` read-back |
| REQ-LE-142 | The operator SHALL be the responder on every public channel; agents MAY prepare private triage notes and evidence lookups and SHALL NOT post replies. | F1, F20 | OL-21 | `triage.md` statement; review |
| REQ-LE-143 | `docs/launch/triage.md` SHALL publish the operator-ratified first-week targets (F20 recommendations unless changed) and the day-7 record SHALL report them as met or missed. | F20 | OL-06 | Day-7 record |
| REQ-LE-144 | Days 0–7 (then weekly to day 30) SHALL each have an append-only triage readout `docs/build/reports/launch/<D>-triage.md` with source URL, class and disposition per item. | F20 | OL-06, OL-07 | Readouts present |
| REQ-LE-145 | A wrong published number or wording SHALL be corrected by a dated correction record, a generator or correction-only publication fix, a claims-trace re-run, an operator correction reply where it was posted and a dated write-up addendum; posted text SHALL never be silently edited. | F20; brief §6 | OL-23, OL-24 | Correction record fixture in the triage runbook |
| REQ-LE-146 | A reader-path defect or a wrong claim reported after launch SHALL enter the build as a `decompose-spec mode=extend` scoped insert with its fresh-context review; other feedback SHALL become BACKLOG.csv rows; at day 14 the operator SHALL decide between a direct Round-9 extend and a `synthesize-spec` pass. | F20; decompose-spec SKILL l.114–117 | OL-07 | Insert contracts and BL rows cite triage items |
| REQ-LE-147 | A day-7 launch outcome record SHALL count items by class, targets met or missed, corrections and routed items, and SHALL make no adoption or popularity claim. | F20 | OL-06, OL-23 | Record review |
| REQ-LE-148 | The E2 work SHALL be ticketed as E2-T1…T5 plus GATE-LAUNCH with F22's dependencies, E2-T1 able to start in stage 0 with fixtures and E2-T4 as the last product ticket before the gate. | F22 | OL-07 | Manifest rows |

## Handoff

- **Dependencies resolved:** A1 (register, do-not-claim list), A2 (external label, versions, pin policy, licence facts), A3 (causes, GAP-DX1, pending state), B2 (registry, lexicon, precision, absence rules), B3 (charts, review protocol, metadata, wording hazards), B4 (GATE-LP1/LP2, deploy verify, dataset acts), C3 (FAQ, write-up, cold-reader protocol, `docs_banned`, timing table), D2 (release chain, act/confirmation format, labels), E1 (security and terms items) — all consumed.
- **Cross-row requirements:** B2 gains `@short` variants (REQ-LE-114); C3's `numbers` leg and this tool share one tokenizer (REQ-LE-118); D2's GH-8 act gains four labels (REQ-LE-141) and GH-2's description text is audited (REQ-LE-117); B3's S-8 harness gains an element-capture mode for kit images (REQ-LE-106); C3's getting-started table and README range are fed by the timing record (REQ-LE-129).
- **For H1:** place E2-T1…T5, GATE-LAUNCH and the freeze (F22, REQ-LE-138/140); resolve F21 conflicts 5 (`/reference/` vs `/external/`) and 6 (acceptance-record directory); allocate the gate id; carry OQ-E2-1…12 to ratification.
- **Conflicts with other notes:** F21 (brief W8-1/W8-2/W8-5/W9-1/W9-5 and §5 wordings corrected; B3/B4 page path; C3 record path).
- **Proposed follow-up rows:** none.
- **Capability/portfolio disposition changes:** none. No evidence class is raised; the timing pilot is a scratch execution, not a launch record.

## Scratch

Under `/tmp/hh-E2/` (not committed): `clone-timing.sh` (sha256 `5d5431a3417b3fbf62bc2fa4b1092e952c089160d45541b87883776e8f63ceb7`), `linux-timing.sh` (`fd72c68ed6e54e835673a0169493a748cfa031c5fe408912cabf7176b91decc0`), `trace_proto.py` (`4221e6970adca37d215faf9febc53e454675b12906dcc2b9714ae1f8610860b5`), logs `mac-code.log`, `mac-full.log`, `linux-code.log`, `linux-full.log`, and the normalized/mutated README copies. The clones were deleted after timing; the `rust:1.94` image was removed from the local Docker cache after the runs. No git worktree was created; no command wrote to the repository outside this note.
