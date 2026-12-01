#!/usr/bin/env bash
# check-relocations.sh — R8.6 / DOC8.a (REQ-LC-113, REQ-LC-104; note 51 F11;
# ADR-0460): the docs relocation contract, checked from the committed
# `hh-docs-relocation/1` map (docs/program/relocations.jsonl), never from
# reviewer memory. No build, no network.
#
#   check-relocations.sh [ROOT]          working-tree check (default: git toplevel)
#   check-relocations.sh --head [ROOT]   committed-HEAD check in a clean clone
#                                        (uncommitted edits are never the tested HEAD)
#
# Legs (each prints `ok [leg]` or `FAIL [leg] — …`):
#   [schema]    every line parses as hh-docs-relocation/1 (fields, modes, unique
#               from/to — docs/build/tools/relocation.py) and the map only appends:
#               HEAD's first parent's map is a byte prefix of HEAD's, and HEAD's of
#               the working tree's (so a CI merge ref or a --head clone still
#               compares against the base; a shallow clone with a non-empty map
#               fails — fetch history first).
#   [moved]     each `to` exists without the hh-redirect/1 marker; frozen and
#               historical entries match their sha256 and byte count.
#   [stub]      each `from` holds a stub whose marker names the same `to` and
#               sha256, whose link to `to` resolves, and which equals
#               scripts/gen-redirect-stubs.py output (drift).
#   [permalink] `<permalink_commit>:<from>` exists, is an ancestor of HEAD and, for
#               frozen/historical entries, hashes to the entry's sha256.
#   [living]    no Markdown link in the living set resolves to a stub path. The
#               living set is the check-living-docs.sh set's Markdown files minus
#               stubs, moved frozen/historical files (a renamed living page stays
#               in), docs/research/ and docs/design/ notes (except
#               docs/research/CONVENTIONS.md), the docs/launch-*.md program
#               records and every entry docs/README.md's mode map classifies as
#               non-living (frozen, historical, append-only, generated, redirect).
#   [code]      no file under scripts/, docs/build/tools/, .github/ or a
#               docs/build/fixtures/*/run-fixtures.sh line names a `from` path,
#               unless scripts/ci/relocation-literals.allow lists that exact line
#               (`path<TAB>line<TAB># reason`); a stale allow entry fails.
#   [mode-map]  docs/README.md has a `redirect` mode row and a docs/program/README.md
#               row — required once the map has an entry (n/a on the empty map).
# Exit 0 = green; 1 = a leg failed; 2 = usage or ROOT is not a git work tree.
set -euo pipefail

MODE=work
ROOT_ARG=""
for a in "$@"; do
  case "$a" in
    --head) MODE=head ;;
    --work) MODE=work ;;
    -*) echo "check-relocations: usage: check-relocations.sh [--head] [ROOT]" >&2; exit 2 ;;
    *) ROOT_ARG="$a" ;;
  esac
done
TOOLS="$(cd "$(dirname "$0")/.." && pwd)"

if [ "$MODE" = head ]; then
  SRC="${ROOT_ARG:-$(git rev-parse --show-toplevel)}"
  SHA="$(git -C "$SRC" rev-parse HEAD)"
  TMP="$(mktemp -d "${TMPDIR:-/tmp}/hh-relocations-head.XXXXXX")"
  trap 'rm -rf "$TMP"' EXIT
  git clone --quiet --no-hardlinks "$SRC" "$TMP/repo" \
    || { echo "check-relocations: FAIL — git clone of $SRC failed" >&2; exit 1; }
  git -C "$TMP/repo" checkout --quiet "$SHA" \
    || { echo "check-relocations: FAIL — checkout of $SHA failed in the clone" >&2; exit 1; }
  ROOT="$TMP/repo"
  # the clone's own committed resolver/generator when it has them (a full
  # repository); a fixture repository is checked with this checkout's tools
  [ -f "$ROOT/docs/build/tools/relocation.py" ] && TOOLS="$ROOT"
  LABEL="committed HEAD ${SHA:0:8} (clean clone — working-tree edits are not tested)"
else
  ROOT="${ROOT_ARG:-$(git rev-parse --show-toplevel)}"
  LABEL="working tree $ROOT"
fi
git -C "$ROOT" rev-parse --verify -q HEAD >/dev/null \
  || { echo "check-relocations: $ROOT is not a git work tree with a HEAD" >&2; exit 2; }

python3 - "$ROOT" "$TOOLS" "$LABEL" <<'PY'
import importlib.util
import os
import re
import subprocess
import sys

root, tools, label = sys.argv[1:4]


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(tools, rel))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


R = load("relocation", "docs/build/tools/relocation.py")
G = load("gen_redirect_stubs", "scripts/gen-redirect-stubs.py")
fails = {}


def fail(leg, msg):
    fails.setdefault(leg, []).append(msg)
    print(f"check-relocations: FAIL [{leg}] — {msg}", file=sys.stderr)


def git(*args, binary=False):
    r = subprocess.run(["git", "-C", root, *args], capture_output=True)
    return r.returncode, (r.stdout if binary else r.stdout.decode("utf-8", "replace"))


def read(rel, binary=False):
    with open(os.path.join(root, rel), "rb") as f:
        raw = f.read()
    return raw if binary else raw.decode("utf-8", "replace")


def first_line(rel):
    return read(rel).split("\n", 1)[0]


# [schema]
entries = []
try:
    entries = R.load(root)
except R.RelocationError as e:
    fail("schema", str(e))
cur = read(R.MAP, binary=True) if os.path.isfile(os.path.join(root, R.MAP)) else b""
rc, at_head = git("show", f"HEAD:{R.MAP}", binary=True)
at_head = at_head if rc == 0 else b""
if not cur.startswith(at_head):
    fail("schema", f"{R.MAP}: HEAD's lines are not a byte prefix of the working-tree "
                   "map (an earlier line was edited or removed)")
if git("rev-parse", "--verify", "-q", "HEAD^")[0] == 0:
    rc, at_parent = git("show", f"HEAD^:{R.MAP}", binary=True)
    if rc == 0 and not at_head.startswith(at_parent):
        fail("schema", f"{R.MAP}: the first parent's lines are not a byte prefix of "
                       "HEAD's map (an earlier line was edited or removed)")
elif git("rev-parse", "--is-shallow-repository")[1].strip() == "true" and (cur or at_head):
    fail("schema", "shallow clone: HEAD's first parent is absent, so the append-only "
                   "comparison cannot run (fetch history first)")
if "schema" in fails:
    print("check-relocations: 1 leg failed — the remaining legs need a valid map",
          file=sys.stderr)
    sys.exit(1)

froms = {e["from"] for e in entries}
byte_tos = {e["to"] for e in entries if e["mode"] in R.BYTE_MODES}   # a living `to` stays scanned
MARK = f"<!-- {R.MARKER} "

for e in entries:
    frm, to = e["from"], e["to"]
    # [moved]
    if not os.path.isfile(os.path.join(root, to)):
        fail("moved", f"{to} (from {frm}) is missing")
    else:
        if first_line(to).startswith(MARK):
            fail("moved", f"{to} carries an {R.MARKER} marker (a stub, not the record)")
        raw = read(to, binary=True)
        if e["mode"] in R.BYTE_MODES and (R.sha256_hex(raw) != e["sha256"]
                                          or len(raw) != e["bytes"]):
            fail("moved", f"{to}: sha256/bytes {R.sha256_hex(raw)[:12]}…/{len(raw)} "
                          f"!= entry {e['sha256'][:12]}…/{e['bytes']}")
    # [stub]
    if not os.path.isfile(os.path.join(root, frm)):
        fail("stub", f"{frm}: no stub at the old path")
    else:
        head = first_line(frm)
        if not (head.startswith(MARK) and f'to="{to}"' in head
                and f'sha256="{e["sha256"]}"' in head):
            fail("stub", f"{frm}: first line is not the {R.MARKER} marker naming {to} "
                         "and the entry's sha256")
        if not any(R.link_path(frm, t) == to for _, t in R.md_links(read(frm))) \
                or not os.path.isfile(os.path.join(root, to)):
            fail("stub", f"{frm}: no resolving link to {to}")
        if os.path.isfile(os.path.join(root, to)):
            try:
                want = G.render(root, e, entries, G.repo_url(root))
                if read(frm) != want:
                    fail("stub", f"{frm}: differs from gen-redirect-stubs.py output "
                                 "(hand-edited, or the moved page's headings changed — "
                                 "run `python3 scripts/gen-redirect-stubs.py`; never edit)")
            except (ValueError, OSError) as err:
                fail("stub", f"{frm}: generator failed: {err}")
    # [permalink]
    c = e["permalink_commit"]
    rc, blob = git("show", f"{c}:{frm}", binary=True)
    if rc != 0:
        fail("permalink", f"{c}:{frm} does not exist (a shallow clone lacks it too)")
    else:
        if e["mode"] in R.BYTE_MODES and R.sha256_hex(blob) != e["sha256"]:
            fail("permalink", f"{c}:{frm} sha256 {R.sha256_hex(blob)[:12]}… != entry")
        if git("merge-base", "--is-ancestor", c, "HEAD")[0] != 0:
            fail("permalink", f"{c} is not an ancestor of HEAD")

# [living] — the docs/README.md mode map decides what is living
modes = {}
try:
    for line in read("docs/README.md").splitlines():
        cells = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(cells) >= 2 and line.startswith("| [") and re.fullmatch(r"[a-z-]+", cells[1]):
            for _, t in R.md_links(cells[0]):
                p = R.link_path("docs/README.md", t)
                if p:
                    modes[p + ("/" if t.endswith("/") else "")] = cells[1]
except OSError:
    pass


def mode_of(rel):
    hits = [k for k in modes if rel == k or (k.endswith("/") and rel.startswith(k))]
    return modes[max(hits, key=len)] if hits else "living"


_, tracked = git("ls-files")
living = []
for rel in tracked.splitlines():
    if not rel.endswith(".md") or rel in froms or rel in byte_tos:
        continue
    if re.match(r"^(docs/(build|tickets|adr)/|research/|crates/.*/tests/fixtures/)", rel):
        continue
    if re.match(r"^docs/(research|design)/", rel) and rel != "docs/research/CONVENTIONS.md":
        continue
    if re.match(r"^docs/launch-[^/]*\.md$", rel) or mode_of(rel) != "living":
        continue
    living.append(rel)
for rel in living:
    try:
        text = read(rel)
    except OSError:
        continue
    for n, t in R.md_links(text):
        p = R.link_path(rel, t)
        if p in froms:
            fail("living", f"{rel}:{n} links the stub {p} — link the moved record instead")

# [code]
allow, allow_hits = {}, set()
allow_rel = "scripts/ci/relocation-literals.allow"
if os.path.isfile(os.path.join(root, allow_rel)):
    for n, raw in enumerate(read(allow_rel).splitlines(), 1):
        if not raw.strip() or raw.startswith("#"):
            continue
        parts = raw.split("\t")
        if len(parts) != 3 or not parts[2].startswith("# ") or not parts[2][2:].strip():
            fail("code", f"{allow_rel}:{n} is not 'path<TAB>line<TAB># reason'")
            continue
        allow[(parts[0], parts[1])] = n
scan = [r for r in tracked.splitlines()
        if r != allow_rel and (re.match(r"^(scripts|docs/build/tools|\.github)/", r)
                               or re.fullmatch(r"docs/build/fixtures/[^/]+/run-fixtures\.sh", r))]
for rel in scan if froms else []:
    try:
        text = read(rel)
    except OSError:
        continue
    for n, line in enumerate(text.splitlines(), 1):
        named = sorted(f for f in froms if f in line)
        if not named:
            continue
        if (rel, line) in allow:
            allow_hits.add((rel, line))
        else:
            fail("code", f"{rel}:{n} names old path {named[0]} — read it through the "
                         f"map, or list the line in {allow_rel} with a reason")
for (rel, line), n in allow.items():
    if (rel, line) not in allow_hits:
        fail("code", f"{allow_rel}:{n} is stale — {rel} has no such line naming a "
                     "relocated path")

# [mode-map]
if entries:
    try:
        rm = read("docs/README.md")
    except OSError:
        rm = ""
    if not re.search(r"^\| redirect \|", rm, re.M):
        fail("mode-map", "docs/README.md has no `redirect` mode row")
    if not re.search(r"^\| \[[^\]]*\]\(program/README\.md\)", rm, re.M):
        fail("mode-map", "docs/README.md has no docs/program/README.md row")

legs = ["schema", "moved", "stub", "permalink", "living", "code", "mode-map"]
for leg in legs:
    if leg not in fails:
        note = " (n/a — empty map)" if leg == "mode-map" and not entries else ""
        print(f"check-relocations: ok   [{leg}]{note}")
if fails:
    print(f"check-relocations: {sum(map(len, fails.values()))} failure(s) in "
          f"{len(fails)} leg(s)", file=sys.stderr)
    sys.exit(1)
print(f"check-relocations: OK — {len(entries)} map entr(y/ies), 7 legs, "
      f"{len(living)} living files scanned [{label}]")
PY
