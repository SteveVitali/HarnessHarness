#!/usr/bin/env bash
# test-publish-order.sh — L4.5's self-test for scripts/publish-order.sh,
# registered in ci.yml's "CI scripts self-test" step (ci-mode: both).
#
# Builds a throwaway fixture workspace (two libs with a dep edge, one
# `publish = false` member, one umbrella consumer) and drives
# publish-order.sh at it with HH_PUBLISH_STUB_FILE answers +
# HH_PUBLISH_RECORDED_NOPUBLISH pointing at the fixture's flag set:
#   a) all 404 + --check-only → exit 0; the printed order respects the dep
#      edge (a before b before umbrella); publish=false member excluded
#   b) one 200 (taken)         → exit 3, per-name line names the collision
#   c) one 503 (inconclusive)  → exit 3 — inconclusive stops too
#   d) metadata publish=false ≠ the recorded set → exit 2 (drift fails)
# R8.5 (REQ-LD-126/022/127/130; ADR-0459) phase-3 verdicts at the target
# version with stubbed versions + owners:
#   e) 200 + V absent + owner ours → ours-update, exit 0 (with 404 → free)
#   f) 200 + V present → VERSION_EXISTS exit 3; with --resume →
#      already-published, exit 0
#   g) 200 + owner not ours → TAKEN, exit 3 — with V absent, and with V
#      present even under --resume (a squatted version never passes); an
#      empty versions column in the stub does not shift the owners column
#   h) --expect-count mismatch → exit 2; the UA names HarnessHarness
# and the confirm-guarded --publish mode over a tagged fixture repo with a
# stub cargo and a stub sleep:
#   p1) happy: a crate already at V is skipped; the rest publish in
#       topological order; dated per-crate log lines
#   p2) 429 → waits 65 s (no server hint) and retries; with a dated
#       "try again after" hint the wait follows the hint
#   p2b) a 5xx whose publish landed server-side → published(after-5xx)
#   p2c) a crate on crates.io owned by someone else → exit 5 (TAKEN),
#        never skipped as already-at-V
#   p2d) a compile error mentioning 429 is not a rate limit → exit 5
#   p3) 5xx ×4 → three back-off retries (10/30/90 s), then exit 5 and no
#       dependent is attempted
#   p4–p9) refusals (exit 4): dirty worktree · HEAD ≠ the tag's commit ·
#       tag ≠ v<workspace version> · no confirmation entry for the act ·
#       a placeholder/forged entry (verbatim_sha256 mismatch) ·
#       --allow-dirty in HH_PUBLISH_EXTRA_ARGS
#   p10) any other cargo failure → exit 5 immediately
#   p11) a self-test seam without HH_PUBLISH_SELFTEST=1 → exit 4
# Offline-only — the stub replaces the crates.io leg entirely; --check-only
# never reaches the `cargo publish` phase.
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
SCRIPT="$ROOT/scripts/publish-order.sh"
FAIL=0
say() { printf 'test-publish-order: %s\n' "$*"; }
fail() { printf 'test-publish-order: FAIL — %s\n' "$*" >&2; FAIL=1; }

FIX="$(mktemp -d "${TMPDIR:-/tmp}/publish-fix.XXXXXX")"
trap 'rm -rf "$FIX"' EXIT
mkdir -p "$FIX/crates/a/src" "$FIX/crates/b/src" "$FIX/crates/fix/src" "$FIX/crates/umb/src"

cat > "$FIX/Cargo.toml" <<'EOF'
[workspace]
resolver = "2"
members = ["crates/a", "crates/b", "crates/fix", "crates/umb"]
EOF

mk() { # mk <crate> <name> [extra...]
  cat > "$FIX/crates/$1/Cargo.toml" <<EOF
[package]
name = "$2"
version = "0.1.0"
edition = "2021"
description = "fixture"
$3
EOF
  echo '//! fixture' > "$FIX/crates/$1/src/lib.rs"
}
mk a   fix-a ""
mk b   fix-b "
[dependencies]
fix-a = { path = \"../a\", version = \"0.1.0\" }"
mk fix fix-fixture "publish = false"
mk umb fix-umb "
[dependencies]
fix-b = { path = \"../b\", version = \"0.1.0\" }
fix-a = { path = \"../a\", version = \"0.1.0\" }"

printf 'fix-a\t404\nfix-b\t404\nfix-umb\t404\n' > "$FIX/all404.txt"
printf 'fix-a\t404\nfix-b\t200\nfix-umb\t404\n' > "$FIX/taken.txt"
printf 'fix-a\t503\nfix-b\t404\nfix-umb\t404\n' > "$FIX/inconclusive.txt"

# ── a) all free, --check-only: exit 0, ordered, fixture excluded ─────────────
out="$(HH_PUBLISH_STUB_FILE="$FIX/all404.txt" HH_PUBLISH_RECORDED_NOPUBLISH="fix-fixture" \
  bash "$SCRIPT" --root "$FIX" --check-only 2>&1)" && rc=0 || rc=$?
if [ "$rc" -ne 0 ]; then fail "all-free run exited $rc: $out"; fi
ord="$(printf '%s\n' "$out" | grep -nE '^  +[0-9]+\. ' )"
ia=$(printf '%s\n' "$ord" | grep -n 'fix-a' | cut -d: -f1)
ib=$(printf '%s\n' "$ord" | grep -n 'fix-b' | cut -d: -f1)
iu=$(printf '%s\n' "$ord" | grep -n 'fix-umb' | cut -d: -f1)
if [ -n "$ia" ] && [ -n "$ib" ] && [ -n "$iu" ]; then
  [ "$ia" -lt "$ib" ] && [ "$ib" -lt "$iu" ] || fail "order wrong: a=$ia b=$ib umb=$iu"
else fail "order lines missing: $out"; fi
printf '%s\n' "$ord" | grep -q 'fix-fixture' && fail "publish=false member leaked into the set" || true
printf '%s\n' "$out" | grep -q '3 publishable crates, 1 publish=false' \
  || fail "set-count line unexpected: $(printf '%s\n' "$out" | grep publishable)"

# ── b) a taken name stops the run (exit 3, never silent) ──────────────────────
out="$(HH_PUBLISH_STUB_FILE="$FIX/taken.txt" HH_PUBLISH_RECORDED_NOPUBLISH="fix-fixture" \
  bash "$SCRIPT" --root "$FIX" --check-only 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 3 ] || fail "taken name did not exit 3 (rc=$rc): $out"
printf '%s\n' "$out" | grep -q 'STOP' || fail "taken-name run lacked the STOP line"
printf '%s\n' "$out" | grep -q 'fix-b' || fail "taken name not named: $out"

# ── c) an inconclusive answer stops the run too ──────────────────────────────
out="$(HH_PUBLISH_STUB_FILE="$FIX/inconclusive.txt" HH_PUBLISH_RECORDED_NOPUBLISH="fix-fixture" \
  bash "$SCRIPT" --root "$FIX" --check-only 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 3 ] || fail "inconclusive answer did not exit 3 (rc=$rc)"

# ── d) publish-set drift fails loudly (exit 2) ───────────────────────────────
out="$(HH_PUBLISH_STUB_FILE="$FIX/all404.txt" HH_PUBLISH_RECORDED_NOPUBLISH="someone-else" \
  bash "$SCRIPT" --root "$FIX" --check-only 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 2 ] || fail "publish-set drift did not exit 2 (rc=$rc): $out"
printf '%s\n' "$out" | grep -q 'drift' || fail "drift run lacked the drift message"

# ── e) ours-update + free → exit 0, counted ──────────────────────────────────
printf 'fix-a\t200\t0.0.9,0.0.8\tSteveVitali\nfix-b\t404\nfix-umb\t200\t0.0.9\tsomeone,SteveVitali\n' > "$FIX/ours.txt"
out="$(HH_PUBLISH_STUB_FILE="$FIX/ours.txt" HH_PUBLISH_RECORDED_NOPUBLISH="fix-fixture" \
  bash "$SCRIPT" --root "$FIX" --check-only 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 0 ] || fail "ours-update run exited $rc: $out"
printf '%s\n' "$out" | grep -qE 'fix-a +200 +ours-update' || fail "fix-a not ours-update: $out"
printf '%s\n' "$out" | grep -q 'verdicts at v0.1.0 — 2 ours-update, 1 free, 0 already-published' \
  || fail "verdict summary unexpected: $out"

# ── f) V already present: VERSION_EXISTS stops; --resume passes it ───────────
printf 'fix-a\t200\t0.1.0,0.0.9\tSteveVitali\nfix-b\t404\nfix-umb\t404\n' > "$FIX/exists.txt"
out="$(HH_PUBLISH_STUB_FILE="$FIX/exists.txt" HH_PUBLISH_RECORDED_NOPUBLISH="fix-fixture" \
  bash "$SCRIPT" --root "$FIX" --check-only 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 3 ] || fail "VERSION_EXISTS did not exit 3 (rc=$rc): $out"
printf '%s\n' "$out" | grep -q 'fix-a(VERSION_EXISTS)' || fail "VERSION_EXISTS not named: $out"
out="$(HH_PUBLISH_STUB_FILE="$FIX/exists.txt" HH_PUBLISH_RECORDED_NOPUBLISH="fix-fixture" \
  bash "$SCRIPT" --root "$FIX" --check-only --resume 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 0 ] || fail "--resume over V present exited $rc: $out"
printf '%s\n' "$out" | grep -qE 'fix-a +200 +already-published' || fail "--resume verdict not already-published: $out"
# --version moves the target: at 0.2.0 the same answers read ours-update
out="$(HH_PUBLISH_STUB_FILE="$FIX/exists.txt" HH_PUBLISH_RECORDED_NOPUBLISH="fix-fixture" \
  bash "$SCRIPT" --root "$FIX" --check-only --version 0.2.0 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 0 ] && printf '%s\n' "$out" | grep -qE 'fix-a +200 +ours-update' \
  || fail "--version 0.2.0 did not read ours-update (rc=$rc): $out"

# ── g) an existing crate we do not own → TAKEN ───────────────────────────────
printf 'fix-a\t200\t0.0.9\tsomeone-else\nfix-b\t404\nfix-umb\t404\n' > "$FIX/notours.txt"
out="$(HH_PUBLISH_STUB_FILE="$FIX/notours.txt" HH_PUBLISH_RECORDED_NOPUBLISH="fix-fixture" \
  bash "$SCRIPT" --root "$FIX" --check-only 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 3 ] && printf '%s\n' "$out" | grep -q 'fix-a(TAKEN)' \
  || fail "not-ours crate did not stop as TAKEN (rc=$rc): $out"
printf 'fix-a\t200\t0.1.0\tsomeone-else\nfix-b\t404\nfix-umb\t404\n' > "$FIX/squat.txt"
out="$(HH_PUBLISH_STUB_FILE="$FIX/squat.txt" HH_PUBLISH_RECORDED_NOPUBLISH="fix-fixture" \
  bash "$SCRIPT" --root "$FIX" --check-only --resume 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 3 ] && printf '%s\n' "$out" | grep -q 'fix-a(TAKEN)' \
  || fail "a squatted V passed under --resume (rc=$rc): $out"
printf 'fix-a\t200\t\tSteveVitali\nfix-b\t404\nfix-umb\t404\n' > "$FIX/emptyvers.txt"
out="$(HH_PUBLISH_STUB_FILE="$FIX/emptyvers.txt" HH_PUBLISH_RECORDED_NOPUBLISH="fix-fixture" \
  bash "$SCRIPT" --root "$FIX" --check-only 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 0 ] && printf '%s\n' "$out" | grep -qE 'fix-a +200 +ours-update' \
  || fail "an empty versions column shifted the owners column (rc=$rc): $out"
out="$(HH_PUBLISH_STUB_FILE="$FIX/notours.txt" HH_PUBLISH_OWNERS="someone-else" \
  HH_PUBLISH_RECORDED_NOPUBLISH="fix-fixture" bash "$SCRIPT" --root "$FIX" --check-only 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 0 ] || fail "HH_PUBLISH_OWNERS did not define the recorded owner set (rc=$rc)"

# ── h) --expect-count and the User-Agent ─────────────────────────────────────
out="$(HH_PUBLISH_RECORDED_NOPUBLISH="fix-fixture" \
  bash "$SCRIPT" --root "$FIX" --check-only --no-availability-check --expect-count 4 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 2 ] && printf '%s\n' "$out" | grep -q 'expected 4' || fail "--expect-count mismatch not refused (rc=$rc): $out"
out="$(HH_PUBLISH_RECORDED_NOPUBLISH="fix-fixture" \
  bash "$SCRIPT" --root "$FIX" --check-only --no-availability-check --expect-count 3 2>&1)" && rc=0 || rc=$?
[ "$rc" -eq 0 ] || fail "--expect-count 3 refused (rc=$rc): $out"
grep -q "^UA='HarnessHarness-publish-order (.*https://github.com/SteveVitali/HarnessHarness)'" "$SCRIPT" \
  || fail "the User-Agent does not name the HarnessHarness repository"
grep -q 'MetaHarness' "$SCRIPT" && fail "publish-order.sh still names MetaHarness" || true

# ── p) the confirm-guarded --publish mode ────────────────────────────────────
W="$(mktemp -d "${TMPDIR:-/tmp}/publish-run.XXXXXX")"
trap 'rm -rf "$FIX" "$W"' EXIT
PUB="$W/repo"; mkdir -p "$PUB"
cp -R "$FIX/Cargo.toml" "$FIX/crates" "$PUB/"
printf 'target/\n' > "$PUB/.gitignore"
(cd "$PUB" && cargo generate-lockfile --offline -q && git init -q . \
  && git add -A && git -c user.name=ci -c user.email=ci@localhost commit -qm fixture \
  && git -c user.name=ci -c user.email=ci@localhost tag -a v0.1.0 -m v0.1.0)
cat > "$W/stubcargo" <<'EOF'
#!/usr/bin/env bash
# stub `cargo publish -p <name> --locked …`: outcomes per crate from $STUB_SCENARIO
name="$3"; echo "$*" >> "$STUB_CALLS"
k="$(cat "$STUB_STATE/$name" 2>/dev/null || echo 0)"; k=$((k + 1)); echo "$k" > "$STUB_STATE/$name"
seq="$(awk -F'\t' -v n="$name" '$1==n{print $2}' "$STUB_SCENARIO")"; [ -n "$seq" ] || seq=ok
o="$(printf '%s' "$seq" | cut -d, -f"$k")"; [ -n "$o" ] || o="$(printf '%s' "$seq" | awk -F, '{print $NF}')"
case "$o" in
  ok) echo "Uploading $name"; exit 0 ;;
  429) echo "error: failed to publish $name: the remote server responded with an error (status 429 Too Many Requests): You have published too many new crates"; exit 101 ;;
  429hint) echo "error: failed to publish $name: the remote server responded with an error (status 429 Too Many Requests): Please try again after $STUB_HINT or email help@crates.io"; exit 101 ;;
  5xx) echo "error: failed to publish $name: the remote server responded with an error (status 503 Service Unavailable)"; exit 101 ;;
  5xx-landed) sed "s/^$name	200	[^	]*/$name	200	0.1.0/" "$STUB_FILE" > "$STUB_FILE.n" && mv "$STUB_FILE.n" "$STUB_FILE"
     echo "error: failed to publish $name: the remote server responded with an error (status 502 Bad Gateway)"; exit 101 ;;
  compile429) echo "error[E0308]: mismatched types --> src/lib.rs:429:5"; exit 101 ;;
  *) echo "error: failed to verify package tarball"; exit 101 ;;
esac
EOF
printf '#!/usr/bin/env bash\necho "$*" >> "$SLEEP_LOG"\n' > "$W/stubsleep"
chmod +x "$W/stubcargo" "$W/stubsleep"
verb='confirm REL-4'; vsha="$(printf '%s' "$verb" | { sha256sum 2>/dev/null || shasum -a 256; } | cut -d' ' -f1)"
cat > "$W/readout.md" <<EOF
# HUMAN-L9 readout — fixture
Status: PARTIAL
## Acts (frozen at readout commit)
## Confirmations   <!-- append-only; one entry per act id -->
- act REL-4 · Operator: Fixture Operator · UTC: 2026-12-01T10:00:00Z · Channel: fixture session · Verbatim: "$verb" · verbatim_sha256: $vsha
## Execution log   <!-- append-only -->
EOF
printf 'fix-a\t200\t0.1.0\tSteveVitali\nfix-b\t200\t0.0.9\tSteveVitali\nfix-umb\t404\n' > "$W/stub.base"
cp "$W/stub.base" "$W/stub.txt"
run_pub() { # run_pub [extra args…] — scenario in $W/scenario; stub answers reset
  rm -rf "$W/state"; mkdir -p "$W/state"; : > "$W/calls"; : > "$W/sleeps"; rm -f "$W/pub.log"
  cp "$W/stub.base" "$W/stub.txt"
  STUB_SCENARIO="$W/scenario" STUB_STATE="$W/state" STUB_CALLS="$W/calls" SLEEP_LOG="$W/sleeps" \
  HH_PUBLISH_CARGO="$W/stubcargo" HH_PUBLISH_SLEEP="$W/stubsleep" HH_PUBLISH_STUB_FILE="$W/stub.txt" \
  STUB_FILE="$W/stub.txt" STUB_HINT="${STUB_HINT:-}" HH_PUBLISH_SELFTEST="${SELFTEST-1}" \
  HH_PUBLISH_RECORDED_NOPUBLISH="fix-fixture" \
    bash "$SCRIPT" --root "$PUB" --publish --from-tag v0.1.0 --confirm "$W/readout.md" \
      --act REL-4 --log "$W/pub.log" "$@" 2>&1
}
# p1 happy
: > "$W/scenario"
out="$(run_pub)" && rc=0 || rc=$?
[ "$rc" -eq 0 ] || fail "p1 publish exited $rc: $out"
grep -qE 'fix-a +skip\(already-at-0\.1\.0\)' "$W/pub.log" || fail "p1 fix-a not skipped: $(cat "$W/pub.log")"
[ "$(awk '{print $2 ":" $3}' "$W/pub.log" | tr '\n' ' ')" = "fix-a:skip(already-at-0.1.0) fix-b:published fix-umb:published " ] \
  || fail "p1 order/outcomes wrong: $(cat "$W/pub.log")"
grep -qE '^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9:]{8}Z  ' "$W/pub.log" || fail "p1 log lines not dated"
grep -q -- '--allow-dirty' "$W/calls" && fail "p1 cargo got --allow-dirty" || true
grep -qx 'publish -p fix-b --locked' "$W/calls" || fail "p1 cargo not called as publish -p <c> --locked: $(cat "$W/calls")"
# p2 429 then ok
printf 'fix-b\t429,ok\n' > "$W/scenario"
out="$(run_pub)" && rc=0 || rc=$?
[ "$rc" -eq 0 ] && grep -qx '65' "$W/sleeps" && grep -q 'retry(429; wait 65s)' "$W/pub.log" \
  || fail "p2 429 back-off wrong (rc=$rc): $out / sleeps: $(cat "$W/sleeps")"
# p2 with a dated server hint ~120 s ahead → the wait follows the hint
STUB_HINT="$(python3 -c 'import email.utils,time; print(email.utils.formatdate(time.time()+120, usegmt=True))')"
printf 'fix-b\t429hint,ok\n' > "$W/scenario"
out="$(STUB_HINT="$STUB_HINT" run_pub)" && rc=0 || rc=$?
w="$(head -1 "$W/sleeps")"
[ "$rc" -eq 0 ] && [ -n "$w" ] && [ "$w" -ge 100 ] && [ "$w" -le 130 ] \
  || fail "p2 hinted 429 wait wrong (rc=$rc, wait=$w): $out"
# p2b a 5xx whose publish landed → published(after-5xx), no retry
printf 'fix-b\t5xx-landed\n' > "$W/scenario"
out="$(run_pub)" && rc=0 || rc=$?
[ "$rc" -eq 0 ] && grep -q 'fix-b  *published(after-5xx)' "$W/pub.log" && [ ! -s "$W/sleeps" ] \
  || fail "p2b after-5xx re-read wrong (rc=$rc): $out / $(cat "$W/pub.log" 2>/dev/null)"
# p2c a crate owned by someone else stops the run, never skipped
printf 'fix-a\t200\t0.1.0\tsomeone-else\nfix-b\t404\nfix-umb\t404\n' > "$W/stub.base"
: > "$W/scenario"; out="$(run_pub)" && rc=0 || rc=$?
[ "$rc" -eq 5 ] && grep -q 'fix-a  *FAILED(TAKEN' "$W/pub.log" && [ ! -s "$W/calls" ] \
  || fail "p2c a squatted crate was not refused (rc=$rc): $out"
printf 'fix-a\t200\t0.1.0\tSteveVitali\nfix-b\t200\t0.0.9\tSteveVitali\nfix-umb\t404\n' > "$W/stub.base"
# p2d a compile error that mentions 429 is not a rate limit
printf 'fix-b\tcompile429\n' > "$W/scenario"
out="$(run_pub)" && rc=0 || rc=$?
[ "$rc" -eq 5 ] && [ ! -s "$W/sleeps" ] || fail "p2d a :429: compile error was retried as a rate limit (rc=$rc)"
# p3 5xx four times → exit 5, back-offs 10/30/90, no dependent attempted
printf 'fix-b\t5xx,5xx,5xx,5xx\n' > "$W/scenario"
out="$(run_pub)" && rc=0 || rc=$?
[ "$rc" -eq 5 ] || fail "p3 5xx exhaustion did not exit 5 (rc=$rc): $out"
[ "$(tr '\n' ' ' < "$W/sleeps")" = "10 30 90 " ] || fail "p3 back-offs wrong: $(cat "$W/sleeps")"
grep -q 'fix-umb' "$W/calls" && fail "p3 a dependent was attempted after a failure" || true
# p10 another failure → exit 5 at once
printf 'fix-b\tverify\n' > "$W/scenario"
out="$(run_pub)" && rc=0 || rc=$?
[ "$rc" -eq 5 ] && [ ! -s "$W/sleeps" ] || fail "p10 other failure not an immediate exit 5 (rc=$rc)"
# R8.24a (ADR-0483): --publish leaves nothing in a private TMPDIR on an
# exit-5 path (p10) and on the success path (p1), observed from outside
. "$ROOT/scripts/ci/lib-temp-hygiene.sh"; TH_BASE="$W"
temp_hygiene_observe p10-tmp run_pub >/dev/null 2>&1
[ "$TH_RC" -eq 5 ] && [ -z "$TH_LEFT" ] || fail "p10 left temp files (rc=$TH_RC): $TH_LEFT"
: > "$W/scenario"
temp_hygiene_observe p1-tmp run_pub >/dev/null 2>&1
[ "$TH_RC" -eq 0 ] && [ -z "$TH_LEFT" ] || fail "p1 left temp files (rc=$TH_RC): $TH_LEFT"
refused() { # refused <label> <rc> <out> <token>
  if [ "$2" -ne 4 ]; then fail "$1: expected exit 4, rc=$2: $3"
  elif ! printf '%s\n' "$3" | grep -qF -- "$4"; then fail "$1: refused without '$4': $3"
  elif [ -s "$W/calls" ]; then fail "$1: cargo was called despite the refusal"
  fi
}
# p4 dirty worktree
echo dirt > "$PUB/untracked.txt"; out="$(run_pub)" && rc=0 || rc=$?
refused p4-dirty "$rc" "$out" "not clean"; rm -f "$PUB/untracked.txt"
# p5 HEAD is not the tag's commit
(cd "$PUB" && git -c user.name=ci -c user.email=ci@localhost commit -q --allow-empty -m later)
out="$(run_pub)" && rc=0 || rc=$?
refused p5-head "$rc" "$out" "is not the tag's peeled commit"
(cd "$PUB" && git reset -q --hard v0.1.0)
# p6 tag ≠ v<workspace version>
(cd "$PUB" && git -c user.name=ci -c user.email=ci@localhost tag -a v0.2.0 -m v0.2.0)
out="$(STUB_SCENARIO="$W/scenario" STUB_STATE="$W/state" STUB_CALLS="$W/calls" HH_PUBLISH_CARGO="$W/stubcargo" \
  HH_PUBLISH_STUB_FILE="$W/stub.txt" HH_PUBLISH_RECORDED_NOPUBLISH="fix-fixture" HH_PUBLISH_SELFTEST=1 \
  bash "$SCRIPT" --root "$PUB" --publish --from-tag v0.2.0 --confirm "$W/readout.md" --act REL-4 --log "$W/pub.log" 2>&1)" && rc=0 || rc=$?
refused p6-tagver "$rc" "$out" "!= v<workspace version>"
# p7 no entry for the act
out="$(STUB_SCENARIO="$W/scenario" STUB_STATE="$W/state" STUB_CALLS="$W/calls" HH_PUBLISH_CARGO="$W/stubcargo" \
  HH_PUBLISH_STUB_FILE="$W/stub.txt" HH_PUBLISH_RECORDED_NOPUBLISH="fix-fixture" HH_PUBLISH_SELFTEST=1 \
  bash "$SCRIPT" --root "$PUB" --publish --from-tag v0.1.0 --confirm "$W/readout.md" --act REL-9 --log "$W/pub.log" 2>&1)" && rc=0 || rc=$?
refused p7-noentry "$rc" "$out" "no signed confirmation entry for act REL-9"
# p8 forged/placeholder entries
sed "s/verbatim_sha256: $vsha/verbatim_sha256: $(printf '0%.0s' $(seq 1 64))/" "$W/readout.md" > "$W/forged.md"
cp "$W/readout.md" "$W/readout.ok"; cp "$W/forged.md" "$W/readout.md"
out="$(run_pub)" && rc=0 || rc=$?
refused p8-forged "$rc" "$out" "no signed confirmation entry"
sed 's/Operator: Fixture Operator/Operator: <name>/' "$W/readout.ok" > "$W/readout.md"
out="$(run_pub)" && rc=0 || rc=$?
refused p8-placeholder "$rc" "$out" "no signed confirmation entry"
cp "$W/readout.ok" "$W/readout.md"
# p9 --allow-dirty is never used
out="$(HH_PUBLISH_EXTRA_ARGS="--allow-dirty" run_pub)" && rc=0 || rc=$?
refused p9-allowdirty "$rc" "$out" "--allow-dirty is never used"
# p11 a seam without HH_PUBLISH_SELFTEST=1 is refused (a real publish never reads a stub)
out="$(SELFTEST= run_pub)" && rc=0 || rc=$?
refused p11-seam "$rc" "$out" "a self-test seam"
# p12 a branch named like the tag is not the tag
(cd "$PUB" && git tag -d v0.1.0 -q 2>/dev/null || git tag -d v0.1.0 >/dev/null; git branch -q v0.1.0)
out="$(run_pub)" && rc=0 || rc=$?
refused p12-branch-not-tag "$rc" "$out" "tag v0.1.0 not found"

if [ "$FAIL" -eq 0 ]; then say "ok — stubbed collision/drift/order paths, phase-3 verdicts and the confirm-guarded publish all behave"; fi
exit "$FAIL"
