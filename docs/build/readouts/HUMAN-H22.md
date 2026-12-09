# HUMAN-H22 readout — merge checkpoint 1
Status: DONE   <!-- the ONLY line that may change: → DONE | DECLINED (Round-8 HUMAN rows; never PARTIAL) -->

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is
> approval.

## Criterion (verbatim)

From the spec, §7.3.2, the HUMAN-H22 row (merge checkpoint 1):

> trigger: R8.26 landed (PR open) · exit: the stack through R8.26 merged with merge commits (R8.7's PR must not be squashed, Q-L44); the merged `main` SHA and the green Pages run id recorded

This readout discharges REQ-LH-047: R8.7's PR SHALL be merged with a merge commit (no squash), and any stack merge that contains R8.7 SHALL preserve its pure-rename first commit.

## Evidence (per item: source, `date -u` of the read, layer reached)
- Merged `main` SHA `94b4c6ca347a89ab9904832d21f76cc01ed791b1` — `git` on `origin/main` and PR #473 — read 2026-12-09T00:59:16Z — layer: verified
- R8.7 merge commit `6fbd8fe5` and rename commit `5dae65d363`, ancestry and 16/16 pure renames — `gh pr view 441`, `git show -M` — read 2026-12-09T00:59:16Z — layer: verified
- Pages run `48200644274`, success on `94b4c6ca` — `gh run view` — read 2026-12-09T00:59:16Z — layer: verified

<!-- agent-drafted:begin sha256=9378a58d56c71503f2f2780fb9949e573c006ed020958e74c641f78818e8fbff -->
HUMAN-H22 (merge checkpoint 1): the stack through R8.26 is merged into `main` with merge commits.

- **Merged main SHA:** `94b4c6ca347a89ab9904832d21f76cc01ed791b1`, the merge commit of PR #473 (R8.26), with 2 parents. Every first-parent commit on `main` from the R8.7 merge (`6fbd8fe5`, PR #441) through `94b4c6ca` is a two-parent PR merge commit (#441 … #473); none is a squash or a non-merge commit.
- **R8.7 (Q-L44, REQ-LH-047):** PR #441 merged as merge commit `6fbd8fe59362dc33b529b42f4b2f45c66a28a038` (2 parents). Its pure-rename commit `5dae65d363` is an ancestor of `main`: `git show -M --summary` gives 16 `(100%)` renames, and `--stat` gives 16 files, 0 insertions, 0 deletions.
- **Green Pages deploy for that SHA:** run `48200644274` (workflow `pages`, event `workflow_dispatch` on `main`, headSha `94b4c6ca…`, conclusion success; job "build public profile + conditional deploy" success). The operator approved the factory poller to dispatch it.
- **Failed deploy before it, recorded and not counted:** the push-triggered run `48197260399` failed at "Deploy to GitHub Pages", first with "No artifacts named github-pages were found" and then, after one re-run, with "Multiple artifacts named github-pages". It deployed nothing.
- **Reads** by the coordinator with `gh run view`, `gh pr view` and `git` against `origin/main` — read 2026-12-09T00:59:16Z — layer: verified.
<!-- agent-drafted:end -->

## Signature   <!-- appended at signing; nothing above is edited or deleted -->

Operator decision (verbatim, received 2026-12-09T01:01:41Z via Claude Code orchestrator session, structured-question dialog): "Confirm H22 done (Recommended)" — verbatim_sha256 `2588806c71a9c2c65d2d3bd9b262b53bb4dbd620bee93eed24fd59518c18b4d8`
GATE DECISIONS row: 2026-12-09T01:01:41Z | HUMAN-H22
Operator confirmation of agent-drafted text (verbatim, 2026-12-09T01:01:41Z): "Confirm 9378a58d56c7 (Recommended)" — covers sha256:9378a58d56c7 — verbatim_sha256 `cb9cf36dbe8dcc9dbc9e532f6c3ae134895f6dea6d16a1e64ffa2012a2c8c733`
Signed by: the operator. Recorded by Claude Code (Opus 5.5) orchestrator session, which does not sign.
