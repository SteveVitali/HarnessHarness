# HUMAN-H25 readout — dating-only commit, operator posts, first-week triage
Status: DECLINED   <!-- the ONLY line that may change: → DONE | DECLINED (Round-8 HUMAN rows; never PARTIAL) -->

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is
> approval.

## Criterion (verbatim)

From the spec, §7.3.2, the HUMAN-H25 row (contract `docs/tickets/386_HUMAN-H25__posts-triage.md`):

> | **HUMAN-H25** (posts and first-week triage) | operator (sole responder, Q-L60) | GATE-G45 PASSED | the operator writes the HN and X posts from the fact sheet (Q-L67; the Show HN body states that coding agents built the code through gated, recorded tickets), each passing the claims trace within 24 h before posting (REQ-LE-123): texts changed after the HUMAN-H24 trace or older than 24 h at posting, and the day-2 texts (Q-L59), are re-traced before posting, and R8.33 commits the as-posted texts with their trace rows (RV-01, per Q-L73); before the first post, the operator merges a dating-only commit (write-up filename and dateline), on which L-4 is re-run for the write-up and L-9 CI runs, and which becomes the launch commit of record (RV-13, per Q-L69); HN and X on day 0, r/LocalLLaMA and an HF community post after day 2 (Q-L59), not before the courtesy note + 72 h; as-posted text, URL and UTC time supplied for `docs/launch/as-posted/`; daily triage entries days 0–7 (REQ-LE-144); the freeze observed to day 7 | the day-7 outcome record |

## Evidence (per item: source, `date -u` of the read, layer reached)
- Launch commit of record, site, links — `git log`, `gh run view`, `verify-deploy.py`, `curl` — read 2026-12-16T01:06:05Z — layer: verified
- Claims traces at that commit — `check-claims-trace.sh` in a clean clone — recorded 2026-12-16T01:06:52Z (with the texts) — layer: verified
- Posts, day-2 posts, triage — pending: operator acts

<!-- agent-drafted:begin sha256=ba7f28f81072e3a15537583b83611cae4a22cdfb54f4a30586c66626466e57a4 -->
HUMAN-H25 is triggered: GATE-G45 reads PASSED (operator 2026-12-16T00:22:55Z). The trigger date is 2026-12-16. Nothing has been posted.

- **Dating-only commit: merged.** Commit `dc0cdb06` dates the write-up 2026-12-16, the date of the launch signature. PR #497 merged at 2026-12-16T01:04:08Z as `c32cbf5fb41ab9e78ac1bcd01d4542d34207b6e4`, through the factory poller, on the operator's words of 2026-12-16T00:32:14Z ("Merge #497 via the poller when green (Recommended)"). **That merge commit is the launch commit of record** (Q-L69).
- **L-4 there:** claims trace pass, 256 numerals, 25 surfaces, record `docs/build/reports/launch/2026-12-16-claims-trace-c32cbf5f.json`, sha256 `4432c9799d1294f4cda368375c7e5bfdd08f03e5a86f03c0d7db90fa9cfb69a4`.
- **L-9 there:** push CI run 49689320695 was still running when this block was drafted. Its result is appended below when it ends.
- **Site there:** Pages run 49689320868 succeeded, and the live site was verified: 96 files, 0 mismatches, record `docs/build/reports/site/2026-12-16-deploy-verify-c32cbf5f.json`, sha256 `fb285d5ee98611655956cd7e4f6795f1e979df2f3b802df63e11aac5d8b1bba2`.
- **Day-0 texts:** agent-drafted, approved in their dated form by the operator (2026-12-16T00:32:14Z, "Approve the dated texts (Recommended)"). Title sha256 `25e5106ee67f`, body `c6543d6f1622`, thread `4ba99daf9c98`. They pass the trace: 287 numerals, 28 surfaces, record `docs/build/reports/launch/2026-12-16-claims-trace-day0-c32cbf5f.json`, sha256 `f11880fdaf00b9022e6245b5de9ecb33a3820238b306c7936b7485ae9c0048bb`. Every link in them answered HTTP 200 at 2026-12-16T01:06:05Z. The first X post carries no image.
- **Still owed before posting:** the trace of the three texts within 24 hours of posting (REQ-LE-123).
- **Still owed from the operator:** the HN and X posts, planned for 2026-12-23 at about 15:00Z and before 2026-12-25T21:29:30Z (future-ok: real-world: REQ-LE-132 window end); the posted text, URL and UTC time of each; the day-2 channels; daily triage for days 0 to 7.
- **Freeze:** the launch freeze (REQ-LE-140) runs from the gate signature to day 7.
<!-- agent-drafted:end -->

## Act records   <!-- appended per act as reported; nothing above is edited or deleted -->

<!-- agent-drafted:begin sha256=abc1ac0d60933bee0fd4630d9a5badb954a4f23cb67283e9c9a8cb2a6168dedb -->
**L-9 at the launch commit of record: green.** Push CI run 49689320695 at `c32cbf5fb41ab9e78ac1bcd01d4542d34207b6e4` completed `success`, read 2026-12-16T01:48:40Z. All four required jobs passed (153058665954, 153058666207, 153058666217, 153058666252). Build and Test ran in full on Ubuntu and macOS. With the claims trace above (L-4), both items that the dating-only commit reopens are checked again (Q-L69).
<!-- agent-drafted:end -->

<!-- agent-drafted:begin sha256=808e65753d181d03038827b30981b0e5a6d85433a7b3f33296d8132e466897c6 -->
**HUMAN-H25 is declined by the operator: the launch is not posted in this build.** Nothing was posted on any channel (HN, X, r/LocalLLaMA, HF community). No as-posted entries, triage readouts or freeze-period acts exist, and none are owed by this row.

- **State at the decline:** the day-0 texts were re-approved on 2026-12-23 with X post 5 corrected after GAP-DX1 ("A pre-registered test of that cause has since run; it was inconclusive."). The thread's sha256 is now `8b5c0439bc80`; the title (`25e5106ee67f`) and body (`c6543d6f1622`) are unchanged. The posting precheck read CLEAR at main `105451c8` (2026-12-23T15:2xZ): the claims trace passed and every link returned 200.
- **Kept, not used:** the posting kit stays outside the repo. A posting hold is set there, so any later post starts with a fresh check of the texts against main and, after 2026-12-25T21:29:30Z, the terms re-read (REQ-LE-017). A post made later is outside this build and is not recorded by it.
- **Consequence for R8.33:** the day-7 closeout records a no-launch outcome. There are no as-posted texts, triage summary or launch-week freeze to report; REQ-LE-137, REQ-LE-142 and REQ-LE-144 are routed as `operator_declined`, not as passes.
- **Unchanged:** the launch commit of record (`c32cbf5f`), the courtesy note (declined at HUMAN-H24) and every published record.
<!-- agent-drafted:end -->

## Signature   <!-- appended at signing; nothing above is edited or deleted -->

Operator instruction (verbatim, typed, received 2026-12-23T15:55:42Z via Claude Code orchestrator session): "skip posts stepp and just continue build" — verbatim_sha256 `97f5d14af708b6c3abef4504c6ae5e7a6c6e45ce2136eacde2633ecc1f4cd8af`
Operator decision (verbatim, received 2026-12-23T15:56:47Z via Claude Code orchestrator session, structured-question dialog): "Decline the posts; continue (Recommended)" — verbatim_sha256 `49efaa87b2f828bc4d80b92d112778420e8322ef5613e65e7237e429efef0013`
GATE DECISIONS row: 2026-12-23T15:57:16Z — HUMAN-H25
Operator confirmation of agent-drafted text (verbatim, 2026-12-23T15:56:47Z): "Decline the posts; continue (Recommended)" — covers sha256:808e65753d18 — verbatim_sha256 `49efaa87b2f828bc4d80b92d112778420e8322ef5613e65e7237e429efef0013`
Signed by: the operator. Recorded by Claude Code (Opus 5.5) orchestrator session, which does not sign.
