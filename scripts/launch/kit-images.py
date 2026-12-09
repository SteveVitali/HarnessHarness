#!/usr/bin/env python3
"""kit-images.py — R8.29 (REQ-LE-106, REQ-LE-105; note 56 F18): the launch
kit's images as element captures of the deployed, verified results site.

    kit-images.py capture --deploy-verify REL [--base URL] [--png-dir DIR]
                          [--out REL]
    kit-images.py check RECORD [--png-dir DIR]
    kit-images.py validate RECORD

``capture`` loads each page of the kit's image plan (``PLAN``: one site
chart per X-thread slot, note 56 F18) from the deployed origin in headless
Chrome — the operator-installed browser and the DevTools pipe driver of
``scripts/site/review/shoot.py`` (S-8), with name resolution confined to
the site's own host — at a fixed CSS width, light theme and device scale
2, and captures the chart's element box, unedited. Each image is recorded
as {slot, chart, url, selector, sha256, size, alt, alt_source}: the alt
text is the chart's own text alternative (the accessible name of its
``svg`` image, title + desc, or for an HTML figure its heading and
subtitle). The record names the ``hh-site-deploy-verify/1`` record whose
``verified`` verdict ties the deployed bytes to a commit; capture refuses
any other verdict or a non-deploy record, and refuses a page whose printed
source commit is not the verified one (a redeployment since the deploy
record); an invalid capture writes no record. Every image is captured twice
and the record states whether the second pass reproduced each sha256.
PNGs go to ``--png-dir`` (scratch) and are committed only by hash (B3
OQ-B3-8). ``check`` recaptures a record's images and compares the
hashes; ``validate`` checks a record's shape and that the deploy record it names
is committed with its sha256 (CI runs it, no browser).

Without Chrome, ``capture`` and ``check`` print ``skipped(chrome_absent)``
and exit 3 — never a pass. Exit 0 ok, 1 a mismatch or an invalid record,
2 usage or refusal. Stdlib only; never run in CI (it reads the public
deployment).
"""
import argparse
import base64
import datetime
import hashlib
import json
import re
import sys
import tempfile
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "scripts" / "site" / "review"))
sys.path.insert(0, str(ROOT / "scripts" / "site"))

import shoot  # noqa: E402  (the S-8 Chrome driver; CC1)
from hhsite.values import Refusal  # noqa: E402

SCHEMA = "hh-launch-kit-images/1"
DEPLOY_SCHEMA = "hh-site-deploy-verify/1"
BASE = "https://stevevitali.github.io/HarnessHarness/"
OUT_DIR_REL = "docs/build/reports/launch"
WIDTH, DPR, THEME = 1200, 2, "light"
# (slot, note 48 chart id, page, selector) — note 56 F18's thread
PLAN = (
    (1, "(g) pipeline", "method/", "#fig-pipeline"),
    (2, "(a) dot-and-whisker, HH arms", "phase-2/", "#fig-dw-p2"),
    (3, "(c) reliability dumbbell", "phase-2/fp/noise/", "#fig-rel-p2"),
    (4, "(a) with external markers", "external/", "#fig-ext-p2-10"),
    (5, "(i) gap ledger, measured shares", "external/", "#fig-gap-shares"),
    (6, "(d) shrinkage", "phase-4/", "#fig-sh-p4c"),
    (7, "(e) paired cost readout", "phase-4/", "#fig-ca-p4c"),
    (8, "(j) parity ladder", "phase-3/", "#fig-ladder-p3"),
    (9, "(b) per-task grid", "phase-2/fp/tasks/",
     "table.grid:not(.ext-grid)"),
)
# The element box and its text alternative: a visible svg image's
# accessible name (aria-labelledby → title + desc), else the figure's own
# heading and subtitle (an HTML chart is its own text).
PROBE = r"""(async (sel) => {
  await document.fonts.ready;
  const el = document.querySelector(sel);
  if (!el) return {error: "no element " + sel};
  el.scrollIntoView();
  await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
  const t = s => (s || "").replace(/\s+/g, " ").trim();
  let alt = "", src = "";
  for (const svg of el.querySelectorAll("svg[role=img][aria-labelledby]")) {
    const b = svg.getBoundingClientRect();
    if (b.width > 0 && b.height > 0) {
      alt = svg.getAttribute("aria-labelledby").split(/\s+/)
        .map(i => t((document.getElementById(i) || {}).textContent))
        .filter(Boolean).join(". ");
      src = "svg title + desc"; break;
    }
  }
  const box = el.closest("figure, section");
  if (!alt && box) {
    const h = box.querySelector("h2, h3"), s = box.querySelector(".subtitle");
    alt = [h, s].filter(Boolean).map(x => t(x.textContent)).join(". ");
    src = "heading + subtitle";
  }
  if (!alt) {  // a table chart: the heading and prose that introduce it
    let p = (el.closest("[role=region]") || el).previousElementSibling;
    let h = null, s = null;
    for (; p && !h; p = p.previousElementSibling) {
      if (!s && p.matches("p.prose")) s = p;
      if (p.matches("h2, h3")) h = p;
    }
    alt = [h, s].filter(Boolean).map(x => t(x.textContent)).join(". ");
    src = "heading + prose";
  }
  let source = "";  // the page's printed source commit (calibration block)
  for (const dt of document.querySelectorAll("dt"))
    if (t(dt.textContent) === "source commit" && dt.nextElementSibling)
      { source = t(dt.nextElementSibling.textContent); break; }
  const r = el.getBoundingClientRect();
  return {x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height,
          alt: alt, alt_source: src, source_commit: source,
          theme: document.documentElement.getAttribute("data-theme") || ""};
})"""


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime(
        "%Y-%m-%dT%H:%M:%SZ")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def flags(host):
    """shoot.py's flags, but resolving only the deployed site's host."""
    out = [f for f in shoot.CHROME_FLAGS if not f.startswith(
        ("--host-resolver-rules=", "--force-device-scale-factor="))]
    return tuple(out) + ("--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE "
                         "%s" % host,)


def open_chrome(exe, host, tmp):
    saved = shoot.CHROME_FLAGS
    shoot.CHROME_FLAGS = flags(host)
    try:
        return shoot.Chrome(exe, Path(tmp) / "profile")
    finally:
        shoot.CHROME_FLAGS = saved


def capture_one(cr, url, sel, width, commit=None):
    cr.open("about:blank")
    cr.call("Emulation.setDeviceMetricsOverride", {
        "width": width, "height": 1000, "deviceScaleFactor": DPR,
        "mobile": False})
    cr.events.clear()
    cr.call("Page.navigate", {"url": url})
    while not any(e["method"] == "Page.loadEventFired" for e in cr.events):
        m = cr._read(60)
        if m.get("method") in cr.KEEP:
            cr.events.append(m)
    res = cr.call("Runtime.evaluate", {
        "expression": "%s(%s)" % (PROBE, json.dumps(sel)),
        "awaitPromise": True, "returnByValue": True})
    if "exceptionDetails" in res:
        raise Refusal("probe error on %s: %s" % (
            url, json.dumps(res["exceptionDetails"])[:200]))
    v = res["result"]["value"]
    if v.get("error"):
        raise Refusal("%s: %s" % (url, v["error"]))
    if commit and not (len(v.get("source_commit", "")) >= 7
                       and commit.startswith(v["source_commit"])):
        raise Refusal("%s prints source commit %r, not the verified %s: the "
                      "deployment changed since its deploy record"
                      % (url, v.get("source_commit"), commit[:12]))
    if v["theme"] != THEME:
        raise Refusal("%s rendered theme %r, not %s" % (url, v["theme"],
                                                        THEME))
    x, y = int(v["x"]), int(v["y"])
    w, h = -(-(v["x"] + v["w"] - x) // 1), -(-(v["y"] + v["h"] - y) // 1)
    png = base64.b64decode(cr.call("Page.captureScreenshot", {
        "format": "png", "captureBeyondViewport": True,
        "clip": {"x": x, "y": y, "width": int(w), "height": int(h),
                 "scale": 1}})["data"])
    return png, v


def shoot_plan(exe, base, width, png_dir, plan, tag, commit=None):
    host = urlparse(base).hostname
    out = []
    with tempfile.TemporaryDirectory(prefix="hh-kit-images.") as tmp:
        cr = open_chrome(exe, host, tmp)
        try:
            for slot, chart, page, sel in plan:
                url = "%s%s#theme=%s" % (base, page, THEME)
                png, v = capture_one(cr, url, sel, width, commit)
                if png_dir:
                    (Path(png_dir) / ("%s-slot-%d.png" % (tag, slot))) \
                        .write_bytes(png)
                out.append({"slot": slot, "chart": chart, "url": url,
                            "selector": sel, "sha256": sha(png),
                            "size": list(shoot.png_size(png)),
                            "source_commit": v["source_commit"],
                            "alt": v["alt"], "alt_source": v["alt_source"],
                            "alt_chars": len(v["alt"])})
            version = cr.version
        finally:
            cr.close()
    return out, version


def read_deploy(rel, base):
    p = ROOT / rel
    try:
        d = json.loads(p.read_text())
    except (OSError, ValueError) as e:
        raise Refusal("deploy-verify record %s: %s" % (rel, e))
    if d.get("schema") != DEPLOY_SCHEMA or d.get("mode") != "deploy" or \
            d.get("verdict") != "verified" or d.get("base") != base:
        raise Refusal("%s is not a verified deploy record of %s (verdict "
                      "%r, mode %r)" % (rel, base, d.get("verdict"),
                                        d.get("mode")))
    return {"path": rel, "sha256": sha(p.read_bytes()),
            "commit": d["commit"], "verdict": d["verdict"],
            "fetched_at": d["fetched_at"],
            "tree_sha256": d["remote_tree_sha256"]}


def cmd_capture(args, exe):
    base = args.base if args.base.endswith("/") else args.base + "/"
    dv = read_deploy(args.deploy_verify, base)
    first, version = shoot_plan(exe, base, args.width, args.png_dir, PLAN,
                                "a", dv["commit"])
    second, _ = shoot_plan(exe, base, args.width, args.png_dir, PLAN, "b",
                           dv["commit"])
    second_at = now()
    rec = {"schema": SCHEMA, "recorded_at": now(), "base": base,
           "commit": dv["commit"], "deploy_verify": dv, "browser": version,
           "producer": "scripts/launch/kit-images.py",
           "capture": {"css_width": args.width, "device_scale": DPR,
                       "theme": THEME, "state": "collapsed (no #open=all)",
                       "clip": "the element's bounding box, unedited; "
                               "Page.captureScreenshot, captureBeyondViewport",
                       "hosts": "only %s resolves" % urlparse(base).hostname},
           "images": first,
           "recapture": {"at": second_at, "reproduced": [
               a["sha256"] == b["sha256"] for a, b in zip(first, second)]}}
    errs = validate(rec)
    out = args.out or "%s/%s-kit-images.json" % (OUT_DIR_REL,
                                                  rec["recorded_at"][:10])
    p = Path(out) if Path(out).is_absolute() else ROOT / out
    if not errs:  # an invalid capture is reported, never written as a record
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(rec, indent=1, sort_keys=True,
                                ensure_ascii=False) + "\n")
    for e in errs:
        print("kit-images: invalid — %s" % e, file=sys.stderr)
    print("kit-images: %s — %d image(s), recapture reproduced %d; record %s"
          % ("OK" if not errs else "FAIL", len(first),
             sum(rec["recapture"]["reproduced"]), out))
    return 1 if errs else 0


def cmd_check(args, exe):
    rec = load(args.record)
    errs = validate(rec)
    if errs:
        raise Refusal("record invalid: %s" % errs[0])
    plan = [(i["slot"], i["chart"], i["url"][len(rec["base"]):].split(
        "#")[0], i["selector"]) for i in rec["images"]]
    got, _ = shoot_plan(exe, rec["base"], rec["capture"]["css_width"],
                        args.png_dir, plan, "check", rec["commit"])
    bad = [i["slot"] for i, g in zip(rec["images"], got)
           if i["sha256"] != g["sha256"]]
    for s in bad:
        print("kit-images: slot %d sha256 differs from the record" % s,
              file=sys.stderr)
    print("kit-images: recapture %s — %d of %d image(s) reproduced"
          % ("OK" if not bad else "FAIL", len(got) - len(bad), len(got)))
    return 1 if bad else 0


def load(path):
    try:
        return json.loads(Path(path).read_text())
    except (OSError, ValueError) as e:
        raise Refusal("cannot read %s: %s" % (path, e))


def validate(rec, root=None):
    """The record's shape; with ``root``, also that the deploy-verify record
    it names is committed there with the recorded sha256."""
    errs = []
    if rec.get("schema") != SCHEMA:
        return ["schema is not %s" % SCHEMA]
    imgs = rec.get("images") or []
    if [i.get("slot") for i in imgs] != list(range(1, len(imgs) + 1)) or \
            not 8 <= len(imgs) <= 10:
        errs.append("images must be slots 1…n, 8 ≤ n ≤ 10 (REQ-LE-105)")
    dv = rec.get("deploy_verify") or {}
    if dv.get("verdict") != "verified" or dv.get("commit") != \
            rec.get("commit") or not re.match(r"^[0-9a-f]{40}$",
                                              str(rec.get("commit"))):
        errs.append("deploy_verify must be a verified record of the commit")
    elif root is not None:
        p = Path(root) / str(dv.get("path"))
        if not p.is_file() or sha(p.read_bytes()) != dv.get("sha256"):
            errs.append("deploy_verify %s is not committed with sha256 %s"
                        % (dv.get("path"), dv.get("sha256")))
    if (rec.get("capture") or {}).get("device_scale") != DPR:
        errs.append("device scale must be %d (REQ-LE-106)" % DPR)
    for i in imgs:
        w = "slot %s" % i.get("slot")
        if not str(i.get("url", "")).startswith(rec.get("base") or "-"):
            errs.append("%s: url is not under the deployed base" % w)
        if not re.match(r"^[0-9a-f]{64}$", str(i.get("sha256"))):
            errs.append("%s: sha256 missing" % w)
        if not str(i.get("alt", "")).strip() or not i.get("selector"):
            errs.append("%s: alt text or selector missing" % w)
        if not (len(str(i.get("source_commit", ""))) >= 7 and str(
                rec.get("commit", "")).startswith(str(i["source_commit"]))):
            errs.append("%s: the page did not print the verified commit"
                        % w)
    rep = (rec.get("recapture") or {}).get("reproduced")
    if not isinstance(rep, list) or len(rep) != len(imgs) or not all(rep):
        errs.append("the recapture did not reproduce every sha256")
    return errs


def cmd_validate(args):
    errs = validate(load(args.record), ROOT)
    for e in errs:
        print("kit-images: invalid — %s" % e, file=sys.stderr)
    print("kit-images: record %s" % ("invalid" if errs else "valid"))
    return 1 if errs else 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="kit-images.py")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("capture")
    c.add_argument("--deploy-verify", required=True, metavar="REL")
    c.add_argument("--base", default=BASE)
    c.add_argument("--width", type=int, default=WIDTH)
    c.add_argument("--png-dir")
    c.add_argument("--out")
    k = sub.add_parser("check")
    k.add_argument("record")
    k.add_argument("--png-dir")
    v = sub.add_parser("validate")
    v.add_argument("record")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "validate":
            return cmd_validate(args)
        exe = shoot.find_chrome()
        if exe is None:
            print("kit-images: skipped(chrome_absent) — no Chrome found")
            return 3
        if args.png_dir:
            Path(args.png_dir).mkdir(parents=True, exist_ok=True)
        return cmd_capture(args, exe) if args.cmd == "capture" \
            else cmd_check(args, exe)
    except Refusal as e:
        print("kit-images: REFUSED — %s" % e.reason, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
