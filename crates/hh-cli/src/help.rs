//! Help as terminal chrome (ADR-0458 D1–D3; REQ-LD-101…106): one static
//! command table, the help text rendered from it, and the kernel-free
//! pre-dispatch scan that decides help, `--version` and the pre-dispatch
//! refusals before any kernel spawn or boundary call.
//!
//! [`COMMANDS`] is the single source for help. `dispatch` in `cli.rs`
//! stays a `match` (a table gate would change the `stage_pending`
//! behaviour of unknown verbs of known nouns), and two tests keep the two
//! equal: a forward test (every row reaches a dispatch arm) and a reverse
//! source scan (every literal `(noun, verb)` dispatch pair, including the
//! `lab.rs` leaderboard/profile sub-dispatch verbs, is a row).
//!
//! Help is static: it never asks the kernel what is available. A staged or
//! tier-absent verb still answers with its typed refusal (`stage_pending`,
//! `Unsupported`) when run; help never implies that it succeeds. Every
//! rendered line is ASCII and at most [`WIDTH`] columns (a unit test checks
//! every topic).

use hharness_wire::json::Json;

/// The maximum rendered line width.
pub const WIDTH: usize = 80;

/// The command groups (spec 07 §2.2, extended to every dispatched noun —
/// ADR-0458 D3).
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Group {
    /// Runs and their environments, approvals and bundles.
    RunPlane,
    /// Definitions, registry, experiments, results and analysis.
    Lab,
    /// The program itself: version, diagnostics, configuration, serving.
    Program,
}

impl Group {
    fn title(self) -> &'static str {
        match self {
            Group::RunPlane => "Run plane",
            Group::Lab => "Lab",
            Group::Program => "Program",
        }
    }
}

/// One dispatched `(noun, verb)` — the help row.
#[derive(Debug)]
pub struct CommandHelp {
    /// The noun.
    pub noun: &'static str,
    /// The verb; empty for a single-word command (`version`, `doctor`,
    /// `compact`, `serve`, `acp`), whose operand is positional.
    pub verb: &'static str,
    /// The group the noun is listed under.
    pub group: Group,
    /// The operands after `hh <noun> [<verb>]`.
    pub args: &'static str,
    /// One line.
    pub summary: &'static str,
    /// The owning `hh-embed/1` operation(s) (K-1 traceability); empty when
    /// the command makes no boundary call.
    pub operations: &'static [&'static str],
    /// The verb-specific flags it reads (without `--`).
    pub flags: &'static [&'static str],
}

impl CommandHelp {
    /// `hh <noun> [<verb>] <args>`.
    pub fn synopsis(&self) -> String {
        let mut s = format!("hh {}", self.noun);
        if !self.verb.is_empty() {
            s.push(' ');
            s.push_str(self.verb);
        }
        if !self.args.is_empty() {
            s.push(' ');
            s.push_str(self.args);
        }
        s
    }

    fn to_json(&self) -> Json {
        Json::obj([
            ("noun", Json::str(self.noun)),
            ("verb", Json::str(self.verb)),
            ("synopsis", Json::str(self.synopsis())),
            ("summary", Json::str(self.summary)),
            (
                "operations",
                Json::Arr(self.operations.iter().map(|o| Json::str(*o)).collect()),
            ),
        ])
    }
}

/// The global flags every command accepts.
pub const GLOBAL_FLAGS: &[&str] = &[
    "format",
    "kernel-cmd",
    "attendance",
    "no-input",
    "idempotency-key",
];

/// The single-word commands — the noun is also the verb and the operand
/// is positional (`hh serve help` is an operand, never a help request).
pub const SINGLE_WORD: &[&str] = &["version", "doctor", "compact", "serve", "acp"];

macro_rules! row {
    ($g:ident, $noun:literal, $verb:literal, $args:literal, $summary:literal,
     [$($op:literal),*], [$($flag:literal),*]) => {
        CommandHelp {
            noun: $noun,
            verb: $verb,
            group: Group::$g,
            args: $args,
            summary: $summary,
            operations: &[$($op),*],
            flags: &[$($flag),*],
        }
    };
}

/// Every dispatched `(noun, verb)`, in display order. One row per line group:
/// `row!(group, noun, verb, args, summary, [operations], [flags])`.
#[rustfmt::skip]
pub static COMMANDS: &[CommandHelp] = &[
    // ── run plane ──
    row!(RunPlane, "run", "start", "<definition|ref:...> [prompt|-]",
        "Open a run from a definition and drive it to its result.",
        ["open_session", "submit", "read", "respond_permission"],
        ["definition", "budget", "override", "capability", "approval-mode", "preset",
         "bypass", "async", "defer"]),
    row!(RunPlane, "run", "events", "<run_id>",
        "Export the run's durable events (jsonl: one event per line).",
        ["open_session", "head", "read"], ["from-seq"]),
    row!(RunPlane, "run", "status", "<run_id>",
        "Show the run summary projection.", ["open_session", "project"], []),
    row!(RunPlane, "run", "inspect", "<run_id> [context_view|run_summary|checkpoint]",
        "Project one view of the run.", ["open_session", "project"], ["at-seq", "until-seq"]),
    row!(RunPlane, "run", "resume", "<run_id>",
        "Resume a parked run (the attended loop with --follow).",
        ["open_session", "read", "respond_permission"], ["mode", "takeover", "follow"]),
    row!(RunPlane, "run", "fork", "<run_id> (--at-seq N | --at-event ID)",
        "Fork a child run at a durable point.",
        ["open_session", "fork"], ["at-seq", "at-event", "takeover"]),
    row!(RunPlane, "run", "cancel", "<run_id>",
        "Cancel a run, or one turn with --turn.", ["open_session", "cancel"], ["turn", "takeover"]),
    row!(RunPlane, "run", "amend", "<run_id> budget DIM=CAP[,...]",
        "Amend a parked run's budget (experimental tier).",
        ["open_session", "amend"], ["attestation", "takeover"]),
    row!(RunPlane, "run", "submit", "<run_id> [prompt|-]",
        "Submit a follow-up turn to a resumed run.",
        ["open_session", "submit", "read"], ["takeover"]),
    row!(RunPlane, "run", "export", "<run_id>",
        "Export the run as a bundle.", ["kernel.bundle"], ["out", "sink"]),
    row!(RunPlane, "run", "import", "<path>",
        "Import a bundle; every lifted fact is unverified.",
        ["kernel.import", "kernel.check_completeness"], ["dry-run"]),
    row!(RunPlane, "approval", "list", "<run_id>",
        "List the open asks and the decision trail.", ["open_session", "read"], []),
    row!(RunPlane, "approval", "show", "<run_id> <permission_id>",
        "Show one ask's durable rows.", ["open_session", "read"], []),
    row!(RunPlane, "approval", "respond", "<run_id> <permission_id> <option>",
        "Answer an open ask (idempotent).",
        ["open_session", "respond_permission"], ["cancel", "takeover"]),
    row!(RunPlane, "env", "status", "<run_id>",
        "Show the environment's health and connection info.", ["open_session", "describe"], []),
    row!(RunPlane, "env", "meters", "<run_id>",
        "Show the environment's meters.", ["open_session", "describe"], []),
    row!(RunPlane, "env", "snapshot", "<run_id>",
        "Snapshot the run's environment.", ["open_session", "env.snapshot"], ["takeover"]),
    row!(RunPlane, "env", "derive", "<run_id>",
        "Derive a child environment.",
        ["open_session", "env.derive"], ["mode", "scope", "on-parent-end", "takeover"]),
    row!(RunPlane, "env", "set-phase", "<run_id> <setup|agent|verify>",
        "Switch the environment's declared phase.",
        ["open_session", "env.set_phase"], ["takeover"]),
    row!(RunPlane, "env", "list-detached", "<run_id>",
        "List the run's detached environments.", ["open_session", "read"], []),
    row!(RunPlane, "env", "open", "<run_id>",
        "Provision and attach a new environment.", ["open_session", "env.open"], ["takeover"]),
    row!(RunPlane, "env", "attach", "<run_id>",
        "Reattach a detached environment.", ["open_session", "env.attach"], ["takeover"]),
    row!(RunPlane, "env", "close", "<run_id>",
        "Tear down the run's environment.", ["open_session", "env.close"], ["takeover"]),
    row!(RunPlane, "env", "diff", "<run_id> <snapshot_ref>",
        "Diff a snapshot against the live workspace.", ["open_session", "env.diff"], ["takeover"]),
    row!(RunPlane, "env", "restore", "<run_id> <snapshot_ref>",
        "Restore a snapshot into a fresh workspace.",
        ["open_session", "env.restore"], ["takeover"]),
    row!(RunPlane, "env", "upload", "<run_id> <path>",
        "Upload bytes into a writable root.", ["open_session", "env.upload"], ["takeover"]),
    row!(RunPlane, "env", "download", "<run_id> <path>",
        "Move a readable path's bytes into the blob pool.",
        ["open_session", "env.download"], ["takeover"]),
    row!(RunPlane, "compact", "", "<run_id>",
        "Show the declared-lossy compact view with its loss report.",
        ["open_session", "project"], ["at-seq"]),
    row!(RunPlane, "bundle", "create", "<run_id>",
        "Assemble a run bundle.", ["kernel.bundle"], ["sink"]),
    row!(RunPlane, "bundle", "validate", "<path>",
        "Check a bundle's completeness.", ["kernel.check_completeness"], []),
    row!(RunPlane, "bundle", "reproduce", "<path> --level <R0|R1|R2|R3>",
        "Reproduce a bundle at a stated level.", ["kernel.reproduce"], ["level", "eval-budget"]),
    row!(RunPlane, "bundle", "show", "<path>",
        "Show a bundle's manifest summary.", ["kernel.check_completeness"], []),
    row!(RunPlane, "profile", "register", "<record-file>",
        "Register a model profile or profile test report.",
        ["lab.registry.register"], ["trust-record-ref"]),
    row!(RunPlane, "profile", "list", "",
        "List the registered profiles.", ["lab.registry.query"], []),
    row!(RunPlane, "profile", "show", "<name|version-id>",
        "Show a profile.",
        ["lab.registry.resolve"], ["namespace", "label", "snapshot-id", "version-id"]),
    row!(RunPlane, "profile", "status", "<name|version-id>",
        "Show a profile's registry status.",
        ["lab.registry.resolve"], ["namespace", "label", "snapshot-id", "version-id"]),
    row!(RunPlane, "profile", "report", "<name|version-id>",
        "Show a profile's test report.",
        ["lab.registry.resolve"], ["namespace", "label", "snapshot-id", "version-id"]),
    row!(RunPlane, "fleet", "view", "<run_id>",
        "Show the fleet view projection.", ["fleet.fleet_view"], ["source"]),
    row!(RunPlane, "fleet", "items", "<run_id>",
        "List the fleet's work items.", ["fleet.list"], ["source"]),
    row!(RunPlane, "fleet", "item", "<run_id> <item_id>",
        "Show one work item.", ["fleet.work_item"], ["source"]),
    row!(RunPlane, "fleet", "reconcile", "<run_id>",
        "Run a reconciliation pass over the pinned source.", ["fleet.reconcile"], ["source"]),
    row!(RunPlane, "fleet", "observe", "<run_id>",
        "Observe the pinned source without reconciling.", ["fleet.observe"], ["source"]),
    row!(RunPlane, "fleet", "capabilities", "<run_id>",
        "Probe the source's capabilities.", ["fleet.source_capabilities"], ["source"]),
    row!(RunPlane, "fleet", "records", "<run_id>",
        "Read the source's records.", ["fleet.source_records"], ["source", "state", "native-id"]),
    row!(RunPlane, "fleet", "webhook", "<run_id>",
        "Verify and ingest a signed webhook delivery.",
        ["fleet.webhook_ingress"], ["source", "delivery", "signature", "key"]),
    // ── Lab ──
    row!(Lab, "definition", "plan", "<file>",
        "Plan an assembly (the dry run of apply).", ["lab.assembly.plan"], ["snapshot-id"]),
    row!(Lab, "definition", "apply", "<file>",
        "Apply an assembly and seal the definition.",
        ["lab.assembly.apply", "lab.assembly.plan"],
        ["dry-run", "namespace", "label", "snapshot-id", "supersedes"]),
    row!(Lab, "definition", "diff", "<version-id-a> <version-id-b>",
        "Diff two sealed definitions.", ["lab.assembly.diff"], []),
    row!(Lab, "definition", "explain", "<file>",
        "Attribute an assembly's layers.", ["lab.assembly.explain"], []),
    row!(Lab, "definition", "validate", "<file>...",
        "Validate assembly sources.", ["lab.assembly.validate_batch", "lab.assembly.assemble"], []),
    row!(Lab, "definition", "identity", "<version-id>",
        "Show a sealed definition's identity.", ["lab.assembly.identity"], []),
    row!(Lab, "definition", "compile", "<file|ref:...>",
        "Compile at plan time for the LCD and opacity reports.",
        ["lab.assembly.compile"], ["profile"]),
    row!(Lab, "registry", "catalog", "",
        "Show the registry catalogue.", ["lab.registry.catalog"], ["snapshot-id"]),
    row!(Lab, "registry", "query", "[--field F --op OP --value V]...",
        "Query registry records.", ["lab.registry.query"], ["field", "op", "value", "snapshot-id"]),
    row!(Lab, "registry", "resolve", "<name>",
        "Resolve a name to a version.",
        ["lab.registry.resolve"], ["namespace", "label", "mode", "version-id", "snapshot-id"]),
    row!(Lab, "registry", "register", "<record-file>",
        "Register a record.", ["lab.registry.register"], ["kind", "trust-record-ref"]),
    row!(Lab, "registry", "publish", "<name> --namespace NS --version-id ID",
        "Publish a version under a name.",
        ["lab.registry.publish"], ["namespace", "version-id", "label", "supersedes"]),
    row!(Lab, "registry", "snapshot", "",
        "Cut a registry snapshot.", ["lab.registry.snapshot"], []),
    row!(Lab, "registry", "conformance", "<report-file>",
        "Record a conformance report.", ["lab.registry.record_conformance"], []),
    row!(Lab, "registry", "deprecate", "<name> --namespace NS",
        "Deprecate a name.", ["lab.registry.deprecate"], ["namespace"]),
    row!(Lab, "registry", "yank", "<name> --namespace NS",
        "Yank a name.", ["lab.registry.yank"], ["namespace"]),
    row!(Lab, "registry", "revoke", "<version-id> --reason R",
        "Revoke a version.", ["lab.registry.revoke"], ["reason", "replacement"]),
    row!(Lab, "registry", "lineage", "<version-id>",
        "Show a version's lineage.", ["lab.registry.lineage"], []),
    row!(Lab, "registry", "sameness", "<version-id-a> <version-id-b>",
        "Compare two versions for sameness.", ["lab.registry.sameness"], []),
    row!(Lab, "registry", "verify", "",
        "Check content, snapshot and log integrity.", ["lab.registry.verify"], []),
    row!(Lab, "experiment", "register", "<spec-file>",
        "Register an experiment spec.", ["lab.experiment.register"], ["dry-run"]),
    row!(Lab, "experiment", "expand", "<experiment-id>",
        "Preview the cell and run plan.", ["lab.experiment.expand"], []),
    row!(Lab, "experiment", "open", "<experiment-id>",
        "Open an experiment for execution.", ["lab.experiment.open_experiment"], ["dry-run"]),
    row!(Lab, "experiment", "next", "<experiment-id>",
        "Show the next runnable cell.", ["lab.experiment.next"], ["cell", "run"]),
    row!(Lab, "experiment", "claim", "<experiment-id>",
        "Claim a cell's run plan under a lease.",
        ["lab.experiment.claim"], ["plan", "holder", "subject-holder"]),
    row!(Lab, "experiment", "launch", "<experiment-id>",
        "Launch a claimed run.", ["lab.experiment.launch"], ["plan", "lease"]),
    row!(Lab, "experiment", "settle", "<experiment-id>",
        "Settle a launched run.", ["lab.experiment.settle"], ["plan", "lease", "run", "bundle-id"]),
    row!(Lab, "experiment", "pause", "<experiment-id>",
        "Pause an experiment.", ["lab.experiment.pause"], ["reason", "probe"]),
    row!(Lab, "experiment", "resume", "<experiment-id>",
        "Resume a paused experiment.", ["lab.experiment.resume"], ["reason", "probe"]),
    row!(Lab, "experiment", "close", "<experiment-id>",
        "Close an experiment and return its report.", ["lab.experiment.close"], ["partial"]),
    row!(Lab, "results", "query", "",
        "Query result rows.",
        ["lab.results.query_rows"], ["experiment", "metric", "cell", "run", "limit"]),
    row!(Lab, "results", "row", "<row-id>",
        "Show one result row.", ["lab.results.get_row"], []),
    row!(Lab, "results", "history", "<row-id>",
        "Show a result row's history.", ["lab.results.row_history"], []),
    row!(Lab, "results", "cells", "<design>",
        "Show a design's cells.", ["lab.results.cells"], []),
    row!(Lab, "results", "distribution", "<metric>",
        "Show a metric's distribution.", ["lab.results.distribution"], []),
    row!(Lab, "results", "catalogue", "",
        "Show the results catalogue.", ["lab.results.catalogue"], []),
    row!(Lab, "results", "verify-row", "<row-id>",
        "Verify a result row against the ledger.", ["lab.results.verify_row"], []),
    row!(Lab, "results", "export", "<target>",
        "Export result rows.", ["lab.results.export_rows"], []),
    row!(Lab, "compare", "report", "<params-file>",
        "Analyse a comparison and render its report.",
        ["lab.analysis.analyze", "lab.analysis.render"], []),
    row!(Lab, "compare", "scorecard", "<report-id>",
        "Render a persisted report as a scorecard.", ["lab.analysis.render"], []),
    row!(Lab, "leaderboard", "define", "<params-file|->",
        "Define a leaderboard.", ["lab.leaderboard.define"], []),
    row!(Lab, "leaderboard", "show", "<params-file|->",
        "Show a leaderboard.", ["lab.leaderboard.leaderboard"], []),
    row!(Lab, "leaderboard", "snapshots", "<params-file|->",
        "List a leaderboard's snapshots.", ["lab.leaderboard.snapshots"], []),
    row!(Lab, "leaderboard", "diff", "<params-file|->",
        "Diff two leaderboard snapshots.", ["lab.leaderboard.diff_snapshots"], []),
    row!(Lab, "leaderboard", "publish", "<params-file|->",
        "Publish a leaderboard snapshot.", ["lab.leaderboard.publish"], []),
    row!(Lab, "leaderboard", "retract", "<params-file|->",
        "Retract a leaderboard entry.", ["lab.leaderboard.retract_entry"], []),
    row!(Lab, "participant", "describe", "<name|version-id>",
        "Describe a participant and its capability vector.",
        ["lab.hosting.describe"], ["namespace", "label", "snapshot-id"]),
    row!(Lab, "participant", "probe", "<name|version-id>",
        "Record or drive a participant conformance probe.",
        ["lab.hosting.probe"], ["report", "drive", "probes", "base"]),
    row!(Lab, "participant", "register", "<record-file>",
        "Register a participant record.", ["lab.registry.register"], ["trust-record-ref"]),
    row!(Lab, "participant", "conformance", "<name|version-id>",
        "Show a participant's registered conformance.",
        ["lab.hosting.describe"], ["namespace", "label", "snapshot-id"]),
    row!(Lab, "eval", "catalogue", "",
        "Check the metric catalogue's conformance.", ["lab.eval.catalogue"], []),
    row!(Lab, "eval", "compare", "<params-file>",
        "Compare evaluations.", ["lab.eval.compare"], []),
    row!(Lab, "eval", "scorecard", "<params-file>",
        "Render an evaluation scorecard.", ["lab.eval.render_scorecard"], []),
    row!(Lab, "eval", "equivalence", "<params-file>",
        "Run an equivalence check.", ["lab.eval.equivalence_run"], []),
    row!(Lab, "eval", "loss-report", "<params-file>",
        "Report what a view drops.", ["lab.eval.loss_report"], []),
    row!(Lab, "debt", "evaluate", "<params-file>",
        "Evaluate assumption debt.", ["lab.debt.evaluate"], []),
    row!(Lab, "debt", "index", "<params-file>",
        "Index assumption debt.", ["lab.debt.index"], []),
    row!(Lab, "debt", "report", "<params-file>",
        "Report assumption debt.", ["lab.debt.report"], []),
    row!(Lab, "model", "snapshot-claim", "<params-file>",
        "Record a model snapshot claim.", ["lab.model.snapshot_claim"], []),
    row!(Lab, "model", "regression", "<params-file>",
        "Check a model for regression.", ["lab.model.regression"], []),
    row!(Lab, "analysis", "targets", "<params-file>",
        "Compute component targets.", ["lab.analysis.component_targets"], []),
    row!(Lab, "analysis", "design", "<params-file>",
        "Compute an attribution design.", ["lab.analysis.attribution_design"], []),
    row!(Lab, "lab", "serve", "<bundle-path>",
        "Return the MCP launch binding for a bundle.", ["lab.serve"], []),
    // ── program ──
    row!(Program, "version", "", "",
        "Show the CLI and kernel versions (starts the kernel).", ["hello"], []),
    row!(Program, "doctor", "", "",
        "Check that the kernel starts and negotiates.", ["hello"], []),
    row!(Program, "config", "explain", "",
        "Explain each setting's resolution (no kernel needed).",
        [], ["key", "preset", "approval-mode", "bypass"]),
    row!(Program, "serve", "", "<bundle-path|container>",
        "Serve a bundle or a definition as an ACP or MCP target.",
        ["lab.serve"], ["target", "definition", "profile"]),
    row!(Program, "acp", "", "<definition|ref:...>",
        "Run an ACP agent session over stdio.", ["lab.serve"], ["budget", "profile"]),
];

/// Is `noun` a command noun?
pub fn is_noun(noun: &str) -> bool {
    COMMANDS.iter().any(|c| c.noun == noun)
}

/// Is `noun` a single-word command?
pub fn is_single(noun: &str) -> bool {
    SINGLE_WORD.contains(&noun)
}

/// The row for `(noun, verb)` (`verb` ignored for a single-word noun).
pub fn row(noun: &str, verb: &str) -> Option<&'static CommandHelp> {
    COMMANDS
        .iter()
        .find(|c| c.noun == noun && (c.verb == verb || is_single(noun)))
}

/// What the help request is about.
#[derive(Clone, Copy, Debug)]
pub enum Topic {
    /// `hh help`, `hh --help`.
    Top,
    /// `hh <noun> --help`.
    Noun(&'static str),
    /// `hh <noun> <verb> --help`.
    Verb(&'static CommandHelp),
}

/// The output form a help or `--version` request asked for.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Form {
    /// Human text (the default in both TTY states).
    Text,
    /// One canonical record (`--format json|jsonl`).
    Record,
}

/// The pre-dispatch decision (ADR-0458 D1/D2).
#[derive(Clone, Debug)]
pub enum PreDispatch {
    /// Not a help, version or pre-dispatch refusal — parse and dispatch.
    Proceed,
    /// A help request.
    Help(Topic, Form),
    /// `hh --version` / `hh -V`.
    CliVersion(Form),
    /// Bare `hh` — `invocation_error{code:"usage"}`, help on stderr.
    Usage,
    /// A noun (or help topic) not in the table — `unknown_command`.
    UnknownCommand(String),
    /// A multi-verb noun without a verb — `missing_verb`, noun help on
    /// stderr.
    MissingVerb(&'static str),
}

fn is_flag(tok: &str) -> bool {
    tok.starts_with('-')
}

fn static_noun(noun: &str) -> &'static str {
    COMMANDS
        .iter()
        .find(|c| c.noun == noun)
        .map(|c| c.noun)
        .unwrap_or("")
}

/// Decide the pre-dispatch step for `argv` (`argv[0]` is the program).
///
/// The token rule (ADR-0458 D2): the scan skips the value token of every
/// `value_flags` member given without `=`; `--help` or `-h` anywhere else
/// is a help request; `help` is a request only in noun position or in the
/// verb position of a multi-verb noun. Help takes precedence over every
/// parse error; a help topic naming an unknown noun or verb is
/// `unknown_command`.
pub fn scan(argv: &[String], value_flags: &[&str]) -> PreDispatch {
    let args: &[String] = argv.get(1..).unwrap_or(&[]);
    if args.is_empty() || args[0].is_empty() {
        return PreDispatch::Usage;
    }
    let mut help_flag = false;
    let mut format: Option<&str> = None;
    // The operand tokens (neither a flag nor a flag's value), in order.
    let mut words: Vec<&str> = Vec::new();
    let mut i = 0;
    while i < args.len() {
        let a = args[i].as_str();
        if a == "--help" || a == "-h" {
            help_flag = true;
        } else if !is_flag(a) {
            words.push(a);
        } else if let Some(long) = a.strip_prefix("--") {
            let (name, inline) = match long.split_once('=') {
                Some((n, v)) => (n, Some(v)),
                None => (long, None),
            };
            if name == "format" {
                format = inline.or_else(|| args.get(i + 1).map(String::as_str));
            }
            if inline.is_none() && value_flags.contains(&name) {
                i += 1; // the value token is never a help token
            }
        }
        i += 1;
    }
    let form = match format {
        Some("json") | Some("jsonl") => Form::Record,
        _ => Form::Text,
    };
    let first = args[0].as_str();
    let second = args.get(1).map(String::as_str).filter(|t| !is_flag(t));

    // `hh help [<noun> [<verb>]]`.
    if first == "help" {
        return topic(words.get(1).copied(), words.get(2).copied(), form);
    }
    let multi = is_noun(first) && !is_single(first);
    if help_flag || (multi && second == Some("help")) {
        if is_flag(first) {
            return PreDispatch::Help(Topic::Top, form);
        }
        let verb = if multi {
            second.filter(|v| *v != "help")
        } else {
            None
        };
        return topic(Some(first), verb, form);
    }
    if first == "--version" || first == "-V" {
        return PreDispatch::CliVersion(form);
    }
    if !is_noun(first) {
        return PreDispatch::UnknownCommand(first.to_string());
    }
    if multi && second.is_none() {
        return PreDispatch::MissingVerb(static_noun(first));
    }
    PreDispatch::Proceed
}

fn topic(noun: Option<&str>, verb: Option<&str>, form: Form) -> PreDispatch {
    let Some(noun) = noun else {
        return PreDispatch::Help(Topic::Top, form);
    };
    if !is_noun(noun) {
        return PreDispatch::UnknownCommand(noun.to_string());
    }
    if is_single(noun) {
        return match row(noun, "") {
            Some(r) => PreDispatch::Help(Topic::Verb(r), form),
            None => PreDispatch::UnknownCommand(noun.to_string()),
        };
    }
    match verb {
        None => PreDispatch::Help(Topic::Noun(static_noun(noun)), form),
        Some(v) => match row(noun, v) {
            Some(r) => PreDispatch::Help(Topic::Verb(r), form),
            None => PreDispatch::UnknownCommand(format!("{noun} {v}")),
        },
    }
}

// ── rendering ──────────────────────────────────────────────────────────

/// Greedy word wrap: `first` prefixes the first line, `rest` the others.
fn wrap(out: &mut String, first: &str, rest: &str, words: &str) {
    let mut line = first.to_string();
    let mut empty = true;
    for w in words.split_whitespace() {
        if !empty && line.len() + 1 + w.len() > WIDTH {
            out.push_str(line.trim_end());
            out.push('\n');
            line = rest.to_string();
            empty = true;
        }
        if !empty {
            line.push(' ');
        }
        line.push_str(w);
        empty = false;
    }
    out.push_str(line.trim_end());
    out.push('\n');
}

fn nouns_in(group: Group) -> Vec<&'static str> {
    let mut nouns: Vec<&'static str> = Vec::new();
    for c in COMMANDS.iter().filter(|c| c.group == group) {
        if !nouns.contains(&c.noun) {
            nouns.push(c.noun);
        }
    }
    nouns
}

fn verbs_of(noun: &str) -> Vec<&'static CommandHelp> {
    COMMANDS.iter().filter(|c| c.noun == noun).collect()
}

const EXIT_CLASSES: &str = "0 ok, 64 invocation_error, 65 validation_error, \
66 refused_by_kernel, 67 budget_exhausted, 68 refused, 69 cancelled, \
70 infrastructure_failure, 71 oracle_failure, 72 approval_denied_unattended, \
73 tampered.";

/// The repository front page — its README links the reference and guides.
const DOCS_URL: &str = "https://github.com/SteveVitali/HarnessHarness";

/// The top-level help text.
pub fn top_text() -> String {
    let mut s = String::new();
    s.push_str(&format!(
        "hh {} - the HarnessHarness command-line client\n\n",
        env!("CARGO_PKG_VERSION")
    ));
    s.push_str("Usage: hh <noun> <verb> [args] [flags]\n");
    s.push_str("       hh help [<noun> [<verb>]]\n");
    s.push_str("       hh <noun> [<verb>] --help\n");
    s.push_str("       hh --version\n");
    for g in [Group::RunPlane, Group::Lab, Group::Program] {
        s.push('\n');
        s.push_str(g.title());
        s.push_str(":\n");
        for noun in nouns_in(g) {
            let verbs: Vec<&str> = verbs_of(noun)
                .iter()
                .map(|c| c.verb)
                .filter(|v| !v.is_empty())
                .collect();
            let head = format!("  {noun:<12}");
            let rest = " ".repeat(14);
            if verbs.is_empty() {
                let summary = row(noun, "").map(|r| r.summary).unwrap_or("");
                wrap(&mut s, &head, &rest, summary);
            } else {
                wrap(&mut s, &head, &rest, &verbs.join(" "));
            }
        }
    }
    s.push_str("\nKernel:\n");
    wrap(
        &mut s,
        "  ",
        "  ",
        "hh starts `hh-kernel serve` as a child process. It looks for the \
         kernel in this order: --kernel-cmd, then HH_KERNEL_CMD when it is \
         non-empty, then hh-kernel beside the hh executable (and beside its \
         resolved path), then the first hh-kernel on PATH. A --kernel-cmd or \
         HH_KERNEL_CMD value is never replaced by a later step. Check the \
         choice with: hh config explain --key kernel_cmd",
    );
    s.push_str("\nOutput:\n");
    wrap(
        &mut s,
        "  ",
        "  ",
        "--format human|json|jsonl. The default is human on a terminal; when \
         piped it is json (one record) or jsonl (a stream). Help is text \
         unless --format json or jsonl asks for a typed record.",
    );
    s.push_str("\nExit classes:\n");
    wrap(&mut s, "  ", "  ", EXIT_CLASSES);
    s.push('\n');
    wrap(
        &mut s,
        "",
        "",
        "Help is static. A staged or tier-absent verb answers with a typed \
         refusal (stage_pending, Unsupported); it never fakes success.",
    );
    s.push_str(&format!("\nDocs: {DOCS_URL}\n"));
    s
}

/// The help text for one noun.
pub fn noun_text(noun: &str) -> String {
    let rows = verbs_of(noun);
    if rows.len() == 1 && rows[0].verb.is_empty() {
        return verb_text(rows[0]);
    }
    let mut s = format!("Usage: hh {noun} <verb> [args] [flags]\n\nVerbs:\n");
    for c in &rows {
        let head = format!("  {:<15}", c.verb);
        wrap(&mut s, &head, &" ".repeat(17), c.summary);
    }
    s.push('\n');
    wrap(
        &mut s,
        "",
        "",
        &format!("Run `hh help {noun} <verb>` for a verb's operands, operations and flags."),
    );
    s
}

fn flag_list(flags: &[&str]) -> String {
    flags
        .iter()
        .map(|f| format!("--{f}"))
        .collect::<Vec<_>>()
        .join(" ")
}

/// The help text for one command.
pub fn verb_text(c: &CommandHelp) -> String {
    let mut s = String::new();
    wrap(
        &mut s,
        "Usage: ",
        "         ",
        &format!("{} [flags]", c.synopsis()),
    );
    s.push('\n');
    wrap(&mut s, "", "", c.summary);
    s.push('\n');
    let ops = if c.operations.is_empty() {
        "none - answered without a kernel".to_string()
    } else {
        c.operations.join(", ")
    };
    wrap(&mut s, "Operations (hh-embed/1): ", "  ", &ops);
    if !c.flags.is_empty() {
        wrap(&mut s, "Flags: ", "  ", &flag_list(c.flags));
    }
    wrap(&mut s, "Global flags: ", "  ", &flag_list(GLOBAL_FLAGS));
    s
}

/// The rendered text for a topic.
pub fn text(t: Topic) -> String {
    match t {
        Topic::Top => top_text(),
        Topic::Noun(n) => noun_text(n),
        Topic::Verb(c) => verb_text(c),
    }
}

/// `{topic, usage, commands[]}` — the typed `help` payload.
pub fn payload(t: Topic) -> Json {
    let (topic, usage, rows): (String, String, Vec<&CommandHelp>) = match t {
        Topic::Top => (
            "hh".into(),
            "hh <noun> <verb> [args] [flags]".into(),
            COMMANDS.iter().collect(),
        ),
        Topic::Noun(n) => (
            format!("hh {n}"),
            format!("hh {n} <verb> [args] [flags]"),
            verbs_of(n),
        ),
        Topic::Verb(c) => {
            let topic = if c.verb.is_empty() {
                format!("hh {}", c.noun)
            } else {
                format!("hh {} {}", c.noun, c.verb)
            };
            (topic, format!("{} [flags]", c.synopsis()), vec![c])
        }
    };
    Json::obj([
        ("topic", Json::str(topic)),
        ("usage", Json::str(usage)),
        (
            "commands",
            Json::Arr(rows.iter().map(|c| c.to_json()).collect()),
        ),
    ])
}

#[cfg(test)]
mod tests {
    use super::*;

    fn every_text() -> Vec<String> {
        let mut texts = vec![top_text()];
        let mut nouns: Vec<&str> = COMMANDS.iter().map(|c| c.noun).collect();
        nouns.dedup();
        for n in nouns {
            texts.push(noun_text(n));
        }
        for c in COMMANDS {
            texts.push(verb_text(c));
        }
        texts
    }

    #[test]
    fn every_help_line_fits_80_ascii_columns() {
        for t in every_text() {
            for line in t.lines() {
                assert!(line.is_ascii(), "non-ASCII help line: {line:?}");
                assert!(line.len() <= WIDTH, "{} > {WIDTH}: {line:?}", line.len());
            }
        }
    }

    #[test]
    fn table_rows_are_unique_and_complete() {
        let mut seen = std::collections::BTreeSet::new();
        for c in COMMANDS {
            assert!(
                seen.insert((c.noun, c.verb)),
                "duplicate row {} {}",
                c.noun,
                c.verb
            );
            assert!(!c.summary.is_empty(), "{} {}: no summary", c.noun, c.verb);
            assert_eq!(
                c.verb.is_empty(),
                is_single(c.noun),
                "{} {}",
                c.noun,
                c.verb
            );
        }
        for n in SINGLE_WORD {
            assert!(row(n, "").is_some(), "single-word {n} has no row");
        }
    }

    /// Every flag a help row names is one the parser accepts.
    #[test]
    fn help_flags_are_all_parseable() {
        use crate::cli::{SWITCHES, VALUE_FLAGS};
        for c in COMMANDS {
            for f in c.flags.iter().chain(GLOBAL_FLAGS) {
                let ok = VALUE_FLAGS.contains(f) || SWITCHES.contains(f);
                assert!(
                    ok,
                    "`{}` names --{f}, which the parser rejects",
                    c.synopsis()
                );
            }
        }
    }

    #[test]
    fn top_level_text_names_discovery_formats_exit_classes_and_docs() {
        let t = top_text();
        for needle in [
            "--kernel-cmd",
            "HH_KERNEL_CMD",
            "beside the hh executable",
            "PATH",
            "human|json|jsonl",
            "64 invocation_error",
            "70 infrastructure_failure",
            "stage_pending",
            DOCS_URL,
            "Run plane:",
            "Lab:",
            "Program:",
        ] {
            assert!(t.contains(needle), "{needle:?} missing from top-level help");
        }
    }

    fn argv(a: &[&str]) -> Vec<String> {
        std::iter::once("hh")
            .chain(a.iter().copied())
            .map(String::from)
            .collect()
    }

    const VF: &[&str] = &["format", "definition", "kernel-cmd", "budget"];

    #[test]
    fn token_rule() {
        let is_help = |a: &[&str]| matches!(scan(&argv(a), VF), PreDispatch::Help(..));
        assert!(is_help(&["--help"]));
        assert!(is_help(&["-h"]));
        assert!(is_help(&["help"]));
        assert!(is_help(&["help", "run", "start"]));
        assert!(is_help(&["run", "--help"]));
        assert!(is_help(&["run", "help"]));
        assert!(is_help(&["run", "start", "def", "hi", "--help"]));
        assert!(is_help(&["config", "explain", "-h"]));
        // A value token is never a help token.
        assert!(!is_help(&["run", "start", "--definition", "-h", "hi"]));
        assert!(!is_help(&["run", "start", "--budget", "--help"]));
        // `--help=x` is not a help request (parse keeps flag_conflict).
        assert!(!is_help(&["run", "start", "def", "--help=x"]));
        // `help` is an operand of a single-word command.
        assert!(!is_help(&["serve", "help"]));
        // ...and is not a help request past the verb position.
        assert!(!is_help(&["run", "start", "def", "help"]));
        // Help wins over a parse error later in argv.
        assert!(is_help(&["run", "start", "--bogus", "--help"]));
    }

    /// A short spelling of a decision, for table-driven assertions.
    fn spell(d: PreDispatch) -> String {
        let form = |f: Form| if f == Form::Text { "text" } else { "record" };
        match d {
            PreDispatch::Proceed => "proceed".into(),
            PreDispatch::Help(Topic::Top, f) => format!("help hh {}", form(f)),
            PreDispatch::Help(Topic::Noun(n), f) => format!("help {n} {}", form(f)),
            PreDispatch::Help(Topic::Verb(c), f) => format!("help {} {}", c.synopsis(), form(f)),
            PreDispatch::CliVersion(f) => format!("version {}", form(f)),
            PreDispatch::Usage => "usage".into(),
            PreDispatch::UnknownCommand(p) => format!("unknown {p}"),
            PreDispatch::MissingVerb(n) => format!("missing {n}"),
        }
    }

    #[test]
    fn topics_and_refusals() {
        let cases: &[(&[&str], &str)] = &[
            (&[], "usage"),
            (
                &["help", "run", "start"],
                "help hh run start <definition|ref:...> [prompt|-] text",
            ),
            (&["run", "help"], "help run text"),
            (
                &["doctor", "--help", "--format", "json"],
                "help hh doctor record",
            ),
            // A flag's value is never a help topic.
            (&["help", "run", "--format", "json"], "help run record"),
            (&["warp", "speed"], "unknown warp"),
            (&["help", "warp"], "unknown warp"),
            (&["run", "bogus", "--help"], "unknown run bogus"),
            (&["run"], "missing run"),
            (&["run", "--format", "json"], "missing run"),
            (&["--version"], "version text"),
            (&["-V", "--format", "json"], "version record"),
            // Unknown verbs of known nouns still reach dispatch (stage_pending).
            (&["env", "splice", "run-x"], "proceed"),
            (&["version"], "proceed"),
        ];
        for (args, want) in cases {
            assert_eq!(spell(scan(&argv(args), VF)), *want, "{args:?}");
        }
    }
}
