#!/usr/bin/env python3
"""build.py — R6.5 (F2-b + F2-e) site generator.

Reads only the committed packets named in
``scripts/site/config/inputs.json`` (never globbed — REQ-XF-119),
projects them into the generated, committed ``hh-site-data/1`` layer at
``docs/results/site-data/`` (canonical JSON, integer units, per-value
provenance, derivations D-1…D-8 only — REQ-XF-120/121/122/125), and
renders the phase-1 and always-present pages of §9.2 through the R6.4
shell and components (one renderer — CC1).

    python3 scripts/site/build.py --emit       write site-data in place
    python3 scripts/site/build.py --check      rebuild & byte-compare (drift)
    python3 scripts/site/build.py --out DIR    render the site tree
    python3 scripts/site/build.py --out DIR --profile public
        render the deployable profile: a phase's pages only where a
        committed hh-site-publication/1 record pins its exact input set
        (REQ-XF-128/129); the public profile refuses fixture-labelled
        values, the internal-preview banner, private dataset paths and
        an input-set mismatch (REQ-XF-142)
    python3 scripts/site/build.py --inputs-overlay FILE --out DIR
        internal-only preview of an input-set change (REQ-LB-320): the
        hh-site-inputs-overlay/1 FILE adds/replaces/removes named inputs
        in memory; every page carries the INTERNAL PREVIEW marker that
        the public scan refuses; refused with --profile public, --check
        and an --emit into the committed site-data directory
    python3 scripts/site/build.py --readme-findings
        print the generated plain sentences of the committed site-data
        verbatim (R8.10, REQ-LB-130) — the one quotation source for docs
        and launch text; it reads site-data, never re-renders
    python3 scripts/site/build.py --result-blocks
        rewrite every <!-- result:<id>:begin/end --> (and findings) block
        of the reader-set docs from that export (R8.19, REQ-LC-258);
        --check reports their drift
    python3 scripts/site/build.py --glossary-md [PATH]
        rewrite only the <!-- glossary:begin/end --> block of
        docs/glossary.md (or PATH) from scripts/glossary.json (R8.11,
        REQ-LB-123); --check also lints the glossary and reports the
        block's drift
    python3 scripts/site/build.py --export-figures [DIR]
        write the data-bearing docs figures (R8.14: chart (d) as a
        light/dark SVG pair, shrinkage-{light,dark}.svg; R8.28 adds
        rates-p2-external-* and spend-p4c-*, phasefigs.FIGS) from the
        committed site-data into DIR (default docs/assets/generated/) — the hook
        R8.20 commits and drift-checks (REQ-LC-238): --check fails when
        a committed file there differs from a fresh export, is missing or
        is not an export

Deterministic: no wall clock, no network. Exit 0 green; 1 a check or
render failed; 2 usage or malformed input (unknown schema, missing
input, globbed path, hygiene refusal).

Minimum Python: declared floor in ``hhsite.MIN_PYTHON`` (3.9); the stdlib
import audit lives in tests/test_sitedata.py (AC-9.3-1).
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent
ROOT = SITE.parent.parent
sys.path.insert(0, str(SITE))

from hhsite import packets, project, publication, values  # noqa: E402

SITE_DATA_DIR = ROOT / "docs" / "results" / "site-data"
MIN_PYTHON = (3, 9)


def check_python():
    if sys.version_info < MIN_PYTHON:
        raise values.Refusal(
            "python %s below declared floor %s"
            % (sys.version.split()[0], ".".join(str(x) for x in MIN_PYTHON)))


def emit_bodies(repo_root=ROOT, cfg_path=None, overlay=None):
    """Load named inputs and project every site-data file body.
    Returns {file_name: canonical_json_text}. ``cfg_path`` lets the
    test batteries project the declared-fixture spelling of a sealed
    input while the committed config names its frozen record;
    ``overlay`` previews an input-set change (REQ-LB-320)."""
    cfg, inputs = packets.load_inputs(
        cfg_path or SITE / "config" / "inputs.json", repo_root,
        overlay=overlay)
    digest = packets.inputs_digest(inputs)
    by_id = {i.id: i for i in inputs}
    bodies = {}
    for name, (fn, ids) in sorted(project.FILES.items()):
        bodies[name] = fn([by_id[k] for k in
                           project.consumed_ids(ids, by_id)])
    bodies["manifest.json"] = project.manifest(inputs, digest)
    bodies["changelog.json"] = project.changelog(
        inputs, values.GENERATOR_VERSION)

    out = {}
    for name, body in bodies.items():
        consumed = [by_id[k] for k in project.consumed_ids(
            dict(project.FILES)[name][1], by_id)] \
            if name in project.FILES else inputs
        env = values.envelope(name, body, packets.input_rows(consumed),
                              digest)
        errs = values.validate(env)
        if errs:
            raise values.Refusal("site-data %s failed schema: %s"
                                 % (name, errs[0]))
        text_ = values.canonical(env)
        values.check_hygiene(text_, name)
        out[name] = text_
    return inputs, digest, out


PREVIEW_FILE = "INTERNAL-PREVIEW.txt"


def load_overlay(path):
    """(document, preview id) of an --inputs-overlay FILE; the id names
    the file's sha256 so a preview tree says exactly what it previews."""
    try:
        raw = Path(path).read_bytes()
        doc = json.loads(raw)
    except (OSError, ValueError) as e:
        raise values.Refusal("inputs overlay %s unreadable: %s" % (path, e))
    return doc, "inputs overlay sha256:%s" % hashlib.sha256(raw).hexdigest()


def _touches_committed(path):
    """True when ``path`` is the committed site-data directory, inside it,
    or an ancestor of it (an --out there would be rmtree'd and rebuilt)."""
    p, sd = Path(path).resolve(), SITE_DATA_DIR.resolve()
    return p == sd or sd in p.parents or p in sd.parents


def overlay_refusal(args):
    """REQ-LB-320's refusals: an overlay never reaches the public profile,
    the drift check or the committed site-data directory (nor a path
    inside or above it)."""
    if args.profile == "public":
        return "--inputs-overlay is internal-only: refused with " \
               "--profile public"
    if args.check:
        return "--inputs-overlay is a preview: refused with --check " \
               "(the drift leg compares the committed input set)"
    if args.emit and _touches_committed(args.site_data):
        return "--inputs-overlay refuses --emit into the committed " \
               "site-data directory %s (or a path inside or above it)" \
               % SITE_DATA_DIR.relative_to(ROOT)
    if args.out and _touches_committed(args.out):
        return "--inputs-overlay refuses --out at, inside or above the " \
               "committed site-data directory %s" \
               % SITE_DATA_DIR.relative_to(ROOT)
    return None


def run_emit(dest=SITE_DATA_DIR, overlay=None, preview=None):
    _, _, bodies = emit_bodies(overlay=overlay)
    dest = Path(dest)
    if preview is not None and _touches_committed(dest):
        raise values.Refusal("an inputs-overlay preview never writes the "
                             "committed site-data directory")
    dest.mkdir(parents=True, exist_ok=True)
    for name in sorted(bodies):
        (dest / name).write_text(bodies[name])
    if preview is not None:
        (dest / PREVIEW_FILE).write_text(
            "INTERNAL PREVIEW — %s; not a publication\n" % preview)
    return sorted(bodies)


def run_check(dest=SITE_DATA_DIR):
    """The drift leg: a rebuild byte-equals the committed layer."""
    _, _, bodies = emit_bodies()
    dest = Path(dest)
    drift = []
    for name in sorted(bodies):
        f = dest / name
        if not f.is_file():
            drift.append("%s (missing)" % name)
        elif f.read_text() != bodies[name]:
            drift.append(name)
    committed = {p.name for p in dest.glob("*.json")} if dest.is_dir() \
        else set()
    for name in sorted(n for n in committed if n not in bodies):
        drift.append("%s (stale)" % name)
    return drift


FIGURES_DIR = ROOT / "docs" / "assets" / "generated"


def figures_drift(dest=FIGURES_DIR, site_data=SITE_DATA_DIR):
    """REQ-LC-238 (R8.20): the docs' data figures equal a fresh
    ``--export-figures`` of the committed site-data, byte for byte, and
    the directory holds nothing else — a hand-drawn or hand-edited file
    there is drift."""
    from hhsite import phasefigs
    srcs = [Path(site_data) / n for n in phasefigs.EXPORT_INPUTS]
    missing = [str(s) for s in srcs if not s.is_file()]
    if missing:
        return ["assets/generated: no %s to export from" % ", ".join(missing)]
    want = phasefigs.export_figures({s.name: s.read_text() for s in srcs})
    dest = Path(dest)
    drift = []
    for name in sorted(want):
        f = dest / name
        if not f.is_file():
            drift.append("assets/generated/%s (missing)" % name)
        elif f.read_text() != want[name]:
            drift.append("assets/generated/%s" % name)
    have = {p.name for p in dest.iterdir()
            if p.is_file() and not p.name.startswith(".")} \
        if dest.is_dir() else set()
    for name in sorted(n for n in have if n not in want):
        drift.append("assets/generated/%s (not an export)" % name)
    return drift


def load_publications(inputs, repo_root=ROOT, preview=False):
    """Committed hh-site-publication/1 records, validated. A malformed
    record refuses (fail closed); the operative record — the head of
    each phase's supersession chain — must pin the phase's exact
    current input set or the public build refuses (REQ-XF-129).
    Superseded records are append-only history: they pin the input set
    they published, never the current one (R6.54 — the executed-W4
    frozen packets supersede the R6.50 pins). A ``preview`` (the
    internal-only --inputs-overlay build) skips the pin comparison — it
    shows the input set a gate would decide, never a published one
    (note 49 F1)."""
    records, errors = publication.load_dir(repo_root)
    for e in errors:
        raise values.Refusal("publication record — %s" % e)
    if preview:
        return records
    superseded = publication.superseded_rels(records)
    for rel, doc in records:
        if rel in superseded:
            continue
        mism = publication.checked_pin_errors(rel, doc, inputs, repo_root)
        for e in mism:
            raise values.Refusal(
                "publication record %s does not pin the current input "
                "set: %s" % (rel, e))
    return records


def run_out(out_dir, profile="internal", overlay=None, preview=None):
    from hhsite import sitepages  # stage-2 renderer (F2-e)
    inputs, digest, bodies = emit_bodies(overlay=overlay)
    pubs = load_publications(inputs, preview=preview is not None)
    written = sitepages.build(out_dir, inputs, digest, bodies,
                              profile=profile, publications=pubs,
                              preview=preview)
    return written


def findings_export(site_data=SITE_DATA_DIR):
    """The --readme-findings text: site-data plain sentences plus the
    record-bound details (REQ-LB-130) — the one quotation source."""
    from hhsite import sentences
    body = json.loads((Path(site_data) / "plain.json").read_text())["body"]
    inputs, _, _ = emit_bodies()
    return sentences.readme_findings(
        body, sentences.record_bound(ROOT, inputs, load_publications(inputs)))


def main(argv=None):
    ap = argparse.ArgumentParser(prog="build.py")
    ap.add_argument("--emit", action="store_true",
                    help="write hh-site-data/1 into docs/results/site-data/")
    ap.add_argument("--check", action="store_true",
                    help="byte-compare a rebuild against committed site-data")
    ap.add_argument("--out", metavar="DIR",
                    help="render the site tree into DIR")
    ap.add_argument("--site-data", metavar="DIR", default=str(SITE_DATA_DIR),
                    help="site-data directory (default committed layer)")
    ap.add_argument("--profile", default="internal",
                    choices=("internal", "public"),
                    help="render profile: internal (all input content) or "
                         "public (publication-record-gated)")
    ap.add_argument("--readme-findings", action="store_true",
                    help="print the site-data plain sentences verbatim "
                         "for docs/launch text (REQ-LB-130)")
    ap.add_argument("--result-blocks", action="store_true",
                    help="rewrite the reader docs' generated result blocks "
                         "from the export (REQ-LC-258)")
    ap.add_argument("--glossary-md", nargs="?", metavar="PATH",
                    const=str(ROOT / "docs" / "glossary.md"),
                    help="regenerate the glossary block of docs/glossary.md "
                         "(or PATH) from scripts/glossary.json (REQ-LB-123)")
    ap.add_argument("--export-figures", nargs="?", metavar="DIR",
                    const=str(ROOT / "docs" / "assets" / "generated"),
                    help="write the docs figure SVG pairs from committed "
                         "site-data (R8.14; consumer R8.20)")
    ap.add_argument("--figures-dir", metavar="DIR", default=str(FIGURES_DIR),
                    help="with --check: the exported-figures directory to "
                         "compare (default docs/assets/generated/; R8.20)")
    ap.add_argument("--inputs-overlay", metavar="FILE",
                    help="internal-only preview of an input-set change "
                         "(hh-site-inputs-overlay/1; REQ-LB-320)")
    args = ap.parse_args(argv)
    try:
        check_python()
        overlay = preview = None
        if args.inputs_overlay:
            why = overlay_refusal(args)
            if why:
                raise values.Refusal(why)
            overlay, preview = load_overlay(args.inputs_overlay)
        did = False
        if args.readme_findings:
            sys.stdout.write(findings_export(args.site_data))
            did = True
        if args.result_blocks:
            from hhsite import docblocks
            bad = docblocks.sync_reader_docs(
                ROOT, findings_export(args.site_data))
            if any(r in b for b in bad for r in docblocks.REFUSE):
                raise values.Refusal("; ".join(bad))
            print("build: reader-doc result blocks current (%d rewritten)"
                  % len(bad))
            did = True
        if args.glossary_md:
            from hhsite import glossary
            why = glossary.sync_docs(glossary.load(ROOT), args.glossary_md)
            if why:
                raise values.Refusal(why)
            print("build: glossary block current in %s" % args.glossary_md)
            did = True
        if args.export_figures:
            from hhsite import phasefigs
            sd = {n: (Path(args.site_data) / n).read_text()
                  for n in phasefigs.EXPORT_INPUTS}
            out = Path(args.export_figures)
            out.mkdir(parents=True, exist_ok=True)
            for name, svg in sorted(phasefigs.export_figures(sd).items()):
                (out / name).write_text(svg)
                print("build: exported %s" % (out / name))
            did = True
        if args.emit:
            names = run_emit(args.site_data, overlay, preview)
            print("build: emitted %s (%d file(s))"
                  % (args.site_data, len(names)))
            did = True
        if args.check:
            drift = run_check(args.site_data)
            # R8.20 (REQ-LC-238): the exported docs figures
            drift.extend(figures_drift(args.figures_dir, args.site_data))
            # R8.11 (REQ-LB-123, REQ-LH-022): one glossary source — it
            # lints, and docs/glossary.md's generated block equals it
            from hhsite import glossary
            gwhy = glossary.sync_docs(
                glossary.load(ROOT), ROOT / glossary.DOCS_REL, check=True)
            if gwhy and not gwhy.startswith("n/a{"):
                drift.append(gwhy)
            elif gwhy:
                print("build: glossary block %s — R8.20 lands the page"
                      % gwhy)
            # R8.19 (REQ-LC-258): reader docs quote results only through
            # generated blocks equal to the export
            from hhsite import docblocks
            drift.extend(docblocks.sync_reader_docs(
                ROOT, findings_export(args.site_data), check=True))
            if drift:
                print("build: DRIFT — %s" % ", ".join(drift),
                      file=sys.stderr)
                return 1
            print("build: site-data drift check clean")
            did = True
        if args.out:
            from hhsite import sitepages
            written = run_out(args.out, args.profile, overlay, preview)
            print("build: %d page(s) into %s (%s profile), "
                  "tree sha256 %s"
                  % (len(written), args.out, args.profile,
                     sitepages.tree_sha256(args.out)))
            did = True
        if not did:
            ap.print_help()
            return 2
        return 0
    except values.Refusal as e:
        print("build: REFUSED — %s" % e.reason, file=sys.stderr)
        return 2
    except KeyError as e:
        print("build: malformed input — %r" % e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
