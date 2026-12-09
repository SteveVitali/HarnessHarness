#!/usr/bin/env python3
"""shoot.py — R8.18 (REQ-LB-246/247; note 48 F2, F19): the screenshot
review tool for the results site.

    python3 scripts/site/review/shoot.py shoot --work DIR [--profile P]… [--page REL]… [--at-deploy REL]
    python3 scripts/site/review/shoot.py record --work DIR --rubric FILE [--png ID]… [--out REL] [--run N]
    python3 scripts/site/review/shoot.py self-test

``shoot`` builds each profile (``public``: every page; ``internal``: the
pages whose bytes differ from the public build; ``overlay``: the
internal-only post-LP1 preview over ``fixtures/overlay-lp1.json``, the
pages that differ from the internal build), serves them with the harness
on 127.0.0.1 only, and drives an operator-installed headless Chrome over
``--remote-debugging-pipe``. Every page is rendered inside a same-origin
iframe of the review width (390, 768, 1440 CSS px × light/dark via
``#theme=`` × collapsed/expanded via ``#open=all``) — the browser window
is never narrower than 500 px (F2) — then measured by ``probe.js``
(criteria A1–A8, A11, A12 and the breakpoint leg L), screenshotted
(clip = the iframe; PNGs stay in DIR) and checked for console CSP
violations (A10); A9 is ``check-site.sh``'s budgets leg on the reviewed
tree. A probe-only pass at 320 px records reflow (A1, A2). DNS resolves
nothing but 127.0.0.1, so no other site is fetched. ``record`` folds the
agent-read HF rubric (``--rubric``) and at most four chosen PNGs (Q-L40)
into ``docs/build/reports/site-review/<date>-review.json``
(``hh-site-review/1``; codec in ``hhsite/records.py``).

``--at-deploy`` (R8.29, S-8 run 2; ADR-0487) reviews a deployment: it
reads a ``verified`` ``hh-site-deploy-verify/1`` record, builds the
public profile from a fresh local clone at that record's commit (its own
build.py, overlay fixture and check-site budgets), and refuses unless the
public tree is byte-equal to the deployed tree the record fetched
(``remote_tree_sha256``). It reviews the public profile only — the one
that is deployed; the record then names that commit and the
deploy record, and ``record --run N`` (N >= 2 needs one) numbers the
run. Pages are still served from 127.0.0.1: the bytes are the deployed
bytes, proven by the tree digest, not fetched again. Without Chrome
every command prints ``skipped(chrome_absent)`` and exits 3 — never a
pass. Stdlib only; outside CI and the site build; not a repository
dependency (RI-07). Exit 0 green, 1 red, 2 usage/refusal, 3 skipped.
"""
import argparse
import base64
import datetime
import fcntl
import functools
import hashlib
import http.server
import json
import os
import re
import select
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = HERE.parent
ROOT = SITE.parent.parent
sys.path.insert(0, str(SITE))

from hhsite import records  # noqa: E402
from hhsite.values import Refusal  # noqa: E402

PRODUCER_REL = "scripts/site/review/shoot.py"
PROBE_REL = "scripts/site/review/probe.js"
OUT_DIR_REL = "docs/build/reports/site-review"
OVERLAY_REL = "scripts/site/fixtures/overlay-lp1.json"
WIDTHS, REFLOW = (390, 768, 1440), 320
THEMES, STATES = ("light", "dark"), ("collapsed", "expanded")
PROFILES = ("public", "internal", "overlay")
MAX_PNG_H = 16384  # Chrome's capture limit; a taller page is clipped and says so
MAX_PNGS = 4       # Q-L40
CHROME_PATHS = ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                "google-chrome", "google-chrome-stable", "chromium",
                "chromium-browser")
# A2 whitelist (F19: "excluding decorative pseudo-elements (whitelist by
# class)") — selectors probe.js skips, each with its reason.
A2_SKIP = []
CRITERIA = {
    "A1": "No horizontal page overflow",
    "A2": "No clipped text box",
    "A3": "No escaped markup",
    "A4": "No duplicate cards/headings",
    "A5": "Text contrast >= 4.5:1",
    "A6": "Every chart has a text alternative",
    "A7": "Chart type legible",
    "A8": "One render visible",
    "A9": "Page weight",
    "A10": "No CSP violation",
    "A11": "Disclosure states",
    "A12": "Absent states designed",
    "L": "Breakpoints 600/768/1024/1080 and the <= 600 px nav row "
         "(REQ-LB-241, REQ-LB-203)",
}
# note 48 F19's comparison rubric: (dimension, HF baseline, HH target);
# HF's "not assessed" accessibility baseline scores 0. Pass: every HH
# score >= its baseline and = 2 on the last five (REQ-LB-247).
RUBRIC = records.REVIEW_RUBRIC  # F19: (dimension, HF baseline, target, = 2)
HARNESS = ('<!doctype html><html><head><meta charset="utf-8"><style>html,'
           'body{margin:0;background:#fff}</style><script src="probe.js">'
           '</script></head><body></body></html>\n')
CHROME_FLAGS = (
    "--headless=new", "--remote-debugging-pipe", "--no-first-run",
    "--no-default-browser-check", "--disable-extensions", "--hide-scrollbars",
    "--force-device-scale-factor=1", "--window-size=1600,1000",
    "--disable-background-networking", "--disable-component-update",
    "--disable-sync", "--disable-default-apps", "--no-pings",
    "--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1")


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime(
        "%Y-%m-%dT%H:%M:%SZ")


def find_chrome():
    """The operator-installed Chrome, or None (``HH_CHROME`` overrides)."""
    env = os.environ.get("HH_CHROME")
    for c in ((env,) if env is not None else CHROME_PATHS):
        p = c if os.path.isabs(c) else shutil.which(c)
        if p and os.path.isfile(p) and os.access(p, os.X_OK):
            return p
    return None


class Chrome:
    """Headless Chrome over the DevTools pipe (fds 3 and 4)."""

    KEEP = ("Log.entryAdded", "Runtime.consoleAPICalled",
            "Runtime.exceptionThrown", "Page.loadEventFired")

    def __init__(self, exe, user_dir):
        cr, self.w = os.pipe()
        self.r, rw = os.pipe()
        a = fcntl.fcntl(cr, fcntl.F_DUPFD_CLOEXEC, 10)
        b = fcntl.fcntl(rw, fcntl.F_DUPFD_CLOEXEC, 10)
        os.close(cr)
        os.close(rw)

        def fds():
            os.dup2(a, 3)
            os.dup2(b, 4)
        self.proc = subprocess.Popen(
            [exe, *CHROME_FLAGS, "--user-data-dir=" + str(user_dir),
             "about:blank"], preexec_fn=fds, close_fds=False,
            stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL)
        os.close(a)
        os.close(b)
        self.buf, self.n, self.events, self.session = bytearray(), 0, [], None
        try:
            self.version = self.call("Browser.getVersion")["product"]
        except BaseException:
            self.close()
            raise

    def _read(self, timeout):
        while b"\0" not in self.buf:
            if not select.select([self.r], [], [], timeout)[0]:
                raise Refusal("chrome: no reply within %ds" % timeout)
            chunk = os.read(self.r, 1 << 20)
            if not chunk:
                raise Refusal("chrome exited")
            self.buf += chunk
        i = self.buf.index(b"\0")
        msg = json.loads(self.buf[:i].decode("utf-8"))
        del self.buf[:i + 1]
        return msg

    def call(self, method, params=None, timeout=120, browser=False):
        self.n += 1
        msg = {"id": self.n, "method": method, "params": params or {}}
        if self.session and not browser:
            msg["sessionId"] = self.session
        data = json.dumps(msg).encode() + b"\0"
        while data:
            data = data[os.write(self.w, data):]
        while True:
            m = self._read(timeout)
            if m.get("id") == self.n:
                if "error" in m:
                    raise Refusal("chrome: %s: %s" % (method, m["error"]))
                return m["result"]
            if m.get("method") in self.KEEP:
                self.events.append(m)

    def open(self, url):
        tid = self.call("Target.createTarget", {"url": "about:blank"},
                        browser=True)["targetId"]
        self.session = self.call("Target.attachToTarget", {
            "targetId": tid, "flatten": True}, browser=True)["sessionId"]
        for d in ("Page", "Runtime", "Log"):
            self.call(d + ".enable")
        self.events.clear()
        self.call("Page.navigate", {"url": url})
        while not any(e["method"] == "Page.loadEventFired"
                      for e in self.events):
            m = self._read(60)
            if m.get("method") in self.KEEP:
                self.events.append(m)

    def close(self):
        """Idempotent; never raises, never leaves the process behind."""
        if self.w is None:
            return
        try:
            self.call("Browser.close", browser=True, timeout=10)
        except (Refusal, OSError, ValueError):
            pass
        try:
            self.proc.wait(10)
        except subprocess.TimeoutExpired:
            self.proc.kill()
            self.proc.wait()
        for fd in (self.w, self.r):
            os.close(fd)
        self.w = self.r = None


def csp_messages(events):
    """A10: console/log text naming a Content Security Policy violation."""
    out = []
    for e in events:
        p = e.get("params", {})
        t = p.get("entry", {}).get("text") or " ".join(
            str(a.get("value", "")) for a in p.get("args", [])) or \
            p.get("exceptionDetails", {}).get("text", "")
        if "Content Security Policy" in t:
            out.append(t[:160])
    return out


class _Quiet(http.server.SimpleHTTPRequestHandler):
    """Serves the staged root; in a page, the site's declared own origin
    (``origins.json`` ``site_origin`` — /404.html links its assets there
    because Pages serves it at any path) maps to the page's local tree,
    the stand-in for that origin, so the page loads as it would deployed."""
    origin = b""

    def log_message(self, *a):
        pass

    def do_GET(self):
        f = self.translate_path(self.path)
        if not (self.origin and f.endswith(".html") and os.path.isfile(f)):
            return super().do_GET()
        local = b"/%s/" % self.path.split("/")[1].encode()
        body = re.sub(rb'((?:href|src)=")' + re.escape(self.origin),
                      lambda m: m.group(1) + local, Path(f).read_bytes())
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def serve(root):
    """A thread serving ``root`` on 127.0.0.1 (an ephemeral port)."""
    origin = json.loads((SITE / "config" / "origins.json").read_text())
    handler = type("_Handler", (_Quiet,), {
        "origin": origin["site_origin"].encode()})
    srv = http.server.ThreadingHTTPServer(
        ("127.0.0.1", 0), functools.partial(handler, directory=str(root)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, "http://127.0.0.1:%d" % srv.server_address[1]


def stage(root, trees):
    """The served root: the harness plus one directory per tree (and
    any extra served directory, e.g. the fixtures' ``assets``)."""
    (root / "__review__").mkdir(parents=True)
    (root / "__review__" / "harness.html").write_text(HARNESS)
    shutil.copy(HERE / "probe.js", root / "__review__" / "probe.js")
    for name, path in trees.items():
        (root / name).symlink_to(Path(path).resolve())


def build(profile, out, root=ROOT):
    cmd = [sys.executable, str(Path(root) / "scripts/site/build.py"),
           "--out", str(out)]
    cmd += ["--profile", "public"] if profile == "public" else []
    cmd += ["--inputs-overlay", str(Path(root) / OVERLAY_REL)] \
        if profile == "overlay" else []
    r = subprocess.run(cmd, cwd=root, capture_output=True, text=True)
    if r.returncode:
        raise Refusal("build %s failed: %s" % (profile, r.stderr[-400:]))


def html_pages(tree):
    return sorted(str(p.relative_to(tree)) for p in Path(tree).rglob("*.html"))


def budgets(profile, tree, root=ROOT):
    """A9 from check-site's budgets leg on the reviewed tree: (verdict
    line, {page: [finding]}, [site-wide finding])."""
    r = subprocess.run(
        ["bash", str(Path(root) / "scripts" / "check-site.sh"), "--profile",
         "public" if profile == "public" else "internal", str(root),
         str(tree)], cwd=root, capture_output=True, text=True)
    lines = (r.stdout + r.stderr).splitlines()
    return parse_budgets(lines)


def parse_budgets(lines):
    """Split check-site output into its verdict line and budgets findings
    by page (``<rel>: …``) and site-wide."""
    by_page, site = {}, []
    leg = [x for x in lines if "[budgets]" in x]
    if not leg:
        site.append("check-site printed no budgets leg")
    for x in leg:
        if " ok " in x and "FAIL" not in x:
            continue
        msg = x.split("[budgets]", 1)[1].strip()
        m = re.match(r"(\S+\.html): (.*)", msg)
        (by_page.setdefault(m.group(1), []).append(m.group(2)) if m
         else site.append(msg))
    verdict = ([x for x in lines if re.search(r"check-site: (OK|FAIL)", x)]
               or ["check-site: no verdict"])[-1]
    # check-site labels the run with the checkout's absolute path; the
    # record names the reviewed tree instead (no local path is recorded)
    verdict = re.sub(r"\[working tree [^,\]]*", "[reviewed tree", verdict)
    return verdict.replace("check-site: ", ""), by_page, site


def plan(trees):
    """(profile, page) pairs: every public page; internal and overlay
    pages only where their bytes differ from the previous profile."""
    out, prev = [], None
    for prof in trees:
        for rel in html_pages(trees[prof]):
            if prev and (Path(prev) / rel).is_file() and \
                    (Path(prev) / rel).read_bytes() == \
                    (Path(trees[prof]) / rel).read_bytes():
                continue
            out.append((prof, rel))
        prev = trees[prof]
    return out


def shot_id(prof, rel, w, theme, state):
    page = "/" + rel[:-len("index.html")] if rel.endswith("index.html") \
        else "/" + rel
    return "%s:%s@%d/%s/%s" % (prof, page, w, theme, state)


def probe_one(cr, base, prof, rel, w, theme, state, a9, png_dir=None):
    """Load, probe and (with png_dir) capture one shot."""
    frag = "#theme=%s%s" % (theme, "&open=all" if state == "expanded" else "")
    cr.events.clear()
    res = cr.call("Runtime.evaluate", {
        "expression": "HH.shoot(%d, %s, %s)" % (
            w, json.dumps("/%s/%s%s" % (prof, rel, frag)), json.dumps(A2_SKIP)),
        "awaitPromise": True, "returnByValue": True})
    sid = shot_id(prof, rel, w, theme, state)
    if "exceptionDetails" in res:
        return {"id": sid, "fail": {"H": ["probe error: %s" % json.dumps(
            res["exceptionDetails"])[:200]]}}
    v = res["result"]["value"]
    fail = {k: x for k, x in v["probe"]["fail"].items() if x}
    m = v["probe"]["m"]
    h = [x for x in ("layout width %s != %d" % (m["cw"], w),)
         if m["cw"] != w] + [x for x in ("theme %r != %s" % (m["theme"], theme),)
                             if m["theme"] != theme]
    if h:
        fail["H"] = h
    if a9:
        fail["A9"] = a9
    csp = csp_messages(cr.events)
    if csp:
        fail["A10"] = csp
    shot = {"id": sid, "fail": fail, "m": {"a5_min": m["a5"],
                                           "a7_min": m["a7"],
                                           "keys": m["keys"]}}
    if m["ax"]:
        frame = cr.call("Page.getFrameTree")["frameTree"]["childFrames"][0]
        nodes = cr.call("Accessibility.getFullAXTree",
                        {"frameId": frame["frame"]["id"]})["nodes"]
        names = {" ".join(str(n.get("name", {}).get("value", "")).split())
                 for n in nodes if n.get("role", {}).get("value") == "image"}
        miss = [x[:60] for x in m["ax"] if " ".join(x.split()) not in names]
        if miss:
            fail.setdefault("A6", []).extend(
                "accessible name is not title + desc: %s" % x for x in miss)
        shot["m"]["ax_charts"] = len(m["ax"]) - len(miss)
    if png_dir is not None:
        hh = min(v["h"], MAX_PNG_H)
        png = base64.b64decode(cr.call("Page.captureScreenshot", {
            "format": "png", "captureBeyondViewport": True,
            "clip": {"x": 0, "y": 0, "width": w, "height": hh,
                     "scale": 1}})["data"])
        name = re.sub(r"[^a-z0-9]+", "-", sid.lower()).strip("-") + ".png"
        (png_dir / name).write_bytes(png)
        shot.update(png=name, png_sha256=hashlib.sha256(png).hexdigest(),
                    size=list(png_size(png)), page_h=v["h"])
    return shot


def png_size(png):
    if png[:8] != b"\x89PNG\r\n\x1a\n":
        raise Refusal("not a PNG")
    return (int.from_bytes(png[16:20], "big"), int.from_bytes(png[20:24],
                                                               "big"))


def run_shots(chrome_exe, trees, work, only=(), weigh=None, served=None,
              log=print):
    """Shoot every planned page of ``trees`` (profile → built tree, in
    profile order); returns the run document."""
    work = Path(work)
    png_dir = work / "png"
    png_dir.mkdir(parents=True, exist_ok=True)
    weight = {p: (weigh or budgets)(p, t) for p, t in trees.items()}
    todo = [x for x in plan(trees) if not only or x[1] in only]
    started = now()
    with tempfile.TemporaryDirectory(prefix="hh-review.") as tmp:
        stage(Path(tmp) / "srv", dict(trees, **(served or {})))
        srv, base = serve(Path(tmp) / "srv")
        cr = None
        try:
            cr = Chrome(chrome_exe, Path(tmp) / "chrome")
            cr.open(base + "/__review__/harness.html")
            shots, reflow = [], []
            for n, (prof, rel) in enumerate(todo):
                _, pages, site = weight[prof]
                a9 = pages.get(rel, []) + site
                for w in WIDTHS:
                    for theme in THEMES:
                        for state in STATES:
                            shots.append(probe_one(cr, base, prof, rel, w,
                                                   theme, state, a9, png_dir))
                for state in STATES:
                    s = probe_one(cr, base, prof, rel, REFLOW, "light", state,
                                  [])
                    reflow.append({"id": s["id"], "fail": {
                        k: v for k, v in s["fail"].items()
                        if k in ("A1", "A2", "H")}})
                log("shoot: %d/%d %s %s" % (n + 1, len(todo), prof, rel))
        finally:
            try:
                cr and cr.close()
            finally:
                srv.shutdown()
    doc = {"browser": cr.version, "started_at": started, "finished_at": now(),
           "check_site": {p: weight[p][0] for p in trees},
           "trees": {p: tree_sha(t) for p, t in trees.items()},
           "pages": {p: len(html_pages(t)) for p, t in trees.items()},
           "shots": shots, "reflow": reflow}
    (work / "run.json").write_text(json.dumps(doc, indent=1, sort_keys=True))
    return doc


def tree_sha(tree):
    import build_mock
    return build_mock.tree_sha256(tree)


def rubric_rows(scores):
    """Validate the agent-read scores against RUBRIC; returns (rows,
    pass)."""
    rows = scores.get("rows") if isinstance(scores, dict) else None
    if not isinstance(rows, list) or [r.get("dimension") for r in rows] != \
            [x[0] for x in RUBRIC]:
        raise Refusal("rubric: rows must name the %d F19 dimensions in "
                      "order" % len(RUBRIC))
    out, ok = [], True
    for r, (dim, base, target, must2) in zip(rows, RUBRIC):
        s = r.get("score")
        if s not in (0, 1, 2) or not str(r.get("basis", "")).strip():
            raise Refusal("rubric: %s needs a 0–2 score and a basis" % dim)
        good = s >= base and (s == 2 or not must2)
        ok = ok and good
        out.append({"dimension": dim, "hf_baseline": base, "hh_target": target,
                    "score": s, "pass": good, "basis": r["basis"]})
    return out, ok


def verdict(shots, reflow, rubric_ok):
    bad = sorted({k for s in shots + reflow for k in s["fail"]},
                 key=lambda k: (k[0], int(k[1:]) if k[1:].isdigit() else 0))
    if not bad and rubric_ok:
        return "green"
    return "red{%s}" % ",".join(bad + ([] if rubric_ok else ["rubric"]))


def make_record(run, scores, keep, commit, out_rel, run_no=1):
    rows, rubric_ok = rubric_rows(scores)
    by_id = {s["id"]: s for s in run["shots"]}
    if len(keep) > MAX_PNGS or len(set(keep)) != len(keep) or \
            any(k not in by_id for k in keep):
        raise Refusal("--png: at most %d distinct shot ids of this run"
                      % MAX_PNGS)
    date = out_rel.rsplit("/", 1)[-1][:10]
    pngs = [{"path": "%s/%s-%s" % (OUT_DIR_REL, date, by_id[k]["png"]),
             "sha256": by_id[k]["png_sha256"], "shot": k} for k in keep]
    shots = [{k: s[k] for k in ("id", "fail", "m", "png_sha256", "size",
                                "page_h") if k in s} for s in run["shots"]]
    if not isinstance(run_no, int) or run_no < 1 or (
            run_no > 1 and not run.get("deploy_verify")):
        raise Refusal("--run: run 1, or a later run of a deployment "
                      "(shoot --at-deploy)")
    rec = {
        "schema": records.REVIEW_SCHEMA, "run": run_no, "commit": commit,
        "recorded_at": now(), "browser": run["browser"],
        "shot_window": [run["started_at"], run["finished_at"]],
        "producer": records.producer_ref(ROOT, PRODUCER_REL),
        "probe": records.producer_ref(ROOT, PROBE_REL),
        "recipe": {
            "widths": list(WIDTHS), "themes": list(THEMES),
            "states": list(STATES), "reflow_width": REFLOW,
            "profiles": "public: every page; internal, overlay: pages whose "
                        "bytes differ from the previous profile's build",
            "build": "python3 scripts/site/build.py --out <tmp>/<profile> "
                     "[--profile public] [--inputs-overlay %s]" % OVERLAY_REL,
            "harness": "same-origin iframe of the review width on a "
                       "127.0.0.1 page (the declared site_origin in a page "
                       "maps to its local tree); window 1600x1000 (never below 500 "
                       "px); iframe grown to the document scrollHeight; "
                       "Page.captureScreenshot clipped to the iframe at "
                       "device scale 1; PNG height capped at %d" % MAX_PNG_H,
            "theme": "#theme=<light|dark>", "expanded": "#open=all",
            "a5": "WCAG 2 ratio of each text element's colour (SVG: fill) "
                  "over its composited ancestor background colours",
            "a6": "DOM labelling plus Chrome's accessibility tree: each "
                  "visible chart is an image named title + desc",
            "a7": "computed font-size x the SVG screen CTM scale",
            "a9": "check-site.sh budgets leg on the reviewed tree",
            "a10": "DevTools Log/Runtime console text naming a Content "
                   "Security Policy violation during the shot",
            "a2_skip": A2_SKIP,
        },
        "criteria": CRITERIA,
        "trees": [{"profile": p, "tree_sha256": run["trees"][p],
                   "pages": run["pages"][p],
                   "check_site": run["check_site"][p]} for p in run["trees"]],
        "shots": shots, "reflow": run["reflow"],
        "rubric": {"scorer": scores.get("scorer", ""), "rows": rows,
                   "pass": rubric_ok,
                   "note": "agent-read from the PNGs; the operator judges "
                           "at GATE-G41 (REQ-LB-242)"},
        "pngs": pngs,
        "verdict": verdict(shots, run["reflow"], rubric_ok),
    }
    if run.get("deploy_verify"):
        rec["deploy_verify"] = run["deploy_verify"]
        rec["recipe"]["profiles"] = ("public only: the deployed profile "
                                     "(internal and overlay are never "
                                     "deployed)")
        rec["recipe"]["build"] = (
            "a fresh local clone at the deploy record's commit; its "
            "scripts/site/build.py --out <tmp>/<profile> [--profile public] "
            "[--inputs-overlay %s]; the public tree byte-equal to the "
            "deployed tree (deploy_verify.tree_sha256)" % OVERLAY_REL)
    return rec


def git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True,
                          text=True).stdout.strip()


def cmd_record(args):
    work = Path(args.work)
    run = json.loads((work / "run.json").read_text())
    scores = json.loads(Path(args.rubric).read_text())
    commit = run.get("commit")
    if run.get("partial", True):
        raise Refusal("record: a run of part of the site (--page or "
                      "--profile) is a diagnostic, never the review")
    # a deployment run's shots are of the deploy commit's clone; the tool
    # that writes the record is still the committed one (clean checkout)
    dv = run.get("deploy_verify") or {}
    of = dv.get("commit") or git("rev-parse", "HEAD")
    if dv:  # the deploy record is committed, unchanged since the shots
        p = ROOT / str(dv.get("path"))
        if git("ls-files", "--error-unmatch", str(dv.get("path"))) != \
                dv.get("path") or not p.is_file() or hashlib.sha256(
                    p.read_bytes()).hexdigest() != dv.get("sha256"):
            raise Refusal("record: the deploy record %s is not committed "
                          "with the sha256 the shots used" % dv.get("path"))
    if not run.get("site_clean") or commit != of \
            or git("status", "--porcelain"):
        raise Refusal("record: the shots must be of the current commit with "
                      "a clean checkout (commit the code, then shoot)")
    out = args.out or "%s/%s-review.json" % (OUT_DIR_REL, now()[:10])
    rec = make_record(run, scores, args.png or [], commit, out, args.run)
    by_id = {x["id"]: x for x in run["shots"]}
    pngs = [(p["path"], (work / "png" / by_id[p["shot"]]["png"]).read_bytes())
            for p in rec["pngs"]]
    if any(hashlib.sha256(b).hexdigest() != p["sha256"]
           for (_, b), p in zip(pngs, rec["pngs"])):
        raise Refusal("record: a chosen PNG changed since its shot")
    sha = records.write_record(ROOT, out, rec)
    for path, png in pngs:
        (ROOT / path).write_bytes(png)
    print("shoot: %s — %d shot(s), %d reflow; record %s (%s…)"
          % (rec["verdict"], len(rec["shots"]), len(rec["reflow"]), out,
             sha[:12]))
    return 0 if rec["verdict"] == "green" else 1


def read_deploy(rel):
    """A verified deploy record → the reference a deployment run carries."""
    p = ROOT / rel
    try:
        d = json.loads(p.read_text())
    except (OSError, ValueError) as e:
        raise Refusal("--at-deploy %s: %s" % (rel, e))
    if d.get("schema") != "hh-site-deploy-verify/1" or d.get("mode") != \
            "deploy" or d.get("verdict") != "verified":
        raise Refusal("--at-deploy %s is not a verified deploy record" % rel)
    return {"path": rel, "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
            "commit": d["commit"], "verdict": d["verdict"],
            "fetched_at": d["fetched_at"],
            "tree_sha256": d["remote_tree_sha256"]}


def clone_at(commit, dest):
    """A fresh local clone of this repository at ``commit``."""
    if dest.exists():
        shutil.rmtree(dest)
    for cmd in (["git", "clone", "-q", "--no-checkout", str(ROOT), str(dest)],
                ["git", "-C", str(dest), "checkout", "-q", commit]):
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode:
            raise Refusal("clone at %s: %s" % (commit[:12], r.stderr[-300:]))


def cmd_shoot(args, exe):
    work = Path(args.work)
    head, dirty = git("rev-parse", "HEAD"), git("status", "--porcelain")
    dv, src = None, ROOT
    if args.at_deploy:
        dv, src = read_deploy(args.at_deploy), work / "src"
        clone_at(dv["commit"], src)
    # a deployment run reviews what is deployed: the public profile (the
    # internal and overlay profiles are never deployed)
    full = ("public",) if dv else PROFILES
    trees = {}
    for prof in [p for p in PROFILES if p in (args.profile or full)]:
        trees[prof] = work / "site" / prof
        if trees[prof].exists():
            shutil.rmtree(trees[prof])
        build(prof, trees[prof], src)
    if dv and "public" in trees and tree_sha(trees["public"]) != \
            dv["tree_sha256"]:
        raise Refusal("--at-deploy: the public build at %s is not the "
                      "deployed tree %s…" % (dv["commit"][:12],
                                             dv["tree_sha256"][:12]))
    run = run_shots(exe, trees, work, only=args.page or (),
                    weigh=(lambda p, t: budgets(p, t, src)) if dv else None)
    # the record names the commit the shots were taken on: the whole
    # checkout clean and at one HEAD from before the build to after the
    # last shot, or `record` refuses; so does a run of part of the site
    run["commit"] = head
    run["site_clean"] = not dirty and not git("status", "--porcelain") \
        and git("rev-parse", "HEAD") == head
    if dv:  # the shots are of the clone, clean and still at the deploy
        # commit, taken by the committed tool (this checkout clean throughout)
        run["commit"], run["deploy_verify"] = dv["commit"], dv
        run["tool_commit"] = head
        run["site_clean"] = run["site_clean"] and not subprocess.run(
            ["git", "-C", str(src), "status", "--porcelain"],
            capture_output=True, text=True).stdout.strip() and subprocess.run(
            ["git", "-C", str(src), "rev-parse", "HEAD"], capture_output=True,
            text=True).stdout.strip() == dv["commit"]
    run["partial"] = bool(args.page) or list(trees) != list(full)
    (work / "run.json").write_text(json.dumps(run, indent=1, sort_keys=True))
    bad = [s for s in run["shots"] + run["reflow"] if s["fail"]]
    print("shoot: %d shot(s) + %d reflow probe(s) in %s; %d with findings"
          % (len(run["shots"]), len(run["reflow"]), work, len(bad)))
    return 1 if bad else 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="shoot.py")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("shoot")
    s.add_argument("--work", required=True, help="scratch dir (PNGs, run.json)")
    s.add_argument("--profile", action="append", choices=PROFILES)
    s.add_argument("--page", action="append", help="only this page (REL)")
    s.add_argument("--at-deploy", metavar="REL",
                   help="review the deployment a verified deploy record names")
    r = sub.add_parser("record")
    r.add_argument("--work", required=True)
    r.add_argument("--rubric", required=True, help="agent-read rubric JSON")
    r.add_argument("--png", action="append", help="a shot id to commit (≤ 4)")
    r.add_argument("--out", help="repo-relative record path")
    r.add_argument("--run", type=int, default=1,
                   help="the review's run number (>= 2: a deployment run)")
    sub.add_parser("self-test")
    args = ap.parse_args(argv)
    exe = find_chrome()
    if exe is None and args.cmd != "record":
        print("shoot: skipped(chrome_absent) — no Chrome found (HH_CHROME "
              "or %s)" % ", ".join(CHROME_PATHS))
        return 3
    try:
        if args.cmd == "shoot":
            return cmd_shoot(args, exe)
        if args.cmd == "record":
            return cmd_record(args)
        import test_shoot
        return test_shoot.self_test(exe)
    except Refusal as e:
        print("shoot: REFUSED — %s" % e.reason, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
