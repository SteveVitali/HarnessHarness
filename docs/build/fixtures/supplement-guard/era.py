#!/usr/bin/env python3
"""era.py <root> <era> — fixture-only era synthesis for the supplement-guard
battery (R8.1, 2026-11-30; REQ-LH-005).

The battery copies the LIVE build memory into a scratch root. Cases written
for an earlier round replay a recorded boundary of that round so they keep
testing what they were written for at any later chain position (the
dispatch-driver battery's DF-R5.1-1 precedent). Only the scratch copy is
rewritten; nothing here is a build record.

  6  the GATE-G32 presentation boundary (Round-6 `x-*`/`round6-*` cases):
     round 6, nextTicket GATE-G32, lastCompleted CAP6.3; the
     `Round 6 addendum` manifest rows (inserted after that boundary) dropped.
  7  Round 7 closed (the GATE-G39 restatement cases): round 7, nextTicket
     DONE, lastCompleted R7.10. R7.10's frozen post-tail contract carries its
     dependency inside a combined `- **Block:** … · **Depends on:** GATE-G39
     PASSED` line; the scratch copy restates it as the standard
     `- **Depends on:** GATE-G39` header so the dependency leg reads it.
  8  the R8.2 dispatch boundary (Round-8 `l-*` cases): round 8, nextTicket
     R8.2, lastCompleted R8.1; BUILD_INDEX rows after seq 346 trimmed and an
     R8.1 row synthesized if absent; GATE DECISIONS rows and readouts of
     Round-8 rows after R8.1 removed (recorded after the boundary); a row the
     manifest records as **fleshed** after the boundary is its skeleton again
     (manifest kind, contract Kind, no Run line; R8.36a, 2026-12-22).
  9  the R9.3 dispatch boundary (Round-9 `r9-*` cases; R9.2, 2026-12-24):
     round 9, nextTicket R9.3, lastCompleted R9.2 — era 8's synthesis at
     seq 404 (BUILD_INDEX rows after 404 trimmed, an R9.2 row synthesized if
     absent, later rows' decisions and readouts removed, fleshed rows made
     skeletons again). The frozen Round-9 base is never rewritten (its
     sha256 is pinned): a restored skeleton's fleshing gate comes from the
     frozen plan. The amendments record, if any, is removed (the boundary
     predates every entry; cases that need one write it with amend.py).
"""
import os
import re
import sys

ERAS = {
    "6": {"round": "6", "nextTicket": "GATE-G32", "lastCompleted": "CAP6.3"},
    "7": {"round": "7", "nextTicket": "DONE", "lastCompleted": "R7.10"},
    "8": {"round": "8", "nextTicket": "R8.2", "lastCompleted": "R8.1"},
    "9": {"round": "9", "nextTicket": "R9.3", "lastCompleted": "R9.2"},
}
# era -> (the boundary row that landed last, its sequence, the register whose
# primary_kind a restored skeleton resets — None for Round 9's frozen base)
BOUNDARY = {"8": ("R8.1", 346, "docs/build/planning/2026-11-30_round8-coverage.json"),
            "9": ("R9.2", 404, None)}


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def seq_num(s):
    m = re.match(r"^(\d+)", s)
    return int(m.group(1)) if m else None


def main(root, era):
    keys = ERAS[era]
    lp = os.path.join(root, "docs/build/LEDGER.md")
    t = open(lp, encoding="utf-8").read()
    for key, val in keys.items():
        t, n = re.subn(rf"(?m)^({key}:\s+)\S.*$", rf"\g<1>{val}", t, count=1)
        assert n == 1, f"{key} cell absent"
    mp = os.path.join(root, "docs/tickets/00_MANIFEST.md")
    man = open(mp, encoding="utf-8").read()
    if era == "6":
        man = "".join(ln for ln in man.splitlines(True)
                      if not (ln.startswith("|") and len(cells(ln)) > 2
                              and cells(ln)[2] == "Round 6 addendum"))
        open(mp, "w", encoding="utf-8").write(man)
    if era == "7":
        cp = os.path.join(root, "docs/tickets/344_R7.10__p4c-completion-run.md")
        c = open(cp, encoding="utf-8").read()
        c2 = re.sub(r"(?m)^(- \*\*Block:\*\* [^\n]*?) · \*\*Depends on:\*\* (GATE-G39) PASSED$",
                    r"\1\n- **Depends on:** \2", c, count=1)
        assert c2 != c, "R7.10 combined header absent"
        open(cp, "w", encoding="utf-8").write(c2)
    if era in BOUNDARY:
        last, seq, reg = BOUNDARY[era]
        later = set()   # the round's rows after the boundary row, in manifest order
        in8, past = False, False
        for ln in man.splitlines():
            if ln.startswith("### Round "):
                in8 = ln.startswith(f"### Round {era} ")
            elif ln.startswith("## "):
                in8 = False
            m = re.match(r"^\| \S+ \| `\d+[a-z]*_([A-Za-z0-9.-]+)__", ln)
            if in8 and m:
                if past:
                    later.add(m.group(1))
                past = past or m.group(1) == last
        m = re.search(r"^(## GATE DECISIONS\s*)(.*?)(\n## )", t, re.S | re.M)
        assert m, "GATE DECISIONS region absent"
        kept = [ln for ln in m.group(2).split("\n")   # keeps the trailing blank line
                if not (ln.startswith("|") and len(cells(ln)) > 1
                        and cells(ln)[1] in later)]
        t = t[:m.start(2)] + "\n".join(kept) + t[m.end(2):]
        for rid in later:
            ro = os.path.join(root, "docs/build/readouts", f"{rid}.md")
            if os.path.isfile(ro):
                os.remove(ro)
        for f, rid in re.findall(r"\*\*fleshed\*\* `(\d+[a-z]*_[^`]+\.md)` \(id `([^`]+)`", man):
            if rid not in later:
                continue
            man, n = re.subn(rf"(?m)^(\| \S+ \| `{re.escape(f)}` \| Round {era} \| )ticket \|",
                             r"\g<1>skeleton |", man, count=1)
            assert n == 1, f"{f}: manifest row absent"
            cp = os.path.join(root, "docs/tickets", f)
            c = open(cp, encoding="utf-8").read()
            c = re.sub(r"(?m)^- \*\*Run:\*\*.*\n", "", c.replace("**Kind:** ticket", "**Kind:** skeleton", 1))
            open(cp, "w", encoding="utf-8").write(c)
            if reg is None:
                continue
            jp = os.path.join(root, reg)
            j = open(jp, encoding="utf-8").read()
            j = re.sub(rf'("primary": "{re.escape(rid)}",\s*"primary_file": "[^"]*",\s*"primary_kind": )"ticket"',
                       r'\1"skeleton"', j)
            open(jp, "w", encoding="utf-8").write(j)
        open(mp, "w", encoding="utf-8").write(man)
        ip = os.path.join(root, "docs/build/BUILD_INDEX.md")
        rows, has_r81 = [], False
        for ln in open(ip, encoding="utf-8"):
            c = cells(ln) if ln.startswith("|") else []
            n = seq_num(c[0]) if c else None
            if n is not None and n > seq:
                continue
            has_r81 = has_r81 or (len(c) > 1 and c[1] == last)
            rows.append(ln)
        if not has_r81:
            rows.append(f"| {seq} | {last} | ticket | fixture | — | fixture | — | era synthesis "
                        "(fixture-only) | — | engineered | — |\n")
        open(ip, "w", encoding="utf-8").writelines(rows)
    if era == "9":   # the boundary predates every amendments-record entry
        ap = os.path.join(root, "docs/build/planning/2026-12-24_round9-amendments.jsonl")
        if os.path.isfile(ap):
            os.remove(ap)
    open(lp, "w", encoding="utf-8").write(t)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
