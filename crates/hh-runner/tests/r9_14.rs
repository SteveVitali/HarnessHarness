//! R9.14 — the GAP-DX1 classifier and settlement fix (ADR-0515; GATE-G51
//! items 3(a) and 4). Synthetic fixtures only: every CTRF report and decided
//! row here is written for this file, never copied from a harvest.
//!
//! - decision 1: `ctrf_facts` reads a CTRF report with non-integer numbers
//!   through the codec's provider projection, so `classify` rule 3 fires;
//! - decision 2: a verify-phase non-public-guard deny is kept but is not
//!   bootstrap egress evidence;
//! - decision 3: `settle`'s verdict step, cases (a)–(c).

use std::collections::BTreeMap;
use std::path::Path;

use hharness_ledger::event::{Event, Producer, Scope};
use hharness_ledger::manifest::{RunKind, RunManifest};
use hharness_ledger::store::Store;
use hharness_ontology::control::OutcomeClass;
use hharness_provenance::ProvenanceRecord;
use hharness_runner::disposition::{EndCause, SlotFlag};
use hharness_runner::gap_dx1::{settle, AttemptFacts, ReceiptFact};
use hharness_runner::verdict::{self, classify, MediatorRow, RewardFileSet};
use hharness_wire::json::Json;

/// A synthetic CTRF report in the shape pytest-ctrf writes: four collected
/// tests, `failed` of them failing, with non-integer start/stop times and
/// durations (the lexemes the strict parser refuses).
fn ctrf(failed: usize) -> Vec<u8> {
    let tests: Vec<String> = (0..4)
        .map(|i| {
            let status = if i < failed { "failed" } else { "passed" };
            format!(r#"{{"name":"test_case_{i}","status":"{status}","duration":0.0{i}25}}"#)
        })
        .collect();
    format!(
        r#"{{"results":{{"tool":{{"name":"pytest"}},"summary":{{"tests":4,"passed":{},"failed":{failed},"skipped":0,"pending":0,"other":0,"start":1700000000.125,"stop":1700000004.5}},"tests":[{}]}}}}"#,
        4 - failed,
        tests.join(",")
    )
    .into_bytes()
}

fn files(reward: &str, ctrf_json: Option<Vec<u8>>) -> RewardFileSet {
    RewardFileSet {
        reward_txt: Some(reward.as_bytes().to_vec()),
        ctrf_json,
        ..Default::default()
    }
}

/// A verify-layer decided deny row, as the mediator records it.
fn decided(host: &str, port: i64, reason: &str, source: &str) -> Json {
    Json::obj([
        ("decision", Json::str("deny")),
        ("host_norm", Json::str(host)),
        ("host_raw", Json::str(host)),
        ("policy_version_id", Json::str("sha256:verify-layer")),
        ("port", Json::Int(port)),
        ("reason", Json::str(reason)),
        ("source", Json::str(source)),
    ])
}

fn rows(payloads: &[Json]) -> Vec<MediatorRow> {
    let events = payloads.iter().map(|p| ("security.egress.decided", p));
    verdict::verify_deny_rows(events, Some("sha256:verify-layer"))
}

fn local_deny() -> Json {
    decided("0.0.0.0", 5000, "not_allowed_local", "non_public_guard")
}

fn bootstrap_deny() -> Json {
    decided("pypi.example.org", 443, "not_allowed", "default_unmatched")
}

// ── decision 1: CTRF through the canonical codec ───────────────────────

#[test]
fn a_ctrf_report_with_non_integer_numbers_classifies_by_rule_3() {
    let facts = verdict::ctrf_facts(Some(&ctrf(1))).expect("the report parses");
    assert_eq!((facts.tests, facts.failed), (4, 1));
    // Reward 0 with a readable report is decided by rule 3, ahead of any
    // rule-4 deny evidence and without the rule-4 fallback flag.
    for evidence in [vec![], rows(&[bootstrap_deny()]), rows(&[local_deny()])] {
        let v = classify(&files("0\n", Some(ctrf(1))), &evidence, false);
        assert_eq!(v.classification, "decided");
        assert_eq!((v.reward_ppm, v.flags), (Some(0), vec![]));
    }
}

#[test]
fn a_report_the_codec_still_refuses_stays_a_non_parse() {
    for bad in [
        &b"{\"results\":"[..],
        b"not json",
        b"{\"results\":{\"summary\":{\"tests\":0}}}",
    ] {
        assert_eq!(verdict::ctrf_facts(Some(bad)), None);
    }
    // ...and rule 4 still reads the real bootstrap deny then.
    let v = classify(
        &files("0", Some(b"{".to_vec())),
        &rows(&[bootstrap_deny()]),
        false,
    );
    assert_eq!(
        v.classification,
        "verifier_unavailable:bootstrap:egress_denied"
    );
}

#[test]
fn a_reward_1_slot_with_ctrf_failures_is_flagged_inconsistent_again() {
    let v = classify(&files("1", Some(ctrf(2))), &[], false);
    assert_eq!(v.classification, "decided");
    assert_eq!(v.flags, vec![SlotFlag::RewardCtrfInconsistent]);
    let clean = classify(&files("1", Some(ctrf(0))), &[], false);
    assert_eq!(clean.flags, vec![]);
}

// ── decision 2: the non-public-guard deny ──────────────────────────────

#[test]
fn a_verify_phase_non_public_deny_is_not_bootstrap_egress_evidence() {
    let local = rows(&[local_deny()]);
    assert_eq!(local.len(), 1, "the deny is kept as a row");
    assert_eq!(local[0].source.as_deref(), Some("non_public_guard"));
    let v = classify(&files("0", None), &local, false);
    assert_eq!(
        v.classification, "decided",
        "rule 4's fallback, not egress_denied"
    );
    assert_eq!(v.flags, vec![SlotFlag::InfraSuspectedVerifierNoReport]);
    // A real verify-phase bootstrap deny still is, alone or beside it.
    for evidence in [vec![bootstrap_deny()], vec![local_deny(), bootstrap_deny()]] {
        let v = classify(&files("0", None), &rows(&evidence), false);
        assert_eq!(
            v.classification,
            "verifier_unavailable:bootstrap:egress_denied"
        );
    }
    // A row without a source keeps today's behaviour.
    let unsourced = MediatorRow {
        phase: "verify".into(),
        decision: "deny".into(),
        source: None,
    };
    let v = classify(&files("0", None), &[unsourced], false);
    assert_eq!(
        v.classification,
        "verifier_unavailable:bootstrap:egress_denied"
    );
}

#[test]
fn the_deny_rows_carry_their_source_and_keep_the_denied_hosts() {
    let agent = Json::obj([
        ("decision", Json::str("deny")),
        ("host_norm", Json::str("agent-only.example.org")),
        ("policy_version_id", Json::str("sha256:agent-layer")),
        ("source", Json::str("default_unmatched")),
    ]);
    let all = [local_deny(), bootstrap_deny(), bootstrap_deny(), agent];
    let events: Vec<(&str, &Json)> = all.iter().map(|p| ("security.egress.decided", p)).collect();
    let vid = Some("sha256:verify-layer");
    let hosts = verdict::denied_hosts(events.iter().copied(), vid);
    assert_eq!(
        hosts,
        ["0.0.0.0", "pypi.example.org"],
        "the deny is never dropped"
    );
    let sources: Vec<_> = verdict::verify_deny_rows(events.iter().copied(), vid)
        .into_iter()
        .map(|r| (r.phase, r.decision, r.source.unwrap()))
        .collect();
    let want = |s: &str| ("verify".to_string(), "deny".to_string(), s.to_string());
    assert_eq!(
        sources,
        [want("non_public_guard"), want("default_unmatched")]
    );
}

/// The `hh-w1` builders mint their rows from the slot's durable mediator
/// store; `hh-w1 reclassify` reads the same store through the same fold.
pub fn mediator_store(root: &Path, run_id: &str, payloads: &[Json]) {
    let mut store = Store::open(root).unwrap();
    let m = RunManifest::minimal(RunKind::Agent);
    let (_r, lease) = store.open_run_with_id(run_id, m, "r9_14-test").unwrap();
    let events = payloads
        .iter()
        .map(|p| Event {
            event_id: store.alloc_id("evt"),
            class: "security.egress.decided".to_string(),
            ts: store.ts_now(),
            hlc: None,
            producer: Producer::kernel("r9_14-test"),
            scope: Scope::default(),
            parent_event_id: store.head_event_id(run_id).unwrap_or_default(),
            causes: vec![],
            refs: vec![],
            ir_refs: vec![],
            surface_ids: BTreeMap::new(),
            provenance: Some(ProvenanceRecord::kernel("r9_14-test", store.now_ms())),
            content_kind: None,
            payload: p.clone(),
        })
        .collect();
    store.append(run_id, &lease, events).unwrap();
}

#[test]
fn the_fold_reads_a_durable_mediator_store() {
    let root = std::env::temp_dir().join(format!("hh-r914-store-{}", std::process::id()));
    let _ = std::fs::remove_dir_all(&root);
    mediator_store(&root, "ws1-s", &[local_deny()]);
    let store = Store::open(&root).unwrap();
    let events = store.events("ws1-s").unwrap();
    let pairs = || events.iter().map(|e| (e.class.as_str(), &e.payload));
    let rows = verdict::verify_deny_rows(pairs(), Some("sha256:verify-layer"));
    assert_eq!(rows[0].source.as_deref(), Some("non_public_guard"));
    assert_eq!(
        classify(&files("0", None), &rows, false).classification,
        "decided"
    );
    let _ = std::fs::remove_dir_all(&root);
}

// ── decision 3: the settlement order after the verdict ─────────────────

fn attempt(end: EndCause, classification: Option<&str>, reward_ppm: Option<i64>) -> AttemptFacts {
    AttemptFacts {
        end_cause: Some(end),
        receipts: vec![ReceiptFact::default()],
        unreceipted: 0,
        classification: classification.map(str::to_string),
        reward_ppm,
    }
}

#[test]
fn settle_case_a_decided_keeps_the_computed_class_graded() {
    let s = settle(&attempt(EndCause::AgentTimeout, Some("decided"), Some(0)));
    assert_eq!(
        (s.class, s.pass),
        (OutcomeClass::BudgetExhausted, Some(false))
    );
    assert_eq!(s.cause, "agent_timeout");
    let s = settle(&attempt(
        EndCause::Exited(0),
        Some("decided"),
        Some(1_000_000),
    ));
    assert_eq!((s.class, s.pass), (OutcomeClass::Scored, Some(true)));
}

#[test]
fn settle_case_b_a_budget_exhausted_slot_keeps_its_class_ungraded() {
    let egress = "verifier_unavailable:bootstrap:egress_denied";
    for c in [
        Some(egress),
        Some("verifier_unavailable:verifier_timeout"),
        None,
    ] {
        let s = settle(&attempt(EndCause::AgentTimeout, c, None));
        assert_eq!(s.class, OutcomeClass::BudgetExhausted, "{c:?}");
        assert_eq!(s.pass, None, "no verdict, no grade: {c:?}");
        assert_eq!(s.cause, c.unwrap_or("verifier_unavailable:no_verdict"));
        assert!(!s.replans());
    }
    // A spent slot budget is `budget_exhausted` too.
    let mut f = attempt(EndCause::Exited(1), Some(egress), None);
    f.receipts[0].budget_refused = Some(false);
    let s = settle(&f);
    assert_eq!((s.class, s.pass), (OutcomeClass::BudgetExhausted, None));
}

#[test]
fn settle_case_c_a_scored_slot_without_a_verdict_is_oracle_failure() {
    let c = "verifier_unavailable:reward_missing";
    let s = settle(&attempt(EndCause::Exited(0), Some(c), None));
    assert_eq!((s.class, s.pass), (OutcomeClass::OracleFailure, None));
    assert_eq!(s.cause, c);
}

// ── decision 4: `hh-w1 reclassify` over a synthetic slot directory ────────

fn w1(args: &[&str]) -> Result<String, String> {
    let out = std::process::Command::new(env!("CARGO_BIN_EXE_hh_w1"))
        .args(args)
        .output()
        .unwrap();
    match out.status.success() {
        true => Ok(String::from_utf8(out.stdout)
            .unwrap()
            .trim_end()
            .to_string()),
        false => Err(String::from_utf8_lossy(&out.stderr).into_owned()),
    }
}

/// A synthetic GAP-DX1 slot in the slot-dir layout: an agent timeout, the
/// verifier's reward 0, a non-public verify-phase deny, and the recorded
/// (pre-fix) classification and settlement.
fn slot_dir(tag: &str, ctrf_json: Option<Vec<u8>>) -> std::path::PathBuf {
    let dir = std::env::temp_dir().join(format!("hh-r914-{tag}-{}", std::process::id()));
    let _ = std::fs::remove_dir_all(&dir);
    std::fs::create_dir_all(dir.join("collect")).unwrap();
    std::fs::create_dir_all(dir.join("blobs")).unwrap();
    let write = |name: &str, bytes: &[u8]| std::fs::write(dir.join(name), bytes).unwrap();
    write("collect/reward.txt", b"0\n");
    if let Some(c) = ctrf_json {
        write("collect/ctrf.json", &c);
    }
    write(
        "cell-report.json",
        br#"{"agent_end_cause":"agent_timeout","agent_policy_version_id":"sha256:agent-layer","classification":"verifier_unavailable:bootstrap:egress_denied","denied_hosts":["0.0.0.0"],"reward_ppm":null}"#,
    );
    write("policy.json", br#"{"version_id":"sha256:verify-layer"}"#);
    write(
        "stop-facts.json",
        br#"{"cause":"verifier_unavailable:bootstrap:egress_denied","class":"oracle_failure","integrity":[],"replans":false}"#,
    );
    write(
        "settle-request.json",
        br#"{"slot_id":"s1","task":"t","slot_dir":"/recorded/slot","unreceipted":0,"receipts":[{"infra":false,"receipt":"/recorded/blobs/r1","body":"/recorded/blobs/b1","response":null}]}"#,
    );
    write(
        "blobs/r1",
        br#"{"proxy":{"disposition":"forwarded","upstream":{"status":200}}}"#,
    );
    write("blobs/b1", b"{}");
    mediator_store(&dir.join("mediator-store"), "ws1-s1", &[local_deny()]);
    dir
}

#[test]
fn reclassify_rereads_a_slot_under_the_fixed_code_byte_identically() {
    let dir = slot_dir("ctrf", Some(ctrf(1)));
    let slot = dir.display().to_string();
    let rebase = format!("/recorded={slot}");
    let out = dir
        .parent()
        .unwrap()
        .join(format!("hh-r914-out-{}.json", std::process::id()));
    let out_s = out.display().to_string();
    let args = [
        "reclassify",
        "--slot",
        &slot,
        "--rebase",
        &rebase,
        "--out",
        &out_s,
    ];
    let first = w1(&args).expect("the subcommand exists and reads the slot");
    let second = w1(&args).unwrap();
    assert_eq!(first, second, "two runs are byte-identical");
    assert_eq!(std::fs::read_to_string(&out).unwrap(), first);
    let doc = hharness_wire::json::parse(&first).unwrap();
    assert_eq!(doc.to_canonical_string(), first, "canonical JSON");
    let want = concat!(
        r#"{"fixed":{"classification":"decided","flags":[],"pass":false,"reward_ppm":0,"#,
        r#""settlement_cause":"agent_timeout","settlement_class":"budget_exhausted"},"#,
        r#""recorded":{"classification":"verifier_unavailable:bootstrap:egress_denied","#,
        r#""reward_ppm":null,"settlement_class":"oracle_failure"},"#,
        r#""schema":"hh-reclassify/1","slot_id":"s1"}"#
    );
    assert_eq!(first, want);
    let _ = std::fs::remove_file(&out);
    let _ = std::fs::remove_dir_all(&dir);
}

#[test]
fn reclassify_without_a_report_takes_rule_4s_fallback_and_refuses_missing_members() {
    let dir = slot_dir("noctrf", None);
    let slot = dir.display().to_string();
    let rebase = format!("/recorded={slot}");
    let doc = w1(&["reclassify", "--slot", &slot, "--rebase", &rebase]).unwrap();
    let doc = hharness_wire::json::parse(&doc).unwrap();
    let fixed = doc.get("fixed").unwrap();
    let flags = fixed.get("flags").unwrap().to_canonical_string();
    assert_eq!(flags, r#"["infra_suspected:verifier_no_report"]"#);
    assert_eq!(
        fixed.get("classification").and_then(Json::as_str),
        Some("decided")
    );
    // Without the rebase the recorded receipt paths do not resolve: refused.
    let err = w1(&["reclassify", "--slot", &slot]).unwrap_err();
    assert!(err.contains("receipt blob unreadable"), "{err}");
    // A mediator store without the verify layer's id is refused, never read
    // unscoped.
    std::fs::remove_file(dir.join("policy.json")).unwrap();
    let err = w1(&["reclassify", "--slot", &slot, "--rebase", &rebase]).unwrap_err();
    assert!(err.contains("policy.json"), "{err}");
    let _ = std::fs::remove_dir_all(&dir);
}

/// Every file under `dir` with its bytes, for the members-unchanged check.
fn tree(dir: &Path) -> BTreeMap<std::path::PathBuf, Vec<u8>> {
    let mut out = BTreeMap::new();
    let mut stack = vec![dir.to_path_buf()];
    while let Some(d) = stack.pop() {
        for e in std::fs::read_dir(&d).unwrap() {
            let p = e.unwrap().path();
            match p.is_dir() {
                true => stack.push(p),
                false => {
                    out.insert(p.clone(), std::fs::read(&p).unwrap());
                }
            }
        }
    }
    out
}

#[test]
fn reclassify_never_writes_into_the_members() {
    let dir = slot_dir("members", Some(ctrf(0)));
    let slot = dir.display().to_string();
    let rebase = format!("/recorded={slot}");
    let before = tree(&dir);
    w1(&["reclassify", "--slot", &slot, "--rebase", &rebase]).unwrap();
    // `--out` inside the members is refused.
    let inside = dir.join("out.json").display().to_string();
    let err = w1(&[
        "reclassify",
        "--slot",
        &slot,
        "--rebase",
        &rebase,
        "--out",
        &inside,
    ]);
    assert!(err.unwrap_err().contains("outside --slot"));
    // A store root `Store::open` would complete is refused unopened.
    let tag = dir.join("mediator-store/store.tag");
    let tag_bytes = std::fs::read(&tag).unwrap();
    std::fs::remove_file(&tag).unwrap();
    let err = w1(&["reclassify", "--slot", &slot, "--rebase", &rebase]).unwrap_err();
    assert!(err.contains("store.tag absent"), "{err}");
    assert!(!tag.exists(), "the refusal wrote nothing");
    std::fs::write(&tag, tag_bytes).unwrap();
    assert_eq!(tree(&dir), before, "the members are byte-identical");
    let _ = std::fs::remove_dir_all(&dir);
}

#[test]
fn reclassify_refuses_what_it_would_have_to_guess() {
    let dir = slot_dir("guess", None);
    let slot = dir.display().to_string();
    let rebase = format!("/recorded={slot}");
    let run = |extra: &[&str]| {
        let mut a = vec!["reclassify", "--slot", &slot, "--rebase", &rebase];
        a.extend_from_slice(extra);
        w1(&a)
    };
    // policy.json naming the agent layer is not the verify layer.
    std::fs::write(
        dir.join("policy.json"),
        r#"{"version_id":"sha256:agent-layer"}"#,
    )
    .unwrap();
    assert!(run(&[]).unwrap_err().contains("agent layer"));
    // A missing mediator store is refused unless the cell had none.
    std::fs::remove_dir_all(dir.join("mediator-store")).unwrap();
    assert!(run(&[]).unwrap_err().contains("mediator-store absent"));
    let doc = hharness_wire::json::parse(&run(&["--unmediated"]).unwrap()).unwrap();
    let fixed = doc.get("fixed").unwrap();
    let flags = fixed.get("flags").unwrap().to_canonical_string();
    assert_eq!(flags, r#"["infra_suspected:verifier_no_report"]"#);
    let _ = std::fs::remove_dir_all(&dir);
}

#[test]
fn reclassify_keeps_a_recorded_verifier_lapse_and_settles_case_b() {
    let dir = slot_dir("lapse", Some(ctrf(0)));
    let report = std::fs::read_to_string(dir.join("cell-report.json")).unwrap();
    let report = report.replace(
        "verifier_unavailable:bootstrap:egress_denied",
        "verifier_unavailable:verifier_timeout",
    );
    std::fs::write(dir.join("cell-report.json"), report).unwrap();
    let slot = dir.display().to_string();
    let rebase = format!("/recorded={slot}");
    let doc = w1(&["reclassify", "--slot", &slot, "--rebase", &rebase]).unwrap();
    let doc = hharness_wire::json::parse(&doc).unwrap();
    let fixed = doc.get("fixed").unwrap().to_canonical_string();
    let want = concat!(
        r#"{"classification":"verifier_unavailable:verifier_timeout","flags":[],"pass":null,"#,
        r#""reward_ppm":null,"settlement_cause":"verifier_unavailable:verifier_timeout","#,
        r#""settlement_class":"budget_exhausted"}"#
    );
    assert_eq!(fixed, want);
    let _ = std::fs::remove_dir_all(&dir);
}
