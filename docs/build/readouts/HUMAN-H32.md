# HUMAN-H32 readout — merge checkpoint 2e (launch candidate after the removability carve-out and the `hf_token` shape)
Status: DONE   <!-- the ONLY line that may change: → DONE | DECLINED (Round-8 HUMAN rows; never PARTIAL) -->

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is
> approval.

## Criterion (verbatim)

From the spec, §7.3.2, the HUMAN-H23 row (merge checkpoint 2; launch candidate), which this row applies to the stack through R8.31d (contract 382h; GATE DECISIONS 2026-12-14T17:52:44Z):

> trigger: R8.31 landed · exit: the stack merged; the launch-commit candidate SHA and the Pages run recorded · withheld until done: the acceptance run (public URLs)

## Evidence (per item: source, `date -u` of the read, layer reached)
- Launch-commit candidate SHA `3d6472a67527f756e2babd10a69bc505d18bc981` (merge of PR #493 at `65ec6836`) — `gh pr view 493`, `git log` on `origin/main` — read 2026-12-15T06:17:03Z — layer: verified
- First-parent history `09e64b2c..3d6472a6` is two two-parent PR merge commits (#492, #493) — `git log --first-parent` on `origin/main` — read 2026-12-15T06:17:03Z — layer: verified
- Candidate tree holds R8.31d's carve-out, self-test, `hf_token` shape and tests, and #492's pin — `git show`/`git cat-file` — read 2026-12-15T06:17:03Z — layer: verified
- CHANGELOG.md equal to `09e64b2c`'s — `git diff --quiet` rc 0 — read 2026-12-15T06:17:03Z — layer: verified
- Pages run `49477777265`, push on `3d6472a6`, success (deploy step success); site HTTP 200 — `gh run view`, `curl` — read 2026-12-15T06:17:03Z — layer: verified
- README.md unchanged against `5c686543` (information only) — `git diff --quiet` rc 0 — read 2026-12-15T06:17:03Z — layer: verified

<!-- agent-drafted:begin sha256=8ed469b92dbb034ef6e32c82622c0fca2d35b8c46225612ab77923b115419b02 -->
HUMAN-H32 (merge checkpoint 2e, launch candidate after the removability carve-out and the `hf_token` shape): the stack through R8.31d is merged into `main` with merge commits, on top of Dependabot #492.

- **Launch-commit candidate SHA:** `3d6472a67527f756e2babd10a69bc505d18bc981`, the merge commit of PR #493 (R8.31d) at head `65ec6836`, merged 2026-12-15T06:15:51Z by the merge poller after all four checks were green at that head (CI run 49471539885; operator approval 2026-12-15T06:14:48Z, "Merge #493 via poller (Recommended)"). It supersedes HUMAN-H31's candidate `09e64b2c` as the commit R8.32 attempt 5 runs at; HUMAN-H31 stays DONE.
- **Merge commits only:** the first-parent history `09e64b2c..3d6472a6` is two two-parent PR merge commits: #492 (`43c65d5b`, parents `09e64b2c` and `3a9ed318`), then #493 (`3d6472a6`, parents `43c65d5b` and `65ec6836`). No squash and no non-merge commit.
- **Candidate tree:** contains R8.31d's facade carve-out (`FACADE_EDGES`) in `scripts/check-removability.sh`, its self-test `scripts/ci/test-check-removability.sh`, the `hf_token` shape (`HfToken`) in `crates/hh-secrets/src/patterns.rs` with its tests `crates/hh-secrets/tests/r8_31d.rs`, and #492's pin `taiki-e/install-action@b1bff72f9b577aab3eca17ec2d85fb5926c2c457 # v2.90.19` in `.github/workflows/ci.yml`.
- **CHANGELOG:** `git diff --quiet 09e64b2c 3d6472a6 -- CHANGELOG.md` exits 0 (main's `[0.2.0]` line kept).
- **Pages run for that SHA:** run `49477777265` (workflow `pages`, event `push` on `main`, headSha `3d6472a6…`, conclusion success, completed 2026-12-15T06:16:40Z; step "Deploy to GitHub Pages" success). It was triggered by the merge itself; nothing was dispatched. The public site answered HTTP 200 at 2026-12-15T06:17:03Z. The push-triggered CI run 49477777019 was still in progress at that read; R8.32 re-reads CI at the launch commit (L-9).
- **README (for information only):** `git diff --quiet 5c686543 3d6472a6 -- README.md` exits 0 (unchanged). R8.32 attempt 5 makes the L-5 carry check itself; this line decides nothing.
- **Reads** by the coordinator with `gh pr view 493`, `gh run view 49477777265`, `gh run view 49477777019`, `git log --first-parent` and `git show`/`git cat-file` against `origin/main`, and `curl` of the public site — read 2026-12-15T06:17:03Z — layer: verified.
<!-- agent-drafted:end -->

## Signature   <!-- appended at signing; nothing above is edited or deleted -->

Operator decision (verbatim, received 2026-12-15T06:17:52Z via Claude Code orchestrator session, structured-question dialog): "Confirm H32 done (Recommended)" — verbatim_sha256 `fb4736612bb3b29f89427b7789c66b433c771a10b3e6f12002ae07f563d4ff9a`
GATE DECISIONS row: 2026-12-15T06:17:52Z — HUMAN-H32
Operator confirmation of agent-drafted text (verbatim, 2026-12-15T06:17:52Z): "Confirm 8ed469b92dbb (Recommended)" — covers sha256:8ed469b92dbb — verbatim_sha256 `99bff8664826475f5c1fc1db4def664838fc7a76f421d1a5bee38eae87f05d9f`
Signed by: the operator. Recorded by Claude Code (Opus 5.5) orchestrator session, which does not sign.
