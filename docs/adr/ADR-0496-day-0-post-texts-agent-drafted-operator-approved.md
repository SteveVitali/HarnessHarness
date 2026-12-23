# ADR-0496: The launch-day Hacker News and X texts are drafted by an agent and approved by the operator (R8.32f)

- **Status:** Accepted 2026-12-23T21:23:07Z (GATE-G48 item 2; dated note before the Revisit trigger) — was: Proposed. The departure recorded here is the operator's decision (GATE DECISIONS 2026-12-15T18:33:16Z, 18:37:49Z and 19:00:44Z). An agent wrote this record and the kit's new wording inside the R8.32f contract (manifest row 383a), under the pre-authorization of 2026-12-15T19:00:59Z.
- **Date:** 2026-12-15
- **Ticket:** R8.32f (manifest 383a, launch-kit authorship correction)
- **Requirement ids:** none owned. Departed from, by ruling: REQ-LE-102 and REQ-LE-104; the same departure touches REQ-LE-105 and REQ-LE-123. Cited: REQ-LE-106, REQ-LE-110, REQ-LE-136, REQ-LE-137, REQ-LE-142 and REQ-LH-029.
- **Spec:** `docs/program/launch/launch-spec.md` §6.2 and §1.3 (Q-L67, Q-L73). ADR-0487 decisions 1 and 3. Contract `docs/tickets/383a_R8.32f__kit-authorship-correction.md`. Planning record `docs/build/planning/2026-12-15_R8.32f-insert-review.md`.
- **Rung (ADR-0024 obligation):** an explicit non-contract note. This changes launch documentation only: no `hh-embed/1`, kernel, Rust, script or site-generator change.

## Context

**What was asked for.**
- REQ-LE-102: "Agents SHALL NOT produce paste-ready text for any HN or X post, comment or reply." Its acceptance says the "readout records the operator as author".
- REQ-LE-104, on the Show HN body: "The operator writes it from the fact sheet."
- Q-L67, the ruling under both: "You write; disclose".
- Q-L73: the operator writes the day-0 texts before GATE-G45 and runs the claims trace on them.
- ADR-0487 decision 1, "Kit shape: facts, not copy", built the kit that way and rejected drafts for the operator to edit.

**What was done instead.** On 2026-12-15 an agent drafted the launch-day Show HN title, the Show HN body and the X thread, and ran the claims trace on them. The operator approved them. The operator's words, in order:

| Received | Channel | Operator's words |
|---|---|---|
| 2026-12-15T18:33:16Z | chat message | "you can write those text files for me and I approve. likewise you can run the trace, etc. just have me approve" |
| 2026-12-15T18:37:49Z | structured-question dialog | "Approve all three exactly as drafted" |
| 2026-12-15T19:00:44Z | structured-question dialog | "Keep my approval of the drafted HN text" |

**What was disclosed, and when.**
- **Before the approval of 18:37:49Z:** Hacker News's rule against generated or AI-edited text; that the post could be flagged or removed, or the account penalised; and that `docs/launch/README.md` said no agent writes a post on any channel. That question quoted only the guideline's rule for comments. It did not quote the rule for posts.
- **Before the confirmation of 19:00:44Z:** the rule for posts, word for word, and that the kit would state the departure publicly. The operator kept the approval of the title and body.

**The guideline.** <https://news.ycombinator.com/newsguidelines.html>, one GET at 2026-12-15T19:05:06Z, HTTP 200, 5,864 bytes, sha256 `47dbe61e3db0e10ba11597196caf714a4e0172fc9f46e245a3181a3d9871a7fa`:
- for posts: "Please don't put generated text in HN posts. Write your text yourself—HN is for sharing between humans."
- for comments: "Don't post generated text or AI-edited text."

The kit's earlier quotation, "Please don't post generated text or AI-edited text", is not a sentence of that page. The kit also said that the operator writes every post and that no agent writes one, which had stopped being true.

## Decision

1. **The departure covers three texts and nothing else.** They are kept outside the repository until posted, and are named here only by sha256:
   - the launch-day Show HN title, `25e5106ee67f2a48ea890cdfd3e7b17f989d2712e9841dd5e923fd3ea0e8133b`;
   - the launch-day Show HN body, `6c9589e59418524e83721898727b026256168a078fbb51c04481dc2fcaa94126`;
   - the launch-day X thread, `c933ef128b93203df1afc7f38edb7230ae8dd8252c704e6fe27431c75eb40daf`.
2. **The operator accepted the Hacker News risk.** The title and body depart from the guideline's rule for posts. The operator accepted the risk at 18:37:49Z and kept the approval at 19:00:44Z after reading that rule.
3. **The kit says so publicly.** `docs/launch/README.md`, `hn-brief.md` and `x-thread.md` state that an agent drafted the three texts at the operator's request, that the operator approved them and posts them, that every reply and every other post is the operator's own, and that no agent posts, schedules or sends anything. The README quotes both rules word for word, with the link, and states the departure; `hn-brief.md` states it too.
4. **Readouts name the agent as drafter and the operator as approver.** No readout or record calls the operator the author of these texts.
5. **REQ-LE-102 and REQ-LE-104 otherwise stand.** So do REQ-LE-110 (answer notes hold no paste-ready reply), REQ-LE-137 and REQ-LE-142 (posting and replying are operator acts), and every content rule of REQ-LE-103, REQ-LE-104 and REQ-LE-105. The frozen spec is not edited.
6. **One change to the texts is expected.** The write-up link in the body and the thread changes when the write-up is dated. Those two texts are then traced and approved again (HUMAN-H25).
7. **The kit's rule on the image record changes** (operator 2026-12-15T19:00:44Z, "Fix both in this PR (Recommended)"). ADR-0487 says a redeployment before the posts makes the image record stale and asks for a new capture and a kit edit. Every push to `main` redeploys the site, so that rule would move the launch commit after each merge. Now the images to post are those of the record the launch-gate readout cites, captured at the launch commit, and a later deployment needs no new record while its charts are unchanged. The kit keeps its link to the 2026-12-09 record as the first capture. The rest of ADR-0487 decision 3 stands.
8. **The courtesy-note page allows for the decision not to send** (same answer). The operator declined to send the note on 2026-12-15T17:08:04Z.

## Consequences

- Readers of the kit can see who wrote the posts, and that the Hacker News texts go against that site's request. The post may be flagged or removed, or the account penalised.
- The change touches `docs/launch/`, a public surface, so its merge makes a new launch commit and reopens the affected GATE-G45 items (REQ-LE-136, REQ-LH-029). HUMAN-H33 records that commit and R8.32g measures the items again, with a new capture of all nine images.
- L-11's wording, "operator-authored post text", does not describe these texts. The readout has to say who drafted them.

## Alternatives considered

- **The operator writes the Hacker News title and body.** This would keep to the guideline. It was offered as option B of Q3, and the operator kept the drafted texts.
- **Quoting only the rule for comments, as first disclosed.** Rejected: it leaves out the rule that applies to posts.
- **Leaving the kit as it was.** Rejected: its statements about authorship were false.
- **Keeping the recapture rule and capturing at HUMAN-H25.** Rejected: the kit would change after the gate.

> Status note, 2026-12-23T21:23:07Z (GATE-G48; coordinator records the operator's ruling). This ADR is Accepted: GATE-G48 item 2 (operator verbatim "Accept and record them (Recommended)", Claude Code orchestrator session, structured-question dialog, received 2026-12-23T21:08:48Z; LEDGER GATE DECISIONS 2026-12-23T21:23:07Z). Nothing above is changed except the lead of the Status line. The three operator rulings it records (2026-12-15T18:33:16Z, 18:37:49Z and 19:00:44Z) stand as quoted. REQ-LE-102, REQ-LE-104, REQ-LE-105 and REQ-LE-123's HUMAN-H24 leg now rest on an accepted ADR; REQ-LE-105's post-1 image exception is ADR-0506 and REQ-LE-123's R8.33 leg is waived by ADR-0504.

## Revisit trigger

Reopen this ADR in any of these cases:
- An agent drafts any further post or reply.
- One of the three texts changes in anything other than the write-up link.
