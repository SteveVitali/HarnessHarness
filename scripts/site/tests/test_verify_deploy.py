#!/usr/bin/env python3
"""test_verify_deploy.py — R8.9 self-test of ``scripts/site/verify-deploy.py``
and the ``hh-site-deploy-verify/1`` codec (REQ-LB-336; note 49 F8/F18).

Offline only: the "deployed" tree is a local copy served through a
``file://`` base. Legs:
  verified    an exact copy of the local public build → verified, equal
              tree sha256s, exit 0, a record that passes its codec
  perturbed   one changed byte → refused{deploy_mismatch:1}, exit 1 —
              never a pass (the spec's self-test with a perturbed file)
  missing     a deleted file → refused{deploy_mismatch:1} (kind missing)
  unreachable a transport failure → inconclusive{pages_unreachable}, 3
  worktree    the default path: a detached worktree at HEAD builds the
              local tree and is removed afterwards
  codec       the verdict/count consistency mutations refuse
The verify legs at R8.27 (VD-1) and CAP8.2 (VD-2) are owed there and
never counted here. Exit 0 green, 1 a leg failed.
"""
import copy
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
ROOT = SITE.parent.parent
sys.path.insert(0, str(SITE))

import build  # noqa: E402
from hhsite import records  # noqa: E402

VD = SITE / "verify-deploy.py"
fails = 0


def ok(name, msg=""):
    print("test_verify_deploy: ok [%s]%s" % (name, (" " + msg) if msg else ""))


def fail(name, msg):
    global fails
    fails += 1
    print("test_verify_deploy: FAIL [%s] %s" % (name, msg), file=sys.stderr)


def expect(name, cond, msg):
    (ok if cond else fail)(name, msg)


def verify(tmp, tag, base, local=None, commit="HEAD"):
    out = "rec/%s.json" % tag
    args = [sys.executable, str(VD), "--commit", commit, "--base", base,
            "--attempts", "2", "--interval", "0", "--no-pages-run",
            "--repo-root", str(tmp), "--out", out]
    if local:
        args += ["--local-tree", str(local)]
    r = subprocess.run(args, capture_output=True, text=True, cwd=str(ROOT))
    f = Path(tmp) / out
    rec = json.loads(f.read_text()) if f.is_file() else None
    return r.returncode, rec, r.stdout + r.stderr


def main():
    if len(sys.argv) > 1:
        print("test_verify_deploy: usage: test_verify_deploy.py",
              file=sys.stderr)
        return 2
    with tempfile.TemporaryDirectory(prefix="hh-vd.") as tmp:
        tmp = Path(tmp)
        local = tmp / "local"
        build.run_out(local, "public")
        remote = tmp / "remote"
        shutil.copytree(local, remote)
        base = remote.as_uri() + "/"

        rc, rec, out = verify(tmp, "verified", base, local)
        expect("verified", rc == 0 and rec and rec["verdict"] == "verified"
               and rec["remote_tree_sha256"] == rec["local_tree_sha256"]
               and records.validate(rec) == []
               and rec["mode"] == "self-test" and rec["local_tree"] ==
               "supplied"
               and (tmp / "rec/verified.json.sha256").is_file(),
               "exact copy → verified, equal tree sha256s, codec-valid "
               "record + sidecar (%s)" % out.strip()[-80:])

        page = remote / "phase-4" / "index.html"
        page.write_bytes(page.read_bytes().replace(b"<main", b"<main ", 1))
        rc, rec, out = verify(tmp, "perturbed", base, local)
        expect("perturbed", rc == 1 and rec
               and rec["verdict"] == "refused{deploy_mismatch:1}"
               and rec["mismatches"][0]["path"] == "phase-4/index.html"
               and rec["mismatches"][0]["kind"] == "differs"
               and rec["remote_tree_sha256"] is None
               and records.validate(rec) == [],
               "one perturbed byte → refused{deploy_mismatch:1}, exit 1")

        shutil.copy(local / "phase-4" / "index.html", page)
        (remote / "robots.txt").unlink()
        rc, rec, _out = verify(tmp, "missing", base, local)
        expect("missing", rc == 1 and rec
               and rec["verdict"] == "refused{deploy_mismatch:1}"
               and rec["mismatches"][0]["kind"] == "missing",
               "a missing file → refused{deploy_mismatch:1} (missing)")

        rc, rec, _out = verify(tmp, "unreachable", "http://127.0.0.1:9/",
                               local)
        expect("unreachable", rc == 3 and rec
               and rec["verdict"] == "inconclusive{pages_unreachable}"
               and rec["mismatch_count"] == 0
               and records.validate(rec) == [],
               "connection refused → inconclusive{pages_unreachable}, "
               "exit 3 — never a pass")

        # the default path: build HEAD in a detached worktree; the
        # "deployed" copy is HEAD's public build made the same way
        wt = tmp / "wt"
        subprocess.run(["git", "-C", str(ROOT), "worktree", "add",
                        "--detach", str(wt), "HEAD"], check=True,
                       capture_output=True)
        try:
            subprocess.run([sys.executable, str(wt / "scripts/site/build.py"),
                            "--out", str(tmp / "head"), "--profile",
                            "public"], cwd=str(wt), check=True,
                           capture_output=True)
        finally:
            subprocess.run(["git", "-C", str(ROOT), "worktree", "remove",
                            "--force", str(wt)], capture_output=True)
        rc, rec, out = verify(tmp, "worktree", (tmp / "head").as_uri() + "/")
        # no scratch worktree of the verifier is left registered (other
        # sessions may change the shared list, so only ours is checked)
        after = subprocess.run(["git", "-C", str(ROOT), "worktree", "list",
                                "--porcelain"],
                               capture_output=True, text=True).stdout
        head = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"],
                              capture_output=True, text=True).stdout.strip()
        expect("worktree", rc == 0 and rec and rec["verdict"] == "verified"
               and rec["commit"] == head
               and "hh-verify-deploy." not in after,
               "a detached worktree at HEAD builds the local tree and is "
               "removed (%s)" % out.strip()[-100:])
        r = subprocess.run([sys.executable, str(VD), "--commit", "HEAD",
                            "--base", base, "--local-tree", str(local),
                            "--repo-root", str(tmp)],
                           capture_output=True, text=True, cwd=str(ROOT))
        expect("worktree", r.returncode == 2 and "self-test" in r.stderr
               and not (tmp / "docs").exists(),
               "a self-test run without an explicit --out refuses — it "
               "never writes a deploy record under docs/build/reports/")
        rc, _rec, out = verify(tmp, "nocommit", base, local,
                               commit="0" * 40)
        expect("worktree", rc == 2 and "REFUSED" in out,
               "an unknown commit refuses before any fetch (exit 2)")

        good = json.loads((tmp / "rec/verified.json").read_text())
        muts = [
            ("verified with a mismatch", lambda d: d["mismatches"].append(
                {"path": "x", "kind": "differs",
                 "local_sha256": "0" * 64})),
            ("refused count disagrees", lambda d: d.update(
                verdict="refused{deploy_mismatch:2}")),
            ("unknown verdict", lambda d: d.update(verdict="pass")),
            ("unequal trees verified", lambda d: d.update(
                remote_tree_sha256="1" * 64)),
            ("short commit", lambda d: d.update(commit="abc123")),
            ("unknown member", lambda d: d.update(extra=1)),
            ("deploy mode over a file:// base", lambda d: d.update(
                mode="deploy")),
            ("deploy mode over a supplied tree", lambda d: d.update(
                mode="deploy", base="https://example.org/",
                local_tree="supplied")),
            ("unknown mode", lambda d: d.update(mode="live")),
        ]
        for name, fn in muts:
            d = copy.deepcopy(good)
            fn(d)
            expect("codec", records.validate(d) != [],
                   "mutation refused: %s" % name)
    print("test_verify_deploy: %s" % ("FAIL" if fails else "OK"))
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
