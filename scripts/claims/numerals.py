"""numerals — the one claims tokenizer (R8.12; REQ-LE-118, REQ-LH-044;
note 56 F6 item 3; ADR-0465 decision 8). trace.py and R8.19's
check-reader-docs ``numbers`` leg import it; never copy it (CC1).
``paragraphs`` joins soft-wrapped Markdown and reduces links, emphasis,
tags, comments and undeclared fences; ``numerals`` applies the exclusion
grammar, then the numeral grammar; ``x_weight`` is X's count from the
twitter-text v3 config (read 2026-12-01).
"""
import re
from collections import namedtuple

Para = namedtuple("Para", "text ntext line heading")
Num = namedtuple("Num", "cls raw value start end")

MARKER = re.compile(r"<!--\s*cl:\s*([^>]*?)\s*-->")
COMMENT = re.compile(r"<!--.*?-->", re.S)
_FENCE = re.compile(r"^\s*(```|~~~)(.*)$")
_ITEM = re.compile(r"^\s*([-*+]|\d+[.)])\s+")
_HEAD = re.compile(r"^\s*#{1,6}\s+")
_LINK = re.compile(r"!?\[([^\]]*)\]\([^)]*\)|!?\[([^\]]*)\]\[[^\]]*\]")
_TAG = re.compile(r"</?[A-Za-z][^>]*>")
_EMPH = re.compile(r"\*\*|__|(?<![\w*])\*(?=\S)|(?<=\S)\*(?![\w*])")
_CODE = re.compile(r"`+([^`]*)`+")
URL = re.compile(r"https?://[^\s)>\]]+")
UNITS = (r"tasks?|attempts?|trials?|harness(?:es)?|crates?|lines?|files?|"
         r"members?|slots?|runs?|calls?|tokens?|flags?|posts?|characters?|"
         r"words?|minutes?|mins?|seconds?|secs?|ms|s|hours?|h|days?|weeks?|"
         r"[KMGT]i?B|configurations?|changes?|knobs?|tests?|sequences?|"
         r"repeats?|binaries|assets?|sizes?|cells?|arms?|variants?|levels?")
FUSED = r"min|x|k|M|pp|pts?|%s" % UNITS  # 5min, 20GB, 10x, 47pp
_N = r"(?:(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?|\.\d+)"
_S = r"(?<![\w$])[+\-−‐]?"
_GRAMMAR = [  # (class, pattern) — the first alternative wins
    ("rng", r"%s%s\s?(?:–|—|-|to)\s?[+\-−‐]?%s\s?(?P<ru>%%|(?:points?|pp|"
     r"pts?)\b)" % (_S, _N, _N)),
    ("usd", r"%s\$%s" % (_S, _N)),
    ("pct", r"%s%s(?:\s?%%|[\s-]percent\b)" % (_S, _N)),
    ("pts", r"%s%s[\s-]?(?:points?|pp|pts?)\b" % (_S, _N)),
    ("p", r"\bp\s?(?:=|<|≤|>|≥)\s?%s" % _N),
    ("k", r"\bk\s?=\s?%s" % _N),
    ("x", r"%s\s?(?:×|x\b)|×\s?%s" % (_N, _N)),
    ("n", r"%s%s(?=[\s-]?(?:%s)\b)" % (_S, _N, FUSED)),
    ("n", r"%s%s" % (_S, _N)),
]
_GRAM = re.compile("|".join("(?P<g%d>%s)" % (i, p)
                            for i, (_, p) in enumerate(_GRAMMAR)))
_EXCLUDE = re.compile("|".join((
    URL.pattern, r"\b[\w.-]+\.(?:com|org|io|ai|dev|net|md|json|sh|py|rs)\b"
    r"\S*", r"(?=\S*[A-Za-z])[\w.~-]*/[\w./#:-]+",  # paths, schema ids
    r"\b\d{4}-\d{2}-\d{2}(?:T[\d:.]+Z?)?", r"\b\d{1,2}:\d{2}(?::\d{2})?Z?",
    r"\bv?\d+\.\d+\.\d+(?:[-+.][\w.]+)?\b", r"\bv\d+(?:\.\d+)*\b",
    r"\b(?=[0-9a-f]*\d)(?=[0-9a-f]*[a-f])[0-9a-f]{7,64}\b",  # shas
    r"\b(?:localhost|127\.0\.0\.1|0\.0\.0\.0):\d+", r"\b[Pp]ort\s+\d+",
    r"§\s?\d+(?:\.\d+)*", r"#\d+", r"\b[Rr]ow\s+\d+[a-z]?\b",
    r"U\+[0-9A-Fa-f]{4,6}", r"\b\d+(?:st|nd|rd|th)\b",
    r"(?i:\b(?:phase|round|wave|window|tranche|stage|part)[\s-]\d+[a-z]?\b)",
    r"\b(?:TB|Terminal-Bench|Rust|Python|Node|macOS|Ubuntu|glibc|Debian|"
    r"Windows|Opus|Sonnet|Haiku)\s+\d+(?:\.\d+)*\b",
    r"\b(?![a-z]+-\d+(?![\w-]|\.\d))[A-Za-z][\w.+-]*\d[\w.-]*\b(?<!-)",
)) + r"|\b\d+(?!-?(?:%s|percent|points?)\b)[A-Za-z_-][\w-]*" % FUSED)


def _reduce(line):
    line = _LINK.sub(lambda m: m.group(1) or m.group(2) or "", line)
    return _EMPH.sub("", _TAG.sub(" ", line))


def _pair(t):
    """(text, ntext): code spans lose their backticks in text and are
    blank in ntext; cl markers stay in text, blank in ntext."""
    tx, nt, pos = [], [], 0
    for m in list(_CODE.finditer(t)) + [None]:
        seg = t[pos:m.start() if m else len(t)]
        tx.append(seg + (m.group(1) if m else ""))
        nt.append(MARKER.sub(lambda k: " " * len(k.group(0)), seg) +
                  (" " * len(m.group(1)) if m else ""))
        pos = m.end() if m else pos
    return "".join(tx), "".join(nt)


def paragraphs(text):
    """Markdown → [Para(text, ntext, first line, heading?)]."""
    out, buf, start, fence = [], [], 0, None
    text = COMMENT.sub(lambda m: m.group(0) if MARKER.fullmatch(m.group(0))
                       else "\n" * m.group(0).count("\n"), text)

    def flush(heading=False):
        t = re.sub(r"\s+", " ", " ".join(buf)).strip()
        if t:
            out.append(Para(*_pair(t), line=start, heading=heading))
        del buf[:]

    for i, line in enumerate(text.split("\n"), 1):
        f = _FENCE.match(line)
        if fence is not None:
            if f and f.group(1) == fence[0]:
                fence = flush()
            elif fence[1]:
                buf.append(line)
        elif f:
            flush()
            fence, start = (f.group(1), "claims" in f.group(2).split()), i + 1
        elif not line.strip():
            flush()
        elif _HEAD.match(line) or _ITEM.match(line) or \
                line.lstrip().startswith("|"):
            flush()
            start = i
            buf.append(_reduce(_ITEM.sub("", _HEAD.sub("", line), 1)))
            if not _ITEM.match(line):  # a heading or table row stands alone
                flush(heading=bool(_HEAD.match(line)))
        else:
            start = start if buf else i
            buf.append(_reduce(line))
    flush()
    return out


def _canon(s):
    return s.replace(",", "").replace("‐", "−").replace("-", "−") \
        .replace("$", "").lstrip("+")


def numerals(text):
    """Every numeral of paragraph-normalized ``text`` as Num(cls ∈ pct pts
    usd p k x n, raw span, canonical value, offsets); a range yields both
    ends with its unit."""
    body = list(text)
    for m in _EXCLUDE.finditer(text):
        body[m.start():m.end()] = " " * (m.end() - m.start())
    out = []
    for m in _GRAM.finditer("".join(body)):
        cls, raw = _GRAMMAR[int(m.lastgroup[1:])][0], m.group(0)
        if cls == "rng":
            ucls = "pct" if m.group("ru") == "%" else "pts"
            vals = re.findall(r"[+\-−‐]?" + _N, raw)[:2]
        elif cls == "p":
            vals = [re.search(r"[=<≤>≥]", raw).group(0) +
                    re.search(_N, raw).group(0)]
        else:
            vals = [re.search((r"[+\-−‐]?\$?" if cls not in ("k", "x")
                               else "") + _N, raw).group(0)]
        out.extend(Num(ucls if cls == "rng" else cls, raw, _canon(v),
                       m.start(), m.end()) for v in vals)
    return out


X_URL = re.compile(URL.pattern + r"|\b[\w-]+(?:\.[\w-]+)*\.(?:com|org|net|"
                   r"io|ai|dev|app|co|me|sh|gg|so|xyz|page|site)\b"
                   r"(?:/[^\s)]*)?")
_WEIGHT1 = ((0, 4351), (8192, 8205), (8208, 8223), (8242, 8247))


def x_weight(text):
    """X weighted characters: a URL or bare domain 23 (X auto-links it),
    a code point in the four weight-100 ranges 1, any other 2."""
    parts = X_URL.split(text)
    return 23 * (len(parts) - 1) + sum(
        len(p) + len([c for c in p if not any(lo <= ord(c) <= hi
                                              for lo, hi in _WEIGHT1)])
        for p in parts)
