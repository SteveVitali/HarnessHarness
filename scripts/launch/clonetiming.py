#!/usr/bin/env python3
"""clonetiming — R8.29 (REQ-LE-128, REQ-LE-129, REQ-LD-011; note 56 F8):
the clean-clone timing protocol behind ``scripts/launch/clone-timing.sh``.

    clone-timing.sh run [--platform macos|linux]… [--path P]… [--samples 3]
                        [--repo URL] [--tag TAG] [--image IMG] [--ci-run ID]
                        [--out REL] [--work DIR]
    clone-timing.sh check RECORD
    clone-timing.sh summarize RECORD
    clone-timing.sh run-block README

``run`` times three paths — the release archive (download, checksum,
extract, ``hh --help`` and ``hh doctor``), the full clone and the code-only
clone (clone, toolchain, ``cargo build`` of the CLI and kernel, then the
README quickstart block's lines after its build line, verbatim) — on macOS
(this host) and Linux (a fresh local container per sample). Every sample
starts cold: a new work directory, a fresh ``CARGO_HOME`` (macOS) or a
fresh container (Linux), so the crate registry is empty and the target
directory new. Toolchain time is its own phase. Samples run one after
another, never concurrently, with the host's one-minute load average read
before and after each; every asserted output is recorded with the line it
matched. The x86-64 Linux figure is CI's quickstart step, cited by run id
(read with ``gh``; no workflow is dispatched). The result is one
``hh-clone-timing/1`` record under ``docs/build/reports/launch/``.

``check`` validates a record: every platform × path cell with its samples,
every sample exit 0 with all its assertions found, and the medians, the
documentation range and the five-minute flag recomputed from the samples.
``summarize`` recomputes a record's derived fields (the cell summaries and
``summary.docs``) from its unchanged samples and notes when it did, then
checks it. ``run-block`` prints the README quickstart lines the run phase
executes.

The record's ``summary.docs`` holds the values the README and
getting-started state (claims register row NR-10): a whole-minute range and
a per-cell table in whole seconds, MiB and load. The source range
brackets every source cell's median, and the release path may be called
"under 5 minutes" only when its slowest sample on every platform is at most
300 s (REQ-LE-129). Exit 0 ok, 1 a failed sample or an invalid record,
2 usage or refusal. Stdlib only; never run in CI (it downloads crates and
clones the public repository).
"""
import argparse
import datetime
import json
import math
import os
import platform as pyplatform
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
from pathlib import Path

SCHEMA = "hh-clone-timing/1"
ROOT = Path(__file__).resolve().parents[2]
REPO = "https://github.com/SteveVitali/HarnessHarness.git"
TAG = "v0.2.0"
IMAGE = "rust:1.94"
PLATFORMS = ("macos", "linux")
PATHS = ("release", "full", "code-only")
PHASES = {"release": ("download", "verify", "extract", "run"),
          "full": ("clone", "toolchain", "build", "run"),
          "code-only": ("clone", "toolchain", "build", "run")}
SOURCE = ("full", "code-only")
RUN_NEEDLES = ('"connectivity":"ok"', '"class":"lifecycle.run.finished"',
               '"status":"succeeded"', '"stop_reason":{"kind":"completed"}')
NEEDLES = {"release": RUN_NEEDLES[:1], "full": RUN_NEEDLES,
           "code-only": RUN_NEEDLES}
FIVE_MIN_S = 300
BUILD_LINE = re.compile(r"^\s*cargo build\b")
SAMPLE_SH = r'''#!/usr/bin/env bash
# One clean-clone timing sample (clonetiming.py writes and runs this file).
# $1 path, $2 repo URL, $3 release tag, $4 release target, $5 work dir.
set -u
KIND=$1 REPO=$2 TAG=$3 TARGET=$4 W=$5
now() { local s; s=$(date +%s.%N 2>/dev/null)
  case $s in *N*|"") perl -MTime::HiRes=time -e 'printf "%.3f", time' ;;
  *) printf '%s' "$s" ;; esac; }
phase() { local name=$1 a b rc; shift; a=$(now)
  "$@" > "$W/$name.log" 2>&1; rc=$?; b=$(now)
  echo "HHT phase $name $a $b $rc"
  [ "$rc" -eq 0 ] || { echo "HHT tail $name $(tail -c 300 "$W/$name.log" | tr '\n' ' ')"; exit 1; }; }
hit() { N="$1" perl -ne 'if (($i = index($_, $ENV{N})) >= 0) {
  $s = $i > 80 ? $i - 80 : 0; print substr($_, $s, 160 + length($ENV{N})); exit }' "$2" \
  | tr -d '\n'; }
assert() { local i=0 out=$1; shift
  for n in "$@"; do i=$((i + 1)); m=$(hit "$n" "$out")
    if [ -n "$m" ]; then echo "HHT assert $i 1 $m"; else echo "HHT assert $i 0 -"; fi
  done; }
kb() { du -sk "$1" | cut -f1; }
unset CARGO_TARGET_DIR RUSTC_WRAPPER CARGO_BUILD_TARGET_DIR
mkdir -p "$W" && cd "$W" || exit 2
echo "HHT info uname $(uname -sm)"
echo "HHT info cpus $(getconf _NPROCESSORS_ONLN 2>/dev/null || sysctl -n hw.ncpu)"
case $KIND in
release)
  A=hharness-${TAG#v}-$TARGET.tar.gz
  URL=https://github.com/SteveVitali/HarnessHarness/releases/download/$TAG
  phase download sh -c "curl -fsSL -o '$A' '$URL/$A' && curl -fsSL -o SHA256SUMS '$URL/SHA256SUMS'"
  if command -v sha256sum >/dev/null; then SUM="sha256sum -c SHA256SUMS --ignore-missing"
  else SUM="shasum -a 256 -c SHA256SUMS --ignore-missing"; fi
  phase verify sh -c "$SUM | grep -F '$A: OK'"
  phase extract tar -xzf "$A"
  echo "HHT size archive $(kb "$A")"
  phase run sh -c "cd hharness-${TAG#v}-$TARGET && ./hh --help >/dev/null && ./hh doctor"
  assert "$W/run.log" '"connectivity":"ok"' ;;
full|code-only)
  export CARGO_HOME="$W/cargo-home"
  if [ "$KIND" = full ]; then phase clone git clone --quiet "$REPO" repo
  else phase clone sh -c "git clone --quiet --filter=blob:none --sparse '$REPO' repo && cd repo && git sparse-checkout set --no-cone '/*' '!/docs/build/'"; fi
  cd repo || exit 2
  echo "HHT info commit $(git rev-parse HEAD)"
  echo "HHT size git $(kb .git)"
  echo "HHT size checkout $(kb .)"
  phase toolchain sh -c 'rustup show active-toolchain && cargo --version && rustc --version'
  echo "HHT info rustc $(rustc --version)"
  phase build cargo build -p hharness-cli -p hharness-kernel
  awk '/<!-- quickstart:begin -->/{m=1} /<!-- quickstart:end -->/{m=0}
    m && /^```sh[[:space:]]*$/{s=1; next} s && /^```[[:space:]]*$/{s=0}
    s{print}' README.md | awk 'f{print} /^[[:space:]]*cargo build/{f=1}' > "$W/block.sh"
  [ -s "$W/block.sh" ] || { echo "HHT tail run no quickstart block after the build line"; exit 1; }
  phase run bash -eu "$W/block.sh"
  assert "$W/run.log" '"connectivity":"ok"' '"class":"lifecycle.run.finished"' \
    '"status":"succeeded"' '"stop_reason":{"kind":"completed"}' ;;
*) echo "HHT tail usage unknown path $KIND"; exit 2 ;;
esac
'''


class Refusal(Exception):
    pass


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime(
        "%Y-%m-%dT%H:%M:%SZ")


def load1():
    return round(os.getloadavg()[0], 2)


def sh(*cmd, **kw):
    return subprocess.run(list(cmd), capture_output=True, text=True, **kw)


def parse_sample(text):
    """The HHT lines of one sample → {phases, sizes, asserts, info, tail}."""
    out = {"phases": {}, "sizes": {}, "asserts": [], "info": {}, "tail": []}
    for ln in text.splitlines():
        p = ln.split(" ", 3)
        if p[0] != "HHT" or len(p) < 3:
            continue
        rest = ln.split(" ", 2)[2]
        if p[1] == "phase":
            name, a, b, rc = rest.split()
            out["phases"][name] = {"s": round(float(b) - float(a), 1),
                                   "rc": int(rc)}
        elif p[1] == "size":
            name, kb = rest.split()
            out["sizes"][name + "_kb"] = int(kb)
        elif p[1] == "assert":
            i, found, m = (rest.split(" ", 2) + ["-"])[:3]
            out["asserts"].append({"found": found == "1",
                                   "matched": m if found == "1" else None})
        elif p[1] == "info":
            k, _, v = rest.partition(" ")
            out["info"][k] = v
        elif p[1] == "tail":
            out["tail"].append(rest[:400])
    return out


def sample_doc(path, parsed, rc, started, before, after):
    ph = parsed["phases"]
    want = NEEDLES[path]
    asserts = [{"expect": n, "found": a["found"], "matched": a["matched"]}
               for n, a in zip(want, parsed["asserts"] + [
                   {"found": False, "matched": None}] * len(want))]
    total = round(sum(v["s"] for v in ph.values()), 1)
    doc = {"started_at": started, "rc": rc,
           "phases_s": {k: ph[k]["s"] for k in PHASES[path] if k in ph},
           "total_s": total, "load_1m": {"before": before, "after": after},
           "asserted": asserts, "sizes_kb": parsed["sizes"],
           "info": parsed["info"]}
    if path in SOURCE:
        doc["source_s"] = round(total - ph.get("toolchain", {}).get("s", 0),
                                1)
    if parsed["tail"]:
        doc["failure"] = parsed["tail"]
    return doc


def median1(xs):
    return round(statistics.median(xs), 1)


def sample_ok(path, s):
    """A sample that exited 0, timed every phase, found every asserted
    output and recorded its sizes; only such samples are summarized."""
    sizes = ("git_kb", "checkout_kb") if path in SOURCE else ("archive_kb",)
    return s.get("rc") == 0 and all(
        k in s.get("phases_s", {}) for k in PHASES[path]) and all(
        a.get("found") for a in s.get("asserted", [])) and len(
        s.get("asserted", [])) == len(NEEDLES[path]) and all(
        k in s.get("sizes_kb", {}) for k in sizes)


def cell_summary(path, samples):
    """None when any sample failed: a failed cell states no figure."""
    if not samples or not all(sample_ok(path, s) for s in samples):
        return None
    key = "source_s" if path in SOURCE else "total_s"
    vals = [s[key] for s in samples]
    out = {"measure": key, "median_s": median1(vals),
           "min_s": min(vals), "max_s": max(vals)}
    loads = [s["load_1m"][k] for s in samples for k in ("before", "after")]
    out["load_min"] = round(min(loads), 1)
    out["load_max"] = round(max(loads), 1)
    sizes = ("git", "checkout") if path in SOURCE else ("archive",)
    for k in sizes:  # MiB = du -sk / 1024, the median over the samples
        out["%s_mib" % k] = int(round(statistics.median(
            s["sizes_kb"]["%s_kb" % k] for s in samples) / 1024.0))
    if path in SOURCE:
        out["build_median_s"] = median1([s["phases_s"]["build"]
                                         for s in samples])
        out["toolchain_median_s"] = median1([s["phases_s"]["toolchain"]
                                             for s in samples])
    return out


def docs_values(cells):
    """The values the reader docs state (NR-10): the whole-minute range
    and, per cell, its figures in whole seconds, MiB and load (the trace
    binds integers and strings, never floats)."""
    if not cells or any(c.get("summary") is None for c in cells):
        return None  # a failed cell: the docs state nothing from this run
    src = [c["summary"]["median_s"] for c in cells if c["path"] in SOURCE]
    rel = [c["summary"]["max_s"] for c in cells if c["path"] == "release"]
    plats = {c["platform"] for c in cells if c["path"] == "release"}
    if not src or not rel:
        return None  # a partial run states nothing
    table = []
    for c in cells:
        m = c["summary"]
        row = {"platform": c["platform"], "path": c["path"]}
        row.update({k: int(round(m[k])) for k in (
            "median_s", "min_s", "max_s", "load_min", "load_max")})
        row.update({k: m[k] for k in m if k.endswith("_mib")})
        if c["path"] in SOURCE:
            row["build_median_s"] = int(round(m["build_median_s"]))
            row["clone_median_s"] = int(round(statistics.median(
                s["phases_s"]["clone"] for s in c["samples"])))
        table.append(row)
    return {
        "source_low_min": int(math.floor(min(src) / 60.0)),
        "source_high_min": int(math.ceil(max(src) / 60.0)),
        "release_max_min": int(math.ceil(max(rel) / 60.0)),
        "release_under_five_min": bool(rel) and max(rel) <= FIVE_MIN_S
        and plats == set(PLATFORMS),
        "samples_per_cell": len(cells[0]["samples"]),
        "table": table,
    }


# ── run ──────────────────────────────────────────────────────────────────

def host_target():
    m = pyplatform.machine()
    return {"arm64": "aarch64", "aarch64": "aarch64",
            "x86_64": "x86_64"}.get(m, m) + "-apple-darwin"


def docker_facts(image):
    if not shutil.which("docker"):
        raise Refusal("docker is not installed (the Linux leg needs a "
                      "local container)")
    r = sh("docker", "pull", "-q", image)
    if r.returncode:
        raise Refusal("docker pull %s: %s" % (image, r.stderr.strip()[-200:]))
    dig = sh("docker", "image", "inspect", image, "--format",
             "{{index .RepoDigests 0}}").stdout.strip()
    info = sh("docker", "info", "--format",
              "{{.ServerVersion}} {{.NCPU}} {{.MemTotal}} "
              "{{.Architecture}}").stdout.split()
    arch = {"aarch64": "aarch64", "arm64": "aarch64",
            "x86_64": "x86_64"}.get(info[3], info[3])
    return {"image": image, "digest": dig, "engine": "Docker %s" % info[0],
            "cpus": int(info[1]), "memory_bytes": int(info[2]),
            "arch": arch}, arch + "-unknown-linux-gnu"


def macos_facts():
    def q(*c):
        return sh(*c).stdout.strip()
    return {"os": "macOS %s" % q("sw_vers", "-productVersion"),
            "arch": pyplatform.machine(),
            "cpu": q("sysctl", "-n", "machdep.cpu.brand_string"),
            "cpus": int(q("sysctl", "-n", "hw.ncpu")),
            "memory_bytes": int(q("sysctl", "-n", "hw.memsize")),
            "rustup": q("rustup", "--version").split(" (")[0],
            "toolchain": "preinstalled (rustup); the sample's toolchain "
                         "phase resolves rust-toolchain.toml"}


def one_sample(plat, path, args, target, script, work):
    started, before = now(), load1()
    if plat == "macos":
        w = Path(tempfile.mkdtemp(prefix="s.", dir=str(work)))
        r = sh("bash", str(script), path, args.repo, args.tag, target,
               str(w / "w"), stdin=subprocess.DEVNULL)
        shutil.rmtree(w, ignore_errors=True)
    else:  # the script travels as an argument: nothing reads it from stdin
        r = sh("docker", "run", "--rm", args.image, "bash", "-c",
               script.read_text(), "sample", path, args.repo, args.tag,
               target, "/w", stdin=subprocess.DEVNULL)
    after = load1()
    doc = sample_doc(path, parse_sample(r.stdout), r.returncode, started,
                     before, after)
    if r.returncode and not doc.get("failure"):
        doc["failure"] = [r.stderr.strip()[-400:]]
    return doc


def ci_quickstart(run_id):
    """CI's ubuntu-latest quickstart step for ``run_id`` (read-only)."""
    r = sh("gh", "run", "view", str(run_id), "--json",
           "headSha,event,url,jobs", cwd=str(ROOT))
    if r.returncode:
        raise Refusal("gh run view %s: %s" % (run_id, r.stderr.strip()))
    d = json.loads(r.stdout)
    for job in d["jobs"]:
        if "ubuntu-latest" not in job["name"]:
            continue
        for st in job["steps"]:
            if st["name"].startswith("Quickstart (clean clone"):
                a, b = (datetime.datetime.strptime(st[k], "%Y-%m-%dT%H:%M:%SZ")
                        for k in ("startedAt", "completedAt"))
                return {"run_id": int(run_id), "url": d["url"],
                        "event": d["event"], "commit": d["headSha"],
                        "job": job["name"], "step": st["name"],
                        "conclusion": st["conclusion"],
                        "started_at": st["startedAt"],
                        "completed_at": st["completedAt"],
                        "duration_s": int((b - a).total_seconds()),
                        "platform": "linux x86_64 (GitHub ubuntu-latest)",
                        "conditions": "a local clone of the checked-out "
                                      "commit; registry warm from the job's "
                                      "build step; fresh target in the clone"}
    raise Refusal("run %s has no ubuntu-latest quickstart step" % run_id)


def cmd_run(args):
    plats = args.platform or list(PLATFORMS)
    paths = args.path or list(PATHS)
    work = Path(args.work or tempfile.mkdtemp(prefix="hh-clone-timing."))
    work.mkdir(parents=True, exist_ok=True)
    script = work / "sample.sh"
    script.write_text(SAMPLE_SH)
    hosts, targets = {}, {}
    if "macos" in plats:
        if sys.platform != "darwin":
            raise Refusal("the macos leg runs on a macOS host")
        hosts["macos"], targets["macos"] = macos_facts(), host_target()
    if "linux" in plats:
        hosts["linux"], targets["linux"] = docker_facts(args.image)
    ci = ci_quickstart(args.ci_run) if args.ci_run else None
    started, cells, bad = now(), [], 0
    for plat in plats:
        for path in paths:
            samples = []
            for i in range(args.samples):
                s = one_sample(plat, path, args, targets[plat], script, work)
                ok = s["rc"] == 0 and all(a["found"] for a in s["asserted"])
                bad += not ok
                samples.append(s)
                print("clone-timing: %s %s #%d — %s %.1f s (load %.2f → "
                      "%.2f)" % (plat, path, i + 1, "ok" if ok else "FAIL",
                                 s["total_s"], s["load_1m"]["before"],
                                 s["load_1m"]["after"]), flush=True)
            cells.append({"platform": plat, "path": path,
                          "release_target": targets[plat]
                          if path == "release" else None,
                          "samples": samples,
                          "summary": cell_summary(path, samples)})
    rec = {"schema": SCHEMA, "recorded_at": now(), "window": [started, now()],
           "repo": args.repo, "release_tag": args.tag,
           "producer": "scripts/launch/clone-timing.sh",
           "protocol": {
               "samples_per_cell": args.samples, "sequential": True,
               "cold": "a new work directory per sample; macOS: a fresh "
                       "CARGO_HOME (empty registry); Linux: a fresh "
                       "container per sample; a fresh target directory",
               "toolchain": "its own phase (rustup resolves "
                            "rust-toolchain.toml); source_s excludes it",
               "release": "download archive + SHA256SUMS, checksum, "
                          "extract, hh --help, hh doctor",
               "source": "clone, toolchain, cargo build -p hharness-cli "
                         "-p hharness-kernel, then the README quickstart "
                         "block's lines after its build line, verbatim",
               "code_only": "git clone --filter=blob:none --sparse, then "
                            "git sparse-checkout set --no-cone '/*' "
                            "'!/docs/build/'",
               "load": "host 1-minute load average before and after each "
                       "sample (the container shares the host's CPUs)",
               "sizes": "du -sk after the clone, before the build: .git "
                        "and the whole checkout (.git included); the "
                        "release archive; *_mib = median kb / 1024",
               "needles": {k: list(v) for k, v in NEEDLES.items()}},
           "hosts": hosts, "cells": cells, "ci": ci}
    rec["summary"] = {"docs": docs_values(cells), "failed_samples": bad}
    errs = validate(rec, partial=bool(args.platform or args.path))
    out = args.out or "docs/build/reports/launch/%s-clone-timing.json" % (
        rec["recorded_at"][:10])
    p = Path(out) if os.path.isabs(out) else ROOT / out
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(rec, indent=1, sort_keys=True,
                            ensure_ascii=False) + "\n")
    shutil.rmtree(work, ignore_errors=True) if not args.work else None
    for e in errs:
        print("clone-timing: invalid — %s" % e, file=sys.stderr)
    print("clone-timing: %s — %d cell(s), %d failed sample(s); record %s"
          % ("OK" if not errs else "FAIL", len(cells), bad, out))
    return 1 if errs else 0


# ── check ────────────────────────────────────────────────────────────────

def validate(rec, partial=False):
    errs = []
    if rec.get("schema") != SCHEMA:
        return ["schema is not %s" % SCHEMA]
    n = rec.get("protocol", {}).get("samples_per_cell")
    cells = rec.get("cells") or []
    have = [(c.get("platform"), c.get("path")) for c in cells]
    if not partial:
        want = [(p, q) for p in PLATFORMS for q in PATHS]
        if sorted(have) != sorted(want):
            errs.append("cells %s != every platform × path" % have)
        if not isinstance(n, int) or n < 3:
            errs.append("samples_per_cell %r < 3" % n)
    for c in cells:
        where = "%s/%s" % (c.get("platform"), c.get("path"))
        ss = c.get("samples") or []
        if len(ss) != n:
            errs.append("%s: %d sample(s), protocol says %r" % (where,
                                                                len(ss), n))
        for i, s in enumerate(ss, 1):
            w = "%s #%d" % (where, i)
            if s.get("rc") != 0:
                errs.append("%s: exit %r" % (w, s.get("rc")))
            if [k for k in PHASES.get(c["path"], ())
                    if k not in s.get("phases_s", {})]:
                errs.append("%s: missing phase(s)" % w)
            exp = [a.get("expect") for a in s.get("asserted", [])]
            if exp != list(NEEDLES.get(c["path"], ())) or not all(
                    a.get("found") and a.get("matched") and a["expect"] in
                    a["matched"] for a in s["asserted"]):
                errs.append("%s: an asserted output is missing" % w)
            lb = s.get("load_1m", {})
            if not all(isinstance(lb.get(k), (int, float))
                       for k in ("before", "after")):
                errs.append("%s: host load before/after not recorded" % w)
            tot = round(sum(s.get("phases_s", {}).values()), 1)
            if abs(tot - s.get("total_s", -1)) > 0.15:
                errs.append("%s: total_s %r != its phases %r"
                            % (w, s.get("total_s"), tot))
            if c["path"] in SOURCE and abs(
                    tot - s["phases_s"].get("toolchain", 0) -
                    s.get("source_s", -1)) > 0.15:
                errs.append("%s: source_s is not total − toolchain" % w)
        if ss and not errs:
            if c.get("summary") != cell_summary(c["path"], ss):
                errs.append("%s: summary does not recompute" % where)
    if not errs and not partial:
        d = rec.get("summary", {}).get("docs")
        if not isinstance(d, dict) or d != docs_values(cells):
            errs.append("summary.docs does not recompute from the cells")
            return errs
        src = [c["summary"]["median_s"] for c in cells if c["path"] in SOURCE]
        if not (d["source_low_min"] * 60 <= min(src) and
                max(src) <= d["source_high_min"] * 60):
            errs.append("the stated source range does not bracket the "
                        "medians")
        if d["source_low_min"] < 1 or \
                d["source_low_min"] >= d["source_high_min"]:
            errs.append("the stated source range %r to %r minutes is "
                        "degenerate" % (d["source_low_min"],
                                        d["source_high_min"]))
        commits = {s.get("info", {}).get("commit") for c in cells
                   if c["path"] in SOURCE for s in c["samples"]}
        if len(commits) != 1 or None in commits:
            errs.append("the source samples cloned %d commit(s), not one"
                        % len(commits))
        ci = rec.get("ci") or {}
        if not (isinstance(ci.get("run_id"), int) and isinstance(
                ci.get("duration_s"), int) and ci.get("conclusion") ==
                "success"):
            errs.append("ci: the x86-64 Linux figure (CI's quickstart step, "
                        "--ci-run) is missing or not a success")
        if not str((rec.get("hosts") or {}).get("linux", {}).get(
                "digest", "")).count("@sha256:"):
            errs.append("hosts.linux: the container image digest is missing")
    return errs


def cmd_summarize(args):
    """Recompute a record's derived fields (cell summaries, summary.docs)
    from its samples, in place, and say so in the record; the samples are
    never touched."""
    p = Path(args.record)
    try:
        rec = json.loads(p.read_text())
    except (OSError, ValueError) as e:
        raise Refusal("cannot read %s: %s" % (args.record, e))
    for c in rec.get("cells", []):
        c["summary"] = cell_summary(c["path"], c["samples"])
    rec["summary"]["docs"] = docs_values(rec["cells"])
    rec["summary"]["summarized"] = {
        "at": now(), "by": "scripts/launch/clone-timing.sh summarize",
        "note": "derived fields recomputed from the unchanged samples"}
    p.write_text(json.dumps(rec, indent=1, sort_keys=True,
                            ensure_ascii=False) + "\n")
    return cmd_check(args)


def cmd_check(args):
    try:
        rec = json.loads(Path(args.record).read_text())
    except (OSError, ValueError) as e:
        raise Refusal("cannot read %s: %s" % (args.record, e))
    errs = validate(rec)
    for e in errs:
        print("clone-timing: invalid — %s" % e, file=sys.stderr)
    print("clone-timing: record %s" % ("invalid" if errs else "valid"))
    return 1 if errs else 0


def run_block(readme_text):
    """The quickstart block's lines after its ``cargo build`` line."""
    m = re.search(r"<!-- quickstart:begin -->.*?^```sh\s*\n(.*?)^```",
                  readme_text, re.S | re.M)
    if not m:
        raise Refusal("no quickstart:begin fenced sh block")
    lines = m.group(1).split("\n")
    idx = [i for i, ln in enumerate(lines) if BUILD_LINE.match(ln)]
    if not idx:
        raise Refusal("the quickstart block has no cargo build line")
    return "\n".join(lines[idx[0] + 1:]).strip("\n") + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(prog="clone-timing.sh")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--platform", action="append", choices=PLATFORMS)
    r.add_argument("--path", action="append", choices=PATHS)
    r.add_argument("--samples", type=int, default=3)
    r.add_argument("--repo", default=REPO)
    r.add_argument("--tag", default=TAG)
    r.add_argument("--image", default=IMAGE)
    r.add_argument("--ci-run", type=int)
    r.add_argument("--out")
    r.add_argument("--work")
    c = sub.add_parser("check")
    c.add_argument("record")
    m = sub.add_parser("summarize")
    m.add_argument("record")
    b = sub.add_parser("run-block")
    b.add_argument("readme")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "run":
            if args.samples < 1:
                raise Refusal("--samples must be at least 1")
            return cmd_run(args)
        if args.cmd == "check":
            return cmd_check(args)
        if args.cmd == "summarize":
            return cmd_summarize(args)
        sys.stdout.write(run_block(Path(args.readme).read_text()))
        return 0
    except Refusal as e:
        print("clone-timing: REFUSED — %s" % e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
