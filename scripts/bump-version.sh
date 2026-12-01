#!/usr/bin/env bash
# bump-version.sh — R8.5 (REQ-LD-121; note 54 F9): the deterministic workspace
# version bump. NOT run by R8.5 — the real run is R8.26's (its printed counts
# are that ticket's verify leg).
#
#   bump-version.sh [--root DIR] <old> <new>
#
# What it does, in order (stdlib Python; no cargo-edit — not admitted):
#   1. Refuses unless `[workspace.package].version` == <old>.
#   2. Counts the expected edits from `cargo metadata --no-deps --offline`:
#      every intra-workspace path dependency whose requirement is
#      `^<old>`, `<old>` or `=<old>` (path-only dev-deps carry `*` and are
#      never touched).
#   3. Plans the edits on single-line inline tables only —
#      `<ws-name> = { … path = "…" … version = "<old>" … }` — and refuses
#      (exit 3, nothing written) unless the planned edits equal the metadata
#      count, per manifest and in total. A requirement in any other shape
#      (a `[dependencies.<n>]` table, a split line) is therefore a refusal,
#      never a silent miss.
#   4. Writes the manifests and the one `[workspace.package]` version line.
#   5. Runs `cargo update --workspace --offline` and refuses (exit 4) unless
#      the Cargo.lock change is limited to workspace entries moving
#      <old> → <new> (no registry package may change).
#   6. Prints the counts.
# Next step (not done here): `bash scripts/check-publish-metadata.sh` at <new>.
# Exit: 0 ok · 2 usage/precondition · 3 count mismatch (nothing written) ·
#       4 lock diff outside workspace entries (manifests already written).
set -euo pipefail

ROOT=""
ARGS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --root) ROOT="${2:?--root needs a directory}"; shift 2 ;;
    -h|--help) sed -n '2,27p' "$0"; exit 0 ;;
    -*) echo "bump-version: unknown option $1" >&2; exit 2 ;;
    *) ARGS+=("$1"); shift ;;
  esac
done
[ "${#ARGS[@]}" -eq 2 ] || { echo "usage: bump-version.sh [--root DIR] <old> <new>" >&2; exit 2; }
if [ -z "$ROOT" ]; then
  ROOT="$(git rev-parse --show-toplevel 2>/dev/null || true)"
fi
[ -n "$ROOT" ] && [ -f "$ROOT/Cargo.toml" ] || { echo "bump-version: no workspace Cargo.toml (use --root)" >&2; exit 2; }
command -v cargo   >/dev/null || { echo "bump-version: cargo absent" >&2; exit 2; }
command -v python3 >/dev/null || { echo "bump-version: python3 absent" >&2; exit 2; }

python3 - "$ROOT" "${ARGS[0]}" "${ARGS[1]}" <<'PY'
import json, os, re, subprocess, sys

root, old, new = sys.argv[1], sys.argv[2], sys.argv[3]
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
def die(code, msg):
    print(f"bump-version: {msg}", file=sys.stderr)
    sys.exit(code)
if not SEMVER.match(old) or not SEMVER.match(new):
    die(2, f"versions must be MAJOR.MINOR.PATCH (got {old!r} -> {new!r})")
if old == new:
    die(2, "old and new versions are equal")

root_toml = os.path.join(root, "Cargo.toml")
text = open(root_toml, encoding="utf-8").read()
m = re.search(r"^\[workspace\.package\][^\n]*\n(.*?)(?=^\[|\Z)", text, re.S | re.M)
if not m:
    die(2, "no [workspace.package] table")
vline = re.compile(r'^version\s*=\s*"([^"]+)"\s*$', re.M)
vm = vline.search(m.group(1))
if not vm:
    die(2, "[workspace.package] has no version line")
if vm.group(1) != old:
    die(2, f"[workspace.package].version is {vm.group(1)}, not {old} — refusing")

try:
    meta = json.loads(subprocess.check_output(
        ["cargo", "metadata", "--no-deps", "--format-version", "1", "--offline",
         "--manifest-path", root_toml], stderr=subprocess.PIPE))
except subprocess.CalledProcessError as e:
    die(2, "cargo metadata failed: " + e.stderr.decode()[:400])
ws = set(meta["workspace_members"])
pkgs = [p for p in meta["packages"] if p["id"] in ws]
names = {p["name"] for p in pkgs}
REQS = {f"^{old}", old, f"={old}"}

expected = {}  # manifest path -> count
for p in pkgs:
    n = sum(1 for d in p["dependencies"]
            if d.get("path") and d["name"] in names and d.get("req") in REQS)
    if n:
        expected[os.path.realpath(p["manifest_path"])] = n

LINE = re.compile(r'^(\s*)([A-Za-z0-9_-]+)(\s*=\s*\{)(.*)(\}\s*(?:#.*)?)$')
VER = re.compile(r'(\bversion\s*=\s*")' + re.escape(old) + r'(")')
planned, contents = {}, {}
for p in pkgs:
    path = os.path.realpath(p["manifest_path"])
    lines = open(path, encoding="utf-8").read().split("\n")
    count = 0
    for i, ln in enumerate(lines):
        mm = LINE.match(ln)
        if not mm or mm.group(2) not in names or 'path = "' not in mm.group(4):
            continue
        body, k = VER.subn(r"\g<1>" + new + r"\g<2>", mm.group(4))
        if k == 1:
            lines[i] = mm.group(1) + mm.group(2) + mm.group(3) + body + mm.group(5)
            count += 1
    if count:
        planned[path] = count
        contents[path] = "\n".join(lines)

bad = []
for path in sorted(set(expected) | set(planned)):
    e, g = expected.get(path, 0), planned.get(path, 0)
    if e != g:
        bad.append(f"{os.path.relpath(path, root)}: cargo metadata counts {e}, "
                   f"line edits found {g}")
if bad:
    print("bump-version: REFUSED — planned edits != cargo metadata count "
          "(nothing written):", file=sys.stderr)
    for b in bad:
        print("  " + b, file=sys.stderr)
    sys.exit(3)

lock = os.path.join(root, "Cargo.lock")
def lock_entries():
    if not os.path.exists(lock):
        return None
    ents, cur = set(), {}
    for ln in open(lock, encoding="utf-8").read().split("\n") + ["[[package]]"]:
        if ln.startswith("[[package]]"):
            if cur:
                ents.add((cur.get("name"), cur.get("version"), cur.get("source", "")))
            cur = {}
            continue
        kv = re.match(r'^(name|version|source)\s*=\s*"([^"]*)"', ln)
        if kv:
            cur[kv.group(1)] = kv.group(2)
    return ents
before = lock_entries()

for path, body in contents.items():
    with open(path, "w", encoding="utf-8") as f:
        f.write(body)
start = m.start(1) + vm.start()
end = m.start(1) + vm.end()
text = text[:start] + f'version = "{new}"' + text[end:]
with open(root_toml, "w", encoding="utf-8") as f:
    f.write(text)

total = sum(planned.values())
print(f"bump-version: {old} -> {new}: workspace.package + {total} path-dep reqs "
      f"in {len(planned)} manifests (cross-checked against cargo metadata)")

r = subprocess.run(["cargo", "update", "--workspace", "--offline",
                    "--manifest-path", root_toml], capture_output=True, text=True)
if r.returncode != 0:
    die(4, "cargo update --workspace --offline failed: " + r.stderr[:400])
after = lock_entries()
if before is None or after is None:
    print("bump-version: no Cargo.lock before the bump — lock diff not checked")
    sys.exit(0)
removed, added = before - after, after - before
off = [e for e in removed | added if e[2] or e[0] not in names]
moved = {e[0] for e in removed if e[1] == old} == {e[0] for e in added if e[1] == new}
if off or not moved or any(e[1] != old for e in removed) or any(e[1] != new for e in added):
    print("bump-version: REFUSED — Cargo.lock changed outside the workspace "
          "entries (manifests already written; inspect with git diff):", file=sys.stderr)
    for e in sorted(removed):
        print(f"  - {e[0]} {e[1]} {e[2]}", file=sys.stderr)
    for e in sorted(added):
        print(f"  + {e[0]} {e[1]} {e[2]}", file=sys.stderr)
    sys.exit(4)
print(f"bump-version: Cargo.lock: {len(added)} workspace entries {old} -> {new}; "
      "0 registry entries changed")
PY
