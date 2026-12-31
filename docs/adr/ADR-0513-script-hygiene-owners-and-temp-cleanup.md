# ADR-0513: Script hygiene: the consumer-side copies moved to their owners, the frontier chart kept outside the kit, and temp cleanup in the live and manual scripts

- **Status:** Accepted 2026-12-31T21:55:15Z (GATE-G55 item 11; dated note before the Revisit trigger) — was: Proposed — agent-made engineering inside the R9.5 contract (manifest row 407, accepted with the Round-9 partition at GATE-G50, operator 2026-12-24T07:43:11Z). Item b is a keep decision the contract allows only by an ADR, and this is that ADR. An agent wrote this record and does not sign.
- **Date:** 2026-12-25
- **Ticket:** R9.5 (manifest 407)
- **Requirement ids:** REQ-LB-208 (the two forms never on the site), REQ-LC-230 (the dating recipe). DF rows DF-CAP8.1-6 (items a, b, c, e, f), DF-R8.24a-1.
- **Spec:** `docs/tickets/407_R9.5__script-hygiene.md` deliverables 1a–1c, 1e, 1f and 3; CC1; ADR-0468 (the lexicon is the one banned-phrase source), ADR-0483 (the private-TMPDIR leftover check), ADR-0486 (the dating recipe), ADR-0512 (item d).
- **Rung (ADR-0024 obligation):** an explicit non-contract note. This ADR governs the site generator, the claims and launch scripts and three live or manual scripts, not the canonical kernel contract ladder.

## Context

CAP8.1's seam hunt found consumer-side copies of owned concerns (DF-CAP8.1-6). None disagreed with its owner on 2026-12-23. R8.24a's CI wrapping did not reach three scripts that run only in live or manual legs, and they still left temp files (DF-R8.24a-1).

## Decision

1. **(a) REQ-LB-208's forms live in the lexicon.** `scripts/claims-lexicon.json` gains `site_forbidden`, holding "every call receipted" and the prefix form "replicat", plus a `site_forbidden_note`. `meta.forbidden_forms()` reads that list, and `forbidden_hits` matches through it. The Python constant `FORBIDDEN` is gone. The copy lint, the external pages and check-site's lexicon leg are unchanged callers.
2. **(b) `components.frontier_svg` stays outside the chart kit.** Today `/phase-2/fp/frontier/` renders its absence state on both profiles ("frontier needs at least two complete (metered) entries"), so an A/B build cannot tell a port from no port. A real port also changes markup: the kit's integer-tenths geometry never emits `.0`, where the frontier's `%.1f` coordinates do. The contract puts any page-changing port in a later site row. The chart keeps its determinism legs in `test_phase2.py`.
3. **(c) One deploy-record reader.** `records.deploy_reference(repo_root, rel, base=None, where=…)` validates the record with the `hh-site-deploy-verify/1` codec. It refuses unless the mode is `deploy`, the verdict is `verified` and, when given, the base matches. It returns the reference a run carries. `shoot.read_deploy` and `kit-images.read_deploy` call it, and kit-images drops its copy of the schema name. Every committed deploy record passes it.
4. **(e) `register.py` names the launch spec logically.** `SPEC_REL` is `docs/launch-spec.md`. `spec_path(root)` resolves it through `relocation.py`'s map to `docs/program/launch/launch-spec.md`. The literal is listed in `scripts/ci/relocation-literals.allow`, following `docmap.py`'s `SPEC` precedent.
5. **(f) `date-writeup.sh` protects by the mode map.** A file's link is rewritten only when `docmap.mode_of` gives it the mode `living` in `docs/README.md`'s map, read at `--rev` when one is given. Every other mode, and any file the map does not cover, keeps its link and reports it as kept, so the recipe fails closed. The old copy disagreed with the map on 19 tracked files. It over-protected `CHANGELOG.md`, `docs/inspect-a-run.md` (an accidental "spec" match) and several living READMEs. It under-protected `docs/launch/as-posted/README.md` (append-only), the dataset cards and two historical records. The fixture's `docs/README.md` becomes a real mode map, and a new case shows an unmapped file keeping its link.
6. **DF-R8.24a-1, temp cleanup.**
   - `live-verify.sh`'s seven script legs (carried-artifacts, archive-upload, reproof, ps0, pp0, corpus, l1) write their transcript to `$TMPD_L/transcript.raw`, under the run directory its EXIT trap removes. Before, each made a separate `mktemp` file that nothing removed.
   - `egress-conformance/run.sh` makes its build context under `$TMPDIR`, not a literal `/tmp`, and still removes it unless `--keep`. The default `--out` is the run's result, not a temp file, so it is made under the checkout's gitignored `target/egress-conformance/`.
   - `live-github.sh` removes a `GH_DIR` it made (no `HH_GH_DIR` given) at exit, after the rollback trap has read `state.json`, on the skip paths too. It makes that directory under `$TMPDIR` explicitly, because macOS `mktemp -d` without a template ignores `TMPDIR`. A caller's `HH_GH_DIR` stays the caller's.
   - `scripts/ci/test-live-verify.sh` section 11 runs each script under `lib-temp-hygiene.sh` with a private TMPDIR and fakes only (a stand-in scanner and driver, fake `docker`, `hh_w1`, `cargo` and `cloudflared`, dummy names). There is no provider, network or token. Each leg fails with its script's fix reverted.

## Consequences

- `scripts/site/tests/test_single_sources.py` holds one leg per item, run by CI's site step: `forbidden`, `deploy`, `spec-path` and `modes`, plus ADR-0512's `status` and `tokens`. Each leg fails when its owner's consumer is reverted to its pre-R9.5 bytes.
- An operator who ran `egress-conformance/run.sh` without `--out` finds the result under `target/egress-conformance/out.*` rather than `/tmp`.
- The A/B build of both profiles is byte-identical before and after this row. No page, site-data or record byte moves.

## Alternatives considered

- **Port `frontier_svg` now and accept the markup change.** Rejected: it is a page change, which the contract rules out for this row.
- **Keep date-writeup's prefix list but add the missing classes.** Rejected: it would still be a second copy of the map, which is the defect.
- **Default the egress `--out` under `$TMPDIR`.** Rejected: the result would then be a leftover by the hygiene rule, or be deleted with the context.

> Status note, 2026-12-31T21:55:15Z (GATE-G55; coordinator records the operator's ruling). This ADR is Accepted: GATE-G55 item 11 (operator verbatim "Accept all eight (Recommended)", Claude Code orchestrator session, structured-question dialog, received 2026-12-31T21:36:46Z; LEDGER GATE DECISIONS 2026-12-31T21:36:46Z). Nothing above is changed except the lead of the Status line.

## Revisit trigger

Reopen this ADR when the frontier page has two metered entries to draw, so that a kit port becomes observable, when a third deploy-record consumer appears, or when the mode map's vocabulary gains a mode that may be rewritten besides `living`.

## Note (2026-12-25, R9.5 independent review, before merge)

- `live-verify.sh`'s egress leg passes `--keep`, so `run.sh` kept its build context in the caller's `TMPDIR`. The leg now runs `run.sh` with `TMPDIR` set to its run directory, which the EXIT trap removes. `test-live-verify.sh` section 11 gains a leg for it (fake `docker` and `hh_w1`, a stand-in subject directory), which fails with that line reverted. The egress leg there now checks the build-context path the fake `docker` received, not a global `/tmp` listing, which older runs' leftovers could trip.
- With rootful docker on Linux, a standalone `run.sh` without `--out` leaves root-owned files under `target/egress-conformance/`. The old `/tmp` default left them root-owned in `/tmp` instead. Pass `--out` to choose the location.
- Following the map means `CHANGELOG.md`, which the old copy protected and the map marks `living`, would have a link to the draft rewritten. No file links the draft today: the write-up is already dated (`docs/results/2026-12-16-first-results.md`).
