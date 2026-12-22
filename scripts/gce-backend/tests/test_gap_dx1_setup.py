#!/usr/bin/env python3
"""Offline battery for gap-dx1-setup.sh (R8.36, contract 392 Stage 0 item 3). The
script runs from a scratch source tree holding the frozen pre-registration, the
admission, both freezes and fixture W1 index and selection records, with every
tool it calls faked (fixtures/gap-dx1-setup-fakes.py). No network or podman."""
import hashlib, io, json, os, re, shlex, shutil, subprocess, tarfile, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FAKES = os.path.join(HERE, "fixtures", "gap-dx1-setup-fakes.py")
PREREG = "docs/build/reports/2026-12-16-gap-dx1-prereg.json"
SEL = "docs/build/reports/2026-12-16-gap-dx1-selection.json"
INDEX = "docs/build/reports/archive/2026-11-10-fp-w1-receipt-index.json"
COPIED = [PREREG, "crates/hh-runner/tests/fixtures/r6_22/mini-swe-agent.json",
          "docs/build/reports/2026-11-16-fp-egress-allowlist-freeze-epoch-5.json",
          "docs/build/reports/2026-12-16-gap-dx1-egress-allowlist-freeze-epoch-6.json",
          "scripts/gce-backend/gap-dx1-setup.sh", "rust-toolchain.toml"]
T0 = 1797000000
# A second window's authorization record (R8.36a): the gate, the words and the
# R8.36 window's harvested consumption as a prior window (REQ-XH-120).
AUTH = "docs/build/reports/fixture-gap-dx1-authorization.json"
PRIOR = {"window_id": "gap-dx1-main", "consumed_micros": 0, "orphan_calls": 0,
         "orphan_bounded_hi_micros": 0, "harvested": True, "verified": True}
AUTH_DOC = {"schema": "hh-fp-authorization/1", "gate": "GATE-G49", "window": "dx1",
            "model_authorization": {"verbatim": "fixture words", "authorized_micros": 14000000,
                                    "prior_windows": [PRIOR]}}
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731


def read(path, mode="r"):
    with open(path, mode) as f:
        return f.read()


def put(path, data):
    with open(path, "wb" if isinstance(data, bytes) else "w") as f:
        f.write(data)


DESIGN = json.loads(read(os.path.join(REPO, PREREG)))["design"]
TASKS = DESIGN["e_tasks"] + DESIGN["c_tasks"]
CARRIED = DESIGN["c_tasks"]  # the fixture index carries the C tasks, as W1's does


def driver_flags():
    """The flags `gap-dx1-driver.py main()` requires, read from its source."""
    text = read(os.path.join(REPO, "scripts/gce-backend/gap-dx1-driver.py"))
    main = text[text.index("def main():"):text.index("a = ap.parse_args()")]
    return {n for tup in re.findall(r"for name in \(([^)]*)\):", main)
            for n in re.findall(r'"([a-z0-9-]+)"', tup)}


class Setup(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.src, self.st, self.pre = (os.path.join(self.d, n) for n in ("src", "state", "vm"))
        for p in COPIED:
            os.makedirs(os.path.dirname(f"{self.src}/{p}"), exist_ok=True)
            shutil.copy(f"{REPO}/{p}", f"{self.src}/{p}")
        os.makedirs(f"{self.st}/tars")
        os.makedirs(f"{self.pre}/var/lib/hh/runs/run-root-dx1")
        self.bin = os.path.join(self.d, "bin")
        os.makedirs(self.bin)
        for n in ("apt-get", "curl", "git", "cargo", "rustup", "podman",
                  "getent", "id", "usermod", "systemctl", "chgrp", "stat"):
            os.symlink(FAKES, f"{self.bin}/{n}")
        arts = []
        for n in ["mini-swe-agent"] + [f"mini-swe-agent-{t}" for t in CARRIED]:
            iid = sha(n.encode())
            buf = io.BytesIO()
            with tarfile.open(fileobj=buf, mode="w") as tf:
                data = json.dumps({"iid": iid}).encode()
                info = tarfile.TarInfo(f"{n}.oci/index.json")
                info.size = len(data)
                tf.addfile(info, io.BytesIO(data))
            put(f"{self.st}/tars/{n}.oci.tar", buf.getvalue())
            arts.append({"name": n, "path": f"w1/artifacts/{n}.oci.tar", "sha256": sha(buf.getvalue()),
                         "image_id": f"sha256:{iid}", "role": "bundle" if n == "mini-swe-agent"
                         else "layer_export"})
        self.write(INDEX, {"dataset": {"repo": "o/a", "revision": "r"}, "artifacts": arts})
        self.write(SEL, {"source": "o/tb@c0ffee: tasks/<task>/instruction.md",
                         "tasks": [{"task": t, "instruction_sha256": sha(f"do {t}\n".encode())}
                                   for t in DESIGN["e_tasks"]]})
        self.write(AUTH, AUTH_DOC)

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    def write(self, path, doc):
        os.makedirs(os.path.dirname(f"{self.src}/{path}"), exist_ok=True)
        put(f"{self.src}/{path}", json.dumps(doc))

    def run_setup(self, credit=22880000, args=None, **switches):
        for k, v in switches.items():
            put(f"{self.st}/{k}", v)
        env = dict(os.environ, PATH=self.bin + os.pathsep + os.environ["PATH"],
                   FAKE_STATE=self.st, FAKE_TASKS=" ".join(TASKS), HH_DX1_PREFIX=self.pre,
                   CARGO_TARGET_DIR=os.path.join(self.d, "target"))
        args = args or ["--t0", str(T0), "--credit-micros", str(credit), "--authorization", AUTH]
        p = subprocess.run(["bash", f"{self.src}/scripts/gce-backend/gap-dx1-setup.sh", *args],
                           capture_output=True, text=True, env=env)
        self.log = ""
        if os.path.exists(f"{self.st}/log"):
            with open(f"{self.st}/log") as f:
                self.log = f.read()
        return p

    def staged(self, name):
        with open(f"{self.pre}/opt/dx1/{name}") as f:
            return json.load(f)

    def test_stages_every_driver_input_from_the_frozen_records(self):
        p = self.run_setup()
        self.assertEqual(p.returncode, 0, p.stderr)
        a, b = self.staged("cfg-a.json"), self.staged("cfg-b.json")
        self.assertEqual(dict(a, freeze_file=None), dict(b, freeze_file=None))
        for cfg, rec in ((a, COPIED[2]), (b, COPIED[3])):
            self.assertEqual(read(cfg["freeze_file"]), read(f"{REPO}/{rec}"))
        self.assertEqual(self.staged("lane.json")["upstream_concurrency"], DESIGN["upstream_bound"])
        auth = self.staged("auth.json")
        self.assertEqual((auth["authorized_micros"], auth["available_credit_micros"], auth["m_ppm"],
                          auth["gate_record_ref"], auth["verbatim"], auth["prior_windows"]),
                         (14000000, 22880000, 0, "GATE-G49", "fixture words", [PRIOR]))
        layers = self.staged("layers.json")["mini-swe-agent"]
        self.assertEqual(sorted(layers), sorted(TASKS))
        for t in CARRIED:
            self.assertEqual(layers[t], "sha256:" + sha(f"mini-swe-agent-{t}".encode()))
        for t in DESIGN["e_tasks"]:
            self.assertIn(f"--tag hh-admit/mini-swe-agent-2.4.6-{t}", self.log)
            self.assertEqual(layers[t], "sha256:" + sha(f"hh-admit/mini-swe-agent-2.4.6-{t}".encode()))
        pyd = f"{self.pre}/opt/dx1/python/cpython-3.12.16-linux"
        self.assertEqual((a["python_dist_dir"], b["python_dist_dir"]), (pyd, pyd))
        self.assertTrue(os.access(f"{pyd}/bin/python3.12", os.X_OK))
        loads = read(f"{self.pre}/var/lib/hh/runs/run-root-dx1/wiring/loads.jsonl")
        self.assertIn('"version": "Python 3.12.16"', loads)
        images = self.staged("images.json")
        self.assertTrue(all("@sha256:" in images[t]["image"] for t in TASKS))
        self.assertEqual(self.log.count("podman run --rm --network none"), len(TASKS))
        self.assertIn("rustup toolchain install 1.94 --profile minimal", self.log)
        epochs = json.loads(read(f"{self.pre}/var/lib/hh/runs/run-root-dx1/wiring/epochs.json"))
        self.assertEqual(epochs, {"t0": T0, **dict.fromkeys(
            ("dead_man_epoch", "compute_ceiling_epoch", "calendar_end_epoch"), T0 + 43200)})
        launch = read(f"{self.pre}/opt/dx1/launch.sh")
        argv = shlex.split(launch.splitlines()[-2])
        self.assertEqual(argv[:2], ["setsid", "nohup"])
        flags = {argv[i][2:]: argv[i + 1] for i in range(4, argv.index(">"), 2)}
        self.assertTrue({"prereg", "out", "dead-man-epoch", "lane-file"} <= driver_flags())
        self.assertEqual(set(flags), driver_flags())
        self.assertEqual(flags["prereg-sha256"], sha(read(f"{REPO}/{PREREG}", "rb")))
        self.assertEqual(flags["out"], f"{self.pre}/var/lib/hh/runs/run-root-dx1")
        for k in ("dead-man-epoch", "compute-ceiling-epoch", "calendar-end-epoch"):
            self.assertEqual(flags[k], str(T0 + 43200))
        for k in ("out", "w1-bin", "fp-continuation-bin", "proxy-bin", "lane-file", "cfg-a",
                  "cfg-b", "arm-layers", "authorization-file", "pricing"):
            self.assertTrue(os.path.exists(flags[k]), k)
        marker = read(f"{self.pre}/var/lib/hh/runs/last-run-root-dx1").strip()
        self.assertEqual(marker, "/var/lib/hh/runs/run-root-dx1")
        wiring = os.listdir(f"{self.pre}/var/lib/hh/runs/run-root-dx1/wiring")
        self.assertTrue({"cfg-a.json", "auth.json", "launch.sh", "loads.jsonl", "bins.sha256"} <= set(wiring))

    def test_the_root_cap_must_equal_the_pre_registration_before_any_download(self):
        p = self.run_setup(credit=13999999)
        self.assertEqual(p.returncode, 2)
        self.assertIn("Refused{setup.root_cap:13999999}", p.stderr)
        self.assertEqual(self.log, "")

    def test_the_authorization_comes_from_the_windows_record(self):
        """R8.36a: GATE-G46's record names no model authorization, so it cannot
        stage a second window; an unharvested prior window refuses too."""
        g46 = {k: v for k, v in AUTH_DOC.items() if k != "model_authorization"}  # as R8.36's record is
        for doc, why in ((dict(g46, gate="GATE-G46"),
                          "Refused{setup.authorization:KeyError}"),
                         ({**AUTH_DOC, "model_authorization": {**AUTH_DOC["model_authorization"],
                           "prior_windows": [dict(PRIOR, harvested=False)]}},
                          "Refused{setup.authorization.prior_window_unharvested}")):
            self.write(AUTH, doc)
            p = self.run_setup()
            self.assertEqual((p.returncode, self.log), (2, ""))
            self.assertIn(why, p.stderr)

    def test_the_run_root_step_repairs_the_socket_group(self):
        """R8.36a (the R6.32b anomaly, R8.36 step 3a): run root and marker,
        then the ssh user in `hh`, a socket restart and `chgrp hh`, checked."""
        rr = f"{self.pre}/var/lib/hh/runs/run-root-dx1"
        os.rmdir(rr)
        p = self.run_setup(args=["--run-root", "dxuser"])
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertTrue(os.path.isfile(f"{rr}/provisioned.utc"))
        self.assertEqual(json.loads(read(f"{rr}/wiring/socket.json")), {
            "before": "660:root:root", "after": "660:root:hh", "ping": "OK", "user_in_hh_before": "no"})
        self.assertIn("usermod -aG hh dxuser\nsystemctl restart podman.socket\nchgrp hh ", self.log)
        os.remove(f"{self.st}/sock_group")
        p = self.run_setup(args=["--run-root", "dxuser"], chgrp_noop="1")
        self.assertEqual(p.returncode, 3)
        self.assertIn("podman socket 660:root:root, ping OK", p.stderr)
        self.assertIn("Refused{setup.ssh_user}", self.run_setup(args=["--run-root", "root"]).stderr)

    def test_a_changed_pre_registration_refuses(self):
        with open(f"{self.src}/{PREREG}", "a") as f:
            f.write(" ")
        p = self.run_setup()
        self.assertIn("Refused{setup.prereg_sha256}", p.stderr)
        self.assertEqual(self.log, "")

    def test_no_run_root_refuses(self):
        os.rmdir(f"{self.pre}/var/lib/hh/runs/run-root-dx1")
        self.assertIn("Refused{setup.run_root_absent", self.run_setup().stderr)

    def test_a_carried_layer_must_match_the_index(self):
        t = CARRIED[0]
        with open(f"{self.st}/tars/mini-swe-agent-{t}.oci.tar", "ab") as f:
            f.write(b"x")
        p = self.run_setup()
        self.assertIn(f"mini-swe-agent-{t}: tar sha256", p.stderr)
        self.assertNotEqual(p.returncode, 0)

    def test_a_loaded_image_must_carry_the_indexed_id(self):
        p = self.run_setup(bad_iid=sha(f"mini-swe-agent-{CARRIED[1]}".encode())[:8])
        self.assertIn(f"mini-swe-agent-{CARRIED[1]}: image id", p.stderr)

    def test_an_instruction_text_other_than_the_selected_one_refuses(self):
        self.write(SEL, {"source": "o/tb@c0ffee: x", "tasks": [
            {"task": DESIGN["e_tasks"][0], "instruction_sha256": "0" * 64}]})
        self.assertIn("corpus tasks", self.run_setup().stderr)

    def test_a_layer_whose_harness_probe_fails_stops_staging(self):
        img = "sha256:" + sha(f"mini-swe-agent-{CARRIED[2]}".encode())
        p = self.run_setup(probe_fail=img)
        self.assertIn(f"{CARRIED[2]}: harness probe", p.stderr)
        self.assertFalse(os.path.exists(f"{self.pre}/opt/dx1/launch.sh"))


if __name__ == "__main__":
    unittest.main()
