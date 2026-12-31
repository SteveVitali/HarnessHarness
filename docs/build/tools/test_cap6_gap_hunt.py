#!/usr/bin/env python3
"""Self-tests for cap6_gap_hunt.py's round profiles (CAP8.1, 2026-12-23;
round 9: CAP9.1, 2026-12-31).

Run from the repository root:  python3 -m unittest docs/build/tools/test_cap6_gap_hunt.py
Stdlib only; the pure verdict functions are exercised on synthetic inputs,
and the round-6 refusal is exercised against the committed tree without
writing to it.
"""
import hashlib
import json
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

    def test_round8_refuses_in_place(self):
        paths = [os.path.join(H.ROOT, H.R8[k]) for k in ("matrix", "packet")]
        before = [os.stat(p).st_mtime_ns for p in paths]
        self.assertEqual(H.main(["--round", "8"]), 2)
        self.assertEqual(H.main(["--round", "8", "--out-dir", H.ROOT]), 2)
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


def chain(*changes):
    """Amendment lines, each carrying the sha256 of the line before it."""
    out, prev = [], "0" * 64
    for c in changes:
        out.append(json.dumps({"change": c, "prev_sha256": prev}))
        prev = hashlib.sha256(out[-1].encode()).hexdigest()
    return out


class Round9(unittest.TestCase):
    SHARED = {"op": "shared-decision", "decision": "d", "owner": "R9.15",
              "rows": ["R9.15", "R9.7"]}

    def test_amendments_fold(self):
        lines = chain({"op": "defer", "id": "DF-A-1", "reason": "r"},
                      self.SHARED)
        sha = hashlib.sha256(lines[1].encode()).hexdigest()
        lines = chain({"op": "defer", "id": "DF-A-1", "reason": "r"},
                      self.SHARED, {"op": "retract", "line_sha256": sha},
                      dict(self.SHARED, owner="R9.17"),
                      {"op": "append-id", "id": "DF-B-1", "owner": "R9.18"})
        deferred, appended, shared, breaks = H.fold_amendments(lines)
        self.assertEqual((deferred, appended, breaks),
                         ({"DF-A-1": "r"}, {"DF-B-1": "R9.18"}, []))
        self.assertEqual([c["owner"] for c in shared], ["R9.17"])

    def test_amendments_breaks(self):
        lines = chain(self.SHARED, self.SHARED)
        edited = [lines[0].replace("R9.7", "R9.8"), lines[1]]
        self.assertEqual(H.fold_amendments(edited)[3], [2])
        lost = chain({"op": "retract", "line_sha256": "f" * 64})
        self.assertEqual(H.fold_amendments(lost)[3], [1])

    def test_scope_is_base_plus_amendments(self):
        reg = {"ids": [{"id": "REQ-LA-1", "round9_row": "R9.3", "live_home":
                        "DF-A-1", "verdict_after_gate_g48": "PARTIAL"}],
               "deferred_beyond_round9": [
                   {"id": "REQ-LE-1", "round8_owner": "R8.33", "reason": "w",
                    "verdict_after_gate_g48": "WAIVED(ADR-0499)"}],
               "df_rows": [{"id": "DF-A-1", "round9_row": "R9.3",
                            "status": "OPEN"}],
               "doc_gaps": [{"id": "gap-1", "round9_row": "R9.4"}]}
        got = {x["id"]: x for x in H.scope9(reg, {"DF-A-1": "g52"},
                                            {"DF-B-1": "R9.18"})}
        self.assertEqual(set(got), {"REQ-LA-1", "REQ-LE-1", "DF-A-1", "gap-1",
                                    "DF-B-1"})
        self.assertEqual(got["DF-A-1"]["deferred"], "g52")
        self.assertEqual(got["DF-B-1"]["kind"], "df-row")

    def test_draft(self):
        x = {"id": "R", "prior": "PARTIAL", "home": "DF-A-1", "owner": "R9.3"}
        self.assertEqual(H.draft9(x, True, []), ("MET", "accepted"))
        self.assertEqual(H.draft9(x, True, ["DF-A-1"]), ("PARTIAL", "DF-A-1"))
        self.assertEqual(H.draft9(dict(x, deferred="g"), True, [])[0],
                         "PARTIAL")
        self.assertEqual(H.draft9(x, False, []), ("MISSING", "R9.3"))
        w = dict(x, prior="WAIVED(ADR-0499)")
        self.assertEqual(H.draft9(w, True, []), ("WAIVED(ADR-0499)",
                                                 "accepted"))

    def test_only_the_landing_row_writes_the_inputs(self):
        pat = H.R9["inputs_subject"]
        self.assertEqual(H.inputs_writers9([("a" * 40, "R9.11: land")], pat), [])
        self.assertEqual(H.inputs_writers9([("b" * 40, "R9.1: x"),
                                            ("c" * 40, "R9.110: y")], pat),
                         [("b" * 8, "R9.1: x"), ("c" * 8, "R9.110: y")])


if __name__ == "__main__":
    unittest.main()
