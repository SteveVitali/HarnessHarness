//! R8.4 (ADR-0458; REQ-LD-114) — the real `hh` binary
//! (`CARGO_BIN_EXE_hh`) with a cleared environment: help needs no kernel,
//! and `hh` finds the `hh-kernel` beside it — from a directory whose path
//! contains a space, and through a symlink to `hh` (the canonical-parent
//! step). This is the v0.1.0 archive layout, which could not reach its
//! own kernel before discovery landed.

mod common;

use std::path::Path;
use std::process::{Command, Output};

use hharness_wire::json::{parse, Json};

/// Run `hh` with a cleared environment: only `PATH=/usr/bin:/bin` and
/// scratch store/workspace roots under `scratch`.
fn hh_clean(hh: &Path, args: &[&str], scratch: &Path) -> Output {
    Command::new(hh)
        .args(args)
        .env_clear()
        .env("PATH", "/usr/bin:/bin")
        .env("HH_STORE_ROOT", scratch.join("store"))
        .env("HH_WORKSPACE_ROOT", scratch.join("ws"))
        .current_dir(scratch)
        .output()
        .expect("spawn hh")
}

fn record(stdout: &[u8]) -> Json {
    let s = String::from_utf8_lossy(stdout);
    let line = s.trim().lines().last().unwrap_or("").to_string();
    parse(&line).unwrap_or_else(|e| panic!("not a record ({e:?}): {s}"))
}

/// T11 — `hh --help` with a cleared environment exits 0 with help text on
/// stdout (no kernel anywhere).
#[test]
fn real_binary_help_needs_no_kernel() {
    let scratch = common::spaced_dir("help");
    for args in [&["--help"][..], &["-h"][..], &["help", "run", "start"][..]] {
        let o = hh_clean(Path::new(env!("CARGO_BIN_EXE_hh")), args, &scratch);
        let out = String::from_utf8_lossy(&o.stdout);
        assert_eq!(o.status.code(), Some(0), "{args:?}: {out}");
        assert!(out.contains("Usage:"), "{args:?}: {out}");
    }
    let o = hh_clean(
        Path::new(env!("CARGO_BIN_EXE_hh")),
        &["--version"],
        &scratch,
    );
    assert_eq!(o.status.code(), Some(0));
    assert_eq!(
        String::from_utf8_lossy(&o.stdout),
        format!("hh {}\n", env!("CARGO_PKG_VERSION"))
    );
    let _ = std::fs::remove_dir_all(scratch.parent().unwrap());
}

/// T10 — `hh` and `hh-kernel` side by side in `dir with space/`: `hh
/// doctor` reaches the sibling kernel (`kernel_resolution.via:"sibling"`),
/// spawned as a single program despite the space. A symlink to that `hh`
/// from another directory still finds it (beside `current_exe()` where the
/// platform resolves the link, else beside its canonical path).
#[test]
fn sibling_kernel_is_discovered() {
    let dir = common::spaced_dir("sibling");
    let hh = dir.join(format!("hh{}", std::env::consts::EXE_SUFFIX));
    let kernel = dir.join(format!("hh-kernel{}", std::env::consts::EXE_SUFFIX));
    common::link_or_copy(Path::new(env!("CARGO_BIN_EXE_hh")), &hh);
    common::link_or_copy(&common::kernel_bin(), &kernel);

    let o = hh_clean(&hh, &["doctor", "--format", "json"], &dir);
    let r = record(&o.stdout);
    assert_eq!(o.status.code(), Some(0), "{}", r.to_canonical_string());
    let p = r.get("payload").unwrap();
    assert_eq!(p.get("connectivity").and_then(Json::as_str), Some("ok"));
    let res = p.get("kernel_resolution").unwrap();
    assert_eq!(res.get("via").and_then(Json::as_str), Some("sibling"));
    let program = res.get("program").and_then(Json::as_str).unwrap_or("");
    assert!(
        program.contains("dir with space") && program.ends_with("hh-kernel"),
        "{program}"
    );

    // Without the sibling and with nothing on PATH: 70, every step named.
    let lonely = common::spaced_dir("lonely");
    let hh2 = lonely.join(format!("hh{}", std::env::consts::EXE_SUFFIX));
    common::link_or_copy(Path::new(env!("CARGO_BIN_EXE_hh")), &hh2);
    let o = hh_clean(&hh2, &["doctor", "--format", "json"], &lonely);
    assert_eq!(o.status.code(), Some(70));
    let r = record(&o.stdout);
    let m = r
        .get("payload")
        .and_then(|p| p.get("message"))
        .and_then(Json::as_str)
        .unwrap_or("");
    assert!(
        m.contains("beside hh (") && m.contains("PATH (2 directories searched)"),
        "{m}"
    );

    #[cfg(unix)]
    {
        // `bin/hh` → `dir with space/hh` (REQ-LD-005: a kernel reached
        // through a symlink under a directory containing a space).
        let bin = lonely.join("bin");
        std::fs::create_dir_all(&bin).unwrap();
        let link = bin.join("hh");
        let _ = std::fs::remove_file(&link);
        std::os::unix::fs::symlink(&hh, &link).unwrap();
        let o = hh_clean(&link, &["doctor", "--format", "json"], &lonely);
        let r = record(&o.stdout);
        assert_eq!(o.status.code(), Some(0), "{}", r.to_canonical_string());
        let res = r
            .get("payload")
            .and_then(|p| p.get("kernel_resolution"))
            .unwrap();
        assert_eq!(res.get("via").and_then(Json::as_str), Some("sibling"));
    }

    // An explicit HH_KERNEL_CMD that does not exist is reported, never
    // replaced by the sibling (explicit values never fall through).
    let o = Command::new(&hh)
        .args(["doctor", "--format", "json"])
        .env_clear()
        .env("PATH", "/usr/bin:/bin")
        .env("HH_KERNEL_CMD", "/nonexistent/hh-kernel")
        .current_dir(&dir)
        .output()
        .unwrap();
    assert_eq!(o.status.code(), Some(70));
    assert!(String::from_utf8_lossy(&o.stdout).contains("HH_KERNEL_CMD"));

    let _ = std::fs::remove_dir_all(dir.parent().unwrap());
    let _ = std::fs::remove_dir_all(lonely.parent().unwrap());
}
