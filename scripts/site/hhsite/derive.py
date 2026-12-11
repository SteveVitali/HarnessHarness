"""derive — the closed derivation registry D-1…D-13 (REQ-XF-118; R8.10
adds D-9 and the text transforms D-10…D-13 — ADR-0463, F-06).

The generator implements no statistic. The only transforms a packet value
may take on the way to a page are the registered derivations below, each
unit-tested. A view whose estimator is absent from its packet shows
"not computed (<reason>)" — never a gap, never a fabricated number.

The code audit (``audit_source``) scans the generator modules' AST for
arithmetic or aggregating calls outside the registry (AC-9.3-2): every
numeric transform must be a registered derivation; layout/markup math
lives only in the recorded allowlist (drawing coordinates, PNG packing,
colour math).
"""
import ast
import math
from pathlib import Path


# ── D-1 unit conversion ───────────────────────────────────────────────
def _usd_str(micros):
    """D-1: integer micro-USD → "$i.ff" display (whole cents — the
    packets' cost precision is integer micro-units, so $0.00 is exact)."""
    sign = "-" if micros < 0 else ""
    m = abs(micros)
    return "%s$%d.%02d" % (sign, m // 1000000, (m % 1000000) // 10000)


def _ppm_to_percent(ppm):
    """D-1: integer ppm → percent float for plotting (display precision
    is governed by D-2; the chart itself never rounds statistics)."""
    return ppm / 10000.0


def _to_micros(dollars):
    """D-1: a packet dollar field → integer micro-USD. A non-integral
    micro value refuses (never silently rounded; the tolerance covers
    float representation error only)."""
    micros = round(dollars * 1000000)
    if abs(dollars * 1000000 - micros) > 1e-9:
        raise ValueError("not integral in micro-USD")
    return micros


# ── D-2 rounding by the precision rule (REQ-XF-021) ───────────────────
def _decimals(half_width_units, packet_digits):
    """D-2 helper: fewest coarser display — the last displayed digit is
    never finer than about one-tenth of the interval half-width, nor
    more digits than the packet holds. half_width None/<=0 → packet
    precision."""
    if packet_digits < 0:
        packet_digits = 0
    if not half_width_units or half_width_units <= 0:
        return packet_digits
    d = math.floor(math.log10(10.0 / half_width_units))
    return min(packet_digits, max(0, d))


def _fmt(v, half_width, unit, packet_digits=None):
    """D-2: format an integer-unit value at the precision rule.
    unit 'ppm' → percent display (cap 4 places — 1 ppm = 10⁻⁴ %);
    'micros_usd' → USD display (cap 6 — 1 µ$ = 10⁻⁶ $); any other unit
    displays the integer at the packet's own precision (cap 0)."""
    if unit == "ppm":
        cap = 4 if packet_digits is None else min(packet_digits, 4)
        d = _decimals((half_width or 0) / 10000.0, cap)
        return "%.*f%%" % (d, v / 10000.0)
    if unit == "micros_usd":
        cap = 2 if packet_digits is None else min(packet_digits, 6)
        d = _decimals(half_width or 0, cap)
        m = abs(v)
        frac = ("%06d" % (m % 1000000))[:d]
        return "%s$%d%s" % ("-" if v < 0 else "", m // 1000000,
                           ("." + frac) if frac else "")
    return str(v)


# ── D-3 ordering — never rank ─────────────────────────────────────────
def _order(rows, key, reverse=False):
    """D-3: ordered copies by a displayed value or by name; ordering never
    implies rank (no ordinal is emitted anywhere)."""
    return sorted(rows, key=lambda r: r[key], reverse=reverse)


# ── D-4 disposition counts within one packet ──────────────────────────
def _disposition_counts(records, key):
    """D-4: count records by their disposition field — a fold over one
    packet's rows, never an estimator."""
    counts = {}
    for r in records:
        k = r.get(key, "missing") if isinstance(r, dict) else "missing"
        counts[k] = counts.get(k, 0) + 1
    return counts


# ── D-5 Pareto membership over complete entries (descriptive) ─────────
def _pareto_members(entries, cost_key, value_key):
    """D-5: ids of Pareto-optimal entries among COMPLETE entries only
    (both fields integers); cost minimized, value maximized. Labelled
    descriptive by the caller; incomplete entries never join."""
    complete = [e for e in entries
                if isinstance(e.get(cost_key), int)
                and isinstance(e.get(value_key), int)]
    members = []
    for e in complete:
        dominated = any(
            (o[cost_key] <= e[cost_key] and o[value_key] >= e[value_key]
             and (o[cost_key] < e[cost_key] or o[value_key] > e[value_key]))
            for o in complete if o is not e)
        if not dominated:
            members.append(e.get("id"))
    return members


# ── D-6 ratio of two displayed point values (descriptive, no interval) ─
def _ratio(num, den):
    """D-6: ratio of two displayed point values at fixed 2-decimal
    display, labelled descriptive, carrying no interval. den 0 → the
    typed 'undefined' string."""
    if den == 0:
        return "undefined"
    return "%.2f" % (num / den)


# ── D-7 set membership read from packet flags ─────────────────────────
def _member(flags, name):
    """D-7: membership of name in a packet flag list — a read, never a
    computation."""
    return name in (flags or [])


# ── D-8 duration and timestamp formatting ─────────────────────────────
def _fmt_time(v, kind="duration_ms"):
    """D-8: 'duration_ms' → 'h:mm:ss'/'m:ss' text; 'verbatim' → a packet
    date/timestamp string displayed unchanged (never re-timed)."""
    if kind == "verbatim":
        return str(v)
    s = int(v) // 1000
    h, rem = s // 3600, s % 3600
    return ("%d:%02d:%02d" % (h, rem // 60, rem % 60)) if h \
        else ("%d:%02d" % (rem // 60, rem % 60))


def _fmt_interval(v, lo, hi, unit, packet_digits=None):
    """D-2 convenience: format v at the precision rule with the
    interval's own half-width (never finer than ~⅒ of it)."""
    return _fmt(v, (hi - lo) / 2, unit, packet_digits)


# ── D-2 (R8.10, REQ-LB-104): integer-exact plain numerals — _fmt's rule,
# half away from zero on integers (note 47 F4); _fmt's callers unchanged.
MINUS = "−"
EN_DASH = "–"


def _rha(num, den):  # integer num/den, half away from zero (den > 0)
    q, r = divmod(abs(num), den)
    if 2 * r >= den:
        q += 1
    return -q if num < 0 else q


def _digits(q, d):  # |q| scaled by 10**d → decimal string
    q = abs(q)
    if d <= 0:
        return "%d" % q
    s = "%0*d" % (d + 1, q)
    return s[:-d] + "." + s[-d:]


def _plain_decimals(lo=None, hi=None, ppm=None, cap=1):
    """Governing decimals for a percent/points display: the D-2 rule over
    an interval's half-width (lo/hi in ppm), capped at one decimal; with
    no interval, 0 when ``ppm`` is an exact whole percent, else the cap
    (note 47 F3 — the governing-interval rule)."""
    if lo is not None and hi is not None and hi != lo:
        return _decimals(abs(hi - lo) / 20000.0, cap)
    if ppm is not None and ppm % 10000 == 0:
        return 0
    return cap


def _plain_pct(ppm, d):
    """ppm → "47%" at d decimals (half away from zero)."""
    q = _rha(ppm * 10 ** d, 10000)
    return "%s%s%%" % (MINUS if q < 0 else "", _digits(q, d))


def _plain_pts(ppm, d):
    """A signed difference in points: "+4", "−1", "0"."""
    q = _rha(ppm * 10 ** d, 10000)
    if q == 0:
        return _digits(0, d)
    return "%s%s" % ("+" if q > 0 else MINUS, _digits(q, d))


def _plain_rng(lo, hi, d, unit="pct"):
    """An interval: "47–65%" for same-sign percentages, "−7 to +6" for a
    signed or zero-crossing range (lo/hi ppm, d decimals)."""
    if unit == "pct" and lo >= 0:
        return "%s%s%s" % (_plain_pct(lo, d)[:-1], EN_DASH,
                           _plain_pct(hi, d))
    if unit == "pct":
        return "%s to %s" % (_plain_pct(lo, d), _plain_pct(hi, d))
    return "%s to %s" % (_plain_pts(lo, d), _plain_pts(hi, d))


def _plain_p(ppm):
    """A p-value from ppm: the whole number when exact ("1"), else two
    decimals half away from zero ("0.84"); a non-zero p that rounds to
    0.00 renders "< 0.01", never "0.00"."""
    if ppm % 1000000 == 0:
        return "%d" % (ppm // 1000000)
    q = _rha(ppm * 100, 1000000)
    return _digits(q, 2) if q else "< 0.01"


def _plain_usd(micros):
    """US dollars from integer micro-USD: 3 decimals below $1, 2 at or
    above, half away from zero on the integer ("$0.057", "$10.60")."""
    m = abs(micros)
    s = ("$" + _digits(_rha(m, 1000), 3)) if _rha(m, 1000) < 1000 \
        else ("$" + _digits(_rha(m, 10000), 2))
    return (MINUS + s) if micros < 0 else s


# ── D-9 relative change (R8.10, REQ-LB-107 / REQ-LB-024) ───────────────
def _rel_change(a, b):
    """(b − a) / b as an integer percent, half away from zero; magnitude
    only — the caller picks "lower"/"higher" from the sign. Descriptive,
    no interval. b = 0 → the typed "undefined"."""
    if b == 0:
        return "undefined"
    return "%d%%" % abs(_rha((b - a) * 100, abs(b)))


# ── D-10…D-13 text transforms (R8.10, REQ-LB-108) — no packet arithmetic
_SEP = " — "
_PRE = ("; ", _SEP, ": ")
_POST = (";", " —", ",", ".")


def _label_split(text, suffixes):
    """D-10: (head, suffix) iff text == S or ends with " — " + S for a
    registered suffix S; else (text, None). Never edits bytes."""
    for s in suffixes:
        if text == s:
            return ("", s)
        if text.endswith(_SEP + s):
            return (text[:len(text) - len(_SEP + s)], s)
    return (text, None)


def _bounded_in(t, u):  # t in u at a clause boundary (F10 step 4)
    i = u.find(t)
    while i >= 0:
        j = i + len(t)
        pre = i == 0 or any(u[:i].endswith(p) for p in _PRE)
        post = j == len(u) or any(u[j:].startswith(p) for p in _POST)
        if pre and post:
            return True
        i = u.find(t, i + 1)
    return False


def _label_merge(items, suffixes=()):
    """D-11: the F10 algorithm over ordered (text, source) items — D-10
    split, exact de-dup, clause-boundary containment merge, first-
    appearance order. Returns [{text, sources, xform}]."""
    comps, order = {}, []
    for text, source in items:
        head, suf = _label_split(text, suffixes)
        parts = [(head, "D-10:head" if suf else "none")] if head else []
        if suf:
            parts.append((suf, "D-10:suffix"))
        for c, xf in parts:
            if c not in comps:
                comps[c] = {"text": c, "sources": [], "xform": xf}
                order.append(c)
            if source not in comps[c]["sources"]:
                comps[c]["sources"].append(source)
    kept = []
    rank = {c: i for i, c in enumerate(order)}
    for c in sorted(order, key=lambda x: (-len(x), rank[x])):
        host = next((k for k in kept if _bounded_in(c, k)), None)
        if host is None:
            kept.append(c)
        else:
            comps[host]["sources"].extend(
                s for s in comps[c]["sources"]
                if s not in comps[host]["sources"])
    return [comps[c] for c in order if c in kept]


def _sentence(string, slots):
    """D-12: fill a registered template string's {slot} tokens with
    already-formatted slot texts. Every slot must be filled and every
    filled slot used — no other text and no arithmetic."""
    import re
    names = re.findall(r"\{([^{}]+)\}", string)
    missing = sorted(set(names) - set(slots))
    extra = sorted(set(slots) - set(names))
    if missing or extra:
        raise ValueError("slot mismatch: missing %s, unused %s"
                         % (missing, extra))
    return re.sub(r"\{([^{}]+)\}", lambda m: slots[m.group(1)], string)


_BARE_TOKENS = ("not_computed", "not_yet_available", "refused", "undefined",
                "w4x_unmetered", "estimator_undefined")


def _token_head(text):
    """D-13: the leading typed token of a verbatim string — a brace token
    ``name{…}`` or a registered bare token — else None. Display bytes are
    never changed."""
    import re
    if not isinstance(text, str):
        return None
    m = re.match(r"[a-z_]+\{[^}]*\}", text)
    if m:
        return m.group(0)
    for b in _BARE_TOKENS:
        if text == b or text.startswith(b + " ") or \
                text.startswith(b + _SEP):
            return b
    return None


def _gloss_key(token):
    """D-13: a token's glossary key — the name before its brace."""
    return token.split("{", 1)[0] if token else None


DERIVATIONS = {
    "D-1": {"ppm_to_percent": _ppm_to_percent, "to_micros": _to_micros,
            "usd_str": _usd_str},
    "D-2": {"fmt": _fmt, "fmt_interval": _fmt_interval,
            "pct": _plain_pct, "pts": _plain_pts, "rng": _plain_rng,
            "p": _plain_p, "usd": _plain_usd,
            "plain_decimals": _plain_decimals},
    "D-3": {"order": _order},
    "D-4": {"counts": _disposition_counts},
    "D-5": {"pareto": _pareto_members},
    "D-6": {"ratio": _ratio},
    "D-7": {"member": _member},
    "D-8": {"fmt_time": _fmt_time},
    "D-9": {"rel_change": _rel_change},
    "D-10": {"label_split": _label_split},
    "D-11": {"label_merge": _label_merge},
    "D-12": {"sentence": _sentence},
    "D-13": {"token_head": _token_head, "gloss_key": _gloss_key},
}
DERIVATION_FUNCS = frozenset(
    f.__name__ for d in DERIVATIONS.values() for f in d.values())
EXPECTED_IDS = frozenset("D-%d" % i for i in range(1, 14))

# ── the code audit (AC-9.3-2) ──────────────────────────────────────────
# Modules whose arithmetic is layout/markup only — landed at R6.4 and
# pinned by the golden all-absent manifest. They never touch packet data.
LAYOUT_MODULES = frozenset({"raster", "tokparse", "contrast", "pages"})
# Functions in scanned modules allowed coordinate/geometry math.
LAYOUT_FUNCS = frozenset({
    ("components", "interval_svg"), ("components", "cost_axis_svg"),
    ("components", "_skeleton_bodies"), ("components", "receipt_rail"),
    # R6.20: the frontier's log-scale coordinates and deterministic
    # label placement are drawing math, recorded here — not derivations.
    ("components", "frontier_svg"),
    # 2026-11-28: ppm -> probability/percent display text — pure
    # formatting, recorded here like the SVG coordinate math, not a
    # derivation (the packet's raw ppm stays annotated beside it).
    ("sitepages", "_ppm_cell"),
    # R8.8: the probability display moved to the registered presentation
    # transforms (sitekeys.PRESENTATIONS — REQ-LB-019); the provenance
    # leg recomputes it, so it stays formatting, not a derivation.
    ("sitekeys", "prob_str"),
    # R8.13 (REQ-LB-210/213): the chart kit's drawing math; its numerals
    # go through the D-2 functions (sitekeys.PRESENTATIONS).
    *[("charts." + m, f) for m, fs in (
        ("geom", "half_up lin log_pos px text_width"), ("axes", "axis_svg"),
        ("marks", "_diamond shape"), ("place", "_hits place beside"),
        ("kernel", "_row row_chart _note_lines"),
        # R8.17 (DF-R8.13-2): a legend key's extents against its viewBox;
        # R8.31c (ADR-0492): a chart text's estimated extent against its
        # chart's viewBox
        ("audit", "key_overflow text_overflow")) for f in fs.split()],
})
# The auditor's own public API — scanned differently (it formats violation
# strings; it never transforms packet values). Not a derivation.
AUDIT_API = frozenset({"audit_source"})
_AGG_FUNCS = frozenset({"sum", "mean", "median", "stdev", "variance",
                        "pstdev", "pvariance", "fmean", "geometric_mean"})
_STR_CTOR = frozenset({"str", "repr", "chr"})


def _is_strish(node):
    return (isinstance(node, ast.Constant) and isinstance(node.value, str)) \
        or isinstance(node, ast.JoinedStr) \
        or (isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id in _STR_CTOR)


def _numlit(node):
    return isinstance(node, ast.Constant) \
        and isinstance(node.value, (int, float)) \
        and not isinstance(node.value, bool)


def _arith_risky(node):
    """A BinOp is derivation-risk unless it is plainly string or path
    work: Add/Mult/Mod beside a string literal, joined-str or
    str()/repr()/chr() is formatting; ``path / name`` joins are Path
    operations, never statistics. Sub and Pow are numeric-only. A bare
    ``a / b`` of two identifiers is indistinguishable from a path join
    statically and is the audit's documented bound — aggregates (sum,
    mean…) and constant arithmetic are still caught."""
    op = node.op
    if _is_strish(node.left) or _is_strish(node.right):
        return False
    if isinstance(op, (ast.Sub, ast.Pow, ast.Add, ast.Mult)):
        return True
    if isinstance(op, (ast.Div, ast.FloorDiv, ast.Mod)):
        return _numlit(node.left) or _numlit(node.right)
    return False


_NEG_CALLS = frozenset({"neg", "__neg__", "invert", "__invert__"})


def _negates(node):
    """A value negated in a generator module (REQ-LB-237: the site never
    negates a packet value): a unary minus or ``~`` over anything but a
    number literal, or an ``operator.neg``/``__neg__`` call."""
    if isinstance(node, ast.UnaryOp):
        return isinstance(node.op, (ast.USub, ast.Invert)) \
            and not _numlit(node.operand)
    f = node.func if isinstance(node, ast.Call) else None
    return (f.attr if isinstance(f, ast.Attribute) else getattr(
        f, "id", "")) in _NEG_CALLS


def _index_bounds(tree):
    """The ids of unary-minus nodes that are themselves an index or a
    slice bound (``s[-w]``, ``s[-w:]``): indexing, not a value. Only the
    bound node itself is exempt; whatever it contains is audited."""
    out = set()
    for n in ast.walk(tree):
        bounds = (n.lower, n.upper, n.step) if isinstance(n, ast.Slice) \
            else (n.slice,) if isinstance(n, ast.Subscript) else ()
        out.update(id(b) for b in bounds if isinstance(b, ast.UnaryOp))
    return out


def audit_source(paths):
    """Scan generator modules for arithmetic outside D-1…D-13 — R8.21b:
    including a negated value (``-x``; ADR-0475). Returns a list of
    violation strings; empty is clean.
    Scanned: every module not in LAYOUT_MODULES and not a test module;
    inside a scanned module, functions in LAYOUT_FUNCS are skipped
    (recorded layout math) and registered derivation bodies are allowed
    (in derive.py every public def must be registered or the auditor)."""
    violations = []
    for path in sorted(paths):
        # R8.13: a module of a hhsite sub-package is named
        # "<package>.<module>" (e.g. "charts.geom") so equal file names
        # in two packages never share an allowlist entry
        mod = Path(path).stem if Path(path).parent.name in (
            "hhsite", "site") or Path(path).parent.parent.name != "hhsite" \
            else "%s.%s" % (Path(path).parent.name, Path(path).stem)
        if mod in LAYOUT_MODULES or mod.startswith("test_"):
            continue
        tree = ast.parse(Path(path).read_text())
        index = _index_bounds(tree)

        def visit(node, funcname):
            allowed = (mod, funcname) in LAYOUT_FUNCS \
                or funcname in DERIVATION_FUNCS \
                or (mod == "derive" and funcname.startswith("_"))
            for child in ast.iter_child_nodes(node):
                if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    if mod == "derive" \
                            and child.name not in DERIVATION_FUNCS \
                            and child.name not in AUDIT_API \
                            and not child.name.startswith("_"):
                        violations.append(
                            "%s: public def %s is neither a registered "
                            "derivation nor the audit API"
                            % (mod, child.name))
                    if mod == "derive" and child.name in AUDIT_API:
                        continue  # the auditor scans, never transforms
                    visit(child, child.name)
                elif _negates(child) and id(child) not in index:
                    if not allowed:
                        violations.append(
                            "%s:%s %s — negated value outside D-1…D-13 "
                            "(REQ-LB-237)" % (mod, funcname or "<module>",
                                              child.lineno))
                    visit(child, funcname)
                elif isinstance(child, (ast.BinOp, ast.AugAssign)):
                    risky = isinstance(child, ast.AugAssign) \
                        or _arith_risky(child)
                    if risky and not allowed:
                        violations.append(
                            "%s:%s %s — arithmetic outside D-1…D-13"
                            % (mod, funcname or "<module>", child.lineno))
                    visit(child, funcname)
                elif isinstance(child, ast.Call):
                    f = child.func
                    name = f.id if isinstance(f, ast.Name) \
                        else (f.attr if isinstance(f, ast.Attribute) else "")
                    if name in _AGG_FUNCS and not allowed:
                        violations.append(
                            "%s:%s %s — aggregate %s() outside D-1…D-13"
                            % (mod, funcname or "<module>", child.lineno,
                               name))
                    visit(child, funcname)
                else:
                    visit(child, funcname)

        visit(tree, "")
    return violations
