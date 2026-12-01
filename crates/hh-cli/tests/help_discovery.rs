//! R8.4 (ADR-0458) — kernel-free help, `--version`, pre-dispatch
//! refusals, help-table completeness and `config explain` resolution.
//!
//! These tests drive `cli::run` — the binary's own entry — with an
//! unresolvable kernel (`HH_KERNEL_CMD=/nonexistent/hh-kernel`, or no
//! kernel anywhere), so a passing assertion proves the command was
//! answered without a spawn: a spawn attempt would end in
//! `infrastructure_failure`/70. The completeness pair (T6/T7) keeps the
//! static help table equal to `dispatch` in both directions.

use std::collections::BTreeSet;

use hharness_cli::boundary::{Boundary, CliError};
use hharness_cli::cli::{run, run_with, Io};
use hharness_cli::exit_class::ExitClass;
use hharness_cli::help::COMMANDS;
use hharness_cli::invocation::Tty;
use hharness_embed_client_generated::{HelloResult, StreamNotification};
use hharness_wire::json::{parse, Json};

const NO_TTY: Tty = Tty {
    stdin: false,
    stdout: false,
    stderr: false,
};
const ALL_TTY: Tty = Tty {
    stdin: true,
    stdout: true,
    stderr: true,
};

fn argv(args: &[&str]) -> Vec<String> {
    std::iter::once("hh")
        .chain(args.iter().copied())
        .map(String::from)
        .collect()
}

/// `cli::run` with the given environment snapshot and no `current_exe`
/// → `(class, stdout, stderr)`.
fn hh_run(args: &[&str], env: &[(&str, &str)], tty: Tty) -> (ExitClass, String, String) {
    let mut out = Vec::new();
    let mut err = Vec::new();
    let outcome = {
        let mut io = Io {
            tty,
            stdin: None,
            cwd_ref: "cwd:/test".into(),
            principal: "principal:tester".into(),
            kernel_env: env
                .iter()
                .map(|(k, v)| (k.to_string(), v.to_string()))
                .collect(),
            kernel_cmd: "hh-kernel".into(),
            exe_path: None,
            kernel_resolution: None,
            out: &mut out,
            err: &mut err,
            prompt: None,
        };
        run(&argv(args), &mut io)
    };
    (
        outcome.class,
        String::from_utf8(out).unwrap(),
        String::from_utf8(err).unwrap(),
    )
}

/// An unresolvable explicit kernel: any spawn attempt fails with 70.
const NO_KERNEL: &[(&str, &str)] = &[("HH_KERNEL_CMD", "/nonexistent/hh-kernel")];

fn record(stdout: &str) -> Json {
    let line = stdout.trim().lines().last().unwrap_or("");
    parse(line.strip_prefix("result: ").unwrap_or(line))
        .unwrap_or_else(|e| panic!("not a record ({e:?}): {stdout}"))
}

/// T1 (REQ-LD-101; alias REQ-LD-001) — every help form is answered with
/// `ok` and text on stdout, and no kernel is spawned.
#[test]
fn help_is_answered_without_a_kernel() {
    let cases: &[(&[&str], &[&str])] = &[
        (&["--help"], &["Usage:", "run", "start", "Kernel:"]),
        (&["-h"], &["Usage:", "approval", "respond"]),
        (&["help"], &["Usage:", "experiment", "doctor"]),
        (
            &["help", "run"],
            &["Usage: hh run <verb>", "start", "events", "cancel"],
        ),
        (
            &["run", "--help"],
            &["Usage: hh run <verb>", "start", "resume"],
        ),
        (&["run", "help"], &["Usage: hh run <verb>", "start", "fork"]),
        (
            &["run", "start", "--help"],
            &["Usage: hh run start", "open_session"],
        ),
        (
            &["run", "start", "def.json", "hi", "--help"],
            &["Usage: hh run start", "--budget"],
        ),
        (
            &["config", "explain", "-h"],
            &["Usage: hh config explain", "--key"],
        ),
        (&["doctor", "--help"], &["Usage: hh doctor", "hello"]),
        (&["help", "serve"], &["Usage: hh serve", "lab.serve"]),
    ];
    for (args, needles) in cases {
        let (class, out, err) = hh_run(args, NO_KERNEL, NO_TTY);
        assert_eq!(class, ExitClass::Ok, "{args:?}: {out} {err}");
        // (The top-level text lists the class names, so match the record.)
        assert!(
            !out.contains("\"exit_class\":\"infrastructure_failure\""),
            "{args:?}: {out}"
        );
        for n in *needles {
            assert!(out.contains(n), "{args:?}: {n:?} missing from {out}");
        }
        assert!(
            err.is_empty(),
            "{args:?}: help writes nothing to stderr: {err}"
        );
    }
}

/// REQ-LD-101/003 — the same text on stdout, exit 0, in both TTY states.
#[test]
fn help_channel_and_exit_are_tty_independent() {
    for args in [&["--help"][..], &["run", "start", "-h"][..]] {
        let (c1, tty_out, tty_err) = hh_run(args, NO_KERNEL, ALL_TTY);
        let (c2, pipe_out, pipe_err) = hh_run(args, NO_KERNEL, NO_TTY);
        assert_eq!((c1, c2), (ExitClass::Ok, ExitClass::Ok), "{args:?}");
        assert_eq!(
            tty_out, pipe_out,
            "{args:?}: help text differs by TTY state"
        );
        assert!(tty_out.contains("Usage:") && tty_err.is_empty() && pipe_err.is_empty());
    }
}

/// T3 (REQ-LD-101) — `--format json|jsonl` gives exactly one canonical
/// `help` record.
#[test]
fn help_format_json_is_a_typed_record() {
    for fmt in ["json", "jsonl"] {
        for args in [
            vec!["--help", "--format", fmt],
            vec!["help", "run", "--format", fmt],
            vec!["run", "start", "--help", "--format", fmt],
        ] {
            let (class, out, _) = hh_run(&args, NO_KERNEL, ALL_TTY);
            assert_eq!(class, ExitClass::Ok, "{args:?}: {out}");
            assert_eq!(
                out.lines().count(),
                1,
                "{args:?}: exactly one record: {out}"
            );
            let r = record(&out);
            assert_eq!(
                out.trim(),
                r.to_canonical_string(),
                "{args:?}: canonical bytes"
            );
            assert_eq!(r.get("kind").and_then(Json::as_str), Some("result"));
            assert_eq!(r.get("result_kind").and_then(Json::as_str), Some("help"));
            assert_eq!(r.get("exit_class").and_then(Json::as_str), Some("ok"));
            let p = r.get("payload").unwrap();
            assert!(p.get("topic").and_then(Json::as_str).is_some(), "{out}");
            assert!(p.get("usage").and_then(Json::as_str).is_some(), "{out}");
            match p.get("commands") {
                Some(Json::Arr(c)) => {
                    assert!(!c.is_empty(), "{out}");
                    for row in c {
                        for k in ["noun", "verb", "synopsis", "summary", "operations"] {
                            assert!(row.get(k).is_some(), "{k} missing: {out}");
                        }
                    }
                }
                _ => panic!("no commands[]: {out}"),
            }
        }
    }
    // The top-level record lists every table row.
    let (_, out, _) = hh_run(&["--help", "--format", "json"], NO_KERNEL, NO_TTY);
    match record(&out).get("payload").and_then(|p| p.get("commands")) {
        Some(Json::Arr(c)) => assert_eq!(c.len(), COMMANDS.len()),
        _ => panic!("{out}"),
    }
}

/// T4 (REQ-LD-103) — bare `hh` stays `invocation_error`/64 with
/// `code:"usage"` on stdout, a remedy naming `hh help`, and the top-level
/// help on stderr.
#[test]
fn bare_hh_is_a_usage_error_with_help_on_stderr() {
    for tty in [NO_TTY, ALL_TTY] {
        let (class, out, err) = hh_run(&[], NO_KERNEL, tty);
        assert_eq!(class, ExitClass::InvocationError, "{out}");
        assert_eq!(class.code(), 64);
        let r = record(&out);
        assert_eq!(
            out.trim(),
            r.to_canonical_string(),
            "a bare canonical record"
        );
        let p = r.get("payload").unwrap();
        assert_eq!(p.get("code").and_then(Json::as_str), Some("usage"), "{out}");
        assert!(
            p.get("remedy")
                .and_then(Json::as_str)
                .is_some_and(|m| m.contains("hh help")),
            "{out}"
        );
        assert!(err.contains("Usage:") && err.contains("Kernel:"), "{err}");
    }
}

/// T5 (REQ-LD-104) — an unknown noun and a missing verb refuse before
/// any spawn.
#[test]
fn unknown_noun_and_missing_verb_refuse_without_spawn() {
    let (class, out, _) = hh_run(&["warp"], NO_KERNEL, NO_TTY);
    assert_eq!(class, ExitClass::InvocationError, "{out}");
    let p = record(&out).get("payload").cloned().unwrap();
    assert_eq!(
        p.get("code").and_then(Json::as_str),
        Some("unknown_command")
    );
    assert_eq!(p.get("path").and_then(Json::as_str), Some("warp"));

    let (class, out, err) = hh_run(&["run"], NO_KERNEL, NO_TTY);
    assert_eq!(class, ExitClass::InvocationError, "{out}");
    let p = record(&out).get("payload").cloned().unwrap();
    assert_eq!(p.get("code").and_then(Json::as_str), Some("missing_verb"));
    assert_eq!(p.get("path").and_then(Json::as_str), Some("run"));
    assert!(
        err.contains("Usage: hh run <verb>"),
        "noun help on stderr: {err}"
    );

    // A help topic naming an unknown verb is unknown_command, kernel-free.
    let (class, out, _) = hh_run(&["help", "run", "bogus"], NO_KERNEL, NO_TTY);
    assert_eq!(class, ExitClass::InvocationError, "{out}");
    assert!(
        out.contains("unknown_command") && out.contains("hh help"),
        "{out}"
    );

    // Contrast: a real command does try the kernel — and the failure names
    // its explicit source (never a silent fallback).
    let (class, out, _) = hh_run(&["doctor"], NO_KERNEL, NO_TTY);
    assert_eq!(class, ExitClass::InfrastructureFailure, "{out}");
    assert!(out.contains("HH_KERNEL_CMD"), "{out}");
}

// ── completeness (T6/T7) ───────────────────────────────────────────────

/// A boundary that refuses every call — dispatch arms run up to their
/// first boundary call (or argument check) and fail typed.
struct Refusing;

impl Boundary for Refusing {
    fn call(&mut self, method: &str, _: &Json) -> Result<Json, CliError> {
        Err(CliError::Transport(format!("refused {method}")))
    }
    fn poll_frame(&mut self) -> Result<Option<StreamNotification>, CliError> {
        Err(CliError::Transport("refused".into()))
    }
    fn poll_upcall(&mut self) -> Result<Option<(String, Json)>, CliError> {
        Err(CliError::Transport("refused".into()))
    }
    fn hello_result(&self) -> Option<&HelloResult> {
        None
    }
}

/// T6 (REQ-LD-106 forward) — every table row reaches a dispatch arm: none
/// answers `unknown_command` or the unknown-verb `stage_pending`.
#[test]
fn help_table_rows_all_reach_a_dispatch_arm() {
    for c in COMMANDS {
        let mut args = vec![c.noun];
        if !c.verb.is_empty() {
            args.push(c.verb);
        }
        let mut out = Vec::new();
        let mut err = Vec::new();
        let outcome = {
            let mut io = Io {
                tty: NO_TTY,
                stdin: None,
                cwd_ref: "cwd:/test".into(),
                principal: "principal:tester".into(),
                kernel_env: vec![],
                kernel_cmd: "hh-kernel".into(),
                exe_path: None,
                kernel_resolution: None,
                out: &mut out,
                err: &mut err,
                prompt: None,
            };
            run_with(&mut Refusing, &argv(&args), &mut io)
        };
        let code = outcome
            .result
            .get("payload")
            .and_then(|p| p.get("code"))
            .and_then(Json::as_str)
            .unwrap_or("")
            .to_string();
        assert!(
            code != "unknown_command" && code != "stage_pending",
            "help row `{}` reaches no dispatch arm: {}",
            c.synopsis(),
            outcome.result.to_canonical_string()
        );
    }
}

/// The string literals and identifiers of `src`, in order (enough of a
/// lexer for the dispatch `match`).
fn tokens(src: &str) -> Vec<String> {
    let mut out = Vec::new();
    let b = src.as_bytes();
    let mut i = 0;
    while i < b.len() {
        let c = b[i] as char;
        if c == '/' && b.get(i + 1) == Some(&b'/') {
            while i < b.len() && b[i] != b'\n' {
                i += 1;
            }
        } else if c == '"' {
            let start = i;
            i += 1;
            while i < b.len() && b[i] != b'"' {
                if b[i] == b'\\' {
                    i += 1;
                }
                i += 1;
            }
            out.push(src[start..=i].to_string());
            i += 1;
        } else if c.is_ascii_alphanumeric() || c == '_' {
            let start = i;
            while i < b.len() && ((b[i] as char).is_ascii_alphanumeric() || b[i] == b'_') {
                i += 1;
            }
            out.push(src[start..i].to_string());
        } else {
            if !c.is_whitespace() {
                out.push(c.to_string());
            }
            i += 1;
        }
    }
    out
}

fn lit(t: &str) -> Option<&str> {
    t.strip_prefix('"').and_then(|s| s.strip_suffix('"'))
}

/// The body of `fn <name>` in `src`.
fn fn_body<'a>(src: &'a str, name: &str) -> &'a str {
    let at = src
        .find(&format!("fn {name}("))
        .unwrap_or_else(|| panic!("fn {name} not found"));
    let open = at + src[at..].find('{').unwrap();
    let mut depth = 0;
    for (i, ch) in src[open..].char_indices() {
        match ch {
            '{' => depth += 1,
            '}' => {
                depth -= 1;
                if depth == 0 {
                    return &src[open..open + i];
                }
            }
            _ => {}
        }
    }
    panic!("unbalanced fn {name}");
}

/// Every literal `(noun, verb)` dispatch pair: `("n", "v")`,
/// `("n", verb @ ("a" | "b"))`, `("n", _)` (a single-word command), plus
/// the verbs the `lab.rs` sub-dispatchers match for `leaderboard` and
/// `profile`.
fn dispatch_pairs() -> BTreeSet<(String, String)> {
    let cli = include_str!("../src/cli.rs");
    let lab = include_str!("../src/lab.rs");
    let t = tokens(fn_body(cli, "dispatch"));
    let mut pairs = BTreeSet::new();
    let mut sub_dispatched = Vec::new();
    let mut i = 0;
    while i + 3 < t.len() {
        if t[i] == "(" && lit(&t[i + 1]).is_some() && t[i + 2] == "," {
            let noun = lit(&t[i + 1]).unwrap().to_string();
            match t[i + 3].as_str() {
                v if lit(v).is_some() && t.get(i + 4).map(String::as_str) == Some(")") => {
                    pairs.insert((noun, lit(v).unwrap().to_string()));
                }
                "_" => {
                    pairs.insert((noun, String::new()));
                }
                "verb" if t.get(i + 4).map(String::as_str) == Some("@") => {
                    let mut j = i + 6; // past `verb @ (`
                    while t[j] != ")" {
                        if let Some(v) = lit(&t[j]) {
                            pairs.insert((noun.clone(), v.to_string()));
                        }
                        j += 1;
                    }
                }
                "verb" if t.get(i + 4).map(String::as_str) == Some(")") => {
                    if noun == "leaderboard" || noun == "profile" {
                        sub_dispatched.push(noun);
                    }
                }
                _ => {}
            }
        }
        i += 1;
    }
    assert_eq!(
        sub_dispatched,
        ["leaderboard", "profile"],
        "sub-dispatch nouns moved"
    );
    for (noun, f) in [
        ("leaderboard", "cmd_leaderboard"),
        ("profile", "cmd_profile"),
    ] {
        // Top-level match arms: `"verb" =>` or `"a" | "b" =>` at line start.
        for line in fn_body(lab, f).lines() {
            let l = line.trim_start();
            if !l.starts_with('"') || !l.contains("=>") {
                continue;
            }
            let head = &l[..l.find("=>").unwrap()];
            for alt in head.split('|') {
                if let Some(v) = lit(alt.trim()) {
                    pairs.insert((noun.to_string(), v.to_string()));
                }
            }
        }
    }
    pairs
}

/// T7 (REQ-LD-106 reverse) — every literal dispatch pair is a table row,
/// and the table names nothing dispatch lacks.
#[test]
fn dispatch_literals_are_all_in_the_help_table() {
    let pairs = dispatch_pairs();
    assert!(pairs.len() > 100, "the scan found too little: {pairs:?}");
    let table: BTreeSet<(String, String)> = COMMANDS
        .iter()
        .map(|c| (c.noun.to_string(), c.verb.to_string()))
        .collect();
    let missing: Vec<_> = pairs.difference(&table).collect();
    assert!(
        missing.is_empty(),
        "dispatch pairs with no help row: {missing:?}"
    );
    let extra: Vec<_> = table.difference(&pairs).collect();
    assert!(
        extra.is_empty(),
        "help rows with no literal dispatch pair: {extra:?}"
    );
}

// ── config explain + --version ─────────────────────────────────────────

/// T12 (REQ-LD-109; U2's three assertions) — `config explain` answers
/// without a kernel, keeps its layers byte-stable and adds `resolution`.
#[test]
fn config_explain_reports_resolution_without_a_kernel() {
    // No kernel anywhere: no flag, no HH_KERNEL_CMD, an empty PATH dir.
    let env = [("PATH", "/nonexistent-hh-dir")];
    let (class, out, _) = hh_run(
        &[
            "config",
            "explain",
            "--key",
            "kernel_cmd",
            "--format",
            "json",
        ],
        &env,
        NO_TTY,
    );
    assert_eq!(class, ExitClass::Ok, "{out}");
    let p = record(&out).get("payload").cloned().unwrap();
    assert_eq!(
        p.get("precedence").and_then(Json::as_str),
        Some("session > environment > project > user > packaged")
    );
    let k = match p.get("keys") {
        Some(Json::Arr(k)) if k.len() == 1 => k[0].clone(),
        _ => panic!("{out}"),
    };
    assert_eq!(k.get("effective").and_then(Json::as_str), Some("hh-kernel"));
    assert_eq!(k.get("source").and_then(Json::as_str), Some("packaged"));
    let na = k
        .get("resolution")
        .and_then(|r| r.get("n/a"))
        .unwrap_or_else(|| panic!("resolution n/a: {out}"));
    assert_eq!(na.get("reason").and_then(Json::as_str), Some("unresolved"));
    assert!(
        matches!(na.get("searched"), Some(Json::Arr(s)) if s.len() == 5),
        "{out}"
    );

    // An explicit flag resolves (via flag) without being spawned.
    let (class, out, _) = hh_run(
        &[
            "config",
            "explain",
            "--key",
            "kernel_cmd",
            "--kernel-cmd",
            "/x/hh-kernel",
            "--format",
            "json",
        ],
        &env,
        NO_TTY,
    );
    assert_eq!(class, ExitClass::Ok, "{out}");
    let s = out.trim();
    assert!(s.contains("\"effective\":\"/x/hh-kernel\""), "{s}");
    assert!(s.contains("\"source\":\"session\""), "{s}");
    assert!(
        s.contains("\"resolution\":{\"program\":\"/x/hh-kernel\""),
        "{s}"
    );
    assert!(s.contains("\"via\":\"flag\""), "{s}");

    // Human: aligned summary on stderr, result line unchanged on stdout.
    let (class, out, err) = hh_run(&["config", "explain"], &env, ALL_TTY);
    assert_eq!(class, ExitClass::Ok, "{out}");
    assert!(out.starts_with("result: {"), "{out}");
    assert!(err.contains("kernel_cmd "), "{err}");
    assert!(
        err.contains("kernel_cmd.resolution  n/a (unresolved)"),
        "{err}"
    );
}

/// T14 (REQ-LD-110) — `hh --version`/`-V` is kernel-free.
#[test]
fn cli_version_flag_is_kernel_free() {
    for flag in ["--version", "-V"] {
        let (class, out, err) = hh_run(&[flag], NO_KERNEL, NO_TTY);
        assert_eq!(class, ExitClass::Ok, "{out} {err}");
        assert_eq!(out, format!("hh {}\n", env!("CARGO_PKG_VERSION")));
    }
    let (class, out, _) = hh_run(&["--version", "--format", "json"], NO_KERNEL, ALL_TTY);
    assert_eq!(class, ExitClass::Ok, "{out}");
    let r = record(&out);
    assert_eq!(out.trim(), r.to_canonical_string());
    assert_eq!(
        r.get("result_kind").and_then(Json::as_str),
        Some("cli_version")
    );
    assert_eq!(
        r.get("payload")
            .and_then(|p| p.get("version"))
            .and_then(Json::as_str),
        Some(env!("CARGO_PKG_VERSION"))
    );
}

/// An unresolved packaged default is `infrastructure_failure`/70 whose
/// message names every step, plus the additive `kernel_search[]`
/// (REQ-LD-107; alias REQ-LD-004).
#[test]
fn unresolved_kernel_names_every_step() {
    let (class, out, _) = hh_run(&["doctor"], &[("PATH", "/nonexistent-hh-dir")], NO_TTY);
    assert_eq!(class, ExitClass::InfrastructureFailure, "{out}");
    assert_eq!(class.code(), 70);
    let p = record(&out).get("payload").cloned().unwrap();
    let m = p.get("message").and_then(Json::as_str).unwrap_or("");
    for needle in [
        "--kernel-cmd (not given)",
        "HH_KERNEL_CMD (unset)",
        "beside hh (n/a: current_exe unavailable)",
        "PATH (1 directory searched)",
        "set HH_KERNEL_CMD",
    ] {
        assert!(m.contains(needle), "{needle:?} missing: {m}");
    }
    assert!(
        matches!(p.get("kernel_search"), Some(Json::Arr(s)) if s.len() == 5),
        "{out}"
    );
}
