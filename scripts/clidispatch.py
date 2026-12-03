"""clidispatch — the one resolver for cited `hh <noun> [<verb>]` commands
(R8.19, REQ-LC-242; note 52 F7). It reads the dispatch arms of
crates/hh-cli/src/cli.rs. check-contributing.sh's `commands_real` leg and
check-reader-docs.sh's `commands` leg both import it, so the parser exists
once (CC1). Stdlib only.
"""
import re

PAIR = re.compile(r'\(\s*"([a-z][a-z0-9-]*)"\s*,\s*"([a-z][a-z0-9-]*)"\s*\)')
SINGLE = re.compile(r'\(\s*"([a-z][a-z0-9-]*)"\s*,\s*_\s*\)')
CITE = re.compile(r"(?<![A-Za-z0-9_-])hh[ \t]+([a-z][a-z0-9-]*)"
                  r"(?:[ \t]+([a-z][a-z0-9-]*))?")  # one line: never across a newline
PRE = re.compile(r'noun == "(help)"')  # answered before dispatch (ADR-0458)


def dispatch(cli):
    """(pairs, singles) — the (noun, verb) arms and the nouns of cli.rs; a
    pre-dispatch noun (`hh help [topic]`) is a single that takes a topic."""
    pairs = set(PAIR.findall(cli))
    singles = {m.group(1) for m in SINGLE.finditer(cli)} | {a for a, _ in pairs}
    pre = set(PRE.findall(cli))
    return pairs | {(p, "*") for p in pre}, singles | pre


def bogus(text, pairs, singles):
    """Every `hh …` citation in ``text`` with no dispatch arm, in order."""
    out = []
    for m in CITE.finditer(text):
        c1, c2 = m.group(1), m.group(2)
        if c2 is None:
            if c1 not in singles:
                out.append("hh %s" % c1)
        elif (c1, c2) not in pairs and (c1, "*") not in pairs:
            out.append("hh %s %s" % (c1, c2))
    return out
