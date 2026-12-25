#!/usr/bin/env python3
"""test_single_sources.py — R9.5 battery (DF-CAP8.1-6 items a, c-f; the
one Status parser, F-04; ADR-0512, ADR-0513): each concern R9.5 moved to
its owner has a leg that fails when a second copy comes back, and each
`scripts/` caller of the one Status reader has its accepted-token set
pinned.

Legs:
  forbidden   (a) REQ-LB-208's forms are read from the lexicon's
              `site_forbidden`; no scanned Python module holds one of them
              as a string constant.
  deploy      (c) one deploy-record reader: records.deploy_reference; no
              scanned file but the codec and the producer names the
              schema or its `remote_tree_sha256` member.
  status      (d) no second `Status:` or GATE DECISIONS reader in
              scripts/ or docs/build/tools/ outside gate_status.py.
  tokens      (d) each caller's accepted-token set (ADR-0512).
  spec-path   (e) register.py names the launch spec by its logical path
              only; the physical path comes from the relocation map.
  modes       (f) date-writeup.sh keeps no copy of the mode map's classes.
Exit 0 green, 1 a leg failed. Stdlib only; synthetic readouts under a
temporary directory; the committed tree is only read.
"""
import ast
import importlib.util
import json
import re
import sys
import tempfile
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
ROOT = SITE.parent.parent
sys.path.insert(0, str(SITE))

from hhsite import meta, publication, records  # noqa: E402
from hhsite.values import Refusal  # noqa: E402

fails = 0


def ok(name, msg):
    print("test_single_sources: ok   [%s] %s" % (name, msg))


def bad(name, msg):
    global fails
    fails += 1
    print("test_single_sources: FAIL [%s] %s" % (name, msg))


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def scanned(globs, skip=()):
    """Tracked-tree files under ROOT matching ``globs``, minus tests,
    fixtures and ``skip``."""
    out = []
    for g in globs:
        for p in sorted(ROOT.glob(g)):
            rel = p.relative_to(ROOT).as_posix()
            if not p.is_file() or rel in skip or "/fixtures/" in rel or \
                    "/tests/" in rel or re.search(r"(^|/)test[-_]", rel):
                continue
            out.append((rel, p))
    return out


def code_strings(p):
    """The string literals of a Python file other than docstrings, or the
    non-comment lines of a shell file."""
    text = p.read_text(encoding="utf-8", errors="replace")
    if p.suffix != ".py":
        return [ln for ln in text.splitlines() if not ln.lstrip().startswith("#")]
    tree = ast.parse(text)
    docs = set()
    for node in ast.walk(tree):
        body = getattr(node, "body", None)
        if isinstance(body, list) and body and isinstance(body[0], ast.Expr) \
                and isinstance(body[0].value, ast.Constant):
            docs.add(id(body[0].value))
    return [n.value for n in ast.walk(tree) if isinstance(n, ast.Constant)
            and isinstance(n.value, str) and id(n) not in docs]


def leg_forbidden():
    lex = json.loads((ROOT / "scripts/claims-lexicon.json").read_text())
    want = tuple((e, False) if isinstance(e, str) else
                 (e["phrase"], bool(e.get("prefix")))
                 for e in lex["site_forbidden"])
    if meta.forbidden_forms() != want or not want:
        bad("forbidden", "meta.forbidden_forms() %r is not the lexicon's "
            "site_forbidden %r" % (meta.forbidden_forms(), want))
    got = meta.forbidden_hits("They replicate it; every call receipted.")
    if sorted(got) != ["every call receipted", "replicate"]:
        bad("forbidden", "forbidden_hits does not find both forms: %r" % got)
    phrases = {p for p, _ in want}
    hits = []
    for rel, p in scanned(["scripts/site/hhsite/*.py", "scripts/site/*.py",
                           "scripts/claims/*.py", "scripts/launch/*.py"]):
        for node in ast.walk(ast.parse(p.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Constant) and node.value in phrases:
                hits.append("%s:%d %r" % (rel, node.lineno, node.value))
    if hits:
        bad("forbidden", "a second copy of the REQ-LB-208 forms: %s" % hits[:3])
    else:
        ok("forbidden", "%d form(s) from the lexicon; no copy in code" % len(want))


def leg_deploy():
    rel = sorted((ROOT / "docs/build/reports/site").glob("*-deploy-verify-*.json"))
    if not rel:
        bad("deploy", "no committed deploy-verify record to read")
        return
    rel = rel[-1].relative_to(ROOT).as_posix()
    ref = records.deploy_reference(ROOT, rel)
    if set(ref) != {"path", "sha256", "commit", "verdict", "fetched_at",
                    "tree_sha256"} or ref["verdict"] != "verified":
        bad("deploy", "deploy_reference(%s) shape %r" % (rel, sorted(ref)))
    with tempfile.TemporaryDirectory() as d:
        doc = json.loads((ROOT / rel).read_text())
        for name, edit in (("unverified", lambda x: x.update(verdict="inconclusive{pages_unreachable}")),
                           ("dry-run", lambda x: x.update(mode="dry-run")),
                           ("invalid", lambda x: x.pop("file_count"))):
            x = json.loads(json.dumps(doc))
            edit(x)
            (Path(d) / "r.json").write_text(json.dumps(x))
            try:
                records.deploy_reference(d, "r.json")
                bad("deploy", "a %s record was accepted" % name)
            except Refusal:
                pass
        try:
            records.deploy_reference(ROOT, rel, base="https://example.invalid/")
            bad("deploy", "a record of another base was accepted")
        except Refusal:
            pass
    owners = {"scripts/site/hhsite/records.py", "scripts/site/verify-deploy.py"}
    pat = re.compile(r"hh-site-deploy-verify/1|remote_tree_sha256")
    hits = [r for r, p in scanned(["scripts/**/*.py", "scripts/**/*.sh"])
            if r not in owners and any(pat.search(t) for t in code_strings(p))]
    if hits:
        bad("deploy", "a second deploy-record reader: %s" % hits)
    else:
        ok("deploy", "one reader (records.deploy_reference); refusals hold")


# a Status-line or GATE DECISIONS parser: a regex anchored on `Status:` (not
# `projectStatus:`), a line test on it, or a GATE DECISIONS heading split
SECOND_READER = re.compile(
    r"\^Status|(?<![A-Za-z])Status:\\s|startswith\(\s*[\"']Status:"
    r"|\^## GATE DECISIONS|[\"']\\n## GATE DECISIONS|==\s*[\"']## GATE DECISIONS"
    r"|GATE DECISIONS\\s")
# a fixture edit, not a reader: the GATE-G49 stand-in leg's PENDING flip
ALLOWED = {("scripts/check-gap-dx1.sh",
            "sed 's/^Status: PASSED/Status: PENDING/' \"$S/GATE-G49.md\" > "
            "\"$S/p\" && mv \"$S/p\" \"$S/GATE-G49.md\"")}


def leg_status():
    hits = []
    files = scanned(["scripts/**/*.py", "scripts/**/*.sh", "scripts/*.py",
                     "scripts/*.sh", "docs/build/tools/*.py",
                     "docs/build/tools/*.sh"],
                    skip={"docs/build/tools/gate_status.py"})
    for rel, p in files:
        for n, line in enumerate(p.read_text(encoding="utf-8",
                                             errors="replace").splitlines(), 1):
            if SECOND_READER.search(line) and (rel, line.strip()) not in ALLOWED:
                hits.append("%s:%d" % (rel, n))
    if hits:
        bad("status", "a second Status / GATE DECISIONS reader (use "
            "docs/build/tools/gate_status.py): %s" % hits[:5])
    else:
        ok("status", "%d files scanned; gate_status.py is the one reader"
           % len(files))


TOKENS = ("PASSED", "**PASSED**", "PASSED,", "SIGNED", "DONE", "DECLINED",
          "COMPLETE", "PENDING", "WITHHELD", "PARTIAL")


def readout(token):
    return "# R\n\nStatus: %s — read 2026-01-01\n\nStatus: PASSED\n" % token


def accepted(pred):
    return {t for t in TOKENS if pred(readout(t))}


def leg_tokens():
    gs = publication.gate_status()
    want = {
        # the publication readout leg and rehearse-landing: raw PASSED only
        "publication": ({"PASSED"}, lambda t: publication.readout_status(t) == "PASSED"),
        # the CAP8.2 closure recompute: raw token, compared to PASSED or DONE
        "cap5_closure": ({"PASSED"}, lambda t: CAP5.r8_status(t) == "PASSED"),
        "cap5_closure-done": ({"DONE"}, lambda t: CAP5.r8_status(t) == "DONE"),
        # the claims trace's `until` gate: PASSED or SIGNED, not bolded
        "trace": ({"PASSED", "PASSED,", "SIGNED"}, None),
        # the changelog: bold-tolerant leading word; gate PASSED or SIGNED
        "changelog-gate": ({"PASSED", "**PASSED**", "PASSED,", "SIGNED"},
                           lambda t: CL.GS.status_word(CL.GS.readout_status(t))
                           in CL.GATE_PASSED),
        "changelog-human8": ({"DONE", "DECLINED"},
                             lambda t: CL.GS.status_word(CL.GS.readout_status(t))
                             in CL.HUMAN_LANDED8),
        "changelog-human-early": ({"PASSED", "**PASSED**", "PASSED,", "SIGNED",
                                   "DONE", "DECLINED", "COMPLETE"},
                                  lambda t: CL.GS.status_word(CL.GS.readout_status(t))
                                  in CL.HUMAN_LANDED_EARLY),
    }
    with tempfile.TemporaryDirectory() as d:
        ro = Path(d) / "docs/build/readouts"
        ro.mkdir(parents=True)
        au = TR.Audit.__new__(TR.Audit)
        au.root = Path(d)

        def trace_holds(text):
            (ro / "GATE-GX.md").write_text(text)
            return au.holds({"gate": "GATE-GX"})
        want["trace"] = (want["trace"][0], trace_holds)

        def landing(text):
            (ro / "GATE-GX.md").write_text(text)
            try:
                RL.readme_row(d, "x/r.json", {"readout": "docs/build/readouts/GATE-GX.md"})
            except Refusal as e:
                return "not PASSED" not in str(e)
            except (KeyError, TypeError, IndexError):
                return True   # past the Status test, short of a full record
            return True
        want["rehearse-landing"] = ({"PASSED"}, landing)
        bad_ = []
        for name, (exp, pred) in sorted(want.items()):
            got = accepted(pred)
            if got != exp:
                bad_.append("%s accepts %s, want %s" % (name, sorted(got), sorted(exp)))
    if gs.readout_status("**Status:** DONE\n") is not None:
        bad_.append("a bolded `**Status:**` bullet is read as a Status line")
    if bad_:
        bad("tokens", "; ".join(bad_))
    else:
        ok("tokens", "%d callers' accepted-token sets as ADR-0512 states"
           % len(want))


def leg_spec_path():
    src = (ROOT / "scripts/claims/register.py").read_text()
    reloc = load(ROOT / "docs/build/tools/relocation.py", "relocation")
    # the spec's logical path: docmap's SPEC, the allow-listed precedent
    logical = load(ROOT / "scripts/docmap.py", "docmap").SPEC
    phys = Path(reloc.Resolver(str(ROOT)).path(logical))
    phys_rel = phys.resolve().relative_to(ROOT.resolve()).as_posix()
    if phys_rel == logical:
        bad("spec-path", "the relocation map no longer moves the launch spec")
    elif phys_rel in src:
        bad("spec-path", "register.py names the physical path %s; read it "
            "through the relocation map" % phys_rel)
    elif RG.spec_path(ROOT).resolve() != phys.resolve():
        bad("spec-path", "register.spec_path is not the map's resolution")
    else:
        ok("spec-path", "logical %s → %s through the map" % (logical, phys_rel))


def leg_modes():
    src = (ROOT / "scripts/launch/date-writeup.sh").read_text()
    copies = [c for c in ("docs/tickets/", "docs/adr/", "docs/design/",
                          "docs/program/", "PROTECTED", "OUTLINE_TRACE")
              if c in src]
    if copies or "docmap.mode_of" not in src:
        bad("modes", "date-writeup.sh carries its own protected classes %s "
            "or does not ask docmap" % copies)
    else:
        ok("modes", "date-writeup.sh protects by docmap.mode_of")


CAP5 = load(ROOT / "docs/build/tools/cap5_closure.py", "cap5_closure")
CL = load(ROOT / "scripts/changelog-candidates.py", "changelog_candidates")
sys.path.insert(0, str(ROOT / "scripts/claims"))
import register as RG  # noqa: E402
import trace as TR  # noqa: E402
RL = load(SITE / "rehearse-landing.py", "rehearse_landing")


def main():
    for leg in (leg_forbidden, leg_deploy, leg_status, leg_tokens,
                leg_spec_path, leg_modes):
        try:
            leg()
        except Exception as e:  # a crashed leg is a failed leg
            bad(leg.__name__[4:], "%s: %s" % (type(e).__name__, e))
    print("test_single_sources: %s" % ("OK" if not fails else
                                       "%d failure(s)" % fails))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
