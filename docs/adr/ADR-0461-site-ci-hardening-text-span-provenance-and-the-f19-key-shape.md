# ADR-0461: Site CI hardening — text-span provenance with a closed transform registry, the F19 key shape, and the producer-record leg (R8.8)

- **Status:** Accepted — engineering choices R8.8 made inside the ratified launch spec (canonical v1.0, Q-L74); no operator ruling is restated or replaced
- **Date:** 2026-12-01
- **Ticket:** R8.8 (manifest 353, B1)
- **Requirement ids:** REQ-LB-001…008, REQ-LB-010, REQ-LB-011, REQ-LB-017…020, REQ-LB-022, REQ-LB-026; REQ-LA-006 (merged-with REQ-LB-007); contributor to REQ-LB-338 (F19 shape) and REQ-LH-009 (producer-record leg)
- **Spec:** `docs/launch-spec.md` §3.1 (B1), §7.1 row R8.8, §7.6.1; note 46 F3–F17, F22, F26; design note 49 F19
- **Rung (ADR-0024 obligation):** an explicit non-contract note — results-site generator, checker and CI decisions; no `hh-embed/1` or kernel contract changes. The one Rust change (REQ-LB-008) is an `hh-runner` emitter parameter with no wire or schema effect.

## Context

Note 46 root-caused the site defects S1–S4, S6 and S7 and showed that the checker could not see them. The provenance leg compared only `class="num"` spans (F4). The §8.8 statements were pinned only by determinism (F5). The availability leg tested a single string (F10). The links leg ignored the commit segment (F11). The public profile and the unit batteries ran outside CI (F3), so a stale leg went unnoticed (F9). Several choices the spec leaves open had to be made to land the repairs:

1. how a text span may differ from its site-data text;
2. how p-values display once `*_ppm` members carry the `ppm` unit (REQ-LB-017);
3. where REQ-LH-009's producer-record leg lives, given that AC-18 fixes check-site at 15 legs;
4. how far the F19 shape reaches into existing site-data;
5. how the fold stamp becomes a parameter while the frozen packets stay byte-identical.

## Decision

1. **Text-span provenance with a closed registry.** A `data-src` element must show a specific display:
   - a text object byte-for-byte, after HTML unescape and outer whitespace strip;
   - a `class="num"` value at its D-1/D-2 display;
   - or the output of one transform registered in `hhsite/sitekeys.PRESENTATIONS`, named by `data-fmt`.

   Two transforms are registered. `probability` renders ppm as a 0–1 decimal for p-values and α. `label` is a glyph, such as a grid pip, that shows its text as `aria-label`. An unregistered `data-fmt` fails `provenance`. Value objects cited by composite (non-num) elements stay loosely cited, as before. The two composite mis-citations found (the phase-1 bound label and the empty span beside each grid pip) now cite each displayed member.
2. **Units by member name** (`project.tree_unit`), applied to the generic deep projections `_tree` and `_counts_tree`:
   - `*_ppm` becomes `ppm`;
   - a bare `micros` or `*_usd_micros` / `*_micros_usd` / `cost_micros` becomes `micros_usd`;
   - `*_hours_micros` stays a count, because it is micro-hours, not money.

   Rates and deltas display as D-2 percent. P-values display through `probability`. The raw "(N ppm)" annotation is removed.
3. **The producer-record leg lives in `check-publication.sh`**, using `records.producer_record_errors`. Putting it there keeps `check-site.sh` at its 15 legs, which AC-18 names, and keeps it next to the publication records that define a "landing commit".
   - A producer record is a JSON record whose schema is in `records.PRODUCER_SCHEMAS` (today `hh-spend-summary/1`; R8.16 and R8.21 append theirs), or the corrections note matched by its `-launch-record-corrections.md` suffix.
   - Each producer record must live under `docs/build/reports/`.
   - `inputs.json` may name one only when a publication record pins it, which is the landing commit.
   - Validator fixtures under `scripts/site/fixtures/` are exempt.
4. **The F19 key shape** (`hhsite/sitekeys.py`) has four kinds: value, text, absent (the four `values.absent` states or a packet's own typed state, carried verbatim) and *derived* (a D-n output naming its input `src`s). Derived is a fourth kind beyond F19's three, because the D-3/D-5/D-6 outputs already sit in site-data.
   - `STRUCTURAL` declares the generator-metadata scalars a file may carry, such as ids, flags and constant label lists.
   - `DECLARED_OBJECTS` declares the one pre-F19 object, `phase1.json#/costs/repairs_wall`. R8.17 audits it.
   - `shape_errors` walks whole bodies, and `read_key` is the accessor R8.8's own renders use.
5. **Fold stamp from the inputs manifest.** `run_fold_c` takes a validated `FoldStamp`. The `p4c_fold` binary refuses a manifest without `ticket=`/`recorded_at=`. Both committed manifests carry the frozen `333_R7.6` / `2026-11-26` stamp. The frozen 11-26 packet still recomputes byte-identically (r7_6 `ac1`, `check-fp-p4c.sh`). Re-emitting the 11-28 completion packet from its manifest reproduces every member, including the stamp, except `/input_manifest/2/sha256`: the packet pins the r5c window at `sha256:6d245875…`, while the committed window is `sha256:e071c7b2…`. This is a pre-existing provenance discrepancy in a frozen record, recorded as an R8.8 finding for the operator. Both frozen packets stay unchanged. `/phase-4/` dates the completion fold from the first publication record that pins it (`phase-4-2026-11-28.json`, GATE-G39). It shows the packet's own `recorded_at`/`ticket` as labelled verbatim packet fields.
6. **Source commit:** `git rev-parse HEAD` runs at the repository root only when `<root>/.git` exists. This covers a directory or a worktree file and never climbs to a parent repository. The fallbacks are `GITHUB_SHA`, then `None`. The 12-hex short form is kept. A typed absent renders `unavailable{no repository commit}` and no link, either in the receipt rail or in the record link.
7. **Home channels** derive from `sitepages.phases_live` and `publication.chain_heads`. This is the same gate the pages and the availability leg use. A live phase names the gate of its head record. An internal build without records says "internal — no publication record".

## Consequences

- A generator-side paraphrase of a verbatim text now fails `provenance` by name. The checker mutations (r88-d) and (r88-e) and `test_phase4c` assert the leg names.
- p-values keep their 0–1 reading. The registry is the only route around a byte-for-byte display, so later rows (R8.10/R8.11 plain-language layer) must register any new transform here, with a test, rather than loosen the leg.
- `PRODUCER_SCHEMAS` must grow with each producer schema R8.16 and R8.21 add. Until then, their records are not recognised by schema. CAP8.1 re-checks every producer record (REQ-LH-009).
- The goldens re-pinned with their generator change: the phase-3 headers (raw ppm became D-2 percent), the p1 grid (provenance on the pip), the all-absent manifest (`site.css` wrap rule) and the new phase-4 lead header.

## Alternatives considered

- **p-values as D-2 percent** ("84.3750%"). Rejected: misleading for a probability, and the transform registry costs one entry.
- **A 16th `producer` leg in `check-site.sh`.** Rejected: it contradicts AC-18's 15 legs and couples the site build to a repo-wide file walk.
- **Restricting F19 to new keys only.** Rejected: a whole-body walk with declared exceptions makes "a key outside the shape fails" hold for every future key.
- **Rewriting the frozen completion packet's stamp.** Rejected: frozen packets are append-only (RI-05). The inherited stamp is shown as a labelled packet field instead.

## Revisit trigger

Revisit when any of these happens:

- R8.10/R8.11 need a presentation that is neither verbatim nor a pure function of one site-data object;
- R8.17's audit reshapes `costs/repairs_wall`;
- a producer schema lands without a `PRODUCER_SCHEMAS` entry;
- an amended P4-C fold is emitted, which must carry its own stamp.
