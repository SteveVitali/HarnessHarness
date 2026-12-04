#!/usr/bin/env bash
# check-hf-upload.sh — the deterministic fake-shim battery for the
# §4.10 upload kit (manifest 276/R6.23; REQ-XH-102/103/104/107/023;
# AR-20/ADR-0437). A fake `hf` on PATH records argv and serves canned
# downloads; a fixture harvest dir carries a real sha256 manifest; the
# operator env file carries fixture secrets (never real). Fully offline —
# no HF call, no credential. A pass is fixture-verified, never live.
# R8.21 adds the declaration lint (REQ-LB-334/335), the receipt lint and
# the `delete` act (REQ-LB-333).
set -euo pipefail
cd "$(dirname "$0")/.."
REPO="$(pwd)"

T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
BIN="$T/bin"; HARV="$T/harvest"; REPORTS="$T/reports"
ENV="$T/operator.env"; LOG="$T/argv.log"
mkdir -p "$BIN" "$REPORTS" "$HARV"
export HH_HF_BIN="$BIN/hf" HH_ARCHIVE_REPORTS_DIR="$REPORTS"
export HH_OPERATOR_ENV_FILE="$ENV" HH_SHIM_LOG="$LOG"
: > "$LOG"
printf 'HF_WRITE_TOKEN=fixture-hf-write-token-0000\nOLLAMA_API_KEY=fix-ollama-9f8e\n' > "$ENV"
command -v python3 >/dev/null 2>&1 || { echo "python3 required"; exit 7; }
sha256sum() { # portable: coreutils sha256sum, else shasum -a 256
  if type -P sha256sum.bin >/dev/null 2>&1; then sha256sum.bin "$@"
  elif [ -x /usr/bin/sha256sum ]; then /usr/bin/sha256sum "$@"
  else shasum -a 256 "$@"; fi
}
SCAN_BIN="$REPO/target/debug/hh-secret-scan"
[ -x "$SCAN_BIN" ] || (cd "$REPO" && cargo build -q -p hharness-secrets --bins)
export HH_SECRET_SCAN="$SCAN_BIN"

PASS=0; FAILS=0
ok()   { PASS=$((PASS + 1)); }
bad()  { FAILS=$((FAILS + 1)); printf 'check-hf-upload: FAIL — %s\n' "$1" >&2; }
expect_rc() { # $1 want $2 label; shift 2; cmd…
  local want="$1" label="$2"; shift 2
  set +e; "$@" >"$T/out" 2>"$T/err"; local rc=$?; set -e
  if [ "$rc" -ne "$want" ]; then bad "$label — rc $rc (want $want): $(cat "$T/err")"; else ok; fi
}

# ── fake hf ───────────────────────────────────────────────────────────
cat > "$BIN/hf" <<'SHIM'
#!/usr/bin/env bash
printf 'hf' >> "$HH_SHIM_LOG"
for a in "$@"; do printf ' [%s]' "$a" >> "$HH_SHIM_LOG"; done
printf '\n' >> "$HH_SHIM_LOG"
[ -n "${HF_TOKEN:-}" ] && printf 'HF_TOKEN env: present\n' >> "$HH_SHIM_LOG"
case "$1" in
  upload) exit "${HH_SHIM_UPLOAD_RC:-0}" ;;
  download)
    dest=""; prev=""
    for a in "$@"; do [ "$prev" = "--local-dir" ] && dest="$a"; prev="$a"; done
    [ -f "$HH_SHIM_DL_FAIL" ] && exit 1
    mkdir -p "$dest/$(dirname "$3")"
    printf '%s' "$HH_SHIM_DL_BYTES" > "$dest/$3"
    exit 0 ;;
  auth|login) exit 2 ;;
esac
exit 0
SHIM
chmod +x "$BIN/hf"
export HH_SHIM_DL_FAIL="$T/dl_fail" HH_SHIM_DL_BYTES=""

# ── fixture harvest dir: two files + a real sha256 manifest ────────────
printf 'receipt-bytes-a' > "$HARV/f1.bin"; printf 'receipt-bytes-b' > "$HARV/f2.bin"
( cd "$HARV" && sha256sum f1.bin f2.bin > MANIFEST.sha256 )
SHA_F1="$(sha256sum "$HARV/f1.bin" | cut -d' ' -f1)"
SHA_F2="$(sha256sum "$HARV/f2.bin" | cut -d' ' -f1)"

mkdecl() { # $1 out.json $2 visibility $3 extra-members-json
  python3 -I - "$1" "$2" "$3" "$HARV" "$T" <<'PY'
import json, sys
out, vis, extra, harv, t = sys.argv[1:6]
d = {"schema": "hh-archive-upload-decl/1", "phase": "p1", "window": "W1",
     "ticket": "R6.23",
     "dataset": {"repo": "hh/receipts", "revision": "r1", "visibility": vis},
     "harvest": {"manifest": harv + "/MANIFEST.sha256", "root": harv},
     "files": [
       {"src": harv + "/f1.bin", "path": "w1/f1.bin", "role": "raw_receipts"},
       {"src": harv + "/f2.bin", "path": "w1/f2.bin", "role": "raw_receipts"}]}
if extra:
    d.update(json.loads(extra))
json.dump(d, open(out, "w"))
PY
}

mkindex() { # $1 out.json — receipt-index over the two harvest files
  python3 -I - "$1" "$SHA_F1" "$SHA_F2" <<'PY'
import json, sys
idx = {"schema": "hh-receipt-index/1",
       "dataset": {"repo": "hh/receipts", "revision": "r1", "visibility": "private"},
       "attempts": [{"slot_id": "s1", "attempt": 1, "files": [
         {"role": "raw_receipts", "path": "w1/f1.bin", "sha256": sys.argv[2], "bytes": 15},
         {"role": "raw_receipts", "path": "w1/f2.bin", "sha256": sys.argv[3], "bytes": 15}]}],
       "artifacts": [], "scans": {}}
json.dump(idx, open(sys.argv[1], "w"))
PY
}

DECL="$T/decl.json"; mkdecl "$DECL" private ''
IDX="$T/index.json"; mkindex "$IDX"

# ── upload: happy path — argv pinned, token env-ridden, receipt clean ───
expect_rc 0 "upload succeeds" bash scripts/hf-upload.sh upload "$DECL"
grep -q 'hf \[upload\] \[hh/receipts\] \[.*/f1.bin\] \[w1/f1.bin\] \[--repo-type\] \[dataset\]' "$LOG" \
  && ok || bad "upload argv not pinned"
grep -q 'HF_TOKEN env: present' "$LOG" && ok || bad "token not passed per invocation"
RCPT="$(ls "$REPORTS"/*-upload.json 2>/dev/null | tail -1)"
[ -n "$RCPT" ] || bad "no upload receipt"
python3 -I - "$RCPT" <<'PY' && ok || bad "receipt shape"
import json, sys
r = json.load(open(sys.argv[1]))
assert r["schema"] == "hh-archive-upload/2" and r["kind"] == "upload"
# REQ-LE-018 — every uploaded member carries its prescan outcome.
assert all(f["prescan"] == {"outcome": "clean", "detector_counts": {},
                            "dispositions": []} for f in r["files"]), r["files"]
assert r["tool"]["name"] == "hf" and r["tool"]["version"] == "2.4.0"
assert r["tool"]["admission"] == "ADR-0437"
assert r["provided"]["HF_WRITE_TOKEN"] == "yes"
assert r["dataset"]["visibility"] == "private"
assert len(r["files"]) == 2
PY
# the receipt is leak-clean by construction (write refused on hit); the
# logged argv never carries a token value.
grep -q 'fixture-hf-write-token-0000' "$LOG" "$RCPT" 2>/dev/null \
  && bad "secret bytes in log/receipt" || ok

# ── refusals ───────────────────────────────────────────────────────────
expect_rc 2 "login invocation refuses" bash scripts/hf-upload.sh login
grep -q 'Refused{token.login_forbidden}' "$T/err" && ok || bad "login refusal spelling"

PUB="$T/pub.json"; mkdecl "$PUB" public ''
expect_rc 2 "non-private dataset refuses" bash scripts/hf-upload.sh upload "$PUB"
grep -q 'Refused{dataset.not_private}' "$T/err" && ok || bad "private-only refusal"

# public is admitted only with an authorizing release record cited in
# dataset.public_release — a bare public decl refuses, a cited one
# uploads (the post-publication archive posture).
python3 -I - "$PUB" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
d["dataset"]["public_release"] = "fixtures/publication/test-release.json"
json.dump(d, open(sys.argv[1], "w"))
PY
# R8.21 (REQ-LB-334; REQ-XH-105): a public target refuses raw_receipts
# and store_segment members before GATE-G42's ruling — the declaration lint.
expect_rc 2 "public raw_receipts member refuses" bash scripts/hf-upload.sh upload "$PUB"
grep -q 'Refused{role.req_xh_105:w1/f1.bin}' "$T/err" && ok || bad "role refusal (raw_receipts)"
python3 -I - "$PUB" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
d["files"][0]["role"] = "transcript"; d["files"][1]["role"] = "store_segment"
json.dump(d, open(sys.argv[1], "w"))
PY
expect_rc 2 "public store_segment member refuses" bash scripts/hf-upload.sh upload "$PUB"
grep -q 'Refused{role.req_xh_105:w1/f2.bin}' "$T/err" && ok || bad "role refusal (store_segment)"
python3 -I - "$PUB" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
for f in d["files"]:
    f["role"] = "transcript"
json.dump(d, open(sys.argv[1], "w"))
PY
expect_rc 0 "public with release record uploads" bash scripts/hf-upload.sh upload "$PUB"
PRCPT="$(ls -t "$REPORTS"/*-upload.json | head -1)"
grep -q '"visibility": "public"' "$PRCPT" && ok || bad "public receipt visibility"
# R8.21: a public receipt carries its authorizing citation (the Rust codec
# admits public only with it — crates/hh-runner/tests/r8_21.rs).
grep -q '"public_release": "fixtures/publication/test-release.json"' "$PRCPT" \
  && ok || bad "public receipt carries dataset.public_release"

# R8.21 (REQ-LB-335): sources staged under a home directory refuse before
# any upload; the receipt lint refuses a home path in any recorded string.
HOMED="$T/homed.json"; mkdecl "$HOMED" private ''
python3 -I - "$HOMED" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
d["files"][0]["src"] = "/home/someone/stage/f1.bin"
json.dump(d, open(sys.argv[1], "w"))
PY
: > "$LOG"
expect_rc 2 "home-staged source refuses" bash scripts/hf-upload.sh upload "$HOMED"
grep -q 'Refused{staging.home_path:/home/someone/stage/f1.bin}' "$T/err" \
  && ok || bad "home staging refusal"
[ -s "$LOG" ] && bad "an upload ran before the staging refusal" || ok
python3 -I - "$HOMED" "$HARV" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
d["files"][0]["src"] = sys.argv[2] + "/f1.bin"
d["harvest"]["root"] = "~/stage"
json.dump(d, open(sys.argv[1], "w"))
PY
expect_rc 2 "home harvest root refuses" bash scripts/hf-upload.sh upload "$HOMED"
grep -q 'Refused{staging.home_path:~/stage}' "$T/err" && ok || bad "home root refusal"

# a non-{private,public} spelling still refuses even with a citation.
python3 -I - "$PUB" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
d["dataset"]["visibility"] = "internal"
json.dump(d, open(sys.argv[1], "w"))
PY
expect_rc 2 "non-standard visibility refuses" bash scripts/hf-upload.sh upload "$PUB"
grep -q 'Refused{dataset.not_private}' "$T/err" && ok || bad "visibility refusal"

# unverified harvest manifest refuses — f1's bytes drift from the
# recorded manifest (the recorded sha no longer matches).
cp "$HARV/MANIFEST.sha256" "$T/man.good"
printf 'receipt-bytes-a-MODIFIED' > "$HARV/f1.bin"
expect_rc 2 "unverified harvest refuses" bash scripts/hf-upload.sh upload "$DECL"
grep -q 'Refused{harvest.unverified' "$T/err" && ok || bad "harvest refusal"
cp "$T/man.good" "$HARV/MANIFEST.sha256"
printf 'receipt-bytes-a' > "$HARV/f1.bin"

# env file absent refuses.
( unset HH_OPERATOR_ENV_FILE; set +e; HH_OPERATOR_ENV_FILE="$T/nope.env" \
    bash scripts/hf-upload.sh upload "$DECL" >"$T/out" 2>"$T/err"; echo $? > "$T/rc" )
[ "$(cat "$T/rc")" -eq 2 ] && grep -q 'env_file.absent' "$T/err" \
  && ok || bad "env-file refusal"

# a seeded live credential refuses the file and stops the row.
printf 'seed hf_fixturelivetoken0000000000 tail' > "$HARV/secret.bin"
printf 'HF_WRITE_TOKEN=hf_fixturelivetoken0000000000\n' >> "$ENV"
SECD="$T/secd.json"; mkdecl "$SECD" private ''
python3 -I - "$SECD" "$HARV" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
d["files"] = [{"src": sys.argv[2] + "/secret.bin", "path": "w1/secret.bin",
               "role": "raw_receipts"}]
json.dump(d, open(sys.argv[1], "w"))
PY
expect_rc 2 "live-credential file refuses" bash scripts/hf-upload.sh upload "$SECD"
grep -q 'Refused{live_credential' "$T/err" && ok || bad "live-credential refusal"
sed -i.bak '/HF_WRITE_TOKEN=hf_fixturelivetoken0000000000/d' "$ENV"

# tier-2: an unrevoked slot token refuses; a revoked one stays in raw.
printf 'SLOT_TOKEN_s1=slot-tok-fixture-aaa\nSLOT_TOKEN_s2=slot-tok-fixture-bbb\n' > "$T/tokens.env"
printf 'has slot-tok-fixture-aaa here' > "$HARV/tok.bin"
TOKD="$T/tokd.json"; mkdecl "$TOKD" private ''
python3 -I - "$TOKD" "$HARV" "$T" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
d["files"] = [{"src": sys.argv[2] + "/tok.bin", "path": "w1/tok.bin",
               "role": "raw_receipts"}]
d["slot_token_env"] = sys.argv[3] + "/tokens.env"
d["slot_token_revoked"] = "SLOT_TOKEN_s2"
json.dump(d, open(sys.argv[1], "w"))
PY
expect_rc 2 "unrevoked slot token refuses" bash scripts/hf-upload.sh upload "$TOKD"
grep -q 'Refused{unrevoked_slot_token' "$T/err" && ok || bad "unrevoked-token refusal"
printf 'has slot-tok-fixture-bbb here' > "$HARV/tok.bin"
expect_rc 0 "revoked slot token stays in raw" bash scripts/hf-upload.sh upload "$TOKD"
# …but in a derived role it was not tombstoned → refuse.
python3 -I - "$TOKD" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
d["files"][0]["role"] = "transcript"
json.dump(d, open(sys.argv[1], "w"))
PY
expect_rc 2 "derived-role token refuses" bash scripts/hf-upload.sh upload "$TOKD"
grep -q 'Refused{tombstone_missing' "$T/err" && ok || bad "tombstone refusal"

# ── REQ-LE-004/018 — registered benchmark fixtures (ADR-0457) ─────────
# A synthetic value (built at run time, never a literal token) registered
# by sha256 + length in a scratch registry: the member uploads with a
# dispositioned prescan citing the row; a same-shape unregistered value
# refuses; a registry carrying a value, or no registry, refuses.
FXV="hf_$(printf 'Synth0Registered1%s' 'Fixture2Body3x')"
OTHER="hf_$(printf 'Synth0Unregister1%s' 'Fixture2Body3y')"
REG="$T/fixtures.json"
python3 -I - "$REG" "$FXV" <<'PY'
import hashlib, json, sys
out, v = sys.argv[1:3]
json.dump({"schema": "hh-benchmark-fixture-registry/1", "rows": [{
    "id": "FX-TEST-01", "sha256": hashlib.sha256(v.encode()).hexdigest(),
    "length": len(v), "detector": "hf_token",
    "upstream": {"repo": "example/upstream", "commit": "0000000",
                 "path": "tests/t.py", "name": "SYNTH"},
    "derivation": "verbatim", "reason": "synthetic check-hf-upload fixture",
    "evidence": "check-hf-upload.sh"}]}, open(out, "w"))
PY
export HH_FIXTURE_REGISTRY="$REG"
printf '{"stdout": "pytest line\\n%s tail"}\n' "$FXV" > "$HARV/fx.json"
FXD="$T/fxd.json"; mkdecl "$FXD" private ''
python3 -I - "$FXD" "$HARV" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
d["files"] = [{"src": sys.argv[2] + "/fx.json", "path": "w1/fx.json",
               "role": "raw_receipts"}]
json.dump(d, open(sys.argv[1], "w"))
PY
expect_rc 0 "registered fixture uploads (dispositioned)" bash scripts/hf-upload.sh upload "$FXD"
FRCPT="$(ls -t "$REPORTS"/*-upload.json | head -1)"
python3 -I - "$FRCPT" "$REG" <<'PY' && ok || bad "dispositioned prescan shape"
import hashlib, json, sys
r = json.load(open(sys.argv[1]))
reg_sha = hashlib.sha256(open(sys.argv[2], "rb").read()).hexdigest()
assert r["schema"] == "hh-archive-upload/2"
assert r["files"][0]["prescan"] == {
    "outcome": "dispositioned", "detector_counts": {"pattern:hf_token": 1},
    "dispositions": [{"row": "FX-TEST-01", "count": 1}],
    "registry_sha256": reg_sha}, r["files"][0]
PY
grep -q "$FXV" "$FRCPT" && bad "fixture bytes in receipt" || ok
printf '{"stdout": "pytest line\\n%s tail"}\n' "$OTHER" > "$HARV/fx.json"
expect_rc 2 "same-shape unregistered value refuses" bash scripts/hf-upload.sh upload "$FXD"
grep -q 'Refused{live_credential' "$T/err" && ok || bad "unregistered fixture refusal"
python3 -I - "$REG" "$FXV" <<'PY'
import json, sys
d = json.load(open(sys.argv[1])); d["rows"][0]["reason"] = sys.argv[2]
json.dump(d, open(sys.argv[1], "w"))
PY
expect_rc 2 "a registry carrying a value refuses" bash scripts/hf-upload.sh upload "$FXD"
grep -q 'Refused{prescan_error' "$T/err" && ok || bad "valued-registry refusal"
export HH_FIXTURE_REGISTRY="$T/no-registry.json"
expect_rc 2 "absent registry refuses" bash scripts/hf-upload.sh upload "$FXD"
grep -q 'Refused{fixture_registry.absent' "$T/err" && ok || bad "absent-registry refusal"
unset HH_FIXTURE_REGISTRY
# a member the text scanner cannot read (non-UTF-8) refuses — never clean,
# never uploaded unscanned (skipped(binary) is a codec outcome, not an upload).
printf '\377\376 binary' > "$HARV/fx.json"
expect_rc 2 "non-UTF-8 member refuses" bash scripts/hf-upload.sh upload "$FXD"
grep -q 'Refused{prescan_error' "$T/err" && ok || bad "binary-member refusal"
rm -f "$HARV/fx.json"

# ── verify: archive_verified / sha_mismatch / readback_unavailable ─────
python3 -I - "$DECL" "$IDX" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
d["index"] = sys.argv[2]
json.dump(d, open(sys.argv[1], "w"))
PY
HH_SHIM_DL_BYTES=""
python3 -I - "$HARV" <<'PY'
import sys
open(sys.argv[1] + "/dlb", "w").write("")
PY
# make the shim serve the real bytes for f1/f2:
cat > "$BIN/hf" <<'SHIM'
#!/usr/bin/env bash
printf 'hf' >> "$HH_SHIM_LOG"
for a in "$@"; do printf ' [%s]' "$a" >> "$HH_SHIM_LOG"; done
printf '\n' >> "$HH_SHIM_LOG"
case "$1" in
  upload) exit 0 ;;
  download)
    dest=""; prev=""
    for a in "$@"; do [ "$prev" = "--local-dir" ] && dest="$a"; prev="$a"; done
    [ -f "$HH_SHIM_DL_FAIL" ] && exit 1
    mkdir -p "$dest/$(dirname "$3")"
    if [ "$3" = "w1/f2.bin" ] && [ -n "$HH_SHIM_DL_BYTES" ]; then
      printf '%s' "$HH_SHIM_DL_BYTES" > "$dest/$3"
    else
      cp "$HH_SHIM_HARV/$(basename "$3")" "$dest/$3"
    fi
    exit 0 ;;
esac
exit 0
SHIM
chmod +x "$BIN/hf"
export HH_SHIM_HARV="$HARV"
expect_rc 0 "read-back verifies" bash scripts/hf-upload.sh verify "$DECL"
grep -q 'archive_verified' "$T/out" && ok || bad "archive_verified spelling"
VRCPT="$(ls "$REPORTS"/*-verify.json 2>/dev/null | tail -1)"
grep -q '"verification": "archive_verified"' "$VRCPT" && ok || bad "verify receipt"

export HH_SHIM_DL_BYTES="tampered-bytes"
expect_rc 2 "sha mismatch fails" bash scripts/hf-upload.sh verify "$DECL"
grep -q 'Refused{sha_mismatch:w1/f2.bin}' "$T/err" && ok || bad "mismatch refusal"
export HH_SHIM_DL_BYTES=""

touch "$HH_SHIM_DL_FAIL"
expect_rc 6 "unavailable read-back inconclusive" bash scripts/hf-upload.sh verify "$DECL"
grep -q 'inconclusive{readback_unavailable}' "$T/err" && ok || bad "inconclusive spelling"
rm -f "$HH_SHIM_DL_FAIL"

# ── delete (R8.21; REQ-LB-333/334): DS-1R / a ruled DS-3 ──────────────
# The act's readout (resolved under HH_ACT_ROOT) must read PASSED; the
# path list is pinned by sha256; argv is exact; the receipt pins each
# removed member and the codec reads kind delete.
mkdir -p "$T/act/docs/build/readouts"
printf '# GATE-GX\n\nStatus: PENDING\n' > "$T/act/docs/build/readouts/GATE-GX.md"
export HH_ACT_ROOT="$T/act"
DELD="$T/del.json"
mkdel() { # $1 path-list-sha override (or empty)
  python3 -I - "$DELD" "$SHA_F1" "$1" <<'PY'
import hashlib, json, sys
out, sha, override = sys.argv[1:4]
paths = [{"path": "README.md", "sha256": sha, "bytes": 15}]
pl = hashlib.sha256(b"README.md\n").hexdigest()
d = {"schema": "hh-archive-upload-decl/1", "phase": "p1", "window": "W1",
     "ticket": "R8.21",
     "dataset": {"repo": "hh/receipts", "revision": "r1", "visibility": "public",
                 "public_release": "docs/build/readouts/GATE-GX.md#DS-1R"},
     "harvest": {"manifest": "/dev/null", "root": "/dev/null"}, "files": [],
     "delete": {"act": "docs/build/readouts/GATE-GX.md#DS-1R", "paths": paths,
                "path_list_sha256": override or pl}}
json.dump(d, open(out, "w"))
PY
}
mkdel ""
: > "$LOG"
expect_rc 2 "delete under a PENDING readout refuses" bash scripts/hf-upload.sh delete "$DELD"
grep -q 'Refused{act.readout_not_passed:docs/build/readouts/GATE-GX.md}' "$T/err" \
  && ok || bad "pending-readout refusal"
[ -s "$LOG" ] && bad "hf ran before the readout refusal" || ok
printf '# GATE-GX\n\nStatus: PASSED\n' > "$T/act/docs/build/readouts/GATE-GX.md"
expect_rc 0 "delete under a PASSED readout runs" bash scripts/hf-upload.sh delete "$DELD"
grep -q 'hf \[repos\] \[delete-files\] \[hh/receipts\] \[README.md\] \[--repo-type\] \[dataset\]' "$LOG" \
  && ok || bad "delete argv not pinned"
DRCPT="$(ls -t "$REPORTS"/*-delete.json | head -1)"
python3 -I - "$DRCPT" "$SHA_F1" <<'PY' && ok || bad "delete receipt shape"
import json, sys
r = json.load(open(sys.argv[1]))
assert r["schema"] == "hh-archive-upload/2" and r["kind"] == "delete", r["kind"]
assert r["files"] == [{"path": "README.md", "sha256": sys.argv[2], "bytes": 15}]
assert r["dataset"]["public_release"] == "docs/build/readouts/GATE-GX.md#DS-1R"
PY
mkdel "$(printf '0%.0s' $(seq 64))"
expect_rc 2 "a path list off its pin refuses" bash scripts/hf-upload.sh delete "$DELD"
grep -q 'Refused{delete.path_list_mismatch}' "$T/err" && ok || bad "path-list pin refusal"
python3 -I - "$DELD" <<'PY'
import hashlib, json, sys
d = json.load(open(sys.argv[1]))
d["delete"]["paths"][0]["path"] = "w1/*.tar"
d["delete"]["path_list_sha256"] = hashlib.sha256(b"w1/*.tar\n").hexdigest()
json.dump(d, open(sys.argv[1], "w"))
PY
expect_rc 2 "a glob in the path list refuses" bash scripts/hf-upload.sh delete "$DELD"
grep -q 'Refused{delete.path:w1/\*.tar}' "$T/err" && ok || bad "glob refusal"
unset HH_ACT_ROOT

# ── remediate: rotation → purge → tombstone, in order, no secret ──────
RD="$T/rem.json"
python3 -I - "$RD" <<'PY'
import json, sys
d = {"schema": "hh-archive-upload-decl/1", "phase": "p1", "window": "W1",
     "ticket": "R6.23",
     "dataset": {"repo": "hh/receipts", "revision": "r1", "visibility": "private"},
     "harvest": {"manifest": "/dev/null", "root": "/dev/null"},
     "index": "/dev/null", "files": [],
     "rotated_provided": True,
     "purge": {"note": "operator purge of r1", "revision": "r1"},
     "tombstone": {"reason": "post-upload secret in w1/f1.bin",
                   "refs": ["receipt-index/w1-r1.json"]}}
json.dump(d, open(sys.argv[1], "w"))
PY
expect_rc 0 "remediate runs" bash scripts/hf-upload.sh remediate "$RD"
R1="$(ls "$REPORTS"/*-remediate-rotation.json | tail -1)"
R2="$(ls "$REPORTS"/*-remediate-purge.json | tail -1)"
R3="$(ls "$REPORTS"/*-remediate-tombstone.json | tail -1)"
for f in "$R1" "$R2" "$R3"; do
  [ -f "$f" ] || bad "missing remediation record $f"
  grep -q 'fixture-hf-write-token-0000' "$f" && bad "secret in $f"
done
ok
grep -q '"credential_rotated": "yes"' "$R1" && ok || bad "rotation provided"
grep -q '"dataset_revision_purge"' "$R2" && ok || bad "purge record"
grep -q 'post-upload secret in w1/f1.bin' "$R3" && ok || bad "tombstone reason"
# R8.21 (REQ-LB-335): the receipt lint — a home path in a recorded string
# refuses the write.
python3 -I - "$RD" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
d["tombstone"]["reason"] = "copied from /Users/someone/stage"
json.dump(d, open(sys.argv[1], "w"))
PY
expect_rc 2 "a home path in a receipt refuses" bash scripts/hf-upload.sh remediate "$RD"
grep -q 'Refused{receipt.home_path}' "$T/err" && ok || bad "receipt lint refusal"

printf 'check-hf-upload: %d/%d legs green\n' "$PASS" "$((PASS + FAILS))"
[ "$FAILS" -eq 0 ]
