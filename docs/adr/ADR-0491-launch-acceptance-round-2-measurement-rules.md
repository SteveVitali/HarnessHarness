# ADR-0491: Launch acceptance at 5c686543 — RV-24 by ruling and the measurement rules R8.32 applied (R8.32)

- **Status:** Accepted 2026-12-23T21:23:07Z (GATE-G48 item 2; dated note before the Revisit trigger) — was: Proposed — agent-made inside the R8.32 contract (manifest row 383, with its dated notes of 2026-12-10) and its dispatch pre-authorization (GATE DECISIONS 2026-12-11T06:24:57Z, "Dispatch R8.32 round 2 (Recommended)"). It records how the operator's rulings of 2026-12-10T18:54:40Z ("Fetch-only meets intent (Recommended)", "Measure everything (Recommended)") were applied. It decides nothing for the operator: GATE-G45 is the operator's.
- **Date:** 2026-12-11
- **Ticket:** R8.32 (manifest 383), third attempt, cold-reader round 2 of 3
- **Requirement ids:** REQ-LE-003, REQ-LE-125, REQ-LE-126, REQ-LE-127 (build leg), REQ-LE-130, REQ-LE-131, REQ-LE-132, REQ-LE-133, REQ-LE-136, REQ-LH-019, REQ-LH-029, REQ-LH-045; REQ-LC-249 (merged-with REQ-LE-125); verify leg of REQ-LE-121.
- **Spec:** `docs/program/launch/launch-spec.md` §6.4.1 (the GATE-G45 criterion), §6.4.2 D7.1, §6.1, §6.3, §7.10; contract `docs/tickets/383_R8.32__launch-acceptance.md` and its two dated notes; note 56 F10–F13.
- **Rung (ADR-0024 obligation):** an explicit non-contract note — an acceptance run that writes records and a gate readout draft; no `hh-embed/1`, kernel, Rust or site-generator change.

## Context

R8.32's third attempt measures every GATE-G45 item at the launch-commit candidate `5c68654310b9cf47e59e6f4641f3d18befa1d0d9` (HUMAN-H30). Four points needed a recorded reading:

- REQ-LE-126 and RV-24 ask that each cold-reader session list "a working directory outside the repository". A Claude Code sub-agent inherits the parent session's working directory, and the Agent tool cannot set it. The operator ruled on 2026-12-10T18:54:40Z that a fetch-only tool manifest meets the intent. Contract 383's second note asks this row's ADR to record that as a deviation by ruling.
- The built-in `web-fetch` sub-agent is offered two tools: `WebFetch` and the server-side `advisor` tool (a consult of the same model, `claude-opus-5-5`, with deferred loading). Round 1's record listed `WebFetch` only, but its transcripts show the same two offered tools.
- The F10 battery names `cargo clippy -p <each touched package>`. No crate changed between the v0.2.0 tag (`963dde57`) and the launch commit. Every workspace package changed in Round 8 (`git diff --name-only 001490c1 5c686543 -- crates`).
- Some F10 commands cannot run as written on this host: `cargo deny` is not installed, and `check-living-docs.sh` has no `--head` mode.

## Decision

1. **RV-24 is recorded as met by ruling, not as a literal pass.** The cold-reader record lists, per session, the offered and used tools and the transcript-checked fetch list. Its `working_directory` field states that the directory was inherited from the parent Claude Code session and is a checkout of this repository. Its `rv_24` field reads "met by operator ruling 2026-12-10T18:54:40Z (Fetch-only meets intent)". The GATE-G45 draft repeats this under L-5.
2. **The tool manifest names both offered tools.** It lists `tools_offered: [WebFetch, advisor]` and, per session, the tools actually called (`WebFetch` only, in all seven sessions and in the grader). Validity is unchanged: `advisor` gives no repository, file, shell or search access, so it is not one of the void conditions in REQ-LE-125 or contract 383's second note. The round-1 record is not edited. This ADR and the round-2 record correct its omission.
3. **The validity rule is applied as written.** A session over 6,000 words of fetched text is void, listed, never graded, and replaced by a new session with the same prompt. Four of seven sessions (H, I, J, L) fetched the README, the site home and `docs/reproduce-results.md`, a total of 6,090 words, and are void. Sessions G, K and M are valid at 4,109 words each. Four voids is below the six-void stop. Voids were judged from the transcripts only, before any grading.
4. **The round-2 record name.** The round-2 record is `docs/build/reports/launch/2026-12-11-cold-reader.json`. Its date differs from round 1's (`2026-12-10-cold-reader.json`), so REQ-LC-249's `<date>-cold-reader.json` name applies, and the `-round2` suffix that contract 383 allows is not needed.
5. **The battery's clippy scope is every workspace package.** `cargo clippy --workspace -- -D warnings` is run because every package was touched in Round 8. `cargo deny check` is recorded as `skipped(tool-absent)` and cited from CI run `48704480723` on the launch commit. `check-living-docs.sh --head` is recorded as `n/a` because the script has no such mode. Its working-tree run counts. The ci.yml replay and the battery run at the launch commit in a `git clone --shared`. Each command's rc and counts go in `docs/build/reports/launch/2026-12-11-battery-5c686543.json`.
6. **The terms re-read is time-bound.** REQ-LE-017's terms record was last re-read on 2026-11-30 (the gateway entry on 2026-11-29). R8.32 does not append a retrieval, because `docs/results/` is a public surface and an edit there would re-open the items REQ-LE-136 names. The readout states the date by which a re-read is owed before posting.

## Consequences

- L-5 has a valid round-2 record whose verdict comes only from the blind grader's grades and the unchanged thresholds. RV-24 stays visible as a deviation by ruling.
- A reviewer can see that most sessions that opened a third page went void on budget. The valid sessions read only the two start pages. Their answers were graded against the public pages, and no grade depended on a void session.
- Decision 5 is the plan; it did not all run. The first replay stopped at Test (step 22) on the 10 GiB disk guard. The retry from step 23 was stopped by the coordinator's hold on replays and cargo builds after a disk alert. The battery extras, clippy and removability did not run. The battery record lists each as skipped or stopped with its reason, and none counts as a pass.
- ADR-0490's revisit trigger "A round-2 session that reads README + home + one more page is void on budget" fired: H, I, J and L did exactly that. This ADR records it. Reopening ADR-0490 is the operator's call.

## Alternatives considered

- **Counting the 6,090-word sessions as "about 6,000".** D7.1 says "about 6,000 words", but contract 383's second note makes over 6,000 void. The contract governs.
- **A shell-less custom sub-agent type with a working directory outside the repository.** Not available through the Agent tool, and changing harness configuration is outside this row.
- **Re-reading the terms pages and appending retrievals here.** That edits `docs/results/terms-record.json`, a public surface, after the launch commit.
- **Clippy only for packages touched since the tag (none).** That would run nothing and prove nothing.

> Status note, 2026-12-23T21:23:07Z (GATE-G48; coordinator records the operator's ruling). This ADR is Accepted: GATE-G48 item 2 (operator verbatim "Accept and record them (Recommended)", Claude Code orchestrator session, structured-question dialog, received 2026-12-23T21:08:48Z; LEDGER GATE DECISIONS 2026-12-23T21:23:07Z). Nothing above is changed except the lead of the Status line. Decision 1 (RV-24 met by the operator's ruling of 2026-12-10T18:54:40Z, "Fetch-only meets intent (Recommended)") now rests on an accepted ADR, so REQ-LE-126 reads MET; the human cold-reader waiver of REQ-LE-127 is ADR-0505.

## Revisit trigger

Reopen this ADR in any of these cases:
- The operator rules differently on RV-24, or the Agent tool gains a working-directory option.
- A later round's session is void for a reason other than budget, or the void count reaches six.
- The `web-fetch` agent type's offered tools change.
- GATE-G45 is presented more than 14 days after the terms record's latest retrieval.
