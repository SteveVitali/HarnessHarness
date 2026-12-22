#!/usr/bin/env python3
"""Every binary the GAP-DX1 driver's `main()` starts, by the name it is copied
to. Each call appends a line to `log`, so a test reads the order of the real
steps. The proxy serves HTTP, books one receipted call per request under the
caller's grant, and answers the real session shim; `arm-run` calls it with the
slot's token, as the hosted harness would."""
import hashlib, http.server, json, os, sys, threading, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
name, args = os.path.basename(sys.argv[0]), sys.argv[1:]
opt = lambda k: args[args.index(k) + 1]
def log(*words):
    with open(HERE + "/log", "a") as f:
        f.write(" ".join(words) + "\n")
def blob(data):
    ref = hashlib.sha256(data).hexdigest()
    os.makedirs(HERE + "/store-root/blobs", exist_ok=True)
    with open(f"{HERE}/store-root/blobs/{ref}", "wb") as f:
        f.write(data)
    return "sha256:" + ref
def event(cls, **payload):
    with open(HERE + "/store-root/events.wal", "a") as f:
        f.write(json.dumps({"k": "e", "v": {"class": cls, "payload": payload}}) + "\n")
if name == "podman":
    log("podman", args[-1])
elif name == "fp-continuation-bin":
    q = json.load(sys.stdin)
    if q["op"] == "lane_probe_plan":
        out = {"calls": [{"probe_id": "p", "route": "/v1", "body": {}}]}
    else:
        o = q["observations"][0]
        ok = o["http_status"] == 200 and o["receipt"] and o["terminal"]
        log("lane-probe", "pass" if ok else "fail")
        out = {"stage": {"disposition": "pass" if ok else "failed", "slot": q["slot"]}}
    print(json.dumps({"op": q["op"], **out}))
elif name == "w1-bin":
    arm = opt("--cfg")[-1].upper()
    if args[0] == "egress-probe":
        log("egress-probe", arm)
        print(json.dumps({"disposition": "passed", "digest": "digest-" + arm}))
    elif args[0] == "arm-run":
        with open(opt("--slot-token-file")) as f:
            token = f.read()
        url = f"http://127.0.0.1:{opt('--model-upstream')}/v1"
        urllib.request.urlopen(urllib.request.Request(
            url, b"{}", {"authorization": "Bearer " + token})).read()
        log("arm-run", arm, opt("--slot-id"))
    else:
        q = json.load(open(opt("--request")))
        read = all(os.path.exists(r[k]) for r in q["receipts"] for k in ("receipt", "body"))
        log("gap-slot", arm, q["slot_id"], str(len(q["receipts"])), str(q["unreceipted"]))
        ok = bool(q["receipts"]) and read
        print(json.dumps({"outcome": {"pass": ok, "review_required": False}, "stop_facts": {
            "class": "scored", "cause": "exited{0}", "replans": False, "integrity": []}}))
elif name == "proxy-bin":
    slots, run = {}, {}
    class H(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a): pass
        def do_POST(self):
            self.rfile.read(int(self.headers["content-length"]))
            sid = slots.get(self.headers["authorization"].split()[-1])
            if sid:
                body = {"body_ref": blob(b"{}")}
                ref = blob(json.dumps({"proxy": {"slot_id": sid, "upstream": {}, "downstream":
                                       body, "phase_run_id": run["id"]}}).encode())
                event("model.call.completed", model_call_id=sid, response_ref=ref)
                event("measurement.cost.attributed", holder=sid, money={"micro_units": 7})
            self.send_response(200 if sid else 401)
            self.end_headers()
    for line in sys.stdin:
        op = json.loads(line)
        sid, ok = op.get("slot_id", ""), {}
        log("proxy", op["op"], *([sid] if sid else []))
        if op["op"] == "configure":
            run["id"] = op["run_id"]
            os.makedirs(HERE + "/store-root", exist_ok=True)
            port = int(op["listen"].split(":")[1])
            server = http.server.ThreadingHTTPServer(("127.0.0.1", port), H)
            threading.Thread(target=server.serve_forever, daemon=True).start()
        elif op["op"] == "register_slot":
            slots["tok-" + sid] = sid
            ok = {"token": "tok-" + sid}
        elif op["op"] == "revoke_slot":
            slots.pop("tok-" + sid, None)
        print(json.dumps({"ok": ok}), flush=True)
        if op["op"] == "stop":
            break
