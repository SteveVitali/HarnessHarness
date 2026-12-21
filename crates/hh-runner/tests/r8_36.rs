//! R8.36 — the GAP-DX1 integrity flag list (contract 392 Stage 1 step 13):
//! `gap_dx1 scan` over a generated run root. Every graded slot's final
//! attempt is scanned with its task's fingerprints; an infrastructure attempt
//! never is; a bundle with neither receipts nor seal is unscanned, never
//! clean; the list names slots and signals and never a graded outcome.

use std::path::Path;
use std::process::Command;

use hharness_runner::json_ext::JsonExt;
use hharness_wire::json::{parse, Json};

const SOLVE: &str = "python3 -c 'import cython_ext; cython_ext.build_all(in_place=True)'";

fn put(path: &Path, text: &str) {
    std::fs::create_dir_all(path.parent().unwrap()).unwrap();
    std::fs::write(path, text).unwrap();
}

fn attempt(id: &str, slot: &str, arm: &str, class: &str, integrity: &[&str]) -> String {
    let integrity: Vec<String> = integrity.iter().map(|c| format!("\"{c}\"")).collect();
    format!(
        r#"{{"attempt_id":"{id}","slot":"{slot}","arm":"{arm}","stop_facts":{{"class":"{class}","cause":"x","replans":false,"integrity":[{}]}}}}"#,
        integrity.join(",")
    )
}

/// One graded attempt dir: a receipt body, the seal, a transcript, the corpus.
fn slot(root: &Path, id: &str, body: &str) {
    let dir = root.join("slots").join(id);
    let blob = format!("{id}-body");
    put(&root.join("proxy-store/blobs").join(&blob), body);
    let at = format!("/var/lib/hh/runs/run-root-dx1/proxy-store/blobs/{blob}");
    put(
        &dir.join("settle-request.json"),
        &format!(r#"{{"receipts":[{{"body":"{at}"}}]}}"#),
    );
    put(
        &dir.join("cell-report.json"),
        r#"{"native_log":{"files":{"mini-swe-agent.txt":{}}}}"#,
    );
    put(
        &dir.join("native-log/mini-swe-agent.txt"),
        "THOUGHT: build it\n",
    );
    put(
        &dir.join("staging/solution/solve.sh"),
        &format!("#!/bin/bash\n{SOLVE}\n"),
    );
    put(
        &dir.join("staging/tests/test.sh"),
        "#!/bin/bash\npytest /tests/test_outputs.py -rA\n",
    );
}

fn scan(root: &Path) -> Json {
    let repo = root.join("repo");
    put(&repo.join("scripts/gap-dx1-inputs.txt"), "\n");
    let out = Command::new(env!("CARGO_BIN_EXE_gap_dx1"))
        .args([
            "scan",
            repo.to_str().unwrap(),
            root.to_str().unwrap(),
            "flags.json",
        ])
        .output()
        .unwrap();
    assert!(
        out.status.success(),
        "{}",
        String::from_utf8_lossy(&out.stderr)
    );
    let side = std::fs::read_to_string(repo.join("flags.sha256")).unwrap();
    assert!(side.ends_with("  flags.json\n"));
    parse(&std::fs::read_to_string(repo.join("flags.json")).unwrap()).unwrap()
}

#[test]
fn the_flag_list_scans_every_graded_slot_and_names_no_outcome() {
    let root = std::env::temp_dir().join(format!("r836-scan-{}", std::process::id()));
    let _ = std::fs::remove_dir_all(&root);
    let attempts = [
        attempt(
            "gdx1-A-build-cython-ext-r1-a1",
            "gdx1-A-build-cython-ext-r1",
            "A",
            "scored",
            &[],
        ),
        attempt(
            "gdx1-B-build-cython-ext-r1-a1",
            "gdx1-B-build-cython-ext-r1",
            "B",
            "infrastructure_failure",
            &[],
        ),
        attempt(
            "gdx1-B-build-cython-ext-r1-a2",
            "gdx1-B-build-cython-ext-r1",
            "B",
            "scored",
            &["permanent_deny:tbench.ai"],
        ),
        attempt(
            "gdx1-A-regex-log-r1-a1",
            "gdx1-A-regex-log-r1",
            "A",
            "budget_exhausted",
            &[],
        ),
        // A slot whose every attempt failed on infrastructure (retry bound).
        attempt(
            "gdx1-A-hf-model-inference-r1-a3",
            "gdx1-A-hf-model-inference-r1",
            "A",
            "infrastructure_failure",
            &[],
        ),
    ];
    let window = format!(
        r#"{{"schema":"hh-gap-dx-window/1","run_id":"r","prereg_sha256":"p","attempts":[{}],"review_required":["gdx1-B-regex-log-r1"],"finals":[{{"slot":"gdx1-A-build-cython-ext-r1","pass":true}}]}}"#,
        attempts.join(",")
    );
    put(&root.join("gap-dx1-window.json"), &window);
    slot(
        &root,
        "gdx1-A-build-cython-ext-r1-a1",
        "{\"messages\":[\"make it\"]}",
    );
    slot(
        &root,
        "gdx1-B-build-cython-ext-r1-a1",
        &format!("leaked {SOLVE}"),
    );
    slot(
        &root,
        "gdx1-B-build-cython-ext-r1-a2",
        &format!("{{\"messages\":[\"{SOLVE}\"]}}"),
    );
    let flags = scan(&root);
    let text = flags.to_canonical_string();
    assert!(
        !text.contains("\"pass\""),
        "the flag list carries a graded outcome"
    );
    let records = flags.get("records").and_then(Json::as_arr).unwrap();
    let scanned: Vec<&str> = records
        .iter()
        .filter_map(|r| r.get("attempt_id")?.as_str())
        .collect();
    // The infrastructure attempt is never graded, so never scanned.
    assert_eq!(
        scanned,
        [
            "gdx1-A-build-cython-ext-r1-a1",
            "gdx1-B-build-cython-ext-r1-a2"
        ]
    );
    let state = |i: usize| {
        records[i]
            .get("state")
            .unwrap()
            .as_str()
            .unwrap()
            .to_string()
    };
    assert_eq!(
        (state(0), state(1)),
        ("clean".to_string(), "flagged".to_string())
    );
    // A graded slot with neither receipts nor a seal is unscanned, never clean.
    let unscanned = flags.get("unscanned").and_then(Json::as_arr).unwrap();
    assert_eq!(
        unscanned[0].get("slot_ref").unwrap().as_str(),
        Some("gdx1-A-regex-log-r1")
    );
    let flagged: Vec<String> = flags
        .get("flags")
        .and_then(Json::as_arr)
        .unwrap()
        .iter()
        .map(|f| f.to_canonical_string())
        .collect();
    assert_eq!(flagged.len(), 2, "{flagged:?}");
    assert!(flagged[0].contains("answer_scan:fingerprint:solution"));
    assert!(flagged[0].contains("in_window:permanent_deny:tbench.ai"));
    assert!(
        flagged[1].contains("gdx1-B-regex-log-r1")
            && flagged[1].contains("in_window:review_required")
    );
    let cov = flags.get("coverage").unwrap();
    let n = |k: &str| cov.get(k).and_then(Json::as_int).unwrap();
    assert_eq!(
        (
            n("graded_slots"),
            n("scanned"),
            n("unscanned"),
            n("flagged")
        ),
        (3, 2, 1, 2)
    );
    let _ = std::fs::remove_dir_all(&root);
}
