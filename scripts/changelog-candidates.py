#!/usr/bin/env python3
"""changelog-candidates.py — R8.5 (REQ-LD-134's tooling; note 54 F15).

Read-only, stdlib only. Two modes over the committed build memory at a git
ref (never the working tree, so a release is judged by what is committed):

  changelog-candidates.py [--root DIR] <from-tag> <to-ref> <rounds>
      Emit a TSV of CHANGELOG candidates: one row per manifest row whose
      phase is `Round <r>` (or `Round <r> …`) for r in <rounds> (comma list,
      e.g. 5,6,7,8). Columns:
        id · round · kind · scope (manifest) · prs (BUILD_INDEX, keyed by
        ticket id — never by seq, which is not the manifest #) · landed
        (`yes` when docs/build/runs/<id>.md or docs/build/readouts/<id>.md
        exists at <to-ref>, else `no`; a gate row needs more, see
        below) · merged (the PRs with a
        `Merge pull request #N ` commit in <from-tag>..<to-ref>, else `-`)
        · live_verification (the BUILD_INDEX cell verbatim, or
        `unparsed(<n> cells)` when an unescaped in-cell pipe makes the row
        wider than its header).

  changelog-candidates.py --check [--root DIR] [--ref REF]
                          [--changelog FILE] <version>
      Validate the `## [<version>] — YYYY-MM-DD` section of CHANGELOG.md
      (read at REF, default HEAD; or from FILE when given): the header has
      that exact form; every bullet cites at least one ticket id; every
      cited id is a manifest row, is not a skeleton or superseded/dropped
      row, and passes the landed test at REF. A top-level bullet's citation
      covers its indented continuation lines and nested sub-bullets. Exit 0 ok, 1 violations,
      2 usage/IO. `scripts/check-changelog.sh` is the wrapper CI and the
      release runbook call.

A gate id (`GATE-…`) is landed only when it passed (DF-R8.25-1; operator
ruling 2026-12-08T21:56:46Z): a readout with a `Status:` line lands only at
PASSED (or SIGNED, an acceptance gate's signed state), so a PENDING gate never
lands even with a GATE DECISIONS row (act confirmations are decision rows of a
gate that is still PENDING); a gate whose readout has no `Status:` line (the
early readouts) or no readout lands only with a GATE DECISIONS row in
docs/build/LEDGER.md whose ticket cell is the gate id, whose kind is not
`pre-authorization`, and which records the word PASSED.

A HUMAN id (`HUMAN-…`) is landed only on a completed readout or a GATE
DECISIONS row (DF-R8.26-1, ADR-0512). As for a gate, a readout with a
`Status:` line decides: its first word must be DONE or DECLINED
(REQ-LH-006's rule; a Round-8-or-later row accepts nothing else, so PARTIAL,
PENDING and WITHHELD never land), or, for a row of an earlier round, also
PASSED, SIGNED, COMPLETE, NOT_NEEDED or SKIPPED-BY-OPERATOR (the resolved
states those readouts used; WITHHELD and NOT-PASSABLE never land). A HUMAN id whose
readout has no `Status:` line, or no readout, lands only with a GATE
DECISIONS row whose ticket cell is the id and whose kind is neither
`pre-authorization` nor `correction`. A readout's mere presence no longer
lands a HUMAN row: a WITHHELD checkpoint did not happen.

Readout `Status:` lines and GATE DECISIONS rows are read through
docs/build/tools/gate_status.py, the one reader the supplement guard and the
gap hunter share (CC1, ADR-0512); this tool states only which tokens it
accepts.

A ticket id is cited as a bare token of a manifest id's shape — the families
present in the manifest (`R8.5`, `R6.45q`, `S1.25`, `CAP7.1`, `REC.1`,
`DOC6.1`, `L4.5`, `GATE-G38`, `GATE-ACCEPT`, `HUMAN-H21`). An unknown token of
that shape is a violation, so prose must not use id-shaped tokens that are
not ids.
"""
import importlib.util
import os
import re
import subprocess
import sys

MANIFEST = "docs/tickets/00_MANIFEST.md"
INDEX = "docs/build/BUILD_INDEX.md"
LEDGER = "docs/build/LEDGER.md"
GATE_PASSED = {"PASSED", "SIGNED"}
HUMAN_LANDED8 = {"DONE", "DECLINED"}            # REQ-LH-006 (Round 8 on)
# earlier rounds' resolved readouts: signed, or disposed by the operator
# (the vocabulary those readouts' "ONLY line that may change" comment and
# their recorded states use); WITHHELD, NOT-PASSABLE, PENDING never land
HUMAN_LANDED_EARLY = HUMAN_LANDED8 | GATE_PASSED | {
    "COMPLETE", "NOT_NEEDED", "SKIPPED-BY-OPERATOR"}
HUMAN_ROUND8 = 8
PASSED_WORD = re.compile(r"(?<![A-Za-z])PASSED(?![A-Za-z])")
ROW = re.compile(r"^\| (\d+[a-z]?) \| `([^`]+)` \| ([^|]+?) \| ([^|]+?) \|(.*)\| ([^|]*?) \|\s*$")
HEADER_RE = r"^## \[{v}\] — \d{{4}}-\d{{2}}-\d{{2}}$"
DEAD_GATE = re.compile(r"superseded-by-split|\bdropped\b", re.I)




def _gate_status():
    """docs/build/tools/gate_status.py beside this checkout (by path, so it
    works under ``python3 -I`` and for any --root)."""
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs",
                     "build", "tools", "gate_status.py")
    spec = importlib.util.spec_from_file_location("gate_status", f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


GS = _gate_status()


def git(root, *args, check=True):
    r = subprocess.run(["git", "-C", root, *args], capture_output=True, text=True)
    if check and r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr.strip()[:300]}")
    return r


def show(root, ref, path):
    return git(root, "show", f"{ref}:{path}").stdout


def exists_at(root, ref, path):
    return git(root, "cat-file", "-e", f"{ref}:{path}", check=False).returncode == 0


def ticket_id(fname):
    base = fname[:-3] if fname.endswith(".md") else fname
    base = re.sub(r"^\d+[a-z]?_", "", base)
    return base.split("__", 1)[0]


def manifest_rows(text):
    rows = []
    for line in text.splitlines():
        m = ROW.match(line)
        if m:
            rows.append({"seq": m.group(1), "id": ticket_id(m.group(2)),
                         "phase": m.group(3).strip(), "kind": m.group(4).strip(),
                         "scope": m.group(5).strip(), "gate": m.group(6).strip()})
    return rows


def split_cells(line):
    cells = re.split(r"(?<!\\)\|", line.strip())
    return [c.strip() for c in cells[1:-1]]


def index_rows(text):
    header, out = None, {}
    for line in text.splitlines():
        if not line.startswith("| "):
            continue
        cells = split_cells(line)
        if cells and cells[0] == "seq":
            header = cells
            continue
        if header is None or not cells or set(cells[0]) <= set("-: "):
            continue
        tid = cells[1] if len(cells) > 1 else ""
        prs = re.findall(r"#(\d+)", cells[4]) if len(cells) > 4 else []
        if len(cells) == len(header):
            live = cells[9] if len(cells) > 9 else "-"
        else:
            live = f"unparsed({len(cells)} cells)"
        e = out.setdefault(tid, {"prs": [], "live": []})
        e["prs"] += [p for p in prs if p not in e["prs"]]
        e["live"].append(live)
    return out


_GATE_ROWS = {}


def decision_rows(root, ref):
    """The GATE DECISIONS rows at ref (gate_status), cached per ref."""
    key = (root, ref)
    if key not in _GATE_ROWS:
        text = show(root, ref, LEDGER) if exists_at(root, ref, LEDGER) else ""
        _GATE_ROWS[key] = GS.decision_rows(text) or []
    return _GATE_ROWS[key]


def gate_decision_ids(root, ref):
    """Gate ids with a passing GATE DECISIONS row at ref: the ticket cell is
    the id, the kind is not `pre-authorization` (permission in advance, not a
    decision), and the row records PASSED as a word (an early gate's first
    reading can be a PENDING disposition)."""
    return {r["id"] for r in decision_rows(root, ref)
            if r["kind"] != "pre-authorization" and PASSED_WORD.search(r["row"])}


def human_decision_ids(root, ref):
    """HUMAN ids with a GATE DECISIONS row at ref: the ticket cell is the id
    and the kind is neither `pre-authorization` nor `correction`."""
    return {r["id"] for r in decision_rows(root, ref)
            if r["kind"] not in ("pre-authorization", "correction")}


def readout_word(root, ref, rid):
    """(has readout, its first Status word or None) at ref."""
    ro = f"docs/build/readouts/{rid}.md"
    if not exists_at(root, ref, ro):
        return False, None
    return True, GS.status_word(GS.readout_status(show(root, ref, ro)))


def gate_state(root, ref, gid):
    """(passed, why) for a gate id at ref — see the module docstring."""
    has_ro, word = readout_word(root, ref, gid)
    if word:
        return (word in GATE_PASSED,
                f"readout Status {word}; the readout's Status must be PASSED")
    if gid in gate_decision_ids(root, ref):
        return True, "GATE DECISIONS row"
    return False, (("readout without a Status line" if has_ro else "no readout")
                   + " and no GATE DECISIONS row recording PASSED")


def human_state(root, ref, hid, rnd):
    """(landed, why) for a HUMAN id of round ``rnd`` (None: not a Round
    phase) at ref — see the module docstring (DF-R8.26-1)."""
    has_ro, word = readout_word(root, ref, hid)
    ok = HUMAN_LANDED8 if (rnd or 0) >= HUMAN_ROUND8 else HUMAN_LANDED_EARLY
    if word:  # a readout Status decides, as for a gate
        return (word in ok, f"readout Status {word}; a HUMAN readout lands at "
                + "/".join(sorted(ok)))
    if hid in human_decision_ids(root, ref):
        return True, "GATE DECISIONS row"
    return False, (("readout without a Status line" if has_ro else "no readout")
                   + " and no GATE DECISIONS row")


def row_round(row):
    m = re.match(r"Round (\d+)\b", (row or {}).get("phase", ""))
    return int(m.group(1)) if m else None


def landed(root, ref, tid, row=None):
    if tid.startswith("GATE-"):
        return gate_state(root, ref, tid)[0]
    if tid.startswith("HUMAN-"):
        return human_state(root, ref, tid, row_round(row))[0]
    return (exists_at(root, ref, f"docs/build/runs/{tid}.md")
            or exists_at(root, ref, f"docs/build/readouts/{tid}.md"))


def id_regex(ids):
    fams = sorted({re.match(r"[A-Z]+", i).group(0) for i in ids
                   if re.match(r"[A-Z]+\d*\.\d", i)}, key=len, reverse=True)
    dotted = "(?:" + "|".join(fams) + r")\d*\.\d+[a-z]?\d*" if fams else r"(?!x)x"
    return re.compile(r"(?<![\w.\-/#])(" + dotted
                      + r"|GATE-G\d+[a-z]?|GATE-ACCEPT|HUMAN-[A-Z]\d+[a-z]?)(?![\w\-]|\.\d)")


def candidates(root, from_tag, to_ref, rounds):
    want = {r.strip() for r in rounds.split(",") if r.strip()}
    rows = manifest_rows(show(root, to_ref, MANIFEST))
    idx = index_rows(show(root, to_ref, INDEX))
    merges = git(root, "log", "--merges", "--format=%s", f"{from_tag}..{to_ref}").stdout
    merged = set(re.findall(r"^Merge pull request #(\d+) ", merges, re.M))
    print("id\tround\tkind\tscope\tprs\tlanded\tmerged\tlive_verification")
    for r in rows:
        m = re.match(r"Round (\d+)\b", r["phase"])
        if not m or m.group(1) not in want:
            continue
        e = idx.get(r["id"], {"prs": [], "live": []})
        prs = ",".join("#" + p for p in e["prs"]) or "-"
        mg = ",".join("#" + p for p in e["prs"] if p in merged) or "-"
        live = " ; ".join(e["live"]) or "-"
        print("\t".join([r["id"], m.group(1), r["kind"], r["scope"].replace("\t", " "),
                         prs, "yes" if landed(root, to_ref, r["id"], r) else "no", mg, live]))
    return 0


def check(root, ref, changelog_file, version):
    rows = manifest_rows(show(root, ref, MANIFEST))
    by_id = {r["id"]: r for r in rows}
    text = (open(changelog_file, encoding="utf-8").read() if changelog_file
            else show(root, ref, "CHANGELOG.md"))
    lines = text.splitlines()
    hdr = re.compile(HEADER_RE.format(v=re.escape(version)))
    starts = [i for i, ln in enumerate(lines) if ln.startswith(f"## [{version}]")]
    bad = []
    if not starts:
        print(f"check-changelog: FAIL — no `## [{version}]` section", file=sys.stderr)
        return 1
    if len(starts) > 1:
        bad.append(f"{len(starts)} `## [{version}]` sections")
    s = starts[0]
    if not hdr.match(lines[s]):
        bad.append(f"line {s + 1}: header {lines[s]!r} is not `## [{version}] — YYYY-MM-DD`")
    e = next((i for i in range(s + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    rx = id_regex(by_id)
    cited, bullets = set(), 0
    for i in range(s + 1, e):
        ln = lines[i]
        ids = rx.findall(ln)
        cited.update(ids)
        if re.match(r"^[-*] ", ln):
            bullets += 1
            # a top-level bullet owns its indented continuation lines and
            # nested sub-bullets (a blank line ends it unless the next line
            # is still indented)
            j, text_ids = i + 1, list(ids)
            while j < e and not re.match(r"^([-*] |#)", lines[j]):
                if not lines[j].strip() and not (j + 1 < e and lines[j + 1][:1] in (" ", "\t")):
                    break
                text_ids += rx.findall(lines[j])
                j += 1
            if not text_ids:
                bad.append(f"line {i + 1}: bullet cites no ticket id: {ln.strip()[:80]}")
    for tid in sorted(cited):
        r = by_id.get(tid)
        if r is None:
            bad.append(f"{tid}: cited but not a manifest row")
        elif r["kind"] == "skeleton" or DEAD_GATE.search(r["gate"]):
            bad.append(f"{tid}: cited but the manifest row is {r['kind']} / {r['gate']}")
        elif tid.startswith("GATE-"):
            ok, why = gate_state(root, ref, tid)
            if not ok:
                bad.append(f"{tid}: cited but the gate has not passed at {ref} ({why})")
        elif tid.startswith("HUMAN-"):
            ok, why = human_state(root, ref, tid, row_round(r))
            if not ok:
                bad.append(f"{tid}: cited but the HUMAN row has not landed at {ref} ({why})")
        elif not landed(root, ref, tid):
            bad.append(f"{tid}: cited but not landed at {ref} (no runs/ or readouts/ record)")
    if bad:
        print(f"check-changelog: FAIL — [{version}] at {ref}:", file=sys.stderr)
        for b in bad:
            print("  " + b, file=sys.stderr)
        return 1
    print(f"check-changelog: OK — [{version}] {bullets} bullet(s), {len(cited)} cited "
          f"id(s), all manifest rows landed at {ref}")
    return 0


def main(argv):
    root, ref, cl, mode, pos = ".", "HEAD", None, "candidates", []
    it = iter(argv)
    for a in it:
        if a == "--root":
            root = next(it, None)
        elif a == "--ref":
            ref = next(it, None)
        elif a == "--changelog":
            cl = next(it, None)
        elif a == "--check":
            mode = "check"
        elif a in ("-h", "--help"):
            print(__doc__)
            return 0
        elif a.startswith("-"):
            print(f"changelog-candidates: unknown option {a}", file=sys.stderr)
            return 2
        else:
            pos.append(a)
    if None in (root, ref) or (mode == "check" and cl is None and "--changelog" in argv):
        print("changelog-candidates: an option is missing its value", file=sys.stderr)
        return 2
    try:
        if mode == "check":
            if len(pos) != 1:
                print("usage: changelog-candidates.py --check [--root DIR] [--ref REF] "
                      "[--changelog FILE] <version>", file=sys.stderr)
                return 2
            return check(root, ref, cl, pos[0])
        if len(pos) != 3:
            print("usage: changelog-candidates.py [--root DIR] <from-tag> <to-ref> <rounds>",
                  file=sys.stderr)
            return 2
        return candidates(root, *pos)
    except (RuntimeError, OSError) as e:
        print(f"changelog-candidates: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
