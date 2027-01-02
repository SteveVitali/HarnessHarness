#!/usr/bin/env bash
# check-ci-gating.sh — the step-mode lint for .github/workflows/ci.yml
# (R4.2a / ADR-0362); plain bash/awk for THIS workflow, not a YAML parser.
#   check-ci-gating.sh <workflow>    all checks, including the readers scan
#   check-ci-gating.sh --readers [<workflow>]
#                                    readers scan only — the same scan the
#                                    full lint runs: the gated scripts are
#                                    collected from <workflow> (default
#                                    .github/workflows/ci.yml), so the gated-
#                                    script allowlist entries are live, not
#                                    stale (R8.5 repair; GATE DECISIONS
#                                    2026-11-30T23:56:16Z runs it beside the
#                                    release-workflow lint)
# Checks: (1) every step after `id: path` carries a gate or a
# `# ci-mode: both — ` comment (the last two are checked by the anchor rule);
# (2) the anchor pair are the job's last two steps, each `if:` exactly the D-B5
# expression; (3) `permissions` has `actions: read`; (4) `push` is main-only;
# (5) `CI_ANCHOR_LISTING` never appears; (6) the readers scan; (7) under
# scripts/, no command is piped into a `grep` that can stop early, and no
# `printf` or `echo` into `head` (R9.19 / ADR-0520, widened by R10.1 /
# ADR-0521) — full lint only, and it has no allowlist.
# Self-test overrides (never set in ci.yml): CI_GATING_ROOT, CI_GATING_ALLOW.
set -euo pipefail

WF="${1:?usage: check-ci-gating.sh <workflow.yml> | --readers}"
ALLOW="${CI_GATING_ALLOW:-scripts/ci/docs-readers.allow}"
fails=0
fail() { echo "check-ci-gating: FAIL — $*" >&2; fails=$((fails + 1)); }

STEP_HINT="if this step reads committed content under docs/ or research/, mark it \`# ci-mode: both — <reason>'; otherwise add \`if: steps.path.outputs.mode != 'fast'\`"
READER_HINT="a gated test or script now reads committed content under docs/ or research/ — never allowlist a real read; move the input out of docs/ and research/, or STOP and ask"
GATE_RE="^steps\.path\.outputs\.mode != 'fast'([[:space:]]*$|[[:space:]]*&& )"
ANCHOR_IF="success() && steps.path.outputs.mode == 'full' && (github.event_name != 'pull_request' || github.event.pull_request.head.repo.full_name == github.repository)"

TMPD=$(mktemp -d); trap 'rm -rf "$TMPD"' EXIT
GATED_SCRIPTS=""

# readers scan — hits are `path:lineno:line`; an allowlist entry is
# `path<TAB>full hit line<TAB># reason` (one literal line; a stale entry fails).
readers_scan() {
  local root="${CI_GATING_ROOT:-$(git rev-parse --show-toplevel)}"
  local hits="$TMPD/hits" ; : > "$hits"
  ( cd "$root" && git grep -n -E '(["/]|^)(\.\./)*(docs|research)(/|"|$)' \
      -- 'crates/**' 'plugins/**' 'foreign/**' 'spikes/**' ) \
    > "$hits" 2>/dev/null || true
  local s
  for s in $GATED_SCRIPTS; do
    grep -nE '(["/=]|[[:space:]]|^)(\.\./)*(docs|research)(/|"|$)' \
      "$root/$s" 2>/dev/null | sed "s|^|$s:|" >> "$hits" || true
  done

  local n=0 entry_path entry_line entry_reason
  local ok_path="$TMPD/ok_path" ok_line="$TMPD/ok_line"
  : > "$ok_path"; : > "$ok_line"
  if [ -f "$ALLOW" ]; then
    while IFS= read -r raw; do
      [ -z "$raw" ] && continue
      n=$((n + 1))
      case "$raw" in
        *$'\t'*$'\t'*) ;;
        *) fail "allowlist line $n is not 'path<TAB>line<TAB># reason' — a \
whole-file entry is never allowed: ${raw:0:60}"; continue;;
      esac
      entry_path=${raw%%$'\t'*}
      entry_reason=${raw##*$'\t'}
      entry_line=${raw#*$'\t'}; entry_line=${entry_line%$'\t'*}
      case "$entry_reason" in '#'*) ;; *) fail "allowlist line $n has no '# reason' field";; esac
      [ -n "$entry_line" ] || { fail "allowlist line $n is a whole-file entry, not one literal line"; continue; }
      if ! grep -qF "$entry_line" "$hits" \
         && grep -qE '\*\*|\*$|^\*' <<<"$entry_line"; then
        fail "allowlist line $n looks like a pattern, not one literal line: ${entry_line:0:60}"
        continue
      fi
      printf '%s\n' "$entry_path" >> "$ok_path"
      printf '%s\n' "$entry_line" >> "$ok_line"
    done < "$ALLOW"
  fi

  local used="$TMPD/used" hit hit_path hit_rest hit_line matched i
  : > "$used"
  while IFS= read -r hit; do
    [ -z "$hit" ] && continue
    hit_path=${hit%%:*}
    hit_rest=${hit#*:}; hit_line=${hit_rest#*:}
    matched=""; i=0
    while IFS= read -r p && IFS= read -r l <&3; do
      i=$((i + 1))
      if [ "$p" = "$hit_path" ] && [ "$l" = "$hit_line" ]; then matched=$i; break; fi
    done < "$ok_path" 3< "$ok_line"
    if [ -z "$matched" ]; then fail "readers scan: $hit — $READER_HINT"
    else echo "$matched" >> "$used"; fi
  done < "$hits"
  i=0
  while IFS= read -r p; do
    i=$((i + 1))
    grep -qx "$i" "$used" || fail "stale allowlist entry: $p"
  done < "$ok_path"

  echo "check-ci-gating: readers scan clean ($(grep -c . "$hits" || true) hit(s), $n allowlisted)"
}

# early-exit pipes (R9.19 / ADR-0520, R10.1 / ADR-0521) — a reader that stops
# early can break the pipe while the producer still writes, and under `pipefail`
# a match then turns into a failure. Any producer is refused before `grep`, and
# printf or echo, which write line by line, also before `head`. Reads the shell
# files under scripts/ that run under `pipefail`, and follows their quoting.
# Limits: the ADRs.
PIPE_HINT="a command is piped into a reader that can stop early (grep with -q, -m, -l or -L; or printf or echo into head), which can break the pipe and fail under pipefail; capture the output first, then use a here-string: if value=\$(command) && grep -q <options> <pattern> <<<\"\$value\""
early_pipes_scan() {
  local root="${CI_GATING_ROOT:-$(git rev-parse --show-toplevel)}" hit
  [ -d "$root/scripts" ] || { echo "check-ci-gating: no scripts/ folder — early-exit pipe scan skipped"; return 0; }
  python3 -I - "$root" > "$TMPD/pipes" <<'PY' || { fail "the early-exit pipe scan did not finish"; return 0; }
import os, re, sys

LEAD = "! { if then elif else while until do coproc".split()
PREFIX = "command builtin env exec nohup time".split()
ASSIGN = re.compile(r"[A-Za-z_]\w*(\[.*?\])?\+?=", re.S)
REDIR = re.compile(r"&>>?|<<<|<<-?|<>|<&|>>|>&|>\||<|>")
STOPS = "quiet silent max-count files-with-matches files-without-match".split()
TAKES = ("regexp", "file", "after-context", "before-context")


class Unread(Exception):
    pass


def simple(w):
    """A command's words without leading keywords, assignments, prefixes."""
    while w:
        if w[0] in LEAD or ASSIGN.match(w[0]):
            w = w[1:]
        elif w[0] == "function":
            w = w[2:]
        elif w[0] in PREFIX:
            took, w = w[0], w[1:]
            while w and w[0].startswith("-"):
                w = w[2 if (took, w[0]) in (("env", "-u"), ("exec", "-a")) else 1:]
        else:
            break
    return w


def stops_early(w, made):
    """`made`: printf or echo is the producer; `head` is refused only then."""
    name = os.path.basename(w[0]) if w else ""
    if name not in ("grep", "egrep", "fgrep"):
        return made and name == "head"
    i = 1
    while i < len(w) and w[i] != "--":
        a, i = w[i], i + 1
        if a.startswith("--"):
            key, eq, _ = a[2:].partition("=")
            if key in TAKES:
                i += not eq
            elif any(n.startswith(key) for n in STOPS):
                return True
        elif a.startswith("-"):
            for j, c in enumerate(a[1:], 2):
                if c in "qmlL":
                    return True
                if c in "ABCDdef":  # takes a value: the rest, or the next word
                    i += j == len(a)
                    break
    return False


class Shell:
    def __init__(self, text, base=1):
        self.t, self.i, self.base = text, 0, base
        self.docs, self.hits, self.sets = [], [], []

    def line(self, i):
        return self.base + self.t.count("\n", 0, i)

    def at(self, s):
        return self.t.startswith(s, self.i)

    def past(self, s, start):
        """Move past the next `s`, or refuse: the quoting does not close."""
        j = self.t.find(s, self.i)
        if j < 0:
            raise Unread(self.line(start))
        self.i = j + len(s)

    def sub(self, text, start, method, *args):
        s = Shell(text, self.line(start))
        s.hits, s.sets = self.hits, self.sets
        getattr(s, method)(*args)

    def tick(self):
        m = re.compile(r"`((?:\\.|[^`\\])*)`", re.S).match(self.t, self.i)
        if not m:
            raise Unread(self.line(self.i))
        self.sub(re.sub(r"\\([`\\$])", r"\1", m.group(1)), self.i, "commands", "")
        self.i = m.end()

    def until(self, end, quoted, literal=False):
        """Text up to `end`; quotes and expansions inside it are followed."""
        start, depth, t = self.i, 0, self.t
        while self.i < len(t):
            c = t[self.i]
            if c == end and not depth:
                self.i += 1
                return
            if c == "\\":
                self.i += 2
            elif c == "$":
                self.dollar(quoted)
            elif c == "`":
                self.tick()
            elif c == '"' and end != '"' and end:
                self.i += 1
                self.until('"', True)
            elif c == "'" and end != '"' and end and not literal:
                self.i += 1
                self.past("'", start)
            else:
                depth += (c == "(") - (c == ")") if end == ")" else 0
                self.i += 1
        if end:
            raise Unread(self.line(start))

    def dollar(self, quoted):
        start = self.i
        self.i += 1
        if self.at("(("):
            self.i += 1
            self.until_arith(start)
        elif self.at("("):
            self.i += 1
            self.commands(")")
        elif self.at("{"):
            m = re.compile(r"\{[!#]?(\w+(\[[^]]*\])?|[@*#?$!-])?(:?[-+=?])?").match(self.t, self.i)
            self.i = m.end()
            self.until("}", quoted, quoted and bool(m.group(3)))
        elif self.at("'") and not quoted:
            m = re.compile(r"'(?:\\.|[^'\\])*'", re.S).match(self.t, self.i)
            if not m:
                raise Unread(self.line(start))
            self.i = m.end()

    def until_arith(self, start):
        """`$((…))`, or `$( (…) … )` when it does not end in `))`."""
        keep = self.i, len(self.hits), len(self.sets)
        self.i += 1
        self.until(")", False)
        if self.at(")"):
            self.i += 1
            return
        self.i = keep[0]
        del self.hits[keep[1]:], self.sets[keep[2]:]
        self.commands(")")

    def word(self, meta=" \t\n;|&()<>"):
        out, t = [], self.t
        while self.i < len(t) and t[self.i] not in meta:
            c, start = t[self.i], self.i
            if c == "\\":
                out.append(t[start + 1:start + 2].strip("\n"))
                self.i += 2
            elif c in "'\"":
                self.i += 1
                self.past("'", start) if c == "'" else self.until('"', True)
                out.append(t[start + 1:self.i - 1] or "\0")
            elif c == "$":
                self.dollar(False)
                out.append("\0")
            elif c == "`":
                self.tick()
                out.append("\0")
            else:
                out.append(c)
                self.i += 1
        return "".join(out)

    def blanks(self, newlines=False):
        skip = re.compile(r"(?:[ \t\r]|\\\n|(?<![^\s;|&()])#[^\n]*%s)*"
                          % (r"|\n" if newlines else ""))
        self.i = skip.match(self.t, self.i).end()

    def redirect(self):
        op = REDIR.match(self.t, self.i).group()
        self.i += len(op)
        self.blanks()
        start = self.i
        target = self.word()
        if op in ("<<", "<<-"):
            raw = self.t[start:self.i]
            self.docs.append((target, op == "<<-", raw != target))

    def heredocs(self):
        docs, self.docs = self.docs, []
        for delim, tabs, literal in docs:
            start = self.i
            while True:
                at = self.i
                if at >= len(self.t):
                    raise Unread(self.line(start))
                end = (self.t.find("\n", at) + 1) or len(self.t) + 1
                row = self.t[at:end - 1]
                self.i = end
                if (row.lstrip("\t") if tabs else row) == delim:
                    break
            if not literal:
                self.sub(self.t[start:at], start, "until", "", True)

    def pattern(self):
        """One case pattern up to its `)`; True when it is `esac` instead."""
        self.blanks(True)
        if re.compile(r"esac\b").match(self.t, self.i):
            self.i += 4
            return True
        self.i += self.at("(")
        self.until(")", False)
        return False

    def commands(self, end, prev=None):
        """Commands up to `end`; `prev` is (line, made) piped into them."""
        opened, words, first, cases, t = self.i, [], self.i, 0, self.t

        def close(piped=False, newline=False):
            nonlocal words, prev
            if words:
                cmd = simple(words)
                if cmd and cmd[0] == "set" or "pipefail" in cmd:
                    self.sets.append(cmd)
                if prev and stops_early(cmd, prev[1]):
                    self.hits.append(prev[0])
                made = cmd and os.path.basename(cmd[0]) in ("printf", "echo")
                prev = (self.line(first), made) if piped else None
            elif not newline:
                prev = None
            words = []

        while True:
            self.blanks()
            if self.i >= len(t):
                close()
                if end or cases:
                    raise Unread(self.line(opened))
                return
            c = t[self.i]
            if c == "\n":
                close(newline=True)
                self.i += 1
                self.heredocs()
            elif c == ")":
                if end != ")":
                    raise Unread(self.line(self.i))
                close()
                self.i += 1
                return
            elif REDIR.match(t, self.i):
                if t[self.i + 1:self.i + 2] == "(":
                    self.i += 2
                    self.commands(")")
                    words.append("\0")
                    continue
                if words and words[-1].isdigit() and t[self.i - 1].isdigit():
                    words.pop()
                self.redirect()
            elif c in ";|&":
                op = re.compile(r";;&|;;|;&|\|\||\|&|&&|.").match(t, self.i).group()
                self.i += len(op)
                close(piped=op in ("|", "|&"))
                if op in (";;", ";&", ";;&") and self.pattern():
                    words, first = ["esac"], self.i - 4
                    cases -= 1
            elif c == "(":
                lead = not simple(words)
                self.i += 1
                if words and t[self.i - 2] == "=":  # an array's value
                    self.blanks(True)
                    while not self.at(")"):
                        if self.i >= len(t):
                            raise Unread(self.line(opened))
                        self.word(" \t\n)")
                        self.blanks(True)
                    self.i += 1
                elif words and re.compile(r"\s*\)").match(t, self.i):  # f ()
                    self.past(")", self.i)
                    words = []
                elif lead and self.at("("):  # ((…))
                    self.until_arith(self.i)
                    first = self.i - 1
                    words.append(")")
                elif lead:
                    self.commands(")", prev)
                    prev, first = None, self.i - 1
                    words.append(")")
                else:
                    self.until(")", False)
            else:
                lead = not simple(words)
                if lead:
                    first = self.i
                w = self.word()
                words.append(w)
                if lead and w == "[[":
                    shut = re.compile(r"\]\](?=[\s;&|)]|$)")
                    self.blanks(True)
                    while not shut.match(t, self.i):
                        if self.i >= len(t):
                            raise Unread(self.line(first))
                        self.word(" \t\n")
                        self.blanks(True)
                    self.i += 2
                elif lead and w == "esac" and cases:
                    cases -= 1
                elif w == "in" and len(simple(words)) == 3 and simple(words)[0] == "case":
                    words = ["esac"] if self.pattern() else []
                    first = self.i - 4 if words else first
                    cases += not words


def unlisted(e):
    raise e


root, seen, read, bad = sys.argv[1], 0, 0, []
for top, dirs, names in os.walk(os.path.join(root, "scripts"), onerror=unlisted):
    dirs.sort()
    for name in sorted(names):
        path = os.path.join(top, name)
        if not os.path.isfile(path):
            continue
        with open(path, "rb") as f:
            text = f.read().decode("utf-8", "replace")
        if not (name.endswith(".sh") or re.match(r"#!.*\b(ba|da|k|z)?sh\b", text)):
            continue
        rel, sh = os.path.relpath(path, root), Shell(text)
        seen += 1
        try:
            sh.commands("")
        except Unread as e:
            bad.append("%s:%s: the early-exit pipe scan cannot follow the quoting here" % (rel, e))
            continue
        # left out: a file that sets options, never `pipefail`, and turns none
        # off (a library that toggles one still runs under its caller's)
        args = [w for c in sh.sets for w in c[1:(c + ["--"]).index("--")]]
        if (any(w[:1] == "-" for w in args) and "pipefail" not in args
                and not any(w[:1] == "+" for w in args)):
            continue
        read += 1
        bad += ["%s:%d: HINT" % (rel, n) for n in sorted(sh.hits)]
if not read:
    bad.append("the early-exit pipe scan read no shell file under scripts/")
print("%d %d" % (read, seen))
print("\n".join(bad))
PY
  while IFS= read -r hit; do
    case "$hit" in  # not ${hit/…}: bash 5.2 expands `&` in its replacement
      *HINT) fail "${hit%HINT}$PIPE_HINT";;
      ?*) fail "$hit";;
    esac
  done < <(sed 1d "$TMPD/pipes")
  echo "check-ci-gating: early-exit pipe scan read $(sed -n '1s/ .*//p' "$TMPD/pipes") shell file(s) under scripts/ ($(sed -n '1s/.* //p' "$TMPD/pipes") found)"
}

READERS_ONLY=0
if [ "$WF" = "--readers" ]; then
  READERS_ONLY=1
  WF="${2:-$(git rev-parse --show-toplevel)/.github/workflows/ci.yml}"
fi
[ -f "$WF" ] || { echo "check-ci-gating: no such file: $WF" >&2; exit 2; }

# split the job's steps: a step starts at `      - `; a `      #` comment line
# outside a block is buffered into `pend` and lands atop the NEXT step's block,
# so a `# ci-mode: both — ` comment marks the step it precedes.
awk -v dir="$TMPD" -v countfile="$TMPD/count" '
  /^      - / {
    if (inblock) close(f)
    inblock=1; n++
    f=sprintf("%s/step%02d", dir, n)
    printf "%s", pend > f; pend=""
    print substr($0, index($0, "- ") + 2) > f
    next
  }
  /^      #/ {
    if (inblock) { close(f); inblock=0 }
    pend = pend substr($0, 7) "\n"; next
  }
  inblock && /^      [^ ]/ { close(f); inblock=0 }
  inblock { print substr($0, 9) > f }
  END { if (inblock) close(f); print n > countfile }
' "$WF"
NSTEPS=$(cat "$TMPD/count")

PATH_STEP=0
for i in $(seq 1 "$NSTEPS"); do
  grep -qE '^id: path$' "$TMPD/step$(printf %02d "$i")" && PATH_STEP=$i
done
step_if()   { awk '/^if:/   { sub(/^if:[[:space:]]*/,   ""); print; exit }' "$1"; }
step_name() { awk '/^name:/ { sub(/^name:[[:space:]]*/, ""); print; exit }' "$1"; }
is_gate() {
  [[ "$1" =~ $GATE_RE ]] || return 1
  case "$1" in *'||'*|*'always()'*|*'!cancelled()'*) return 1;; esac
}

# checks 1 + 2: step modes and the anchor pair
if [ "$PATH_STEP" -gt 0 ]; then
  for i in $(seq $((PATH_STEP + 1)) $((NSTEPS - 2))); do
    b="$TMPD/step$(printf %02d "$i")"; nm=$(step_name "$b"); ie=$(step_if "$b")
    if is_gate "$ie"; then
      while IFS= read -r s; do
        [ -n "$s" ] && GATED_SCRIPTS="$GATED_SCRIPTS $s"
      done <<EOF
$(grep -oE 'scripts/[A-Za-z0-9._/-]+\.sh' "$b" || true)
EOF
    elif grep -qF '# ci-mode: both — ' "$b" || [ "$READERS_ONLY" -eq 1 ]; then
      :
    else
      fail "step '${nm:-step $i}' has neither a gate nor a '# ci-mode: both — ' comment — $STEP_HINT"
    fi
  done
  [ "$READERS_ONLY" -eq 1 ] || for b in "$TMPD/step$(printf %02d $((NSTEPS - 1)))" "$TMPD/step$(printf %02d $NSTEPS)"; do
    [ "$(step_if "$b")" = "$ANCHOR_IF" ] \
      || fail "anchor step '$(step_name "$b")' if: is not exactly the D-B5 anchor expression"
    grep -qi 'anchor' "$b" \
      || fail "the job's last two steps are not the anchor pair"
  done
else
  echo "check-ci-gating: no 'id: path' step — step-mode checks skipped" >&2
fi
if [ "$READERS_ONLY" -eq 1 ]; then
  readers_scan
  [ "$fails" -eq 0 ] || exit 1
  exit 0
fi

# check 3: permissions carries actions: read
perms=$(awk '/^permissions:/ { p=1; next } p && /^[a-z]/ { p=0 } p' "$WF") \
  && grep -qE '^[[:space:]]+actions:[[:space:]]*read[[:space:]]*$' <<<"$perms" \
  || fail "permissions lacks 'actions: read'"

# check 4: push restricted to main
push_ok=$(awk '
  /^  push:/ { p=1; next }
  p && /^  [a-z_]+:/ { p=0 }
  p && /branches:/ {
    if ($0 ~ /branches:[[:space:]]*\[?"?main"?[[:space:]]*\]?[[:space:]]*$/) found=1
    else bad=1
  }
  p && /^    - main$/ { found=1 }
  p && /^    - / && $0 !~ /- main$/ { bad=1 }
  END { print (found && !bad) ? "yes" : "no" }
' "$WF")
[ "$push_ok" = yes ] || fail "push is not restricted to main"

# check 5: the self-test hook never appears in the workflow
if grep -q 'CI_ANCHOR_LISTING' "$WF"; then
  fail "CI_ANCHOR_LISTING appears in the workflow (it is the self-test hook)"
fi

# check 6: readers scan
readers_scan

# check 7: early-exit pipes
early_pipes_scan

[ "$fails" -eq 0 ] || { echo "check-ci-gating: $fails violation(s)" >&2; exit 1; }
echo "check-ci-gating: OK"
