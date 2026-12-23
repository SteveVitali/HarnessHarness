#!/usr/bin/env python3
"""Self-tests for cap5_closure.py's Round-8 profile (CAP8.2, manifest 399).

Each case builds a small synthetic record tree in a temporary directory and
runs ``r8_compute`` / ``r8_main`` over it, so every check of the profile has
a case that fails when the behaviour it guards is removed. Stdlib only:

    python3 -m unittest docs/build/tools/test_cap5_closure.py
"""
import copy
import hashlib
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cap5_closure as cc  # noqa: E402

HDR = ("id,level,spec_section,class,verdict,evidence,owning_tickets,tests,"
       "adrs,routing,note,required_domain,achieved_domain,owed_legs,"
       "accepted_scope")
MATRIX = [
    ("REQ-LA-001", "MET", "R8.1", "", ""),
    ("REQ-LA-009", "PARTIAL", "R8.10", "DF-R8.10-1", "DF-R8.10-1"),
    ("REQ-LB-336", "PARTIAL", "R8.9", "DF-CAP8.1-5", "DF-CAP8.1-5"),
    ("REQ-LB-343", "PARTIAL", "R8.22", "DF-CAP8.1-5", "DF-CAP8.1-5"),
    ("REQ-LE-144", "MET-ENGINEERED(DF-CAP8.1-1)", "HUMAN-H25",
     "DF-CAP8.1-1", "not_run{operator_declined}"),
    ("REQ-LE-140", "WAIVED(ADR-0499)", "R8.33", "accepted", ""),
    ("REQ-LH-014", "PARTIAL", "CAP8.2", "CAP8.2", "CAP8.2"),
    ("REQ-LH-015", "PARTIAL", "HUMAN-H28", "CAP8.2", "CAP8.2"),
    ("REQ-LH-037", "MISSING", "CAP8.2", "CAP8.2", "CAP8.2"),
]
OPEN = "OPEN — minted 2026-12-23T19:08:21Z (test)"
DONE = "DONE 2026-12-23T19:43:11Z (test) — OPEN — minted 2026-12-23"
DF = {"DF-R8.10-1": OPEN, "DF-CAP8.1-1": OPEN, "DF-CAP8.1-5": DONE,
      "DF-CAP8.2-1": OPEN, "DF-CAP8.2-2": OPEN}
TEAR1, TEAR2 = "2026-12-21T22:25:17Z", "2026-12-22T11:30:03Z"
BILLING = {
    "totals": {"gap_dx1_billed_upper_usd": "6.064009"},
    "windows": [
        {"window": "R8.36 (GATE-G46)", "project": "hh-dx1-a", "teardown":
         TEAR1, "compute": {"billed_usd": "0.086774", "credits_usd": "0.0",
                            "class": "within"},
         "model": {"provider_usd": "0", "class": "within"}},
        {"window": "R8.36b (GATE-G49)", "project": "hh-dx1-b", "teardown":
         TEAR2, "compute": {"billed_usd": "1.484755", "credits_usd": "0.0",
                            "class": "within"},
         "model": {"provider_usd": "4.49248",
                   "class": "settled_discrepant"}}]}
MAIN = "c1f6aa8da8e25f3b3b1c3d1410929233f425629a"
OUTCOME = ("| Day-14 triage readout | x |\n| Day-21 triage readout | x |\n"
           "| Day-28 triage readout | x |\n| Day-30 triage readout | x |\n"
           "| Day-14 Round-9 route decision | x |\n")
MANIFEST = ("| 392 | `392_R8.36__dx1-window.md` | Round 8 | ticket | w | — |\n"
            "| 393c | `393c_R8.36b__dx1-second-window.md` | Round 8 | ticket "
            "| w | — |\n"
            "| 399 | `399_CAP8.2__closure.md` | Round 8 | capstone | c | — |\n"
            "| 344 | `344_R7.10__x.md` | Round 7 | ticket | r7 | — |\n")


def probe(pid, result, raw=None):
    raw = raw if raw is not None else json.dumps(result)
    return {"id": pid, "read_at": "2026-12-23T19:43:26Z", "command": "x",
            "raw": raw, "sha256": hashlib.sha256(raw.encode()).hexdigest(),
            "result": result}


def probes(cost_b="1.484755", last="2026-12-23T16:56:08Z", extra=None,
           dbm=False):
    rows = [{"project": "hh-dx1-a", "cost_usd": "0.086774",
             "credits_usd": "0.0"},
            {"project": "hh-dx1-b", "cost_usd": cost_b,
             "credits_usd": "0.0"}] + (extra or [])
    return {"schema": "hh-cap8-live-reads/1", "probes": [
        probe("LR-1", {"delete_branch_on_merge": dbm}),
        probe("LR-5", {"main": MAIN}),
        probe("LR-8", rows),
        probe("LR-9", [{"table_last_export": last}])]}


class Tree:
    """A synthetic record tree holding every R8 input."""

    def __init__(self, **kw):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        self.matrix = kw.get("matrix", MATRIX)
        self.df = dict(DF, **kw.get("df", {}))
        self.billing = kw.get("billing", BILLING)
        self.probes = kw.get("probes", probes())
        self.vd2 = kw.get("vd2", {"verdict": "verified", "mismatch_count": 0,
                                  "mode": "deploy", "commit": MAIN,
                                  "pages_run": {"conclusion": "success"}})
        self.g47 = kw.get("g47", "## Signature\nsigned\n\n## Dated note — x\n"
                          + " ".join(cc.R8_G47_TREES) + "\n")
        self.h28 = kw.get("h28", "Status: DONE\n## Signature\nsigned\n")
        self.g46 = kw.get("g46", "Status: PASSED\n")
        self.write()

    def put(self, key, text):
        p = os.path.join(self.root, cc.R8[key])
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)

    def write(self):
        lines = [HDR] + ["%s,MUST,§x,adopted,%s,e,%s,,,%s,n,engineered,"
                         "engineered,%s," % (i, v, o, r, legs)
                         for i, v, o, r, legs in self.matrix]
        self.put("matrix", "\n".join(lines) + "\n")
        self.put("deferrals", "\n".join(
            "| %s (V) | item | why | unblocked | verify | proxy | %s |"
            % (k, v) for k, v in self.df.items()) + "\n")
        self.put("manifest", MANIFEST)
        self.put("billing", json.dumps(self.billing))
        self.put("probes", json.dumps(self.probes))
        self.put("vd2", json.dumps(self.vd2))
        self.put("g47", self.g47)
        self.put("h28", self.h28)
        self.put("g46", self.g46)
        self.put("g49", "Status: PASSED\n")
        self.put("outcome", OUTCOME)

    def run(self):
        return cc.r8_compute(self.root)

    def close(self):
        self.tmp.cleanup()


def verdicts(packet):
    return {c["check"]: c["verdict"] for c in packet["checks"]}


class Round8(unittest.TestCase):
    def go(self, **kw):
        t = Tree(**kw)
        try:
            return t.run()
        finally:
            t.close()

    def test_happy_path_sums_moves_and_register(self):
        packet, reg, spend_md, ok = self.go()
        self.assertTrue(ok, [c for c in packet["checks"]
                             if c["verdict"] != "pass"])
        self.assertEqual(packet["sums"]["cap8_1"]["requirement_satisfied"], 1)
        self.assertEqual(packet["sums"]["cap8_1"]["engineering_closed"], 2)
        self.assertEqual(packet["sums"]["after_cap8_2"]
                         ["requirement_satisfied"], 5)
        self.assertEqual(sorted(m["id"] for m in packet["moves"]),
                         ["REQ-LB-336", "REQ-LB-343", "REQ-LH-015",
                          "REQ-LH-037"])
        routed = {x["id"]: x for x in packet["routing"]}
        self.assertEqual(sorted(routed), ["REQ-LA-009", "REQ-LE-140",
                                          "REQ-LE-144", "REQ-LH-014"])
        self.assertEqual(routed["REQ-LH-014"]["home"], "DF-CAP8.2-1")
        self.assertEqual(routed["REQ-LE-140"]["home"], "ADR-0499")
        self.assertIn("not_run{operator_declined}",
                      routed["REQ-LE-144"]["state"])
        self.assertEqual(packet["spend"]["compute_settlement"], "settled")
        self.assertEqual(packet["spend"]["by_kind"]["total_usd"], "6.064009")
        self.assertEqual(packet["decline_path"], "n/a{dx1_ran}")
        rows = {r["row"]: r for r in packet["spend"]["rows"]}
        self.assertEqual(sorted(rows), ["CAP8.2", "R8.36", "R8.36b"])
        self.assertEqual(rows["CAP8.2"]["basis"], "$0, basis: no billed act")
        self.assertIn("routed — never satisfied", reg)
        self.assertIn("| 399 | CAP8.2 |", spend_md)

    def test_unknown_home_is_unrouted(self):
        m = MATRIX + [("REQ-LA-099", "PARTIAL", "R8.1", "DF-NOWHERE-1",
                       "DF-NOWHERE-1")]
        packet, _, _, ok = self.go(matrix=m)
        self.assertFalse(ok)
        self.assertEqual(verdicts(packet)["R-every-id"], "fail")
        self.assertEqual(verdicts(packet)["M-REQ-LH-037"], "fail")

    def test_closed_home_is_not_live(self):
        packet, _, _, ok = self.go(df={"DF-R8.10-1": DONE})
        self.assertEqual(verdicts(packet)["R-every-id"], "fail")
        self.assertFalse(ok)

    def test_open_round8_row_without_route_fails(self):
        packet, _, _, ok = self.go(df={"DF-R8.99-1": OPEN})
        self.assertEqual(verdicts(packet)["R-open-rows"], "fail")

    def test_ceiling_breach_fails(self):
        b = copy.deepcopy(BILLING)
        b["windows"][1]["model"]["provider_usd"] = "14.5"
        b["totals"]["gap_dx1_billed_upper_usd"] = "16.071529"
        p = probes()
        packet, _, _, ok = self.go(billing=b, probes=p)
        self.assertEqual(verdicts(packet)["SP-ceilings"], "fail")

    def test_printed_total_slip_needs_disclosure(self):
        b = copy.deepcopy(BILLING)
        b["totals"]["gap_dx1_billed_upper_usd"] = "6.063981"
        packet, _, _, ok = self.go(billing=b)
        self.assertEqual(verdicts(packet)["SP-total"], "fail")
        note = "Status: DONE\n## Signature\ns\n## Dated note\nUSD 6.064009\n"
        packet, _, _, ok = self.go(billing=b, h28=note)
        self.assertEqual(verdicts(packet)["SP-total"], "pass")
        self.assertTrue(ok)

    def test_reread_mismatch_keeps_pending_clock(self):
        packet, _, _, ok = self.go(probes=probes(cost_b="1.9"))
        self.assertEqual(verdicts(packet)["SP-reread-R8.36b"], "fail")
        self.assertEqual(packet["spend"]["compute_settlement"],
                         "pending{clock}")

    def test_export_under_24h_keeps_pending_clock(self):
        packet, _, _, ok = self.go(probes=probes(last="2026-12-23T07:39:04Z"))
        self.assertEqual(verdicts(packet)["SP-reread-R8.36b"], "fail")
        self.assertEqual(packet["spend"]["compute_settlement"],
                         "pending{clock}")

    def test_other_billed_project_fails(self):
        extra = [{"project": "hh-dx1-c", "cost_usd": "0.1",
                  "credits_usd": "0.0"}]
        packet, _, _, ok = self.go(probes=probes(extra=extra))
        self.assertEqual(verdicts(packet)["SP-no-other-project"], "fail")

    def test_refused_deploy_does_not_move(self):
        vd2 = {"verdict": "refused{deploy_mismatch:2}", "mismatch_count": 2,
               "mode": "deploy", "commit": MAIN,
               "pages_run": {"conclusion": "success"}}
        packet, _, _, ok = self.go(vd2=vd2)
        self.assertEqual(verdicts(packet)["M-REQ-LB-336"], "fail")
        self.assertIn("REQ-LB-336", {x["id"] for x in packet["routing"]})

    def test_missing_g47_note_does_not_move(self):
        packet, _, _, ok = self.go(g47="## Signature\nsigned\n")
        self.assertEqual(verdicts(packet)["M-REQ-LB-343"], "fail")

    def test_moved_id_with_open_df_home_fails(self):
        packet, _, _, ok = self.go(df={"DF-CAP8.1-5": OPEN})
        self.assertEqual(verdicts(packet)["M-homes-closed"], "fail")

    def test_tampered_probe_fails(self):
        p = probes()
        p["probes"][0]["raw"] = "tampered"
        packet, _, _, ok = self.go(probes=p)
        self.assertEqual(verdicts(packet)["P-sha256"], "fail")

    def test_gh7_switched_on_fails_obligations(self):
        packet, _, _, ok = self.go(probes=probes(dbm=True))
        self.assertEqual(verdicts(packet)["R-obligations"], "fail")

    def test_g46_decline_needs_decline_path(self):
        packet, _, _, ok = self.go(g46="Status: NOT-PASSABLE\n")
        self.assertEqual(verdicts(packet)["R-decline-path"], "fail")

    def test_df_rows_follow_deferrals_open_rules(self):
        rows = cc.r8_df_rows(
            "| DF-A-1 (V) | i | w | u | v | p | **DONE** — 2026-01-01 x |\n"
            "| DF-A-2 (V) | i | w | u | v | p | OPEN x · **DONE — 2026-01-02"
            " (y)** |\n"
            "| DF-A-3 (V) | i `a|b` | w | u | v | p | OPEN — minted |\n"
            "| DF-A-4 (V) | i | w | u | v | p | PARTIAL x | tail |\n")
        self.assertFalse(rows["DF-A-1"]["open"])
        self.assertFalse(rows["DF-A-2"]["open"])
        self.assertTrue(rows["DF-A-3"]["open"])
        self.assertTrue(rows["DF-A-4"]["open"])
        self.assertTrue(rows["DF-A-4"]["status"].startswith("PARTIAL x"))
        self.assertEqual(rows["DF-A-4"]["lead"], "PARTIAL")

    def test_check_mode_detects_drift(self):
        t = Tree()
        try:
            with redirect_stdout(io.StringIO()):
                self.assertEqual(cc.r8_main([], root=t.root), 0)
                self.assertEqual(cc.r8_main(["--check"], root=t.root), 0)
            with open(os.path.join(t.root, cc.R8["register"]), "a",
                      encoding="utf-8") as f:
                f.write("hand edit\n")
            buf = io.StringIO()
            with redirect_stdout(buf):
                self.assertEqual(cc.r8_main(["--check"], root=t.root), 1)
            self.assertIn("DRIFT", buf.getvalue())
        finally:
            t.close()


if __name__ == "__main__":
    unittest.main()
