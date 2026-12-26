#!/usr/bin/env python3
"""register — scripts/claims/register.json (hh-claims-register/1; R8.12,
REQ-LE-116, REQ-LA-018, C-31; ADR-0465 decision 1). Generated from spec
Appendix B: ``--write`` rederives each row's spec columns (id, may-state,
names_claude_code, the K → CL map and stateable text, the NR categories,
the sha256 of every Appendix B row and of the B.2 list) and keeps the
authored binding columns (templates, sources, until, caveat, surfaces).
R8.21d (ADR-0477; REQ-LH-024): a manifest ``## Spec amendments applied``
line in the ``_AMEND`` form adds CL rows beside Appendix B's — the frozen
spec's bytes never change; each such row carries its ``amendment`` ADR.
``--check`` fails on any disagreement or schema error. The register
references templates by id and copies no rendered text or number.

    python3 scripts/claims/register.py --check | --write [ROOT]
"""
import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path

SCHEMA = "hh-claims-register/1"
REL = "scripts/claims/register.json"
# the launch spec by its logical path, opened through the hh-docs-relocation/1
# map (R8.30 moved it to docs/program/launch/, ADR-0460 D7; R9.5 resolves it
# through docs/build/tools/relocation.py instead of naming the physical path)
SPEC_REL = "docs/launch-spec.md"
MANIFEST_REL = "docs/tickets/00_MANIFEST.md"
_AMEND = re.compile(r"^- \d{4}-\d{2}-\d{2} · Appendix B\.1 \*\*(CL-\d\d(?:, "
                    r"CL-\d\d)*)\*\* \(amendment-line CL rows; `docs/"
                    r"launch-spec\.md` bytes unchanged.*? · after: (.*?) · "
                    r"may state (Y-label|Y|N) · approver: operator, GATE "
                    r"DECISIONS (\d{4}-\d{2}-\d{2}T[\d:]+Z) .*· (ADR-\d{4}) ")
LEDGER_REL = "docs/build/LEDGER.md"
SURFACES = ("readme", "reader", "write_up", "kit", "dataset_card",
            "github_description", "site", "post")
KIT_KINDS = ("kit", "github_description", "post")
DERIVATIONS = ("verbatim", "D-2.pct", "D-2.pts", "D-2.usd", "D-2.p",
               "phase-number", "count")  # count: R8.22a, ADR-0480
_HEX = re.compile(r"^[0-9a-f]{64}$")


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def _tool(name):
    """A stdlib module of docs/build/tools/ (relocation.py, gate_status.py),
    loaded by path from this checkout (CC1)."""
    f = Path(__file__).resolve().parents[2] / "docs/build/tools" / (name + ".py")
    spec = importlib.util.spec_from_file_location(name, f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def spec_path(root):
    """The launch spec's physical path under ``root`` (the logical
    ``SPEC_REL`` resolved through the relocation map)."""
    return Path(_tool("relocation").Resolver(str(root)).path(SPEC_REL))


def appendix(spec_text):
    """The spec columns of Appendix B: {claims, kit, nr, dnc sha}."""
    a = spec_text.index('<a id="appendix-b"></a>')
    lines = spec_text[a:spec_text.index('<a id="appendix-c"></a>', a)] \
        .split("\n")
    out, sect, dnc = {"claims": [], "kit": [], "nr": []}, None, []
    for ln in lines:
        m = re.match(r"^### B\.(\d)", ln)
        sect = m.group(1) if m else sect
        c = [x.strip() for x in re.split(r"(?<!\\)\|", ln)[1:-1]] \
            if ln.startswith("|") else []
        if sect == "1" and c and re.match(r"^CL-\d\d$", c[0]):
            out["claims"].append({
                "id": c[0], "may_state": c[6].split()[0],
                "names_claude_code": "Claude Code" in c[1],
                "spec_sha256": sha(ln)})
        elif sect == "3" and c and re.match(r"^K\d+$", c[0]):
            cl = re.search(r"\bCL-\d\d\b", c[2])
            out["kit"].append({"id": c[0], "cl": cl and cl.group(0),
                               "stateable": c[3], "spec_sha256": sha(ln)})
        elif sect == "4" and len(c) == 3 and c[0] != "category" \
                and not set(c[0]) <= set(":-"):
            out["nr"].append({"category": c[0], "spec_sha256": sha(ln)})
        elif sect == "2" and ln.strip() and not m:
            dnc.append(ln)
    out["do_not_claim_sha256"] = sha("\n".join(dnc))
    return out


def amendments(manifest_text):
    """CL spec columns from ``## Spec amendments applied`` lines."""
    sect = manifest_text.partition("\n## Spec amendments applied\n")[2]
    return [{"id": i, "may_state": m.group(3), "amendment": m.group(5),
             "approved": m.group(4), "spec_sha256": sha(ln),
             "names_claude_code": "Claude Code" in m.group(2)}
            for ln in sect.split("\n## ")[0].split("\n")
            for m in [_AMEND.match(ln)] if m for i in m.group(1).split(", ")]


def spec_rows(spec_text, manifest_text=""):
    """Appendix B's spec columns plus the amendment-line CL rows."""
    spec = appendix(spec_text)
    spec["claims"] += amendments(manifest_text)
    return spec


def _texts(root):
    m = Path(root) / MANIFEST_REL
    return (spec_path(root).read_text(),
            m.read_text() if m.is_file() else "")


def sync(doc, spec):
    """Apply the spec columns to ``doc``, keeping its binding columns."""
    for key, src, idk in (("claims", "claims", "id"), ("kit", "kit", "id"),
                          ("nr_categories", "nr", "category")):
        have = {r[idk]: r for r in doc.get(key, [])}
        doc[key] = [dict(have.get(s[idk], {}), **s) for s in spec[src]]
    doc["do_not_claim_sha256"] = spec["do_not_claim_sha256"]
    return doc


def lint(doc, root, templates=None):
    """Schema errors (REQ-LE-116): e.g. a CL row without a value source."""
    errs = [] if doc.get("schema") == SCHEMA else ["schema"]

    def need(ok, msg):
        if not ok:
            errs.append(msg)

    kit_cls = {k.get("cl") for k in doc.get("kit", [])}
    for r in doc.get("claims", []):
        w, sf = r.get("id", "?"), r.get("surfaces", [])
        need(re.match(r"^CL-\d\d$", w), "%s: id" % w)
        need(r.get("may_state") in ("Y", "Y-label", "N"), "%s: may_state" % w)
        need(r.get("sources"), "%s: no value source" % w)
        for s in r.get("sources", []):
            need(s.get("path") and str(s.get("pointer", "")).startswith("/")
                 and (s.get("sha256") is None or _HEX.match(s["sha256"]))
                 and s.get("derivation") in DERIVATIONS,
                 "%s: source %r" % (w, s))
        need(templates is None or set(r.get("templates", [])) <=
             set(templates), "%s: unknown template" % w)
        need(sf and set(sf) <= set(SURFACES), "%s: surfaces %r" % (w, sf))
        need(("kit" in sf) == (w in kit_cls), "%s: 'kit' iff a K row" % w)
        need(isinstance(r.get("caveat", []), list), "%s: caveat list" % w)
    ids = [r.get("id") for r in doc.get("claims", [])]
    need(len(ids) == len(set(ids)), "duplicate CL ids")
    for r in doc.get("claims", []):  # R8.21d: rows stated only as history
        need(set(r.get("regions", [])) <= {"history"}, "%s: regions" % r["id"])
    for r in doc.get("claims", []) + doc.get("kit", []):
        need(all(isinstance(c, dict) and len(c) == 1 and set(c) <=
                 {"gate", "pinned", "unit"} for c in r.get("until", [])),
             "%s: until %r" % (r.get("id"), r.get("until")))
    for k in doc.get("kit", []):
        need(k.get("cl") is None or k["cl"] in ids, "%s: cl" % k.get("id"))
        need((k.get("stateable") == "now") != bool(k.get("until")),
             "%s: conditions iff not stateable now" % k.get("id"))
    for n in doc.get("nr", []):
        need(re.match(r"^NR-\d\d$", n.get("id", "")) and n.get("record")
             and _HEX.match(n.get("sha256") or "") and all(
                 str(v.get("pointer", "")).startswith("/") and
                 v.get("derivation") in DERIVATIONS
                 for v in n.get("values", [])),
             "%s: an NR row cites a committed record, sha256 and values"
             % n.get("id"))
    return errs


def amend_errors(doc, root):
    """An amendment-line CL row names an ADR that exists and a GATE
    DECISIONS row of the ledger (R8.21d)."""
    f = Path(root) / LEDGER_REL
    rows = _tool("gate_status").decision_rows(f.read_text()) \
        if f.is_file() else None
    stamps = {r["date"] for r in rows or []}  # the one GATE DECISIONS reader
    return ["%s: amendment %s has no %s" % (r["id"], r["amendment"], what)
            for r in doc.get("claims", []) if r.get("amendment")
            for what, ok in (("ADR", list((Path(root) / "docs/adr").glob(
                r["amendment"] + "-*.md"))), ("GATE DECISIONS row %s" % r.get(
                    "approved"), r.get("approved") in stamps))
            if not ok]


def dump(doc):
    """One row per line, keys sorted — stable for review and drift."""
    def js(v):
        return json.dumps(v, sort_keys=True, ensure_ascii=False)
    return "{\n" + ",\n".join(
        " %s: [\n%s\n ]" % (js(k), ",\n".join("  " + js(x) for x in v))
        if isinstance(v, list) and v and isinstance(v[0], dict)
        else " %s: %s" % (js(k), js(v)) for k, v in sorted(doc.items())) \
        + "\n}\n"


def check(root, templates=None):
    """Schema lint + Appendix B agreement + a byte-stable dump."""
    raw = (Path(root) / REL).read_text()
    errs = lint(json.loads(raw), root, templates) + amend_errors(
        json.loads(raw), root)
    if dump(sync(json.loads(raw), spec_rows(*_texts(root)))) != raw:
        errs.append("register.json disagrees with spec Appendix B and its "
                    "amendment lines (run register.py --write and review "
                    "the diff)")
    return errs


def main(argv):
    root = Path(argv[2] if len(argv) > 2 else
                Path(__file__).resolve().parent.parent.parent)
    if argv[1:2] == ["--write"]:
        p = root / REL
        p.write_text(dump(sync(json.loads(p.read_text()),
                               spec_rows(*_texts(root)))))
        print("register: wrote %s" % REL)
        return 0
    if argv[1:2] != ["--check"]:
        print(__doc__.strip().split("\n")[-1], file=sys.stderr)
        return 2
    sys.path.insert(0, str(root / "scripts" / "site"))
    from hhsite import sentences
    errs = check(root, sentences.load(root).templates)
    for e in errs:
        print("register: FAIL %s" % e, file=sys.stderr)
    print("register: %s" % ("FAIL" if errs else "OK — agrees with spec "
                            "Appendix B; schema lint clean"))
    return 1 if errs else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
