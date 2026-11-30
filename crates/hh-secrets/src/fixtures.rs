//! `fixtures` — the benchmark-fixture registry (launch spec REQ-LE-004;
//! ADR-0457 records the rationale). Rows key a planted benchmark fixture by
//! the sha256 + length + detector of its exact bytes, never by value (the
//! codec sweeps its own text and refuses any hit). Only a `pattern` hit is
//! dispositioned, and only by a row naming that pattern; a same-shape value
//! with another digest stays a leak. Committed registry:
//! `scripts/secret-scan/benchmark-fixtures.json`.

use std::collections::BTreeSet;

use hharness_wire::json::{self, Json};
use hharness_wire::sha256::sha256_hex;

use crate::mask::MaskSet;
use crate::patterns::REGISTERED_PATTERNS;
use crate::redact::{detect, hit_to_leak, DetectorKind, DetectorSet, Leak, ScanTarget};

/// The registry document's schema.
pub const FIXTURE_REGISTRY_SCHEMA: &str = "hh-benchmark-fixture-registry/1";

/// The detector spelling for a row a non-`hh-secret-scan` scanner reports
/// (`gitleaks:<rule>`); such rows are recorded dispositions, never consulted
/// by [`registry_scan`].
pub const GITLEAKS_DETECTOR_PREFIX: &str = "gitleaks:";

const TOP_MEMBERS: &[&str] = &["schema", "description", "rows"];
const ROW_MEMBERS: &[&str] = &[
    "id",
    "sha256",
    "length",
    "detector",
    "upstream",
    "derivation",
    "reason",
    "evidence",
];
const UPSTREAM_MEMBERS: &[&str] = &["repo", "commit", "path", "name"];

/// One registered fixture — identity by digest, provenance by locator.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct FixtureRow {
    /// The row id (`FX-<SOURCE>-<NN>`) dispositions cite.
    pub id: String,
    /// Lowercase hex sha256 of the fixture's exact bytes.
    pub sha256: String,
    /// The fixture's byte length.
    pub length: usize,
    /// A registered pattern name, or `gitleaks:<rule>`.
    pub detector: String,
}

/// A parsed, validated registry.
#[derive(Debug, Clone, Default, PartialEq, Eq)]
pub struct FixtureRegistry {
    rows: Vec<FixtureRow>,
}

/// A pattern hit dispositioned by a registry row — content-free.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct FixtureDisposition {
    /// Where the hit was found.
    pub target: ScanTarget,
    /// The registered pattern that fired.
    pub pattern: String,
    /// The registry row id that dispositions it.
    pub row: String,
}

/// The registry scan's verdict: undispositioned leaks and the dispositions.
#[derive(Debug, Clone, Default, PartialEq, Eq)]
pub struct RegistryScan {
    /// Every hit no row dispositions — a non-empty list fails the scan.
    pub leaks: Vec<Leak>,
    /// Every pattern hit a registry row dispositions.
    pub dispositions: Vec<FixtureDisposition>,
}

fn is_hex64(s: &str) -> bool {
    s.len() == 64 && s.bytes().all(|b| matches!(b, b'0'..=b'9' | b'a'..=b'f'))
}

/// Whether `s` is a registry row id `FX-<SOURCE>-<NN>` (`<SOURCE>` uppercase
/// alphanumeric, `<NN>` ≥ 2 digits) — the one grammar receipts cite.
pub fn is_row_id(s: &str) -> bool {
    let mut parts = s.split('-');
    let (Some("FX"), Some(src), Some(n), None) =
        (parts.next(), parts.next(), parts.next(), parts.next())
    else {
        return false;
    };
    !src.is_empty()
        && src
            .bytes()
            .all(|b| b.is_ascii_uppercase() || b.is_ascii_digit())
        && n.len() >= 2
        && n.bytes().all(|b| b.is_ascii_digit())
}

fn obj<'a>(
    v: &'a Json,
    what: &str,
    allowed: &[&str],
) -> Result<&'a std::collections::BTreeMap<String, Json>, String> {
    let Json::Obj(m) = v else {
        return Err(format!("{what} must be an object"));
    };
    if let Some(k) = m.keys().find(|k| !allowed.contains(&k.as_str())) {
        return Err(format!("{what} unknown member {k}"));
    }
    Ok(m)
}

fn nonempty_str<'a>(
    m: &'a std::collections::BTreeMap<String, Json>,
    key: &str,
    what: &str,
) -> Result<&'a str, String> {
    match m.get(key).and_then(Json::as_str) {
        Some(s) if !s.trim().is_empty() => Ok(s),
        _ => Err(format!("{what}.{key} must be a non-empty string")),
    }
}

impl FixtureRegistry {
    /// Parse and validate a registry document (closed codec). Refuses a
    /// document whose own bytes carry a registered-pattern hit — the
    /// registry is keyed by digest, never by value.
    pub fn parse(text: &str) -> Result<FixtureRegistry, String> {
        let own_hits = detect(text, &DetectorSet::standard(MaskSet::default()))
            .into_iter()
            .filter(|h| h.detector != DetectorKind::PlaceholderPassthrough)
            .count();
        if own_hits > 0 {
            return Err(format!(
                "registry text carries {own_hits} credential-shaped value(s) — rows are keyed by sha256, never by value"
            ));
        }
        let doc = json::parse(text).map_err(|e| e.to_string())?;
        let top = obj(&doc, "registry", TOP_MEMBERS)?;
        if top.get("schema").and_then(Json::as_str) != Some(FIXTURE_REGISTRY_SCHEMA) {
            return Err(format!("schema is not {FIXTURE_REGISTRY_SCHEMA}"));
        }
        let Some(Json::Arr(raw_rows)) = top.get("rows") else {
            return Err("rows must be an array".into());
        };
        let mut ids = BTreeSet::new();
        let mut keys = BTreeSet::new();
        let mut rows = Vec::new();
        for (i, r) in raw_rows.iter().enumerate() {
            let what = format!("rows[{i}]");
            let m = obj(r, &what, ROW_MEMBERS)?;
            for k in ROW_MEMBERS {
                if !m.contains_key(*k) {
                    return Err(format!("{what}.{k} required"));
                }
            }
            let id = nonempty_str(m, "id", &what)?;
            if !is_row_id(id) {
                return Err(format!("{what}.id {id:?} is not FX-<SOURCE>-<NN>"));
            }
            if !ids.insert(id.to_string()) {
                return Err(format!("{what}.id {id} is duplicated"));
            }
            let sha = nonempty_str(m, "sha256", &what)?;
            if !is_hex64(sha) {
                return Err(format!("{what}.sha256 must be 64 lowercase hex"));
            }
            let length = match m.get("length").and_then(Json::as_int) {
                Some(n) if n > 0 => n as usize,
                _ => return Err(format!("{what}.length must be a positive integer")),
            };
            let detector = nonempty_str(m, "detector", &what)?;
            let known_pattern = REGISTERED_PATTERNS.iter().any(|p| p.name == detector);
            let gitleaks_rule = detector
                .strip_prefix(GITLEAKS_DETECTOR_PREFIX)
                .is_some_and(|r| !r.is_empty());
            if !known_pattern && !gitleaks_rule {
                return Err(format!(
                    "{what}.detector {detector:?} is neither a registered pattern nor gitleaks:<rule>"
                ));
            }
            if !keys.insert((detector.to_string(), sha.to_string())) {
                return Err(format!("{what} repeats a (detector, sha256) key"));
            }
            let up = obj(
                &m["upstream"],
                &format!("{what}.upstream"),
                UPSTREAM_MEMBERS,
            )?;
            for k in UPSTREAM_MEMBERS {
                nonempty_str(up, k, &format!("{what}.upstream"))?;
            }
            for k in ["derivation", "reason", "evidence"] {
                nonempty_str(m, k, &what)?;
            }
            rows.push(FixtureRow {
                id: id.to_string(),
                sha256: sha.to_string(),
                length,
                detector: detector.to_string(),
            });
        }
        Ok(FixtureRegistry { rows })
    }

    /// The validated rows, in document order.
    pub fn rows(&self) -> &[FixtureRow] {
        &self.rows
    }

    /// The row dispositioning `matched` as a hit of `pattern` — exact
    /// length, digest and detector, or `None`.
    pub fn lookup(&self, pattern: &str, matched: &str) -> Option<&FixtureRow> {
        let digest = sha256_hex(matched.as_bytes());
        self.rows
            .iter()
            .find(|r| r.detector == pattern && r.length == matched.len() && r.sha256 == digest)
    }
}

/// `registry_scan(items, detectors, registry)` — [`crate::leak_scan`] with
/// registry dispositions: a `pattern` hit whose exact span a row names is a
/// [`FixtureDisposition`]; every other hit is a leak, as `leak_scan` reports
/// it. An empty registry reproduces `leak_scan` exactly.
pub fn registry_scan(
    items: &[(ScanTarget, &str)],
    detectors: &DetectorSet,
    registry: &FixtureRegistry,
) -> RegistryScan {
    let mut out = RegistryScan::default();
    for (target, text) in items {
        for h in detect(text, detectors) {
            if h.detector == DetectorKind::Pattern {
                let pattern = h.tombstone.as_ref().map(|t| t.label.clone());
                if let Some(row) = pattern
                    .as_deref()
                    .and_then(|p| registry.lookup(p, &text[h.span.0..h.span.1]))
                {
                    out.dispositions.push(FixtureDisposition {
                        target: target.clone(),
                        pattern: row.detector.clone(),
                        row: row.id.clone(),
                    });
                    continue;
                }
            }
            out.leaks.extend(hit_to_leak(target, h));
        }
    }
    out
}

#[cfg(test)]
mod tests {
    use super::*;

    fn synthetic(prefix: &str, body: &str) -> String {
        format!("{prefix}{body}")
    }

    fn registry_for(values: &[(&str, &str, &str)]) -> String {
        let rows: Vec<String> = values
            .iter()
            .map(|(id, det, v)| {
                format!(
                    r#"{{"id":"{id}","sha256":"{}","length":{},"detector":"{det}","upstream":{{"repo":"example/upstream","commit":"0000000","path":"tests/t.py","name":"SYNTH"}},"derivation":"verbatim","reason":"synthetic test fixture","evidence":"unit test"}}"#,
                    sha256_hex(v.as_bytes()),
                    v.len()
                )
            })
            .collect();
        format!(
            r#"{{"schema":"{FIXTURE_REGISTRY_SCHEMA}","rows":[{}]}}"#,
            rows.join(",")
        )
    }

    #[test]
    fn a_row_dispositions_only_its_own_detector_and_exact_span() {
        let fx = synthetic("hf_", "Synth0Registered1Fixture2Body3x");
        let reg =
            FixtureRegistry::parse(&registry_for(&[("FX-TEST-01", "github_token", &fx)])).unwrap();
        let det = DetectorSet::standard(MaskSet::default());
        // wrong detector → leak
        let scan = registry_scan(&[(ScanTarget::Artifact("f".into()), &fx)], &det, &reg);
        assert!(scan.dispositions.is_empty());
        assert_eq!(scan.leaks.len(), 1);
        // a longer span containing the fixture is a different value → leak
        let reg =
            FixtureRegistry::parse(&registry_for(&[("FX-TEST-01", "hf_token", &fx)])).unwrap();
        let longer = format!("{fx}Z");
        let scan = registry_scan(&[(ScanTarget::Artifact("f".into()), &longer)], &det, &reg);
        assert!(scan.dispositions.is_empty());
        assert_eq!(scan.leaks.len(), 1);
    }

    #[test]
    fn known_values_are_never_fixtures() {
        let fx = synthetic("hf_", "Synth0Registered1Fixture2Body3x");
        let reg =
            FixtureRegistry::parse(&registry_for(&[("FX-TEST-01", "hf_token", &fx)])).unwrap();
        let mut masks = MaskSet::default();
        masks.insert(crate::mask::MaskEntry {
            channel_id: "HF_WRITE_TOKEN".into(),
            revision: 0,
            value: fx.clone(),
            fingerprint: crate::types::SecretFingerprint {
                channel_id: "HF_WRITE_TOKEN".into(),
                revision: 0,
                digest: "0".repeat(32),
            },
            live: true,
            placeholder: None,
        });
        let det = DetectorSet::standard(masks);
        let scan = registry_scan(&[(ScanTarget::Artifact("f".into()), &fx)], &det, &reg);
        assert!(
            scan.dispositions.is_empty(),
            "a mask-set value is a real secret"
        );
        assert_eq!(scan.leaks.len(), 1);
        assert_eq!(scan.leaks[0].detector, DetectorKind::KnownValue);
    }

    #[test]
    fn empty_registry_reproduces_leak_scan() {
        let text = format!("x {} y", synthetic("ghp_", "Synth0Value1Body2Pad3"));
        let det = DetectorSet::standard(MaskSet::default());
        let items = [(ScanTarget::Artifact("f".into()), text.as_str())];
        let scan = registry_scan(&items, &det, &FixtureRegistry::default());
        assert_eq!(scan.leaks, crate::leak_scan(&items, &det));
        assert!(scan.dispositions.is_empty());
    }

    #[test]
    fn codec_refuses_values_bad_keys_and_unknown_members() {
        let fx = synthetic("hf_", "Synth0Registered1Fixture2Body3x");
        let good = registry_for(&[("FX-TEST-01", "hf_token", &fx)]);
        assert!(FixtureRegistry::parse(&good).is_ok());
        // a value anywhere in the document refuses the registry
        let leaked = good.replace("synthetic test fixture", &fx);
        assert!(FixtureRegistry::parse(&leaked)
            .unwrap_err()
            .contains("never by value"));
        for (from, to, why) in [
            ("\"FX-TEST-01\"", "\"fx-1\"", "id"),
            ("\"hf_token\"", "\"hf_tokens\"", "detector"),
            ("\"verbatim\"", "\"\"", "derivation"),
            ("\"evidence\"", "\"evidance\"", "member"),
            (FIXTURE_REGISTRY_SCHEMA, "hh-other/1", "schema"),
        ] {
            assert!(
                FixtureRegistry::parse(&good.replacen(from, to, 1)).is_err(),
                "{why} must refuse"
            );
        }
        let sha = sha256_hex(fx.as_bytes());
        assert!(FixtureRegistry::parse(&good.replace(&sha, &sha.to_uppercase())).is_err());
        let dup = registry_for(&[
            ("FX-TEST-01", "hf_token", &fx),
            ("FX-TEST-01", "hf_token", "x"),
        ]);
        assert!(FixtureRegistry::parse(&dup)
            .unwrap_err()
            .contains("duplicated"));
        let same_key = registry_for(&[
            ("FX-TEST-01", "hf_token", &fx),
            ("FX-TEST-02", "hf_token", &fx),
        ]);
        assert!(FixtureRegistry::parse(&same_key).is_err());
        let gl = registry_for(&[("FX-TEST-01", "gitleaks:generic-api-key", "v")]);
        assert!(FixtureRegistry::parse(&gl).is_ok());
    }
}
