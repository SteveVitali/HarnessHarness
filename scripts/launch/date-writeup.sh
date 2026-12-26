#!/usr/bin/env bash
# date-writeup.sh — R8.28 (REQ-LC-230's alias hook → REQ-LE-107; Q-L69;
# split review SR-05; ADR-0486): the dating-only commit's recipe for the
# results write-up. HUMAN-H25's step uses it after the launch signature;
# R8.29's kit acceptance dry-runs it.
#
#   date-writeup.sh [--root DIR] YYYY-MM-DD           apply in the work tree
#   date-writeup.sh [--root DIR] --dry-run YYYY-MM-DD print the diff only
#   date-writeup.sh [--root DIR] --check YYYY-MM-DD [--base REV] [--rev REV]
#
# Apply renames docs/results/YYYY-MM-DD-first-results.md (the living
# draft) to docs/results/<date>-first-results.md with `git mv`, replaces
# its one dateline line, and rewrites every inbound link it finds in the
# tracked tree: Markdown inline and reference links, HTML href/src
# attributes and bare URLs whose target is the draft. Links are
# discovered, never listed here, because the launch kit is written after
# this row. Only living pages are rewritten: a file whose mode in the
# docs/README.md mode map is anything else (historical, frozen,
# append-only, generated, redirect), or that the map does not cover, keeps
# its link and the link is reported as kept. The map is read through
# scripts/docmap.py, its one parser (R9.5, DF-CAP8.1-6 item f; ADR-0513).
# Every change is staged, so a plain `git commit` records all of it;
# nothing is committed.
#
# --check compares --base (default HEAD) with --rev, a commit, or without
# --rev with the work tree (staged, unstaged and untracked files), and
# fails unless the difference is exactly the rename, the dateline line
# and inbound-link lines whose only change is the file name, and no
# living inbound link still names the draft. On the dating commit run
# `--check DATE --base HEAD~1 --rev HEAD`; a work-tree check against any
# base but HEAD refuses while the tree has uncommitted changes, so an
# incomplete commit cannot pass on the strength of unstaged edits.
#
# Exit 0 done/clean, 1 check failure, 2 usage or refusal. Stdlib only.
set -euo pipefail
HH_DOCMAP="$(cd "$(dirname "$0")/.." && pwd)/docmap.py" exec python3 -I - "$@" <<'PY'
import argparse
import datetime
import difflib
import importlib.util
import os
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath

DIR = "docs/results"
DRAFT_NAME = "YYYY-MM-DD-first-results.md"
DRAFT = "%s/%s" % (DIR, DRAFT_NAME)
DRAFT_LINE = ("*Dateline: not yet dated. This is a living draft until the "
              "launch signature; it takes that date and is historical from "
              "then on.*")
DATED_LINE = ("*Dateline: %s, the date of the launch signature. This page is "
              "historical from that date: corrections are dated addenda at "
              "the end.*")
DATELINE = re.compile(r"^\*Dateline: .*\*$")
# never rewritten: every file the mode map in docs/README.md does not mark
# `living` (scripts/docmap.py reads the map; this recipe keeps no copy of
# its classes); a link there is reported, not changed
_spec = importlib.util.spec_from_file_location("docmap", os.environ["HH_DOCMAP"])
docmap = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(docmap)
MODES = {}  # the root's mode map, loaded by main()
NAME = re.escape(DRAFT_NAME)
TARGET = (r"[^\s()<>\"'\]]*%s(?:#[\w.-]*)?" % NAME)
LINK = re.compile(
    r"(?P<pre>\]\(\s*<?)(?P<t>%s)" % TARGET              # [x](target), (<t>)
    + r"|(?P<pre2>^\s*\[[^\]]+\]:\s*<?)(?P<t2>%s)" % TARGET  # [x]: target
    + r"|(?P<pre3>(?:href|src)=\")(?P<t3>%s)" % TARGET     # href="target"
    + r"|(?P<t4>https?://%s)" % TARGET)                    # bare URL
DATE = re.compile(r"^(20\d\d)-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$")


class Refusal(Exception):
    pass


def git(root, *args, check=True):
    cp = subprocess.run(["git", "-C", str(root)] + list(args),
                        capture_output=True, text=True)
    if check and cp.returncode:
        raise Refusal("git %s: %s" % (" ".join(args), cp.stderr.strip()))
    return cp.stdout


def protected(rel):
    return docmap.mode_of(MODES, rel) != "living"


def resolves(rel, target):
    """A link target in file ``rel`` names the draft."""
    path = target.split("#", 1)[0]
    if re.match(r"https?://", path):
        return path.endswith("/" + DRAFT)
    if path.startswith("/"):
        return path.lstrip("/") == DRAFT
    parts = []
    for p in (PurePosixPath(rel).parent / path).parts:
        if p == "..":
            if not parts:
                return False
            parts.pop()
        elif p != ".":
            parts.append(p)
    return "/".join(parts) == DRAFT


def rewrite(rel, line, dated_name):
    """(new line, number of links rewritten) for one line of ``rel``."""
    n = 0

    def sub(m):
        nonlocal n
        for g in ("t", "t2", "t3", "t4"):
            t = m.group(g)
            if t is None:
                continue
            if not resolves(rel, t):
                return m.group(0)
            n += 1
            start = m.start(g) - m.start(0)
            whole = m.group(0)
            return whole[:start] + t.replace(DRAFT_NAME, dated_name, 1)
        return m.group(0)
    return LINK.sub(sub, line), n


def mentions(root, rev=None):
    """The text files that name the draft's file name — the candidates
    for an inbound link: in the work tree (tracked or untracked, not
    ignored) when ``rev`` is None, else in commit ``rev``."""
    if rev is None:
        out = git(root, "grep", "-l", "-z", "-I", "--untracked", "-F",
                  DRAFT_NAME, check=False)
        return [r for r in out.split("\0") if r]
    out = git(root, "grep", "-l", "-z", "-I", "-F", DRAFT_NAME, rev, "--",
              check=False)
    return [r.split(":", 1)[1] for r in out.split("\0") if ":" in r]


def read(root, names, rev=None):
    """{rel: text} of ``names`` in the work tree (``rev`` None) or at
    ``rev``; a path absent there, or not UTF-8 text, is left out."""
    out = {}
    for rel in names:
        if rev is None:
            p = Path(root) / rel
            if not p.is_file():
                continue
            data = p.read_bytes()
        else:
            cp = subprocess.run(["git", "-C", str(root), "show",
                                 "%s:%s" % (rev, rel)], capture_output=True)
            if cp.returncode:
                continue
            data = cp.stdout
        try:
            out[rel] = data.decode("utf-8")
        except UnicodeDecodeError:
            continue
    return out


def plan(files, date):
    """{rel: new text} and the kept (protected) link lines, for a tree
    whose draft is ``files[DRAFT]``."""
    dated_name = "%s-first-results.md" % date
    changes, kept = {}, []
    for rel, text in sorted(files.items()):
        if DRAFT_NAME not in text:
            continue
        lines = text.split("\n")
        hit = False
        for i, ln in enumerate(lines):
            new, n = rewrite(rel, ln, dated_name)
            if not n:
                continue
            if protected(rel):
                kept.append("%s:%d" % (rel, i + 1))
                continue
            lines[i], hit = new, True
        if hit:
            changes[rel] = "\n".join(lines)
    draft = changes.get(DRAFT, files[DRAFT]).split("\n")
    marks = [i for i, ln in enumerate(draft) if DATELINE.match(ln)]
    if len(marks) != 1 or draft[marks[0]] != DRAFT_LINE:
        raise Refusal("the draft needs exactly one undated dateline line "
                      "(%d dateline line(s) found)" % len(marks))
    draft[marks[0]] = DATED_LINE % date
    changes.pop(DRAFT, None)
    return "\n".join(draft), changes, kept


def check_date(date):
    try:
        ok = bool(DATE.match(date)) and bool(datetime.date.fromisoformat(date))
    except ValueError:
        ok = False
    if not ok:
        raise Refusal("not a YYYY-MM-DD date: %r" % date)


def apply(root, date, dry):
    files = read(root, set(mentions(root)) | {DRAFT})
    dated = "%s/%s-first-results.md" % (DIR, date)
    if DRAFT not in files:
        raise Refusal("no draft at %s (already dated?)" % DRAFT)
    if (Path(root) / dated).exists():
        raise Refusal("%s already exists" % dated)
    body, changes, kept = plan(files, date)
    if dry:
        sys.stdout.write("rename %s → %s\n" % (DRAFT, dated))
        for rel, old, new in [(DRAFT, files[DRAFT], body)] + [
                (r, files[r], t) for r, t in sorted(changes.items())]:
            to = dated if rel == DRAFT else rel
            sys.stdout.writelines(difflib.unified_diff(
                old.splitlines(True), new.splitlines(True),
                "a/" + rel, "b/" + to, n=0))
    else:
        git(root, "mv", DRAFT, dated)
        (Path(root) / dated).write_text(body, encoding="utf-8")
        for rel, text in changes.items():
            (Path(root) / rel).write_text(text, encoding="utf-8")
        git(root, "add", "--", dated, *sorted(changes))
    for k in kept:
        print("date-writeup: kept (protected record) %s" % k)
    print("date-writeup: %s %s → %s; dateline set; %d inbound-link file(s)"
          " rewritten: %s" % ("would rename" if dry else "renamed", DRAFT,
                              dated, len(changes),
                              ", ".join(sorted(changes)) or "none"))
    return 0


def check(root, date, base, rev=None):
    dated = "%s/%s-first-results.md" % (DIR, date)
    dated_name = "%s-first-results.md" % date
    if rev is None:
        dirty = git(root, "status", "--porcelain", "-z").strip("\0")
        same = (git(root, "rev-parse", base + "^{commit}").strip()
                == git(root, "rev-parse", "HEAD").strip())
        if dirty and not same:
            raise Refusal("the work tree has uncommitted changes; check the "
                          "commit with --rev HEAD, or the work tree against "
                          "--base HEAD")
        changed = set(filter(None, git(root, "diff", "--name-only", "-z",
                                       "--no-renames", base).split("\0")))
        changed |= set(filter(None, git(root, "ls-files", "-z", "--others",
                                        "--exclude-standard").split("\0")))
    else:
        changed = set(filter(None, git(root, "diff", "--name-only", "-z",
                                       "--no-renames", base, rev
                                       ).split("\0")))
    old = read(root, changed | {DRAFT}, base)
    new = read(root, changed | set(mentions(root, rev)), rev)
    if DRAFT not in old:
        raise Refusal("%s has no draft at %s" % (base, DRAFT))
    bad = []
    for rel in sorted(changed | {DRAFT}):
        a, b = old.get(rel), new.get(rel)
        if a is None and b is None and rel != DRAFT:
            bad.append("%s: changed, and not a text file" % rel)
            continue
        if a == b:
            continue
        if rel == DRAFT and b is None:
            continue  # the rename's source, compared below
        if rel == dated and a is None:
            a = old[DRAFT]
        elif a is None or b is None:
            bad.append("%s: %s" % (rel, "added" if a is None else "deleted"))
            continue
        if protected(rel):
            bad.append("%s: a protected record changed" % rel)
            continue
        al, bl = a.split("\n"), b.split("\n")
        if len(al) != len(bl):
            bad.append("%s: line count %d → %d" % (rel, len(al), len(bl)))
            continue
        for i, (x, y) in enumerate(zip(al, bl)):
            if x == y:
                continue
            if rel == dated and x == DRAFT_LINE and y == DATED_LINE % date:
                continue
            want, n = rewrite(rel, x, dated_name)
            if not (n and y == want):
                bad.append("%s:%d: not a dating change" % (rel, i + 1))
    if DRAFT in new:
        bad.append("%s: the draft is still present" % DRAFT)
    if dated not in new:
        bad.append("%s: the dated write-up is missing" % dated)
    elif DATED_LINE % date not in new[dated].split("\n"):
        bad.append("%s: the dateline is not set" % dated)
    for rel, text in sorted(new.items()):
        if DRAFT_NAME in text and not protected(rel):
            for i, ln in enumerate(text.split("\n")):
                if rewrite(rel, ln, dated_name)[1]:
                    bad.append("%s:%d: an inbound link still names the "
                               "draft" % (rel, i + 1))
    for b in bad:
        print("date-writeup: FAIL — %s" % b)
    if bad:
        return 1
    print("date-writeup: OK — from %s to %s the change is the rename to %s,"
          " the dateline and inbound-link lines only"
          % (base, rev or "the work tree", dated))
    return 0


def main(argv):
    ap = argparse.ArgumentParser(prog="date-writeup.sh")
    ap.add_argument("--root", default=None)
    m = ap.add_mutually_exclusive_group()
    m.add_argument("--dry-run", action="store_true")
    m.add_argument("--check", action="store_true")
    ap.add_argument("--base", default="HEAD")
    ap.add_argument("--rev", default=None)
    ap.add_argument("date")
    a = ap.parse_args(argv)
    try:
        check_date(a.date)
        root = a.root or git(".", "rev-parse", "--show-toplevel").strip()
        # the map of the tree being changed: --rev's commit, else the work
        # tree; no map protects every file (fail closed)
        text = read(root, {docmap.README}, a.rev if a.check else None)
        MODES.update(docmap.mode_map(text.get(docmap.README, "")))
        if a.check:
            return check(root, a.date, a.base, a.rev)
        return apply(root, a.date, a.dry_run)
    except Refusal as e:
        print("date-writeup: REFUSED — %s" % e, file=sys.stderr)
        return 2


sys.exit(main(sys.argv[1:]))
PY
