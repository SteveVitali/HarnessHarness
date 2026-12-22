#!/usr/bin/env python3
"""DF-R8.36-2's regression (R8.36a): the GAP-DX1 lane probe through the proxy's own
reservation. The lane, authorization and pricing files are staged by
gap-dx1-setup.sh over its offline fakes (test_gap_dx1_setup.py). The driver's
main() then runs with the real session shim, `hh-model-proxy` and `fp_continuation`
binaries, so the probe slot carries the slice the driver passes on `--slots`, and
the proxy reserves one call's worst case over the staged lane. R8.36's window
failed at that point: 65,873 µ$ reserved against a 50,000 µ$ slice. The only
change to the staged lane is its two upstream addresses, which point at a fake
upstream on 127.0.0.1, so nothing leaves the machine. The binaries come from the
workspace build (CI's Build step); a missing binary fails the battery, it never
skips."""
import hashlib, http.server, importlib.util, json, os, socket, subprocess, sys, tempfile
import threading, time, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
PREREG = os.path.join(REPO, "docs/build/reports/2026-12-16-gap-dx1-prereg.json")


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


SETUP = load("test_gap_dx1_setup", "test_gap_dx1_setup.py")
D = load("gap_dx1_driver", "../gap-dx1-driver.py")
SHIM = os.path.join(HERE, "..", "ws1-proxy-session.py")
with open(PREREG, "rb") as _f:
    PREREG_BYTES = _f.read()
DESIGN = json.loads(PREREG_BYTES)["design"]
with open(os.path.join(HERE, "fixtures", "gap-dx1-fakes.py")) as _f:
    FAKES = _f.read()


def binary(name, env):
    cand = [os.environ.get(env)]
    if os.environ.get("CARGO_TARGET_DIR"):
        cand.append(os.path.join(os.environ["CARGO_TARGET_DIR"], "debug", name))
    cand.append(os.path.join(REPO, "target", "debug", name))
    for c in cand:
        if c and os.access(c, os.X_OK):
            return c
    raise RuntimeError(f"{name} not found: build the workspace or set {env}; "
                       "this battery never skips")


PROXY, ADAPTER = binary("hh-model-proxy", "HH_MODEL_PROXY_BIN"), binary(
    "fp_continuation", "HH_FP_CONTINUATION_BIN")


class Upstream(http.server.BaseHTTPRequestHandler):
    """Answers the catalog reads and chat calls the proxy forwards."""
    calls = []

    def log_message(self, *a):
        pass

    def reply(self, doc):
        body = json.dumps(doc).encode()
        self.send_response(200)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        self.reply({"models": [{"name": DESIGN["model"], "model": DESIGN["model"],
                                "modified_at": "2026-10-22T00:00:00Z", "digest": "f" * 64}]})

    def do_POST(self):
        n = len(self.rfile.read(int(self.headers["content-length"])))
        if self.path.endswith("/api/show"):
            return self.reply({"details": {"family": "glm"}, "modified_at": "2026-10-22T00:00:00Z"})
        Upstream.calls.append((self.path, n))
        self.reply({"id": "fx", "object": "chat.completion", "model": DESIGN["model"],
                    "choices": [{"index": 0, "finish_reason": "stop",
                                 "message": {"role": "assistant", "content": "ok"}}],
                    "usage": {"prompt_tokens": 40, "completion_tokens": 1, "total_tokens": 41}})


def free_listen():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return "127.0.0.1:%d" % s.getsockname()[1]


def receipts(store, slot, run_id):
    return D.W4.bound_receipts_seq(D.W4.read_events(store), store, slot, run_id)


class LaneProbeThroughTheProxy(unittest.TestCase):
    def setUp(self):
        stage = SETUP.Setup()
        stage.setUp()
        self.addCleanup(stage.tearDown)
        p = stage.run_setup()
        self.assertEqual(p.returncode, 0, p.stderr)
        self.d, self.staged = stage.d, stage.staged
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Upstream)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        base = "http://127.0.0.1:%d" % server.server_port
        Upstream.calls = []
        self.lane = self.staged("lane.json")
        local = dict(self.lane, endpoint_ref=base + "/v1", catalog_base=base)
        self.files = {"lane-file": json.dumps(local)}
        for name, staged in (("authorization-file", "auth.json"), ("pricing", "pricing.json"),
                             ("cfg-a", "cfg-a.json"), ("cfg-b", "cfg-b.json")):
            self.files[name] = json.dumps(self.staged(staged))
        self.env = dict(os.environ, OLLAMA_API_KEY="fixture-not-a-key")

    def put(self, d):
        for name, text in self.files.items():
            with open(os.path.join(d, name), "w") as f:
                f.write(text)

    def test_the_lane_probe_fits_the_slice_the_driver_grants(self):
        """The window up to its lane probe, as R8.36 ran it; the slots then stop
        on the dead-man cut-off before any subject launches."""
        digests = {arm: v["digest"] for arm, v in DESIGN["arms"].items()}
        d = self.d
        self.put(d)
        with open(os.path.join(d, "w1-bin"), "w") as f:
            f.write(FAKES.replace('"digest-" + arm', json.dumps(digests) + "[arm]"))
        os.chmod(os.path.join(d, "w1-bin"), 0o755)
        for name, text in (("admission-mini", "{}"), ("arm-layers", '{"mini-swe-agent": {}}')):
            with open(os.path.join(d, name), "w") as f:
                f.write(text)
        out, store = os.path.join(d, "out"), os.path.join(d, "store")
        argv = ["gap-dx1-driver.py", "--prereg", PREREG, "--prereg-sha256",
                hashlib.sha256(PREREG_BYTES).hexdigest(),
                "--proxy-bin", PROXY, "--fp-continuation-bin", ADAPTER, "--proxy-session", SHIM,
                "--store-root", store, "--run-id", "gap-dx1-main", "--listen", free_listen(),
                "--out", out]
        for name in (*self.files, "w1-bin", "admission-mini", "arm-layers"):
            argv += ["--" + name, os.path.join(d, name)]
        for k in ("compute-ceiling-epoch", "dead-man-epoch", "calendar-end-epoch"):
            argv += ["--" + k, str(int(time.time()))]
        p = subprocess.run([sys.executable, os.path.join(HERE, "..", "gap-dx1-driver.py"), *argv[1:]],
                           env=self.env, capture_output=True, text=True, timeout=300)
        with open(os.path.join(out, "gap-dx1-window.json")) as f:
            window = json.load(f)
        with open(os.path.join(out, "proxy-session.json")) as f:
            granted = json.load(f)["grants"][D.W4.PROBE_SLOT_ID]["slice_micros"]
        rows = receipts(store, D.W4.PROBE_SLOT_ID, "gap-dx1-main")
        self.assertEqual(len(rows), 1, p.stderr[-2000:])
        held = rows[0][3]["proxy"]["reservation"]
        reserved = held.get("requested_micros", held.get("micros"))
        self.assertFalse(held.get("refused"), (
            f"hh-model-proxy reserved {reserved} µ$ for the lane probe against the "
            f"{granted} µ$ probe slice the driver granted (DF-R8.36-2)"))
        self.assertLessEqual(reserved, granted)
        self.assertEqual(held["bound"]["max_output_bound"], self.lane["reservation"]["max_output_bound"])
        # One value: the slice on the grant is the slice in the hh-lane-probe/1 record.
        self.assertEqual(window["lane_probe"]["slot"]["slice_micros"], granted)
        self.assertEqual((window["lane_probe"]["disposition"], len(Upstream.calls)), ("pass", 1))
        self.assertEqual(window["stop"], {"cause": "dead_man", "disposition": "withheld{window_deadline}"})
        self.assertEqual(window["attempts"], [])

    def test_a_subject_call_at_the_declared_body_bound_fits_the_slot_slice(self):
        """A subject slot gets the pre-registered slice (Effects.open); its
        worst-case call, a body at the lane's declared bound, must fit it."""
        d = self.d
        self.put(d)
        sess, done = os.path.join(d, "out", "s.json"), os.path.join(d, "done")
        slot = f"gdx1-A-x-r1-a1:{DESIGN['slot_slice_micros']}:{DESIGN['effort']}"
        shim = subprocess.Popen(
            [sys.executable, SHIM, "--proxy-bin", PROXY, "--store-root", os.path.join(d, "store"),
             "--run-id", "run", "--listen", free_listen(), "--lane-file", os.path.join(d, "lane-file"),
             "--authorization-file", os.path.join(d, "authorization-file"), "--slots", slot,
             "--session-out", sess, "--sentinel", done, "--poll-seconds", "1"],
            env=self.env, stdout=subprocess.DEVNULL)
        self.addCleanup(shim.kill)
        for _ in range(240):
            if os.path.exists(sess) or shim.poll() is not None:
                break
            time.sleep(0.25)
        time.sleep(0.5)
        with open(sess) as f:
            s = json.load(f)
        bound = self.lane["reservation"]["declared_body_bytes"]
        body = {"model": DESIGN["model"], "stream": False, "reasoning_effort": DESIGN["effort"],
                "messages": [{"role": "user", "content": ""}]}
        body["messages"][0]["content"] = "x" * (bound - len(json.dumps(body)))
        self.assertEqual(len(json.dumps(body)), bound)
        D.W4.http_call(s["listen"], "/v1/chat/completions", body, s["grants"][slot.split(":")[0]]["slot_token"])
        open(done, "w").close()
        self.assertEqual(shim.wait(timeout=60), 0)
        held = receipts(os.path.join(d, "store"), slot.split(":")[0], "run")[0][3]["proxy"]["reservation"]
        self.assertFalse(held.get("refused"), held)
        self.assertEqual(held["bound"]["body_bytes"], bound)
        self.assertLessEqual(held["micros"], DESIGN["slot_slice_micros"])


if __name__ == "__main__":
    unittest.main()
