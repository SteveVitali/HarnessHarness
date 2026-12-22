#!/usr/bin/env python3
"""gap-dx1-driver.py — the two-arm hosted driver of GAP-DX1 (R8.34).

Launch spec §2.4.1. Both arms run the same hosted mini-swe-agent through the
same proxy session; only the egress freeze named by each arm's cfg differs.
The order is: both arms' reachability probes, the proxy session, the lane
probe, then the pairs. A failed probe ends the window before the proxy
starts, so it costs no model spend (REQ-LA-219).

The driver schedules on `StopFacts` and each attempt's `stop_facts` only. It
keeps the graded `outcome` member unread until the window has ended
(REQ-LA-223); design values come from the frozen `--prereg`. Attempt settlement
and the integrity scan are `hh-w1 gap-slot`;
launching, receipts and the lane probe are w4-main-driver.py's functions.
"""
import argparse, collections, importlib.util, json, os, subprocess, sys, time

_HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "w4_main_driver", os.path.join(_HERE, "w4-main-driver.py"))
W4 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(W4)

INFRA = "infrastructure_failure"
MAX_RETRIES_PER_SLOT = 2
INFRA_MIN_ATTEMPTS = 10
CLOSE_RESERVE_S = 900  # settling the last slots and closing the session
GRANT_WAIT_S = 900     # the proxy answers between calls; one may run 300 s
# The lane probe's slot slice (R8.36a, DF-R8.36-2; ADR-0502), one value for the
# session grant and the hh-lane-probe/1 record (the R6.52 rule, bbf71808). The
# proxy reserves a call's worst case over the lane (output bound = the model
# cap): 65,873 µ$ for the probe body, 95,844 µ$ at the declared body bound.
# 250,000 µ$ is the P4-C and P4-X probe slice; W4 keeps its own 50,000 µ$.
PROBE_SLICE_MICROS = 250_000

class SessionLost(BaseException):
    """The proxy session stopped answering: it ends the window, never a slot."""

def plan(e_tasks, c_tasks, e_k, c_k, seed):
    """One unit per (task, replicate), both arms in it: units ordered by
    sha256(seed|task|replicate), the position in a pair by a seeded bit."""
    units = []
    for tasks, k in ((e_tasks, e_k), (c_tasks, c_k)):
        for t in tasks:
            for r in range(1, k + 1):
                first = int(W4.seeded_key(seed, [t, r, "slot"]), 16) % 2
                units.append((W4.seeded_key(seed, [t, r]), [
                    {"slot": f"gdx1-{arm}-{t}-r{r}", "arm": arm, "task": t,
                     "replicate": r, "attempt": 1}
                    for arm in ("AB" if first == 0 else "BA")]))
    return [members for _key, members in sorted(units, key=lambda u: u[0])]

# The whole input of the stop rules. No member is, or derives from, a reward,
# a pass or any other graded result.
StopFacts = collections.namedtuple("StopFacts", [
    "now", "slot_deadline_s", "compute_ceiling_epoch", "dead_man_epoch",
    "calendar_end_epoch", "spent_micros", "held_micros", "next_micros",
    "root_cap_micros", "settled", "infra", "proxy_stopped"])

def stop_cause(f):
    """`(cause, disposition)` when no further unit may start, else None. A
    unit starts only if its slot deadline and the close fit before every
    cut-off. A proxy that halted itself serves no further call."""
    if f.proxy_stopped:
        return "proxy_stopped", "withheld{infra}"
    if f.settled >= INFRA_MIN_ATTEMPTS and f.infra * 5 > f.settled:
        return "infrastructure", "withheld{infra}"
    for cause in ("dead_man", "compute_ceiling", "calendar_end"):
        if f.now + f.slot_deadline_s + CLOSE_RESERVE_S > getattr(f, cause + "_epoch"):
            return cause, "withheld{window_deadline}"
    if f.spent_micros + f.held_micros + f.next_micros > f.root_cap_micros:
        return "budget", "withheld{budget}"
    return None

class Window:
    """The pair scheduler. `fx` supplies open(m), launch(m), poll(h),
    kill(m, h), close(m), settle(m, h) -> the `hh-gap-dx-slot/1` document (it
    closes the attempt), booked(win), spent(), now() and sleep(s)."""

    def __init__(self, units, limits, fx):
        self.queue = collections.deque(units)
        self.planned = [m for u in units for m in u]
        self.limits, self.fx = limits, fx
        self.max_retries = len(self.planned) // 10
        self.live, self.attempts, self.retries = {}, [], 0
        self.final, self.withheld = {}, {}
        self.stop = self.stop_b = None

    def facts(self, unit):
        seen = {"now": self.fx.now(), "spent_micros": self.fx.spent(),
                "held_micros": len(self.live) * self.limits["slot_slice_micros"],
                "next_micros": len(unit) * self.limits["slot_slice_micros"],
                "settled": len(self.attempts),
                "infra": sum(a["stop_facts"]["class"] == INFRA for a in self.attempts),
                "proxy_stopped": any(a["stop_facts"]["cause"] == "proxy_stopped"
                                     for a in self.attempts)}
        return StopFacts(**{k: seen.get(k, self.limits.get(k))
                            for k in StopFacts._fields})

    def record(self, members_docs):
        """Book ended attempts; the infrastructure failures among them take
        one new attempt each, as one unit, within both retry bounds."""
        again = []
        for m, doc in members_docs:
            sf = doc["stop_facts"]
            self.attempts.append({"attempt_id": sid(m), "slot": m["slot"],
                                  "arm": m["arm"], "stop_facts": sf})
            if m["arm"] == "B" and sf["integrity"] and not self.stop_b:
                self.stop_b = {"attempt_id": sid(m), "causes": sf["integrity"],
                               "disposition": "withheld{integrity}"}
            if not sf["replans"]:
                self.final[m["slot"]] = {"attempt_id": sid(m), "doc": doc}
            elif (m["attempt"] <= MAX_RETRIES_PER_SLOT
                  and self.retries < self.max_retries):
                self.retries += 1
                again.append(dict(m, attempt=m["attempt"] + 1))
            else:
                self.final[m["slot"]] = {"attempt_id": sid(m), "doc": None,
                                         "unresolved": "retry_bound"}
        if again:
            self.queue.appendleft(again)
        self.fx.booked(self)

    def launch(self, unit):
        """Start every member or none: a member that cannot start ends the
        ones already started, and the whole unit is booked as one failure."""
        started = []
        try:
            for m in unit:
                self.fx.open(m)
            for m in unit:
                started.append((m, self.fx.launch(m)))
        except Exception as e:
            for m, h in started:
                self.fx.kill(m, h)
            for m in unit:
                self.fx.close(m)
            doc = failed(f"launch:{type(e).__name__}:{e}")
            return self.record([(m, doc) for m in unit])
        for m, h in started:
            self.live[sid(m)] = (m, h, self.fx.now())

    def reap(self):
        for k, (m, h, t0) in list(self.live.items()):
            if self.fx.poll(h) is None:
                if self.fx.now() - t0 <= self.limits["slot_deadline_s"]:
                    continue
                self.fx.kill(m, h)
            del self.live[k]
            self.record([(m, self.fx.settle(m, h))])

    def withhold(self, unit, disposition):
        for m in unit:
            self.withheld[m["slot"]] = disposition

    def run(self):
        while self.queue or self.live:
            self.reap()
            while self.queue:
                unit = self.queue[0]
                if self.stop_b:
                    self.withhold([m for m in unit if m["arm"] == "B"],
                                  self.stop_b["disposition"])
                    unit = [m for m in unit if m["arm"] == "A"]
                if unit and not self.stop:
                    if len(self.live) + len(unit) > self.limits["concurrency"]:
                        break
                    cause = stop_cause(self.facts(unit))
                    if cause and cause[0] == "budget" and self.live:
                        break  # a live slot's unspent slice may still come back
                    self.stop = cause
                self.queue.popleft()
                if self.stop:
                    self.withhold(unit, self.stop[1])
                elif unit:
                    self.launch(unit)
            if self.live:
                self.fx.sleep(2)

def sid(m):
    return f"{m['slot']}-a{m['attempt']}"

def failed(cause, integrity=()):
    return {"stop_facts": {"class": INFRA, "cause": cause, "replans": True,
                           "integrity": list(integrity)}}

def w1(a, *args):
    """One `hh-w1` subcommand's JSON document; a failure raises."""
    p = subprocess.run([a.w1_bin, *args], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr.strip()[-300:])
    return json.loads(p.stdout)

def probe_record_slice(q):
    """The adapter request with the GAP-DX1 probe slice on its slot.
    W4.run_lane_probe writes W4's constant there; W4's module is unchanged."""
    if q.get("op") == "lane_probe_record":
        q = dict(q, slot=dict(q["slot"], slice_micros=PROBE_SLICE_MICROS))
    return q

def probe_slice_holds(rec, sess):
    """The record's slice is the slice the session granted, and both are
    PROBE_SLICE_MICROS."""
    grant = ((sess.get("grants") or {}).get(W4.PROBE_SLOT_ID) or {}).get("slice_micros")
    return grant == PROBE_SLICE_MICROS and (rec.get("slot") or {}).get(
        "slice_micros", grant) == grant

def run_probes(a):
    """Both arms' probes, B first; `(records, None)` or the typed stop."""
    records = {}
    for arm in "BA":
        records[arm] = rec = w1(a, "egress-probe", "--cfg", a.cfgs[arm],
                                "--work", os.path.join(a.out, f"probe-{arm}"))
        if rec["disposition"] != "passed":
            return records, rec["disposition"]
        if rec["digest"] != a.arms[arm]["digest"]:
            return records, "withheld{admission:egress_profile}"
    return records, None

def write_window(a, window, win):
    """Replace the window record: after the probes and each booked attempt, so
    a lost host leaves every decision. Only `closure` adds outcomes."""
    f = os.path.join(a.out, "gap-dx1-window.json")
    with open(f + ".tmp", "w") as out:
        json.dump({"attempts": win.attempts, "stop_arm_b": win.stop_b, **window},
                  out, indent=1, sort_keys=True)
        os.fsync(out.fileno())
    os.replace(f + ".tmp", f)

class Effects:
    """The real effects over one open proxy session."""

    def __init__(self, a, store, booked):
        self.a, self.store, self.booked, self.tokens = a, store, booked, {}
        self.now, self.sleep = time.time, time.sleep

    def grant(self, k, ask):
        base = os.path.join(self.a.grant_dir, k)
        W4.write_secret_file(base + ".tmp", json.dumps(ask))
        os.rename(base + ".tmp", base + ".req")
        for _ in range(GRANT_WAIT_S * 2):
            if os.path.exists(base + ".rep"):
                rep = W4.read_json(base + ".rep")
                os.remove(base + ".rep")
                return rep.get("ok")
            time.sleep(0.5)
        raise SessionLost(f"no answer for {k}")

    def open(self, m):
        ok = self.grant(sid(m), {"slice_micros": self.a.slot_slice_micros,
                                 "effort": self.a.effort})
        if not ok:
            raise W4.LaunchRefused("grant_refused")
        self.tokens[sid(m)] = ok["token"]

    def launch(self, m):
        k = sid(m)
        a = argparse.Namespace(**dict(vars(self.a), cfg=self.a.cfgs[m["arm"]]))
        sess = {"grants": {k: {"slot_token": self.tokens[k]}}}
        return W4.launch_member(
            a, sess, dict(m, slot_id=k, arm="mini-swe-agent"), self.dir(m))

    def dir(self, m):
        return os.path.join(self.a.out, "slots", sid(m))

    def poll(self, h):
        return h[0].poll()

    def kill(self, m, h):
        h[0].terminate()
        try:
            h[0].wait(timeout=30)
        except subprocess.TimeoutExpired:
            h[0].kill()
            h[0].wait()
        subprocess.run(["podman", "rm", "-f", f"hh-ws1-{sid(m)}"],
                       capture_output=True)
        h[1].close()
        if os.path.exists(h[2]):
            os.remove(h[2])

    def close(self, m):
        self.grant(sid(m), {"revoke": True})

    def spent(self):
        rows = [e["payload"] for e in W4.read_events(self.store)
                if e.get("class") == "measurement.cost.attributed"]
        return sum((p.get("money") or {}).get("micro_units", 0) for p in rows)

    def request(self, m):
        """The settle request: the attempt's receipts by blob path, and how
        many of its reserved calls have no readable one."""
        k, evs = sid(m), W4.read_events(self.store)
        path = lambda ref: ref and W4._wal_recordings().blob_path(self.store, ref)  # noqa: E731
        bound = W4.bound_receipts(evs, self.store, k, self.a.run_id)
        budget = {e["payload"].get("holder", "")[3:]: e["payload"].get("budget_id")
                  for e in evs if e.get("class") == "control.budget.reserved"}
        got = {p.get("model_call_id") for _c, p, _r in bound}
        mine = {budget[c] for c in got if c in budget}
        return {"slot_id": k, "task": m["task"], "slot_dir": self.dir(m),
                "unreceipted": sum(b in mine and c not in got
                                   for c, b in budget.items()),
                "receipts": [
                    {"infra": p.get("infra") is True, "receipt": path(p["response_ref"]),
                     "body": path(r["proxy"]["downstream"]["body_ref"]),
                     "response": path(r["proxy"]["upstream"].get("response_body_ref"))}
                    for _c, p, r in bound]}

    def settle(self, m, h):
        self.kill(m, h)
        self.close(m)
        f = os.path.join(self.dir(m), "settle-request.json")
        try:
            with open(f, "w") as out:
                json.dump(self.request(m), out)
            doc = w1(self.a, "gap-slot", "--cfg", self.a.cfgs[m["arm"]], "--request", f)
            doc["cost_micros"] = W4.slot_cost_micros(W4.read_events(self.store), sid(m))
            return doc
        except Exception as e:
            # An attempt nobody could scan is not a clean one (REQ-LA-228).
            return failed(f"settle:{type(e).__name__}", ["unverifiable"])

def delta_e_refusal(tasks, k, finals):
    """None when every planned E slot resolved, else the typed refusal with
    all-planned bounds: unresolved counts as fail in B and pass in A for the
    lower bound, the reverse for the upper (REQ-LA-222)."""
    lower = upper = 0
    cells = []
    for t in tasks:
        for arm, sign in (("A", -1), ("B", 1)):
            got = [s["pass"] for s in finals if (s["task"], s["arm"]) == (t, arm)]
            passed, unresolved = got.count(True), k - got.count(True) - got.count(False)
            lower += sign * (passed + (unresolved if arm == "A" else 0))
            upper += sign * (passed + (unresolved if arm == "B" else 0))
            if unresolved:
                cells.append({"task": t, "arm": arm, "unresolved": unresolved})
    return cells and {"disposition": "inconclusive{unresolved_cell}", "cells": cells,
                      "all_planned_bounds": {"lower": lower, "upper": upper,
                                             "denominator": k * len(tasks)}} or None

def closure(a, win):
    """The end-of-window record. Outcomes are read here for the first time."""
    finals = []
    for m in win.planned:
        end = win.final.get(m["slot"]) or {"doc": None}
        outcome = (end["doc"] or {}).get("outcome") or {"pass": None,
                                                        "review_required": False}
        finals.append({**end, **outcome, "slot": m["slot"], "task": m["task"],
                       "arm": m["arm"], "withheld": win.withheld.get(m["slot"])})
    return {"stop": win.stop and {"cause": win.stop[0], "disposition": win.stop[1]},
            "stop_arm_b": win.stop_b, "attempts": win.attempts,
            "retries": win.retries, "finals": finals,
            "review_required": [s["slot"] for s in finals if s["review_required"]],
            "delta_e_refusal": delta_e_refusal(a.e_tasks, a.e_replicates, finals)}

def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    for name in ("prereg", "prereg-sha256", "cfg-a", "cfg-b", "w1-bin", "fp-continuation-bin",
                 "admission-mini", "arm-layers", "proxy-session", "proxy-bin", "lane-file",
                 "authorization-file", "pricing", "store-root", "run-id", "listen", "out"):
        ap.add_argument("--" + name, required=True)
    for name in ("compute-ceiling-epoch", "dead-man-epoch", "calendar-end-epoch"):
        ap.add_argument("--" + name, type=int, required=True)
    a = ap.parse_args()
    vars(a).update(W4.read_json(a.prereg)["design"])  # tasks, k, seed, caps, arms
    with open(a.prereg, "rb") as f:
        prereg_sha256 = W4.sha256_hex(f.read())
    built = {"max_new_attempts_per_slot": MAX_RETRIES_PER_SLOT, "infra_stop_over_ppm": 200_000,
             "infra_stop_min_attempts": INFRA_MIN_ATTEMPTS, "max_new_attempts_per_window": a.trials // 10}
    if {k: vars(a).get(k) for k in built} != built or a.prereg_sha256 != prereg_sha256:
        ap.error("not the frozen pre-registration, or not the rules it froze")
    both = [dict(W4.read_json(c), freeze_file=None) for c in (a.cfg_a, a.cfg_b)]
    if both[0] != both[1]:
        ap.error("the arms' cfgs differ in more than freeze_file")
    if W4.read_json(a.lane_file)["upstream_concurrency"] != a.upstream_bound:
        ap.error("the lane file does not carry the frozen upstream bound")
    units = plan(a.e_tasks, a.c_tasks, a.e_replicates, a.c_replicates, a.seed)
    stamp = lambda: time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())  # noqa: E731
    a.cfgs, a.window = {"A": a.cfg_a, "B": a.cfg_b}, "gap-dx1"
    a.arm_layers = W4.read_json(a.arm_layers)
    a.model_upstream = int(a.listen.rsplit(":", 1)[1])
    a.grant_dir = os.path.join(a.out, "grants")
    os.makedirs(a.grant_dir, mode=0o700)
    adapter = lambda q: W4.call_adapter(a.fp_continuation_bin, probe_record_slice(q))  # noqa: E731
    pricing = W4.load_probe_pricing(a.pricing, a.model)
    lane_plan = W4.lane_probe_plan(adapter, pricing, a.effort)
    window = {"schema": "hh-gap-dx-window/1", "run_id": a.run_id, "seed": a.seed,
              "prereg_sha256": prereg_sha256,
              "started_at": stamp(), "planned": [[m["slot"] for m in u] for u in units]}
    win = Window(units, vars(a), None)
    shim, rc = None, 0
    sess_file, sentinel = (os.path.join(a.out, n)
                           for n in ("proxy-session.json", "proxy.sentinel"))
    try:
        window["probes"], bad = run_probes(a)
        write_window(a, window, win)
        if not bad:
            shim = subprocess.Popen([
                sys.executable, a.proxy_session, "--proxy-bin", a.proxy_bin,
                "--store-root", a.store_root, "--run-id", a.run_id,
                "--listen", a.listen, "--lane-file", a.lane_file,
                "--authorization-file", a.authorization_file, "--mode", "live",
                "--slots", f"{W4.PROBE_SLOT_ID}:{PROBE_SLICE_MICROS}:{a.effort}",
                "--grant-dir", a.grant_dir, "--session-out", sess_file,
                "--sentinel", sentinel, "--poll-seconds", "1",
                "--max-wait-seconds", "86400"], stdout=subprocess.DEVNULL)
            while not os.path.exists(sess_file) and shim.poll() is None:
                time.sleep(0.5)
            time.sleep(1)  # the shim writes the file in one call, after its grants
            sess = W4.read_json(sess_file)
            window["lane_probe"], ok = W4.run_lane_probe(
                a, sess, a.out, adapter, pricing, lane_plan)
            if ok and not probe_slice_holds(window["lane_probe"], sess):
                window["lane_probe"]["disposition"], ok = "failed{probe_slice_mismatch}", False
            bad = None if ok else "withheld{infra}"
        if bad:
            win.stop = ("probe", bad)
            for u in units:
                win.withhold(u, bad)
        else:
            win.fx = Effects(a, a.store_root, lambda w: write_window(a, window, w))
            win.fx.grant(W4.PROBE_SLOT_ID, {"revoke": True})
            win.run()
    except (Exception, SessionLost) as e:
        window["driver_failure"], rc = f"{type(e).__name__}: {e}", 4
    finally:
        for m, h, _t in win.live.values():
            win.fx.kill(m, h)  # the shim revokes what is still granted
        if shim:
            open(sentinel, "w").close()
            try:
                shim_rc = shim.wait(timeout=GRANT_WAIT_S)
            except subprocess.TimeoutExpired:
                shim.kill()
                shim_rc = "timeout"
            granted = [W4.PROBE_SLOT_ID] + (list(win.fx.tokens) if win.fx else [])
            window["teardown"] = W4.verify_session_end(sess_file, granted, shim_rc)
            rc = rc or (0 if window["teardown"]["status"] == "clean" else 5)
        window.update(closure(a, win), ended_at=stamp())
        write_window(a, window, win)
    return rc or (3 if win.stop or win.stop_b else 0)

if __name__ == "__main__":
    sys.exit(main())
