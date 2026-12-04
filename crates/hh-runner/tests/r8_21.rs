//! R8.21 acceptance (launch spec REQ-LB-333/334/335; ADR-0474; the
//! 2026-11-30 operator note on the R8.21 contract): the
//! `hh-archive-upload/2` codec admits the public-target receipts
//! `scripts/hf-upload.sh` writes — only with their authorizing
//! `dataset.public_release` citation — and the `delete` act's receipt,
//! and refuses any receipt string that names a home directory (the
//! REQ-LB-335 receipt lint).

use hharness_runner::archive_upload::{upload_receipt, validate_upload_receipt};
use hharness_wire::json::{parse, Json};

const CLEAN: &str = r#"{"outcome":"clean","detector_counts":{},"dispositions":[]}"#;
const CITE: &str = "docs/build/readouts/GATE-G42.md#DS-1";

fn j(s: &str) -> Json {
    parse(s).expect("test JSON parses")
}

fn member(path: &str, prescan: bool) -> Json {
    let pre = if prescan {
        format!(r#","prescan":{CLEAN}"#)
    } else {
        String::new()
    };
    j(&format!(
        r#"{{"path":"{path}","sha256":"{}","bytes":3{pre}}}"#,
        "a".repeat(64)
    ))
}

fn receipt(kind: &str, visibility: &str, release: Option<&str>, files: &[Json]) -> Json {
    let mut r = upload_receipt(
        kind,
        "W1",
        ("hh/receipts", "r1", visibility),
        files,
        true,
        &[],
        (kind == "verify").then_some("archive_verified"),
    );
    if let (Some(rel), Json::Obj(m)) = (release, &mut r) {
        if let Some(Json::Obj(ds)) = m.get_mut("dataset") {
            ds.insert("public_release".into(), Json::str(rel));
        }
    }
    r
}

fn rule(r: &Json) -> &'static str {
    validate_upload_receipt(r).unwrap_err().rule
}

#[test]
fn a_public_receipt_validates_only_with_its_release_citation() {
    let files = [member("README.md", true)];
    validate_upload_receipt(&receipt("upload", "public", Some(CITE), &files)).unwrap();
    validate_upload_receipt(&receipt(
        "upload",
        "public",
        Some("docs/results/publication/phase-4-2026-11-28.json"),
        &files,
    ))
    .unwrap();
    // the pre-R8.21 refusal still holds for a bare public target …
    assert_eq!(
        rule(&receipt("upload", "public", None, &files)),
        "dataset.not_private"
    );
    // … for an empty, absolute or escaping citation …
    for bad in ["", "#DS-1", "/etc/release.json", "docs/../../x.md"] {
        assert_eq!(
            rule(&receipt("upload", "public", Some(bad), &files)),
            "dataset.not_private",
            "{bad:?} must refuse"
        );
    }
    // … for any other visibility, and a private receipt carries no citation.
    assert_eq!(
        rule(&receipt("upload", "internal", Some(CITE), &files)),
        "dataset.not_private"
    );
    assert_eq!(
        rule(&receipt("upload", "private", Some(CITE), &files)),
        "dataset"
    );
    validate_upload_receipt(&receipt("upload", "private", None, &files)).unwrap();
}

#[test]
fn the_delete_act_receipt_validates_and_pins_its_members() {
    let removed = [member("README.md", false)];
    validate_upload_receipt(&receipt("delete", "public", Some(CITE), &removed)).unwrap();
    // a removed member still pins its bytes by sha256
    let bad = [j(r#"{"path":"README.md","sha256":"abc","bytes":3}"#)];
    assert_eq!(
        rule(&receipt("delete", "public", Some(CITE), &bad)),
        "files"
    );
    assert_eq!(
        rule(&receipt("purge", "public", Some(CITE), &removed)),
        "kind"
    );
}

#[test]
fn a_home_path_anywhere_in_a_receipt_refuses() {
    let files = [member("README.md", true)];
    for (home, refused) in [
        (
            "/Users/someone/hh-retained/p4c-upload-stage/README.md",
            true,
        ),
        ("/home/runner/stage/README.md", true),
        ("~/stage/README.md", true),
        ("cp ~/x README.md", true),
        ("/tmp/hh-card/README.md", false),
        ("a~/b", false),
    ] {
        let cmd = j(&format!(
            r#"{{"argv_redacted":["upload","hh/receipts","{home}"]}}"#
        ));
        let r = upload_receipt(
            "upload",
            "W1",
            ("hh/receipts", "r1", "private"),
            &files,
            true,
            &[cmd],
            None,
        );
        match validate_upload_receipt(&r) {
            Err(e) => assert!(refused && e.rule == "hygiene", "{home}: {e}"),
            Ok(()) => assert!(!refused, "{home} must refuse"),
        }
    }
}
