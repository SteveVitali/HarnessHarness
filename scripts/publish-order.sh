#!/usr/bin/env bash
# publish-order.sh — L4.5's publish-set derivation, topological ordering and
# publish dry-run (the 2026-10-20 "Libraries + installable bins" ruling as
# applied per crate by ADR-0380 (a)).
#
# Phases:
#   1. Derive the publish set from `cargo metadata --no-deps`: every workspace
#      member except the ones carrying `publish = false`. The `publish = false`
#      set must equal ADR-0380 (a)'s recorded set exactly — drift in either
#      direction fails loudly (a library never silently drops out of the set,
#      and a fixture never silently enters it).
#   2. Topological publish order over intra-workspace normal+build dependency
#      edges (dev-dependencies excluded — `cargo publish` strips path-only
#      dev-deps and they form false cycles, e.g. varhost ⇄ plugin-fixture).
#      Kahn's algorithm, name-sorted ties: deterministic. A cycle fails.
#   3. Run-time crates.io availability re-check over the final publish set,
#      ownership- and version-aware (R8.5, REQ-LD-126/022; note 54 F12): per
#      name `GET https://crates.io/api/v1/crates/<name>` (+ `/owners` when it
#      exists), ≥ 1 s apart, a User-Agent naming HarnessHarness, one dated
#      line per name with its verdict at the target version V:
#        free              404 — a new crate (counted toward crates.io's
#                          new-crate burst of 5; noted, not refused)
#        ours-update       200, V absent from versions[], owners ∩ the
#                          recorded owner set ≠ ∅
#        already-published 200, V present, owned by us — only with --resume
#        VERSION_EXISTS    200, V present, owned by us, no --resume → exit 3
#        TAKEN             200, not owned by us (V present or not)  → exit 3
#        inconclusive      any other answer                      → exit 3
#      ANY exit-3 verdict is a STOP-and-ask to the operator — never a silent
#      rename and never a quiet drop from the publish set.
#   4. `cargo publish --workspace --dry-run`: cargo packages every publishable
#      member in dependency order against the `target/package/tmp-registry`
#      overlay so in-flight siblings satisfy each other's verification.
#      (Must run on a committed tree — `cargo publish` refuses a dirty one;
#      pass --allow-dirty explicitly if you really mean a scratch check.)
#   5. --publish (R8.5, REQ-LD-127; ADR-0459): the confirm-guarded per-crate
#      publish, run by the agent only under the GATE-G44 confirmation for act
#      REL-4. Refuses (exit 4) unless: the tag is `vX.Y.Z` equal to
#      `v<workspace version>`; the worktree is clean; `HEAD` is the tag's
#      peeled commit; HH_PUBLISH_EXTRA_ARGS carries no --allow-dirty; and the
#      readout's `## Confirmations` section holds a signed entry for the act
#      (`- act <id> · Operator: … · UTC: … · Channel: … · Verbatim: "…" ·
#      verbatim_sha256: <sha256 of the verbatim words>`; note 54 F20). Then,
#      in topological order: a crate not owned by the recorded owner set stops
#      the run (exit 5); one whose versions[] already lists V is skipped
#      (resume-safe); otherwise `cargo publish -p <c> --locked`
#      (never --allow-dirty). HTTP 429 → wait the server's "try again after"
#      time, else 65 s, and retry; HTTP 5xx → re-read versions[] (a publish
#      may have landed), then retry up to 3× with back-off 10/30/90 s; any
#      other failure stops the run (exit 5) — dependents are never attempted
#      past a failure. Every crate gets a dated `ts  name  outcome` line on
#      stdout and in the log (--log; default docs/build/logs/, gitignored).
#      Phases 3–4 do not run in this mode.
#
# Usage:
#   publish-order.sh [--root DIR] [--version V] [--expect-count N]
#                    [--check-only] [--no-availability-check] [--no-dry-run]
#                    [--resume]
#   publish-order.sh --publish --from-tag vV --confirm <readout> --act <id>
#                    [--root DIR] [--expect-count N] [--log FILE]
#     --version V             phase-3 target version (default: the workspace
#                             version)
#     --expect-count N        exit 2 unless the derived publish set has N
#                             crates (0.2.0's recorded set is 50; ADR-0459)
#     --check-only            phases 1–3 only (set + order + availability)
#     --no-availability-check skip phase 3 (documented re-runs/tests only —
#                             the default path always re-checks crates.io)
#     --no-dry-run            stop after phase 3 (order + availability only)
#     --resume                a name already at V reads `already-published`
#                             (pass) instead of VERSION_EXISTS (stop)
# Env:
#   HH_PUBLISH_STUB_FILE — when set, crates.io reads come from this file
#     instead of the network: `name<TAB>http-status[<TAB>versions,csv
#     [<TAB>owners,csv]]` lines (the self-test's stubbed-answers seam; still
#     emits dated per-name lines). A 200 line without columns 3–4 has no
#     versions and no owners.
#   HH_PUBLISH_OWNERS — the recorded owner set (space-separated crates.io
#     logins; default `SteveVitali`, the owner the 0.1.0 crates carry).
#   HH_PUBLISH_RECORDED_NOPUBLISH — when set, overrides the recorded
#     ADR-0380 publish=false set (the self-test's fixture seam; never set
#     against the real workspace).
#   HH_PUBLISH_EXTRA_ARGS — extra args forwarded to `cargo publish` (e.g.
#     "--allow-dirty" for a scratch dry-run; refused in --publish mode).
#   HH_PUBLISH_CARGO / HH_PUBLISH_SLEEP — the --publish self-test's seams for
#     the `cargo` and `sleep` commands. In --publish mode any seam (these
#     two or HH_PUBLISH_STUB_FILE) is refused unless HH_PUBLISH_SELFTEST=1.
#   --confirm takes the readout in the records checkout (an absolute path is
#     clearest; a relative one is resolved against the caller's directory).
# Exit: 0 ok · 2 usage/tool/drift/count error · 3 a phase-3 STOP verdict —
# STOP-and-ask · 4 --publish precondition refused · 5 a crate publish failed.
set -euo pipefail

ROOT=""
CHECK_ONLY=0
NO_CHECK=0
NO_DRYRUN=0
RESUME=0
PUBLISH=0
VERSION=""
EXPECT=""
FROM_TAG=""
CONFIRM=""
ACT=""
LOG=""
need() { [ $# -ge 2 ] && [ -n "$2" ] || { echo "publish-order: $1 needs a value" >&2; exit 2; }; }
while [ $# -gt 0 ]; do
  case "$1" in
    --root) need "$@"; ROOT="$2"; shift 2 ;;
    --check-only) CHECK_ONLY=1; shift ;;
    --no-availability-check) NO_CHECK=1; shift ;;
    --no-dry-run) NO_DRYRUN=1; shift ;;
    --resume) RESUME=1; shift ;;
    --version) need "$@"; VERSION="$2"; shift 2 ;;
    --expect-count) need "$@"; EXPECT="$2"; shift 2 ;;
    --publish) PUBLISH=1; shift ;;
    --from-tag) need "$@"; FROM_TAG="$2"; shift 2 ;;
    --confirm) need "$@"; CONFIRM="$2"; shift 2 ;;
    --act) need "$@"; ACT="$2"; shift 2 ;;
    --log) need "$@"; LOG="$2"; shift 2 ;;
    -h|--help) sed -n '2,92p' "$0"; exit 0 ;;
    *) echo "publish-order: unknown arg $1" >&2; exit 2 ;;
  esac
done
if [ "$PUBLISH" -eq 1 ] && { [ -z "$FROM_TAG" ] || [ -z "$CONFIRM" ] || [ -z "$ACT" ]; }; then
  echo "publish-order: --publish needs --from-tag vV --confirm <readout> --act <id>" >&2; exit 2
fi
UA='HarnessHarness-publish-order (scripted crates.io reads; https://github.com/SteveVitali/HarnessHarness)'
OWNERS="${HH_PUBLISH_OWNERS:-SteveVitali}"
if [ -z "$ROOT" ]; then
  ROOT="$(git rev-parse --show-toplevel 2>/dev/null || true)"
fi
[ -n "$ROOT" ] || { echo "publish-order: no --root and not inside a git work tree" >&2; exit 2; }
# --confirm names the readout in the records checkout (it gains the REL-4
# entry after the tag), so resolve it before moving into the tag worktree.
case "$CONFIRM" in ""|/*) ;; *) CONFIRM="$PWD/$CONFIRM" ;; esac
cd "$ROOT"
command -v cargo   >/dev/null || { echo "publish-order: cargo absent" >&2; exit 2; }
command -v python3 >/dev/null || { echo "publish-order: python3 absent" >&2; exit 2; }
command -v curl    >/dev/null || { echo "publish-order: curl absent" >&2; exit 2; }

# ── Phase 1+2: derive the publish set and the topological order ───────────────
META_FILE="$(mktemp "${TMPDIR:-/tmp}/hh-publish-meta.XXXXXX")"
DERIVE_FILE="$(mktemp "${TMPDIR:-/tmp}/hh-publish-derive.XXXXXX")"
trap 'rm -f "$META_FILE" "$DERIVE_FILE" "$DERIVE_FILE.order"' EXIT
cargo metadata --no-deps --format-version 1 --manifest-path "$ROOT/Cargo.toml" --offline >"$META_FILE" 2>/dev/null \
  || cargo metadata --no-deps --format-version 1 --manifest-path "$ROOT/Cargo.toml" >"$META_FILE" 2>/dev/null \
  || { echo "publish-order: cargo metadata failed" >&2; exit 2; }
python3 - "$META_FILE" > "$DERIVE_FILE" <<'PY'
import json, sys

# ADR-0380 (a)'s recorded publish=false set — fixtures, packaged plugin
# variants, test-support. The metadata publish flags must match exactly.
# HH_PUBLISH_RECORDED_NOPUBLISH is the self-test's fixture seam.
import os
_recorded = os.environ.get("HH_PUBLISH_RECORDED_NOPUBLISH")
RECORDED_NOPUBLISH = (set(_recorded.split()) if _recorded else {
    "hharness-plugin-fixture",
    "hharness-tracker-fixture",
    "hharness-compact-evict-oldest",
    "hharness-memory-store",
    "hharness-github-issues",
})

m = json.load(open(sys.argv[1]))
ws = set(m["workspace_members"])
pkgs = [p for p in m["packages"] if p["id"] in ws]
names = {p["name"] for p in pkgs}
nopub = {p["name"] for p in pkgs if p.get("publish") in ([], False)}
pub = names - nopub

drift = []
for n in sorted(nopub - RECORDED_NOPUBLISH):
    drift.append(f"{n} carries publish = false but is not in ADR-0380 (a)'s recorded set")
for n in sorted(RECORDED_NOPUBLISH - nopub):
    drift.append(f"{n} is recorded publish = false by ADR-0380 (a) but the flag is absent")
if drift:
    print("publish-order: FAIL — publish-set drift vs ADR-0380 (a):", file=sys.stderr)
    for d in drift:
        print("  " + d, file=sys.stderr)
    sys.exit(2)

# Topological order over intra-workspace normal+build edges only — dev-deps
# are stripped at package time and would create false cycles.
edges = {}  # dep -> {dependents}; indeg via normal/build deps within pub set
indeg = {n: 0 for n in pub}
adj = {n: set() for n in pub}
for p in pkgs:
    if p["name"] not in pub:
        continue
    for d in p["dependencies"]:
        tgt = d.get("name")
        if d.get("kind") == "dev" or tgt not in pub or not d.get("path"):
            continue
        if p["name"] not in adj[tgt]:
            adj[tgt].add(p["name"])
            indeg[p["name"]] += 1
import heapq
ready = sorted(n for n in pub if indeg[n] == 0)
order = []
heap = list(ready); heapq.heapify(heap)
while heap:
    n = heapq.heappop(heap)
    order.append(n)
    for dep in sorted(adj[n]):
        indeg[dep] -= 1
        if indeg[dep] == 0:
            heapq.heappush(heap, dep)
if len(order) != len(pub):
    cyc = sorted(n for n in pub if n not in order)
    print("publish-order: FAIL — dependency cycle among publishable crates: "
          + ", ".join(cyc), file=sys.stderr)
    sys.exit(2)
vers = sorted({p["version"] for p in pkgs if p["name"] in pub})
print(json.dumps({"publish": order, "nopublish": sorted(nopub),
                  "version": vers[0] if len(vers) == 1 else None}))
PY
[ -s "$DERIVE_FILE" ] || { echo "publish-order: derivation produced nothing" >&2; exit 2; }

N_PUB="$(python3 -c 'import json,sys; print(len(json.load(open(sys.argv[1]))["publish"]))' "$DERIVE_FILE")"
N_NOPUB="$(python3 -c 'import json,sys; print(len(json.load(open(sys.argv[1]))["nopublish"]))' "$DERIVE_FILE")"
echo "publish-order: $N_PUB publishable crates, $N_NOPUB publish=false (ADR-0380 (a) set)"
if [ -n "$EXPECT" ] && [ "$EXPECT" != "$N_PUB" ]; then
  echo "publish-order: FAIL — publish set has $N_PUB crates, expected $EXPECT (--expect-count)" >&2
  exit 2
fi
# The publish set's one version (cargo metadata; every publishable member
# inherits [workspace.package].version — check-publish-metadata.sh enforces it).
WS_VERSION="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["version"] or "")' "$DERIVE_FILE")"
[ -n "$VERSION" ] || VERSION="$WS_VERSION"
[ -n "$VERSION" ] || { echo "publish-order: no --version and the publish set has no single version" >&2; exit 2; }

# crates_io_read <name> → one line `status<TAB>versions,csv<TAB>owners,csv`
# (stub file or network). Network: crates.io API, ≥ 1 s between requests.
# An empty column is `-` (tab is IFS whitespace, so `read` would merge an
# empty field into the next one).
crates_io_read() {
  local name="$1" body code owners_body
  if [ -n "${HH_PUBLISH_STUB_FILE:-}" ]; then
    awk -F'\t' -v n="$name" 'function d(x){return x==""?"-":x}
      $1==n{print $2 "\t" d($3) "\t" d($4); f=1; exit} END{if(!f) print "stub-missing\t-\t-"}' "$HH_PUBLISH_STUB_FILE"
    return
  fi
  body="$(mktemp "${TMPDIR:-/tmp}/hh-publish-body.XXXXXX")"
  code="$(curl -sS -o "$body" -w '%{http_code}' -A "$UA" \
    "https://crates.io/api/v1/crates/$name" </dev/null 2>/dev/null || echo curl-error)"
  sleep 1.2
  if [ "$code" = 200 ]; then
    owners_body="$(mktemp "${TMPDIR:-/tmp}/hh-publish-owners.XXXXXX")"
    local ocode
    ocode="$(curl -sS -o "$owners_body" -w '%{http_code}' -A "$UA" \
      "https://crates.io/api/v1/crates/$name/owners" </dev/null 2>/dev/null || echo curl-error)"
    sleep 1.2
    if [ "$ocode" != 200 ]; then rm -f "$body" "$owners_body"; printf 'owners-%s\t-\t-\n' "$ocode"; return; fi
    python3 - "$body" "$owners_body" <<'PYR' || printf 'unparsable\t-\t-\n'
import json, sys
v = ",".join(x["num"] for x in json.load(open(sys.argv[1])).get("versions", []))
o = ",".join(u["login"] for u in json.load(open(sys.argv[2])).get("users", []))
print(f"200\t{v or '-'}\t{o or '-'}")
PYR
    rm -f "$owners_body"
  else
    printf '%s\t-\t-\n' "$code"
  fi
  rm -f "$body"
}
# has_version <csv> <V>
has_version() { case ",$1," in *",$2,"*) return 0 ;; *) return 1 ;; esac; }
# ours <owners-csv>: owners ∩ the recorded owner set ≠ ∅
ours() {
  local o
  for o in $OWNERS; do case ",$1," in *",$o,"*) return 0 ;; esac; done
  return 1
}
echo "publish-order: topological publish order:"
python3 -c 'import json,sys
o=json.load(open(sys.argv[1]))["publish"]
for i,n in enumerate(o,1): print(f"  {i:2}. {n}")' "$DERIVE_FILE"

# ── Phase 5: the confirm-guarded per-crate publish (--publish) ──────────────
if [ "$PUBLISH" -eq 1 ]; then
  refuse() { echo "publish-order: REFUSED — $*" >&2; exit 4; }
  case "$FROM_TAG" in v[0-9]*.[0-9]*.[0-9]*) ;; *) refuse "--from-tag '$FROM_TAG' is not vX.Y.Z" ;; esac
  TAG_V="${FROM_TAG#v}"
  [ "$TAG_V" = "$WS_VERSION" ] || refuse "tag $FROM_TAG != v<workspace version> (v$WS_VERSION)"
  VERSION="$TAG_V"
  case " ${HH_PUBLISH_EXTRA_ARGS:-} " in *" --allow-dirty "*) refuse "--allow-dirty is never used by --publish" ;; esac
  if [ -n "${HH_PUBLISH_STUB_FILE:-}${HH_PUBLISH_CARGO:-}${HH_PUBLISH_SLEEP:-}" ] && [ "${HH_PUBLISH_SELFTEST:-}" != 1 ]; then
    refuse "a self-test seam (HH_PUBLISH_STUB_FILE/CARGO/SLEEP) is set — a real publish reads crates.io and runs cargo"
  fi
  [ -z "$(git -C "$ROOT" status --porcelain 2>/dev/null)" ] || refuse "the worktree is not clean (git status --porcelain is non-empty)"
  TAG_SHA="$(git -C "$ROOT" rev-parse -q --verify "refs/tags/$FROM_TAG^{commit}" 2>/dev/null)" || refuse "tag $FROM_TAG not found (refs/tags/$FROM_TAG)"
  HEAD_SHA="$(git -C "$ROOT" rev-parse HEAD)"
  [ "$HEAD_SHA" = "$TAG_SHA" ] || refuse "HEAD $HEAD_SHA is not the tag's peeled commit $TAG_SHA"
  [ -f "$CONFIRM" ] || refuse "confirmation readout $CONFIRM not found"
  python3 - "$CONFIRM" "$ACT" <<'PYC' || refuse "no signed confirmation entry for act $ACT in $CONFIRM"
import hashlib, re, sys
text, act = open(sys.argv[1], encoding="utf-8").read(), sys.argv[2]
m = re.search(r"^## Confirmations\b[^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
if not m:
    print("publish-order: the readout has no `## Confirmations` section", file=sys.stderr); sys.exit(1)
entry = re.compile(
    r"^- act " + re.escape(act) + r" · Operator: (?P<op>[^·<>]+?) · UTC: "
    r"(?P<utc>\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(?::\d{2})?Z) · Channel: (?P<ch>[^·<>]+?) · "
    r'Verbatim: "(?P<v>[^"]+)" · verbatim_sha256: (?P<h>[0-9a-f]{64})\s*$', re.M)
for e in entry.finditer(m.group(1)):
    if hashlib.sha256(e.group("v").encode()).hexdigest() == e.group("h"):
        print(f"publish-order: confirmation for act {act}: {e.group('op').strip()} at {e.group('utc')}")
        sys.exit(0)
    print(f"publish-order: act {act} entry's verbatim_sha256 does not match its words", file=sys.stderr)
sys.exit(1)
PYC
  STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
  [ -n "$LOG" ] || { mkdir -p "$ROOT/docs/build/logs"; LOG="$ROOT/docs/build/logs/publish-v$VERSION-$STAMP.log"; }
  CARGO="${HH_PUBLISH_CARGO:-cargo}"
  SLEEP="${HH_PUBLISH_SLEEP:-sleep}"
  logl() { local l; l="$(printf '%s  %-38s  %s' "$(date -u +%FT%TZ)" "$1" "$2")"; echo "$l"; echo "$l" >> "$LOG"; }
  echo "publish-order: --publish v$VERSION from $FROM_TAG ($TAG_SHA) under act $ACT; log $LOG"
  python3 -c 'import json,sys
print("\n".join(json.load(open(sys.argv[1]))["publish"]))' "$DERIVE_FILE" > "$DERIVE_FILE.order"
  DONE=0
  while IFS= read -r name; do
    [ -n "$name" ] || continue
    IFS=$'\t' read -r code vers owners <<<"$(crates_io_read "$name")"
    if [ "$code" = 200 ] && ! ours "$owners"; then
      logl "$name" "FAILED(TAKEN: owners $owners not in the recorded set)"; exit 5
    fi
    if [ "$code" = 200 ] && has_version "$vers" "$VERSION"; then
      logl "$name" "skip(already-at-$VERSION)"; DONE=$((DONE + 1)); continue
    fi
    n429=0; n5xx=0
    while :; do
      # shellcheck disable=SC2086
      out="$("$CARGO" publish -p "$name" --locked ${HH_PUBLISH_EXTRA_ARGS:-} </dev/null 2>&1)" && rc=0 || rc=$?
      if [ "$rc" -eq 0 ]; then logl "$name" "published"; DONE=$((DONE + 1)); break; fi
      if printf '%s' "$out" | grep -qE 'status 429|429 Too Many Requests'; then
        n429=$((n429 + 1))
        [ "$n429" -le 120 ] || { logl "$name" "FAILED(429 x$n429)"; exit 5; }
        wait_s="$(printf '%s' "$out" | python3 -c '
import re, sys, email.utils, time
m = re.search(r"try again after ([^\n]+?(?:GMT|UTC))", sys.stdin.read())
t = email.utils.parsedate_to_datetime(m.group(1)).timestamp() if m else None
print(max(1, int(t - time.time()) + 5) if t else 65)' 2>/dev/null || echo 65)"
        logl "$name" "retry(429; wait ${wait_s}s)"; "$SLEEP" "$wait_s"; continue
      fi
      if printf '%s' "$out" | grep -qE 'status 5[0-9][0-9]|HTTP 5[0-9][0-9]'; then
        IFS=$'\t' read -r code vers owners <<<"$(crates_io_read "$name")"
        if [ "$code" = 200 ] && has_version "$vers" "$VERSION" && ours "$owners"; then
          logl "$name" "published(after-5xx)"; DONE=$((DONE + 1)); break
        fi
        n5xx=$((n5xx + 1))
        [ "$n5xx" -le 3 ] || { logl "$name" "FAILED(5xx x3)"; exit 5; }
        set -- 10 30 90; wait_s="${!n5xx}"
        logl "$name" "retry(5xx #$n5xx; wait ${wait_s}s)"; "$SLEEP" "$wait_s"; continue
      fi
      logl "$name" "FAILED(rc=$rc: $(printf '%s' "$out" | tail -1 | cut -c1-160))"
      exit 5
    done
  done < "$DERIVE_FILE.order"
  rm -f "$DERIVE_FILE.order"
  [ "$DONE" -eq "$N_PUB" ] || { echo "publish-order: FAIL — $DONE of $N_PUB crates accounted for" >&2; exit 5; }
  echo "publish-order: --publish complete — $N_PUB crates at v$VERSION (log $LOG)"
  exit 0
fi

# ── Phase 3: run-time crates.io availability re-check ─────────────────────────
if [ "$NO_CHECK" -eq 0 ]; then
  TOTAL="$N_PUB"
  echo "publish-order: crates.io availability re-check at v$VERSION — $TOTAL names ($(date -u +%FT%TZ))"
  FAIL=""
  NFREE=0; NOURS=0; NALREADY=0
  i=0
  # Iterate via a tempfile — a `while` in a pipe subshell cannot set FAIL.
  NAMES_FILE="$(mktemp "${TMPDIR:-/tmp}/hh-publish-names.XXXXXX")"
  trap 'rm -f "$META_FILE" "$DERIVE_FILE" "$NAMES_FILE"' EXIT
  python3 -c 'import json,sys
print("\n".join(sorted(json.load(open(sys.argv[1]))["publish"])))' "$DERIVE_FILE" > "$NAMES_FILE"
  while IFS= read -r name; do
    [ -n "$name" ] || continue
    i=$((i + 1))
    ts="$(date -u +%FT%TZ)"
    IFS=$'\t' read -r code vers owners <<<"$(crates_io_read "$name")"
    case "$code" in
      404) verdict=free; NFREE=$((NFREE + 1)) ;;
      200)
        if ! ours "$owners"; then verdict=TAKEN; FAIL="$FAIL $name(TAKEN)"
        elif has_version "$vers" "$VERSION"; then
          if [ "$RESUME" -eq 1 ]; then verdict=already-published; NALREADY=$((NALREADY + 1))
          else verdict=VERSION_EXISTS; FAIL="$FAIL $name(VERSION_EXISTS)"; fi
        else verdict=ours-update; NOURS=$((NOURS + 1)); fi ;;
      *)   verdict=inconclusive; FAIL="$FAIL $name($code)" ;;
    esac
    printf '%s  %-38s  %-12s  %s\n' "$ts" "$name" "$code" "$verdict"
  done < "$NAMES_FILE"
  echo "publish-order: verdicts at v$VERSION — $NOURS ours-update, $NFREE free, $NALREADY already-published"
  [ "$NFREE" -le 5 ] || echo "publish-order: note — $NFREE new crates exceed crates.io's new-crate burst of 5; expect 429 pacing at publish"
  if [ -n "$FAIL" ]; then
    {
      echo "publish-order: STOP — crates.io verdicts that stop the release:$FAIL"
      echo "  TAKEN / VERSION_EXISTS / inconclusive are a STOP-and-ask to the operator:"
      echo "  never a silent rename, never a quiet drop from the publish set."
      echo "  (VERSION_EXISTS passes as already-published only under --resume.)"
    } >&2
    exit 3
  fi
  echo "publish-order: all $TOTAL publish-set names publishable at v$VERSION (owners: $OWNERS)."
fi
[ "$CHECK_ONLY" -eq 1 ] && exit 0
[ "$NO_DRYRUN" -eq 1 ] && exit 0

# ── Phase 4: the publish dry-run over the whole ordered set ───────────────────
echo "publish-order: cargo publish --workspace --dry-run over the $N_PUB-crate set"
# shellcheck disable=SC2086
cargo publish --workspace --dry-run ${HH_PUBLISH_EXTRA_ARGS:-}
echo "publish-order: dry-run green — the $N_PUB-crate publish set packages in order."
