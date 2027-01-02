#!/usr/bin/env bash
# test-check-ci-gating.sh — self-test for scripts/ci/check-ci-gating.sh
# (R4.2a / ADR-0362). Drives the lint over fixture workflows (one valid file
# plus sed/awk mutations) and over a throwaway repo for the readers scan.
set -euo pipefail

ROOT=$(git rev-parse --show-toplevel)
LINT="$ROOT/scripts/ci/check-ci-gating.sh"
FIX="$ROOT/scripts/ci/fixtures"
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
fails=0
say() { echo "test-check-ci-gating: $*"; }
bad() { echo "test-check-ci-gating: FAIL — $*" >&2; fails=$((fails + 1)); }

export CI_GATING_ALLOW="$TMP/empty.allow" ; : > "$CI_GATING_ALLOW"
export CI_GATING_ROOT="$TMP/nohits" ; mkdir -p "$CI_GATING_ROOT"

expect() {  # $1 = ok|fail, $2 = label, $3 = workflow file
  local want="$1" label="$2" wf="$3" out rc=0
  out=$(bash "$LINT" "$wf" 2>&1) || rc=$?
  if [ "$want" = ok ]; then
    [ "$rc" -eq 0 ] && say "ok  $label" || bad "$label: expected pass, got rc=$rc: $out"
  else
    [ "$rc" -ne 0 ] && say "ok  $label (rejected)" \
      || bad "$label: expected failure, got pass"
  fi
}

# --- the valid fixture passes --------------------------------------------------
expect ok "valid fixture" "$FIX/ci-valid.yml"

# --- the real workflow passes --------------------------------------------------
unset CI_GATING_ALLOW CI_GATING_ROOT
if bash "$LINT" "$ROOT/.github/workflows/ci.yml" >/dev/null 2>"$TMP/e"; then
  say "ok  real ci.yml"
else
  bad "real ci.yml rejected: $(cat "$TMP/e")"
fi
# R8.5: --readers alone is the full lint's readers scan (gated scripts
# collected from ci.yml), so the real tree's gated-script allowlist entries
# are live, not stale — the mode the release-workflow lint step runs.
if bash "$LINT" --readers >/dev/null 2>"$TMP/e"; then
  say "ok  real --readers scan"
else
  bad "real --readers scan rejected: $(cat "$TMP/e")"
fi
export CI_GATING_ALLOW="$TMP/empty.allow" CI_GATING_ROOT="$TMP/nohits"

# --- step-mode violations ------------------------------------------------------

# ungated step: drop Build's if:
awk '{ if (skip) { skip=0; next } if ($0 ~ /name: Build/) skip=1; print }' \
  "$FIX/ci-valid.yml" > "$TMP/ungated.yml"
expect fail "ungated" "$TMP/ungated.yml"
out=$(bash "$LINT" "$TMP/ungated.yml" 2>&1 || true)
grep -q "step 'Build'" <<<"$out" \
  || bad "ungated failure did not name the Build step"

# gate weakened with ||
sed "s/if: steps.path.outputs.mode != 'fast'\$/if: steps.path.outputs.mode != 'fast' || always()/" \
  "$FIX/ci-valid.yml" > "$TMP/orgate.yml"
expect fail "orgate" "$TMP/orgate.yml"

# always() inside a gate
sed "s/if: steps.path.outputs.mode != 'fast' && github.event_name/if: steps.path.outputs.mode != 'fast' \&\& always() \&\& github.event_name/" \
  "$FIX/ci-valid.yml" > "$TMP/always.yml"
expect fail "always" "$TMP/always.yml"

# !cancelled() in a gate
sed "s/if: steps.path.outputs.mode != 'fast'\$/if: !cancelled() \&\& steps.path.outputs.mode != 'fast'/" \
  "$FIX/ci-valid.yml" > "$TMP/cancelled.yml"
expect fail "notcancelled" "$TMP/cancelled.yml"

# anchor pair moved before the last two positions
awk '
  /- name: Compute anchor/,/upload-artifact@v4/ { next }
  { print }
' "$FIX/ci-valid.yml" > "$TMP/mid.yml"
sed "/name: Build/i\\
      - name: Compute anchor\\
        id: anchor\\
        if: success() \&\& steps.path.outputs.mode == 'full' \&\& (github.event_name != 'pull_request' || github.event.pull_request.head.repo.full_name == github.repository)\\
        run: echo x > ci-anchor.txt\\
\\
      - name: Upload anchor\\
        if: success() \&\& steps.path.outputs.mode == 'full' \&\& (github.event_name != 'pull_request' || github.event.pull_request.head.repo.full_name == github.repository)\\
        uses: actions/upload-artifact@v4\\
" "$TMP/mid.yml" > "$TMP/moved.yml"
expect fail "movedanchor" "$TMP/moved.yml"

# anchor if: wrong
sed "s/(github.event_name != 'pull_request' || github.event.pull_request.head.repo.full_name == github.repository)/(always())/" \
  "$FIX/ci-valid.yml" > "$TMP/badanchor.yml"
expect fail "badanchor" "$TMP/badanchor.yml"

# '|| always()' appended to Upload anchor's if: (M12 shape)
awk '{ if (mark) { mark=0; print $0 " || always()"; next }
       if ($0 ~ /name: Upload anchor/) mark=1; print }' \
  "$FIX/ci-valid.yml" > "$TMP/anchoror.yml"
expect fail "anchoror" "$TMP/anchoror.yml"

# --- permissions / triggers / hook ---------------------------------------------
sed '/actions: read/d' "$FIX/ci-valid.yml" > "$TMP/noperm.yml"
expect fail "noperm" "$TMP/noperm.yml"
sed 's/branches: \[main\]/branches: ["**"]/' "$FIX/ci-valid.yml" > "$TMP/pushall.yml"
expect fail "pushall" "$TMP/pushall.yml"
sed '/branches: \[main\]/d' "$FIX/ci-valid.yml" > "$TMP/pushnone.yml"
expect fail "pushnone" "$TMP/pushnone.yml"
sed 's/run: echo full/run: echo full # CI_ANCHOR_LISTING/' "$FIX/ci-valid.yml" > "$TMP/hook.yml"
expect fail "hook" "$TMP/hook.yml"

# --- readers scan ----------------------------------------------------------------
scanrepo() {  # a throwaway repo whose only hit is the line $1
  local d="$TMP/scan$2"
  mkdir -p "$d/crates/x" && cd "$d" && git init -q .
  printf '%s\n' "$1" > crates/x/t.rs
  echo seed > README && git add -A
  git -c user.name=ci -c user.email=ci@localhost commit -qm i
  echo "$d"
}

# a real read hit with no allowlist entry -> fail (M10 shape)
D=$(scanrepo 'let s = read("docs/secret.txt");' 1)
CI_GATING_ROOT="$D" CI_GATING_ALLOW="$TMP/empty.allow" \
  expect fail "unallowlisted readers-scan hit" "$FIX/ci-valid.yml"
# the same hit allowlisted exactly -> pass
printf 'crates/x/t.rs\tlet s = read("docs/secret.txt");\t# fixture test literal\n' \
  > "$TMP/one.allow"
CI_GATING_ROOT="$D" CI_GATING_ALLOW="$TMP/one.allow" \
  expect ok "allowlisted hit" "$FIX/ci-valid.yml"
# a broad-pattern entry -> fail (M11 shape)
printf 'crates/x/t.rs\tdocs/*\t# pattern\n' > "$TMP/pat.allow"
CI_GATING_ROOT="$D" CI_GATING_ALLOW="$TMP/pat.allow" \
  expect fail "patternallow" "$FIX/ci-valid.yml"
# a whole-file entry (path only) -> fail
printf 'crates/x/t.rs\n' > "$TMP/whole.allow"
CI_GATING_ROOT="$D" CI_GATING_ALLOW="$TMP/whole.allow" \
  expect fail "wholefile" "$TMP/whole.yml" 2>/dev/null \
  || expect fail "wholefile" "$FIX/ci-valid.yml"
# a stale entry -> fail
printf 'crates/x/t.rs\tlet s = read("docs/other.txt");\t# stale\n' \
  >> "$TMP/one.allow"
CI_GATING_ROOT="$D" CI_GATING_ALLOW="$TMP/one.allow" \
  expect fail "stale" "$FIX/ci-valid.yml"

# --- early-exit pipes (R9.19 / ADR-0520, R10.1 / ADR-0521) --------------------------
# Each body is quoted text here, so the scan of the real tree reads it as data.
PIPEN=0
pipecase() {  # $1 = ok | the line to be named, $2 = label, $3 = the file's text, $4 = the message
  local want="$1" label="$2" d out rc=0
  local msg="${4:-a command is piped into a reader that can stop early (grep with -q, -m, -l or -L; or printf or echo into head), which can break the pipe and fail under pipefail; capture the output first, then use a here-string: if value=\$(command) && grep -q}"
  PIPEN=$((PIPEN + 1)); d="$TMP/pipe$PIPEN"; mkdir -p "$d/scripts/sub"
  printf '%s\n' "$3" > "$d/scripts/sub/x.sh"; echo : > "$d/scripts/clean.sh"
  out=$(CI_GATING_ROOT="$d" bash "$LINT" "$FIX/ci-valid.yml" 2>&1) || rc=$?
  if [ "$want" = ok ]; then
    [ "$rc" -eq 0 ] && say "ok  pipes: $label" || bad "pipes: $label: expected pass, got rc=$rc: $out"
  else
    [ "$rc" -ne 0 ] && grep -qF "scripts/sub/x.sh:$want: $msg" <<<"$out" \
      && say "ok  pipes: $label (rejected)" || bad "pipes: $label: line $want not named (rc=$rc): $out"
  fi
}
P=$'set -euo pipefail\n'
pipecase 2 "printf into grep -q"      "$P"'printf "%s" "$a" | grep -q x'
pipecase 2 "echo into grep --quiet"   "$P"'if echo "$a" | grep --quiet x; then :; fi'
pipecase 2 "grep -Fxq"                "$P"'! printf "%s" "$a" | grep -Fxq x'
pipecase 2 "grep -m1"                 "$P"'printf "%s" "$a" | grep -m1 x'
pipecase 2 "grep -l"                  "$P"'printf "%s" "$a" | grep -l x'
pipecase 2 "head -1"                  "$P"'printf "%s" "$a" | head -1'
pipecase 2 "grep foo -q"              "$P"'printf "%s" "$a" | grep foo -q'
pipecase 2 "grep -A 1 -q foo"         "$P"'printf "%s" "$a" | grep -A 1 -q foo'
pipecase 2 "grep -e foo -q"           "$P"'printf "%s" "$a" | grep -e foo -q'
pipecase 2 "LC_ALL=C grep -q"         "$P"'printf "%s" "$a" | LC_ALL=C grep -q x'
pipecase 2 "command grep -q"          "$P"'printf "%s" "$a" | command grep -q x'
pipecase 2 "a quoted | in the format" "$P"'printf "%s|%s" "$a" "$b" | grep -q x'
pipecase 2 "inside \$(…)"             "$P"'x="got $(printf "%s" "$a" | grep -q x && echo y)"'
pipecase 2 "after &&"                 "$P"'[ -n "$a" ] && printf "%s" "$a" | grep -q x'
pipecase 3 "split over two lines"     "$P"$':\nprintf "%s" "$a" \\\n  | grep -q x'
pipecase 2 "a | that ends the line"   "$P"$'printf "%s" "$a" |\n  grep -q x'
pipecase 1 "no set line"              'f() { printf "%s" "$a" | grep -q x; }'
pipecase 4 "in a case branch"         "$P"$'case "$a" in\n  x|y)\n    echo "$a" | head -1;;\nesac'
pipecase 3 "\$(…) in a heredoc"       "$P"$'cat <<EOF\nit\'s $(echo "$a" | head -1)\nEOF'
pipecase 2 "quoting it cannot follow" "$P"'echo "never closed' "the early-exit pipe scan cannot follow"
pipecase 3 "after [[ … ]]; then"     "$P"$'if [[ $a =~ ^(x|y)$ ]]; then\n  echo "$a" | head -1\nfi'
pipecase 2 "in function f() {"       "$P"'function f() { printf "%s" "$a" | grep -q x; }'
pipecase 3 "a library that turns an option off" $'set +e\nset -- -x\necho "$a" | head -1; set -e'
# any producer, and a group's line is its closing word's, where the pipe is
pipecase 2 "cmd | grep -q"            "$P"'cmd | grep -q x'
pipecase 2 "cmd | tr | grep -m1"      "$P"'cmd | tr a b | grep -m1 x'
pipecase 2 "git log | LC_ALL=C grep -q" "$P"'git log | LC_ALL=C grep -q x'
pipecase 2 "cmd | grep -q in \$(…)"   "$P"'x="got $(cmd | grep -q x && echo y)"'
pipecase 4 "{ …; } | grep -q"         "$P"$'{\n  cmd\n} | grep -q x'
pipecase 4 "done | grep -q"           "$P"$'for a in b; do\n  cmd\ndone | grep -q x'
pipecase 2 "( … ) | grep -q"          "$P"'( cmd ) | grep -q x'
pipecase 3 "( … ) | grep -q over two lines" "$P"$'( cmd\n) | grep -q x'
pipecase 3 "(( … )) | grep -q"        "$P"$':\n(( a > 1 )) | grep -q x'
pipecase 3 "an empty case | grep -q"  "$P"$'case "$a" in\nesac | grep -q x'
pipecase 4 "esac | grep -q"           "$P"$'case "$a" in\n  x) cmd;;\nesac | grep -q x'
pipecase ok "here-string"             "$P"'grep -q x <<<"$a"'
pipecase ok "captured, then a here-string" "$P"'v=$(cmd) && grep -q x <<<"$v"'
pipecase ok "cmd | grep, no early stop" "$P"'cmd | grep x'
pipecase ok "cmd | head -1"           "$P"'cmd | head -1'
pipecase ok "cmd | grep -q, only set -u" $'set -u\ncmd | grep -q x'
pipecase ok "only set -u"             $'set -u\nprintf "%s" "$a" | grep -q x'
pipecase ok "in a comment"            "$P"$'# printf "%s" "$a" | grep -q x\n: # echo "$a" | head -1'
pipecase ok "echo around \$(cmd | head -1)" "$P"'echo "v $(cmd | head -1)"'
pipecase 2 "echo; other | grep -q"    "$P"'echo "$a"; other | grep -q x'
pipecase ok "-q as the pattern of -e"   "$P"'printf "%s" "$a" | grep -e -q'
pipecase ok "a quoted heredoc body"   "$P"$'cat <<\'EOF\'\necho "$a" | head -1\nEOF'
mkdir -p "$TMP/noread/scripts"; echo x > "$TMP/noread/scripts/a.txt"
for l in "with no shell file" "whose only shell file sets just -u"; do
  out=$(CI_GATING_ROOT="$TMP/noread" bash "$LINT" "$FIX/ci-valid.yml" 2>&1) && bad "pipes: a scripts folder $l passed"
  grep -qF "FAIL — the early-exit pipe scan read no shell file" <<<"$out" \
    && say "ok  pipes: a scripts folder $l (rejected)" || bad "pipes: a scripts folder $l: $out"
  echo "set -u" > "$TMP/noread/scripts/a.sh"
done
# the real tree: none of the form, and the scan did read it
out=$(env -u CI_GATING_ALLOW -u CI_GATING_ROOT bash "$LINT" "$ROOT/.github/workflows/ci.yml" 2>&1) \
  || bad "pipes: the real tree is rejected: $out"
n=$(sed -n 's/^check-ci-gating: early-exit pipe scan read \([0-9]*\) .*/\1/p' <<<"$out")
[ "${n:-0}" -ge 130 ] && say "ok  pipes: the real tree, at least 130 files read" \
  || bad "pipes: the scan read '${n:-no count}' files, want at least 130"

[ "$fails" -eq 0 ] || { echo "test-check-ci-gating: $fails failure(s)" >&2; exit 1; }
echo "test-check-ci-gating: OK"
