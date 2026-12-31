# DOC9.1 — Round-9 docs refresh (manifest 425)

- **Spec:** `docs/tickets/425_DOC9.1__docs.md` with its five dated notes; contract 419 deliverable 6 (the stale-line table).
- **Authority:** GATE-G55 PASSED 2026-12-31T21:53:54Z (`docs/build/readouts/GATE-G55.md`), items 8 (DF-CAP9.1-2 is this row's) and 12 (what `Proposed` means on the older ADRs).
- **Base / branch:** `claude/harnessharness-doc9.1` @ `f784893e`, worked on directly; main is `abdbd97b`.
- **Config:** all phases on; one stop at 350K tokens; no cargo command.

Harness: claude-code/claude-opus-5-6/subagent
Skills: `/Users/stevenvitali/.claude-episteme-2/skills` (implement-spec, refresh-repo-docs, agent-docs); build-memory validator from `/Users/stevenvitali/agent-skills`
Started: 2026-12-31T22:15:49Z (the first recorded `date -u` of the session)

## Deferrals read

`bash scripts/deferrals-open.sh`, before any edit: nine rows (DF-R8.10-1, DF-R8.16-1, DF-CAP8.2-2, DF-R9.15-1, DF-CAP9.1-1 to DF-CAP9.1-5). Only DF-CAP9.1-2 is this row's. Nothing else is unblocked by a docs change.

## Reproduce steps

`docs/reproduce-results.md` changed the commands of its publication-record check (section 3) and its dataset check (section 6). Both were run as written on the page, in this worktree. The files they read were equal to `f784893e` (`git diff --quiet f784893e -- docs/results/publication docs/build/reports/archive scripts/check-publication.sh`). The other sections were not run again.

```sh
bash scripts/check-publication.sh

python3 - <<'EOF'
import hashlib, json
rec = json.load(open("docs/results/publication/phase-2-2026-12-30.json"))
for i in rec["inputs"]:
    got = hashlib.sha256(open(i["path"], "rb").read()).hexdigest()
    print("ok  " if got == i["sha256"] else "BAD ", i["path"])
EOF

python3 - <<'EOF'
import json
pub = json.load(open("docs/results/publication/phase-2-2026-12-30.json"))
scan = json.load(open(pub["dataset"]["secret_scan_ref"]))
want = {f["path"]: f["sha256"] for f in scan["files"]}
print(pub["dataset"]["revision"])
print(want["p4c/2026-11-26-fp-p4c-confirmation.json"])
EOF
curl -sSL "https://huggingface.co/datasets/SteveVitali/harnessharness-archive/resolve/e76a2a77895b32fd154cd3c53b7e24506ff81bfc/p4c/2026-11-26-fp-p4c-confirmation.json" | shasum -a 256
shasum -a 256 docs/build/reports/2026-11-26-fp-p4c-confirmation.json
```

Output:

```text
--- block ## 3.
2026-12-31T22:20:59Z
check-publication: OK — 23 publication record(s) (6 chain head(s)); 10 strict record(s), 0 disclosed pre-launch defect(s); manifest rows and checklist present; 19 producer record(s) under docs/build/reports/, none named in inputs.json before landing
--- block ## 3.
2026-12-31T22:21:00Z
ok   docs/build/reports/2026-11-10-fp-prereg.json
ok   docs/build/reports/2026-11-19-fp-w4-flagged-review.json
ok   docs/build/reports/2026-11-19-fp-w4-outcomes.json
ok   docs/build/reports/2026-11-20-fp-w4x-flag-analysis.json
ok   docs/build/reports/2026-11-20-fp-w4x-outcomes.json
ok   docs/build/reports/2026-11-20-fp-w4x-results-p2-fp-frozen.json
--- block ## 6.
2026-12-31T22:21:01Z
e76a2a77895b32fd154cd3c53b7e24506ff81bfc
ebaf0b17f7c3ae22b1be39f2c646a17c58b4c4e23b7b233c3ede9c754752f44c
ebaf0b17f7c3ae22b1be39f2c646a17c58b4c4e23b7b233c3ede9c754752f44c  -
ebaf0b17f7c3ae22b1be39f2c646a17c58b4c4e23b7b233c3ede9c754752f44c  docs/build/reports/2026-11-26-fp-p4c-confirmation.json
```

## The changes

Every changed sentence, old and new: `docs/build/pr/DOC9.1.md`. Each listed line was confirmed stale at `f784893e` before the edit.

**On the contract's list (DF-CAP9.1-2):** `docs/status.md` (current external record; phase-2 dataset revision), `docs/evidence.md` [results-site] (phase-2 and external heads; revisions), `docs/reproduce-results.md` sections 3 and 6, `docs/README.md` (the checklist's gates), `docs/results/README.md` (where the external page comes from).

**Found beyond the list:**

1. `docs/status.md`: the header date, commit and gate; the release live read; the current phase-2 record; the deploy check; the GAP-DX1 row without the correction; the spend row silent on Round 9; "Round 9 … has not started".
2. `docs/evidence.md` [results-site]: the scope without the correction; the deploy check of 2026-12-23.
3. `docs/results/README.md`: the narrative without the correction; the phase-2 page's record and revision; the record table, which says it lists every record, without the 2026-12-29 correction and addendum (one row appended).
4. `docs/faq.md`: the GAP-DX1 answer without the correction (147 words, cap 150).
5. `docs/README.md`: no link to the Round-9 plan; the meaning of `Proposed` (GATE-G55 item 12) stated nowhere.
6. `AGENTS.md`: the entry points named Round 8's readout and register; the one gate-status reader (ADR-0512) unnamed. `docs/AGENTS.md`: the write-up's frozen block (ADR-0519) unnamed. In both, "guard 1.3.0" is now "1.3.0 and later".

**NR-32.** The claims trace refuses an unbound number on the status page, so `scripts/claims/register.json` gains one row for 505 and 522, read from `docs/build/reports/2026-12-31-cap9.2-closure.json`. ADR-0489 already decides this mechanism; no new ADR.

**Left alone:** `CHANGELOG.md` (written per release); the launch kit files and the write-up (historical); `docs/results/publication/` and `scripts/site/config/inputs.json`.

## REQ-LC-256 and REQ-LC-019 (for the operator; no sum changed)

The clause asks that the [results-site] and [config-sweep] cards describe the phase-4 second pass, its completion and the current dataset pin, keep the State line, and keep the pinned links. The one part CAP9.1 found broken was the pin and two heads. Both cards now name the chain heads, and the revisions equal each head's `dataset.revision`. The State line and both links are unchanged. My reading is that both ids are met. The sum of record stays 505 of 522 until the operator moves it.

## Live reads

- Deploy check of main `abdbd97b`: fetched 2026-12-31T22:18:04Z, 100 files, 0 mismatches, Pages run 52958313423 `success`; record `docs/build/reports/site/2026-12-31-deploy-verify-abdbd97b.json`. Its public tree stamp changes with every push to main.
- Latest release v0.2.0: `LR-3`, read by CAP9.2 between 2026-12-31T10:10:59Z and 10:11:00Z; read again with `gh api` at 2026-12-31T22:17:41Z, same tag.
- The dataset file of reproduce section 6 at `e76a2a77…`: digest equal to the committed packet.

## Site comparison

`f784893e` against `3d573f9e`, public and internal profiles, detached scratch worktrees, one build at a time: 100 files on each side, none added or removed. 76 files differ raw, all through the embedded commit id; after normalizing it, 0 differ. Dates, digest and packet count needed no normalizing. No page changes. The commits after `3d573f9e` touch two words-only lines in `docs/faq.md` and `docs/status.md`, which the build does not read, and records.

## Independent review

A fresh sub-agent reviewed `f784893e..3d573f9e` read-only: accept with fixes. Both fixes are in `e27483ef`: the FAQ said a trial "could be graded" where the record says none was graded, and the status page now says the phase-2 page says "more" about the flag review.
It also left an untracked claims-trace record in this worktree, which I removed by exact path.

## CI failure at `a852409b` and its fix

- **Failure:** run 53048413978, ubuntu, step "CI scripts self-test", `scripts/ci/test-check-reader-docs.sh`, case "pre-landing tree: the signed block passes [results]". The seed's `docs/status.md` linked `phase-2-2026-12-30.json` and `external-2026-12-30.json`, which did not resolve ([anchors]). I had not run this battery before pushing.
- **Cause:** the test helper `scripts/ci/landing-state.py SEED pre` removes the newest batch's records but left the pages' links to them. The page was right; no page linked those records before this row.
- **Fix, in the helper:** in `pre`, a link to a removed record points to the record it supersedes, read from the committed draft; a unit's first record has no predecessor, so its link becomes plain text. No case is skipped and no leg is changed.
- **For the next landing:** the battery now plants a link to every record of the newest batch in both states, so it does not depend on what the page links; a unit case covers both link forms.
