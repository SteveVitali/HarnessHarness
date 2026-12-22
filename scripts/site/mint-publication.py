#!/usr/bin/env python3
"""mint-publication.py — R8.22 (REQ-LB-318/327/343; note 49 F15, F16)
deterministic draft minting of a launch batch's hh-site-publication/1
records.

A committed plan (``hh-site-mint-plan/1``) names, by path only, what
each unit's record carries beyond its inputs: pages, the head it
supersedes, the scan and correction files it pins, the supersession
reason. The tool derives everything else from committed bytes — never
from a typed digest:

* ``inputs`` — the unit's post-batch input set: ``inputs.json`` with the
  plan's overlay (``hh-site-inputs-overlay/1``) and its ``retire`` ids
  applied in memory (``packets.load_inputs`` — the generator's own load,
  so a malformed input refuses), each ``{path, sha256}`` hashed now;
* ``inputs_digest`` (``publication.record_digest``), every ``sha256``
  pin, the dataset scan references and the card pin.

Each draft must pass ``publication.validate`` at its landing path, the
strict legs it can meet before the gate (shape, pin, card-ref,
scan-ref; ``sidecar`` and ``readout`` belong to the landing commit), the
claims-trace lexicon in kit mode (banned, record_banned, docs_banned,
site_banned and kit_banned lists, and the REQ-LE-113 rule that an
``hf_`` mention names a planted fixture), the REQ-LB-327 rule that an
``hf_`` mention never says credential, compromised or secret, the
home-path hygiene rule, and the batch rules: a unit
with a chain head supersedes exactly that head (REQ-LB-318); the plan's
dataset revision equals the scan record's revision and the head the
scan read (the head after the last dataset act; AC-9); the card's git
blob id equals the scan's ``README.md`` entry (the card is the
revision's README bytes). Any failure refuses (exit 2); nothing is
written.

    python3 scripts/site/mint-publication.py PLAN
        print the records table (landing path, sha256, bytes)
    python3 scripts/site/mint-publication.py PLAN --write DIR
        write the drafts (write-once: an existing different file refuses;
        the publication directory itself refuses)
    python3 scripts/site/mint-publication.py PLAN --check DIR
        re-mint and compare byte for byte with DIR (exit 1 on drift);
        after the landing commit the batch's own records are not heads
        and the applied overlay is not re-applied, so the bytes still match
        — and after a later batch's landing too (R8.37a: the config is
        taken back to this batch's post-state over the committed plans in
        landing order, ``packets.LANDING_PLANS``)

Draft bytes: ``json.dumps(doc, indent=2, sort_keys=True,
ensure_ascii=True)`` plus a newline. Exit 0 ok, 1 drift, 2 refusal or
usage. Stdlib only; writes no home-directory path.
"""
import argparse
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent
ROOT = SITE.parent.parent
sys.path.insert(0, str(SITE))

from hhsite import packets, publication, records, sentences, values  # noqa: E402
from hhsite.values import Refusal  # noqa: E402

PLAN_SCHEMA = "hh-site-mint-plan/1"
INPUTS_REL = "scripts/site/config/inputs.json"
PLAN_KEYS = ("batch", "dataset", "gate", "gate_row", "labels", "overlay",
             "readout", "recorded_at", "retire", "schema", "ticket", "units")
UNIT_KEYS = ("pages", "scan_refs", "supersedes", "supersession")
# the pre-gate strict legs (the sidecar and readout legs bind the landing
# commit and the signed readout, never a draft)
DRAFT_LEGS = ("shape", "pin", "card-ref", "scan-ref")


def _load_trace():
    """scripts/claims/trace.py — the one lexicon matcher (CC1)."""
    p = ROOT / "scripts" / "claims" / "trace.py"
    spec = importlib.util.spec_from_file_location("hh_claims_trace", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def sha256_hex(data):
    return hashlib.sha256(data).hexdigest()


def git_blob_id(data):
    """The git blob id of ``data`` (what the HF tree API reports for a
    non-LFS file such as ``README.md``)."""
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def draft_bytes(doc):
    return (json.dumps(doc, indent=2, sort_keys=True, ensure_ascii=True)
            + "\n").encode("ascii")


def _file(root, rel, what):
    f, why = publication._repo_file(root, rel)
    if f is None:
        raise Refusal("%s: %s" % (what, why))
    return f


def _pin(root, rel, what):
    return {"path": rel, "sha256": sha256_hex(_file(root, rel, what)
                                              .read_bytes())}


def load_plan(path):
    try:
        plan = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise Refusal("plan %s unreadable: %s" % (path, e))
    if not isinstance(plan, dict) or plan.get("schema") != PLAN_SCHEMA:
        raise Refusal("plan schema != %s" % PLAN_SCHEMA)
    if sorted(plan) != sorted(PLAN_KEYS):
        raise Refusal("plan members %s != %s" % (sorted(plan),
                                                 sorted(PLAN_KEYS)))
    if not isinstance(plan["units"], dict) or not plan["units"]:
        raise Refusal("plan.units must name at least one unit")
    for unit, u in plan["units"].items():
        extra = sorted(set(u) - set(UNIT_KEYS)) if isinstance(u, dict) \
            else ["(not an object)"]
        if extra or "pages" not in u:
            raise Refusal("plan.units.%s: members %s (allowed %s; pages "
                          "required)" % (unit, extra, UNIT_KEYS))
    return plan


def batch_overlay(root, plan):
    """The composed hh-site-inputs-overlay/1: the plan's overlay plus its
    retire ids as ``remove``."""
    f = _file(root, plan["overlay"], "plan.overlay")
    ov = json.loads(f.read_text(encoding="utf-8"))
    if ov.get("remove"):
        raise Refusal("plan.overlay already removes ids; name retirements "
                      "only in plan.retire")
    return packets.batch_overlay(ov, plan["retire"])


def landing_order(root, plan):
    """(batches, i): the committed landing batches
    (``packets.landing_batches``) with this plan at position ``i`` — the
    batch whose overlay it names, carrying the plan's own composed overlay
    (a plan variant mints from what it says). A plan whose overlay no
    committed batch names refuses: the row that mints a new batch's plan
    appends it to ``packets.LANDING_PLANS`` first."""
    batches = packets.landing_batches(root)
    at = [n for n, b in enumerate(batches)
          if b[1]["overlay"] == plan["overlay"]]
    if not at:
        raise Refusal("plan.overlay %s is no committed landing batch's "
                      "(packets.LANDING_PLANS: append the batch's plan "
                      "there first)" % plan["overlay"])
    batches[at[0]] = (batches[at[0]][0], plan, batch_overlay(root, plan))
    return batches, at[0]


def batch_state(root, plan, cfg):
    """``packets.LANDED`` when ``cfg`` already is this batch's post-state
    (the state after its landing commit, or any later batch's), else
    ``packets.PRE_LANDING`` — read plan-agnostically over the batches in
    landing order (``packets.landed_count``; R8.37a). A mixed tree, and a
    batch an earlier batch has not landed before, refuse."""
    batches, i = landing_order(root, plan)
    k = packets.landed_count(cfg, [b[2] for b in batches])
    if k < i:
        raise Refusal("inputs overlay: the batch before this one (%s) has "
                      "not landed" % batches[k][0])
    return packets.LANDED if k > i else packets.PRE_LANDING


def post_inputs(root, plan, inputs_path=None):
    """The post-batch named inputs (packets.Input), loaded through the
    generator's own config load with the overlay that takes the config to
    this batch's post-state (``packets.state_config``: none once its
    landing commit has applied it; a later batch's landing undone — so a
    re-mint reproduces its drafts at every later tree)."""
    batches, i = landing_order(root, plan)
    inputs_path = inputs_path or root / INPUTS_REL
    cfg = json.loads(Path(inputs_path).read_text(encoding="utf-8"))
    post = packets.state_config(cfg, [b[2] for b in batches], i + 1)
    _cfg, inputs = packets.load_inputs(
        inputs_path, root, overlay=packets.config_overlay(cfg, post))
    return inputs


def landing_rels(plan):
    """The publication paths a batch's landing commit writes."""
    return {"%s/%s-%s.json" % (publication.PUB_DIR_REL, u,
                               plan["recorded_at"]) for u in plan["units"]}


def prior_records(root, plan, records_now):
    """The records as they stood before this batch: without its own
    landing paths and those of every batch after it in landing order (a
    re-mint after its landing, or a later one, reproduces the bytes)."""
    batches, i = landing_order(root, plan)
    later = set()
    for b in batches[i:]:
        later |= landing_rels(b[1])
    return [r for r in records_now if r[0] not in later]


def _check_dataset(root, ds):
    """(revision, scan rel, card pin) after the batch dataset rules."""
    for k in ("revision", "scan", "card", "scan_refs"):
        if k not in ds:
            raise Refusal("plan.dataset.%s absent" % k)
    rev = ds["revision"]
    scan_f = _file(root, ds["scan"], "plan.dataset.scan")
    scan = json.loads(scan_f.read_bytes())
    errs = records.validate(scan)
    if errs:
        raise Refusal("dataset scan %s fails its codec: %s"
                      % (ds["scan"], errs[0]))
    sds = scan["dataset"]
    if sds.get("revision") != rev:
        raise Refusal("dataset scan %s scans revision %r, the plan pins %r"
                      % (ds["scan"], sds.get("revision"), rev))
    if sds.get("api", {}).get("head_sha") != rev:
        raise Refusal("dataset scan %s read head %r, not the pinned "
                      "revision %r (the drafts pin the head after the last "
                      "dataset act)" % (ds["scan"],
                                        sds.get("api", {}).get("head_sha"),
                                        rev))
    card = _file(root, ds["card"], "plan.dataset.card").read_bytes()
    readme = [f for f in scan.get("files", []) if f.get("path") == "README.md"]
    if not readme or readme[0].get("oid") != git_blob_id(card):
        raise Refusal("card %s is not the README.md of revision %s (git "
                      "blob %s; the scan reads %s)"
                      % (ds["card"], rev[:8], git_blob_id(card)[:12],
                         readme[0].get("oid", "?")[:12] if readme
                         else "no README.md"))
    return rev, ds["scan"], {"path": ds["card"], "sha256": sha256_hex(card)}


def mint(root, plan, inputs_path=None, extra_records=()):
    """{landing rel: draft bytes} for every unit of the plan."""
    root = Path(root)
    rev, scan_rel, card_pin = _check_dataset(root, plan["dataset"])
    inputs = post_inputs(root, plan, inputs_path)
    records_now, errs = publication.load_dir(root)
    # extra_records: (rel, doc) pairs treated as committed (the battery's
    # simulated landing commit)
    records_now = list(records_now) + list(extra_records)
    if errs:
        raise Refusal("committed publication records invalid: %s" % errs[0])
    # the heads before this batch: a landed draft of this plan or a later
    # one is never its predecessor (a re-mint after a landing reproduces
    # the bytes)
    heads = publication.chain_heads(prior_records(root, plan, records_now))
    out = {}
    for unit in sorted(plan["units"]):
        u = plan["units"][unit]
        mine = sorted((i for i in inputs if i.phase == unit),
                      key=lambda i: i.path)
        if not mine:
            raise Refusal("%s: no post-batch input names this unit" % unit)
        head = heads.get(unit)
        want_sup = head[0].rsplit("/", 1)[1] if head else None
        if u.get("supersedes") != want_sup:
            raise Refusal("%s: supersedes %r, but the unit's chain head is "
                          "%r (each record supersedes its head where one "
                          "exists; REQ-LB-318)"
                          % (unit, u.get("supersedes"), want_sup))
        ins = [{"path": i.path, "sha256": i.sha256} for i in mine]
        doc = {
            "schema": publication.SCHEMA,
            "phase": unit,
            "pages": list(u["pages"]),
            "inputs": ins,
            "inputs_digest": publication.record_digest(ins),
            "gate_row": plan["gate_row"],
            "readout": plan["readout"],
            "labels": dict(plan["labels"]),
            "dataset": {"visibility": "public", "revision": rev,
                        "secret_scan_ref": scan_rel,
                        "contamination_scan_ref": scan_rel},
            "dataset_card_ref": dict(card_pin),
            "recorded_at": plan["recorded_at"],
            "scan_refs": [_pin(root, r, "%s scan_refs" % unit)
                          for r in list(u.get("scan_refs", []))
                          + list(plan["dataset"]["scan_refs"])],
        }
        if want_sup:
            doc["supersedes"] = want_sup
        s = u.get("supersession")
        if s is not None:
            sup = {"gate": plan["readout"], "reason": s["reason"],
                   "ticket": plan["ticket"]}
            if "review" in s:
                rv = s["review"]
                _file(root, rv["readout"], "%s supersession.review" % unit)
                sup["review"] = {"readout": rv["readout"],
                                 "record": rv["record"],
                                 "sha256": _pin(root, rv["record"],
                                                "%s review" % unit)["sha256"]}
            if s.get("corrections"):
                sup["corrections"] = [_pin(root, c, "%s corrections" % unit)
                                      for c in s["corrections"]]
            doc["supersession"] = sup
        if not want_sup and s is not None:
            raise Refusal("%s: a supersession block without a head" % unit)
        if want_sup and s is None:
            raise Refusal("%s: supersedes %s without a supersession block "
                          "(reason)" % (unit, want_sup))
        rel = "%s/%s-%s.json" % (publication.PUB_DIR_REL, unit,
                                 plan["recorded_at"])
        refuse_draft(root, rel, doc)
        out[rel] = draft_bytes(doc)
    return out


def _strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from _strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from _strings(v)


class _Lex(object):
    """The claims-trace lexicon leg over one record's text: the trace's
    own method, bound to the committed lexicon (CC1)."""

    def __init__(self, root):
        self.trace = _load_trace()
        self.lex = sentences.load(Path(root)).lexicon
        self.S = sentences
        self.findings = []

    def find(self, leg, where, msg):
        self.findings.append("%s: %s" % (where, msg))

    def hits(self, where, text):
        self.findings = []
        self.trace.Audit.lexicon(self, where, text, True)
        return list(self.findings)


# REQ-LB-327: a record never calls the hf_ value a credential (the claims
# lexicon covers "expos"/"leak" near hf_; this rule covers the rest)
_HF_BANNED = ("credential", "compromis", "secret")


def refuse_draft(root, rel, doc):
    errs = publication.validate(doc, rel, root)
    if errs:
        raise Refusal("%s: %s" % (rel, errs[0]))
    for leg, _ptr, msg in publication.strict_errors(rel, doc, root):
        if leg in DRAFT_LEGS:
            raise Refusal("%s: strict[%s] %s" % (rel, leg, msg))
    lex = _Lex(root)
    for text in _strings(doc):
        if values._HYGIENE_RE.search(text):
            raise Refusal("%s: a home-directory path in %r" % (rel, text[:80]))
        if "hf_" in text:
            low = text.lower()
            bad = [w for w in _HF_BANNED if w in low]
            if bad:
                raise Refusal("%s: REQ-LB-327 — an hf_ mention says %r"
                              % (rel, bad[0]))
        found = lex.hits(rel, text)
        if found:
            raise Refusal("%s: lexicon — %s" % (rel, found[0]))


def table(drafts):
    return ["| `%s` | `%s` | %d |" % (rel, sha256_hex(b), len(b))
            for rel, b in sorted(drafts.items())]


def write(drafts, out_dir):
    out_dir = Path(out_dir)
    if out_dir.resolve() == (ROOT / publication.PUB_DIR_REL).resolve():
        raise Refusal("drafts never go to %s before the gate (ADR-0478)"
                      % publication.PUB_DIR_REL)
    for rel, b in sorted(drafts.items()):
        f = out_dir / Path(rel).name
        if f.exists() and f.read_bytes() != b:
            raise Refusal("draft %s exists with different bytes (write-once)"
                          % f)
    out_dir.mkdir(parents=True, exist_ok=True)
    for rel, b in sorted(drafts.items()):
        (out_dir / Path(rel).name).write_bytes(b)


def check(drafts, out_dir):
    """Drift lines between the re-minted drafts and DIR (empty: equal)."""
    out_dir = Path(out_dir)
    want = {Path(rel).name: b for rel, b in drafts.items()}
    have = {f.name for f in out_dir.glob("*.json")} if out_dir.is_dir() \
        else set()
    out = ["%s: absent" % n for n in sorted(set(want) - have)]
    out += ["%s: not minted by the plan" % n for n in sorted(have - set(want))]
    out += ["%s: bytes differ" % n for n in sorted(set(want) & have)
            if (out_dir / n).read_bytes() != want[n]]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("plan")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--write", metavar="DIR")
    g.add_argument("--check", metavar="DIR")
    args = ap.parse_args(argv)
    try:
        plan = load_plan(args.plan)
        drafts = mint(ROOT, plan)
        if args.check:
            drift = check(drafts, args.check)
            for d in drift:
                print("mint-publication: DRIFT — %s" % d, file=sys.stderr)
            if drift:
                return 1
            print("mint-publication: OK — %d draft(s) in %s equal the plan's "
                  "mint" % (len(drafts), args.check))
            return 0
        if args.write:
            write(drafts, args.write)
        for line in table(drafts):
            print(line)
        return 0
    except Refusal as e:
        print("mint-publication: refused — %s" % e, file=sys.stderr)
        return 2
    except (KeyError, TypeError, ValueError, AttributeError) as e:
        print("mint-publication: refused — malformed plan, overlay or "
              "record: %s %s" % (type(e).__name__, e), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
