"""histpin — the one pin table of dated history regions (R8.21d; ADR-0477;
CC1). check-reader-docs.sh's ``history`` leg and the claims trace import
it; neither restates it. A history region is ``<!-- history:begin -->`` …
``<!-- history:end -->``. Only docs/status.md's region is digest-pinned:
the twelve paragraphs of 844f199d L10–38 and L94–209 (REQ-LC-218), and
— for the trace only — its six dated headings as R8.19 wrote them.
"""
import hashlib
import re

HIST = re.compile(r"<!--\s*history:begin\s*-->.*?<!--\s*history:end\s*-->",
                  re.S)
_ENDS = (re.compile(r"<!--\s*history:begin\s*-->"),
         re.compile(r"<!--\s*history:end\s*-->"))
DATED_H3 = re.compile(r"### \d{4}-\d{2}-\d{2} — \S")
# REQ-LC-218: the dated paragraphs of docs/status.md at 844f199d (L10–38,
# L94–209), in order; re-derived from the blob whenever history is present
HISTORY_AT = ("844f199d", "docs/status.md", ((10, 38), (94, 209)))
HISTORY_SHA = (
    "67a6056e71989d189633e408f776b0b694656372f270f413770135a54204d7f0",
    "74144e9b4879ffc85123d30a3e7d520d28f4e03200370b74cc2f5b365d66ee89",
    "8a22b2d2090d743cb9f3803fcc691acffabd56a6fb55b1a1460c5291f7740873",
    "b72cfdf990073561b21336942c54e952b6ce366c47d8f400b66af7384889af9a",
    "6a00a3f1ece13546fe092725dc11d8ac638fdffd1c47fc1110dded3d9dad81fc",
    "302d851837e8ddfcc5198b3723b10dec551321ae7f78ea2b4d62c9a8b4c424b3",
    "9f6de1eb0c123c72bb2287d0d554ef9382dba0daa1c1f60f4ea2c804d314f650",
    "e051167e4025b6620b6fe9891a061b45bd413aa9e512c3b2851bd6fd37f53fa3",
    "327d60d020f051473ca65fc7a268c95069f96c8f1d72fb0b4b60a78e46bcd2ae",
    "67e3507755ff98c462d2ae7c9c40c18cf5d701f45beb4239067b841c02224fb2",
    "4a95d47b00d41415c277e321142323850f3c94cc3d9c134ac820a07f35e919c7",
    "42f65ef2e14c7bfdc41da5d5ede942a2b7519f54b9b323331f7f2cef8cd2bb1c",
)
# the History's dated H3 lines as f6f2bdb4 (R8.19) wrote them, in order:
# the trace exempts no heading text the pin does not hold (ADR-0477)
HISTORY_HEADS = (
    "ee8d08aa2deebf5e0d940c97609de8032701afc19af684ed378f228b52e1a34a",
    "e75cbf21d521f1351795f8d710de697ce9371745a069d032f65531e5c53c6d6e",
    "eaffca64bbb44018a480e54aa9944908c195f8b6b600bb6800ecab64ae66480c",
    "3ea7a610a4a9e62daffd52d5b98738dc72cd629416690c1284b184c42a048655",
    "0ce1d8a7d5223544c18d2de8cddbf9a64ef4d1c4397ac72783a9368d2f38dd20",
    "5b6f533fc3dfa099f874049a82735d76c5d3228bda3e6ae1201ded78e78fb606",
)
PINS = {HISTORY_AT[1]: (HISTORY_AT, HISTORY_SHA, HISTORY_HEADS)}


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def history_paras(lines):
    """Blocks split on blank lines and headings (headings excluded)."""
    out, buf = [], []
    for ln in lines + [""]:
        if not ln.strip() or ln.startswith("#"):
            if buf:
                out.append("\n".join(buf))
            buf = []
        else:
            buf.append(ln)
    return out


def region_lines(region):
    """The lines between a region's begin and end comment lines."""
    return region.split("\n")[1:-1]


def dated_heads(lines):
    """True iff every heading in ``lines`` is a dated H3 (§D2)."""
    return all(DATED_H3.match(x) for x in lines if x.startswith("#"))


def intact(path, region):
    """The pin ("<commit>:<path>") a region of ``path`` matches — its begin
    and end comments alone on their lines, every heading a dated H3, and
    its paragraph and heading digests equal to the pin table in order —
    else None: the region then reads as current text."""
    at, paras, heads = PINS.get(path, (None, None, None))
    rows, lines = region.split("\n"), region_lines(region)
    if at and len(rows) > 1 and all(rx.fullmatch(r.strip()) for rx, r in zip(
            _ENDS, (rows[0], rows[-1]))) and dated_heads(lines) and tuple(
            sha(p) for p in history_paras(lines)) == paras and tuple(
            sha(x) for x in lines if x.startswith("#")) == heads:
        return "%s:%s" % at[:2]
    return None
