"""sitekeys — the F19 site-data key shape and the text-span provenance
helpers (R8.8; design note 49 F19, REQ-LB-338 contributor, REQ-LB-019).

One module (CC1; split review SR-04): R8.9, R8.10, R8.11, R8.13, R8.14
and R8.17 import these and never re-implement them.

**Key shape.** Every site-data leaf a template or chart reads is one of:

* a *value* object — ``{src, unit, v?, lo?, hi?, interval?, n?, label?}``
  (``values.value``);
* a *text* object — ``{src, text, label?}`` (``values.text``);
* an *absent* — ``{state, reason?, awaits?, gate?, variant?}``
  (``values.absent``) or a packet's own typed marker
  ``{absent_state, …members}`` carried verbatim;
* a *derived* object — ``{derived: "D-n", inputs: [src…], value}``, a
  registered derivation's output naming the sources it consumed.

``src`` is ``{path, ptr, sha256}``. :func:`read_key` is the accessor a
renderer uses: it resolves a JSON pointer into a site-data body and
refuses anything outside the shape. :data:`STRUCTURAL` declares the few
generator-metadata scalars a file may carry beside its keys (ids, flags,
constant label lists); :func:`shape_errors` walks a whole body, so a new
undeclared key outside the shape fails its unit test.

**Text-span provenance.** A rendered ``data-src`` element displays its
site-data object either verbatim (a text object byte-for-byte; a value
object at its unit's D-1/D-2 display) or through one *registered
presentation transform* named by ``data-fmt``. :data:`PRESENTATIONS` is
that closed registry; :func:`expected_display` is what the provenance
leg compares.
"""
import re

from . import derive
from .values import Refusal

VALUE_KEYS = frozenset({"src", "unit", "v", "lo", "hi", "interval", "n",
                        "label"})
TEXT_KEYS = frozenset({"src", "text", "label"})
ABSENT_KEYS = frozenset({"state", "reason", "awaits", "gate", "variant"})
SRC_KEYS = frozenset({"path", "ptr", "sha256"})
_SHA = re.compile(r"^[0-9a-f]{64}$")

# Generator-metadata scalars a site-data body may carry beside its keys —
# ids, flags and constant label lists, never packet values. Patterns are
# JSON pointers with ``*`` for any list index or object key.
STRUCTURAL = {
    "changelog.json": ("/generator_version", "/note"),
    "claims.json": ("/bounds/*/i", "/dont_claim/*", "/labels/always/*",
                    "/labels/card_state", "/labels/evidence_class",
                    "/labels/results/*"),
    "manifest.json": ("/inputs_digest", "/packet_count",
                      "/packet_set/*/*", "/phases/*", "/site_files/*"),
    "method.json": ("/sections/*/name", "/sections/*/phase",
                    "/sections/*/values/arms/*/arm",
                    "/sections/*/values/p2_completion/*/arm"),
    "phase1.json": ("/bounds/*/i", "/record/path", "/record/sha256",
                    "/record/title", "/tasks/*/hh_a/note",
                    "/tasks/*/trial/slug"),
    "phase3.json": ("/baseline_label/kind", "/fixture"),
    "phase4.json": ("/baseline_label/kind", "/fixture", "/harnesses/*/id"),
    "pilot.json": ("/arms/*/arm",),
    "spend.json": ("/entries/*/name", "/notes/*"),
    "tfp.json": ("/fixture", "/harnesses/*/id", "/rows/*/id",
                 "/verbatim_structure", "/withheld"),
    "trials-fp.json": ("/verbatim_structure", "/withheld"),
}


# Whole objects declared outside the four kinds — pre-F19 shapes kept
# until their owning row reshapes them (R8.17 audits): a D-8 duration
# display ``{src, v, formatted}``.
DECLARED_OBJECTS = {"phase1.json": ("/costs/repairs_wall",)}


def _src_ok(src):
    return isinstance(src, dict) and set(src) == SRC_KEYS \
        and all(isinstance(src[k], str) for k in SRC_KEYS) \
        and src["ptr"].startswith("/") and bool(_SHA.match(src["sha256"]))


def kind_of(o):
    """'value' | 'text' | 'absent' | 'derived' | None (outside the shape
    — or a container)."""
    if not isinstance(o, dict):
        return None
    if "derived" in o:
        # a registered derivation's output: ``value`` (or D-6's
        # ``ratio``), optionally labelled
        ok = {"derived", "inputs"} <= set(o) \
            <= {"derived", "inputs", "value", "ratio", "label"} \
            and ("value" in o or "ratio" in o) \
            and isinstance(o["derived"], str) \
            and o["derived"].startswith("D-") \
            and isinstance(o["inputs"], list) \
            and all(_src_ok(s) for s in o["inputs"])
        return "derived" if ok else None
    if "absent_state" in o:
        return "absent" if isinstance(o["absent_state"], str) else None
    if isinstance(o.get("state"), str) and set(o) <= ABSENT_KEYS:
        # values.absent's four states or a packet's own
        # typed state (e.g. ``unavailable``) copied verbatim: any
        # non-empty state token
        return "absent" if o["state"] else None
    if "text" in o:
        return "text" if set(o) <= TEXT_KEYS and _src_ok(o.get("src")) \
            and isinstance(o["text"], str) else None
    if "unit" in o:
        nums = all(isinstance(o[k], (int, float))
                   and not isinstance(o[k], bool)
                   for k in ("v", "lo", "hi") if k in o) \
            if o.get("unit") != "flag" else isinstance(o.get("v"), bool)
        return "value" if set(o) <= VALUE_KEYS and _src_ok(o.get("src")) \
            and isinstance(o["unit"], str) and nums else None
    return None


def _match(pattern, ptr):
    a, b = pattern.split("/"), ptr.split("/")
    return len(a) == len(b) and all(x in ("*", y) for x, y in zip(a, b))


def shape_errors(name, body):
    """Every leaf of a site-data ``body`` (file ``name``) is a key in the
    shape or a declared structural scalar; returns the violations."""
    errs = []
    allow = STRUCTURAL.get(name, ())

    declared = DECLARED_OBJECTS.get(name, ())

    def walk(o, ptr):
        if kind_of(o) or ptr in declared:
            return
        if isinstance(o, dict):
            if not o:
                errs.append("%s#%s: empty object" % (name, ptr or "/"))
            if "src" in o or "derived" in o:
                errs.append("%s#%s: malformed key object %s"
                            % (name, ptr or "/", sorted(o)))
                return
            for k, v in o.items():
                walk(v, "%s/%s" % (ptr, k))
        elif isinstance(o, list):
            for v in o:
                walk(v, "%s/*" % ptr)
        elif o is None or not any(_match(p, ptr) for p in allow):
            errs.append("%s#%s: %r outside the key shape"
                        % (name, ptr or "/", o))
    walk(body, "")
    return errs


class KeyAbsent(Refusal):
    """The pointer names no member — the one refusal a renderer may turn
    into a typed ``not_computed``; a key outside the shape is a plain
    Refusal and must propagate (honest refusal)."""


def read_key(body, ptr):
    """The renderer's accessor: the site-data key at JSON pointer ``ptr``
    of ``body``; :class:`KeyAbsent` when no member is there, a Refusal
    unless it is a value/text/absent/derived object."""
    node = body
    for tok in [t for t in ptr.split("/") if t]:
        if isinstance(node, list) and tok.isdigit() and int(tok) < len(node):
            node = node[int(tok)]
        elif isinstance(node, dict) and tok in node:
            node = node[tok]
        else:
            raise KeyAbsent("site-data key %s absent" % ptr)
    if kind_of(node) is None:
        raise Refusal("site-data key %s is outside the F19 shape" % ptr)
    return node


# ── text-span provenance: the registered presentation transforms ──────
def prob_str(o):
    """ppm → a 0–1 probability at the packet's own precision (50000 →
    '0.05', 45455 → '0.045455', 1000000 → '1') — p-values and α."""
    ppm = o["v"]
    if ppm % 1000000 == 0:
        return str(ppm // 1000000)
    return ("%.6f" % (ppm / 1000000.0)).rstrip("0").rstrip(".")


def label_text(o):
    """A glyph (a grid pip) that shows its site-data text as its
    ``aria-label``/``title`` — the provenance leg compares the label."""
    return o["text"]


def _plain(kind, d):  # R8.13 (REQ-LB-221): D-2 plain forms at d decimals
    f = derive.DERIVATIONS["D-2"]
    if kind in ("rng", "rngpts"):
        return lambda o: f["rng"](o["lo"], o["hi"], d,
                                  "pct" if kind == "rng" else "pts")
    return lambda o: f[kind](o["v"], d)


# The closed registry (REQ-LB-019). ``LABEL_PRESENTATIONS`` are shown in
# the element's aria-label rather than its inner text. R8.13: the chart
# kit's D-2 forms at d = 0, 1, ``usd`` and the D-13 ``token`` head.
PRESENTATIONS = {"probability": prob_str, "label": label_text,
                 "usd": lambda o: derive.DERIVATIONS["D-2"]["usd"](o["v"]),
                 "token": lambda o: derive.DERIVATIONS["D-13"]["token_head"](
                     o["text"]) or o["text"]}
for _k in ("pct", "pts", "rng", "rngpts"):
    for _d in (0, 1):
        PRESENTATIONS["%s@%d" % (_k, _d)] = _plain(_k, _d)
LABEL_PRESENTATIONS = frozenset({"label"})


def expected_display(o, fmt, fmt_value):
    """What a ``data-src`` element must display for site-data object
    ``o``: a registered transform's output when ``data-fmt`` names one,
    else the text verbatim, else ``fmt_value(o)`` (D-1/D-2). Raises
    Refusal for an unregistered ``data-fmt``."""
    if fmt:
        if fmt not in PRESENTATIONS:
            raise Refusal("unregistered presentation transform %r" % fmt)
        return PRESENTATIONS[fmt](o)
    if "text" in o:
        return o["text"]
    return fmt_value(o)
