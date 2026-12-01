#!/usr/bin/env python3
"""census — the dated Rust line census (hh-line-census/1; R8.12, launch
spec REQ-LE-111, Q-L64): physical lines of every tracked ``*.rs`` file
at a commit, split into generated (an ``@generated`` marker in the first
five lines), tests, src (incl. inline unit-test modules) and other.
Committed under ``docs/build/reports/launch/`` it is the NR row's
record; a line count is never a headline (Q-L64).

    python3 scripts/claims/census.py [--commit REV] --out PATH
"""
import argparse
import datetime
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
_GEN = re.compile(r"@generated")


def census(root, rev):
    def git(*a):
        return subprocess.check_output(["git", "-C", str(root)] + list(a))
    commit = git("rev-parse", rev).decode().strip()
    names = git("ls-tree", "-r", "--name-only", commit).decode().split("\n")
    split = {k: {"files": 0, "lines": 0}
             for k in ("src", "tests", "generated", "other")}
    gen = []
    for n in sorted(x for x in names if x.endswith(".rs")):
        blob = git("show", "%s:%s" % (commit, n))
        cls = "generated" if _GEN.search(b"\n".join(
            blob.split(b"\n")[:5]).decode("utf-8", "replace")) else \
            "tests" if "/tests/" in "/" + n else \
            "src" if "/src/" in "/" + n else "other"
        gen.extend([n] if cls == "generated" else [])
        split[cls]["files"] += 1
        split[cls]["lines"] += blob.count(b"\n")
    return {"schema": "hh-line-census/1", "commit": commit,
            "method": "git ls-tree *.rs at commit; physical lines "
                      "(newline count); classes by header then path",
            "split": split, "generated_paths": gen,
            "totals": {k: sum(v[k] for v in split.values())
                       for k in ("files", "lines")},
            "headline": False}


def main():
    ap = argparse.ArgumentParser(prog="census.py")
    ap.add_argument("--commit", default="HEAD")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    doc = census(ROOT, a.commit)
    doc["recorded_at"] = datetime.datetime.now(datetime.timezone.utc) \
        .strftime("%Y-%m-%dT%H:%M:%SZ")
    Path(a.out).write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n")
    print("census: %(files)s files, %(lines)s lines" % doc["totals"], "at",
          doc["commit"][:8], "→", a.out)


if __name__ == "__main__":
    main()
