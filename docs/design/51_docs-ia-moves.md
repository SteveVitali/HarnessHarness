# 51_docs-ia-moves — Docs IA and physical-move design (Q-L5)
Stream: C
Researched: 2026-11-29 (inspection, prototype and runs 20:36Z–20:59Z UTC)
Author: Devin fresh-context subagent (launch program row C2)
Ledger rows covered: C2
Repository baseline: `844f199d` (`main`, #431). Working tree: untracked launch-program files (`docs/launch-brief.md`, `docs/launch-research-ledger.md`, `docs/launch-OUTLINE_TRACE.md`) and wave-1/2 notes under `docs/research/` and `docs/design/`; no tracked file modified. The prototype ran in a detached scratch worktree `/tmp/hh-C2/wt` and an independent `git clone --shared` at `/tmp/hh-C2/clone` (both removed before the row closed).
Confidence overall: high (consumer list, link census, guard and gitleaks behaviour; all prototype-measured); medium (GitHub rendering of anchor-forwarding stubs, external `refresh-repo-docs` tolerance of a new mode label)

This note answers row C2 of the [launch research ledger](../launch-research-ledger.md):
where the frozen program corpus goes, what is left at the old paths, how the frozen
bytes, historical links, checkers and the dispatch guard survive the move, and how the
work is sequenced and recorded. It depends on, and was checked against, the C1 inventory
[50_docs-inventory.md](../research/50_docs-inventory.md) (F13–F17 especially). It refines
C1's REQ-LC-006…014 and 023. The move was prototyped end to end: the 15-file move, 16
stubs, a relocation map, a guard resolver and every consumer update ran green against the
`844f199d` baseline (F10).

### F1 — Move set, target tree and the files that stay
Claim: Fifteen tracked program files move unchanged under `docs/program/<program>/`, keeping their basenames; `docs/experiments.md` is renamed to `docs/examples.md`; the launch set moves later; the notes trees, `spec/` and root `research/` do not move.
Status: VERIFIED (inventory, digests); UNVERIFIED (the tree is a design proposal)
Evidence kind: source inspection + recorded execution + design proposal
Evidence: `git ls-files docs/*.md` at `844f199d`; sha256, byte count and last-touching commit computed in the scratch worktree 2026-11-29T20:43Z (`shasum -a 256`, `wc -c`, `git log -1`); C1 F1 program-corpus table; `docs/README.md` lines 72–89 (modes).
Retrieved: 2026-11-29T20:43Z

Old path → new path (Round-8 move ticket DOC8.b; sha256 identical before and after, also equal to the `844f199d` blob):

| Old path (stub stays here) | New path | Program | Mode after | sha256 (prefix) | Bytes | Last commit |
|---|---|---|---|---|---|---|
| `docs/1_harness_engineering_frontier_report.md` | `docs/program/founding/1_harness_engineering_frontier_report.md` | founding ("doc 1") | frozen | `353bc2da` | 107,371 | `ae4ad3d2` |
| `docs/2_Harness_Engineering_Genealogy_Anatomy_2026_Frontier_v2.md` | `docs/program/founding/2_Harness_Engineering_Genealogy_Anatomy_2026_Frontier_v2.md` | founding ("doc 2") | frozen | `cec0bafe` | 200,967 | `537358ba` |
| `docs/3_MetaHarness_Meta_Plan_and_Research_Ledger.md` | `docs/program/founding/3_MetaHarness_Meta_Plan_and_Research_Ledger.md` | founding ("doc 3") | frozen | `aad3583f` | 56,626 | `ae4ad3d2` |
| `docs/brief.md` | `docs/program/evidence-adoption/brief.md` | evidence & adoption (Round 5) | frozen | `fbc2daa2` | 15,969 | `1667c5e4` |
| `docs/research-ledger.md` | `docs/program/evidence-adoption/research-ledger.md` | evidence & adoption | frozen | `796421dc` | 71,623 | `1667c5e4` |
| `docs/OUTLINE_TRACE.md` | `docs/program/evidence-adoption/OUTLINE_TRACE.md` | evidence & adoption | frozen | `55c451b6` | 27,718 | `1667c5e4` |
| `docs/evidence-and-adoption-spec.md` | `docs/program/evidence-adoption/evidence-and-adoption-spec.md` | evidence & adoption | frozen | `8f540171` | 229,074 | `1667c5e4` |
| `docs/decomposition-prompt.md` | `docs/program/evidence-adoption/decomposition-prompt.md` | evidence & adoption | frozen | `bbfb72b2` | 17,779 | `1667c5e4` |
| `docs/spec-ratification-review.md` | `docs/program/evidence-adoption/spec-ratification-review.md` | evidence & adoption | historical (was "living checkpoint summary") | `37604b39` | 7,161 | `1667c5e4` |
| `docs/protocol-resource-review.md` | `docs/program/evidence-adoption/protocol-resource-review.md` | evidence & adoption | historical (was "living checkpoint summary") | `e57f805a` | 13,350 | `1667c5e4` |
| `docs/experiments-brief.md` | `docs/program/experiments/experiments-brief.md` | experiments (Rounds 6–7) | frozen | `3882b211` | 15,977 | `347ae3ae` |
| `docs/experiments-spec.md` | `docs/program/experiments/experiments-spec.md` | experiments | frozen | `1879824c` | 456,139 | `08c60fb6` |
| `docs/experiments-research-ledger.md` | `docs/program/experiments/experiments-research-ledger.md` | experiments | frozen | `a79ed088` | 50,729 | `347ae3ae` |
| `docs/experiments-OUTLINE_TRACE.md` | `docs/program/experiments/experiments-OUTLINE_TRACE.md` | experiments | frozen | `210adebf` | 4,659 | `347ae3ae` |
| `docs/experiments-decomposition-prompt.md` | `docs/program/experiments/experiments-decomposition-prompt.md` | experiments | frozen | `fd7fe273` | 5,925 | `347ae3ae` |
| `docs/experiments.md` | `docs/examples.md` | (living reader page, rename) | living | (bytes unchanged by the rename) | 4,008 | — |

Later, in a separate ticket DOC8.c (F14): `docs/launch-brief.md`, `docs/launch-research-ledger.md`, `docs/launch-OUTLINE_TRACE.md`, `docs/launch-spec.md`, `docs/launch-decomposition-prompt.md` → `docs/program/launch/<same basename>`.

New files: `docs/program/README.md` (living index, F12) and `docs/program/relocations.jsonl` (append-only relocation map, F7).

Not moved, and why:
- `docs/research/` and `docs/design/` (43 tracked notes plus the launch notes 43–58): they already sit in subdirectories, so they do not cause the top-level clutter in audit D-c. Moving them changes the depth of their 651 resolvable relative links: 439 break under `docs/program/{research,design}/` (F2 layout B+N; 265 into `crates/`), and 91 even at root-level `program/` (D+N). It would also need 17 more guard map entries (C1 F15), a rewrite of the `test-check-position.sh:176` mutation and the evidence.md claims map, a `CONVENTIONS.md` rewrite, and stubs for about 59 notes. Until O3 the launch ledger reserves these paths (C1 F17). They are presented under "Program records" in the navigation instead (F12).
- `spec/` and root `research/`: both are frozen, GOVERNANCE names both, and neither is at `docs/` top level. Root `research/` cites `docs/2_…` and `docs/3_…` in 52 and 56 files as plain text, which the stubs serve.
- Reader and contributor guides, `docs/results/`, `docs/adr/`, `docs/tickets/`, `docs/build/`: these are not program records, or they are protected build provenance.
- Basenames are kept: 133 bare-basename mentions of the evidence spec, and code comments such as "experiments-spec §3.5" (`crates/hh-env/src/egress_allowlist.rs:3`, `crates/hh-ledger/src/classes.rs:699`), stay meaningful.

Implication for the spec: The tree is `docs/program/{founding,evidence-adoption,experiments,launch}/`. Since the tree stays under `docs/`, ADR-0362's docs fast path, `check-living-docs.sh` coverage and the `docs/AGENTS.md` scope still apply.
Outline delta: CONFIRMS OL-15 (physical moves + stubs); EXTENDS OL-15 — the launch set is a fourth program and moves in its own late ticket.
Limitations: The two checkpoint summaries are reclassified as historical by judgement (C1 F2); the operator may prefer to keep their label.

### F2 — Outbound-link census: every target tree breaks most outbound links of the moved frozen files
Claim: In every layout that keeps the notes trees in place, 70–73 % of the moved files' 579 relative links stop resolving. Only a root-level `program/` that also takes the notes trees keeps 92 %.
Status: VERIFIED
Evidence kind: recorded execution
Evidence: Script `/tmp/hh-C2/census.py` (stdlib Python, run 2026-11-29T20:40Z–20:50Z on `844f199d` plus the three untracked launch files). It extracts inline `](target)` links and path-like reference definitions outside fenced code, resolves each one at the old and new location, and treats stubs as present at the old paths. The totals match C1 F16 (OUTLINE_TRACE 381, evidence spec 59, research-ledger 38, experiments-spec 35). Tracked 15 files:

| Layout | Moved files | Relative links | Still resolve correctly | Broken | Silently wrong target |
|---|---|---|---|---|---|
| A — `docs/program/<program>/` (recommended) | 15 | 579 | 155 | **424** | 0 |
| B — flat `docs/program/` | 15 | 579 | 157 | 422 | 0 |
| D — root `program/` (same depth as `docs/`) | 15 | 579 | 172 | 407 | 0 |
| B+N — B plus notes into `docs/program/{research,design}/` | 58 | 1,230 | ≈766 | ≈459 | 5 |
| D+N — root `program/` plus `program/{research,design}/` | 58 | 1,230 | ≈1,134 | **≈96** | 0 |

Layout A per file (broken links grouped by target): `OUTLINE_TRACE.md` 270 of 381 (`docs/design` 251, `docs/research` 19); `evidence-and-adoption-spec.md` 54 of 59 (design 35, research 10, `spec/` 6, `GOVERNANCE`/`CONTRIBUTING`/`MAINTAINING` 3); `research-ledger.md` 32 of 38; `experiments-spec.md` 28 of 35 (design 19, research 6, `spec/` 1, `MAINTAINING` 1, cross-program sibling 1); `experiments-research-ledger.md` 21 of 25; `protocol-resource-review.md` 11 of 13; `decomposition-prompt.md` 4 of 11; `spec-ratification-review.md` 3 of 8; `brief.md` 1 of 3. The founding reports (0 relative links; their 614 links are external URLs), `experiments-brief`, `experiments-OUTLINE_TRACE` and `experiments-decomposition-prompt` break none. The launch files add 4 broken links of 11, all in `launch-research-ledger.md`. In total 66 distinct missing targets would be needed to shim every broken link. Under B+N, 5 links silently resolve to a different file (for example `../README.md` lands on the new `docs/program/README.md`).
Retrieved: 2026-11-29T20:50Z
Implication for the spec: No subtree of `docs/` keeps the depth of `docs/<file>`, so option (a), "keep same depth", is unavailable inside `docs/`. The only depth-preserving tree is root `program/`. It helps only if the notes trees move with it (D+N); D alone saves 17 links. The choice is therefore between in-place breakage with a remedy (F4) and D+N.
Outline delta: CORRECTS OL-15 / thesis T6 — physical moves break outbound links in frozen bytes under every `docs/` layout. Quantified; C1 F16 stated it qualitatively.
Limitations: Links in plain text and HTML `href`s were not counted. Anchors on intact links were not checked. The D+N totals include the notes' own outbound links (651).

### F3 — Inbound deep links into the two specs carry anchors, which a plain stub drops
Claim: Historical records reach the two ratified specs through 2,209 anchored links. A plain stub would land each of them at the top of the stub, but a stub that repeats the moved file's anchors keeps them one click from the target.
Status: VERIFIED (counts); UNVERIFIED (GitHub behaviour of the forwarding stub, by inference)
Evidence kind: recorded execution + inference
Evidence: `git ls-files '*.md' | xargs grep -ohE` at 2026-11-29T20:57Z found 1,408 anchored and 11 plain links to `evidence-and-adoption-spec.md`, and 801 anchored and 11 plain links to `experiments-spec.md`. The evidence spec has 219 `<a id="…">` anchors, and all 217 distinct inbound fragments are among them. The experiments spec has 19 `<a id>` anchors and 114 headings, and receives 23 distinct inbound fragments. Ten of those are not `<a id>`s; examples are `s10-4`, `s10-5` and `s8-1`. Other moved files receive at most one anchored link. In-repo anchors in these specs already work through `<a id>` elements, so a stub that contains the same `<a id>` elements works the same way (inference).
Retrieved: 2026-11-29T20:57Z
Implication for the spec: Each stub is generated with an anchor-forwarding block. The block has one line per `<a id>` and per GitHub heading slug of the moved file: `<a id="req-xa-114"></a>[req-xa-114 →](program/experiments/experiments-spec.md#req-xa-114)`. Inbound deep links then land on the matching line. The moved bytes are frozen, so the block is deterministic.
Outline delta: EXTENDS OL-15 — "stubs" must serve anchored deep links, not only file links.
Limitations: The heading-slug algorithm is approximated (lowercase, punctuation stripped, spaces to hyphens, `-1`/`-2` suffixes for duplicates). The GitHub render of a stub has to be checked after landing (REQ-LC-111).

### F4 — Link-depth recommendation: layout A, frozen bytes untouched, link-faithful permalinks and anchor-forwarding stubs
Claim: The recommended policy is option (b), refined. Move to layout A. Never rewrite frozen bytes. Record the 424-link census in the ADR. Give every moved file a link-faithful view through a commit permalink. Generate stubs that forward anchors. Option (c), dated link amendments, is rejected; D+N is the operator's alternative.
Status: UNVERIFIED (design proposal); the inputs are VERIFIED (F2, F3, F6, F7)
Evidence kind: design proposal + recorded execution
Evidence:
- Option (c), rewriting the 424 links in frozen bytes, changes the sha256 of both specs. The guard pins those digests through append-only registers (`2026-10-30_evidence-coverage.json` `supplement_sha256`; `2026-11-07_round6-coverage.json` `supplement_sha256` plus 32 `literal_source_sha256` values), so a rewrite forces a re-pin. The only precedent is the R6.45i content amendment: "spec re-pinned 2026-11-16" in the register's `revision` (`git log` of `docs/build/planning/2026-11-07_round6-coverage.json` at `08c60fb6`). That route is meant for requirement changes. The move changes none.
- In the prototype, the 15 moved blobs are identical to their `844f199d` blobs (F1). A GitHub permalink `https://github.com/SteveVitali/HarnessHarness/blob/844f199d/<old path>` therefore renders the same bytes at the old depth, where all 579 links resolve.
- D+N preserves about 92 % of links. Its costs: a new root-level directory beside the existing root `research/` (ADR-0362 classifies only `docs/` and `research/` as docs paths, so `program/` edits run full CI); `check-living-docs.sh` exclusions keyed on `docs/`; moving 43 tracked notes plus about 16 launch notes with their stubs; 17 more guard map entries; rewrites of the `test-check-position.sh:176` mutation, the evidence.md claims map and `CONVENTIONS.md`; and timing after O3 for the notes.
- Partial move, moving only the files whose links survive (founding ×3, three experiments files), leaves the large top-level clutter in place (brief, ledgers, traces, specs). It defeats Q-L5.
- Ghost shims (66 placeholder files at the broken target paths) would plant fake `design/`, `research/`, `spec/` and `build/` trees inside `docs/program/`. That confuses readers and greps.
Retrieved: 2026-11-29T20:50Z–20:59Z
Implication for the spec: Adopt A with these provisions:
1. The ADR records a per-file before/after census (F2 table) and the permalink commit.
2. `docs/program/README.md` and each stub carry a "link-faithful view" permalink.
3. `check-relocations.sh` verifies that the permalink commit's blob at the old path has the recorded sha256.
4. Stubs forward anchors (F3).

The choice qualifies Q-L5's intent, which T6 states as "without breaking any historical record", so it is raised as OQ-1.
Outline delta: CORRECTS OL-15 — the move breaks 424 outbound links inside moved frozen files by design. They are served by a permalink, not repaired.
Limitations: Permalinks depend on GitHub and on the repository name. A rename keeps redirects, but a deleted fork would not. Clone readers can run `git show 844f199d:<old path>` (named in the program README).

### F5 — Stub format and the `redirect` mode
Claim: A stub is a small generated Markdown file at the old path. It carries a machine marker, the new path, the sha256, the date, the ADR, the permalink and an anchor-forwarding block. It takes a sixth mode, `redirect`, which the mode map documents. `check-living-docs.sh` already scans stubs and they pass.
Status: VERIFIED (prototype stubs pass every checker, F10); UNVERIFIED (the generator is a proposal)
Evidence kind: recorded execution + design proposal
Evidence: Prototype stubs (16) written in the scratch worktree, about 1 KB each without anchors. `check-living-docs.sh` reported "OK — 624 living files scanned" against a baseline of 607 (+16 stubs, +1 map). Its living set (lines 27–31) includes everything under `docs/` except `build|tickets|adr`. `check-position.sh`'s link legs resolved the historical `docs/results/phase1-execution-surface-replay.md:104` link `../experiments-spec.md` to the stub (F10). The `docs/README.md` header comment (lines 1–5) says `refresh-repo-docs` treats frozen, historical and append-only entries as report-only.
Retrieved: 2026-11-29T20:44Z–20:55Z
Implication for the spec: Stub format (generated by `scripts/gen-redirect-stubs.py` from the relocation map, with a `--check` drift mode):

```markdown
<!-- hh-redirect/1 to="docs/program/experiments/experiments-spec.md" sha256="1879824c…" moved="<YYYY-MM-DD>" by="ADR-NNNN" permalink="844f199d" -->
# Moved: HarnessHarness — Experiments program supplemental specification

This frozen record moved to [`docs/program/experiments/experiments-spec.md`](program/experiments/experiments-spec.md)
on <YYYY-MM-DD> under [ADR-NNNN](adr/ADR-NNNN-….md). Its bytes are unchanged (sha256 `1879824c…`).

- **Links inside the record** are written relative to this old location; the
  [link-faithful view](https://github.com/SteveVitali/HarnessHarness/blob/844f199d/docs/experiments-spec.md)
  shows the same bytes where every link works (`git show 844f199d:docs/experiments-spec.md` in a clone).
- **Deep links** to this file land on the matching line below; follow it.
- [All moved records](program/README.md) · [relocation map](program/relocations.jsonl)

<!-- redirect-anchors:begin -->
<a id="s0"></a>[s0 →](program/experiments/experiments-spec.md#s0)
…
<!-- redirect-anchors:end -->
```

Rules:
1. Title from the moved file's first heading. No lexicon `banned`/`record_banned` phrase. No personal path.
2. The stub for the living `docs/experiments.md` says "living page renamed" and adds "looking for the experiments program? → `program/experiments/`".
3. Stubs are never hand-edited.
4. A stub path is never reused for new content. C3's "how experiments work" page needs a new path.
5. Mode map: add `redirect | A generated stub at a moved path | Regenerate from the relocation map; never hand-edit; never reuse the path`. List the stubs as one row that points to the map, not one row per stub. Update the header comment so that redirect entries are report-only.
Outline delta: EXTENDS OL-15 (stub contract), OL-24 (mode vocabulary closed and documented, C1 REQ-LC-023).
Limitations: Whether external `refresh-repo-docs` accepts an unknown mode label was not tested (C1 F2 limitation carried).

### F6 — Byte identity needs a pure-rename commit and a merge commit, or the gitleaks gate goes red
Claim: Moving a file and recreating content at its old path in one commit defeats Git rename detection. The whole evidence spec then reappears as added lines, and gitleaks reports the known prose false positive at the new path, which the commit-scoped allowlist does not cover. A pure-rename commit followed by a stub commit, merged with a merge commit, is clean. A squash is not.
Status: VERIFIED
Evidence kind: recorded execution
Evidence:
- Run with gitleaks 8.30.1, the CI pin (`.github/workflows/ci.yml` lines 62–67), the repository `.gitleaks.toml`, in the throwaway clone at 2026-11-29T20:46Z.
- `gitleaks dir` on the moved evidence spec: 1 finding, `generic-api-key` at line 219, match `keys, short/unequal ` (English prose). The existing allowlist at `.gitleaks.toml:51` is scoped to commit `1667c5e4` and the old path only.
- Single commit (moves plus stubs): `gitleaks git --log-opts=844f199d..HEAD` → "leaks found: 1". `git diff --stat` shows `M` and `A`, not `R` (30 files, +9,574/−9,394).
- Two commits (15 pure renames shown as `(100%)`, then stubs): "no leaks found". After `git merge --no-ff` onto `844f199d`: "no leaks found". After `git merge --squash`: "leaks found: 1".
- The repository merges with merge commits ("Merge pull request #431"). CI's full-history step scans `--log-opts=--all` with merge diffs off by default, and the PR-diff step scans `base..HEAD` (`ci.yml` 76–89).
Retrieved: 2026-11-29T20:46Z
Implication for the spec:
- The move PR's first commit contains only `git mv` renames (R100). Stubs, the map and every other edit come in later commits. The PR description tells the operator to merge with a merge commit, not squash or rebase-squash.
- The ticket runs both gitleaks scans locally before handing off.
- Fallback, only if the operator needs a squash: in the same PR, add an allowlist entry with `paths` = the new path, `rules` = `generic-api-key` and `regexes` = the exact prose match.
Outline delta: EXTENDS OL-24 and OL-20 — the secret-scan gate constrains how a docs move is committed and merged.
Limitations: Tested on the evidence spec only. The experiments spec and the other files have no gitleaks findings (`gitleaks dir docs/program` → 1 finding in total).

### F7 — Guard relocation: historical register paths stay identities and resolve through a committed map
Claim: The guard reads its two specs and 17 note paths from append-only registers. Resolving logical paths through a relocation map inside `Guard.path()` leaves its diagnostics, route, counts and `input_digests` byte-identical to the pre-move baseline. Without the map, the guard fails closed because it hashes the stub.
Status: VERIFIED (prototype)
Evidence kind: recorded execution + source inspection
Evidence:
- Source: `docs/build/tools/supplement_guard.py:153–154` `Guard.path(rel)` = `os.path.join(self.root, rel)`. Every spec read goes through it: `:165` digest, `:274–284` round-5 `supplement`, `:475–485` round-6 `supplement` with its `sup_rel != SPEC6` logical comparison, `:583–593` `literal_source`, `:1516–1518` `spec_rel`/`SPEC6` reads. `self.digests[rel]` is keyed by the logical path (`:167`, `:284`, `:485`) and emitted as `input_digests` (`:1566`).
- `dispatch_driver.py:531–541` compares `input_digests` to the envelope. Committed envelopes and transcripts key `"docs/evidence-and-adoption-spec.md": "8f540171…"` (`docs/build/fixtures/dispatch-driver/envelope-happy.json:48`, `cases/stale-state/transcript.json:24,108`).
- Baseline run (`--no-checker`, 2026-11-29T20:42Z): verdict FAIL, route `HOLD — gate GATE-G39 pending`, 3 errors (C1 F12).
- Moved, no map: 3,780 errors, 3,777 of them new (`ac-anchor` 2,247, `alias-predicate` 488, `foreign-id` 456, `coverage-json` 371, `omitted-id` 180, `frozen-source` 34, `coverage-count` 1). The first is `supplement sha256 drifted: cf38d374e142 != 8f540171dd38`, the stub's digest.
- Moved, with the prototype map lookup in `Guard.path`: diagnostics, `input_digests`, route and counts all equal to baseline (`True` ×4).
- `check_round6_coverage.py`: FAIL 26/35 when moved, 34/35 with only the literal paths changed (line 157 opens `literal_source` through `P`), PASS 35/35 once `P` (line 14) resolves through the map. Line 170 must keep comparing against the logical `docs/experiments-spec.md`.
Retrieved: 2026-11-29T20:42Z–20:55Z
Implication for the spec:
- Map file: `docs/program/relocations.jsonl`, one JSON object per line, append-only like the repository's other `*.jsonl` records. Fields: `{"schema":"hh-docs-relocation/1","from","to","sha256","bytes","mode","moved","record":"ADR-NNNN","permalink_commit"}`.
- One stdlib resolver, `docs/build/tools/relocation.py` (`load(root)`, `resolve(root, rel)`), for every Python consumer (CC1).
- `Guard.path()` and `check_round6_coverage.P` call the resolver. The `SPEC6` and `spec_rel` constants and all register values stay logical. `input_digests` stay keyed by logical paths, so dispatch envelopes and transcripts do not change.
- A malformed map is a new fatal code, `relocation-map`. A map that points at a stub fails `frozen-source` through the digest.
- `GUARD_VERSION` becomes 1.2.0. An optional top-level `relocations` member lists the logical → physical pairs used. It must not enter `input_digests`.
- `docs/build/tools/README.md` documents the change.
Outline delta: CONFIRMS C1 REQ-LC-008; EXTENDS OL-07 — guard continuity across the move is proven by digest equality, not just by "no new errors".
Limitations: Run with `--no-checker`; the stock-checker path exercises the same `Guard.path`. The Round-8 guard extension is not written yet (C1 OQ-3), so its launch-spec reads are bound by REQ-LC-119 rather than prototyped.

### F8 — Non-markdown consumer updates: 9 files change, 11 identity locations stay unchanged
Claim: Every non-markdown consumer of a moved path falls into one of three groups: it changes (9 files), it gets a new checker or CI step (4 files), or it stays byte-unchanged as an identity string. Each change has a test that proves it.
Status: VERIFIED (all changed rows prototyped green, F10)
Evidence kind: source inspection + recorded execution
Evidence: A literal scan of every tracked non-Markdown file (`git ls-files | grep -v .md | xargs grep -nIE <moved basenames>`, 2026-11-29T20:38Z) and of JSON/CSV/TOML/YAML (20:58Z) confirmed C1 F14 and added one consumer C1 missed: `.gitleaks.toml:51`.
Retrieved: 2026-11-29T20:38Z–20:58Z

| # | File:line | Change | Proving test |
|---|---|---|---|
| 1 | `docs/build/tools/supplement_guard.py:153–154` (+`:36` version) | `Guard.path` → `relocation.resolve`; `GUARD_VERSION` 1.2.0; new `relocation-map` code | Guard output equals the pre-move baseline (diagnostics, route, counts, `input_digests`); new fixture cases (row 4) |
| 2 | `docs/build/tools/relocation.py` (new) | Stdlib map loader/resolver; rejects duplicate `from`/`to` | Unit self-test inside `test-check-relocations.sh` |
| 3 | `docs/build/tools/check_round6_coverage.py:14` | `P` resolves through the resolver; `:31`, `:55`, `:170` literals unchanged (logical) | `python3 docs/build/tools/check_round6_coverage.py .` → PASS 35/35 |
| 4 | `docs/build/fixtures/supplement-guard/run-fixtures.sh:24` + new `cases/x-relocation-{missing-entry,wrong-target,malformed}/` | Copy the map and the moved specs to their new paths; three negative cases (expected `frozen-source`, `frozen-source`, `relocation-map`) | Per-case outcomes equal the pre-move baseline (F9) and the three new cases are rejected |
| 5 | `docs/build/fixtures/dispatch-driver/run-fixtures.sh:58` | Copy the map and the moved evidence spec to the new path | Per-case outcomes equal the baseline (F9) |
| 6 | `scripts/check-position.sh:165` | `spec_rel` → `docs/program/evidence-adoption/evidence-and-adoption-spec.md` | `check-position.sh` and `--head` → OK, 14 legs |
| 7 | `scripts/ci/test-check-position.sh:28` | `mkdir -p` and copy from the new path | `test-check-position.sh` → OK |
| 8 | `scripts/check-trace.sh:15,157,207` | `docs/experiments.md` → `docs/examples.md`; nav tuple `examples.md` | `check-trace.sh` and `--head` → OK |
| 9 | `scripts/ci/test-check-trace.sh:15,33,35,39,41` | Same rename in the copy list, mutations and nav-drift replacement | `test-check-trace.sh` → 9 passed / 0 failed (after commit; `--head` reads HEAD) |
| 10 | `scripts/check-relocations.sh` + `scripts/ci/test-check-relocations.sh` (new) | Relocation checker (F11) | Its self-test mutations |
| 11 | `scripts/gen-redirect-stubs.py` (new) | Stub generator with `--check` | `--check` clean; mutation of one stub fails |
| 12 | `.github/workflows/ci.yml` doc-surface block (lines ≈160–201) | New step "Relocated records" running `check-relocations.sh` and `--head` under `# ci-mode: both — reads committed docs/program relocation records and stubs`; optionally reword the trace step comment "trace/experiments docs" → "trace/examples docs" | `bash scripts/ci/check-ci-gating.sh .github/workflows/ci.yml` → OK |
| 13 | `docs/build/tools/record_policy/history.policy` (new; read by the external `check-history.sh`) | `append-only docs/program/relocations.jsonl`; `append-only docs/program/*/*.md` | `check-history.sh --range <base>..<head>` → 0 violations; a mutating test commit in a scratch clone → violation |

Byte-unchanged identity locations (served by the map or the stubs; never rewritten):
- `docs/build/tools/supplement_guard.py:52` (`SPEC6`) and `:1516` (`spec_rel`)
- `check_round6_coverage.py:31,55,170`
- the planning registers `2026-10-30_evidence-coverage.json` and `2026-11-07_round6-coverage.json` (`supplement`, `literal_source`), and `2026-10-30_evidence-legacy-baseline.json`
- `docs/build/reports/2026-11-05-df-r5.1-evidence.json`
- the dispatch-driver envelope and 14 transcripts/cases (digest keys)
- `research/briefs/gen_briefs.py:36,37,67` (frozen tree, never invoked)
- code comments citing "experiments-spec §…" (`crates/hh-budget/src/pricing.rs:562,577`, `crates/hh-gateway/src/dialects.rs:688`, `crates/hh-env/…`, `crates/hh-helper/src/bin/hh_cell_relay.rs:2`, `crates/hh-ledger/src/classes.rs:699,1974`, `crates/hh-runner/src/bin/fp_p4x_quote.rs:213,228,363`, `crates/hh-runner/src/fp_prereg.rs:1155`, `scripts/site/hhsite/__init__.py:4`)
- `crates/hh-lab/src/p4x.rs:392` and `scripts/ci/docs-readers.allow:141` (`docs/design/37_…`, not moved)
- `.gitleaks.toml:51` (historical commit scope still valid; F6)

Implication for the spec: Rows 1–13 are the complete list of code changes. Row 13 is a SHOULD that restores path-class protection which the moved files lose. The external validator classifies only `docs/research-ledger.md` by path (`check-history.sh:302`), and that class is lost at the new path.
Outline delta: CORRECTS C1 F14 (adds `.gitleaks.toml:51`); CONFIRMS C1 REQ-LC-009, 014.
Limitations: As in C1, consumers that build paths from tokens at run time would escape a literal scan. The guard and both fixture runners were read around every `open`/`path`.

### F9 — Both guard fixture batteries are already red at the baseline
Claim: At `844f199d`, the supplement-guard fixture battery fails 10 cases and then aborts, and the dispatch-driver battery fails 5 of 22. "Fixtures green" cannot be the move's acceptance unless the Round-8 guard extension repairs them first.
Status: VERIFIED
Evidence kind: recorded execution
Evidence: `TMPDIR=/tmp/hh-C2/tmp bash docs/build/fixtures/supplement-guard/run-fixtures.sh` in the clone at `844f199d` (2026-11-29T20:52Z): rc 1, 27 ✓, then ✗ `round6-skeleton-run`, `round6-tail-minimal`, `x-disposition-tokens-pass`, `x-failed-basis`, `x-gate-criterion`, `x-gate-disposition`, `x-human-deferred`, `x-human-deferred-df-pass`, `x-human-marker`, `x-human-tokens-pass`. These carry the baseline's state diagnostics (`[dependency] R7.10`, `[nextticket] DONE`, an unexplained `BUILD_INDEX` warning). The run then aborts with an `AssertionError` in a case patch, so 64 cases never finish. `bash docs/build/fixtures/dispatch-driver/run-fixtures.sh`: "17 passed, 5 failures" (plan-mode `happy`, `failed-gate`, `pending-gate`, `skeleton`, `stale-signature`). Neither battery runs in CI (`grep` of `.github/workflows/`). Moved without consumer updates, the supplement-guard battery fell to 9 ✓. With the updates, per-case outcomes were identical to baseline for both batteries (F10).
Retrieved: 2026-11-29T20:52Z–20:55Z
Implication for the spec: The move's guard acceptance is (i) guard output equal to the pre-move baseline (F7) and (ii) per-case fixture outcomes identical to a baseline recorded on the same base, plus the new relocation cases rejected. If the Round-8 guard extension (C1 REQ-LC-028) restores the batteries first, the acceptance becomes "all green".
Outline delta: EXTENDS OL-07 — guard fixture repair belongs to Round-8 readiness (H1).
Limitations: The abort point of the supplement-guard battery was not root-caused (the patch for the case after `x-omitted-id`). That belongs to the guard owner.

### F10 — End-to-end prototype: every checker, self-test and validator is green after the move
Claim: With the F1 move, generated-style stubs, a map, the F8 consumer changes and the minimum living-link rewrites applied as two commits in a throwaway clone, the full docs checker battery passes in both working-tree and `--head` modes. The self-tests, the external history validator, the round-6 tool, the CI gating lint and gitleaks also pass.
Status: VERIFIED
Evidence kind: recorded execution
Evidence: Clone `/tmp/hh-C2/clone` (`git clone --shared`, its own refs), branch `proto` off `844f199d`. Commit 1: 16 pure renames (15 program files plus `experiments.md` → `examples.md`; `git show -M --summary` lists 16 `(100%)`). Commit 2: 27 files (+382/−23) — 16 stubs, map, guard and round-6 resolver, run-fixtures ×2, check-position + test, check-trace + test, `docs/README.md` nav and mode rows for examples, the evidence.md links at 450/553/563–565. Results (2026-11-29T20:55Z):
- `check-position`, `check-trace`, `check-examples`, `check-contributing`, each in working-tree and `--head` modes → OK
- `check-living-docs` → OK, 624 files
- `check-site --profile internal\|public` → OK, 15 legs each
- `test-check-position|trace|living-docs|examples|contributing|site` → all rc 0 (trace 9/0)
- `check-history.sh --range 844f199d..proto --no-hook` → "no violations (… 19326 changed protected line(s) judged)"
- `check_round6_coverage.py` → PASS 35/35
- guard: equal to baseline (F7)
- both fixture batteries: outcomes identical to baseline (F9)
- `check-ci-gating.sh` → OK
- `gitleaks git --log-opts=844f199d..proto` → no leaks

In the scratch worktree, the moved tree without consumer updates failed `check-position` (`[canon] spec table parse drift: 0 families`) and `check-trace` (`EX-01 absent from docs/experiments.md`). Before the commit existed, `test-check-trace` failed only its `--head` leg, as expected.
Retrieved: 2026-11-29T20:44Z–20:56Z
Implication for the spec: The design is mechanically feasible with no new dependency. The ticket's verification battery is REQ-LC-125, and the `--head` legs run after the commit (C1 REQ-LC-025).
Outline delta: CONFIRMS OL-15 and T6 for checkers and guards, given the F7/F8 changes; outbound links remain as F2/F4 describe.
Limitations: The prototype stubs had no anchor block, no `check-relocations.sh`, no generator and no full `docs/README.md` restructure. `run-examples.sh`, `check-quickstart.sh` and the stock external validator in tree mode were not run, because the move does not touch their inputs (README, the cards). Run on macOS only.

### F11 — The relocation checker
Claim: A single stdlib checker can enforce the whole move contract (map, bytes, stubs, permalinks, living links, code literals) with mutation self-tests, in the shape of the other doc-surface checkers.
Status: UNVERIFIED (design proposal)
Evidence kind: design proposal
Evidence: The existing checker conventions: `--head` clean-clone mode, `ok`/`FAIL [leg]` lines, `scripts/ci/test-check-*.sh` mutation seeds (C1 F3–F8), and the `# ci-mode: both` CI lint (ADR-0362, `scripts/ci/check-ci-gating.sh`).
Retrieved: 2026-11-29T20:58Z
Implication for the spec: `scripts/check-relocations.sh [--head]` legs:
1. `[schema]` — every map line parses, the schema id matches, fields are complete, `from` and `to` are unique, and the committed lines are a byte prefix of the working-tree map.
2. `[moved]` — `to` exists, its sha256 and byte count equal the entry, and it carries no `hh-redirect/1` marker.
3. `[stub]` — `from` exists, its first line is the `hh-redirect/1` marker naming the same `to` and `sha256`, the link to `to` resolves, and the stub equals `gen-redirect-stubs.py` output (drift).
4. `[permalink]` — `git cat-file -e <permalink_commit>:<from>` holds, that blob's sha256 equals the entry, and the commit is an ancestor of HEAD.
5. `[living]` — no Markdown link in the living set resolves to a stub path. The living set is the `check-living-docs` set minus stubs, moved files, `docs/research/` and `docs/design/` notes other than `CONVENTIONS.md`, and the launch notes.
6. `[code]` — no file under `scripts/`, `docs/build/tools/`, `docs/build/fixtures/*/run-fixtures.sh` or `.github/` contains a `from` literal, except lines listed in `scripts/ci/relocation-literals.allow` with a reason (the F8 logical identities).
7. `[mode-map]` — `docs/README.md` has a `redirect` mode row and a row for `docs/program/README.md`.

Self-test mutations: a flipped byte in a moved file → `[moved]`; a changed stub target, deleted stub or hand-edited stub → `[stub]`; a wrong permalink commit → `[permalink]`; a living link to a stub → `[living]`; an unlisted old-path literal in a script → `[code]`; an edited earlier map line → `[schema]`.
Outline delta: EXTENDS OL-24 — the move contract gets its own checker, not reviewer memory.
Limitations: The anchor-slug fidelity of the generator cannot be proven offline (REQ-LC-111 asks for a GitHub render check).

### F12 — Living-doc rewrites, the program index and the `docs/README.md` restructure
Claim: The living rewrite set is small: `docs/README.md`, `docs/evidence.md` (four lines), `docs/research/CONVENTIONS.md:3`, plus GOVERNANCE, AGENTS and the tools README text. Root `AGENTS.md` and `CLAUDE.md` name no moved path today.
Status: VERIFIED (rewrite set); UNVERIFIED (structure)
Evidence kind: source inspection + design proposal
Evidence: `grep` of every tracked `*.md` outside `docs/{build,tickets,adr,research,design}/`, `research/`, `spec/` and the moved files (2026-11-29T20:39Z):
- `docs/README.md` lines 23, 29, 30, 71–83, 87–89
- `docs/evidence.md` lines 450, 553, 563–565 (`evidence-and-adoption-spec.md#s1`), and 561–565, which also link the notes trees (unchanged)
- `docs/results/phase1-execution-surface-replay.md:104` (historical; stays and resolves to the stub)

Inside the notes trees, the only living file is `docs/research/CONVENTIONS.md`, whose line 3 links `../research-ledger.md`. `AGENTS.md`, `CLAUDE.md`, `MAINTAINING.md`, `CONTRIBUTING.md`, `GOVERNANCE.md` and `docs/getting-started.md` contain no moved path. GOVERNANCE.md lines 33–43 name only `spec/` and root `research/` as frozen (C1 F2). The `docs/README.md` pins (C1 F3/F7) are `[name]`/`(name)` ≥2 and `name) | living |` for `evidence.md`, `inspect-a-run.md` and the example-families page.
Retrieved: 2026-11-29T20:39Z
Implication for the spec:

1. **`docs/README.md` target structure.**
   - An orientation paragraph.
   - "New here" (Getting started, Architecture, plus C3's concepts and glossary pages once they exist).
   - "Use HarnessHarness" (Reference, [Inspect a run](inspect-a-run.md), [Offline examples](examples.md)).
   - "Results and evidence" (results site, [Results](results/README.md), [Evidence and readiness](evidence.md), [Status](status.md)).
   - "Contribute and maintain".
   - "Project history and program records": one line per program linking `program/README.md#<program>`, plus the notes trees, `spec/` and root `research/`.
   - "For maintainers: how documentation changes": the closed mode vocabulary with `redirect`, the "This directory" table, where moved files collapse into one `[program/](program/README.md) | frozen/historical` row and stubs into one `redirect` row naming the map, and the "Elsewhere" table.
   - The pinned literals survive in the mode table as `[examples.md](examples.md) | living |`, etc.
   - DOC8.b lands the maintainer and records sections and the row rewrites. C3's ticket lands the reader-first copy.
2. **`docs/program/README.md`** (living). One section per program: dates, ratification gate, a one-paragraph summary, a table of records (path, mode, sha256 prefix, link-faithful permalink), and pointers to the notes in `docs/research/` and `docs/design/` (by number range) and to the round's build planning records. Plus "Reading a moved record" (the link-faithful view, `git show`, deep links via stubs) and the map.
3. **GOVERNANCE.md, "The spec and the frozen corpus".** Name `docs/program/` (frozen program records and historical checkpoint summaries, amended only under each program's own dated-note/manifest protocol), the accepted notes in `docs/research/` and `docs/design/`, relocation only by ADR plus the relocation map, and stubs as generated `redirect` files.
4. **`AGENTS.md`** (agent-docs refresh, one bullet under Build memory): frozen program records live under `docs/program/`; old paths are generated redirect stubs; resolve historical register paths through `docs/program/relocations.jsonl`; never edit a stub or a moved record. **`docs/AGENTS.md`**: add the `redirect` row to the mode table and `check-relocations.sh` to Build & Test.
5. **`docs/research/CONVENTIONS.md:3`**: point at `../program/README.md` (the ledgers of all three programs).
6. **`docs/build/tools/README.md`**: guard 1.2.0 relocation note.
Outline delta: EXTENDS OL-01, OL-13, OL-15 — reader-first navigation and a program index; CONFIRMS C1 REQ-LC-012, 023.
Limitations: C3 owns the reader copy and the new pages; this note fixes only the structure and the pins.

### F13 — `docs/experiments.md` → `docs/examples.md`
Claim: The rename touches `check-trace.sh` and its self-test, the two `docs/README.md` rows and the CI step comment. It does not touch `check-examples.sh`. With a stub at the old path, all 18 historical referrers still resolve.
Status: VERIFIED (prototype, F10)
Evidence kind: recorded execution
Evidence: Prototype edits: `check-trace.sh:15,157,207`, `test-check-trace.sh:15,33,35,39,41`, and `docs/README.md` rows 23 and 71 → `examples.md`. `check-trace.sh` and `--head`: OK. `test-check-trace.sh`: 9/0. `check-examples.sh` and its test: OK and unmodified. C1 F6, F7 and F13 (18 referencing files).
Retrieved: 2026-11-29T20:55Z
Implication for the spec: The rename goes in the same DOC8.b PR. It is a pure `git mv` in commit 1, so the page's bytes do not change, and the stub follows in commit 2. The `docs/experiments.md` path is never reused (F5 rule 4).
Outline delta: CONFIRMS OL-15; CONFIRMS C1's correction of audit W3-4.
Limitations: none material.

### F14 — Sequencing, ticket split and the launch set
Claim: Splitting the work into three tickets keeps each one verifiable: machinery first with an empty map, then the atomic move, then the launch set late in Round 8. All three run after O3 and after the Round-8 guard extension.
Status: UNVERIFIED (design proposal)
Evidence kind: design proposal + source inspection
Evidence:
- Guard red at baseline, route HOLD (C1 F12).
- Fixture batteries red (F9).
- ADR-0362 fast path: docs paths are exactly `docs/` and `research/` (`scripts/ci/fast-path.sh:7,30,45`). DOC8.a and DOC8.b edit `scripts/` and so run full CI. DOC8.c can stay docs-only (`docs/**` plus the guard map).
- The launch ledger reserves the notes paths until O3 (C1 F17).
- Round-8 ticket contracts will cite `docs/launch-spec.md` from decomposition (O4) onward.
- GitHub resolves links starting with `/` against the repository root ([GitHub Docs, "About the repository README file", relative links](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes), retrieved 2026-11-29T20:58Z). The repo's link checkers join `/…` as filesystem paths (`os.path.join` in their link legs; inference).
Retrieved: 2026-11-29T20:58Z
Implication for the spec:
1. **DOC8.a, relocation machinery.** `relocation.py`; the guard and round-6 resolver; the fixture-runner map copy; three negative fixture cases (built on a synthetic map in the fixture root); `gen-redirect-stubs.py`; `check-relocations.sh` with self-test and CI step (green on an empty map); `history.policy`; the ADR. No file moves.
2. **DOC8.b, the move.** The F1 table and the rename. Commit 1 is pure renames; then stubs and map entries; then consumer literals (F8 rows 4–9), living rewrites (F12) and the dated records (F15).
3. **DOC8.c, the launch set.** Placed after the last Round-8 ticket that authors against `docs/launch-spec.md` and before GATE-LAUNCH final verification: map append, stubs, Round-8 guard inputs through `Guard.path`, and an index section. Alternative: defer it to after launch (OQ-3).

Ordering: O3 → Round-8 guard extension (PASS with `DISPATCH`) → DOC8.a → DOC8.b → C3 reader-docs tickets (README, `docs/README.md` reader copy, `examples.md` content) → … → DOC8.c → final verification.

Coordinator option: the launch files and notes are not committed yet. Writing their cross-references as root-relative links (`/docs/…`) would make them move-proof, but would first need the doc checkers to support `/`-prefixed links (OQ-5).
Outline delta: EXTENDS OL-07, OL-15 — the move depends on the guard and is a sequenced docs phase, not a side task.
Limitations: Ticket sizing is H1's call (Q-L7). DOC8.a and DOC8.b could merge into one ticket if H1 prefers. The two-commit rule (F6) holds either way.

### F15 — The ADR and the dated records; why nothing is appended inside a moved file
Claim: The move is recorded in a new ADR, in `## Spec amendments applied` entries in the manifest, in the map and in each stub. An in-file dated note would break byte identity and the guard pins.
Status: VERIFIED (protocol sources); UNVERIFIED (outline)
Evidence kind: source inspection + design proposal
Evidence:
- `docs/tickets/00_MANIFEST.md:10` (amendment line shape: date · section · before/after or pointer · approver · ADR) and `:941` (`## Spec amendments applied`).
- `docs/experiments-spec.md` status line: "amended only by dated notes and the manifest protocol" (`docs/README.md:80`).
- `docs/evidence-and-adoption-spec.md:3,7`: frozen; "Proposed amendments remain unadmitted until the ADR/manifest protocol is completed".
- GOVERNANCE.md lines 19–29, 33–39: ADRs immutable, template with mandatory revisit trigger, generated index and catalogue.
- `docs/adr/_TEMPLATE.md`. Latest ADR at `844f199d`: ADR-0455.
- R6.45i re-pin precedent (F4).
Retrieved: 2026-11-29T20:58Z
Implication for the spec: **ADR-NNNN "Relocate the frozen program corpus under `docs/program/` behind generated redirect stubs"** (Rung: non-contract program record). The ADR covers:
- **Context:** Q-L5; audit D-c and D-d; C1 F13–F17; this note's F2, F3, F6, F7 and F9.
- **Decision:**
  - D1 the tree and move table (F1);
  - D2 byte identity, with commit 1 limited to pure renames and a merge-commit merge (F6);
  - D3 stubs as generated `redirect` files that forward anchors (F3, F5);
  - D4 the `hh-docs-relocation/1` JSONL map, append-only, one resolver, register paths as logical identities, guard 1.2.0 (F7);
  - D5 the outbound-link policy: no rewrite, census, link-faithful permalink `844f199d` (F2, F4);
  - D6 the notes trees stay (F1);
  - D7 the launch set moves in DOC8.c (F14);
  - D8 the examples rename (F13);
  - D9 mode-map changes: add `redirect`, reclassify the checkpoint summaries as historical, close the notes-tree labels (F5, F12);
  - D10 `check-relocations.sh` and `history.policy` (F8, F11).
- **Consequences:** the 424-link census table; the merge-method constraint; the fixture-baseline acceptance.
- **Alternatives:** D7 "don't move" from the audit; D+N; partial move; link-only amendment; ghost shims.
- **Revisit triggers:**
  - a reader report of a moved-record link that the permalink does not serve;
  - the repository being renamed or rehosted (permalink host);
  - any need to amend the content of a moved frozen file;
  - a proposal to move `docs/research/` or `docs/design/`;
  - the external `refresh-repo-docs` rejecting the `redirect` mode.

Generators: run `adr-index.sh` and `scripts/gen-revisit-triggers.sh`.

Dated records:
- One manifest `## Spec amendments applied` line per moved ratified spec, for example: "<date> · relocation (no section) · `docs/experiments-spec.md` → `docs/program/experiments/experiments-spec.md`, bytes unchanged sha256 `1879824c…` · approver: operator (GATE ruling) · ADR-NNNN".
- One line per frozen ledger, brief, trace and prompt, under the same heading as a relocation pointer.
- The map entries and stubs carry the date.
- No in-file note. Appending one would change the sha256 that the registers pin, which is exactly the re-pin route F4 rejects.
Outline delta: EXTENDS OL-24 — "frozen records by dated notes": for a pure relocation, the dated note lives outside the frozen bytes.
Limitations: Who approves the amendment line (operator gate or maintainer) is H1's gate design.

## Answer and completion assessment

**Target tree.** `docs/program/{founding,evidence-adoption,experiments,launch}/`, with basenames kept. Fifteen tracked files move in DOC8.b. The launch set (5 files) moves in a late Round-8 ticket, DOC8.c. `docs/experiments.md` becomes `docs/examples.md`. The notes trees, `spec/` and root `research/` stay where they are (F1).

**Stubs.** Each old path gets a generated `redirect` file. It carries an `hh-redirect/1` marker, the new path, the sha256, the date, the ADR, a link-faithful permalink to `844f199d`, and an anchor-forwarding block. That block keeps the 2,209 anchored deep links into the two specs one click from their target (F3, F5). `check-living-docs.sh` scans the stubs and they pass. The mode map gains a `redirect` mode.

**Integrity.** Byte identity was prototyped and holds. Two things are needed: (1) a pure-rename first commit and a merge-commit merge, or gitleaks fails (F6); (2) a relocation map resolved inside `Guard.path()`, with register paths left as logical identities. With the map, guard output is identical to baseline, including `input_digests`; without it, the guard fails closed (F7).

**Outbound links.** The outbound links inside moved frozen files break in place under every `docs/` layout: 424 of 579 under the recommended layout (F2). The recommended policy accepts this. Frozen bytes are not rewritten, the census is recorded, and a link-faithful permalink serves readers (F4). D+N (root `program/` with the notes) is the operator's alternative: it keeps 92 % of links at a higher structural cost.

**Consumers.** There are 13 change rows across 9 modified and 4–5 new files, each with a proving test, plus 11 identity locations that stay byte-unchanged (F8). One addition to C1 is `.gitleaks.toml:51`.

**Prototype.** All doc checkers passed in both modes, as did all self-tests, `check-history`, the round-6 tool, CI gating and gitleaks (F10). The fixture batteries are red at the baseline already (F9).

**Settled:** the move set, the consumer list, the guard design, the commit and merge constraint, the census, and the feasibility.

**Acceptable uncertainty:** the GitHub render of the anchor stubs; the external `refresh-repo-docs` tolerance of the `redirect` mode; whether DOC8.a and DOC8.b merge into one ticket.

**Technical blockers:** none for design. Before dispatch, the Round-8 guard extension (C1 REQ-LC-028) and the fixture-battery baseline (F9) must be in place.

## Open questions

1. **OQ-1 — Outbound-link policy (operator decision).** Approve layout A with unrewritten frozen bytes, the 424-link census, link-faithful permalinks and anchor-forwarding stubs? The alternatives are D+N (root `program/` plus the moved notes trees: about 96 broken links, about 59 more moves, outside the docs fast path) and a partial move. Owner: C2 → H1. Affects DOC8.a, DOC8.b, DOC8.c, C3. The choice qualifies Q-L5.
2. **OQ-2 — Merge method for the move PR (operator, at merge).** The move PR must be merged with a merge commit (F6). If a squash is required, authorize the regex-scoped gitleaks allowlist fallback. Owner: H1 gate text. Operator decision only if a squash is wanted.
3. **OQ-3 — Launch-set timing.** Late Round 8 (DOC8.c, recommended) or after launch? Owner: H1. No operator decision unless the operator wants the launch-day `docs/` top level free of `launch-*` files.
4. **OQ-4 — Reclassification.** `spec-ratification-review.md` and `protocol-resource-review.md` change from "living checkpoint summary" to historical. Owner: H1/C3. No operator decision expected; the change is recorded in the ADR.
5. **OQ-5 — Move-proof links in uncommitted launch files.** Should the coordinator use root-relative `/docs/…` links in the launch spec and ledger? That needs `/`-link support in the doc checkers first. Owner: coordinator/O1. No operator decision.
6. **OQ-6 — Fixture batteries red at baseline (F9).** The supplement-guard battery aborts in a case patch after 27 ✓ and 10 ✗. The dispatch-driver battery is at 17/5. Owner: H1 (Round-8 guard extension). Affects DOC8.a/b acceptance. No operator decision.

## Spec requirements emitted

| ID | Requirement (candidate) | Rationale / source | OL | Proposed acceptance |
|---|---|---|---|---|
| REQ-LC-101 | The 15 files in the F1 table move to `docs/program/{founding,evidence-adoption,experiments}/` with unchanged basenames. Nothing else in `docs/` moves in DOC8.b except `docs/experiments.md` → `docs/examples.md`. | F1 | OL-15 | `git diff --name-status -M <base>..<head>` shows exactly 16 `R100` pairs in commit 1 |
| REQ-LC-102 | Every moved file's sha256 and byte count equal the blob at its old path in `844f199d`, recorded in the ADR and the map. | F1, F4 | OL-15, OL-24 | `check-relocations.sh [moved]` and `[permalink]` green |
| REQ-LC-103 | The move PR's first commit contains only pure renames (similarity 100 %). Stubs and all other edits come in later commits. The PR states that it must be merged with a merge commit (no squash). The ticket runs `gitleaks git --log-opts=<base>..HEAD` and the union-config full-history scan locally. | F6 | OL-15, OL-20, OL-24 | Both scans report no leaks; `git show -M --summary <commit1>` lists 16 `(100%)` renames |
| REQ-LC-104 | `docs/program/relocations.jsonl` (schema `hh-docs-relocation/1`; fields `from`, `to`, `sha256`, `bytes`, `mode`, `moved`, `record`, `permalink_commit`) is the single relocation record and is append-only. `docs/build/tools/record_policy/history.policy` declares it and the moved files `append-only`. | F7, F8 | OL-15, OL-24 | `check-relocations.sh [schema]` prefix leg; `check-history.sh` flags a mutated earlier line in a scratch test |
| REQ-LC-105 | One stdlib resolver, `docs/build/tools/relocation.py`, serves every Python consumer. `supplement_guard.py` `Guard.path()` and `check_round6_coverage.py` `P` resolve through it. Register values, `SPEC6` and `spec_rel` stay logical. `input_digests` stay keyed by logical paths. A malformed map fails with `relocation-map`. `GUARD_VERSION` = 1.2.0. | F7 | OL-07, OL-15 | Guard diagnostics, route, counts and `input_digests` equal the pre-move baseline on the same base; `check_round6_coverage.py .` PASS 35/35 |
| REQ-LC-106 | The supplement-guard fixture runner copies the map and the moved specs to their new paths. New cases `x-relocation-missing-entry` (stub hashed → `frozen-source`), `x-relocation-wrong-target` (`frozen-source`) and `x-relocation-malformed` (`relocation-map`) are rejected. | F7, F8 | OL-07 | `run-fixtures.sh` shows the three cases rejected with the named codes |
| REQ-LC-107 | The dispatch-driver fixture runner copies the map and the moved evidence spec to the new path. Committed envelopes and transcripts are not edited. | F7, F8 | OL-07 | `git diff` touches no `docs/build/fixtures/dispatch-driver/{envelope*,transcripts,cases}/*.json`; outcomes equal baseline |
| REQ-LC-108 | Fixture-battery acceptance is per-case outcome equality with a baseline recorded on the same base, unless the Round-8 guard extension has made both batteries green, in which case all cases pass. | F9 | OL-07 | Run record holds the baseline and post-move case lists and their diff |
| REQ-LC-109 | `scripts/check-position.sh:165` and `scripts/ci/test-check-position.sh:28` read the evidence spec at `docs/program/evidence-adoption/evidence-and-adoption-spec.md`. | F8, F10 | OL-15 | `check-position.sh` and `--head` OK (14 legs); `test-check-position.sh` OK |
| REQ-LC-110 | Byte-unchanged identity locations (F8 list, including `research/briefs/gen_briefs.py`, the crate comments, `p4x.rs:392`, the planning registers and `.gitleaks.toml:51`) are not edited. Each script literal that names an old path is listed in `scripts/ci/relocation-literals.allow` with a reason. | F8 | OL-24 | `check-relocations.sh [code]` green; `git diff` touches none of the listed files except the allow-list |
| REQ-LC-111 | Each old path holds a stub generated by `scripts/gen-redirect-stubs.py` from the map. The stub has the `hh-redirect/1` marker line, the moved title, a link to the new path, the sha256, the date, the ADR, the link-faithful permalink and an anchor-forwarding block with every `<a id>` and heading slug of the moved file. Stubs are never hand-edited. | F3, F5 | OL-15 | `gen-redirect-stubs.py --check` clean; a post-merge GitHub check opens `…/docs/experiments-spec.md#req-xa-114` and `…/docs/evidence-and-adoption-spec.md#s1`, both forwarding correctly (screenshot in run record) |
| REQ-LC-112 | The mode vocabulary in `docs/README.md` adds `redirect` with its change rule. The header comment treats redirect entries as report-only. Stubs are listed as one row naming the map. A stub path is never reused for new content. | F5 | OL-15, OL-24 | `check-relocations.sh [mode-map]` green; review |
| REQ-LC-113 | `scripts/check-relocations.sh [--head]` implements the F11 legs (`schema`, `moved`, `stub`, `permalink`, `living`, `code`, `mode-map`). `scripts/ci/test-check-relocations.sh` mutates each one. CI runs both modes under `# ci-mode: both — <reason>`. | F11 | OL-24 | Self-test green; `check-ci-gating.sh` OK |
| REQ-LC-114 | Living docs link new paths: `docs/README.md` (rows 23, 29, 30, 71–83, 87–89), `docs/evidence.md` lines 450, 553, 563–565, `docs/research/CONVENTIONS.md:3`. Historical and frozen records, including `docs/results/phase1-execution-surface-replay.md:104`, are not rewritten. | F12 | OL-15, OL-24 | `check-relocations.sh [living]` green; `git diff --stat` touches no historical or frozen file other than the renames |
| REQ-LC-115 | `docs/program/README.md` (living) indexes each program with dates, gate, summary, a record table (path, mode, sha256 prefix, permalink), pointers to its notes and planning records, a "Reading a moved record" section and the map. | F4, F12 | OL-01, OL-15 | Links resolve; every map entry appears in the index (checker or review) |
| REQ-LC-116 | `docs/README.md` follows the F12 structure (reader sections; "Project history and program records"; "For maintainers" mode tables). It keeps `[evidence.md]`/`(evidence.md)` ≥2 and `evidence.md) \| living \|`, and the same for `inspect-a-run.md` and `examples.md`. It reclassifies the two checkpoint summaries as historical and gives the notes trees closed-vocabulary modes. | F12, F1 | OL-01, OL-13, OL-15 | `check-position.sh`, `check-trace.sh` both modes green; map completeness per C1 REQ-LC-023 |
| REQ-LC-117 | The rename updates `scripts/check-trace.sh:15,157,207`, `scripts/ci/test-check-trace.sh:15,33,35,39,41`, `docs/README.md` rows 23 and 71 and the CI trace-step comment. It leaves a stub at `docs/experiments.md` that points to `examples.md` and to `program/experiments/`, and does not modify `check-examples.sh`. | F13 | OL-15 | `check-trace.sh` both modes; `test-check-trace.sh` 9/0; `check-examples.sh` unchanged and green |
| REQ-LC-118 | `docs/research/` and `docs/design/` do not move in Round 8. A later move requires a new ADR that addresses the F1 costs. | F1, F2 | OL-15 | `git diff --name-status` shows no rename under those trees |
| REQ-LC-119 | The launch set moves in a separate ticket (DOC8.c) after the last Round-8 ticket that authors against `docs/launch-spec.md`, through the same map, stubs and checker. The Round-8 guard extension reads every launch input through `Guard.path()`. | F14 | OL-07, OL-15 | Guard output equal before and after DOC8.c; `check-relocations.sh` green |
| REQ-LC-120 | Order: O3 → Round-8 guard extension (PASS, `DISPATCH`) → DOC8.a → DOC8.b → C3 reader-docs tickets → DOC8.c → final verification. Each doc-surface checker runs in `--head` mode after its commit. | F14, F9 | OL-07, OL-15, OL-22 | Manifest order; run records show both modes with timestamps |
| REQ-LC-121 | Outbound links inside moved frozen files are not rewritten. The ADR records the per-file before/after link census (F2). Every stub and the program index offer the link-faithful permalink, verified to hold identical bytes. | F2, F4 | OL-15, OL-24 | Census table in the ADR; a reviewer recomputes it; `[permalink]` green |
| REQ-LC-122 | The relocation is recorded by the ADR, by one `## Spec amendments applied` line per moved file (relocation, bytes unchanged, sha256, approver, ADR), by the map and by the stubs. No note is appended inside a moved file. | F15 | OL-24 | Manifest lines present; moved sha256 unchanged |
| REQ-LC-123 | ADR-NNNN follows the F15 outline with a revisit-trigger section. `docs/adr/README.md` and `docs/adr/REVISIT_TRIGGERS.md` are regenerated with their generators. | F15 | OL-24 | `gen-revisit-triggers.sh --check` in sync; `adr-index.sh` output equals the committed index |
| REQ-LC-124 | GOVERNANCE.md's frozen-corpus section names `docs/program/`, the accepted notes trees and relocation by ADR plus the map. `AGENTS.md` (via agent-docs), `docs/AGENTS.md` and `docs/build/tools/README.md` describe the stubs, the map, `check-relocations.sh` and guard 1.2.0. | F12, F7 | OL-15, OL-24 | Review; `check-living-docs.sh` green |
| REQ-LC-125 | The DOC8.b verification battery: `check-position`, `check-trace`, `check-examples`, `check-contributing` and `check-relocations`, each in working-tree and `--head` mode; `check-living-docs`; `check-site --profile internal\|public`; every `scripts/ci/test-check-*.sh`; `check_round6_coverage.py .`; guard baseline equality; both fixture runners; `check-history.sh --range <base>..<head>`; `check-ci-gating.sh`; both gitleaks scans; `deferrals-open.sh`. | F10 | OL-22, OL-24 | Run record lists each command, timestamp and result; no step is marked passed without a run |

## Handoff

- **Dependencies resolved:** C1 (note 50) read in full. Its F13–F17 and REQ-LC-006…014 and 023 are refined here. C1 OQ-1 (outbound links) is answered with a recommendation and raised as OQ-1. C1 OQ-2 (notes-tree timing) is answered: the notes do not move (REQ-LC-118).
- **Proposed follow-up rows:** none new. H1 should place DOC8.a, DOC8.b and DOC8.c (F14). It should fold REQ-LC-108/120 into the Round-8 guard-readiness work (C1 REQ-LC-028, F9 here) and carry OQ-1 and OQ-2 to ratification.
- **Conflicts with other notes or records:**
  - Thesis T6 is corrected for outbound links (F2) and confirmed for checkers and guards (F10).
  - C1 F14's consumer list gains `.gitleaks.toml:51` (F8).
  - The audit's W3-4 correction from C1 stands (F13).
  - The audit's D7 "don't move" remains the zero-breakage baseline in the ADR's alternatives.
  - C3 must not reuse `docs/experiments.md` for a new "how experiments work" page (F5).
  - C3's README and `docs/README.md` reader copy lands after DOC8.b.
- **Cross-row notes:**
  - E1 should note the gitleaks prose false positive at `evidence-and-adoption-spec.md:219` and the merge-method constraint (F6) for the full-history scan plan.
  - B-stream site source links are commit-pinned (C1 F13), so the move does not affect them.
  - The coordinator should weigh OQ-5 before committing the launch files.
- **Capability/portfolio disposition changes:** none. No card state, evidence class or deferral row changes.
