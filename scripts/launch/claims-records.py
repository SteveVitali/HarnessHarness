#!/usr/bin/env python3
"""claims-records.py — R8.31a (ADR-0489; REQ-LE-111, REQ-LA-001): mint the
dated records the claims register's new NR rows cite, and re-check them.

    claims-records.py crate-count [--out REL]
    claims-records.py reader-limits [--out REL]
    claims-records.py check RECORD

``crate-count`` reads the workspace with ``cargo metadata --no-deps
--offline --format-version 1`` (members; ``publish = false`` → not
published) and the v0.2.0 release record's post-publish verification
table (the crates verified on crates.io at 0.2.0), and refuses unless
the publishable set equals the verified set. ``reader-limits`` copies the
``scripts/readerdocs.py`` limits that ``docs/style.md`` states
(``SVG_MAX``, ``MERMAID_CEILING``). Each writes
``docs/build/reports/launch/<date>-<kind>.json`` (UTC date) unless
``--out`` names another repository path. ``check`` recomputes a record's
values from the live sources and exits 1 when they differ. Exit 0 ok,
1 differs or refused, 2 usage.
"""
import datetime
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFY = "docs/build/reports/2026-12-09-r8.27-release/post-publish-verify.tsv"
RELEASE = "docs/build/reports/2026-12-09-v0.2.0-release-record.md"
READERDOCS = "scripts/readerdocs.py"
SCHEMAS = {"crate-count": "hh-crate-count/1",
           "reader-limits": "hh-reader-doc-limits/1"}


def _sha(rel):
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()


def crate_count():
    meta = json.loads(subprocess.run(
        ["cargo", "metadata", "--no-deps", "--offline", "--format-version",
         "1"], cwd=ROOT, check=True, capture_output=True, text=True).stdout)
    pkgs = [p for p in meta["packages"] if p["id"] in meta["workspace_members"]]
    publishable = sorted(p["name"] for p in pkgs if p["publish"] != [])
    rows = (ROOT / VERIFY).read_text().splitlines()
    head = rows[0].split("\t")  # one row per crate; a summary line
    verified = sorted(r.split("\t")[0] for r in rows[1:]  # has no columns
                      if len(r.split("\t")) == len(head))
    if publishable != verified:
        raise SystemExit("claims-records: refused — publishable %d != "
                         "verified %d (%s)" % (len(publishable), len(verified),
                         sorted(set(publishable) ^ set(verified))))
    return {"workspace": {"members": len(pkgs), "not_published": sorted(
                p["name"] for p in pkgs if p["publish"] == [])},
            "publish_set": {"count": len(publishable), "names": publishable},
            "sources": {"cargo_metadata": "cargo metadata --no-deps "
                        "--offline --format-version 1",
                        "release_record": {"path": RELEASE,
                                           "sha256": _sha(RELEASE)},
                        "verification": {"path": VERIFY,
                                         "sha256": _sha(VERIFY)}}}


def reader_limits():
    sys.path.insert(0, str(ROOT / "scripts"))
    import readerdocs as rd
    return {"svg_max_kb": rd.SVG_MAX // 1024, "svg_max_bytes": rd.SVG_MAX,
            "mermaid_ceiling": rd.MERMAID_CEILING,
            "sources": {"code": {"path": READERDOCS,
                                 "names": ["SVG_MAX", "MERMAID_CEILING"]}}}


KINDS = {"crate-count": crate_count, "reader-limits": reader_limits}
VOLATILE = ("recorded_at", "sources")  # check compares the values only


def main(argv):
    if len(argv) == 2 and argv[0] == "check":
        rec = json.loads(Path(argv[1]).read_text())
        kind = {v: k for k, v in SCHEMAS.items()}.get(rec.get("schema"))
        if kind is None:
            print("claims-records: unknown schema %r" % rec.get("schema"),
                  file=sys.stderr)
            return 2
        live = KINDS[kind]()
        diff = sorted(k for k in set(live) | set(rec) if k not in VOLATILE
                      + ("schema", "producer") and live.get(k) != rec.get(k))
        print("claims-records: %s %s" % (argv[1], "differs: %s" % diff
                                         if diff else "equals the live "
                                         "values"))
        return 1 if diff else 0
    if not argv or argv[0] not in KINDS or len(argv) not in (1, 3) or (
            len(argv) == 3 and argv[1] != "--out"):
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    now = datetime.datetime.now(datetime.timezone.utc)
    rec = dict(schema=SCHEMAS[argv[0]], producer="scripts/launch/claims-"
               "records.py %s" % argv[0],
               recorded_at=now.strftime("%Y-%m-%dT%H:%M:%SZ"),
               **KINDS[argv[0]]())
    out = ROOT / (argv[2] if len(argv) == 3 else
                  "docs/build/reports/launch/%s-%s.json"
                  % (now.strftime("%Y-%m-%d"), argv[0]))
    out.write_text(json.dumps(rec, indent=2, sort_keys=True) + "\n")
    print("claims-records: wrote %s" % out.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
