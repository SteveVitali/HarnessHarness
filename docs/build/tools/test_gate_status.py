#!/usr/bin/env python3
"""Self-tests for gate_status.py, the one readout-`Status:` / GATE DECISIONS
reader (R9.5, 2026-12-25; DF-CAP8.1-6 item d, F-04; ADR-0512).

Run from the repository root:  python3 -m unittest docs/build/tools/test_gate_status.py
Stdlib only; every readout and LEDGER is synthetic, written under a
temporary root. The module legs pin the grammar the guard carried before
R9.5; the caller legs pin the accepted-token set of the two callers in this
directory (the supplement guard's `landed` and the gap hunter's
`readout_status`). The `scripts/` callers' sets are pinned by
`scripts/site/tests/test_single_sources.py`.
"""
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gate_status as GS  # noqa: E402
import supplement_guard as G  # noqa: E402
import cap6_gap_hunt as H  # noqa: E402

TOKENS = ("PASSED", "**PASSED**", "SIGNED", "DONE", "DECLINED", "DEFERRED",
          "PENDING", "WITHHELD", "PARTIAL")
LEDGER = """# LEDGER

## GATE DECISIONS

| Date | Ticket | Question | Answer | Kind |
|---|---|---|---|---|
| 2026-01-01T00:00:00Z | GATE-G1 | go? | PASSED | decision |
| 2026-01-02T00:00:00Z | GATE-G2 | go? | NOT PASSABLE yet | decision |
| 2026-01-03T00:00:00Z | GATE-G3 | go? | PASSED then FAILED | decision |
| 2026-01-04T00:00:00Z | GATE-G1 | note | stamp fixed; not a decision | correction |
| short | row |
not a row

## PHASE LOG
"""


def readout(token):
    return "# R\n\nStatus: %s — read 2026-01-01\n\nStatus: PASSED\n" % token


class Module(unittest.TestCase):
    def test_first_status_token_raw(self):
        self.assertEqual(GS.readout_status(readout("**PASSED**")), "**PASSED**")
        self.assertEqual(GS.readout_status("Status:PENDING\n"), "PENDING")
        self.assertIsNone(GS.readout_status("**Status:** DONE\n"))
        self.assertIsNone(GS.readout_status(" Status: DONE\n"))
        self.assertIsNone(GS.readout_status(None))

    def test_status_word(self):
        self.assertEqual(GS.status_word("**DONE**"), "DONE")
        self.assertEqual(GS.status_word("PASSED,"), "PASSED")
        self.assertIsNone(GS.status_word("passed"))
        self.assertIsNone(GS.status_word(None))

    def test_read_head_is_4096_chars(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "r.md")
            with open(p, "w", encoding="utf-8") as f:
                f.write("x" * 4096 + "\nStatus: PASSED\n")
            self.assertIsNone(GS.readout_status(GS.read_head(p)))
            self.assertIsNone(GS.read_head(os.path.join(d, "absent.md")))

    def test_decision_rows(self):
        rows = GS.decision_rows(LEDGER)
        self.assertEqual([r["id"] for r in rows],
                         ["GATE-G1", "GATE-G2", "GATE-G3", "GATE-G1"])
        self.assertEqual([r["kind"] for r in rows],
                         ["decision", "decision", "decision", "correction"])
        self.assertEqual([GS.guard_passed(r) for r in rows], [True, False, False, False])
        self.assertEqual(rows[0]["date"], "2026-01-01T00:00:00Z")
        self.assertTrue(rows[0]["row"].startswith("| 2026-01-01T00:00:00Z |"))
        self.assertIsNone(GS.decision_rows("# no region\n"))
        self.assertIsNone(GS.decision_region("## GATE DECISIONS\n| a |\n"))


class Callers(unittest.TestCase):
    """Each caller's accepted-token set, stated (ADR-0512)."""

    def guard_lands(self, round_, token):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, G.READOUTS_DIR))
            with open(os.path.join(d, G.READOUTS_DIR, "HUMAN-H1.md"), "w",
                      encoding="utf-8") as f:
                f.write(readout(token))
            g = G.Guard(d)
            row = {"id": "HUMAN-H1", "kind": "human", "round": round_, "gate": ""}
            return g.landed(row, set(), set(), {})

    def test_guard_round8_human_lands_at_done_or_declined_raw(self):
        got = {t for t in TOKENS if self.guard_lands(8, t)}
        self.assertEqual(got, {"DONE", "DECLINED"})

    def test_guard_early_human_lands_at_any_status_but_pending(self):
        got = {t for t in TOKENS if self.guard_lands(6, t)}
        self.assertEqual(got, set(TOKENS) - {"PENDING"})

    def test_guard_decisions_index_skips_corrections(self):
        g = G.Guard(tempfile.gettempdir())
        dec = g.load_decisions(LEDGER)
        self.assertEqual(sorted(dec), ["GATE-G1", "GATE-G2", "GATE-G3"])
        self.assertEqual([dec[k]["passed"] for k in sorted(dec)], [True, False, False])
        self.assertEqual(len(g._decision_rows), 4)

    def test_hunter_reads_the_same_rows_and_raw_status(self):
        dec = H.parse_gate_decisions(LEDGER)
        self.assertEqual({k: v["passed"] for k, v in dec.items()},
                         {"GATE-G1": True, "GATE-G2": False, "GATE-G3": False})
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, H.READOUTS))
            for n, t in enumerate(TOKENS):
                with open(os.path.join(d, H.READOUTS, "R%d.md" % n), "w",
                          encoding="utf-8") as f:
                    f.write(readout(t))
            with open(os.path.join(d, H.READOUTS, "NONE.md"), "w") as f:
                f.write("# no status\n")
            root, H.ROOT = H.ROOT, d
            try:
                self.assertEqual([H.readout_status("R%d" % n) for n in range(len(TOKENS))],
                                 list(TOKENS))
                self.assertEqual(H.readout_status("NONE"), "NO_STATUS")
                self.assertIsNone(H.readout_status("ABSENT"))
            finally:
                H.ROOT = root


if __name__ == "__main__":
    unittest.main()
