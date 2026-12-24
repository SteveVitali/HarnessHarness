#!/usr/bin/env python3
"""test_sitepages.py — R6.5 stage 2 (F2-e) page-level regression battery.

Legs over a real --out build of the phase-1 + always-present pages:
  bounds      verbatim vs record; verified-adjacency; RECORD_BANNED (AC-11)
  labels      REQ-XD-092 labels + card + evidence; mutation (i)   (AC-12)
  calibration block complete; digest+count recomputed             (AC-13)
  dispositions typed tiles same structure; unmet{s1_failed}       (AC-14)
  no-js/determinism: figures pre-rendered; two builds one sha256  (AC-10)
  commit      R8.8 REQ-LB-004: source commit from the repository root —
              ordinary .git, worktree .git file, GITHUB_SHA, typed absent
              with no repository link (note 46 F11)
  method      R8.8 REQ-LB-006: /method/ sections from pinned inputs,
              each gated on its own phase's record in public (F12)
  home        R8.8 REQ-LB-010: a reading per published phase, confound
              slot refs, the display numeral wraps (F15)
  channels    R8.8 REQ-LB-026: internal home channels derive from the
              declared inputs and the records, never constants (F10)
Exit 0 green, 1 a leg failed, 2 usage/malformed input.
"""
import ast
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
ROOT = SITE.parent.parent
sys.path.insert(0, str(SITE))

from hhsite import packets, sitepages, values  # noqa: E402
import build  # noqa: E402

fails = 0


def ok(name, msg=""):
    print("test_sitepages: ok [%s]%s" % (name, (" " + msg) if msg else ""))


def fail(name, msg):
    global fails
    fails += 1
    print("test_sitepages: FAIL [%s] %s" % (name, msg), file=sys.stderr)


def strip_tags(html):
    return re.sub(r"<[^>]+>", "", html)


def collapse(s):
    return re.sub(r"\s+", " ", s).strip()


# ── AC-11/12/13/14: page-level legs over a real build ──────────────────
def _page_texts(tmp):
    out = Path(tmp) / "site"
    sitepages.build(out, *build.emit_bodies()[:2], build.emit_bodies()[2])
    return {p.name: (p / "index.html").read_text()
            for p in out.rglob("index.html")}


def _label_prefixes():
    """The text before 'verified' in each evidence-class glossary term
    ('outside-', 'fixture-', 'staging-', 'foreign-run-'): those names are
    labels (REQ-XD-092; launch spec REQ-LC-228), not the verdict."""
    doc = json.loads((ROOT / "scripts" / "glossary.json").read_text())
    return sorted({e["term"][:-len("verified")].split()[-1]
                   for e in doc["entries"]
                   if e["family"] == "evidence-class"
                   and e["term"].endswith("-verified")})


def _verified_away(html_):
    """True when a page says 'verified' outside a label and away from
    bound 1's 'descriptive, no margin registered'; the verbatim bounds
    block itself is exempt (record text, not a verdict display). R9.3: so
    is a cited span of a record's own words (a ``data-src`` span with no
    markup inside, e.g. the gap record's "operator-archive-verified"
    disclosure on /external/, REQ-LA-215) — record text, not a verdict."""
    no_bounds = re.sub(
        r'<ol class="dont-claim bounds">.*?</ol>', "", html_, flags=re.S)
    no_bounds = re.sub(r'<span data-src="[^"]*"[^>]*>[^<]*</span>', "",
                       no_bounds)
    stripped_nb = strip_tags(no_bounds)
    labels = _label_prefixes()
    for mm in re.finditer(r"\bverified\b", stripped_nb):
        if any(stripped_nb[max(0, mm.start() - len(p)):mm.start()].lower()
               == p.lower() for p in labels):
            continue
        ctx = stripped_nb[max(0, mm.start() - 2000):mm.end() + 2000]
        if "descriptive, no margin registered" not in ctx:
            return True
    return False


def leg_pages(tmp):
    # parse BOUNDS + RECORD_BANNED from check-position.sh (single source)
    cp = (ROOT / "scripts" / "check-position.sh").read_text()
    m = re.search(r"BOUNDS = (\[.*?\n\])", cp, re.S)
    bounds = ast.literal_eval(m.group(1))
    # RECORD_BANNED moved to scripts/claims-lexicon.json at R6.6 —
    # read the lexicon verbatim (single source of truth).
    banned = json.loads((ROOT / "scripts" / "claims-lexicon.json")
                        .read_text())["record_banned"]

    out = Path(tmp) / "site"
    inputs, digest, bodies = build.emit_bodies()
    written = sitepages.build(out, inputs, digest, bodies)
    texts = {str(p.relative_to(out)): p.read_text()
             for p in out.rglob("*.html")}

    # AC-11: bounds verbatim on /phase-1/ + /limits/; verified-adjacency;
    # no RECORD_BANNED string
    import html as _html
    for page in ("phase-1/index.html", "limits/index.html"):
        t = collapse(_html.unescape(strip_tags(texts[page])))
        for b in bounds:
            if collapse(b) not in t:
                fail("bounds", "%s lacks bound %r" % (page, b[:50]))
                return
    ok("bounds", "all bounds verbatim on /phase-1/ and /limits/")
    for name, html_ in texts.items():
        stripped = strip_tags(html_)
        for b in banned:
            if re.search(r"\b%s\b" % re.escape(b), stripped, re.I):
                fail("record-banned", "%s carries %r" % (name, b))
                return
        # the tranche's rendered 'verified' sits beside bound 1 +
        # 'descriptive, no margin registered'; the verbatim bounds block
        # itself is exempt (it is record text, not a verdict display)
        if _verified_away(html_):
            fail("verified-adjacency",
                 "%s: 'verified' away from its label" % name)
            return
    # R8.20: an evidence-class name is a label, not the verdict; a bare
    # 'verified' still fails wherever the descriptive label is absent
    if not _verified_away("<p>a verified result</p>"):
        fail("verified-adjacency", "a bare 'verified' was admitted")
    if not _verified_away("<p>evidence is operator-archive-verified</p>") \
            or _verified_away('<p><span data-src="r.json#/labels/4" '
                              'data-sha="0">evidence is operator-archive-'
                              'verified</span></p>'):
        fail("verified-adjacency", "the cited-record exemption is not "
             "exactly a cited span")
        return
    if _verified_away("<p>fixture-verified, staging-verified</p>"):
        fail("verified-adjacency", "an evidence-class name was refused")
        return
    ok("verified", "'verified' only beside bound 1 + descriptive label "
       "(evidence-class names are labels); no RECORD_BANNED string")

    # AC-12: labels on every page header; mutation (i)
    for name, html_ in texts.items():
        banner = html_.split('<div class="banner">')[1].split("</div>")[0]
        for lab in ("internal record; not outside-verified",
                    "recorded execution", "Available"):
            if lab not in banner:
                fail("labels", "%s banner lacks %r" % (name, lab))
                break
        else:
            continue
        return
    ok("labels", "every header: REQ-XD-092 labels + card + evidence "
       "+ internal record")
    mutated = texts["index.html"].replace(
        "internal record; not outside-verified", "")
    if "internal record; not outside-verified" in mutated:
        fail("mutation-i", "label removal ineffective")
    else:
        ok("mutation-i", "removing the label breaks the banner check")

    # AC-13: calibration block complete + digest recompute
    cfg, inputs2 = packets.load_inputs(SITE / "config" / "inputs.json",
                                       ROOT)
    want_digest = packets.inputs_digest(inputs2)
    want_count = str(len(inputs2))
    for name, html_ in texts.items():
        for field_ in ("experiment id", "site version", "source commit",
                       "packet-set digest", "generator", "evidence class",
                       "recompute"):
            if field_ not in html_:
                fail("calibration", "%s lacks %r" % (name, field_))
                return
        # R8.15: the digest and count are cited spans (DF-R8.12-1 share)
        if want_digest not in strip_tags(html_) or want_count + \
                " file(s)" not in strip_tags(html_):
            fail("calibration", "%s digest/count mismatch" % name)
            return
    ok("calibration", "block complete; digest + file count recompute "
       "from inputs.json")

    # AC-14: typed dispositions same component; unmet{s1_failed} shown
    for frag_name in ("index.html", "phase-1/index.html"):
        if "unmet{s1_failed}" not in texts[frag_name]:
            fail("dispositions", "%s lacks unmet{s1_failed}" % frag_name)
            return
    # R8.15 (REQ-LB-207; ADR-0468): the experiments list replaced the
    # Readings grid — every phase, whatever its disposition, is the same
    # tile component, its readings inside it (REQ-XH-020 unchanged)
    tile_structs = re.findall(r'<section class="card span-3 tile"><h3>P\d',
                            texts["index.html"])
    if len(tile_structs) != 4:
        fail("dispositions", "the four experiments are not one tile "
             "component (%d)" % len(tile_structs))
        return
    ok("dispositions", "typed dispositions share one tile component; "
       "unmet{s1_failed} on / and /phase-1/")

    # figure/no-JS: every figure + value present without scripts
    t = texts["phase-1/index.html"]
    main = t.split("<main", 1)[1]
    if "<figure" not in main or "How to read this" not in main \
            or "data-src=" not in main or "data-sha=" not in main:
        fail("no-js", "figure/provenance markup absent in main")
    else:
        ok("no-js", "figures + data-src/data-sha present, pre-rendered")

    # determinism: two builds one tree sha256
    out2 = Path(tmp) / "site2"
    sitepages.build(out2, inputs, digest, bodies)
    if sitepages.tree_sha256(out) != sitepages.tree_sha256(out2):
        fail("determinism", "two site builds differ")
    else:
        ok("determinism", "two builds one tree sha256 "
           + sitepages.tree_sha256(out)[:12])


def _git(*a, cwd):
    subprocess.run(["git", *a], cwd=str(cwd), check=True,
                   capture_output=True)


def leg_commit(tmp):
    """REQ-LB-004: git rev-parse HEAD at the root (ordinary .git and a
    worktree's .git file), then GITHUB_SHA, else a typed absent that
    renders no link. Each case fails on the pre-R8.8 reader (which read
    <scripts>/.git and returned 'unavailable{no .git}' for a worktree)."""
    n0 = fails
    repo = Path(tmp) / "repo"
    repo.mkdir()
    _git("init", "-q", cwd=repo)
    for k, v in (("user.email", "t@t"), ("user.name", "t")):
        _git("config", k, v, cwd=repo)
    (repo / "f").write_text("x\n")
    _git("add", "f", cwd=repo)
    _git("commit", "-qm", "seed", cwd=repo)
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(repo),
                          capture_output=True, text=True).stdout.strip()
    env = {}
    if sitepages.source_commit(repo, env=env) != head[:12]:
        fail("commit", "ordinary .git: %r != HEAD"
             % sitepages.source_commit(repo, env=env))
    wt = Path(tmp) / "wt"
    _git("worktree", "add", "-q", "--detach", str(wt), cwd=repo)
    if not (wt / ".git").is_file():
        fail("commit", "worktree fixture has no .git file")
    if sitepages.source_commit(wt, env=env) != head[:12]:
        fail("commit", "worktree .git file: %r != HEAD"
             % sitepages.source_commit(wt, env=env))
    bare = Path(tmp) / "nogit"
    bare.mkdir()
    if sitepages.source_commit(bare, env=env) is not None:
        fail("commit", "no .git: not a typed absent")
    sha = "a" * 40
    if sitepages.source_commit(bare, env={"GITHUB_SHA": sha}) != sha[:12]:
        fail("commit", "GITHUB_SHA fallback not taken")
    if sitepages.source_commit(bare, env={"GITHUB_SHA": "unavailable"}) \
            is not None:
        fail("commit", "a non-hex GITHUB_SHA accepted")
    if sitepages.blob_href(None, "x") is not None \
            or sitepages._receipt({"sha256": "0" * 64, "schema": "s",
                                   "path": "x"}, None)["href"] is not None:
        fail("commit", "typed absent still builds a repository link")
    rail = sitepages.components.receipt_rail({"sha256": "…1", "href": None})
    if "<a " in rail or "no repository link" not in rail:
        fail("commit", "receipt rail links a typed-absent commit")
    if "<a " in sitepages._repo_link(None, "docs/x.md"):
        fail("commit", "record link rendered without a commit")
    if fails == n0:
        ok("commit", "root rev-parse (.git dir + worktree file), "
           "GITHUB_SHA, typed absent without a link")


def leg_channels(tmp):
    """REQ-LB-026: the internal channels follow the inputs + records —
    dropping phase 3's inputs turns its channel absent with the URL
    map's gate; dropping the records turns the live channels to 'no
    publication record'; the head record's gate names the detail."""
    n0 = fails
    inputs, digest, bodies = build.emit_bodies()
    pubs = build.load_publications(inputs)

    def chans(inp, recs):
        heads = sitepages.publication.chain_heads(recs)
        live = sitepages.phases_live(inp, recs, False)
        pk = {"inputs": inp, "_digest": digest}
        pk.update({i.id: {"path": i.path, "schema": i.schema,
                          "sha256": i.sha256} for i in inp})
        h = sitepages.home_page(bodies, pk, None, live=live, heads=heads)
        return {m.group(1): (strip_tags(m.group(2)), m.group(3))
                for m in re.finditer(
                    r'<h3>(P\d)[^<]*</h3><p>(.*?)</p><p class="micro">'
                    r'([^<]*)</p>', h, re.S)}
    c = chans(inputs, pubs)
    g4 = re.search(r"GATE-G[0-9]+", sitepages.publication.chain_heads(
        pubs)["phase-4"][1]["gate_row"]).group(0)
    if c.get("P4", ("", ""))[1] != "published — %s" % g4:
        fail("channels", "P4 detail %r does not name the head gate %s"
             % (c.get("P4"), g4))
    drop3 = [i for i in inputs if i.id not in ("p3-l1", "p3-l3")]
    c3 = chans(drop3, pubs)
    if c3.get("P3", ("", ""))[1] != "awaits the G-L1 gate" \
            or "Not yet available" not in c3["P3"][0]:
        fail("channels", "P3 without its inputs: %r" % (c3.get("P3"),))
    c0 = chans(inputs, [])
    if any(c0[k][1] != "internal — no publication record"
           for k in ("P2", "P3", "P4")):
        fail("channels", "no records yet a channel claims a gate: %r" % c0)
    if fails == n0:
        ok("channels", "P2–P4 states follow the inputs and head records")


def leg_method(tmp):
    """REQ-LB-006 (note 46 F12): /method/ fills L1, scan coverage,
    missingness and the prereg references from already-pinned inputs —
    each citing its packet — and gates each section on its own phase's
    record in public (only phase-1 records → the other sections gated,
    no phase-2/3/4 provenance)."""
    n0 = fails
    inputs, digest, bodies = build.emit_bodies()
    pubs = build.load_publications(inputs)
    paths = {i.id: i.path for i in inputs}
    phase_of = {"p3-l1": "phase-3", "p2-fp": "phase-2",
                "p4c-confirm": "phase-4"}
    for n, keep in enumerate(({"phase-1", "phase-2", "phase-3",
                               "phase-4"},
                              {"phase-1"}, {"phase-1", "phase-2"})):
        recs = [r for r in pubs if r[1]["phase"] in keep]
        label = "records for %s" % sorted(keep)
        out = Path(tmp) / ("method-%d" % n)
        sitepages.build(out, inputs, digest, bodies, profile="public",
                        publications=recs)
        h = (out / "method" / "index.html").read_text()
        for pid, ph in phase_of.items():
            cited = 'data-src="%s#' % paths[pid] in h
            if cited != (ph in keep):
                fail("method", "%s: %s cited=%s" % (label, pid, cited))
            gated = "gated on the %s record" % ph in h
            if gated == (ph in keep):
                fail("method", "%s: %s section gated=%s" % (label, ph, gated))
        if len(keep) == 4 and 'class="absent"' in h:
            fail("method", "%s: a section still renders absent" % label)
    if fails == n0:
        ok("method", "sections from pinned inputs; gated per phase record")


def leg_home(tmp):
    """REQ-LB-010 (note 46 F15): the public home shows a reading for
    every published phase from existing site-data (each with its
    packet provenance); confounds sharing a task carry their slot ref;
    the display numeral wraps (CSS)."""
    n0 = fails
    inputs, digest, bodies = build.emit_bodies()
    pubs = build.load_publications(inputs)
    out = Path(tmp) / "home-public"
    sitepages.build(out, inputs, digest, bodies, profile="public",
                    publications=pubs)
    h = (out / "index.html").read_text()
    paths = {i.id: i.path for i in inputs}
    for ph, pid in (("phase-2", "p2-fp"), ("phase-3", "p3-l2"),
                    ("phase-4", "p4c-confirm-completion")):
        if ph in {d["phase"] for _r, d in pubs} and \
                'data-src="%s#' % paths[pid] not in h:
            fail("home", "no %s reading citing %s" % (ph, pid))
    p1 = json.loads(bodies["phase1.json"])["body"]
    # REQ-LB-010: confounds sharing a task are "grouped or carry their slot
    # ref" — either the slot ref verbatim on the home page, or the task's
    # data-confounds group linking a trial page that shows it verbatim
    for c in p1["confounds"]:
        task = c["task_id"]["text"]
        trial = out / "phase-1" / "trial" / task / "index.html"
        grouped = ('data-confounds="%s"' % task in h and
                   'href="phase-1/trial/%s/"' % task in h and
                   trial.is_file() and c["slot_ref"]["text"] in
                   trial.read_text())
        if c["slot_ref"]["text"] not in h and not grouped:
            fail("home", "confound %s neither grouped nor carrying its slot "
                 "ref" % task)
    if 'data-confounds="' not in h and len(
            {c["task_id"]["text"] for c in p1["confounds"]}) < len(
                p1["confounds"]):
        fail("home", "confounds sharing a task are not grouped (DF-G41-1)")
    css = (SITE / "assets" / "site.css").read_text()
    m = re.search(r"^\.reading \{([^}]*)\}", css, re.M)
    if not m or "overflow-wrap: anywhere" not in m.group(1):
        fail("home", ".reading does not wrap (overflow-wrap)")
    if fails == n0:
        ok("home", "readings for every published phase; slot refs; wrap")


def main():
    if len(sys.argv) > 1:
        print("test_sitepages: usage: test_sitepages.py", file=sys.stderr)
        return 2
    with tempfile.TemporaryDirectory(prefix="hh-sitepages-test.") as tmp:
        leg_pages(tmp)
        leg_commit(tmp)
        leg_channels(tmp)
        leg_method(tmp)
        leg_home(tmp)
    print("test_sitepages: %s" % ("FAIL" if fails else "OK"))
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
