#!/usr/bin/env python3
"""verify-deploy.py — R8.9 (REQ-LB-336; note 49 F8, F18) post-deploy
verification of the results site.

After the operator's merge deploys (``pages.yml`` is unchanged), an
agent runs this at the merge commit. It builds the public profile in a
detached scratch worktree of that commit, fetches every file of that
tree from the Pages origin (bounded retries — Pages propagation),
compares bytes and both tree sha256s, reads the Pages run conclusion,
removes the worktree and writes one ``hh-site-deploy-verify/1`` record
(the codec lives in ``hhsite/records.py`` — CC1):

    python3 scripts/site/verify-deploy.py --commit <merge sha>
        [--base https://stevevitali.github.io/HarnessHarness/]
        [--out docs/build/reports/site/<D>-deploy-verify-<sha8>.json]
        [--attempts 10] [--interval 60]

Verdicts: ``verified`` (every file byte-equal, equal tree sha256s);
``refused{deploy_mismatch:<n>}`` — n files differ or are missing, never
a pass; ``inconclusive{pages_unreachable}`` — a transport failure that
survived every retry. Exit 0 verified, 1 refused, 3 inconclusive, 2
usage or a refusal before any fetch. The fetch is read-only; the record
is committed in the next PR. Stdlib only.

Self-test and offline use: ``--local-tree DIR`` compares a given local
build instead of building one; ``--base file:///…/`` reads a local copy
of the deployed tree; ``--no-pages-run`` records the run as a typed
absent (``scripts/site/tests/test_verify_deploy.py``). Any of these makes
the record ``mode: "self-test"`` — never a deploy attestation: a
self-test needs an explicit ``--out`` outside ``docs/build/reports/``,
and the codec admits ``mode: "deploy"`` only with an ``https://`` base
and a tree built at the commit (an unreadable Pages run stays a typed
absent in the record).
"""
import argparse
import datetime
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

SITE = Path(__file__).resolve().parent
ROOT = SITE.parent.parent
sys.path.insert(0, str(SITE))

import build_mock  # noqa: E402
from hhsite import records  # noqa: E402
from hhsite.values import Refusal  # noqa: E402

DEFAULT_BASE = "https://stevevitali.github.io/HarnessHarness/"
PRODUCER_REL = "scripts/site/verify-deploy.py"
OUT_DIR_REL = "docs/build/reports/site"


def git(*args, cwd=ROOT):
    r = subprocess.run(["git", "-C", str(cwd), *args], capture_output=True,
                       text=True)
    if r.returncode != 0:
        raise Refusal("git %s: %s" % (" ".join(args), r.stderr.strip()))
    return r.stdout.strip()


def build_at(commit, tmp):
    """The public profile built in a detached scratch worktree at
    ``commit``; the worktree is removed before returning."""
    wt = Path(tmp) / "wt"
    git("worktree", "add", "--detach", str(wt), commit)
    try:
        out = Path(tmp) / "local"
        env = dict(os.environ, GITHUB_SHA=commit)
        r = subprocess.run([sys.executable, str(wt / "scripts/site/build.py"),
                            "--out", str(out), "--profile", "public"],
                           cwd=str(wt), capture_output=True, text=True,
                           env=env)
        if r.returncode != 0:
            raise Refusal("public build at %s refused: %s"
                          % (commit[:12], r.stderr.strip()[-300:]))
        return out
    finally:
        # cleanup never masks the build's own error; a failed removal is
        # reported, never pruned repo-wide (other worktrees share the
        # repository's worktree list)
        r = subprocess.run(["git", "-C", str(ROOT), "worktree", "remove",
                            "--force", str(wt)], capture_output=True,
                           text=True)
        if r.returncode != 0:
            print("verify-deploy: warning — scratch worktree %s not "
                  "removed: %s" % (wt, r.stderr.strip()), file=sys.stderr)


def fetch(url, timeout=30):
    """(bytes | None, kind | None, detail): ``missing`` for a 404 or an
    absent file:// path, ``unreachable`` for any other failure."""
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            return resp.read(), None, ""
    except urllib.error.HTTPError as e:
        return None, ("missing" if e.code == 404 else "unreachable"), \
            "HTTP %d" % e.code
    except urllib.error.URLError as e:
        missing = isinstance(e.reason, FileNotFoundError) or \
            isinstance(e.reason, NotADirectoryError)
        return None, ("missing" if missing else "unreachable"), \
            str(e.reason)[:120]
    except OSError as e:
        return None, "unreachable", str(e)[:120]


def compare(local, base, remote_dir, attempts, interval, sleep=time.sleep):
    """Fetch every file of ``local`` under ``base`` into ``remote_dir``;
    re-fetch the failing ones up to ``attempts`` rounds. Returns the
    mismatch entries (sorted by path) and the file count."""
    rels = sorted(str(f.relative_to(local)) for f in Path(local).rglob("*")
                  if f.is_file())
    want = {r: hashlib.sha256((Path(local) / r).read_bytes()).hexdigest()
            for r in rels}
    pending, last = list(rels), {}
    for n in range(attempts):
        if n:
            sleep(interval)
        still = []
        for rel in pending:
            data, kind, detail = fetch(base + rel)
            if data is not None:
                got = hashlib.sha256(data).hexdigest()
                dst = Path(remote_dir) / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_bytes(data)
                if got == want[rel]:
                    last.pop(rel, None)
                    continue
                kind, detail = "differs", ""
                last[rel] = {"kind": kind, "remote_sha256": got}
            else:
                last[rel] = {"kind": kind, "detail": detail}
            still.append(rel)
        pending = still
        if not pending:
            break
    out = []
    for rel in sorted(last):
        e = {"path": rel, "local_sha256": want[rel]}
        e.update(last[rel])
        if not e.get("detail"):
            e.pop("detail", None)
        out.append(e)
    return out, len(rels)


def pages_run(commit):
    """The Pages workflow run for ``commit`` (gh), or a typed absent."""
    try:
        r = subprocess.run(
            ["gh", "run", "list", "--workflow", "pages.yml", "--commit",
             commit, "--json", "conclusion,databaseId", "--limit", "1"],
            capture_output=True, text=True, cwd=str(ROOT), timeout=60)
    except (OSError, subprocess.SubprocessError) as e:
        return {"state": "not_computed",
                "reason": "unavailable{gh}: %s" % str(e)[:80]}
    try:
        runs = json.loads(r.stdout) if r.returncode == 0 else None
    except ValueError:
        runs = None
    if not runs:
        return {"state": "not_computed",
                "reason": "unavailable{pages_run}: no pages.yml run read "
                          "for this commit"}
    return {"conclusion": runs[0].get("conclusion") or "pending",
            "id": int(runs[0]["databaseId"])}


def verdict(mismatches, local_sha, remote_sha):
    bad = [m for m in mismatches if m["kind"] != "unreachable"]
    if bad:
        return "refused{deploy_mismatch:%d}" % len(bad)
    if mismatches:
        return "inconclusive{pages_unreachable}"
    if remote_sha != local_sha:
        # every file byte-equal yet unequal tree digests cannot happen
        # for one file set — refuse rather than label it
        raise Refusal("tree sha256s differ with every file byte-equal")
    return "verified"


def run(args):
    commit = git("rev-parse", "--verify", args.commit + "^{commit}")
    base = args.base if args.base.endswith("/") else args.base + "/"
    self_test = bool(args.local_tree) or args.no_pages_run \
        or not base.startswith("https://")
    if self_test and (not args.out or args.out.startswith(OUT_DIR_REL)
                      or args.out.startswith("docs/build/reports")):
        raise Refusal("a self-test run (--local-tree, --no-pages-run or a "
                      "non-https base) needs an explicit --out outside "
                      "docs/build/reports/ — it never writes a deploy "
                      "record")
    with tempfile.TemporaryDirectory(prefix="hh-verify-deploy.") as tmp:
        local = Path(args.local_tree) if args.local_tree \
            else build_at(commit, tmp)
        if not Path(local).is_dir():
            raise Refusal("local tree %s absent" % local)
        remote = Path(tmp) / "remote"
        remote.mkdir()
        mismatches, count = compare(local, base, remote, args.attempts,
                                    args.interval)
        local_sha = build_mock.tree_sha256(local)
        remote_sha = build_mock.tree_sha256(remote) \
            if not mismatches else None
    record = {
        "attempts": {"interval_s": args.interval, "max": args.attempts},
        "base": base,
        "commit": commit,
        "fetched_at": datetime.datetime.now(datetime.timezone.utc)
        .strftime("%Y-%m-%dT%H:%M:%SZ"),
        "file_count": count,
        "local_tree": "supplied" if args.local_tree else "built_at_commit",
        "local_tree_sha256": local_sha,
        "mode": "self-test" if self_test else "deploy",
        "mismatch_count": len([m for m in mismatches
                               if m["kind"] != "unreachable"]),
        "mismatches": mismatches,
        "pages_run": {"state": "not_computed",
                      "reason": "skipped{--no-pages-run}"}
        if args.no_pages_run else pages_run(commit),
        "producer": records.producer_ref(ROOT, PRODUCER_REL),
        "remote_tree_sha256": remote_sha,
        "schema": records.DEPLOY_SCHEMA,
        "verdict": verdict(mismatches, local_sha, remote_sha),
    }
    out = args.out or "%s/%s-deploy-verify-%s.json" % (
        OUT_DIR_REL, record["fetched_at"][:10], commit[:8])
    records.write_record(args.repo_root, out, record)
    return record, out


def main(argv=None):
    ap = argparse.ArgumentParser(prog="verify-deploy.py")
    ap.add_argument("--commit", required=True,
                    help="the merge commit whose deploy is verified")
    ap.add_argument("--base", default=DEFAULT_BASE,
                    help="the Pages origin (default %(default)s)")
    ap.add_argument("--out", metavar="REL",
                    help="repo-relative record path (default "
                         "%s/<D>-deploy-verify-<sha8>.json)" % OUT_DIR_REL)
    ap.add_argument("--attempts", type=int, default=10,
                    help="fetch rounds per failing file (default 10)")
    ap.add_argument("--interval", type=int, default=60,
                    help="seconds between rounds (default 60)")
    ap.add_argument("--local-tree", metavar="DIR",
                    help="compare this local build instead of building "
                         "the commit (self-test / offline use)")
    ap.add_argument("--no-pages-run", action="store_true",
                    help="record the Pages run as a typed absent")
    ap.add_argument("--repo-root", default=str(ROOT), help=argparse.SUPPRESS)
    args = ap.parse_args(argv)
    if args.attempts < 1 or args.interval < 0:
        ap.error("--attempts ≥ 1 and --interval ≥ 0")
    try:
        record, out = run(args)
    except Refusal as e:
        print("verify-deploy: REFUSED — %s" % e.reason, file=sys.stderr)
        return 2
    print("verify-deploy: %s — %d file(s), %d mismatch(es); local tree %s, "
          "remote tree %s; record %s"
          % (record["verdict"], record["file_count"],
             len(record["mismatches"]), record["local_tree_sha256"][:12],
             (record["remote_tree_sha256"] or "n/a")[:12], out))
    v = record["verdict"]
    return 0 if v == "verified" else 1 if v.startswith("refused") else 3


if __name__ == "__main__":
    raise SystemExit(main())
