#!/usr/bin/env python3
"""gen-redirect-stubs.py — generate the `hh-redirect/1` stub left at every
old path of `docs/program/relocations.jsonl` (R8.6 / DOC8.a: REQ-LC-113;
note 51 F3/F5; ADR-0460). Stubs are generated, never hand-edited, and a
stub path is never reused for new content.

  gen-redirect-stubs.py [ROOT]           write every stub from the map
  gen-redirect-stubs.py --check [ROOT]   exit 0 iff every stub equals the
                                         generator output (drift check)

A stub carries the marker line (`to`, `sha256`, `moved`, `by`, `permalink`),
the moved file's first heading, a link to the new path, the ADR, the
link-faithful permalink (frozen/historical entries) and an anchor-forwarding
block with every `<a id>` and heading slug of the moved file. A `mode: living`
rename gets the two-target stub: the renamed page, plus the program tree of
the same name when the map moves records there (REQ-LC-117).
Deterministic: same map and moved bytes → byte-identical stubs.
Exit 0 ok · 1 drift, malformed map or missing input · 2 usage.
"""
import importlib.util
import os
import posixpath
import re
import sys

_TOOLS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "build",
                      "tools", "relocation.py")
_spec = importlib.util.spec_from_file_location("relocation", _TOOLS)
relocation = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(relocation)

_FENCE = re.compile(r"^\s{0,3}(```|~~~)")
_HEADING = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
_AID = re.compile(r"<a\s+id=\"([^\"]+)\"")


def _plain(text):
    """Heading text as GitHub renders it, before slugging."""
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)   # links/images → label
    text = re.sub(r"<[^>]+>", "", text)                       # inline HTML
    return text.replace("`", "").replace("*", "")


def slug(text, seen):
    s = re.sub(r"[^\w\- ]", "", _plain(text).strip().lower()).replace(" ", "-")
    n, out = seen.get(s, 0), s
    if n:
        out = f"{s}-{n}"
    seen[s] = n + 1
    return out


def title_and_anchors(text):
    title, anchors, seen, fence = None, [], {}, None
    for line in text.splitlines():
        m = _FENCE.match(line)
        if m:
            fence = None if fence == m.group(1) else (fence or m.group(1))
            continue
        if fence:
            continue
        anchors += _AID.findall(line)
        h = _HEADING.match(line)
        if h:
            title = title or _plain(h.group(2)).strip()
            anchors.append(slug(h.group(2), seen))
    uniq = []
    for a in anchors:
        if a and a not in uniq:
            uniq.append(a)
    return title, uniq


def repo_url(root):
    with open(os.path.join(root, "Cargo.toml"), encoding="utf-8") as f:
        m = re.search(r'^repository\s*=\s*"(https://[^"]+)"', f.read(), re.M)
    if not m:
        raise ValueError("Cargo.toml has no [workspace.package] repository URL")
    return m.group(1).rstrip("/")


def adr_file(root, record):
    names = sorted(n for n in os.listdir(os.path.join(root, "docs", "adr"))
                   if n.startswith(record + "-") and n.endswith(".md"))
    if not names:
        raise ValueError(f"no docs/adr/{record}-*.md for the map's record")
    return "docs/adr/" + names[0]


def render(root, entry, entries, url):
    frm, to = entry["from"], entry["to"]
    with open(os.path.join(root, to), encoding="utf-8") as f:
        title, anchors = title_and_anchors(f.read())
    rel = lambda p: posixpath.relpath(p, posixpath.dirname(frm))  # noqa: E731
    head = (f'<!-- {relocation.MARKER} to="{to}" sha256="{entry["sha256"]}" '
            f'moved="{entry["moved"]}" by="{entry["record"]}" '
            f'permalink="{entry["permalink_commit"]}" -->')
    adr = f'[{entry["record"]}]({rel(adr_file(root, entry["record"]))})'
    lines = [head, f"# Moved: {title or posixpath.basename(to)}", ""]
    if entry["mode"] == "living":
        lines += [f"This living page was renamed to [`{to}`]({rel(to)}) on "
                  f"{entry['moved']} under {adr}.", ""]
        stem = posixpath.splitext(posixpath.basename(frm))[0]
        tree = f"docs/program/{stem}/"
        if any(e["to"].startswith(tree) for e in entries):
            lines.append(f"- **Looking for the {stem} program?** Its records are in "
                         f"[`{tree}`]({rel(tree)}/).")
    else:
        sha, commit = entry["sha256"], entry["permalink_commit"]
        lines += [f"This {entry['mode']} record moved to [`{to}`]({rel(to)}) on "
                  f"{entry['moved']} under {adr}. Its bytes are unchanged "
                  f"(sha256 `{sha[:12]}…`).", "",
                  f"- **Links inside the record** are written relative to this old "
                  f"location; the [link-faithful view]({url}/blob/{commit}/{frm}) shows "
                  f"the same bytes where every link works (`git show {commit}:{frm}` "
                  f"in a clone)."]
    lines += ["- **Deep links** to this file land on the matching line below; follow it.",
              f"- [All moved records]({rel('docs/program/README.md')}) · "
              f"[relocation map]({rel(relocation.MAP)})", "",
              "<!-- redirect-anchors:begin -->"]
    lines += [f'<a id="{a}"></a>[{a} →]({rel(to)}#{a})' for a in anchors]
    lines += ["<!-- redirect-anchors:end -->", ""]
    return "\n".join(lines)


def main(argv):
    args = [a for a in argv[1:] if a != "--check"]
    check = "--check" in argv[1:]
    if len(args) > 1 or any(a.startswith("-") for a in args):
        print("usage: gen-redirect-stubs.py [--check] [ROOT]", file=sys.stderr)
        return 2
    root = args[0] if args else "."
    try:
        entries = relocation.load(root)
        url = repo_url(root) if entries else ""
        drift = 0
        for e in entries:
            want = render(root, e, entries, url)
            p = os.path.join(root, e["from"])
            if check:
                have = open(p, encoding="utf-8").read() if os.path.isfile(p) else None
                if have != want:
                    drift += 1
                    print(f"gen-redirect-stubs: DRIFT — {e['from']} "
                          f"{'missing' if have is None else 'differs from the generator'}",
                          file=sys.stderr)
            else:
                with open(p, "w", encoding="utf-8") as f:
                    f.write(want)
    except (relocation.RelocationError, ValueError, OSError) as err:
        print(f"gen-redirect-stubs: FAIL — {err}", file=sys.stderr)
        return 1
    if drift:
        return 1
    print(f"gen-redirect-stubs: OK — {len(entries)} stub(s) "
          f"{'in sync' if check else 'written'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
