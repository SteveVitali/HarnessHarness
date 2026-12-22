//! R8.37 — the GAP-DX1 fold after the integrity review (contract 394 and its
//! notes of 2026-12-21 and 2026-12-22): the fold reads the flag list's own
//! `flags[]`, `results` takes its review gate from the readout it is given
//! (id, `Status: DONE`, Signature, the flag list by sha256, that list the
//! window's), and `pack` stages a harvested run root as per-cell role tars
//! with an `hh-receipt-index/1`.

use std::collections::BTreeMap;
use std::path::{Path, PathBuf};
use std::process::{Command, Output};

use hharness_ledger::event::{Event, Producer, Scope};
use hharness_ledger::manifest::{RunKind, RunManifest};
use hharness_ledger::store::Store;
use hharness_provenance::ProvenanceRecord;
use hharness_runner::gap_dx1_records::*;
use hharness_runner::obj;
use hharness_runner::receipt_index::validate_index;
use hharness_wire::json::{parse, Json};
use hharness_wire::sha256::sha256_hex;

const REPO: &str = concat!(env!("CARGO_MANIFEST_DIR"), "/../..");
// The committed review inputs by their names in scripts/gap-dx1-inputs.txt.
const READOUT: &str = "h34_readout";
const FLAGS: &str = "g49_flags";
const WINDOW: &str = "g49_window";

fn named(name: &str) -> String {
    read(inputs().rel(name).unwrap())
}

fn read(rel: &str) -> String {
    std::fs::read_to_string(format!("{REPO}/{rel}")).unwrap()
}

fn sha(text: &str) -> String {
    sha256_hex(text.as_bytes())
}

fn gdx1(args: &[&str]) -> Output {
    let mut cmd = Command::new(env!("CARGO_BIN_EXE_gap_dx1"));
    cmd.args(args).output().unwrap()
}

fn stderr(out: &Output) -> String {
    String::from_utf8_lossy(&out.stderr).into_owned()
}

#[test]
fn the_review_gate_reads_the_committed_human_h34_readout() {
    let (readout, flags, window) = (named(READOUT), named(FLAGS), named(WINDOW));
    let scan = parse(&flags).unwrap();
    let gate = |r: &str, s: &Json, ss: &str, ws: &str| review_gate(r, s, ss, ws);
    let (id, ruled) = gate(&readout, &scan, &sha(&flags), &sha(&window)).unwrap();
    assert_eq!(id, "HUMAN-H34");
    let rows = list(&ruled, "records");
    assert_eq!(rows.len(), 70);
    assert!(rows.iter().all(|r| text(r, "disposition") == "cleared"));
    let slots: Vec<&str> = rows.iter().map(|r| text(r, "slot_ref")).collect();
    let flagged: Vec<&str> = list(&scan, "flags")
        .iter()
        .map(|f| text(f, "slot_ref"))
        .collect();
    assert_eq!(slots, flagged);

    // Each check refuses on its own.
    let refused = |r: &str, s: &Json, ss: &str, ws: &str| gate(r, s, ss, ws).unwrap_err();
    let (fs, ws) = (sha(&flags), sha(&window));
    let pending = readout.replacen("Status: DONE", "Status: PENDING", 1);
    assert!(refused(&pending, &scan, &fs, &ws).contains("Status: DONE"));
    let unsigned = readout.split("\n## Signature").next().unwrap();
    assert!(refused(unsigned, &scan, &fs, &ws).contains("Signature"));
    let other = "0".repeat(64);
    assert!(refused(&readout, &scan, &other, &ws).contains("another flag list"));
    assert!(refused(&readout, &scan, &fs, &other).contains("sealed window"));
    let fewer = with(&scan, "flags", list(&scan, "flags")[1..].to_vec());
    assert!(refused(&readout, &fewer, &fs, &ws).contains("the flag list has 69"));
    let per_flag = readout.replacen(
        "Form of the ruling: mass ruling.",
        "Form of the ruling: per flag.",
        1,
    );
    assert!(refused(&per_flag, &scan, &fs, &ws).contains("mass ruling"));
    let unnamed = readout.replacen("# HUMAN-H34 readout", "# readout", 1);
    assert!(refused(&unnamed, &scan, &fs, &ws).contains("gate id"));
    let other_schema = with(&scan, "schema", "hh-flagged-pass-list/1");
    assert!(refused(&readout, &other_schema, &fs, &ws).contains("integrity-flags"));
}

fn inputs() -> Inputs {
    Inputs::load(REPO).unwrap()
}

/// A closed window over the planned slots: arm A passes nothing, arm B
/// passes every slot but `failing`.
fn window(prereg_sha256: &str, failing: &str) -> Json {
    let tasks = |k| names(&inputs().doc("design").unwrap(), k);
    let tasks = [tasks("design/e_tasks"), tasks("design/c_tasks")].concat();
    let mut finals = Vec::new();
    for (i, task) in tasks.iter().enumerate() {
        let k = if i < 3 { 8 } else { 2 };
        for arm in ["A", "B"] {
            for r in 1..=k {
                let slot = format!("gdx1-{arm}-{task}-r{r}");
                let pass = arm == "B" && slot != failing;
                finals.push(obj! {
                    "slot": slot, "task": task.as_str(), "arm": arm, "pass": pass,
                    "doc": obj! { "stop_facts": obj! { "cause": "exited{0}" },
                        "egress": obj! { "allowed": Vec::<Json>::new(), "denied": Vec::<Json>::new() } },
                });
            }
        }
    }
    obj! {
        "prereg_sha256": prereg_sha256, "run_id": "run", "ended_at": "2026-12-22T00:00:00Z",
        "retries": 0, "stop": Json::Null, "stop_arm_b": Json::Null, "finals": finals,
        "review_required": Vec::<Json>::new(),
    }
}

fn first_slots(window: &Json, n: usize) -> Vec<String> {
    let all = list(window, "finals")
        .iter()
        .map(|f| text(f, "slot").to_string());
    all.take(n).collect()
}

#[test]
fn the_fold_takes_the_flagged_set_the_flag_list_carries() {
    let task = names(&inputs().doc("design").unwrap(), "design/e_tasks").remove(0);
    let (flagged, failing) = (format!("gdx1-B-{task}-r1"), format!("gdx1-B-{task}-r2"));
    let w = window("p", &failing);
    let records: Vec<Json> = first_slots(&w, usize::MAX)
        .into_iter()
        .map(|s| obj! { "slot_ref": s })
        .collect();
    let flags = vec![
        obj! { "slot_ref": flagged.as_str(), "signals": vec!["answer_scan:fingerprint:test"] },
        obj! { "slot_ref": failing.as_str(), "signals": vec!["answer_scan:fingerprint:test"] },
    ];
    let x = with(&inputs().docs(FOLD_INPUTS).unwrap().0, "window", w);
    let x = with(&with(&x, "scan/records", records), "scan/flags", flags);
    let x = with(&x, "prereg_sha256", "p");
    // Two flags and no review: the fold refuses rather than reading none.
    let refused = results(&x).unwrap_err();
    assert!(
        refused.contains("without a review disposition"),
        "{refused}"
    );
    let ruled =
        [&flagged, &failing].map(|s| obj! { "slot_ref": s.as_str(), "disposition": "cleared" });
    let folded = results(&with(&x, "review/records", ruled.to_vec())).unwrap();
    let num = |path: &str| at(&folded, path).and_then(Json::as_int);
    assert_eq!(num("integrity/flagged"), Some(2));
    assert_eq!(num("integrity/cleared"), Some(2));
    assert_eq!(num("integrity/confirmed"), Some(0));
    // Only the flagged slot that passed counts as a flagged pass.
    assert_eq!(num("descriptive/arms/B/totals/flagged_passes"), Some(1));
}

/// Writes a fixture window, flag list and readout under `target/` and returns
/// their repository-relative paths.
fn fixture(tag: &str, cite: Option<&str>) -> (String, String, String) {
    let dir = format!("target/r8_37-{tag}-{}", std::process::id());
    std::fs::create_dir_all(format!("{REPO}/{dir}")).unwrap();
    let prereg = inputs().pin(inputs().rel("prereg").unwrap()).unwrap();
    let w = window(text(&prereg, "sha256"), "");
    let w_text = w.to_canonical_string() + "\n";
    let records: Vec<Json> = first_slots(&w, usize::MAX)
        .into_iter()
        .map(|s| obj! { "slot_ref": s })
        .collect();
    let flagged = first_slots(&w, 1).remove(0);
    let scan = obj! {
        "schema": "hh-gap-dx-integrity-flags/1",
        "window": obj! { "run_id": "run", "sha256": sha(&w_text) },
        "flags": vec![obj! { "slot_ref": flagged.as_str(), "signals": vec!["s"] }],
        "records": records, "review_required": Vec::<Json>::new(),
    };
    let s_text = scan.to_canonical_string() + "\n";
    let cited = cite.map_or_else(|| sha(&s_text), str::to_string);
    let readout = format!(
        "# HUMAN-T1 readout — integrity review\nStatus: DONE   <!-- c -->\n\n## Evidence\n\n\
         ## Signature   <!-- s -->\n\nOperator decision (verbatim, received t): \"All 1 cleared\"\n\
         Form of the ruling: mass ruling. Disposition `cleared` for all 1 flagged slots, of the \
         scan record `flags.json` (sha256 `{cited}`).\nSigned by: the operator.\n"
    );
    let paths = [
        ("window.json", w_text),
        ("flags.json", s_text),
        ("readout.md", readout),
    ];
    for (name, body) in &paths {
        std::fs::write(format!("{REPO}/{dir}/{name}"), body).unwrap();
    }
    let rel = |name: &str| format!("{dir}/{name}");
    (rel("window.json"), rel("flags.json"), rel("readout.md"))
}

#[test]
fn the_freeze_records_the_gate_of_the_readout_it_is_given() {
    let (w, s, r) = fixture("freeze", None);
    let out = format!("{}/results.json", w.rsplit_once('/').unwrap().0);
    let when = "2026-12-22T00:00:00Z";
    let ran = gdx1(&["results", REPO, &w, &s, &r, when, &out]);
    assert!(ran.status.success(), "{}", stderr(&ran));
    let rec = parse(&read(&out)).unwrap();
    assert_eq!(at(&rec, "freeze/gate"), Some(&"HUMAN-T1".json()));
    assert_eq!(at(&rec, "freeze/frozen_at"), Some(&when.json()));
    assert_eq!(
        at(&rec, "integrity/cleared").and_then(Json::as_int),
        Some(1)
    );
    assert_eq!(text(&rec, "pins/review/path"), r);

    // Disclosures ride verbatim and pinned; a malformed record refuses.
    let dir = w.rsplit_once('/').unwrap().0.to_string();
    let item = obj! { "id": "request_fingerprint_not_supplied", "text": "t" };
    let good = obj! { "schema": "hh-gap-dx-disclosures/1", "items": vec![item.clone()] };
    let bad = obj! { "schema": "hh-gap-dx-disclosures/1", "items": Vec::<Json>::new() };
    for (name, doc) in [("good.json", &good), ("bad.json", &bad)] {
        std::fs::write(format!("{REPO}/{dir}/{name}"), doc.to_canonical_string()).unwrap();
    }
    let with_d = gdx1(&[
        "results",
        REPO,
        &w,
        &s,
        &r,
        when,
        &out,
        &format!("{dir}/good.json"),
    ]);
    assert!(with_d.status.success(), "{}", stderr(&with_d));
    let disclosed = parse(&read(&out)).unwrap();
    assert_eq!(list(&disclosed, "disclosures"), [item]);
    assert_eq!(
        text(&disclosed, "pins/disclosures/path"),
        format!("{dir}/good.json")
    );
    let analysis = |r: &Json| with(&with(r, "disclosures", Json::Null), "pins", Json::Null);
    assert_eq!(
        analysis(&disclosed),
        analysis(&with(&rec, "disclosures", Json::Null))
    );
    let refused = gdx1(&[
        "results",
        REPO,
        &w,
        &s,
        &r,
        when,
        &out,
        &format!("{dir}/bad.json"),
    ]);
    assert_eq!(refused.status.code(), Some(2));
    assert!(stderr(&refused).contains("hh-gap-dx-disclosures/1"));

    // No readout, no freeze; a readout of another flag list refuses.
    let bare = gdx1(&["results", REPO, &w, &s, "-", when, &out]);
    assert_eq!(bare.status.code(), Some(2));
    assert!(stderr(&bare).contains("integrity review readout"));
    let (w2, s2, r2) = fixture("other", Some(&"a".repeat(64)));
    let other = gdx1(&["results", REPO, &w2, &s2, &r2, when, &out]);
    assert_eq!(other.status.code(), Some(2));
    assert!(
        stderr(&other).contains("another flag list"),
        "{}",
        stderr(&other)
    );
    for dir in [&w, &w2] {
        let _ = std::fs::remove_dir_all(format!("{REPO}/{}", dir.rsplit_once('/').unwrap().0));
    }
}

// ── the packer ─────────────────────────────────────────────────────────

fn tmp(tag: &str) -> PathBuf {
    let p = std::env::temp_dir().join(format!("hh-runner-r837-{tag}-{}", std::process::id()));
    let _ = std::fs::remove_dir_all(&p);
    std::fs::create_dir_all(p.join("repo/scripts")).unwrap();
    std::fs::write(p.join("repo/scripts/gap-dx1-inputs.txt"), "\n").unwrap();
    p
}

fn event(store: &Store, run: &str, class: &str, payload: Json) -> Event {
    Event {
        event_id: store.alloc_id("evt"),
        class: class.to_string(),
        ts: store.ts_now(),
        hlc: None,
        producer: Producer::kernel("r8_37-test"),
        scope: Scope::default(),
        parent_event_id: store.head_event_id(run).unwrap_or_default(),
        causes: vec![],
        refs: vec![],
        ir_refs: vec![],
        surface_ids: BTreeMap::new(),
        provenance: Some(ProvenanceRecord::kernel("r8_37-test", store.now_ms())),
        content_kind: None,
        payload,
    }
}

const ATTEMPTS: [(&str, &str); 3] = [
    ("gdx1-A-regex-log-r1", "gdx1-A-regex-log-r1-a1"),
    ("gdx1-A-regex-log-r1", "gdx1-A-regex-log-r1-a2"),
    ("gdx1-B-regex-log-r2", "gdx1-B-regex-log-r2-a1"),
];

/// A harvested run root: the window's attempts, each with a native log and a
/// mediator store holding one decided egress row beside non-egress events.
fn run_root(root: &Path) {
    let attempts: Vec<Json> = ATTEMPTS
        .iter()
        .map(|(slot, a)| obj! { "slot": *slot, "attempt_id": *a, "arm": &slot[5..6] })
        .collect();
    let window = obj! { "attempts": attempts }.to_canonical_string();
    std::fs::create_dir_all(root).unwrap();
    std::fs::write(root.join("gap-dx1-window.json"), window).unwrap();
    for (_, a) in ATTEMPTS {
        let dir = root.join("slots").join(a);
        std::fs::create_dir_all(dir.join("native-log")).unwrap();
        std::fs::write(dir.join("native-log/agent.txt"), format!("log of {a}\n")).unwrap();
        std::fs::write(dir.join("driver.log"), "not packed\n").unwrap();
        let mut store = Store::open(dir.join("mediator-store")).unwrap();
        let run = format!("ws1-{a}");
        let m = RunManifest::minimal(RunKind::Agent);
        let (_r, lease) = store.open_run_with_id(&run, m, "r8_37-test").unwrap();
        let decided = obj! { "host_norm": "pypi.org", "decision": "allow" };
        let rows = vec![event(&store, &run, "security.egress.decided", decided)];
        store.append(&run, &lease, rows).unwrap();
    }
}

fn listing(root: &Path) -> Vec<(String, u64)> {
    let mut out = Vec::new();
    let mut stack = vec![root.to_path_buf()];
    while let Some(dir) = stack.pop() {
        for e in std::fs::read_dir(&dir).unwrap().flatten() {
            let p = e.path();
            let rel = p.strip_prefix(root).unwrap().to_string_lossy().into_owned();
            out.push((rel, e.metadata().unwrap().len()));
            if p.is_dir() {
                stack.push(p);
            }
        }
    }
    out.sort();
    out
}

/// `(name, body)` of each ustar member, checking each header's checksum.
fn untar(bytes: &[u8]) -> Vec<(String, Vec<u8>)> {
    let (mut out, mut at) = (Vec::new(), 0);
    while at + 512 <= bytes.len() && bytes[at] != 0 {
        let h = &bytes[at..at + 512];
        let field = |a: usize, b: usize| {
            let s = String::from_utf8_lossy(&h[a..b]);
            s.trim_end_matches(['\0', ' ']).to_string()
        };
        assert_eq!(&h[257..263], b"ustar\0");
        let mut blank = h.to_vec();
        blank[148..156].copy_from_slice(b"        ");
        let sum: u32 = blank.iter().map(|b| u32::from(*b)).sum();
        assert_eq!(u32::from_str_radix(&field(148, 154), 8).unwrap(), sum);
        let size = usize::from_str_radix(&field(124, 135), 8).unwrap();
        out.push((field(0, 100), bytes[at + 512..at + 512 + size].to_vec()));
        at += 512 + size.div_ceil(512) * 512;
    }
    assert!(bytes[at..].iter().all(|b| *b == 0) && bytes.len() - at >= 1024);
    out
}

#[test]
fn pack_stages_per_cell_role_tars_and_a_valid_receipt_index() {
    let base = tmp("pack");
    let (repo, root) = (base.join("repo"), base.join("root"));
    run_root(&root);
    let before = listing(&root);
    let s = |p: &Path| p.to_string_lossy().into_owned();
    let pack = |stage: &str| {
        let stage = s(&base.join(stage));
        let ran = gdx1(&[
            "pack",
            &s(&repo),
            &s(&root),
            &stage,
            "dx1",
            "o/archive",
            "index.json",
        ]);
        assert!(ran.status.success(), "{}", stderr(&ran));
        let said = String::from_utf8_lossy(&ran.stdout).into_owned();
        parse(said.lines().last().unwrap()).unwrap()
    };
    let summary = pack("stage");
    // The harvest is read, never written (its mediator stores open as copies).
    assert_eq!(listing(&root), before);
    let files = list(&summary, "files");
    let paths: Vec<&str> = files.iter().map(|f| text(f, "path")).collect();
    assert_eq!(
        paths,
        [
            "dx1/gdx1-A-regex-log-native_log.tar",
            "dx1/gdx1-A-regex-log-egress_log.tar",
            "dx1/gdx1-B-regex-log-native_log.tar",
            "dx1/gdx1-B-regex-log-egress_log.tar",
        ]
    );
    let tar = |f: &Json| std::fs::read(text(f, "src")).unwrap();
    for f in files {
        assert_eq!(text(f, "sha256"), sha256_hex(&tar(f)));
        assert!(["native_log", "egress_log"].contains(&text(f, "role")));
    }
    let native = untar(&tar(&files[0]));
    let names: Vec<&str> = native.iter().map(|(n, _)| n.as_str()).collect();
    assert_eq!(
        names,
        [
            "gdx1-A-regex-log-r1-a1/native-log/agent.txt",
            "gdx1-A-regex-log-r1-a2/native-log/agent.txt"
        ]
    );
    assert_eq!(native[1].1, b"log of gdx1-A-regex-log-r1-a2\n");
    for (name, body) in untar(&tar(&files[3])) {
        assert_eq!(name, "gdx1-B-regex-log-r2-a1/egress.jsonl");
        let lines: Vec<Json> = String::from_utf8(body)
            .unwrap()
            .lines()
            .map(|l| parse(l).unwrap())
            .collect();
        assert_eq!(lines.len(), 1, "only security.egress.* events");
        assert_eq!(text(&lines[0], "class"), "security.egress.decided");
        assert_eq!(text(&lines[0], "payload/host_norm"), "pypi.org");
    }
    let index = parse(&std::fs::read_to_string(repo.join("index.json")).unwrap()).unwrap();
    validate_index(&index).unwrap();
    assert_eq!(text(&index, "dataset/visibility"), "public");
    let attempts = list(&index, "attempts");
    assert_eq!(attempts.len(), 3);
    assert_eq!(at(&attempts[1], "attempt").and_then(Json::as_int), Some(2));
    let entry = &list(&attempts[2], "files")[1];
    for key in ["role", "path", "sha256"] {
        assert_eq!(text(entry, key), text(&files[3], key), "{key}");
    }
    // Deterministic: a second pack writes the same bytes.
    let again = pack("stage-2");
    for (a, b) in files.iter().zip(list(&again, "files")) {
        assert_eq!(tar(a), tar(b));
    }
    // A narrowed pack stages and indexes only the roles it names; a role
    // outside the two refuses.
    let narrow = |roles: &str| {
        let stage = s(&base.join("stage-n"));
        let args = [
            "pack",
            &s(&repo),
            &s(&root),
            &stage,
            "dx1",
            "o/archive",
            "narrow.json",
            roles,
        ];
        gdx1(&args)
    };
    let ran = narrow("egress_log");
    assert!(ran.status.success(), "{}", stderr(&ran));
    let narrowed = parse(&std::fs::read_to_string(repo.join("narrow.json")).unwrap()).unwrap();
    for a in list(&narrowed, "attempts") {
        let roles: Vec<&str> = list(a, "files").iter().map(|f| text(f, "role")).collect();
        assert_eq!(roles, ["egress_log"]);
    }
    for refused in ["raw_receipts", "egress_log,store_segment"] {
        let ran = narrow(refused);
        assert_eq!(ran.status.code(), Some(2));
        assert!(stderr(&ran).contains("is not packed"), "{}", stderr(&ran));
    }
    // An attempt the run root does not hold refuses.
    std::fs::remove_dir_all(root.join("slots/gdx1-B-regex-log-r2-a1")).unwrap();
    let stage = s(&base.join("stage-3"));
    let ran = gdx1(&[
        "pack",
        &s(&repo),
        &s(&root),
        &stage,
        "dx1",
        "o/archive",
        "index.json",
    ]);
    assert_eq!(ran.status.code(), Some(2));
    assert!(stderr(&ran).contains("gdx1-B-regex-log-r2-a1"));
    let _ = std::fs::remove_dir_all(&base);
}
