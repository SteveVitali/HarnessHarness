"""packets — named inputs (REQ-XF-119), schema check, pointer resolution.

Inputs are named in ``scripts/site/config/inputs.json``: each entry gives
``{id, path, schema, phase}`` — never discovered by glob. An unknown or
mismatched schema, a missing input and a Python-produced record that
fails its ``records.py`` codec (REQ-LB-305) each exit 2 through
``values.Refusal``.

The record input is a Markdown file whose bounds block is marked
``<!-- bounds:begin -->…<!-- bounds:end -->``; it is declared in
inputs.json with ``format: "markdown-bounds"`` and the schema token
``hh-p1-bounds-record/1`` — REQ-XF-119 names inputs by (path, schema,
phase); the record's schema is the block contract, not JSON.

Pointers are RFC-6901 JSON pointers into the packet
(``/counts/n_pairs``); into a markdown-bounds input a pointer
``/bounds/<i>`` resolves to the i-th (1-based) bounds statement text.
"""
import hashlib
import json
import re
from pathlib import Path

from . import records
from .values import Refusal, check_hygiene

BOUNDS_BEGIN = "<!-- bounds:begin -->"
BOUNDS_END = "<!-- bounds:end -->"
BOUND_ITEM_RE = re.compile(r"^\s*\d+\.\s+(.*\S)\s*$", re.M)
MD_BOUNDS_FORMAT = "markdown-bounds"

# The seal (X-07): these schemas carry real experimental outcome data —
# no first-pass outcome reaches a page before its results row and gate
# (REQ-XH-121). An input of a gated schema is admitted only as:
#   (a) a declared presentation fixture — ``fixture: true`` in the
#       inputs.json entry AND the packet document (the pre-freeze
#       render path), or
#   (b) a frozen first-pass record — ``frozen: true`` in the entry AND
#       doc["freeze"]["state"] == "frozen", minted by the freeze emitter
#       under the operator's flagged-review dispositions (R6.49).
# Anything else is refused at load (exit 2).
FIXTURE_GATED_SCHEMAS = frozenset({
    "hh-comparative-results/1", "hh-pilot-measure/1",
    "comparative-quote/1", "hh-fp-l2/1", "hh-fp-l3/1",
    "hh-gap-dx-results/1"})


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


class Input(object):
    """One named input: declared metadata + loaded content."""

    def __init__(self, entry, repo_root):
        self.repo_root = Path(repo_root)
        self.id = entry["id"]
        self.path = entry["path"]
        self.schema = entry["schema"]
        self.phase = entry["phase"]
        self.format = entry.get("format", "json")
        # the declared admission flags (X-07) — the renderer gates the
        # public phase-2 pages on a *frozen* p2-fp (REQ-LB-001)
        self.fixture = entry.get("fixture") is True
        self.frozen = entry.get("frozen") is True
        f = self.repo_root / self.path
        if not f.is_file():
            raise Refusal("input %r missing: %s" % (self.id, self.path))
        self.raw = f.read_bytes()
        self.sha256 = sha256_bytes(self.raw)
        if self.format == MD_BOUNDS_FORMAT:
            self.doc = self._load_bounds()
        else:
            try:
                self.doc = json.loads(self.raw.decode("utf-8"))
            except Exception as e:  # noqa: BLE001
                raise Refusal("input %r is not JSON: %s" % (self.id, e))
            declared = self.doc.get("schema") or self.doc.get("version")
            if declared != self.schema:
                raise Refusal(
                    "input %r schema mismatch: declared %r, packet "
                    "carries %r" % (self.id, self.schema, declared))
            # REQ-LB-305: a Python-produced record is validated by its one
            # codec (records.py) at load — a malformed record refuses.
            if self.schema in records.SCHEMAS:
                records.check(self.doc, "input %r" % self.id)
        if self.schema in FIXTURE_GATED_SCHEMAS:
            fixture_ok = (entry.get("fixture") is True and  # REQ-LB-308: frozen only
                          self.doc.get("fixture") is True and self.schema != "hh-gap-dx-results/1")
            frozen_ok = (entry.get("frozen") is True and
                         isinstance(self.doc.get("freeze"), dict) and
                         self.doc["freeze"].get("state") == "frozen")
            if not (fixture_ok or frozen_ok):
                raise Refusal(
                    "input %r: %s is sealed — admitted only as a declared "
                    "presentation fixture (fixture:true in the inputs.json "
                    "entry AND the document) or a frozen first-pass record "
                    "(frozen:true in the entry AND freeze.state == "
                    "'frozen' in the document — X-07)"
                    % (self.id, self.schema))
        if entry.get("page") is not None:
            self.page = entry["page"]

    def _load_bounds(self):
        text = self.raw.decode("utf-8")
        parts = text.split(BOUNDS_BEGIN)
        if len(parts) != 2 or BOUNDS_END not in parts[1]:
            raise Refusal("input %r: bounds block markers not found"
                          % self.id)
        block = parts[1].split(BOUNDS_END)[0]
        items = [m.group(1) for m in BOUND_ITEM_RE.finditer(block)]
        if not items:
            raise Refusal("input %r: bounds block holds no statements"
                          % self.id)
        return {"bounds": items, "block": block.strip()}

    def resolve(self, ptr):
        """Resolve a JSON pointer into this input. Raises Refusal on a
        missing member — a view shows 'not computed', never a gap."""
        node = self.doc
        if ptr in ("", "/"):
            return node
        if not ptr.startswith("/"):
            raise Refusal("pointer %r is not a JSON pointer" % ptr)
        for tok in ptr.lstrip("/").split("/"):
            tok = tok.replace("~1", "/").replace("~0", "~")
            if self.format == MD_BOUNDS_FORMAT and tok == "bounds":
                node = self.doc["bounds"]
                continue
            if isinstance(node, list):
                try:
                    node = node[int(tok)]
                except (ValueError, IndexError):
                    raise Refusal("pointer %r misses at %r" % (ptr, tok))
            elif isinstance(node, dict):
                if tok not in node:
                    raise Refusal("pointer %r misses at %r" % (ptr, tok))
                node = node[tok]
            else:
                raise Refusal("pointer %r descends past leaf %r"
                              % (ptr, tok))
        return node


OVERLAY_SCHEMA = "hh-site-inputs-overlay/1"


def apply_overlay(cfg, overlay):
    """REQ-LB-320 (R8.9; note 49 F1): an internal-only preview of an
    input-set change — ``{"schema": "hh-site-inputs-overlay/1", "add":
    [entries], "replace": [entries], "remove": [ids]}`` over the
    committed ``hh-site-inputs/1`` config. Never writes the config; an
    unknown member, an ``add`` of an existing id, or a ``replace`` /
    ``remove`` of an unknown id refuses."""
    if not isinstance(overlay, dict) or \
            overlay.get("schema") != OVERLAY_SCHEMA:
        raise Refusal("inputs overlay schema %r != %s"
                      % (overlay.get("schema") if isinstance(overlay, dict)
                         else None, OVERLAY_SCHEMA))
    extra = sorted(k for k in overlay
                   if k not in ("schema", "add", "replace", "remove"))
    if extra:
        raise Refusal("inputs overlay: unknown member(s) %s" % extra)
    entries = [dict(e) for e in cfg["inputs"]]
    ids = [e["id"] for e in entries]
    for rid in overlay.get("remove", ()):
        if rid not in ids:
            raise Refusal("inputs overlay: remove of unknown id %r" % rid)
    entries = [e for e in entries if e["id"] not in
               set(overlay.get("remove", ()))]
    by_id = {e["id"]: n for n, e in enumerate(entries)}
    for e in overlay.get("replace", ()):
        if not isinstance(e, dict) or e.get("id") not in by_id:
            raise Refusal("inputs overlay: replace of unknown id %r"
                          % (e.get("id") if isinstance(e, dict) else e))
        entries[by_id[e["id"]]] = dict(e)
    for e in overlay.get("add", ()):
        if not isinstance(e, dict) or e.get("id") in by_id:
            raise Refusal("inputs overlay: add of an existing id %r"
                          % (e.get("id") if isinstance(e, dict) else e))
        entries.append(dict(e))
    return dict(cfg, inputs=entries)


LANDED, PRE_LANDING = "landed", "pre-landing"


def _overlay_split(cfg, overlay):
    """(applied, pending, conflicting) entries of ``overlay`` against
    ``cfg`` — the reading ``overlay_state`` and ``landed_count`` share."""
    have = {e.get("id"): e for e in cfg.get("inputs", [])}
    done, todo, bad = [], [], []
    for e in overlay.get("add", ()):
        rid = e.get("id")
        (done if have.get(rid) == e else
         todo if rid not in have else bad).append("add %r" % rid)
    for e in overlay.get("replace", ()):
        rid = e.get("id")
        (done if have.get(rid) == e else
         todo if rid in have else bad).append("replace %r" % rid)
    for rid in overlay.get("remove", ()):
        (todo if rid in have else done).append("remove %r" % rid)
    return done, todo, bad


def overlay_state(cfg, overlay):
    """The one landing-state predicate (R8.22b, ADR-0481; CC1): where the
    committed ``hh-site-inputs/1`` config stands against an
    ``hh-site-inputs-overlay/1`` batch. ``LANDED`` when every ``add`` and
    ``replace`` entry is present as given and every ``remove`` id is gone
    (the state after the landing commit); ``PRE_LANDING`` when the overlay
    would still apply in full (no ``add`` id present, every ``replace``
    and ``remove`` id present, no entry already applied). A tree that is
    neither — part of the batch applied — refuses: it is never guessed
    (honest refusal). Reads the config only; pins no living value."""
    done, todo, bad = _overlay_split(cfg, overlay)
    if bad or (done and todo):
        raise Refusal("inputs overlay: a mixed tree — neither landed nor "
                      "pre-landing (applied: %s; pending: %s; conflicting: "
                      "%s)" % (done or "none", todo or "none", bad or "none"))
    return PRE_LANDING if todo else LANDED


# The committed launch batches in landing order (R8.37a; DEFERRALS
# DF-R8.22b-1): one mint plan per batch. The row that mints a new batch's
# plan appends it here (as R8.22a, R8.37 and R9.18 minted theirs), never a
# landing commit; ``landing_batches`` refuses an order its plans'
# ``recorded_at`` dates do not strictly increase along.
LANDING_PLANS = (
    "docs/build/reports/lp1/2026-12-07-lp1-mint-plan-r8.22a-ds5.json",
    "docs/build/reports/lp2/2026-12-22-lp2-mint-plan.json",
    "docs/build/reports/round9/2026-12-30-r9-mint-plan.json",
)
INPUTS_REL = "scripts/site/config/inputs.json"


def batch_overlay(overlay, retire):
    """A mint plan's composed overlay: its overlay document plus its
    ``retire`` ids as ``remove`` (one composition: mint-publication, the
    landing rehearsal and the batteries)."""
    out = dict(overlay)
    if retire:
        out["remove"] = list(retire)
    return out


def landing_batches(repo_root, plan_rels=LANDING_PLANS):
    """``[(plan_rel, plan, composed overlay)]`` for the committed batches
    in landing order. Refuses a plan or overlay that is unreadable, an
    overlay two plans name, and an order along which the plans'
    ``recorded_at`` does not strictly increase (an ambiguous order)."""
    root = Path(repo_root)
    out, seen = [], set()
    for rel in plan_rels:
        try:
            plan = json.loads((root / rel).read_text(encoding="utf-8"))
            ov = json.loads((root / plan["overlay"]).read_text(
                encoding="utf-8"))
        except (OSError, ValueError, KeyError, TypeError) as e:
            raise Refusal("landing batch %s unreadable: %s" % (rel, e))
        if plan["overlay"] in seen:
            raise Refusal("landing batches: overlay %s named twice"
                          % plan["overlay"])
        seen.add(plan["overlay"])
        if out and not str(out[-1][1].get("recorded_at")) < \
                str(plan.get("recorded_at")):
            raise Refusal("landing batches: %s (recorded_at %r) does not "
                          "follow %s (%r) — an ambiguous landing order"
                          % (rel, plan.get("recorded_at"), out[-1][0],
                             out[-1][1].get("recorded_at")))
        out.append((rel, plan, batch_overlay(ov, plan.get("retire"))))
    return out


def compose_overlays(overlays):
    """The cumulative overlay of batches landed in order: a later batch's
    ``replace`` (or ``add``) of an id an earlier batch added supersedes
    that entry — it is the entry the tree then holds, not a missing one;
    a later ``remove`` drops it."""
    adds, repl, rem = {}, {}, []
    for ov in overlays:
        for rid in ov.get("remove", ()):
            if rid in adds:
                del adds[rid]
            else:
                repl.pop(rid, None)
                rem.append(rid)
        for e in ov.get("replace", ()):
            (adds if e.get("id") in adds else repl)[e.get("id")] = e
        for e in ov.get("add", ()):
            adds[e.get("id")] = e
    return {"schema": OVERLAY_SCHEMA, "add": list(adds.values()),
            "replace": list(repl.values()), "remove": rem}


def landed_count(cfg, overlays):
    """How many of the batches (their composed overlays, in landing
    order) the config has landed — the plan-agnostic reading (R8.37a): k
    when the first k batches, composed, read ``LANDED`` and batch k + 1
    would still apply in full. A tree no k fits (a batch part-applied, or
    one landed out of order) refuses; it is never guessed."""
    fits = []
    for k, _b in enumerate([None, *overlays]):  # k = 0 … len(overlays)
        if k:
            done, todo, bad = _overlay_split(cfg, compose_overlays(
                overlays[:k]))
            if bad or todo:
                continue
        if k < len(overlays):
            done, todo, bad = _overlay_split(cfg, overlays[k])
            if bad or done or not todo:
                continue
        fits.append(k)
    if len(fits) != 1:
        raise Refusal("inputs overlay: a mixed tree — the committed config "
                      "is not the post-state of any prefix of the %d landing "
                      "batch(es) (fits: %s)" % (len(overlays), fits or "none"))
    return fits[0]


def _reverse(ov, prior):
    """The overlay that undoes batch ``ov`` given ``prior``, the composed
    overlay of the batches before it: its adds removed, each replaced or
    removed entry restored to the entry an earlier batch gave it. An entry
    no earlier batch names is not reconstructable from the committed plans
    and refuses."""
    known = {e.get("id"): e for e in [*prior.get("add", ()),
                                      *prior.get("replace", ())]}

    def was(rid):
        if rid not in known:
            raise Refusal("inputs overlay: %r before this batch is not "
                          "reconstructable from the committed plans" % rid)
        return known[rid]
    return {"schema": OVERLAY_SCHEMA,
            "remove": [e.get("id") for e in ov.get("add", ())],
            "replace": [was(e.get("id")) for e in ov.get("replace", ())],
            "add": [was(rid) for rid in ov.get("remove", ())]}


def state_config(cfg, overlays, j):
    """The config with exactly the first ``j`` batches landed, derived from
    ``cfg`` and the batches' committed overlays (forward: each pending
    batch applied; back: each later batch undone) — never from git
    history, so a shallow clone derives it too."""
    k = landed_count(cfg, overlays)
    if not 0 <= j <= len(overlays):
        raise Refusal("landing state %d outside 0..%d" % (j, len(overlays)))
    for m in range(k, j):
        cfg = apply_overlay(cfg, overlays[m])
    for m in reversed(range(j, k)):
        cfg = apply_overlay(cfg, _reverse(overlays[m],
                                          compose_overlays(overlays[:m])))
    return cfg


def config_overlay(cfg_from, cfg_to):
    """The ``hh-site-inputs-overlay/1`` that takes ``cfg_from`` to
    ``cfg_to`` (None when their entries already agree) — the form the
    generator's preview load takes (``load_inputs(overlay=…)``,
    ``build.py --inputs-overlay``)."""
    a = {e["id"]: e for e in cfg_from["inputs"]}
    b = {e["id"]: e for e in cfg_to["inputs"]}
    ov = {"schema": OVERLAY_SCHEMA,
          "remove": [i for i in a if i not in b],
          "replace": [b[i] for i in a if i in b and a[i] != b[i]],
          "add": [b[i] for i in b if i not in a]}
    return ov if (ov["remove"] or ov["replace"] or ov["add"]) else None


def plan_index(batches, plan_rel):
    rels = [b[0] for b in batches]
    if plan_rel not in rels:
        raise Refusal("plan %s is not a committed landing batch (%s)"
                      % (plan_rel, ", ".join(rels)))
    return rels.index(plan_rel)


def committed_config(repo_root):
    return json.loads((Path(repo_root) / INPUTS_REL).read_text(
        encoding="utf-8"))


def plan_state(repo_root, plan_rel, plan_rels=LANDING_PLANS):
    """``LANDED`` or ``PRE_LANDING`` for a committed batch, read
    plan-agnostically over every committed batch in landing order (R8.37a:
    a later batch's replace of this batch's entry does not make this one
    read mixed). Refuses a mixed tree, and a batch an earlier batch has
    not landed before."""
    batches = landing_batches(repo_root, plan_rels)
    i = plan_index(batches, plan_rel)
    k = landed_count(committed_config(repo_root), [b[2] for b in batches])
    if k < i:
        raise Refusal("plan %s: the batch before it (%s) has not landed"
                      % (plan_rel, batches[k][0]))
    return LANDED if k > i else PRE_LANDING


def plan_config(repo_root, plan_rel, post=True, plan_rels=LANDING_PLANS):
    """The committed config as it stands at a committed batch's post-state
    (``post``) or pre-state, derived by ``state_config`` — what a battery
    reads to check one batch's state at every tree in the landing order."""
    batches = landing_batches(repo_root, plan_rels)
    plan_index(batches, plan_rel)
    # the landing count at the batch's pre-state is its index; at its
    # post-state, one more (enumerate's start, not arithmetic: REQ-LB-237)
    j = [n for n, b in enumerate(batches, 1 if post else 0)
         if b[0] == plan_rel][0]
    return state_config(committed_config(repo_root),
                        [b[2] for b in batches], j)


def load_inputs(inputs_path, repo_root, overlay=None):
    """Load config/inputs.json and every named input. Never globs.
    ``overlay`` (an ``hh-site-inputs-overlay/1`` document) previews an
    input-set change in memory (REQ-LB-320)."""
    cfg_file = Path(inputs_path)
    if not cfg_file.is_file():
        raise Refusal("inputs.json missing: %s" % inputs_path)
    cfg = json.loads(cfg_file.read_text())
    if overlay is not None:
        cfg = apply_overlay(cfg, overlay)
    if cfg.get("schema") != "hh-site-inputs/1":
        raise Refusal("inputs.json schema %r != hh-site-inputs/1"
                      % cfg.get("schema"))
    inputs = []
    seen = set()
    for entry in cfg["inputs"]:
        for key in ("id", "path", "schema", "phase"):
            if key not in entry:
                raise Refusal("input entry lacks %r: %r" % (key, entry))
        if "*" in entry["path"] or "?" in entry["path"]:
            raise Refusal("input %r path is a glob" % entry["id"])
        if entry["id"] in seen:
            raise Refusal("duplicate input id %r" % entry["id"])
        seen.add(entry["id"])
        inputs.append(Input(entry, repo_root))
    return cfg, inputs


def inputs_digest(inputs):
    """The packet-set digest (AC-13): sha256 over the canonical list of
    {path, schema, sha256} — recomputable from inputs.json + the packet
    files, nothing else."""
    rows = [{"path": i.path, "schema": i.schema, "sha256": i.sha256}
            for i in inputs]
    return "sha256:" + hashlib.sha256(
        json.dumps(rows, sort_keys=True,
                   separators=(",", ":")).encode()).hexdigest()


def input_rows(inputs):
    """The envelope member: named inputs consumed by one site-data file."""
    return [{"id": i.id, "path": i.path, "schema": i.schema,
             "sha256": i.sha256} for i in inputs]


def field(inp, ptr):
    """Copy one field with provenance: returns (raw, src_ref). Hygiene is
    enforced on copied strings by the caller-side builders."""
    from .values import src_ref
    raw = inp.resolve(ptr)
    if isinstance(raw, str):
        check_hygiene(raw, "%s#%s" % (inp.path, ptr))
    return raw, src_ref(inp.path, inp.sha256, ptr)
