#!/usr/bin/env bash
# release-steps.sh — R8.5 (REQ-LD-131/132/135; ADR-0459): the steps
# .github/workflows/release.yml runs, as one script so each is exercised by
# scripts/ci/test-release-steps.sh rather than living only in YAML.
#
#   release-steps.sh version [Cargo.toml]
#       print [workspace.package].version
#   release-steps.sh tag-guard <ref_type> <ref_name> [Cargo.toml]
#       on a tag run (ref_type == tag) fail unless ref_name == v<workspace
#       version>; a branch run (the REL-1 dispatch dry run) prints n/a
#   release-steps.sh glibc-floor <max> <binary>...
#       print the highest GLIBC_x.y each Linux binary needs (objdump -T and
#       -p version references) and the overall floor; fail if any > <max>
#   release-steps.sh notes <version> <CHANGELOG.md> <out>
#       write the `## [<version>]` section body verbatim (header excluded,
#       up to the next `## [` header); fail if it is absent or empty
#   release-steps.sh stage <target> <version> <bindir> <outdir>
#       stage RELEASE_BINARIES + RELEASE_FILES into
#       <outdir>/hharness-<version>-<target>/, tar.gz it, write .sha256,
#       list the archive; prints `name=<archive stem>`
#   release-steps.sh smoke <staged dir>
#       `hh --help` exits 0; `hh doctor` with HH_KERNEL_CMD unset (sibling
#       discovery) on scratch store/workspace roots reports
#       "connectivity":"ok"
#
# The archive set is recorded by ADR-0459 (option (a), Q-L14 "Three, as
# now"); scripts/ci/check-release-workflow.sh checks RELEASE_BINARIES
# against the ADR's recorded line. Env seam for the self-test only:
# HH_RELEASE_OBJDUMP (the objdump command).
set -euo pipefail

RELEASE_BINARIES="hh hh-kernel hh-helper"
RELEASE_FILES="LICENSE-MIT LICENSE-APACHE README.md THIRD_PARTY_NOTICES.md CHANGELOG.md"

die() { echo "release-steps: FAIL — $*" >&2; exit 1; }
ws_version() {
  local f="${1:-Cargo.toml}" v
  [ -f "$f" ] || die "$f not found"
  v="$(sed -n '/^\[workspace\.package\]/,/^\[/s/^version = "\(.*\)"/\1/p' "$f" | head -1)"
  [ -n "$v" ] || die "[workspace.package].version unreadable in $f"
  printf '%s\n' "$v"
}
sha256_of() { if command -v sha256sum >/dev/null; then sha256sum "$@"; else shasum -a 256 "$@"; fi; }

cmd="${1:-}"; [ $# -gt 0 ] && shift
case "$cmd" in
  version)
    ws_version "${1:-Cargo.toml}" ;;

  tag-guard)
    [ $# -ge 2 ] || die "usage: tag-guard <ref_type> <ref_name> [Cargo.toml]"
    ver="$(ws_version "${3:-Cargo.toml}")"
    if [ "$1" != tag ]; then
      echo "release-steps: tag guard n/a — $1 run on '$2' (workspace v$ver; no release is created)"
      exit 0
    fi
    [ "$2" = "v$ver" ] || die "tag '$2' != v<workspace version> (v$ver) — refusing to build a mislabelled release"
    echo "release-steps: tag guard ok — $2 == v$ver" ;;

  glibc-floor)
    [ $# -ge 2 ] || die "usage: glibc-floor <max> <binary>..."
    max="$1"; shift
    od="${HH_RELEASE_OBJDUMP:-objdump}"
    worst=""; over=""
    for b in "$@"; do
      [ -f "$b" ] || die "$b not found"
      need="$({ "$od" -T "$b" 2>/dev/null || true; "$od" -p "$b" 2>/dev/null || true; } \
        | grep -oE 'GLIBC_[0-9]+\.[0-9]+(\.[0-9]+)?' | sed 's/^GLIBC_//' | sort -t. -k1,1n -k2,2n -k3,3n | tail -1 || true)"
      [ -n "$need" ] || die "$b: no GLIBC_ version references found (not a glibc-linked binary?)"
      echo "release-steps: $(basename "$b") needs GLIBC_$need"
      if [ -z "$worst" ] || [ "$(printf '%s\n%s\n' "$worst" "$need" | sort -t. -k1,1n -k2,2n -k3,3n | tail -1)" = "$need" ]; then worst="$need"; fi
      if [ "$(printf '%s\n%s\n' "$max" "$need" | sort -t. -k1,1n -k2,2n -k3,3n | tail -1)" != "$max" ]; then
        over="$over $(basename "$b")(GLIBC_$need)"
      fi
    done
    echo "release-steps: glibc floor GLIBC_$worst (limit $max)"
    [ -z "$over" ] || die "binaries need a glibc newer than $max:$over" ;;

  notes)
    [ $# -eq 3 ] || die "usage: notes <version> <CHANGELOG.md> <out>"
    [ -f "$2" ] || die "$2 not found"
    awk -v v="$1" 'BEGIN{h="## [" v "]"} index($0,h)==1{f=1;next} f&&/^## \[/{exit} f' "$2" > "$3"
    grep -q '[^[:space:]]' "$3" || die "CHANGELOG has no non-empty '## [$1]' section — the release notes are that section, verbatim"
    echo "release-steps: notes = CHANGELOG [$1] ($(wc -l < "$3" | tr -d ' ') lines, verbatim)" ;;

  stage)
    [ $# -eq 4 ] || die "usage: stage <target> <version> <bindir> <outdir>"
    t="$1"; v="$2"; bin="$3"; out="$4"
    name="hharness-${v}-${t}"
    mkdir -p "$out/$name"
    for f in $RELEASE_BINARIES; do
      [ -f "$bin/$f" ] || die "binary $bin/$f missing"
      cp "$bin/$f" "$out/$name/"
    done
    for f in $RELEASE_FILES; do
      [ -f "$f" ] || die "$f missing from the checkout"
      cp -L "$f" "$out/$name/"
    done
    (cd "$out" && tar -czf "$name.tar.gz" "$name" && sha256_of "$name.tar.gz" > "$name.sha256")
    echo "release-steps: staged $name.tar.gz:"
    tar -tzf "$out/$name.tar.gz" | sed 's/^/  /'
    cat "$out/$name.sha256"
    echo "name=$name" ;;

  smoke)
    [ $# -eq 1 ] || die "usage: smoke <staged dir>"
    d="$1"
    "$d/hh" --help > /dev/null || die "hh --help exited non-zero"
    echo "release-steps: hh --help ok"
    s="$(mktemp -d)"; w="$(mktemp -d)"
    out="$(cd "$d" && env -u HH_KERNEL_CMD HH_STORE_ROOT="$s" HH_WORKSPACE_ROOT="$w" ./hh doctor 2>&1)" && rc=0 || rc=$?
    rm -rf "$s" "$w"
    printf '%s\n' "$out" | grep -q '"connectivity":"ok"' \
      || die "hh doctor (sibling discovery, HH_KERNEL_CMD unset) did not report connectivity ok (rc=$rc): $out"
    echo "release-steps: hh doctor via sibling discovery ok" ;;

  *)
    sed -n '2,30p' "$0" >&2; exit 2 ;;
esac
