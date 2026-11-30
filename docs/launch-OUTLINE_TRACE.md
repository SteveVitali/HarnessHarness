# Launch-readiness program — outline trace

Each `OL-*` is an obligation extracted from the [founding brief](launch-brief.md): the
operator's instructions (§2.1), the planning decisions (§2.2), the founding audit (§3) and
the reviewer handoff (§4). Synthesis maps every obligation to the spec section that
discharges it, or to a conscious de-scope raised at ratification. Status vocabulary:
`open` → `mapped(<spec §>)` | `de-scoped(<reason>, Q-id)`.

| id | obligation (source) | rows | status |
|---|---|---|---|
| OL-01 | Documentation is robust, well written and thoroughly usable by human open-source community members (§2.1 msg 1). | C1, C2, C3 | mapped(§4.1–4.3, §6.4) |
| OL-02 | Documentation and site include useful, beautiful visuals and diagrams where applicable (§2.1 msg 1). | B3, C3 | mapped(§3.3, §4.3) |
| OL-03 | A clear account of where the experimental harness-evaluation results stand (§2.1 msg 1; audit §1.1). | A1, C3 | mapped(§2.1, §3.2, §4.3, App B) |
| OL-04 | The intended HF harness-leaderboard subset replication is presented honestly: what was replicated, how it compares on identical tasks (§2.1 msg 1; Q-L2; audit §1.1). | A1, A2, A3, B3 | mapped(§2.1–2.3, §3.3, §4.3) |
| OL-05 | The hosted results are complete and presented rigorously, beautifully and comprehensibly (§2.1 msg 1; audit §1.2). | B1, B2, B3, B4 | mapped(§3.1–3.4) |
| OL-06 | The project is fully ready to share with the open-source community (§2.1 msg 1). | E1, E2, H1 | mapped(§5.2, §6.1, §6.2, §6.4, §6.5, §7.3) |
| OL-07 | The spec is decomposed into tickets inserted into the build ledger and drivable by `orchestrate-build` (§2.1 msg 2; Q-L6, Q-L7). | H1, O4 | mapped(§0.3, §7.1, §7.2, §7.7–7.10) |
| OL-08 | The build agent's reviewer handoff is reviewed and incorporated where relevant (§2.1 msg 3; §4). | A1, B1, B2, E1 | mapped(§2.1, §3.1, §3.2, §6.1) |
| OL-09 | The phase-2 comparative result renders on the public site (audit S1). | A1, B1, B4 | mapped(§3.1, §3.3, §3.4) |
| OL-10 | Site defects S2–S12 are repaired (broken source links, contradictory Method page, phase-4 ordering, label wall, home readings, escaping, spend, charts, metadata, vocabulary, dataset card) (audit §1.2). | B1, B3, B4 | mapped(§3.1–3.4) |
| OL-11 | A committed external-reference record of the HF board on HH's task sets, a $0 gap analysis, an External-reference site panel, and a pre-registered ≤ $25 diagnostic behind a spend gate (Q-L2; audit W1-5, W1-6). | A2, A3, B4 | mapped(§2.2–2.4, §3.3, §3.4, §7.3, §7.5) |
| OL-12 | A plain-language presentation layer by ADR, checkers extended not weakened (Q-L3; audit W2-1). | B2 | mapped(§3.2, §7.4, App F) |
| OL-13 | A reader-first README that keeps the pinned quickstart and spine honest (audit D-a, W3-1). | C1, C3 | mapped(§4.1, §4.3) |
| OL-14 | `docs/status.md` restructured to current state over dated history; stale statements corrected (audit D-b, W3-3). | C1, C3 | mapped(§4.1, §4.3) |
| OL-15 | The frozen program corpus physically moved behind stubs; `docs/experiments.md` renamed (Q-L5; audit D-c, D-d). | C1, C2 | mapped(§4.2, §7.4, App F) |
| OL-16 | New reader docs: concepts, first-experiment tutorial, how experiments work, reproduce results, glossary, FAQ (audit D-e, W4). | C3 | mapped(§4.3) |
| OL-17 | CLI first-run fixes: human help without a kernel, kernel discovery (audit §1.4, W5). | D1, D2 | mapped(§5.1, §5.2) |
| OL-18 | v0.2.0 release with CHANGELOG for rounds 5–7, binaries and an operator-confirmed crates.io publish (Q-L4; audit D-g, W6-3). | D1, D2 | mapped(§5.1, §5.2, §7.3) |
| OL-19 | Repository and GitHub hygiene (homepage, Discussions, social preview, licence detection, topics, labels, good first issues, stale branches, clone guidance) as agent-with-confirm acts (Q-L8; audit §1.5, W6). | D1, D2 | mapped(§5.2, §3.4, §7.3) |
| OL-20 | Security and legal pre-flight: the `hf_` residual, full-history secret scan, terms for publishing harness results, TB 2.1 attribution (audit §1.6, W7). | E1 | mapped(§6.1, §3.4) |
| OL-21 | A launch kit: Show HN post, X thread, results write-up, courtesy note, prepared answers (audit W8). | E2 | mapped(§6.2, App B.3) |
| OL-22 | Final verification: clean-clone timing, cold-reader test, claims-traceability audit, full checker suite, deployed-site review, GATE-LAUNCH readout (audit W9). | E2, H1 | mapped(§6.4, §7.3) |
| OL-23 | A launch claims register: what we claim and what we do not, every number traced to a packet field (audit §5). | A1, E2 | mapped(§2.1, §6.3, App B) |
| OL-24 | The work respects the repository guardrails: publication as an operator gate with batched input-set changes, generated files via generators, frozen records by dated notes, pinned phrases, no new dependencies, shell writes for build memory, external-reference labelling, secrets as provided yes/no (audit §6; §4 §7). | H1 (all rows) | mapped(§0, §1.2, §7.6, §7.7, App F–H) |
