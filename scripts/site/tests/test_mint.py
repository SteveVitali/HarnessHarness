#!/usr/bin/env python3
"""test_mint.py — R8.22 battery for ``scripts/site/mint-publication.py``
(REQ-LB-318/327/343 drafts; note 49 F15, F16), retargeted by R8.22a
(ADR-0479) to the plan and drafts GATE-G43 decides: after DS-5 (ADR-0480)
the R8.22a-ds5 plan and ``drafts-r8.22a-ds5`` (R8.22's and the first R8.22a
plan and drafts stay as records, no longer checked here). Draft names follow the plan's ``recorded_at``. Offline
only. Legs:

  check       the committed LP1 drafts equal a fresh mint of the committed
              plan byte for byte (generated == source), and minting twice
              yields the same bytes
  batch       the plan mints exactly the five batch-1 units (phase-1 never
              re-minted); each superseding unit supersedes its chain head;
              every draft validates at its landing path and pins the
              plan's dataset revision, the revision its scan read as head
  ruled       the plan's scan pins a REQ-XH-105 ruling source and carries
              its ruled status, the plan's card states that status, and
              every draft pins that card (REQ-LB-332, DF-R8.22-1)
  reason      the committed phase-4 draft's supersession.reason names the
              planted TB 2.1 fixture, the dated LEDGER correction and no
              rotation, and never calls the value a credential (REQ-LB-327
              — the lexicon check over the record text)
  refusals    each plan mutation refuses (exit 2) and writes nothing:
              exposure wording near hf_ (the lexicon's own entry), the
              word credential near hf_ (REQ-LB-327), a wrong supersedes, a revision the
              scan does not read, a card that is not the revision's
              README.md, a home path, an unknown plan member, a unit
              without inputs, a missing scan_refs file, a supersession
              block without a head and a head without one, a plan member
              missing (malformed → exit 2, not a traceback)
  drift       one changed byte, a missing or an extra draft → exit 1
  write-once  --write over a different existing draft refuses
  pub-dir     --write into docs/results/publication/ refuses
  landed      for every committed batch in landing order (LP1, LP2), the
              re-mint at the batch's post-state — its landing commit's
              config derived from the committed config and plans, its
              drafts joined to the records — equals its drafts, whatever
              the tree (R8.37a: no state branch; LP1 survives LP2)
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

PLAN = ROOT / "docs/build/reports/lp1/2026-12-07-lp1-mint-plan-r8.22a-ds5.json"
DRAFTS = ROOT / "docs/build/reports/lp1/drafts-r8.22a-ds5"
D = json.loads(PLAN.read_text())["recorded_at"]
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
# the heads before the batch: the records without its own and every later
# batch's landing paths — the same set at every tree in the landing order
# (R8.22b; R8.37a: LP2's records supersede LP1's)
heads = publication.chain_heads(M.prior_records(ROOT, M.load_plan(PLAN),
                                                recs))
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

# ── ruled (REQ-LB-332; DF-R8.22-1) ───────────────────────────────────────
st = scan["roles"]["req_xh_105"]
card = (ROOT / pl["dataset"]["card"]).read_text()
line = "**REQ-XH-105 status:** `%s`" % st
pins = {json.loads(b)["dataset_card_ref"]["path"] for b in drafts.values()}
if "ruling" not in scan["roles"] or st == "pending_ruling" or \
        line not in card or pins != {pl["dataset"]["card"]}:
    fail("ruled", "status %r, ruling pin %s, card line %s, card pins %s"
         % (st, "ruling" in scan["roles"], line in card, sorted(pins)))
else:
    ok("ruled", "scan and card read %s; every draft pins the card" % st)

# ── reason (REQ-LB-327) ──────────────────────────────────────────────────
p4 = json.loads((DRAFTS / ("phase-4-%s.json" % D)).read_text())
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
        p, "the hf_ planted fixture value is treated as exposed"),
     "lexicon"),
    ("credential", lambda p: _reason(
        p, "the hf_ planted fixture value is a credential"), "REQ-LB-327"),
    ("orphan-block", lambda p: p["units"]["external"].__setitem__(
        "supersession", {"reason": "x"}), "without a head"),
    ("no-block", lambda p: p["units"]["phase-3"].pop("supersession"),
     "without a supersession block"),
    ("malformed", lambda p: p["units"]["phase-2"]["supersession"].pop(
        "reason"), "malformed"),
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
    # R8.37a: a plan outside the committed landing order has no state
    ("batch", lambda p: p.__setitem__(
        "overlay", "scripts/site/fixtures/charts.json"),
     "no committed landing batch"),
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

# ── pub-dir: --write never targets the publication directory ─────────────
rc, _o, err = run([PLAN, "--write", ROOT / publication.PUB_DIR_REL])
if rc != 2 or "never go to" not in err:
    fail("pub-dir", "rc %d %r" % (rc, err.strip()[-120:]))
else:
    ok("pub-dir")

# ── landed: every committed batch re-mints its drafts at its post-state ─
# R8.37a (DF-R8.22b-1; ADR-0481 decision 2 → the plan-agnostic reading):
# for each batch in landing order the config its landing commit writes
# (packets.plan_config — derived from the committed config and plans, so
# a pending batch is applied and a later landed one undone) and its drafts
# joined to the committed records as landed. Without the tool's own
# post-state reading this refuses: each draft would be its unit's head
# (supersedes mismatch) and the overlay's adds would repeat existing ids;
# without the reversal, LP1 refuses once LP2 has landed (a mixed tree).
# The same leg before and after each landing commit — no state branch.
BATCH_DRAFTS = {
    "docs/build/reports/lp1/2026-12-07-lp1-mint-plan-r8.22a-ds5.json":
        "docs/build/reports/lp1/drafts-r8.22a-ds5",
    "docs/build/reports/lp2/2026-12-22-lp2-mint-plan.json":
        "docs/build/reports/lp2/drafts"}
if sorted(BATCH_DRAFTS) != sorted(M.packets.LANDING_PLANS):
    fail("landed", "drafts named for %s, landing order %s"
         % (sorted(BATCH_DRAFTS), list(M.packets.LANDING_PLANS)))
with tempfile.TemporaryDirectory() as tmp:
    for rel in M.packets.LANDING_PLANS:
        p = M.load_plan(ROOT / rel)
        dd = ROOT / BATCH_DRAFTS.get(rel, "-")
        cfg = M.packets.plan_config(ROOT, rel, post=True)
        cfg_file = Path(tmp) / "inputs.json"
        cfg_file.write_text(json.dumps(cfg))
        want = {"%s/%s" % (publication.PUB_DIR_REL, f.name): f.read_bytes()
                for f in dd.glob("*.json")}
        try:
            landed = M.mint(ROOT, p, inputs_path=cfg_file, extra_records=[
                (k, json.loads(v)) for k, v in sorted(want.items())])
            same = M.batch_state(ROOT, p, cfg) == M.packets.LANDED and \
                landed == want and bool(want)
            msg = "" if same else "not landed, or bytes differ after landing"
        except Exception as e:  # noqa: BLE001 — report any refusal as a fail
            same, msg = False, "%s: %s" % (type(e).__name__, e)
        if not same:
            fail("landed", "%s: %s" % (p["batch"], msg))
        else:
            ok("landed", "%s: the re-mint at its post-state (its landing "
               "commit's config and records) equals its %d drafts"
               % (p["batch"], len(want)))

# ── drift ────────────────────────────────────────────────────────────────
with tempfile.TemporaryDirectory() as tmp:
    for name, act in (
            ("byte", lambda d: (d / ("spend-%s.json" % D)).write_bytes(
                (d / ("spend-%s.json" % D)).read_bytes() + b" ")),
            ("missing", lambda d: (d / ("external-%s.json" % D)).unlink()),
            ("extra", lambda d: (d / ("phase-1-%s.json" % D))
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
    (d / ("phase-3-%s.json" % D)).write_text("{}")
    rc, _o, err = run([PLAN, "--write", d])
    if rc != 2 or "write-once" not in err or \
            (d / ("phase-3-%s.json" % D)).read_text() != "{}":
        fail("write-once", "rc %d %r" % (rc, err.strip()[-120:]))
    else:
        ok("write-once")

# ── LP2 (R8.37; REQ-LB-323) ────────────────────────────────────────────
# the GATE-G47 plan mints exactly external and spend, each superseding its
# head, pinned to the dataset revision after DS-2; its drafts re-mint
LP2 = ROOT / "docs/build/reports/lp2/2026-12-22-lp2-mint-plan.json"
LP2_DRAFTS = ROOT / "docs/build/reports/lp2/drafts"
lp2 = json.loads(LP2.read_text())
rc, _o, err = run([LP2, "--check", LP2_DRAFTS])
names = sorted(p.name for p in LP2_DRAFTS.iterdir())
heads = {u: json.loads((LP2_DRAFTS / ("%s-2026-12-22.json" % u))
                       .read_text()).get("supersedes") for u in lp2["units"]}
if rc != 0 or sorted(lp2["units"]) != ["external", "spend"] or \
        names != ["external-2026-12-22.json", "spend-2026-12-22.json"] or \
        heads != {"external": "external-2026-12-07.json",
                  "spend": "spend-2026-12-07.json"}:
    fail("lp2", "rc %d units %s drafts %s heads %s %s"
         % (rc, sorted(lp2["units"]), names, heads, err.strip()[-160:]))
else:
    ok("lp2", "external and spend only, each superseding its head; drafts "
       "re-mint byte-equal at %s" % lp2["dataset"]["revision"][:8])

if fails:
    print("test_mint: %d leg(s) failed" % fails, file=sys.stderr)
sys.exit(1 if fails else 0)
