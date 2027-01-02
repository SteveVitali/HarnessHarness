#!/usr/bin/env bash
# gap-dx1-setup.sh — GAP-DX1 staging on hh-dx1-dx1 (R8.36, contract 392
# Stage 0 item 3; the w4/p4c setup shape, R6.52c and R7.5). Run as root
# from the source tree at the declaration's runner.commit:
#
#   sudo bash <src>/scripts/gce-backend/gap-dx1-setup.sh \
#     --t0 <instance creation, epoch s> --credit-micros <pre-window balance> \
#     --authorization <the window's hh-fp-authorization/1 record, in this tree>
#
# The proxy authorization (auth.json) comes from that record's
# `model_authorization` member: the gate, the operator's verbatim words, the
# authorized model micros and the prior windows' harvested consumption
# (REQ-XH-120 carry-over; R8.36a, ADR-0502). At Stage 1 step 3, before
# `verify` and before the source tree is staged, this one file is copied to
# the VM (sha256 checked against runner.commit's blob) and run as
# `--run-root <ssh user>`: it creates the run root and its marker and repairs
# the podman socket group (the R6.32b anomaly; R8.36 step 3a).
#
# Everything the design needs is read from the frozen records in this
# tree, never retyped: the tasks, k, caps and arms from the
# pre-registration; the corpus pin from the selection; the carried W1
# layers (tar sha256 + image id) from the W1 receipt index; the freezes
# from the two epoch records. It stages what `gap-dx1-driver.py main()`
# takes, checks the root cap against the pre-registration before any
# download, self-checks every layer's harness probe with no network, and
# writes the three epochs and the detached launch command. It launches
# nothing. Every input it stages is copied under the run root (wiring/)
# so the harvest carries it. HH_DX1_PREFIX relocates every path (tests).
set -euo pipefail
set +x

T0=""; CREDIT=""; AUTH=""; RUNROOT=""
while [ $# -gt 0 ]; do case "$1" in
  --t0) T0="$2"; shift 2;;
  --credit-micros) CREDIT="$2"; shift 2;;
  --authorization) AUTH="$2"; shift 2;;
  --run-root) RUNROOT="$2"; shift 2;;
  *) echo "gap-dx1-setup: unknown arg $1" >&2; exit 1;;
esac; done
refuse() { printf 'Refused{%s}\n' "$1" >&2; exit 2; }
fail() { echo "GAP-DX1-SETUP FAIL: $*" >&2; exit 3; }

SRC="$(cd "$(dirname "$0")/../.." && pwd)"
P="${HH_DX1_PREFIX:-}"
R="$P/var/lib/hh/dx1"; O="$P/opt/dx1"; RR="$P/var/lib/hh/runs/run-root-dx1"
W="$RR/wiring"; L="$W/loads.jsonl"

# ── Stage 1 step 3: the run root, then the socket group (R6.32b) ─────────
if [ -n "$RUNROOT" ]; then
  case "$RUNROOT" in root|*[!a-z0-9_.-]*) refuse "setup.ssh_user";; esac
  SOCK="$P/run/podman/podman.sock"
  install -d -m 0755 "$W"
  date -u +%FT%TZ > "$RR/provisioned.utc"
  getent group hh >/dev/null || fail "group hh absent"
  before="$(stat -c %a:%U:%G "$SOCK")" || fail "stat $SOCK"
  in_hh=no; names="$(id -nG "$RUNROOT" | tr ' ' '\n')" && grep -qx hh <<<"$names" && in_hh=yes
  [ "$in_hh" = yes ] || usermod -aG hh "$RUNROOT" || fail "usermod"
  systemctl restart podman.socket || fail "podman.socket restart"
  chgrp hh "$SOCK" || fail "chgrp $SOCK"
  after="$(stat -c %a:%U:%G "$SOCK")" || fail "stat $SOCK"
  ping="$(curl -fs --unix-socket "$SOCK" http://d/_ping || true)"
  printf '{"after":"%s","before":"%s","ping":"%s","user_in_hh_before":"%s"}\n' \
    "$after" "$before" "$ping" "$in_hh" > "$W/socket.json"
  [ "$after" = "660:root:hh" ] && [ "$ping" = "OK" ] \
    || fail "podman socket $after, ping $ping"
  echo "gap-dx1-setup: run root ready; socket $after, ping $ping"; exit 0
fi
case "$T0" in ''|*[!0-9]*) refuse "setup.t0";; esac
case "$CREDIT" in ''|*[!0-9]*) refuse "setup.credit_micros";; esac
[ -n "$AUTH" ] || refuse "setup.authorization"
PREREG="docs/build/reports/2026-12-16-gap-dx1-prereg.json"
PREREG_SHA="58302b90d9ccda1a1ba503c644bc5d0b0f5f5e58ef793d3188a8bf7f2a99dba8"
SELECTION="docs/build/reports/2026-12-16-gap-dx1-selection.json"
INDEX="docs/build/reports/archive/2026-11-10-fp-w1-receipt-index.json"
ADMISSION="crates/hh-runner/tests/fixtures/r6_22/mini-swe-agent.json"
E5="docs/build/reports/2026-11-16-fp-egress-allowlist-freeze-epoch-5.json"
E6="docs/build/reports/2026-12-16-gap-dx1-egress-allowlist-freeze-epoch-6.json"
PY() { python3 -I - "$@"; }
cd "$SRC"

# ── the frozen record, the authorization, the root cap: before any download ──
[ -d "$RR" ] || refuse "setup.run_root_absent:$RR"
mkdir -p "$O"
PY "$PREREG" "$PREREG_SHA" "$AUTH" "$CREDIT" "$O/auth.json" <<'PY' || exit $?
import hashlib, json, sys
p, want, rec, credit, out = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]
def refuse(why):
    print(f"Refused{{setup.{why}}}", file=sys.stderr); sys.exit(2)
if hashlib.sha256(open(p, "rb").read()).hexdigest() != want:
    refuse("prereg_sha256")
try:
    r = json.load(open(rec))
    m = r["model_authorization"]
    auth = {"gate_record_ref": r["gate"], "verbatim": m["verbatim"],
            "authorized_micros": m["authorized_micros"], "m_ppm": 0,
            "available_credit_micros": credit, "prior_windows": m["prior_windows"]}
    if r["schema"] != "hh-fp-authorization/1" or r["window"] != "dx1" or not m["verbatim"]:
        refuse("authorization")
    if not all(w["harvested"] is True and w["verified"] is True for w in auth["prior_windows"]):
        refuse("authorization.prior_window_unharvested")
    pool = min(auth["authorized_micros"], credit) - sum(
        w["consumed_micros"] for w in auth["prior_windows"])
except (OSError, ValueError, KeyError, TypeError) as e:
    refuse(f"authorization:{type(e).__name__}")
cap = min(auth["authorized_micros"], credit)  # m = 0: min(authorized, credit) x (1 - m)
if cap != json.load(open(p))["design"]["root_cap_micros"]:
    refuse(f"root_cap:{cap}")
if pool < 0:  # the proxy's root pool (budget.rs pool_micros): cap less prior consumption
    refuse("root_pool")
json.dump(auth, open(out, "w"), indent=1, sort_keys=True)
PY
mkdir -p "$R/bin" "$R/oci" "$W"
: > "$L"
EPOCH=$((T0 + 43200))  # T0 + 12 h: dead-man = compute ceiling = calendar end
printf '{"calendar_end_epoch":%s,"compute_ceiling_epoch":%s,"dead_man_epoch":%s,"t0":%s}\n' \
  "$EPOCH" "$EPOCH" "$EPOCH" "$T0" > "$W/epochs.json"
emit() { # name role result detail-json
  PY "$1" "$2" "$3" "$4" >> "$L" <<'PY'
import json, sys, time
print(json.dumps({"schema": "hh-carried-load/1", "name": sys.argv[1],
  "role": sys.argv[2], "result": sys.argv[3], "detail": json.loads(sys.argv[4]),
  "loaded_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}, sort_keys=True))
PY
}
jq1() { PY "$@" <<'PY'
import json, sys
v = json.load(open(sys.argv[1]))
for k in sys.argv[2].split("."):
    v = v[int(k)] if isinstance(v, list) else v[k]
print(" ".join(v) if isinstance(v, list) else v)
PY
}
sha() { PY "$1" <<'PY'
import hashlib, sys
h = hashlib.sha256()
with open(sys.argv[1], "rb") as f:
    for b in iter(lambda: f.read(1 << 20), b""):
        h.update(b)
print(h.hexdigest())
PY
}
TASKS="$(jq1 "$PREREG" design.e_tasks) $(jq1 "$PREREG" design.c_tasks)"
CORPUS="$(jq1 "$SELECTION" source | sed 's/:.*//')"  # <repo>@<commit>

# ── tools ────────────────────────────────────────────────────────────────
export PATH="/root/.local/bin:/root/.cargo/bin:$PATH"
apt-get install -y git curl ca-certificates build-essential pkg-config musl-tools >/dev/null 2>&1 || true
command -v cargo >/dev/null 2>&1 || \
  (curl -sSf https://sh.rustup.rs | sh -s -- -y --profile minimal >/dev/null 2>&1)
command -v cargo >/dev/null 2>&1 || fail "cargo absent"

# ── corpus at the selection's pin; instruction texts as selected ─────────
[ -d "$O/tb21/.git" ] || git clone -q "https://github.com/${CORPUS%@*}" "$O/tb21"
git -C "$O/tb21" checkout -q "${CORPUS#*@}" || fail "corpus pin ${CORPUS#*@}"
PY "$O/tb21/tasks" "$SELECTION" $TASKS <<'PY' || fail "corpus tasks"
import hashlib, json, os, sys
root, sel = sys.argv[1], {t["task"]: t for t in json.load(open(sys.argv[2]))["tasks"]}
for t in sys.argv[3:]:
    inst = os.path.join(root, t, "instruction.md")
    assert os.path.isfile(os.path.join(root, t, "task.toml")), f"{t}: task.toml"
    got = hashlib.sha256(open(inst, "rb").read()).hexdigest()
    assert t not in sel or sel[t]["instruction_sha256"] == got, f"{t}: instruction text"
PY
grep -q '^unqualified-search-registries' "$P/etc/containers/registries.conf" 2>/dev/null || {
  mkdir -p "$P/etc/containers"
  printf 'unqualified-search-registries = ["docker.io"]\n' >> "$P/etc/containers/registries.conf"; }

# ── the twelve task images, pulled and pinned by repo digest ─────────────
echo '{}' > "$O/images.json"
for t in $TASKS; do
  ref="$(sed -n 's/^[[:space:]]*docker_image[[:space:]]*=[[:space:]]*"\([^"]*\)".*/\1/p' "$O/tb21/tasks/$t/task.toml" | head -1)"
  [ -n "$ref" ] || fail "$t: docker_image absent"
  podman pull -q "$ref" >/dev/null || fail "$t: pull $ref"
  dig="$(podman image inspect "$ref" --format '{{index .RepoDigests 0}}')"
  case "$dig" in *@sha256:*) ;; *) fail "$t: repo digest absent";; esac
  PY "$O/images.json" "$t" "$ref" "$dig" <<'PY'
import json, sys
p = json.load(open(sys.argv[1])); p[sys.argv[2]] = {"ref": sys.argv[3], "image": sys.argv[4]}
json.dump(p, open(sys.argv[1], "w"), indent=1, sort_keys=True)
PY
  emit "env-$t" task_env loaded "{\"ref\":\"$ref\",\"image\":\"$dig\"}"
done

# ── the carried W1 layers and bundle, verified against the receipt index ─
echo '{}' > "$O/layers.json"
setlayer() { PY "$O/layers.json" "$1" "$2" <<'PY'
import json, sys
p = json.load(open(sys.argv[1])); p.setdefault("mini-swe-agent", {})[sys.argv[2]] = sys.argv[3]
json.dump(p, open(sys.argv[1], "w"), indent=1, sort_keys=True)
PY
}
HF="https://huggingface.co/datasets/$(jq1 "$INDEX" dataset.repo)/resolve"
REV="$(jq1 "$INDEX" dataset.revision)"
carried() { # name → prints "path sha256 image_id" from the index, or nothing
  PY "$INDEX" "$1" <<'PY'
import json, sys
for a in json.load(open(sys.argv[1]))["artifacts"]:
    if a["name"] == sys.argv[2] and a["role"] in ("bundle", "layer_export"):
        print(a["path"], a["sha256"], a["image_id"])
PY
}
load_carried() { # name → loads it, verified; prints its image id
  local name="$1" path want iid tar got x oci
  read -r path want iid <<EOF
$(carried "$name")
EOF
  tar="$R/oci/$name.oci.tar"
  [ -f "$tar" ] || curl -fsL --retry 3 -o "$tar" "$HF/main/$path" \
    || curl -fsL --retry 3 -o "$tar" "$HF/$REV/$path" || fail "$name: download"
  got="$(sha "$tar")"
  [ "$got" = "$want" ] || fail "$name: tar sha256 $got"
  if ! podman image exists "$iid"; then
    x="$R/oci/x-$name"; rm -rf "$x"; mkdir -p "$x"; tar -xf "$tar" -C "$x"
    oci="$(dirname "$(find "$x" -maxdepth 2 -name index.json | head -1)")"
    podman pull -q "oci:$oci" >/dev/null || fail "$name: load"
    rm -rf "$x"
  fi
  [ "$(podman image inspect "$iid" --format '{{.Id}}')" = "${iid#sha256:}" ] \
    || fail "$name: image id"
  emit "$name" layer carried "{\"tar_sha256\":\"$got\",\"iid\":\"$iid\"}"
  printf '%s\n' "$iid"
}
MINT=""
for t in $TASKS; do
  if [ -n "$(carried "mini-swe-agent-$t")" ]; then
    iid="$(load_carried "mini-swe-agent-$t")"; setlayer "$t" "$iid"
  else MINT="$MINT $t"; fi
done

# ── binaries at this tree ────────────────────────────────────────────────
TGT="${CARGO_TARGET_DIR:-$SRC/target}"
# The pinned toolchain, installed explicitly (rustup 1.28 no longer does it
# implicitly on first use), with the relay's static target.
CH="$(sed -n 's/^channel = "\(.*\)"/\1/p' rust-toolchain.toml)"
rustup toolchain install "$CH" --profile minimal >/dev/null 2>&1 || fail "toolchain $CH"
rustup target add --toolchain "$CH" x86_64-unknown-linux-musl >/dev/null 2>&1 || true
cargo build -q --release -p hharness-runner --bin hh_w1 --bin fp_continuation \
  -p hharness-hosting --bin hh-model-proxy -p hharness-env --bin hh-egress-mediator \
  || fail "cargo build"
cargo build -q --release --target x86_64-unknown-linux-musl -p hharness-helper \
  --bin hh-cell-relay 2>/dev/null && REL="$TGT/x86_64-unknown-linux-musl/release" \
  || { cargo build -q --release -p hharness-helper --bin hh-cell-relay || fail "relay build"
       REL="$TGT/release"; }
for b in hh_w1:hh-w1 fp_continuation:fp-continuation hh-model-proxy:hh-model-proxy \
         hh-egress-mediator:hh-egress-mediator; do
  install -m 755 "$TGT/release/${b%%:*}" "$R/bin/${b#*:}"
done
install -m 755 "$REL/hh-cell-relay" "$R/bin/hh-cell-relay"
for b in "$R"/bin/*; do printf '%s  %s\n' "$(sha "$b")" "$b"; done > "$W/bins.sha256"

# ── the W1 bundle: the harness tree and the interpreter its venv links to ──
# The bundle venv's bin/python points into the builder's uv python tree, which
# the layers do not carry; arm-run copies cfg.python_dist_dir there before the
# agent phase. The tree comes from the bundle image itself, never a download.
VER="$(jq1 "$ADMISSION" harness.version)"
B="$(load_carried mini-swe-agent)"; LC="$R/lctx"
if [ ! -d "$LC/bundle" ]; then
  rm -rf "$LC/x"; mkdir -p "$LC/x"; cid="$(podman create "$B")"
  podman export "$cid" > "$LC/export.tar"; podman rm "$cid" >/dev/null
  tar -xf "$LC/export.tar" -C "$LC/x" opt/hh-harness 2>/dev/null \
    || tar -xf "$LC/export.tar" -C "$LC/x" ./opt/hh-harness || fail "bundle export"
  mv "$LC/x/opt/hh-harness" "$LC/bundle"
fi
[ -d "$LC/bundle/mini-swe-agent-$VER" ] || fail "bundle shape"
PYBIN="$(readlink "$LC/bundle/mini-swe-agent-$VER/bin/python")"
case "$PYBIN" in /*/bin/python*) ;; *) fail "bundle python link $PYBIN";; esac
PYREL="$(dirname "$(dirname "$PYBIN")")"; PYD="$O/python/$(basename "$PYREL")"
if [ ! -d "$PYD" ]; then
  tar -xf "$LC/export.tar" -C "$LC/x" "${PYREL#/}" 2>/dev/null \
    || tar -xf "$LC/export.tar" -C "$LC/x" "./${PYREL#/}" || fail "bundle python tree"
  mkdir -p "$O/python"; mv "$LC/x/${PYREL#/}" "$PYD"
fi
rm -rf "$LC/x" "$LC/export.tar"
PYOBS="$("$PYD/bin/$(basename "$PYBIN")" --version 2>&1)" || fail "python dist $PYD"
emit "python-dist" runtime extracted "{\"from\":\"$B\",\"tree\":\"$PYREL\",\"version\":\"$PYOBS\"}"

# ── layers for the tasks W1 never carried: the W1/W4 mint shape ──────────
for t in $MINT; do
  base="$(jq1 "$O/images.json" "$t.image")"; cf="$LC/Containerfile-$t"
  cat > "$cf" <<CF
# hh-harness-layer/1 — per (harness x task image) layer (AR-18/ADR-0436); built_mint
FROM $base
RUN apt-get update && apt-get install -y --no-install-recommends curl git ca-certificates
COPY bundle/ /opt/hh-harness/
RUN printf '%s\n' '$VER' > /opt/hh-harness/mini-swe-agent-$VER/.hh-version
RUN mkdir -p "\$(dirname '/opt/hh-harness-link')" && ln -sfn '/opt/hh-harness/mini-swe-agent-$VER' '/opt/hh-harness-link'
CF
  mkdir -p "$LC/build-$t"
  "$R/bin/hh-w1" image-build --kind layer --containerfile "$cf" --context "$LC" \
    --tag "hh-admit/mini-swe-agent-$VER-$t" --out "$LC/build-$t" >"$LC/build-$t/log" 2>&1 \
    || fail "$t: layer mint (see $LC/build-$t/log)"
  iid="$(tr -d '[:space:]' < "$LC/build-$t/iidfile")"; iid="sha256:${iid#sha256:}"
  emit "mini-swe-agent-$t" layer built_mint "{\"base\":\"$base\",\"iid\":\"$iid\"}"
  setlayer "$t" "$iid"
done

# ── the harness probe on every layer (no network) ────────────────────────
NAME="$(basename "$(jq1 "$ADMISSION" install.version_probe.0)")"
# arm-run's python materialization before the agent phase, verbatim, then the
# entry script's own imports under its shebang interpreter.
read -r -d '' LINK <<'SH' || true
mkdir -p /opt/python && cp -a /opt/pydist/. /opt/python && \
D=$(dirname "$(dirname "$(readlink /opt/hh-harness-link/bin/python)")") && \
mkdir -p "$D" && cp -a /opt/python/. "$D/" && \
T=$(head -1 /opt/hh-harness-link/bin/@NAME@ | tr -d '#!') && \
L=$(dirname "$(dirname "$T")") && mkdir -p "$(dirname "$L")" && \
rmdir "$L" 2>/dev/null; ln -sfnT /opt/hh-harness-link "$L" && \
"$T" -c "$(grep -E '^(from|import) ' /opt/hh-harness-link/bin/@NAME@ | tr '\n' ';')"
SH
LINK="${LINK//@NAME@/$NAME}"
for t in $TASKS; do
  img="$(jq1 "$O/layers.json" "mini-swe-agent.$t")"
  out="$(podman run --rm --network none -v "$PYD:/opt/pydist:ro" --entrypoint /bin/sh \
    "$img" -c "$LINK" 2>&1)" || fail "$t: harness probe: $(printf '%s' "$out" | tail -3)"
  emit "probe-$t" harness_probe passed "{\"image\":\"$img\"}"
done

# ── the driver's inputs ──────────────────────────────────────────────────
cp "$E5" "$O/freeze-epoch-5.json"; cp "$E6" "$O/freeze-epoch-6.json"
PY "$O" "$R" "$RR" "$PYD" "$PREREG" <<'PY'
import json, sys
O, R, RR, pyd, prereg = sys.argv[1:6]
d = json.load(open(prereg))["design"]
def put(name, doc):
    json.dump(doc, open(f"{O}/{name}", "w"), indent=1, sort_keys=True)
cfg = {"agent_deadline_ms": 900000, "egress_port": 3128, "family": "debian",
       "harbor_bin": "unused", "images_file": f"{O}/images.json",
       "jobs_root": f"{RR}/jobs", "mediator_bin": f"{R}/bin/hh-egress-mediator",
       "model_port": 49152, "pin_file": "unused", "python_dist_dir": pyd,
       "relay_bin": f"{R}/bin/hh-cell-relay", "run_root": RR,
       "slot_token": "hh-w1-slot-token", "staging_root": f"{R}/staging",
       "tasks_dir": f"{O}/tb21/tasks", "verify_deadline_ms": 600000,
       "workdir_default": "/app"}
for arm, epoch in (("a", 5), ("b", 6)):
    put(f"cfg-{arm}.json", dict(cfg, freeze_file=f"{O}/freeze-epoch-{epoch}.json"))
put("lane.json", {"catalog_base": "https://ollama.com", "endpoint_ref": "https://ollama.com/v1",
    "lane_id": "gap-dx1", "model": d["model"], "nonstream_read_deadline_ms": 300000,
    "reservation": {"declared_body_bytes": 200000, "kind": "worst_case_formula",
                    "max_output_bound": 131072, "max_tokens_policy": "reserve_model_cap",
                    "template_overhead_tokens": 2048},
    "upstream_concurrency": d["upstream_bound"], "upstream_host": "ollama.com"})
# hh-w4-probe-pricing/1 from hh-budget's ollama_glm_5_3_flash table.
put("pricing.json", {"schema": "hh-w4-probe-pricing/1",
    "model_ref": {"profile_ref": d["model"], "provider_model_id": d["model"],
                  "serving_route": "ollama"},
    "table": {"table_id": "ollama", "version": "2026-10-22", "currency": "USD",
              "rate_unit": "micro_per_1k_tokens", "input_micro_per_1m": 150000,
              "cache_read_micro_per_1m": 30000, "output_micro_per_1m": 500000,
              "valid_from": "2026-10-22",
              "source": "crates/hh-budget/src/pricing.rs ollama_glm_5_3_flash"}})
PY

# ── the detached launch (Stage 1 step 9; R7.5's setsid nohup) ────────────
PY "$PREREG" > "$O/launch.sh" "$SRC" "$O" "$R" "$RR" "$PREREG_SHA" "$EPOCH" <<'PY'
import shlex, sys
prereg, src, O, R, RR, sha, epoch = sys.argv[1:8]
args = {"prereg": f"{src}/{prereg}", "prereg-sha256": sha,
        "cfg-a": f"{O}/cfg-a.json", "cfg-b": f"{O}/cfg-b.json",
        "w1-bin": f"{R}/bin/hh-w1", "fp-continuation-bin": f"{R}/bin/fp-continuation",
        "admission-mini": f"{src}/crates/hh-runner/tests/fixtures/r6_22/mini-swe-agent.json",
        "arm-layers": f"{O}/layers.json",
        "proxy-session": f"{src}/scripts/gce-backend/ws1-proxy-session.py",
        "proxy-bin": f"{R}/bin/hh-model-proxy", "lane-file": f"{O}/lane.json",
        "authorization-file": f"{O}/auth.json", "pricing": f"{O}/pricing.json",
        "store-root": f"{RR}/proxy-store", "run-id": "gap-dx1-main",
        "listen": "127.0.0.1:18377", "out": RR, "compute-ceiling-epoch": epoch,
        "dead-man-epoch": epoch, "calendar-end-epoch": epoch}
argv = ["python3", f"{src}/scripts/gce-backend/gap-dx1-driver.py"]
argv += [w for k, v in args.items() for w in (f"--{k}", v)]
print("#!/usr/bin/env bash\n# GAP-DX1 detached launch (contract 392 Stage 1 step 9). Run as root.")
print(f"set -eu\ncd {shlex.quote(RR)}")
print("setsid nohup " + " ".join(map(shlex.quote, argv))
      + f" > {shlex.quote(RR)}/driver.log 2>&1 < /dev/null &")
print(f"echo $! > {shlex.quote(RR)}/driver.pid")
PY
chmod 755 "$O/launch.sh"
printf '%s\n' "${RR#$P}" > "$P/var/lib/hh/runs/last-run-root-dx1"
cp "$O"/cfg-a.json "$O"/cfg-b.json "$O"/lane.json "$O"/auth.json "$O"/pricing.json \
   "$O"/images.json "$O"/layers.json "$O"/launch.sh "$W/"
printf '%s  %s\n' "$PREREG_SHA" "$PREREG" > "$W/prereg.sha256"
echo "gap-dx1-setup: staged; launch with $O/launch.sh"
