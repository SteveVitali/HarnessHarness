//! R8.3 acceptance (launch spec REQ-LE-004, REQ-LE-006; ADR-0457): the
//! benchmark-fixture registry through the `hh-secret-scan` CLI, the committed
//! registry's codec, and the dated `hf_token` boundary amendment as the CLI
//! sees it. Every token-shaped value here is synthetic and built at run time
//! (RI-10); the committed registry carries digests only.

use std::path::PathBuf;
use std::process::{Command, Output};

use hharness_secrets::{FixtureRegistry, REGISTERED_PATTERNS};
use hharness_wire::sha256::sha256_hex;

const BIN: &str = env!("CARGO_BIN_EXE_hh-secret-scan");

fn scratch(tag: &str) -> PathBuf {
    let d = std::env::temp_dir().join(format!("hh-r8-3-{}-{tag}", std::process::id()));
    std::fs::create_dir_all(&d).unwrap();
    d
}

fn synthetic(body: &str) -> String {
    format!("{}{}", "hf_", body)
}

fn registry(rows: &[(&str, &str, &str)]) -> String {
    let rows: Vec<String> = rows
        .iter()
        .map(|(id, det, v)| {
            format!(
                r#"{{"id":"{id}","sha256":"{}","length":{},"detector":"{det}","upstream":{{"repo":"example/upstream","commit":"0000000","path":"tests/t.py","name":"SYNTH"}},"derivation":"verbatim","reason":"synthetic r8_3 fixture","evidence":"tests/r8_3.rs"}}"#,
                sha256_hex(v.as_bytes()),
                v.len()
            )
        })
        .collect();
    format!(
        r#"{{"schema":"hh-benchmark-fixture-registry/1","rows":[{}]}}"#,
        rows.join(",")
    )
}

fn scan(args: &[&str]) -> Output {
    Command::new(BIN)
        .args(args)
        .output()
        .expect("run hh-secret-scan")
}

fn stdout(o: &Output) -> String {
    String::from_utf8_lossy(&o.stdout).into_owned()
}

#[test]
fn ac1_registered_fixture_reports_its_row_and_same_shape_value_still_fails() {
    let d = scratch("ac1");
    let fx = synthetic("Synth0Registered1Fixture2Body3x");
    let other = synthetic("Synth0Unregistrd1Fixture2Body3x");
    assert_eq!(fx.len(), other.len(), "same shape");
    let reg = d.join("registry.json");
    std::fs::write(&reg, registry(&[("FX-TEST-07", "hf_token", &fx)])).unwrap();
    let reg = reg.to_str().unwrap();

    // a file holding the registered fixture: the hit is reported with its
    // row id, and the scan passes.
    let f1 = d.join("fixture.json");
    std::fs::write(&f1, format!("{{\"out\": \"echo {fx}\"}}\n")).unwrap();
    let f1 = f1.to_str().unwrap();
    let o = scan(&["scan", "--fixture-registry", reg, f1]);
    assert_eq!(o.status.code(), Some(0), "{}", stdout(&o));
    assert_eq!(
        stdout(&o).trim(),
        format!("artifact:{f1}: pattern hf_token fixture:FX-TEST-07")
    );
    assert!(!stdout(&o).contains(&fx), "the value is never printed");

    // an unregistered value of the same shape still fails.
    let f2 = d.join("other.json");
    std::fs::write(&f2, format!("{{\"out\": \"echo {other}\"}}\n")).unwrap();
    let f2 = f2.to_str().unwrap();
    let o = scan(&["scan", "--fixture-registry", reg, f2]);
    assert_eq!(o.status.code(), Some(1));
    assert_eq!(
        stdout(&o).trim(),
        format!("artifact:{f2}: pattern hf_token")
    );

    // both in one sweep: one disposition, one leak, the scan fails.
    let o = scan(&["scan", "--fixture-registry", reg, f1, f2]);
    assert_eq!(o.status.code(), Some(1));
    assert_eq!(stdout(&o).lines().count(), 2);

    // without the registry the registered value is an ordinary hit
    // (the flag is opt-in; nothing is widened).
    let o = scan(&["scan", f1]);
    assert_eq!(o.status.code(), Some(1));
    let _ = std::fs::remove_dir_all(&d);
}

#[test]
fn ac1_registry_refusals_are_usage_errors_never_clean() {
    let d = scratch("refuse");
    let fx = synthetic("Synth0Registered1Fixture2Body3x");
    let f = d.join("f.txt");
    std::fs::write(&f, format!("{fx}\n")).unwrap();
    let f = f.to_str().unwrap();
    // a registry that carries a value refuses (exit 2), as does a missing one.
    let bad = d.join("bad.json");
    std::fs::write(
        &bad,
        registry(&[("FX-TEST-01", "hf_token", &fx)]).replace("synthetic r8_3 fixture", &fx),
    )
    .unwrap();
    let o = scan(&["scan", "--fixture-registry", bad.to_str().unwrap(), f]);
    assert_eq!(o.status.code(), Some(2));
    assert!(String::from_utf8_lossy(&o.stderr).contains("never by value"));
    let o = scan(&[
        "scan",
        "--fixture-registry",
        d.join("absent.json").to_str().unwrap(),
        f,
    ]);
    assert_eq!(o.status.code(), Some(2));
    // redact does not take a registry.
    let good = d.join("good.json");
    std::fs::write(&good, registry(&[("FX-TEST-01", "hf_token", &fx)])).unwrap();
    let o = scan(&["redact", "--fixture-registry", good.to_str().unwrap()]);
    assert_eq!(o.status.code(), Some(2));
    let _ = std::fs::remove_dir_all(&d);
}

#[test]
fn ac2_cli_sees_hf_token_after_a_json_escape() {
    // REQ-LE-006 through the CLI: the note 55 F2 shape — a token starting a
    // line inside an escaped JSON string — is a leak.
    let d = scratch("ac2");
    let f = d.join("record.json");
    let tok = synthetic("Synth0Escaped1Line2Body3Value4");
    std::fs::write(&f, format!("{{\"stdout\": \"pytest\\n{tok}\\n\"}}\n")).unwrap();
    let o = scan(&["scan", f.to_str().unwrap()]);
    assert_eq!(o.status.code(), Some(1), "{}", stdout(&o));
    assert!(stdout(&o).ends_with("pattern hf_token\n"));
    let _ = std::fs::remove_dir_all(&d);
}

#[test]
fn ac1_committed_registry_validates_by_digest_only() {
    let path = PathBuf::from(env!("CARGO_MANIFEST_DIR"))
        .join("../../scripts/secret-scan/benchmark-fixtures.json");
    let text = std::fs::read_to_string(&path).expect("committed registry present");
    let reg = FixtureRegistry::parse(&text).expect("committed registry validates");
    assert!(!reg.rows().is_empty());
    for row in reg.rows() {
        // a row consulted by the scanner names a registered pattern whose
        // minimum shape its length can satisfy; any other row is a recorded
        // gitleaks disposition.
        match REGISTERED_PATTERNS.iter().find(|p| p.name == row.detector) {
            Some(p) => assert!(row.length >= p.prefix.len() + p.min_len, "{}", row.id),
            None => assert!(row.detector.starts_with("gitleaks:"), "{}", row.id),
        }
    }
}
