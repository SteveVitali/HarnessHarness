//! Shared helpers for the spawned-process and real-binary CLI tests
//! (REQ-LD-113/114; ADR-0458 D8).

#![allow(dead_code)]

use std::path::{Path, PathBuf};
use std::sync::OnceLock;

/// The test binary's `<target>/<profile>` directory — the deps-parent
/// rule: a test binary lives at `<target>/<profile>/deps/<test>`, so this
/// honours `CARGO_TARGET_DIR`. (The build fallback covers the `debug` and
/// `release` profiles of the host target; an existing kernel is reused.)
pub fn profile_dir() -> PathBuf {
    let exe = std::env::current_exe().expect("current_exe");
    exe.parent()
        .and_then(Path::parent)
        .expect("test binary lives under <target>/<profile>/deps")
        .to_path_buf()
}

/// `hh-kernel` beside the test binary's profile directory. `hh-kernel`
/// belongs to another package, so Cargo does not build it for
/// `cargo test -p hharness-cli`; the fallback builds it with
/// `cargo build -p hharness-kernel` (inheriting `CARGO_TARGET_DIR`).
pub fn kernel_bin() -> PathBuf {
    static KERNEL: OnceLock<PathBuf> = OnceLock::new();
    KERNEL
        .get_or_init(|| {
            let dir = profile_dir();
            let k = dir.join(format!("hh-kernel{}", std::env::consts::EXE_SUFFIX));
            if !k.exists() {
                let cargo = std::env::var("CARGO").unwrap_or_else(|_| "cargo".into());
                let mut cmd = std::process::Command::new(cargo);
                cmd.args(["build", "-p", "hharness-kernel"])
                    .current_dir(PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("../.."));
                if dir.file_name().and_then(|n| n.to_str()) == Some("release") {
                    cmd.arg("--release");
                }
                let st = cmd.status().expect("spawn cargo");
                assert!(st.success(), "cargo build -p hharness-kernel failed");
            }
            assert!(k.exists(), "no hh-kernel at {}", k.display());
            k
        })
        .clone()
}

/// A fresh scratch directory under the target directory (same filesystem
/// as the binaries, so hard links work) whose path contains a space.
pub fn spaced_dir(tag: &str) -> PathBuf {
    let d = profile_dir()
        .join("..")
        .join("hh-cli-tests")
        .join(format!("{}-{tag}", std::process::id()))
        .join("dir with space");
    let _ = std::fs::remove_dir_all(&d);
    std::fs::create_dir_all(&d).expect("create spaced dir");
    d
}

/// Hard-link `src` to `dst`, copying when linking fails (another
/// filesystem); the copy keeps the executable bit.
pub fn link_or_copy(src: &Path, dst: &Path) {
    let _ = std::fs::remove_file(dst);
    if std::fs::hard_link(src, dst).is_err() {
        std::fs::copy(src, dst).expect("copy binary");
    }
}
