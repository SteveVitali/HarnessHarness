#!/usr/bin/env python3
"""Self-tests for supplement_guard.py's Round-9 amendments record (R9.2, 2026-12-24).

Run from the repository root:  python3 -m unittest docs/build/tools/test_supplement_guard_r9.py
Stdlib only. Each test writes a synthetic `hh-round9-amendment/1` record into
a temporary root and runs `Guard.check_amendments9` over a synthetic base
register, chain and GATE DECISIONS rows; the committed tree is never read or
written. The fixture battery (`docs/build/fixtures/supplement-guard/`) covers
the same legs end to end; these tests cover the validator's branches one by one.
"""
import hashlib
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import supplement_guard as G  # noqa: E402

BASE = G.PLAN9_BASE[G.COVERAGE9_JSON]
COV = {"ids": [{"id": "REQ-LA-009", "round9_row": "R9.7"}],
       "df_rows": [{"id": "DF-R8.10-2", "round9_row": "R9.7"}],
       "deferred_beyond_round9": [{"id": "REQ-LE-140"}]}
ACTIVE = [{"id": i, "kind": k} for i, k in (
    ("GATE-G50", "gate"), ("R9.7", "skeleton"), ("R9.8", "skeleton"),
    ("GATE-G51", "gate"), ("R9.10", "skeleton"))]
G50 = {"gate": "GATE-G50", "decided": "2026-12-24T07:43:11Z"}
MANIFEST = ("## Plan extensions\n- 2026-12-25T01:00:00Z · **fleshed** `412_R9.8__x.md` "
            "(id `R9.8`)\n\n## Next\n")


def row(date, gid, passed=True, kind="decision"):
    return {"date": date, "id": gid, "passed": passed, "kind": kind,
            "row": f"| {date} | {gid} | x | {kind} |"}


def entry(change, date="2026-12-24T08:00:00Z", authority=G50, **over):
    e = {"schema": G.AMENDMENT9_SCHEMA, "date": date, "authority": authority,
         "change": change}
    e.update(over)
    return e


class AmendmentsRecord(unittest.TestCase):
    def run_record(self, entries, rows=None, decisions=None, raw=None):
        """entries: dicts (prev_sha256 chained unless set) or raw str lines."""
        root = tempfile.mkdtemp(prefix="r92-test-")
        self.addCleanup(lambda: __import__("shutil").rmtree(root))
        os.makedirs(os.path.join(root, "docs/build/planning"))
        lines, prev = [], BASE
        for e in entries:
            if isinstance(e, dict):
                e = dict(e)
                e.setdefault("prev_sha256", prev)
                e = json.dumps(e, sort_keys=True)
            lines.append(e)
            prev = hashlib.sha256(e.encode()).hexdigest()
        with open(os.path.join(root, G.AMENDMENTS9), "w", encoding="utf-8") as f:
            f.write(raw if raw is not None else "".join(ln + "\n" for ln in lines))
        g = G.Guard(root)
        g._decision_rows = rows if rows is not None else [row("2026-12-24T07:43:11Z", "GATE-G50")]
        dec = decisions if decisions is not None else {"GATE-G50": {"passed": True}}
        g.check_amendments9(json.loads(json.dumps(COV)), MANIFEST, ACTIVE, dec)
        errs = [m for s, c, m in g.diags if s == "error" and c == "plan-amendment"]
        notes = [m for s, c, m in g.diags if s == "note" and c == "plan-amendment"]
        return errs, notes, g.counts

    def assertRejected(self, entries, needle, **kw):
        errs, _, _ = self.run_record(entries, **kw)
        self.assertTrue(any(needle in m for m in errs), errs)

    def test_valid_entries_apply_in_order(self):
        errs, _, c = self.run_record([
            entry({"op": "append-id", "id": "REQ-LA-230", "owner": "R9.8"}),
            entry({"op": "remap", "id": "REQ-LA-230", "owner": "R9.10"},
                  date="2026-12-25T02:00:00Z",
                  authority={"insert": "R9.8", "plan_extension": "2026-12-25"}),
            entry({"op": "defer", "id": "DF-R8.10-2", "reason": "ruled stay PARTIAL"},
                  date="2026-12-25T03:00:00Z"),
            entry({"op": "shared-decision", "decision": "one fold", "rows": ["R9.8", "R9.10"],
                   "owner": "R9.10"}, date="2026-12-25T04:00:00Z")])
        self.assertEqual(errs, [])
        self.assertEqual(c["amendments9"], 4)
        self.assertEqual(c["coverage9"], {"ids": 2, "deferred": 2, "df_rows": 0,
                                          "shared_decisions_added": 1})

    def test_malformed_line(self):
        self.assertRejected([], "not a JSON object line", raw="{not json\n")

    def test_schema(self):
        self.assertRejected([entry({"op": "append-id", "id": "X", "owner": "R9.8"},
                                   schema="other/1")], "schema is not")

    def test_chain_first_and_later(self):
        a = entry({"op": "append-id", "id": "X", "owner": "R9.8"})
        self.assertRejected([dict(a, prev_sha256="0" * 64)], "breaks the chain")
        self.assertRejected([a, entry({"op": "append-id", "id": "Y", "owner": "R9.8"},
                                      date="2026-12-24T09:00:00Z", prev_sha256=BASE)],
                            "breaks the chain")

    def test_date_format_and_order(self):
        self.assertRejected([entry({"op": "append-id", "id": "X", "owner": "R9.8"},
                                   date="2026-12-24")], "is not a UTC stamp")
        self.assertRejected([entry({"op": "append-id", "id": "X", "owner": "R9.8"},
                                   date="2026-12-24T09:00:00Z"),
                             entry({"op": "append-id", "id": "Y", "owner": "R9.8"},
                                   date="2026-12-24T08:30:00Z")], "is not a UTC stamp")
        self.assertRejected([entry({"op": "append-id", "id": "X", "owner": "R9.8"},
                                   date="2026-12-24T07:00:00Z")], "predates its authority")

    def test_gate_authority(self):
        ch = {"op": "append-id", "id": "X", "owner": "R9.8"}
        # not a Round-9 gate
        self.assertRejected([entry(ch, authority={"gate": "GATE-G48",
                                                  "decided": "2026-12-23T21:23:07Z"})],
                            "not a Round-9 gate",
                            rows=[row("2026-12-23T21:23:07Z", "GATE-G48")],
                            decisions={"GATE-G48": {"passed": True}})
        # no row at the cited timestamp
        self.assertRejected([entry(ch, authority={"gate": "GATE-G50",
                                                  "decided": "2026-12-24T07:43:12Z"})],
                            "not a Round-9 gate")
        # a correction-kind row is never the authority
        self.assertRejected([entry(ch)], "not a Round-9 gate",
                            rows=[row("2026-12-24T07:43:11Z", "GATE-G50", kind="correction")])
        # the gate's latest decision is no longer PASSED
        self.assertRejected([entry(ch)], "not a Round-9 gate",
                            decisions={"GATE-G50": {"passed": False}})
        self.assertRejected([entry(ch, authority={"gate": "GATE-G50"})], "names neither")

    def test_insert_authority(self):
        ch = {"op": "append-id", "id": "X", "owner": "R9.8"}
        self.assertRejected([entry(ch, date="2026-12-25T02:00:00Z",
                                   authority={"insert": "R9.10", "plan_extension": "2026-12-25"})],
                            "Plan extensions")
        self.assertRejected([entry(ch, date="2026-12-25T02:00:00Z",
                                   authority={"insert": "R8.36", "plan_extension": "2026-12-25"})],
                            "Plan extensions")

    def test_change_members(self):
        self.assertRejected([entry({"op": "rename", "id": "X"})], "change.op is not one of")
        self.assertRejected([entry({"op": "append-id", "id": "X"})], "lacks one of")
        self.assertRejected([entry({"op": "append-id", "id": "X", "owner": "R8.36"})],
                            "outside Round 9")
        self.assertRejected([entry({"op": "append-id", "id": 42, "owner": "R9.8"})],
                            "is not an id string")
        self.assertRejected([entry({"op": "append-id", "id": "REQ-LA-009", "owner": "R9.8"})],
                            "already in the register")
        self.assertRejected([entry({"op": "append-id", "id": "REQ-LE-140", "owner": "R9.8"})],
                            "already in the register")
        self.assertRejected([entry({"op": "remap", "id": "REQ-LA-999", "owner": "R9.8"})],
                            "is not a mapped id")
        self.assertRejected([entry({"op": "shared-decision", "decision": "d", "rows": "R9.8",
                                    "owner": "R9.8"})], "not a list of chain ids")

    def test_retract_neutralizes_a_bad_line(self):
        bad = entry({"op": "append-id", "id": "X", "owner": "R8.36"})
        bad_line = json.dumps(dict(bad, prev_sha256=BASE), sort_keys=True)
        errs, notes, c = self.run_record([
            bad, entry({"op": "retract", "line_sha256": hashlib.sha256(bad_line.encode()).hexdigest(),
                        "reason": "owner typo"}, date="2026-12-24T09:00:00Z")])
        self.assertEqual(errs, [])
        self.assertTrue(any("retracted by line 2" in m for m in notes), notes)
        self.assertEqual(c["coverage9"]["ids"], 1)

    def test_retract_undoes_a_valid_line_and_needs_authority(self):
        good = entry({"op": "append-id", "id": "X", "owner": "R9.8"})
        sha = hashlib.sha256(json.dumps(dict(good, prev_sha256=BASE),
                                        sort_keys=True).encode()).hexdigest()
        errs, _, c = self.run_record([good, entry({"op": "retract", "line_sha256": sha,
                                                   "reason": "withdrawn"},
                                                  date="2026-12-24T09:00:00Z")])
        self.assertEqual(errs, [])
        self.assertEqual(c["coverage9"]["ids"], 1)   # X not applied
        errs, _, _ = self.run_record([good, entry({"op": "retract", "line_sha256": sha,
                                                   "reason": "withdrawn"},
                                                  date="2026-12-24T09:00:00Z",
                                                  authority={"gate": "GATE-G51",
                                                             "decided": "2026-12-24T07:43:11Z"})])
        self.assertTrue(any("not a Round-9 gate" in m for m in errs), errs)
        self.assertRejected([good, entry({"op": "retract", "line_sha256": "f" * 64,
                                          "reason": "r"}, date="2026-12-24T09:00:00Z")],
                            "names no earlier line")


if __name__ == "__main__":
    unittest.main()
