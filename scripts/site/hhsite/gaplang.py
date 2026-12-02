"""gaplang — the HF-comparison language rules (R8.16; REQ-LA-107/207/208/
209/212; ADR-0470). One matcher over the ``gap_language`` block of
``scripts/claims-lexicon.json``: the producers apply it to a record before
it is written, check-site to every page, trace.py to every text surface.

``banned`` patterns apply to each sentence (``near`` to its paragraph); ``required`` rules
apply to HF-comparison surfaces (the records, the ``external`` unit).
"""
import json
import re
from pathlib import Path

LEXICON_REL = "scripts/claims-lexicon.json"


def load(root):
    return json.loads((Path(root) / LEXICON_REL).read_text())["gap_language"]


def strings(node):
    """Every string value of a JSON document."""
    if isinstance(node, str):
        return [node]
    if isinstance(node, dict):
        node = list(node.values())
    return [s for v in node for s in strings(v)] \
        if isinstance(node, list) else []


def sentences(text):
    return [s for s in re.split(r"(?<=[.!?;])\s+|\n\s*\n", text) if s.strip()]


def banned_errors(texts, lang):
    errs = []
    for para in [p for t in texts for p in re.split(r"\n\s*\n", t)]:
        for s in sentences(para):
            for e in lang["banned"]:
                if re.search(e["pattern"], s, re.I) and all(
                        re.search(p, para, re.I) for p in e.get("near", [])) \
                        and not re.search(e.get("unless", r"(?!)"), s, re.I):
                    errs.append("%s (%s): %r" % (e["id"], e["requirement"],
                                                 s[:90]))
    return errs


def required_errors(texts, lang):
    """A rule with scope ``text`` binds each text that triggers it; scope
    ``surface`` binds the surface as a whole."""
    errs, whole = [], "\n".join(texts)
    for e in lang["required"]:
        for t in (texts if e["scope"] == "text" else [whole]):
            if all(re.search(p, t, re.I) for p in e["when"]) and not all(
                    re.search(p, t, re.I) for p in e["need"]):
                errs.append("%s (%s): %r" % (e["id"], e["requirement"],
                                             t[:90]))
    return errs


def page_errors(rel, html, page_text, lang):
    """``required`` over a page or fragment, block by block."""
    blocks = [page_text(b) for b in re.split(
        r"</(?:p|li|td|h\d|figcaption|div)>", html)]
    return ["%s: %s" % (rel, e) for e in required_errors(blocks, lang)]


def errors(texts, lang):
    return [*banned_errors(texts, lang), *required_errors(texts, lang)]
