#!/usr/bin/env python3
"""landing-state.py — R9.18 (ADR-0519), a test helper: bring a seeded
fixture tree to the state before (``pre``) or after (``post``) the landing
of the newest committed batch, whatever state the checkout is in.

    python3 scripts/ci/landing-state.py SEED pre|post

It writes the seed's ``inputs.json`` (``packets.state_config`` over the
checkout's committed plans) and the input files that config names, adds or
removes the batch's records, re-emits the site data with the seed's own
generator, and applies the landing's own register re-pin and
``block_edits``. A record's row in docs/results/README.md is a stand-in,
and the gate's readout is copied as committed, so no gate is simulated
here. In ``pre``, a page's link to a removed record points to the record it
supersedes, as a page of that time did (DOC9.1); a unit's first record has
no predecessor, so its link becomes plain text. Used by test-check-reader-docs.sh and test-check-claims-trace.sh;
writes in SEED only. Stdlib only.
"""
import importlib.util
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
_spec = importlib.util.spec_from_file_location(
    "rehearse_landing", ROOT / "scripts/site/rehearse-landing.py")
R = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(R)


def redirect_links(seed, gone):
    """Markdown links to the removed records, by ``gone`` {name:
    predecessor's name or None}; no other byte of a page changes."""
    if not gone:
        return []
    link = re.compile(r"\[([^\]]*)\]\(([^()\s]*/)?(%s)\)"
                      % "|".join(map(re.escape, sorted(gone))))

    def to(m):
        old = gone[m.group(3)]
        return "[%s](%s%s)" % (m.group(1), m.group(2) or "", old) \
            if old else m.group(1)
    done = []
    for p in sorted(seed.rglob("*.md")):
        t = p.read_bytes().decode("utf-8")
        new = link.sub(to, t)
        if new != t:
            p.write_bytes(new.encode("utf-8"))
            done.append(p.relative_to(seed).as_posix())
    return done


def set_records(seed, plan_rel, plan, landed):
    """The batch's records, sidecars and README rows, present or absent."""
    readme = seed / R.README_REL
    lines = readme.read_text(encoding="utf-8").split("\n")
    gone = {}
    for unit in sorted(plan["units"]):
        name = "%s-%s.json" % (unit, plan["recorded_at"])
        rel = "%s/%s" % (R.publication.PUB_DIR_REL, name)
        lines = [ln for ln in lines if "](publication/%s)" % name not in ln]
        for f in (seed / rel, seed / (rel + ".sha256")):
            f.unlink(missing_ok=True)
        data = ((ROOT / plan_rel).parent / "drafts" / name).read_bytes()
        if not landed:
            old = json.loads(data).get("supersedes")
            gone[name] = Path(old).name if old else None
            continue
        (seed / rel).write_bytes(data)
        (seed / (rel + ".sha256")).write_text(
            R.records.sidecar_text(R.sha256_hex(data), rel))
        if R.PUB_TABLE_HEADER in lines:
            lines.insert(lines.index(R.PUB_TABLE_HEADER) + 2, "| %s | %s | "
                         "[%s](publication/%s) — a test stand-in | n/a |"
                         % (plan["recorded_at"], unit, name, name))
    readme.write_text("\n".join(lines), encoding="utf-8")
    redirect_links(seed, gone)
    ro = seed / plan["readout"]  # as committed, whatever its status
    if landed and not ro.is_file():
        ro.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / plan["readout"], ro)


def main(seed, state):
    seed = Path(seed).resolve()
    if ROOT == seed or ROOT in seed.parents:
        raise SystemExit("landing-state: SEED is inside the checkout")
    batches = R.packets.landing_batches(ROOT)
    n = len(batches) - {"pre": 1, "post": 0}[state]
    f = seed / R.INPUTS_REL
    cfg = R.packets.state_config(json.loads(f.read_text(encoding="utf-8")),
                                 [b[2] for b in batches], n)
    for e in cfg["inputs"]:
        if not (seed / e["path"]).is_file():
            (seed / e["path"]).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / e["path"], seed / e["path"])
    before = R._change_shas(seed)
    f.write_text(R.committed_form(cfg), encoding="utf-8")
    R._emit(seed)
    set_records(seed, batches[-1][0], batches[-1][1], state == "post")
    edits = R.repin_edits(seed, {k: v for k, v in R._change_shas(seed).items()
                                 if before.get(k) != v})
    edits.update(R.block_edits(seed))
    print("landing-state: %s at %d of %d batches; rewritten: %s"
          % (seed.name, n, len(batches), R.apply_listed(seed, edits)))


if __name__ == "__main__":
    main(*sys.argv[1:])
