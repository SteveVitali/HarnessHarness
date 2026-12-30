"""docblocks — generated result blocks in the reader docs (R8.19,
REQ-LC-258; note 52 §D5 rule 4; ADR-0472).

A reader doc states a result only inside
``<!-- result:<block id>:begin -->`` … ``<!-- result:<block id>:end -->``
(the README's ``<!-- findings:begin/end -->`` carries the home's findings
cards; see below). The lines between the markers are the ``build.py --readme-findings`` export
lines of that block, verbatim and in export order. ``build.py
--result-blocks`` rewrites them; ``build.py --check`` and
check-reader-docs.sh's ``results`` leg fail on drift. The reader set is
the claims register's ``readme``, ``reader`` and ``write_up`` surfaces
(ADR-0465 decision 6) — read here, never restated (CC10).

R8.24 (REQ-LC-208; note 52 §D1.1 section 6, F10; ADR-0482): the README's
``<!-- findings:begin/end -->`` block holds the site home's findings —
for each findings card of the copy table, in its order, the card's
registered title as a bold line and the one export line the card picks
(its block's headline, or the line of its template id) verbatim — then
the copy table's registered caption. ``findings_lines`` is the one
implementation; the claims trace imports it (CC1).

R9.18 (ADR-0519; operator ruling "Leave the write-up as signed
(Recommended)", GATE DECISIONS 2026-12-30T01:24:26Z): the frozen-block
rule. A block named in ``FROZEN`` passes only while its bytes, from the
begin marker through the end marker, hash to their pin. It is never
compared with the export and never rewritten; every other block of the
same file keeps the export check. The four callers (``build.py --check``
and ``--result-blocks``, check-reader-docs.sh's ``results`` leg, the
claims trace) obey this one rule.
"""
import hashlib
import json
import re
from pathlib import Path

GEN = re.compile(r"(<!--\s*(findings|result:([\w.-]+)):begin\s*-->)(.*?)"
                 r"(<!--\s*\2:end\s*-->)", re.S)
REGISTER_REL = "scripts/claims/register.json"
COPY_REL = "scripts/site/config/copy.json"  # = hhsite.meta.COPY_REL
READER_KINDS = ("readme", "reader", "write_up")
RECORD_BOUND = "· record-bound -->"
# problems after which ``--result-blocks`` refuses and writes nothing
REFUSE = ("unknown block", "picks", "no findings caption",
          "without the copy table", "frozen block")
# (doc, block id) → sha256 of the signed block, begin marker through end
FROZEN = {
    ("docs/results/2026-12-16-first-results.md", "p2-fp"):
        "e2535cf09ff3dd129f52c659fb4509fd238c4b663c36de36d4a012fba0e88c24",
}


def frozen(rel, bid, block):
    """None when block ``bid`` of the doc ``rel`` is not frozen; else
    whether ``block`` (its markers included) still is the signed text."""
    pin = FROZEN.get((rel, bid))
    return None if pin is None else \
        hashlib.sha256(block.encode("utf-8")).hexdigest() == pin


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
    """The export lines of block ``bid`` (every line when ``bid`` is None;
    the ``findings`` block is ``findings_lines``, R8.24)."""
    return [ln for ln in export.splitlines() if ln.strip() and
            (bid is None or "<!-- %s · " % bid in ln)]


def findings_groups(export, copy):
    """([[title line, sentence line]…, [caption]], [problem]) — the
    README findings block of the copy table ``copy`` over ``export``: one
    group per home findings card, then the caption. A problem names a
    card whose pick matches no export line, or a missing caption."""
    groups, problems = [], []
    f = copy.get("findings", {})
    for card in f.get("cards", []):
        mine = [ln for ln in expected(export, card["block"])
                if not ln.rstrip().endswith(RECORD_BOUND)]
        pick = mine[:1] if card["pick"] == "headline" else [
            ln for ln in mine if ln.rstrip().endswith("· %s -->"
                                                      % card["pick"])]
        if len(pick) != 1:
            problems.append("findings card %s picks %d export line(s)"
                            % (card.get("id"), len(pick)))
            continue
        groups.append(["**%s**" % card["title"], pick[0]])
    if not f.get("caption"):
        problems.append("the copy table has no findings caption")
    else:
        groups.append([f["caption"]])
    return groups, problems


def findings_lines(root, export):
    """(the README findings block's non-blank lines, [problem]) from the
    copy table under ``root`` — what drift is checked against."""
    copy = json.loads((Path(root) / COPY_REL).read_text())
    groups, problems = findings_groups(export, copy)
    return [ln for g in groups for ln in g], problems


def sync(text, export, root=None, rel=None):
    """(text with every block rewritten from the export, [problem]) — a
    problem names a block that drifted or that the export does not know.
    A ``findings`` block needs ``root`` (its titles and caption are the
    copy table's); its groups are written one blank line apart. ``rel``
    names the doc, so that its ``FROZEN`` blocks are held to their pins
    and left as they are."""
    problems, held = [], []

    def one(m):
        intact = frozen(rel, m.group(3), m.group(0))
        if intact is not None:
            held.append(m.group(3))
            if not intact:
                problems.append("frozen block %s is not its signed text"
                                % m.group(2))
            return m.group(0)
        if m.group(3) is None:
            if root is None:
                problems.append("findings block checked without the copy "
                                "table")
                return m.group(0)
            copy = json.loads((Path(root) / COPY_REL).read_text())
            groups, why = findings_groups(export, copy)
            if why:  # never write a block with a card or caption missing
                problems.extend(why)
                return m.group(0)
            want = [ln for g in groups for ln in g]
            body = "\n\n".join("\n".join(g) for g in groups)
        else:
            want = expected(export, m.group(3))
            body = "\n".join(want)
        if not want:
            problems.append("unknown block %s" % m.group(2))
            return m.group(0)
        got = [ln for ln in m.group(4).strip().split("\n") if ln.strip()]
        if got != want:
            problems.append("block %s drifted from its export" % m.group(2))
        return "%s\n%s\n%s" % (m.group(1), body, m.group(5))

    new = GEN.sub(one, text)
    problems.extend("frozen block result:%s found %d time(s), want 1"
                    % (b, held.count(b)) for r, b in sorted(FROZEN)
                    if r == rel and held.count(b) != 1)
    return new, problems


def sync_reader_docs(root, export, check=False):
    """Rewrite (or, with ``check``, only compare) every block of every
    reader-set doc; returns ["<doc>: <problem>"]."""
    out = []
    for rel in reader_set(root)[0]:
        p = Path(root) / rel
        text = p.read_text()
        new, problems = sync(text, export, root, rel)
        out.extend("%s: %s" % (rel, x) for x in problems)
        if not check and new != text:
            p.write_text(new)
    return out
