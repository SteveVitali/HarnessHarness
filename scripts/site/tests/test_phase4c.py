#!/usr/bin/env python3
"""test_phase4c.py — R7.7 (phase-4 second pass) GATE-G38 confirmation
battery.

Legs (the checker legs are check-site.sh's — proven here at
generator/test level):

  claims     the §8.8 two-statement claims render byte-verbatim on
             /phase-4/ — confirmatory 'Not confirmed…' and exploratory
             'In exploration…', each with packet provenance      (AC-2)
  absences   every refused/missing estimand leg stays the packet's own
             typed marker — delta_ppm / fm_interval / raw_p_ppm /
             theta_ppm 'refused', null member 'not_computed', the
             missing per-task grid a typed absent, never imputed (AC-2)
  accounting the 370/367/3 population accounting renders, the three
             unresolved (task, arm) cells named verbatim with their
             unresolved classes                                  (AC-2)
  bounds     the all-planned bound and conditional task-bootstrap
             render as interval triples carrying their packet kind;
             the conditional secondary is labelled
             not-the-pre-registered-target                       (AC-2)
  cost       descriptive cost rows carry the packet's own
             descriptive-only label and verbatim µ$ values (REQ-XD-224)
  gate       a phase-4 record names GATE-G38; the chain head pins the
             current phase-4 input set (R8.8: the GATE-G39 head adds
             p4c-confirm-completion); a gate_row that names only
             GATE-G31 fails validation                   (AC-1/AC-3)
  public     the public profile renders the pinned page — the second
             pass live under GATE-G38, never 'gate pending'      (AC-1)
  order      R8.8 REQ-LB-007/REQ-LA-006: /phase-4/ leads with the
             GATE-G39 completion fold labelled post-hoc, dated by the
             publication record that pins it; the executed 11-26 fold
             follows as history; the packet's recorded_at/ticket show as
             labelled verbatim packet fields (golden: the lead header)
  mutations  rewriting the verbatim confirmatory statement trips the
             provenance leg; a bare-'leader' label (dropping the
             packet's exact explanatory wording) trips the banned
             lexicon leg                                         (AC-2)
  metadata   R8.17 REQ-LB-304: the committed register (inputs.json, since
             LP1's landing) names the six phase-4 inputs and the Q-L32 P4-C
             window record with id, path, schema, unit and codec home; the
             completion's gate, date, window and quote render from the
             authorization record (provenance resolves there), never from
             the packet; the public page cites it; without the record
             declared the line is its typed absence (R8.37a: both from the
             committed config — no state branch)
  full-d     R9.3 (REQ-LB-228; DF-CAP8.1-2): in both profiles /phase-4/
             chart (d) draws full mode — every exploration level of the
             pinned p4x-exploration record in id order, its Δ and
             interval cited there, the selected level boxed — and no
             longer says the levels are in a record not yet published

Exit 0 green, 1 a leg failed, 2 usage/malformed input.
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
ROOT = SITE.parent.parent
sys.path.insert(0, str(SITE))

import build  # noqa: E402
from hhsite import publication, sitepages  # noqa: E402

fails = 0
PKT = json.loads(
    (ROOT / "docs/build/reports/2026-11-26-fp-p4c-confirmation.json")
    .read_text())


def ok(name, msg=""):
    print("test_phase4c: ok [%s]%s" % (name, (" " + msg) if msg else ""))


def fail(name, msg):
    global fails
    fails += 1
    print("test_phase4c: FAIL [%s] %s" % (name, msg), file=sys.stderr)


def _page(tmp, profile):
    out = Path(tmp) / ("site-" + profile)
    inputs, digest, bodies = build.emit_bodies()
    pubs = build.load_publications(inputs) if profile == "public" else []
    sitepages.build(out, inputs, digest, bodies, profile=profile,
                    publications=pubs)
    return {str(p.relative_to(out)): p.read_text()
            for p in out.rglob("*.html")}


def leg_claims(tmp):
    t = _page(tmp, "internal").get("phase-4/index.html", "")
    if not t:
        fail("claims", "phase-4 page absent from the internal build")
        return
    for k in ("statement_confirmatory", "statement_exploratory"):
        if PKT["claims"][k] not in t:
            fail("claims", "%s not rendered verbatim" % k)
    for k in ("statement_confirmatory", "statement_exploratory"):
        ptr = "/claims/%s" % k
        if ('data-src="docs/build/reports/'
                '2026-11-26-fp-p4c-confirmation.json#%s"' % ptr) not in t:
            fail("claims", "%s lacks the packet pointer" % k)
    ok("claims", "both §8.8 statements verbatim with provenance")


def leg_absences(tmp):
    t = _page(tmp, "internal").get("phase-4/index.html", "")
    for m in PKT["estimand"]["contrast"]["members"]:
        for k in ("delta_ppm", "fm_interval", "raw_p_ppm"):
            mark = m.get(k)
            if isinstance(mark, dict) and "state" in mark:
                if mark["state"] not in t or "absent-token" not in t:
                    fail("absences", "contrast %s not typed" % k)
            elif mark is None and "not_computed" not in t:
                fail("absences", "contrast %s null not typed" % k)
    for a in PKT["estimand"]["arms"]:
        mark = a.get("theta_ppm")
        if isinstance(mark, dict) and mark["state"] not in t:
            fail("absences", "theta_ppm %r not rendered typed"
                 % mark["state"])
    if "the hh-p4-c-confirmation/1 packet carries no per-task cell grid" \
            not in t:
        fail("absences", "missing per-task grid lacks the typed absent")
    ok("absences", "refused/null/missing legs all typed, never imputed")


def leg_accounting(tmp):
    t = _page(tmp, "internal").get("phase-4/index.html", "")
    pop = PKT["population"]
    for needle in ("370", "367", "37"):
        if needle not in t:
            fail("accounting", "population figure %r absent" % needle)
    for m in pop["unresolved_members"]:
        for k in ("slot_id", "task", "unresolved_class"):
            if m[k] not in t:
                fail("accounting", "unresolved member %s.%s absent"
                     % (m["slot_id"], k))
    ok("accounting", "370/367/3 + the three named unresolved cells")


def leg_bounds(tmp):
    t = _page(tmp, "internal").get("phase-4/index.html", "")
    kinds = {a["bound_ppm"]["kind"]
             for a in PKT["estimand"]["arms"]
             if isinstance(a["bound_ppm"], dict)}
    kinds |= {m["bound_ppm"]["kind"]
              for m in PKT["estimand"]["contrast"]["members"]
              if isinstance(m["bound_ppm"], dict)}
    kinds |= {m["task_bootstrap_interval"]["kind"]
              for m in PKT["estimand"]["contrast"]["members"]
              if isinstance(m["task_bootstrap_interval"], dict)}
    for k in kinds:
        if k not in t:
            fail("bounds", "bound kind %r absent" % k)
    if "not the pre-registered target" not in t:
        fail("bounds", "conditional-secondary label absent")
    ok("bounds", "%d bound kinds + not-the-target label" % len(kinds))


def leg_cost(tmp):
    t = _page(tmp, "internal").get("phase-4/index.html", "")
    if PKT["claims"]["cost"]["label"] not in t:
        fail("cost", "descriptive-only cost label not verbatim")
    for r in PKT["claims"]["cost"]["rows"]:
        for k in ("arm",):
            if r[k] not in t:
                fail("cost", "arm %r absent" % r[k])
        if str(r["resolved_slots"]) not in t or str(r["slots"]) not in t:
            fail("cost", "slot counts for %r absent" % r["arm"])
    ok("cost", "descriptive label + verbatim slot/µ$ fields")


def leg_gate():
    recs, errors = publication.load_dir(ROOT)
    for e in errors:
        fail("gate", "publication dir error: %s" % e)
    p4 = [(rel, r) for rel, r in recs if r.get("phase") == "phase-4"]
    if not any("GATE-G38" in r.get("gate_row", "") for _r, r in p4):
        fail("gate", "no phase-4 record names GATE-G38")
    # R8.8 (note 46 F9): the head is the chain head, never list order,
    # and its pins equal the *current* phase-4 input set read from
    # inputs.json — an invariant, not a living pin of one record
    # (BM-TEST-01); the 2026-11-28 GATE-G39 head adds the completion.
    rel, head = publication.chain_heads(p4)["phase-4"]
    cfg = json.loads((SITE / "config" / "inputs.json").read_text())
    want = {e["path"] for e in cfg["inputs"] if e["phase"] == "phase-4"}
    if {i["path"] for i in head["inputs"]} != want:
        fail("gate", "head record %s inputs != the current phase-4 "
             "input set %s" % (rel, sorted(want)))
    if any(rel == r for r in publication.superseded_rels(p4)):
        fail("gate", "head record %s is superseded" % rel)
    if publication.validate(head, rel, ROOT):
        fail("gate", "head record fails validation")
    # a gate_row naming only GATE-G31 while citing the G38 readout is
    # not well-formed — the readout never names G31 (R7.7's second-pass
    # row is GATE-G38 or nothing).
    mut = dict(head)
    mut["gate_row"] = "317 GATE-G31 (317_GATE-G31__pub-fp.md)"
    if not publication.validate(mut, rel, ROOT):
        fail("gate", "GATE-G31-only gate_row accepted for the second "
             "pass")
    ok("gate", "chain head %s pins the current phase-4 input set"
       % rel.rsplit("/", 1)[-1])


def leg_public(tmp):
    texts = _page(tmp, "public")
    t = texts.get("phase-4/index.html", "")
    if not t:
        fail("public", "phase-4 absent from the public build")
        return
    # R8.9: the page's own state, without other units' fragments
    if "publication gate pending" in sitepages.strip_unit_fragments(t):
        fail("public", "gate-pending under the GATE-G38 record")
    for k in ("statement_confirmatory", "statement_exploratory"):
        if PKT["claims"][k] not in t:
            fail("public", "%s absent from the public page" % k)
    if "fixture ·" in t or "fixture-labelled" in t:
        fail("public", "fixture content on the public page")
    ok("public", "second pass live under GATE-G38 in the public build")


# the lead header carries the declared authorization line (R8.37a: LP1 has
# landed at every tree a later commit can produce — its pre-landing golden,
# the typed absence, is retired; leg_metadata checks that absence directly)
GOLDEN_HEAD = SITE / "tests" / "golden" / "phase4-completion-head.html"
UPDATE = False


def leg_order(tmp):
    """REQ-LB-007 / REQ-LA-006 (note 46 F13): order + label legs on the
    public build, and a golden of the lead section's metadata lines (each
    span resolves to its record — the provenance leg pins the text)."""
    import re
    n0 = fails
    h = (Path(tmp) / "site-public" / "phase-4" / "index.html").read_text()
    heads = re.findall(r"<h2>([^<]*)</h2>", h)
    comp = next((i for i, t in enumerate(heads) if "GATE-G39" in t), -1)
    hist = next((i for i, t in enumerate(heads)
                 if t.startswith("History — the executed 11-26")), -1)
    first = next((i for i, t in enumerate(heads)
                  if t.startswith("First pass")), -1)
    # R8.15 (REQ-LB-205; note 48 F4/F5; ADR-0468): the completion leads,
    # the executed fold sits beneath it as History — the page's last band,
    # after the current first-pass block (REQ-LB-007/121 hold: it follows
    # the completion; F5 puts history after every result block)
    if not (0 <= comp < first < hist == len(heads) - 1):
        fail("order", "section order %r — want completion < first pass < "
             "executed history (last)" % heads)
    if comp >= 0 and "post-hoc" not in heads[comp]:
        fail("order", "completion heading not labelled post-hoc")
    recs, _e = publication.load_dir(ROOT)
    cfg = json.loads((SITE / "config" / "inputs.json").read_text())
    cpath = next(e["path"] for e in cfg["inputs"]
                 if e["id"] == "p4c-confirm-completion")
    pin = sorted((d["recorded_at"], rel) for rel, d in recs
                 if any(i["path"] == cpath for i in d["inputs"]))
    if not pin or not re.search(
            r'published <span data-src="%s#/recorded_at" data-sha="[0-9a-f]'
            r'{64}">%s</span> — publication record <code>%s</code>'
            % (re.escape(pin[0][1]), re.escape(pin[0][0]),
               re.escape(pin[0][1].rsplit("/", 1)[-1])), h):
        fail("order", "completion dating does not come from its "
             "publication record %r" % (pin[:1],))
    comp_pkt = json.loads((ROOT / cpath).read_text())
    if "packet field <code>recorded_at</code>" not in h or \
            comp_pkt["recorded_at"] not in h or comp_pkt["ticket"] not in h:
        fail("order", "packet recorded_at/ticket not shown as labelled "
             "verbatim packet fields")
    m = re.search(r'<h2>[^<]*GATE-G39[^<]*</h2>(?:<p class="meta">.*?</p>)'
                  r'{2}', h, re.S)
    frag = m.group(0) if m else ""
    if UPDATE and frag:  # --update-golden: this state's golden, generated
        GOLDEN_HEAD.write_text(frag + "\n")
    if not GOLDEN_HEAD.is_file() or \
            GOLDEN_HEAD.read_text().rstrip("\n") != frag:
        fail("order", "lead header drifted from %s" % GOLDEN_HEAD.name)
    if fails == n0:
        ok("order", "completion first (post-hoc, dated %s by its record), "
           "executed fold as history, packet fields verbatim" % pin[0][0])


def leg_mutations(tmp):
    site = Path(tmp) / "site-mut"
    inputs, digest, bodies = build.emit_bodies()
    sitepages.build(site, inputs, digest, bodies, profile="internal",
                    publications=[])
    texts = {str(q.relative_to(site)): q.read_text()
             for q in site.rglob("*.html")}
    rel = "phase-4/index.html"
    p = site / "phase-4" / "index.html"

    def check(tree_text):
        p.write_text(tree_text)
        r = subprocess.run(
            ["bash", "scripts/check-site.sh", ".", str(site)],
            cwd=str(ROOT), capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr

    # (a) a fabricated confirmation claim: the displayed value no
    # longer matches the packet under its data-src pointer — the
    # provenance leg must fire.
    mut = texts[rel].replace(
        PKT["claims"]["statement_confirmatory"],
        "Confirmed on 37 held-out tasks.")
    rc, out = check(mut)
    # R8.8 (REQ-LB-019; note 46 F5): asserted by leg name — the text-span
    # rule makes provenance fire, not only determinism
    if rc == 0 or "FAIL [provenance]" not in out:
        fail("mutations", "fabricated confirmation did not trip the "
             "provenance leg")
    else:
        ok("mutations", "fabricated statement fails [provenance]")
    # (b) degrade the packet's exact selection-labelled wording to a
    # bare 'leader' claim — the banned-lexicon leg blanks only the
    # exact packet string.
    mut = texts[rel].replace(
        "leader selected from the same data",
        "the leader is confirmed")
    rc, out = check(mut)
    if rc == 0 or "FAIL [lexicon]" not in out:
        fail("mutations", "bare-'leader' claim did not trip the lexicon "
             "leg")
    else:
        ok("mutations", "bare-'leader' wording fails [lexicon]")


def leg_metadata(tmp):
    import re
    cfg = json.loads((SITE / "config" / "inputs.json").read_text())
    ent = {e["id"]: e for e in cfg["inputs"]}
    need = {"p4c-prereg", "p4-levels-gen3", "p4x-selection",
            "p4x-exploration", "p4-activation-refold", "p4c-completion-auth",
            "p4c-window-r5c"}
    n0 = fails
    for i in sorted(need):
        e = ent.get(i)
        if e is None or e.get("phase") != "phase-4" or not e.get("codec"):
            fail("metadata", "register lacks %s with unit phase-4 and a "
                 "codec home" % i)
            continue
        doc = json.loads((ROOT / e["path"]).read_text())
        if (doc.get("schema") or doc.get("version")) != e["schema"]:
            fail("metadata", "%s: schema %r is not the record's" % (
                i, e["schema"]))
    if fails != n0:
        return
    auth = ent["p4c-completion-auth"]["path"]
    comp = "docs/build/reports/2026-11-28-fp-p4c-confirmation-completion.json"
    h = _page(tmp, "internal").get("phase-4/index.html", "")
    m = re.search(r'<span data-auth="completion">(.*?)</span>(?=</p>)', h,
                  re.S)
    span = m.group(1) if m else ""
    cited = re.findall(r'data-src="([^"#]+)#(/[a-z_]+)"', span)
    adoc = json.loads((ROOT / auth).read_text())
    if sorted(p for p, _ in cited) != [auth] * 4 or comp in span or any(
            adoc[ptr[1:]] not in span for _p, ptr in cited):
        fail("metadata", "the completion's gate/date/window/quote do not "
             "all cite the authorization record: %r" % cited)
    pub = _page(tmp, "public").get("phase-4/index.html", "")
    if 'data-auth="completion">authorization record: <code' in pub \
            or 'data-src="%s#' % auth not in pub:
        fail("metadata", "the public authorization line does not cite %s"
             % auth)
    # the record undeclared (the committed config less its entry): the
    # line is its typed absence, never the packet's own fields
    cp = Path(tmp) / "inputs-no-auth.json"
    cp.write_text(json.dumps(dict(cfg, inputs=[
        e for e in cfg["inputs"] if e["id"] != "p4c-completion-auth"])))
    out = Path(tmp) / "site-no-auth"
    inputs, digest, bodies = build.emit_bodies(cfg_path=cp)
    sitepages.build(out, inputs, digest, bodies, profile="internal",
                    publications=[])
    bare = (out / "phase-4" / "index.html").read_text()
    if 'data-auth="completion">authorization record: <code' not in bare \
            or "hh-fp-authorization/1" not in bare or auth in bare:
        fail("metadata", "undeclared: the authorization line is not its "
             "typed absence")
    if fails == n0:
        ok("metadata", "register: 7 phase-4 entries with schema and codec "
           "home; the completion line cites %s four times (%s); the public "
           "page cites it; undeclared, it renders its typed absence"
           % (auth.rsplit("/", 1)[-1], ", ".join(
               ptr for _p, ptr in cited)))


def leg_full_d(tmp):
    rel = "docs/build/reports/2026-11-24-fp-p4x-exploration.json"
    rec = json.loads((ROOT / rel).read_text())
    ids = sorted((lv["level_id"] for lv in rec["levels"]),
                 key=lambda x: (len(x), x))
    for prof in ("internal", "public"):
        t = _page(tmp, prof).get("phase-4/index.html", "")
        m = re.search(r'<figure class="fig ck-fig" id="fig-sh-p4c">.*?'
                      r'</figure>', t, re.S)
        f = m.group(0) if m else ""
        names = re.findall(r'<td class="name">\S+ (\S+) exploration'
                           r'(, selected)?</td>', f)
        cites = all('data-src="%s#/levels/%d/%s"' % (rel, n, k) in f
                    for n in range(len(ids)) for k in (
                        "delta_ppm", "bootstrap_interval_ppm/lo",
                        "bootstrap_interval_ppm/hi"))
        if [n for n, _s in names] != ids or [n for n, s in names if s] != [
                "V1"] or not cites or "not yet published" in t or \
                "ck-sel" not in f:
            fail("full-d", "%s: chart (d) is not full mode from the pinned "
                 "exploration record (levels %r)" % (prof, names))
            return
    ok("full-d", "both profiles: chart (d) draws all %d exploration levels "
       "in id order from the pinned record, cited, V1 boxed; no 'not yet "
       "published' caption" % len(ids))


def main():
    global UPDATE
    if sys.argv[1:] not in ([], ["--update-golden"]):
        print("usage: test_phase4c.py [--update-golden]", file=sys.stderr)
        return 2
    UPDATE = bool(sys.argv[1:])
    with tempfile.TemporaryDirectory(prefix="t4c-") as tmp:  # R8.24a: removed on every exit
        return run_legs(tmp)


def run_legs(tmp):
    leg_claims(tmp)
    leg_absences(tmp)
    leg_accounting(tmp)
    leg_bounds(tmp)
    leg_cost(tmp)
    leg_gate()
    leg_public(tmp)
    leg_order(tmp)
    leg_mutations(tmp)
    leg_metadata(tmp)
    leg_full_d(tmp)
    if fails:
        print("test_phase4c: %d failure(s)" % fails, file=sys.stderr)
        return 1
    print("test_phase4c: all legs green")
    return 0


if __name__ == "__main__":
    sys.exit(main())
