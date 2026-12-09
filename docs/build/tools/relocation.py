#!/usr/bin/env python3
"""relocation.py — the one stdlib resolver for `hh-docs-relocation/1`
(R8.6 / DOC8.a: REQ-LC-104, REQ-LC-105, REQ-LC-008; ADR-0460).

`docs/program/relocations.jsonl` is the single, append-only record of docs
file moves: one JSON object per line with exactly the fields
`schema, from, to, sha256, bytes, mode, moved, record, permalink_commit`.
Every Python consumer resolves a logical repository path through this
module (CC1): `supplement_guard.py` `Guard.path()`,
`check_round6_coverage.py` `P`, both guard fixture runners
(`copy-moved`), `scripts/gen-redirect-stubs.py` and
`scripts/check-relocations.sh`. Register values and digest keys stay
logical; only the physical read moves. An absent map is an empty map; a
malformed one raises `RelocationError` (the guard's `relocation-map` code).

It reuses the canonical-path and duplicate-key helpers of
`hh-site-publication-relocations/1` (scripts/site/hhsite/
publication_relocations.py) instead of a second implementation (CC1,
SR-20). That schema covers hash-bound views of publication pins; this one
covers docs file moves — distinct concerns, shared helpers.

CLI (stdlib only):
  relocation.py check ROOT                 validate the map; print the entry count
  relocation.py resolve ROOT REL           print REL's physical path
  relocation.py copy-moved SRC DEST        copy the map and every moved file
                                           (`to`) from SRC into DEST (fixtures)
  relocation.py census ROOT [--spec-table SPEC] [--rev COMMIT] [--json OUT]
                    [--to-prefix PREFIX]   per-file before/after relative-link
                                           census of the frozen/historical moves;
                                           --to-prefix keeps the map entries whose
                                           `to` starts with PREFIX, a directory
                                           ending in `/` (one move set, e.g.
                                           R8.30's docs/program/launch/); not
                                           with --spec-table
Exit: 0 ok · 1 malformed map / failed census input · 2 usage.
"""
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys

_REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                     "..", "..", ".."))
sys.path.insert(0, os.path.join(_REPO, "scripts", "site"))
from hhsite.publication_relocations import (  # noqa: E402  (CC1 helper reuse)
    is_canonical_relpath, reject_duplicate_fields, sha256_hex)
sys.path.pop(0)

SCHEMA = "hh-docs-relocation/1"
MAP = "docs/program/relocations.jsonl"
FIELDS = ("schema", "from", "to", "sha256", "bytes", "mode", "moved", "record",
          "permalink_commit")
MODES = ("frozen", "historical", "living")
BYTE_MODES = ("frozen", "historical")      # [moved] checks sha256 + bytes only here
MARKER = "hh-redirect/1"
SHA = re.compile(r"^[0-9a-f]{64}$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ADR = re.compile(r"^ADR-\d{4}$")
COMMIT = re.compile(r"^[0-9a-f]{7,40}$")


class RelocationError(ValueError):
    """A malformed relocation map (guard code `relocation-map`)."""


def _need(cond, lineno, msg):
    if not cond:
        raise RelocationError(f"{MAP}:{lineno}: {msg}")


def parse(raw):
    """Parse map bytes into entries; reject anything off-schema."""
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as e:
        raise RelocationError(f"{MAP}: not UTF-8 ({e.reason})") from e
    _need(text == "" or text.endswith("\n"), 0, "last line lacks its newline")
    entries, froms, tos = [], {}, {}
    for n, line in enumerate(text.splitlines(), 1):
        try:
            e = json.loads(line, object_pairs_hook=reject_duplicate_fields)
        except ValueError as err:       # JSONDecodeError and duplicate fields
            raise RelocationError(f"{MAP}:{n}: invalid JSON line: {err}") from err
        _need(isinstance(e, dict) and tuple(sorted(e)) == tuple(sorted(FIELDS)), n,
              f"fields must be exactly {', '.join(FIELDS)}")
        _need(e["schema"] == SCHEMA, n, f"schema {e['schema']!r} != {SCHEMA!r}")
        for k in ("from", "to"):
            _need(is_canonical_relpath(e[k]) and e[k].startswith("docs/"), n,
                  f"{k} {e[k]!r} is not a canonical docs/ path")
        _need(e["from"] != e["to"], n, "from == to")
        _need(e["from"] not in froms, n,
              f"duplicate from {e['from']!r} (line {froms.get(e['from'])})")
        _need(e["to"] not in tos, n, f"duplicate to {e['to']!r} (line {tos.get(e['to'])})")
        _need(isinstance(e["sha256"], str) and SHA.match(e["sha256"]), n, "sha256 not 64 hex")
        _need(type(e["bytes"]) is int and e["bytes"] >= 0, n, "bytes not a non-negative int")
        _need(e["mode"] in MODES, n, f"mode {e['mode']!r} not in {MODES}")
        _need(isinstance(e["moved"], str) and DATE.match(e["moved"]), n, "moved not YYYY-MM-DD")
        _need(isinstance(e["record"], str) and ADR.match(e["record"]), n, "record not ADR-NNNN")
        _need(isinstance(e["permalink_commit"], str) and COMMIT.match(e["permalink_commit"]),
              n, "permalink_commit not a hex commit id")
        froms[e["from"]], tos[e["to"]] = n, n
        entries.append(e)
    for e in entries:      # one hop only: a target is never itself relocated
        _need(e["to"] not in froms, tos[e["to"]], f"to {e['to']!r} is also a from (chain)")
    return entries


def load(root):
    """Entries of ROOT's map; [] when the map is absent."""
    p = os.path.join(root, MAP)
    if not os.path.exists(p):
        return []
    try:
        with open(p, "rb") as f:
            raw = f.read()
    except OSError as e:
        raise RelocationError(f"{MAP}: unreadable ({e.strerror})") from e
    return parse(raw)


class Resolver:
    """Logical → physical path mapping for one tree; loads the map once."""

    def __init__(self, root):
        self.root = root
        self.entries = load(root)
        self.table = {e["from"]: e["to"] for e in self.entries}

    def resolve(self, rel):
        return self.table.get(posixpath.normpath(rel) if rel else rel, rel)

    def path(self, rel):
        return os.path.join(self.root, self.resolve(rel))


def resolve(root, rel):
    return Resolver(root).resolve(rel)


def copy_moved(src, dest):
    """Fixture runners: copy the map and every moved file into DEST."""
    entries = load(src)
    for rel in ([MAP] if os.path.exists(os.path.join(src, MAP)) else []) + \
            [e["to"] for e in entries]:
        out = os.path.join(dest, rel)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        shutil.copyfile(os.path.join(src, rel), out)
    return len(entries)


# ---------------- Markdown links (one extractor: census + [living]) ----------------

_FENCE = re.compile(r"^\s{0,3}(```|~~~)")
_CODE_SPAN = re.compile(r"(`+)(?:(?!\1).)+?\1")
_INLINE = re.compile(r"\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
# A reference definition counts only when path-like (`/` or `.` or `#` in it);
# footnotes (`[^1]: …`) never do.
_REFDEF = re.compile(r"^\s{0,3}\[(?!\^)[^\]]+\]:\s*<?([^\s>]*[/.#][^\s>]*)>?")


def md_links(text):
    """(line, target) for inline links and reference definitions outside
    fenced code and inline code spans. Targets are raw (anchor and query
    kept)."""
    out, fence = [], None
    for n, line in enumerate(text.splitlines(), 1):
        m = _FENCE.match(line)
        if m:
            fence = None if fence == m.group(1) else (fence or m.group(1))
            continue
        if fence:
            continue
        out += [(n, t) for t in _INLINE.findall(_CODE_SPAN.sub("", line))]
        m = _REFDEF.match(line)
        if m:
            out.append((n, m.group(1)))
    return out


def link_path(src_rel, target):
    """Repository path a relative link from SRC_REL points at, or None for
    external, anchor-only and mail links. `/x` is repository-root relative
    (GitHub semantics)."""
    t = target.split("#", 1)[0].split("?", 1)[0]
    if not t or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", t):
        return None
    if t.startswith("/"):
        return posixpath.normpath(t.lstrip("/"))
    return posixpath.normpath(posixpath.join(posixpath.dirname(src_rel), t))


# ---------------- census (REQ-LC-010 / REQ-LC-121; Q-L12) ----------------

_SPEC_ROW = re.compile(r"^\| `(docs/[^`]+\.md)` \| `(docs/program/[^`]+\.md)` \| [^|]+ \| "
                       r"(frozen|historical)\b")


def spec_pairs(spec_text):
    """The frozen/historical rows of the launch spec's §4.2 move table."""
    seen, pairs = set(), []
    for line in spec_text.splitlines():
        m = _SPEC_ROW.match(line)
        if m and m.group(1) not in seen:
            seen.add(m.group(1))
            pairs.append((m.group(1), m.group(2), m.group(3)))
    return pairs


def _tree(root, rev):
    if rev:
        out = subprocess.run(["git", "-C", root, "ls-tree", "-r", "--name-only", rev],
                             check=True, capture_output=True, text=True).stdout
    else:
        out = subprocess.run(["git", "-C", root, "ls-files"], check=True,
                             capture_output=True, text=True).stdout
    files = set(out.splitlines())
    dirs = set()
    for f in files:                       # every ancestor directory of a tracked file
        d = posixpath.dirname(f)
        while d and d not in dirs:
            dirs.add(d)
            d = posixpath.dirname(d)
    return files, dirs


def _read(root, rev, rel):
    if rev:
        return subprocess.run(["git", "-C", root, "show", f"{rev}:{rel}"], check=True,
                              capture_output=True).stdout
    with open(os.path.join(root, rel), "rb") as f:
        return f.read()


def census(root, pairs, rev=None):
    """Per moved file: relative links, how many still resolve correctly at
    the new path, how many break, how many silently land elsewhere. The
    post-move tree holds every tracked path, a stub at each `from` and the
    moved file at each `to` (note 51 F2's method)."""
    files, dirs = _tree(root, rev)
    move = {f: t for f, t, _ in pairs}
    here = Resolver(root)       # without --rev, a moved record is read at its new path
    post_files = files | set(move.values())
    post_dirs = dirs | {posixpath.dirname(t) for t in move.values()} | \
        {posixpath.dirname(posixpath.dirname(t)) for t in move.values()}
    exists = lambda p: p in post_files or p in post_dirs or p == "."  # noqa: E731
    rows = []
    for frm, to, mode in pairs:
        raw = _read(root, rev, frm if rev else here.resolve(frm))
        links = []
        for n, target in md_links(raw.decode("utf-8")):
            old = link_path(frm, target)
            if old is None:
                continue
            new = link_path(to, target)
            intended = {old, move.get(old, old)}
            cls = "ok" if exists(new) and new in intended else \
                ("broken" if not exists(new) else "wrong-target")
            links.append({"line": n, "target": target, "old": old, "new": new,
                          "class": cls})
        rows.append({"from": frm, "to": to, "mode": mode, "sha256": sha256_hex(raw),
                     "bytes": len(raw), "relative_links": len(links),
                     "resolve": sum(x["class"] == "ok" for x in links),
                     "broken": sum(x["class"] == "broken" for x in links),
                     "wrong_target": sum(x["class"] == "wrong-target" for x in links),
                     "links": links})
    tot = {k: sum(r[k] for r in rows) for k in ("relative_links", "resolve", "broken",
                                                 "wrong_target")}
    tot["distinct_missing_targets"] = len({x["new"] for r in rows for x in r["links"]
                                           if x["class"] == "broken"})
    return {"schema": "hh-docs-relocation-census/1", "tree": rev or "working-tree",
            "files": len(rows), "totals": tot, "census": rows}


def main(argv):
    if len(argv) < 3:
        print(__doc__.split("CLI (stdlib only):", 1)[1].split("Exit:", 1)[0], file=sys.stderr)
        return 2
    cmd, root = argv[1], argv[2]
    try:
        if cmd == "check" and len(argv) == 3:
            print(f"relocation: OK — {len(load(root))} entr(y/ies) in {MAP}")
        elif cmd == "resolve" and len(argv) == 4:
            print(Resolver(root).resolve(argv[3]))
        elif cmd == "copy-moved" and len(argv) == 4:
            copy_moved(root, argv[3])
        elif cmd == "census":
            opts = dict(zip(argv[3::2], argv[4::2]))
            if set(opts) - {"--spec-table", "--rev", "--json", "--to-prefix"} \
                    or len(argv) % 2 == 0 or {"--spec-table", "--to-prefix"} <= set(opts) \
                    or not opts.get("--to-prefix", "/").endswith("/"):
                return main(argv[:2])
            rev = opts.get("--rev")
            if "--spec-table" in opts:
                spec = Resolver(root).resolve(opts["--spec-table"])
                pairs = spec_pairs(_read(root, None, spec).decode("utf-8"))
            else:
                pairs = [(e["from"], e["to"], e["mode"]) for e in load(root)
                         if e["mode"] in BYTE_MODES
                         and e["to"].startswith(opts.get("--to-prefix", ""))]
            if not pairs:
                print("relocation census: no frozen/historical move pairs", file=sys.stderr)
                return 1
            res = census(root, pairs, rev)
            for r in res["census"]:
                print(f"  {r['from']} → {r['to']}: {r['relative_links']} links, "
                      f"{r['resolve']} resolve, {r['broken']} broken, "
                      f"{r['wrong_target']} wrong-target")
            t = res["totals"]
            print(f"relocation census [{res['tree']}]: {res['files']} files, "
                  f"{t['relative_links']} relative links, {t['resolve']} resolve, "
                  f"{t['broken']} broken, {t['wrong_target']} wrong-target")
            if "--json" in opts:
                with open(opts["--json"], "w", encoding="utf-8") as f:
                    json.dump(res, f, indent=1, sort_keys=True, ensure_ascii=False)
                    f.write("\n")
        else:
            return main(argv[:2])
    except RelocationError as e:
        print(f"relocation-map: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
