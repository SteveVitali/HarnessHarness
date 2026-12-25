# Documentation style guide

This guide is for anyone, human or coding agent, who writes or edits the
reader-facing documentation. Follow it and a page reads plainly, states
only what the committed records support, and passes the reader-docs check.

## Where it applies

The rules apply to the reader set: the root README, the documentation map,
status, the results index, getting started, architecture, this guide, the
reader pages (concepts, the first-experiment tutorial, how experiments work,
reproducing the results, the glossary and the FAQ) and the dated results
write-up. The list lives once, in the claims register
(`scripts/claims/register.json`, the `readme`, `reader` and `write_up`
kinds of its `surfaces` member); change it there,
never here. CONTRIBUTING, [evidence and readiness](evidence.md) and
[inspect a run](inspect-a-run.md) keep their own checkers. Frozen and
historical files are never edited to fit this guide (see coexistence with
the frozen corpus, below).

`bash scripts/check-reader-docs.sh` checks the mechanical rules over the
reader set; run it before you commit and again with `--head` after. The
review checklist at the end covers what a script cannot.

## The rules

1. **Voice.** Plain, direct and specific. Use the second person in
   tutorials and how-to pages ("run", "you will see"), the first person
   plural in the FAQ and the write-up ("we measured"), the present tense
   and the active voice. No marketing adjectives and no exclamation marks.

2. **Sentences and paragraphs.** Aim for short sentences on average, and
   split a long hand-written sentence rather than chaining it. Keep one idea
   per paragraph and at most five lines per paragraph on the README's first
   screen. Generated sentences are exempt: they are registered text.

3. **Jargon budget.** The README's first screen (its title, value line,
   badges, hero, instrument paragraph and "Why HarnessHarness") and the first
   paragraph of every page carry no internal identifiers: no requirement,
   decision, deferral, backlog, gate, human-step, outline, constraint or
   question ids, and no ticket ids such as `R6.57`. They also carry no typed
   tokens of the form `name{…}`, no ppm or micro-dollar units, and no schema
   ids except the product names HIR/1 and `hh-embed/1`. Elsewhere, link a
   term of art to the glossary the first time you use it, and give an id
   its plain meaning beside it: "the operator's publication gate
   (GATE-G39)".

4. **Numbers.** A results numeral (a number with a percent sign, a number
   of points, or a dollar amount) appears only inside a generated result
   block or a quoted generated sentence. Such a block is an HTML comment
   pair named `result:` plus the block id, holding the lines that
   `python3 scripts/site/build.py --readme-findings` prints for that block;
   `python3 scripts/site/build.py --result-blocks` writes them, and drift
   fails both `build.py --check` and the reader-docs check. The current
   state table in [status](status.md#current-state) shows the pattern.
   Formats follow the registered derivations; never write raw ppm; always
   give units. A fact that is not a result (a crate count, a size in MB, a
   build time) cites a dated measurement.

5. **Citing evidence.** A capability claim links the committed record that
   supports it, repository-relative, and names its evidence class exactly:
   fixture-verified, live-executed, "internal record; not outside-verified",
   or external reference. A result claim links its site page and its packet.
   Date anything that can go stale ("as of 2026-11-29").

6. **Links.** Use repository-relative links for repository files, and
   absolute links only for the site, releases, crates.io and external
   sources. Pin GitHub links to a commit when you cite a line. Every anchor
   must exist. Link a moved record at its `docs/program/` path, never at its
   redirect stub, and never link `docs/build/logs/`. In the README, keep the
   reader-spine block's site and record links where they are and write any
   other site or record link in reference style.

7. **Honesty (no promotion).** Use the verbatim class for every outcome.
   Quote a pre-registered outcome statement exactly, never in your own
   words: put it in a quote block, an HTML comment pair whose opening names
   `quote:`, the packet path, `#` and the JSON pointer, and whose closing is
   `quote:end`. The results index shows the pattern. Write typed tokens
   verbatim in code spans with a glossary link. State a negative or
   inconclusive outcome in the first sentence about it. The
   [do-not-claim list](program/launch/launch-spec.md#appendix-b) applies to every page.
   Name vendors and projects in plain text, with no logos and one
   non-affiliation sentence. The Hugging Face board is an external
   reference, never a target to re-run. Nothing a fixture shows is described
   as a task, live or study result.

8. **Lexicon.** The `banned`, `record_banned` and `docs_banned` lists in
   `scripts/claims-lexicon.json` apply to the whole reader set. Rather than
   learn the lists, use these forms:

   | When you mean | Write |
   |---|---|
   | the harnesses could not be told apart | "the pre-registered test separated none of them" |
   | the exploratory estimate shrank on fresh data | "selection optimism", or "the exploratory estimate was optimistic, as the design predicted" |
   | the held-out confirmation came out empty | `not confirmed; interval includes 0` |
   | a configuration cost less | the registered cost sentence, in a generated block |
   | how this project relates to the external board | "a separate measurement, not a re-run of that board" |
   | the conformance gate passed | "L1 precondition gate passed — not parity evidence" |
   | Pi or Claude Code cost | "not metered" |
   | a number from the external board | a link to the external-reference page, and no number |
   | how long the source build takes | "allow several minutes", linking the dated table in [getting started](getting-started.md#how-long-the-first-build-takes) |

9. **Headings and anchors.** Use sentence case and one H1 per page. Rename a
   heading that has inbound links only together with those links, in the
   same commit, or keep its old anchor explicitly.

10. **Diagrams.** Use fenced Mermaid for flows and sequences, a committed
    light and dark SVG pair under `docs/assets/` for hand-drawn figures,
    and generator exports for data figures ([assets](assets/README.md)).
    A Mermaid block is a `flowchart`, `graph` or `sequenceDiagram`, carries
    `accTitle:` and `accDescr`, uses no `click`, `href` or init directive,
    stays within its node budget, and is followed by a visible paragraph
    that describes it. An SVG parses as XML, has `role="img"`, a title and a
    description, holds no script, foreign object, event attribute or
    external reference, uses only the `tokens.css` colours of its theme,
    stays within 60 KB and ships as a light and dark pair. <!-- cl:NR-16 -->
    Screenshot each new or changed diagram's GitHub render in both themes
    in the ticket's run record.

11. **Coexistence with the frozen corpus.** Reader docs explain and link.
    They never edit frozen or historical files, never restate a frozen
    requirement in other words as if it were the requirement, and quote
    frozen text only verbatim with a locator. Correct history with a
    current-state statement that cites the superseding record; the history
    itself stays as written. Inside a living page, a dated record (status
    History, the results index's record rows) sits in a history region, an
    HTML comment pair named `history:`; the lexicon, jargon, numbers and
    commands rules skip it, and status History is checked byte for byte
    against its source. The claims trace skips only a digest-pinned region
    (status History, while every paragraph matches its pin); the results
    index's record rows stay in the trace, each numeral bound by a `cl:`
    marker to a claims register row.

12. **One mode per page.** Each page is a tutorial, a how-to guide, a
    reference or an explanation. Move content that drifts into another
    mode to the page that owns that mode.

## What the check covers, and its limits

`scripts/check-reader-docs.sh` runs these legs; each has a failing
mutation in `scripts/ci/test-check-reader-docs.sh`.

| Leg | Checks | Limits |
|---|---|---|
| `scope` | the reader set comes from the claims register and excludes CONTRIBUTING and frozen or historical trees | a page listed but not yet written is reported, not failed |
| `lexicon` | the three lists over each page, outside history regions | a word list cannot judge a paraphrase; review does |
| `jargon` | the jargon budget on the README's first screen and each first paragraph | it does not judge whether an id elsewhere has its plain meaning beside it |
| `numbers` | the numbers rule with the shared claims tokenizer | it bans percent, point and dollar numerals only; a dated citation for other numbers is a review item |
| `commands` | every `hh` command in code resolves in the CLI dispatch, every `scripts/` path exists, every `cargo test -p … --test …` names a test target | commands in prose outside code are not parsed |
| `anchors` | every link of the reader set resolves, fragments included; fragment links from other living pages; the pinned inbound anchors; each bold-defined term of concepts is a glossary entry the page links; the map keeps its "How documentation changes" heading under "For maintainers" | slugs follow GitHub's rules as approximated in Python |
| `diagrams` | the diagrams rule; every event class a sequence diagram names exists in the ledger's class table | node counts come from identifiers after labels are stripped, so unusual Mermaid syntax can miscount; the budget is a `%% budget: N` comment or the ceiling of 25 <!-- cl:NR-17 -->; it checks that a paragraph follows, not what it says; named SVG colours and `currentColor` are not compared; nothing is rendered, so the GitHub screenshots stay a manual step |
| `history` | status has exactly one history region, under `## History`, and it equals the dated paragraphs of its source commit, byte for byte and in order | other history regions are protected by review and the record protocols; the claims trace reads them and requires `cl:` markers on their numerals |
| `quickstart` | the README's `quickstart` and `quickstart-live` blocks, from the begin comment line to the end comment line, equal the blocks at their reference commits byte for byte (ADR-0508); each pinned digest is re-derived from its commit when the history is present | a shallow clone checks the pinned digests only; whether the block still runs is for `scripts/check-quickstart.sh` on committed HEAD |
| `quotes` | each quote block equals its packet field after joining wrapped lines; a pre-registered outcome statement outside a quote block fails | it knows the statements of the site's input packets only |
| `results` | each generated block equals the export, and the README findings block the site home's cards; each publication record has one row in the results index; no table is split by a blank line | — |

## Review checklist

Before you ask for review, check what the script cannot:

- The page's first paragraph says who it is for and what they get from it.
- Every capability claim links a committed record and names its evidence
  class exactly; every result claim links its site page and its packet.
- Nothing on the page appears on the do-not-claim list, and no outcome is
  promoted beyond its verbatim class.
- A tutorial or reproduce page carries a "last executed: date at commit"
  line from the ticket that ran it.
