"""extlib — shared pieces of the R8.16 producers (hf_reference.py,
gap_extract.py, gap_analysis.py): repository inputs pinned through
``hhsite.records`` (REQ-LB-306), integer statistics (no float reaches a
record) and the one CLI tail. Standard library only.
"""
import json
import random
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts" / "site"))

from hhsite import records  # noqa: E402
from hhsite.values import Refusal  # noqa: E402

REPORTS = "docs/build/reports/"
QUANTILE_RULE = ("statistics.quantiles n=40 method=inclusive "
                 "(first and last cut point), integer arithmetic")


def ppm(num, den):
    """num/den in integer ppm, half-even."""
    return round(Fraction(num * 1000000, den))


def ci95(draws, den):
    """The 95 % percentile interval of integer draws over ``den`` in ppm —
    the inclusive n=40 quantile rule (HF ``_ci95``; note 44 F8)."""
    xs = sorted(draws)
    m = len(xs) - 1
    out = []
    for i in (1, 39):
        j, delta = divmod(i * m, 40)
        hi = xs[j + 1] if delta else xs[j]
        out.append(ppm(xs[j] * (40 - delta) + hi * delta, 40 * den))
    return {"lo_ppm": out[0], "hi_ppm": out[1]}


def index_stream(seed, size, draws):
    """One seeded task-index stream, shared by every paired statistic."""
    rng = random.Random(seed)
    return [[rng.randrange(size) for _ in range(size)]
            for _ in range(draws)]


def interval(kind, ci, **extra):
    return dict(ci, kind=kind, level_ppm=950000, **extra)


class Inputs(object):
    """Committed inputs: each read once, pinned by sha256 with its
    recompute class. ``record`` is a committed record whose pins bind a
    recompute: a changed input refuses (an append-only one is read at its
    pinned prefix)."""

    def __init__(self, root=ROOT, record=None):
        self.root, self.raw, self.pins = Path(root), {}, {}
        self.want = {i["path"]: i for i in (record or {}).get("inputs", [])}

    def read(self, path, sha256=None, recompute="committed",
             append_only=False):
        if path not in self.raw:
            pin = self.want.get(path, {})
            raw = records.read_prefix(self.root, path,
                                      pin if "bytes" in pin else None)
            got = records.sha256_hex(raw)
            if got != (sha256 or got) or got != pin.get("sha256", got):
                raise Refusal("refused{input_sha256_mismatch:%s}" % path)
            self.raw[path] = raw
            self.pins[path] = records.prefix_ref(path, raw, recompute)
            if not append_only:
                del self.pins[path]["bytes"]
        return self.raw[path]

    def doc(self, path, sha256=None, recompute="committed"):
        return json.loads(self.read(path, sha256, recompute).decode("utf-8"))

    def refs(self):
        return [self.pins[p] for p in sorted(self.pins)]


def text_errors(record):
    """Claims-language errors of a record (gap_language; one matcher)."""
    from hhsite import gaplang
    return gaplang.errors(gaplang.strings(record),
                          gaplang.load(ROOT))


def committed(out):
    """The committed record at ``out`` (None when absent)."""
    f = ROOT / out
    return json.loads(f.read_text()) if f.is_file() else None


def emit(out, record):
    """Write-once (REQ-LA-115/LB-325): a committed record is never
    updated in place — another release or input is another file."""
    errs = text_errors(record)
    if errs:
        raise Refusal("claims language: %s" % "; ".join(errs[:4]))
    f = ROOT / out
    if f.is_file() and f.read_bytes() != records.render(record):
        raise Refusal("refused{record_exists:%s} — records are append-only; "
                      "a change is a new dated file" % out)
    return records.write_record(ROOT, out, record)


def drift(name, out, record):
    """``--check``: recompute byte-equality against the committed record."""
    bad = records.check_record(ROOT, out, record) + text_errors(record)
    for d in bad:
        print("%s: DRIFT — %s" % (name, d), file=sys.stderr)
    if not bad:
        print("%s: %s recompute byte-equal" % (name, out))
    return 1 if bad else 0


def run(name, fn):
    """Exit 0 clean · 1 drift · 2 refusal (anything unexpected refuses)."""
    try:
        return fn()
    except Refusal as e:
        print("%s: REFUSED — %s" % (name, e.reason), file=sys.stderr)
    except Exception as e:  # noqa: BLE001 — never read as drift
        print("%s: REFUSED — unexpected %s: %s" % (name, type(e).__name__,
                                                   e), file=sys.stderr)
    return 2
