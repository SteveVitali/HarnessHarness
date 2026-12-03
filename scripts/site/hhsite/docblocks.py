"""docblocks — generated result blocks in the reader docs (R8.19,
REQ-LC-258; note 52 §D5 rule 4; ADR-0472).

A reader doc states a result only inside
``<!-- result:<block id>:begin -->`` … ``<!-- result:<block id>:end -->``
(the README's ``<!-- findings:begin/end -->`` carries every block). The
lines between the markers are the ``build.py --readme-findings`` export
lines of that block, verbatim and in export order. ``build.py
--result-blocks`` rewrites them; ``build.py --check`` and
check-reader-docs.sh's ``results`` leg fail on drift. The reader set is
the claims register's ``readme``, ``reader`` and ``write_up`` surfaces
(ADR-0465 decision 6) — read here, never restated (CC10).
"""
import json
import re
from pathlib import Path

GEN = re.compile(r"(<!--\s*(findings|result:([\w.-]+)):begin\s*-->)(.*?)"
                 r"(<!--\s*\2:end\s*-->)", re.S)
REGISTER_REL = "scripts/claims/register.json"
READER_KINDS = ("readme", "reader", "write_up")


def reader_set(root):
    """(present, absent): the reader-set docs that exist (repo-relative,
    sorted) and the listed literal paths not yet in the tree."""
    root = Path(root)
    surf = json.loads((root / REGISTER_REL).read_text())["surfaces"]
    present, absent = set(), []
    for kind in READER_KINDS:
        for pat in surf.get(kind, []):
            if any(c in pat for c in "*?["):
                present.update(str(p.relative_to(root))
                               for p in root.glob(pat) if p.is_file())
            elif (root / pat).is_file():
                present.add(pat)
            else:
                absent.append(pat)
    return sorted(present), absent


def expected(export, bid):
    """The export lines a block carries (every line for ``findings``)."""
    return [ln for ln in export.splitlines() if ln.strip() and
            (bid is None or "<!-- %s · " % bid in ln)]


def sync(text, export):
    """(text with every block rewritten from the export, [problem]) — a
    problem names a block that drifted or that the export does not know."""
    problems = []

    def one(m):
        want = expected(export, m.group(3))
        if not want:
            problems.append("unknown block %s" % m.group(2))
            return m.group(0)
        got = [ln for ln in m.group(4).strip().split("\n") if ln.strip()]
        if got != want:
            problems.append("block %s drifted from its export" % m.group(2))
        return "%s\n%s\n%s" % (m.group(1), "\n".join(want), m.group(5))

    return GEN.sub(one, text), problems


def sync_reader_docs(root, export, check=False):
    """Rewrite (or, with ``check``, only compare) every block of every
    reader-set doc; returns ["<doc>: <problem>"]."""
    out = []
    for rel in reader_set(root)[0]:
        p = Path(root) / rel
        text = p.read_text()
        new, problems = sync(text, export)
        out.extend("%s: %s" % (rel, x) for x in problems)
        if not check and new != text:
            p.write_text(new)
    return out
