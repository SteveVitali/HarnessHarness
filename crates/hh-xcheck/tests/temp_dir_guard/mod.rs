//! The one temporary-directory guard of this crate's tests (R10.2, ADR-0522): a
//! unique directory, removed on drop, also while a test panics. Bind it before
//! the child processes and stores that use the directory, so that it drops after
//! them. Packages can't share a test module (ADR-0516), so there are copies, to
//! keep in step: `hh-hosting/tests/temp_dir_guard/mod.rs`,
//! `hh-kernel/tests/temp_dir_guard/mod.rs`,
//! `hh-hir/tests/cli_ops.rs` and
//! `hh-tls/tests/r4_5c.rs` (all under `crates/`).

use std::path::{Path, PathBuf};
use std::sync::atomic::{AtomicU64, Ordering};

pub struct TempDirGuard(PathBuf);

impl TempDirGuard {
    pub fn new(tag: &str) -> Self {
        static N: AtomicU64 = AtomicU64::new(0);
        let n = N.fetch_add(1, Ordering::Relaxed);
        let path = std::env::temp_dir().join(format!("{tag}-{}-{n}", std::process::id()));
        // A killed process that had this id may have left one.
        let _ = std::fs::remove_dir_all(&path);
        std::fs::create_dir(&path).unwrap();
        TempDirGuard(path)
    }

    pub fn path(&self) -> &Path {
        &self.0
    }
}

impl Drop for TempDirGuard {
    fn drop(&mut self) {
        let _ = std::fs::remove_dir_all(&self.0);
    }
}
