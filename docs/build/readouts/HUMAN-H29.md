# HUMAN-H29 readout — merge checkpoint 2b (launch candidate after the claims binding)
Status: DONE   <!-- the ONLY line that may change: → DONE | DECLINED (Round-8 HUMAN rows; never PARTIAL) -->

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is
> approval.

## Criterion (verbatim)

From the spec, §7.3.2, the HUMAN-H23 row (merge checkpoint 2; launch candidate), which this row applies to the stack through R8.31a (contract 382b; GATE DECISIONS 2026-12-10T07:03:06Z):

> trigger: R8.31 landed · exit: the stack merged; the launch-commit candidate SHA and the Pages run recorded · withheld until done: the acceptance run (public URLs)

## Evidence (per item: source, `date -u` of the read, layer reached)
- Launch-commit candidate SHA `4c5ccd9c3704d820f6f0bac17d150ace2bd243d0` (merge of PR #489 at `5f4d410b`) — `gh pr view 489`, `gh api …/commits/4c5ccd9c…` — read 2026-12-10T16:58:30Z — layer: verified
- First-parent history `078b5153..4c5ccd9c` is one two-parent PR merge commit (#489) — `git log --first-parent` on `origin/main` — read 2026-12-10T16:58:30Z — layer: verified
- Pages run `48599166034`, workflow_dispatch on `4c5ccd9c`, success; push run `48554766408` failed at deploy, deployed nothing — `gh run view` — read 2026-12-10T16:58:30Z — layer: verified

<!-- agent-drafted:begin sha256=32f84bafa956057fa7041d65b353169c7e0d709972d7fd91086fe16c3cdff2a8 -->
HUMAN-H29 (merge checkpoint 2b, launch candidate after the claims binding): the stack through R8.31a is merged into `main` with merge commits.

- **Launch-commit candidate SHA:** `4c5ccd9c3704d820f6f0bac17d150ace2bd243d0`, the merge commit of PR #489 (R8.31a) at head `5f4d410b`, merged 2026-12-10T13:18:11Z by the merge poller after all four checks were green at that head (operator approval 2026-12-10T13:17:17Z, "Merge #489 via poller (Recommended)"). It supersedes HUMAN-H23's candidate `078b5153` as the commit R8.32 runs at; HUMAN-H23 stays DONE.
- **Merge commits only:** the first-parent history `078b5153..4c5ccd9c` is one two-parent PR merge commit, #489 (`4c5ccd9c`, parents `078b5153` and `5f4d410b`). No squash and no non-merge commit.
- **Pages run for that SHA:** run `48599166034` (workflow `pages`, event `workflow_dispatch` on `main`, headSha `4c5ccd9c…`, conclusion success, completed 2026-12-10T16:57:58Z; every step success, including "Deploy to GitHub Pages"). It was dispatched by the coordinator on the operator's words (2026-12-10, "Dispatch Pages on main (Recommended)"). The public site answered HTTP 200 at 2026-12-10T16:58:30Z.
- **Failed push run, recorded and not counted:** the push-triggered run `48554766408` on `4c5ccd9c` failed at "Deploy to GitHub Pages" with "No artifacts named github-pages were found", although "Upload Pages artifact" succeeded. It deployed nothing. This is the same failure as HUMAN-H22's push run `48197260399`, which a workflow_dispatch run also replaced. The checklist names the push-triggered run; the green run for this SHA is the dispatched one.
- **Reads** by the coordinator with `gh pr view 489`, `gh api repos/SteveVitali/HarnessHarness/commits/4c5ccd9c…`, `gh run view 48554766408`, `gh run view 48599166034` and `git log --first-parent` against `origin/main` — read 2026-12-10T16:58:30Z — layer: verified.
<!-- agent-drafted:end -->

## Signature   <!-- appended at signing; nothing above is edited or deleted -->

Operator decision (verbatim, received 2026-12-10T17:00:45Z via Claude Code orchestrator session, structured-question dialog): "Confirm H29 done (Recommended)" — verbatim_sha256 `e48b92ec322306e14b73e9d79c975edc8dd136dc3df47818eaed3e44f29de433`
GATE DECISIONS row: 2026-12-10T17:00:45Z — HUMAN-H29
Operator confirmation of agent-drafted text (verbatim, 2026-12-10T17:00:45Z): "Confirm 32f84bafa956 (Recommended)" — covers sha256:32f84bafa956 — verbatim_sha256 `fd093a6f66477a01efe808eca00d16dd0436956d937b9f0a41b64e6446bbb6b4`
Signed by: the operator. Recorded by Claude Code (Opus 5.5) orchestrator session, which does not sign.
