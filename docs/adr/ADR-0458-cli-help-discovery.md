# ADR-0458: CLI help pseudo-command, kernel discovery and spawn rule (AR-03)

- **Status:** Accepted — register row AR-03 in the ratified launch spec (canonical v1.0, Q-L74; spec §7.4). The engineering forms below are R8.4's.
- **Date:** 2026-11-30
- **Ticket:** R8.4 (manifest 349, R8-CLI)
- **Requirement ids:** REQ-LD-101, REQ-LD-102, REQ-LD-103, REQ-LD-104, REQ-LD-105, REQ-LD-106, REQ-LD-107, REQ-LD-108, REQ-LD-109, REQ-LD-110, REQ-LD-112, REQ-LD-113, REQ-LD-114, REQ-LD-115, REQ-LD-116 (aliases REQ-LD-001…009)
- **Spec:** `docs/launch-spec.md` §5.1, §5.2, §7.1 row R8.4, §7.2.2 row 349, §7.4 row AR-03; note 54 F1–F8 (`docs/design/54_cli-release-design.md`), note 53 F1–F7
- **Amends / extends (by this dated record, never by rewrite):** ADR-0261 D1 (the `--kernel-cmd`/`HH_KERNEL_CMD` whitespace split and "never a silent fallback") and ADR-0169 D2 (output formats and channels)
- **Rung (ADR-0024 obligation):** C0 — `hharness-cli` surface only. No `hh-embed/1` schema, generated client, schema hash or kernel behaviour changes; every new output member is additive under K-3, and the instrument record stays opaque `Json` in the schema.

## Context

Note 53 executed the v0.1.0 CLI and found four defects at the terminal edge (D1 F1–F7):

1. Every help form spawned the kernel first. `hh --help` without a kernel ended in
   `infrastructure_failure`/70; with one, it was a usage error/64 whose text covered 4 of 24 nouns.
2. `hh run start <def> hi --help` executed the command — `--help` was a declared switch that nothing read.
3. The v0.1.0 release archive puts `hh` and `hh-kernel` side by side, yet `hh doctor` run from that
   directory failed with `spawn hh-kernel: No such file or directory`. The CLI tried only `--kernel-cmd`,
   `HH_KERNEL_CMD` and `hh-kernel` on `PATH`.
4. `HH_KERNEL_CMD="/dir with space/hh-kernel"` failed, because ADR-0261 D1 splits the command string on
   whitespace. `config explain` also spawned a kernel it never called, so a discovery failure could not be
   diagnosed, and `version`/`doctor` ignored `--format`.

Note 54 (D2 F1–F8) designed the fix. This ADR records the decisions R8.4 implemented.

## Decision

1. **Help is terminal chrome, answered before the spawn (D1).** One pre-dispatch step,
   `cli::pre_dispatch`, runs first in both `run()` and `run_with()`. It answers `hh help [<noun> [<verb>]]`,
   `hh --help`, `hh -h`, `hh <noun> --help|-h|help` and `hh <noun> <verb> … --help|-h` before any kernel
   spawn or boundary call. **Channel and exit:** help prints human text on **stdout** with exit class `ok`
   (0), whether or not stdout is a TTY, so `hh --help | less` and agents reading a pipe both work. This
   extends ADR-0169 D2: help is not a command result, so the non-TTY `json` default does not apply to it.
   **Format:** `--format json|jsonl` instead emits exactly one canonical record,
   `{kind:"result", result_kind:"help", exit_class:"ok", payload:{topic, usage, commands[]}}`, where each
   command is `{noun, verb, synopsis, summary, operations}`. The record is additive under K-3 and gives agents
   a machine-readable command catalogue. Help has no colour, pager or terminal-width logic.

2. **The token rule (D2).** The pre-scan walks `argv[1..]` and skips the value token of every `VALUE_FLAGS`
   member given without `=`. `--help` or `-h` anywhere else is a help request. `--help=…` is not a request; it
   keeps its `flag_conflict`. `help` is a request only in noun position, or in the verb position of a
   multi-verb noun; for a single-word command (`version`, `doctor`, `compact`, `serve`, `acp`) it stays an
   operand, so `hh serve help` is not reinterpreted. Help wins over every other parse error. The exception is
   a topic that names an unknown noun or verb, which is `invocation_error`/`unknown_command` (64) with a remedy
   naming `hh help`, and no spawn. **The `-h` narrowing:** a positional or prompt literally equal to `-h` can
   no longer be passed. The `-` stdin sentinel (ADR-0169 D4) remains the route for arbitrary prompt text. We
   chose this over accepting `-h` only at `argv[1..=2]` because "help anywhere" is the clig convention and the
   simpler rule to state.

3. **Pre-dispatch refusals and the help table (D3).** Bare `hh` stays `invocation_error`/64 with
   `code:"usage"` as a canonical record on stdout. Its remedy names `hh help`, and the top-level help text goes
   to stderr in both TTY states. A script that calls `hh` with an empty variable therefore still fails. A noun
   not in the table is `unknown_command`/64 at path `<noun>`. A multi-verb noun without a verb is
   `missing_verb`/64, with the noun's help on stderr. Unknown verbs of known nouns still reach `dispatch`, so
   `env splice` keeps its `stage_pending` refusal; we added no verb-level gate.
   **Content:** help comes from one static table, `crates/hh-cli/src/help.rs` `COMMANDS`, with one row per
   dispatched `(noun, verb)`. Each row carries the synopsis, a one-line summary, the owning `hh-embed/1`
   operation(s) and the flags read. **Grouping:** the run-plane, Lab and program groups follow spec 07 §2.2.
   Nouns that §2.2 does not name are placed here: `compact` and `fleet` go with the run plane; `eval`, `debt`,
   `model`, `analysis` and `lab` go with the Lab. **Top-level text:** it also gives the discovery order, the
   output formats, the exit-class numerals and the docs URL, and states that staged or tier-absent verbs
   answer with typed refusals. Every line is ASCII and at most 80 columns.
   **Completeness:** `dispatch` stays a `match`. Tests keep it equal to the table in both directions: a forward
   test checks that every row reaches an arm, and a reverse source scan checks that every literal
   `(noun, verb)` pair, plus the `lab.rs` leaderboard and profile verbs, is a row. A third test checks that
   every flag a row names is one the parser accepts.

4. **Kernel discovery order (D4) — amends ADR-0261 D1.** The order is: `--kernel-cmd`, then a non-empty
   `HH_KERNEL_CMD`, then `hh-kernel` beside `current_exe()`, then beside `canonicalize(current_exe())` when
   that parent differs, then the first executable `hh-kernel` on `PATH` read from the environment snapshot.
   **Explicit values are final.** When a `--kernel-cmd` or `HH_KERNEL_CMD` value does not spawn, the failure
   is `infrastructure_failure` naming that source, and no discovered kernel replaces it. ADR-0261's "never a
   silent fallback" is preserved. An empty `HH_KERNEL_CMD` counts as unset. **When nothing is found:** the
   result is `infrastructure_failure`/70, the unchanged class. Its message names every step and its state, and
   an additive `payload.kernel_search[]` carries the same facts. The resolver (`crates/hh-cli/src/kernel.rs`)
   is a pure function over an injected filesystem probe. `main.rs` no longer pre-resolves `HH_KERNEL_CMD`.
   `Io` gains `exe_path` and `kernel_resolution`, and `Io.kernel_cmd` becomes the resolved program.
   **Security:** running a sibling binary trusts the directory that holds `hh`. That is no wider than trusting
   `hh` itself or `PATH`. The sibling step comes before `PATH` because the sibling is the same release, while
   `PATH` may hold another version that the schema-hash check would refuse.

5. **Spawn rule (D5) — amends ADR-0261 D1.** `ProcessBoundary::spawn(&str)` spawns a string that names an
   existing file as a single program, so a path containing a space works. Otherwise ADR-0261's documented
   whitespace split applies, which keeps a `HH_KERNEL_CMD="prog arg"` user working. A new
   `ProcessBoundary::spawn_program(&Path, prefix_args, env)` never splits; every discovered kernel uses it.

6. **Reporting (D6).** `config explain` keeps its five layers, its pinned precedence string
   `session > environment > project > user > packaged` and its existing members byte-stable. Its `kernel_cmd`
   entry adds `resolution`: either `{program, via, searched[]}` or
   `{"n/a":{"reason":"unresolved","searched":[…]}}`. Discovery resolves the packaged default; it is not a
   sixth configuration layer. `run()` answers `config explain` over a `NoKernel` boundary, which refuses every
   call, so the command is kernel-free. `doctor` adds `kernel_resolution`, which is
   `n/a{reason:"not spawned by this invocation"}` over a boundary it did not spawn. The instrument record
   stores the resolved program as `kernel_cmd` (the packaged default `hh-kernel` over a boundary `run()` did
   not spawn, as before), and an added `kernel_source` gives its `via`. `kernel_source` appears only when
   `run()` spawned the kernel, so in-process records are unchanged. **Privacy:** the record may now hold
   an absolute local path. That is not a new class of data: `cwd_ref` already holds the absolute cwd, and the
   documented `HH_KERNEL_CMD="$PWD/…"` usage already recorded one.

7. **Version and human output (D7) — extends ADR-0169 D2.** `hh --version` and `-V` print `hh <version>`
   without a kernel. Under `--format json|jsonl` they print a typed `result_kind:"cli_version"` record
   instead. `hh version` keeps its kernel-facts contract. `version` and `doctor` honour an explicit
   `--format`. In `human` format, `doctor`, `version` and `config explain` write aligned `key  value` summaries
   to **stderr**, the messaging channel. The final stdout line keeps its form, `result: <canonical record>`, and
   the summaries add nothing to `json`/`jsonl` output (the records differ only by the additive members of D6).
   `n/a{reason}` renders as `n/a (reason)`, distinct from `0` and blank.

8. **Tests (D8).** Spawned-process tests locate `hh-kernel` by the test binary's deps-parent rule
   (`<target>/<profile>/deps/<test>` → `<target>/<profile>/hh-kernel`), which honours `CARGO_TARGET_DIR`.
   When it is missing they build it with `cargo build -p hharness-kernel`. Real-binary tests
   (`CARGO_BIN_EXE_hh`) cover kernel-free help and sibling discovery from a directory whose path contains a
   space, with a cleared environment. The symlinked-`hh` case is covered as well.

## Consequences

- The v0.1.0 archive defect is fixed for every later release: an archive's `hh` reaches its own `hh-kernel`
  with no configuration, and a `cargo install` route that puts both binaries in `~/.cargo/bin` works the same
  way. The v0.1.0 binaries keep the old behaviour, and the getting-started guide says so.
- Help can no longer execute a command. `run start <def> hi --help` makes zero boundary calls.
- A literal `-h` positional is no longer accepted (decision 2).
- Bare `hh`'s stdout record changes only its `remedy` text; its class, code and channel are unchanged.
  `unknown_command` now comes from the pre-dispatch step, so its `path` is `<noun>` (e.g. `warp`), where it
  used to be `<noun> <verb>`.
- The help table is a second place that names commands. The two completeness tests make any drift fail.
  Help text is static by design, and the table holds no run-time availability claims.
- `Io` gains two public fields and `run()` no longer reads `Io.kernel_cmd` as an input (it now resolves
  the kernel itself). For a library caller of the published 0.1.0 `hharness-cli` this is a breaking API
  change; it ships with the 0.2.0 version bump (R8.5/R8.26).
- No schema, generated-client, wire or kernel change: K-1…K-3 and N-1 hold. Help makes no boundary call and
  has no ledger effect, and an explicit help request is not a catch-all.

## Alternatives considered

- **Help on stderr, or help as `invocation_error`.** Rejected: `hh --help | less` and agents reading a pipe
  would get nothing, and success would read as failure (note 54 F1).
- **Help exit 0 for bare `hh`.** Rejected: a script that calls `hh` with an empty variable would silently
  succeed.
- **A verb-level table gate in `dispatch`.** Rejected: it would turn `stage_pending` refusals for unknown verbs
  of known nouns into `unknown_command`, which `env_unsupported_verbs_refuse_stage_pending` pins.
- **Dropping ADR-0261's whitespace split.** Rejected: it is a documented contract. The existing-file rule
  keeps the split for command strings and fixes paths.
- **A sixth `config explain` layer `discovered`.** Rejected: it would change the pinned precedence string and
  present discovery as configuration.
- **`PATH` before the sibling.** Rejected: `PATH` may hold a different release, which the schema-hash check
  refuses, while the sibling is the same release.
- **Accepting `-h` only at `argv[1..=2]`.** Rejected: it is a harder rule to state and to remember, and
  `-h` after a verb would then run the command.

## Revisit trigger

- `hh completion` (ADR-0167 D2) is implemented. It should be generated from the same `COMMANDS` table, which
  this ADR then extends.
- A command gains a dynamically built verb that the reverse source scan cannot see. The completeness test must
  then move to a structured dispatch table.
- Windows becomes a release target. `current_exe()` symlink semantics and `EXE_SUFFIX` then need executed
  evidence.
- A downstream consumer is found that depends on help being a usage error, or on the `unknown_command` path
  shape `<noun> <verb>`.
