# HUMAN-H33 readout — merge checkpoint 2f (launch commit after the kit authorship correction)
Status: DONE   <!-- the ONLY line that may change: → DONE | DECLINED (Round-8 HUMAN rows; never PARTIAL) -->

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is
> approval.

## Criterion (verbatim)

From the spec, §7.3.2, the HUMAN-H23 row (merge checkpoint 2; launch candidate), which this row applies to the stack through R8.32f (contract 383b):

> | **HUMAN-H23** (merge checkpoint 2; launch candidate) | operator | R8.31 landed | the stack merged; the launch-commit candidate SHA and the Pages run recorded | the acceptance run (public URLs) |

## Evidence (per item: source, `date -u` of the read, layer reached)
- Merge of PR #495 and first-parent history — `gh pr view 495`, `git log --first-parent` on `origin/main` — read 2026-12-15T20:32:37Z — layer: verified
- Changed files and `nondocs-tree` values against `3d6472a6` — `git diff --name-only`, `scripts/ci/fast-path.sh` — read 2026-12-15T20:32:37Z — layer: verified
- Pages run 49640425886 and the live site — `gh run view`, `curl` — read 2026-12-15T20:32:37Z — layer: verified
- Push CI run 49640425930 — `gh run view` — read 2026-12-15T20:32:37Z — in_progress; no conclusion claimed

<!-- agent-drafted:begin sha256=ec21d740beb2d6056649b522d8dc4f86314d1fb261d9f8b30921d137323e331a -->
HUMAN-H33 (merge checkpoint 2f): the stack through R8.32f is merged into `main` with merge commits. The new launch commit is `167e1fd5cd9eb9b292902168b422962d8696fd90`, replacing `3d6472a6`.

- **New launch commit:** `167e1fd5cd9eb9b292902168b422962d8696fd90`, the merge of PR #495 (R8.32f) at head `5679825e22e81a68219020e9faa114a54ab0c68b`, by the factory poller at 2026-12-15T20:31:13Z. The operator approved it on conditions (2026-12-15T19:00:59Z, "Start, and merge via poller when green (Recommended)"). The coordinator checked them before the merge: all 4 CI jobs green at that head (run 49632155089, in the docs-only fast path, so without Build and Test), the diff matches the plan, and nothing outside `docs/` changes.
- **Merge commits only:** after `3d6472a6`, the first-parent history is two two-parent PR merges: #494 (`91549f47`, parents `3d6472a6` and `9774f34d`) and #495 (`167e1fd5`, parents `91549f47` and `5679825e`).
- **Files changed since `3d6472a6`, outside `docs/build/`, `docs/tickets/` and `docs/adr/`:** `docs/launch/README.md`, `docs/launch/courtesy-note.md`, `docs/launch/hn-brief.md` and `docs/launch/x-thread.md`. Those are the kit files R8.32f names, and nothing else.
- **No code change:** `bash scripts/ci/fast-path.sh nondocs-tree` prints `13b3859ad9cc5339e24d25f11e36701561ff08ce8128b3ae4fa9315dc68d1a4f` for both commits. `README.md` and `CHANGELOG.md` are unchanged.
- **Pages run for that commit:** 49640425886 (event `push`, conclusion success, completed 2026-12-15T20:32:09Z). The public site answered HTTP 200 and prints source commit `167e1fd5cd9e`.
- **Push CI run for that commit:** 49640425930, read as in_progress at 2026-12-15T20:32:37Z. Its conclusion is not claimed here; R8.32g reads it for L-9.
- **Merge freeze:** the poller holds every other HarnessHarness PR, Dependabot included, until the coordinator reports that R8.32g has finished.
<!-- agent-drafted:end -->

## Signature   <!-- appended at signing; nothing above is edited or deleted -->

Operator decision (verbatim, received 2026-12-15T21:05:26Z via Claude Code orchestrator session, structured-question dialog): "Confirm H33 done, with ec21d740beb2 (Recommended)" — verbatim_sha256 `fcff85318827178b80d015673dc297f11c95f7f79d156b2422680408b4644e68`
GATE DECISIONS row: 2026-12-15T21:05:26Z — HUMAN-H33
Operator confirmation of agent-drafted text (verbatim, 2026-12-15T21:05:26Z): "Confirm H33 done, with ec21d740beb2 (Recommended)" — covers sha256:ec21d740beb2 — verbatim_sha256 `fcff85318827178b80d015673dc297f11c95f7f79d156b2422680408b4644e68`
Signed by: the operator. Recorded by Claude Code (Opus 5.5) orchestrator session, which does not sign.
