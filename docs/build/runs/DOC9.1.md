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
