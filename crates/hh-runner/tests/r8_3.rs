//! R8.3 acceptance (launch spec REQ-LE-018; ADR-0457): the
//! `hh-archive-upload/2` receipt codec — every member of an `upload` receipt
//! carries its prescan outcome (detector counts + registry dispositions, or
//! `skipped(binary)`), and a receipt with a member lacking one is refused.

use hharness_runner::archive_upload::{
    upload_receipt, validate_prescan, validate_upload_receipt, UPLOAD_RECEIPT_SCHEMA,
};
use hharness_wire::json::{parse, Json};

const CLEAN: &str = r#"{"outcome":"clean","detector_counts":{},"dispositions":[]}"#;
const BINARY: &str = r#"{"outcome":"skipped(binary)"}"#;

/// A `dispositioned` prescan: `hits` hf_token hits, one row citing `cited`,
/// then `extra` (a raw JSON member fragment, e.g. the registry pin).
fn dispositioned(hits: i64, cited: i64, extra: &str) -> String {
    format!(
        r#"{{"outcome":"dispositioned","detector_counts":{{"pattern:hf_token":{hits}}},"dispositions":[{{"row":"FX-TB21-02","count":{cited}}}]{extra}}}"#
    )
}

fn reg_pin(c: char) -> String {
    format!(r#","registry_sha256":"{}""#, c.to_string().repeat(64))
}

fn j(s: &str) -> Json {
    parse(s).expect("test JSON parses")
}

fn member(path: &str, prescan: Option<&str>) -> Json {
    let pre = prescan
        .map(|p| format!(r#","prescan":{p}"#))
        .unwrap_or_default();
    j(&format!(
        r#"{{"path":"{path}","sha256":"{}","bytes":3{pre}}}"#,
        "a".repeat(64)
    ))
}

fn receipt(kind: &str, files: &[Json]) -> Json {
    let verification = (kind == "verify").then_some("archive_verified");
    upload_receipt(
        kind,
        "W1",
        ("hh/receipts", "r1", "private"),
        files,
        true,
        &[],
        verification,
    )
}

#[test]
fn ac6_a_member_without_a_prescan_outcome_is_refused() {
    let disp = dispositioned(3, 3, &reg_pin('b'));
    let ok = receipt(
        "upload",
        &[
            member("w1/a.json", Some(CLEAN)),
            member("w1/b.json", Some(&disp)),
            member("w1/c.bin", Some(BINARY)),
        ],
    );
    assert_eq!(
        ok.get("schema").and_then(Json::as_str),
        Some(UPLOAD_RECEIPT_SCHEMA)
    );
    validate_upload_receipt(&ok).unwrap();

    let missing = receipt(
        "upload",
        &[member("w1/a.json", Some(CLEAN)), member("w1/b.json", None)],
    );
    let e = validate_upload_receipt(&missing).unwrap_err();
    assert_eq!(e.rule, "prescan");
    assert!(e.detail.contains("files[1]"), "{}", e.detail);
    assert!(e.detail.contains("REQ-LE-018"), "{}", e.detail);
}

#[test]
fn ac6_prescan_outcomes_are_a_closed_sum() {
    assert!(validate_prescan(&j(CLEAN)).is_ok());
    assert!(validate_prescan(&j(BINARY)).is_ok());
    assert!(validate_prescan(&j(&dispositioned(2, 2, &reg_pin('c')))).is_ok());
    let pinned = |hits, cited| dispositioned(hits, cited, &reg_pin('c'));
    let refused = [
        ("hits not all dispositioned", pinned(3, 2)),
        ("no registry pin", dispositioned(2, 2, "")),
        (
            "bad registry pin",
            dispositioned(2, 2, r#","registry_sha256":"abc""#),
        ),
        (
            "clean with hits",
            CLEAN.replacen("{}", r#"{"pattern:hf_token":1}"#, 1),
        ),
        (
            "skipped(binary) with counts",
            CLEAN.replace("clean", "skipped(binary)"),
        ),
        ("unknown outcome", CLEAN.replace("clean", "passed")),
        (
            "row not a registry id",
            pinned(1, 1).replace("FX-TB21-02", "allowlisted"),
        ),
        (
            "malformed detector key",
            pinned(1, 1).replace("pattern:hf_token", "hf_token"),
        ),
        (
            "known value counted as a fixture",
            pinned(1, 1).replace("pattern:hf_token", "known_value:HF_WRITE_TOKEN"),
        ),
        ("row id grammar", pinned(1, 1).replace("FX-TB21-02", "FX-x")),
        (
            "unknown member",
            CLEAN.replace("\"outcome\"", "\"value\":1,\"outcome\""),
        ),
    ];
    for (why, p) in &refused {
        assert!(validate_prescan(&j(p)).is_err(), "{why} must refuse");
        let r = receipt("upload", &[member("w1/a.json", Some(p))]);
        assert_eq!(
            validate_upload_receipt(&r).unwrap_err().rule,
            "prescan",
            "{why}"
        );
    }
}

#[test]
fn ac6_verify_receipts_and_producer_members() {
    // a verify receipt lists read-back members — no prescan owed.
    validate_upload_receipt(&receipt("verify", &[member("w1/a.json", None)])).unwrap();
    // `scripts/hf-upload.sh` writes recorded_at/ticket/phase/recipe; /2 admits them.
    let mut r = receipt("upload", &[member("w1/a.json", Some(CLEAN))]);
    let Json::Obj(m) = &mut r else { unreachable!() };
    m.insert("recorded_at".into(), Json::str("2026-11-30T00:00:00Z"));
    m.insert("ticket".into(), Json::str("R8.3"));
    m.insert("phase".into(), Json::str("p1"));
    m.insert("recipe".into(), j(r#"{"path":"scripts/hf-upload.sh"}"#));
    validate_upload_receipt(&r).unwrap();
    // a /1 receipt (pre-REQ-LE-018) is not validated as /2.
    let Json::Obj(m) = &mut r else { unreachable!() };
    m.insert("schema".into(), Json::str("hh-archive-upload/1"));
    assert_eq!(validate_upload_receipt(&r).unwrap_err().rule, "schema");
}
