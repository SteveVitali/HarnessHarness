# ADR-0521: Check scripts clone with plain `git clone`, and check 7 refuses any command piped into an early-stopping `grep`

- **Status:** Proposed — carries out GATE-G56 (GATE DECISIONS 2027-01-02T03:17:04Z; item 3 is option (a)). The rest is agent-made engineering inside R10.1's contract. An agent wrote this record and does not sign.
- **Date:** 2027-01-02
- **Ticket:** R10.1 (manifest 428)
- **Requirement ids:** none owned. DF rows: DF-R9.19-1, DF-R9.19-2; opened: DF-R10.1-1.
- **Spec:** contract `docs/tickets/428_R10.1__check-script-hygiene.md`; planning record `docs/build/planning/2027-01-02_round10-decomposition.md` §§ Item 1 and Item 2. ADR-0520 is widened; ADR-0362 (CI modes) and ADR-0483 (temp files) are unchanged.
- **Rung (ADR-0024 obligation):** an explicit non-contract note. This is shell and Python (stdlib) check tooling. It makes no `hh-embed/1`, kernel or schema-export change.

## Context

1. Ten check scripts test a commit in a clean clone, made with `git clone --no-hardlinks`. Each run copied 2.25 GiB of history beside 0.57 GiB of files. No record gives a reason for the option.
2. ADR-0520 stopped `printf` and `echo` from being piped into a reader that stops early. 18 pipelines in 12 files still piped another command into `grep -q`. Under `pipefail`, a match can then read as a failure.

## Decision

1. **The clone rule.** A script that clones this repository for a check uses plain `git clone`. On one disk, Git hard-links the history, and a run allocates 1.8 MiB of it. Where a link isn't possible (another disk, or a shallow source), Git copies as before.
2. **The one condition.** Nothing may change files or modes under a clone's `.git/objects`. The clone shares those files with its source. Git itself never rewrites an object in place: it writes new files and unlinks old ones. R10.1's run ledger lists what each of the ten scripts runs on its clone; none breaks the condition.
3. **Check 7 refuses any producer.** In `scripts/ci/check-ci-gating.sh`, any command piped into `grep`, `egrep` or `fgrep` with a quiet, max-count or file-name option is refused, and `printf` or `echo` into `head` still is. There is no allowlist. For a group, a loop or a subshell before the pipe, the message names its closing line, where the pipe is.
4. **The idiom, for a command.** `if value=$(command) && grep -q <options> <pattern> <<<"$value"`, or the same before `||` or a further `&&`. Tested this way, a failing producer makes the condition false, as it did under `pipefail`, and `set -e` doesn't end the script at the assignment. As a statement whose result nobody tests, the `&&` form hides the producer's failure from `set -e`; put the assignment and the `grep` on two lines there. All 18 converted lines are tested. Where the producer's status is ignored on purpose, as in `gce-backend.sh`, the here-string takes `"$(command)"` directly.

## Consequences

- **What the Phase-4 review found about linked clones.** A commit in the clone can change the modification time of shared object files in the source, not their bytes. `chmod u+w` followed by an in-place write to a pack in the clone **did corrupt the source's pack**. Git's read-only mode blocked the same write without the `chmod`. So a script that must do either needs `--no-hardlinks` and a comment that says why.
- **No check refuses `--no-hardlinks`.** Its return would cost disk, not correctness.
- **Each run still writes about 0.6 GiB,** the working tree. Running these checks side by side on a nearly full disk is still not promised.
- **Check 7's limits.** ADR-0520's list still holds, except for its first and fifth entries (groups, and producers other than `printf` and `echo`), which are now covered for `grep`. It also doesn't see `grep` behind `sudo`, `timeout` or `xargs`, `zgrep`, or `while read …; do grep -q`. Nor does it see a `grep` that isn't the first command on the receiving side: `cmd | { read -r x; grep -q y; }`, or a function that runs `grep`. None of these occurs in the tree today. It can also refuse a `grep` that has its own input inside a group fed by a pipe; that fails loudly.
- **Other early-stopping readers stay outside it:** `head` after a command other than `printf` or `echo` (66 pipelines in 29 files), `sed q`, `awk … exit` and `read`. GATE-G56 item 3 logs them as open, in DF-R10.1-1. So the claim that no shell check can fail at random on a broken pipe stays withheld.

## Alternatives considered

- **`git worktree add`:** writes into the shared git folder, and a killed run leaves an entry there.
- **`git clone --shared`:** the clone breaks if the source drops an object.
- **`--depth 1`, or `git archive`:** some checks read history.
- **`grep … >/dev/null` instead of `-q`:** GNU `grep` also stops at the first match when its output is `/dev/null`.
- **A plain `value=$(command)` on its own line:** under `set -e` it can end the script where the pipeline didn't.

## Revisit trigger

A script needs to write under a clone's `.git/objects`; a red run of a check under `scripts/` that names a broken pipe; or the next edit of a file that DF-R10.1-1 lists.
