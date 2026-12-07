#!/usr/bin/env python3
"""test_mint.py — R8.22 battery for ``scripts/site/mint-publication.py``
(REQ-LB-318/327/343 drafts; note 49 F15, F16). Offline only. Legs:

  check       the committed LP1 drafts equal a fresh mint of the committed
              plan byte for byte (generated == source), and minting twice
              yields the same bytes
  batch       the plan mints exactly the five batch-1 units (phase-1 never
              re-minted); each superseding unit supersedes its chain head;
              every draft validates at its landing path and pins the
              plan's dataset revision, the revision its scan read as head
  reason      the committed phase-4 draft's supersession.reason names the
              planted TB 2.1 fixture, the dated LEDGER correction and no
              rotation, and never calls the value a credential (REQ-LB-327
              — the lexicon check over the record text)
  refusals    each plan mutation refuses (exit 2) and writes nothing:
              exposure wording near hf_, a wrong supersedes, a revision the
              scan does not read, a card that is not the revision's
              README.md, a home path, an unknown plan member, a unit
              without inputs, a missing scan_refs file
  drift       one changed byte, a missing or an extra draft → exit 1
  write-once  --write over a different existing draft refuses
The committed drafts are frozen gate artifacts (the GATE-G43 readout lists
their bytes), so the check leg's equality is an invariant, not a living
pin. Exit 0 green, 1 a leg failed.
"""
import contextlib
import importlib.util
import io
import json
import shutil
import sys
import tempfile
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
ROOT = SITE.parent.parent
sys.path.insert(0, str(SITE))

from hhsite import publication  # noqa: E402

PLAN = ROOT / "docs/build/reports/lp1/2026-12-07-lp1-mint-plan.json"
DRAFTS = ROOT / "docs/build/reports/lp1/drafts"
_spec = importlib.util.spec_from_file_location(
    "mint_publication", SITE / "mint-publication.py")
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)
fails = 0


def ok(name, msg=""):
    print("test_mint: ok [%s]%s" % (name, (" " + msg) if msg else ""))


def fail(name, msg):
    global fails
    fails += 1
    print("test_mint: FAIL [%s] %s" % (name, msg), file=sys.stderr)


def run(argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        rc = M.main([str(a) for a in argv])
    return rc, out.getvalue(), err.getvalue()


def plan():
    return json.loads(PLAN.read_text())


def with_plan(tmp, mutate):
    p = json.loads(PLAN.read_text())
    mutate(p)
    f = Path(tmp) / "plan.json"
    f.write_text(json.dumps(p))
    return f


# ── check ────────────────────────────────────────────────────────────────
rc, out, err = run([PLAN, "--check", DRAFTS])
if rc != 0:
    fail("check", "committed drafts drift from the plan: %s" % err.strip())
else:
    a = M.mint(ROOT, M.load_plan(PLAN))
    b = M.mint(ROOT, M.load_plan(PLAN))
    if a != b:
        fail("check", "two mints differ")
    else:
        ok("check", "%d drafts equal a fresh mint; deterministic" % len(a))

# ── batch ────────────────────────────────────────────────────────────────
drafts = M.mint(ROOT, M.load_plan(PLAN))
units = sorted(json.loads(b)["phase"] for b in drafts.values())
want = ["external", "phase-2", "phase-3", "phase-4", "spend"]
recs, _e = publication.load_dir(ROOT)
heads = publication.chain_heads(recs)
pl = plan()
scan = json.loads((ROOT / pl["dataset"]["scan"]).read_text())
bad = []
if units != want:
    bad.append("units %s != %s (REQ-LB-318)" % (units, want))
for rel, raw in sorted(drafts.items()):
    doc = json.loads(raw)
    errs = publication.validate(doc, rel, ROOT)
    if errs:
        bad.append("%s: %s" % (rel, errs[0]))
    head = heads.get(doc["phase"])
    if head and doc.get("supersedes") != head[0].rsplit("/", 1)[1]:
        bad.append("%s does not supersede its head %s" % (rel, head[0]))
    if doc["dataset"]["revision"] != scan["dataset"]["api"]["head_sha"]:
        bad.append("%s pins %s, not the head the scan read" % (
            rel, doc["dataset"]["revision"][:8]))
    if any(i["path"].startswith("scripts/site/fixtures/")
           for i in doc["inputs"]):
        bad.append("%s pins a fixture input (Q-L19)" % rel)
if bad:
    fail("batch", "; ".join(bad))
else:
    ok("batch", "five units; heads superseded; revision %s"
       % pl["dataset"]["revision"][:8])

# ── reason (REQ-LB-327) ──────────────────────────────────────────────────
p4 = json.loads((DRAFTS / "phase-4-2026-12-07.json").read_text())
reason = p4["supersession"]["reason"]
need = ["FAKE_HUGGINGFACE_TOKEN_2", "Terminal-Bench 2.1", "planted",
        "byte-identical", "no rotation", "2026-11-30T18:09:36Z"]
banned = ["credential", "expos", "leak", "compromis"]
miss = [n for n in need if n not in reason]
hit = [w for w in banned if w in reason.lower()]
if miss or hit:
    fail("reason", "missing %s; banned %s" % (miss, hit))
else:
    ok("reason", "phase-4 reason names the fixture and the correction")

# ── refusals ─────────────────────────────────────────────────────────────
R1 = "e14c4ccba72a4f770cdada869c2c743353642649"


def _reason(p, text):
    p["units"]["phase-4"]["supersession"]["reason"] = text


CASES = [
    ("exposure", lambda p: _reason(
        p, "the hf_ value is treated as exposed"), "lexicon"),
    ("supersedes", lambda p: p["units"]["phase-2"].__setitem__(
        "supersedes", "phase-2-2026-11-20.json"), "chain head"),
    ("revision", lambda p: p["dataset"].__setitem__("revision", R1),
     "scans revision"),
    ("card", lambda p: p["dataset"].__setitem__(
        "card", "docs/build/reports/2026-11-19-fp-dataset-card.md"),
     "not the README.md"),
    ("home-path", lambda p: _reason(p, "staged at /Users/someone/x"),
     "home-directory"),
    ("member", lambda p: p.__setitem__("extra", 1), "plan members"),
    ("unit", lambda p: p["units"].__setitem__(
        "phase-9", {"pages": ["/phase-9/"]}), "no post-batch input"),
    ("scan-ref", lambda p: p["units"]["phase-3"]["scan_refs"].append(
        "docs/build/reports/absent.json"), "absent"),
]
with tempfile.TemporaryDirectory() as tmp:
    for name, mutate, frag in CASES:
        f = with_plan(tmp, mutate)
        dest = Path(tmp) / ("out-" + name)
        rc, out, err = run([f, "--write", dest])
        if rc != 2 or frag not in err or dest.exists():
            fail("refusals", "%s: rc %d, wrote %s, stderr %r"
                 % (name, rc, dest.exists(), err.strip()[-160:]))
        else:
            ok("refusals", name)

# ── drift ────────────────────────────────────────────────────────────────
with tempfile.TemporaryDirectory() as tmp:
    for name, act in (
            ("byte", lambda d: (d / "spend-2026-12-07.json").write_bytes(
                (d / "spend-2026-12-07.json").read_bytes() + b" ")),
            ("missing", lambda d: (d / "external-2026-12-07.json").unlink()),
            ("extra", lambda d: (d / "phase-1-2026-12-07.json")
             .write_text("{}"))):
        d = Path(tmp) / name
        shutil.copytree(DRAFTS, d)
        act(d)
        rc, _o, err = run([PLAN, "--check", d])
        if rc != 1 or "DRIFT" not in err:
            fail("drift", "%s: rc %d" % (name, rc))
        else:
            ok("drift", name)

# ── write-once ───────────────────────────────────────────────────────────
with tempfile.TemporaryDirectory() as tmp:
    d = Path(tmp) / "w"
    shutil.copytree(DRAFTS, d)
    (d / "phase-3-2026-12-07.json").write_text("{}")
    rc, _o, err = run([PLAN, "--write", d])
    if rc != 2 or "write-once" not in err or \
            (d / "phase-3-2026-12-07.json").read_text() != "{}":
        fail("write-once", "rc %d %r" % (rc, err.strip()[-120:]))
    else:
        ok("write-once")

if fails:
    print("test_mint: %d leg(s) failed" % fails, file=sys.stderr)
sys.exit(1 if fails else 0)
