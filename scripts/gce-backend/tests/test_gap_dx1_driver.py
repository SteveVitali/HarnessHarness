#!/usr/bin/env python3
"""Offline battery for gap-dx1-driver.py (R8.34, R8.35; REQ-LA-216/219/222/223/228). The
scheduler runs over a fake clock and fake slots, the session shim over the
fake proxy of test_ws1_proxy_session_end.py. No provider, cell or cloud."""
import argparse, hashlib, importlib.util, json, os, socket, subprocess, sys, tempfile, unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))

def load(path):
    spec = importlib.util.spec_from_file_location("m", os.path.join(HERE, path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

D = load("../gap-dx1-driver.py")
SHIM = load("test_ws1_proxy_session_end.py")
UNITS = lambda: D.plan(["e1", "e2", "e3"], [f"c{i}" for i in range(9)], 8, 2, "s")  # noqa: E731
LIMITS = {"slot_deadline_s": 10, "compute_ceiling_epoch": 9e9, "dead_man_epoch": 9e9,
          "calendar_end_epoch": 9e9, "slot_slice_micros": 10, "root_cap_micros": 10 ** 6,
          "concurrency": 4}

OUT = tempfile.TemporaryDirectory()

DESIGN = {"e_tasks": ["e"], "c_tasks": ["c"], "e_replicates": 1, "c_replicates": 1,
          "seed": "s", "concurrency": 2, "slot_deadline_s": 60, "slot_slice_micros": 50,
          "root_cap_micros": 10 ** 6, "model": "m", "effort": "high", "upstream_bound": 3,
          "trials": 80, "max_new_attempts_per_slot": 2, "max_new_attempts_per_window": 8,
          "infra_stop_over_ppm": 200000, "infra_stop_min_attempts": 10,
          "arms": {"A": {"digest": "digest-A"}, "B": {"digest": "digest-B"}}}

with open(os.path.join(HERE, "fixtures", "gap-dx1-fakes.py")) as _f:
    BIN = _f.read()

def drive(d, sha=None, **changes):
    """Run `main()` once in directory `d`; `(exit code, window record, log)`."""
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        listen = "127.0.0.1:%d" % s.getsockname()[1]
    files = {"cfg-a": '{"freeze_file": "a"}', "cfg-b": '{"freeze_file": "b"}',
             "prereg": json.dumps({"design": DESIGN}),
             "arm-layers": json.dumps({"mini-swe-agent": {"e": "img", "c": "img"}}),
             "pricing": '{"model_ref": {"provider_model_id": "m"}}',
             **dict.fromkeys(("admission-mini", "authorization-file"), "{}"),
             "lane-file": '{"upstream_concurrency": 3}',
             **dict.fromkeys(("w1-bin", "fp-continuation-bin", "proxy-bin"), BIN), **changes}
    for name, text in {**files, "podman": BIN}.items():
        with open(os.path.join(d, name), "w") as f:
            f.write(text)
        os.chmod(os.path.join(d, name), 0o755)
    sha = sha or hashlib.sha256(files["prereg"].encode()).hexdigest()
    argv = ["x", "--run-id", "run", "--listen", listen, "--proxy-session", str(SHIM.SHIM)]
    argv += ["--prereg-sha256", sha]
    argv += [w for k in [*files, "store-root", "out"] for w in ("--" + k, os.path.join(d, k))]
    for k in ("compute-ceiling-epoch", "dead-man-epoch", "calendar-end-epoch"):
        argv += ["--" + k, "9999999999"]
    path = {"PATH": d + os.pathsep + os.environ["PATH"], "OLLAMA_API_KEY": "fixture-not-a-key"}
    with mock.patch.object(sys, "argv", argv), mock.patch.dict(os.environ, path):
        rc = D.main()
    with open(f"{d}/out/gap-dx1-window.json") as f, open(f"{d}/log") as g:
        return rc, json.load(f), g.read().splitlines()

class Doc(dict):
    """A settled attempt whose graded result must not be read."""
    def __getitem__(self, k):
        assert k != "outcome", "the scheduler read an outcome"
        return super().__getitem__(k)
    def get(self, k, default=None):
        return self[k] if k in self else default

class Fake:
    """Each slot runs one tick; `script(m)` gives (class, integrity) or raises."""
    def __init__(self, script=lambda m: ("scored", [])):
        self.t, self.script, self.log, self.live, self.peak = 0, script, [], set(), 0
    def now(self): return self.t
    def sleep(self, _s): self.t += 1
    def spent(self): return 0
    def poll(self, h): return 0 if self.t > h else None
    def open(self, m): self.log.append(("open", D.sid(m)))
    def kill(self, m, h): self.log.append(("kill", D.sid(m)))
    def close(self, m): self.live.discard(D.sid(m))
    def booked(self, win):
        D.write_window(argparse.Namespace(out=OUT.name), {"schema": "w"}, win)
    def launch(self, m):
        if self.script(m) == "refuse":
            raise D.W4.LaunchRefused("image_absent")
        self.log.append(("launch", D.sid(m)))
        self.live.add(D.sid(m))
        self.peak = max(self.peak, len(self.live))
        return self.t
    def settle(self, m, h):
        self.close(m)
        cls, integrity = self.script(m)
        return Doc(outcome={"pass": True}, stop_facts={
            "class": cls, "cause": "x", "replans": cls == D.INFRA, "integrity": integrity})

def window(script=None, units=None, **limits):
    fx = Fake(script) if script else Fake()
    win = D.Window(units or UNITS(), LIMITS | limits, fx)
    win.run()
    return win, [k for what, k in fx.log if what == "launch"], fx

class GapDx1(unittest.TestCase):
    def test_the_seeded_pairs_launch_together_and_no_outcome_is_read(self):
        units = UNITS()
        self.assertEqual((len(units), sum(map(len, units))), (42, 84))
        keys = [D.W4.seeded_key("s", [u[0]["task"], u[0]["replicate"]]) for u in units]
        self.assertEqual(keys, sorted(keys))
        self.assertEqual({"".join(m["arm"] for m in u) for u in units}, {"AB", "BA"})
        win, launched, fx = window()
        self.assertEqual(launched, [D.sid(m) for u in units for m in u])
        self.assertEqual((fx.peak, len(win.final), win.stop), (4, 84, None))
        with open(f"{OUT.name}/gap-dx1-window.json") as f:  # kept before the end
            self.assertEqual(json.load(f)["attempts"], win.attempts)

    def test_stop_rules(self):
        """Each permitted cause, at its boundary; the facts name no outcome."""
        ok = dict(zip(D.StopFacts._fields, [-D.CLOSE_RESERVE_S, 10, 10, 10, 10, 0, 0, 5, 5, 10, 2, False]))
        self.assertIsNone(D.stop_cause(D.StopFacts(**ok)))
        self.assertIsNone(D.stop_cause(D.StopFacts(**ok | {"settled": 9, "infra": 9})))
        for change, cause in (({"infra": 3}, "infrastructure"), ({"spent_micros": 1}, "budget"),
                              ({"held_micros": 1}, "budget"), ({"dead_man_epoch": 9}, "dead_man"),
                              ({"compute_ceiling_epoch": 9}, "compute_ceiling"),
                              ({"calendar_end_epoch": 9}, "calendar_end"),
                              ({"proxy_stopped": True}, "proxy_stopped")):
            self.assertEqual(D.stop_cause(D.StopFacts(**ok | change))[0], cause)
        self.assertFalse([f for f in D.StopFacts._fields
                          if any(w in f for w in ("pass", "reward", "outcome", "grade"))])
        win, launched, _fx = window(lambda m: (D.INFRA, []))
        self.assertEqual(win.stop, ("infrastructure", "withheld{infra}"))
        self.assertLess(len(launched), 16)
        win, launched, _fx = window(root_cap_micros=30)  # held slices come back
        self.assertEqual((len(launched), win.stop), (84, None))

    def test_retries_are_bounded_per_slot_and_per_window(self):
        bad = "gdx1-A-e1-r1"
        win, launched, _fx = window(lambda m: (D.INFRA if m["slot"] == bad else "scored", []))
        self.assertEqual([k for k in launched if bad in k], [f"{bad}-a{n}" for n in (1, 2, 3)])
        self.assertEqual((win.retries, win.final[bad]["unresolved"]), (2, "retry_bound"))
        # 10 % of 20 planned slots is 2, although three slots fail once.
        once = lambda m: (D.INFRA if m["attempt"] == 1 and m["task"] == "c0"  # noqa: E731
                          and m["slot"] != "gdx1-A-c0-r1" else "scored", [])
        win, _l, _fx = window(once, D.plan(["c0"], [f"c{i}" for i in range(1, 5)], 2, 2, "s"))
        self.assertEqual((win.retries, sum("unresolved" in f for f in win.final.values())), (2, 1))

    def test_a_half_launched_pair_is_rolled_back_and_retried_as_a_pair(self):
        unit = UNITS()[:1]
        last = unit[0][1]["slot"]
        win, launched, fx = window(lambda m: "refuse" if (m["slot"], m["attempt"]) == (last, 1)
                                   else ("scored", []), unit * 10)
        self.assertEqual([w for w, _k in fx.log[:4]], ["open", "open", "launch", "kill"])
        self.assertEqual([k[-2:] for k in launched[1:3]], ["a2", "a2"])

    def test_a_seeded_leak_stops_arm_b_only(self):
        for arm in "BA":
            win, launched, _fx = window(lambda m: ("scored", ["repo_solution:receipts[0]"]
                                                   if m["arm"] == arm else []))
            self.assertEqual(sum("-A-" in k for k in launched), 42)
            self.assertEqual(sum("-B-" in k for k in launched), 2 if arm == "B" else 42)
            self.assertEqual(set(win.withheld.values()),
                             {"withheld{integrity}"} if arm == "B" else set())

    def test_unresolved_e_slot_refuses_delta_e_with_bounds(self):
        rows = [{"task": "t", "arm": a, "pass": p}
                for a, p in (("A", True), ("A", False), ("B", True), ("B", None))]
        got = D.delta_e_refusal(["t"], 2, rows)
        self.assertEqual(got["disposition"], "inconclusive{unresolved_cell}")
        self.assertEqual(got["all_planned_bounds"], {"lower": 0, "upper": 1, "denominator": 2})
        self.assertEqual(D.delta_e_refusal(["t"], 2, rows[1:3])["all_planned_bounds"],
                         {"lower": 0, "upper": 2, "denominator": 2})
        self.assertIsNone(D.delta_e_refusal(["t"], 1, rows[1:3]))

    def test_a_wrong_probe_ends_the_window_before_the_proxy(self):
        wrong = BIN.replace('"passed"', '"withheld{probe_failed:github.com}"')
        other = BIN.replace('"digest-" + arm', '"another epoch"')
        for w1, why in ((wrong, "withheld{probe_failed:github.com}"),
                        (other, "withheld{admission:egress_profile}")):
            with tempfile.TemporaryDirectory() as d:
                rc, rec, log = drive(d, **{"w1-bin": w1})
            self.assertEqual((rc, log), (3, ["egress-probe B"]))
            self.assertEqual(rec["stop"], {"cause": "probe", "disposition": why})
            self.assertEqual({s["withheld"] for s in rec["finals"]}, {why})
        # The cfgs may differ in the freeze only; the record, its rules and the lane are frozen.
        other = json.dumps({"design": {**DESIGN, "max_new_attempts_per_slot": 3}})
        for bad in ({"cfg-b": '{"deadline": 1}'}, {"lane-file": '{"upstream_concurrency": 2}'},
                    {"prereg": other}, {"sha": "0" * 64}):
            with tempfile.TemporaryDirectory() as d, self.assertRaises(SystemExit):
                drive(d, **bad)

    def test_main_drives_a_whole_window_to_a_clean_teardown(self):
        """DF-R8.34-1: every step of the paid path, in order, with fake binaries."""
        with tempfile.TemporaryDirectory() as d:
            rc, rec, log = drive(d)
            left = [f for _p, _d, fs in os.walk(d) for f in fs if f == "slot-token"]
        self.assertEqual((rc, rec.get("driver_failure"), left), (0, None, []))
        probe = "w4-lane-probe"
        self.assertEqual(log[:7], [
            "egress-probe B", "egress-probe A", "proxy configure", f"proxy register_slot {probe}",
            "lane-probe pass", f"proxy revoke_slot {probe}", log[6]])
        self.assertEqual(log[-1], "proxy stop")
        slots = [f"gdx1-{arm}-{t}-r1" for arm in "AB" for t in "ce"]
        for slot in slots:
            k, arm = slot + "-a1", slot[5]
            steps = [line for line in log[6:] if k in line]
            # The last revocation is the shim's own closing sweep.
            self.assertEqual(steps, [
                f"proxy register_slot {k}", f"arm-run {arm} {k}", f"podman hh-ws1-{k}",
                f"proxy revoke_slot {k}", f"gap-slot {arm} {k} 1 0", f"proxy revoke_slot {k}"])
        self.assertEqual(sorted(s["slot"] for s in rec["finals"]), slots)
        self.assertEqual({(s["pass"], s["doc"]["cost_micros"]) for s in rec["finals"]}, {(True, 7)})
        self.assertEqual((rec["stop"], rec["stop_arm_b"], rec["delta_e_refusal"]), (None,) * 3)
        self.assertEqual((rec["lane_probe"]["disposition"], rec["teardown"]["status"]),
                         ("pass", "clean"))
        self.assertEqual(rec["prereg_sha256"], hashlib.sha256(
            json.dumps({"design": DESIGN}).encode()).hexdigest())

    def test_the_probe_grant_and_its_record_carry_one_slice(self):
        """R8.36a (DF-R8.36-2): the GAP-DX1 value, never W4's, on both."""
        with tempfile.TemporaryDirectory() as d:
            rc, rec, _log = drive(d)
            with open(f"{d}/out/proxy-session.json") as f:
                grant = json.load(f)["grants"]["w4-lane-probe"]["slice_micros"]
        self.assertEqual((rc, grant, rec["lane_probe"]["slot"]["slice_micros"]),
                         (0, D.PROBE_SLICE_MICROS, D.PROBE_SLICE_MICROS))
        self.assertNotEqual(D.PROBE_SLICE_MICROS, D.W4.PROBE_SLICE_MICROS)
        with tempfile.TemporaryDirectory() as d, \
                mock.patch.object(D, "probe_record_slice", lambda q: q):
            rc, rec, log = drive(d)
        self.assertEqual((rc, rec["lane_probe"]["disposition"], rec["stop"]),
                         (3, "failed{probe_slice_mismatch}",
                          {"cause": "probe", "disposition": "withheld{infra}"}))
        self.assertNotIn("arm-run", " ".join(log))

    def test_a_slot_grant_and_its_receipts_go_through_the_open_session(self):
        with tempfile.TemporaryDirectory() as d:
            for name, text in (("proxy", SHIM.FAKE), ("json", "{}")):
                with open(os.path.join(d, name), "w") as f:
                    f.write(text)
            os.chmod(os.path.join(d, "proxy"), 0o755)
            a = argparse.Namespace(grant_dir=d, out=d, run_id="run")
            shim = subprocess.Popen(
                [sys.executable, str(SHIM.SHIM), "--proxy-bin", f"{d}/proxy", "--store-root", d,
                 "--run-id", "run", "--listen", "h:1", "--lane-file", f"{d}/json",
                 "--authorization-file", f"{d}/json", "--slots", "p:1:high", "--grant-dir", d,
                 "--session-out", f"{d}/s/sess", "--sentinel", f"{d}/done", "--poll-seconds", "1"],
                env=dict(os.environ, OLLAMA_API_KEY="fixture-not-a-key"), stdout=subprocess.DEVNULL)
            self.addCleanup(shim.kill)
            fx = D.Effects(a, d, None)
            self.assertEqual(fx.grant("x", {"slice_micros": 5, "effort": "high"}), {"token": "tok-x"})
            self.assertEqual(fx.grant("x", {"revoke": True}), {})
            open(f"{d}/done", "w").close()
            self.assertEqual(shim.wait(timeout=60), 0)
            self.assertEqual(D.W4.verify_session_end(f"{d}/s/sess", ["p", "x"], 0)["status"], "clean")
            # One receipted call, one that never got its receipt, one of another slot.
            m = {"slot": "s", "attempt": 1, "task": "t"}
            os.makedirs(f"{d}/blobs")
            with open(f"{d}/blobs/r", "w") as f:
                json.dump({"proxy": {"slot_id": "s-a1", "phase_run_id": "run", "upstream": {},
                                     "downstream": {"body_ref": "sha256:b"}}}, f)
            rows = [("control.budget.reserved", {"holder": f"mc:{c}", "budget_id": b})
                    for c, b in (("c1", "b1"), ("c2", "b1"), ("c3", "b2"))]
            rows += [("model.call.completed", {"model_call_id": "c1", "response_ref": "sha256:r"})]
            with open(f"{d}/events.wal", "w") as f:
                f.writelines(json.dumps({"k": "e", "v": {"class": c, "payload": p}}) + "\n"
                             for c, p in rows)
            with mock.patch.object(D, "GRANT_WAIT_S", 0), self.assertRaises(D.SessionLost):
                fx.close(m)
            got = fx.request(m)
            self.assertEqual((got["unreceipted"], got["receipts"]), (1, [
                {"infra": False, "receipt": f"{d}/blobs/r", "body": f"{d}/blobs/b", "response": None}]))

if __name__ == "__main__":
    unittest.main()
