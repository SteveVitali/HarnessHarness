# ADR-0486: The reproduce guide, the write-up draft and its dating recipe (R8.28)

- **Status:** Proposed — agent-made engineering inside the R8.28 contract (manifest row 378) and its dispatch pre-authorization (GATE DECISIONS 2026-12-09T07:13:36Z, "Dispatch R8.28 (Recommended)"). Submitted for the operator's acknowledgement; decision 4 closes DF-R8.20-1 on its exit text with the per-task grid linked rather than exported.
- **Date:** 2026-12-09
- **Ticket:** R8.28 (manifest 378, reproduce guide and dated write-up, DOCS-6)
- **Requirement ids:** REQ-LC-226, REQ-LC-227 (owned); REQ-LC-230 (merged-with REQ-LE-107, whose own hook this row discharges); REQ-LC-234's G8 remainder (DF-R8.20-1); REQ-LC-255's write-up link (DF-R8.19-3); note 52 §D1.2's reproduce links (DF-R8.24-1)
- **Spec:** `docs/launch-spec.md` §4.3 (REQ-LC-226, 227, 230), §6.2 (REQ-LE-107), §7.1 row R8.28; design note 52 §D3.4, §D3.7, F8; split review SR-05; ADR-0465 decision 6 (the register's surfaces); ADR-0473 decision 2 (G8 deferred to the write-up)
- **Rung (ADR-0024 obligation):** an explicit non-contract note — reader documentation, documentation tooling (shell and Python, stdlib), the site generator's docs-figure export and a CI self-test; no `hh-embed/1`, kernel or Rust contract change.

## Context

REQ-LC-230 puts the write-up at `docs/results/YYYY-MM-DD-first-results.md`, dated at the launch signature by a dating-only commit that the operator merges after it (Q-L69). Until then the page is a living draft, so it needs a file name before it has a date, and the dating commit needs a recipe whose change can be checked line by line. The contract requires that recipe to discover inbound links rather than list them, because the launch kit that links the write-up is written after this row (SR-05).

§D3.7 lists four exported figures for the write-up. ADR-0473 decision 2 exported only the shrinkage pair and deferred the dot-whisker figure with the external markers, the per-task grid and the cost figure to this row (DF-R8.20-1), after the external unit's publication. That unit was published under GATE-G43. The per-task grid, unlike the others, is an HTML table on the site, not a chart of the kit.

REQ-LC-227 lets the reproduce guide claim equality with the deployed site only once the source-commit fix and a committed deploy record exist. Both exist now: the site prints its source commit, and R8.27 committed the VD-1 record for the v0.2.0 release commit.

## Decision

1. **The draft's file name is the placeholder itself.** The draft is committed at the literal path `docs/results/YYYY-MM-DD-first-results.md`. It matches the claims register's `write_up` glob (`docs/results/*-first-results.md`), so the reader-docs check and the claims trace read it as the write-up before and after dating, and it cannot be mistaken for a dated page.
2. **One dateline line.** The draft carries exactly one line of the form `*Dateline: …*`, with a fixed undated text. Dating replaces it with a fixed dated text that names the date and says the page is historical from then on, with dated addenda at the end. The page's `## Addenda` section exists from the start, so dating changes no other line.
3. **The recipe, `scripts/launch/date-writeup.sh`.** Apply renames the draft with `git mv`, sets the dateline, rewrites every inbound link in the work tree and stages all of it, so a plain commit records the whole change; `--dry-run` prints the same change as a diff and writes nothing; `--check` compares a base revision (default `HEAD`) with a commit (`--rev`) or, without `--rev`, with the work tree, and fails unless the change is exactly the rename, the dateline line and lines whose only change is a link's file name, and no living link still names the draft. A work-tree check against any base but `HEAD` refuses while the tree has uncommitted changes, so unstaged edits cannot make an incomplete commit pass. A link is a Markdown inline or reference target (bare or in angle brackets), an HTML `href` or `src`, or a bare URL, and it counts only when its path resolves to the draft. A date must be a real calendar date. Candidates are found with `git grep`, never from a list. Historical, frozen and append-only trees (the build records, tickets, decision records, design and research notes, program records, publication records, the specs and CHANGELOG) are never rewritten; a link there is reported as kept. A plain mention of the path in prose or code is not a link and stays. Code is not protected, because the site's configuration may come to link the write-up; the self-test spells the draft's name in two pieces so that it is never a candidate, and its real-tree leg fails if a dry run would rewrite anything outside the documentation. Nothing is committed: the coordinator prepares the commit on the operator's instruction and the operator merges it (HUMAN-H25). The self-test `scripts/ci/test-date-writeup.sh` runs in CI's self-test step.
4. **The figures.** `build.py --export-figures` now exports three light and dark pairs, read from the committed `phase4.json` and `external.json` site data: the shrinkage figure (unchanged bytes), chart (a′) for phase 2's ten tasks with the external board's rows in the outline register (`rates-p2-external-*`), and the P4-C spend panel (`spend-p4c-*`, the chart the home's third card draws). The export refuses when either unit is not live, so it never writes a figure for an unpublished unit. The per-task grid stays a site table: the write-up links the site's per-task page instead of an image, because §D3.7 admits exported site charts only and the grid has no chart to export. DF-R8.20-1's exit (each figure the write-up shows is exported, drift-checked and covered by the `figdrift` mutations) holds, so the row closes with this decision cited.
5. **No numeral outside a generated block in the write-up.** The summary is the README's `findings` block; each finding is its `result:` block, rewritten by `build.py --result-blocks`. Hand-written text spells counts out, carries no date in its prose (the dateline is the page's only date), and quotes no pre-registered statement and no figure of the external board, so the claims trace finds no untraced numeral on the page (REQ-LC-230's audit) without a `cl:` marker. The external board's rows appear only in the exported figure, with the external-reference wording beside it.
6. **Deploy equality is a recorded check, not a claim.** The guide's step four runs `scripts/site/verify-deploy.py` at the commit the site names as its source, writing the record under the reader's ignored `target/` directory, and points at the committed VD-1 record for the release commit. The guide states equality only as that check's verdict.
7. **Step eight replays through EX-01's battery.** §D3.4 asks for `hh` export, verify and replay on a recorded run, "EX-01's legs". The guide runs EX-01's own command, `cargo test -p hharness --test r5_29 ex01`, which drives the same `hh-embed/1` calls through a scratch store and needs no installed binary. Step seven's online check re-fetches the board for the earlier external record, whose per-task counts the record the site shows takes over; the guide says so.

## Consequences

- The dating commit's whole change is mechanical and checkable: `date-writeup.sh --check <date> --base HEAD~1 --rev HEAD` on that commit is HUMAN-H25's evidence that it is dating-only, and R8.29's acceptance dry-runs the recipe over the kit.
- After dating, the register glob, the reader-docs check and the claims trace keep reading the page with no change. Link text never carries the placeholder, so no link text goes stale.
- `docs/assets/generated/` holds six files; the `figdrift` leg mutates an edited and a missing file of the new pairs as well as the old.
- A link to the draft inside a protected record keeps naming the draft after dating, by design; such records describe their own date.
- Adding a figure to the write-up later means adding it to `phasefigs.FIGS` and regenerating, or linking the site.

## Alternatives considered

- **An undated name such as `draft-first-results.md`.** Rejected: it would not match the register glob without a register change, and the rename would also have to change the glob.
- **A hard-coded list of inbound files.** Rejected by the contract (SR-05): the kit does not exist yet.
- **Rewriting every textual mention of the path.** Rejected: frozen and historical records name the template path on purpose, and a mention in prose is not a link.
- **Exporting the per-task grid as a new SVG renderer.** Rejected: it would be a new drawing, not an exported site chart, with its own review burden; the site's table is the record readers can inspect.
- **Quoting the §8.8 statements in the write-up with `cl:` markers.** Rejected for now: the generated sentences carry the outcomes, and the how-experiments-work page already quotes both statements verbatim.

## Revisit trigger

Reopen when the write-up is dated (HUMAN-H25), when R8.29's kit links the draft in a form the recipe does not recognize, when the site gains a per-task chart that could be exported, or when the deploy record's schema or the site's source-commit receipt changes.
