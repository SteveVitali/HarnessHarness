# GATE-G43 scoped insert — scope, act placement and Phase-4 review (2026-12-07)

Run-time insert (BM-MANIFEST-03), written at 2026-12-07T18:39:46Z: `decompose-spec mode=extend`, scoped to one row, 369a (`R8.22a`), between manifest 369 (R8.22, landed) and 370 (GATE-G43, pending). This insert is records only. It writes the contract, the manifest row and plan-extensions line, this record, a dated DEFERRALS note and LEDGER state. It implements nothing, runs no dataset act and dispatches nothing.

## Authorization and rulings (verbatim words in LEDGER `## GATE DECISIONS`)

| Received | Item | Words | Used for |
|---|---|---|---|
| 2026-12-04T21:15:07Z | GATE-G42 | item 1 "Removal (Recommended)"; item 3 "Confirm; token: yes"; item 4 "Confirm DS-3 (Recommended)" | the ruled REQ-XH-105 status the corrected card states; DS-1 as the model act |
| 2026-12-07T14:26:06Z | R8.22 operator env file | "Stop before DS-1 to ask (Recommended)" | env-file path supplied at run time, never recorded |
| 2026-12-07T14:40:03Z | GATE-G42 act lines; executed-command form | "Coordinator appends them (Recommended)"; "Keep placeholder literal (Recommended)" | act-line grammar on GATE-G42; placeholder form of DS-4's frozen command |
| 2026-12-07T17:58:55Z | DF-R8.22-1 stale dataset card | "Insert row before GATE-G43 (Recommended)" (pre-authorization) | this insert only; dispatch and the upload act need later review and per-act confirmation |
| 2026-12-07T17:58:55Z | DF-R8.22-2 public preview tree sha | "R8.23 appends it (Recommended)" | out of scope here (owner R8.23) |
| 2026-12-07T17:58:55Z | Guard FAIL from the stock passed-gate rule; R8.22 history record-dates flags | "Narrow rule in agent-skills (Recommended)"; "Accept as known limitation (Recommended)" | guard read at the stock checker (agent-skills ca89962, PR #19 merged); act lines may carry `retro:` |

## Partition

| Row | File | Scope | Size (proposed) | CI | DF rows |
|---|---|---|---|---|---|
| 369a | `369a_R8.22a__dataset-card-correction.md` | Ruled REQ-XH-105 status from a committed source (scanner + codec); DS-0c rescan of R2; corrected card; act DS-4 (rollback DS-4R) drafted, frozen, STOP for per-act confirmation, executed; DS-0d delta scan; five LP1 drafts re-minted to R3; GATE-G43 dated append (PENDING) | S (≤ 600; expected ≈ 150–300 incl. the test_mint retarget) | full | DF-R8.22-1 (owns, closes) |

One row, as the pre-authorization names: the card, the act and the re-mint share one decision chain (card bytes → act → head → drafts), so splitting them would only add fixed cost. Dependencies: R8.22 (landed; drafts, minting tool, DS-0b) and GATE-G42 (PASSED; the ruling). Guard route expected after the insert: `DISPATCH — R8.22a`; after R8.22a lands: `HOLD — gate GATE-G43 pending`.

## Act placement

The guard's `check_acts` reads act lines only in `docs/build/readouts/<row id>.md` for active-round rows. Placements considered:

| Option | Guard reads it | `hf-upload.sh` lint | Spec | Needs a new ruling |
|---|---|---|---|---|
| **(a) Dated append to GATE-G42 (chosen)** | yes | passes (`public_release` cites a PASSED readout) | REQ-LD-150: dataset acts live in GATE-G42 or GATE-G46; REQ-LB-333: GATE-G42 owns the card-upload acts | no: a dated append (RI-05). Its header must say DS-4 and DS-4R are new acts, authorized by the per-act confirmation row, not by the 2026-12-04 signature |
| (b) Dated append to GATE-G43 | yes | **refuses**: GATE-G43 stays PENDING until after this row (`decl_lint`, `act.readout_not_passed`) | contradicts REQ-LD-150's owning-gate list | yes: weaken ADR-0474's readout-PASSED rule, or cite a readout that does not hold the act |
| (c) A ticket readout `R8.22a.md` | yes (any active row id) | refuses (an agent cannot write PASSED) | the act grammar is "in the gate or HUMAN readout that owns the act" | yes |
| (d) A new act-gate row before the upload | yes | passes once signed | fits REQ-LD-150 only through an amendment | yes: a new gate row voids the pre-authorization ("any other inserted row") |

Option (a) is the only one inside the recorded rulings. Its cost: `hf-upload.sh`'s "cited readout reads PASSED" check proves nothing about DS-4, because GATE-G42 was signed for DS-1, DS-1R and DS-3 only. The real authority is the per-act confirmation row, which the guard checks (`act-confirmation` enumerating the id, `verbatim_sha256`, before the `act-executed` UTC). The operator can redirect the placement in the dispatch authorization. GATE-G43 gets a review append that cites the GATE-G42 lines and carries no line in act grammar, so each act id is defined in exactly one readout.

## Row evidence at insert time (hypotheses; the contract re-confirms at build time)

- The card lint requires the card's `**REQ-XH-105 status:**` to equal the cited scan record's `roles.req_xh_105` (`dataset-scan.py` ≈ l.1201–1211). DS-0b (committed) reads `pending_ruling`. So the corrected card needs a new scan at the base revision R2, written by the corrected scanner (DS-0c). A card cannot cite a scan of the revision that holds it, because its own sha would be circular. The codec already admits `removal{…}` (`records.py` ≈ l.1285).
- `mint-publication.py` binds plan revision = scan revision = scan API head, and card blob = the scan's `README.md` oid. So the drafts take DS-0d at R3. `--write` is write-once, hence a new draft directory.
- `test_mint.py` pins R8.22's plan and `drafts/`. After R8.23 lands `*-<D>.json` heads, R8.22's plan would refuse, so the battery moves to the R8.22a plan.
- The publication `readout` leg matches only a table row that holds the landing path and the full sha256, and any such row counts. So the GATE-G43 append restates the decisions list, and R8.23's dated note binds the append's table only.
- `load_decisions` keys GATE DECISIONS rows by the item cell. A `confirmation` row whose item cell is a bare gate id would replace that gate's record. The contract fixes the cell form (`R8.22a acts DS-4, DS-4R`).

## Out of scope

DF-R8.22-2 (R8.23), DF-R8.21-1 (R8.26), DF-R8.12-1 (R8.32), `scripts/site/config/inputs.json`, committing signed records, any dataset act other than DS-4 or DS-4R, changes to `hf-upload.sh`'s readout rule or to the guard grammar, spend, merges.

## Phase-4 review record

A fresh-context review on 2026-12-07 by one read-only sub-agent. It was given the contract, the rulings, the DF rows, GATE-G42/G43, R8.22's run ledger, the model contracts 367, 369 and 368d, the spec rows, the guard, the scanner, the codec, `hf-upload.sh`, the minting tool and the template. **Verdict: revise.** It found 1 blocker, 3 major, 7 minor and 2 nit. It confirmed: the STOP precedes every HF write; the guard accepts DS-4 and DS-4R and the planned line forms; the item-cell warning is correct; credentials are handled correctly; nothing out of scope is scheduled; DF-R8.22-1's exit is fully covered; S is plausible; the header, ACs and clauses conform.

| # | Sev | Finding | Disposition |
|---|---|---|---|
| F1 | blocker | The plan diff kept the phase-2/3/4 `supersession.reason` text, which names DS-1/DS-3 and DS-0b as the pin. That text is false after the re-mint, and AC-7 forbade the fix. | Fixed: the reasons' dataset clause is in the allowed diff. It must name DS-4, R3 and DS-0d; the before/after text is shown in the GATE-G43 append; the lexicon and REQ-LB-327 rules apply. |
| F2 | major | `test_mint.py` hard-codes R8.22's plan and names. R8.23's landing would turn it red, and the landed plan has no battery. | Fixed: the battery is retargeted or parametrized to the R8.22a plan and `drafts-r8.22a`; the ADR records it; it counts toward S; the mint `--check` is in the transcript. |
| F3 | major | GATE-G43 hand-off. Decision 1 still points at the stale table; with the same date both tables carry the same landing paths, and the readout leg accepts either. | Fixed: the append restates the decisions list (it supersedes the old one) and marks Item 1/2 superseded. Dated notes on 371 (byte-check against the append table only) and on 370. |
| F4 | major | Placement is defensible, but the "PASSED" check proves nothing for DS-4; reason 5 misread the 14:40:03Z precedent; the planning record was missing. | Fixed: reason 5 reworded; the GATE-G42 append header states the authority is the per-act confirmation; this record holds the alternatives; placement raised as an operator question for the dispatch authorization. |
| F5 | minor | DS-4R on any after-state difference would restore the known-wrong card on a transient read. | Fixed: DS-4R runs only on a read-back or blob mismatch of the card bytes. Any other difference is a stop-and-ask. |
| F6 | minor | Codec limits left open: the braces cannot hold the operator's words; the pin needs a codec member; the source has no schema. | Fixed: `hh-dataset-ruling/1` source with named members, value `removal{GATE-G42 2026-12-04T21:15:07Z}`, optional codec member `roles.ruling` {path, sha256}. |
| F7 | minor | Precondition reads lacked DS-0c (REQ-LB-331 acceptance); after-state lacked the README blob = `git hash-object`. | Fixed: both added. |
| F8 | minor | DS-0c's procedure pin needs the scanner committed first. | Fixed: deliverable 1 is committed before DS-0c runs. |
| F9 | minor | "Item 3" was the wrong reference (Decision 3 = DF-R8.22-1, Decision 2 = DF-R8.22-2). | Fixed in the restated decisions list. |
| F10 | minor | AC-8 said "a line"; the leg needs a table row. | Fixed. |
| F11 | nit | The Load regexes missed 2026-12-07T14:26:06Z and REQ-LH-032; the hashed words were not named. | Fixed; the sha256 of "Removal (Recommended)" is stated. |
| F12 | nit | AC-1(d) tests existing behaviour. | Labelled as a regression test; leg (e) added for the codec. |
| F13 | nit | Manifest row, nextTicket and the DEFERRALS owner note were not yet written. | Written in the insert commit. |

Re-review: the insert session checked the dispositions against the revised contract on disk (each fix is a textual change verifiable at the cited line). No partition, order or size change resulted.

## Questions for the operator (with the inserted row)

1. **Act placement** (decided under the rulings; redirectable at dispatch). (a) GATE-G42 dated append, recommended: the spec owner of dataset acts, with the tools unchanged and authority from the per-act confirmation. (b) GATE-G43, with an `hf-upload.sh` change to accept a PENDING readout whose act-confirmation line enumerates the act (ADR, weaker control). (d) A new act-gate row.
2. **Size class:** S (≤ 600) proposed. Alternative: M (≤ 1,500), if the operator wants headroom for the codec and battery work.
3. **chainTip:** this insert commit is on `claude/harnessharness-r8.22a-insert`, cut from d71c4e35. CURRENT STATE `chainTip` was left at `claude/harnessharness-r8.22` as the insert brief directs. R8.22a must fork from the insert branch, or from main once it carries the insert. The coordinator sets `chainTip` at dispatch.
