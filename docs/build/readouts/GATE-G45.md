<!--
  GATE-G45 readout, created from docs/build/readouts/_TEMPLATE.md by R8.32 (fifth attempt) at presentation drafting.
  APPEND-ONLY: the `Status:` line is the only line that ever changes; signing APPENDS the Signature block.
-->
# GATE-G45 (LAUNCH) readout
Status: PENDING

> An operator or authorized human record supplies the decision; an agent must not sign or assume silence is
> approval.

Drafted by R8.32 (claude-code/claude-opus-5-5/subagent, fifth attempt) at 2026-12-15T10:18:50Z, at the launch commit `3d6472a67527f756e2babd10a69bc505d18bc981` (merged `main`, recorded by HUMAN-H32). Run ledger: [`docs/build/runs/R8.32.md`](../runs/R8.32.md), fifth-attempt section. Contract: [`docs/tickets/385_GATE-G45__launch.md`](../../tickets/385_GATE-G45__launch.md). Nothing here is signed or pre-answered. GATE-LP1 reads as GATE-G43 and GATE-LP2 as GATE-G47 (C-11). Posting begins only after this readout's `Status: PASSED` (REQ-LH-016).

## Criterion (verbatim)

From the marker [`docs/tickets/385_GATE-G45__launch.md`](../../tickets/385_GATE-G45__launch.md) (links re-based to this file; text otherwise unchanged):

Spec [§7.3.1](../../launch-spec.md#s7-3) gate row (verbatim):

> | **GATE-G45** (LAUNCH) | Authorize posting at the launch commit | the E2 F14 criterion verbatim, which the marker quotes in full: "GATE-LAUNCH passes when, at a single launch commit on `main`: (L-1) GATE-LP1 is PASSED, its records are merged, and an `hh-site-deploy-verify/1` record for the last site-changing commit reads `verified`; (L-2) the v0.2.0 release record exists, …; (L-16) the dataset card is uploaded with a licence key, or declined with its consequence recorded. Items L-1 to L-9, L-11, L-12 (for a row that blocks a stated claim) and L-15 are blocking. Items L-10, L-13, L-14 and L-16, the crates sub-item of L-2 and a non-critical shortfall in L-5 may be waived only by the operator's verbatim words …" — with GATE-LP1 read as GATE-G43 and GATE-LP2 as GATE-G47 (C-11); Q-L62 "critical cold-reader failures cannot be waived"; the cold-reader thresholds of REQ-LE-125 ("3 of 3 valid sessions; each 5/5 critical answers graded correct (partial = fail); ≥ 4/6 others correct; 0 must-not violations"); the human reader (Q-L49) recorded `human-completed` under L-5, never as the agent pass; the do-not-claim list verbatim; residual risks; the freeze terms of Q-L63 and REQ-LE-140 | signature with verbatim words; any waiver in verbatim words per item | HUMAN-H25 (posting window opens) |

Spec [§6.4.1](../../launch-spec.md#s6-4-1) (verbatim; note 56 F14, read through §0.6):


> **Frozen sub-section.** The criterion and item table below are note 56 F14 verbatim (lines 212–231). Read through §0.6: GATE-LAUNCH = **GATE-G45**, GATE-LP1 = GATE-G43, GATE-LP2 = GATE-G47, R8-REL-RECORD = R8.27, HUMAN-L(gh) and HUMAN-L(ds) = the act rows of the GATE-G44 and GATE-G42 readouts (C-11; REQ-LH-016). Q-L62 confirms the blocking/waivable split as written, verbatim: "As proposed in note 56 F14; critical cold-reader failures cannot be waived". The human reader (Q-L49) is recorded `human-completed` under L-5 and never counted as the agent pass; it is required evidence but informational — its answers never decide L-5, and its absence blocks unless waived in verbatim words (REQ-LE-127; RV-15, per Q-L70). **Resolutions (O2).** L-11's operator-text audit is evidenced by the day-0 texts the operator writes and traces in HUMAN-H24 before the gate; later or changed texts are re-traced in HUMAN-H25 (RV-01, per Q-L73). GH-6 (secret scanning and push protection, Q-L18 "Enable before launch") is evidenced under blocking L-8 (REQ-LE-132) and is excluded from L-13's per-act decline (RV-10, per Q-L72). Posting begins only after the readout's `Status: PASSED`.

> "GATE-LAUNCH passes when, at a single launch commit on `main`: (L-1) GATE-LP1 is PASSED, its records are merged, and an `hh-site-deploy-verify/1` record for the last site-changing commit reads `verified`; (L-2) the v0.2.0 release record exists, the tag's peeled commit is a merged-main SHA with green required checks, the release is published, `SHA256SUMS` verifies on fresh download, and the archive smoke passes on macOS and Linux; (L-3) the reader documentation tickets are merged and `check-reader-docs.sh` passes in both modes; (L-4) an `hh-claims-trace/1` record at the launch commit reads `pass` over README, the reader set, the write-up, the kit and the public build, with zero untraced numerals; (L-5) the cold-reader record reads pass: 3 of 3 valid sessions, each 5/5 critical correct, at least 4/6 others correct, 0 must-not violations; (L-6) the clean-clone timing record shows every documented path completing on macOS and Linux with three samples per cell, and the published ranges bracket the recorded medians; (L-7) the checker battery record shows every command passing, with any skip carrying a recorded reason; (L-8) the security items pass: the dated `hf_` correction landed, the mirror full-history gitleaks scan at the launch commit exits 0, new records scan clean, the Claude Code disclosure renders, no vendor logo appears, the TB 2.1 attribution is generated; (L-9) CI on the launch commit is green on every required job; (L-10) the human review checklist (C3 §D7.3) is completed; (L-11) the kit files are frozen by sha256 in the readout and every operator-authored post text has passed the claims trace; (L-12) the open deferral rows are listed with dispositions and none is marked as blocking a launch claim; (L-13) the GitHub settings acts are done or declined per act; (L-14) the courtesy note is sent or declined; (L-15) the GAP-DX1 state is rendered truthfully — `pending{operator_spend_gate}`, or GATE-LP2 PASSED with a verified deploy; (L-16) the dataset card is uploaded with a licence key, or declined with its consequence recorded. Items L-1 to L-9, L-11, L-12 (for a row that blocks a stated claim) and L-15 are blocking. Items L-10, L-13, L-14 and L-16, the crates sub-item of L-2 and a non-critical shortfall in L-5 may be waived only by the operator's verbatim words, which are recorded; a waived item stays listed with its state and is never reported as passed. The readout also carries the do-not-claim list verbatim, the residual risks, and the launch freeze terms."

> | item | evidence the readout cites | class |
> |---|---|---|
> | L-1 publication + deploy | `GATE-LP1.md` (PASSED), five records, `docs/build/reports/site/<D>-deploy-verify-<sha8>.json` | blocking |
> | L-2 release | R8-REL-RECORD, fresh `gh release view`/download transcript, archive smoke transcript | blocking (crates sub-item waivable; README/status must then say so) |
> | L-3 reader docs | merged ticket list; `check-reader-docs.sh` + `--head` transcript | blocking |
> | L-4 claims trace | `hh-claims-trace/1` record | blocking |
> | L-5 cold reader | cold-reader record | blocking for critical questions and must-not; a non-critical shortfall may be waived |
> | L-6 timing | timing record | blocking (paths complete); numbers are measurements, not thresholds |
> | L-7 battery | battery transcript record | blocking |
> | L-8 security | E1 records, mirror-scan summary, site legs | blocking |
> | L-9 CI | run ids | blocking |
> | L-10 human checklist | signed checklist in the readout | waivable (recommended not) |
> | L-11 kit frozen + operator texts audited | kit sha256 table; trace rows for operator texts | blocking for the audit; the freeze itself is mechanical |
> | L-12 deferrals | `deferrals-open.sh` output and dispositions | blocking if a row blocks a stated claim; otherwise listed |
> | L-13 GitHub settings | HUMAN-L(gh) execution log | waivable per act |
> | L-14 courtesy note | operator's note of the send (date, channel; no content beyond the kit file) | waivable |
> | L-15 GAP-DX1 state | site absent block or GATE-LP2 + VD-2 | blocking (truthful state, not the run) |
> | L-16 dataset card | HUMAN-L(ds) log, dataset API read | waivable with B4's consequence |


Requirement rows this gate's readout discharges (verbatim from the spec body):

> | REQ-LC-250 | The §D7.3 human checklist SHALL be completed and signed in the GATE-G45 (LAUNCH) readout. *Basis:* §D7.3 · *OL:* OL-01, OL-02, OL-22 · *Source:* note 52 l.1201 | `AC-4.3-50` · agt · D — Readout signature | GATE-G45 |

> | REQ-LE-134 | GATE-G45 (LAUNCH) SHALL be a template-conformant readout whose criterion is F14's text verbatim (§6.4.1), with GATE-LP1/GATE-LP2 read as GATE-G43/GATE-G47, per-item evidence (path, sha256, read time), the agent-drafted summary hashed, the do-not-claim list verbatim, open deferral rows, residual risks and the freeze terms; the operator signs; an agent never signs. (per C-11) *Basis:* F14; readout template · *OL:* OL-22, OL-24 · *Source:* note 56 l.460 | `AC-6.4-10` · det+agt · E — Readout review; supplement guard | GATE-G45 |

> | REQ-LE-135 | Items L-1…L-9, L-11, L-12 (blocking rows) and L-15 SHALL NOT be waivable; L-10, L-13, L-14, L-16, the crates sub-item of L-2 and a non-critical L-5 shortfall MAY be waived only by recorded verbatim operator words; critical cold-reader failures cannot be waived; a waived item SHALL stay listed with its state and SHALL NOT be reported as passed. (per Q-L62) *Basis:* F14 · *OL:* OL-22, OL-24 · *Source:* note 56 l.461 | `AC-6.4-11` · det+agt · E — Readout structure check | GATE-G45 |

> | REQ-LE-139 | GAP-DX1 SHALL NOT gate the launch. In the registered chain GATE-G47 (LP2) follows the launch freeze, so at R8.32 (E2-T4) the site SHALL show `pending{operator_spend_gate}`, and the diagnostic SHALL run only after the freeze (Q-L63's seven days; REQ-LE-140's no-experiment-window term). (per Q-L11; Q-L63; RV-25) *Basis:* F15; A3 REQ-LA-230 · *OL:* OL-11, OL-22 · *Source:* note 56 l.465 | `AC-6.5-3` · det · E — L-15 evidence | GATE-G45 |

> | REQ-LH-016 | GATE-G45 SHALL carry E2 F14's criterion verbatim with GATE-LP1/LP2 read as GATE-G43/G47; posting SHALL begin only after its `Status: PASSED`. (Refines REQ-LE-134.) *Basis:* E2 F14; C-11 · *OL:* OL-22 · *Source:* note 57 l.592 | `AC-7.10-16` · agt · D — Readout review | GATE-G45 |

Pre-registered thresholds (verbatim from the marker):

Fixed before presentation; each item is decided separately; none is pre-answered.

1. Note 56 F14's criterion verbatim (spec §6.4.1, quoted above) with GATE-LP1 read as GATE-G43 and GATE-LP2 as GATE-G47 (C-11, REQ-LH-016): L-1…L-16 at a single launch commit on `main`.
2. Blocking: L-1 to L-9, L-11, L-12 (for a row that blocks a stated claim) and L-15. Waivable only by the operator's verbatim words per item: L-10, L-13, L-14, L-16, the crates sub-item of L-2 and a non-critical shortfall in L-5; a waived item stays listed with its state and is never reported as passed.
   - **Decomposition note (not spec text; split review SR-13):** GH-6 (secret scanning + push protection) is evidenced under blocking L-8 and excluded from L-13's per-act decline, so it is not waivable under L-13 (Q-L72, REQ-LE-132).
3. Q-L62 verbatim: "As proposed in note 56 F14; critical cold-reader failures cannot be waived".
4. Cold-reader thresholds (REQ-LE-125): "3 of 3 valid sessions; each 5/5 critical answers graded correct (partial = fail); ≥ 4/6 others correct; 0 must-not violations"; the human reader (Q-L49) recorded `human-completed` under L-5, informational, never the agent pass (REQ-LE-127; RV-15, per Q-L70).
5. The readout also carries the do-not-claim list verbatim (spec Appendix B.2), the residual risks and the freeze terms of Q-L63 and REQ-LE-140. Posting begins only after `Status: PASSED` (REQ-LH-016).

## Evidence (per item: source, `date -u` of the read, layer reached)

All items were measured at `3d6472a67527f756e2babd10a69bc505d18bc981` on 2026-12-15 (fifth attempt). Read times are those of the measurement. Layers use BM-STATUS-01 words.

### L-1 — publication + deploy (blocking)

- GATE-G43 reads `Status: PASSED`: [`docs/build/readouts/GATE-G43.md`](../readouts/GATE-G43.md) (sha256 `a265a8093f8e551a93f9ac412a086e6cfe2e7f62ffdafbf472e12320ed936560`). Its five records are merged at the launch commit. The sha256 values below are of each file at `3d6472a67527f756e2babd10a69bc505d18bc981`:
  - `docs/results/publication/phase-2-2026-12-07.json`: `cb75ad09f425d0ef2074f2cebdec540ae096652fe91a1a90c56a561396ef0050`
  - `docs/results/publication/phase-3-2026-12-07.json`: `67c1e235b0d672b855d3018a53e447a87cebd3b1b3f0c53ca1bc81cbc4e626a5`
  - `docs/results/publication/phase-4-2026-12-07.json`: `40b8c05a6d4dd9f88f10133ca28d05a99178cd0f1ba7e73afba9744ba7302039`
  - `docs/results/publication/external-2026-12-07.json`: `dcf890048d37eac9f12b241bc0d0f3dda99ba35ae19faf734e427693e994fb4e`
  - `docs/results/publication/spend-2026-12-07.json`: `afe390cab293e15670275776922c33bb8d22368bdc1ceeb62fb58f5341c82afb`
- Deploy verify: [`docs/build/reports/site/2026-12-15-deploy-verify-3d6472a6.json`](../reports/site/2026-12-15-deploy-verify-3d6472a6.json) (sha256 `ba6c6c787c384b3a17ee8200ecd41d13716f143e50fdb68cf5c9f9c5b25ba59c`).
  - `hh-site-deploy-verify/1` for `3d6472a67527f756e2babd10a69bc505d18bc981`, which is the last site-changing commit (the launch commit itself).
  - Verdict `verified`: 96 files, 0 mismatches, public tree `438a46fab66e…`, Pages run `49477777265` success.
  - Fetched 2026-12-15T06:24:58Z (the record's `fetched_at`). Layer: production (the deployed site).
- S-8 review run 5, a fresh run: [`docs/build/reports/site-review/2026-12-15-review-run-5.json`](../reports/site-review/2026-12-15-review-run-5.json) (sha256 `2fb3fe5c2c64c3a242b2a88e49d9946f04d36ca7737ae580118593ff8bc89262`).
  - Verdict `green`. 864 shots and 144 reflow probes, 0 findings. check-site reviewed tree: 21 legs green. Rubric 14 of 14 at 2 (agent-read; the operator judges, REQ-LB-242).
  - Recorded 2026-12-15T06:31:09Z.
- GH-5: `usesCustomOpenGraphImage` true, read 2026-12-15T06:29:28Z.
- **State: met.**

### L-2 — release (blocking; the crates sub-item is waivable)

- Release record: [`docs/build/reports/2026-12-09-v0.2.0-release-record.md`](../reports/2026-12-09-v0.2.0-release-record.md) (sha256 `eb05bc544fc8d0a50fa95ca16d1d08f0f70305474c35e66c72a09a801073b017`).
- Re-read: [`docs/build/reports/launch/2026-12-15-release-reread-3d6472a6.json`](../reports/launch/2026-12-15-release-reread-3d6472a6.json) (sha256 `2ddb0c99300d5254625a8ab06884a866e3768c04093a87aef205bce5be212b49`), read 2026-12-15T06:27:22Z–06:29:05Z. Verdict `pass`:
  - The release is published (2026-12-09T05:26:59Z), not a draft or prerelease.
  - Tag `v0.2.0` (object `643c0938`) peels to `963dde57`, a merged-`main` commit 10 first-parent commits before the launch commit. Its CI run `48210271055` has 4 of 4 required jobs green.
  - `SHA256SUMS` verifies 4 of 4 on a fresh download.
  - The archive smoke passes 4 of 4 (`hh --help` and `hh doctor`, `exit_class ok`, kernel 0.2.0 via the sibling binary) on aarch64 and x86_64 macOS and on aarch64 and x86_64 Linux (`ubuntu:22.04`).
  - crates.io: 50 of 50 publish-set crates at 0.2.0, none yanked.
- Recorded by ruling (operator 2026-12-14T18:45:36Z, "Launch on 0.2.0, residual risk (Recommended)"): `crates/hh-secrets` changed after the tag (`src/lib.rs`, `src/patterns.rs`, `tests/r8_31d.rs`; R8.31d, ADR-0494). The release is not re-cut.
- Layer: production.
- **State: met** (crates sub-item met; no waiver needed).

### L-3 — reader docs (blocking)

- The reader-doc and start-page tickets are merged: #440, #441, #454, #455, #469, #485, #487, #488, #489 and #490.
- `check-reader-docs.sh`, working tree and `--head`, rc 0 in the clone at the launch commit: battery step 11 in [`docs/build/reports/launch/2026-12-15-battery-3d6472a6.json`](../reports/launch/2026-12-15-battery-3d6472a6.json) (sha256 `a55bd4e12c623ede837d8f2cea9c9dc418ad6eb8d5e8067c99247252d108a39e`). Run 2026-12-15, battery window first part.
- Layer: engineered.
- **State: met.**

### L-4 — claims trace (blocking)

- [`docs/build/reports/launch/2026-12-15-claims-trace-3d6472a6.json`](../reports/launch/2026-12-15-claims-trace-3d6472a6.json) (sha256 `31a6723537bcb8f9c6cfac3757e25c4bb5ad74a7589cb06a47de22c606d3ebca`).
- `hh-claims-trace/1` at `3d6472a67527f756e2babd10a69bc505d18bc981`: verdict `pass`, 256 numerals, 25 surfaces, zero untraced, complete true, dirty false.
- `--verify-record` is valid (battery B12).
- Recorded 2026-12-15T06:24:13Z (the record's `recorded_at`). Layer: engineered.
- **State: met.** (AC-14, the verify leg of REQ-LE-121.)

### L-5 — cold reader (blocking for critical questions and must-not)

- [`docs/build/reports/launch/2026-12-11-cold-reader.json`](../reports/launch/2026-12-11-cold-reader.json) (sha256 `612fed620d05c8a677314d43b75f34df6a024f8f4b58895e520ed194308402e4`). Round 2 of 3, verdict `pass`: 3 of 3 valid sessions, each 5 of 5 critical correct, at least 4 of 6 others correct, 0 must-not violations. Recorded 2026-12-11T06:38:32Z.
- The record was produced at `5c686543`. It is carried to `3d6472a67527f756e2babd10a69bc505d18bc981` by ruling: operator 2026-12-15T06:17:52Z, "Carry if unchanged (Recommended)", extending 2026-12-11T20:50:40Z.
- The byte-identity check was measured from builds at 2026-12-15T06:25:23Z and 06:25:32Z:
  - `README.md` is identical (sha256 `487afd9ddeda952b829ec428806153f6f4b07d62fb6a23901d9fad799ee831c7`).
  - The commit-normalised public home `index.html` is identical at both commits (normalised sha256 `4f43f0dfd858a6858bc07a98ce057dd40505a782d138e7ff67eddf9745098d71`; four 12-hex id substitutions each).
- RV-24 is met by ruling (ADR-0491).
- The human reader (Q-L49) is owed at HUMAN-H24 and is recorded `human-completed` there. It is informational and never the agent pass.
- **State: met by ruling** (agent leg). The human sub-item is pending at HUMAN-H24.

### L-6 — clean-clone timing (blocking for paths)

- [`docs/build/reports/launch/2026-12-09-clone-timing.json`](../reports/launch/2026-12-09-clone-timing.json) (sha256 `18386a1df85243f880c1d4435ef2cfd0d5447f63a950e674b6dfc341994e4ece`). Six cells (release, full and code-only, on macOS and Linux), three samples per cell, every documented path complete. Recorded 2026-12-09T15:00:37Z.
- At `3d6472a67527f756e2babd10a69bc505d18bc981` (read before 2026-12-15T06:33:13Z, when the logs were kept):
  - `README.md`, `docs/getting-started.md` and `scripts/launch/` are unchanged since `09e64b2c`.
  - `clonetiming.py run-block` prints the same 13 command lines over the README at the record's source commit `530b17f0` and at the launch commit, so no documented command changed.
  - `clonetiming.py check` reads `record valid`.
  - The published ranges ("from 1 to 3 minutes", "under a minute") bracket the recorded medians.
  - Battery B10 passes.
- Layer: engineered.
- **State: met.**

### L-7 — checker battery (blocking)

- [`docs/build/reports/launch/2026-12-15-battery-3d6472a6.json`](../reports/launch/2026-12-15-battery-3d6472a6.json) (sha256 `a55bd4e12c623ede837d8f2cea9c9dc418ad6eb8d5e8067c99247252d108a39e`), recorded 2026-12-15T10:12:39Z.
- Battery window: 2026-12-15T06:57:27Z–10:11:01Z, one clean clone at `3d6472a67527f756e2babd10a69bc505d18bc981`.
- 66 entries:
  - 62 ran. Each command passes in its final attempt.
  - 3 failed attempts are kept, each with a passing re-run, and none is counted as a pass:
    - step 22 (Test), attempt 1: rc 101. The sole failure is `r6_11::crash_recovery_settles_orphans_bounded`, DF-R8.30-1, under load average about 50. Attempt 2 passed: 4,940 passed, 0 failed, 47 ignored.
    - step 42 (compute anchor), attempt 1: rc 1, `RUNNER_OS` unbound. GitHub runners always set it, and the replay tool did not. Attempt 2 passed with `RUNNER_OS=macOS`. CI run `49477777019` shows Compute anchor success on both legs.
    - B02 (guard): the clone lacked the chain branches. B02b passed, reading PASS with the route at the launch commit.
  - 4 not run, each with a reason: 00 cargo-deny is `skipped(tool-absent)` (its CI job `152313470638` is green, cited and not counted); 03 and 41 are n/a by event; B06 is n/a (there is no `--head` mode).
- Also passing:
  - B15: `check-removability.sh` with R8.31d's facade carve-out.
  - B16 and B16b: `cargo build -p hharness-helper`.
  - B17: `cargo clippy --workspace -- -D warnings`.
  - 33 rustdoc, 34 MSRV and 36 docs.rs.
- The process notes (one trim of 4.83 GiB, the runner switch, `CARGO_INCREMENTAL=0`, 20.51 GiB freed afterwards) are in the record. None changes a verdict.
- Layer: engineered.
- **State: met** (every command passes; skips carry recorded reasons).

### L-8 — security (blocking)

- The dated `hf_` correction (REQ-LE-001) is present at the launch commit (LEDGER 2026-11-30T18:09:36Z).
- Mirror full-history gitleaks at the launch commit exits 0: [`docs/build/reports/launch/2026-12-15-mirror-gitleaks-3d6472a6.json`](../reports/launch/2026-12-15-mirror-gitleaks-3d6472a6.json) (sha256 `b98cf90e94612c5bff8baa799f76d6dec0c579e07b6b854517882b4f54518bcd`). 2,430 commits scanned, no leaks, run 06:24:22Z–06:28:53Z.
- New records scan clean:
  - `hh-secret-scan` (built at the launch commit) over the 155 text files added since `963dde57`: rc 0, run 10:06:05Z. Battery entry L8; 13 binaries left out and counted.
  - The same scanner over the 9 text files this branch adds: rc 0 (L8-own).
  - `gitleaks dir` on each new record: rc 0.
- The Claude Code disclosure renders: the deployed `/about/` and `/method/` are byte-equal to the local build and carry the required sentences, read 06:31:35Z.
- No vendor logo appears and the TB 2.1 attribution is generated: replay steps 15 and 20 pass.
- GH-6: secret scanning and push protection are enabled, 0 alerts, read 06:29:28Z.
- The terms re-read window ends 2026-12-25T21:29:30Z (future-ok: real-world: REQ-LE-132 window end) ([`docs/results/terms-record.json`](../../results/terms-record.json) (sha256 `b937c85c314e7f73836e193c1860038ccff0cb75e8ee32a36b2e2aac1dbd2597`), unchanged).
- Layer: production for the reads, engineered for the scans.
- **State: met.**

### L-9 — CI (blocking)

- Run `49477777019` (push, head `3d6472a67527f756e2babd10a69bc505d18bc981`) completed `success`, re-read 2026-12-15T10:19:10Z (`gh run view`).
- Required jobs, all green:
  - gitleaks `152313470383`;
  - cargo-deny `152313470638`;
  - build·test·fmt·drift ubuntu `152313470822`;
  - build·test·fmt·drift macOS `152313470905`.
- **State: met.**

### L-10 — human checklist (waivable; recommended not)

- The §D7.3 checklist is the operator's to complete and sign here (REQ-LC-250).
- **State: pending** (not run by an agent).

### L-11 — kit frozen + operator texts audited (blocking for the audit)

Kit sha256 at `3d6472a67527f756e2babd10a69bc505d18bc981`. The blobs are identical at `09e64b2c` and `5c686543`, and `check-kit` reports 0 findings (battery B11):

| file | bytes | sha256 |
|---|---|---|
| `docs/launch/README.md` | 4138 | `3491a77a92e4a1bc80b7514eb95ce099e0cfac9223f576231889d80537f1372c` |
| `docs/launch/answer-notes.md` | 8903 | `e8b5e407d06321d431202f28ed5072dbe6b9c629a7859b8188a1d0b10ab3fc63` |
| `docs/launch/as-posted/README.md` | 825 | `076e274eb36c64e3356437a738c8887a2da82207b45466a837b2435f34e488ee` |
| `docs/launch/courtesy-note.md` | 5258 | `94c1512ad44f17a25f67422ae88cd3c05cb88042782786895c4dc96a06bbc559` |
| `docs/launch/github-description.txt` | 159 | `ae7aad5bd6832eb01ec2694fd4c0c6b3f9fa07c256c8c3128e2e36cd9f5b7583` |
| `docs/launch/hn-brief.md` | 10259 | `e6b04d6c397f14037f4a0e8b707514cfbc5b135857e1fcd655d03da80214b18d` |
| `docs/launch/triage.md` | 5686 | `5c36c29d50cf5557f55ce8a4b6bec0e953d501432912ead0dd032d711c941167` |
| `docs/launch/x-thread.md` | 4907 | `d37285d47451a77da72c0dde7fc6f132ef0edff3f771c5451b09f2ddab268068` |

- The operator-text claims trace is owed at HUMAN-H24 (RV-01, Q-L73). Its pointers go in the labelled block below.
- **State: partial.** The freeze is met; the audit is pending at HUMAN-H24.

### L-12 — open deferral rows (blocking only if a row blocks a stated claim)

`bash scripts/deferrals-open.sh`, read 2026-12-15T10:13:48Z, lists thirteen rows:

| DF row | What it owes | Blocks a stated launch claim? | Disposition |
|---|---|---|---|
| DF-R8.10-1 | P4/P4-C sentences naming the baseline as the HH-native HIR configuration | No; no surface names the baseline otherwise (B.2 item 8 holds) | Listed; owner per the row |
| DF-R8.10-2 | The integrity sentence's review counts | No; the counts are not stated on any surface | Listed; owner per the row |
| DF-R8.10-3 | Goldens for the external, gap and diagnostic templates | No; check-site recomputes the rendered sentences (replay 15) | Listed; owner per the row |
| DF-R8.15-2 | HF markers on home finding card 1 | No; card 1 states nothing about HF | Listed; owner per the row |
| DF-R8.16-1 | P4-C network share and residual gap for 220 slots | No; `/external/` shows `unavailable{manifest_entry_absent}` | Listed; operator-held pin |
| DF-R8.21a-1 | Hand-rolled HTTP readers in nine test files | No (test code) | Listed; CAP8.1 review |
| DF-R8.21c-1 | `test-check-site.sh` silent on an absent mutation target | No (battery harness) | Listed; CAP8.1 review |
| DF-R8.22b-1 | Dead pre-landing branches in the site batteries | No (test code) | Listed; owner per the row |
| DF-R8.24a-1 | Temp files left by three non-CI scripts | No (live and manual legs only) | Listed; follow-up row |
| DF-R8.26-1 | `changelog-candidates.py` counting WITHHELD human rows | No; nothing cites a WITHHELD row | Listed; follow-up row |
| DF-R8.29-1 | Load-sensitive `r6_45k::d8_concurrent_forwards_no_lost_rows` | No (test robustness); it passed in this Test | Listed; post-launch hardening row |
| DF-R8.29-2 | Review tool's internal-profile mode refuses | No; review run 5 used `--at-deploy` | Listed; later row |
| DF-R8.30-1 | Load-sensitive `r6_11::crash_recovery_settles_orphans_bounded` | No (test robustness); it failed once under load and passed on re-run (L-7) | Listed; post-launch hardening row; dated note appended |

- **State: met.** No row blocks a stated launch claim.

### L-13 — GitHub settings (waivable per act)

- [`docs/build/readouts/GATE-G44.md`](../readouts/GATE-G44.md) (sha256 `f4d13efbe0d3c37a047dc26865e4e64ba64dca8cab4b3623ee3552bb01d26357`). Every act ran except GH-7, which is `not_run` by Q-L52. GH-6 is evidenced under L-8 and is excluded from this item.
- **State: for the operator** (per-act decline or waiver in verbatim words).

### L-14 — courtesy note (waivable)

- Owed at HUMAN-H24, at least 72 h before posting. The operator records the date and channel.
- **State: pending.**

### L-15 — GAP-DX1 state (blocking: the truthful state, not the run)

- The deployed `/external/` (byte-equal to the local build) renders `not_yet_available` with `pending{operator_spend_gate}` and GATE-G46. Read 2026-12-15T06:31:35Z, with `/about/` and `/method/`.
- GATE-G47 follows the freeze (REQ-LE-139).
- **State: met.**

### L-16 — dataset card (waivable)

- HF API, read 2026-12-15T06:29:30Z:
  - `SteveVitali/harnessharness-archive` is at sha `8803d5ef…`, public and not gated.
  - `cardData.license` is `other`, with `license_name` and `license_link`.
- The GATE-G42 acts are recorded in [`docs/build/readouts/GATE-G42.md`](../readouts/GATE-G42.md) (sha256 `d005a8538bc0abba33708f705e32f7f00c313089b07793221672bf39a92919d7`).
- **State: met.**

## Do-not-claim list (verbatim, spec Appendix B.2)

1. Any ranking, winner or "best" harness or configuration (spec §1.3, §8.8 banned phrases). The P2 `leader_id` is "exploratory; leader selected from the same data".
2. That mini-swe-agent, Pi and Claude Code are "tied", "equivalent", "equally good" or "statistically tied" (§1.3 no equivalence wording; F2). The allowed form is CL-05 as updated (Q-L9).
3. Any interval on P2's Δ, or rendering `leader_group.diff_interval` as a difference interval (F2).
4. "Confirmed −0.5 pp" or any confirmed effect from P4-C (CL-13 disposition).
5. "Low effort is as accurate", "same accuracy", "no worse", or a confirmatory cost saving (REQ-XD-224; F17).
6. That the winner's-curse shrinkage is demonstrated. The data are consistent with the pre-registered optimism (+3 to +10 pp), but the exploration and confirmation are on different task sets with a post-hoc completion. The allowed form, updated: "did not hold up on held-out tasks, as the design warned" (REQ-LB-228; "replicat*" is plain-banned, note 48 F21; C-33).
7. Verdict-level parity of the HIR port, or "HIR reproduces mini-swe-agent" (F8). L1 is "not parity evidence".
8. Calling the P4-C baseline "mini-swe-agent" without "HH-native HIR configuration … parity untested" (F10).
9. "$0" cost for Pi or Claude Code (F5), or any Pi vs Claude Code cost comparison.
10. "The whole first pass cost under $100" without its scope, $68.83 as a round or total figure, or any "billed" compute figure (F15).
11. Leaderboard comparability, a Terminal-Bench score, or "TB 2.1 accuracy" (`not_leaderboard_comparable`; REQ-XD-003).
12. That the HF comparison is a replication, or that HH's absolute numbers reflect glm-5.3-flash's or the harnesses' capability under HF's setup (Q-X12; REQ-XC-014).
13. `live-executed`, `staging-verified`, outside-verified or production-ready for any result (labels; AGENTS gotcha 5).
14. Served-model identity beyond the catalog name ("catalog identity reported, not fingerprinted").
15. Unpublished records (R7.9 refold, exploration per-level figures beyond §8.8 statement 1, cross-window comparisons like F19) until a publication record pins them.
16. Any form banned by Q-L9 or the kit lexicon (note 56 F5, verbatim): rankings or "best"; "tie(d)", "equivalent", "no difference", "same accuracy", "no worse", "as accurate"; "confirmed −0.5"; "winner" or "winner's curse"; "replicat*" for the HF relation; "every call receipted"; HIR verdict-level parity; "$0" for Pi/CC; "$68.83" as a round total; "diverges from HF"; "900 s verifier cap"/"rc −15 timeouts" as causes; "slow serving"; any unpinned record (R7.9 refold until pinned, F19 cross-window counts); `live-executed`, `staging-verified`, production-ready; served-model identity beyond the catalog name; describing the `hf_` event as a credential exposure.

## Residual risks

1. **The Anthropic Usage Policy update of Dec 8, 2026.** It was taken into the terms record within R8.31c (ruling 2026-12-11T21:31:12Z). No benchmarking or publishing clause was found. The reading is the operator's.
2. **The gateway quote's missing ellipsis.** The README, FAQ and About quote the routing clause of the Claude Code LLM-gateway page without an ellipsis (ruling 2026-12-11T21:26:55Z, "Record it, residual risk (Recommended)").
3. **The terms window (ADR-0492).** Posting must begin before 2026-12-25T21:29:30Z (future-ok: real-world: REQ-LE-132 window end). After that, the REQ-LE-017 re-read is owed again.
4. **The published 0.2.0 scanner over-matches (ADR-0494).** The 0.2.0 crates keep the old `hf_token` rule, which gives false positives only. Only `main` has the tightened rule (ruling 2026-12-14T18:45:36Z). `hharness-secrets` changed after the tag.
5. **The facade's no-default fleet gap (ADR-0494).** `hharness --no-default-features` still builds `hharness-fleet` through the required `hharness-fleet-adapter` edge. `docs/reference.md` states this.
6. **L-5 is carried, not re-run.** The agent cold-reader record was produced at `5c686543`. It carries to the launch commit by ruling, on byte identity of the README and the normalised home. RV-24 is met by ruling (ADR-0491).
7. **Load-sensitive tests.** DF-R8.30-1's test failed once in the local replay under load and passed on re-run. CI is green on both legs.

## Launch freeze terms

REQ-LE-140 (verbatim):

| REQ-LE-140 | A launch freeze SHALL hold from the GATE-G45 (LAUNCH) signature to day 7: no publication gate except correction-only, no README findings change except corrections, no experiment window, no HF re-pin. (per Q-L63) *Basis:* F15 · *OL:* OL-24 · *Source:* note 56 l.466 | `AC-6.5-4` · det · E — Day-7 outcome record lists no violating merge | R8.33 |

Q-L63 (verbatim):

| Q-L63 | Launch freeze (E2 OQ-E2-10) | Seven days; correction-only publication allowed — agent-drafted default, confirmed (operator "Confirm all", 2026-11-29T22:02Z) | §6.5, §7.7 | 2 | <!-- retro: verbatim quote of the spec Q-L63 row (docs/program/launch/launch-spec.md line 152); the operator words are the spec record, quoted here 2026-12-15 -->

The freeze runs from this gate's signature to day 7. GAP-DX1 (GATE-G46, GATE-G47) runs only after it (REQ-LE-139).

<!-- agent-drafted:begin sha256=2da2ecf9f684d14721fefad981cf27b3f70e5c6ed7d7ec2f199abad780a3da31 -->
Agent summary (R8.32 fifth attempt; claude-code/claude-opus-5-5/subagent). This summarises measurements; it decides no item.

- Launch commit: `3d6472a67527f756e2babd10a69bc505d18bc981`, merged `main` (HUMAN-H32, 2026-12-15T06:17:52Z). `origin/main` was still this commit at 2026-12-15T10:13:48Z.
- Blocking items measured as met: L-1, L-2, L-3, L-4, L-6, L-7, L-8, L-9, L-12 and L-15. L-5 is met by ruling: round 2 is carried after a byte-identity check, operator 2026-12-15T06:17:52Z.
- L-11 is partly met. The kit is frozen by sha256 in the table above, but the operator-text trace is owed at HUMAN-H24.
- Waivable items:
  - L-16 is met.
  - L-13 is for the operator: every act ran except GH-7, which is `not_run` by Q-L52.
  - L-10 and L-14 are pending (operator and HUMAN-H24).
- L-7 had three failed attempts, each kept and none counted as a pass. Every one has a passing re-run:
  - step 22, attempt 1: DF-R8.30-1 under host load;
  - step 42, attempt 1: RUNNER_OS was not set by the replay tool;
  - B02: a clone artefact.
- cargo-deny is a recorded skip because the tool is absent here. Its CI job is green.
- Residual risks: the seven listed above.
- HUMAN-H24 must come before this gate is presented: the human cold reader, the operator-text trace and the courtesy note.
- Time limit: posting must begin before 2026-12-25T21:29:30Z (future-ok: real-world: REQ-LE-132 window end).
<!-- agent-drafted:end -->

## HUMAN-H24 evidence pointers (filled by the coordinator before presentation; BM-GATE-08, split review SR-17)

The labelled block below is left empty by R8.32. Before presentation the coordinator appends to it pointers for:
- the L-5 human sub-item (`human-completed`);
- the L-11 operator-text trace records;
- the L-14 courtesy-note send (date and channel).

<!-- agent-drafted:begin sha256=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 -->
<!-- agent-drafted:end -->

## Decisions requested (each separate; none is pre-answered)

1. L-1 to L-9, L-11, L-12 and L-15 (blocking): accept each as evidenced, or name what would pass it. L-11's audit and L-5's human sub-item close at HUMAN-H24.
2. L-10: the signed §D7.3 checklist, or a waiver in verbatim words (recommended: not waived).
3. L-13: GH-7 `not_run` (Q-L52), declined or waived per act in verbatim words.
4. L-14: the courtesy-note send recorded at HUMAN-H24, or a waiver in verbatim words.
5. L-16: met; no decision needed unless the operator disputes it.
6. The residual risks above: acknowledged as listed.

## Signature   <!-- appended at signing; nothing above is edited or deleted -->
