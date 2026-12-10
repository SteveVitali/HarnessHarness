#!/usr/bin/env python3
"""docmap.py — the documentation mode map (`docs/README.md`) as data, and the
two checks built on it (R8.31 / DOCS-7: launch spec §4.3 REQ-LC-232, alias
REQ-LC-023; §7.10 REQ-LH-030; note 52 §D8; ADR-0488). Stdlib only. Code is
read from this file's directory, data from ROOT, so the self-tests drive it
over seeded fixture repositories.

The map: a row of an `| Entry | Mode | … |` table whose entry cell links a
path. A mode cell is one mode the `| Mode | Meaning | … |` table documents,
or a scheduled transition `<mode>, then <mode>` (both documented; the first
is the current mode). Markdown links are read with the one extractor in
docs/build/tools/relocation.py (CC1).

CLI:
  docmap.py mode-map ROOT [LABEL]
      [vocabulary] every entry row's mode cell is a documented mode or a
                   transition between two
      [resolve]    every path an entry links exists
      [complete]   every tracked human-facing Markdown file maps to a row: a
                   row links it or an ancestor directory, or it is a redirect
                   stub (a `from` of docs/program/relocations.jsonl). Test
                   inputs (crates/<c>/tests|fixtures/, scripts/ci/fixtures/)
                   are not human-facing.
      [required]   REQ-LC-232: each reader page (the claims register's readme,
                   reader and write_up surfaces, never restated: CC10) has its
                   own row; docs/assets/ is living and docs/assets/generated/
                   generated.
  docmap.py frozen-refs ROOT DETECTOR_JSON [--json OUT]
      Compares a refresh-repo-docs detector report
      (check-repo-docs-freshness.sh) with the frozen-note classification:
      (a) the launch spec's Appendix H table, (b) the R8.6 relocation link
      census and (c) the R8.30 launch-set census (broken links). A hit in a
      living file fails. A hit outside (a)–(c) fails unless
      scripts/ci/doc-refs.allow dispositions it, and that list may only name
      append-only, historical or generated files and test inputs; a stale
      allow line fails.
Exit: 0 green · 1 a leg failed (an unreadable classification set or mode
map included) · 2 usage, an unreadable detector report or no detector.
"""
import fnmatch
import importlib.util
import json
import os
import posixpath
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
README = "docs/README.md"
REGISTER = "scripts/claims/register.json"
ALLOW = "scripts/ci/doc-refs.allow"
SPEC = "docs/launch-spec.md"           # logical path; resolved through the map
CENSUSES = ("docs/build/reports/2026-12-01-r8.6-relocation-link-census.json",
            "docs/build/reports/2026-12-09-r8.30-launch-link-census.json")
CENSUS_SCHEMA = "hh-docs-relocation-census/1"
READER_SURFACES = ("readme", "reader", "write_up")
TEST_INPUT = re.compile(r"^(crates/[^/]+/(tests|fixtures)/|scripts/ci/fixtures/)")
# REQ-LC-232's named entries beyond the reader pages: path → required mode
REQUIRED_MODES = {"docs/assets/": "living", "docs/assets/generated/": "generated"}
DISPOSABLE = ("append-only", "historical", "generated", "test-input")


def _relocation():
    path = os.path.join(HERE, "..", "docs", "build", "tools", "relocation.py")
    spec = importlib.util.spec_from_file_location("relocation", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


R = _relocation()


def _cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def tables(text):
    """(header cells, [(line number, cells)]) for each pipe table."""
    out, head, body = [], None, []
    lines = text.splitlines()
    for n, line in enumerate(lines, 1):
        if line.startswith("|"):
            if head is None:
                head, body = _cells(line), []
            elif not re.fullmatch(r"\|[\s|:-]+", line.strip()):
                body.append((n, _cells(line)))
            continue
        if head is not None:
            out.append((head, body))
            head = None
    if head is not None:
        out.append((head, body))
    return out


def vocabulary(text):
    """The modes the `| Mode | Meaning |` table documents."""
    vocab = []
    for head, body in tables(text):
        if head[:2] == ["Mode", "Meaning"]:
            vocab += [c[0] for _, c in body if c and re.fullmatch(r"[a-z-]+", c[0])]
    return vocab


def parse_mode(cell, vocab):
    """The current mode of a mode cell, or None when the cell is outside the
    vocabulary: `<mode>` or `<mode>, then <mode>`."""
    parts = cell.split(", then ")
    if len(parts) in (1, 2) and all(p in vocab for p in parts) and \
            (len(parts) == 1 or parts[0] != parts[1]):
        return parts[0]
    return None


def rows(text):
    """(line, entry cell, mode cell) of each `| Entry | Mode |` table row."""
    return [(n, c[0], c[1]) for head, body in tables(text)
            if head[:2] == ["Entry", "Mode"] for n, c in body if len(c) >= 2]


def entry_paths(cell):
    """Repository paths an entry cell links (a trailing `/` kept for a
    directory link)."""
    out = []
    for _, t in R.md_links(cell):
        p = R.link_path(README, t)
        if p:
            out.append(p + ("/" if t.split("#", 1)[0].endswith("/") else ""))
    return out


def mode_map(text, vocab=None):
    """{linked path or directory/: current mode} for rows with a valid mode."""
    vocab = vocabulary(text) if vocab is None else vocab
    out = {}
    for _, entry, cell in rows(text):
        mode = parse_mode(cell, vocab)
        if mode:
            for p in entry_paths(entry):
                out[p] = mode
    return out


def mode_of(modes, rel):
    """The mode of the longest entry covering REL, or None."""
    hits = [k for k in modes if rel == k or (k.endswith("/") and rel.startswith(k))]
    return modes[max(hits, key=len)] if hits else None


def _read(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8", errors="replace") as f:
        return f.read()


def _tracked(root):
    r = subprocess.run(["git", "-C", root, "ls-files"], capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"docmap: {root} is not a git work tree")
    return r.stdout.splitlines()


class Report:
    def __init__(self, tool, legs):
        self.tool, self.legs, self.fails = tool, legs, {}

    def fail(self, leg, msg):
        self.fails.setdefault(leg, []).append(msg)
        print(f"{self.tool}: FAIL [{leg}] — {msg}", file=sys.stderr)

    def finish(self, tail):
        for leg in self.legs:
            if leg not in self.fails:
                print(f"{self.tool}: ok   [{leg}]")
        if self.fails:
            print(f"{self.tool}: {sum(map(len, self.fails.values()))} failure(s) in "
                  f"{len(self.fails)} leg(s)", file=sys.stderr)
            return 1
        print(f"{self.tool}: OK — {tail}")
        return 0


# ---------------- mode-map (REQ-LC-232) ----------------

def check_mode_map(root, label):
    rep = Report("check-mode-map", ["vocabulary", "resolve", "complete", "required"])
    try:
        text = _read(root, README)
    except OSError:
        print(f"check-mode-map: {README} is missing under {root}", file=sys.stderr)
        return 2
    vocab = vocabulary(text)
    if not vocab:
        rep.fail("vocabulary", f"{README} has no `| Mode | Meaning |` table")
    entries = rows(text)
    for n, entry, cell in entries:
        if parse_mode(cell, vocab) is None:
            rep.fail("vocabulary", f"{README}:{n} mode {cell!r} is not one of "
                                   f"{', '.join(vocab)} or a `<mode>, then <mode>` transition")
        for p in entry_paths(entry):
            if not os.path.exists(os.path.join(root, p.rstrip("/"))):
                rep.fail("resolve", f"{README}:{n} links {p}, which does not exist")
    modes = mode_map(text, vocab)
    stubs = {e["from"] for e in R.load(root)}
    tracked = _tracked(root)
    human = [r for r in tracked if r.endswith(".md") and not TEST_INPUT.match(r)]
    for rel in human:
        if rel not in stubs and mode_of(modes, rel) is None:
            rep.fail("complete", f"{rel} is not covered by a {README} row (add a row "
                                 "for it or its directory, with a mode)")
    if stubs and not any(c == "redirect" for _, _, c in entries):
        rep.fail("complete", f"redirect stubs exist but {README} has no `redirect` row")
    try:
        surfaces = json.loads(_read(root, REGISTER))["surfaces"]
    except (OSError, ValueError, KeyError) as e:
        rep.fail("required", f"{REGISTER} surfaces unreadable ({e})")
        surfaces = {}
    reader = sorted({r for s in READER_SURFACES for g in surfaces.get(s, [])
                     for r in tracked if fnmatch.fnmatchcase(r, g)})
    if surfaces and not reader:
        rep.fail("required", "the register's reader surfaces match no tracked file")
    for rel in reader:
        if rel not in modes:
            rep.fail("required", f"reader page {rel} has no row of its own in {README}")
    for rel, want in REQUIRED_MODES.items():
        if modes.get(rel) != want:
            rep.fail("required", f"{rel} must be a `{want}` row in {README} "
                                 f"(found {modes.get(rel) or 'no row'})")
    return rep.finish(f"{len(entries)} rows, {len(human)} human-facing Markdown files "
                      f"mapped, {len(reader)} reader pages [{label}]")


# ---------------- frozen-refs (REQ-LH-030) ----------------

def norm_ref(t):
    """A link target as the detector reports it: no fragment, no angle
    brackets, no title."""
    t = t.split("#", 1)[0].strip()
    t = t[1:] if t.startswith("<") else t
    t = t[:-1] if t.endswith(">") else t
    return t.split()[0] if t.split() else t


def appendix_h(root):
    """(a): {(note, reference)} of the launch spec's Appendix H table."""
    text = _read(root, R.resolve(root, SPEC))
    _, _, sec = text.partition("\n## Appendix H")
    out = set()
    for line in sec.splitlines():
        if line.startswith("## ") and out:
            break
        m = re.match(r"^\| \d+ \| `([^`]+)` \| \d+ \| `(.+?)` \| [a-d] \|", line)
        if m:
            out.add((R.resolve(root, m.group(1)), norm_ref(m.group(2))))
    return out


def census_broken(root, rel):
    """(b)/(c): {(moved file, target)} of a census's broken links."""
    data = json.loads(_read(root, rel))
    if data.get("schema") != CENSUS_SCHEMA:
        raise ValueError(f"{rel}: schema is not {CENSUS_SCHEMA}")
    return {(e["to"], norm_ref(l["target"])) for e in data["census"]
            for l in e["links"] if l["class"] == "broken"}


def load_allow(root, rep):
    out = {}
    try:
        text = _read(root, ALLOW)
    except OSError:
        return out
    for n, raw in enumerate(text.splitlines(), 1):
        if not raw.strip() or raw.startswith("#"):
            continue
        parts = raw.split("\t")
        if len(parts) != 3 or not parts[2].startswith("# ") or not parts[2][2:].strip():
            rep.fail("allow", f"{ALLOW}:{n} is not 'path<TAB>reference<TAB># reason'")
            continue
        out[(parts[0], parts[1])] = n
    return out


def check_frozen_refs(root, detector, json_out=None):
    rep = Report("check-frozen-refs", ["input", "living", "classified", "allow"])
    try:
        det = json.loads(open(detector, encoding="utf-8").read())
        flagged = det["flagged"]
        hits = [(posixpath.normpath(e["path"]), norm_ref(r))
                for e in flagged for r in e["brokenRefs"]]
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"check-frozen-refs: detector report {detector} unreadable ({e})",
              file=sys.stderr)
        return 2
    if not isinstance(det.get("docsScanned"), int) or det["docsScanned"] < 1:
        rep.fail("input", "the detector report scanned no documents "
                          f"(docsScanned {det.get('docsScanned')!r})")
    try:
        sets = {"a": appendix_h(root)}
        sets["b"], sets["c"] = (census_broken(root, c) for c in CENSUSES)
    except (OSError, ValueError, KeyError, TypeError) as e:
        rep.fail("input", f"classification set unreadable ({e})")
        return rep.finish("")
    for k, s in sets.items():
        if not s:
            rep.fail("input", f"classification set ({k}) is empty")
    modes = mode_map(_read(root, README))
    stubs = {e["from"] for e in R.load(root)}
    allow, used = load_allow(root, rep), set()

    def file_mode(rel):
        if TEST_INPUT.match(rel):
            return "test-input"
        return "redirect" if rel in stubs else (mode_of(modes, rel) or "unmapped")

    for rel, _ in allow:
        if file_mode(rel) not in DISPOSABLE:
            rep.fail("allow", f"{ALLOW} names {rel} ({file_mode(rel)}); only "
                              f"{', '.join(DISPOSABLE)} files can be dispositioned")
    out, counts = [], {}
    for rel, ref in hits:
        mode = file_mode(rel)
        cls = next((k for k, s in sets.items() if (rel, ref) in s), None)
        if mode in ("living", "unmapped"):
            cls = None
            rep.fail("living", f"{rel} ({mode}) has a broken reference {ref!r}")
        elif cls is None and (rel, ref) in allow:
            cls = "allow"
            used.add((rel, ref))
        elif cls is None:
            rep.fail("classified", f"{rel} ({mode}): {ref!r} is outside Appendix H, "
                                   "the R8.6 census and the R8.30 census")
        counts[cls or "unclassified"] = counts.get(cls or "unclassified", 0) + 1
        out.append({"path": rel, "reference": ref, "mode": mode,
                    "class": cls or "unclassified"})
    for key, n in allow.items():
        if key not in used:
            rep.fail("allow", f"{ALLOW}:{n} is stale — the detector no longer reports "
                              f"{key[1]!r} in {key[0]}")
    summary = ", ".join(f"{k} {counts[k]}" for k in sorted(counts))
    if json_out:
        with open(json_out, "w", encoding="utf-8") as f:
            json.dump({"schema": "hh-frozen-refs/1", "detector": {
                "scope": det.get("scope"), "docsScanned": det.get("docsScanned"),
                "criticalCount": det.get("criticalCount"),
                "staleSuspectCount": det.get("staleSuspectCount")},
                "sets": {k: len(s) for k, s in sets.items()}, "allow": len(allow),
                "counts": counts, "hits": out}, f, indent=1, sort_keys=True)
            f.write("\n")
    return rep.finish(f"{len(hits)} detector hits ({summary or 'none'}); sets a "
                      f"{len(sets['a'])}, b {len(sets['b'])}, c {len(sets['c'])}")


def main(argv):
    if len(argv) >= 2 and argv[0] == "mode-map":
        return check_mode_map(argv[1], argv[2] if len(argv) > 2 else f"working tree {argv[1]}")
    if len(argv) in (3, 5) and argv[0] == "frozen-refs" and (len(argv) == 3 or argv[3] == "--json"):
        return check_frozen_refs(argv[1], argv[2], argv[4] if len(argv) == 5 else None)
    print(__doc__.split("CLI:")[1].split("Exit:")[0], file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
