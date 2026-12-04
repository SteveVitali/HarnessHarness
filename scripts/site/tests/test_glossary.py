#!/usr/bin/env python3
"""test_glossary.py — R8.11 the single glossary source (REQ-LB-123…126,
REQ-LH-022; note 47 F13). Legs: schema (hh-glossary/1, the F13 required
set, short rules; broken copies refused at load), lookup (exact over
family), markup (anchor + title + describedby; titles elsewhere; no
script) and docs (only the marked block of docs/glossary.md is
generated; drift reported; a missing file is a typed n/a; R8.20: grouped
by family, and the note 52 §D3.5 entry set required). Exit 0/1."""
import copy
import json
import sys
import tempfile
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
ROOT = SITE.parent.parent
sys.path.insert(0, str(SITE))

from hhsite import glossary, values  # noqa: E402

fails = 0


def ok(name, msg=""):
    print("test_glossary: ok [%s]%s" % (name, (" " + msg) if msg else ""))


def fail(name, msg):
    global fails
    fails += 1
    print("test_glossary: FAIL [%s] %s" % (name, msg), file=sys.stderr)


DOC = json.loads((ROOT / glossary.GLOSSARY_REL).read_text())
LEX = json.loads((ROOT / "scripts/claims-lexicon.json").read_text())


def _refused(mut):
    doc = copy.deepcopy(DOC)
    mut(doc)
    try:
        glossary.load(ROOT, doc=doc, lexicon=LEX)
    except values.Refusal:
        return True
    return False


def _entry(doc, eid):
    return next(e for e in doc["entries"] if e["id"] == eid)


def leg_schema():
    gl = glossary.load(ROOT)
    missing = [r for r in glossary.REQUIRED + glossary.REQUIRED_DOCS
               if r not in gl.entries]
    if missing:
        fail("schema", "required entries missing: %s" % missing)
    cases = {
        "short over 200": lambda d: _entry(d, "ppm").update(
            short="x" * 201),
        "'#n' in a short": lambda d: _entry(d, "ppm").update(
            short="ppm, the #1 unit"),
        "bare G<n>": lambda d: _entry(d, "id-adr").update(
            short="ADR-: decided at G7"),
        "bare S<n>": lambda d: _entry(d, "id-adr").update(
            short="ADR-: decided at S5"),
        "plain_banned 'tie'": lambda d: _entry(d, "holm").update(
            short="Holm: a tie breaker"),
        "required entry dropped": lambda d: d["entries"].remove(
            _entry(d, "pass-at-k")),
        "duplicate id": lambda d: d["entries"].append(
            copy.deepcopy(_entry(d, "ppm"))),
        "unknown family": lambda d: _entry(d, "ppm").update(family="misc"),
        "bad match": lambda d: _entry(d, "ppm").update(match={"x": 1}),
        "dangling see_also": lambda d: _entry(d, "ppm").update(
            see_also=["nope"]),
        "wrong schema": lambda d: d.update(schema="hh-glossary/2"),
        # R8.20 (REQ-LC-228; note 52 §D3.5): the docs entry set and the
        # docs lexicon, which docs/glossary.md is read against
        "docs entry dropped (slot, experiment sense)": lambda d: d[
            "entries"].remove(_entry(d, "slot-experiment")),
        "docs entry dropped (card state)": lambda d: d["entries"].remove(
            _entry(d, "state-restricted")),
        "docs_banned in a long": lambda d: _entry(d, "replay").update(
            long="Replay is equivalent to the original run."),
    }
    loose = [k for k, m in cases.items() if not _refused(m)]
    if loose:
        fail("schema", "not refused at load: %s" % loose)
    # a namespaced id (GATE-G39) is not a bare G<n>
    if _refused(lambda d: _entry(d, "id-gate").update(
            short="GATE-: an operator review point, e.g. GATE-G39")):
        fail("schema", "a namespaced GATE-G<n> was refused")
    if not fails:
        ok("schema", "%d entries; required set; %d broken copies refused"
           % (len(gl.entries), len(cases)))


def leg_lookup():
    gl = glossary.load(ROOT)
    gold = {
        "unavailable{h_side_verdicts_absent}": "unavailable",
        "withheld": "withheld",
        "refused": "refused",
        "w4x_unmetered": "w4x-unmetered",
        "not_computed": "not-computed",
        "inconclusive{unresolved_cell}": "inconclusive",
        "GATE-G39": "id-gate",
    }
    got = {t: (gl.lookup(t) or {}).get("id") for t in gold}
    bad = {t: (got[t], w) for t, w in gold.items() if got[t] != w}
    for t in ("unknown_token", "", None, "withheldx"):
        if gl.lookup(t) is not None:
            bad[repr(t)] = "resolved"
    tok = gl.token_entry("withheld — unavailable{h_side_verdicts_absent}")
    if tok[0] != "withheld" or tok[1]["id"] != "withheld":
        bad["token_entry"] = tok[0]
    if bad:
        fail("lookup", repr(bad))
    else:
        ok("lookup", "exact over family; '{' prefixes cover bare names")


def leg_markup():
    gl = glossary.load(ROOT)
    page = ('<p class="plain">x <code class="tok" data-slot="v">'
            'unavailable{h_side_verdicts_absent}</code> y</p>'
            '<td><span class="absent-token">not_computed — (none)</span>'
            '</td><code class="tok">zzz_unknown</code>')
    out, used = glossary.link(gl, page, "../")
    short = gl.entries["unavailable"]["short"]
    want = ('<a class="gloss" href="../glossary/#g-unavailable" title="%s" '
            'aria-describedby="gl-unavailable"><code class="tok" '
            'data-slot="v">unavailable{h_side_verdicts_absent}</code></a>'
            % glossary.ESC(short))
    bad = []
    if want not in out:
        bad.append("plain token anchor")
    if 'title="%s"' % glossary.ESC(gl.entries["not-computed"]["short"]) \
            not in out:
        bad.append("absent-token title")
    if '<code class="tok">zzz_unknown</code>' not in out or \
            out.count('class="gloss"') != 1:
        bad.append("an unknown token must stay bare for the gloss leg")
    if used != ["unavailable", "not-computed"]:
        bad.append("used %r" % used)
    terms = glossary.terms_html(gl, used)
    if 'id="gl-unavailable"' not in terms or "<script" in out + terms:
        bad.append("term list / no script")
    body = glossary.page_body(gl)
    if any('id="g-%s"' % i not in body for i in gl.entries):
        bad.append("/glossary/ lacks an entry anchor")
    if bad:
        fail("markup", "; ".join(bad))
    else:
        ok("markup", "anchor + title + describedby; titles elsewhere; "
           "/glossary/ anchors every entry")


def leg_docs():
    gl = glossary.load(ROOT)
    bad = []
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "glossary.md"
        if not glossary.sync_docs(gl, p, check=True).startswith("n/a{"):
            bad.append("missing file is not a typed n/a")
        prose = "# Glossary\n\nLiving prose.\n\n%s\nstale\n%s\n\nMore prose.\n" \
            % (glossary.BEGIN, glossary.END)
        p.write_text(prose)
        if glossary.sync_docs(gl, p, check=True) is None:
            bad.append("stale block not reported as drift")
        if glossary.sync_docs(gl, p) is not None:
            bad.append("rewrite refused")
        t = p.read_text()
        if not t.startswith("# Glossary\n\nLiving prose.") or \
                not t.endswith("More prose.\n") or "stale" in t:
            bad.append("prose outside the block changed")
        if glossary.sync_docs(gl, p, check=True) is not None:
            bad.append("regenerated block still drifts")
        if any('<a id="g-%s"></a>' % i not in t for i in gl.entries):
            bad.append("docs anchors do not match the site's g-<id>")
        # R8.20 (note 52 §D3.5): grouped by family, in the site's order
        heads = [x[4:] for x in t.split("\n") if x.startswith("### ")]
        want = [glossary.FAMILY_NAMES[f] for f in glossary.FAMILIES
                if any(e["family"] == f for e in gl.doc["entries"])]
        if heads != want:
            bad.append("block not grouped by family: %s" % heads)
        for f in glossary.FAMILIES:
            sect = t.split("### %s\n" % glossary.FAMILY_NAMES[f])[-1] \
                .split("### ")[0]
            for e in gl.doc["entries"]:
                if e["family"] == f and '"g-%s"' % e["id"] not in sect:
                    bad.append("%s outside its family heading" % e["id"])
        p.write_text("no markers\n")
        if glossary.sync_docs(gl, p) is None:
            bad.append("a file without markers was rewritten")
    if bad:
        fail("docs", "; ".join(bad))
    else:
        ok("docs", "only the marked block is generated; drift reported")


def main():
    leg_schema()
    leg_lookup()
    leg_markup()
    leg_docs()
    print("test_glossary: %s" % ("FAIL" if fails else "OK"))
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
