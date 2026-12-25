#!/usr/bin/env python3
"""test_claims.py — R8.12 unit battery for scripts/claims/ (ADR-0465),
run in CI with test-check-claims-trace.sh. Legs: tokenizer (REQ-LE-118)
· weight (note 56 F4) · register (REQ-LE-116, REQ-LA-018) · imports
(REQ-LE-115, REQ-LH-044) · kit-lexicon (REQ-LE-124, one mutation per
phrase; REQ-LE-113) · site (decision 7, conditions) · census (REQ-LE-111)
· histpin (R8.21d, ADR-0477: one pin table, region parsing, exemption).
"""
import ast
import copy
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parent.parent
sys.path[:0] = [str(HERE), str(ROOT / "scripts" / "site"),
                str(ROOT / "scripts")]

import histpin as HP  # noqa: E402
import numerals as N  # noqa: E402
import register as RG  # noqa: E402
import trace as T  # noqa: E402
from hhsite import sentences as S  # noqa: E402

fails = []


def check(name, cond, msg):
    if not cond:
        fails.append(name)
        print("test_claims: FAIL [%s] %s" % (name, msg), file=sys.stderr)


def done(name, msg):
    if name not in fails:
        print("test_claims: ok [%s] %s" % (name, msg))


def vals(text):
    return [(n.cls, n.value) for p in N.paragraphs(text)
            for n in N.numerals(p.ntext)]


def leg_tokenizer():
    wrapped = "a difference of −1\npoint, an interval of 47–\n65% overall\n"
    got = vals(wrapped)
    check("tokenizer", got == [("pts", "−1"), ("pct", "47"), ("pct", "65")]
          and got != [(n.cls, n.value) for ln in wrapped.split("\n")
                      for n in N.numerals(ln)],
          "soft-wrapped numerals are extracted whole: %r" % got)
    want = {  # text → "cls value" tokens
        "47–65% interval; −7 to +6 points": "pct 47|pct 65|pts −7|pts 6",
        "adjusted p = 1, p < 0.01": "p =1|p <0.01",
        "$0.034 vs $0.057; k = 5 repeats, 2× faster":
            "usd 0.034|usd 0.057|k 5|x 2",
        "1,262 files, a 10-task tranche; 62.0%, 40 % lower":
            "n 1262|n 10|pct 62.0|pct 40",
        "5min 20GB 300ms 45s; 10x cheaper, 47pp, 12M tokens":
            "n 5|n 20|n 300|n 45|x 10|pts 47|n 12",
        "a 40-point lead, 40-percent; top-5, .5 point, $.50":
            "pts 40|pct 40|n 5|pts .5|usd .50"}
    for text, exp in want.items():
        got = "|".join("%s %s" % v for v in vals(text))
        check("tokenizer", got == exp, "%r → %r" % (text, got))
    excluded = ("GATE-G39 REQ-LE-111 ADR-0465 DF-R8.10-4 v0.2.0 2.4.6 "
                "glm-5.3-flash TB 2.1 Rust 1.94 2026-11-28 19:07Z 01aebdfd "
                "docs/build/x-2026.json https://x.com/a/123 hh-embed/1 "
                "Phase 2 P4-C V5 64-hex §8.8 #445 U+2212 localhost:8080 "
                "manifest row 357 x86_64 2nd")
    check("tokenizer", not vals(excluded), "exclusions: %r" % vals(excluded))
    md = ("Text `code 42` and [link 7](https://e.com/9) <!-- note 3 -->\n"
          "```\nfenced 5\n```\n```text claims\nkept 6\n```\n")
    check("tokenizer", vals(md) == [("n", "7"), ("n", "6")],
          "code spans, URLs, comments, undeclared fences: %r" % vals(md))
    p = N.paragraphs("a 1 <!-- cl:CL-04 --> b\n")[0]
    check("tokenizer", len(p.text) == len(p.ntext) and "cl:" in p.text
          and "cl:" not in p.ntext, "markers kept in text, blank in ntext")
    done("tokenizer", "soft wraps joined; F6 numeral and exclusion grammars")


def leg_weight():
    check("weight", (N.x_weight("a" * 280), N.x_weight("—–’"), N.x_weight(
        "−"), N.x_weight("see https://e.com/a/b"), N.x_weight(
        "see harnessharness.dev")) == (280, 3, 2, 27, 27), "v3 ranges: ASCII "
          "and U+2013/2014/2019 weigh 1, U+2212 2; a URL or domain 23")
    for t in S.load(ROOT).templates.values():  # the lint bound is looser
        check("weight", not t.get("short") or S.weighted_len(t["short"]) >=
              N.x_weight(t["short"]), "%s: weighted_len < x_weight" % t["id"])
    done("weight", "twitter-text v3; the @short lint bound ≥ the X count")


def leg_register():
    errs = RG.check(ROOT, S.load(ROOT).templates)
    check("register", errs == [], "real register: %s" % errs[:3])
    doc = json.loads((ROOT / RG.REL).read_text())
    spec = RG.appendix(RG.spec_path(ROOT).read_text())
    check("register", [c["id"] for c in spec["claims"]] ==
          ["CL-%02d" % i for i in range(1, 20)] and len(spec["kit"]) == 13,
          "Appendix B parse: CL-01…CL-19, K1…K13")
    bad = copy.deepcopy(doc)
    bad["claims"][0]["may_state"] = "Y"
    check("register", RG.dump(RG.sync(bad, RG.spec_rows(*RG._texts(
        ROOT)))) == RG.dump(doc),
          "--write restores a drifted spec column")
    for what, key, i, field, v in (
            ("a CL row without a source", "claims", 3, "sources", []),
            ("an NR row without a record pin", "nr", 0, "sha256", None),
            ("'kit' surface iff a K row", "claims", 3, "surfaces", ["site"]),
            ("a 'now' K row with conditions", "kit", 0, "until", [{}]),
            ("an unregistered derivation", "claims", 3, "sources",
             [dict(doc["claims"][3]["sources"][0], derivation="D-99")])):
        bad = copy.deepcopy(doc)
        bad[key][i][field] = v
        check("register", RG.lint(bad, ROOT), what)
    spec_t, man = RG._texts(ROOT)  # R8.21d: amendment-line CL rows
    added = RG.amendments(man)
    line = next((ln for ln in man.split("\n") if RG._AMEND.match(ln)), "")
    stray = copy.deepcopy(doc)
    stray["claims"].append(dict(doc["claims"][0], id="CL-98"))
    for what, d, m, ok in (
            ("an amendment-line CL row passes", doc, man, True),
            ("removing its amendment line fails", doc,
             man.replace(line + "\n", ""), False),
            ("a CL row with no B.1 row and no amendment line fails", stray,
             man, False)):
        check("register", (RG.dump(RG.sync(copy.deepcopy(d), RG.spec_rows(
            spec_t, m))) == RG.dump(d)) == ok and added and line, what)
    for k, v in (("amendment", "ADR-9999"), ("approved", "2000-01-01T00:00Z")):
        bad = copy.deepcopy(doc)
        bad["claims"][-1][k] = v
        check("register", RG.amend_errors(bad, ROOT) and not RG.amend_errors(
            doc, ROOT), "an amendment row without its ADR or GATE row")
    real, RG.amend_errors = RG.amend_errors, lambda d, r: ["x"]
    check("register", "x" in RG.check(ROOT), "--check runs amend_errors")
    RG.amend_errors = real
    for a, b in (("approver: operator,", "approver: agent,"), (" · ADR-0",
                 " · no ADR-0"), ("Appendix B.1", "Appendix B.4"), (
                 "`docs/launch-spec.md` bytes", "the spec bytes")):
        check("register", not RG.amendments("\n## Spec amendments applied"
                                            "\n" + line.replace(a, b, 1)),
              "a malformed amendment line adds no row (%s)" % b)
    dup = copy.deepcopy(doc)
    dup["claims"][1]["id"] = dup["claims"][0]["id"]
    check("register", "duplicate CL ids" in RG.lint(dup, ROOT), "dup ids")
    check("register", not any(x in (ROOT / RG.REL).read_text()
                              for x in ("58%", "47%", "0.034")),
          "the register copies no rendered number (REQ-LE-116)")
    done("register", "agrees with Appendix B; schema mutations fail")


_STDLIB = {"argparse", "ast", "copy", "datetime", "hashlib", "html", "json",
           "re", "subprocess", "sys", "tempfile", "collections", "pathlib",
           "importlib"}  # importlib: register.py loads docs/build/tools/ by path (R9.5)


def leg_imports():
    for f in sorted(HERE.glob("*.py")):
        for node in ast.walk(ast.parse(f.read_text())):
            for n in [a.name for a in node.names] if isinstance(
                    node, ast.Import) else [node.module or ""] if isinstance(
                    node, ast.ImportFrom) else []:
                check("imports", n.split(".")[0] in _STDLIB | {
                    "numerals", "register", "trace", "hhsite", "histpin"},
                    "%s imports %s (no new package)" % (f.name, n))
    src = (HERE / "trace.py").read_text()
    check("imports", "import numerals" in src and "derive" in src and
          "sentences" in src and not any(k in src for k in (
              "format(", "round(", ":.1f")), "trace uses the shared "
          "tokenizer and registered derivations, no second formatter")
    done("imports", "stdlib + hhsite only; one tokenizer (REQ-LH-044)")


def leg_kit_lexicon():
    au = T.Audit.__new__(T.Audit)
    au.S, au.lex = S, json.loads((ROOT / "scripts/claims-lexicon.json")
                                 .read_text())
    base = set(au.lex["banned"] + au.lex["record_banned"])

    def hits(text, kit):
        au.findings = []
        au.lexicon("t", text, kit)
        return au.findings

    for e in au.lex["kit_banned"]:
        d = e if isinstance(e, dict) else {"phrase": e}
        word = d["phrase"] + ("ed" if d.get("prefix") else "")
        near = {None: " ", "hf_": " the planted TB 2.1 fixture token hf_ "}\
            .get(d.get("near"), " the HF board ")
        check("kit-lexicon", hits("A%s%s here." % (near, word), True),
              "kit phrase %r not caught" % d["phrase"])
        # outside the kit only banned/record_banned/docs_banned may fire;
        # docs_banned (R8.19) overlaps kit_banned by design (ADR-0465 d5)
        check("kit-lexicon", d.get("near") or e in base or not [
            f for f in hits("A%s%s here." % (near, word), False)
            if not f[2].startswith("docs_banned ")],
            "%r fired outside the kit" % d["phrase"])
        check("kit-lexicon", not d.get("near") or not hits(
            "A %s here.%s" % (word, " x" * 150 + near), True),
            "%r fired beyond 200 characters" % d["phrase"])
    check("kit-lexicon", hits("The hf_ fixture token was a credential "
                              "exposure.", True), "exposure near hf_")
    check("kit-lexicon", hits("An hf_ token appeared.", True),
          "REQ-LE-113: hf_ must read as a planted fixture token")
    check("kit-lexicon", not hits("The leaderboard lists the observed-"
                                  "leader group.", True), "'leaderboard' "
          "and 'observed-leader' stay legal")
    done("kit-lexicon", "%d kit phrases, one mutation each; near-rules "
         "bounded by 200 characters" % len(au.lex["kit_banned"]))


def leg_site_and_conditions():
    tp = T.SiteText()
    tp.feed('<p>Rate <span data-src="x#/a">58%</span> over 10 tasks</p>'
            '<p class="plain" data-tpl="t">47%</p><blockquote '
            'class="verbatim">+4.5</blockquote><p title="3 notes">ok</p>'
            '<script>var x = 99;</script><p>first pass — 10 held-out</p>')
    got = [n.raw for f in tp.free for n in N.numerals(T._norm(f))]
    check("site", got == ["10", "3", "10"], "free numerals: %r" % got)
    au = T.Audit.__new__(T.Audit)
    au.findings, au.rows, au.root, au.heads, au.pins = [], [], ROOT, {
        "spend": None}, {}
    au.html_surface("s", "<p>first pass — 10 held-out</p><p>9 files</p>",
                    ["first pass — 10 held-out"])
    check("site", [f[0] for f in au.findings] == ["untraced"],
          "a registered label masks its numerals: %r" % au.findings)
    check("site", au.holds({"unit": "spend"}) and not au.holds(
        {"unit": "external"}) and au.holds({"gate": "GATE-G39"}) and not
        au.holds({"gate": "GATE-G0"}) and not au.holds(
        {"pinned": "docs/program/launch/launch-spec.md"}),
        "gate / unit / pinned")
    done("site", "generated regions, scripts and registered labels "
         "skipped; conditions read readouts, unit heads and pins")


def leg_census():
    doc = json.loads((ROOT / RG.REL).read_text())
    rec = json.loads((ROOT / doc["nr"][0]["record"]).read_text())
    sp = rec["split"]
    check("census", (rec["schema"], rec["headline"], sorted(sp), doc["nr"][
        0]["never_headline"]) == ("hh-line-census/1", False, ["generated",
        "other", "src", "tests"], True) and rec["totals"]["lines"] == sum(
        v["lines"] for v in sp.values()), "census record shape")
    done("census", "dated record with the src/tests split (Q-L64)")


def leg_histpin():
    import readerdocs as RD
    check("histpin", RD.HISTORY_SHA is HP.HISTORY_SHA and RD.HIST is HP.HIST
          and RD.history_paras is HP.history_paras, "readerdocs reads the "
          "one pin table (CC1)")
    st = (ROOT / HP.HISTORY_AT[1]).read_text()
    reg = HP.HIST.search(st).group(0)
    check("histpin", HP.history_paras(["a", "", "### h", "b", "c"]) ==
          ["a", "b\nc"] and HP.region_lines("<!-- b -->\nx\n<!-- e -->")
          == ["x"], "paragraphs split on blank lines and headings")
    edited = reg.replace("\n\n", "\n\nEdited.\n", 1)
    undated = reg.replace("### 2", "### Undated 2", 1)
    new_head = reg.replace("\n### 2", "\n### 2099-01-01 — 58%\n\n### 2", 1)
    on_begin = reg.replace("-->", "--> 58% better", 1)
    on_end = reg[:-len("<!-- history:end -->")] + "99%. <!-- history:end -->"
    check("histpin", HP.intact(HP.HISTORY_AT[1], reg) == "%s:%s" %
          HP.HISTORY_AT[:2] and not any(HP.intact(p, r) for p, r in [
              (HP.HISTORY_AT[1], x) for x in (edited, undated, new_head,
                                              on_begin, on_end)] + [
              ("docs/results/README.md", reg)]), "intact only as pinned: "
          "paragraphs, headings and both comment lines")
    au = T.Audit.__new__(T.Audit)
    text = "x\n" + reg + "\ny\n"
    out, ex = au.pinned_history(HP.HISTORY_AT[1], text)
    check("histpin", out.count("\n") == text.count("\n") and "<!--" not in
          out and ex == [{"lines": [2, 2 + reg.count("\n")], "pin": "%s:%s"
                          % HP.HISTORY_AT[:2]}] and au.pinned_history(
              HP.HISTORY_AT[1], "x\n" + edited)[0] == "x\n" + edited,
          "an intact region is blanked line for line, an edited one kept")
    done("histpin", "one pin table; regions exempt only while intact")


# R8.31a (ADR-0489): each new label, with another digit and bare, and
# the records the new NR rows cite against their live sources
R831A_LABELS = {"T3_BOUND_LABEL": ("bound 1", "bound 2"),
                "HH_ATTEMPT_1_LABEL": ("attempt 1", "attempt 2"),
                "BILLING_BOUND_LABEL": ("bound 10", "bound 11"),
                "BOUND_10_HEADING_LABEL": ("Bound 10", "Bound 11")}
NR04_TITLE = "Execution-surface replay record — phase 1 (TB-core 0.1.1, $0 oracle)"


def _manifests():
    """(name, published) per workspace member, read from the manifests
    with the stdlib only (CI's first python3 may predate tomllib)."""
    ws = (ROOT / "Cargo.toml").read_text()
    block = re.search(r"^members\s*=\s*\[(.*?)\]", ws, re.S | re.M).group(1)
    out = []
    for m in re.findall(r'"([^"]+)"', re.sub(r"#.*", "", block)):
        pkg = re.search(r"^\[package\]\s*$(.*?)(?=^\[|\Z)", (
            ROOT / m / "Cargo.toml").read_text(), re.S | re.M).group(1)
        out.append((re.search(r'^name\s*=\s*"([^"]+)"', pkg, re.M).group(1),
                    not re.search(r"^publish\s*=\s*false", pkg, re.M)))
    return out


def leg_r831a():
    from hhsite import sitepages as SP
    lex = json.loads((ROOT / "scripts/claims-lexicon.json").read_text())
    labels = [v for k, v in vars(SP).items() if k.endswith("_LABEL")
              and isinstance(v, str)] + [e.get("label", "") for e in lex.get(
                  "site_required", {}).get("entries", [])]

    def untraced(html):
        au = T.Audit.__new__(T.Audit)
        au.findings, au.rows = [], []
        au.html_surface("s", html, labels)
        return [r["token"] for r in au.rows]
    for name, (part, other) in R831A_LABELS.items():
        lab = getattr(SP, name)
        num = part.split()[-1]
        check("r831a", untraced("<p>%s</p>" % lab) == [] and untraced(
            "<p>%s</p>" % lab.replace(part, other)) == [other.split()[-1]]
            and untraced("<p>%s</p>" % num) == [num], "%s %r: masked as "
            "itself; another digit and the bare numeral stay untraced"
            % (name, lab))
    reg = {r["id"]: r for r in json.loads((ROOT / RG.REL).read_text())["nr"]}
    au = T.Audit.__new__(T.Audit)
    au.root, au.by_path = ROOT, {}
    check("r831a", au._resolve(reg["NR-04"]["record"], reg["NR-04"]["values"][
        0]["pointer"]) == [NR04_TITLE], "NR-04 re-pinned with its value "
        "unchanged")
    import readerdocs as RD
    lim = json.loads((ROOT / reg["NR-16"]["record"]).read_text())
    check("r831a", reg["NR-16"]["record"] == reg["NR-17"]["record"] and (
        lim["svg_max_kb"], lim["svg_max_bytes"], lim["mermaid_ceiling"]) == (
        RD.SVG_MAX // 1024, RD.SVG_MAX, RD.MERMAID_CEILING),
        "the reader-limits record equals readerdocs' live constants")
    cc = json.loads((ROOT / reg["NR-12"]["record"]).read_text())
    pkgs = _manifests()
    check("r831a", (cc["workspace"]["members"], cc["publish_set"]["names"],
                    cc["workspace"]["not_published"]) == (
        len(pkgs), sorted(n for n, pub in pkgs if pub),
        sorted(n for n, pub in pkgs if not pub)),
        "the crate-count record equals the workspace manifests")
    done("r831a", "%d labels mask only themselves; NR-04 value unchanged; "
         "minted records equal their live sources" % len(R831A_LABELS))


def main():
    for leg in (leg_tokenizer, leg_weight, leg_register, leg_imports,
                leg_kit_lexicon, leg_site_and_conditions, leg_census,
                leg_histpin, leg_r831a):
        leg()
    print("test_claims: %s" % ("FAIL" if fails else "OK"))
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
