#!/usr/bin/env python3
"""Self-tests for cap5_closure.py's Round-8 and Round-9 profiles (CAP8.2,
manifest 399; CAP9.2, manifest 423).

Each case builds a small synthetic record tree in a temporary directory and
runs ``r8_compute`` / ``r8_main`` (or their ``r9_`` forms) over it, so every check of the profile has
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


TIP = "7edb7e5a792bdc8b46443f0ccfe0437108caa275"
CLOSED = "**DONE** 2026-12-25T00:00:00Z (test)"
R9_HOMES = ("DF-R8.10-1", "DF-R8.16-1", "DF-CAP8.2-2", "DF-R9.15-1",
            "DF-CAP9.1-1", "DF-CAP9.1-2", "DF-CAP9.1-3", "DF-CAP9.1-4",
            "DF-CAP9.1-5")
UNUSED = "`unused{dx1_rerun_declined}`"


def g48_text(sums="26/28", eng="26/28"):
    """A signed GATE-G48 whose rulings carry every id of R9_G48_MOVES."""
    adr = {"1": "(ADR-0504)", "5": "(ADR-0509)", "6": "(ADR-0502)"}
    L = ["Status: PASSED", "## Operator rulings"]
    for num, _, to, ids in cc.R9_G48_MOVES:
        L.append("%s. **x:** %s move → %s%s." % (
            num, ", ".join(ids), to, adr.get(num, "")))
    return "\n".join(L + [
        "- **Engineering closed** (x): = **%s**" % eng,
        "- **Requirement satisfied** (MET + MET-DIFFERENTLY): = **%s**"
        % sums, "## Signature", "signed"]) + "\n"


class Tree9:
    """A synthetic record tree holding every R9 input. After GATE-G48 it has
    15 satisfied ids, 10 waived posting ids and three others."""

    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        m8 = [(i, frm) for i, frm, _, _ in cc.R8_MOVES]
        m8 += [(i, frm) for _, frm, _, ids in cc.R9_G48_MOVES for i in ids]
        m8 += [("REQ-LA-009", "PARTIAL"), ("REQ-LA-014", "PARTIAL"),
               ("REQ-LE-140", "WAIVED(ADR-0499)")]
        self.m8 = m8
        waived = cc.R9_G48_MOVES[0][3] + ("REQ-LE-140",)
        self.m9 = [("REQ-LA-009", "id", "PARTIAL", "ev", "DF-R8.10-1"),
                   ("REQ-LA-014", "id", "MET", "ev", "accepted")] + [
            (i, "id", "WAIVED(ADR-0499)" if i == "REQ-LE-140" else
             "WAIVED(ADR-0504)", "ev", "accepted") for i in waived] + [
            ("DF-R8.10-1", "df-row", "PARTIAL", "ev", "DF-R8.10-1"),
            ("DF-R8.10-2", "df-row", "MET", "ev", "accepted")]
        self.cov = {"ids": [{"id": "REQ-LA-009", "live_home": "DF-R8.10-1"},
                            {"id": "REQ-LA-014", "live_home": "DF-R8.10-2"}],
                    "deferred_beyond_round9": [{"id": i} for i in waived]}
        self.amend = [{"change": {"op": "defer", "id": "DF-R8.10-1"}},
                      {"change": {"op": "append-id", "id": "DF-R9.15-1"}}]
        self.df = dict({k: OPEN for k in R9_HOMES}, **{"DF-R8.10-2": CLOSED})
        self.g48 = g48_text("15/28", "15/28")
        self.g51 = "Status: PASSED\n(d) No new window (Recommended)\n"
        self.h37 = "Status: DONE\nn/a{dx1_rerun_declined}\n"
        self.rows = [("402", "GATE-G50", "gate", "STOP", "none"),
                     ("403", "R9.1", "ticket", "—", "USD 0"),
                     ("414", "GATE-G53", "gate", UNUSED, "the spend gate"),
                     ("420", "HUMAN-H37", "human", "—", ""),
                     ("421", "R9.12", "skeleton", "`unused{gh7_kept_off}`",
                      ""),
                     ("424", "GATE-G55", "gate", "STOP", "none")]
        self.readouts = {"GATE-G50": "Status: PASSED\n"}
        self.dbm = False
        self.tamper = ""
        self.read_at = "2026-12-31T12:00:00Z"
        self.runs = [{"sha": TIP, "id": 2, "conclusion": "success"},
                     {"sha": "aa" * 20, "id": 1, "conclusion": "success"}]
        self.vd = {"verdict": "verified", "mismatch_count": 0, "mode":
                   "deploy", "commit": TIP,
                   "pages_run": {"conclusion": "success"}}

    def file(self, rel, text):
        p = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)

    def write(self):
        put = lambda k, t: self.file(cc.R9[k], t)  # noqa: E731
        row = "%s,MUST,§x,%s,%s,%s,R9.7,,,%s,n,engineered,engineered,,"
        put("matrix8", "\n".join([HDR] + [
            row % (i, "adopted", v, "e", "") for i, v in self.m8]) + "\n")
        put("matrix", "\n".join([HDR] + [row % r for r in self.m9]) + "\n")
        put("coverage", json.dumps(self.cov))
        put("amendments", "\n".join(json.dumps(a) for a in self.amend))
        put("deferrals", "\n".join(
            "| %s (V) | item | why | unblocked | verify | proxy | %s |"
            % kv for kv in self.df.items()) + "\n")
        put("manifest", "".join(
            "| %s | `%s_%s__x.md` | Round 9 | %s | w | %s |\n"
            % (q, q, t, k, st) for q, t, k, st, _ in self.rows))
        for q, t, _, _, spend in self.rows:
            self.file("docs/tickets/%s_%s__x.md" % (q, t),
                      "- **Spend:** %s · x\n" % spend if spend else "x\n")
        for g, t in self.readouts.items():
            self.file("docs/build/readouts/%s.md" % g, t)
        for k in ("g48", "g51", "h37"):
            put(k, getattr(self, k))
        prs = [probe("LR-1", {"delete_branch_on_merge": self.dbm}),
               probe("LR-5", {"main": TIP}),
               probe("LR-6", {"runs": self.runs})]
        for x in prs:
            x["read_at"] = self.read_at
        prs[0]["raw"] += self.tamper
        put("probes", json.dumps({"close_at": "2026-12-31T13:00:00Z",
                                  "probes": prs}))
        put("vd", json.dumps(self.vd))
        self.file("docs/adr/ADR-0001-a.md", "- **Status:** Proposed — x\n"
                  "- **Ticket:** R9.5 (x)\n")
        self.file("docs/adr/ADR-0002-b.md", "- **Status:** Accepted — was: "
                  "Proposed\n- **Ticket:** R9.6\n")
        self.file("docs/adr/ADR-0003-c.md", "- **Status:** Proposed\n"
                  "- **Ticket:** R6.34\n")


class Round9(unittest.TestCase):
    def go(self, change=None):
        t = Tree9()
        try:
            if change:
                change(t)
            t.write()
            packet, reg, spend, ok = cc.r9_compute(t.root)
        finally:
            t.tmp.cleanup()
        bad = sorted(k for k, v in verdicts(packet).items() if v == "fail")
        self.assertEqual(ok, not bad)
        return packet, reg, spend, bad

    def fails(self, check, change):
        self.assertIn(check, self.go(change)[3])

    def test_happy_path(self):
        p, reg, spend, bad = self.go()
        self.assertEqual(bad, [])
        self.assertEqual(p["sums"]["after_gate_g48"]["requirement_satisfied"],
                         15)
        self.assertEqual(p["sums"]["after_cap9_2"], {
            "engineering_closed": 16, "requirement_satisfied": 16, "of": 28})
        self.assertEqual([m["id"] for m in p["moves"]], ["REQ-LA-014"])
        homes = {x["id"]: x["home"] for x in p["routing"]}
        self.assertEqual(len(homes), 12)
        self.assertEqual(homes["REQ-LE-140"], "ADR-0499")
        self.assertEqual(homes["REQ-LE-137"], "ADR-0504")
        self.assertIn("routed, never satisfied", reg)
        self.assertEqual(p["adrs"], {"proposed": ["ADR-0001", "ADR-0003"],
                                     "proposed_round9": ["ADR-0001"]})
        basis = {r["row"]: r["basis"] for r in p["spend"]["rows"]}
        self.assertEqual(basis["GATE-G53"], "n/a{dx1_rerun_declined}")
        self.assertTrue(basis["HUMAN-H37"].startswith("n/a{dx1"))
        self.assertIn("unused{gh7_kept_off}", basis["R9.12"])
        self.assertEqual(basis["R9.1"], "$0, basis: no billed act")
        self.assertIn("not run yet", basis["GATE-G55"])
        self.assertIn("4 at $0, 2 n/a", spend)

    def test_start_must_equal_the_signed_readout(self):
        self.fails("S-start", lambda t: setattr(t, "g48", g48_text()))
        self.fails("S-start", lambda t: setattr(
            t, "g48", t.g48.replace("REQ-LH-018", "REQ-LH-019")))
        self.fails("S-start", lambda t: setattr(
            t, "g48", t.g48.replace("PASSED", "PENDING")))

    def test_universe_and_denominator(self):
        self.fails("S-universe", lambda t: t.m9.pop(1))
        self.fails("S-denominator", lambda t: t.amend.append(
            {"change": {"op": "append-id", "id": "REQ-LA-999"}}))

    def test_move_needs_a_discharged_home(self):
        self.fails("S-moves", lambda t: t.df.update({"DF-R8.10-2": OPEN}))

    def test_probes_and_deploys(self):
        self.fails("P-sha256", lambda t: setattr(t, "tamper", " "))
        self.fails("P-fresh", lambda t: setattr(
            t, "read_at", "2026-12-30T12:00:00Z"))
        self.fails("P-fresh", lambda t: setattr(
            t, "read_at", "2026-12-31T14:00:00Z"))
        self.fails("VD-tip", lambda t: t.vd.update(mismatch_count=1))
        self.fails("VD-tip", lambda t: t.vd.update(commit="bb" * 20))
        self.fails("VD-deploys", lambda t: t.runs[1].update(
            conclusion="failure"))
        self.fails("VD-deploys", lambda t: t.runs.pop(0))
        self.fails("VD-gh7", lambda t: setattr(t, "dbm", True))

    def test_routing(self):
        self.fails("R-every-id", lambda t: t.df.update(
            {"DF-R8.10-1": CLOSED}))
        self.fails("R-deferred", lambda t: t.df.update(
            {"DF-R8.10-1": CLOSED}))
        self.fails("R-open-rows", lambda t: t.df.update({"DF-X-1": OPEN}))
        self.fails("R-open-rows", lambda t: t.df.update(
            {"DF-CAP9.1-5": CLOSED}))

    def test_lead_tokens(self):
        self.fails("T-lead", lambda t: t.df.update(
            {"DF-X-2": "OPEN x · **DONE — 2026-01-02 (y)**"}))
        self.fails("T-verdicts", lambda t: t.df.update(
            {"DF-R8.10-2": OPEN}))

    def test_gates(self):
        self.fails("G-gates", lambda t: t.readouts.update(
            {"GATE-G50": "Status: PENDING\n"}))
        self.fails("G-gates", lambda t: t.readouts.clear())

    def test_spend(self):
        self.fails("SP-declined", lambda t: setattr(
            t, "h37", "Status: PENDING\nn/a{dx1_rerun_declined}\n"))
        self.fails("SP-declined", lambda t: setattr(
            t, "g51", "Status: PASSED\n(a) one new window\n"))
        self.fails("SP-rows", lambda t: t.rows.append(
            ("404", "R9.2", "ticket", "—", "USD 5")))

    def test_check_mode(self):
        t = Tree9()
        try:
            t.write()
            with redirect_stdout(io.StringIO()):
                self.assertEqual(cc.r9_main([], root=t.root), 0)
                self.assertEqual(cc.r9_main(["--check"], root=t.root), 0)
                t.file(cc.R9["spend_md"], "hand edit\n")
                self.assertEqual(cc.r9_main(["--check"], root=t.root), 1)
        finally:
            t.tmp.cleanup()


if __name__ == "__main__":
    unittest.main()
