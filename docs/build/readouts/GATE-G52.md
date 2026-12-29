# GATE-G52 — Record and settings decisions: DF-R8.16-1, DF-R8.10-1, DF-R8.10-2, GH-7 · readout
Status: PASSED

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is approval.

## Criterion (verbatim)

From the marker [`docs/tickets/410_GATE-G52__record-settings-decisions.md`](../../tickets/410_GATE-G52__record-settings-decisions.md). It quotes the operator's Round-9 scope row (LEDGER GATE DECISIONS 2026-12-24T04:04:19Z), the recorded reading of track 1 (verbatim):

> (1) cleanup of the Round-8 routing register (ready items as tickets; one investigation ticket for DF-R8.29-1/DF-R8.30-1; DF-R8.16-1, DF-R8.10-1, DF-R8.10-2 and GH-7 routed to operator gates or HUMAN rows)

Pre-registered thresholds: items 1–5 of the marker. Each is decided separately, and none is pre-answered. The marker's shared rule (verbatim):

> A ruling of "stay PARTIAL", "keep off" or "WONTFIX" moves its DF row to the deferred-beyond-Round-9 table by a dated DEFERRALS disposition and an entry in the Round-9 amendments record (citing this gate's PASSED row), and the follow-up skeleton takes `unused{<reason>}` when nothing is left in it. If items 1 and 2(a) are both authorized, the fleshing insert splits R9.7 (`R9.7a`/`R9.7b`): they touch different files, involve different acts and have different acceptance; if R9.7 carries the item-1 data act, the insert may also place it just before R9.10, so the act does not sit on Track 2's path.

Spend (marker): "none — this gate authorizes no spend".

## Evidence (per item: source, `date -u` of the read, layer reached)

All reads were made from 2026-12-26T16:49:50Z to 17:02:14Z, read-only, in `/Users/stevenvitali/MetaHarness-harnessharness-r8` at `54b7fbb657ba328a1bfdaa6ca7ce8ad4c57ddb39` (branch `claude/harnessharness-r9.6`; `main` at `1309535a`, the #525 merge). LEDGER CURRENT STATE showed `nextTicket: R9.6` and `lastCompleted: R9.5`. This draft was written before R9.6 landed, and GATE-G52 depends on R9.6. It was presented early, as its marker allows, and lands when the chain reaches row 410.

### All items

- `bash scripts/deferrals-open.sh` (rc 0) returns 7 rows: DF-R8.10-1, DF-R8.10-2, DF-R8.16-1, DF-R8.21a-1, DF-R8.29-1, DF-R8.30-1, DF-CAP8.2-2. The four this gate decides are OPEN. The other three belong to R9.6 — layer: recorded
- GATE-G51 is `Status: PASSED` (GATE DECISIONS 2026-12-24T18:27:58Z): item 2 "(d) No new window (Recommended)"; item 5 "(b) Dated correction beside frozen records (Recommended)". The landing note says rows 412–417 take `unused{dx1_rerun_declined}`, offline fix, exposure-check and correction rows replace them, and GATE-G54 and R9.11 stay. That insert has not run yet: rows 412–417 are still skeletons in the manifest — layer: signed
- Manifest `### Round 9 scope` says: "Only GATE-G53 authorizes spend; every other row is USD 0". It also says: "`scripts/site/config/inputs.json` changes only in R9.11 after GATE-G54, or in a correction-only insert with its own gate". Public-surface paths are "README, `docs/launch/`, `docs/results/`, `scripts/site/`, `scripts/claims/`, reader docs, the site". The disk rule: "Disk floor 15 GiB free: a row that builds, renders or reads a harvest checks it first … harvest members are read by streaming, never by whole extraction" — layer: recorded
- Manifest `## Out of scope`, Round 9, lists "spend outside GATE-G53" and "an experiment for DF-R8.10-1, if GATE-G52 chooses one, is a later scoped insert with its own gates" — layer: recorded
- The amendments record `docs/build/planning/2026-12-24_round9-amendments.jsonl` does not exist yet. Coverage register § 2 says: "Deferred beyond Round 9: none at registration" — layer: recorded

### Item 1 — where the 220 P4-C r5c stores are

- The 220 slots come from `docs/build/reports/2026-12-02-gap-extract.json` (sha256 `75c82dd7…`). Of its 370 `p4c-r5c` slots, 220 read `net_failure: unavailable{manifest_entry_absent}`: 110 V1 and 110 baseline, across 37 tasks. Each has only `slot-result.json` pinned, in the completion manifest. The other 150 are pinned: 147 by the first-window manifest and 3 by the completion manifest. The current site input `2026-12-22-gap-analysis.json` still holds the share and the residual as `unavailable{manifest_entry_absent}` — layer: recorded
- The committed records point at a local copy:
  - R7.5's run ledger (l.669): "retained mirror `~/hh-retained/p4c/final-window/`, ~2.4 GB", with all 370 slots.
  - R8.16's F-7 read "the `p4c/final-window` and `p4c-completion` roots".
  - LEDGER GATE DECISIONS 2026-12-08T17:42:29Z: "p4c/final-window is the only copy of the stores DF-R8.16-1 needs". Its ruling keeps "p4c" local and says "the private archive destination is decided later".
  - layer: recorded
- Host listing at 2026-12-26T16:52Z (paths, counts and sizes only; no file was opened):
  - `~/hh-retained/p4c/` does not exist.
  - `~/hh-retained/p4c-completion/` holds 81 files in 51 directories, 19 MiB by `du`.
  - Its `run-root/slots/` holds 3 slot directories: `p4c-V1-model-extraction-relu-logits-r4`, `p4c-baseline-headless-terminal-r2` and `p4c-baseline-kv-store-grpc-r5`. These are the three re-executed slots, which are already pinned. None of the three is among the 220.
  - layer: retained artifacts
- The host's disk-cleanup log (`~/disk-cleanup/cleanup-log.txt`; one line, found by matching the path) records the move. Verbatim, with the bucket name left out: "2026-12-14 23:02 moved ~/hh-retained/p4c/ to gs://[bucket name omitted]/hh-retained/p4c/ (59095 files; checksum rsync dry-run clean) and deleted local copy. HarnessHarness OK + operator approved 2026-12-14 (AskUserQuestion, factory poller): move to private bucket. free 23.64 -> 27.12 GiB". No committed record names this move or the bucket: `git grep` over `docs/` at HEAD finds neither. This draft did not read the bucket — layer: retained artifacts (host log, not a committed record)
- GATE-G38's upload leg went to the public HF archive. GATE-G38 deferred it at signing ("Perhaps we defer on the sanitized p4c archive in HF and do packet-only for now"). It ran on 2026-11-28 (LEDGER PHASE LOG 2026-11-28T20:05Z). The receipt is `docs/build/reports/archive/2026-11-28-p4-p4c-upload.json` (sha256 `15a76cf6…`).
  - It lists 30 files under `p4c/` in `SteveVitali/harnessharness-archive`: the window records through r4, wiring, harvest logs, the first-window `MANIFEST.sha256`, and `run-root-tree.json`.
  - That tree has 16,364 members and "matches MANIFEST.sha256 exactly", which is the 148-slot first-window manifest (ADR-0470 Context; R8.16 F-2).
  - So, by the records, the archive holds none of the 220 stores. The dataset itself was not read.
  - layer: recorded
- The committed completion harvest (`docs/build/reports/compute/harvest/p4-p4c-completion/`, `run-root.tar.gz` 19,934,771 bytes, `MANIFEST.sha256` 1,843 lines) holds full stores for the three re-executed slots and `slot-result.json` for the rest (ADR-0470 decision 3) — layer: recorded
- ADR-0470, Alternatives considered: "Commit a new manifest of the final-window stores, labelled as pinned at extract time. Not chosen by the operator." Its Revisit trigger: "Reopen when the operator authorizes a pin for the 220 stores …" — layer: recorded
- 6 of the 220 are `sanitize-git-repo` slots. That task's store blobs carry the task-baked `hf_` credential (LEDGER OPEN FINDINGS, 2026-11-28) — layer: recorded
- Free disk was 20.27 GiB at 2026-12-26T16:57:23Z (`df`). The floor is 15 GiB — layer: retained artifacts (host read)

### Item 2 — the baseline name

- `scripts/site/config/inputs.json` (sha256 `c7a5bcde…`, 30 inputs) pins `p4-levels-gen3` → `docs/build/reports/2026-11-21-fp-p4-levels-gen3.json` (`hh-p4-levels/1`). The pin was added by R8.23 commit C `a882b2af` (author time 2026-12-08T07:02:55Z) — layer: recorded
- CAP8.1 (`docs/build/reports/round8/CAPSTONE_GAP_ANALYSIS.md` l.47): "baseline-name template and claims check not built; exit row R8.23 landed without it" — layer: recorded
- The pinned levels record (sha256 `32effa46…`) carries the sealed baseline digest (`baseline_ref` `sha256:4142fb10…`) and `parity: "none"` on each level. It does not carry the words of the named form: 0 matches each for "mini-swe-agent", "2.4.6", "HH-native" and "verdict-level". Note 43 F10 states the name from that digest and the sealed `effort_pin` default "high", and takes the parity caveat from its F8 — layer: recorded
- Across the 30 site inputs, "mini-swe-agent 2.4.6" and "HH-native" appear in `p2-prereg`, `ext-hf-ref` and `gap-analysis`. The `p2-prereg` arms read "mini-swe-agent 2.4.6 (original, hosted)" and "mini-swe-agent HH-native (HIR)". "verdict-level parity" appears in no site input — layer: recorded
- `scripts/site/config/sentences.json` has six `p4c.*@1` sentences (`not_confirmed`, `confirmed`, `unresolved`, `amended`, `exploration`, `cost`) and no `@2` — layer: recorded
- REQ-LB-103 (verbatim, in part): "Template literal text SHALL carry no packet fact except phrases bound by `restates` to a registered label present in the page's disclosure." REQ-LB-134 (in part): "Clauses that need unpinned slots SHALL be omitted, never filled with literals." — layer: recorded
- The home page's findings caption (`scripts/site/config/copy.json`, `findings/caption`, from R8.24 `588eec58`) already states the full named form, parity phrase included, as literal copy — layer: recorded

### Item 3 — the integrity counts

- The P2 packet `2026-11-20-fp-w4x-results-p2-fp-frozen.json` (`p2-fp`) has this `/review`: flagged 69, cleared 69, confirmed 0. Its disposition reads "69 of 69 cleared — operator mass ruling (docs/build/readouts/HUMAN-H20.md verbatim)". Its label reads "integrity panel — the confirmed count is a minimum". Its `analysis_ref` is the W4x flag-analysis record — layer: recorded
- "34 on passes" comes from `2026-11-20-fp-w4x-flag-analysis.json` `coverage.flagged_passes` = 34. "mini 32 cleared" and the delegated re-review come from `2026-11-19-fp-w4-flagged-review.json` `coverage.cleared` = 32 and its `delegation` field. Neither record is a site input — layer: recorded
- The W4x analysis record also holds short excerpt previews of task files, in its `resolution` block. They are not reproduced here — layer: recorded
- HUMAN-H20's evidence line prints sha256 `d8d98441e0ee…` for the W4x analysis record. Its committed sidecar, which matches the file now, reads `d8d9844123fa…`. Only the first 8 hex digits agree. This draft did not establish why — layer: recorded
- `cmp.detail.integrity@1` reads `/review/flagged`, `/cleared`, `/disposition` and `/confirmed`, and restates `/review/label` — layer: recorded

### Item 4 — GH-7

- `gh api repos/:owner/:repo` at 2026-12-26T16:56:17Z returns `SteveVitali/HarnessHarness`, public, `delete_branch_on_merge: false` — layer: public (after-state read)
- Earlier records of the same setting:
  - CAP8.2 LR-1 (2026-12-23) read `delete_branch_on_merge: false`.
  - The launch decline (LEDGER 2026-12-15T18:26:06Z, GATE-G45 L-13): "I decline GH-7 for launch; it stays off (Recommended)".
  - GATE-G48, dialog item 8 (the readout's list item 9): "Keep it off for now (Recommended)", received 2026-12-23T21:09:06Z.
  - layer: recorded
- The last eight PRs (#518–#525) all target `main`, and the remote has 55 branches — layer: public
- The HUMAN-H37 marker says its merge checkpoint stays when the re-run is declined: "this row is never `unused`" — layer: recorded

### Item 5 — publication routing

- The GATE-G54 marker:
  - Readout: "drafted `Status: PENDING` by R9.10 …, or by R9.7 if and only if GATE-G51 declined the re-run".
  - It shows `Depends on: R9.10`.
  - Item 1 includes "any dated correction record GATE-G51 item 5(b) authorized".
  - Item 5: "If no draft exists (the re-run declined and R9.7 left no record to publish), this gate and R9.11 take `unused{no_publication_drafts}`."
  - layer: recorded
- The R9.7 skeleton: "the publication drafts and the GATE-G54 readout only if GATE-G51 declined the re-run (otherwise R9.10 mints them on top of this row's records)". It also says the row takes `unused{gate_g52_declined}` if nothing is left in it — layer: recorded

<!-- agent-drafted:begin sha256=c651247f2120ae3307fda61e88b33059ed55118ec4ba0444ffe9b2790ee167fd -->
**GATE-G52 readout draft (drafting sub-agent, Claude Code, Opus 5.5 at xhigh, 2026-12-26T17:06:53Z).** It is drawn from the committed records and from the read-only host and GitHub reads above. It decides nothing. Each recommendation is the agent's, not a decision.

### First, a change in item 1's premise

The marker expected the 220 stores in a local retained copy, which would make the act offline and USD 0. They are not local. The host's cleanup log records that `~/hh-retained/p4c/` was moved to a private cloud bucket on 2026-12-14 and the local copy deleted; no committed record says so. The local `p4c-completion/` holds 3 slot stores, none of them among the 220. By the records, the public HF archive holds the first window's 148 slots only. So, under the marker's own rule, the item-1 act now needs its own external-read item, and a spend item if the read costs anything. This gate authorizes neither.

### Item 1 — DF-R8.16-1 (REQ-LA-206): the 220 P4-C r5c stores

The DF row (`bash scripts/bm-row.sh DF-R8.16-1`). Cells verbatim; the status cell is abridged:

> **Item:** REQ-LA-206's residual (R8.16 AC-17): the P4-C network share and the residual gap after the flagged tasks, with its interval, and the per-slot network markers behind them, are not computed for 220 of the 370 P4-C r5c slots
>
> **Why deferred:** Those slots' store contents have no committed sha256: the retained first-window manifest lists 148 slots (note 45 F1 says every slot file), and the committed completion manifest pins only slot-result.json for the rest; operator ruling relayed by the coordinator, 2026-12-02 (GATE DECISIONS rows pending): record unavailable
>
> **Unblocked by:** a later hh-gap-extract/1 and hh-gap-analysis/1 version, after an operator-authorized pin for the 220 stores; due before any surface states a P4-C network share (first candidate surface: R8.17, manifest 362)
>
> **How to verify:** `gap_extract.py` reads the 220 stores against a committed manifest; the new gap-analysis record carries the share and its residual with the recorded two-stage interval, the `post_hoc{p4c_net_failure_flag}` label and "outcome-correlated"; this row flips DONE citing both records
>
> **Proxy now:** Until then both are `unavailable{manifest_entry_absent}` in the record, `test_external` [extract] and [rules] fail if a value appears, and the mechanism facts and the 150 pinned slots' counts are recorded at note 45 F3's strength
>
> **Status (abridged):** OPEN. The newest entry, 2026-12-24T04:39:01Z, says GATE-G52 item 1 decides the route and R9.7 runs the exit as ruled. The withheld claim recorded at GATE-G48: "any P4-C network share or residual on any surface; REQ-LA-206 stays PARTIAL, routed, never satisfied".

The options, as the marker lists them:

- **(a)** "authorize … a pin of the 220 P4-C r5c stores whose contents have no committed sha256 — a data act that produces a committed manifest of their sha256 values — followed by a later `hh-gap-extract/1` and `hh-gap-analysis/1` version carrying the P4-C network share and its residual (the row's exit; R9.7 mints that version)"
- **(b)** "leave REQ-LA-206 PARTIAL, deferred beyond Round 9"

**What (a) changes:**
- **Records:**
  - a committed manifest of the 220 stores' sha256 values;
  - then a new gap-extract and gap-analysis version with the share, its residual and two-stage interval, the `post_hoc{p4c_net_failure_flag}` label and "outcome-correlated". It would supersede `2026-12-22-gap-analysis.json`.
  - DF-R8.16-1 flips DONE citing both.
- **External act (new):** reading the bucket is a network read. It needs cloud credentials, recorded `provided: yes/no`; this draft did not check them.
  - It needs its own external-read item, and a spend item if the read costs anything. No cost is quoted here.
  - Round 9 excludes "spend outside GATE-G53", and under GATE-G51's ruling GATE-G53 takes `unused`. So any spend needs a new scope decision from you.
  - Whether the bucket holds all 220 stores is not confirmed here.
- **Provenance:** the manifest would pin the bytes read back from the 2026-12-14 bucket copy, not the bytes harvested on 2026-11-26. The record should say "pinned at extract time". That is the alternative ADR-0470 lists as not chosen at R8.16. Each fetched `slot-result.json` can be checked against the completion manifest's pin; whether they match is not established here.
- **Disk:** a full restore needs about 2.4 GB for the final-window root (R7.5), or about 3.5 GiB for the whole moved tree (from the cleanup log's free-space change). Free disk is 20.27 GiB, so a full restore would leave about 16.8 GiB, about 1.8 GiB above the 15 GiB floor. A streamed read needs little disk, and Round 9's rule asks for streaming.
- **Site code and inputs, public surface:**
  - To state the share, the gap templates and `test_external` [extract] and [rules] change in `scripts/site/`.
  - The `gap-extract` and `gap-analysis` re-pins land only in R9.11, after GATE-G54. The share reaches the public site then.
- **Secrets:** 6 of the 220 are `sanitize-git-repo` slots, whose stores carry the task-baked `hf_` credential. The manifest and the records carry paths, sha256 values and counts only.
- **Placement:** the marker lets the insert place the data act just before R9.10. R9.10 will not run under GATE-G51. This draft reads "just before" as just before the GATE-G54 drafting, off the path of the GAP-DX1 correction rows.
- **Withholds until done:** any P4-C network share on any surface.
- **Later rows:** R9.7, or R9.7a if 2(a) is also authorized; the new external-read item; GATE-G54; R9.11.

**What (b) changes:**
- **Records:** a dated DEFERRALS disposition and an amendments-record entry citing this gate's PASSED row. DF-R8.16-1 moves to the deferred-beyond-Round-9 table, and R9.7 drops the item.
- **Nothing else:** no site code, input, settings or spend change, and no external act.
- **Withholds:** any P4-C network share or residual on any surface; REQ-LA-206 stays PARTIAL. The bucket copy stays the only copy of the 220 stores, retained as it is.
- **Later rows:** none in Round 9. ADR-0470's revisit trigger stands.

*Agent's recommendation, not a decision:* **(b) stay PARTIAL.** The stores are not in a local copy, so the act is not offline at USD 0. It needs an external read, and maybe spend, that Round 9 did not register. If you want the share in Round 9, choose (a); the insert will then bring you the external-read item as its own decision.

### Item 2 — DF-R8.10-1 (REQ-LA-009): the baseline name

The DF row (`bash scripts/bm-row.sh DF-R8.10-1`). Cells verbatim; the status cell is abridged:

> **Item:** REQ-LA-009 baseline naming (R8.10 AC-4): the P4/P4-C plain sentences cannot yet name the control "the HH-native HIR configuration modelled on mini-swe-agent 2.4.6, reasoning effort high" with "verdict-level parity with the original untested", nor can the claims check require that phrase near the baseline label on `/phase-4/` and in docs
>
> **Why deferred:** The name lives only in `2026-11-21-fp-p4-levels-gen3.json` and the prereg, neither a site input (note 47 F14); REQ-LB-103/134 forbid filling it as literal template text, and `inputs.json` changes belong to R8.23/R8.38 only (RI-03)
>
> **Unblocked by:** R8.23 (manifest 371) pinning the levels record: a `p4c.*@2` template gains the baseline-name slot and check-site's `sentences` leg requires the phrase on `/phase-4/`; R8.19 adds the docs side over the reader set
>
> **How to verify:** `python3 scripts/site/tests/test_sentences.py` pins the named form and `bash scripts/check-site.sh` fails a `/phase-4/` plain sentence without it; this row flips DONE citing that commit
>
> **Proxy now:** Until then `test_sentences` [packets] fails any P4/P4-C sentence that calls the control "mini-swe-agent" alone; the P4-C control reads "the baseline" and P4-FP's reference its packet id `hh_native` (ADR-0463 decision 11)
>
> **Status (abridged):** OPEN. The newest entry, 2026-12-24T04:39:01Z, routes it to GATE-G52 item 2 and R9.7. CAP8.1 (2026-12-23) notes that R8.23 "landed … without the baseline-name template or its claims check".

REQ-LA-009 (verbatim): "Every P4/P4-C mention of the control SHALL name it the HH-native HIR configuration modelled on mini-swe-agent 2.4.6, reasoning effort high, with "verdict-level parity with the original untested". It SHALL never be called "mini-swe-agent" alone."

The options, as the marker lists them:

- **(a)** "a `p4c.*@2` template slot and check-site's `sentences` leg over the pinned record — site code and `sentences.json`, a public surface, no input change (R9.7's body)"
- **(b)** "a rewording of REQ-LA-009 by spec amendment and ADR"
- **(c)** "stay PARTIAL, deferred beyond Round 9"
- Marker note: "A parity experiment is out of Round 9 …: choosing one routes the row to a later round's scoped insert with its own gates."

**A fact that bears on (a).** The pinned levels record holds the baseline's sealed digest, not the words of its name. It has no "mini-swe-agent", "2.4.6", "HH-native" or "verdict-level" text. Parts of the name appear in the pinned `p2-prereg` arm names. "verdict-level parity" is in no site input. So the slot has to resolve each part of the name to a pinned field, or bind it by `restates` to a registered label (REQ-LB-103). A literal is barred (REQ-LB-134). A new input would be an `inputs.json` change, which lands only in R9.11 after GATE-G54; that would make (a) no longer "no input change".

**What (a) changes:**
- **Site code, public surface:**
  - a `p4c.*@2` sentence with a baseline-name slot in `scripts/site/config/sentences.json`, and its golden;
  - `test_sentences.py` pinning the named form;
  - a `check-site.sh` `sentences` leg that fails a `/phase-4/` plain sentence without the name.
  - Its PR merges only on your words for that PR.
- **Docs side:** reader-doc result blocks regenerate from the export (the DF row's R8.19 note).
- **No change to:** inputs, if the resolution above works; settings; spend; external acts.
- **Withholds until it lands:** the full name in `/phase-4/` sentences. The home page caption already carries it as literal copy.
- **Later rows:** R9.7 (R9.7b if item 1 is also authorized), then the merge question for its PR. It joins the GATE-G54 batch only if the insert gives it a publication draft (item 5).

**What (b) changes:**
- **Records:** a launch-spec amendment through its Appendix F register, an ADR, and a manifest `## Spec amendments applied` line. R9.7's skeleton scope already names "the rewording". The new wording is drafted there, under an insert run at xhigh with a fresh-context review, and it needs your approval. Note 47 F14 left one such question open: whether the disclosure's `baseline_label` can meet the naming duty instead of a slot.
- **Site:** no change, unless the new wording needs one.
- **No change to:** spend, settings or external acts.
- **Public surface:** no by path, unless the site changes.
- **Withholds:** whatever the old wording required and the new one drops.
- **Later rows:** R9.7 writes the amendment and the ADR. CAP9.1 then verdicts REQ-LA-009 against the new text.

**What (c) changes:**
- **Records:** a dated DEFERRALS disposition and an amendments-record entry. DF-R8.10-1 moves to the deferred table, and R9.7 drops the item.
- **Withholds:** the full baseline name on `/phase-4/` and in the reader set; REQ-LA-009 stays PARTIAL.
- **Later rows:** none in Round 9.

*Agent's recommendation, not a decision:* **(a), with one stop rule:** if R9.7 finds a part of the name with no pinned home, it stops and returns to you. It does not add a literal or an input. Reason: (a) meets REQ-LA-009 as written, at USD 0, over an input that is already pinned.

### Item 3 — DF-R8.10-2 (REQ-LA-014): the integrity counts

The DF row (`bash scripts/bm-row.sh DF-R8.10-2`). Cells verbatim; the status cell is abridged:

> **Item:** REQ-LA-014 integrity sentence (R8.10 AC-5): the counts "34 on passes" and "mini 32 cleared" and the review form "operator mass ruling informed by agent excerpt analysis; delegated re-review for mini" are not in the P2 packet's `/review` (flagged 69, cleared 69, confirmed 0, disposition, label) — they sit in `docs/build/readouts/HUMAN-H20.md` and the flag-analysis record, neither a site input
>
> **Why deferred:** A slot must resolve in a named input or a publication record (REQ-LB-103); a literal would carry a packet fact
>
> **Unblocked by:** R8.23 (manifest 371) pinning the flag-analysis/readout input in batch 1 (or R8.14 if it binds the integrity panel to a pinned record): `cmp.detail.integrity@2` adds the slots
>
> **How to verify:** `test_sentences` [packets] asserts the extra counts and form against the pinned record; this row flips DONE citing that commit
>
> **Proxy now:** `cmp.detail.integrity@1` states every `/review` fact verbatim incl. "the confirmed count is a minimum" (restates `/review/label`), and its golden pins it
>
> **Status (abridged):** OPEN. The newest entry, 2026-12-24T04:39:01Z, routes it to GATE-G52 item 3 and R9.7. CAP8.1 notes that "the exit row R8.23 landed (2026-12-08) without pinning the flag-analysis/readout input".

The options, as the marker lists them:

- **(a)** "binding them means pinning the flag-analysis/readout input — a record change through a publication batch"
- **(b)** "stay PARTIAL, deferred beyond Round 9"

**What (a) changes:**
- **Site inputs, public surface:** one or two records become site inputs. The W4x flag analysis carries "34 on passes". The W4 flagged review carries "mini 32 cleared" and the delegation. The `inputs.json` change lands only in R9.11, after GATE-G54.
- **Site code, public surface:** `cmp.detail.integrity@2` adds the slots, and `test_sentences` [packets] asserts them against the pinned records. Until R9.11 lands the pin, the page keeps `@1` (REQ-LB-134).
- **Records:** a phase-2 publication record draft in the GATE-G54 batch, minted by R9.7 under item 5 and pinning the new inputs by sha256. R9.7 pins the committed bytes, per the sidecar, and records the HUMAN-H20 hash difference noted above.
- **Content rule:** the W4x analysis record also holds excerpt previews of task files. The slots read counts and fixed fields only.
- **No change to:** settings, spend or external acts.
- **Withholds until R9.11:** the extra counts and the review form on the site.
- **Later rows:** R9.7 (in whichever half the insert assigns, if it splits), GATE-G54, R9.11.

**What (b) changes:**
- **Records:** a dated DEFERRALS disposition and an amendments-record entry. DF-R8.10-2 moves to the deferred table, and R9.7 drops the item.
- **Site:** keeps `cmp.detail.integrity@1`, which states every `/review` fact.
- **Withholds:** the extra integrity counts and review form on the site; REQ-LA-014 stays PARTIAL.
- **Later rows:** none in Round 9.

*Agent's recommendation, not a decision:* **(a) bind.** The counts already sit in committed records, and GATE-G54 and R9.11 run anyway for the GAP-DX1 correction. The added work is one template version and one or two input pins.

### Item 4 — GH-7 / DF-CAP8.2-2 (REQ-LD-042, Q-L52): `deleteBranchOnMerge`

The setting now: `delete_branch_on_merge: false` (2026-12-26T16:56:17Z).

The DF row (`bash scripts/bm-row.sh DF-CAP8.2-2`). Cells verbatim; the status cell is abridged:

> **Item:** GH-7 (`deleteBranchOnMerge`, REQ-LD-042 / Q-L52) is `not_run{pending_chain_tooling_verification}`: GATE-G44 froze no act line for it and the operator declined it for launch (GATE DECISIONS 2026-12-15T18:26:06Z, "I decline GH-7 for launch; it stays off (Recommended)"); live after-state `delete_branch_on_merge: false` (CAP8.2 probe LR-1)
>
> **Why deferred:** Turning the setting on is a GitHub settings act (Q-L8) that needs the stacked chain-merge tooling verified against auto-deleted head branches first; no row in this build owns that verification
>
> **Unblocked by:** owner: operator · trigger: the chain-merge tooling is verified against auto-deleted head branches; GH-7 then runs from a frozen act row with its own per-act confirmation and an after-state read
>
> **How to verify:** A frozen GH-7 act row, its confirmation and a `gh api` after-state read showing `delete_branch_on_merge: true` are committed, or the operator records GH-7 as WONTFIX with a reason; this row flips citing that record
>
> **Proxy now:** The setting stays off, which is the safe state for the stacked PR chain; every other GATE-G44 settings act ran with an after-state read
>
> **Status (abridged):** OPEN. The newest entry, 2026-12-24T06:10:39Z, makes the GH-7 row R9.12 (manifest 421), which runs only after HUMAN-H37's merge checkpoint. GATE-G52 item 4 decides the route.

The options, as the marker lists them:

- **Keep off:** "keep `deleteBranchOnMerge` off (as recorded at GATE-G48 item 8)"
- **Schedule R9.12:** "schedule R9.12, which runs **after HUMAN-H37's merge checkpoint**, on a merged stack — verify the out-of-chain chain-merge tooling (agent-skills `pr-chain-merge`) against auto-deleted head branches, then run GH-7 from a frozen act row with its own per-act confirmation and an after-state read (RI-11)". The verification is either:
  - **(i)** "in a real scratch GitHub repository — creating it, pushing branches, opening and merging stacked PRs and deleting it are external writes, each a frozen act row with its own confirmation", or
  - **(ii)** "a local-only emulation, whose limits the readout states (it cannot exercise GitHub's server-side branch deletion)".
- **WONTFIX:** "record WONTFIX with a reason"

**What keep off changes:**
- **Records:** a dated DEFERRALS disposition and an amendments-record entry. DF-CAP8.2-2 moves to the deferred table, and R9.12 takes `unused{gh7_kept_off}`.
- **No change to:** settings, site, spend or external acts.
- **Withholds:** any claim that `delete_branch_on_merge` is on. REQ-LD-042 stays MET on its routing clause (GATE-G48).
- **Later rows:** none in Round 9. The trigger stays as recorded.

**What scheduling R9.12 changes:**
- **Settings:** after GH-7, GitHub deletes each merged PR's head branch, and every later chain merge runs that way. The PR chain is stacked: each ticket branch forks from the one before it. The last eight PRs all target `main`.
- **External acts, under (i):** creating a scratch repository, pushing branches, opening stacked PRs, merging them and deleting the repository. Each is an external write and a frozen act row with its own confirmation. If the scratch repository is created public, anyone can see it while it exists. Then comes GH-7 on `SteveVitali/HarnessHarness`: an act row, a confirmation and an after-state `gh api` read.
- **External acts, under (ii):** GH-7 only, with the same act row, confirmation and after-state read.
- **Limits of (ii):** it cannot exercise GitHub's server-side branch deletion, nor what GitHub does to open PRs whose branch it deletes. It tests only how the tooling handles a missing remote ref. So it is a weaker check than (i).
- **Spend:** none is expected (GitHub).
- **Sequencing:** it runs only after HUMAN-H37's merge checkpoint, which stays under the re-run decline.
- **Later rows:** R9.12, fleshed by its insert at xhigh with a fresh-context review, then CAP9.2's live reads.

**What WONTFIX changes:**
- **Records:** a WONTFIX with your reason. DF-CAP8.2-2 flips citing it and moves to the deferred table, and R9.12 takes `unused`.
- **Settings:** none. The setting stays off with no trigger to revisit it.
- **Withholds:** the same as keep off.

*Agent's recommendation, not a decision:* **keep off.** Off is the recorded safe state for the stacked chain, and turning it on mainly tidies branches. Verifying it needs external writes, or an emulation that cannot test GitHub's side.

### Item 5 — publication routing

The marker (verbatim): "**Publication routing** for whatever items 1–3 authorize: their drafts join the Round-9 publication batch (GATE-G54), minted by the re-run fold R9.10 on top of R9.7's records; if GATE-G51 declines the re-run, R9.7 mints the drafts and the GATE-G54 readout itself (ruled conditionally if GATE-G51 is not yet decided); any `inputs.json` change lands only in R9.11 after GATE-G54 (RI-03 as read for Round 9)."

The marker states the routing and its two branches; it lists no other option.

**GATE-G51 is decided, so this item needs no conditional ruling.** GATE-G51 is signed PASSED with item 2 "(d) No new window" and item 5 "(b) Dated correction beside frozen records". So the re-run fold R9.10 will not run, and R9.7 mints the publication drafts for whatever items 1–3 authorize, plus the GATE-G54 readout. Any `inputs.json` change lands only in R9.11, after GATE-G54.

What that means in practice:
- **GATE-G54 still runs.** GATE-G51 item 5(b) authorized a dated GAP-DX1 correction record, which is published only through GATE-G54. The batch therefore holds that record plus R9.7's drafts.
- **Order: the inserts must settle it.** The correction record comes from the offline rows the post-GATE-G51 insert puts in place of rows 412–417, after R9.7 in the sequence. For R9.7's GATE-G54 readout to cover that record, the inserts must either place R9.7's drafting step after the correction row, or name the later of the two rows as the drafter. GATE-G54's `Depends on: R9.10` also needs re-pointing. The marker does not fix this; the inserts do.
- **If items 1–3 all stay PARTIAL,** R9.7 takes `unused{gate_g52_declined}` and drafts nothing. GATE-G54 still has the correction record, so the post-GATE-G51 insert must name another drafter for its readout.
- **No spend.** The batch's records reach the public site only through R9.11.

*Agent's recommendation, not a decision:* **confirm the routing as pre-registered, on the declined-re-run branch.** It is the branch GATE-G51's signed ruling selects, and it keeps every input change in R9.11, behind GATE-G54.

### The recommendations together

1. Item 1: (b) stay PARTIAL, because no local copy holds the stores.
2. Item 2: (a) the template slot and `sentences` leg, with the stop rule.
3. Item 3: (a) bind, through GATE-G54 and R9.11.
4. Item 4: keep off.
5. Item 5: confirm the routing; R9.7 mints the drafts and the GATE-G54 readout.

On these recommendations, R9.7 carries items 2 and 3 only, so the R9.7a/R9.7b split does not arise. The split is needed only if items 1 and 2(a) are both authorized. Items 1 and 4 would move DF-R8.16-1 and DF-CAP8.2-2 to the deferred-beyond-Round-9 table through the amendments record. R9.12 would take `unused{gh7_kept_off}`.

DEFERRALS rule: the four OPEN rows this gate decides get their dispositions from the rulings themselves, with owner, trigger and withheld claims. The other three open rows belong to R9.6 and are not in this gate's scope.

### Not a gate item: the store location is not in the records

The committed records still place the P4-C stores in the local retained root `~/hh-retained/p4c/`: LEDGER GATE DECISIONS 2026-12-08T17:42:29Z and the R7.5 and R8.16 run ledgers; ADR-0470 decision 3 reads them from "the retained root". The 2026-12-14 move to a private bucket appears only in the host's cleanup log. Whichever way item 1 goes, the coordinator may want a dated LEDGER note of where the retained evidence now is (REQ-XH-106). This gate does not decide that.
<!-- agent-drafted:end -->

## Signature   <!-- appended at signing; nothing above is edited or deleted -->
Operator decisions, items 1–4 (verbatim, received 2026-12-26T17:09:02Z via Claude Code orchestrator session, structured-question dialog): item 1 "(b) Stay PARTIAL, deferred past Round 9 (Recommended)" · item 2 "(a) Template slot + check, with a stop rule (Recommended)" · item 3 "(a) Bind through GATE-G54 and R9.11 (Recommended)" · item 4 "Keep it off (Recommended)"
Operator decision, item 5 (verbatim, received 2026-12-26T17:37:15Z via Claude Code orchestrator session, structured-question dialog): "Confirm the routing (Recommended)"
Operator decision (verbatim, received 2026-12-26T17:37:15Z via Claude Code orchestrator session, structured-question dialog): "I sign GATE-G52 as PASSED (Recommended)" — verbatim_sha256 e17eca6586652ef1b95505a4f4964df9ad2aedca1782fff1a33e41028d5d4581
GATE DECISIONS row: 2026-12-26T17:37:15Z | GATE-G52
Operator confirmation of agent-drafted text (verbatim, 2026-12-26T17:37:15Z): "I sign GATE-G52 as PASSED (Recommended)" — covers sha256:c651247f2120
Landing: decided early (presented before R9.6 landed, as the marker allows); the gate lands when the chain reaches row 410 (after R9.6 and row 409). What follows: one scoped `decompose-spec mode=extend` insert at xhigh with a fresh-context review, shaped by GATE-G51's and these answers — R9.7 carries items 2(a) (with the stop rule: a part of the baseline name with no pinned home stops R9.7 for the operator; no literal, no new input) and 3(a), and its publication drafting and the GATE-G54 readout come after the GAP-DX1 correction row; DF-R8.16-1 and DF-CAP8.2-2 move to the deferred-beyond-Round-9 table through the amendments record; R9.12 takes `unused{gh7_kept_off}`; rows 412–417 take `unused{dx1_rerun_declined}`. No spend.
Signed by: the operator. Recorded by Claude Code (Opus 5.5) orchestrator session, which does not sign.
