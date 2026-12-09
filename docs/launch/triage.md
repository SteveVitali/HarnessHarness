# First-week triage runbook

This runbook covers the first weeks after the posts: who answers, how
fast, how issues are labelled, what is written down each day, how
feedback becomes work, and how a wrong published number or sentence is
corrected. The response targets below are the operator's commitments, as
the launch rulings confirmed them (Q-L60).

## Who answers

The operator is the only responder, on every channel: Hacker News, X,
GitHub issues and GitHub Discussions. Agents may prepare private triage
notes and look up evidence in the records; they never post, reply, label
or close anything in public.

## Response targets

| Where | Target |
|---|---|
| The Hacker News thread | the operator is present for the first `6` hours after posting |
| GitHub issues, days `0` to `7` | first response within `24` hours |
| GitHub issues, after day `7` | first response within `72` hours |
| Issues labelled `claims` | acknowledged within `12` hours; dispositioned (a correction, or an answer backed by a record) within `72` hours |
| Security reports | as [SECURITY.md](../../SECURITY.md) sets out, with acknowledgement within `72` hours in the first week |

The first-week outcome record reports each target as met or missed.

## Labels

Four labels route launch feedback, in this priority order:

| Label | Meaning |
|---|---|
| `claims` | A published number or wording may be wrong. First priority: it starts the [correction protocol](#correcting-a-published-number-or-wording) if confirmed |
| `reproduce` | A reproduction attempt or its result |
| `launch-feedback` | Other feedback on the launch, the docs or the site |
| `needs-triage` | Not yet classified |

Questions go to GitHub Discussions (Q&A). The existing labels (`bug`,
`documentation`, `enhancement` and the rest) still apply as usual.

## Daily triage readout

On each of days `0` to `7`, then weekly until day `30`, the operator (or
an agent preparing it for the operator) writes an append-only readout at
`docs/build/reports/launch/<YYYY-MM-DD>-triage.md`. Each item it lists
has:

- the source URL (HN comment, X post, issue or discussion);
- a class: `claims`, `defect`, `docs`, `reproduce`, `feature`,
  `question` or `duplicate`;
- a disposition: answered (with the link to the answer), a BACKLOG row id,
  a scoped insert's ticket id, or declined (with the reason).

A readout is never edited after its day; a later change of disposition is
a new entry in a later readout.

## From feedback to work

- A defect on a reader path (the README, the quickstart, the release
  archives, the results site) or a confirmed wrong claim enters the build
  as a scoped `decompose-spec mode=extend` insert: a suffix-letter ticket
  under the current round with its own fresh-context review, never an ad
  hoc contract.
- Everything else becomes a row of
  [BACKLOG.csv](../build/BACKLOG.csv), written by shell and checked with
  `git diff`.
- At day `14` the operator decides whether the accumulated rows go
  straight to a `decompose-spec mode=extend` round or need a short
  `synthesize-spec` pass first.

## Correcting a published number or wording

A posted text is never edited silently. When a published number or
sentence is wrong:

1. **Record.** Write a dated correction record that names the wrong
   statement, where it was published, the right statement and the
   evidence (see the fixture below).
2. **Fix at the source.** A generated surface is fixed through its
   generator; an error in a packet goes through a correction-only
   publication with its own gate (allowed during the launch freeze).
   Hand-written docs are fixed in a scoped insert.
3. **Trace again.** Re-run `bash scripts/check-claims-trace.sh` over the
   fixed surfaces and, for a post, over the corrected text.
4. **Reply where it was said.** The operator posts a correction reply in
   the thread or on the post where the wrong statement appeared, linking
   the record.
5. **Add to the write-up.** The write-up gets a dated addendum in its
   Addenda section; its text above the addenda stays as published.

A correction record is a JSON file under `docs/build/reports/launch/`,
named `<YYYY-MM-DD>-correction-<slug>.json`. This fixture shows its
shape; `scripts/launch/check-kit.sh` checks that the fixture carries
every field and that each step of the protocol above has a field:

```json correction-record-fixture
{
  "schema": "hh-launch-correction/1",
  "recorded_at": "YYYY-MM-DDTHH:MM:SSZ",
  "reported_by": {"source_url": "https://news.ycombinator.com/item?id=<comment>", "label": "claims"},
  "wrong": {"text": "<the statement as published>", "surfaces": ["<path or post URL where it appeared>"]},
  "right": {"text": "<the corrected statement>", "claim_ids": ["CL-nn"]},
  "evidence": [{"path": "<committed record>", "pointer": "/<json pointer>", "sha256": "<hex>"}],
  "fix": {"kind": "generator", "ticket": "<scoped insert id>", "commit": "<sha>"},
  "trace": {"record": "docs/build/reports/launch/<YYYY-MM-DD>-claims-trace-<sha>.json", "verdict": "pass"},
  "replies": [{"url": "<the operator's correction reply>", "posted_at": "YYYY-MM-DDTHH:MM:SSZ"}],
  "addendum": {"path": "docs/results/<YYYY-MM-DD>-first-results.md", "heading": "Addenda", "dated": "YYYY-MM-DD"}
}
```

`fix.kind` is `generator`, `publication` (a correction-only publication)
or `docs`. A field whose step has not happened yet holds
`"pending"`; a correction is complete when no field does.

## First-week outcome record

On day `7` a record counts the items by class, reports each response
target as met or missed, and lists the corrections issued and the items
routed to inserts or BACKLOG rows. It makes no claim about adoption or
popularity.
