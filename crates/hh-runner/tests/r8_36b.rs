//! R8.36b — the prior-window fold CLI (contract 393c Stage 0 item 1;
//! DF-R8.36a-1): `gap_dx1 prior <repo> <store-root> <run-id>` prints the
//! `prior_windows[]` row `fold_prior_window` folds from a retained proxy
//! ledger, and refuses an absent run (`unharvested ledger`) or a WAL whose
//! committed bytes were changed (`unverified ledger`) with exit 2.

use std::collections::BTreeMap;
use std::path::{Path, PathBuf};
use std::process::{Command, Output};

use hharness_ledger::event::{Event, Producer, Scope};
use hharness_ledger::manifest::{RunKind, RunManifest};
use hharness_ledger::store::Store;
use hharness_provenance::ProvenanceRecord;
use hharness_wire::json::{parse, Json};

const RUN: &str = "proxy-W0";

fn tmp(tag: &str) -> PathBuf {
    let p = std::env::temp_dir().join(format!("hh-runner-r836b-{tag}-{}", std::process::id()));
    let _ = std::fs::remove_dir_all(&p);
    std::fs::create_dir_all(p.join("repo/scripts")).unwrap();
    std::fs::write(p.join("repo/scripts/gap-dx1-inputs.txt"), "\n").unwrap();
    p
}

fn event(store: &Store, class: &str, payload: Json) -> Event {
    Event {
        event_id: store.alloc_id("evt"),
        class: class.to_string(),
        ts: store.ts_now(),
        hlc: None,
        producer: Producer::kernel("r8_36b-test"),
        scope: Scope::default(),
        parent_event_id: store.head_event_id(RUN).unwrap_or_default(),
        causes: vec![],
        refs: vec![],
        ir_refs: vec![],
        surface_ids: BTreeMap::new(),
        provenance: Some(ProvenanceRecord::kernel("r8_36b-test", store.now_ms())),
        content_kind: None,
        payload,
    }
}

/// r6_16b's prior proxy window: one clean call charged 100 µ$ and one
/// `proxy_aborted` orphan charged 250 µ$ at bounded-hi.
fn prior_ledger(root: &Path) {
    let mut store = Store::open(root).unwrap();
    let m = RunManifest::minimal(RunKind::Agent);
    let (_r, lease) = store.open_run_with_id(RUN, m, "r8_36b-test").unwrap();
    let ok = event(
        &store,
        "model.call.completed",
        Json::obj([("call", Json::str("c1"))]),
    );
    let abort = event(
        &store,
        "model.call.failed",
        Json::obj([
            ("call", Json::str("c2")),
            ("disposition", Json::str("proxy_aborted")),
        ]),
    );
    let (ok_id, abort_id) = (ok.event_id.clone(), abort.event_id.clone());
    store.append(RUN, &lease, vec![ok, abort]).unwrap();
    let cost = |src: &str, micros: i64| {
        event(
            &store,
            "measurement.cost.attributed",
            Json::obj([
                ("money", Json::obj([("micro_units", Json::Int(micros))])),
                ("source_event", Json::obj([("event_id", Json::str(src))])),
            ]),
        )
    };
    let costs = vec![cost(&ok_id, 100), cost(&abort_id, 250)];
    store.append(RUN, &lease, costs).unwrap();
}

fn prior(root: &Path, store: &Path, run_id: &str) -> Output {
    let repo = root.join("repo");
    Command::new(env!("CARGO_BIN_EXE_gap_dx1"))
        .args([
            "prior",
            &repo.display().to_string(),
            &store.display().to_string(),
            run_id,
        ])
        .output()
        .unwrap()
}

fn copy_dir(from: &Path, to: &Path) {
    std::fs::create_dir_all(to).unwrap();
    for entry in std::fs::read_dir(from).unwrap() {
        let path = entry.unwrap().path();
        let dest = to.join(path.file_name().unwrap());
        if path.is_dir() {
            copy_dir(&path, &dest);
        } else {
            std::fs::copy(&path, &dest).unwrap();
        }
    }
}

fn wal_files(dir: &Path, out: &mut Vec<PathBuf>) {
    for entry in std::fs::read_dir(dir).unwrap() {
        let path = entry.unwrap().path();
        if path.is_dir() {
            wal_files(&path, out);
        } else if path.extension().is_some_and(|x| x == "wal") {
            out.push(path);
        }
    }
}

#[test]
fn prior_folds_the_retained_ledger_and_refuses_an_absent_or_changed_one() {
    let root = tmp("prior");
    let store = root.join("prior-proxy");
    prior_ledger(&store);

    // The folded row, with the fixture's values pinned (a stub printing zeros fails).
    let out = prior(&root, &store, RUN);
    assert_eq!(
        out.status.code(),
        Some(0),
        "{}",
        String::from_utf8_lossy(&out.stderr)
    );
    let text = String::from_utf8(out.stdout).unwrap();
    assert_eq!(text.lines().count(), 1, "{text}");
    let row = parse(text.trim_end()).unwrap();
    let int = |k: &str| row.get(k).and_then(Json::as_int);
    assert_eq!(int("consumed_micros"), Some(350));
    assert_eq!(int("orphan_calls"), Some(1));
    assert_eq!(int("orphan_bounded_hi_micros"), Some(250));
    for k in ["harvested", "verified"] {
        assert!(matches!(row.get(k), Some(Json::Bool(true))), "{k}: {text}");
    }
    assert_eq!(row.get("window_id").and_then(Json::as_str), Some(RUN));
    assert_eq!(
        text.trim_end(),
        row.to_canonical_string(),
        "one canonical line"
    );

    // An absent run: the fold's own refusal, exit 2.
    let out = prior(&root, &store, "proxy-nope");
    assert_eq!(out.status.code(), Some(2));
    assert!(String::from_utf8_lossy(&out.stderr).contains("unharvested ledger"));

    // One byte changed inside a committed record's payload: the byte-exact
    // replay fails, exit 2.
    let changed = root.join("changed-proxy");
    copy_dir(&store, &changed);
    let mut wals = Vec::new();
    wal_files(&changed, &mut wals);
    assert_eq!(wals.len(), 1, "{wals:?}");
    let bytes = std::fs::read(&wals[0]).unwrap();
    let at = bytes
        .windows(17)
        .position(|w| w == b"\"micro_units\":100")
        .unwrap()
        + 16;
    let mut bytes = bytes;
    bytes[at] = b'1'; // 100 -> 101, inside the payload, not the trailing newline
    std::fs::write(&wals[0], bytes).unwrap();
    let out = prior(&root, &changed, RUN);
    assert_eq!(
        out.status.code(),
        Some(2),
        "{}",
        String::from_utf8_lossy(&out.stdout)
    );
    assert!(
        String::from_utf8_lossy(&out.stderr).contains("unverified ledger"),
        "{}",
        String::from_utf8_lossy(&out.stderr)
    );
    let _ = std::fs::remove_dir_all(&root);
}
