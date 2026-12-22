#!/usr/bin/env python3
"""Every tool gap-dx1-setup.sh calls, by the name it is linked to. State lives in
$FAKE_STATE: `log` (one line per call), `loaded` (image ids podman holds), and
switches the test sets: `bad_iid` (a loaded OCI image reports another id),
`probe_fail` (the harness probe fails on that image), `chgrp_noop` (the socket
keeps its group). The run-root step's tools keep the socket group in `sock_group`
and the ssh user's membership in `in_hh`. No network, no podman."""
import hashlib, io, json, os, sys, tarfile
S = os.environ["FAKE_STATE"]
name, args = os.path.basename(sys.argv[0]), sys.argv[1:]
h = lambda s: hashlib.sha256(s.encode()).hexdigest()  # noqa: E731
def log(*w):
    with open(f"{S}/log", "a") as f:
        f.write(" ".join([name, *w]) + "\n")
def loaded():
    return open(f"{S}/loaded").read().split() if os.path.exists(f"{S}/loaded") else []
def load(iid):
    with open(f"{S}/loaded", "a") as f:
        f.write(iid + "\n")
def switch(k):
    return open(f"{S}/{k}").read().strip() if os.path.exists(f"{S}/{k}") else None
log(*args)
if name == "git" and args[0] == "clone":
    for t in os.environ["FAKE_TASKS"].split():
        d = os.path.join(args[-1], "tasks", t)
        os.makedirs(d)
        open(f"{d}/instruction.md", "w").write(f"do {t}\n")
        open(f"{d}/task.toml", "w").write(f'[environment]\ndocker_image = "docker.io/x/{t}:1"\n')
    os.makedirs(os.path.join(args[-1], ".git"))
elif name == "curl" and "--unix-socket" in args:
    print("OK")
elif name in ("getent", "systemctl"):
    pass
elif name == "id":
    print(args[-1] + (" hh" if os.path.exists(f"{S}/in_hh") else ""))
elif name == "usermod":
    open(f"{S}/in_hh", "w").close()
elif name == "chgrp" and not switch("chgrp_noop"):
    open(f"{S}/sock_group", "w").write(args[0])
elif name == "stat":
    print("660:root:" + (open(f"{S}/sock_group").read() if os.path.exists(f"{S}/sock_group") else "root"))
elif name == "curl":
    out = args[args.index("-o") + 1]
    open(out, "wb").write(open(f"{S}/tars/{os.path.basename(out)}", "rb").read())
elif name == "cargo":
    tgt = os.environ["CARGO_TARGET_DIR"]
    rel = f"{tgt}/x86_64-unknown-linux-musl/release" if "--target" in args else f"{tgt}/release"
    os.makedirs(rel, exist_ok=True)
    for b in [args[i + 1] for i, a in enumerate(args) if a == "--bin"]:
        src = sys.argv[0] if b == "hh_w1" else "/bin/sh"
        open(f"{rel}/{b}", "w").write(open(src).read() if b == "hh_w1" else "#!/bin/sh\n")
        os.chmod(f"{rel}/{b}", 0o755)
elif name == "hh_w1" or name == "hh-w1":  # image-build: the iidfile of the tag
    out = args[args.index("--out") + 1]
    iid = h(args[args.index("--tag") + 1])
    open(f"{out}/iidfile", "w").write(f"sha256:{iid}\n")
    load(iid)
elif name == "podman":
    if args[0] == "pull" and args[-1].startswith("oci:"):
        iid = json.load(open(args[-1][4:] + "/index.json"))["iid"]
        load(switch("bad_iid") if switch("bad_iid") == iid[:8] else iid)
    elif args[0] == "image" and args[1] == "inspect":
        ref = args[2]
        if "RepoDigests" in args[-1]:
            print(f"{ref.split(':')[0]}@sha256:{h(ref)}")
        elif ref[7:] in loaded():
            print(ref[7:])
        else:
            sys.exit(125)
    elif args[0] == "image" and args[1] == "exists":
        sys.exit(0 if args[2][7:] in loaded() else 1)
    elif args[0] == "create":
        print("cid-1")
    elif args[0] == "export":  # the bundle: its venv and the uv python it links to
        py = "root/.local/share/uv/python/cpython-3.12.16-linux/bin/python3.12"
        buf = io.BytesIO()
        with tarfile.open(fileobj=buf, mode="w") as tf:
            link = tarfile.TarInfo("opt/hh-harness/mini-swe-agent-2.4.6/bin/python")
            link.type, link.linkname = tarfile.SYMTYPE, "/" + py
            tf.addfile(link)
            body = b"#!/bin/sh\necho Python 3.12.16\n"
            exe = tarfile.TarInfo(py)
            exe.size, exe.mode = len(body), 0o755
            tf.addfile(exe, io.BytesIO(body))
        sys.stdout.buffer.write(buf.getvalue())
    elif args[0] == "run" and switch("probe_fail") and switch("probe_fail") in args:
        print("python: not found")
        sys.exit(127)
