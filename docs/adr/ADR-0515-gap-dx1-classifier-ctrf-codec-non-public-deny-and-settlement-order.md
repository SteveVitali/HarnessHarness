# ADR-0515: GAP-DX1 classifier and settlement fix — CTRF reports through the canonical codec, the non-public-guard deny, and the settlement order after the verdict

- **Status:** Accepted 2026-12-31T21:55:15Z (GATE-G55 item 11; dated note before the Revisit trigger) — was: Proposed. It carries out the operator rulings of GATE DECISIONS 2026-12-24T18:27:21Z (GATE-G51 items 3 and 4: "(a) Fix both defects, task bytes identical (Recommended)"; "Dated amendment of the pre-registration (Recommended)") and 2026-12-24T18:27:58Z (item 5 "(b) Dated correction beside frozen records (Recommended)" and the signature). The decision text was written at xhigh by the post-GATE-G51/GATE-G52 insert's Phase-4 fold-back, under its fresh-context review (GATE DECISIONS 2026-12-28T16:04:12Z, F-01: "Write the decision text now at xhigh (Recommended)"). R9.14 (manifest 410a) implements it. Its fix commit and test names are recorded by R9.14's dated note on the pre-registration amendment record, because this ADR stays immutable once landed.
- **Date:** 2026-12-28
- **Ticket:** R9.14 (manifest 410a; decision text from the insert's fold-back)
- **Requirement ids:** none owned. Cited: REQ-LA-227 (an outcome is published with its verbatim class), REQ-XB-110 (the classifier is a pure function of the recorded bytes and mediator rows); RI-01, RI-05.
- **Spec:** `docs/program/launch/launch-spec.md` §2.4.1 (the Grading and Missingness rows; "any change after a subject runs is a dated amendment, never silent"); ADR-0498 decisions 6 and 7 (cited; ADR-0498 stays frozen); ADR-0500 (the fold); R9.1's diagnosis record `docs/build/reports/2026-12-24-gap-dx1-oracle-failure-diagnosis.md` §§ 4–6; the GATE-G51 readout.
- **Rung (ADR-0024 obligation):** an explicit non-contract note — lab runner code (`hharness-runner`) and a lab record; no `hh-embed/1`, kernel or schema-export change.

## Context

R9.1 established two defects in our own code. Together they turned eight graded GAP-DX1 arm-A slots (`hf-model-inference`, reward `0\n`, a CTRF report with 4 collected tests each) into `oracle_failure`:

- **Defect 1.** `verdict::ctrf_facts` reads the CTRF report with the strict wire parser, which refuses non-integer numbers. Every CTRF report in the window carries them, so `classify` rule 3 never fired. At reward 0, rule 4 then read the slot's one verify-phase deny as bootstrap egress evidence. That deny was to `0.0.0.0:5000`, reason `not_allowed_local`, source `non_public_guard`. It occurs in every slot of that task in both arms, and no allow list can grant it.
- **Defect 2.** `gap_dx1::settle` computes the class first (`budget_exhausted` for an agent timeout, `scored` for `exited{0}`). Then it maps any classification other than `decided` to `OracleFailure` with `pass: None`, overriding the class it had computed.

GATE-G51 ruled: fix both defects with the task bytes identical; record a dated amendment of the pre-registration `58302b90…`; and re-read the sealed outputs under the fixed code into a dated post hoc correction record. The frozen Round-8 records stay byte-unchanged and of record.

## Decision

1. **CTRF reports through the canonical codec (CC1).** `ctrf_facts` parses with `hharness_wire::json::parse_provider`, the provider projection of the one scanner, which folds a non-integer number to a string. The integer counts it reads (`results.summary.tests` and `failed`, or the `tests` array's entries and their `status`) are unchanged. No second parser and no number scanner are added. A report that `parse_provider` still refuses, or that names no collected test, stays `None`, exactly as today (the "no parseable ctrf" leg).
2. **The non-public-guard deny is not bootstrap egress evidence.** `MediatorRow` gains an optional `source` (absent = today's behaviour). The verify-phase builders in `hh_w1` fill it from the decided row's `source`. Rule 4's deny leg counts only verify-phase deny rows whose `source` is not `non_public_guard`. The deny itself is never dropped: it stays in the mediator rows and in the cell report's `denied_hosts`. A reward-0 slot whose only verify-phase evidence is a non-public deny, and which has no parseable CTRF report, takes rule 4's existing fallback (decided at 0, flagged `infra_suspected:verifier_no_report`). No flag is added to the closed set, and rules 1–3 and the `upstream_error` and signature legs are unchanged.
3. **The settlement order after the verdict (amends the tail of ADR-0498 decision 6).** The infrastructure causes and the class computation keep ADR-0498 decision 6's order: no cell report; no receipt; a proxy that halted itself; premature budget refusal; then timeout, spent slot budget or context exhaustion (`budget_exhausted`); a call without a receipt; a provider failure on the last call; a non-zero exit; else `scored`. The verdict step that follows is:
   - (a) classification `decided` with a reward: the computed class, graded, with `pass` = reward ≥ 1.0. This is unchanged.
   - (b) a non-`decided` classification on a `budget_exhausted` slot: the class stays `budget_exhausted` and is never replaced by `OracleFailure`. This follows the signed GATE-G51 reading: "The frozen protocol's Missingness row says an agent timeout is `budget_exhausted` and graded". The grade comes from the verifier, and a timed-out slot with no verdict has none. So `pass` is `None` and the cause carries the classification, which makes the slot unresolved for the fold until a regrade from sealed state gives a verdict. That is the row's "verifier failure → regrade from sealed state, else unresolved", and the class is never fabricated into a grade.
   - (c) a non-`decided` classification on a `scored` slot: `OracleFailure`, with the classification as its cause and `pass: None` (the row's verifier failure). The bounded in-cell regrade of ADR-0498 decision 7 applies at run time, and an operator-authorized re-reading of sealed bytes (GATE-G51 item 5 (b)) applies offline.

   For the eight g49 slots, decision 1 already makes the classification `decided`, so (a) governs them. (b) and (c) change only slots whose classification stays non-`decided`.
4. **The offline re-classification entry point.** This is one subcommand on the existing `hh-w1` binary: `hh-w1 reclassify`. If that name collides, R9.14 records the name it used in its dated note on the amendment record. It adds no new binary or crate. Its input is a directory holding one slot's sealed members: the reward files, `ctrf.json`, test stdout and stderr, the verify-layer decided rows and the cell report, plus for a GAP-DX1 slot the settle request facts. It applies the fixed `classify` and, for a GAP-DX1 slot, the fixed `settle`. It writes canonical JSON (`hh-reclassify/1`): the recorded classification, reward ppm and settlement class beside the fixed ones, and the fixed flags, which are reported and never compared against the cell report, since it records none. It reads nothing else and writes nowhere but its output.
5. **The runner pin.** The g49 window ran `runner.commit cf86a3ec1fd0049f7c9dd52ffba8815dbf3a60d8` (`scripts/gce-backend/declarations/gap-dx1-g49.json`), and that declaration stays as the window ran it. A later GAP-DX1 window, if one is ever authorized, declares a runner commit at or after R9.14's fix commit, which R9.14 records in its dated note on the amendment record.
6. **Task bytes identical.** No task file, image, digest, freeze epoch, egress list, `no_proxy` value or cell environment changes.
7. **The pre-registration amendment** is the dated record `docs/build/reports/2026-12-28-gap-dx1-prereg-amendment.md`, beside the frozen pre-registration. It records the defects, the fix, and that the Round-8 outcome was seen first. §2.4.1's Grading and Missingness rows stay as written, because the fix makes the code follow them. Any result computed under the fix from the sealed outputs is a post hoc correction, never confirmatory.

## Consequences

- The classifier reads every CTRF report the window produced. Rule 3 fires for reports that name collected tests, so a reward-1 slot with CTRF failures again carries `reward_ctrf_inconsistent`, and the rule-4 fallback flag `infra_suspected:verifier_no_report` no longer attaches where a report exists. R9.15's exposure check compares these flag effects across earlier windows.
- A timed-out GAP-DX1 slot keeps its class through a verifier failure, and the fold still counts it unresolved without a verdict. No frozen record changes. The frozen `inconclusive{unresolved_cell}` stays the result of record for Round 8.
- A non-public deny no longer forces `verifier_unavailable:bootstrap:egress_denied`. Because it stays visible in `denied_hosts`, an operator can still see that a task's tests tried a local address.
- `MediatorRow` construction sites outside `hh_w1` (`harbor`, `reproof`, `verify_hosts`) leave `source` absent and behave as today, unless R9.14 finds one that reads verify-phase decided rows, in which case it fills `source` the same way and its regression test says so.

## Alternatives considered

- **Strip floats before parsing, or use a regex count of tests.** That would be a second JSON reader (CC1); rejected.
- **Drop non-public denies from the mediator rows.** That would hide a recorded fact; rejected in favour of keeping the deny and excluding it from the bootstrap evidence only.
- **Put `budget_exhausted` ahead of everything, grading a timeout as a fail without a verdict.** That fabricates a grade the verifier never gave and contradicts "verifier failure → … else unresolved"; rejected.
- **A new pre-registration record instead of an amendment.** GATE-G51 item 4 says that fits only a new window (2a–2c); not chosen.

> Status note, 2026-12-31T21:55:15Z (GATE-G55; coordinator records the operator's ruling). This ADR is Accepted: GATE-G55 item 11 (operator verbatim "Accept all eight (Recommended)", Claude Code orchestrator session, structured-question dialog, received 2026-12-31T21:36:46Z; LEDGER GATE DECISIONS 2026-12-31T21:36:46Z). Nothing above is changed except the lead of the Status line. The sha256 `585693c8…` that earlier records cite is this file as it stood before this note.

## Revisit trigger

Reopen if:
- a window produces a CTRF report that `parse_provider` refuses;
- the egress decision row's `source` vocabulary changes (the non-public guard renamed or split);
- a later window reaches a Missingness case that decision 3 (a)–(c) does not cover;
- the operator authorizes a new GAP-DX1 window (its runner pin and the Missingness reading are then re-checked).
