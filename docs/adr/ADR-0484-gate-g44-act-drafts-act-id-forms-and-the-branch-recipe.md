# ADR-0484: GATE-G44 act drafts — act-id forms, frozen-line timing and the branch recipe (R8.25)

- **Status:** Proposed — agent-made engineering inside the R8.25 contract (manifest row 373) and the dispatch pre-authorization of 2026-12-08T13:41:19Z ("Insert a fix row now (Recommended)"; R8.25 and R8.26 resume under it). Submitted for the operator's acknowledgement at GATE-G44.
- **Date:** 2026-12-08
- **Ticket:** R8.25 (manifest 373, CHANGELOG, doc counts and repository-act drafts)
- **Requirement ids:** REQ-LD-155, REQ-LE-016, REQ-LE-141 (owned); drafts for REQ-LD-150…154, REQ-LD-157, REQ-LD-158 and REQ-LH-040 (owned by R8.1, R8.27 and GATE-G44)
- **Spec:** `docs/launch-spec.md` §5.2 (the GitHub act table, verbatim from note 54 F17), §7.3.1 GATE-G44 row, §7.6.1; note 54 F17–F20; note 56 F20; ADR-0456 Decision 3 (the act-readout grammar)
- **Rung (ADR-0024 obligation):** an explicit non-contract note — a gate readout's act drafts, one read-only shell recipe with its self-test, and records; no `hh-embed/1`, kernel or Rust contract change.

## Context

R8.25 drafts the repository acts of GATE-G44 (GH-1…GH-11, GH-6b, BR-M, BR-U). Each act runs only after a confirmation that enumerates its id, and the executed command must equal the frozen one (REQ-LD-150). The guard checks this only for lines in ADR-0456's grammar, whose act ids are upper-case tokens (`[A-Z][A-Z0-9]*(-[A-Z0-9]+)*`). Four facts did not fit a one-line-per-spec-id reading:

1. GH-8 creates nine labels, GH-9 files one issue per draft, BR-M deletes about 350 branches in batches of at most 50, and BR-U is one act per unmerged branch.
2. GH-6b resolves alerts by number, and the numbers exist only after GH-6 has run. The spec's id `GH-6b` is lower-case, outside the grammar.
3. The BR-M list must be regenerated after HUMAN-H22's merges, so its sha256 cannot be pinned when R8.25 lands (split review SR-16).
4. The state read at drafting differs from note 54 F17's: the homepage already points at the results site (without a trailing slash), the licence reads `apache-2.0`, and Dependabot alerts (`vulnerability-alerts`) are disabled, which GH-11's automated security fixes need.

## Decision

1. **One frozen line per executable unit.** GH-8 is one act whose frozen command joins its nine `gh label create` calls with `&&`. GH-9 is split into `GH-9-01`…`GH-9-09`, one per issue draft, so the operator can confirm or decline each seed. BR-U is `BR-U-1`…`BR-U-6`, one per unmerged branch. BR-M is `BR-M-01`…`BR-M-<k>`, one per batch of at most 50 rows. A confirmation of "GH-9" or "BR-M" without the sub-ids does not cover them; the readout says so.
2. **Frozen at the readout commit, except two families.** R8.25 writes `act-frozen` lines for every act whose command is fully known now. BR-M's lines are printed by `scripts/branch-select.sh --emit-acts` and appended by the coordinator at presentation, together with the committed TSV, its sha256 and its row count. GH-6b's per-alert lines use the ids `GH-6B-<alert number>` (upper-case, inside the grammar). They are appended after GH-6's projected count read, and each needs a confirmation that enumerates it. Nothing in the guard changes.
3. **The branch recipe is a committed, read-only script.** `scripts/branch-select.sh` implements note 54 F18's rule from a scratch bare clone (commit objects only), so the shared clone's remote-tracking refs do not move. Every exclusion is written with its reason. Each BR-M command is a leased atomic push over one slice of the committed TSV, so a branch that moved after selection is refused, not deleted. The script never pushes. `scripts/ci/test-branch-select.sh` runs it against a throwaway origin, including the lease refusal.
4. **Drafts follow the state read at drafting.** GH-1's rollback restores the recorded previous value (`https://stevevitali.github.io/HarnessHarness`) rather than the repository URL. GH-11's frozen command enables Dependabot alerts, then automated security fixes, and its rollback disables both in reverse order. GH-6b resolves the registered fixture and test-literal classes as `used_in_tests` and the dead-token class as `revoked`. Each resolution comment names the class id. An alert that matches no listed class stays open for the operator.
5. **Issue drafts are records.** The nine bodies live under `docs/build/reports/gh-acts/issues/` and are posted verbatim by `--body-file`. Note 54 F19's seeds 8, 11 and 12 are not drafted. Seed 8 (a TypeScript walkthrough) is now covered by `docs/reference.md`. Seed 11 (a compaction plugin) routes into the gated "optional packaged component" lane of `CONTRIBUTING.md`. Seed 12 (a site accessibility pass) has no grounded gap after the site's a11y leg landed. That leaves nine, inside REQ-LD-155's 8–12.

## Consequences

- R8.27 can execute every act through an exact frozen line, and the guard's act legs check it. The operator confirms, by id, one more batch after GH-6, for the GH-6B lines.
- GH-9's sub-ids let a seed be declined without redrafting the others.
- The BR-M list reflects the branch set after HUMAN-H22, as SR-16 requires, and its rollback is the committed TSV (`git push origin <sha>:refs/heads/<name>`).
- Changing a frozen command means a new act id (the guard refuses conflicting frozen commands for one id), never an edit in place.

## Alternatives considered

- **One act id per spec act, with a multi-line command block:** outside the guard grammar, so it would go unchecked (ADR-0456 consequence), or fail the guard as an unparsed act line.
- **Changing the guard to accept `GH-6b`:** a guard change is outside this row's scope, and an upper-case sub-id needs none.
- **Freezing a placeholder BR-M command now:** the executed command could never equal it, and a later real line would conflict with it.
- **Deleting branches through the API one by one** (`gh api -X DELETE …/git/refs/heads/<b>`): not atomic and not leased; note 54 F18 asks the ADR to pick one, and the leased atomic push refuses a moved branch.

## Revisit trigger

- The guard's act-id grammar changes (for example to admit lower-case ids), or a single confirmation is allowed to cover a family of sub-ids.
- GitHub's secret-scanning resolution values, or the projected alert read, change.
- The branch set grows past what batches of 50 handle within one session, or a leased push is refused at execution.
