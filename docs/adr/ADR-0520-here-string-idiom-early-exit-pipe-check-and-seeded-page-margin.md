# ADR-0520: Here-strings instead of `printf` pipes into early-stopping readers, a lint that refuses the form, and a stated margin for the seeded trial page

- **Status:** Proposed — carries out the operator rulings of GATE-G55 items 5 and 6 (GATE DECISIONS 2026-12-31T20:14:12Z; signature 2026-12-31T21:53:54Z). The rest is agent-made engineering inside R9.19's contract.
- **Date:** 2027-01-01
- **Ticket:** R9.19 (manifest 426)
- **Requirement ids:** none owned. DF rows: DF-CAP9.1-3, DF-CAP9.1-4; opened: DF-R9.19-1.
- **Spec:** contract `docs/tickets/426_R9.19__script-test-robustness.md`; planning record `docs/build/planning/2026-12-31_round9-insert-r919.md`; ADR-0362 (CI modes) and ADR-0483 (temp files), both unchanged.
- **Rung (ADR-0024 obligation):** an explicit non-contract note. This is shell and Python (stdlib) check tooling. It makes no `hh-embed/1`, kernel or schema-export change.

## Context

Two checks could turn CI red without a fault in the tree.

1. Bash's `printf` and `echo` write one line at a time. When `grep -q` matches early and exits, the next write breaks the pipe, and `set -o pipefail` turns a match into a failure. 66 pipelines in 21 files under `scripts/` had this form.
2. `test-check-site.sh` seeds first-pass fixture pages whose largest trial page sat at its 12,288-byte gzip cap, so a few bytes of change put it over.

## Decision

1. **One idiom: a here-string.** `grep -q <options> <pattern> <<<"$value"`, always quoted. It has no pipe, so nothing can break, and it keeps every option and pattern. DF-R8.34-2's `case` match in `test-check-release-workflow.sh` stays, pinned by its own test; `case` can't express `-E`, `-x` or `-v`.
2. **One check, with no allowlist.** Check 7 of `scripts/ci/check-ci-gating.sh`, full lint only, so `ci.yml` needs no change. It reads every shell file under `scripts/` that sets `pipefail`, or that sets no option itself, as a sourced library does. It fails on `printf` or `echo` piped straight into `head`, or into `grep`, `egrep` or `fgrep` with a quiet, max-count or file-name option. It is a small shell reader in Python, so quoting, comments, heredocs, `case` patterns and `$(…)` are followed instead of guessed at. A file whose quoting it can't follow fails, and so does a `scripts/` folder in which it read no file. A file that sets options without `pipefail` is left out, unless it also turns one off: a library that does so still runs under its caller's `pipefail`.
3. **The seeded page has a stated margin.** The battery keeps only the transcript file of each seeded attempt, in its throwaway copy. It asserts that the largest seeded trial page stays at least 128 bytes under the cap. `check-site.sh` stays the only owner of the size rule: its `ok [budgets]` line now names the largest trial page, its size and its cap, and the battery reads that line.
4. **The seed commit is repeatable.** Its dates are fixed and bytecode is removed before `git add`, because trial pages print the commit id and a `.pyc` stores its source's copy time.

The cap, the `gzip` call, every other budget and the public fixture are unchanged.

## Consequences

- **The idiom's limit.** Bash 3.2 puts a here-string in a short-lived private temp file. Where it can't write one, it prints an error and `grep -q` returns 1, the same as "no match". Don't use it on a value that holds a credential.
- **An empty or newline-ended value.** `printf '%s'` gives `grep` one empty line fewer than a here-string does. That matters only with `-v` or a pattern that matches an empty line; no converted line has either.
- **The check's limits.** It doesn't see:
  - a pipe whose producer is a whole group or loop (`{ …; } | grep -q`);
  - code inside a string given to `eval` or `bash -c`, or in a quoted heredoc;
  - an option held in a variable;
  - other early-stopping readers, such as `sed q`, `awk … exit` or `read`;
  - producers other than `printf` and `echo`. 18 such pipelines remain, in DF-R9.19-1;
  - shell outside `scripts/`.
- **The margin** is 251 bytes at this commit on Python 3.15.2. The known spread is about 18 bytes: up to 13 from gzip's default level (6 in Python 3.15, 9 in Python 3.9) and about 5 from the commit id. A larger template, style or script change can still reach 128 bytes, and then the battery fails with the numbers in its message instead of failing at random.

## Alternatives considered

- **Turning `pipefail` off around the check**, or `|| true`: hides real failures of the producer.
- **`grep … >/dev/null` without `-q`**: reads all input, but nothing marks why, and `-q` would come back.
- **A regular expression for the check**: misses pipes split over lines and options after the pattern, and flags quoted text.
- **Raising the cap, or fixing the gzip level**: changes what the check accepts.
- **Smaller public fixtures**: public surface.

## Dated note — 2027-01-02T03:32:58Z (R10.1, manifest 428; the revisit trigger answered)

R10.1 edited the files DF-R9.19-1 lists, which fires this record's third trigger. ADR-0521 answers it: the 18 remaining pipelines are converted, and check 7 now refuses any command, groups and loops included, piped into an early-stopping `grep`. The first and fifth limits above no longer hold for `grep`. The idiom, the seeded page's margin and the other limits stand.

## Revisit trigger

A red run of a check under `scripts/` that names a broken pipe; the seeded page's margin reaching under 192 bytes on a CI leg; or the next edit of a file that DF-R9.19-1 lists.
