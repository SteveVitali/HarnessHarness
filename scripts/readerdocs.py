#!/usr/bin/env python3
"""readerdocs — the logic of scripts/check-reader-docs.sh (R8.19; launch
spec §4.1/§4.3 REQ-LC-017, 203, 205, 209, 218, 225, 235–237, 240–243, 258,
REQ-LH-023; note 52 §D5; ADR-0472; R9.4: REQ-LC-205/003 as ADR-0508
amended them). Stdlib only. Code is read from this
file's directory, data from ROOT, so the self-test drives it over seeded
fixture repositories.

Legs (each has a mutation in scripts/ci/test-check-reader-docs.sh):
  scope     the reader set is the claims register's readme, reader and
            write_up surfaces (ADR-0465 decision 6; never restated, CC10)
  lexicon   banned, record_banned and docs_banned over each reader doc
  jargon    no internal ids, typed tokens, ppm, µ$ or schema ids (except
            HIR/1 and hh-embed/1) on the README's first screen (sections
            1–5) or in a reader page's first paragraph (§D5 rule 3)
  numbers   a results numeral (%, points, $) only inside a generated
            block or a quote block (shared tokenizer, REQ-LE-118)
  commands  `hh <noun> [<verb>]` in code resolves in cli.rs
            (clidispatch.py), each scripts/… path exists, each
            `cargo test -p P --test T` names a test target
  anchors   reader-doc links resolve, fragments included (GitHub slugs);
            living docs' fragment links resolve; pinned anchors exist;
            each bold-defined term of docs/concepts.md is a glossary
            entry the page links (REQ-LC-220, R8.20)
  diagrams  Mermaid and SVG rules (REQ-LC-235/236; limits in docs/style.md);
            every event class a sequence diagram names exists in
            crates/hh-ledger/src/classes.rs (REQ-LC-220, R8.20)
  history   status.md's History region holds the twelve dated paragraphs
            of 844f199d byte-identical, in order (REQ-LC-218)
  quickstart
            the README's quickstart and quickstart-live blocks, begin and
            end comment lines included, equal their reference commits'
            bytes: c1f6aa8d and 844f199d (REQ-LC-205/003, ADR-0508; R9.4)
  quotes    a §8.8 quote block equals its packet field; a §8.8 statement
            outside one fails (REQ-LC-225)
  results   result blocks equal the --readme-findings export, and the
            README findings block the home's cards over it (R8.24,
            REQ-LC-208); results/README.md lists each publication record
            once; no table is split by a blank line (REQ-LC-016/258)
A history region (<!-- history:begin/end -->) is a dated record inside a
living page: lexicon, jargon, numbers, commands and the unmarked-statement
check skip it (§D5 rule 11). Exit 0 green, 1 a leg failed, 2 usage.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

CODE = Path(__file__).resolve().parent
for _p in (CODE, CODE / "claims", CODE / "site"):
    sys.path.insert(0, str(_p))
import clidispatch  # noqa: E402
import numerals as N  # noqa: E402
from histpin import (HIST, HISTORY_AT, HISTORY_SHA, dated_heads,  # noqa: E402
                     history_paras, region_lines, sha)
import trace as TR  # noqa: E402
from hhsite import docblocks, sentences  # noqa: E402

LEGS = ("scope", "lexicon", "jargon", "numbers", "commands", "anchors",
        "diagrams", "history", "quickstart", "quotes", "results")
QUOTE = re.compile(r"<!--\s*quote:([^#\s]+)#(\S*?):begin\s*-->(.*?)"
                   r"<!--\s*quote:end\s*-->", re.S)
COMMENT = re.compile(r"<!--.*?-->", re.S)
FENCE = re.compile(r"^ {0,3}(```|~~~)([^\n]*)\n(.*?)^ {0,3}\1[ \t]*$",
                   re.S | re.M)
SPAN = re.compile(r"(`+)(.+?)\1", re.S)
NOT_READER = ("CONTRIBUTING.md", "docs/build/", "docs/tickets/",
              "docs/adr/", "docs/program/", "docs/research/",
              "docs/design/", "research/", "spec/")
# §D5 rule 3 — the jargon budget of the first screen / first paragraph
JARGON = (
    ("internal id", r"\b(?:REQ|ADR|DF|BL|GATE|HUMAN|OL|RV|RI|CL|NR)-\w"),
    ("internal id", r"\bCC\d+\b|\bQ-[XL]?\d+"),
    ("ticket id", r"\b(?:R|S|L|CAP|REC|DOC)\d+(?:\.\d+)+[a-z]?\b"),
    ("typed token", r"\b[a-z_][a-z0-9_]*\{[^}\n]*\}"),
    ("unit", r"\bppm\b|µ\$"),
    ("schema id", r"(?<![\w./-])(?!HIR/1\b|hh-embed/1\b)"
                  r"[A-Za-z][\w.-]*/\d+\b"),
)
RESULT_CLASSES = ("pct", "pts", "usd")
# F4 + REQ-LC-202/217, REQ-LH-023, the spine exit and REQ-LC-254
PINNED = {"README.md": ("try-an-offline-run", "connect-a-local-model",
                        "documentation", "license"),
          "docs/status.md": ("availability", "how-to-read-the-evidence",
                             "replay-and-client-compatibility"),
          "docs/README.md": ("how-documentation-changes",),
          "docs/getting-started.md": ("troubleshooting",
                                      "how-long-the-first-build-takes")}
NOT_LIVING = NOT_READER[1:] + ("docs/launch-",)
MERMAID_KINDS = ("flowchart", "graph", "sequenceDiagram")
MERMAID_CEILING = 25  # the largest node budget of the §D4 diagram plan
SVG_MAX = 60 * 1024
CLASSES_RS = "crates/hh-ledger/src/classes.rs"  # CC10: the class table
CLASS_TOKEN = re.compile(r"(?<![\w.-])[a-z_]+(?:\.[a-z_]+)+(?![\w-])")
TERMS_PAGES = ("docs/concepts.md",)  # note 52 §D3.1 acceptance
# REQ-LC-205 / REQ-LC-003 as ADR-0508 amended them (R9.4): each README block,
# from its begin comment line through its end comment line, is byte-identical
# (raw bytes: a CRLF line fails) to the block at its reference commit; the
# digest is re-derived from that commit's README whenever the commit is
# present (a shallow clone or a fixture repository checks the pin only). A pin
# changes only with its mutation in scripts/ci/test-check-reader-docs.sh, in
# one commit (RI-06).
QUICKSTART_PINS = (
    ("quickstart", "c1f6aa8da8e25f3b3b1c3d1410929233f425629a",
     "88461ada7cb71f20fb8d524e94a42fea0241b023d302ed6812c618821dee8a49"),
    ("quickstart-live", "844f199da1eaba0e3d93f18c63a8b5225499a81d",
     "7dcc9d4feb193f6efde961736c9b5714d1ad53e2e5c2b5b613c266b43279c126"),
)
# REQ-LC-218: the status History pin table lives in claims/histpin.py,
# shared with the claims trace (R8.21d; ADR-0477; CC1)


class Check(object):
    def __init__(self, root):
        self.root = Path(root).resolve()
        self.fails = 0

    def fail(self, leg, msg):
        self.fails += 1
        print("check-reader-docs: FAIL [%s] %s" % (leg, msg), file=sys.stderr)

    def ok(self, leg, msg):
        print("check-reader-docs: ok   [%s] %s" % (leg, msg))

    def read(self, rel):
        return (self.root / rel).read_text(encoding="utf-8")


def blank(text, rx):
    """``text`` with every match of ``rx`` replaced by its newlines."""
    return rx.sub(lambda m: "\n" * m.group(0).count("\n"), text)


def prose(text):
    """Without history regions, comments and fenced code."""
    return blank(blank(blank(text, HIST), COMMENT), FENCE)


def code_segments(text):
    t = blank(text, HIST)
    return [m.group(3) for m in FENCE.finditer(t)] + \
        [m.group(2) for m in SPAN.finditer(blank(t, FENCE))]


def first_screen(text):
    """README sections 1–5: up to the first H2 after `Why HarnessHarness`
    (or the first H2 when that section is absent)."""
    out, fence = [], False
    for ln in text.split("\n"):
        if re.match(r" {0,3}(```|~~~)", ln):
            fence = not fence
        if not fence and re.match(r"##\s", ln):
            if re.match(r"##\s+Why HarnessHarness\s*$", ln) and \
                    not any(re.match(r"##\s", x) for x in out):
                out.append(ln)
                continue
            break
        out.append(ln)
    return "\n".join(out)


def slug(heading):
    h = re.sub(r"`([^`]*)`", r"\1", heading)
    h = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", h)
    h = re.sub(r"<[^>]+>|[*]", "", h).strip().lower()
    return re.sub(r"[^\w\- ]", "", h).replace(" ", "-")


def anchors_of(text):
    seen, out = {}, set()
    for m in re.finditer(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$",
                         blank(text, FENCE), re.M):
        s = slug(m.group(1))
        n = seen.get(s, 0)
        seen[s] = n + 1
        out.add(s if n == 0 else "%s-%d" % (s, n))
    out.update(re.findall(r'<a\s+(?:id|name)="([^"]+)"', text))
    return out


LINK = re.compile(r"!?\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
REFDEF = re.compile(r"^ {0,3}\[[^\]]+\]:\s*<?(\S+?)>?(?:\s|$)", re.M)
HREF = re.compile(r'(?:href|src|srcset)="([^"#][^"]*|#[^"]*)"')


def links(text):
    t = blank(blank(text, FENCE), SPAN)
    return [m.group(1) for rx in (LINK, REFDEF, HREF) for m in rx.finditer(t)]


def json_pointer(doc, ptr):
    for part in [p for p in ptr.split("/")[1:]]:
        part = part.replace("~1", "/").replace("~0", "~")
        doc = doc[int(part)] if isinstance(doc, list) else doc[part]
    return doc


def run(root):
    c = Check(root)
    R = c.root
    try:
        docs, absent = docblocks.reader_set(R)
        lex = json.loads(c.read("scripts/claims-lexicon.json"))
    except (OSError, KeyError, ValueError) as e:
        c.fail("scope", "cannot read the reader set or the lexicon: %s" % e)
        return 1
    texts = {rel: c.read(rel) for rel in docs}

    # ── scope ──────────────────────────────────────────────────────────
    bad = [d for d in docs if d.startswith(NOT_READER)]
    if bad or not docs:
        c.fail("scope", "reader set empty or holds excluded files %s" % bad)
    else:
        c.ok("scope", "%d reader doc(s); not yet written: %s"
             % (len(docs), ", ".join(absent) or "none"))

    # ── lexicon ────────────────────────────────────────────────────────
    n0 = c.fails
    for rel, t in texts.items():
        for name, phrase in TR.lexicon_hits(
                lex, ["banned", "record_banned", "docs_banned"],
                blank(blank(t, HIST), COMMENT), sentences._word_hits):
            c.fail("lexicon", "%s: %s phrase %r" % (rel, name, phrase))
    if c.fails == n0:
        c.ok("lexicon", "no banned, record_banned or docs_banned phrase "
             "(%d docs_banned entries)" % len(lex.get("docs_banned", [])))

    # ── jargon ─────────────────────────────────────────────────────────
    n0 = c.fails
    for rel, t in texts.items():
        if rel == "README.md":
            scope = " ".join(p.text for p in N.paragraphs(
                first_screen(blank(t, HIST))))
            where = "first screen"
        else:
            paras = [p for p in N.paragraphs(blank(t, HIST))
                     if not p.heading and not p.text.startswith("|")]
            scope, where = (paras[0].text if paras else ""), \
                "first paragraph"
        scope = N.URL.sub(" ", scope)
        for what, rx in JARGON:
            for m in re.finditer(rx, scope):
                c.fail("jargon", "%s %s: %s %r" % (rel, where, what,
                                                  m.group(0)))
    if c.fails == n0:
        c.ok("jargon", "README first screen and each first paragraph "
             "carry no internal ids, typed tokens, ppm or schema ids")

    # ── numbers ────────────────────────────────────────────────────────
    n0 = c.fails
    for rel, t in texts.items():
        body = blank(blank(blank(t, HIST), QUOTE), docblocks.GEN)
        for p in N.paragraphs(body):
            for n in N.numerals(p.ntext):
                if n.cls in RESULT_CLASSES:
                    c.fail("numbers", "%s:%d: results numeral %r outside a "
                           "generated block" % (rel, p.line, n.raw))
    if c.fails == n0:
        c.ok("numbers", "results numerals only inside generated or quote "
             "blocks")

    # ── commands ───────────────────────────────────────────────────────
    n0 = c.fails
    try:
        pairs, singles = clidispatch.dispatch(c.read(
            "crates/hh-cli/src/cli.rs"))
        pkgs = packages(R)
    except OSError as e:
        c.fail("commands", "cannot read cli.rs or the workspace: %s" % e)
        pairs, singles, pkgs = set(), set(), {}
    for rel, t in texts.items():
        for seg in code_segments(t):
            for b in clidispatch.bogus(seg, pairs, singles):
                c.fail("commands", "%s: %r has no dispatch arm" % (rel, b))
            for ln in seg.split("\n"):
                m = re.search(r"\bcargo test\b(.*)", ln)
                if not m:
                    continue
                p = re.search(r"(?:-p|--package)\s+([\w-]+)", m.group(1))
                tt = re.search(r"--test\s+([\w-]+)", m.group(1))
                if p and p.group(1) not in pkgs:
                    c.fail("commands", "%s: no package %s" % (rel, p.group(1)))
                elif p and tt and tt.group(1) not in pkgs[p.group(1)]:
                    c.fail("commands", "%s: package %s has no test target %s"
                           % (rel, p.group(1), tt.group(1)))
        for m in re.finditer(r"(?<![\w./-])scripts/[\w./-]*[\w/]",
                             blank(t, HIST)):
            if not (R / m.group(0)).exists():
                c.fail("commands", "%s: %s does not exist" % (rel, m.group(0)))
    if c.fails == n0:
        c.ok("commands", "every hh command, scripts/ path and cargo test "
             "target resolves")

    # ── anchors ────────────────────────────────────────────────────────
    n0 = c.fails
    cache = {}

    def anchors(rel):
        if rel not in cache:
            cache[rel] = anchors_of(c.read(rel))
        return cache[rel]

    def check_link(src, target, files_too):
        if re.match(r"[a-z][a-z0-9+.-]*:", target):
            return
        path, _, frag = target.partition("#")
        rel = os.path.normpath(os.path.join(os.path.dirname(src), path)) \
            if path else src
        if path and not (R / rel).exists():
            if files_too:
                c.fail("anchors", "%s: link %s does not resolve" % (src, target))
            return
        if frag and rel.endswith(".md") and (R / rel).is_file() and \
                frag.lower() not in anchors(rel):
            c.fail("anchors", "%s: link %s — no anchor #%s in %s"
                   % (src, target, frag, rel))

    nlinks = 0
    for rel, t in texts.items():
        for target in links(blank(t, COMMENT)):
            nlinks += 1
            check_link(rel, target, True)
    for rel in living(R):
        if rel in texts:
            continue
        for target in links(blank(c.read(rel), COMMENT)):
            if "#" in target:
                nlinks += 1
                check_link(rel, target, False)
    for rel, want in PINNED.items():
        if (R / rel).is_file():
            for a in want:
                if a not in anchors(rel):
                    c.fail("anchors", "%s lost the pinned anchor #%s"
                           % (rel, a))
    if (R / "docs/README.md").is_file():  # REQ-LH-023
        heads = re.findall(r"^(#{2,3})\s+(.+?)\s*$",
                           blank(c.read("docs/README.md"), FENCE), re.M)
        h2 = None
        for lvl, h in heads:
            if lvl == "##":
                h2 = h
            elif h == "How documentation changes":
                break
        else:
            h2 = "(no H3)"
        if h2 != "For maintainers":
            c.fail("anchors", "docs/README.md: no H3 'How documentation "
                   "changes' under the H2 'For maintainers'")
    nterms = 0
    try:
        gdoc = json.loads(c.read("scripts/glossary.json"))
        gterms = {e["term"].lower(): e["id"] for e in gdoc["entries"]}
    except (OSError, ValueError, KeyError) as e:
        gterms = None
        c.fail("anchors", "cannot read scripts/glossary.json: %s" % e)
    for rel in TERMS_PAGES:
        if rel not in texts or gterms is None:
            continue
        body = prose(texts[rel])
        linked = set(re.findall(r"glossary\.md#g-([a-z0-9-]+)", body))
        for term in re.findall(r"\*\*([^*\n]+)\*\*", blank(body, SPAN)):
            nterms += 1
            gid = gterms.get(term.strip().lower())
            if gid is None:
                c.fail("anchors", "%s: bold-defined term %r has no glossary "
                       "entry (scripts/glossary.json)" % (rel, term))
            elif gid not in linked:
                c.fail("anchors", "%s: bold-defined term %r does not link "
                       "its glossary entry glossary.md#g-%s" % (rel, term, gid))
    if c.fails == n0:
        c.ok("anchors", "%d link(s) resolve, fragments included; pinned "
             "anchors present; %d defined term(s) are glossary entries"
             % (nlinks, nterms))

    # ── diagrams ───────────────────────────────────────────────────────
    n0 = c.fails
    nd = 0
    for rel, t in texts.items():
        tb = blank(t, HIST)  # same offsets as t: blank() keeps newlines
        for m in FENCE.finditer(tb):
            if m.group(2).strip() != "mermaid":
                continue
            nd += 1
            after = tb[m.end():].lstrip("\n").split("\n", 1)[0]
            errs = mermaid_errors(m.group(3), after)
            if re.match(r"\s*(%%[^\n]*\n\s*)*sequenceDiagram\b", m.group(3)):
                errs += class_errors(m.group(3), known_classes(c))
            for e in errs:
                c.fail("diagrams", "%s:%d: %s" % (
                    rel, tb[:m.start()].count("\n") + 1, e))
    try:
        palette = theme_palettes(c.read("scripts/site/assets/tokens.css"))
    except OSError as e:
        palette = {}
        c.fail("diagrams", "cannot read tokens.css: %s" % e)
    svgs = sorted(str(p.relative_to(R)) for p in (R / "docs/assets").rglob(
        "*.svg")) if (R / "docs/assets").is_dir() else []
    for rel in svgs:
        nd += 1
        for e in svg_errors(R, rel, palette):
            c.fail("diagrams", "%s: %s" % (rel, e))
    if c.fails == n0:
        c.ok("diagrams", "%d diagram(s) within the Mermaid and SVG rules" % nd)

    # ── history ────────────────────────────────────────────────────────
    n0 = c.fails
    st = texts.get("docs/status.md", "")
    regions = list(HIST.finditer(st))
    hh = re.search(r"^## History\s*$", st, re.M)
    hm = regions[0] if len(regions) == 1 else None
    if not hh or not hm or hm.start() < hh.end() or re.search(
            r"^#{1,2}\s", st[hh.end():hm.start()], re.M):
        c.fail("history", "docs/status.md needs exactly one <!-- history:"
               "begin/end --> region, under its ## History heading (%d "
               "found) — another region would exempt new text" % len(regions))
    else:
        lines = region_lines(hm.group(0))
        if not dated_heads(lines):
            c.fail("history", "a History heading is not a dated H3")
        got = tuple(sha(p) for p in history_paras(lines))
        if got != HISTORY_SHA:
            c.fail("history", "History paragraphs differ from %s's "
                   "(%d of %d byte-identical in order)" % (
                       HISTORY_AT[0], sum(a == b for a, b in
                                          zip(got, HISTORY_SHA)),
                       len(HISTORY_SHA)))
    blob = subprocess.run(["git", "-C", str(R), "show", "%s:%s" %
                           HISTORY_AT[:2]], capture_output=True, text=True)
    if blob.returncode == 0:
        src = blob.stdout.split("\n")
        pin = tuple(sha(p) for a, b in HISTORY_AT[2]
                    for p in history_paras(src[a - 1:b]))
        if pin != HISTORY_SHA:
            c.fail("history", "the pinned digests do not derive from %s"
                   % HISTORY_AT[0])
    if c.fails == n0:
        c.ok("history", "%d dated paragraphs byte-identical under History "
             "(%s)" % (len(HISTORY_SHA), "pin re-derived from the blob"
                       if blob.returncode == 0 else "blob absent: pin only"))

    # ── quickstart ─────────────────────────────────────────────────────
    n0 = c.fails
    try:
        readme = (R / "README.md").read_bytes()
    except OSError as e:
        c.fail("quickstart", "README.md unreadable (%s)" % e)
    else:
        errs, derived = quickstart_errors(R, readme)
        for e in errs:
            c.fail("quickstart", e)
    if c.fails == n0:
        c.ok("quickstart", "README blocks byte-identical to %s (%s)" % (
            " and ".join("%s@%s" % (n, at[:8]) for n, at, _ in
                         QUICKSTART_PINS),
            "%d of %d pins re-derived from the blob" % (
                derived, len(QUICKSTART_PINS)) if derived else
            "reference commits absent: pin only"))

    # ── quotes ─────────────────────────────────────────────────────────
    n0 = c.fails
    nq, stmts = 0, statements(R)
    for rel, t in texts.items():
        for m in QUOTE.finditer(t):
            nq += 1
            try:
                want = json_pointer(json.loads(c.read(m.group(1))),
                                    m.group(2))
            except (OSError, ValueError, KeyError, IndexError) as e:
                c.fail("quotes", "%s: quote source %s#%s unreadable (%s)"
                       % (rel, m.group(1), m.group(2), e))
                continue
            got = " ".join(re.sub(r"^\s*>\s?", "", x).strip() for x in
                           m.group(3).strip().split("\n")).strip()
            got = re.sub(r'^"(.*)"$', r"\1", got)
            if got != want:
                c.fail("quotes", "%s: quote of %s#%s is not byte-exact"
                       % (rel, m.group(1), m.group(2)))
        rest = re.sub(r"\s+", " ", re.sub(r"(?m)^\s*>\s?", "", blank(blank(
            blank(t, HIST), QUOTE), docblocks.GEN)))
        for s in stmts:
            if re.sub(r"\s+", " ", s)[:80] in rest:
                c.fail("quotes", "%s: §8.8 statement outside a quote block: "
                       "%r" % (rel, s[:50]))
        if "Holm α" in rest:
            c.fail("quotes", "%s: a §8.8-style statement ('Holm α') outside "
                   "a quote block" % rel)
    if c.fails == n0:
        c.ok("quotes", "%d quote block(s) byte-exact; no §8.8 statement "
             "outside one (%d known)" % (nq, len(stmts)))

    # ── results ────────────────────────────────────────────────────────
    n0 = c.fails
    nb = sum(len(docblocks.GEN.findall(t)) for t in texts.values())
    if nb:
        exp = subprocess.run([sys.executable, str(
            R / "scripts/site/build.py"), "--readme-findings"],
            capture_output=True, text=True)
        if exp.returncode:
            c.fail("results", "build.py --readme-findings failed: %s"
                   % exp.stderr.strip()[-200:])
        else:
            for rel, t in texts.items():
                for prob in docblocks.sync(t, exp.stdout, R, rel)[1]:
                    c.fail("results", "%s: %s" % (rel, prob))
    for rel, t in texts.items():
        for blk in re.findall(r"(?:^\|.*\n?)+", blank(t, FENCE), re.M):
            rows = blk.rstrip("\n").split("\n")
            if len(rows) < 2 or not re.match(r"^\|?\s*:?-{3,}", rows[1]):
                c.fail("results", "%s: table rows %r… have no header row (a "
                       "blank line splits a table)" % (rel, rows[0][:40]))
    if "docs/results/README.md" in texts:
        pubdir = R / "docs/results/publication"
        recs = sorted(p.name for p in pubdir.glob("*.json")) \
            if pubdir.is_dir() else []
        tbl = [b for b in re.findall(r"(?:^\|.*\n?)+",
                                     texts["docs/results/README.md"], re.M)
               if "Publication record" in b.split("\n")[0]]
        cited = re.findall(r"\]\(publication/([^)#\s]+\.json)\)",
                           tbl[0] if tbl else "")
        for r in recs:
            if cited.count(r) != 1:
                c.fail("results", "docs/results/README.md: publication "
                       "record %s listed %d times" % (r, cited.count(r)))
        for r in set(cited) - set(recs):
            c.fail("results", "docs/results/README.md lists %s, which is "
                   "not a committed record" % r)
    if c.fails == n0:
        c.ok("results", "%d generated block(s) equal the export (the "
             "findings block: the home's cards over it); tables "
             "whole; publication rows equal the records" % nb)

    if c.fails:
        print("check-reader-docs: %d failure(s)" % c.fails, file=sys.stderr)
        return 1
    print("check-reader-docs: OK — %d leg(s) green [%s]" % (
        len(LEGS), os.environ.get("CHECK_READER_DOCS_LABEL", R)))
    return 0


def packages(root):
    """{package name: {test target}} over the workspace members."""
    cargo = (root / "Cargo.toml").read_text()
    m = re.search(r"^members\s*=\s*\[(.*?)\]", cargo, re.S | re.M)
    out = {}
    for mem in re.findall(r'"([^"]+)"', m.group(1) if m else ""):
        d = root / mem
        try:
            ct = (d / "Cargo.toml").read_text()
        except OSError:
            continue
        name = re.search(r'^\[package\][^\[]*?^name\s*=\s*"([^"]+)"', ct,
                         re.S | re.M)
        if not name:
            continue
        t = {p.stem for p in (d / "tests").glob("*.rs")} | \
            {p.parent.name for p in (d / "tests").glob("*/main.rs")} | \
            set(re.findall(r'^\[\[test\]\][^\[]*?^name\s*=\s*"([^"]+)"',
                           ct, re.S | re.M))
        out[name.group(1)] = t
    return out


def living(root):
    """Tracked living markdown outside the reader set's exclusions and
    the generated redirect stubs."""
    ls = subprocess.run(["git", "-C", str(root), "ls-files", "*.md"],
                        capture_output=True, text=True).stdout.split()
    out = []
    for rel in ls:
        if rel.startswith(NOT_LIVING) or not (root / rel).is_file():
            continue
        with open(root / rel, encoding="utf-8") as f:
            if f.readline().startswith("<!-- hh-redirect/1"):
                continue
        out.append(rel)
    return out


def statements(root):
    """Every §8.8 statement (``/claims/statement_*``) of the site inputs."""
    try:
        cfg = json.loads((root / "scripts/site/config/inputs.json")
                         .read_text())
    except (OSError, ValueError):
        return []
    out = []
    for i in cfg.get("inputs", []):
        try:
            d = json.loads((root / i["path"]).read_text())
        except (OSError, ValueError, KeyError):
            continue
        cl = d.get("claims") if isinstance(d, dict) else None
        if isinstance(cl, dict):
            out += [v for k, v in sorted(cl.items())
                    if k.startswith("statement") and isinstance(v, str)]
    return sorted(set(out))


def mermaid_errors(body, after):
    lines = [x.strip() for x in body.split("\n") if x.strip()]
    stmts = [x for x in lines if not x.startswith("%%")]
    errs = []
    kind = stmts[0].split()[0] if stmts else ""
    if kind not in MERMAID_KINDS:
        errs.append("diagram type %r is not flowchart, graph or "
                    "sequenceDiagram" % kind)
    if not any(x.startswith("accTitle:") for x in stmts):
        errs.append("no accTitle:")
    if not any(re.match(r"accDescr\s*(:|\{)", x) for x in stmts):
        errs.append("no accDescr")
    if re.search(r"\bclick\b|\bhref\b|%%\{\s*init", body):
        errs.append("uses click, href or %%{init")
    m = re.search(r"%%\s*budget:\s*(\d+)", body)
    budget = int(m.group(1)) if m else MERMAID_CEILING
    nodes, skip = set(), False
    for x in stmts[1:]:
        if re.match(r"accDescr\s*\{", x):
            skip = "}" not in x
            continue
        if skip:
            skip = "}" not in x
            continue
        if kind == "sequenceDiagram":
            m2 = re.match(r"(?:participant|actor)\s+([\w-]+)", x) or \
                re.match(r"([\w-]+)\s*-{1,2}[>x)]{1,2}[+-]?\s*([\w-]+)", x)
            nodes.update(g for g in (m2.groups() if m2 else ()) if g)
            continue
        if re.match(r"(accTitle|accDescr|classDef|class\s|style\s|linkStyle|"
                    r"subgraph|end\b|direction)", x):
            continue
        s = re.sub(r'\[[^\]]*\]|\([^)]*\)|\{[^}]*\}|"[^"]*"|\|[^|]*\|',
                   " ", x)
        s = re.sub(r"[-=.]*[-=]>|<[-=.]+|---|-\.-|&|:::\w+", " ", s)
        nodes.update(re.findall(r"[A-Za-z_]\w*", s))
    if budget > MERMAID_CEILING or len(nodes) > budget:
        errs.append("%d node(s) over the budget %d (ceiling %d)"
                    % (len(nodes), budget, MERMAID_CEILING))
    if not after.strip() or re.match(r"\s*(#|```|~~~|\||<)", after):
        errs.append("no visible text description after the diagram")
    return errs


def known_classes(c):
    """The registered event classes (CC10: one home, classes.rs)."""
    if not hasattr(c, "_classes"):
        try:
            c._classes = set(re.findall(r'\(\s*"([a-z_]+(?:\.[a-z_]+)+)",',
                                        c.read(CLASSES_RS)))
        except OSError:
            c._classes = set()
    return c._classes


def class_errors(body, classes):
    """Each event class a sequence diagram's message label names is a
    registered class (REQ-LC-220)."""
    errs = [] if classes else ["cannot read the class table %s" % CLASSES_RS]
    for x in body.split("\n"):
        lab = x.split(":", 1)[1] if re.match(
            r"\s*[\w-]+\s*-{1,2}[>x)]{1,2}[+-]?\s*[\w-]+\s*:", x) else ""
        for tok in CLASS_TOKEN.findall(lab):
            if classes and tok not in classes:
                errs.append("event class %r is not in %s" % (tok, CLASSES_RS))
    return errs


def marked_blocks(raw, name):
    """Each ``<!-- name:begin -->`` … ``<!-- name:end -->`` block of the bytes
    ``raw``, the two comment lines included, each alone on an LF line."""
    n = re.escape(name.encode("utf-8"))
    return re.findall(rb"^<!-- " + n + rb":begin -->\n.*?^<!-- " + n +
                      rb":end -->$", raw, re.S | re.M)


def quickstart_errors(root, readme, pins=QUICKSTART_PINS):
    """The quickstart leg over README bytes: (errors, pins re-derived)."""
    errs, derived = [], 0
    for name, at, want in pins:
        got = marked_blocks(readme, name)
        if len(got) != 1:
            errs.append("README.md needs exactly one %s block, its begin and "
                        "end comments alone on LF lines (%d found)"
                        % (name, len(got)))
        elif hashlib.sha256(got[0]).hexdigest() != want:
            errs.append("README.md's %s block differs from its bytes at %s "
                        "(sha256 %s…, pinned %s…; ADR-0508)" % (
                            name, at[:8], hashlib.sha256(got[0]).hexdigest()
                            [:12], want[:12]))
        blob = subprocess.run(["git", "-C", str(root), "show",
                               "%s:README.md" % at], capture_output=True)
        if blob.returncode == 0:
            ref = marked_blocks(blob.stdout, name)
            if len(ref) != 1 or hashlib.sha256(ref[0]).hexdigest() != want:
                errs.append("the %s pin does not derive from %s"
                            % (name, at[:8]))
            else:
                derived += 1
    return errs, derived


def theme_palettes(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)  # a comment's "}" ends no block
    out = {}
    for theme, rx in (("light", r':root,\s*\[data-theme="light"\]\s*\{'),
                      ("dark", r'\[data-theme="dark"\]\s*\{')):
        m = re.search(rx + r"(.*?)\}", css, re.S)
        out[theme] = {hex6(h) for h in re.findall(
            r"#[0-9A-Fa-f]{3,8}\b", m.group(1) if m else "")}
    return out


def hex6(h):
    h = h.lstrip("#").upper()
    return "#" + ("".join(ch * 2 for ch in h) if len(h) in (3, 4) else h)[:6]


def svg_errors(root, rel, palette):
    p, errs = root / rel, []
    m = re.search(r"-(light|dark)\.svg$", rel)
    if not m:
        return ["not one half of a -light/-dark pair"]
    twin = rel[:m.start()] + ("-dark.svg" if m.group(1) == "light"
                              else "-light.svg")
    if not (root / twin).is_file():
        errs.append("its pair %s is missing" % twin)
    raw = p.read_bytes()
    if len(raw) > SVG_MAX:
        errs.append("%d bytes over %d" % (len(raw), SVG_MAX))
    try:
        svg = ET.fromstring(raw)
    except ET.ParseError as e:
        return errs + ["does not parse as XML (%s)" % e]

    def local(tag):
        return tag.rsplit("}", 1)[-1]

    kids = [local(k.tag) for k in svg]
    if local(svg.tag) != "svg" or svg.get("role") != "img":
        errs.append('root is not <svg role="img">')
    if "title" not in kids or "desc" not in kids:
        errs.append("no <title> and <desc> children")
    colours = set()
    for el in svg.iter():
        if local(el.tag) in ("script", "foreignObject"):
            errs.append("contains <%s>" % local(el.tag))
        for k, v in el.attrib.items():
            k = local(k)
            if k.lower().startswith("on"):
                errs.append("event attribute %s" % k)
            if k == "href" and not v.startswith("#"):
                errs.append("external reference %s" % v)
            colours.update(re.findall(r"#[0-9A-Fa-f]{3,8}\b", v)
                           if k in ("fill", "stroke", "stop-color", "color",
                                    "style", "flood-color") else ())
        if local(el.tag) == "style" and el.text:
            colours.update(re.findall(r"#[0-9A-Fa-f]{3,8}\b", el.text))
    if re.search(rb"url\(\s*['\"]?(?!#)|@import", raw):
        errs.append("external url() or @import")
    off = sorted({hex6(x) for x in colours} - palette.get(m.group(1), set()))
    if off:
        errs.append("colours outside tokens.css %s: %s" % (m.group(1), off))
    return errs


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: readerdocs.py ROOT", file=sys.stderr)
        sys.exit(2)
    sys.exit(run(sys.argv[1]))
