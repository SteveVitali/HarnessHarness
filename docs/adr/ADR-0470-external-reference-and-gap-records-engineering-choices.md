# ADR-0470: External-reference and gap records — inputs HF and the harvest no longer fully pin, claims language, and template bindings (R8.16)

- **Status:** Proposed — decisions 1 and 2 are the operator's (rulings relayed by the coordinator, 2026-12-02; GATE DECISIONS rows pending); the rest are agent-made engineering choices inside spec §2.2/§2.3.
- **Date:** 2026-12-02
- **Ticket:** R8.16 (manifest 361)
- **Requirement ids:** REQ-LA-101…109, 111, 114…116, 201…215, REQ-LB-305 (contributor), REQ-LB-306, 307, 325, 341, 342, REQ-LE-013
- **Spec:** `docs/launch-spec.md` §2.2, §2.3, §3.4, §6.1; notes 44 and 45; DF-R8.10-3
- **Rung (ADR-0024 obligation):** an explicit non-contract note — Python record producers, codecs and checkers; no `hh-embed/1`, kernel or Rust contract change.

## Context

The spec asks for three committed records: the HF board at v0.1.12 as an external reference, a manifest-verified per-slot extract of retained evidence, and a deterministic gap analysis. Three facts differed from what the notes assumed. HF now serves release 0.1.13, so the pinned `index.json` (note 44 F1) is gone, while the six pinned `trials.csv` files are still byte-identical. Note 45 F1 says the retained P4-C manifest lists every slot file; it lists 148 slots, and 220 of the 370 r5c slots have no committed pin for their store contents. And the P4-C rc −15 census is not one mechanism.

## Decision

1. **Ingest from pinned files (operator ruling, Q1).** `--fetch` and `--check-online` stay strict: they check the index first and refuse a different release, so `--check-online` reports `unavailable{pinned_bytes_not_served}` (exit 3) and never passes. `--ingest DIR` reads only the six `trials.csv` files, each refused unless its full sha256 equals the committed pin. The record's `ingest` block says that the index check of 2026-11-29 is note 44's and could not be repeated. There is no re-pin (Q-L26).
2. **Unpinned P4-C stores are unavailable (operator ruling, Q2).** A slot store without a committed manifest entry is never read as evidence. Network markers for 220 slots, the P4-C network share and its residual are `unavailable{manifest_entry_absent}`; the 150 pinned slots' counts and the no-network mechanism facts are recorded at note 45 F3's strength (PARTIALLY VERIFIED). The residual is DF-R8.16-1. A later record version can add it.
3. **The completion harvest is read from the committed tar.** The local completion root holds only part of it; `compute/harvest/p4-p4c-completion/run-root.tar.gz` is committed and pinned by the committed harvest record, so `slot-result.json` for all 370 slots and the three re-executed stores come from it. The first-window stores come from the retained root, checked against the manifest whose sha256 the committed upload record pins.
4. **rc −15 is two mechanisms.** The record counts the slots the driver's 3738 s fence stopped and, separately, the window-1 slots a coordinator SIGTERM stopped before the fence existed (runs/R7.5.md names them). REQ-LA-209's sentence is used for the fence slots only (15 of the 21 in r5c). This narrows a SHALL to match the record, so it is submitted for the operator's acknowledgement. The disclosure also says that the executed window had 23, two of them without a verdict, and that those two and one rc 0 slot were re-executed under GATE-G39.
5. **Integer statistics.** Percentiles use the inclusive n = 40 rule on integers; rates and contributions are integer ppm, half-even. The external record keeps note 44's seed string, but its task order is the committed record's, so an interval endpoint can differ from note 44's hand-ordered list. The gap intervals use a recorded seed per pair; note 45's inline script was not retained, so its endpoints are not reproduced digit for digit. Pi's lower endpoint is 0 here and +0.7 points in F7; the record says so.
6. **Write-once records.** `emit` refuses to overwrite a record with different bytes (REQ-LA-115, REQ-LB-325); another HF release or input is another dated file.
7. **`gap_language` in `claims-lexicon.json`.** One matcher (`hhsite/gaplang.py`) over one block: bans (verifier cap, rc −15 timeouts, serving speed as a cause, "diverges" near HF without an interval, pass^5 beside pass^3, attempts as a bias) bind every site page, every text surface trace.py reads and the records; required wording (descriptive; not causal, the native port, no network) binds the records, every paragraph trace.py reads and, block by block, the `external` page and live fragments. Existing lists are not amended; `check-position.sh` does not read the block.
8. **Template bindings (DF-R8.10-3, K8 and K9).** `ext.p2@1`, `gap.summary@1` and `gap.cause.candidate@1` bind the committed records. `ext.p4c@2` is registered because `@1` does not say that the agent had no network (REQ-LA-208); `@1` is not edited, and a P4-C external sentence must use `@2`. It has no `@short`: the fixed label plus the no-network clause exceeds 230 characters. `gap.cause.diagnosed@1` keeps its fixture until a diagnosed state exists. `causes[]` carries `caption`, `status_class` and `status_token` for these pointers; GAP-DX1's results change them in a later record.
9. **Register.** CL-19's source is the committed record and its templates are `ext.p2@1` and `ext.p4c@2`; `ext.p4c@1` is dropped from the row because it omits the no-network clause. The Pi exit-134 caveat is row NR-02, which cites the gap analysis; a CL row would have to come from spec Appendix B, which is frozen.

## Consequences

- The P4-C network share, the largest published-in-research figure of note 45, has no committed value; any surface must say unavailable.
- `--check` refuses if a pinned input changes, including `p4c-main-driver.py`; an edit to that driver needs a new dated gap-analysis record.
- The P2 extract is operator-archive recomputable only (Q-L57); CI proves its file pins against the committed manifests, not its contents.

## Alternatives considered

- **Re-pin to 0.1.13.** Rejected by the operator (Q-L26).
- **Commit a new manifest of the final-window stores, labelled as pinned at extract time.** Not chosen by the operator.
- **Read the unpinned stores and label the result.** Rejected: the contract's Stop rule.
- **Put the bans into `banned` or `kit_banned`.** Rejected: those lists are fixed (REQ-LB-023, REQ-LB-110) and the kit list is scoped to the kit.

## Revisit trigger

Reopen when the operator authorizes a pin for the 220 stores, when a newer HF release is adopted through its gate, when `p4c-main-driver.py` changes, or when GAP-DX1 results land.
