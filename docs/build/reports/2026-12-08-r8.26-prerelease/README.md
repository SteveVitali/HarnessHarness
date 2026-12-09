# R8.26 pre-release evidence at the 0.2.0 bump

Recorded by R8.26 (claude-code/claude-opus-5-5/subagent) on 2026-12-08 for REQ-LD-122 and REQ-LD-128, their merged-with aliases REQ-LD-020, REQ-LD-021 and REQ-LD-023, and R8.5's verify legs REQ-LD-022, REQ-LD-121 and REQ-LD-126. Each run is at the bump commit `9a503db4`, the last code change before the tag; the crate manifests, `Cargo.toml` and `Cargo.lock` were clean in the build worktree for every run (`git status --porcelain -- crates Cargo.toml Cargo.lock` empty). Run ledger: `docs/build/runs/R8.26.md`.

| file | what | result |
|---|---|---|
| `bump.log` | `bash scripts/bump-version.sh 0.1.0 0.2.0` (run at `0be849ce`, whose `Cargo.toml`, `Cargo.lock` and `crates/` are byte-equal to `9a503db4`'s; the commit was re-applied after a review fix to the earlier script commit) | 423 path-dependency requirements in 53 manifests plus `[workspace.package]`, cross-checked against `cargo metadata`; `Cargo.lock` 55 workspace entries 0.1.0 → 0.2.0, 0 registry entries changed |
| `pubmeta.log` | `bash scripts/check-publish-metadata.sh` | `OK — 50 publishable crates carry the full metadata set at v0.2.0/rust 1.94` |
| `cargo-test-workspace.log` | `cargo build --workspace --all-targets`, then `cargo test --workspace --no-fail-fast` (one line per test target plus its result line; the full output stayed in scratch) | 578 test-result lines: 4,933 passed, 0 failed, 47 ignored; 8 min 52 s |
| `cargo-publish-dry-run.log` | `cargo publish --workspace --dry-run` on the committed tree (absolute paths replaced by `<worktree>` and `<home>`) | exit 0; 50 crates packaged, 50 verified, 50 uploads aborted as a dry run; 4 min 12 s (2026-12-08T22:38:35Z–22:42:47Z) |
| `publish-check-only.log` | `bash scripts/publish-order.sh --check-only --expect-count 50` (real crates.io reads, read-only) | 50 publishable, 5 `publish = false`; topological order; verdicts at v0.2.0: 49 `ours-update`, 1 `free` (`hharness-runner`), 0 `already-published` |
| `check-docsrs.log` | `bash scripts/check-docsrs.sh` | `OK — 48 publishable crates document clean under their docs.rs settings`; the two bin-only publishable crates have no library target and are skipped by design (log: `check-docsrs.log`, CI replay step at 9a503db4) |
| `v0.1.0-SHA256SUMS`, `v0.1.0-asset-members.tsv` | DF-R8.21-1's v0.1.0 leg: `gh release download v0.1.0 -R SteveVitali/HarnessHarness` (read-only, 2026-12-08T22:07:39Z), `shasum -a 256 -c SHA256SUMS` (4 OK), every member of every archive tested with `claude_code_hit` from `scripts/dataset-scan.py` | 4 archives, 16 members (one directory and `hh`, `hh-kernel`, `hh-helper` each), 0 `CLAUDE_CODE` hits |

The member test used for the v0.1.0 leg, which R8.27 can reuse for the v0.2.0 archives (REL-1 and REL-2 after-state reads), is, run from the repository root with the archives as arguments:

```sh
python3 -I -c '
import importlib.util, os, sys, tarfile
s = importlib.util.spec_from_file_location("ds", "scripts/dataset-scan.py")
ds = importlib.util.module_from_spec(s); s.loader.exec_module(ds)
hits = 0
for a in sys.argv[1:]:
    for m in tarfile.open(a, "r:gz").getmembers():
        h = ds.claude_code_hit(m.name); hits += h
        print(os.path.basename(a), m.name, m.size, "CLAUDE_CODE" if h else "clean", sep="\t")
print(f"# {len(sys.argv) - 1} archives, {hits} CLAUDE_CODE hits"); sys.exit(1 if hits else 0)
' <archive>.tar.gz …
```

Nothing here was tagged, published, uploaded or released. A first `cargo test --workspace` run at `0be849ce` used a long scratch `TMPDIR` and six tests failed with `path must be shorter than SUN_LEN` (Unix-socket path length: `helper_live` ×2 and four `hh-varhost` plugin tests); it was stopped and is history only. The recorded run used a short `TMPDIR` path into the same scratch directory.
