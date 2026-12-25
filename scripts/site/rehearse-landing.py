#!/usr/bin/env python3
"""rehearse-landing.py — R8.22b (REQ-LB-301/302/319; ADR-0481): rehearse a
launch batch's landing commit in a scratch clone before it lands.

    python3 scripts/site/rehearse-landing.py --plan PLAN --drafts DIR
        [--table-heading TEXT] [--log-dir DIR] [--only SUBSTR ...]

The tool clones committed HEAD (a full clone: the recompute legs read the
tracked harvest payloads) into a scratch directory that is removed on exit,
applies the batch's commit-C change set there with the generator's own
functions (``land``; R8.23 may produce its commit C with the same
function), commits it locally inside the clone (never pushed; the clone's
remote is removed) because several checks read the index or HEAD, then
runs ``build.py --check``, ``check-publication.sh``, ``mint-publication.py
PLAN --check DIR``, every ``scripts/site/tests/test_*.py``,
``scripts/ci/test-check-site.sh``, ``check-site.sh --profile
internal|public`` and (R8.37a) the reader-docs and claims-trace checks —
``check-reader-docs.sh`` and its ``--head`` pass,
``scripts/ci/test-check-reader-docs.sh``, ``scripts/claims/register.py
--check``, ``scripts/claims/tests/test_claims.py``,
``scripts/ci/test-check-claims-trace.sh`` and ``check-claims-trace.sh`` —
inside the clone. It prints a transcript (UTC start,
exit code, command per step), the touched paths with their sha256 and
each profile's rendered tree sha256 (sha256 over the sorted
``<file sha256>  <path>`` lines of ``build.py --out``).

The change set (``land``):

* every draft's sha256 equals the readout's records table under
  ``--table-heading`` (GATE-G43 "Card marker (DS-5)") — the readout leg's
  own table reading (``publication.readout_lists``); a difference refuses
  before anything is applied;
* ``inputs.json`` = ``packets.apply_overlay`` of the committed config with
  the plan's overlay and ``remove`` = the plan's ``retire``, serialized in
  the committed file's form (``json.dumps(indent=2, sort_keys=True)``, no
  trailing newline) — refused unless the committed base round-trips
  byte-equal through that form;
* the ``project.FILES`` entries that name a retired id removed — refused
  unless each retired id is named by exactly one one-line entry;
* ``build.py --emit``, then the site-data files no ``FILES`` entry
  produces removed;
* the drafts copied byte-equal to ``docs/results/publication/`` and each
  sidecar written by ``records.sidecar_text``;
* the operator-ruled listed paths (R8.37a; GATE DECISIONS
  2026-12-22T21:52:32Z "Allow both, as at LP1", as R8.23 carried them):
  one ``docs/results/README.md`` publication-table row per landed record,
  generated from the record's own members (its path, the superseded
  head, the dataset revision and ``inputs_digest`` prefixes, the gate
  readout and its ``Status:``; no ``cl`` marker), and the claims
  register's ``NR-04`` sha256 re-pinned to the re-emitted file it pins
  (``listed_edits``; ``apply_listed`` writes them). It refuses a second
  register row whose pinned file the change set rewrote, and any listed
  edit outside those two files.

A HEAD that the state predicate (``mint-publication.batch_state``: the
plan-agnostic reading over the committed batches in landing order,
``packets.landed_count``; R8.37a) reads as landed is ``n/a{landed}`` (exit
3); a mixed tree, or a batch whose predecessor has not landed, refuses
(exit 2). The tool writes
nothing outside its scratch clone (and ``--log-dir``, when given). Exit 0
every step green, 1 a step failed, 2 refusal or usage, 3 ``n/a{landed}``.
``--only`` runs the named steps alone (a diagnostic; the proof runs all).
Stdlib only.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

SITE = Path(__file__).resolve().parent
ROOT = SITE.parent.parent
sys.path.insert(0, str(SITE))

from hhsite import packets, publication, records  # noqa: E402
from hhsite.values import Refusal  # noqa: E402

INPUTS_REL = "scripts/site/config/inputs.json"
PROJECT_REL = "scripts/site/hhsite/project.py"
SITE_DATA_REL = "docs/results/site-data"
TABLE_HEADING = "## Card marker (DS-5)"
README_REL = "docs/results/README.md"
REGISTER_REL = "scripts/claims/register.json"
# the operator-ruled listed paths of a landing commit (GATE DECISIONS
# 2026-12-22T21:52:32Z "Allow both, as at LP1 (Recommended)"; R8.23's
# 2026-12-08T06:17:55Z ruling) and the one register row they may re-pin
LISTED_PATHS = (README_REL, REGISTER_REL)
REPIN_ROWS = ("NR-04",)
PUB_TABLE_HEADER = "| Date | Phase | Publication record | Gate |"
# site-data files emit_bodies writes besides the FILES entries
ALWAYS_EMITTED = ("changelog.json", "manifest.json")


class Landed(Exception):
    """The typed ``n/a{landed}``: HEAD already is the batch's post-state."""


def _mint_module():
    """scripts/site/mint-publication.py — the one plan loader and overlay
    composition (CC1)."""
    spec = importlib.util.spec_from_file_location(
        "mint_publication", SITE / "mint-publication.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def sha256_hex(data):
    return hashlib.sha256(data).hexdigest()


def committed_form(cfg):
    """inputs.json's committed spelling: sorted keys, indent 2, no
    trailing newline."""
    return json.dumps(cfg, indent=2, sort_keys=True)


def readout_section(text, heading):
    """The readout lines from the ``heading`` line to the next ``## ``
    heading (the records table the gate signed)."""
    lines = text.splitlines()
    start = [n for n, ln in enumerate(lines) if ln.startswith(heading)]
    if len(start) != 1:
        raise Refusal("readout: heading %r found %d time(s), want 1"
                      % (heading, len(start)))
    out = []
    for ln in lines[start[0] + 1:]:
        if ln.startswith("## "):
            break
        out.append(ln)
    return "\n".join(out)


def check_drafts(root, plan, drafts_dir, heading=TABLE_HEADING):
    """{landing rel: draft bytes}; refuses unless the drafts are exactly
    the plan's units and each sha256 is in the readout's table."""
    drafts_dir = Path(drafts_dir)
    want = {"%s-%s.json" % (u, plan["recorded_at"]) for u in plan["units"]}
    have = {f.name for f in drafts_dir.glob("*.json")} \
        if drafts_dir.is_dir() else set()
    if have != want:
        raise Refusal("drafts %s: %s != the plan's units %s"
                      % (drafts_dir, sorted(have), sorted(want)))
    ro = Path(root) / plan["readout"]
    if not ro.is_file():
        raise Refusal("readout %s absent" % plan["readout"])
    section = readout_section(ro.read_text(encoding="utf-8"), heading)
    out = {}
    for name in sorted(want):
        data = (drafts_dir / name).read_bytes()
        rel = "%s/%s" % (publication.PUB_DIR_REL, name)
        if not publication.readout_lists(section, rel, sha256_hex(data)):
            raise Refusal("draft %s sha256 %s… is not the %s records table's "
                          "(%s)" % (name, sha256_hex(data)[:12], heading,
                                    plan["readout"]))
        out[rel] = data
    return out


def landed_inputs(root, plan, mint=None):
    """The rehearsed inputs.json text; raises ``Landed`` on a landed
    config and refuses a mixed one or a base that does not round-trip."""
    mint = mint or _mint_module()
    raw = (Path(root) / INPUTS_REL).read_text(encoding="utf-8")
    cfg = json.loads(raw)
    if committed_form(cfg) != raw:
        raise Refusal("%s does not round-trip byte-equal through "
                      "json.dumps(indent=2, sort_keys=True)" % INPUTS_REL)
    ov = mint.batch_overlay(Path(root), plan)
    # the plan-agnostic reading over the batches in landing order (R8.37a)
    if mint.batch_state(Path(root), plan, cfg) == packets.LANDED:
        raise Landed("n/a{landed}: %s already is the batch's post-state"
                     % INPUTS_REL)
    return committed_form(packets.apply_overlay(cfg, ov))


_ENTRY_RE = re.compile(r'^    "([^"]+)": \((\w+(?:\.\w+)?), \(([^()]*)\)\),$')
_NAME_RE = re.compile(r'^    "([^"]+)": \(')


def files_removal(text, retire):
    """(new project.py text, removed FILES names, kept FILES names). Each
    retired id must be named on exactly one line of the ``FILES = {``
    block, and that line must be a whole one-line entry."""
    lines = text.split("\n")
    start = [n for n, ln in enumerate(lines) if ln == "FILES = {"]
    if len(start) != 1:
        raise Refusal("%s: 'FILES = {' found %d time(s)"
                      % (PROJECT_REL, len(start)))
    block = []
    for n in range(start[0] + 1, len(lines)):
        if lines[n] == "}":
            break
        block.append(n)
    else:
        raise Refusal("%s: the FILES block is not closed" % PROJECT_REL)
    drop = {}
    for rid in retire:
        hits = [n for n in block if '"%s"' % rid in lines[n]
                or '"%s?"' % rid in lines[n]]
        if len(hits) != 1:
            raise Refusal("FILES: retired id %r is named on %d line(s), want "
                          "exactly 1" % (rid, len(hits)))
        m = _ENTRY_RE.match(lines[hits[0]])
        if not m:
            raise Refusal("FILES: retired id %r is not on a one-line entry: "
                          "%r" % (rid, lines[hits[0]].strip()))
        drop[hits[0]] = m.group(1)
    names = [_NAME_RE.match(lines[n]).group(1) for n in block
             if _NAME_RE.match(lines[n])]
    removed = sorted(set(drop.values()))
    if len(drop) != len(removed) or any(names.count(r) != 1
                                        for r in removed):
        raise Refusal("FILES: entries %s are not found once each" % removed)
    return ("\n".join(ln for n, ln in enumerate(lines) if n not in drop),
            removed, sorted(set(names) - set(removed)))


def _change_shas(root):
    """{rel: sha256} of every file the change set may rewrite: the config,
    project.py and the site-data directory."""
    root = Path(root)
    fs = [root / INPUTS_REL, root / PROJECT_REL] + sorted(
        (root / SITE_DATA_REL).rglob("*"))
    return {f.relative_to(root).as_posix(): sha256_hex(f.read_bytes())
            for f in fs if f.is_file()}


def readme_row(root, rel, doc):
    """One publication-table row for a landed record, from its own members
    (the LP1 rows' form; no ``cl`` marker): the record linked, the head it
    supersedes, the dataset revision and ``inputs_digest`` prefixes, and
    the gate readout linked with its ``Status:`` word, which must be
    PASSED — the readout leg's token, read by publication.readout_status
    (the one reader, ADR-0512)."""
    ro = Path(root) / doc["readout"]
    st = publication.readout_status(ro.read_text(encoding="utf-8")) \
        if ro.is_file() else None
    if st != "PASSED":
        raise Refusal("%s: readout %s Status %s, not PASSED"
                      % (rel, doc["readout"], st or "absent"))
    name = rel.rsplit("/", 1)[1]
    phase = doc["phase"]
    sup = (" — supersedes `%s`;" % doc["supersedes"]) \
        if doc.get("supersedes") else " —"
    gate = Path(doc["readout"]).stem
    link = os.path.relpath(doc["readout"], str(Path(README_REL).parent))
    return ("| %s | %s | [%s](publication/%s)%s dataset revision `%s…` "
            "(`inputs_digest` `%s…`) | [%s](%s) PASSED |"
            % (doc["recorded_at"], phase[len("phase-"):]
               if phase.startswith("phase-") else phase, name, name, sup,
               doc["dataset"]["revision"][:8], doc["inputs_digest"][:23],
               gate, link))


def listed_edits(root, drafts, rewritten):
    """{listed path: new text} — commit C's listed paths (one function, so
    R8.38 commits these bytes): the README publication rows of the landed
    records appended to the publication table, and the register rows that
    pin a file the change set rewrote re-pinned to its new sha256. Refuses
    a rewritten pin outside ``REPIN_ROWS``, a README that already lists a
    landed record, and a table or register row it cannot find once."""
    root = Path(root)
    out = {}
    text = (root / README_REL).read_text(encoding="utf-8")
    lines = text.split("\n")
    head = [n for n, ln in enumerate(lines) if ln == PUB_TABLE_HEADER]
    if len(head) != 1:
        raise Refusal("%s: the publication table header is found %d "
                      "time(s), want 1" % (README_REL, len(head)))
    end = head[0]
    while end < len(lines) and lines[end].startswith("|"):
        end += 1
    rows = []
    for rel, data in sorted(drafts.items()):
        name = rel.rsplit("/", 1)[1]
        if "](publication/%s)" % name in text:
            raise Refusal("%s already lists %s" % (README_REL, name))
        rows.append(readme_row(root, rel, json.loads(data)))
    out[README_REL] = "\n".join(lines[:end] + rows + lines[end:])
    reg_text = (root / REGISTER_REL).read_text(encoding="utf-8")
    reg = json.loads(reg_text)
    pins = [(r["id"], r["record"], r["sha256"]) for r in reg.get("nr", [])]
    pins += [(c["id"], s["path"], s["sha256"]) for c in reg.get("claims", [])
             for s in c.get("sources", []) if "sha256" in s]
    moved = sorted({rid for rid, path, _sha in pins if path in rewritten})
    extra = [rid for rid in moved if rid not in REPIN_ROWS]
    if extra:
        raise Refusal("the change set rewrote the file register row(s) %s "
                      "pin — only %s is a listed re-pin" % (extra,
                                                           list(REPIN_ROWS)))
    new = reg_text
    for rid, path, sha in pins:
        if rid not in moved or rewritten[path] == sha:
            continue
        hit = [ln for ln in new.split("\n") if '"id": "%s"' % rid in ln]
        if len(hit) != 1 or hit[0].count(sha) != 1:
            raise Refusal("%s: row %s is not one line pinning %s once"
                          % (REGISTER_REL, rid, sha[:12]))
        new = new.replace(hit[0], hit[0].replace(sha, rewritten[path]))
    want = json.loads(reg_text)
    for r in want.get("nr", []):
        if r["id"] in moved and r["record"] in rewritten:
            r["sha256"] = rewritten[r["record"]]
    if json.loads(new) != want:
        raise Refusal("%s: the re-pin changed more than the pinned sha256"
                      % REGISTER_REL)
    if new != reg_text:
        out[REGISTER_REL] = new
    return out


def apply_listed(root, edits):
    """Write the listed edits; refuses any path outside ``LISTED_PATHS``."""
    bad = sorted(set(edits) - set(LISTED_PATHS))
    if bad:
        raise Refusal("listed-path edit outside %s: %s"
                      % (list(LISTED_PATHS), bad))
    for rel, text in sorted(edits.items()):
        (Path(root) / rel).write_text(text, encoding="utf-8")
    return sorted(edits)


def _emit(root):
    r = subprocess.run([sys.executable, "scripts/site/build.py", "--emit"],
                       cwd=str(root), capture_output=True, text=True)
    if r.returncode:
        raise Refusal("build.py --emit exit %d: %s"
                      % (r.returncode, (r.stderr or r.stdout).strip()))


def land(root, plan, drafts_dir, heading=TABLE_HEADING, emit=_emit,
         mint=None):
    """Apply the batch's commit-C change set to the tree at ``root``.
    Returns the touched repo-relative paths (written or removed)."""
    root = Path(root)
    drafts = check_drafts(root, plan, drafts_dir, heading)
    inputs_text = landed_inputs(root, plan, mint)
    pf = root / PROJECT_REL
    project_text, _removed, kept = files_removal(
        pf.read_text(encoding="utf-8"), plan["retire"])
    before = _change_shas(root)
    (root / INPUTS_REL).write_text(inputs_text, encoding="utf-8")
    pf.write_text(project_text, encoding="utf-8")
    touched = [INPUTS_REL, PROJECT_REL]
    emit(root)
    keep = set(kept) | set(ALWAYS_EMITTED)
    sd = root / SITE_DATA_REL
    for f in sorted(sd.glob("*.json")):
        if f.name not in keep:
            f.unlink()
            touched.append("%s/%s" % (SITE_DATA_REL, f.name))
    for rel, data in sorted(drafts.items()):
        f = root / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(data)
        (root / (rel + ".sha256")).write_text(
            records.sidecar_text(sha256_hex(data), rel), encoding="utf-8")
        touched += [rel, rel + ".sha256"]
    after = _change_shas(root)
    rewritten = {k: v for k, v in after.items() if before.get(k) != v}
    touched += apply_listed(root, listed_edits(root, drafts, rewritten))
    return touched


def _git(clone, *args):
    return subprocess.run(["git", "-C", str(clone)] + list(args),
                          capture_output=True, text=True, check=True).stdout


def tree_sha256(top):
    rows = ["%s  %s" % (sha256_hex(f.read_bytes()), f.relative_to(top)
                        .as_posix())
            for f in sorted(Path(top).rglob("*")) if f.is_file()]
    return sha256_hex(("\n".join(rows) + "\n").encode()), len(rows)


def steps(plan_rel, drafts_rel, clone):
    py = sys.executable
    out = [("build-check", [py, "scripts/site/build.py", "--check"]),
           ("check-publication", ["bash", "scripts/check-publication.sh"]),
           ("mint-check", [py, "scripts/site/mint-publication.py", plan_rel,
                           "--check", drafts_rel])]
    for t in sorted((Path(clone) / "scripts/site/tests").glob("test_*.py")):
        out.append((t.stem, [py, "scripts/site/tests/%s" % t.name]))
    out += [("test-check-site", ["bash", "scripts/ci/test-check-site.sh"]),
            ("check-site-internal", ["bash", "scripts/check-site.sh",
                                     "--profile", "internal"]),
            ("check-site-public", ["bash", "scripts/check-site.sh",
                                   "--profile", "public"])]
    # R8.37a: the reader-docs and claims-trace checks a landing turns red
    # without its listed paths (R8.23's and R8.38's stops)
    out += [("check-reader-docs", ["bash", "scripts/check-reader-docs.sh"]),
            ("check-reader-docs-head", ["bash", "scripts/check-reader-docs.sh",
                                        "--head"]),
            ("test-check-reader-docs", ["bash",
                                        "scripts/ci/test-check-reader-docs.sh"]),
            ("register-check", [py, "scripts/claims/register.py", "--check"]),
            ("test_claims", [py, "scripts/claims/tests/test_claims.py"]),
            ("test-check-claims-trace", [
                "bash", "scripts/ci/test-check-claims-trace.sh"]),
            ("check-claims-trace", ["bash", "scripts/check-claims-trace.sh"])]
    return out


def _rel(p):
    p = Path(p).resolve()
    try:
        return p.relative_to(ROOT).as_posix()
    except ValueError:
        raise Refusal("%s is not inside the repository" % p)


def now():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def rehearse(plan_path, drafts_dir, heading, log_dir=None, only=()):
    plan_rel, drafts_rel = _rel(plan_path), _rel(drafts_dir)
    mint = _mint_module()
    plan = mint.load_plan(ROOT / plan_rel)
    head = _git(ROOT, "rev-parse", "HEAD").strip()
    tmp = Path(tempfile.mkdtemp(prefix="hh-rehearse."))
    try:
        clone = tmp / "repo"
        subprocess.run(["git", "clone", "--quiet", "--no-checkout",
                        str(ROOT), str(clone)], check=True)
        _git(clone, "checkout", "--quiet", "--detach", head)
        _git(clone, "remote", "remove", "origin")
        print("rehearse: %s clone of HEAD %s (full; remote removed)"
              % (now(), head[:12]))
        land(clone, plan, clone / drafts_rel, heading, mint=mint)
        print("rehearse: listed README rows (agent-drafted, from the records' "
              "members)")
        for ln in (clone / README_REL).read_text(encoding="utf-8").split(
                "\n"):
            if any("](publication/%s)" % Path(r).name in ln
                   for r in check_drafts(clone, plan, clone / drafts_rel,
                                         heading)):
                print("  " + ln)
        _git(clone, "add", "-A")
        _git(clone, "-c", "user.name=rehearse-landing",
             "-c", "user.email=rehearse-landing@invalid", "commit",
             "--quiet", "--no-verify", "-m",
             "rehearsal: commit C change set of %s (never pushed)" % plan_rel)
        print("rehearse: committed locally as %s (never pushed)"
              % _git(clone, "rev-parse", "HEAD").strip()[:12])
        # the commit's own paths (``land``'s list plus the site-data files
        # the emit rewrote)
        print("rehearse: touched paths")
        for row in _git(clone, "diff", "--name-status", "--no-renames",
                        "HEAD~1", "HEAD").splitlines():
            st, rel = row.split("\t", 1)
            f = clone / rel
            print("  %s %s  %s" % (st, sha256_hex(f.read_bytes())
                                   if f.is_file() else "(removed)", rel))
        for prof in ("internal", "public"):
            out = tmp / ("site-" + prof)
            r = subprocess.run([sys.executable, "scripts/site/build.py",
                                "--out", str(out), "--profile", prof],
                               cwd=str(clone), capture_output=True,
                               text=True)
            if r.returncode:
                print("rehearse: tree %s: build exit %d — %s"
                      % (prof, r.returncode, r.stderr.strip()[-400:]))
            else:
                sha, n = tree_sha256(out)
                print("rehearse: tree %s sha256 %s (%d files)"
                      % (prof, sha, n))
        logs = tmp / "logs"
        logs.mkdir()
        failed = []
        for name, cmd in steps(plan_rel, drafts_rel, clone):
            if only and not any(o in name for o in only):
                continue
            t0 = now()
            log = logs / ("%s.log" % name)
            with log.open("w") as fh:
                rc = subprocess.run(cmd, cwd=str(clone), stdout=fh,
                                    stderr=subprocess.STDOUT).returncode
            print("rehearse: step %s start %s exit %d — %s"
                  % (name, t0, rc, " ".join(c if c != sys.executable
                                            else "python3" for c in cmd)))
            if rc:
                failed.append(name)
        if log_dir:
            Path(log_dir).mkdir(parents=True, exist_ok=True)
            for f in logs.iterdir():
                shutil.copyfile(f, Path(log_dir) / f.name)
        print("rehearse: %s %s — %d step(s) failed%s"
              % (now(), "FAIL" if failed else "OK", len(failed),
                 (": " + ", ".join(failed)) if failed else ""))
        return 1 if failed else 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--plan", required=True)
    ap.add_argument("--drafts", required=True)
    ap.add_argument("--table-heading", default=TABLE_HEADING)
    ap.add_argument("--log-dir")
    ap.add_argument("--only", action="append", default=[])
    args = ap.parse_args(argv)
    sys.stdout.reconfigure(line_buffering=True)  # a live transcript
    try:
        return rehearse(args.plan, args.drafts, args.table_heading,
                        args.log_dir, args.only)
    except Landed as e:
        print("rehearse: %s" % e)
        return 3
    except Refusal as e:
        print("rehearse: refused — %s" % e, file=sys.stderr)
        return 2
    except subprocess.CalledProcessError as e:
        print("rehearse: refused — %s: %s" % (e.cmd, (e.stderr or "")
                                              .strip()), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
