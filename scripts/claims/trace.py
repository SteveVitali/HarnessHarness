#!/usr/bin/env python3
"""trace — the claims-traceability audit (R8.12; REQ-LE-115…124,
REQ-LA-001/013/018; note 56 F6/F7; ADR-0465). Every numeral on every
public surface resolves through register.json to a value the sentence
engine recomputes, by registered derivations, from a publication-pinned
packet (stdlib; no second formatter — CC1). The eleven LEGS pass only at
zero findings; each run writes an hh-claims-trace/1 record. Operator
texts: --surface KIND=PATH with KIND hn-title | hn-body | x (posts split
by '---') | post. Exit 0 pass/valid, 1 fail/invalid, 2 usage/malformed.
R8.21d (ADR-0477): a history region is skipped only while it matches its
histpin pin intact; each text surface's record entry lists the skipped
regions as ``exempted: [{lines: [begin, end], pin}]``.
"""
import argparse
import datetime
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import histpin as HP  # noqa: E402
import numerals as N  # noqa: E402
import register as RG  # noqa: E402

SCHEMA = "hh-claims-trace/1"
LEGS = ("untraced", "recompute", "may-state", "unpinned", "caveat",
        "external-label", "lexicon", "quote", "length", "marker", "drift")
POST_KINDS = ("hn-title", "hn-body", "x", "post")
WINDOW = 200
GEN = re.compile(r"<!--\s*(findings|result:([\w.-]+)):begin\s*-->(.*?)"
                 r"<!--\s*\1:end\s*-->", re.S)
GEN_LINE = re.compile(r"^-\s+(.*?)\s+<!--\s*([\w.-]+)\s*·\s*"
                      r"([a-z0-9_.]+@\d+)")
ID = re.compile(r"^(CL|NR)-\d\d$")
SITE_LEGS = {"lexicon": "lexicon", "conditional": "lexicon",
             "labels": "external-label", "drift": "drift"}
CODE = ("scripts/claims/trace.py", "scripts/claims/numerals.py",
        "scripts/claims/register.py", "scripts/claims/histpin.py",
        "scripts/site/config/inputs.json",
        "docs/results/site-data/plain.json",
        "scripts/site/config/copy.json",  # R8.24: the README findings
        "scripts/site/hhsite/docblocks.py")  # titles, caption and picks


def sha(b):
    return hashlib.sha256(b).hexdigest()


def lexicon_hits(lex, names, text, word_hits):
    """[(list, phrase)] for each entry of the named lexicon lists found in
    ``text``; an entry's ``near`` limits it to WINDOW characters around a
    match. The one docs/kit matcher: check-reader-docs.sh's ``lexicon``
    leg imports it (R8.19, REQ-LC-240; CC1)."""
    out = []
    for name in names:
        for e in lex.get(name, []):
            e = dict(phrase=e) if isinstance(e, str) else dict(e)
            if isinstance(e.get("not_preceded_by"), str):
                e["not_preceded_by"] = [e["not_preceded_by"]]
            hay = [text[max(0, m.start() - WINDOW):m.end() + WINDOW]
                   for m in re.finditer(e["near"], text, re.I)] \
                if e.get("near") else [text]
            if any(word_hits(e, h) for h in hay):
                out.append((name, e["phrase"]))
    return out


def _norm(t):
    return re.sub(r"\s+", " ", t).strip()


def _git(root, *a):
    return subprocess.run(["git", "-C", str(root)] + list(a),
                          capture_output=True, text=True).stdout.strip()


class Audit(object):
    def __init__(self, root):
        self.root = Path(root).resolve()
        sys.path.insert(0, str(self.root / "scripts" / "site"))
        from hhsite import (packets, publication, sentences, derive,
                            docblocks, publication_relocations as moved)
        self.S, self.D2 = sentences, derive.DERIVATIONS["D-2"]
        self.B = docblocks
        self.reg = sentences.load(self.root)
        self.lex = self.reg.lexicon
        self.doc = json.loads((self.root / RG.REL).read_text())
        if RG.lint(self.doc, self.root, self.reg.templates):
            raise ValueError("register lint: %s" % RG.lint(self.doc, root))
        self.claims = {r["id"]: r for r in self.doc["claims"]}
        self.nr = {r["id"]: r for r in self.doc.get("nr", [])}
        self.kit = {k["cl"]: k for k in self.doc["kit"] if k.get("cl")}
        self.by_tpl = {t: [r for r in self.doc["claims"] if t in
                           r["templates"]] for c in self.doc["claims"]
                       for t in c["templates"]}
        _, inp = packets.load_inputs(
            self.root / "scripts/site/config/inputs.json", self.root)
        self.inputs = {i.id: i for i in inp}
        self.by_path = {i.path: i for i in inp}
        self.pubs, perrs = publication.load_dir(self.root)
        if perrs:
            raise ValueError("publication records: %s" % perrs[:1])
        self.heads = publication.chain_heads(self.pubs)
        self.pins, relocs = {}, moved.load(self.root)
        for rel, d in self.heads.values():  # pins read through relocations
            self.pins[rel] = sha((self.root / rel).read_bytes())
            for i in moved.relocated_inputs(d, relocs.get(rel), self.root):
                if re.match(r"^[0-9a-f]{64}$", str(i.get("sha256", ""))):
                    self.pins[i["path"]] = i["sha256"]
        self.recs = recs = sentences.publication_records(
            self.root, self.inputs, self.pubs)
        self.forms = {}
        for bid in sorted(self.reg.blocks):
            for form in ("string", "short"):
                for s in sentences.render_block(
                        self.reg, bid, self.inputs, recs, form=form) or []:
                    self.forms.setdefault(s.tpl, []).append(s.text)
        self.findings, self.rows, self._vals, self._export = [], [], {}, None
        self.exempt, self.hist = {}, {}

    def _resolve(self, path, ptr):
        inp = self.by_path.get(path)
        out = [inp.doc if inp is not None else json.loads(
            (self.root / path).read_text())]
        for tok in [t for t in ptr.split("/") if t]:
            nxt = []
            for n in out:
                if tok == "*" and isinstance(n, (dict, list)):
                    nxt.extend(n if isinstance(n, list) else n.values())
                elif isinstance(n, list) and tok.isdigit() \
                        and int(tok) < len(n):
                    nxt.append(n[int(tok)])
                elif isinstance(n, dict) and tok in n:
                    nxt.append(n[tok])
            out = nxt
        return out

    def _derive(self, v, der):
        if der == "count":  # a list's length (R8.22a; ADR-0480)
            return str(len(v)) if isinstance(v, list) else ""
        if not isinstance(v, (int, str)) or isinstance(v, bool):
            return ""
        if der == "phase-number":  # "phase-4" → "4" (R8.21d; ADR-0477)
            return "".join(re.findall(r"^phase-(\d+)$", str(v)))
        if der == "verbatim" or not isinstance(v, int):
            return str(v)
        d = self.D2["plain_decimals"](ppm=v)
        return {"D-2.pct": lambda: self.D2["pct"](v, d),
                "D-2.pts": lambda: self.D2["pts"](v, d) + " points",
                "D-2.usd": lambda: self.D2["usd"](v),
                "D-2.p": lambda: "p = " + self.D2["p"](v)}[der]()

    def values(self, cid):
        """A row's admissible (cls, value)s: its registered sentences'
        tokens (the generated sentence governs), else its sources'."""
        if cid not in self._vals:
            texts = []
            if cid in self.nr:
                r = self.nr[cid]
                if (self.root / r["record"]).is_file():
                    texts = [self._derive(x, v["derivation"])
                             for v in r["values"] for x in
                             self._resolve(r["record"], v["pointer"])]
            elif cid in self.claims:
                r = self.claims[cid]
                texts = [t for tid in r["templates"]
                         for t in self.forms.get(tid, [])]
                if not r["templates"]:
                    texts = [self._derive(x, s["derivation"])
                             for s in r["sources"] if s.get("sha256")
                             and (self.root / s["path"]).is_file()
                             for x in self._resolve(s["path"],
                                                    s["pointer"])]
            self._vals[cid] = {(n.cls, n.value) for t in texts
                               for n in N.numerals(t)}
        return self._vals[cid]

    # an ``until`` gate holds when its readout's first Status word is one of
    # these (an acceptance gate's signed state counts; ADR-0512)
    GATE_HOLDS = ("PASSED", "SIGNED")

    def holds(self, cond):
        if "gate" in cond:
            from hhsite import publication  # the one Status reader (ADR-0512)
            gs = publication.gate_status()
            f = self.root / ("docs/build/readouts/%s.md" % cond["gate"])
            tok = gs.readout_status(f.read_text()) if f.is_file() else None
            return bool(tok) and not tok.startswith("*") and \
                gs.status_word(tok) in self.GATE_HOLDS
        if "unit" in cond:
            return cond["unit"] in self.heads
        return self.pinned(cond["pinned"], None) is None

    def pinned(self, path, want):
        """None if committed, == ``want`` and head-pinned (REQ-LA-013)."""
        f = self.root / path
        if "*" in path or not f.is_file():
            return "%s is not committed" % path
        cur = sha(f.read_bytes())
        if want is not None and cur != want:
            return "%s sha256 %s… != register pin" % (path, cur[:12])
        if self.pins.get(path) != cur:
            return "%s is not pinned by a head publication record" % path
        return None

    def caveats(self, row):
        req = self.lex.get("site_required", {}).get("entries", [])
        return [x for c in row.get("caveat", []) for x in ([c] if isinstance(
            c, str) else [e.get("label", "") for e in req
                          if e.get("name") == c["lexicon"]])]

    def find(self, leg, where, msg):
        self.findings.append((leg, where, msg))

    def row(self, surf, line, n, bound, verdict, srcs=()):
        self.rows.append(dict(surface=surf, paragraph=line, token=n.raw,
                              value=n.value, bound=bound, verdict=verdict,
                              sources=list(srcs), **{"class": n.cls}))

    def lexicon(self, where, text, kit):
        names = ["banned", "record_banned", "docs_banned"] + (
            ["site_banned", "kit_banned"] if kit else [])
        for name, phrase in lexicon_hits(self.lex, names, text,
                                         self.S._word_hits):
            self.find("lexicon", where, "%s phrase %r" % (name, phrase))
        for m in re.finditer(r"hf_", text) if kit else ():  # REQ-LE-113
            w = text[max(0, m.start() - WINDOW):m.end() + WINDOW].lower()
            if "planted" not in w or "fixture" not in w:
                self.find("lexicon", where, "hf_ not described as a "
                          "planted TB 2.1 fixture token")

    def gap_language(self, where, text):
        """R8.16 (REQ-LA-107/207/208/209/212), per paragraph."""
        from hhsite import gaplang
        for p in re.split(r"\n\s*\n", text):
            for e in gaplang.errors([p], self.lex["gap_language"]):
                self.find("lexicon", where, e)

    def pinned_history(self, surf, raw):
        """``raw`` with each history region that matches its pin intact
        blanked (newlines kept), and those regions; any other region reads
        as current text (R8.21d; ADR-0477)."""
        ex = []

        def blank(m):
            pin = HP.intact(surf, m.group(0))
            a, n = raw[:m.start()].count("\n") + 1, m.group(0).count("\n")
            ex.extend([{"lines": [a, a + n], "pin": pin}] if pin else [])
            return "\n" * n if pin else m.group(0)
        return HP.HIST.sub(blank, raw), ex

    def text_surface(self, surf, kind, raw):
        self.hist[surf] = [(raw[:m.start()].count("\n") + 1, raw[:m.end()]
                            .count("\n") + 1) for m in HP.HIST.finditer(raw)]
        raw, self.exempt[surf] = self.pinned_history(surf, raw)
        cls = "post" if kind in POST_KINDS else kind
        kit = cls in RG.KIT_KINDS
        if cls == "post" and re.search(r"<!--(?!\s*cl:)|^\s*(```|~~~)",
                                       raw, re.M):
            self.find("marker", surf, "a comment or fence in an operator text")
        for m in GEN.finditer(raw):
            self.generated(surf, cls, raw, m)
        body = GEN.sub(lambda m: "\n" * m.group(0).count("\n"), raw)
        for post in re.split(r"(?m)^---\s*$", body) if kind == "x" \
                else [body]:  # an X post is its own caveat scope
            paras = N.paragraphs(post)
            self.lexicon(surf, " \n".join(N.MARKER.sub(" ", p.text)
                                          for p in paras), kit)
            self.gap_language(surf, "\n\n".join(N.MARKER.sub(
                " ", p.text) for p in paras))
            for p in paras:
                scope = post if cls == "post" else _block(post, p.line)
                self.paragraph(surf, cls, kind, p, scope)
        self.length(surf, kind, N.MARKER.sub("", raw))

    def paragraph(self, surf, cls, kind, p, scope):
        where, pos, spans = "%s:%d" % (surf, p.line), 0, []
        for m in N.MARKER.finditer(p.text):
            ids = [x.strip() for x in m.group(1).split(",") if x.strip()]
            bad = [x for x in ids if not ID.match(x) or (
                x not in self.claims and x not in self.nr)]
            if bad or not ids:
                self.find("marker", where, "unknown or malformed id(s) %s"
                          % (bad or ["(empty)"]))
            if not p.text[pos:m.start()].strip():
                self.find("marker", where, "orphan marker cl:%s"
                          % m.group(1))
            spans.append((pos, m.start(), [x for x in ids if x not in bad]))
            pos = m.end()
        spans.append((pos, len(p.text), None))
        for a, b, ids in spans:
            nums = N.numerals(p.ntext[a:b])
            for n in nums if ids is None else ():
                self.find("untraced", where, "%r is bound to no claim" % n.raw)
                self.row(surf, p.line, n, None, "untraced")
            if ids is not None:
                self.bound(surf, cls, kind, p, where, nums, ids, scope, a, b)

    def bound(self, surf, cls, kind, p, where, nums, ids, scope, a, b):
        text = _norm(N.MARKER.sub(" ", p.text[a:b]))
        vals = set().union(*[self.values(i) for i in ids])
        rows = [self.claims[i] for i in ids if i in self.claims]
        srcs = [s for r in rows for s in r["sources"]] + [
            {k: self.nr[i][k] for k in ("record", "sha256")}
            for i in ids if i in self.nr]
        for n in nums:
            leg = None if (n.cls, n.value) in vals else (
                "recompute" if vals else "untraced")
            if leg:
                self.find(leg, where, "%r does not resolve against %s"
                          % (n.raw, ",".join(ids)))
            self.row(surf, p.line, n, ids, leg or "ok", srcs)
        for i in [i for i in ids if i in self.nr]:
            f, r = self.root / self.nr[i]["record"], self.nr[i]
            for leg, bad, msg in (
                    ("untraced", not f.is_file(), "record absent"),
                    ("unpinned", f.is_file() and sha(f.read_bytes()) !=
                     r["sha256"], "record changed"),
                    ("may-state", r.get("never_headline") and (
                        p.heading or kind == "hn-title"), "never a headline")):
                if bad:
                    self.find(leg, where, "%s: %s" % (i, msg))
        for r in rows:
            if "history" in r.get("regions", []) and not any(
                    a <= p.line <= b for a, b in self.hist.get(surf, [])):
                self.find("may-state", where, "%s: only as dated record "
                          "inside a history region" % r["id"])
            self.stateable(r, cls, where)
            self.claim(r, cls, where, text, nums, scope, p, a)
        if rows:
            ext = any(r.get("external") for r in rows)
            for e in self.S.banned_errors(self.reg, text, external=ext):
                self.find("lexicon", where, e)

    def stateable(self, r, cls, where):
        """may-state + unpinned for one bound CL row (REQ-LA-013/018)."""
        cid, k = r["id"], self.kit.get(r["id"])
        for bad, msg in [(r["may_state"] == "N" and not r.get("until"),
                          "may not be stated"),
                         (cls not in r["surfaces"], "not on %s pages" % cls),
                         (cls in RG.KIT_KINDS and not (k and all(
                             self.holds(c) for c in k["until"])),
                          "no stateable K row")] + [
                (not self.holds(c), "%r unmet" % c) for c in r.get("until",
                                                                    [])]:
            if bad:
                self.find("may-state", where, "%s: %s" % (cid, msg))
        for why in filter(None, (self.pinned(s["path"], s.get("sha256") or
                                             "-") for s in r["sources"])):
            self.find("unpinned", where, "%s: %s" % (cid, why))

    def claim(self, r, cls, where, text, nums, scope, p, off):
        cid, cav, low = r["id"], self.caveats(r), scope.lower()
        if cav and not any(c.lower() in low for c in cav):
            self.find("caveat", where, "%s: none of %r in the %s" % (
                cid, cav, "post" if cls == "post" else "paragraph"))
        cc = self.doc["claude_code"]
        if r.get("names_claude_code") and not (
                any(x in scope for x in cc["link_any"]) or (
                    any(x.lower() in low for x in cc["disclosure_any"]) and
                    any(x.lower() in low for x in cc["non_affiliation_any"]))):
            self.find("caveat", where, "%s names %s without its disclosure "
                      "and non-affiliation sentence (REQ-LE-112)"
                      % (cid, cc["name"]))
        for n in nums if r.get("external") else ():
            win = p.text[max(0, off + n.start - WINDOW):off + n.end + WINDOW]
            if not any(lb and lb in win for lb in cav):
                self.find("external-label", where, "HF figure %r without "
                          "its label within %d characters" % (n.raw, WINDOW))
        if r["templates"]:  # REQ-LE-114/LB-130: registered forms only
            rest, hits = text, 0
            for f in sorted({f for t in r["templates"]
                             for f in self.forms.get(t, [])}, key=len,
                            reverse=True):
                hits += rest.count(f)
                rest = rest.replace(f, " ")
            for c in cav + self.doc["claude_code"]["disclosure_any"]:
                rest = re.sub(re.escape(c), " ", rest, flags=re.I)
            if not hits or re.search(r"\w", rest):
                self.find("quote", where, "%s: not only registered full or "
                          "@short forms (%r)" % (cid, _norm(rest)[:60]))

    def generated(self, surf, cls, raw, m):
        """drift vs the export; recompute vs a fresh render; may-state."""
        where = "%s:%d" % (surf, raw[:m.start()].count("\n") + 1)
        got = [ln for ln in m.group(3).strip().split("\n") if ln.strip()]
        want = self.export_lines(m.group(2))
        # R9.18 (ADR-0519): a frozen block is held to its signed bytes,
        # never to the export
        held = self.B.frozen(surf, m.group(2), m.group(0))
        if held is False:
            self.find("drift", where, "frozen %s block is not its signed "
                      "text" % m.group(1))
        elif held is None and got != want:
            self.find("drift", where, "generated %s block != its export"
                      % m.group(1))
        # R8.24 (ADR-0482): a findings block's card titles and caption are
        # registered copy, not sentences — lexicon and gap language only
        copy = set(want) - set(self.export_lines("")) \
            if m.group(2) is None else set()
        texts = []
        for ln in got:
            if ln in copy:
                texts.append(ln.strip("*"))
                continue
            g = GEN_LINE.match(ln)
            tpl = g.group(3) if g else "?"
            ok = g is not None and (
                g.group(1) in self.forms.get(tpl, []) or held is not None
                and g.group(1) == self.direct(m.group(2), tpl))
            if not ok:
                self.find("recompute", where, "generated line is not a "
                          "registered render: %r" % ln[:60])
            if tpl not in self.by_tpl:
                self.find("untraced", where, "%s: no register row" % tpl)
            for r in self.by_tpl.get(tpl, []):
                self.stateable(r, cls, where)
            texts.append(g.group(1) if g else ln)
            for n in N.numerals(N.paragraphs(texts[-1])[0].ntext):
                self.row(surf, where, n, ["generated:%s" % tpl],
                         "ok" if ok else "recompute")
        self.lexicon(where, "\n".join(texts), cls in RG.KIT_KINDS)
        self.gap_language(where, "\n\n".join(texts))

    def direct(self, bid, tpl):
        """Block ``bid``'s registered template ``tpl`` rendered from the
        block's inputs even when the block now selects another: a frozen
        line's template may have a successor (R9.18; ADR-0519). None when
        the block does not list it or it does not render."""
        b = self.reg.blocks.get(bid, {})
        docs = self.S._docs(self.reg, b, self.inputs, self.recs) \
            if any(tpl in alts for alts in [b.get("headline", []),
                                            *b.get("details", [])]) else None
        try:
            return docs and self.S.render_template(self.reg, tpl, docs).text
        except self.S.Refusal:
            return None

    def export_lines(self, bid):
        if self._export is None:
            plain = json.loads((self.root / "docs/results/site-data/"
                                "plain.json").read_text())["body"]
            bound = self.S.record_bound(self.root, list(self.inputs.values()),
                                        self.pubs)
            self._export = self.S.readme_findings(plain, bound).strip() \
                .split("\n")
        if bid is None:  # the README findings block (R8.24; ADR-0482)
            return self.B.findings_lines(self.root,
                                         "\n".join(self._export))[0]
        return [ln for ln in self._export
                if not bid or "<!-- %s · " % bid in ln]

    def length(self, surf, kind, text):
        t, posts = text.strip(), re.split(r"(?m)^---\s*$", text)
        for over, msg in ((kind == "hn-title" and len(t) > 80, "HN title > "
                           "80 characters"), (kind == "hn-body" and
                                              len(t.split()) > 300,
                                              "HN body > 300 words")) + tuple(
                (kind == "x" and N.x_weight(x.strip()) > 280,
                 "X post #%d > 280 weighted characters" % i)
                for i, x in enumerate(posts, 1)):
            if over:
                self.find("length", surf, msg)

    def site(self, out):
        """check-site recomputes generated regions; other numerals need a
        registered label. Returns the build's digest."""
        import hhsite.sitepages as sp
        labels = [v for k, v in vars(sp).items() if k.endswith("_LABEL")
                  and isinstance(v, str)] + [
            e.get("label", "") for e in self.lex.get(
                "site_required", {}).get("entries", [])]
        subprocess.run([sys.executable, str(self.root / "scripts/site/"
                                            "build.py"), "--out", str(out),
                        "--profile", "public"], check=True,
                       capture_output=True)
        digest = []
        for f in sorted(Path(out).rglob("*")):
            if f.is_file():
                rel = str(f.relative_to(out))
                digest.append("%s %s" % (rel, sha(f.read_bytes())))
                if f.suffix in (".html", ".svg"):
                    self.html_surface("site/" + rel, f.read_text(), labels)
        r = subprocess.run(["bash", str(self.root / "scripts/check-site.sh"),
                            "--profile", "public", str(self.root), str(out)],
                           capture_output=True, text=True)
        hits = re.findall(r"FAIL \[([\w-]+)\] (.*)", r.stderr)
        for leg, msg in hits:
            self.find(SITE_LEGS.get(leg, "recompute"), "site",
                      "check-site [%s] %s" % (leg, msg))
        if r.returncode and not hits:
            self.find("recompute", "site", "check-site exited %d: %s"
                      % (r.returncode, r.stderr.strip()[-120:]))
        return sha("\n".join(digest).encode())

    def html_surface(self, surf, html, labels):
        tp = SiteText()
        tp.feed(html)
        for i, seg in enumerate(tp.free):
            t = _norm(seg)
            for lb in labels:
                t = t.replace(lb, " " * len(lb)) if lb else t
            for n in N.numerals(t):
                self.find("untraced", "%s#%d" % (surf, i), "%r outside a "
                          "generated region or registered label" % n.raw)
                self.row(surf, i, n, None, "untraced")


def _block(text, line):
    """The raw source lines of the paragraph that starts at ``line``."""
    return re.split(r"\n\s*\n", "\n".join(text.split("\n")[line - 1:])
                    .strip("\n"), 1)[0]


class SiteText(HTMLParser):
    """Visible text outside generated regions, one string per block.
    R8.13: a chart's axis group (data-axis) and its <desc data-desc> are
    generated regions — check-site's chart audit recomputes the ticks
    from the axis registry and the desc from the figure's data table.
    R8.15: the disclosure's note count (data-count) — leg 17 recomputes
    it from the disclosure's entries."""
    GENERATED = ("data-src", "data-inputs", "data-tpl", "data-slot",
                 "data-label-srcs", "data-axis", "data-desc",
                 "data-count")  # R8.15: leg 17 recomputes the count
    BLOCKS = ("p", "li", "td", "th", "h1", "h2", "h3", "h4", "figcaption",
              "summary", "dt", "dd", "title", "desc", "caption", "div")

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.free, self.stack, self.cur = [], [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        gen = any(k in a for k in self.GENERATED) or tag in (
            "script", "style") or "verbatim" in (a.get("class") or "").split()
        self.stack.append((tag, bool(gen or (self.stack and
                                             self.stack[-1][1]))))
        self.free.extend(a[k] for k in ("aria-label", "alt", "title")
                         if a.get(k) and not self.stack[-1][1])
        if tag in self.BLOCKS:
            self._flush()

    def handle_endtag(self, tag):
        while self.stack and self.stack.pop()[0] != tag:
            continue
        if tag in self.BLOCKS:
            self._flush()

    def handle_data(self, d):
        self.cur.extend([] if self.stack and self.stack[-1][1] else [d])

    def _flush(self):
        self.free.extend([t for t in ["".join(self.cur)] if t.strip()])
        self.cur = []


def inputs_of(au):
    """Every file a verdict depends on, with sha256: register, lexicon,
    sentence registry, the tool, site inputs and site-data, register
    sources, NR records, gate readouts and publication records."""
    paths = {RG.REL, "scripts/claims-lexicon.json", au.S.REGISTRY_REL}
    paths |= set(CODE) | {i.path for i in au.inputs.values()}
    paths |= {s["path"] for r in au.claims.values() for s in r["sources"]
              if "*" not in s["path"]}
    paths |= {r["record"] for r in au.nr.values()}
    paths |= {"docs/build/readouts/%s.md" % c["gate"]
              for r in list(au.claims.values()) + au.doc["kit"]
              for c in r.get("until", []) if "gate" in c}
    paths |= {rel for rel, _ in au.pubs}
    return [{"path": p, "sha256": sha((au.root / p).read_bytes())
             if (au.root / p).is_file() else None} for p in sorted(paths)]


def default_surfaces(au):
    found = {(kind, f) for kind, pats in au.doc["surfaces"].items()
             if kind != "site" for pat in pats for f in au.root.glob(pat)
             if f.is_file()}
    return [(k, str(f.relative_to(au.root)), f) for k, f in sorted(found)]


def verify(root, rec_path):
    """valid iff every listed surface and input hashes the same and no
    default surface, input or publication record was added."""
    rec = json.loads(Path(rec_path).read_text())
    if rec.get("schema") != SCHEMA:
        return ["not an %s record" % SCHEMA]
    root, bad = Path(root).resolve(), []
    kinds = set(json.loads((root / RG.REL).read_text())["surfaces"])
    files = rec["inputs"] + [s for s in rec["surfaces"]
                             if s["kind"] in kinds - {"site"}]
    for e in files:
        f = root / e["path"]
        if (sha(f.read_bytes()) if f.is_file() else None) != e["sha256"]:
            bad.append("%s changed" % e["path"])
    have = {e["path"] for e in files}
    bad.extend("%s was added" % p for p in sorted(
        str(f.relative_to(root)) for f in
        (root / "docs/results/publication").glob("*.json")) if p not in have)
    try:
        au = Audit(root)
    except (OSError, ValueError, KeyError) as e:
        return bad + ["the inputs no longer load: %s" % e]
    bad.extend("%s was added" % p for p in
               [r for _, r, _ in default_surfaces(au) if rec["defaults"]] +
               [e["path"] for e in inputs_of(au)] if p not in have)
    for s in [s for s in rec["surfaces"] if s["kind"] == "site"]:
        with tempfile.TemporaryDirectory() as td:
            if au.site(Path(td) / "site") != s["sha256"]:
                bad.append("the public site build changed")
    return sorted(set(bad))


def run(args):
    au = Audit(args.root)
    picks = [] if args.no_default else default_surfaces(au)
    for spec in args.surface:
        kind, _, path = spec.rpartition("=")
        if (kind or "post") not in POST_KINDS:
            raise ValueError("--surface kind %r" % kind)
        picks.append((kind or "post", Path(path).name, Path(path)))
    surfaces = []
    for kind, rel, f in picks:
        raw = f.read_bytes()
        au.text_surface(rel, kind, raw.decode("utf-8"))
        surfaces.append({"kind": kind, "path": rel, "sha256": sha(raw),
                         "exempted": au.exempt[rel]})
    site = not (args.no_default or args.no_site)
    if site:
        with tempfile.TemporaryDirectory() as td:
            surfaces.append({"kind": "site", "path": "public build",
                             "sha256": au.site(Path(td) / "site")})
    for f in au.findings:
        print("claims-trace: FAIL [%s] %s %s" % f, file=sys.stderr)
    counts = {x: len([f for f in au.findings if f[0] == x]) for x in LEGS}
    failed = [x for x in LEGS if counts[x]]
    print("".join("claims-trace: ok   [%s]\n" % x for x in LEGS
                  if not counts[x]), end="")
    commit = _git(au.root, "rev-parse", "HEAD") or "0" * 40
    dirty = bool(_git(au.root, "status", "--porcelain"))
    now = datetime.datetime.now(datetime.timezone.utc)
    rec = {"schema": SCHEMA, "commit": commit, "dirty": dirty,
           "defaults": not args.no_default,
           "recorded_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
           "complete": site and not dirty, "surfaces": surfaces,
           "inputs": inputs_of(au), "rows": au.rows, "legs": counts,
           "verdict": "fail{%s}" % ",".join(failed) if failed else "pass"}
    out = Path(args.out or au.root / "docs/build/reports/launch")
    out.mkdir(parents=True, exist_ok=True)
    p = out / ("%s-claims-trace-%s.json" % (now.strftime("%Y-%m-%d"),
                                            commit[:8]))
    p.write_text(json.dumps(rec, indent=1, sort_keys=True,
                            ensure_ascii=False) + "\n")
    print("claims-trace: %s — %d numeral(s), %d surface(s); record %s"
          % ("FAIL [%s]" % ", ".join(failed) if failed else "OK",
             len(au.rows), len(surfaces), p))
    return 1 if failed else 0


def render(spec):
    """Marker-free paste text with character, weighted and word counts."""
    kind, _, path = spec.rpartition("=")
    text = re.sub(r"[ \t]+\n", "\n", N.MARKER.sub(
        "", Path(path).read_text())).strip() + "\n"
    sys.stdout.write(text)
    print("".join("claims-trace: render #%d — %d characters, %d weighted, "
                  "%d words\n" % (i, len(t.strip()), N.x_weight(t.strip()),
                                  len(t.split())) for i, t in enumerate(
        re.split(r"(?m)^---\s*$", text) if kind == "x" else [text], 1)),
        end="", file=sys.stderr)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="trace.py")
    ap.add_argument("--surface", action="append", default=[])
    for opt in ("--render", "--verify-record", "--out"):
        ap.add_argument(opt)
    for opt in ("--no-default", "--no-site"):
        ap.add_argument(opt, action="store_true")
    ap.add_argument("root", nargs="?", default=str(HERE.parent.parent))
    args = ap.parse_args(argv)
    try:
        if args.render:
            return render(args.render)
        if args.verify_record:
            bad = verify(args.root, args.verify_record)
            print("".join("claims-trace: invalid — %s\n" % b for b in bad)
                  + "claims-trace: record %s" % ("invalid" if bad
                                                  else "valid"))
            return 1 if bad else 0
        return run(args)
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) \
            as e:
        print("claims-trace: malformed input — %s" % e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
