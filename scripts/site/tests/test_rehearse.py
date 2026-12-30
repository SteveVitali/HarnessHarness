#!/usr/bin/env python3
"""test_rehearse.py — R8.22b (REQ-LB-301/302/319; ADR-0481) self-test of
scripts/site/rehearse-landing.py's change set (``land``) on a synthetic
tree, so CI proves the landing transform without a scratch clone of the
repository.

Legs:

  applied     inputs.json = the overlay applied with remove = retire, in
              the committed form; the retired FILES entries (and only
              they) removed; stale site-data removed; drafts byte-equal
              and their sidecars written
  sha         a draft whose sha256 is not the readout table's refuses
              before anything is written
  landed      a landed config is n/a{landed}
  mixed       a half-applied config refuses (the one predicate)
  roundtrip   a base inputs.json not in the committed form refuses
  files       a retired id named on two FILES lines refuses
  listed      commit C's listed paths (R8.37a): one README publication row
              per landed record, generated from its members, appended to
              the publication table; NR-04 re-pinned to its re-emitted
              file, nothing else in the register changed
  repin       a second register row whose pinned file the change set
              rewrote refuses
  outside     a listed edit outside the five listed paths refuses
  blocks      (R9.18; ADR-0519) the landing rewrites docs/status.md's p2-fp
              block from the landed export, leaves the write-up's signed
              block byte-unchanged, and refuses when any other block of any
              reader doc would change or the signed block was edited
  texts       (R9.18) the publication README's and CHECKLIST's committed
              edits land; an edit of another path, an old text not found
              once, a change that is no insertion, an insertion that does
              not name the gate, another gate and an absent file refuse
  pre-gate    (R9.18) without the flag a PENDING readout refuses; with it a
              synthetic repository rehearses, every status line, the README
              row, the last line and both clone commits say the status is
              simulated, the worktree is unchanged and the kept trees hash
              as printed; a signed, passed, or decided gate refuses, and so
              does a tree directory inside the repository or not empty; no
              workflow or shell script passes the flag
  steps       the rehearsal's steps keep every existing leg and add the
              reader-docs and claims-trace legs
  order       the plan-agnostic landing reading (R8.37a; DF-R8.22b-1) over a
              synthetic two-batch landing order, batch 2 replacing an entry
              batch 1 added: each of the three trees reads its count and
              each plan its state (the single-plan reading refuses the
              batch-2 tree); a part-applied tree and an order the plans'
              recorded_at does not follow refuse; ``state_config`` derives
              each state from each other one and refuses an entry no plan
              names

Exit 0 green, 1 a leg failed.
"""
import contextlib
import hashlib
import importlib.util
import io
import json
import subprocess
import sys
import tempfile
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SITE))

from hhsite import packets  # noqa: E402
sys.path.insert(0, str(SITE.parent / "claims"))
import numerals  # noqa: E402
from hhsite.values import Refusal  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "rehearse_landing", SITE / "rehearse-landing.py")
R = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(R)

fails = 0


def ok(n, m=""):
    print("test_rehearse: ok [%s]%s" % (n, (" " + m) if m else ""))


def fail(n, m):
    global fails
    fails += 1
    print("test_rehearse: FAIL [%s] %s" % (n, m), file=sys.stderr)


BASE = {"schema": "hh-site-inputs/1", "inputs": [
    {"id": "a", "path": "x/a.json", "phase": "phase-2"},
    {"id": "old", "path": "x/old.json", "phase": "phase-2", "fixture": True},
]}
OVERLAY = {"schema": packets.OVERLAY_SCHEMA,
           "add": [{"id": "b", "path": "x/b.json", "phase": "spend"}]}
PROJECT = "\n".join([
    "def keep(i):", "    return {}", "", "", "FILES = {",
    '    "keep.json": (keep, ("a",)),',
    '    "old.json": (keep, ("old",)),',
    '    "wide.json": (keep, ("a",',
    '                         "b")),',
    "}", ""])


class Mint:
    """The plan's composed overlay (mint-publication's batch_overlay)."""

    @staticmethod
    def batch_overlay(_root, plan):
        return packets.batch_overlay(OVERLAY, plan["retire"])

    @staticmethod
    def batch_state(root, plan, cfg):
        """mint-publication's reading over a one-batch landing order."""
        return packets.LANDED if packets.landed_count(
            cfg, [Mint.batch_overlay(root, plan)]) else packets.PRE_LANDING


DRAFT = {"phase": "spend", "recorded_at": "2026-12-07",
         "readout": "docs/build/readouts/GATE-GX.md",
         "supersedes": "spend-2026-11-30.json",
         "dataset": {"revision": "e76a2a77895b32fd154cd3c53b7e24506ff81bfc"},
         "inputs_digest": "sha256:" + "ab" * 32}
README = "\n".join([
    "# results", "", R.PUB_TABLE_HEADER, "|---|---|---|---|",
    "| 2026-11-30 | spend | [spend-2026-11-30.json](publication/spend-"
    "2026-11-30.json) — first | [GATE-GW](../build/readouts/GATE-GW.md) "
    "PASSED |", "", "Prose after the table.", ""])
NR04 = ("NR-04", R.SITE_DATA_REL + "/keep.json")
# R9.18: the reader docs, the landed export and the two listed texts
WRITE_UP, _BLOCK = next(iter(R.docblocks.FROZEN))
SIGNED = next(m.group(0) for m in R.docblocks.GEN.finditer(
    (R.ROOT / WRITE_UP).read_text(encoding="utf-8"))
    if m.group(3) == _BLOCK)
LINES = {"p2-fp": "- new  <!-- p2-fp · x@2 -->", "p4": "- four  <!-- p4 · y@1 -->"}


def blk(bid, line=None):
    return "<!-- result:%s:begin -->\n%s\n<!-- result:%s:end -->\n" % (
        bid, line or LINES[bid], bid)


STATUS = "# s\n" + blk("p2-fp", "- old  <!-- p2-fp · x@1 -->") + blk("p4")
DOCS = {R.STATUS_REL: STATUS, WRITE_UP: SIGNED + "\n" + blk("p4"),
        "docs/other.md": blk("p4"),
        R.TEXT_PATHS[0]: "gates (GATE-GW)\n",
        R.TEXT_PATHS[1]: "- [ ] GATE-GW / rest\n",
        R.LEDGER_REL: "## GATE DECISIONS\n\n| date | ticket | a | b | kind |"
        "\n|---|---|---|---|---|\n| 2026-01-01 | GATE-GW | x | PASSED | "
        "decision |\n\n## NEXT\n",
        "scripts/site/build.py": """import sys
from pathlib import Path
a = sys.argv
if "--readme-findings" in a:
    sys.stdout.write(%r)
if "--emit" in a:
    for n in ("keep.json", "old.json", "wide.json", "manifest.json",
              "changelog.json"):
        Path("docs/results/site-data", n).write_text("{}")
if "--out" in a:
    d = Path(a[a.index("--out") + 1])
    d.mkdir()
    (d / "index.html").write_text(a[a.index("--profile") + 1])
""" % ("\n".join(LINES.values()) + "\n")}
EDITS = [{"path": R.TEXT_PATHS[0], "old": "GATE-GW)", "new":
          "GATE-GW, GATE-GX)"},
         {"path": R.TEXT_PATHS[1], "old": "GATE-GW /", "new":
          "GATE-GW / GATE-GX /"}]


def write_edits(root, edits=EDITS, **kw):
    (root / "2026-12-07-listed-edits.json").write_text(json.dumps(dict(
        {"schema": R.EDITS_SCHEMA, "gate": "GATE-GX", "edits": edits}, **kw)))


def register(nr):
    """A register in the committed one-row-per-line form; ``nr`` rows are
    (id, pinned path), each pinned to the pre-emit bytes ``{}`` of
    ``emit``'s files' old content."""
    rows = ",\n".join('  {"id": "%s", "record": "%s", "sha256": "%s"}'
                      % (i, path, OLD_SHA) for i, path in nr)
    return ('{\n "claims": [],\n "nr": [\n%s\n ],\n "surfaces": '
            '{"reader": ["docs/status.md", "docs/other.md"], "write_up": '
            '["docs/results/*-first-results.md"]}\n}\n' % rows)


OLD_SHA = hashlib.sha256(b"old").hexdigest()


def tree(tmp, name, cfg=BASE, project=PROJECT, table_sha=None,
         form=R.committed_form, nr=(NR04,)):
    root = Path(tmp) / name
    (root / "scripts/site/config").mkdir(parents=True)
    (root / "scripts/site/hhsite").mkdir(parents=True)
    (root / R.SITE_DATA_REL).mkdir(parents=True)
    for n in ("keep.json", "wide.json"):  # the pre-emit site-data bytes
        (root / R.SITE_DATA_REL / n).write_text("old")
    (root / R.INPUTS_REL).write_text(form(cfg))
    (root / R.PROJECT_REL).write_text(project)
    drafts = root / "drafts"
    drafts.mkdir()
    data = (json.dumps(DRAFT, indent=2, sort_keys=True) + "\n").encode()
    (drafts / "spend-2026-12-07.json").write_bytes(data)
    sha = table_sha or hashlib.sha256(data).hexdigest()
    (root / "docs/build/readouts").mkdir(parents=True)
    (root / DRAFT["readout"]).write_text(
        "# readout\nStatus: PASSED   <!-- … -->\n\n%s\n\n| record | sha256 "
        "|\n|---|---|\n| docs/results/publication/spend-2026-12-07.json | "
        "%s |\n\n## next\n" % (R.TABLE_HEADING, sha))
    (root / R.README_REL).write_text(README)
    (root / R.REGISTER_REL).parent.mkdir(parents=True)
    (root / R.REGISTER_REL).write_text(register(nr))
    for rel, text in DOCS.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text, encoding="utf-8")
    write_edits(root)
    plan = {"units": {"spend": {}}, "recorded_at": "2026-12-07",
            "readout": DRAFT["readout"], "retire": ["old"]}
    return root, plan, drafts


def emit(root):
    for n in ("keep.json", "old.json", "wide.json", "manifest.json",
              "changelog.json"):
        (root / R.SITE_DATA_REL / n).write_text("{}")


def refuses(name, fn, needle, exc=Refusal):
    try:
        fn()
    except exc as e:
        if needle in str(e):
            ok(name, str(e)[:90])
        else:
            fail(name, "refused for another reason: %s" % e)
        return
    except Exception as e:  # noqa: BLE001 — any other outcome fails the leg
        fail(name, "%s: %s" % (type(e).__name__, e))
        return
    fail(name, "accepted")


def leg_listed(tmp):
    root, plan, drafts = tree(tmp, "listed")
    R.land(root, plan, drafts, emit=emit, mint=Mint)
    readme = (root / R.README_REL).read_text()
    row = ("| 2026-12-07 | spend | [spend-2026-12-07.json](publication/spend-"
           "2026-12-07.json) — supersedes `spend-2026-11-30.json`; dataset "
           "revision `e76a2a77…` (`inputs_digest` `sha256:abababababababab…`)"
           " | [GATE-GX](../build/readouts/GATE-GX.md) PASSED |")
    want = README.replace("PASSED |\n\nProse", "PASSED |\n%s\n\nProse" % row)
    reg = json.loads((root / R.REGISTER_REL).read_text())
    new = hashlib.sha256(b"{}").hexdigest()
    bad = []
    if readme != want:
        bad.append("README is not the table plus the generated row")
    if reg["nr"] != [{"id": "NR-04", "record": NR04[1], "sha256": new}] or \
            (root / R.REGISTER_REL).read_text() != register([NR04]).replace(
                OLD_SHA, new):
        bad.append("register is not NR-04 alone re-pinned in place")
    # R9.18: a phase unit's row carries no figure the claims trace would
    # find bound to no claim
    doc = json.loads((drafts / "spend-2026-12-07.json").read_text())
    prow = R.readme_row(root, "x/phase-2-2026-12-07.json",
                        dict(doc, phase="phase-2"))
    found = [n.raw for p in numerals.paragraphs(prow)
             for n in numerals.numerals(p.ntext)]
    if found or not prow.startswith("| 2026-12-07 | phase-2 | "):
        bad.append("a phase row reads %r with figure(s) %s" % (
            prow[:30], found))
    (fail("listed", "; ".join(bad)) if bad else
     ok("listed", "one generated README row appended to the publication "
        "table; NR-04 re-pinned in place"))

    root, plan, drafts = tree(tmp, "repin", nr=(NR04, (
        "NR-09", R.SITE_DATA_REL + "/wide.json")))
    refuses("repin", lambda: R.land(root, plan, drafts, emit=emit,
                                    mint=Mint), "NR-09")
    refuses("outside", lambda: R.apply_listed(root, {
        R.README_REL: "x", "docs/results/other.md": "x"}), "outside")
    names = [n for n, _c in R.steps("p.json", "d", root)]
    need = ["build-check", "check-publication", "mint-check",
            "test-check-site", "check-site-internal", "check-site-public",
            "check-reader-docs", "check-reader-docs-head",
            "test-check-reader-docs", "register-check", "test_claims",
            "test-check-claims-trace", "check-claims-trace"]
    miss = [n for n in need if n not in names]
    (fail("steps", "missing %s" % miss) if miss else
     ok("steps", "%d steps: the existing legs plus the reader-docs and "
        "claims-trace legs" % len(names)))


def leg_blocks(tmp):
    root, plan, drafts = tree(tmp, "blocks")
    R.land(root, plan, drafts, emit=emit, mint=Mint)
    want = dict(DOCS, **{
        R.STATUS_REL: STATUS.replace("- old  <!-- p2-fp · x@1 -->",
                                     LINES["p2-fp"]),
        R.TEXT_PATHS[0]: "gates (GATE-GW, GATE-GX)\n",
        R.TEXT_PATHS[1]: "- [ ] GATE-GW / GATE-GX / rest\n"})
    bad = [rel for rel, text in want.items()
           if (root / rel).read_text(encoding="utf-8") != text]
    if R.LISTED_PATHS != (R.README_REL, R.REGISTER_REL, "docs/status.md",
                          "docs/results/publication/README.md",
                          "docs/results/publication/CHECKLIST.md"):
        bad.append("LISTED_PATHS %s" % (R.LISTED_PATHS,))
    (fail("blocks", "not as landed: %s" % bad) if bad else
     ok("blocks", "status p2-fp rewritten; the signed block and every other "
        "doc byte-unchanged; both texts edited"))
    stale = blk("p4", "- stale  <!-- p4 · y@1 -->")
    for n, (rel, text, needle) in enumerate((
            (R.STATUS_REL, STATUS.replace(blk("p4"), stale), "would change"),
            ("docs/other.md", stale, "would change docs/other.md"),
            (WRITE_UP, SIGNED + "\n" + stale, "would change " + WRITE_UP),
            (WRITE_UP, SIGNED.replace("0 were", "1 were") + "\n",
             "not its signed text"))):
        root, plan, drafts = tree(tmp, "blocks-%d" % n)
        (root / rel).write_text(text, encoding="utf-8")
        refuses("blocks", lambda: R.land(root, plan, drafts, emit=emit,
                                         mint=Mint), needle)
    path, old, new = (EDITS[0][k] for k in ("path", "old", "new"))
    root, plan, drafts = tree(tmp, "texts")
    for edits, kw, needle in (
            ([dict(EDITS[0], path=R.STATUS_REL)], {}, "outside"),
            ([dict(EDITS[0], old="absent", new="absent GATE-GX")], {},
             "0 time(s)"),
            ([dict(EDITS[0], old="GATE-GW", new="GATE-GX")], {},
             "not an insertion"),
            ([dict(EDITS[0], old="gates (GATE-GW)", new="GATE-GX is the "
                   "only gate from now on")], {}, "not an insertion"),
            ([dict(EDITS[0], new="GATE-GW, or others)")], {},
             "not an insertion naming"),
            (EDITS, {"gate": "GATE-GY"}, "schema or gate"),
            (None, {}, "unreadable")):
        write_edits(root, edits, **kw)
        refuses("texts", lambda: R.text_edits(root, plan, drafts), needle)
    (root / path).write_text("%s %s\n" % (old, old))
    write_edits(root)
    refuses("texts", lambda: R.text_edits(root, plan, drafts), "2 time(s)")
    (root / "2026-12-07-listed-edits.json").unlink()
    refuses("texts", lambda: R.text_edits(root, plan, drafts), "unreadable")


def git(root, *args):
    return subprocess.run(
        ["git", "-C", str(root), "-c", "user.name=t", "-c",
         "user.email=t@invalid", *args], capture_output=True, text=True,
        check=True).stdout


def repo(tmp, name, ro=lambda s: s, ledger=lambda s: s):
    """``tree`` committed as a repository whose readout is PENDING."""
    root, plan, drafts = tree(tmp, name)
    f = root / plan["readout"]
    f.write_text(ro(f.read_text().replace("PASSED", "PENDING")))
    f = root / R.LEDGER_REL
    f.write_text(ledger(f.read_text()))
    (root / "plan.json").write_text(json.dumps(plan))
    git(root, "init", "-q")
    git(root, "add", "-A")
    git(root, "commit", "-qm", "seed")
    return root, plan, drafts


def rehearse(root, **kw):
    """``R.rehearse`` over a synthetic repository, no check steps run."""
    class M(Mint):
        load_plan = staticmethod(lambda p: json.loads(Path(p).read_text()))
    was, out = (R.ROOT, R._mint_module), io.StringIO()
    R.ROOT, R._mint_module = root.resolve(), lambda: M
    try:
        with contextlib.redirect_stdout(out):
            rc = R.rehearse(root / "plan.json", root / "drafts",
                            R.TABLE_HEADING, only=("no-step",), **kw)
    finally:
        R.ROOT, R._mint_module = was
    return rc, out.getvalue()


def leg_pre_gate(tmp):
    root, plan, _d = repo(tmp, "gate")
    refuses("pre-gate", lambda: rehearse(root), "Status PENDING, not PASSED")
    keep, bad = Path(tmp) / "trees", []
    messages, real = [], R._commit
    R._commit = lambda c, m: messages.append(m) or real(c, m)
    try:
        rc, out = rehearse(root, pre_gate=True, keep_trees=keep)
    finally:
        R._commit = real
    lines = out.strip().split("\n")
    want = [ln for ln in lines if "PASSED" in ln or "Status" in ln
            or "README rows" in ln or "committed locally" in ln] + lines[-1:]
    if rc or len(want) < 5 or any(R.SIMULATED not in ln for ln in want):
        bad.append("rc %d; unlabelled: %s" % (rc, [
            ln for ln in want if R.SIMULATED not in ln]))
    if len(messages) != 2 or any(R.SIMULATED not in m for m in messages):
        bad.append("clone commit messages %s" % messages)
    if any(plan["readout"] in ln for ln in lines[lines.index(
            "rehearse: touched paths"):]):
        bad.append("the readout is listed as a touched path")
    if git(root, "status", "--porcelain") or \
            git(root, "rev-list", "--all", "--count").strip() != "1":
        bad.append("the worktree or its history changed")
    for prof in ("internal", "public"):
        if "tree %s sha256 %s (1 files" % (
                prof, R.tree_sha256(keep / prof)[0]) not in out:
            bad.append("the kept %s tree is not the hashed one" % prof)
    if R.SIMULATED not in (keep / "SIMULATED.txt").read_text() or \
            sorted(f.name for f in keep.iterdir()) != [
                "SIMULATED.txt", "internal", "public"]:
        bad.append("the marker file is missing or misplaced")
    (fail("pre-gate", "; ".join(bad)) if bad else
     ok("pre-gate", "%d status lines and both clone commits labelled; the "
        "worktree unchanged; the kept trees hash as printed" % len(want)))

    row = "| 2026-01-02 | %s | x | PASSED | decision |\n\n## NEXT"
    for name, kw, needle in (
            ("passed", {"ro": lambda s: s.replace("PENDING", "PASSED")},
             "not PENDING"),
            ("signed", {"ro": lambda s: s + "\n## Signature\n"},
             "Signature block"),
            ("signed-by", {"ro": lambda s: s + "\nSigned by: x\n"},
             "Signature block"),
            ("decided", {"ledger": lambda s: s.replace(
                "\n## NEXT", row % "GATE-GX")}, "row passes GATE-GX"),
            ("no-region", {"ledger": lambda s: "# none\n"}, "no GATE")):
        other = repo(tmp, "gate-" + name, **kw)[0]
        refuses("pre-gate", lambda: rehearse(other, pre_gate=True), needle)
    other = repo(tmp, "gate-token", ledger=lambda s: s.replace(
        "\n## NEXT", row % "GATE-GX2"))[0]
    if rehearse(other, pre_gate=True)[0]:
        fail("pre-gate", "another gate's row blocked the rehearsal")
    refuses("pre-gate", lambda: rehearse(root, keep_trees=Path(tmp) / "n"),
            "--pre-gate only")
    for d, needle in ((root / "trees", "outside the repository"),
                      (Path(tmp), "outside the repository"),
                      (keep, "not new or empty")):
        refuses("pre-gate", lambda: rehearse(root, pre_gate=True,
                                             keep_trees=d), needle)
    top = R.ROOT
    users = [str(f.relative_to(top)) for d, g in (
        (".github", "**/*.y*ml"), ("scripts", "**/*.sh"))
        for f in sorted((top / d).glob(g))
        if "--pre-gate" in f.read_text(encoding="utf-8")]
    (fail("pre-gate", "passed by %s" % users) if users else
     ok("pre-gate", "no workflow or shell script passes the flag"))


B1 = {"schema": packets.OVERLAY_SCHEMA,
      "add": [{"id": "b", "path": "x/b.json", "phase": "spend"},
              {"id": "c", "path": "x/c1.json", "phase": "external"}]}
B2 = {"schema": packets.OVERLAY_SCHEMA,
      "replace": [{"id": "c", "path": "x/c2.json", "phase": "external"}],
      "add": [{"id": "d", "path": "x/d.json", "phase": "external"}]}


def order_root(root, cfg, dates=("2026-12-07", "2026-12-22")):
    """A synthetic root: two plans (batch 1 retires ``old``) and the
    committed config ``cfg``."""
    rels = []
    for n, (ov, date) in enumerate(zip((B1, B2), dates), 1):
        (root / ("ov%d.json" % n)).parent.mkdir(parents=True, exist_ok=True)
        (root / ("ov%d.json" % n)).write_text(json.dumps(ov))
        rel = "plan%d.json" % n
        (root / rel).write_text(json.dumps({
            "overlay": "ov%d.json" % n, "recorded_at": date,
            "retire": ["old"] if n == 1 else []}))
        rels.append(rel)
    (root / R.INPUTS_REL).parent.mkdir(parents=True, exist_ok=True)
    (root / R.INPUTS_REL).write_text(json.dumps(cfg))
    return tuple(rels)


def leg_order(root):
    bad = []
    s0 = BASE
    s1 = packets.apply_overlay(s0, dict(B1, remove=["old"]))
    s2 = packets.apply_overlay(s1, B2)
    rels = order_root(root, s0)
    ovs = [b[2] for b in packets.landing_batches(root, rels)]
    for k, cfg in enumerate((s0, s1, s2)):
        order_root(root, cfg)
        got = packets.landed_count(cfg, ovs)
        st = [packets.plan_state(root, r, rels) for r in rels] if k else []
        want = [packets.LANDED if n < k else packets.PRE_LANDING
                for n in range(2)]
        if got != k or (k and st != want):
            bad.append("tree %d reads %d, plans %s" % (k, got, st))
        for j, cfg_j in enumerate((s1, s2), 1):
            if packets.state_config(cfg, ovs, j) != cfg_j:
                bad.append("state_config %d -> %d" % (k, j))
        if k and packets.plan_config(root, rels[1], False, rels) != s1:
            bad.append("plan_config(batch 2, pre) at tree %d" % k)
    try:
        packets.overlay_state(s2, ovs[0])
        bad.append("the single-plan reading accepted the batch-2 tree")
    except Refusal:
        pass
    order_root(root, s0)
    cases = (
        ("part-applied", lambda: packets.landed_count(dict(
            s1, inputs=s1["inputs"] + B2["add"]), ovs), "mixed tree"),
        ("out of order", lambda: packets.landing_batches(
            root, order_root(root, s0, ("2026-12-22", "2026-12-07"))),
         "ambiguous landing order"),
        ("unreconstructable", lambda: packets.state_config(s2, ovs, 0),
         "not reconstructable"),
        ("predecessor", lambda: packets.plan_state(
            order_root(root, s0) and root, rels[1], rels), "has not landed"))
    for name, fn, needle in cases:
        try:
            fn()
            bad.append("%s accepted" % name)
        except Refusal as e:
            if needle not in str(e):
                bad.append("%s refused for another reason: %s" % (name, e))
    (fail("order", "; ".join(bad)) if bad else
     ok("order", "three trees read 0, 1, 2 (batch 2 superseding batch 1's "
        "entry); each state derived from each tree; part-applied, "
        "out-of-order, unreconstructable and predecessor-pending refuse"))


def main():
    with tempfile.TemporaryDirectory(prefix="hh-rehearse-test.") as tmp:
        root, plan, drafts = tree(tmp, "applied")
        touched = R.land(root, plan, drafts, emit=emit, mint=Mint)
        cfg = json.loads((root / R.INPUTS_REL).read_text())
        want = packets.apply_overlay(BASE, dict(OVERLAY, remove=["old"]))
        proj = (root / R.PROJECT_REL).read_text()
        sd = sorted(f.name for f in (root / R.SITE_DATA_REL).iterdir())
        rel = "docs/results/publication/spend-2026-12-07.json"
        bad = []
        if cfg != want or (root / R.INPUTS_REL).read_text() != \
                R.committed_form(want):
            bad.append("inputs.json is not the overlay applied, committed "
                       "form")
        if proj != PROJECT.replace('    "old.json": (keep, ("old",)),\n',
                                   ""):
            bad.append("project.py is not exactly the retired entry removed")
        if sd != ["changelog.json", "keep.json", "manifest.json",
                  "wide.json"]:
            bad.append("site-data %s" % sd)
        if (root / rel).read_bytes() != (drafts / Path(rel).name)\
                .read_bytes() or (root / (rel + ".sha256")).read_text() != \
                "%s  %s\n" % (hashlib.sha256((root / rel).read_bytes())
                              .hexdigest(), rel):
            bad.append("draft or sidecar wrong")
        if set(touched) != {R.INPUTS_REL, R.PROJECT_REL, rel, rel + ".sha256",
                            R.SITE_DATA_REL + "/old.json",
                            *R.LISTED_PATHS}:
            bad.append("touched %s" % touched)
        if packets.overlay_state(cfg, Mint.batch_overlay(root, plan)) != \
                packets.LANDED:
            bad.append("the result does not read landed")
        (fail("applied", "; ".join(bad)) if bad else
         ok("applied", "overlay + remove applied; one FILES entry and its "
            "stale site-data removed; draft + sidecar written; reads landed"))

        root, plan, drafts = tree(tmp, "sha", table_sha="0" * 64)
        before = (root / R.INPUTS_REL).read_text()
        refuses("sha", lambda: R.land(root, plan, drafts, emit=emit,
                                      mint=Mint), "records table")
        if (root / R.INPUTS_REL).read_text() != before:
            fail("sha", "inputs.json written before the refusal")

        landed = packets.apply_overlay(BASE, dict(OVERLAY, remove=["old"]))
        root, plan, drafts = tree(tmp, "landed", cfg=landed)
        refuses("landed", lambda: R.land(root, plan, drafts, emit=emit,
                                         mint=Mint), "n/a{landed}",
                exc=R.Landed)

        mixed = dict(BASE, inputs=BASE["inputs"] + OVERLAY["add"])
        root, plan, drafts = tree(tmp, "mixed", cfg=mixed)
        refuses("mixed", lambda: R.land(root, plan, drafts, emit=emit,
                                        mint=Mint), "mixed tree")

        root, plan, drafts = tree(tmp, "roundtrip",
                                  form=lambda c: json.dumps(c, indent=2))
        refuses("roundtrip", lambda: R.land(root, plan, drafts, emit=emit,
                                            mint=Mint), "round-trip")

        twice = PROJECT.replace('    "keep.json": (keep, ("a",)),',
                                '    "keep.json": (keep, ("a", "old")),')
        root, plan, drafts = tree(tmp, "files", project=twice)
        refuses("files", lambda: R.land(root, plan, drafts, emit=emit,
                                        mint=Mint), "want exactly 1")
        leg_listed(tmp)
        leg_blocks(tmp)
        leg_pre_gate(tmp)
        leg_order(Path(tmp) / "order")
    print("test_rehearse: %s" % ("FAIL" if fails else "OK"))
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
