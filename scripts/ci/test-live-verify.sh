#!/usr/bin/env bash
# test-live-verify.sh — hermetic self-test for scripts/live-verify.sh
# (R4.5a / ADR-0363). No real secrets, no network calls that need a
# service: fake env files, temp dirs, temp git repos. Legs that need a
# tool absent on the runner report skipped(<tool>-absent) honestly —
# never a fabricated pass.
set -u
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
LV="$ROOT/scripts/live-verify.sh"
CK="$ROOT/scripts/check-live-evidence.sh"
SCANBIN="$ROOT/target/debug/hh-secret-scan"

fails=0
say() { echo "test-live-verify: $*"; }
bad() { echo "test-live-verify: FAIL — $*" >&2; fails=$((fails + 1)); }
skip() { echo "test-live-verify: skipped($1)"; }
check() { # $1 desc, $2 expected exit, then command…
  local desc="$1" want="$2"; shift 2
  "$@" >/dev/null 2>&1; local got=$?
  [ "$got" = "$want" ] || bad "$desc — exit $got, want $want"
}

T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
mkdir -p "$T/live" "$T/live2"
cp "$ROOT/docs/build/reports/live/pricing.json" "$T/live/pricing.json"
# a 36-char token body — over gitleaks' entropy floor but unmistakably fake;
# built by concatenation so no credential-shaped literal is ever committed
# (the very gate under test would — correctly — refuse this file otherwise)
FAKE_SECRET="ghp_T3sT""Va1uE9xK7mQ2pR8wZ4yB6nC0jF5hL1dG3sA"
cat > "$T/env" <<EOF
HH_SELFTEST_TOKEN=selftest-token-not-a-credential
HH_PLANTED_API_KEY=$FAKE_SECRET
HH_LOCAL_BASE_URL=http://127.0.0.1:9/unreachable
HH_LOCAL_MODEL=never-served-model
HH_PS_BASE_URL=http://127.0.0.1:9/unreachable
HH_PS_SLOT_TOKEN=slot-token-ref-not-a-value
HH_PP_BASE_URL=http://127.0.0.1:9/unreachable
HH_PP_SLOT_TOKENS=slot-token-refs-not-values
HH_CORPUS_BASE_URL=http://127.0.0.1:9/unreachable
HH_CORPUS_SLOT_TOKEN=slot-token-ref-not-a-value
HH_PS_STAGE_RECORD=$T/ps0-stage.json
HH_PP_EVIDENCE_DIR=$T/pp0-evidence
HH_MAIN_BASE_URL=http://127.0.0.1:9/unreachable
HH_MAIN_SCHEDULE_REF=schedule-ref-not-a-value
HH_LANE_BASE_URL=http://127.0.0.1:9/unreachable
HH_LANE_SLOT_TOKEN=slot-token-ref-not-a-value
EOF
printf 'UNRELATED=nothing\n' > "$T/empty.env"

run() { env HH_LIVE_ENV="$T/env" HH_LIVE_DIR="$T/live" "$@"; }

# ── 1. --check-names: names + yes/no only, never a value ────────────────
out=$(run bash "$LV" --check-names --all)
if ! printf '%s\n' "$out" | grep -q 'HH_SELFTEST_TOKEN provided: yes'; then
  bad "--check-names: HH_SELFTEST_TOKEN not reported provided: yes"
fi
if printf '%s\n' "$out" | grep -qF "$FAKE_SECRET"; then
  bad "--check-names output contains a planted VALUE"
fi
if printf '%s\n' "$out" | grep -vE '^[A-Z_]+ provided: (yes|no)$|^live-verify: '; then
  bad "--check-names printed a line outside the names-only contract"
fi
if ! printf '%s\n' "$out" | grep -q 'OPENAI_API_KEY provided: no'; then
  bad "--check-names --all: OPENAI_API_KEY (absent from fake env) not reported no"
fi
out=$(env HH_LIVE_ENV="$T/empty.env" HH_LIVE_DIR="$T/live" bash "$LV" --check-names local-reachability)
printf '%s\n' "$out" | grep -q 'HH_LOCAL_BASE_URL provided: no' \
  || bad "--check-names <leg> did not report the leg's names"
# admission-build (R6.22, W1/R6.32's) is registered and names-free
out=$(run bash "$LV" --check-names admission-build 2>&1)
[ $? -eq 0 ] || bad "--check-names admission-build: $out"

# ── 2. missing NAME → exit 4 ────────────────────────────────────────────
check "missing NAME refuses (exit 4)" 4 \
  env HH_LIVE_ENV="$T/empty.env" HH_LIVE_DIR="$T/live" bash "$LV" selftest

# ── 3. spend-cap refusals → exit 3 ──────────────────────────────────────
check "over-allocation refuses (exit 3)" 3 \
  run bash "$LV" selftest --budget 5
# over-cap: fake pricing (alloc 8, cap 10) + cumulative 5 + budget 6 → 11 > 10
cat > "$T/live2/pricing.json" <<'EOF'
{"schema":"hh-live-pricing/1","retrieved":"2026-10-21","source":"test","cap_usd":10,
 "allocations_usd":{"selftest":8,"reserve":2},"models":{}}
EOF
printf '{"ts":"t","ticket":"x","leg":"l","cost_usd":5,"cumulative_usd":5,"record":"r.json"}\n' \
  > "$T/live2/SPEND.jsonl"
check "over-cap refuses (exit 3)" 3 \
  env HH_LIVE_ENV="$T/env" HH_LIVE_DIR="$T/live2" bash "$LV" selftest --budget 6

# ── 4. selftest leg end-to-end; planted value never lands ───────────────
out=$(run bash "$LV" selftest --budget 0 --harness test-harness 2>&1)
[ $? -eq 0 ] || bad "selftest leg: $out"
rec=$(ls "$T/live/"*-selftest.json 2>/dev/null | head -1)
[ -n "$rec" ] || bad "selftest record not written"
if grep -rlqF "$FAKE_SECRET" "$T/live/"; then
  bad "planted secret VALUE landed in a written artifact"
fi
[ -f "$T/live/SPEND.jsonl" ] || bad "SPEND.jsonl not appended"
# the record says names + yes/no only
grep -q '"HH_SELFTEST_TOKEN": "yes"' "$rec" 2>/dev/null \
  || bad "record provided map missing HH_SELFTEST_TOKEN"
grep -qF "selftest-token-not-a-credential" "$rec" 2>/dev/null \
  && bad "record carries a provisioned VALUE"

# ── 5. leak detectors (needs hh-secret-scan) ────────────────────────────
if [ -x "$SCANBIN" ]; then
  printf 'the planted value: %s\n' "$FAKE_SECRET" > "$T/evil.txt"
  check "--sweep refuses a planted known value (exit 5)" 5 \
    run bash "$LV" --sweep "$T/evil.txt"
  printf 'clean = 1\n' > "$T/clean.txt"
  check "--sweep clean file (exit 0)" 0 \
    run bash "$LV" --sweep "$T/clean.txt"
else
  skip "hh-secret-scan-absent"
fi

# ── 6. gitleaks staged-diff gate ────────────────────────────────────────
if command -v gitleaks >/dev/null 2>&1; then
  TR="$T/repo"; mkdir -p "$TR"; cp "$ROOT/.gitleaks.toml" "$TR/"
  (cd "$TR" && git init -q . && git config user.email t@t && git config user.name t \
    && git commit -qm init --allow-empty)
  (cd "$TR" && printf 'clean = 1\n' > ok.txt && git add ok.txt)
  check "clean staged diff passes gate" 0 \
    env HH_GITLEAKS_CFG="$TR/.gitleaks.toml" bash -c "cd '$TR' && bash '$LV' --gate"
  (cd "$TR" && printf 'token = "%s"\n' "$FAKE_SECRET" > evil.txt && git add evil.txt)
  check "staged secret refuses (exit 6)" 6 \
    env HH_GITLEAKS_CFG="$TR/.gitleaks.toml" bash -c "cd '$TR' && bash '$LV' --gate"
else
  skip "gitleaks-absent"
fi

# ── 7. unreachable leg → honest skipped record (exit 2) ─────────────────
if [ -x "$SCANBIN" ] && command -v curl >/dev/null 2>&1; then
  out=$(run bash "$LV" local-reachability --budget 0 2>&1); rc=$?
  [ "$rc" -eq 2 ] || bad "unreachable leg exit $rc, want 2"
  lrec=$(ls "$T/live/"*-local-reachability.json 2>/dev/null | head -1)
  grep -q '"result": "skipped(unreachable' "$lrec" 2>/dev/null \
    || bad "unreachable leg record does not carry skipped(unreachable…)"
else
  skip "scan-bin-or-curl-absent"
fi

# ── 8. validator over the produced records ──────────────────────────────
if command -v python3 >/dev/null 2>&1; then
  check "check-live-evidence over produced records" 0 \
    env HH_LIVE_DIR="$T/live" bash "$CK"

  # ── 9. `reproof` registered (R6.17 / REQ-XH-027) — not run here ──────
  out=$(run bash "$LV" --check-names reproof 2>&1)
  rc=$?
  [ "$rc" -eq 0 ] || bad "--check-names reproof: exit $rc (leg not registered)"
  # A packet claiming live-executed with no hh-live-evidence/1 record
  # refuses; recorded_execution passes (REQ-XB-126).
  cat > "$T/live/2026-11-07-reproof-packet.json" <<'EOF'
{"schema":"hh-reproof-packet/1","label":"Oracle execution-surface re-proof (internal, recorded execution, `parity: none`)","parity":"none","evidence_label":"recorded_execution"}
EOF
  check "reproof packet recorded_execution validates" 0 \
    env HH_LIVE_DIR="$T/live" bash "$CK"
  cat > "$T/live/2026-11-07-reproof-packet.json" <<'EOF'
{"schema":"hh-reproof-packet/1","label":"Oracle execution-surface re-proof (internal, recorded execution, `parity: none`)","parity":"none","evidence_label":"live-executed"}
EOF
  check "reproof packet live-executed without record refuses" 1 \
    env HH_LIVE_DIR="$T/live" bash "$CK"
else
  skip "python3-absent"
fi

# ── 10. R6.26/R6.29 legs (ps0/pp0/corpus/w4-lane-probe/w4-main;
# REQ-XH-027 contribution) ──
# Registered: --check-names accepts each; no pricing.json allocation is
# written for the window tickets, so any non-zero --budget exits 3
# (SPEND CAP) before any call; a missing required NAME exits 4.
for leg in ps0 pp0 corpus w4-lane-probe w4-main; do
  out=$(run bash "$LV" --check-names "$leg" 2>&1)
  rc=$?
  [ "$rc" -eq 0 ] || bad "--check-names $leg: exit $rc (leg not registered)"
done
check "ps0 over-allocation refuses (exit 3)" 3 \
  run bash "$LV" ps0 --budget 0.01
check "pp0 over-allocation refuses (exit 3)" 3 \
  run bash "$LV" pp0 --budget 0.01
check "corpus over-allocation refuses (exit 3)" 3 \
  run bash "$LV" corpus --budget 0.01
check "w4-lane-probe over-allocation refuses (exit 3)" 3 \
  run bash "$LV" w4-lane-probe --budget 0.01
check "w4-main over-allocation refuses (exit 3)" 3 \
  run bash "$LV" w4-main --budget 0.01
check "ps0 missing NAME refuses (exit 4)" 4 \
  env HH_LIVE_ENV="$T/empty.env" HH_LIVE_DIR="$T/live" bash "$LV" ps0 --budget 0
check "w4-lane-probe missing NAME refuses (exit 4)" 4 \
  env HH_LIVE_ENV="$T/empty.env" HH_LIVE_DIR="$T/live" bash "$LV" w4-lane-probe --budget 0
check "w4-main missing NAME refuses (exit 4)" 4 \
  env HH_LIVE_ENV="$T/empty.env" HH_LIVE_DIR="$T/live" bash "$LV" w4-main --budget 0

# ── 11. temp hygiene of the live and manual scripts (R9.5, DF-R8.24a-1) ─
# Each runs under the one leftover check (lib-temp-hygiene.sh) with a
# private empty TMPDIR, through fakes only: no provider, no network, no
# token (the names below are dummies), no cargo. One leg per script; each
# fails with its fix reverted.
. "$ROOT/scripts/ci/lib-temp-hygiene.sh"
H="$T/hyg"; mkdir -p "$H/bin" "$H/live"
cp "$ROOT/docs/build/reports/live/pricing.json" "$H/live/pricing.json"
cat > "$H/scan" <<'SH'
#!/usr/bin/env bash
# a stand-in hh-secret-scan: `redact` copies stdin, `scan` finds nothing
[ "$1" = redact ] && cat; exit 0
SH
printf '#!/usr/bin/env bash\necho carried-driver-ran\n' > "$H/driver"
chmod +x "$H/scan" "$H/driver"
TH_BASE="$H" temp_hygiene_observe live-verify-carried env HH_LIVE_ENV="$T/empty.env" \
  HH_LIVE_DIR="$H/live" HH_SECRET_SCAN="$H/scan" HH_CARRIED_DRIVER="$H/driver" \
  bash "$LV" carried-artifacts --budget 0 >/dev/null 2>&1
if [ "$TH_RC" -ne 0 ] || [ -n "$TH_LEFT" ]; then
  bad "live-verify carried-artifacts (fake driver): rc=$TH_RC, left: ${TH_LEFT:-nothing}"
else say "ok  live-verify's leg transcript stays under its run directory"; fi

# egress-conformance/run.sh against a stand-in checkout: fake docker and
# hh_w1, a scratch subject tree and freeze; the default --out lands in
# the checkout's target/, the build context in the private TMPDIR.
E="$H/egress"; mkdir -p "$E/scripts" "$E/subject/crates" "$E/bin"
cp -R "$ROOT/scripts/egress-conformance" "$E/scripts/"
: > "$E/subject/Cargo.toml"; : > "$E/subject/Cargo.lock"; : > "$E/subject/rust-toolchain.toml"
printf '{"epoch": 1, "digest": "fixture-digest"}\n' > "$E/freeze.json"
cat > "$E/w1" <<'SH'
#!/usr/bin/env bash
while [ $# -gt 0 ]; do [ "$1" = --out ] && { echo '{}' > "$2"; }; shift; done
SH
# the fake docker notes its arguments: the build context must be under the
# private TMPDIR (a global /tmp scan would trip on older runs' leftovers)
printf '#!/usr/bin/env bash\nprintf "%%s\\n" "$*" >> "%s"\nexit 0\n' "$E/docker-args" > "$E/bin/docker"
chmod +x "$E/w1" "$E/bin/docker"
TH_BASE="$H" temp_hygiene_observe egress-run env PATH="$E/bin:$PATH" HH_W1="$E/w1" \
  bash "$E/scripts/egress-conformance/run.sh" --subject "$E/subject" \
  --freeze "$E/freeze.json" >/dev/null 2>&1
if [ "$TH_RC" -ne 0 ] || [ -n "$TH_LEFT" ] || ! ls -d "$E"/target/egress-conformance/out.* >/dev/null 2>&1 \
    || ! grep -q "^build .*$H/hh-temp-hygiene\.[^/ ]*/egress-conformance-ctx\." "$E/docker-args"; then
  bad "egress-conformance run.sh (fake docker): rc=$TH_RC, left: ${TH_LEFT:-nothing}"
else say "ok  egress-conformance run.sh keeps its context in TMPDIR and removes it"; fi
# live-verify's egress leg passes --keep: the kept context must land under
# its run directory (removed at exit), not in the caller's TMPDIR
TH_BASE="$H" temp_hygiene_observe live-verify-egress env PATH="$E/bin:$PATH" HH_W1="$E/w1" \
  HH_EGRESS_SUBJECT_REF="$E/subject" HH_LIVE_ENV="$T/empty.env" HH_LIVE_DIR="$H/live" \
  HH_SECRET_SCAN="$H/scan" bash "$LV" egress-real-clients --budget 0 >/dev/null 2>&1
if [ "$TH_RC" -ne 0 ] || [ -n "$TH_LEFT" ]; then
  bad "live-verify egress-real-clients (fake docker, --keep): rc=$TH_RC, left: ${TH_LEFT:-nothing}"
else say "ok  live-verify's egress leg keeps run.sh's context under its run directory"; fi

# live-github.sh: the skip path (no cloudflared) and the full path over a
# fake cargo and cloudflared with dummy names; a GH_DIR it made is removed.
G="$H/gh-bin"; mkdir -p "$G"
# the fake cargo notes the GH_DIR it was handed, so the leg sees that
# exact directory go on any platform (macOS mktemp ignores TMPDIR)
printf '#!/usr/bin/env bash\nprintf "%%s\\n" "$HH_GH_DIR" >> "%s"\nexit 0\n' "$H/gh-dirs" > "$G/cargo"
printf '#!/usr/bin/env bash\nexit 0\n' > "$G/cloudflared"; chmod +x "$G/cargo" "$G/cloudflared"
mkdir -p "$H/gh-skip"; ln -s "$G/cargo" "$H/gh-skip/cargo"; ln -s "$(command -v python3)" "$H/gh-skip/python3"
TH_BASE="$H" temp_hygiene_observe live-github-skip env PATH="$H/gh-skip:/usr/bin:/bin" \
  bash "$ROOT/scripts/live-github.sh" >/dev/null 2>&1
gh_skip_rc=$TH_RC gh_skip_left=$TH_LEFT
TH_BASE="$H" temp_hygiene_observe live-github-fake env -u HH_GH_DIR PATH="$G:$PATH" \
  HH_GITHUB_SANDBOX_TOKEN=dummy-not-a-token HH_GITHUB_SANDBOX_REPO=dummy/none \
  HH_GITHUB_WEBHOOK_SECRET=dummy-not-a-secret bash "$ROOT/scripts/live-github.sh" >/dev/null 2>&1
gh_dirs_left=""; while IFS= read -r d; do [ -e "$d" ] && gh_dirs_left="$gh_dirs_left $d"; done < "$H/gh-dirs"
if [ "$gh_skip_rc" -ne 2 ] || [ -n "$gh_skip_left" ] || [ "$TH_RC" -ne 0 ] || [ -n "$TH_LEFT" ] \
    || [ ! -s "$H/gh-dirs" ] || [ -n "$gh_dirs_left" ]; then
  bad "live-github.sh: skip rc=$gh_skip_rc left ${gh_skip_left:-nothing}; fake rc=$TH_RC left ${TH_LEFT:-nothing}${gh_dirs_left}"
else say "ok  live-github.sh removes the GH_DIR it made (skip and full paths)"; fi

[ "$fails" -eq 0 ] || { echo "test-live-verify: $fails failure(s)" >&2; exit 1; }
echo "test-live-verify: OK"
