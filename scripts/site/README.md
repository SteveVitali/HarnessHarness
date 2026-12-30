# scripts/site — results-site layer (R6.4 / F2-a; R6.5 / F2-b+F2-e; R6.6 / F2-f+F2-g)

The "Instrument — the calibrated readout" design system and static shell
(spec §9.1/§9.2; design note `39_results-site` §Design overview, F5, F13),
plus the R6.5 generator: it reads only the packets named in
`config/inputs.json`, projects them into the generated, committed
`hh-site-data/1` layer at `docs/results/site-data/` (integer units,
per-value provenance, derivations D-1…D-8 only), and renders the phase-1
and always-present pages through the same shell/components (one
renderer — CC1). Python 3 standard library only (declared floor 3.9);
no network; nothing under `crates/` reads this tree.

R6.6 adds the two render profiles (design/39 F10) and the publication
layer: `--profile internal` renders every phase its inputs carry plus
the designed absent states; `--profile public` renders a phase only
where a committed `hh-site-publication/1` record under
`docs/results/publication/` pins that phase's exact input set — an
input-set mismatch refuses the build — and refuses fixture labels,
preview banners, private dataset paths and host paths in rendered pages
(REQ-XF-128/129/142). `hhsite/publication.py` is the record validator;
`scripts/check-publication.sh` runs it plus the manifest-row checks;
`scripts/check-site.sh` runs the fifteen §9.4 legs;
`scripts/ci/test-check-site.sh` is its mutation battery.

R8.9 (ADR-0462) adds the publication units `external` (`/external/`,
"External reference") and `spend` beside `phase-1`…`phase-4`: token gate
matching, the strict legs over every chain head and launch-gated record
(`scripts/ci/test-check-publication.sh` is their mutation battery), unit
fragments (`<section data-unit=…>` — the External-reference panels on
`/phase-2/` and `/phase-4/`, the rollup on `/spend/`) that render only
when their unit is live, the internal-only `--inputs-overlay` preview,
the declared outbound `reference_links`, and the post-deploy verifier
`verify-deploy.py` (`hh-site-deploy-verify/1`).

R8.11 (ADR-0464) completes the plain-language layer: one collapsed
"Scope & caveats" disclosure per live results page (`hhsite/scope.py`,
from the `labels` map of `config/sentences.json`, D-10/D-11 at display
time) and the one glossary source `scripts/glossary.json`
(`hhsite/glossary.py`: token anchors and titles, term lists, `/glossary/`,
the `docs/glossary.md` block); check-site legs 17 `labels-once`, 18 `gloss`.

R8.15 (ADR-0468) builds the home page (hero, three findings cards whose
sentences come from the plain-sentence registry and whose mini-charts
are the page charts' specs, the how-we-work strip, the experiments list
with each published phase's readings, the external teaser), the six-item
nav, the phase strip, the footer, `/how-to-read/` (R8.21c, ADR-0476: its
annotated specimen is chart (a) of the published phase-2 record, cited
like any published value, the same in both profiles; the retired
`fixtures/specimen.json` feeds no page), the family-indexed `/glossary/`,
`/404.html`, and About's terms table, Claude Code disclosure and
non-affiliation sentence. `config/copy.json` (`hh-site-copy/1`) is the
one generator-copy table; `hhsite/meta.py` lints it and writes the F18
head set from `origins.json`'s `site_origin`, `sitemap.xml` and
`robots.txt`; `raster.py` renders the numberless OG card in its own
5 × 7 bitmap font and the apple-touch icon. check-site legs 19 `meta`
and 20 `disclosures`.

R8.17 (ADR-0471) lands the renders of the inputs GATE-G43 (LP1) pins,
behind their designed absent states: `hhsite/unitdata.py` projects the
F19 keys (`external.json`, `phase2.json`, `spend.json#/rollup`,
`phase4.json#/completion_auth`, `method.json#/pipeline`; a `project.FILES`
id ending in `?` is an optional input) and `hhsite/extpages.py` draws
`/external/` (charts (a′), (b) excerpt, (i), (k), the method-differences
matrix, the GAP-DX1 pending line), the P2 per-task grid (refused unless it
equals `p2-fp`'s `seed_material` in byte task order), chart (f) on
`/spend/` and chart (g) on `/method/`. `fixtures/overlay-lp1.json` is the
batch-1 register as an internal-only overlay; check-site's provenance leg
runs the external-styling sub-check (`charts.audit.external`).

R8.21b (ADR-0475; DF-R8.17-1) re-points the overlay's `ext-hf-ref` to the
2026-12-05 `hh-external-reference/1` version (`scripts/external/
hf_reference_v2.py`; the 2026-12-02 record and its producer stay
byte-unchanged): its paired differences are low − high, so chart (k) draws
HF's rows and HH's P4-C contrast with its credible interval in one sign —
`unitdata.hh_effort` projects the HH row only when the packet records that
sign, else a typed token — and the matrix shows every cell verbatim. The
source audit (`derive.audit_source`) now also refuses a negated value.

R8.18 adds the screenshot review tool `review/shoot.py` (note 48 F2,
F19; REQ-LB-246/247): stdlib Python driving an operator-installed
headless Chrome over the DevTools pipe — outside CI and the site build,
not a repository dependency. Every page renders in a same-origin iframe
of 390/768/1440 px (the window never below 500 px) × `#theme=` ×
`#open=all`, served on 127.0.0.1 only; `review/probe.js` measures A1–A8,
A11, A12 and the breakpoint leg L, A9 is check-site's budgets leg, A10
the console's CSP messages, and a 320 px probe records reflow. `record`
folds the agent-read HF rubric and at most four PNGs (Q-L40) into
`docs/build/reports/site-review/<date>-review.json` (`hh-site-review/1`,
codec in `records.py`). No Chrome → `skipped(chrome_absent)`, exit 3.
R9.3 (ADR-0511; DF-R8.29-2) retires the tool's `overlay` profile: every
entry of `fixtures/overlay-lp1.json` is declared in `inputs.json` since
R8.23's landing, so that preview refuses; `shoot` reviews the public and
internal profiles, and the fixture stays for the site battery's seeds.

R9.3 (ADR-0511; DF-CAP8.1-2, DF-R8.15-2) brings the renders up to the
pinned records: chart (a) on `/phase-2/` and home card 1 draw each arm's
HF high-effort sub-row (`phasefigs.ext_row`, shared with chart (a′))
under A2's label cited from the external record while the `external`
unit is live; chart (d) on `/phase-4/` draws full mode from the pinned
`p4x-exploration` record (`phase4.json#/exploration`); `/external/`
lists the gap record's labels, the operator-archive disclosure among
them.

## Layout

- `assets/` — `tokens.css` (both themes, all token roles, 8-slot series
  palette), `site.css` (type/space scales, card/chip/table specs, the six
  signature elements), `site.js` (theme toggle only), `glyphs.svg`
  (8-glyph disposition sprite + the double-frame glyph), `favicon.svg`.
- `hhsite/` — the component layer: `tokparse`, `contrast` (WCAG 2
  formula), `raster` (stdlib `zlib`/`struct` PNG writer + glyph
  rasterizer), `components` (stamps, needle readout, bands, receipt
  rail, calibration block, skeleton + guards), `pages` (shell + URL map).
  `records` (R8.2) is the one codec home for Python-produced record
  schemas (REQ-LB-305): a closed `SCHEMAS` map that `packets.Input`
  calls at load (a malformed record refuses, exit 2), plus the shared
  producer conventions (canonical bytes, `<sha>  <repo-path>` sidecar,
  producer and input pins with a recompute class; REQ-LB-306). Registered:
  `hh-spend-summary/1`, `hh-terms-record/1`, `hh-site-deploy-verify/1`,
  `hh-external-reference/1`, `hh-gap-extract/1`, `hh-gap-analysis/1`
  (R8.16; producers in `scripts/external/`); later rows add their schemas here, never a second codec. `origins`
  (R8.9) is the one loader and matcher of the declared origin set.
- `config/harnesses.json` — two-character monograms + display names
  (admission-record order; no measurement values).
- `config/origins.json` — `hh-site-origins/1`: the declared origin set
  (`asset_origins`, `dataset_origins`, `dataset_hosts`, and R8.9's
  `reference_links` — the exact outbound URL prefixes of the HF board and
  the dataset page) the `no-third-party` and `hygiene` legs and the
  public scan enforce; any other dataset-host URL fails. `dataset_origins`
  stays empty by decision (Q-L21 — declaring it would wake the
  transcript viewer); reference links are never fetch origins.
- `verify-deploy.py` — R8.9 (REQ-LB-336): after a deploy, builds the
  public profile at the merge commit in a scratch worktree, fetches every
  file from the Pages origin and commits an `hh-site-deploy-verify/1`
  record (`verified` | `refused{deploy_mismatch:<n>}` |
  `inconclusive{pages_unreachable}`); `pages.yml` is unchanged.
- `hhsite/sitekeys.py` — R8.8: the F19 site-data key shape
  (value/text/absent/derived objects with `src`; `read_key` is the
  renderer accessor) and the closed registry of presentation transforms
  the provenance leg's text-span rule recomputes (REQ-LB-019). Later
  rendering rows import it, never re-implement it.
- `fixtures/phase1.json` — the phase-1 fixture (labelled `fixture`;
  internal profile only).
- `tests/` — `test_tokens.py` (committed ratio test; `--selftest` is
  mutation (m)) and `test_site.py` (component guards + golden).
- `golden/` — `all-absent.manifest` (per-file sha256 + tree sha256 of the
  all-absent build) and `token-ratios.txt` (the committed
  palette/contrast validator record).
- `rehearse-landing.py` — R8.22b (ADR-0481), extended by R8.37a: rehearses
  a launch batch's landing commit C in a scratch clone of HEAD. `land`
  applies the plan's overlay, the retired `FILES` entries, `build.py
  --emit`, the signed drafts with their sidecars and, since R8.37a, commit
  C's two operator-ruled listed paths through one function
  (`listed_edits`/`apply_listed`): one `docs/results/README.md`
  publication row per landed record, generated from the record's members,
  and the claims register's `NR-04` re-pin. It refuses a second rewritten
  register pin and any listed edit outside `LISTED_PATHS`. R9.18 (ADR-0519)
  adds three listed paths: `docs/status.md`'s generated `p2-fp` block
  (`block_edits`; a landing that would change another reader-doc block
  refuses), and `docs/results/publication/README.md` and `CHECKLIST.md`
  through the insertions in `<recorded_at>-listed-edits.json` beside the
  drafts (`text_edits`). `--pre-gate` rehearses while the gate is PENDING:
  the readout reads PASSED in the scratch clone only, every status line is
  labelled simulated, and `--keep-trees DIR` copies the two hashed trees
  out for a scan. The steps are
  `build.py --check`, `check-publication.sh`, `mint-publication.py --check`,
  every `tests/test_*.py`, `test-check-site.sh`, `check-site.sh` in both
  profiles and the reader-docs and claims-trace legs (`check-reader-docs.sh`
  and `--head`, `test-check-reader-docs.sh`, `register.py --check`,
  `test_claims.py`, `test-check-claims-trace.sh`, `check-claims-trace.sh`).
  The batch state is read plan-agnostically over the committed plans in
  landing order (`packets.LANDING_PLANS`; the row that mints a new batch's
  plan appends it there).

## Commands

```sh
python3 scripts/site/build.py --emit          # write docs/results/site-data/ (hh-site-data/1)
python3 scripts/site/build.py --check         # drift leg: rebuild byte-equals committed (+ glossary lint/block drift)
python3 scripts/site/build.py --glossary-md   # regenerate docs/glossary.md's glossary block (R8.11)
python3 scripts/site/build.py --out <dir>     # render the internal profile
python3 scripts/site/build.py --out <dir> --profile public   # the deployable profile
python3 scripts/site/build.py --inputs-overlay <file> --out <dir>  # internal-only preview of an input-set change
python3 scripts/site/verify-deploy.py --commit <merge sha>   # post-deploy verification record
bash scripts/check-site.sh                    # the fifteen §9.4 legs (internal)
bash scripts/check-site.sh --profile public   # the same legs on the deployable tree (CI too, R8.8)
bash scripts/check-publication.sh             # hh-site-publication/1 + strict legs + manifest rows + producer-record leg
bash scripts/ci/test-check-publication.sh     # its mutation battery (token, units, strict, disclose)
python3 scripts/spend/spend_summary.py --check  # hh-spend-summary/1 recompute byte-equality
python3 scripts/external/hf_reference.py --check-offline   # hh-external-reference/1 recompute
python3 scripts/external/hf_reference.py --check-online    # agent act: re-fetch; exit 3 once HF moves on
python3 scripts/external/hf_reference_v2.py --check-offline  # the 2026-12-05 version (R8.21b): recompute + bounded difference
python3 scripts/external/gap_extract.py --check-manifests  # hh-gap-extract/1 pins against committed manifests
python3 scripts/external/gap_analysis.py --check           # hh-gap-analysis/1 recompute
python3 scripts/site/tests/test_external.py   # R8.16 battery: the three codecs, producers, gap_language
python3 scripts/site/tests/test_records.py    # records.py codec + spend producer battery
python3 scripts/site/tests/test_extpages.py   # R8.17 battery (--update-goldens rewrites golden/r817/)
python3 scripts/site/rehearse-landing.py --plan <plan> --drafts <dir> --table-heading '<heading>'  # landing rehearsal (scratch clone; not CI); add --pre-gate [--keep-trees DIR] while the gate is PENDING
python3 scripts/site/review/shoot.py shoot --work <dir>     # review run: PNGs + run.json (public + internal)
python3 scripts/site/review/shoot.py record --work <dir> --rubric <file> [--png <shot id>]…  # the record
python3 scripts/site/review/test_shoot.py                    # tool battery + fixture self-test (local)
python3 scripts/site/build_mock.py --out <dir>                  # internal mock
python3 scripts/site/build_mock.py --out <dir> --profile all-absent \
    --manifest scripts/site/golden/all-absent.manifest          # regen golden
python3 scripts/site/tests/test_tokens.py                       # ratio test
python3 scripts/site/tests/test_tokens.py --selftest            # mutation (m)
python3 scripts/site/tests/test_site.py                         # component battery
python3 scripts/site/tests/test_sitedata.py                     # generator + contract battery
python3 scripts/site/tests/test_sitepages.py                    # page-level battery
python3 scripts/site/tests/test_units.py                        # units, fragments, overlay, manifest, origins
python3 scripts/site/tests/test_verify_deploy.py                # verify-deploy self-test (offline)
```

Two builds of one profile produce an identical tree sha256. The output is
static and relative-linked — open `<dir>/index.html` directly; `#theme=dark`
or `#theme=light` pins a theme for the mock-review viewport matrix.

## Seam

R6.5's generator calls these templates (one renderer — CC1); it adds
`inputs.json`, the `hh-site-data/1` projection and derivations D-1…D-8.
R6.6 landed the fourteen `check-site.sh` legs, their mutation battery
(a)–(v), the two render profiles, `hh-site-publication/1` and
`pages.yml` (ADR-0424) — the predicates this row once owed are now
*checked by R6.6's legs*, not deferred further.
