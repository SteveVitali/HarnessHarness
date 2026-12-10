#!/usr/bin/env python3
"""test_scope.py — R8.11 the single "Scope & caveats" disclosure and the
P4-C block order (REQ-LB-009, 115…121, REQ-LA-016; note 47 F10–F12).
Legs: suffix (lexicon == FIRST_PASS_LABEL == hh-runner FP_CLAIM_LABEL,
REQ-LB-117), map, entries (D-11: no source dropped, suffix once, the
REQ-LA-016 sentence as the spec row spells it, negation never merged),
markup, apply (stamps outside; absent/non-results pages untouched;
input bytes unchanged — REQ-LB-119/120), once (clause-bounded counting)
and p4c-order (headline, §8.8 pair, details, Full record — REQ-LB-121).
Exit 0 green, 1 a leg failed."""
import json
import re
import sys
import tempfile
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
ROOT = SITE.parent.parent
sys.path.insert(0, str(SITE))

from hhsite import scope, sitepages  # noqa: E402
import build  # noqa: E402

fails = 0
LEX = json.loads((ROOT / "scripts/claims-lexicon.json").read_text())
LMAP = json.loads((SITE / "config/sentences.json").read_text())["labels"]
SFX = scope.suffixes(LEX)


def ok(name, msg=""):
    print("test_scope: ok [%s]%s" % (name, (" " + msg) if msg else ""))


def fail(name, msg):
    global fails
    fails += 1
    print("test_scope: FAIL [%s] %s" % (name, msg), file=sys.stderr)


def _ctx():
    inputs, _digest, bodies = build.emit_bodies()
    claims = json.loads(bodies["claims.json"])["body"]
    return {i.id: i for i in inputs}, claims


def leg_suffix():
    rs = (ROOT / "crates/hh-runner/src/fp_results.rs").read_text()
    m = re.search(r'pub const FP_CLAIM_LABEL: &str =\s*"((?:[^"\\]|\\.)*)"',
                  rs, re.S)
    rust = re.sub(r"\\\n\s*", "", m.group(1)) if m else None
    if SFX != [sitepages.FIRST_PASS_LABEL] or rust != SFX[0]:
        fail("suffix", "lexicon %r / sitepages / hh-runner %r differ"
             % (SFX, rust))
    else:
        ok("suffix", "lexicon == FIRST_PASS_LABEL == FP_CLAIM_LABEL")


def leg_map():
    gold = {"": ["page"], "about/": None, "external/": None,
            "glossary/": None, "archive/phase-4-2026-11-28/": None,
            "phase-1/trial/fix-git/": ["page"],
            "phase-2/fp/noise/": ["page", "p2-fp", "first-pass", "pipeline",
                                  "design"],
            "phase-2/fp/trial/x/": ["page", "first-pass"],
            "phase-2/pilot/": ["page"]}
    bad = {p: scope.page_groups(LMAP, p) for p, w in gold.items()
           if scope.page_groups(LMAP, p) != w}
    unknown = {g for gs in LMAP["pages"].values() for g in gs} \
        - set(LMAP["groups"])
    if bad or unknown:
        fail("map", "%r; unknown groups %s" % (bad, sorted(unknown)))
    else:
        ok("map", "exact keys, '*' prefixes, non-results pages unmapped")


def leg_entries(inputs, claims):
    items = scope.sources(LMAP, "phase-4/", inputs, claims, vars(sitepages))
    ents = scope.entries(LMAP, items, SFX)
    texts = [e["text"] for e in ents]
    bad = []
    if len(ents) >= len(items) or len(set(texts)) != len(texts):
        bad.append("%d items → %d entries: no merge, or a repeat"
                   % (len(items), len(ents)))
    if {r for e in ents for r in e["sources"]} != {r for _t, r, _s, _g
                                                   in items}:
        bad.append("a label source was dropped")
    if texts.count(SFX[0]) != 1 or sum(SFX[0] in t for t in texts) != 1:
        bad.append("the first-pass suffix is not shown exactly once")
    row = next(x for x in (ROOT / "docs/program/launch/launch-spec.md")
               .read_text()
               .splitlines() if x.startswith("| REQ-LA-016 |"))
    if '"%s"' % sitepages.MODEL_IDENTITY_LABEL not in row or not any(
            sitepages.MODEL_IDENTITY_LABEL in t for t in texts):
        bad.append("REQ-LA-016 sentence absent or not the spec row's")
    if [e["text"] for e in ents if e["summary"]] != [
            claims["labels"]["card_state"], claims["labels"]["evidence_class"]]:
        bad.append("summary entries are not the card state + evidence class")
    neg = scope.entries(
        {"groups": {"g": {"applies": "page", "src": []}}},
        [("parity verified", "a", None, "g"),
         ("not parity verified", "b", None, "g")], SFX)
    if len(neg) != 2:
        bad.append("negation fixture merged")
    if bad:
        fail("entries", "; ".join(bad))
    else:
        ok("entries", "/phase-4/ %d sources → %d entries; suffix once; "
           "negation never merged" % (len(items), len(ents)))
    return items, ents


def leg_markup(items, ents, claims):
    box = scope.disclosure(ents, items, "<dl class=\"terms\"></dl>")
    bad = []
    if box.count('<details class="scope"') != 1 or " open" in box:
        bad.append("not one collapsed details.scope")
    summ = box[box.index("<summary>"):box.index("</summary>")]
    if "%s</span>" % claims["labels"]["evidence_class"] not in summ:
        bad.append("evidence class not in the summary")
    n = len(re.findall(r'<span class="scope-entry" data-label-srcs="[^"]+" '
                       r'data-xform="(none|D-10:head|D-10:suffix)" '
                       r'data-applies="[^"]+"', box))
    if n != len(ents):
        bad.append("%d annotated entries for %d" % (n, len(ents)))
    rec = box[box.index('data-region="record"'):]
    if any(sitepages.ESC(t) not in rec for t, _r, _s, _g in items):
        bad.append("a verbatim label string is missing from the Full record")
    if bad:
        fail("markup", "; ".join(bad))
    else:
        ok("markup", "collapsed, evidence class in summary, annotated "
           "entries, verbatim Full record")


def leg_apply(inputs, claims):
    raw = {k: i.raw for k, i in inputs.items()}
    banner = ('<div class="banner"><div class="shell"><span class="micro">'
              'x</span><span class="stamp withheld">fixture</span></div>'
              '</div>')
    live = banner + '<main class="shell"><h1 class="display-2">P</h1><p>'
    absent = banner + ('<main class="shell"><h1 class="display-2">P</h1>'
                       '<div class="absent">')
    args = (LMAP, SFX, inputs, claims, vars(sitepages))
    got = scope.apply(live, "phase-3/", *args)
    bad = []
    if '<span class="micro">x</span>' in got or \
            got.index("</details>") > got.index('class="stamp') or \
            got.count('<details class="scope"') != 1:
        bad.append("results banner not replaced with stamps kept outside")
    if scope.apply(absent, "phase-3/", *args) != absent or \
            scope.apply(live, "about/", *args) != live:
        bad.append("an absent or non-results page was changed")
    if any(i.raw != raw[k] for k, i in inputs.items()):
        bad.append("an input's bytes changed (display-time only)")
    if bad:
        fail("apply", "; ".join(bad))
    else:
        ok("apply", "results banner → disclosure; absent/non-results "
           "untouched; packets unchanged")


def leg_once():
    v = ("Scope\nfinite-manifest scope\nthe finite-manifest scope of x\n"
         "a — finite-manifest scope; b\nallowlisted agent network")
    gold = [(scope.bounded_count("finite-manifest scope", v), 2),
            (scope.bounded_count("allowlisted", v), 0),
            (scope.bounded_count("allowlisted agent network", v), 1)]
    if any(g != w for g, w in gold):
        fail("once", repr(gold))
    else:
        ok("once", "clause-bounded counting (D-11's boundary)")


def leg_p4c_order():
    with tempfile.TemporaryDirectory(prefix="hh-scope.") as td:
        inputs, digest, bodies = build.emit_bodies()
        sitepages.build(Path(td), inputs, digest, bodies, profile="internal",
                        publications=build.load_publications(inputs))
        h = (Path(td) / "phase-4/index.html").read_text()
    bad = []
    for bid in ("p4c-confirm-completion", "p4c-confirm"):
        i = h.index('data-result="%s"' % bid)
        sec = h[i:h.index("</section>", i)]
        marks = [sec.find('data-role="headline"'),
                 sec.find('<blockquote class="verbatim"'),
                 sec.rfind('<div class="plain-region">'),
                 sec.find('<details class="record" data-region="record">')]
        if -1 in marks or marks != sorted(marks):
            bad.append("%s: order %r" % (bid, marks))
        head = h[h.rfind("<h2>", 0, i):i]  # the block's heading → block
        if '<div class="verdict-row">' not in head or "<details" in head:
            bad.append("%s: verdict stamp not before the block, outside "
                       "every collapsed region" % bid)
    if h.index('data-result="p4c-confirm-completion"') > \
            h.index('data-result="p4c-confirm"'):
        bad.append("the completion block does not lead")
    if bad:
        fail("p4c-order", "; ".join(bad))
    else:
        ok("p4c-order", "headline, §8.8 pair, details, Full record; "
           "completion first; stamps outside")


def main():
    inputs, claims = _ctx()
    leg_suffix()
    leg_map()
    items, ents = leg_entries(inputs, claims)
    leg_markup(items, ents, claims)
    leg_apply(inputs, claims)
    leg_once()
    leg_p4c_order()
    print("test_scope: %s" % ("FAIL" if fails else "OK"))
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
