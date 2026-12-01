# ADR-0464: Scope & caveats disclosure, `labels-once` and the single glossary source — the engineering choices inside AR-07 (R8.11)

- **Status:** Accepted — the implementation record of ADR-0463 decisions 5, 7 and 8 (AR-07; the ratified launch spec, canonical v1.0, Q-L74). Every choice below is agent-made engineering inside what the spec and ADR-0463 fixed. Like ADR-0463 decisions 3, 10 and 11 (GATE DECISIONS 2026-12-01T16:51:39Z), they are submitted for the operator's acknowledgement at the GATE-G43 publication readout. They change nothing the spec fixed.
- **Date:** 2026-12-01
- **Ticket:** R8.11 (manifest 356, B2 layer II)
- **Requirement ids:** REQ-LA-016, REQ-LB-009 (merged-with REQ-LB-115), REQ-LB-115…126, REQ-LB-128, REQ-LB-138, REQ-LH-022
- **Spec:** `docs/launch-spec.md` §3.2 (B2), §2.1 REQ-LA-016, §3.1 REQ-LB-009, §7.10 REQ-LH-022, §7.1 row R8.11; design note 47 F9–F13
- **Rung (ADR-0024 obligation):** an explicit non-contract note — results-site generator, checker and glossary decisions; no `hh-embed/1`, kernel or Rust contract change.

## Context

ADR-0463 fixed the rule for the presentation layer's second half. Each page has one disclosure and shows each label once, through D-10/D-11. Packets are never rewritten, and stamps never sit inside the disclosure. The glossary has one source, `scripts/glossary.json`. Legs 17 `labels-once` and 18 `gloss` join the checker. Note 47 F10, F11 and F13 sketch the markup and the checks, but several choices are left to the build:

- which pages count as results pages;
- how "occurs exactly once" is counted when one short label is a word inside a longer one;
- where the full verbatim label strings stay in markup;
- where the model-identity sentence comes from;
- how a token's anchor and term list are wired;
- where `/glossary/` and the `docs/glossary.md` block live before R8.15 and R8.20 land them.

## Decision

1. **The labels map decides the results pages.** `sentences.json` gains a `labels` map, the "page→sources map" of note 47 F11. It maps each page (an exact key, or a `*` prefix where the longest wins) to ordered source groups. A source is an input pointer (`p4-fp#/labels`), a site-data claims pointer (`claims#/labels/results`) or a `sitepages` constant (`const:FIRST_PASS_LABEL`). A list or object expands to its items, with object keys sorted. An undeclared input contributes nothing. The groups reproduce the pre-R8.11 banner sets and add both P4-C packets' `/claims/labels` (F10's 27 items) and the REQ-LA-016 sentence. A page is a results page when its path is in the map and it is not a designed absent state (`<main>` opens with its `<h1>` and the `absent` block). An absent state shows no results, so it keeps the plain label banner. The generator (`sitepages.finish`, which every written page passes through) and leg 17 read the same map and resolve the same sources from the inputs. The leg never reads the sources off the page.
2. **The disclosure's shape.** It is one `<details class="scope" id="scope">` in the header banner slot, collapsed by default. Print CSS adds `details::details-content` visibility to the existing expanded-`details` rule. No script is added. The browser print proof is REQ-LB-136's B3 screenshot protocol (R8.14). Stamps from the old banner, such as the fixture stamp, stay beside the disclosure in the banner, outside it. Its summary shows the card-state and evidence-class entries (`claims#/labels/card_state`, `claims#/labels/evidence_class`), so the internal-record caveat and the evidence class are visible while it is collapsed. Every other entry follows once in a list. Each entry is one `span.scope-entry` with these attributes:
   - `data-label-srcs` lists every contributing source, including those merged by containment;
   - `data-xform` is `none`, `D-10:head` or `D-10:suffix`;
   - `data-applies` names the result blocks (or `page`) the entry applies to;
   - `data-src`/`data-sha` give the first source's packet pointer, when it has one.

   An entry gets a visible "(applies to …)" tag only when it applies to specific blocks and not to the whole page. Registered captions ("card", "evidence") prefix their entries. A nested `details.record[data-region="record"]` keeps every full verbatim label string under its `data-src` (REQ-LB-009). The provenance leg pins those spans byte-for-byte. It pins entry spans through their named D-10 transform (REQ-LB-122).
3. **"Once" is clause-bounded and excludes record regions and packet values.** Leg 17 counts an entry's occurrences in the page's visible text outside every `[data-region="record"]`. It also skips other units' fragments, which R8.9's rule judges by their own unit; one example is the external panel's A2 label. It also skips packet value spans: a `[data-src]` element that is not a disclosure entry. A packet member that spells a label's words is a value with its own provenance, not a repeated label. The first-pass fixture's per-arm interval-kind label (`/harnesses/*/theta/label`) is one example. An occurrence counts only at a line or clause boundary, the same boundary D-11's containment merge uses (F10 step 4): start of line, `; `, ` — ` or `: ` before it, and end of line, `;`, ` —`, `,` or `.` after it. So the entry "allowlisted" is not repeated by "allowlisted agent network". It is repeated by a second "allowlisted" list item. Two kinds of region are records:
   - each block's Full record;
   - the generator's calibration footer, whose "evidence class" row is a REQ-XF-139 calibration field, not a label. `components.calibration_block(…, record=True)` marks it `data-region="record"` on generator pages only, so the mock and its golden are unchanged.
4. **Limits page.** Its body list of the mandatory labels repeated every label. A one-line pointer to the disclosure now replaces it.
5. **The model identity sentence is a registered constant** (REQ-LA-016). No pinned input carries "glm-5.3-flash via Ollama Cloud (through the HH model proxy) — catalog identity reported, not fingerprinted", so `sitepages.MODEL_IDENTITY_LABEL` holds it verbatim from the spec row. It sits in the map's `page` group, so every results page's disclosure carries it. Leg 17 checks its presence on every results page by name.
6. **P4-C block order.** Each P4-C `section[data-result]` now ends with its Full record (`details.record[data-region="record"]`, collapsed), after the plain details. This gives the order REQ-LB-121 states: headline, the §8.8 pair, details, then the record. No figures exist yet; B3 adds them before the record. The verdict-row stamps stay above the block, outside every collapsed region. The family verdict table and the contrast-member cards, which carry stamps and Holm outcomes, sit between the details and the record, also outside it. Leg 17 also checks that a Full record closes its block. A placement sub-check in leg 17 enforces REQ-LB-120: a stamp inside a disclosure fails, and so does a stamp shown only inside a Full record.
7. **Glossary markup.** In plain regions the sentence engine's `<code class="tok">` is wrapped in `<a class="gloss" href="{prefix}glossary/#g-<id>" title="{short}" aria-describedby="gl-<id>">`. The `gl-<id>` id sits on the term list's `<dd>`, the definition, not on the `<dt>` of F11's sketch, so assistive technology reads the description. Tokens elsewhere carry `title` = the short. That means every leaf `span` or `code` that opens with a typed token, including stamp texts, table values and disclosure entries. Six token families found by a census of the built site (`unmet`, `discordant`, `below_target`, `recorded`, `stop`, `verifier_unavailable`) got entries beyond F13's list. Leg 9's stamp-text match now admits the attribute. A token resolves by D-13's leading typed token, else a leading word that a token-family entry names, such as "withheld". Plain words ("not computed — …") are not tokens. Off a results page, an anchor carries no `aria-describedby`, because the term list lives in the disclosure. An exact `match` beats a `{prefix}` family, and a prefix ending in `{` also covers the bare name. An unresolved plain token is left bare for `gloss` to name, never silently glossed. Leg 16 links its recomputation through the same function before its markup compare. The glossary lints at load: the F13 required set, shorts of at most 200 characters, no `#n`, no bare `G<n>`/`S<n>`, and no `plain_banned`/`banned` word. A bad glossary refuses the build.
8. **`/glossary/` and `docs/glossary.md`.** `/glossary/` is emitted from `scripts/glossary.json` (every entry under `g-<id>`) outside the §9.2 URL map. R8.15 owns its layout and navigation entry. `build.py --glossary-md [PATH]` rewrites only the marked block of `docs/glossary.md`. `build.py --check` and leg 18 report the block's drift. R8.20 creates `docs/glossary.md` with its prose (REQ-LC-228). Until then the block check reads `n/a{glossary.md absent}`, a typed outcome, and DF-R8.11-1 records the owed leg.

## Consequences

- Every live results page carries one disclosure. /phase-4/ shows 18 entries from 28 sources (F10's 27 → 17 plus the model identity sentence). The first-pass suffix appears once instead of seven times. Leg 17 covers every live results page in both profiles.
- check-site reports 19 named results: legs 1–18 plus `verbatim88`. The phase-3 page goldens and the phase-4 lead-head golden were regenerated deliberately through `finish`; the mock golden was regenerated for `site.css`.
- Packets and site-data are byte-unchanged (REQ-LB-119). The drift and provenance legs pin it.
- Clause-bounded counting ignores a label phrase inside running prose. Such a phrase is prose, not a repeated label. The lexicon and conditional legs still police it.
- Recomputation shares `scope.py` and `glossary.py` with the generator (CC1). The compensating control is the mutations (b2-m9, m10, para, 120, once, xform, m8p, terms, m11 ×2, 126) and the unit tests. Leg 17 also compares the disclosure's Full record with the recomputed sources and rejects free text in the disclosure.
- The size measure is 1,430 added and 69 deleted source/test lines, excluding goldens, fixtures, generated site-data and records (REQ-LH-032, M ≤ 1,500).

## Alternatives considered

- **Raw substring counting for "once"** — rejected. "allowlisted" would count inside "allowlisted agent network", and the footer's calibration row would count as a label.
- **Absent pages also get a disclosure** — rejected. An unpublished page would display packet labels for a phase the profile does not publish.
- **Mark the calibration footer a record on every page, the mock included** — rejected. It would churn the all-absent golden for no reader gain.
- **Glossary anchors with a JavaScript tooltip, or CSS `::after`** — rejected by note 47 F13: CSP and assistive-technology exposure.
- **Create `docs/glossary.md` now** — rejected. The page and its prose are R8.20's (out of scope here).
- **Add `/glossary/` to the URL map now** — rejected. The map drives navigation and the mock golden, and R8.15 owns the page.

## Revisit trigger

Revisit when any of these happens:

- R8.15 lands the `/glossary/` layout and navigation;
- R8.20 lands `docs/glossary.md`, which discharges DF-R8.11-1;
- a new label source or result page appears without a map entry;
- a second producer label suffix;
- B3's screenshot protocol finds the collapsed or expanded disclosure unreadable;
- an assistive-technology test shows the collapsed summary is not read.
