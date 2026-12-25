#!/usr/bin/env python3
"""gate_status.py — the one stdlib reader of gate and HUMAN readout
`Status:` lines and of the LEDGER `## GATE DECISIONS` rows (R9.5:
DF-CAP8.1-6 item d, Phase-4 review F-04; ADR-0512).

Before R9.5 each consumer carried its own regex: the supplement guard
(three `^Status:` reads and `load_decisions`), the capstone gap hunter,
`scripts/changelog-candidates.py`, `scripts/claims/trace.py`,
`scripts/claims/register.py`, `scripts/site/hhsite/publication.py`,
`scripts/site/rehearse-landing.py`, the CAP8.2 closure recompute,
`scripts/check-gap-dx1.sh` and `scripts/hf-upload.sh`. They now read
through this module, the `relocation.py` pattern: a file beside the guard,
loaded by path (`importlib`, so it works under `python3 -I`), stdlib only.

The grammar is the guard's, byte for byte, so no guard or hunter verdict
moves:

* a readout's status is the first token (`\\S+`) after the first
  `^Status:` line of the text the caller passes (the guard and the hunter
  pass the first 4096 characters, `read_head`; the other callers pass the
  whole file). `status_word` reduces a token to its leading upper-case word
  after any `*` bold markers, for the callers that accept `**DONE**` or
  `PASSED,`;
* the decision region runs from the `## GATE DECISIONS` heading to the next
  `## ` heading (no such heading: no region, `None`); a row is a `|` line of
  at least five cells (split on every `|`) that is neither a separator nor
  the header; `date` is cell 0, `id` cell 1, `kind` the last cell lowered;
* `guard_passed` is the guard's PASSED test over the cells after the id.

Which tokens or rows a caller accepts stays with the caller, stated
explicitly there (ADR-0512 lists every caller's set); this module only
reads. `scripts/site/tests/test_single_sources.py` fails when a second
`^Status:` or GATE DECISIONS reader appears in a scanned file.
"""
import os
import re

STATUS_LINE = re.compile(r"^Status:\s*(\S+)", re.M)
HEAD_CHARS = 4096
REGION = re.compile(r"^## GATE DECISIONS\s*(.*?)\n## ", re.S | re.M)
_WORD = re.compile(r"\**([A-Z][A-Z_-]*)")


def readout_status(text):
    """The first `Status:` token of ``text`` (raw), or None."""
    m = STATUS_LINE.search(text or "")
    return m.group(1) if m else None


def status_word(token):
    """The leading upper-case word of a status token after any `*` bold
    markers (``**DONE**`` → ``DONE``, ``PASSED,`` → ``PASSED``), or None."""
    m = _WORD.match(token or "")
    return m.group(1) if m else None


def read_head(path, n=HEAD_CHARS):
    """The first ``n`` characters of the file at ``path``, or None when it
    is not a file."""
    if not os.path.isfile(path):
        return None
    with open(path, encoding="utf-8") as f:
        return f.read(n)


def decision_region(ledger_text):
    """The `## GATE DECISIONS` region of a LEDGER text, or None."""
    m = REGION.search(ledger_text or "")
    return m.group(1) if m else None


def decision_rows(ledger_text):
    """Every decision row of the region in document order, each a dict
    ``{date, id, kind, cells, body, row}`` (``row`` the line as written);
    None when the LEDGER text has no region."""
    region = decision_region(ledger_text)
    if region is None:
        return None
    rows = []
    for line in region.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 5 or cells[0] in ("---", "") or cells[0].startswith("-"):
            continue
        if cells[0].lower() == "date" or cells[1].lower() == "ticket":
            continue
        rows.append({"date": cells[0], "id": cells[1], "kind": cells[-1].lower(),
                     "cells": cells, "body": " | ".join(cells[2:]), "row": line})
    return rows


def guard_passed(row):
    """The guard's PASSED test on a decision row: the word PASSED after the
    id cell and neither NOT PASSABLE nor FAILED there."""
    body = row["body"]
    return "PASSED" in body and "NOT PASSABLE" not in body and "FAILED" not in body
