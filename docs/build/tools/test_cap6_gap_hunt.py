#!/usr/bin/env python3
"""Self-tests for cap6_gap_hunt.py's round profiles (CAP8.1, 2026-12-23).

Run from the repository root:  python3 -m unittest docs/build/tools/test_cap6_gap_hunt.py
Stdlib only; the pure verdict functions are exercised on synthetic inputs,
and the round-6 refusal is exercised against the committed tree without
writing to it.
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cap6_gap_hunt as H  # noqa: E402


def cand(rid, owner="R8.9", layer="E", disp="adopted", legs=(),
         text="X SHALL hold."):
    return {"id": rid, "primary": owner, "layer": layer, "section": "§1",
            "disposition": disp, "requirement": text,
            "verify_at": [{"row": r, "layer": "E"} for r in legs]}


STATES = {"R8.9": "landed", "R8.33": "landed", "R8.36b": "landed",
          "R8.36": "landed", "HUMAN-H25": "declined", "HUMAN-H24": "landed",
          "CAP8.2": "future", "CAP8.1": "self", "R8.99": "unlanded"}


def state_of(o):
    return STATES.get(o, "unlanded")


class Round6Frozen(unittest.TestCase):
    def test_round6_refuses_in_place(self):
        paths = [os.path.join(H.ROOT, H.MATRIX_OUT),
                 os.path.join(H.ROOT, H.PACKET_OUT)]
        before = [os.stat(p).st_mtime_ns for p in paths]
        self.assertEqual(H.main(["--round", "6"]), 2)
        self.assertEqual(H.main(["--round", "6", "--out-dir", H.ROOT]), 2)
        self.assertEqual([os.stat(p).st_mtime_ns for p in paths], before)


class Layers(unittest.TestCase):
    def test_level(self):
        self.assertEqual(H.req_level("It SHALL NOT appear."), "MUST")
        self.assertEqual(H.req_level("A note MAY be sent."), "MAY")
        self.assertEqual(H.req_level("It SHOULD stay short."), "SHOULD")

    def test_satisfies(self):
        self.assertFalse(H.satisfies("P", "engineered"))
        self.assertTrue(H.satisfies("P", "public"))
        self.assertTrue(H.satisfies("P", "human-completed"))
        self.assertFalse(H.satisfies("R", "engineered"))
        self.assertTrue(H.satisfies("R", "recorded-execution"))
        self.assertTrue(H.satisfies("E", "engineered"))
        self.assertFalse(H.satisfies("E", ""))

    def test_owner_state(self):
        st = {"GATE-G47": "PASSED", "GATE-G50": "PENDING",
              "HUMAN-H25": "DECLINED", "HUMAN-H24": "DONE"}.get
        idx = {"R8.9"}
        self.assertEqual(H.owner_state8("GATE-G47", idx, status_of=st), "landed")
        self.assertEqual(H.owner_state8("GATE-G50", idx, status_of=st), "pending")
        self.assertEqual(H.owner_state8("HUMAN-H25", idx, status_of=st), "declined")
        self.assertEqual(H.owner_state8("HUMAN-H24", idx, status_of=st), "landed")
        self.assertEqual(H.owner_state8("CAP8.2", idx, status_of=st), "future")
        self.assertEqual(H.owner_state8("CAP8.1", idx, status_of=st), "self")
        self.assertEqual(H.owner_state8("R8.9", idx, status_of=st), "landed")
        self.assertEqual(H.owner_state8("R8.99", idx, status_of=st), "unlanded")


class Legs(unittest.TestCase):
    def test_leg_states(self):
        tok = H.R8["declined_token"]
        self.assertEqual(H.leg_state8("REQ-LE-143", "R8.33", state_of), tok)
        self.assertEqual(H.leg_state8("REQ-LE-107", "HUMAN-H25", state_of), tok)
        self.assertEqual(H.leg_state8("REQ-LA-216", "R8.36", state_of),
                         "passed(R8.36+R8.36b)")
        self.assertEqual(H.leg_state8("REQ-LB-336", "CAP8.2", state_of),
                         "routed{CAP8.2}")
        self.assertEqual(H.leg_state8("REQ-LC-111", "R8.9", state_of), "passed")

    def test_reconciled_leg_reading_wins(self):
        x = cand("REQ-LE-123", legs=("HUMAN-H24", "R8.33"))
        got = [s for _, s in H.legs_for8(x, {}, state_of)]
        self.assertEqual(got, ["passed", H.R8["declined_token"]])
        over = {"REQ-LE-123": {"legs": {"HUMAN-H24": "routed{DF-CAP8.1-4}"}}}
        got = [s for _, s in H.legs_for8(x, over, state_of)]
        self.assertEqual(got, ["routed{DF-CAP8.1-4}", H.R8["declined_token"]])

    def test_df_legs_reads_item_cell_only(self):
        text = ("| DF-R8.10-1 (V) | REQ-LA-009 naming | REQ-LB-103 forbids it | x |\n"
                "| DF-R8.1-1 | REQ-LA-001 | y | z |\n")
        legs = H.df_legs(text, {"DF-R8.10-1"})
        self.assertEqual(legs, {"REQ-LA-009": ["DF-R8.10-1"]})


class Verdicts(unittest.TestCase):
    def v(self, x, legs=(), open_legs=None, overlay=None):
        st = state_of(x["primary"])
        legs = [(r, H.leg_state8(x["id"], r, state_of)) for r in legs]
        return H.verdict8(x, st, legs, open_legs or {}, overlay or {})

    def test_landed_is_met(self):
        row, draft = self.v(cand("REQ-LB-001"))
        self.assertEqual((row["verdict"], draft), ("MET", "MET"))

    def test_p_layer_needs_public(self):
        row, _ = self.v(cand("REQ-LB-002", layer="P"))
        self.assertEqual(row["verdict"], "PARTIAL")

    def test_declined_needs_open_row_for_met_engineered(self):
        x = cand("REQ-LE-137", owner="HUMAN-H25", layer="P")
        row, _ = self.v(x)
        self.assertEqual(row["verdict"], "PARTIAL")
        self.assertIn(H.R8["declined_token"], row["owed_legs"])
        row, _ = self.v(x, open_legs={"REQ-LE-137": [H.R8["decline_row"]]})
        self.assertEqual(row["verdict"], f"MET-ENGINEERED({H.R8['decline_row']})")

    def test_declined_leg_blocks_met(self):
        x = cand("REQ-LE-143", owner="R8.9", legs=("R8.33",))
        row, _ = self.v(x, legs=("R8.33",))
        self.assertNotEqual(row["verdict"], "MET")

    def test_open_row_blocks_met(self):
        row, _ = self.v(cand("REQ-LA-009"),
                        open_legs={"REQ-LA-009": ["DF-R8.10-1"]})
        self.assertEqual((row["verdict"], row["routing"]),
                         ("PARTIAL", "DF-R8.10-1"))

    def test_future_owner_is_routed(self):
        row, _ = self.v(cand("REQ-LH-037", owner="CAP8.2"))
        self.assertEqual((row["verdict"], row["routing"]), ("PARTIAL", "CAP8.2"))

    def test_routed_leg_blocks_met(self):
        row, _ = self.v(cand("REQ-LB-336", legs=("CAP8.2",)), legs=("CAP8.2",))
        self.assertEqual((row["verdict"], row["routing"]), ("PARTIAL", "CAP8.2"))

    def test_overlay_applies_and_reports_draft(self):
        row, draft = self.v(cand("REQ-LB-003"), overlay={"REQ-LB-003": {
            "verdict": "PARTIAL", "routing": "DF-CAP8.1-2"}})
        self.assertEqual((row["verdict"], draft), ("PARTIAL", "MET"))


class Aliases(unittest.TestCase):
    def test_alias_never_better_than_target(self):
        rows = [{"id": "A", "verdict": "MET", "routing": "accepted",
                 "owed_legs": "", "accepted_scope": "", "adrs": "", "note": ""},
                {"id": "T", "verdict": "PARTIAL", "routing": "CAP8.2",
                 "owed_legs": "x", "accepted_scope": "", "adrs": "", "note": ""}]
        H.alias_fold(rows, {"A": "T"}, {})
        self.assertEqual((rows[0]["verdict"], rows[0]["routing"]),
                         ("PARTIAL", "CAP8.2"))

    def test_alias_keeps_its_own_worse_verdict(self):
        rows = [{"id": "A", "verdict": "PARTIAL", "routing": "CAP8.2",
                 "owed_legs": "", "accepted_scope": "", "adrs": "", "note": ""},
                {"id": "T", "verdict": "MET", "routing": "accepted",
                 "owed_legs": "", "accepted_scope": "", "adrs": "", "note": ""}]
        H.alias_fold(rows, {"A": "T"}, {})
        self.assertEqual(rows[0]["verdict"], "PARTIAL")


class SelfCheck(unittest.TestCase):
    def row(self, **kw):
        r = {"id": "R", "verdict": "MET", "evidence": "e", "routing": "accepted",
             "required_domain": "engineered", "achieved_domain": "engineered",
             "accepted_scope": ""}
        r.update(kw)
        return r

    def test_rules(self):
        self.assertEqual(H.matrix_selfcheck8([self.row()], set(), 1), {})
        bad = H.matrix_selfcheck8([self.row(evidence="")], set(), 1)
        self.assertIn("met_without_evidence_or_layer", bad)
        bad = H.matrix_selfcheck8([self.row(required_domain="public")], set(), 1)
        self.assertIn("met_without_evidence_or_layer", bad)
        bad = H.matrix_selfcheck8([self.row(verdict="MET-ENGINEERED(DF-X-1)")],
                                  set(), 1)
        self.assertIn("met_engineered_without_open_row", bad)
        self.assertEqual(H.matrix_selfcheck8(
            [self.row(verdict="MET-ENGINEERED(DF-X-1)")], {"DF-X-1"}, 1), {})
        bad = H.matrix_selfcheck8([self.row(accepted_scope="G")], set(), 1)
        self.assertIn("accepted_scope_raised", bad)
        bad = H.matrix_selfcheck8([self.row(verdict="PARTIAL", routing="")],
                                  set(), 1)
        self.assertIn("no_live_home", bad)
        bad = H.matrix_selfcheck8([self.row(verdict="WAIVED")], set(), 1)
        self.assertIn("needs_adr", bad)
        self.assertIn("row_count", H.matrix_selfcheck8([self.row()], set(), 2))


class Sidecars(unittest.TestCase):
    def test_bare_hash_and_moved_sidecar(self):
        with tempfile.TemporaryDirectory() as d:
            payload = os.path.join(d, "rec.json")
            with open(payload, "w", encoding="utf-8") as f:
                f.write("{}")
            side = os.path.join(d, "rec.sha256")
            self.assertEqual(H.sidecar_target(side, "sha256:ab"), ("ab", payload))
            side2 = os.path.join(d, "rec.json.sha256")
            self.assertEqual(H.sidecar_target(side2, "cd  old/dir/rec.json"),
                             ("cd", payload))


if __name__ == "__main__":
    unittest.main()
