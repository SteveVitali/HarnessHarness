"""sentences — the plain-language sentence engine (R8.10; launch spec §3.2,
note 47 F1/F5–F9/F12; ADR-0463).

``scripts/site/config/sentences.json`` (hh-site-sentences/1) is the single
source of plain-sentence wording (REQ-LB-101). Slots resolve by JSON
pointer into a named input or a publication record (REQ-LB-103) and are
formatted only by registered derivations (REQ-LB-104/107/108); branches
use the closed predicate language (REQ-LB-135); classes are checked
against the no-promotion lattice A×E×V×P (REQ-LB-111); typed absence
renders words plus the verbatim token, never a numeral (REQ-LB-106). The
projection, the renderer and check-site's ``sentences`` leg share this
engine (CC1); the leg recomputes from the packets, never site-data.
"""
import hashlib
import copy
import html
import itertools
import json
import re
from pathlib import Path

from . import derive
from .values import Refusal

SCHEMA = "hh-site-sentences/1"
REGISTRY_REL = "scripts/site/config/sentences.json"
LEXICON_REL = "scripts/claims-lexicon.json"
HARNESSES_REL = "scripts/site/config/harnesses.json"

PRED_OPS = ("eq", "ne", "ge", "lt", "all", "any", "is_absent", "startswith",
            "count_eq")
SLOT_FMTS = ("n", "txt", "tok", "name", "sole_key", "pct", "pts", "rng",
             "ivphrase", "p", "peq", "usd", "rel", "word", "plural", "dcount",
             "absent_words", "date", "gate", "count", "counts", "list",
             "cond", "lit", "parts")
ROLES = ("headline", "detail")
A_BELOW = {"A0": (), "A1": ("A0",), "A2": ("A0", "A1"),
           "A3": ("A0", "A1", "A2"), "A4": ("A0", "A1", "A2")}
E_LEVELS = ("exploratory", "confirmatory")
V_LEVELS = ("fixture", "recorded", "outside-verified", "live-executed")
P_VALUES = ("hh", "external")
# note 47 F5: a brace token whose state forbids a numeral
_ABSENT_BRACE = re.compile(
    r"^(withheld|unavailable|refused|inconclusive|unrecorded|pending|"
    r"not_applicable|unmeasured|declined)\{")
_BARE_ABSENT = ("not_computed", "not_yet_available", "refused", "undefined",
                "estimator_undefined", "w4x_unmetered")
_SLOT = re.compile(r"\{([^{}]+)\}")
_ALLOWED_DIGIT_NAMES = re.compile(r"GAP-DX1|\bL[123]\b|§8\.8")
WS = re.compile(r"\s+")
ESC = html.escape


def a_le(a, b):
    """The A-axis order: a ≤ b (A3 and A4 incomparable)."""
    return a == b or a in A_BELOW.get(b, ())


def canonical_sha(obj):
    return hashlib.sha256(json.dumps(
        obj, sort_keys=True, ensure_ascii=False,
        separators=(",", ":")).encode("utf-8")).hexdigest()


def norm(text):
    return WS.sub(" ", text).strip()


# ── loading ────────────────────────────────────────────────────────────
class Registry(object):
    def __init__(self, doc, lexicon, names):
        self.doc = doc
        self.lexicon = lexicon
        self.names = names
        self.templates = {t["id"]: t for t in doc.get("templates", [])}
        self.blocks = {b["id"]: b for b in doc.get("blocks", [])}

    def sha(self, tid):
        return canonical_sha(self.templates[tid])


def load(root, registry_doc=None, lexicon_doc=None):
    """Load and lint the registry (REQ-LB-112): a bad template fails at
    load, even when it never renders. ``registry_doc``/``lexicon_doc``
    let tests lint a mutated copy."""
    root = Path(root)
    doc = registry_doc if registry_doc is not None else json.loads(
        (root / REGISTRY_REL).read_text())
    lex = lexicon_doc if lexicon_doc is not None else json.loads(
        (root / LEXICON_REL).read_text())
    hcfg = json.loads((root / HARNESSES_REL).read_text())
    names = {k: v["name"] for k, v in hcfg.get("harnesses", {}).items()}
    reg = Registry(doc, lex, names)
    errs = lint(reg)
    if errs:
        raise Refusal("sentence registry lint: " + "; ".join(errs[:6]))
    return reg


# ── the closed predicate language (REQ-LB-135) ─────────────────────────
class _Ctx(object):
    """Pointer resolution for one rendering: role-named documents,
    bindings and the current list item."""

    def __init__(self, docs, binds=None, item=None, key=None):
        self.docs = docs
        self.binds = dict(binds or {})
        self.item = item
        self.key = key

    def sub(self, ptr):
        def rep(m):
            n = m.group(1)
            if n == "key":
                return str(self.key)
            if n in self.binds:
                return str(self.binds[n])
            raise Refusal("unbound pointer variable {%s} in %s" % (n, ptr))
        return re.sub(r"\{([a-z_]+)\}", rep, ptr)

    def split(self, ptr):
        """(role, absolute-or-relative pointer)."""
        ptr = self.sub(ptr)
        if "#" in ptr:
            role, _, p = ptr.partition("#")
            return role, p
        return "main", ptr

    def get(self, ptr, default=KeyError):
        role, p = self.split(ptr)
        if not p.startswith("/") and "#" not in ptr:
            node = self.item  # relative: the current item ("" = itself)
        else:
            if role not in self.docs or self.docs[role] is None:
                if default is KeyError:
                    raise Refusal("pointer %s names a document this "
                                  "rendering lacks" % ptr)
                return default
            node = self.docs[role]["doc"]
        for tok in [t for t in p.split("/") if t]:
            try:
                node = node[int(tok)] if isinstance(node, list) \
                    else node[tok]
            except (KeyError, IndexError, ValueError, TypeError):
                if default is KeyError:
                    raise KeyError(ptr)
                return default
        return node

    def src(self, ptr):
        """The provenance ref of a resolved pointer."""
        role, p = self.split(ptr)
        if not p.startswith("/") and "#" not in ptr:
            if self.item_base is None:
                raise Refusal("relative pointer %r outside a list item"
                              % ptr)
            p = "/".join(x for x in (self.item_base, p) if x)
            role = self.item_role
        d = self.docs[role]
        return {"path": d["path"], "ptr": p, "sha256": d["sha256"]}

    item_base = None
    item_role = "main"


_MISSING = object()


def is_absent(v):
    """note 47 F5's absence predicates over one value."""
    if v is _MISSING or v is None:
        return True
    if isinstance(v, dict):
        if "state" in v or "absent_state" in v:
            return True
        b = v.get("basis")
        if isinstance(b, str) and b.startswith("w4x_unmetered"):
            return True
        if isinstance(v.get("status"), str) and v["status"] != "computed":
            return True
        if "lo_ppm" in v and "hi_ppm" in v and (
                v["lo_ppm"] == v["hi_ppm"]
                or v.get("kind") == "degenerate_reference"):
            return True
        return False
    if isinstance(v, str):
        return bool(_ABSENT_BRACE.match(v)) or any(
            v == b or v.startswith(b + " ") for b in _BARE_ABSENT)
    return False


def _operand(ctx, a):
    if isinstance(a, dict) and set(a) == {"ptr"}:
        return ctx.get(a["ptr"], _MISSING)
    return a


def _quant(ctx, q):
    """Items of a quantifier: {"over": ptr} (array items, relative
    pointers) or {"keys": [ptr…]} (string keys, ``{key}`` pointers)."""
    out = []
    if "over" in q:
        arr = ctx.get(q["over"], [])
        base = ctx.split(q["over"])
        for i, it in enumerate(arr if isinstance(arr, list) else []):
            c = _Ctx(ctx.docs, ctx.binds, item=it, key=i)
            c.item_base, c.item_role = "%s/%d" % (base[1], i), base[0]
            out.append(c)
    else:
        for k in keys_of(ctx, q["keys"]):
            c = _Ctx(ctx.docs, ctx.binds, item=None, key=k)
            out.append(c)
    return out


def keys_of(ctx, ptrs):
    """Ordered string keys from pointers (a ``*`` expands an array)."""
    keys = []
    for p in ptrs:
        if "*" in p:
            head, _, tail = p.partition("/*")
            arr = ctx.get(head, [])
            for it in arr if isinstance(arr, list) else []:
                c = _Ctx(ctx.docs, ctx.binds, item=it)
                v = c.get(tail.lstrip("/"), _MISSING)
                if isinstance(v, str):
                    keys.append(v)
        else:
            v = ctx.get(p, _MISSING)
            if isinstance(v, str):
                keys.append(v)
    return keys


def pred(ctx, p):
    """Evaluate one closed-language predicate. A missing pointer is
    false (``is_absent`` true); no eval, no code."""
    if not isinstance(p, dict) or len(p) != 1:
        raise Refusal("predicate %r is not a single-operator object" % (p,))
    op, arg = next(iter(p.items()))
    if op not in PRED_OPS:
        raise Refusal("predicate operator %r outside the closed language"
                      % op)
    if op in ("all", "any"):
        if isinstance(arg, dict):
            res = [pred(c, arg["pred"]) for c in _quant(ctx, arg)]
        else:
            res = [pred(ctx, x) for x in arg]
        return all(res) if op == "all" else any(res)
    if op == "is_absent":
        return is_absent(ctx.get(arg, _MISSING))
    if op == "count_eq":
        q, n = arg
        if isinstance(q, dict):
            return len([c for c in _quant(ctx, q) if pred(c, q["pred"])]) \
                == n
        v = ctx.get(q, [])
        return len(v) == n if isinstance(v, (list, dict)) else False
    a = ctx.get(arg[0], _MISSING)
    b = _operand(ctx, arg[1])
    if a is _MISSING or b is _MISSING:
        return False
    if op == "eq":
        return a == b
    if op == "ne":
        return a != b
    if op == "startswith":
        return isinstance(a, str) and a.startswith(b)
    num = all(isinstance(x, int) and not isinstance(x, bool) for x in (a, b))
    if op == "ge":
        return num and a >= b
    if op == "lt":
        return num and a < b
    raise Refusal("predicate operator %r outside the closed language" % op)


def check_pred_shape(p, where, errs):
    if not isinstance(p, dict) or len(p) != 1:
        errs.append("%s: predicate %r malformed" % (where, p))
        return
    op, arg = next(iter(p.items()))
    if op not in PRED_OPS:
        errs.append("%s: predicate operator %r outside the closed language"
                    % (where, op))
        return
    if op in ("all", "any"):
        if isinstance(arg, dict):
            if not (("over" in arg) ^ ("keys" in arg)) or "pred" not in arg:
                errs.append("%s: quantifier needs over|keys + pred" % where)
            else:
                check_pred_shape(arg["pred"], where, errs)
        elif isinstance(arg, list):
            for x in arg:
                check_pred_shape(x, where, errs)
        else:
            errs.append("%s: %s needs a list or a quantifier" % (where, op))
    elif op == "count_eq":
        if not (isinstance(arg, list) and len(arg) == 2
                and isinstance(arg[1], int)):
            errs.append("%s: count_eq needs [ptr|quantifier, int]" % where)
        elif isinstance(arg[0], dict):
            check_pred_shape({"all": arg[0]}, where, errs)
    elif op == "is_absent":
        if not isinstance(arg, str):
            errs.append("%s: is_absent needs a pointer" % where)
    elif not (isinstance(arg, list) and len(arg) == 2
              and isinstance(arg[0], str)):
        errs.append("%s: %s needs [ptr, operand]" % (where, op))


# ── the lattice (REQ-LB-111; note 47 F8) ───────────────────────────────
def ceiling(reg, ctx, src):
    """The A ceiling of the value at ``src`` under the closed
    ``class_rules`` (first match wins); a list's ceiling is the lowest
    of its items' (A3/A4 mixed → A2)."""
    v = ctx.get(src, _MISSING)
    if isinstance(v, list) and v:
        cs = set()
        for i, it in enumerate(v):
            c = _Ctx(ctx.docs, ctx.binds, item=it, key=i)
            cs.add(_rule_a(reg, c))
        for a in ("A0", "A1", "A2"):
            if a in cs:
                return a
        return cs.pop() if len(cs) == 1 else "A2"
    c = _Ctx(ctx.docs, ctx.binds, item=v)
    return _rule_a(reg, c)


def _rule_a(reg, c):
    for rule in reg.doc["class_rules"]["A"]:
        if pred(c, rule["when"]):
            return rule["A"]
    return reg.doc["class_rules"]["A_default"]


def e_ceiling(reg, ctx):
    fam = ctx.get(reg.doc["class_rules"]["E"]["family_ptr"], _MISSING)
    return "confirmatory" if fam in \
        reg.doc["class_rules"]["E"]["confirmatory_families"] \
        else "exploratory"


def _word_hits(entry, text):
    """Occurrences of a class word or banned phrase, word-bounded and
    case-insensitive, honouring not_preceded_by / not_followed_by."""
    phrase = entry["phrase"] if isinstance(entry, dict) else entry
    pre = entry.get("not_preceded_by", []) if isinstance(entry, dict) else []
    post = entry.get("not_followed_by", []) if isinstance(entry, dict) \
        else []
    prefix = entry.get("prefix") if isinstance(entry, dict) else False
    lead = r"\b" if re.match(r"\w", phrase) else ""
    trail = r"\b" if re.search(r"\w$", phrase) and not prefix else ""
    pat = "%s%s%s" % (lead, re.escape(phrase.lower()), trail)
    low = text.lower()
    return len([m for m in re.finditer(pat, low)
                if not any(low[:m.start()].endswith(x.lower()) for x in pre)
                and not any(low[m.end():].startswith(x.lower())
                            for x in post)])


def class_word_errors(reg, cls, text):
    """REQ-LB-111: no class word above the sentence's class."""
    cw = reg.lexicon.get("class_words", {})
    rules = [*[(e, "A %s" % a, (cls["A"] == a) if a in ("A3", "A4")
                else a_le(a, cls["A"]))
               for a, es in cw.get("A", {}).items() for e in es],
             *[(e, "E = confirmatory", cls["E"] == "confirmatory")
               for e in cw.get("E_confirmatory", [])],
             *[(e, "V ≥ outside-verified", V_LEVELS.index(cls["V"]) >= 2)
               for e in cw.get("V_outside_verified", [])],
             *[(e, "P = external near HF", cls["P"] == "external"
                or not re.search(r"\bHF\b", text))
               for e in cw.get("P_external", [])]]
    return ["class word %r needs %s (sentence %s)"
            % (e["phrase"] if isinstance(e, dict) else e, need, cls["A"])
            for e, need, ok in rules if not ok and _word_hits(e, text)]


def banned_errors(reg, text, external=False):
    """``plain_banned`` (+ the external list for P = external, + the
    REQ-LA-226 near-HF list) over one plain text (REQ-LB-110)."""
    pb = reg.lexicon.get("plain_banned", {})
    errs = []
    lists = [("plain_banned", pb.get("all", []))]
    if external:
        lists.append(("plain_banned.external", pb.get("external", [])))
    for name, entries in lists:
        for e in entries:
            if _word_hits(e, text):
                errs.append("%s phrase %r" % (
                    name, e["phrase"] if isinstance(e, dict) else e))
    near = pb.get("near_hf", {})
    anchor = near.get("anchor_pattern")
    if anchor:
        w = near.get("window", 200)
        for m in re.finditer(anchor, text, flags=re.I):
            win = "".join((text[:m.start()][-w:], m.group(0),
                           text[m.end():][:w]))
            for e in near.get("phrases", []):
                if _word_hits(e, win):
                    errs.append("plain_banned.near_hf phrase %r" % (
                        e["phrase"] if isinstance(e, dict) else e))
    return sorted(set(errs))


# ── lint at load (REQ-LB-112) ──────────────────────────────────────────
def _literal(string):
    return _SLOT.sub(" ", string)


def _nodes(spec):
    """Every spec in a slot spec tree, itself first (for the lint)."""
    kids = [*spec.get("slots", {}).values(), *spec.get("parts", []),
            *[spec[k] for k in ("then", "else", "ref")
              if isinstance(spec.get(k), dict)]]
    return [spec, *[n for kid in kids for n in _nodes(kid)]]


_STRING_KEYS = ("item", "prefix", "suffix", "tail", "absent", "text",
                "then", "else", "one", "many")


def _strings(node):
    """The registry wording a spec node carries (all literal text)."""
    return [*[node[k] for k in _STRING_KEYS if isinstance(node.get(k), str)],
            *[v for k in ("forms", "same") for v in (node.get(k) or {})
              .values()]]


def lint(reg):
    errs = []
    doc = reg.doc
    if doc.get("schema") != SCHEMA:
        errs.append("schema %r != %s" % (doc.get("schema"), SCHEMA))
    for k in ("absent_phrases", "interval_phrases", "class_rules",
              "templates", "blocks"):
        if k not in doc:
            errs.append("registry lacks %s" % k)
    if errs:
        return errs
    for rule in doc["class_rules"]["A"]:
        check_pred_shape(rule["when"], "class_rules", errs)
    for kind, m in doc["interval_phrases"].items():  # REQ-LB-105
        for form, ph in (m.items() if isinstance(m, dict)
                         else [("phrase", m)]):
            if re.search(r"[0-9]", ph) or ("{L}" in ph) != (
                    form == "with_level" or kind in ("credible",
                                                     "task_bootstrap")):
                errs.append("interval phrase %s/%s: a level only from a "
                            "pointer, never a literal" % (kind, form))
    for st, ph in doc["absent_phrases"].items():
        if re.search(r"[0-9]", ph):
            errs.append("absent phrase %s carries a numeral" % st)
    seen = set()
    for t in doc["templates"]:
        tid = t.get("id", "?")
        w = "template %s" % tid
        if not re.match(r"^[a-z0-9_.]+@[1-9][0-9]*$", tid):
            errs.append("%s: id is not name@version" % w)
        if tid in seen:
            errs.append("%s: duplicate id" % w)
        seen.add(tid)
        if t.get("role") not in ROLES:
            errs.append("%s: role %r" % (w, t.get("role")))
        if not re.match(r"^K([1-9]|1[01])$", t.get("kind", "")):
            errs.append("%s: kind %r outside K1–K11" % (w, t.get("kind")))
        s = t.get("string", "")
        slots = t.get("slots", {})
        names = set(_SLOT.findall(s))
        if names != set(slots):
            errs.append("%s: slots %s != string slots %s"
                        % (w, sorted(slots), sorted(names)))
        texts = [s]
        for n, spec in slots.items():
            for node in _nodes(spec):
                if node.get("fmt") not in SLOT_FMTS:
                    errs.append("%s: slot %s fmt %r unregistered"
                                % (w, n, node.get("fmt")))
                for k in ("when", "where", "unless", "absent_if"):
                    if k in node:  # every predicate is closed (LB-135)
                        check_pred_shape(node[k], "%s slot %s" % (w, n), errs)
                texts.extend(_strings(node))
        if "when" in t:
            check_pred_shape(t["when"], w, errs)
        if t.get("short") is not None:
            sh = t["short"]
            if not isinstance(sh, str) or weighted_len(sh) > \
                    doc.get("short_max_weighted", 230):
                errs.append("%s: @short over %d weighted characters"
                            % (w, doc.get("short_max_weighted", 230)))
            elif not set(_SLOT.findall(sh)) <= set(slots):
                errs.append("%s: @short names an unregistered slot" % w)
            texts.append(sh if isinstance(sh, str) else "")
        lits = " ".join(_literal(x) for x in texts)
        if re.search(r"[0-9]", _ALLOWED_DIGIT_NAMES.sub(" ", lits)):
            errs.append("%s: a numeral in literal template text (a packet "
                        "fact must be a slot — REQ-LB-103)" % w)
        cls = t.get("class", {})
        if cls.get("A") not in A_BELOW or cls.get("E") not in E_LEVELS \
                or cls.get("V") not in V_LEVELS or cls.get("P") not in \
                P_VALUES:
            errs.append("%s: class %r outside A×E×V×P" % (w, cls))
            continue
        clauses = t.get("clauses", [])
        if not clauses:
            errs.append("%s: no clause classes" % w)
        for c in clauses:
            if c.get("A") not in A_BELOW or not isinstance(c.get("src"), str):
                errs.append("%s: clause %r malformed" % (w, c))
            elif not a_le(c["A"], cls["A"]):
                errs.append("%s: clause %s above the sentence's %s"
                            % (w, c["A"], cls["A"]))
        if clauses and cls["A"] not in [c.get("A") for c in clauses]:
            errs.append("%s: sentence class %s is no clause's class"
                        % (w, cls["A"]))
        for b in banned_errors(reg, lits, external=cls["P"] == "external"):
            errs.append("%s: %s in template text" % (w, b))
        for b in class_word_errors(reg, cls, lits):
            errs.append("%s: %s" % (w, b))
        for r in t.get("restates", []):
            if r.get("phrase", "\0") not in " ".join(texts):
                errs.append("%s: restates %r not in the string"
                            % (w, r.get("phrase")))
            if not isinstance(r.get("ptr"), str):
                errs.append("%s: restates without a pointer" % w)
        errs.extend("%s: %s" % (w, e) for e in allowlist_errors(reg, t))
        errs.extend("%s: %s" % (w, e) for e in post_hoc_errors(t))
        for r in t.get("wants", []):
            if r not in t.get("inputs", {}) or r == "main":
                errs.append("%s: wants %r is not a non-main input role"
                            % (w, r))
        sup = t.get("supersedes")
        if sup is not None:
            old = reg.templates.get(sup)
            if old is None or sup == tid or (old.get("role"), old.get(
                    "kind")) != (t.get("role"), t.get("kind")) or \
                    not t.get("wants"):
                errs.append("%s: supersedes %r is not an earlier version "
                            "of its role and kind behind optional inputs"
                            % (w, sup))
    for b in doc["blocks"]:
        for tid in [*b.get("headline", []),
                    *[x for alt in b.get("details", []) for x in alt]]:
            if tid not in reg.templates:
                errs.append("block %s: unknown template %s"
                            % (b.get("id"), tid))
        if len(b.get("details", [])) > 3:
            errs.append("block %s: more than three details (REQ-LB-102)"
                        % b.get("id"))
        groups = [b.get("headline", []), *b.get("details", [])]
        for alts in groups:
            for tid in alts:
                sup = reg.templates.get(tid, {}).get("supersedes")
                if sup is not None and sup not in alts:
                    errs.append("block %s: %s supersedes %s outside its "
                                "alternatives" % (b.get("id"), tid, sup))
                for r in reg.templates.get(tid, {}).get("wants", []):
                    if r not in b.get("optional", {}):
                        errs.append("block %s: %s wants %r, which the "
                                    "block does not declare optional"
                                    % (b.get("id"), tid, r))
    return errs


# ── the pointer allowlist (R9.7; REQ-LA-014 content rule) ──────────────
def _allowed(allow, ptr):
    """True when ``ptr`` is an allowlisted pointer or lies beneath one."""
    return any(ptr == a or ptr.startswith(a + "/") for a in allow)


def _role_ptrs(o):
    """Every ``role#pointer`` string in a template spec tree."""
    if isinstance(o, str):
        m = re.match(r"^([a-z_]+)#(/.*)?$", o)
        if m:
            yield m.group(1), m.group(2) or ""
    elif isinstance(o, dict):
        for v in o.values():
            yield from _role_ptrs(v)
    elif isinstance(o, list):
        for v in o:
            yield from _role_ptrs(v)


def allowlist_errors(reg, t):
    """A template reading a role whose schema the registry's
    ``pointer_allowlist`` names may read only those pointers (counts and
    fixed fields; never an excerpt, a resolution block or a record text).
    A relative pointer under a quantifier over such a role is covered by
    its quantifier's pointer, which must itself be allowlisted."""
    allow = reg.doc.get("pointer_allowlist", {})
    errs = []
    for role, ptr in _role_ptrs(t):
        schema = t.get("inputs", {}).get(role)
        if schema in allow and not _allowed(allow[schema], ptr):
            errs.append("%s#%s reads outside the %s pointer allowlist %s"
                        % (role, ptr, schema, allow[schema]))
    return errs


CORR_SCHEMA = "hh-gap-dx-correction/1"
ADD_SCHEMA = "hh-gap-dx-correction-addendum/1"


def post_hoc_errors(t):
    """R9.17 (RI-01; REQ-LA-227): a template over a GAP-DX1 correction
    record is exploratory and carries both post hoc labels — the
    correction's ``label_text`` as a slot of its string, and "post hoc"
    restated from the addendum's ``post_hoc_basis`` — so dropping either
    one fails the registry at load."""
    role = {s: r for r, s in t.get("inputs", {}).items()}
    if CORR_SCHEMA not in role and ADD_SCHEMA not in role:
        return []
    errs = []
    if t.get("class", {}).get("E") != "exploratory":
        errs.append("a correction sentence is exploratory (post hoc), "
                    "never confirmatory")
    label = "%s#/label_text" % role.get(CORR_SCHEMA)
    if not any(sp.get("ptr") == label and "{%s}" % n in t.get("string", "")
               for n, sp in t.get("slots", {}).items()):
        errs.append("the correction's post hoc label (label_text) is not "
                    "a slot of the string")
    basis = "%s#/post_hoc_basis" % role.get(ADD_SCHEMA)
    if not any(r.get("phrase") == "post hoc" and r.get("ptr") == basis
               for r in t.get("restates", [])):
        errs.append("the addendum's post hoc label (\"post hoc\" restated "
                    "from post_hoc_basis) is absent")
    return errs


def allowed_view(reg, schema, doc):
    """The document as the engine may see it: for an allowlisted schema,
    only the allowlisted members (and ``schema``), so no other byte of the
    record reaches a sentence or site-data; any other schema unchanged."""
    allow = reg.doc.get("pointer_allowlist", {}).get(schema)
    if allow is None:
        return doc
    out = {"schema": doc.get("schema")}
    for ptr in allow:
        toks = [t for t in ptr.split("/") if t]
        node, dst = doc, out
        try:
            for t in toks[:-1]:
                node = node[t]
                dst = dst.setdefault(t, {})
            dst[toks[-1]] = copy.deepcopy(node[toks[-1]])
        except (KeyError, TypeError):
            continue  # an absent member stays absent (typed by its slot)
    return out


def weighted_len(s):
    """The @short weight (REQ-LE-114): one per character, two for a
    character above U+10FF (the post-platform weighting's wide range)."""
    return len("".join("".join((ch, ch)) if ord(ch) > 0x10FF else ch
                       for ch in s))


# ── rendering ──────────────────────────────────────────────────────────
D2 = derive.DERIVATIONS["D-2"]


def _gov_decimals(ctx, gov, ptr=None):
    if gov == "none" or gov is None:
        v = ctx.get(ptr, _MISSING) if ptr else _MISSING
        return D2["plain_decimals"](
            ppm=v if isinstance(v, int) else None)
    iv = ctx.get(gov, _MISSING)
    if isinstance(iv, dict) and isinstance(iv.get("lo_ppm"), int):
        return D2["plain_decimals"](iv["lo_ppm"], iv["hi_ppm"])
    return D2["plain_decimals"]()


class Slot(object):
    def __init__(self, text, srcs, fmt, html_=None, tok=False):
        self.text = text
        self.srcs = srcs
        self.fmt = fmt
        self.html = html_ if html_ is not None else ESC(text)
        self.tok = tok


def _join(parts, conj="and"):
    if not parts:
        return ""
    if len(parts) == 1:
        return parts[0]
    return "%s %s %s" % (", ".join(parts[:-1]), conj, parts[-1])


def _absent_slot(reg, ctx, ptr, form=None, extra=None):
    v = ctx.get(ptr, _MISSING)
    tok, words = absent_token(reg, v)
    s = Slot(tok, [ctx.src(ptr)], "tok", tok=True)
    tok_html = _tok_html(s)
    if form:
        mp = dict(extra or {})
        mp.update(words=Slot(words, [], "lit"), tok=s)
        return _fill(form, mp, ctx)
    return Slot("%s (%s)" % (words, tok), [ctx.src(ptr)], "absent",
                "%s (%s)" % (ESC(words), tok_html))


def absent_token(reg, v):
    """(verbatim token, state words) for a typed absent value."""
    phrases = reg.doc["absent_phrases"]
    tok = "not_computed"
    if isinstance(v, dict):
        tok = v.get("state") or v.get("absent_state") or (
            v["basis"] if isinstance(v.get("basis"), str)
            else v.get("status")) or tok
    elif isinstance(v, str):
        tok = v
    tok = derive.DERIVATIONS["D-13"]["token_head"](tok) or tok
    return tok, phrases.get(derive.DERIVATIONS["D-13"]["gloss_key"](tok),
                            phrases["not_computed"])


def _tok_html(s):
    attrs = ' data-slot="item-tok"'  # resolved by provenance, text by
    # the sentences leg (a nested token inside a composite slot)
    if len(s.srcs) == 1:
        attrs = '%s data-src="%s#%s" data-sha="%s"' % (
            attrs, ESC(s.srcs[0]["path"]), ESC(s.srcs[0]["ptr"]),
            ESC(s.srcs[0]["sha256"]))
    return '<code class="tok"%s>%s</code>' % (attrs, ESC(s.text))


def _item_html(s):
    """A nested slot's markup: a token as glossed code, a single-source
    value with its own data-src/data-sha (REQ-LB-103), else its text."""
    if s.tok:
        return _tok_html(s)
    if len(s.srcs) == 1 and s.fmt not in ("composite", "list", "parts",
                                          "absent", "lit", "word",
                                          "plural"):
        r = s.srcs[0]
        return ('<span class="slot" data-slot="item" data-src="%s#%s" '
                'data-sha="%s" data-pfmt="%s">%s</span>'
                % (ESC(r["path"]), ESC(r["ptr"]), ESC(r["sha256"]),
                   ESC(s.fmt), s.html))
    return s.html


def _fill(string, slots, ctx):
    """D-12 over already-built Slot objects → one composite Slot."""
    texts = {n: s.text for n, s in slots.items()
             if n in _SLOT.findall(string)}
    htmls = {n: _item_html(s) for n, s in slots.items() if n in texts}
    text = derive.DERIVATIONS["D-12"]["sentence"](string, texts)
    esc = _SLOT.sub(lambda m: "\0%s\0" % m.group(1), string)
    h = "".join(htmls[p] if is_slot else ESC(p)
                for is_slot, p in _alt(esc.split("\0")))
    srcs = []
    for n in texts:
        for r in slots[n].srcs:
            if r not in srcs:
                srcs.append(r)
    return Slot(text, srcs, "composite", h)


def slot(reg, ctx, spec, siblings=None):
    """Render one slot spec in ``ctx`` → Slot (or None: omitted)."""
    f = spec["fmt"]
    ptr = spec.get("ptr")
    if f == "lit":
        return Slot(spec["text"], [], "lit")
    if f == "word":
        if pred(ctx, spec["when"]):
            return Slot(spec["then"], [], "word")
        if isinstance(spec["else"], dict):
            return slot(reg, ctx, spec["else"], siblings)
        return Slot(spec["else"], [], "word")
    if f == "plural":
        other = (siblings or {}).get(spec["of"])
        digits = re.sub(r"[^0-9.]", "", other.text if other else "")
        return Slot(spec["one"] if digits in ("1", "1.0") else spec["many"],
                    [], "plural")
    if f == "cond":
        return slot(reg, ctx, spec["then"] if pred(ctx, spec["when"])
                    else spec["else"])
    if f == "parts":
        ps = [slot(reg, ctx, p) for p in spec["parts"]]
        ps = [p for p in ps if p is not None and p.text]
        return Slot(spec.get("sep", "; ").join(p.text for p in ps),
                    [r for p in ps for r in p.srcs], "parts",
                    ESC(spec.get("sep", "; ")).join(p.html for p in ps))
    if f == "list":
        return _list(reg, ctx, spec)
    if f == "name":
        v = ctx.key if spec.get("key") else ctx.get(ptr)
        srcs = [] if spec.get("key") else [ctx.src(ptr)]
        return Slot(reg.names.get(v, v), srcs, "name")
    # "" is the current list item itself (_Ctx.get), not an absent pointer
    v = ctx.get(ptr, _MISSING) if ptr is not None else None
    if ptr and f in ("pct", "pts", "p", "peq", "usd", "n", "rng") and (
            is_absent(v) or (spec.get("absent_if") and
                             pred(ctx, spec["absent_if"]))):
        return _absent_slot(reg, ctx, spec.get("absent_ptr", ptr))
    src = [ctx.src(ptr)] if ptr is not None else []
    if f == "n":
        return Slot("%d" % v, src, "n")
    if f in ("txt", "date"):
        return Slot(str(v), src, f)
    if f == "tok":
        return Slot(derive.DERIVATIONS["D-13"]["token_head"](v) or str(v),
                    src, "tok", tok=True)
    if f == "absent_words":
        return Slot(absent_token(reg, v)[1], src, "absent_words")
    if f == "gate":
        m = re.search(r"GATE-G[0-9]+", v if isinstance(v, str) else "")
        if not m:
            raise Refusal("no GATE token at %s" % ptr)
        return Slot(m.group(0), src, "gate")
    if f == "sole_key":
        if not (isinstance(v, dict) and len(v) == 1):
            raise Refusal("%s is not a single-key object" % ptr)
        return Slot(next(iter(v)), src, "sole_key")
    if f == "count":
        return Slot("%d" % len(v), src, "count")
    if f == "counts":
        c = derive.DERIVATIONS["D-4"]["counts"](v, spec["key"])
        return Slot(_join(["%d %s" % (c[k], k) for k in sorted(c)]), src,
                    "counts")
    if f == "dcount":
        vals = keys_of(ctx, [spec["over"]])
        c = derive.DERIVATIONS["D-4"]["counts"](
            [{"r": x} for x in vals], "r")
        if set(c) != {spec["value"]}:
            raise Refusal("D-4 counts at %s are %r, not only %r"
                          % (spec["over"], c, spec["value"]))
        return Slot("%d" % c[spec["value"]],
                    [ctx.src(spec["over"].split("/*")[0])], "dcount")
    if f == "pct":
        d = _gov_decimals(ctx, spec.get("gov"), ptr)
        return Slot(D2["pct"](v, d), src, "pct@%d" % d)
    if f == "pts":
        d = _gov_decimals(ctx, spec.get("gov"), ptr)
        return Slot(D2["pts"](v, d), src, "pts@%d" % d)
    if f == "rng":
        d = _gov_decimals(ctx, spec.get("gov", ptr))
        return Slot(D2["rng"](v["lo_ppm"], v["hi_ppm"], d,
                              spec.get("unit", "pct")), src,
                    "rng@%d" % d)
    if f == "ivphrase":
        return Slot(iv_phrase(reg, v), src, "ivphrase")
    if f == "p":
        return Slot(D2["p"](v), src, "p")
    if f == "peq":  # "= 0.84" or "< 0.01" — never "= < 0.01"
        t_ = D2["p"](v)
        return Slot(t_ if t_.startswith("<") else "".join(("= ", t_)), src,
                    "peq")
    if f == "usd":
        return Slot(D2["usd"](v), src, "usd")
    if f == "rel":
        a, b = ctx.get(spec["a"]), ctx.get(spec["b"])
        return Slot(derive.DERIVATIONS["D-9"]["rel_change"](a, b),
                    [ctx.src(spec["a"]), ctx.src(spec["b"])], "D-9")
    raise Refusal("slot fmt %r unregistered" % f)


def iv_phrase(reg, iv):
    """The kind→phrase map; the level only from a pointer (REQ-LB-105).
    A degenerate interval never renders as an interval."""
    if is_absent(iv):
        raise Refusal("a degenerate or absent interval never renders as "
                      "an interval")
    m = reg.doc["interval_phrases"].get(iv.get("kind"))
    if m is None:
        raise Refusal("interval kind %r has no registered phrase"
                      % iv.get("kind"))
    lvl = iv.get("level_ppm")
    if isinstance(m, dict):
        m = m["with_level"] if isinstance(lvl, int) else m["without_level"]
    if "{L}" in m:
        if not isinstance(lvl, int):
            raise Refusal("interval phrase needs a level the packet lacks")
        m = m.replace("{L}", D2["pct"](lvl, 0)[:-1])
    return m


def _list(reg, ctx, spec):
    items = _quant(ctx, spec)
    rendered, first = [], None
    for c in items:
        if spec.get("where") and not pred(c, spec["where"]):
            continue
        if spec.get("unless") and pred(c, spec["unless"]):
            continue
        sl = {}
        absent = False
        for n, s in spec.get("slots", {}).items():
            r = slot(reg, c, s, sl)
            if r is not None and r.fmt in ("absent",):
                absent = True
            sl[n] = r
        if absent and spec.get("absent"):
            bad = next(s for n, s in spec["slots"].items()
                       if sl[n].fmt == "absent")
            ent = _absent_slot(reg, c, bad.get("absent_ptr", bad["ptr"]),
                               spec["absent"], sl)
        else:
            ent = _fill(spec["item"], sl, c)
        if first is None:
            first = c
        rendered.append(ent)
    if not rendered:
        return Slot("", [], "list", "")
    texts = [r.text for r in rendered]
    htmls = [r.html for r in rendered]
    srcs = [x for r in rendered for x in r.srcs]
    same = spec.get("same")
    if same and len(set(texts)) == 1 and len(texts) > 1:
        form = same["2"] if len(texts) == 2 else same["n"]
        out = _fill(form, {"v": rendered[0]}, ctx)
        out.srcs = srcs
        return out
    forms = spec.get("forms")
    extra = {}
    if spec.get("ref"):
        extra["ref"] = slot(reg, ctx, spec["ref"])
    if forms:
        key = "1" if len(texts) == 1 else ("2" if len(texts) == 2 else "n")
        mp = dict(extra)
        mp.update(items=Slot(_join(texts), srcs, "list",
                             _join(htmls)))
        if len(texts) == 2:
            mp.update(a=rendered[0], b=rendered[1])
        out = _fill(forms[key], mp, ctx)
        out.srcs = srcs
        return out
    joined = Slot(_join(texts, spec.get("conj", "and")), srcs, "list",
                  _join(htmls, spec.get("conj", "and")))
    if spec.get("tail"):
        mp = {"items": joined,
              "be": Slot("was" if len(texts) == 1 else "were", [], "word")}
        if spec.get("tok_ptr"):
            tv = first.get(spec["tok_ptr"])
            mp["tok"] = Slot(derive.DERIVATIONS["D-13"]["token_head"](tv)
                             or tv, [first.src(spec["tok_ptr"])], "tok",
                             tok=True)
        joined = _fill("{items}" + spec["tail"], mp, ctx)
    pre, suf = spec.get("prefix", ""), spec.get("suffix", "")
    return Slot("".join((pre, joined.text, suf)), joined.srcs or srcs,
                "list", "".join((ESC(pre), joined.html, ESC(suf))))


class Sentence(object):
    def __init__(self, tpl, sha, role, cls, slots, text, html_):
        self.tpl, self.sha, self.role, self.cls = tpl, sha, role, cls
        self.slots, self.text, self.html = slots, text, html_

    def plain_object(self):
        """REQ-LB-114: the site-data ``plain`` object."""
        return {"class": dict(self.cls), "role": self.role,
                "slots": [{"fmt": s.fmt, "name": n,
                           "src": ["%s#%s" % (r["path"], r["ptr"])
                                   for r in s.srcs],
                           "text": s.text}
                          for n, s in self.slots],
                "text": self.text, "tpl": self.tpl,
                "tpl_sha": self.sha}

    def srcs(self):
        flat = [r for _, s in self.slots for r in s.srcs]
        return [r for i, r in enumerate(flat) if r not in flat[:i]]


def doc_of(reg, inp):
    """One role's rendering document: the input's allowlisted view."""
    return {"doc": allowed_view(reg, inp.schema, inp.doc), "path": inp.path,
            "sha256": inp.sha256, "fixture": inp.fixture,
            "schema": inp.schema}


def _docs(reg, block, inputs, records):
    docs = {}
    for role, iid in block["inputs"].items():
        inp = inputs.get(iid)
        if inp is None:
            return None  # an unpinned input: the block does not render
        docs[role] = doc_of(reg, inp)
    for role, iid in block.get("optional", {}).items():
        inp = inputs.get(iid)  # R9.7: None → its 'wants' templates omitted
        docs[role] = None if inp is None else doc_of(reg, inp)
    for role, iid in block.get("records", {}).items():
        rec = records.get(iid) if records else None
        docs[role] = rec  # None → record-bound templates are omitted
    return docs


def binds_of(ctx, spec):
    out = {}
    for n, b in (spec or {}).items():
        if isinstance(b, str):
            out[n] = ctx.get(b)
        elif "find" in b:
            arr, field, want = b["find"]
            target = ctx.get(want)
            idx = [i for i, it in enumerate(ctx.get(arr))
                   if isinstance(it, dict) and it.get(field) == target]
            if len(idx) != 1:
                raise Refusal("bind %s: %d matches" % (n, len(idx)))
            out[n] = idx[0]
        elif "param" in b:
            out[n] = ctx.binds.get(n, b["param"])  # caller's param wins
        ctx.binds.update(out)
    return out


def render_template(reg, tid, docs, params=None, check_branch=True,
                    form="string"):
    """Render one template over role-named docs → Sentence. Raises
    Refusal on a lattice violation, a banned phrase or a restates
    binding the packet does not carry. ``form`` "short" renders the
    registered @short variant (REQ-LE-114; R8.12) from the same slots."""
    t = dict(reg.templates[tid], string=reg.templates[tid][form])
    ctx = _Ctx(docs, params or {})
    binds_of(ctx, t.get("bind"))
    if check_branch and "when" in t and not pred(ctx, t["when"]):
        raise Refusal("template %s: branch predicate does not hold" % tid)
    cls = t["class"]
    for c in t["clauses"]:
        if c.get("some"):
            # an existential clause ("some member was separated") is
            # licensed by any item at or above its class
            v = ctx.get(c["src"], [])
            its = [_rule_a(reg, _Ctx(ctx.docs, ctx.binds, item=x))
                   for x in (v if isinstance(v, list) else [v])]
            ceil = c["A"] if any(a_le(c["A"], x) for x in its) else \
                "/".join(sorted(set(its))) or "A0"
        else:
            ceil = ceiling(reg, ctx, c["src"])
        if not a_le(c["A"], ceil):
            raise Refusal("template %s: clause %s exceeds the %s ceiling "
                          "of %s (no-promotion)" % (tid, c["A"], ceil,
                                                     c["src"]))
    ec = e_ceiling(reg, ctx)
    if E_LEVELS.index(cls["E"]) > E_LEVELS.index(ec):
        raise Refusal("template %s: E %s exceeds %s" % (tid, cls["E"], ec))
    vc = "fixture" if any(d and d.get("fixture") for d in docs.values()) \
        else "recorded"
    if V_LEVELS.index(cls["V"]) > V_LEVELS.index(vc):
        raise Refusal("template %s: V %s exceeds %s" % (tid, cls["V"], vc))
    pc = "external" if docs["main"]["schema"] == \
        "hh-external-reference/1" else "hh"
    if cls["P"] != pc:
        raise Refusal("template %s: P %s != %s" % (tid, cls["P"], pc))
    for r in t.get("restates", []):
        v = ctx.get(r["ptr"], _MISSING)
        if not (isinstance(v, str) and r["phrase"] in v):
            raise Refusal("template %s: restated %r is not carried by %s"
                          % (tid, r["phrase"], r["ptr"]))
    sl = {}
    for n in _SLOT.findall(t["string"]):
        sl[n] = slot(reg, ctx, t["slots"][n], sl)
    for n, spec in t["slots"].items():  # plural after its target
        if spec["fmt"] == "plural" and n in sl:
            sl[n] = slot(reg, ctx, spec, sl)
    whole = _fill(t["string"], sl, ctx)
    scan = derive.DERIVATIONS["D-12"]["sentence"](
        t["string"], {n: " " if s.tok else s.text for n, s in sl.items()
                      if n in _SLOT.findall(t["string"])})
    errs = banned_errors(reg, scan, external=cls["P"] == "external")
    errs.extend(class_word_errors(reg, cls, scan))
    if errs:
        raise Refusal("template %s: %s" % (tid, "; ".join(errs)))
    shtml = "".join(_slot_html(p, sl[p]) if is_slot else ESC(p)
                    for is_slot, p in _alt(_SLOT.split(t["string"])))
    return Sentence(tid, reg.sha(tid), t["role"], cls,
                    [(n, sl[n]) for n in dict.fromkeys(
                        _SLOT.findall(t["string"]))],
                    whole.text, shtml)


def _alt(parts):
    """(is_slot, piece) over a split template: literal and slot pieces
    alternate, starting with a literal."""
    return zip(itertools.cycle((False, True)), parts)


def _slot_html(name, s):
    if s.tok:
        return _tok_html(s).replace(' data-slot="item-tok"',
                                    ' data-slot="%s"' % ESC(name), 1)
    if s.fmt in ("lit", "word", "plural"):
        return '<span class="slot" data-slot="%s">%s</span>' % (
            ESC(name), s.html)
    if len(s.srcs) == 1 and s.fmt not in ("composite", "list", "parts",
                                          "absent"):
        r = s.srcs[0]
        return ('<span class="slot" data-slot="%s" data-src="%s#%s" '
                'data-sha="%s" data-pfmt="%s">%s</span>'
                % (ESC(name), ESC(r["path"]), ESC(r["ptr"]),
                   ESC(r["sha256"]), ESC(s.fmt), s.html))
    return '<span class="slot" data-slot="%s" data-inputs="%s">%s</span>' \
        % (ESC(name), ESC(" ".join("%s#%s" % (r["path"], r["ptr"])
                                   for r in s.srcs)), s.html)


def select(reg, alts, docs, params=None):
    """The unique alternative whose branch holds; record-bound
    templates whose record is absent are omitted (REQ-LB-134)."""
    live = []
    for tid in alts:
        t = reg.templates[tid]
        if any(docs.get(r) is None for r in [*t.get("needs", []),
                                             *t.get("wants", [])]):
            continue
        ctx = _Ctx(docs, params or {})
        binds_of(ctx, t.get("bind"))
        if "when" not in t or pred(ctx, t["when"]):
            live.append(tid)
    # R9.7: a later version over its optional inputs supersedes the
    # earlier one, which stays registered and unedited (REQ-LB-134)
    gone = {reg.templates[t].get("supersedes") for t in live}
    live = [t for t in live if t not in gone]
    if len(live) > 1:
        raise Refusal("ambiguous branches %s" % live)
    return live[0] if live else None


def render_block(reg, block_id, inputs, records=None, with_records=True,
                 form="string"):
    """The block's headline + details (≤ 3), or None when an input is
    unpinned or a fixture (the plain layer reads recorded inputs only).
    ``with_records`` False skips record-bound details (site-data);
    ``form`` "short" yields the selected templates' @short variants
    only (R8.12)."""
    b = reg.blocks[block_id]
    docs = _docs(reg, b, inputs, records)
    if docs is None or docs["main"]["fixture"]:
        return None
    head = select(reg, b["headline"], docs)
    if head is None:
        raise Refusal("block %s: no headline branch holds" % block_id)
    out = [head]
    for alts in b.get("details", []):
        if not with_records and any(reg.templates[t].get("needs")
                                    for t in alts):
            continue
        tid = select(reg, alts, docs)
        if tid is not None:
            out.append(tid)
    return [render_template(reg, tid, docs, form=form) for tid in out
            if reg.templates[tid].get(form) is not None]


def block_html(block_id, sents, verbatim="", record=""):
    """``<section data-result>`` with its plain region; ``verbatim`` (the
    §8.8 pair) sits between the headline and the details (note 47 F12);
    ``record`` (the block's Full record) closes it (REQ-LB-121); R8.15
    gives the section ``id="result-<block>"``, the target of the home
    findings cards' links (REQ-LB-129)."""
    ps = ['<p class="plain" data-role="%s" data-tpl="%s" '
          'data-tpl-sha="%s">%s</p>' % (s.role, ESC(s.tpl), s.sha, s.html)
          for s in sents]
    return ('<section class="result" data-result="%s" id="result-%s"><div '
            'class="plain-region">%s</div>%s<div class="plain-region">%s'
            '</div>%s</section>'
            % (ESC(block_id), ESC(block_id), ps[0], verbatim,
               "".join(ps[1:]), record))


def publication_records(root, inputs, publications):
    """input id → the first committed publication record pinning it
    (its doc, path and sha) — the ``_publication_dating`` rule."""
    out = {}
    for iid, inp in inputs.items():
        pin = sorted((d.get("recorded_at", ""), rel, d)
                     for rel, d in publications
                     if any(isinstance(i, dict) and i.get("path") == inp.path
                            for i in d.get("inputs", [])))
        if pin:
            _, rel, d = pin[0]
            raw = (Path(root) / rel).read_bytes()
            out[iid] = {"doc": d, "path": rel, "fixture": False,
                        "schema": d.get("schema", ""),
                        "sha256": hashlib.sha256(raw).hexdigest()}
    return out


def record_bound(root, inputs, publications):
    """{block id: [Sentence]} — the record-bound details (a publication-
    record slot) rendered from the committed records; these are page-
    time sentences, outside site-data (ADR-0463 decision 3)."""
    reg = load(root)
    by_id = {i.id: i for i in inputs}
    recs = publication_records(root, by_id, publications)
    out = {}
    for bid in sorted(reg.blocks):
        full = render_block(reg, bid, by_id, recs) or []
        bound = [s for s in full if reg.templates[s.tpl].get("needs")]
        if bound:
            out[bid] = bound
    return out


def readme_findings(plain_body, bound=None):
    """The docs/launch export (REQ-LB-130): each site-data plain sentence
    verbatim with its template id, then the record-bound details from
    the committed publication records — quoted, never paraphrased."""
    lines = []
    for bid in sorted(plain_body.get("blocks", {})):
        blk = plain_body["blocks"][bid]
        for o in [blk["headline"], *blk.get("details", [])]:
            v = o["value"]
            lines.append("- %s  <!-- %s · %s -->" % (v["text"], bid, v["tpl"]))
    for bid, sents in sorted((bound or {}).items()):
        for s in sents:
            lines.append("- %s  <!-- %s · %s · record-bound -->"
                         % (s.text, bid, s.tpl))
    return "\n".join(lines) + "\n"
