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
import hashlib
import importlib.util
import json
import sys
import tempfile
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SITE))

from hhsite import packets  # noqa: E402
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


def tree(tmp, name, cfg=BASE, project=PROJECT, table_sha=None,
         form=R.committed_form):
    root = Path(tmp) / name
    (root / "scripts/site/config").mkdir(parents=True)
    (root / "scripts/site/hhsite").mkdir(parents=True)
    (root / R.SITE_DATA_REL).mkdir(parents=True)
    (root / R.INPUTS_REL).write_text(form(cfg))
    (root / R.PROJECT_REL).write_text(project)
    drafts = root / "drafts"
    drafts.mkdir()
    data = b'{"phase": "spend"}\n'
    (drafts / "spend-2026-12-07.json").write_bytes(data)
    sha = table_sha or hashlib.sha256(data).hexdigest()
    (root / "readout.md").write_text(
        "# readout\n\n%s\n\n| record | sha256 |\n|---|---|\n"
        "| docs/results/publication/spend-2026-12-07.json | %s |\n\n"
        "## next\n" % (R.TABLE_HEADING, sha))
    plan = {"units": {"spend": {}}, "recorded_at": "2026-12-07",
            "readout": "readout.md", "retire": ["old"]}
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
                            R.SITE_DATA_REL + "/old.json"}:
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
        leg_order(Path(tmp) / "order")
    print("test_rehearse: %s" % ("FAIL" if fails else "OK"))
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
