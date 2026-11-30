//! Kernel discovery (ADR-0458 D4/D5; REQ-LD-107/108): which `hh-kernel`
//! the CLI spawns for binding (b), and how it reports that choice.
//!
//! The order is fixed: `--kernel-cmd` → a non-empty `HH_KERNEL_CMD` →
//! `hh-kernel` beside `current_exe()` → beside `canonicalize(current_exe())`
//! when that parent differs → the first executable `hh-kernel` on `PATH`
//! (read from the injected environment snapshot, never the live process
//! environment). An explicit value (steps 1–2) is final: when it does not
//! spawn, the failure names that source — it never falls through to a
//! discovered kernel (ADR-0261 D1, "never a silent fallback"). Only the
//! packaged default walks the sibling and `PATH` steps.
//!
//! [`resolve`] is a pure function over an injected [`Probe`], so every
//! step is unit-testable without touching the filesystem. Nothing here
//! talks to the kernel (K-2): discovery is terminal plumbing, not a
//! configuration layer (`config explain` keeps its five layers and reports
//! this as an additive `resolution` member).

use std::path::{Path, PathBuf};

use hharness_wire::json::Json;

/// The kernel executable's base name.
pub const KERNEL_NAME: &str = "hh-kernel";

/// `hh-kernel` plus the platform's executable suffix.
pub fn kernel_file_name() -> String {
    format!("{KERNEL_NAME}{}", std::env::consts::EXE_SUFFIX)
}

/// How the kernel program was chosen — the `via` member and the
/// instrument record's `kernel_source`.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Via {
    /// `--kernel-cmd`.
    Flag,
    /// A non-empty `HH_KERNEL_CMD`.
    Environment,
    /// `hh-kernel` beside `current_exe()` or its canonical path.
    Sibling,
    /// The first executable `hh-kernel` on `PATH`.
    Path,
}

impl Via {
    /// The wire spelling.
    pub fn as_str(self) -> &'static str {
        match self {
            Via::Flag => "flag",
            Via::Environment => "environment",
            Via::Sibling => "sibling",
            Via::Path => "path",
        }
    }
}

/// What the CLI spawns.
#[derive(Clone, Debug, PartialEq, Eq)]
pub enum Program {
    /// An explicit command string (`--kernel-cmd` / `HH_KERNEL_CMD`) —
    /// spawned by `ProcessBoundary::spawn`'s rule: an existing file is one
    /// program, otherwise ADR-0261's documented whitespace split applies.
    Command(String),
    /// A discovered executable — always spawned as a single program, so a
    /// path containing a space works (REQ-LD-108).
    Path(PathBuf),
}

impl Program {
    /// The program as recorded (`kernel_cmd`, `resolution.program`).
    pub fn display(&self) -> String {
        match self {
            Program::Command(s) => s.clone(),
            Program::Path(p) => p.display().to_string(),
        }
    }
}

/// One step's state.
#[derive(Clone, Debug, PartialEq, Eq)]
pub enum StepState {
    /// The explicit value is present (steps 1–2) — final.
    Given,
    /// `--kernel-cmd` was not given.
    NotGiven,
    /// The environment variable is absent.
    Unset,
    /// `HH_KERNEL_CMD` is present but empty or blank — treated as unset.
    Empty,
    /// The candidate exists and is executable.
    Found,
    /// The candidate (or every `PATH` candidate) is missing.
    NotFound,
    /// The canonical parent equals the plain parent — nothing new to try.
    SameParent,
    /// The step could not run (`n/a{reason}`).
    Unavailable(&'static str),
}

impl StepState {
    fn wire(&self) -> Json {
        match self {
            StepState::Given => Json::str("given"),
            StepState::NotGiven => Json::str("not_given"),
            StepState::Unset => Json::str("unset"),
            StepState::Empty => Json::str("empty"),
            StepState::Found => Json::str("found"),
            StepState::NotFound => Json::str("not_found"),
            StepState::SameParent => Json::str("same_parent"),
            StepState::Unavailable(reason) => na(reason),
        }
    }
}

/// One consulted step — `{step, state, path?, dirs?}` on the wire.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Step {
    /// `flag` | `environment` | `sibling` | `sibling_canonical` | `path`.
    pub step: &'static str,
    /// What the step found.
    pub state: StepState,
    /// The candidate path the step probed (sibling steps, a `PATH` hit).
    pub path: Option<PathBuf>,
    /// How many `PATH` directories were searched (the `path` step).
    pub dirs: Option<usize>,
}

impl Step {
    fn new(step: &'static str, state: StepState) -> Step {
        Step {
            step,
            state,
            path: None,
            dirs: None,
        }
    }

    fn with_path(mut self, p: PathBuf) -> Step {
        self.path = Some(p);
        self
    }

    /// The `{step, state, path?, dirs?}` record.
    pub fn to_json(&self) -> Json {
        let mut m: Vec<(&'static str, Json)> =
            vec![("step", Json::str(self.step)), ("state", self.state.wire())];
        if let Some(p) = &self.path {
            m.push(("path", Json::str(p.display().to_string())));
        }
        if let Some(n) = self.dirs {
            m.push(("dirs", Json::Int(n as i64)));
        }
        Json::obj(m)
    }

    /// The step's clause in the failure message.
    fn describe(&self) -> String {
        let label = match self.step {
            "flag" => "--kernel-cmd",
            "environment" => "HH_KERNEL_CMD",
            "sibling" => "beside hh",
            "sibling_canonical" => "beside hh's canonical path",
            _ => "PATH",
        };
        let state = match (&self.state, &self.path, self.dirs) {
            (StepState::NotFound, _, Some(1)) => "1 directory searched".into(),
            (StepState::NotFound, _, Some(n)) => format!("{n} directories searched"),
            (StepState::NotFound, Some(p), _) => format!("{}: not found", p.display()),
            (StepState::NotGiven, _, _) => "not given".into(),
            (StepState::Unset, _, _) => "unset".into(),
            (StepState::Empty, _, _) => "empty, treated as unset".into(),
            (StepState::SameParent, _, _) => "same directory".into(),
            (StepState::Unavailable(r), _, _) => format!("n/a: {r}"),
            (StepState::Given, _, _) => "given".into(),
            (StepState::Found, _, _) => "found".into(),
            (StepState::NotFound, None, None) => "not found".into(),
        };
        format!("{label} ({state})")
    }
}

/// A successful resolution — `{program, via, searched}`.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Resolution {
    /// What to spawn.
    pub program: Program,
    /// Which step chose it.
    pub via: Via,
    /// The steps consulted, in order, up to and including the hit.
    pub searched: Vec<Step>,
}

impl Resolution {
    /// The `resolution` / `kernel_resolution` member.
    pub fn to_json(&self) -> Json {
        Json::obj([
            ("program", Json::str(self.program.display())),
            ("via", Json::str(self.via.as_str())),
            ("searched", searched_json(&self.searched)),
        ])
    }
}

/// No kernel found — every step was consulted and missed.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Unresolved {
    /// Every step, in order.
    pub searched: Vec<Step>,
}

impl Unresolved {
    /// `{"n/a":{"reason":"unresolved","searched":[…]}}` (ADR-0169 D2's
    /// typed n/a — never a blank or a guessed program).
    pub fn to_json(&self) -> Json {
        Json::obj([(
            "n/a",
            Json::obj([
                ("reason", Json::str("unresolved")),
                ("searched", searched_json(&self.searched)),
            ]),
        )])
    }

    /// The `infrastructure_failure` message — names every step and its
    /// state, then the remedy.
    pub fn message(&self) -> String {
        let steps: Vec<String> = self.searched.iter().map(Step::describe).collect();
        format!(
            "no {KERNEL_NAME} found: {} — put {KERNEL_NAME} next to hh or on PATH, \
             or set HH_KERNEL_CMD",
            steps.join("; ")
        )
    }

    /// The additive `kernel_search[]` payload member.
    pub fn kernel_search(&self) -> Json {
        searched_json(&self.searched)
    }
}

fn searched_json(steps: &[Step]) -> Json {
    Json::Arr(steps.iter().map(Step::to_json).collect())
}

/// `{"n/a":{"reason":…}}`.
pub fn na(reason: &str) -> Json {
    Json::obj([("n/a", Json::obj([("reason", Json::str(reason))]))])
}

/// The filesystem facts discovery reads — injected so the resolver is a
/// pure function in tests.
pub trait Probe {
    /// Is `p` an existing executable file?
    fn is_executable(&self, p: &Path) -> bool;
    /// `fs::canonicalize(p)`, or `None` when it fails.
    fn canonicalize(&self, p: &Path) -> Option<PathBuf>;
}

/// The real filesystem.
pub struct FsProbe;

impl Probe for FsProbe {
    fn is_executable(&self, p: &Path) -> bool {
        let Ok(meta) = std::fs::metadata(p) else {
            return false;
        };
        if !meta.is_file() {
            return false;
        }
        #[cfg(unix)]
        {
            use std::os::unix::fs::PermissionsExt;
            meta.permissions().mode() & 0o111 != 0
        }
        #[cfg(not(unix))]
        {
            true
        }
    }

    fn canonicalize(&self, p: &Path) -> Option<PathBuf> {
        std::fs::canonicalize(p).ok()
    }
}

/// Resolve the kernel program (the order in the module docs).
///
/// - `flag` — the `--kernel-cmd` value, if given.
/// - `env` — the environment snapshot (`HH_KERNEL_CMD`, `PATH`).
/// - `exe` — `current_exe()`, or `None` when unavailable (in-process
///   tests); the sibling steps then report `n/a{reason}`.
pub fn resolve(
    flag: Option<&str>,
    env: &[(String, String)],
    exe: Option<&Path>,
    probe: &dyn Probe,
) -> Result<Resolution, Unresolved> {
    let lookup = |name: &str| env.iter().find(|(k, _)| k == name).map(|(_, v)| v.as_str());
    let mut searched = Vec::new();

    // 1. --kernel-cmd — explicit, final.
    if let Some(v) = flag {
        searched.push(Step::new("flag", StepState::Given));
        return Ok(Resolution {
            program: Program::Command(v.to_string()),
            via: Via::Flag,
            searched,
        });
    }
    searched.push(Step::new("flag", StepState::NotGiven));

    // 2. HH_KERNEL_CMD — explicit when non-empty, final.
    match lookup("HH_KERNEL_CMD") {
        Some(v) if !v.trim().is_empty() => {
            searched.push(Step::new("environment", StepState::Given));
            return Ok(Resolution {
                program: Program::Command(v.to_string()),
                via: Via::Environment,
                searched,
            });
        }
        Some(_) => searched.push(Step::new("environment", StepState::Empty)),
        None => searched.push(Step::new("environment", StepState::Unset)),
    }

    // 3. Beside current_exe(), then beside its canonical path.
    let name = kernel_file_name();
    match exe {
        None => {
            let na = StepState::Unavailable("current_exe unavailable");
            searched.push(Step::new("sibling", na.clone()));
            searched.push(Step::new("sibling_canonical", na));
        }
        Some(exe) => {
            let parent = exe.parent().map(Path::to_path_buf);
            match &parent {
                Some(dir) => {
                    let cand = dir.join(&name);
                    if probe.is_executable(&cand) {
                        searched
                            .push(Step::new("sibling", StepState::Found).with_path(cand.clone()));
                        return Ok(Resolution {
                            program: Program::Path(cand),
                            via: Via::Sibling,
                            searched,
                        });
                    }
                    searched.push(Step::new("sibling", StepState::NotFound).with_path(cand));
                }
                None => searched.push(Step::new(
                    "sibling",
                    StepState::Unavailable("current_exe has no parent"),
                )),
            }
            match probe
                .canonicalize(exe)
                .and_then(|c| c.parent().map(Path::to_path_buf))
            {
                None => searched.push(Step::new(
                    "sibling_canonical",
                    StepState::Unavailable("canonicalize failed"),
                )),
                Some(cdir) if Some(&cdir) == parent.as_ref() => {
                    searched.push(Step::new("sibling_canonical", StepState::SameParent))
                }
                Some(cdir) => {
                    let cand = cdir.join(&name);
                    if probe.is_executable(&cand) {
                        searched.push(
                            Step::new("sibling_canonical", StepState::Found)
                                .with_path(cand.clone()),
                        );
                        return Ok(Resolution {
                            program: Program::Path(cand),
                            via: Via::Sibling,
                            searched,
                        });
                    }
                    searched
                        .push(Step::new("sibling_canonical", StepState::NotFound).with_path(cand));
                }
            }
        }
    }

    // 4. The first executable hh-kernel on PATH (the snapshot's PATH).
    match lookup("PATH") {
        None | Some("") => searched.push(Step::new("path", StepState::Unset)),
        Some(path) => {
            let mut dirs = 0usize;
            for dir in std::env::split_paths(path) {
                // An empty component would resolve against the cwd — not
                // a declared directory; skip it rather than guess.
                if dir.as_os_str().is_empty() {
                    continue;
                }
                dirs += 1;
                let cand = dir.join(&name);
                if probe.is_executable(&cand) {
                    let mut s = Step::new("path", StepState::Found).with_path(cand.clone());
                    s.dirs = Some(dirs);
                    searched.push(s);
                    return Ok(Resolution {
                        program: Program::Path(cand),
                        via: Via::Path,
                        searched,
                    });
                }
            }
            let mut s = Step::new("path", StepState::NotFound);
            s.dirs = Some(dirs);
            searched.push(s);
        }
    }
    Err(Unresolved { searched })
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::collections::{BTreeMap, BTreeSet};

    /// An injected filesystem: the set of executable paths plus a
    /// canonicalization table.
    #[derive(Default)]
    struct FakeFs {
        exec: BTreeSet<PathBuf>,
        canon: BTreeMap<PathBuf, PathBuf>,
    }

    impl Probe for FakeFs {
        fn is_executable(&self, p: &Path) -> bool {
            self.exec.contains(p)
        }
        fn canonicalize(&self, p: &Path) -> Option<PathBuf> {
            Some(
                self.canon
                    .get(p)
                    .cloned()
                    .unwrap_or_else(|| p.to_path_buf()),
            )
        }
    }

    fn env(pairs: &[(&str, &str)]) -> Vec<(String, String)> {
        pairs
            .iter()
            .map(|(k, v)| (k.to_string(), v.to_string()))
            .collect()
    }

    fn k(dir: &str) -> PathBuf {
        Path::new(dir).join(kernel_file_name())
    }

    #[test]
    fn order_flag_env_sibling_path() {
        let mut fs = FakeFs::default();
        fs.exec.insert(k("/opt/hh"));
        fs.exec.insert(k("/usr/local/bin"));
        let exe = Path::new("/opt/hh/hh");
        let e = env(&[
            ("HH_KERNEL_CMD", "/env/hh-kernel"),
            ("PATH", "/usr/local/bin"),
        ]);

        // 1. the flag wins over everything.
        let r = resolve(Some("/flag/hh-kernel"), &e, Some(exe), &fs).unwrap();
        assert_eq!(r.via, Via::Flag);
        assert_eq!(r.program, Program::Command("/flag/hh-kernel".into()));

        // 2. then a non-empty HH_KERNEL_CMD.
        let r = resolve(None, &e, Some(exe), &fs).unwrap();
        assert_eq!(r.via, Via::Environment);
        assert_eq!(r.program, Program::Command("/env/hh-kernel".into()));

        // 3. then the sibling of current_exe() — before PATH.
        let e = env(&[("PATH", "/usr/local/bin")]);
        let r = resolve(None, &e, Some(exe), &fs).unwrap();
        assert_eq!(r.via, Via::Sibling);
        assert_eq!(r.program, Program::Path(k("/opt/hh")));

        // 4. then PATH.
        let r = resolve(None, &e, Some(Path::new("/elsewhere/hh")), &fs).unwrap();
        assert_eq!(r.via, Via::Path);
        assert_eq!(r.program, Program::Path(k("/usr/local/bin")));
        let steps: Vec<&str> = r.searched.iter().map(|s| s.step).collect();
        assert_eq!(
            steps,
            [
                "flag",
                "environment",
                "sibling",
                "sibling_canonical",
                "path"
            ]
        );
    }

    #[test]
    fn explicit_values_never_fall_through() {
        // The named programs do not exist, yet the resolver returns them:
        // the spawn reports the failure under that source, and the
        // sibling/PATH kernels are never substituted.
        let mut fs = FakeFs::default();
        fs.exec.insert(k("/opt/hh"));
        fs.exec.insert(k("/usr/bin"));
        let exe = Path::new("/opt/hh/hh");
        let e = env(&[("PATH", "/usr/bin")]);
        let r = resolve(Some("/missing/hh-kernel"), &e, Some(exe), &fs).unwrap();
        assert_eq!(r.via, Via::Flag);
        assert_eq!(r.program, Program::Command("/missing/hh-kernel".into()));
        assert_eq!(r.searched.len(), 1);

        let e = env(&[
            ("HH_KERNEL_CMD", "/missing/hh-kernel"),
            ("PATH", "/usr/bin"),
        ]);
        let r = resolve(None, &e, Some(exe), &fs).unwrap();
        assert_eq!(r.via, Via::Environment);
        assert_eq!(r.program, Program::Command("/missing/hh-kernel".into()));
        assert_eq!(r.searched.len(), 2);
    }

    #[test]
    fn empty_env_is_unset() {
        let mut fs = FakeFs::default();
        fs.exec.insert(k("/opt/hh"));
        for blank in ["", "  "] {
            let e = env(&[("HH_KERNEL_CMD", blank)]);
            let r = resolve(None, &e, Some(Path::new("/opt/hh/hh")), &fs).unwrap();
            assert_eq!(r.via, Via::Sibling);
            assert_eq!(r.searched[1].state, StepState::Empty);
        }
    }

    #[test]
    fn sibling_checks_canonical_parent() {
        // `hh` on PATH is a symlink into the release directory; only the
        // canonical parent holds the kernel.
        let mut fs = FakeFs::default();
        fs.exec.insert(k("/opt/hh-0.2.0"));
        fs.canon.insert(
            PathBuf::from("/usr/local/bin/hh"),
            PathBuf::from("/opt/hh-0.2.0/hh"),
        );
        let r = resolve(None, &[], Some(Path::new("/usr/local/bin/hh")), &fs).unwrap();
        assert_eq!(r.via, Via::Sibling);
        assert_eq!(r.program, Program::Path(k("/opt/hh-0.2.0")));
        assert_eq!(r.searched[2].state, StepState::NotFound);
        assert_eq!(r.searched[3].state, StepState::Found);

        // Same parent → the canonical step is skipped, not re-probed.
        let fs = FakeFs::default();
        let u = resolve(None, &[], Some(Path::new("/opt/hh/hh")), &fs).unwrap_err();
        assert_eq!(u.searched[3].state, StepState::SameParent);
    }

    #[test]
    fn failure_names_every_step() {
        let fs = FakeFs::default();
        let e = env(&[("PATH", "/a:/b::/c")]);
        let u = resolve(None, &e, Some(Path::new("/opt/hh/hh")), &fs).unwrap_err();
        let m = u.message();
        for needle in [
            "--kernel-cmd (not given)",
            "HH_KERNEL_CMD (unset)",
            "beside hh (/opt/hh/hh-kernel",
            "beside hh's canonical path (same directory)",
            "PATH (3 directories searched)",
            "put hh-kernel next to hh or on PATH, or set HH_KERNEL_CMD",
        ] {
            assert!(m.contains(needle), "{needle:?} missing from {m}");
        }
        let ks = u.kernel_search().to_canonical_string();
        assert!(ks.contains("\"step\":\"path\""), "{ks}");
        assert!(ks.contains("\"dirs\":3"), "{ks}");
        // No current_exe (the in-process binding): the sibling steps are a
        // typed n/a, never a guessed directory.
        let u = resolve(None, &[], None, &fs).unwrap_err();
        let j = u.to_json().to_canonical_string();
        assert!(j.contains("current_exe unavailable"), "{j}");
        assert!(j.contains("\"reason\":\"unresolved\""), "{j}");
        assert!(u.message().contains("PATH (unset)"), "{}", u.message());
    }
}
