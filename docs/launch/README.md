# Launch kit

This directory holds what the operator needs to announce HarnessHarness:
facts, constraints, links and checklists. It holds no post.

**Who writes the posts.** An agent drafted the launch-day Show HN title and
body and the launch-day X thread from these files, at the operator's
request. The operator approved the three texts as drafted on 2026-12-15 and
posts them. The operator writes every other post, and every reply, in their
own words. No agent posts, schedules or sends anything on any channel.

Hacker News asks for something else. Its
[guidelines](https://news.ycombinator.com/newsguidelines.html) say of posts:
"Please don't put generated text in HN posts. Write your text yourself—HN is
for sharing between humans." Of comments they say: "Don't post generated
text or AI-edited text." The drafted title and body depart from the rule for
posts. The operator kept them after reading that rule, and accepted that the
post may be flagged or removed, or the account penalised. The launch rulings
had asked the operator to write every post and had barred agents from drafting
one; a later ruling changed that for these three texts only
([ADR-0496](../adr/ADR-0496-day-0-post-texts-agent-drafted-operator-approved.md)).

## Files

| File | What it is | Mode |
|---|---|---|
| [hn-brief.md](hn-brief.md) | Fact sheet for the Show HN post: title and body constraints, the approved claim table, the link list and the pre-post checks | living until the launch signature, then historical |
| [x-thread.md](x-thread.md) | Skeleton of the X thread: one slot per post with its purpose, claim ids, registered sentence ids, figure and image record — no sentences | living until the launch signature, then historical |
| [courtesy-note.md](courtesy-note.md) | What the private note to the author of the Hugging Face harness leaderboard must and must not contain | living until the launch signature, then historical |
| [answer-notes.md](answer-notes.md) | One row per likely question: facts, claim ids, the FAQ answer to link and what not to say | living until the launch signature, then historical |
| [triage.md](triage.md) | The first-week runbook: who answers, response targets, labels, the daily readout and the correction protocol | living until the launch signature, then historical |
| [as-posted/](as-posted/) | The texts as the operator posted them, with URL and UTC time | append-only |
| [github-description.txt](github-description.txt) | The repository's one-line description (set under GATE-G44) | living |

"Living until the launch signature" means the file can be edited in place
until the operator signs the launch gate. After that it is historical:
corrections are dated addenda at the end, and the text above them stays as
it was.

## How the kit is checked

- **Claims.** Every file here is a surface of the claims trace
  (`bash scripts/check-claims-trace.sh`): a number must be bound to a row
  of the [claims register](../../scripts/claims/register.json), quoted in
  its registered form and carry its caveat, and the kit's lexicon is the
  strictest of any surface. An agent ran the same trace over the three
  drafted texts. The operator or an agent runs it again within `24` hours
  before posting. A text that changes is traced again and needs the
  operator's approval again. For example:
  `bash scripts/check-claims-trace.sh --surface hn-title=title.txt --surface hn-body=body.txt --surface x=thread.txt`
  (X posts separated by lines holding only `---`).
- **Structure.** `bash scripts/launch/check-kit.sh` checks that the files
  exist and are listed in the [documentation map](../README.md), that the
  thread skeleton has one slot and one image record per post, that each
  answer note links an FAQ heading that exists, that the fact sheet keeps
  the Show HN body's content order and links, and that the triage runbook
  carries its targets and correction protocol.
- **Images.** The thread's images are element captures of the deployed,
  verified [results site](https://stevevitali.github.io/HarnessHarness/),
  recorded by `python3 scripts/launch/kit-images.py capture` with each
  image's page, selector, commit, deploy record, sha256 and alt text. The
  images to post are those of the record the launch-gate readout cites,
  captured at the launch commit; the first capture is
  [the kit image record of 2026-12-09](../build/reports/launch/2026-12-09-kit-images.json).
  The PNGs are not committed: `kit-images.py capture` makes them again,
  and `kit-images.py check` confirms that a new capture of the same
  deployment has the same sha256.
- **Dates.** The [write-up](../results/2026-12-16-first-results.md) these
  files link is a living draft until the launch signature.
  `scripts/launch/date-writeup.sh` renames it then and rewrites the links in
  this directory to the dated path.

## Related records

- [Clean-clone timing record](../build/reports/launch/2026-12-09-clone-timing.json),
  the source of the build-time range in the [README](../../README.md) and
  [getting started](../getting-started.md#how-long-the-first-build-takes).
- [Reproducing the results](../reproduce-results.md) and the
  [FAQ](../faq.md), which the posts link.
