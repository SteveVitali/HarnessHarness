#!/usr/bin/env python3
"""check-kit — structural checks of the launch kit in docs/launch/ (R8.29;
REQ-LE-101/102/104/105/106/108/110/143/145; note 56 F5, F16–F20; ADR-0487).

The claims trace (scripts/check-claims-trace.sh) owns every numeral, caveat
and lexicon rule on these files; this checker owns what the trace does not
read: that the kit's files exist and are in the documentation map, that the
fact sheet's claim table is the register's K table, that the Show HN body
list keeps its order, that the X skeleton has one slot and one image-record
entry per post with the record's page and selector, that every answer note
links an FAQ heading that exists, that the courtesy note names the pinned
files by hash, and that the triage runbook carries the ratified targets,
the labels and a well-formed correction-record fixture.

    check-kit.py [--root DIR]        exit 0 ok, 1 findings
"""
import argparse
import json
import re
import sys
from pathlib import Path

KIT = "docs/launch"
FILES = ["README.md", "hn-brief.md", "x-thread.md", "courtesy-note.md",
         "answer-notes.md", "triage.md", "as-posted/README.md",
         "github-description.txt"]
MAP_LINKS = ["launch/README.md", "launch/hn-brief.md", "launch/x-thread.md",
             "launch/courtesy-note.md", "launch/answer-notes.md",
             "launch/triage.md", "launch/github-description.txt",
             "launch/as-posted/"]
REPO = "https://github.com/SteveVitali/HarnessHarness"
SITE = "https://stevevitali.github.io/HarnessHarness/"
# REQ-LE-104's ordered content list: each item's required phrases.
BODY = [["not a leaderboard", "K1"],
        ["offline", "API key", "release", "code-only", "NR-10"],
        ["Hugging Face", "lower", "first", "K5"],
        ["three findings", "caveat", "K3", "K9", "K11"],
        ["results site", "write-up", "FAQ", "reproduce guide"],
        ["maintainer"]]
BODY_ALSO = ["coding agents", "gated,", "recorded tickets"]
BRIEF_LINKS = [REPO, SITE, "first-results.md", "docs/faq.md",
               "docs/reproduce-results.md", "/about/#claude-code"]
ANSWERS = ["A%d" % i for i in range(1, 14)]
# Q-L60: note 56 F20's first-week targets, as ratified: (row, target) pairs.
TARGETS = [("Hacker News thread", "first `6` hours"),
           ("days `0` to `7`", "within `24` hours"),
           ("after day `7`", "within `72` hours"),
           ("labelled `claims`", "within `12` hours"),
           ("labelled `claims`", "within `72` hours"),
           ("Security reports", "SECURITY.md"),
           ("Security reports", "within `72` hours in the first week")]
LABELS = ["claims", "reproduce", "launch-feedback", "needs-triage"]
STEPS = ["Record.", "Fix at the source.", "Trace again.",
         "Reply where it was said.", "Add to the write-up."]
FIXTURE_KEYS = ["schema", "recorded_at", "reported_by", "wrong", "right",
                "evidence", "fix", "trace", "replies", "addendum"]
FIXTURE_SCHEMA = "hh-launch-correction/1"
X_MIN, X_MAX = 8, 10


def slug(heading):  # readerdocs.slug: GitHub's heading anchors
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import readerdocs
    return readerdocs.slug(heading)


def section(text, title):
    m = re.search(r"^## %s\s*$(.*?)(?=^## |\Z)" % re.escape(title), text,
                  re.M | re.S)
    return m.group(1) if m else ""


def rows(text, first):
    """Cells of the table rows whose first cell matches ``first``."""
    out = []
    for ln in text.splitlines():
        if ln.startswith("|"):
            c = [x.strip() for x in ln.strip().strip("|").split(" | ")]
            if re.fullmatch(first, c[0]):
                out.append(c)
    return out


def ticks(cell):
    return re.findall(r"`([^`]+)`", cell)


class Kit:
    def __init__(self, root):
        self.root = Path(root)
        self.errs = []
        self.reg = json.loads((self.root / "scripts/claims/register.json")
                              .read_text())
        self.cl = {c["id"]: c for c in self.reg["claims"]}
        self.k = {k["id"]: k for k in self.reg["kit"]}

    def err(self, where, msg):
        self.errs.append("%s: %s" % (where, msg))

    def read(self, rel):
        p = self.root / rel
        return p.read_text() if p.is_file() else ""

    def files(self):
        for f in FILES:
            if not (self.root / KIT / f).is_file():
                self.err(KIT, "missing %s" % f)
        docmap = self.read("docs/README.md")
        for link in MAP_LINKS:
            if "](%s)" % link not in docmap:
                self.err("docs/README.md", "mode map lacks %s" % link)

    def brief(self):
        w, t = KIT + "/hn-brief.md", self.read(KIT + "/hn-brief.md")
        if "Show HN: " not in section(t, "Title") or \
                "`80`" not in section(t, "Title"):
            self.err(w, "title rules lack the prefix or the length")
        if REPO not in section(t, "Submission"):
            self.err(w, "the submission URL is not the repository")
        body = section(t, "Body")
        items = re.findall(r"^\d+\. (.*?)(?=^\d+\. |^\s*$)", body,
                           re.M | re.S)
        if len(items) != len(BODY):
            self.err(w, "body list has %d items, not %d"
                     % (len(items), len(BODY)))
        for i, (item, need) in enumerate(zip(items, BODY), 1):
            item = re.sub(r"\s+", " ", item)
            for n in need:
                if n not in item:
                    self.err(w, "body item %d lacks %r" % (i, n))
        flat = re.sub(r"\s+", " ", body)
        for n in BODY_ALSO:
            if n not in flat:
                self.err(w, "body section lacks %r" % n)
        got = {}
        for c in rows(section(t, "Claim table"), r"K\d+"):
            got[c[0]] = c
        if sorted(got) != sorted(self.k):
            self.err(w, "claim table K rows %s are not the register's %s"
                     % (sorted(got), sorted(self.k)))
        for kid, c in got.items():
            k = self.k.get(kid)
            if len(c) != 5:
                self.err(w, "%s has %d cells, not 5" % (kid, len(c)))
                continue
            if not k:
                continue
            if (k["cl"] or "—") not in c[2]:
                self.err(w, "%s names %r, the register %r"
                         % (kid, c[2], k["cl"]))
            tpl = (self.cl.get(k["cl"]) or {}).get("templates", [])
            for x in ticks(c[3]):
                if x not in tpl:
                    self.err(w, "%s cites %s, not a template of %s"
                             % (kid, x, k["cl"]))
            if tpl and not ticks(c[3]):
                self.err(w, "%s cites none of %s" % (kid, tpl))
            cav = [x for x in k["caveat"] if isinstance(x, str)] or [
                x for x in (self.cl.get(k["cl"]) or {}).get("caveat", [])
                if isinstance(x, str)]
            if cav and not any(x in c[4] for x in cav):
                self.err(w, "%s caveat cell lacks one of %s" % (kid, cav))
        links = section(t, "Links")
        for n in BRIEF_LINKS:
            if n not in links:
                self.err(w, "links lack %s" % n)

    def thread(self):
        w, t = KIT + "/x-thread.md", self.read(KIT + "/x-thread.md")
        m = re.search(r"\]\((\.\./build/reports/launch/[^)]+-kit-images"
                      r"\.json)\)", t)
        rec = {}
        if not m:
            self.err(w, "no kit image record linked")
        else:
            p = (self.root / KIT / m.group(1)).resolve()
            if not p.is_file():
                self.err(w, "kit image record %s missing" % m.group(1))
            else:
                rec = {s["slot"]: s for s in
                       json.loads(p.read_text()).get("images", [])}
                if not rec:
                    self.err(w, "kit image record %s has no images"
                             % m.group(1))
        slots = rows(section(t, "Slots"), r"S\d+")
        n = len(slots)
        if not X_MIN <= n <= X_MAX:
            self.err(w, "%d slots, not %d to %d" % (n, X_MIN, X_MAX))
        if [c[0] for c in slots] != ["S%d" % i for i in range(1, n + 1)]:
            self.err(w, "slots are not S1..S%d in order" % n)
        if m and sorted(rec) != list(range(1, n + 1)):
            self.err(w, "image record slots %s are not 1..%d"
                     % (sorted(rec), n))
        hf_at = None
        for c in slots:
            if len(c) != 6:
                self.err(w, "%s has %d cells, not 6" % (c[0], len(c)))
                continue
            i = int(c[0][1:])
            if c[5] != c[0]:
                self.err(w, "%s image record cell is %r" % (c[0], c[5]))
            ks = re.findall(r"\bK\d+\b", c[2])
            tpl = {x for kid in ks
                   for x in (self.cl.get(self.k.get(kid, {}).get("cl"))
                             or {}).get("templates", [])}
            for x in ticks(c[3]):
                if x not in tpl:
                    self.err(w, "%s cites %s, not a template of %s"
                             % (c[0], x, ks))
            s = rec.get(i)
            if s:
                page = "/" + s["url"].split("HarnessHarness/", 1)[-1] \
                    .split("#")[0]
                if "`%s`" % page not in c[4] or (
                        s["selector"].startswith("#")
                        and "`%s`" % s["selector"] not in c[4]):
                    self.err(w, "%s chart cell %r is not the record's %s %s"
                             % (c[0], c[4], page, s["selector"]))
            if "K5" in ks and hf_at is None:
                hf_at = i
        if slots and "not a leaderboard" not in slots[0][1]:
            self.err(w, "S1 does not say it is not a leaderboard")
        if hf_at is None or hf_at > 4:
            self.err(w, "the HF relationship (K5) is not stated by S4")
        if slots and "links" not in slots[-1][1].lower():
            self.err(w, "the last slot is not the links")

    def answers(self):
        w, t = KIT + "/answer-notes.md", self.read(KIT + "/answer-notes.md")
        faq = self.read("docs/faq.md")
        anchors = {slug(h) for h in re.findall(r"^## (.+?)\s*$", faq, re.M)}
        got = rows(t, r"A\d+")
        if [c[0] for c in got] != ANSWERS:
            self.err(w, "notes are %s, not A1..A13"
                     % [c[0] for c in got])
        for c in got:
            if len(c) != 6:
                self.err(w, "%s has %d cells, not 6" % (c[0], len(c)))
                continue
            a = re.findall(r"\]\(\.\./faq\.md#([^)]+)\)", c[4])
            if len(a) != 1 or a[0] not in anchors:
                self.err(w, "%s FAQ cell %r links no FAQ heading"
                         % (c[0], c[4]))
            ids = re.findall(r"\b(?:K|NR-)\d+\b", c[3])
            if c[3] != "none" and not ids:
                self.err(w, "%s claims cell %r" % (c[0], c[3]))
            for x in ids:
                if x.startswith("K") and x not in self.k:
                    self.err(w, "%s cites unknown %s" % (c[0], x))
            if not c[5].strip():
                self.err(w, "%s has no do-not-say list" % c[0])
        if re.search(r"(?im)^>|^```", t):
            self.err(w, "carries a quoted or fenced reply")

    def courtesy(self):
        w = KIT + "/courtesy-note.md"
        t = self.read(w)
        m = re.search(r"\]\((\.\./build/reports/[^)]+-hf-external-reference"
                      r"\.json)\)", t)
        if not m:
            return self.err(w, "no external-reference record linked")
        rec = json.loads((self.root / KIT / m.group(1)).resolve()
                         .read_text())
        for f in rec["files"]:
            if f["path"] not in t or f["sha256"] not in t:
                self.err(w, "lacks %s with its sha256" % f["path"])
        r = rec["release"]
        for x in (r["id"], r["date"], r["space_commit"][:12]):
            if x not in t:
                self.err(w, "lacks release fact %s" % x)
        for x in ("gap-analysis", "descriptive; not causal",
                  "not a re-run", "new dated record"):
            if x not in t:
                self.err(w, "lacks %r" % x)
        if not re.search(r"at least `72`\s+hours before", t):
            self.err(w, "lacks the 72-hour lead before the first post")

    def triage(self):
        w, t = KIT + "/triage.md", self.read(KIT + "/triage.md")
        tgt = section(t, "Response targets")
        for row, x in TARGETS:
            if not any(row in ln and x in ln for ln in tgt.splitlines()):
                self.err(w, "targets lack %r for %r" % (x, row))
        lab = section(t, "Labels")
        for x in LABELS:
            if "| `%s` |" % x not in lab:
                self.err(w, "labels lack %s" % x)
        cor = section(t, "Correcting a published number or wording")
        for i, x in enumerate(STEPS, 1):
            if not re.search(r"^%d\. \*\*%s\*\*" % (i, re.escape(x)), cor,
                             re.M):
                self.err(w, "protocol step %d is not %r" % (i, x))
        m = re.search(r"^```json correction-record-fixture\n(.*?)^```",
                      cor, re.M | re.S)
        try:
            fx = json.loads(m.group(1)) if m else None
        except ValueError as e:
            fx = None
            self.err(w, "fixture is not JSON: %s" % e)
        if not m:
            self.err(w, "no correction-record fixture")
        elif isinstance(fx, dict):
            if fx.get("schema") != FIXTURE_SCHEMA:
                self.err(w, "fixture schema %r" % fx.get("schema"))
            for k in FIXTURE_KEYS:
                if k not in fx:
                    self.err(w, "fixture lacks %s" % k)
        for x in ("Who answers", "Daily triage readout",
                  "From feedback to work", "First-week outcome record"):
            if not section(t, x):
                self.err(w, "no %r section" % x)

    def refs(self):
        """Every relative link of the kit resolves, and every NR-* id it
        names is a register row."""
        nr = {r["id"] for r in self.reg.get("nr", [])}
        for f in FILES:
            rel = "%s/%s" % (KIT, f)
            t = self.read(rel)
            for x in re.findall(r"\bNR-\d+\b", t):
                if x not in nr:
                    self.err(rel, "names %s, not a register row" % x)
            for link in re.findall(r"\]\(([^)\s]+)\)", t):
                if re.match(r"[a-z]+:", link) or link.startswith("#"):
                    continue
                target = (self.root / rel).parent / link.split("#")[0]
                if not target.exists():
                    self.err(rel, "link %s does not resolve" % link)

    def run(self):
        self.files()
        self.refs()
        self.brief()
        self.thread()
        self.answers()
        self.courtesy()
        self.triage()
        return self.errs


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--root", default=".")
    a = ap.parse_args(argv)
    errs = Kit(a.root).run()
    for e in errs:
        print("check-kit: FAIL %s" % e)
    print("check-kit: %s — %d finding(s)" % ("FAIL" if errs else "ok",
                                             len(errs)))
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
