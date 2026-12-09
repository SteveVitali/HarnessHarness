# ADR-0485: Release acts REL-1…REL-4 — frozen forms, the tag-date commit and passed-gate citations (R8.26)

- **Status:** Proposed — agent-made engineering inside the R8.26 contract (manifest row 374), the dispatch pre-authorization of 2026-12-08T13:41:19Z ("Insert a fix row now (Recommended)") and the operator ruling of 2026-12-08T21:56:46Z ("Tag date at release (Recommended)"; "Deferral for R8.26 (Recommended)"). Submitted for the operator's acknowledgement at GATE-G44.
- **Date:** 2026-12-08
- **Ticket:** R8.26 (manifest 374, version bump, pre-release evidence and release act rows)
- **Requirement ids:** REQ-LD-122, REQ-LD-128 (owned); REQ-LD-020, REQ-LD-021, REQ-LD-023 (merged-with aliases whose own hook this row discharges); drafts for REQ-LD-127, REQ-LD-136, REQ-LD-137, REQ-LD-138 and REQ-LH-042 (owned by R8.5 and R8.27)
- **Spec:** `docs/launch-spec.md` §5.1, §5.2 (REQ-LD-127, REQ-LD-136…138), §7.3.1 GATE-G44 row, §7.10 REQ-LH-042; note 54 F12, F13, F20; ADR-0456 Decision 3 (the act-readout grammar); ADR-0459 (release binaries, publish and rollback); ADR-0484 (act-id forms and frozen-line timing)
- **Rung (ADR-0024 obligation):** an explicit non-contract note — a gate readout's act drafts, a release-tooling checker rule and records; no `hh-embed/1`, kernel or Rust contract change.

## Context

R8.26 bumps the workspace to 0.2.0 as the last code change before the tag and appends the release acts REL-1…REL-4 to the GATE-G44 readout R8.25 drafted. Four facts shape those acts and one checker rule:

1. The operator ruled on 2026-12-08T21:56:46Z that the CHANGELOG `[0.2.0]` heading takes the tag date when the tag is made ("R8.26 or R8.27, recorded"). R8.26 does not make the tag (R8.27 does, under REL-2), and the tag date is not known when the GATE-G44 confirmations are given. The heading change is a commit that must reach `main` before REL-1, because REL-1 builds the archives (which carry `CHANGELOG.md`) at the SHA the tag will name (REQ-LD-136).
2. That commit moves `main` after the readout is presented, so a REL-2 command that names a literal SHA cannot be frozen before the confirmations. A command frozen later would need a second confirmation batch.
3. `scripts/publish-order.sh --publish` (R8.5) accepts a REL-4 confirmation only as a note 54 F20 entry in a `## Confirmations` section (`- act REL-4 · Operator: … · UTC: … · Channel: … · Verbatim: "…" · verbatim_sha256: …`). The supplement guard checks executions against ADR-0456's `**act-confirmation**` lines. The two grammars differ, and changing the script now would be a code change after the bump.
4. `scripts/changelog-candidates.py` (R8.5) counted a gate as landed when its readout file existed, so a CHANGELOG bullet citing the PENDING GATE-G44 would pass `check-changelog.sh` (DF-R8.25-1). The operator ruled that a cited gate needs a PASSED readout or a GATE DECISIONS row. Seven early readouts (GATE-G1…G4, GATE-G6, HUMAN-H7, HUMAN-H8) have no `Status:` line; their outcome lives in GATE DECISIONS.
5. DF-R8.21-1 asks for a listing of every member of every published release asset (v0.1.0 and the new release) against `scripts/dataset-scan.py`'s `CLAUDE_CODE` rule. The new release's assets exist only after REL-1 and REL-2, which R8.27 runs.

## Decision

1. **A cited gate must have passed.** In `changelog-candidates.py`, one function decides whether a `GATE-…` id landed, for both the candidates join and `--check`. A readout with a `Status:` line lands only at `PASSED`, or `SIGNED` (the acceptance gate's signed state in the readout template). That line is authoritative, so a PENDING gate never lands, even beside a GATE DECISIONS row (an act confirmation is a decision row too). A gate whose readout has no `Status:` line, or has no readout, lands only with a GATE DECISIONS row whose ticket cell is the gate id, whose kind is not `pre-authorization` (permission given in advance is not a decision), and which records the word PASSED (an early gate's first reading can be a PENDING disposition). Ticket and HUMAN ids keep the R8.5 rule. The self-test gains seven gate legs and six candidate assertions; ten assertions fail against the R8.5 checker, and each targeted mutant of the rule is refused.
2. **All four release acts are frozen now.** REL-1, REL-3 and REL-4 name no post-presentation value. REL-2 tags `origin/main`, not a literal SHA: `git tag -a v0.2.0 -m "HarnessHarness v0.2.0" origin/main && git push origin refs/tags/v0.2.0`. Its preconditions bind the ref. Immediately before the act, `git fetch origin main` runs, and `git rev-parse origin/main` must equal REL-1's recorded `headSha` and the merged-main SHA. The required checks must be green on that SHA, and its CHANGELOG heading must read `## [0.2.0] — <date -u +%F at REL-2>`. The after-state read checks that the remote tag peels to that SHA. The command uses no `fetch` itself, so the ref it tags is the one the precondition read.
3. **The tag-date commit is R8.27's first act.** It is not an act id: it is a docs-only commit, opened as its own PR and merged by the operator (`mergePolicy: OPERATOR`), that changes only the `[0.2.0]` heading date to the planned tag date. VD-1, REL-1 and REL-2 then follow, all on the same UTC day. If the date rolls over before REL-2, REL-2's precondition fails and the date commit, REL-1 and REL-2 repeat. The bump stays the last code change before the tag (REQ-LD-122).
4. **REL-4 is confirmed in both grammars.** The coordinator records REL-4's confirmation twice, with the same verbatim words and sha256: as an `**act-confirmation**` line that the guard reads, and as an F20 entry under a `## Confirmations` heading that `publish-order.sh` reads. The heading is appended when the confirmation is recorded; nothing after it may start with `## ` until the entry is in place. No script changes.
5. **REL-4 runs from the tag checkout, with a relative readout path.** R8.27 creates a clean checkout of the tag as the sibling `hh-v0.2.0` of the records checkout (the ledger's `buildWorktree`, directory `MetaHarness-harnessharness-r8`), and runs the tag's own script from that checkout's root: `bash scripts/publish-order.sh --publish --from-tag v0.2.0 --confirm ../MetaHarness-harnessharness-r8/docs/build/readouts/GATE-G44.md --act REL-4 --expect-count 50`. The command names no home directory, and the script resolves the relative path before it moves into the checkout.
6. **The new release's asset leg of DF-R8.21-1 is an after-state read.** REL-1's and REL-2's after-state reads list every archive member and test each path with `claude_code_hit` from `scripts/dataset-scan.py`, the one rule (CC1). R8.26 recorded the v0.1.0 leg (4 archives, 16 members, 0 hits).

## Consequences

- `check-changelog.sh` now refuses a CHANGELOG that cites GATE-G44, or any gate, before it passes. The candidates join's `landed` column for a gate now means "passed". Over rounds 5–8 only GATE-G44 changes, from `yes` to `no`. Over rounds 1–4 only GATE-G5 changes: its readout still reads `Status: PENDING` although GATE DECISIONS records it PASSED on 2026-10-16 (retro: LEDGER GATE DECISIONS row of that date). The stale Status line decides, so a citation of GATE-G5 would be refused until its readout is corrected; nothing cites it.
- The operator confirms all four release acts at GATE-G44 in one batch; no second batch is needed for REL-2.
- R8.27 needs one operator merge (the tag-date commit) after HUMAN-H22 and before REL-1. The day-boundary rule can force a repeat.
- REL-4's confirmation is recorded in two places. A mismatch between them (different words or hash) means it is not confirmed.
- The `origin/main` form is safe only with its precondition read. Executing REL-2 without that read is a protocol breach, recorded as such, never a pass.

## Alternatives considered

- **Freeze REL-2 with the merged-main SHA at presentation (the BR-M precedent):** the tag-date commit lands after presentation and changes the SHA, so a second confirmation batch would be needed.
- **Set the heading date in R8.26 or at HUMAN-H22:** the operator ruled that the heading takes the tag date. A date set before the tag day would not be the tag date.
- **Teach `publish-order.sh` the guard grammar:** this would be a code change after the bump, and outside R8.26's scope. It remains a candidate for a later release.
- **Let a GATE DECISIONS row override a PENDING `Status:`:** an act confirmation is recorded as a decision row while the gate stays PENDING, so a cited PENDING gate would pass. The operator's verify text says a self-test citing a PENDING gate fails.
- **Accept any readout `Status:` other than PENDING:** `WITHHELD`, `NOT-PASSABLE` and `SKIPPED-BY-OPERATOR` are not passes.

## Revisit trigger

- `publish-order.sh` learns the guard's `act-confirmation` grammar, or the guard learns the F20 entry. Decision 4 then collapses to one record.
- A readout state other than `PASSED` or `SIGNED` comes to mean a pass, or GATE DECISIONS gains a kind that records a gate's passage differently.
- The operator moves the tag-date commit (Decision 3), or a release is tagged on a branch other than `main`.
