# Show HN fact sheet

An agent drafted the launch-day Show HN title and body from this sheet; the
operator approved them and posts them. That departs from Hacker News's rule
against generated text in posts; the [kit's README](README.md) quotes the
rule and says who writes what. The operator writes every comment. This sheet
gives the constraints, the claims a post may make, the links and the
checks to run; it contains no title or body to copy. The only text here
that may appear in a post word for word is a registered claim form in
[Registered forms](#registered-forms), and a post that states one of
those claims must quote it exactly, in its full or short form.

## Title

The operator's title must:

- begin with `Show HN: `;
- be at most `80` characters, counting that prefix;
- name the project and say what it is;
- contain no number, no superlative, no exclamation mark, no word in
  capitals for emphasis, no comparison with the Hugging Face board or any
  leaderboard, no negation slogan, and no word from the kit lexicon.

The claims trace checks the length (`length` leg) and the kit lexicon
(`lexicon` leg) over `--surface hn-title=<file>`; the operator checks the
rest. "Not a leaderboard" belongs in the body's first line, not the title.

## Submission

- **URL:** the repository,
  <https://github.com/SteveVitali/HarnessHarness>. Show HN is for something
  readers can try; the repository's offline example needs no key.
- **The write-up is not the submission.** It is reading material: the body
  links it, and it is not submitted as a separate story on launch day.

## Body

At most `300` words (the trace's `length` leg over `--surface
hn-body=<file>`). The body covers, in this order:

1. What HarnessHarness is, and that it is not a leaderboard (K1).
2. How to try it offline: no API key; the [v0.2.0 release
   archives](https://github.com/SteveVitali/HarnessHarness/releases/tag/v0.2.0);
   the code-only clone; and the build-time range the
   [README](../../README.md#try-an-offline-run) states from the
   [clean-clone timing record](../build/reports/launch/2026-12-09-clone-timing.json)
   (claims register row NR-10).
3. How the runs relate to the Hugging Face harness leaderboard, and that our
   absolute success rates are lower, stated before or with the first
   result number (K5; the board's own figures only as the site's external
   reference page shows them, with their label, K6; candidate causes as
   ranked in the record, descriptive; not causal, K7).
4. The three findings, each in its registered form with its caveat: the
   phase 2 comparison (K3, K4), the held-out confirmation with the
   exploration estimate it tested (K8, K9, K10) and the cost observation
   (K11, K12).
5. Links: the results site, the write-up, the FAQ and the reproduce guide
   (see [Links](#links)).
6. When the maintainer will be in the thread to answer.

The body also says plainly that coding agents built the code through gated,
recorded tickets. If it names Claude Code with a result, it links the
[disclosure](https://stevevitali.github.io/HarnessHarness/about/#claude-code)
or carries its sentence and the non-affiliation sentence.

## Claim table

Every result statement the kit may carry. "Registered sentence" is the id
in the site's sentence registry: quote that sentence's full or short form
exactly, never a paraphrase. The caveat must sit in the same paragraph or
post as the claim. All thirteen rows are stateable at this commit: the
publication gate GATE-G43 has passed and the `external` and `spend` units
are published.

| K | What may be stated | Claim row | Registered sentence | Caveat in the same paragraph or post |
|---|---|---|---|---|
| K1 | What HarnessHarness is: a Rust runtime and lab in which the harness is a typed, swappable variable, with recorded, checkable runs; not a leaderboard | CL-01 | none (plain description) | `not outside-verified`, when a result follows |
| K2 | The phase 2 setup: three harnesses, one open model, held-out Terminal-Bench 2.1 tasks, several attempts each | CL-03 | `cmp.headline.none_separated@1` | `these 10 tasks` (never "Terminal-Bench accuracy") |
| K3 | Phase 2 success rates and their finite-manifest intervals (never labelled `95%`) | CL-04 | `cmp.headline.none_separated@1`, `cmp.detail.intervals@1` | `small first pass` |
| K4 | The Holm test separated neither harness from mini-swe-agent; planned with near-zero power, so this does not show they perform alike | CL-05 | `cmp.headline.none_separated@1`, `cmp.detail.intervals@1` | `near-zero power` |
| K5 | The same three harnesses and model as part of the Hugging Face harness leaderboard, on some of the same tasks; not a re-run of the board | CL-18 | none (plain description) | `different serving setup` |
| K6 | The board's figures on the matched tasks | CL-19 | `ext.p2@1`, `ext.p4c@2` (site only) | the external-reference label the site prints |
| K7 | Ranked candidate causes of our lower absolute level | — (gap-analysis record) | none (the site's external reference page) | `descriptive; not causal` |
| K8 | The exploration estimate that selected V1, labelled exploratory | CL-12 | `p4c.exploration@1` | `exploratory` |
| K9 | The held-out confirmation: not confirmed, with its interval | CL-13 | `p4c.not_confirmed@1` | `not confirmed` |
| K10 | The completion is an amended, post-hoc record; the original is unchanged | CL-14 | `p4c.amended@1`, `p4c.unresolved@1` | `post-hoc` |
| K11 | Low effort's lower recorded model spend per trial, descriptive, with no claim about accuracy | CL-15 | `p4c.cost@1` | `descriptive` |
| K12 | Pi and Claude Code cost: not metered, never zero | CL-09 | `cmp.detail.cost@1` | `not metered` or `model spend only` |
| K13 | Spend by round with its basis, and a range total only | CL-17 | `spend.total@1` (site only) | `rate-card estimate` |

The board's figures (K6), the causes (K7) and spend (K13) are rendered
only on the site, each with its label; a post that wants them links the
[external reference page](https://stevevitali.github.io/HarnessHarness/external/)
or the [spend page](https://stevevitali.github.io/HarnessHarness/spend/)
rather than restating them.

**Never stateable on any kit surface:** a ranking, or a claim that one harness is best; an
outcome described as a draw or as showing equal accuracy; the phase 4
result as confirmed; selection optimism under any catchier name; a
description of this work as a re-run of the board; a claim that every
model call has a receipt; verdict-level parity of the HIR port; a zero cost for Pi or
Claude Code; a program-wide spend total; the verifier time limit, timeouts
or the serving provider's speed as a cause; any number from a record that
no publication record pins; the evidence labels `live-executed` and
`staging-verified`, or readiness for production; any identity of the
served model beyond its catalogue name; the planted Terminal-Bench fixture
token described as a credential incident. The kit lexicon in
[claims-lexicon.json](../../scripts/claims-lexicon.json) (`kit_banned` and
the lists it extends) holds the exact phrases the trace rejects.

## Registered forms

The short forms fit an X post with a link; the full forms are what the
README, the write-up and the site show. These are generated by the site's
sentence engine from the pinned records; if a record changes, they change
there first, and the claims trace fails this file until it is updated.

**Phase 2, short form (K2–K4)**

Success: 58% for mini-swe-agent, 62% for Pi and 60% for Claude Code; the pre-registered Holm test separated neither Pi nor Claude Code from mini-swe-agent (adjusted p = 1 for both); this does not show that they perform alike. <!-- cl:CL-04,CL-05 --> A small first pass, planned with near-zero power; Claude Code is disclosed on [the about page](https://stevevitali.github.io/HarnessHarness/about/#claude-code).

**Phase 4 exploration (K8)**

The exploration estimate that selected V1 was +4.5 points; it was selected from the same data; estimate is exploratory, and such estimates are expected to be optimistic. <!-- cl:CL-12 -->

**Phase 4 held-out confirmation, short form (K9)**

Held-out confirmation (370 trials, pre-registered): not confirmed; interval includes 0 — 47% for the baseline vs 46% for V1, −1 point (95% credible interval −7 to +6 points), Holm-adjusted p = 1. <!-- cl:CL-13 -->

**Phase 4 cost, short form (K11)**

Recorded model spend per trial was 40% lower for V1 than for the baseline ($0.034 vs $0.057); descriptive, and it does not show that accuracy was unchanged. <!-- cl:CL-15 -->

**Phase 2 cost (K12)**

Model spend per attempt was $0.052 for mini-swe-agent ($0.090 per solved task), model spend only; Pi and Claude Code were not metered (w4x_unmetered). <!-- cl:CL-09 --> Claude Code is disclosed on [the about page](https://stevevitali.github.io/HarnessHarness/about/#claude-code).

`python3 scripts/site/build.py --readme-findings` prints every full form
with its block and template id.

## Links

| What | Link |
|---|---|
| Repository (the Show HN URL) | <https://github.com/SteveVitali/HarnessHarness> |
| Results site | <https://stevevitali.github.io/HarnessHarness/> |
| Write-up (dated at the launch signature) | [First results from HarnessHarness](https://github.com/SteveVitali/HarnessHarness/blob/main/docs/results/2026-12-16-first-results.md) |
| FAQ | [docs/faq.md](https://github.com/SteveVitali/HarnessHarness/blob/main/docs/faq.md) |
| Reproducing the results | [docs/reproduce-results.md](https://github.com/SteveVitali/HarnessHarness/blob/main/docs/reproduce-results.md) |
| Release | <https://github.com/SteveVitali/HarnessHarness/releases/tag/v0.2.0> |
| Claude Code disclosure | <https://stevevitali.github.io/HarnessHarness/about/#claude-code> |

The write-up link names the undated draft until the launch signature;
`scripts/launch/date-writeup.sh` rewrites it to the dated file then.

## Before posting

- The [courtesy note](courtesy-note.md) went to the board's author at
  least `72` hours before the post, or the operator recorded that they
  declined to send it.
- The operator's title and body pass
  `bash scripts/check-claims-trace.sh --surface hn-title=<file> --surface hn-body=<file>`
  within `24` hours before posting; a text changed after its trace is traced
  again.
- After posting, the as-posted title, body, URL and UTC time go into
  [as-posted/](as-posted/).
- Replies follow [answer-notes.md](answer-notes.md) and the
  [triage runbook](triage.md).
