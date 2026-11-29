# 58_launch-spec-review — Fresh-context adversarial review of the launch-readiness spec v0.1

Stream: O (spec synthesis & review)
Researched: 2026-11-29 (inspection 23:23Z–23:50Z)
Author: O2 reviewer — fresh-context Claude Code subagent with no authoring history; read-only fan-out of five section reviewers (§2–§6), their findings re-checked here before adoption
Ledger rows covered: O2
Repository baseline: branch `claude/launch-spec` at `2e27927c` (base `main` `844f199d`); working tree differs only by the coordinator's uncommitted ledger change-log line and O2 status
Confidence overall: high for the cited contradictions (each re-read at the quoted line); medium for the acceptance-tag error rate (a 62-row judged sample)

## Scope, inputs and method

The object under review is [docs/launch-spec.md](../launch-spec.md) v0.1 (2,904 lines; §0–§7, Appendices A–H). It was read against:

- the review contract (`~/agent-skills/skills/synthesize-spec/modes/review.md`) and the skill's `SKILL.md`;
- the [brief](../launch-brief.md) §2.2 option texts and the §6 ⚑ constraints;
- the [ledger](../launch-research-ledger.md): its execution contract, rows, §Q Q-L1…Q-L67 verbatim and change log;
- the [outline trace](../launch-OUTLINE_TRACE.md); root and `docs/` `AGENTS.md`; the fifteen notes 43–57, with [note 57](57_launch-program-plan.md) Parts 1–10 read in full.

Mechanical checks (scratch scripts under `/tmp/hh-O2/`):

| check | result |
|---|---|
| Body and Appendix A parse (`check.py`) | 522 body rows, 522 Appendix A rows; owner, hook, kind·layer and disposition agree row-for-row |
| Owners vs note 57 Part 8.2 (474 ids) | 0 mismatches |
| AC hooks | 0 duplicates |
| §1.1 decision cells vs ledger §Q | 67/67 verbatim (after stripping the spec's "agent-drafted default, confirmed" suffix) |
| `(per Q-Lnn)` restatement counts in §1.1 | reproduce exactly (100) |
| `bash docs/build/tools/check-supplement-guard.sh --no-checker` at 23:30Z (read-only) | `v1.1.0 — verdict FAIL`; `route: HOLD — gate GATE-G39 pending`; three ✗ (R7.10 `Depends on`, `nextTicket 'DONE'`, unresolvable `chainTip`), as note 57 F1 and §7.8 state |
| Code anchors spot-checked at HEAD | by this reviewer: `docs/experiments-spec.md`'s 19 `<a id>` anchors, the manifest tail (rows 343–344), the GATE-G39 readout `Status: PASSED`, ADR-0455 as the latest ADR; by the section reviewers: `cli.rs:339–347`, `boundary.rs:129–136`, `sitepages.py` l.241–249/2524/2558, the 8 × 120-hex fields in 5 publication records, `Cargo.toml` 55 members / 50 publishable; all hold |

Five read-only section reviewers (one per stream section) diffed restatements against the notes' "Spec requirements emitted" tables. They also diffed the two verbatim sub-sections and judged acceptance tags. Every finding below that came from them was re-read by this reviewer at the cited spec line, except where a finding says otherwise.

**What holds.** The ID sync is real: 522 ids, every note id present, every owner equal to Part 8.2. The decision register copies the ledger verbatim. §6.4.1 equals note 56 F14 (l.212–230), and §6.4.2 equals note 52 §D7 (l.939–1011) apart from the heading level. §2.4.1 equals note 45 F12, and the Q-L10 arithmetic (84 = 3·2·8 + 9·2·2; $13.07 + $5.42 ≈ $18.5; $14/$6/$5) agrees across §2.4, §7.3 and §7.5. The 15 move digests match `git show 844f199d:<path>`. NQ-1 and NQ-2 are left open. No requirement rewrites frozen bytes. Q-L9's "no lexicon amendment" is respected: the new `plain_banned`/`class_words`/`docs_banned` lists are additive, and note 47 l.685 shows that the rejected amendment was option (d), allowing "no difference detected"/"tie". Q-L19…Q-L65 are applied as confirmed.

**What does not hold.** One blocking-gate item is unsatisfiable in the registered order. Several classes of acceptance cell cannot be met by their owner, or contradict the ruling their own requirement text applies. Three agent proposals or conditions are misattributed to operator decisions. The acceptance tags are unreliable.

## Findings

Severity: **blocker** = must change before ratification or the chain cannot pass; **major** = an implementer following the text builds the wrong thing or fails its own acceptance; **minor** = a correction a fresh implementer could work around. The recommended disposition uses `accept | adapt | rebut | defer`.

### RV-01 — GATE-G45 item L-11 (blocking) cannot be evidenced: the operator writes the posts only after the gate
- **Severity:** blocker
- **Location:** §6.4.1 l.1415 (L-11) and l.1429; §7.3.2 HUMAN-H24 l.1889 and HUMAN-H25 l.1890; REQ-LE-123 l.1402; §7.2.2 rows 384–386.
- **Status:** VERIFIED (source inspection).
- **Evidence:**
  - L-11 (verbatim F14) requires "every operator-authored post text has passed the claims trace", and l.1415 classes L-11 as blocking.
  - HUMAN-H25 is triggered by "GATE-G45 PASSED", and its exit is "the operator writes the HN and X posts from the fact sheet …, each passing the claims trace within 24 h before posting (REQ-LE-123)".
  - HUMAN-H24 (the last pre-gate row) covers only the human reader, the courtesy note and the TB FYI.
  - Note 57 l.257 has the same placement, so the defect is inherited.
  - REQ-LE-123 is owned by R8.12, which ships the tool, but no row runs the tool over operator text or commits the record while the chain is paused at a HUMAN row.
- **Why it matters:** at GATE-G45 no operator text exists, so a non-waivable item is unmet (Q-L62 confirmed the split "as proposed in note 56 F14"). The operator would have to sign over an unmet blocking item, or the launch stalls.
- **Proposed fix (author-fixable; consistent with Q-L67 and Q-L62):**
  - Append to HUMAN-H24's exit: "(4) the operator writes the day-0 HN title/body and X thread from the fact sheet and runs `bash scripts/check-claims-trace.sh --surface <file>` on each (operator-run; agents never edit the text); the trace record is committed by the operator or by R8.32's resumed readout as L-11 evidence."
  - Append to HUMAN-H25: "texts changed after that trace, or older than 24 h at posting, and the day-2 texts (Q-L59) are re-traced before posting; R8.33 commits the as-posted texts and their trace rows."
  - Add "(per Q-L67; RV-01)" to REQ-LE-123 and record R8.33 as its verify leg.
- **Recommended disposition:** accept. Confirm the operator-workflow change at O3 (proposed Q-L73).

### RV-02 — About twenty acceptance cells need evidence that exists only after a later row (owner-timing mismatches)
- **Severity:** major
- **Location:** listed per row below. Relevant rules: REQ-LH-007 l.1996, C-09 l.171, C-13 l.175, C-28 l.190.
- **Status:** VERIFIED.
- **Evidence (owner → where the evidence arises):**
  - **Release (R8.5 → R8.26/R8.27/merge):**
    - REQ-LD-126 l.1258: "a real `--check-only` at 0.2.0 → 49 `ours-update` + 1 `free`". The workspace is still 0.1.0 until R8.26, and C-09 says "R8.26 records the check-only run".
    - REQ-LD-024 l.1169: "crates.io API verification of 50 × `0.2.0` after publish". The publish is in R8.27.
    - REQ-LD-127 l.1259: "the publish log in the release record".
    - REQ-LD-040 l.1178 and REQ-LD-125 l.1257: "`gh api repos/…/license` → `spdx_id` …". GitHub reads the default branch, and R8.5 reaches `main` only at HUMAN-H22. REQ-LH-007 says "no ticket SHALL depend on a public URL or a merged-main SHA except through" a merge checkpoint.
    - REQ-LD-121 l.1253 needs the bump's real counts, and the bump runs in R8.26.
    - REQ-LD-131 l.1263 (REL-1 logs) and REQ-LD-135 l.1267 (release body) need R8.27.
  - **Dataset (R8.21 → R8.22):** REQ-LB-016 l.545, REQ-LB-332 l.835 and REQ-LE-012 l.1326 require "`cardData.license` non-null" and a read-back sha. C-13 puts DS-1's execution in R8.22.
  - **Repository acts (R8.25 → R8.27):** REQ-LD-155 l.1277 wants "created issue numbers recorded" before GATE-G44 confirms the act.
  - **Docs release text (R8.19/R8.24 → R8.27):**
    - REQ-LC-254 l.1111 (owner R8.19) requires "the v0.2.0 release text". C-28 assigns "release facts after publish" to R8.27.
    - REQ-LC-201 l.1058 requires the README `## Try it` (release) section, and REQ-LC-207 l.1064 lands it in R8.27.
    - REQ-LC-212 l.1069 requires a crates.io badge "added after the v0.2.0 publish".
    - REQ-LD-116 l.1251 has R8.4 write "the 0.2.0 archive names and the glibc floor". C-28 gives R8.4 only "(help, discovery)".
  - **Checks that need a later checker or a merge:**
    - REQ-LH-023 l.2012 (owner R8.7) is accepted by the "Anchor leg", which R8.19 builds (REQ-LC-243).
    - REQ-LC-111 l.977 (owner R8.7) demands "a post-merge GitHub check", but C-30 defers public-URL work to HUMAN-H22.
  - **Posts (R8.12 → HUMAN-H25/R8.33):** REQ-LE-123 l.1402's acceptance "as-posted rows present".
- **Why it matters:** each owning ticket's gap analysis fails its own acceptance, or counts a later act as its pass. The latter is the promotion RI-13 forbids. CAP8.1 then cannot tell built from verified.
- **Proposed fix:** keep the Part 8.2 owners. Split each listed acceptance cell into a **build leg** (owner, fixture or stub evidence) and a **verify leg naming its row**. Examples: "verify leg R8.26: real `--check-only` at 0.2.0 → 49 + 1"; "verify leg R8.27 (release record)"; "verify leg R8.22 (DS-1 read-back)"; "verify leg HUMAN-H22 readout (`gh api …/license` on merged `main`)". Restate REQ-LD-116 and REQ-LC-254/201/212 "(per C-28)", with the release facts owned by R8.27 (REQ-LD-133). Have REQ-LH-026's coverage register carry a `verify_at` column, and have CAP8.1 check it.
- **Recommended disposition:** accept.

### RV-03 — The acceptance kind/layer tags are unreliable (29 of 62 judged wrong) and in places promote fixture passes
- **Severity:** major
- **Location:** §0.5 l.66; every acceptance cell; Appendix A column 6.
- **Status:** VERIFIED (judged sample).
- **Evidence:**
  - §0.5: "Kind and layer are synthesis-assigned from each acceptance method … An E pass is not an R or P pass."
  - The whole-spec distribution is 398 `det · E`, 57 `det+agt · E`, 32 `agt · D`, 23 `det · P`, 10 `det · R`, 1 `det+agt · P`, 1 `agt · P`. The tag `agt · E` never occurs.
  - Judged samples:

    | section | rows judged | wrong |
    |---|---|---|
    | §2 | 10 | 6 |
    | §3 | 12 | 7 |
    | §4 | 10 | 4 |
    | §5 | 10 | 2 |
    | §6 | 10 | 7 (one more debatable) |
    | §7.10 | 10 | 3 |
    | **total** | **62** | **29 (≈ 47 %)** |

  - **Fixture tests tagged R** (research execution): REQ-LA-219 l.457 "Probe fixture … stops the window", REQ-LA-221 l.459 "Recompute test on a fixture window", REQ-LA-223, REQ-LA-226 l.464 (lexicon mutation tests, owned pre-launch by R8.10), and REQ-LA-220/222/228/229. Under §0.5, a fixture pass registered as R is the fixture→research promotion RI-01/RI-13 forbid. Read the other way, the owning machinery tickets R8.34/R8.10 can never earn an R pass.
  - **Local checks tagged P:** REQ-LA-225 (guard leg), REQ-LD-020 and REQ-LD-025 (`check-publish-metadata.sh`, `cargo metadata`), REQ-LD-130 (count and grep).
  - **External or participant acts tagged D or E:**
    - REQ-LE-109 l.1378 (courtesy note sent) and REQ-LE-144 l.1556 (daily triage) are `agt · D`.
    - REQ-LH-033 l.2022 (executed Q-L8 acts) is `agt · D`.
    - REQ-LB-333 is `agt · D` with committed upload receipts.
    - REQ-LD-151…158 (GitHub writes with after-state reads) and REQ-LE-016 l.1330 (GH-6) are tagged E.
  - **Pure checker legs tagged agt:** REQ-LB-316 (a one-byte mutation), REQ-LH-006 (a guard mutation), REQ-LD-008 (95 tests and a golden).
- **Why it matters:** R8.1 builds the coverage register from Appendix A (REQ-LH-026), so wrong layers become guard-checked obligations. External acts could "pass" on a document review, and machinery tickets could never pass.
- **Proposed fix:**
  - Re-derive every tag with an explicit rule and state it in §0.5:
    - **P** when the evidence is an after-state read of a publication, release, upload, settings change, post or participant record.
    - **R** only for records produced inside the GAP-DX1 window or fold (R8.36, HUMAN-H27, R8.37).
    - **E** for tests, fixtures, mutations and checker legs, wherever they run.
    - **agt** only when a human or agent judgement is the pass criterion.
    - Split rows that have both (see RV-02).
  - Alternatively, declare the v0.1 tags **provisional**: GATE-G40 ratifies the coverage register's tags, and R8.1's guard does not enforce layer until then.
  - The re-derivation is mechanical over 522 rows. The fold-back should list the changed tags.
- **Recommended disposition:** accept. The re-derivation is preferred; a provisional marker is the fallback (adapt).

### RV-04 — Rulings applied to a requirement's text but not to its acceptance cell
- **Severity:** major
- **Location:**
  - REQ-LA-017 l.283
  - REQ-LA-011 l.277
  - REQ-LB-127 l.628; REQ-LB-201 l.697
  - REQ-LC-004 l.891
  - REQ-LC-111 l.977
- **Status:** VERIFIED.
- **Evidence:**
  - **REQ-LA-017.** The text says the one-decimal goldens "are superseded by REQ-LB-104's integer-exact goldens (per Q-L9; C-08)". The acceptance still reads "golden pairs (470 270 → "47.0 %", −68 863 → "−6.9")".
  - **REQ-LA-011.** The text and acceptance say "128-hex". C-22 l.184 says "B4 governs; REQ-LA-011's mutation uses B4's exact value". The committed defect is 120-hex in 8 fields of 5 records (note 49 F3, re-counted at HEAD).
  - **REQ-LB-127 and REQ-LB-201.**
    - REQ-LB-127's text says amendments are never inside `docs/experiments-spec.md`, but its acceptance is "ADR presence; frozen-spec notes appended". That contradicts C-10: appending "would change the pinned sha and fail the guard's frozen-source leg".
    - REQ-LB-201's acceptance is "dated note present".
  - **REQ-LC-004.** The text says interim copy "cites note 52 F5's dated samples (per C-26)". The acceptance still reads "≈8.5 min, macOS, 2026-11-29, warm registry". By note 50 l.133 that figure timed the whole `check-quickstart` run.
  - **REQ-LC-111.** The acceptance opens `…/docs/experiments-spec.md#req-xa-114`. That file has 19 `<a id>` anchors and none is `req-xa-114` (grep 0), so the stub generator can never forward it.
- **Why it matters:** implementers test against acceptance cells. Four of these pin the superseded behaviour, and one tests an impossible anchor.
- **Proposed fix:**
  - **REQ-LA-017:** replace the acceptance with "`test_sitedata` code audit; goldens are REQ-LB-104's (`AC-3.2-4`): 470 270 → "47%", −68 863 → "−7"; a one-decimal golden fails (per C-08)".
  - **REQ-LA-011:** "The malformed 120-hex pins (64 + 56 extra; 8 fields in 5 records; note 49 F3) … (per C-22)". Acceptance: "self-test whose mutation is the committed 120-hex value".
  - **REQ-LB-127:** "ADR-0462 Accepted with its approver of record; one manifest `## Spec amendments applied` line per listed requirement (Appendix F F-05…F-10); guard frozen-source leg green, `docs/experiments-spec.md` sha unchanged (per C-10)".
  - **REQ-LB-201:** "Appendix F F-01 manifest line present (ADR-0461)".
  - **REQ-LC-004:** "cites note 52 F5's dated samples or the R8.29 record".
  - **REQ-LC-111:** test `#s3` and `#s10-1`, and move the GitHub render check to the HUMAN-H22 readout (RV-02).
- **Recommended disposition:** accept.

### RV-05 — REQ-LA-103 and REQ-LA-116 still require byte-for-byte recompute from HF CSVs that Q-L29 keeps out of the repository
- **Severity:** major
- **Location:** REQ-LA-103 l.318; REQ-LA-116 l.331; C-25 l.187.
- **Status:** VERIFIED.
- **Evidence:**
  - REQ-LA-103: "re-running it on the pinned inputs SHALL reproduce the record byte-for-byte", accepted by "Recompute-equality test in the site check suite".
  - REQ-LA-116's acceptance is "Recompute test over the pinned CSVs".
  - Q-L29 (verbatim): "Commit derived per-task counts and rates only; no raw CSVs".
  - C-25 rules two recompute classes: `derived: offline` and `ingest: online-while-served`. Neither row carries the ruling.
- **Why it matters:** CI holds no HF bytes, so both `det · E` acceptances are unrunnable. An implementer would either commit the CSVs (violating Q-L29) or fake the test.
- **Proposed fix:**
  - **REQ-LA-103:** append "(per C-25; Q-L29) CI recompute is `derived: offline` from the committed per-task counts; byte-for-byte re-ingest is `ingest: online-while-served`, an agent act that records `unavailable{pinned_bytes_not_served}` once HF no longer serves the pinned bytes."
  - **REQ-LA-116:** "ingest-time recompute over the pinned CSVs (agent act, scratch only); CI checks the committed span and mix fields" (`det+agt · E`).
- **Recommended disposition:** accept.

### RV-06 — The frozen GAP-DX1 negative claim template uses a banned phrase
- **Severity:** major
- **Location:** §2.4.1 claims language l.422; REQ-LA-226 l.464; REQ-LA-004 l.270.
- **Status:** VERIFIED.
- **Evidence:**
  - l.422, from note 45 l.214: Negative — "… no difference was detected (Δ = …, p = …); network access is not supported as the cause on these tasks."
  - REQ-LA-226 requires diagnostic claims generated "using F12's templates".
  - Appendix B.2 item 16 and G.6 ban "no difference", which is also `site_banned`. Q-L9 adds "no lexicon amendment".
  - REQ-LA-004 bans the phrase only "for P2 or P4 results".
- **Why it matters:** a negative DX1 result is a likely outcome. It would either fail `check-site.sh` on `/external/` or need the lexicon exception Q-L9 refused. The template is hashed into `hh-gap-dx-prereg/1` by R8.35, so it must be fixed before that mint. It is still unminted, so this is a safe correction now.
- **Proposed fix:**
  - Add a resolution line above §2.4.1 (the quoted block stays verbatim): "Negative template, per Q-L9: '… the pre-registered permutation test did not separate arm B from arm A on these tasks (Δ = …, one-sided p = …); this does not show that network access has no effect on them.'"
  - Widen REQ-LA-004 to "P2, P4 or GAP-DX1 results".
- **Recommended disposition:** accept.

### RV-07 — Q-L32's pin set is not in B4's input register: "P4-C window records" are absent and W4/W4x are misfiled
- **Severity:** major
- **Location:** REQ-LB-304 l.807; REQ-LB-301 l.804; REQ-LB-303 l.806; note 49 F13 l.147–190.
- **Status:** VERIFIED.
- **Evidence:**
  - Q-L32 (verbatim): "Pin levels-gen3, exploration/selection, W4/W4x outcome and P4-C window records in GATE-LP1".
  - REQ-LB-304 (phase-4) adds six inputs "together with the W4/W4x outcome and P4-C window records named in F13's register".
  - F13's batch-1 register has 13 inputs (3 phase-2, 6 phase-4, 3 external, 1 spend). It files `p2-w4-outcomes`/`p2-w4x-outcomes` under **phase-2** and contains **no P4-C window record**.
  - REQ-LB-301 fixes "13 batch-1 inputs".
- **Why it matters:** an operator decision has no input row. R8.17/R8.22 would either drop it silently or invent an id, path and schema mid-ticket, and the GATE-G43 records table (REQ-LB-343) would not match the decision.
- **Proposed fix:**
  - Restate REQ-LB-304: "Phase-4 SHALL add [the six]. The P4-C window outcome record(s) required by Q-L32 SHALL be added to the F13 register by R8.17 with id, path, schema, codec home and unit before R8.22 drafts the records; the W4/W4x outcome records are the phase-2 inputs of REQ-LB-303 (per Q-L24; Q-L32)."
  - Make REQ-LB-301's count "13 + n (n = the Q-L32 window records)" and update the `inputs.json` delta in §3.4 to match.
- **Recommended disposition:** accept.

### RV-08 — A "removal" ruling at GATE-G42 creates an unrouted destructive external write (DS-3), and REQ-LB-334 understates Q-L16
- **Severity:** major
- **Location:** REQ-LB-334 l.837; §7.3.1 GATE-G42 l.1875; §7.4 AR-09; Appendix F F-12.
- **Status:** VERIFIED.
- **Evidence:**
  - The spec says "a removal becomes a separately confirmed DS-3 act by scoped insert", but no gate or HUMAN id owns its confirmation.
  - Nothing orders DS-3 relative to DS-1 or to the LP1 drafts that "pin R1" (Q-L43). Under a removal ruling, batch 1 would pin a revision that still holds the members ruled for removal.
  - Q-L16 (verbatim): "operator rules (deviation ADR vs removal) at the dataset-acts gate **before any upload**". REQ-LB-334 bars only a "new upload of `raw_receipts` or `store_segment` roles".
- **Why it matters:** this is a destructive write on a public dataset with no frozen act row (RI-11), and it may sit on the critical path to LP1.
- **Proposed fix:**
  - **REQ-LB-334:** "No dataset upload of any member or role, and no deletion, SHALL occur before GATE-G42 records the REQ-XH-105 ruling (per Q-L16)."
  - **GATE-G42:** add DS-3 as a conditional act row in its readout under the DS-1 act contract (frozen command, pinned path list, precondition reads, after-state, rollback), with the order chosen at O3 (proposed Q-L68).
- **Recommended disposition:** adapt. The text fix is accepted; the sequencing needs the operator.

### RV-09 — Q-L67 is enforced only for HN; the kit still specifies agent-written X post copy
- **Severity:** major
- **Location:**
  - REQ-LE-102 l.1371; REQ-LE-105 l.1374; REQ-LE-110 l.1379
  - §6.2 kit description; R8.29 l.1602
- **Status:** VERIFIED.
- **Evidence:**
  - Q-L67 (verbatim): "You write; disclose — the operator writes HN/X posts and replies from the kit's fact sheet".
  - REQ-LE-102: "Agents SHALL NOT produce paste-ready text for **Hacker News** posts or comments".
  - REQ-LE-105 (owner R8.29, an agent ticket) specifies the X thread's posts ("8–10 posts, each ≤ 280 weighted characters … post 1 SHALL say 'not a leaderboard'") and is accepted by a length leg over the kit file.
  - Note 56 OQ-E2-1 (l.405) recommended "Yes for both channels; agents supply facts and run the checker only", and note 56 l.387 calls the file an "X-thread skeleton". REQ-LE-110 bans only a "paste-ready HN reply".
- **Proposed fix:**
  - **REQ-LE-102:** "…paste-ready text for any HN or X post, comment or reply (per Q-L67)".
  - Define `x-thread.md` as a **skeleton**: per slot, its purpose, K ids, figure and image record, and no sentences.
  - **REQ-LE-105:** its predicates apply to the operator's thread passed through `--surface`.
  - **REQ-LE-110:** "paste-ready reply on any channel".
- **Recommended disposition:** accept.

### RV-10 — Agent proposals presented as operator decisions, and operator conditions dropped
- **Severity:** major
- **Location:** §2.4 l.392; §7.2.3 item 8 l.1854; §7.7; REQ-LD-042 l.1180 and the l.1190 act-table resolution; §6.4.1 L-13 l.1431 vs REQ-LE-132 l.1526.
- **Status:** VERIFIED.
- **Evidence:**
  - **Q-L63 attribution.** l.392 says "Q-L63 (seven-day launch freeze) places every DX1 window after day 7; the machinery is built after the freeze as well". l.1854 says "Q-L63 no experiment window during the seven-day freeze".
    - Q-L63 (verbatim): "Seven days; correction-only publication allowed". It says nothing about experiment windows or $0 machinery.
    - Note 57 F9 (l.540–541) is "UNVERIFIED (design proposal)", "Evidence kind: inference", and l.560 lists "the post-freeze DX1 placement" among the design proposals for O2.
  - **Q-L52 condition dropped.** The ledger has "Leave off **until verified** against the stacked chain-merge tooling". The spec has "GH-7 is recorded as declined by decision" (l.1190; also l.1180, §7.3 GATE-G44). "Declined" closes the question the operator deferred.
  - **Q-L18 made waivable.** Q-L18 (verbatim): "Enable before launch". GH-6 sits among the GitHub settings acts that L-13 makes "waivable per act", while REQ-LE-132 lists it under blocking L-8. Q-L62 confirmed the F14 split "as proposed", so two operator decisions now overlap on GH-6.
- **Why it matters:** "an agent recommendation is never recorded as an operator answer" (ledger §Q). Q-L52's condition is lost, and GH-6's class is ambiguous at the gate.
- **Proposed fix:**
  - **l.392:** "Note 57 F9 (design proposal, inferred from Q-L10, Q-L11 and Q-L63) places every DX1 window and its $0 machinery after day 7; this is a program-plan placement ratified with §7, not an operator decision." Do the same at l.1854. In §7.7, attribute "no experiment window, no HF re-pin" to REQ-LE-140 and Q-L26, not Q-L63.
  - **GH-7:** "left off pending verification against the chain-merge tooling (Q-L52); GH-7 is recorded `not_run{pending_chain_tooling_verification}` with owner and trigger, routed by CAP8.2".
  - **GH-6:** resolve by proposed Q-L72. The recommendation is that GH-6 is evidenced under blocking L-8 and excluded from L-13's per-act decline.
- **Recommended disposition:** accept (Q-L63, Q-L52); GH-6 → operator (Q-L72).

### RV-11 — `merged-with` is misapplied where the alias refines or contradicts its target (includes flagged item: REQ-LD-011)
- **Severity:** major
- **Location:**
  - REQ-LD-011 l.1164; REQ-LE-129 l.1523; REQ-LC-206 l.1063
  - REQ-LC-028 l.915 vs REQ-LH-002 l.1991
  - REQ-LC-218 l.1075; REQ-LC-236 l.1093; REQ-LE-120 l.1399; REQ-LE-126/127
- **Status:** VERIFIED.
- **Evidence:**
  - §0.3 l.54: merged-with means "the alias restates its target; its literal predicates are retained at the target"; "an alias that only refines its primary … stays **adopted**". Appendix A l.2042 adds that "both literal texts stay in force".
  - **REQ-LD-011 and REQ-LE-129 add predicates REQ-LC-206 lacks.** REQ-LD-011 adds "leads with release binaries", "README and getting-started". REQ-LE-129 adds "a '5 minutes' promise SHALL apply only to the release-binary path and only if its measured maximum is ≤ 5 min on both platforms".
  - **REQ-LC-206's owner precedes the evidence.** The owner is R8.24, which runs before R8.29 produces the record that "governs the numbers" (C-26). The merged aliases are owned by R8.29, so the coverage register would mark them satisfied at R8.24.
  - **REQ-LC-028 contradicts REQ-LH-002.** REQ-LC-028 requires `PASS` with `DISPATCH` "Before any Round-8 dispatch". REQ-LH-002 dispatches R8.1 in `--no-checker` mode, and both texts are "in force".
  - **Alias records missing.** Note 57 Part 8.3 records "LC-216/218 ← LC-015" and "LC-234/236 ← LC-026", but REQ-LC-218 and REQ-LC-236 list no alias. REQ-LE-120 omits REQ-LA-013, and REQ-LE-126/127 omit REQ-LC-249. REQ-LE-016 (R8.25) restates the GH-6 act of REQ-LD-152 (R8.27), with no alias recorded.
- **Recommendation on the flagged item:**
  - REQ-LD-011 → **adopted (alias of REQ-LC-206); interim numerals superseded-by(REQ-LE-129) (C-26)**, owner R8.29, acceptance `det+agt · D`: "docs review and the trace NR leg against R8.29's clone-timing record".
  - REQ-LE-129 → **adopted (alias of REQ-LC-206)**, owner R8.29.
  - REQ-LC-206 keeps R8.24 and reads "…states an interim range citing note 52 F5's dated samples; R8.29 replaces it with the measured range (REQ-LE-129)".
  - Update §0.3's "superseded-by only for REQ-LA-017" and the Appendix A counts at l.2054.
- **Fix for the others:**
  - REQ-LC-028 → "Before every Round-8 dispatch from R8.2 on (R8.1 under REQ-LH-002's `--no-checker` rule) … (per REQ-LH-002)".
  - Add the missing alias records.
  - Record REQ-LE-016 as an alias of REQ-LD-152, or move it to R8.27.
- **Recommended disposition:** accept.

### RV-12 — R8.31's "fail on any unclassified new hit" collides with the 424 broken links that Q-L12 accepted, and the launch-set move has no census
- **Severity:** major
- **Location:** REQ-LH-030 l.2019; REQ-LC-252 l.1109; Appendix H; R8.30 l.1603 and REQ-LC-119 l.985; REQ-LC-010 l.897; REQ-LC-102 l.968.
- **Status:** VERIFIED (by reading the detector scope in Appendix H against note 51; the detector was not re-run here).
- **Evidence:**
  - Appendix H classifies the 43 hits found by a detector run "over `docs`". REQ-LH-030: "R8.31 SHALL report them as classified and SHALL fail on any unclassified new hit."
  - Note 51 l.68/l.108: the R8.7 move "breaks 424 outbound links inside moved frozen files by design". Q-L12 "Accept + permalinks" accepts them.
  - R8.30 moves the five launch files to `docs/program/launch/`. The spec alone carries 113 relative links (O1's count), nearly all of which break at the new depth, and no ticket records a census for that move.
  - REQ-LC-010/102 rely on an "`844f199d` permalink"/"blob". The launch set has no blob at `844f199d`, because it was added on `claude/launch-spec`.
- **Why it matters:** R8.31 fails by construction. Either it fails, or an implementer widens the classified set ad hoc, which is the checker-weakening RI-06 forbids.
- **Proposed fix:**
  - **REQ-LH-030:** "…fail on any hit outside (a) Appendix H's classified set, (b) the R8.6 ADR's per-file census of the 424 accepted broken links in moved frozen files and (c) the R8.30 census of the launch set; (b) and (c) are machine-readable lists the detector run is compared against."
  - **R8.30 and REQ-LC-119:** "records the launch-set outbound-link census in the relocation ADR's dated addendum; `permalink_commit` for the launch set is the last commit before the move."
- **Recommended disposition:** accept.

### RV-13 — The dated write-up cannot be "dated at the signature" without a post-launch-commit change that re-opens acceptance
- **Severity:** major
- **Location:** REQ-LC-230 l.1087; REQ-LE-107 l.1376; REQ-LE-136 l.1530; §7.2.2 rows 385–386.
- **Status:** VERIFIED.
- **Evidence:**
  - Q-L48 (verbatim): "Publish with GATE-LAUNCH, dated at the signature".
  - The file is `docs/results/YYYY-MM-DD-first-results.md`. R8.28 commits it as a living draft, and R8.32 produces the acceptance records at the launch commit before the signature.
  - REQ-LE-136: "any later commit touching … `docs/results/` … SHALL re-open the affected items before posting".
  - No row sits between GATE-G45 and HUMAN-H25 that could rename the file or set its date, and the HN/X links need the final path.
- **Why it matters:** Q-L48 and REQ-LE-136 cannot both hold as written, and the posts would link a path that does not exist yet.
- **Proposed fix:** depends on proposed Q-L69. The recommended option (b) adds a HUMAN-H25 pre-posting step: "a dating-only commit (filename and dateline) is merged by the operator; L-4 is re-run for the write-up and L-9 CI on that commit, which becomes the launch commit of record."
- **Recommended disposition:** adapt (needs the operator).

### RV-14 — Two SHALLs disagree on what invalidates the claims trace
- **Severity:** major
- **Location:** REQ-LE-123 l.1402 vs REQ-LE-136 l.1530 and REQ-LH-029 (C-20).
- **Status:** VERIFIED.
- **Evidence:**
  - REQ-LE-123: a trace record is "invalidated by any later change to a surface, packet, publication record, lexicon or registry".
  - REQ-LE-136/C-20 list the re-opening public surfaces and say "build-memory records under `docs/build/` … do not".
  - But the packets live under `docs/build/reports/` (Appendix B header), and `scripts/claims/`, `scripts/claims-lexicon.json` and the sentence registry are absent from C-20's list.
- **Why it matters:** a packet or lexicon edit after the launch commit is a trace-invalidating change under one SHALL and a non-event under the other. L-4/L-11 are blocking.
- **Proposed fix:** append to REQ-LE-136 and REQ-LH-029: "…do not, except packets and publication inputs referenced by `scripts/claims/register.json` and any change under `scripts/claims/`, to `scripts/claims-lexicon.json` or to `scripts/site/config/sentences.json`, which re-open L-4 and L-11 (REQ-LE-123)."
- **Recommended disposition:** accept.

### RV-15 — The required human cold reader has no defined class at GATE-G45 and no consent rule
- **Severity:** major
- **Location:** §6.4.1 preamble l.1413; GATE-G45 l.1878; HUMAN-H24 l.1889; REQ-LE-127 l.1521; REQ-LH-045.
- **Status:** VERIFIED.
- **Evidence:**
  - Q-L49 (verbatim) makes the reader required: "…plus one human reader recorded `human-completed`".
  - The spec files it "under L-5". F14's L-5 (verbatim) covers only the agent record: "3 of 3 valid sessions, each 5/5 critical correct…".
  - The human answers questions 1–5, all of them critical. Nothing says whether a wrong critical answer is a "critical cold-reader failure" (Q-L62: "cannot be waived"), or whether a missing human reader blocks the gate.
  - The record commits a third party's answers to a public repository, and no consent or anonymity rule exists.
- **Proposed fix:** depends on proposed Q-L70. The recommended option (a) appends to REQ-LE-127: "The human reader's record (anonymised; consent recorded `provided: yes/no`) is required evidence under L-5 but informational: it never decides L-5's pass or fail; wrong answers are recorded as findings for R8.33; its absence blocks unless the operator waives it in verbatim words."
- **Recommended disposition:** adapt (needs the operator).

### RV-16 — The `experiments.md` → `examples.md` rename conflicts with the frozen-move machinery
- **Severity:** major
- **Location:** REQ-LC-102 l.968; REQ-LC-111 l.977; REQ-LC-117 l.983; REQ-LC-116; REQ-LC-104/113.
- **Status:** VERIFIED (re-read). The conflict is inferred from the predicates, not executed.
- **Evidence:**
  - REQ-LC-102: "Every moved file's sha256 and byte count equal the blob at its old path in `844f199d`", checked by `check-relocations.sh [moved]`.
  - REQ-LC-111: every old path holds a stub "generated … from the map … never hand-edited".
  - REQ-LC-117 wants the `docs/experiments.md` stub to point "to `examples.md` and to `program/experiments/`", which is two targets. `examples.md` stays living (REQ-LC-116).
- **Why it matters:** if the rename is a map entry, `[moved]` freezes a living page's bytes. If it is not, its stub cannot be generated, and a hand-made stub violates REQ-LC-111. R8.7 cannot satisfy both.
- **Proposed fix:** add to REQ-LC-104/113: "The rename is a map entry with `mode: living`; `[moved]` checks sha256 and bytes only for `frozen`/`historical` entries; `gen-redirect-stubs.py` emits the two-target stub of REQ-LC-117 for that entry."
- **Recommended disposition:** accept.

### RV-17 — REQ-LE-138's restated order contradicts the registered chain (flagged item)
- **Severity:** minor
- **Location:** REQ-LE-138 l.1550; REQ-LH-027.
- **Status:** VERIFIED.
- **Evidence:**
  - The row reads "… GATE-G43 (LP1) → VD-1 → R8.24/R8.28 (DOCS-5/6) → the release chain (R8.25–R8.27) → GH acts → R8.29 … (per C-12)". In §7.2.2, VD-1 runs inside R8.27 (row 377), R8.28 depends on R8.27, and DOC8.c (R8.30) follows R8.29.
  - C-12 is the id-mapping ruling and authorizes no reordering. The row's acceptance ("Manifest order; guard") cannot pass against its literal text.
- **Judgement:** "chain governs" is legitimate in substance. REQ-LH-027 discharges ordering requirements "by the registered manifest order, reviewed at GATE-G40", and note 57 §3.3 items 4, 6 and 7 justify each departure. The defect is the literal text.
- **Proposed fix:** "Round 8 SHALL follow §7.2.2 from R8.12 (E2-T1) to GATE-G45 (LAUNCH). Departures from note 56 l.464 — VD-1 after merge checkpoint 1 (C-30), DOCS-6 after the release, DOC8.c after the kit (Q-L45) — are discharged under REQ-LH-027 (note 57 §3.3 items 4, 6, 7)."
- **Recommended disposition:** accept.

### RV-18 — Five of O1's REQ-LH owner assignments cannot observe what they own (flagged item)
- **Severity:** minor
- **Location:** §7.10. Appendix A rows marked "(O1)".
- **Status:** VERIFIED.
- **Evidence:** the 48 O1 assignments were tallied: GATE-G40 10; R8.1 7; R8.30 3; R8.32 3; others 1–2 each. Most are sound. These five are not:
  - REQ-LH-008 (owner R8.23): "`inputs.json` SHALL change only in R8.23 and R8.38". Its acceptance is "`git log` over Round 8", which R8.23 cannot see.
  - REQ-LH-009 (R8.16): producer records include the corrections note and rollup (R8.2) and the dataset scans (R8.21).
  - REQ-LH-014 (GATE-G46): "$0 for every row except GAP-DX1", checked by the "CAP8.2 spend table".
  - REQ-LH-025 (R8.1): ADR allocation for every ADR-landing ticket.
  - REQ-LH-033 (R8.27): every Q-L8 act, including DS-1 (R8.22) and DS-2 (R8.36).
  - REQ-LC-028 (R8.1) is merged with REQ-LH-002 (GATE-G40), and REQ-LH-002's "from R8.2 on" clause is round-wide.
- **Proposed fix:** give round-wide invariants owner **CAP8.1**, enforced from R8.1 by guard legs where one exists. List the enforcing row in the acceptance: REQ-LH-008 → CAP8.1 (guard inputs leg from R8.1); REQ-LH-009, 025, 033 → CAP8.1; REQ-LH-014 → CAP8.2. Leave the other 43 as assigned.
- **Recommended disposition:** accept.

### RV-19 — Count inconsistencies (includes flagged item: "nine" vs eleven amendment lines)
- **Severity:** minor
- **Location:** §7.4 l.1916; Appendix F l.2775; GATE-G40 l.1873; §1.2 l.159; Appendix A l.2054.
- **Status:** VERIFIED.
- **Evidence:**
  - **Nine vs eleven.** §7.4 copies note 57 l.283 ("nine frozen-spec requirement amendment lines (XF-009/132 counted once …)"). The register it summarizes has AR-06 4 lines (XF-114, XF-129, XC-014, XF-009/132 as one), AR-07 6 lines (XF-116, 118, 121, 134, 135, XD-222) and AR-08 1 line (XB-116), which is **11**, plus conditional XH-105. NQ-1's own list (l.206) names the same 12 ids. Appendix F's eleven is right, and note 57's "nine" is an arithmetic slip.
  - **474 vs 522.** GATE-G40's pre-registered content says "the Round-8 REQ-L coverage register (474 candidates…)", but REQ-LH-026 says "counts 522 candidates".
  - **Restatement counts.** §1.2 claims C-11 restated 11 rows and C-12 10, but `(per …)` markers give 3 and 7 (any mention: 4 and 8). Appendix A claims "122 rows are restated"; 111 rows carry a `(per …)` marker. The Q-L counts do reproduce.
- **Proposed fix:**
  - §7.4: "eleven frozen-spec requirement amendment lines (XF-009/132 counted once) plus REQ-XH-105 conditionally; note 57 Part 5's 'nine' is corrected here (per O2 RV-19)".
  - GATE-G40: "522 ids (474 note candidates + 48 program)".
  - Recompute the §1.2 and Appendix A restatement counts by script, or drop them.
- **Recommended disposition:** accept.

### RV-20 — NQ-1 and NQ-2 are framed incompletely, and REQ-LH-007 presumes NQ-2
- **Severity:** minor
- **Location:** §1.3 l.206–207; Appendix F F-13…F-32; REQ-LH-007 l.1996; RI-15.
- **Status:** VERIFIED.
- **Evidence:**
  - **NQ-1's scope.** NQ-1 asks only about the requirement amendment lines. Appendix F also routes the **20 relocation pointer lines** to "approver — per NQ-1", and NQ-1 does not say whether Q-L12/Q-L5 already approve them.
  - **NQ-2's alternative.** NQ-2 offers "three merge checkpoints … in place of a single end-of-round merge". A single end-of-round merge makes launch impossible before GAP-DX1, because REQ-LD-136 needs a tag on a merged-main SHA and L-1 needs merged LP1 records. Its "no" option is therefore not a coherent alternative under Q-L11.
  - **REQ-LH-007 presumes the answer.** It states the three checkpoints as SHALL while §1.3 says "nothing in this spec presumes their answer".
- **Proposed fix:**
  - **NQ-1:** add "…and the 20 relocation pointer lines (F-13…F-32), or does Q-L12 already approve those?"
  - **NQ-2:** reframe as "(a) three checkpoints as minimums (recommended); (b) checkpoints plus any further merges at will; a single end-of-round merge is incompatible with Q-L11".
  - **REQ-LH-007:** mark it "(subject to NQ-2)".
- **Recommended disposition:** accept. These are text fixes to the questions; the answers stay the operator's.

### RV-21 — The exploration numeral is stale in the kit, and B.3's precision claim is false for K8
- **Severity:** minor
- **Location:** CL-12 l.2601; B.3 l.2631; K8 l.2642; K11 l.2645; §3.2 l.573–575.
- **Status:** VERIFIED.
- **Evidence:**
  - CL-12 renders "+4.5 points" "until the exploration record is pinned at GATE-G43 (Q-L32); the registry then renders it at its interval's decimals ('+5')".
  - The kit is built after GATE-G43 (R8.29), yet K8 reads "Exploration +4.5 points … now". B.3 asserts "their numerals already follow strict precision".
  - After the pin, the site's plain sentence ("+5") sits beside the byte-exact §8.8 statement 1 ("+4.5"): two numerals for one quantity on one page.
  - K11 reverses CL-15's order and unit: "per attempt ($0.057 vs $0.034)" vs "per trial ($0.034 vs $0.057)". Q-L9 says "per trial".
- **Proposed fix:**
  - Add under B.3: "K8 renders CL-12's generated sentence (after GATE-G43, '+5 points'); K rows are descriptive and the generated sentence governs."
  - K11 → "($0.034 vs $0.057) per trial".
  - Settle the adjacent-numeral presentation by proposed Q-L71.
- **Recommended disposition:** adapt.

### RV-22 — The screenshot tool's dependency posture was dropped (headless Chrome)
- **Severity:** minor
- **Location:** REQ-LB-246 l.742; RI-07.
- **Status:** VERIFIED (against note 48 l.521).
- **Evidence:** note 48 specifies "`shoot.py`, stdlib + an installed Chrome; outside CI". The spec row omits both qualifiers. §7.4 has no browser ADR, and the brief ⚑ says "no new dependency without an ADR".
- **Proposed fix:** append "stdlib-only Python driving an operator-installed Chrome; runs outside CI and the site build; not a repository dependency (RI-07)".
- **Recommended disposition:** accept.

### RV-23 — The supersession of Q-L4's "operator-run crates.io publish" by Q-L66 is not recorded
- **Severity:** minor
- **Location:** §1.1 l.91 and l.153; brief §2.2 Q-L4; brief §6 ⚑ "The eight §2.2 decisions bind".
- **Status:** VERIFIED.
- **Evidence:**
  - Brief §2.2 shows Q-L4's option as "v0.2.0 + crates — CHANGELOG for rounds 5–7, release binaries, **operator-run** crates.io publish".
  - Q-L66 later decided "Agent with confirm" for the crates publish actor, and REQ-LD-127 has the agent publish.
  - The spec records C-33 for Q-L1's option text but nothing for Q-L4. R8.25's "[0.2.0] (rounds 5–8)" likewise extends Q-L4's "rounds 5–7".
- **Proposed fix:** add to §1.1: "Q-L66 (2026-11-29T22:02Z, the operator's later explicit answer) governs the publish actor over Q-L4's option description; the 0.2.0 CHANGELOG covering Round 8 extends Q-L4's 'rounds 5–7' because the tag follows Round-8 work."
- **Recommended disposition:** accept.

### RV-24 — Cold-reader validity cannot be verified from what the record captures
- **Severity:** minor
- **Location:** REQ-LE-125/126 l.1519–1520; REQ-LH-045.
- **Status:** PARTIALLY VERIFIED (the spec text was read; harness tool inheritance is inferred, not tested).
- **Evidence:** a session "having repository/search access SHALL be void", but REQ-LE-126 records only harness and model. Build-harness subagents normally inherit repository and shell tools, and some fetch tools return model summaries, which makes the 6,000-word budget unmeasurable.
- **Proposed fix:** "The record SHALL list each session's tool manifest (fetch-only, allowlisted to the two origins, raw-text fetch) and a working directory outside the repository."
- **Recommended disposition:** accept.

### RV-25 — Small corrections (batch)
- **Severity:** minor
- **Status:** VERIFIED unless marked otherwise.
- **(a) REQ-LA-006 l.272:** the cited records do not carry `344_R7.10`. The phase-4 publication record says `"ticket": "post-round-tail"` (reviewer inspection). Fix: cite "the Q-L42 dated correction note" as the source (per Q-L42).
- **(b) REQ-LA-111 l.326:** add "(per C-23) the P4-C network cell reads 'no network'".
- **(c) REQ-LA-012 l.278:** "(per C-10; Q-L20)" should cite note 43 OQ-3 and C-10. Q-L20 concerns XF-114/129.
- **(d) §0.3 l.56:** the "post-launch block" range REQ-LA-216…229 includes REQ-LA-226, which R8.10 owns pre-launch. Exclude it.
- **(e) REQ-LD-137 l.1269 and GATE-G44:** REL-1 at "the merged-main SHA". `workflow_dispatch` takes a branch or tag ref, not a SHA (reviewer statement, not re-verified here). Fix: "`--ref main` while `main` is at the merged-main SHA; the record asserts the run's `headSha`".
- **(f) REQ-LD-125 l.1257:** "sha256 checked against the value recorded at decision time". No digest was recorded with Q-L15. Cite note 54 F16's apache.org digest `cfc7749b…3d30`, listed in GATE-G40's readout.
- **(g) REQ-LB-338 l.841:** "spend waterfall" → "cumulative step chart (chart (f)) (per Q-L36)".
- **(h) REQ-LE-139 l.1551:** the branch "If GATE-G47 (LP2) and VD-2 land before R8.32" is unreachable in §7.2.2. State that the site shows `pending{operator_spend_gate}` at launch.
- **(i) REQ-LC-240 l.1097 and F-08:** mark it "(per Q-L47; Appendix F F-08)". F-08 is owned by R8.10, but `docs_banned` lands in R8.19 (C-33). Split the `docs_banned` clause into its own line owned by R8.19.
- **(j) REQ-LC-121 l.987 vs REQ-LC-010 l.897:** the census is computed in R8.6's ADR; R8.7 re-verifies it without editing the ADR.
- **(k) HUMAN-H26 l.1891 and §2.4.2:** the §2.4.2 heading says "verbatim from note 45 F13", but its closing paragraph is synthesis. Mark it "(synthesis)". The cited balance "3.42965" predates `2026-11-27-fp-p4c-settlement-confirm.json` ("3.42963"; reviewer inspection).
- **(l) Q-L59:** the channels appear in §6.2 and HUMAN-H25, but no requirement row carries them. Add them to REQ-LE-137.
- **(m) REQ-LE-008 l.1322 and REQ-LE-016 l.1330:** non-normative verbs; use SHALL. REQ-LE-008's README/FAQ predicate is checked by REQ-LE-112 and REQ-LC-229; cite them.
- **Recommended disposition:** accept all.

## Proposed operator questions (Q-L68+)

These need an operator decision; the author cannot settle them. Recommendations are the reviewer's and are not answers.

| id | question | options | recommendation | finding |
|---|---|---|---|---|
| Q-L68 | If GATE-G42 rules "removal" for the public `raw_receipts`/`store_segment` members, when does DS-3 run relative to LP1? | (a) DS-1 → DS-3 → delta scan → LP1 drafts pin the post-removal revision; launch waits for it. (b) LP1 pins R1, and the card states "removal pending" with DS-3 after launch under its own act row. (c) Make the dataset private until DS-3. | (a): records never pin bytes ruled for removal | RV-08 |
| Q-L69 | How is the write-up "dated at the signature" (Q-L48) without a silent post-launch-commit change? | (a) Name and date it at the planned signature date in the launch commit; if the signature slips, the readout records both dates and nothing is renamed (adapts Q-L48). (b) A dating-only commit after the signature, merged by the operator, with L-4 re-run for the write-up and L-9 CI; that commit becomes the launch commit of record (keeps Q-L48 literally). (c) An undated filename with a dateline added in (b)'s way. | (b) | RV-13 |
| Q-L70 | What is the human cold reader's role at GATE-G45 (Q-L49 makes it required)? | (a) Required, informational: absence blocks unless waived; wrong answers become findings, not a Q-L62 critical failure. (b) Its critical answers count under Q-L62 (non-waivable). (c) Optional. In every option, the record is anonymised and consent is recorded. | (a) | RV-15 |
| Q-L71 | After GATE-G43 pins the exploration record, how is the exploration estimate shown beside the byte-exact §8.8 statement ("+4.5")? | (a) Strict D-2 "+5 points" in the plain sentence and kit, with a fixed caption "rounded to whole points; the recorded statement reads +4.5". (b) Quote "+4.5" as a packet value verbatim (Q-L9's "packet values verbatim where quoted as values"). (c) The plain sentence carries no numeral and defers to the verbatim statement. | (a): keeps Q-L9 strict | RV-21 |
| Q-L72 | Is GH-6 (secret scanning + push protection) blocking at GATE-G45? Q-L18 says "Enable before launch", but Q-L62's confirmed F14 split makes settings acts waivable under L-13. | (a) Blocking under L-8, excluded from L-13's per-act decline. (b) Waivable under L-13 with recorded verbatim words. | (a) | RV-10 |
| Q-L73 | To make L-11 passable, the operator writes the day-0 HN/X texts before GATE-G45 (in HUMAN-H24) and runs the trace on them. Confirm, or move L-11's operator-text audit to a pre-posting check in HUMAN-H25 (which amends the Q-L62-confirmed F14 split)? | (a) Write before the gate (HUMAN-H24); re-trace changed texts in HUMAN-H25. (b) Audit after the gate, which changes F14's L-11. | (a) | RV-01 |

NQ-1 and NQ-2 stay open for O3, with the text refinements of RV-20.

## Summary, verdict and limitations

**Counts by severity:** blocker 1 (RV-01) · major 15 (RV-02…RV-16) · minor 9 (RV-17…RV-25, RV-25 a batch of 13 small corrections) · nit 0 reported separately. **Operator questions proposed:** 6 (Q-L68…Q-L73).

**The five synthesis-flagged items:**

| flagged item | verdict |
|---|---|
| "nine" vs eleven amendment lines | Eleven is correct (RV-19) |
| REQ-LD-011 as merged-with REQ-LC-206 | Wrong; adopted, owner R8.29 (RV-11) |
| REQ-LH owners "(O1)" | 43 of 48 sound; five round-wide invariants re-owned (RV-18) |
| Keyword-rule tags | Unreliable, ≈ 47 % wrong in a 62-row sample (RV-03) |
| REQ-LE-138 vs the chain | "Chain governs" is legitimate via REQ-LH-027, but the restated text must be replaced (RV-17) |

**Coverage.** Every done row's REQ ids are present, with owners matching Part 8.2. Every OL-* is mapped, and none is name-checked only. Two discharges depend on fixes: OL-21 (launch kit) on RV-09, and OL-22 (GATE-LAUNCH) on RV-01, RV-13 and RV-15. Nothing in v0.1 authorizes spend, external writes or a dependency without a gate or ADR, except the gaps named in RV-08 (DS-3) and RV-22 (Chrome posture).

**Verdict: needs-rework (bounded).** All findings except Q-L68…Q-L73 are author-fixable text changes inside the spec, and none changes the 57-row partition. Fold RV-01…RV-25 into v0.2 with a delta paragraph, and put Q-L68…Q-L73 with NQ-1/NQ-2 at O3. After that the spec is ready to disposition and ratify. RV-03's tag re-derivation is the largest mechanical edit, at about 520 cells.

**Limitations.**
- The tag error rate comes from a judged 62-row sample, not a full re-derivation.
- Section reviewers' judgements were re-read at the spec lines, but several source-side facts rest on their inspection and are not re-verified here: note 48 l.521; the 3.42963 settlement figure; `workflow_dispatch` ref semantics; the phase-4 publication record's ticket field.
- The repo-docs detector was not re-run (RV-12 is argued from the detector scope and note 51's census).
- No spend, no external reads beyond the repository, and no execution beyond the read-only guard run.
- `bash scripts/check-living-docs.sh` scans tracked files only. This note is untracked until the coordinator commits it, so the checker's OK does not cover its bytes. A separate grep of this file for personal absolute paths (macOS user-home and Linux home prefixes) found none.

## Open questions

| id | question | owner | affects | operator decision? |
|---|---|---|---|---|
| Q-L68…Q-L73 | as tabled above | operator at O3 | §3.4, §4.3, §6.2, §6.4, §7.3, R8.22, R8.28, R8.32, HUMAN-H24/H25 | yes |
| NQ-1, NQ-2 | as in spec §1.3, with RV-20's refinements | operator at O3 | Appendix F, REQ-LH-007 | yes |
| O2-OQ-1 | Re-derive all 522 tags (RV-03) in the v0.2 fold-back, or mark them provisional for GATE-G40? | coordinator (O2 disposition) | Appendix A, REQ-LH-026, R8.1 | no |

## Spec requirements emitted

None. This review emits no new requirement ids. Any fold-back that needs a new id takes the next free number in its row's hundred (§0.3).

## Handoff

- **Coordinator (Appendix E):** disposition RV-01…RV-25 with the recommended `accept`/`adapt`. RV-08, RV-10 (GH-6), RV-13, RV-15 and RV-21 carry operator dependencies, so add Q-L68…Q-L73 to the ledger §Q as pending rows. The v0.2 author applies the accepted fixes, with exact text where given above, and records a delta paragraph.
- **Note 57:** RV-01's HUMAN-H24/H25 placement and RV-19's "nine" are defects inherited from note 57 (l.257, l.283). Correct them by the spec's text, which governs, not by editing the frozen note.
- **O4 (decompose-spec):** build the coverage register from the corrected Appendix A, including the `verify_at` legs of RV-02 and the re-derived tags of RV-03. Re-check that REQ-LE-138's replacement text (RV-17) matches the registered order.
