# HUMAN-H24 readout — pre-launch operator acts (human cold reader, courtesy note, optional TB FYI, day-0 texts traced)
Status: DONE   <!-- the ONLY line that may change: → DONE | DECLINED (Round-8 HUMAN rows; never PARTIAL) -->

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is
> approval.

## Criterion (verbatim)

From the spec, §7.3.2, the HUMAN-H24 row (contract `docs/tickets/384_HUMAN-H24__pre-launch-acts.md`):

> | **HUMAN-H24** (pre-launch operator acts) | operator | R8.32's readout drafted | (1) one human cold reader outside the project read the two URLs and answered questions 1–5, recorded `human-completed` (Q-L49); (2) the courtesy note sent privately ≥ 72 h before the planned posting time, or declined (Q-L65); (3) the optional TB-maintainers FYI sent or not (Q-L54; REQ-LE-109); (4) the operator writes the day-0 HN title/body and X thread from the fact sheet and the `x-thread.md` skeleton and runs `bash scripts/check-claims-trace.sh --surface <file>` on each (operator-run; agents never edit the text), and the trace record is committed by the operator or by R8.32's resumed readout as L-11 evidence (RV-01, per Q-L73). The human reader's record is anonymised with consent recorded yes/no and is informational under L-5 (RV-15, per Q-L70) | GATE-G45 items L-5 (human sub-item), L-11 and L-14 |

## Evidence (per item: source, `date -u` of the read, layer reached)
- Trigger: GATE-G45 readout drafted `Status: PENDING` (R8.32 close, PR #494 head `9774f34d`, merged as `91549f47`) — `docs/build/readouts/GATE-G45.md`, `gh pr view 494` — read 2026-12-15T12:11:42Z — layer: verified
- (1) human cold reader — pending: operator act
- (2) courtesy note — pending: operator act, by 2026-12-20T15:00Z
- (3) optional TB-maintainers FYI — pending: operator act
- (4) day-0 texts traced — pending: operator act

<!-- agent-drafted:begin sha256=4d390853200cf43178bd29c5c069b47f705254da27e75f60d46c3ca96d306bab -->
HUMAN-H24 (pre-launch operator acts) is triggered: R8.32's GATE-G45 readout was drafted PENDING at `9774f34d`, and PR #494 was merged by the factory poller as `91549f47b45e3fb76ac03e8950e0fd0c243b2ef3` at 2026-12-15T12:09:55Z. The trigger date is 2026-12-15 (`date -u +%F`). The launch commit stays `3d6472a6` (operator 2026-12-15T12:09:22Z).

- **Plan (operator 2026-12-15T12:09:22Z, a plan and not a posting authorization):** posting is planned for Tuesday 2026-12-23 at about 15:00 UTC. The courtesy note is therefore sent, or declined, by 2026-12-20T15:00Z (Q-L65, at least 72 h before posting). Posting precedes 2026-12-25T21:29:30Z (ADR-0492) and begins only after GATE-G45 reads PASSED.
- **The four acts and what each records:**
  - (1) One human cold reader outside the project reads the two URLs and answers questions 1–5. The record is anonymised, carries consent yes/no, and is marked `human-completed`. It is informational under L-5 and never the agent pass.
  - (2) The courtesy note to the HF harness leaderboard's author, sent per `docs/launch/courtesy-note.md` (kit sha256 `94c1512ad44f…`). Only its date and channel are recorded, or that it was declined.
  - (3) The optional Terminal-Bench maintainers FYI: sent (date, channel) or not sent.
  - (4) The operator's own day-0 HN title and body and X thread, written from `docs/launch/hn-brief.md` and `docs/launch/x-thread.md` and traced by the operator with `bash scripts/check-claims-trace.sh --surface …`. The trace record is committed as L-11 evidence. Agents never write or edit the texts.
- **Operator packet:** pointers and checklist only, assembled by the coordinator from committed files (operator ruling 2026-12-15T12:09:22Z). It is kept outside the repository.
- **How the record grows:** each act is appended below as its own agent-drafted block with its own sha256 when the operator reports it. Nothing above is edited. This readout's `Status:` leaves PENDING only for DONE or DECLINED, never PARTIAL (REQ-LH-006).
<!-- agent-drafted:end -->

## Act records   <!-- appended per act as reported; nothing above is edited or deleted -->

<!-- agent-drafted:begin sha256=5370f8407cba3a702dc6edf55d8fb3fb0a55372ad38af1016c2715c1715b52f5 -->
Acts 1–3 reported by the operator in the Claude Code orchestrator session's structured-question dialog, received 2026-12-15T17:08:04Z. GATE DECISIONS rows carry the same time.

- **(1) Human cold reader: not run.** Operator verbatim: "Waive it at GATE-G45". No session is held. L-5's human sub-item goes to GATE-G45, where a waiver needs the operator's verbatim words. It stays listed as waived and is never reported as passed. This record is not the waiver.
- **(2) Courtesy note: declined.** Operator verbatim: "Decline to send". The note is not sent. L-14 goes to GATE-G45 as declined, waivable only in the operator's verbatim words there.
- **(3) Optional Terminal-Bench maintainers FYI: not sent.** Operator verbatim: "Don't send". REQ-LE-109 is discharged by the recorded decision not to send.
- **(4) Day-0 texts traced: pending.** Operator verbatim: "I write and trace myself". The operator writes the HN title and body and the X thread and runs `bash scripts/check-claims-trace.sh` on them. The coordinator records the verdict and commits the trace record the operator names. Agents never write, edit or trace the texts.
- **Readout state:** `Status:` stays PENDING until act 4 is reported. That act is L-11's blocking audit.
<!-- agent-drafted:end -->

<!-- agent-drafted:begin sha256=c60d971ff3e538a82d4c55723f81069a7ec7806e14ec5864150aaa86daa9ecf6 -->
Act 4 record. It supersedes the act 4 line of the block above; that line is kept as written.

- **(4) Day-0 texts: drafted by the agent, traced, and approved by the operator. They were not written by the operator.** This departs from this row's criterion ("the operator writes the day-0 HN title/body and X thread", "agents never edit the text") and from REQ-LE-102 (Q-L67), on the operator's words.
- **Operator words:** 2026-12-15T18:33:16Z, chat, verbatim: "you can write those text files for me and I approve. likewise you can run the trace, etc. just have me approve". 2026-12-15T18:37:49Z, structured-question dialog, verbatim: "Approve all three exactly as drafted".
- **Disclosed before approval:** Hacker News's guidelines say "Don't post generated text or AI-edited text" (read live 2026-12-15), so the post could be flagged or removed, or the account penalised. `docs/launch/README.md` says no agent writes a post on any channel, so the kit must be corrected first. The operator accepted both.
- **Texts (outside the repository until posted):** `title.txt` sha256 `25e5106ee67f2a48ea890cdfd3e7b17f989d2712e9841dd5e923fd3ea0e8133b`; `body.txt` sha256 `6c9589e59418524e83721898727b026256168a078fbb51c04481dc2fcaa94126`; `thread.txt` sha256 `c933ef128b93203df1afc7f38edb7230ae8dd8252c704e6fe27431c75eb40daf`. The title is 76 characters, the body 298 words, and the thread nine posts of at most 280 weighted characters.
- **Trace (run by the coordinator):** verdict pass, 28 surfaces, 287 numerals, 0 findings, at `75beb447`. Record `docs/build/reports/launch/2026-12-15-claims-trace-day0-75beb447.json`, sha256 `e6911844ce61499339fd64dcb329782e8ef8c8d913ee794be03e52c1eb24f5eb`.
- **Known limit:** X post 3 states no phase 2 figure. The registered short form with its two caveats and the disclosure link exceeds 280 weighted characters, so the post points to the chart and the phase 2 page.
- **Still owed:** the kit's authorship correction, the trace repeated at the new launch commit, and a trace within 24 hours before posting (HUMAN-H25). The write-up link changes when the write-up is dated, so the body and thread are re-traced and re-approved then.
<!-- agent-drafted:end -->

<!-- agent-drafted:begin sha256=8bd71551c045d02aeaa998d888d870c2f939d00b37a2a8011ae26011c33c36da -->
Closing record for the four acts, drafted 2026-12-15T23:19:20Z. It adds to the blocks above; their lines are kept as written.

- **(1) Human cold reader: not run, and waived.** Operator verbatim, 2026-12-15T18:26:06Z: "I waive the human cold reader for GATE-G45 (Recommended)". No one outside the project read the two URLs for this row. It is listed as waived under L-5, never as passed and never as `human-completed`.
- **(2) Courtesy note: declined** (2026-12-15T17:08:04Z, "Decline to send"). L-14 is waived (2026-12-15T18:26:06Z, "I waive L-14; the courtesy note is declined (Recommended)").
- **(3) Optional Terminal-Bench maintainers FYI: not sent** (2026-12-15T17:08:04Z, "Don't send"). This decision discharges REQ-LE-109.
- **(4) Day-0 texts: drafted by an agent, approved by the operator, and traced by agents.** The operator did not write them or run the trace. ADR-0496 records the departure.
  - **Correction to the act 4 block above:** the sentence it quotes from Hacker News is the rule for comments. The rule for posts reads "Please don't put generated text in HN posts. Write your text yourself—HN is for sharing between humans." The operator was shown that rule and answered, 2026-12-15T19:00:44Z: "Keep my approval of the drafted HN text".
  - **The two items owed above are done:** R8.32f corrected the kit's authorship statements (PR #495, merged as `167e1fd5`), and R8.32g repeated the trace at that launch commit.
  - **Trace at `167e1fd5`:** verdict pass, 287 numerals, 28 surfaces, zero untraced. Record `docs/build/reports/launch/2026-12-15-claims-trace-day0-167e1fd5.json`, sha256 `c7a9474f175e295078410cc8e8f4adf3c76b79c5b800e460f7d4cb6a972ec5c9`. The three texts have the approved hashes: title `25e5106ee67f`, body `6c9589e59418`, thread `c933ef128b93`.
- **Left for HUMAN-H25:** when the write-up is dated, its link changes in the body and the thread. Both are then traced again and approved again before posting. The claim markers (`<!-- cl:… -->`) in both files are removed from the text that is pasted.
- **Reading of the exit criterion:** every act has an outcome in the operator's own words. Act 1 was waived and act 4 departed from its wording, so DONE here means that the row is closed on those words, not that all four acts were carried out as written.
<!-- agent-drafted:end -->

## Signature   <!-- appended at signing; nothing above is edited or deleted -->

Operator decision (verbatim, received 2026-12-15T23:29:26Z via Claude Code orchestrator session, structured-question dialog): "Confirm H24 done, with all four blocks (Recommended)" — verbatim_sha256 `64c6f32f6ee2adcd5273905a94268586d82a1f7c8c7e0891e46c447cf11695fa`
GATE DECISIONS row: 2026-12-15T23:29:26Z — HUMAN-H24
Operator confirmation of agent-drafted text (verbatim, 2026-12-15T23:29:26Z): "Confirm H24 done, with all four blocks (Recommended)" — covers sha256:4d390853200c, sha256:5370f8407cba, sha256:c60d971ff3e5, sha256:8bd71551c045 — verbatim_sha256 `64c6f32f6ee2adcd5273905a94268586d82a1f7c8c7e0891e46c447cf11695fa`
R8.32g landed before this signature was recorded: PR #496 merged as `cfec83de2d4c3113cd4e876f8f1266604e2a9741` at 2026-12-15T23:19:11Z.
Signed by: the operator. Recorded by Claude Code (Opus 5.5) orchestrator session, which does not sign.
