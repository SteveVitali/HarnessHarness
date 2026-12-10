# ADR-0488: Mode-map completeness and frozen-reference classification checks (R8.31)

- **Status:** Proposed — agent-made engineering inside the R8.31 contract (manifest row 381) and its dispatch pre-authorization (GATE DECISIONS 2026-12-09T17:24:28Z, "R8.30 then R8.31 (Recommended)"). Submitted for the operator's acknowledgement; decision 4 records a reading of REQ-LH-030 that the operator may overrule.
- **Date:** 2026-12-10
- **Ticket:** R8.31 (manifest 381, DOCS-7 closing reader and agent-docs refresh)
- **Requirement ids:** REQ-LC-232 (alias REQ-LC-023), REQ-LC-251, REQ-LC-252, REQ-LH-030
- **Spec:** `docs/launch-spec.md` §4.3, §7.1 row R8.31, §7.10, Appendix H; design note 52 §D8 and F14; note 57 C-06; ADR-0460 (the relocation map and its census)
- **Rung (ADR-0024 obligation):** an explicit non-contract note — documentation tooling (Python and shell, stdlib), CI self-tests and living documentation; no `hh-embed/1`, kernel or Rust contract change.

## Context

REQ-LC-232 asks that `docs/README.md`'s mode map list every new page, `docs/style.md`, `docs/assets/` (living, with `generated/` generated) and the write-up. R8.7 met its alias REQ-LC-023 with a scratch script and left the committed checker to this row (`runs/R8.7.md`, AC-26). Since then two rows were written as `living, then historical` (R8.28's write-up, R8.29's kit), the dataset cards (R8.21, R8.22a) had no row, and the vocabulary table never said what a two-part mode means.

REQ-LH-030 asks R8.31 to compare the refresh-repo-docs detector's broken references with three classified sets — Appendix H (a), the R8.6 relocation census (b) and the R8.30 launch-set census (c) — and to fail on any hit outside them. The detector (`check-repo-docs-freshness.sh`, external agent-skills checkout) reports a doc path and a link target per hit, with no line number. At this row's base it reports 238 hits: 236 fall in (a)–(c) and two do not. Neither is in a frozen note: a code span in ADR-0460's body that quotes the link extractor's placeholder target (line 184, landed with R8.6, a day after Appendix H's census; the detector reads it as a link to `target`) and the site path `/about/` in the claims-trace kit fixture `scripts/ci/fixtures/claims-trace/kit.md`.

## Decision

1. **One module, two checkers.** `scripts/docmap.py` reads the mode map as data; `scripts/check-mode-map.sh` (plus `--head`) and `scripts/check-frozen-refs.sh` are its wrappers. Links are read with `docs/build/tools/relocation.py`'s extractor, the one the relocation census uses (CC1). `scripts/check-relocations.sh` keeps its own row parse for its `[living]` leg: its fixtures put entry rows in the vocabulary table, which this module's stricter `| Entry | Mode |` parse does not read, and changing that leg is not this row's scope.
2. **Mode vocabulary.** The modes are the first column of the `| Mode | Meaning |` table, read from the file rather than restated. A mode cell is one of them or a scheduled transition `<mode>, then <mode>` between two different ones; the first is the current mode. `docs/README.md` now says so under the table.
3. **Completeness.** Human-facing means every tracked `*.md` except test inputs (`crates/<c>/tests/`, `crates/<c>/fixtures/`, `scripts/ci/fixtures/`). A file is mapped by a row linking it, a row linking an ancestor directory, or by being a relocation-map `from` (then a `redirect` row must exist). Each page of the claims register's `readme`, `reader` and `write_up` surfaces needs a row of its own (CC10: the list is read from the register), and `docs/assets/` and `docs/assets/generated/` must carry `living` and `generated`. The dataset cards gain a `historical` row; the foreign answer corpora move from `append-only` to `generated`, because R5.10 regenerated both in place.
4. **Reading of REQ-LH-030.** Its subject is "the detector-flagged references inside frozen notes", so the fail rule binds hits in frozen files: such a hit outside (a)–(c) fails. A hit in a living (or unmapped) file always fails. A hit in an append-only, historical or generated file or a test input is not a frozen-note reference; it fails too unless `scripts/ci/doc-refs.allow` dispositions it (`path<TAB>reference<TAB># reason`, the `relocation-literals.allow` form), and a stale line fails. The allow list may not name a living or frozen file, so it cannot widen (a)–(c). It holds the two hits above.
5. **Where the comparison runs.** The detector lives outside the repository, so `check-frozen-refs.sh` takes `--detector REPORT` or runs the detector from `AGENT_SKILLS_ROOT`; with neither it exits 2 with `skipped(…)`, never a pass. CI runs both checkers' self-tests over fixtures and `check-mode-map.sh` in both modes; the comparison itself runs at a docs refresh and its JSON goes in the run record.

## Consequences

- A new page without a mode-map row fails CI on a docs-only head, as do an undocumented mode label and a row whose link is dead.
- A new broken reference anywhere the detector looks fails the comparison until it is fixed, classified by a new dated record, or (outside living and frozen files) dispositioned with a reason.
- The comparison is not a CI gate; a docs refresh owns it (this row, and DOC8.1 after launch).

## Alternatives considered

- **Fail on every hit outside (a)–(c), with no allow list.** The literal reading. The two hits sit in a landed ADR body and a test fixture; neither can be edited to remove them without rewriting an append-only record or changing a fixture the claims-trace self-test needs, so the row could never pass.
- **Ignore hits outside frozen files.** It passes today but lets a later broken link in an ADR or record go unreported.
- **Reimplement the detector in the repository so CI can run it.** A second implementation of an external tool, which would drift from the one the spec names.
- **Extend `check-relocations.sh`'s `[mode-map]` leg.** It would mix the relocation contract with map completeness and change that checker's fixtures.

## Revisit trigger

Reopen when the operator rules that REQ-LH-030's fail rule covers every detector hit (decision 4), when a third classified census is committed, when the detector reports line numbers (so (a) can be keyed by line), or when `docs/README.md` gains a mode or a mode-cell form outside decision 2.
