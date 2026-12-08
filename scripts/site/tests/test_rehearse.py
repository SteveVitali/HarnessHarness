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
    print("test_rehearse: %s" % ("FAIL" if fails else "OK"))
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
