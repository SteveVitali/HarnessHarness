#!/usr/bin/env bash
# check-removability.sh — the CC6 removability gate for the helper boundary
# (S2.1; R-2.5.5¹; ticket 032's "removability(0…3)" row).
#
# Tiers map to cargo features: `tier-c1` is the only tiered feature at S2.1
# (durable executor-side dedup + preserve_until). removability(0) = the
# workspace with tier-c1 absent still builds, refuses the C1 halves honestly
# (`unsupported`, never silent degrade), and passes the tier-0 acceptance
# surface unchanged. Tiers 1–3 have no feature surface yet — the check is
# the honest gate: each absent tier is rebuilt+refusal-verified the moment
# its feature lands.
#
# --edges-only (R8.31d; ADR-0494) runs only the metadata legs and the S6.4
# schema read — no cargo build or test — so the edge legs can run in CI and
# in the self-test (scripts/ci/test-check-removability.sh). With
# HH_REMOVABILITY_METADATA=<file> every metadata leg reads that
# `cargo metadata --format-version 1 --no-deps` JSON instead of running cargo
# (the HH_RUNNER_TREE_FILE precedent). Without the flag every leg runs.
set -euo pipefail
cd "$(dirname "$0")/.."

EDGES_ONLY=0
for arg in "$@"; do
  case "$arg" in
    --edges-only) EDGES_ONLY=1 ;;
    *) echo "usage: check-removability.sh [--edges-only]" >&2; exit 2 ;;
  esac
done

# metadata — the workspace's `cargo metadata --no-deps` JSON on stdout (or
# the seeded file); every metadata leg reads it on stdin.
metadata() {
  if [ -n "${HH_REMOVABILITY_METADATA:-}" ]; then
    cat "$HH_REMOVABILITY_METADATA"
  else
    cargo metadata --format-version 1 --no-deps
  fi
}

# The facade carve-out (REQ-XC-101 for the hosting leg; operator ruling
# 2026-12-14T17:52:44Z "Carve-out in an insert row" for all seven consumer
# legs; ADR-0380, ADR-0494). The published facade `hharness` re-exports the
# publish set, so it names each guarded crate below as a normal dependency.
# A consumer leg skips an edge only if it is listed here, its source is the
# package `hharness` whose manifest is FACADE_MANIFEST under the metadata's
# workspace_root, and it is a normal dependency; an entry marked (optional)
# is admitted only while the edge stays optional (tier-c4). A listed edge
# the metadata no longer shows fails ("stale carve-out entry"). The facade
# is not exempt from anything else; BL-49's EXT_EXCEPTIONS is separate.
export FACADE_MANIFEST="crates/hharness/Cargo.toml"
export FACADE_EDGES="hharness -> hharness-hosting;hharness -> hharness-orchestrator;hharness -> hharness-subagent;hharness -> hharness-fleet (optional);hharness -> hharness-fleet-adapter;hharness -> hharness-evolution (optional);hharness -> hharness-debt (optional);hharness -> hharness-mcp-lab;hharness -> hharness-acp;hharness -> hharness-cli"
FACADE_PY="
import os
def is_facade(meta, pkg):
    return pkg['name'] == 'hharness' and pkg['manifest_path'] == meta['workspace_root'] + '/' + os.environ['FACADE_MANIFEST']
def carve_entries():
    out = {}
    for e in os.environ['FACADE_EDGES'].split(';'):
        src, dst = e.strip().split(' -> ')
        assert src == 'hharness', e
        out[dst.split()[0]] = dst.endswith('(optional)')
    return out
def carved(meta, pkg, d):
    want = carve_entries().get(d['name'])
    if want is None or not is_facade(meta, pkg) or d.get('kind') not in (None, 'normal'):
        return False
    return bool(d.get('optional')) if want else True
"

# Saturated-spawn detection (AGENTS.md gotcha 10): on a loaded host the
# `syspolicyd` first-exec assessment can stall a fresh `hh-helper` for
# minutes, so a helper leg fails on the spawn/connect bound — the captured
# output then carries `helper socket never appeared` (spawn deadline,
# `HH_HELPER_SPAWN_DEADLINE_MS`, default 10 s) or `helper connect:` (connect
# deadline, `HH_HELPER_CONNECT_DEADLINE_MS`, default 5 s). That is an
# environment condition, not a removability defect: say so and print the
# override recipe. The defaults stay the contract's — detection only.
saturated_spawn_recipe() {
  cat >&2 <<'RECIPE'
check-removability: a helper leg timed out on the spawn/connect bound —
the saturated-spawn class (AGENTS.md gotcha 10): on a loaded host the
`syspolicyd` first-exec assessment can stall `hh-helper` past the
contract's 10 s spawn / 5 s connect bounds. Rerun with the overrides
raised before calling it a real failure:

    HH_HELPER_SPAWN_DEADLINE_MS=120000 \
    HH_HELPER_CONNECT_DEADLINE_MS=60000 \
    bash scripts/check-removability.sh

(the defaults stay the contract's — crates/hh-env/src/helper.rs)
RECIPE
}

# run_helper_leg <log> <cmd…> — run one helper-spawning leg, stream its
# output, and on failure check the capture for the saturated-spawn
# signature (helper spawn/connect deadline) before propagating the exit.
run_helper_leg() {
  local log=$1; shift
  set +e
  "$@" 2>&1 | tee "$log"
  local st=${PIPESTATUS[0]}
  set -e
  if [ "$st" -ne 0 ]; then
    if grep -qE 'helper socket never appeared|helper connect:' "$log"; then
      saturated_spawn_recipe
      echo "check-removability: captured leg output in $log" >&2
    fi
    exit "$st"
  fi
}

if [ "$EDGES_ONLY" = 0 ]; then
mkdir -p target/check-removability

echo "== removability(0): hh-helper without tier-c1 =="
cargo build -p hharness-helper --no-default-features
run_helper_leg target/check-removability/rem0-helper_live.log \
    env HH_REM0=1 HH_HELPER_BIN="$PWD/target/debug/hh-helper" \
    cargo test -p hharness-env --test helper_live ac_s2_removability0 -- --nocapture

echo "== tier-c1 restore + the unchanged tier-1 suite =="
cargo build -p hharness-helper
run_helper_leg target/check-removability/helper_live.log \
    cargo test -p hharness-env --test helper_live

echo "check-removability: OK (tier-0 honest refusals verified; tier-1 suite green)"

echo "== removability(0): the S2.3 C1 surface (hharness-ledger + hharness-env) =="
# S2.3 (§5a.3 C1): scoped leases, `suspend`, wakeup subscriptions and
# `compensate_run` are `tier-c1` on hharness-ledger; `HealingPolicy` healing is
# `tier-c1` on hharness-env (which forwards the feature). Absent => typed
# `UnsupportedTier{tier:"c1"}` / `Unsupported{heal}` refusals (CC6).
cargo build -p hharness-ledger --no-default-features
cargo build -p hharness-env --no-default-features
cargo test -p hharness-ledger --no-default-features --test durable_execution removability0
fi

echo "== removability(extension): no base crate depends on the variant host =="
# S2.2 (§8.4 removability tiers): hharness-varhost, hh-plugin-fixture and the
# packaged plugin binaries (hh-compact-evict-oldest; S4.16b's hh-memory-store;
# S5.6's hh-tracker-fixture + R4.7's hh-github-issues — the packaged
# `work_source_adapter` variants) are the extension tier — removable without
# breaking the base class
# contracts. The check: no *other* workspace crate names them as a normal
# dependency (dev-dependency edges don't ship).
EXT="hharness-varhost hharness-plugin-fixture hharness-compact-evict-oldest hharness-memory-store hharness-tracker-fixture hharness-github-issues"
# BL-49 — declared facade exception (operator ruling "Admit facade exception",
# ADR-0453): the `hharness` facade names `hharness-varhost` as a normal
# dependency because the facade re-exports the publish set by design. The
# exception admits exactly that one edge; any other ext-tier edge still fails.
EXT_EXCEPTIONS="hharness -> hharness-varhost"
metadata | python3 -c "
import json,sys
ext=set(sys.argv[1].split())
exceptions=set(sys.argv[2].split(';')) - {''}
meta=json.load(sys.stdin)
bad=[]
for pkg in meta['packages']:
    if pkg['name'] in ext:
        continue
    for d in pkg['dependencies']:
        if d['name'] in ext and d.get('kind') in (None, 'normal'):
            edge=pkg['name'] + ' -> ' + d['name']
            if edge not in exceptions:
                bad.append(edge)
if bad:
    print('extension-tier edges into the base:')
    for b in bad: print('  ' + b)
    sys.exit(1)
print('extension tier is edge-free into the base (removable; %d declared exception(s) skipped)' % len(exceptions))
" "$EXT" "$EXT_EXCEPTIONS"

echo "check-removability: extension tier verified removable"

echo "== removability(facade carve-out): the declared facade edges, none stale =="
metadata | python3 -c "$FACADE_PY
import json,sys
meta=json.load(sys.stdin)
have=set()
for pkg in meta['packages']:
    if is_facade(meta, pkg):
        for d in pkg['dependencies']:
            if d.get('kind') in (None, 'normal'):
                have.add(d['name'])
stale=sorted(n for n in carve_entries() if n not in have)
if stale:
    print('stale carve-out entry (the metadata no longer shows it):')
    for n in stale: print('  hharness -> ' + n)
    sys.exit(1)
print('facade carve-out: %d declared edge(s), each present in the metadata' % len(carve_entries()))
"

echo "== removability(hosting): no crate depends on hharness-hosting =="
# S3.4d (§6.6; AC-R-2.10.6-5): the Hosting ABI schema crate is a removable
# tier — `hosting_edges = []`: no HIR entity, C0 contract or other workspace
# crate names hharness-hosting as a normal dependency (the projection's class data
# lives in hharness-ledger's `hosted_lowering` column — data, not a dependency —
# so removing the crate removes the whole tier; T-LCD-06).
metadata | python3 -c "$FACADE_PY
import json,sys
meta=json.load(sys.stdin)
bad=[]
for pkg in meta['packages']:
    if pkg['name'] == 'hharness-hosting':
        continue
    for d in pkg['dependencies']:
        if d['name'] == 'hharness-hosting' and d.get('kind') in (None, 'normal'):
            if carved(meta, pkg, d):
                continue
            bad.append(pkg['name'] + ' -> ' + d['name'])
if bad:
    print('hosting-tier edges into the base:')
    for b in bad: print('  ' + b)
    sys.exit(1)
print('hosting tier is edge-free (hosting_edges = [], removable)')
"

echo "check-removability: hosting tier verified removable"

echo "== removability(S4.6): C1 subagent slice independent; C3 is its only consumer =="
# §5e.3 CC6 note: the C1 `spawn` slice must survive removability(1); the
# C3 orchestrator is the removable consumer. `cargo metadata` reports a
# normal dependency's `kind` as null — accept both null and "normal" here.
if [ "$EDGES_ONLY" = 0 ]; then
cargo build -p hharness-subagent
cargo test -p hharness-subagent
fi
metadata | python3 -c "$FACADE_PY
import json,sys
meta=json.load(sys.stdin)
normal=lambda d: d.get('kind') in (None,'normal')
bad=[]
consumers=[]
for pkg in meta['packages']:
    name=pkg['name']
    for d in pkg['dependencies']:
        if not normal(d) or carved(meta, pkg, d):
            continue
        if name == 'hharness-subagent' and d['name'] == 'hharness-orchestrator':
            bad.append('hharness-subagent -> hharness-orchestrator (C1 depends on C3)')
        if d['name'] == 'hharness-subagent' and name != 'hharness-subagent':
            consumers.append(name)
        if d['name'] == 'hharness-orchestrator' and name != 'hharness-orchestrator':
            bad.append(name + ' -> hharness-orchestrator (C3 is not removable)')
extra=sorted(set(consumers)-{'hharness-orchestrator'})
for name in extra:
    bad.append(name + ' -> hharness-subagent (C1 consumer outside C3)')
if bad:
    print('subagent removability violations:')
    for b in bad: print('  ' + b)
    sys.exit(1)
print('hharness-subagent is edge-free upward; hharness-orchestrator is its only consumer')
"

echo "check-removability: S4.6 subagent/orchestrator boundary verified"

echo "== removability(S4.9): C4 fleet tier — hharness-fleet optional; hharness-embed is its only consumer =="
# §5i.1 CC6: the organizational layer is a removable tier. `hharness-embed`'s
# `tier-c4` feature and S5.6's `hharness-fleet-adapter` (the L5 plugin boundary —
# itself C4-tier and leaf-consumed only by the packaged fixture binary) are
# the consumers (the embed edge an *optional* dependency); absent ⇒ the
# `fleet.*` ops stay in the schema (CC7 single source) and answer
# `Unsupported{by: "tier-c4"}` — a typed refusal, never silent degrade.
# Lower tiers are untouched: hharness-fleet consumes hharness-ledger / hharness-budget /
# hharness-monitor / hharness-embed-schema and nothing below C4 depends on hh-fleet.
if [ "$EDGES_ONLY" = 0 ]; then
cargo build -p hharness-embed --no-default-features
cargo build -p hharness-embed
cargo build -p hharness-fleet
fi
metadata | python3 -c "$FACADE_PY
import json,sys
meta=json.load(sys.stdin)
normal=lambda d: d.get('kind') in (None,'normal')
bad=[]
consumers=[]
for pkg in meta['packages']:
    name=pkg['name']
    for d in pkg['dependencies']:
        if not normal(d) or carved(meta, pkg, d):
            continue  # dev-deps don't ship (hharness-varhost's fixture test consumes hharness-fleet dev-only)
        if name == 'hharness-fleet' and d['name'] == 'hharness-embed':
            bad.append('hharness-fleet -> hharness-embed (C4 depends on its consumer)')
        if d['name'] == 'hharness-fleet' and name != 'hharness-fleet':
            consumers.append((name, 'optional' if d.get('optional') else 'REQUIRED'))
for name, kind in consumers:
    if name == 'hharness-embed' and kind == 'REQUIRED':
        bad.append('hharness-embed -> hharness-fleet must be OPTIONAL (tier-c4 feature)')
    elif name not in ('hharness-embed', 'hharness-fleet-adapter'):
        bad.append(name + ' -> hharness-fleet (consumer outside the C4 boundary)')
# hharness-fleet-adapter is the C4 L5 boundary — leaf-consumed only by the
# packaged adapter variants (hh-tracker-fixture, hh-github-issues — both
# extension-tier). Anything else depending on it is an upward edge.
for pkg in meta['packages']:
    name = pkg['name']
    for d in pkg['dependencies']:
        if not normal(d) or carved(meta, pkg, d):
            continue
        if d['name'] == 'hharness-fleet-adapter' and name not in ('hharness-fleet-adapter', 'hharness-tracker-fixture', 'hharness-github-issues'):
            bad.append(name + ' -> hharness-fleet-adapter (consumer outside the C4/extension tier)')
for pkg in meta['packages']:
    if pkg['name'] != 'hharness-embed':
        continue
    feats = pkg.get('features', {})
    if 'tier-c4' not in feats:
        bad.append('hharness-embed missing the tier-c4 feature gate')
if bad:
    print('fleet removability violations:')
    for b in bad: print('  ' + b)
    sys.exit(1)
print('hharness-fleet is edge-free upward; hharness-embed (optional) + hharness-fleet-adapter are its only consumers')
"

echo "check-removability: S4.9 fleet boundary verified"

echo "== removability(S6.1a): C4 evolution tier — hharness-evolution optional; hharness-embed is its only consumer =="
# §05h CC6: the evolution pipeline is a removable C4 slice. `hharness-embed`'s
# `tier-c4` feature is the only consumer (an *optional* dependency);
# absent ⇒ the `lab.evolution.*` ops stay in the schema (CC7 single
# source) and answer `Unsupported{by: "tier-c4"}` — a typed refusal,
# never silent degrade (the `cargo build -p hharness-embed
# --no-default-features` leg above already proves the absent-tier
# build). hharness-evolution consumes only kernel-side crates — never a
# surface, never its consumer.
metadata | python3 -c "$FACADE_PY
import json,sys
meta=json.load(sys.stdin)
normal=lambda d: d.get('kind') in (None,'normal')
bad=[]
consumers=[]
allowed_deps={
    'hharness-wire','hharness-identity','hharness-ontology','hharness-provenance','hharness-hir',
    'hharness-ledger','hharness-budget','hharness-lab','hharness-experiment',
    # S6.2 — hharness-registry is kernel-side; the proposer conformance
    # driver reports the registry's ConformanceVerdict (CC7 — the
    # verdict sum has one owner).
    'hharness-registry',
}
for pkg in meta['packages']:
    name=pkg['name']
    for d in pkg['dependencies']:
        if not normal(d) or carved(meta, pkg, d):
            continue
        if name == 'hharness-evolution':
            if d['name'] == 'hharness-embed':
                bad.append('hharness-evolution -> hharness-embed (C4 depends on its consumer)')
            if d['name'] not in allowed_deps:
                bad.append('hharness-evolution -> ' + d['name'] + ' (non-kernel dependency)')
        if d['name'] == 'hharness-evolution' and name != 'hharness-evolution':
            consumers.append((name, 'optional' if d.get('optional') else 'REQUIRED'))
for name, kind in consumers:
    if name != 'hharness-embed':
        bad.append(name + ' -> hharness-evolution (consumer outside the C4 boundary)')
    elif kind == 'REQUIRED':
        bad.append('hharness-embed -> hharness-evolution must be OPTIONAL (tier-c4 feature)')
if bad:
    print('evolution removability violations:')
    for b in bad: print('  ' + b)
    sys.exit(1)
print('hharness-evolution is edge-free upward; hharness-embed (optional) is its only consumer')
"

echo "check-removability: S6.1a evolution boundary verified"

echo "== removability(S6.1b): C4 debt-manager tier — hharness-debt optional; hharness-embed is its only consumer =="
# §5h.6 CC6: the assumption-debt manager is a removable C4 slice.
# `hharness-embed`'s `tier-c4` feature is the only consumer (an *optional*
# dependency); absent ⇒ the `lab.debt.{register,sweep,settle,retire,
# propose,manager_open}` ops stay in the schema (CC7) and answer
# `Unsupported{by: "tier-c4"}` — a typed refusal, never silent degrade.
# hharness-debt consumes only kernel-side crates — never a surface, never its
# consumer; it holds no authority handle over subject runs (D-2: it
# authors specs and proposals; `commit_kernel_row_for` is the one write
# path).
metadata | python3 -c "$FACADE_PY
import json,sys
meta=json.load(sys.stdin)
normal=lambda d: d.get('kind') in (None,'normal')
bad=[]
consumers=[]
allowed_deps={
    'hharness-wire','hharness-identity','hharness-ontology','hharness-provenance','hharness-hir',
    'hharness-ledger','hharness-budget','hharness-lab','hharness-experiment','hharness-compiler',
}
for pkg in meta['packages']:
    name=pkg['name']
    for d in pkg['dependencies']:
        if not normal(d) or carved(meta, pkg, d):
            continue
        if name == 'hharness-debt':
            if d['name'] == 'hharness-embed':
                bad.append('hharness-debt -> hharness-embed (C4 depends on its consumer)')
            if d['name'] not in allowed_deps:
                bad.append('hharness-debt -> ' + d['name'] + ' (non-kernel dependency)')
        if d['name'] == 'hharness-debt' and name != 'hharness-debt':
            consumers.append((name, 'optional' if d.get('optional') else 'REQUIRED'))
for name, kind in consumers:
    if name != 'hharness-embed':
        bad.append(name + ' -> hharness-debt (consumer outside the C4 boundary)')
    elif kind == 'REQUIRED':
        bad.append('hharness-embed -> hharness-debt must be OPTIONAL (tier-c4 feature)')
if bad:
    print('debt-manager removability violations:')
    for b in bad: print('  ' + b)
    sys.exit(1)
print('hharness-debt is edge-free upward; hharness-embed (optional) is its only consumer')
"

echo "check-removability: S6.1b debt-manager boundary verified"

echo "== removability(S6.4): co-evolution interface — hharness-embed tier-c4 ops; absent tier answers Unsupported =="
# §5h.8 CC6: the co-evolution interface adds no new crate — the records
# and drivers live inside kernel-side hharness-lab and the already-verified C4
# slices (hharness-evolution's consolidation/cycle, hharness-debt's post-import
# sweep, hharness-fleet's org-policy defaults). The surface is hharness-embed's
# `coevolution_ops`, gated by `tier-c4`: absent ⇒ the
# `lab.coevolution.*` / `lab.org_policy.*` / `lab.debt.post_import_sweep`
# ops stay in the schema (CC7 single source) and answer
# `Unsupported{by: "tier-c4"}` — a typed refusal, never silent degrade.
# The no-default-features test leg exercises the honest refusal; the
# schema grep proves the ops remain declared regardless of the tier.
if [ "$EDGES_ONLY" = 0 ]; then
cargo test -p hharness-embed --no-default-features --test s6_4
fi
python3 - <<'EOF'
import json, sys
schema = json.load(open('schema/hh-embed-1.schema.json'))
ops = set()
def walk(node):
    if isinstance(node, dict):
        for k, v in node.items():
            if k == 'methods' and isinstance(v, dict):
                ops.update(v.keys())
            else:
                walk(v)
    elif isinstance(node, list):
        for v in node:
            walk(v)
walk(schema)
required = {
    'lab.coevolution.export_training',
    'lab.coevolution.export_regression_suite',
    'lab.coevolution.export_compatibility_tags',
    'lab.coevolution.import_snapshot',
    'lab.coevolution.guard_at_bind',
    'lab.coevolution.consolidation_candidates',
    'lab.coevolution.propose_consolidation',
    'lab.coevolution.consolidation_retirement_record',
    'lab.coevolution.cycle_open',
    'lab.coevolution.cycle_begin_phase',
    'lab.coevolution.cycle_complete_phase',
    'lab.coevolution.cycle_next',
    'lab.coevolution.cycle_stop',
    'lab.coevolution.cycle_record',
    'lab.org_policy.recipe',
    'lab.org_policy.default_removal_tests',
    'lab.debt.post_import_sweep',
}
missing = required - ops
if missing:
    print('coevolution ops missing from the single schema source:')
    for m in sorted(missing):
        print('  ' + m)
    sys.exit(1)
print('the coevolution ops stay in the schema (CC7); the absent tier answers Unsupported{by: "tier-c4"}')
EOF

echo "check-removability: S6.4 co-evolution boundary verified"

echo "== removability(S4.11): C1 MCP-server surface — hharness-mcp-lab is a leaf consumer =="
# §7.3 CC6: the surface server is a removable slice — nothing below it
# depends on it. Removing the feature = removing the crate: no workspace
# package names `hharness-mcp-lab` as a normal dependency (dev-deps don't ship),
# and hharness-mcp-lab itself consumes only the kernel-side crates (hharness-embed,
# hharness-mcp, hharness-ledger, hharness-embed-schema, …) — never the reverse. The schema
# (CC7 single source) is unchanged by the surface's absence: `hh-embed/1`
# ops stay declared regardless of who fronts them.
metadata | python3 -c "$FACADE_PY
import json,sys
meta=json.load(sys.argv[1]) if len(sys.argv)>1 else json.load(sys.stdin)
normal=lambda d: d.get('kind') in (None,'normal')
bad=[]
for pkg in meta['packages']:
    name=pkg['name']
    for d in pkg['dependencies']:
        if carved(meta, pkg, d):
            continue
        if d['name'] == 'hharness-mcp-lab' and name != 'hharness-mcp-lab' and normal(d):
            bad.append(name + ' -> hharness-mcp-lab (a kernel/base crate may not consume the surface)')
        if name == 'hharness-mcp-lab' and d['name'] == 'hharness-mcp-lab':
            bad.append('hharness-mcp-lab self-edge')
# The surface may only sit ABOVE the kernel boundary — check it never
# reaches into another surface/extension tier.
allowed_deps = {
    'hharness-wire','hharness-identity','hharness-ledger','hharness-embed','hharness-embed-schema',
    'hharness-mcp','hharness-env','hharness-budget','hharness-telemetry','hharness-ontology',
    'hharness-provenance','hharness-hir','hharness-assembly',
}
for pkg in meta['packages']:
    if pkg['name'] != 'hharness-mcp-lab':
        continue
    for d in pkg['dependencies']:
        if normal(d) and d['name'] not in allowed_deps:
            bad.append('hharness-mcp-lab -> ' + d['name'] + ' (surface depends on a non-kernel crate)')
if bad:
    print('mcp-lab removability violations:')
    for b in bad: print('  ' + b)
    sys.exit(1)
print('hharness-mcp-lab is edge-free upward; removing the crate removes the feature')
"

echo "check-removability: S4.11 mcp-lab surface boundary verified"


echo "== removability(S4.12): C1 embedding/SDK surface — hharness-cli + hharness-acp are leaf consumers =="
# §7.1/§7.4 CC6: the CLI + ACP surface family is a removable slice — the
# only normal consumers of `hharness-acp`/`hharness-cli` are the surfaces themselves
# (dev-deps don't ship); both consume only kernel-side crates and drive
# `hh-embed/1` through the declared boundary, never the reverse. The
# schema (CC7 single source) is unchanged by the surfaces' absence:
# `hh-embed/1` ops stay declared regardless of who fronts them.
metadata | python3 -c "$FACADE_PY
import json,sys
meta=json.load(sys.argv[1]) if len(sys.argv)>1 else json.load(sys.stdin)
normal=lambda d: d.get('kind') in (None,'normal')
bad=[]
surfaces={'hharness-acp','hharness-cli'}
for pkg in meta['packages']:
    name=pkg['name']
    for d in pkg['dependencies']:
        if not normal(d) or carved(meta, pkg, d):
            continue
        if d['name'] in surfaces and name not in surfaces:
            bad.append(name + ' -> ' + d['name'] + ' (a kernel/base crate may not consume the surface)')
        if name in surfaces and d['name'] == name:
            bad.append(name + ' self-edge')
# The surfaces may only sit ABOVE the kernel boundary — they never reach
# into another surface/extension tier crate.
allowed_deps = {
    'hharness-wire','hharness-identity','hharness-ledger','hharness-embed','hharness-embed-schema',
    'hharness-embed-client-generated','hharness-mcp','hharness-env','hharness-budget','hharness-telemetry',
    'hharness-ontology','hharness-provenance','hharness-hir','hharness-assembly','hharness-compiler',
    'hharness-bundle','hharness-registry','hharness-acp',
}
for pkg in meta['packages']:
    if pkg['name'] not in surfaces:
        continue
    for d in pkg['dependencies']:
        if normal(d) and d['name'] not in allowed_deps:
            bad.append(pkg['name'] + ' -> ' + d['name'] + ' (surface depends on a non-kernel crate)')
if bad:
    print('cli/acp removability violations:')
    for b in bad: print('  ' + b)
    sys.exit(1)
print('hharness-cli + hharness-acp are edge-free upward; removing the pair removes the feature')
"

echo "check-removability: S4.12 cli/acp surface boundary verified"
