//! R8.31d acceptance (ADR-0494; GATE DECISIONS 2026-12-14T17:52:44Z "Tighten
//! the pattern, same row (Recommended)"): the `hf_token` row needs a real token
//! shape. Identifier-shaped bodies such as the CI step labels are no longer
//! matched; every real-shape token today's rule covers is still covered, kept
//! matches keep today's span, and no match is gained. Every token-shaped value
//! here is synthetic and built at run time (RI-10).

use std::process::Command;

use hharness_secrets::{SecretPattern, REGISTERED_PATTERNS};
use hharness_wire::sha256::sha256_hex;

const BIN: &str = env!("CARGO_BIN_EXE_hh-secret-scan");

/// The two CI step labels the attempt-3 and attempt-4 scans flagged.
const LABELS: [&str; 2] = [
    "hf_reference-check-offline",
    "hf_reference_v2-check-offline",
];

/// Attempt 3's battery record, step 15's `run` line, byte for byte (the
/// labels follow a JSON `\n` escape there).
const STEP15: &str = r#"   "run": "bash scripts/ci/lib-temp-hygiene.sh run check-site bash scripts/check-site.sh\nbash scripts/ci/lib-temp-hygiene.sh run check-site-head bash scripts/check-site.sh --head\nbash scripts/ci/lib-temp-hygiene.sh run check-site-profile-public bash scripts/check-site.sh --profile public\nbash scripts/ci/lib-temp-hygiene.sh run check-site-profile-public-head bash scripts/check-site.sh --profile public --head\nbash scripts/ci/lib-temp-hygiene.sh run check-publication bash scripts/check-publication.sh\nfor t in scripts/site/tests/test_*.py; do bash scripts/ci/lib-temp-hygiene.sh run \"$t\" python3 \"$t\"; done\nbash scripts/ci/lib-temp-hygiene.sh run spend_summary-check python3 scripts/spend/spend_summary.py --check\nbash scripts/ci/lib-temp-hygiene.sh run hf_reference-check-offline python3 scripts/external/hf_reference.py --check-offline\nbash scripts/ci/lib-temp-hygiene.sh run hf_reference_v2-check-offline python3 scripts/external/hf_reference_v2.py --check-offline\nbash scripts/ci/lib-temp-hygiene.sh run gap_extract-check-manifests python3 scripts/external/gap_extract.py --check-manifests\nbash scripts/ci/lib-temp-hygiene.sh run gap_analysis-check python3 scripts/external/gap_analysis.py --check\nbash scripts/ci/lib-temp-hygiene.sh run dataset-scan-check python3 scripts/dataset-scan.py --check\n",
"#;
const STEP15_SHA256: &str = "a6aff6a305a0409e78d90ceb0aad687c78e5d1a886f4bee7d6fb56178836cc49";

fn hf() -> SecretPattern {
    *REGISTERED_PATTERNS
        .iter()
        .find(|p| p.name == "hf_token")
        .expect("hf_token row registered")
}

/// A synthetic `[A-Za-z0-9]` run of `n` bytes over `alphabet`.
fn run(n: usize, alphabet: &[u8]) -> String {
    (0..n)
        .map(|i| alphabet[(i * 7 + 3) % alphabet.len()] as char)
        .collect()
}

const MIXED: &[u8] = b"Synth0Shape1Body2Only3Q";
const LETTERS: &[u8] = b"SynthShapeBodyOnlyQwErTy";
const LOWER: &[u8] = b"synthshapebodyonlyq";

/// A synthetic real-shape token: `hf_` + `n` alphanumerics.
fn tok(n: usize) -> String {
    format!("{}{}", "hf_", run(n, MIXED))
}

fn spans(text: &str) -> Vec<(usize, usize)> {
    hf().find_all(text)
}

fn scratch(tag: &str) -> std::path::PathBuf {
    let d = std::env::temp_dir().join(format!("hh-r8-31d-{}-{tag}", std::process::id()));
    std::fs::create_dir_all(&d).unwrap();
    d
}

#[test]
fn the_ci_step_labels_are_not_matched() {
    for label in LABELS {
        for text in [
            format!("run {label} python3 x.py"),
            format!("{{\"run\": \"a\\n{label} b\"}}"),
            format!("          bash scripts/ci/lib-temp-hygiene.sh run {label} python3 x.py"),
        ] {
            assert!(spans(&text).is_empty(), "{text:?}");
        }
    }
}

#[test]
fn the_cli_scans_step_15_clean_and_a_real_shape_token_after_an_escape_dirty() {
    assert_eq!(sha256_hex(STEP15.as_bytes()), STEP15_SHA256, "verbatim");
    let d = scratch("cli");
    let clean = d.join("step15.txt");
    std::fs::write(&clean, STEP15).unwrap();
    let o = Command::new(BIN)
        .args(["scan", clean.to_str().unwrap()])
        .output()
        .unwrap();
    assert_eq!(
        o.status.code(),
        Some(0),
        "{}",
        String::from_utf8_lossy(&o.stdout)
    );
    assert!(o.stdout.is_empty());
    let dirty = d.join("dirty.json");
    std::fs::write(
        &dirty,
        format!("{{\"stdout\": \"pytest\\n{} b\"}}\n", tok(30)),
    )
    .unwrap();
    let o = Command::new(BIN)
        .args(["scan", dirty.to_str().unwrap()])
        .output()
        .unwrap();
    assert_eq!(o.status.code(), Some(1));
    assert!(String::from_utf8_lossy(&o.stdout).ends_with(": pattern hf_token\n"));
    let _ = std::fs::remove_dir_all(&d);
}

#[test]
fn a_real_shape_token_glued_after_an_excluded_identifier_is_caught() {
    let t = tok(32);
    let text = format!("x {}{t} y", "hf_ab_");
    let got = spans(&text);
    assert_eq!(got.len(), 1, "{got:?}");
    assert_eq!(&text[got[0].0..got[0].1], t, "the span is the token's");
}

#[test]
fn oauth_bodies_keep_todays_span() {
    for body in [run(24, MIXED), format!("Ab_c-{}", run(18, MIXED))] {
        let t = format!("{}{body}", "hf_oauth_");
        let text = format!("a {t} b");
        assert_eq!(spans(&text), vec![(2, 2 + t.len())], "{body:?}");
    }
    // the neighbour: a word that is not `oauth` before a short run is excluded
    let text = format!("a {}ab-{} b", "hf_oauthx_", run(20, LOWER));
    assert!(spans(&text).is_empty());
}

#[test]
fn one_segment_bodies_keep_todays_span() {
    for word in ["r", "refresh", "abcdefghijklmnop"] {
        let t = format!("{}{word}_{}", "hf_", run(24, MIXED));
        let text = format!("a {t} b");
        assert_eq!(spans(&text), vec![(2, 2 + t.len())], "{word}");
    }
    // the neighbours: a 17-letter segment, and two segments, are excluded
    for word in ["abcdefghijklmnopq", "ab_cd"] {
        let text = format!("a {}{word}_{} b", "hf_", run(24, MIXED));
        assert!(spans(&text).is_empty(), "{word}");
    }
}

#[test]
fn a_real_shape_token_with_a_suffix_keeps_the_whole_run() {
    for suffix in ["_x", "-y"] {
        let t = format!("{}{suffix}", tok(20));
        let text = format!("a {t} b");
        assert_eq!(spans(&text), vec![(2, 2 + t.len())], "{suffix}");
    }
    // the neighbour: 19 alphanumerics before the suffix are excluded
    let text = format!("a {}{} b", tok(19), "_xyz");
    assert!(spans(&text).is_empty());
}

// ── the differential test: today's (2026-11-30) matcher as the oracle ──

/// A test-only copy of the 2026-11-30 `hf_token` matcher (prefix `hf_`,
/// `[A-Za-z0-9_-]` body of at least 20, identifier-or-JSON-escape boundary).
/// It lives here as the oracle and never in the library.
fn oracle(text: &str) -> Vec<(usize, usize)> {
    let b = text.as_bytes();
    let ident = |c: u8| c.is_ascii_alphanumeric() || c == b'_';
    let escape = |s: usize| {
        let before = &b[..s];
        if let [.., b'\\', b'b' | b'f' | b'n' | b'r' | b't'] = before {
            return true;
        }
        if let [.., b'\\', b'u', h0, h1, h2, h3] = before {
            return [h0, h1, h2, h3].iter().all(|h| h.is_ascii_hexdigit());
        }
        false
    };
    let mut out = Vec::new();
    let mut from = 0;
    while let Some(rel) = text[from..].find("hf_") {
        let start = from + rel;
        let body = start + 3;
        let mut end = body;
        while end < b.len() && (b[end].is_ascii_alphanumeric() || b[end] == b'_' || b[end] == b'-')
        {
            end += 1;
        }
        if end - body >= 20 && (start == 0 || !ident(b[start - 1]) || escape(start)) {
            out.push((start, end));
        }
        from = body;
    }
    out
}

/// The real-shape substrings starting at `q`: `hf_` + at least 20
/// alphanumerics, or `hf_oauth_` + today's body. Returns the end of the
/// shortest real-shape substring there, if any.
fn real_shape_end(b: &[u8], q: usize) -> Option<usize> {
    if !b[q..].starts_with(b"hf_") {
        return None;
    }
    let alnum = b[q + 3..]
        .iter()
        .take_while(|c| c.is_ascii_alphanumeric())
        .count();
    if alnum >= 20 {
        return Some(q + 3 + 20);
    }
    let body = b[q + 3..]
        .iter()
        .take_while(|c| c.is_ascii_alphanumeric() || **c == b'_' || **c == b'-')
        .count();
    (b[q + 3..].starts_with(b"oauth_") && body >= 20).then_some(q + 3 + body)
}

fn corpus() -> Vec<String> {
    let lefts = [
        "", " ", "\"", "=", "x", "_", "-", "\\n", "\\t", "\\r", "\\b", "\\f", "\\u000a", "\\\\n",
        "\\\"", "\\uZZZZ",
    ];
    let rights = ["", " ", "\"", "_x", "-y", ".py"];
    let mut bodies: Vec<String> = Vec::new();
    for n in [20, 29, 32, 34, 40] {
        for a in [LETTERS, MIXED, LOWER] {
            bodies.push(run(n, a));
        }
    }
    bodies.push(run(19, MIXED));
    for label in LABELS {
        bodies.push(label[3..].to_string());
    }
    bodies.push("hub_download_kwargs_for_testing".into());
    bodies.push("conversational_models".into());
    bodies.push(format!("oauth_{}", run(24, MIXED)));
    bodies.push(format!("oauth_Ab_c-{}", run(18, MIXED)));
    bodies.push("oauth_short-but-long-enough".into());
    for seg in [1, 16, 17] {
        for n in [19, 20, 24] {
            bodies.push(format!("{}_{}", run(seg, LOWER), run(n, MIXED)));
        }
    }
    // nestings to depth 2: a candidate inside another's body, the outer
    // bodies excluded, kept, or (with the `x` left context) unmatched today
    let outers = ["ab_", "ab-", "reference_", "ab", "refresh_", ""];
    let base = bodies.clone();
    let mut nested = Vec::new();
    for o in outers {
        for b in &base {
            nested.push(format!("{o}hf_{b}"));
        }
        nested.push(format!("{}_hf_{}", run(20, MIXED), base[0]));
    }
    let mut deep = Vec::new();
    for o in outers {
        for b in nested.iter().step_by(5) {
            deep.push(format!("{o}hf_{b}"));
        }
    }
    bodies.extend(nested);
    bodies.extend(deep);
    let mut out = Vec::new();
    for l in lefts {
        for b in &bodies {
            for r in rights {
                out.push(format!("{l}hf_{b}{r}"));
            }
        }
    }
    out
}

#[test]
fn differential_against_the_2026_11_30_matcher() {
    let mut strings = 0usize;
    let mut dropped = 0usize;
    let mut kept = 0usize;
    for text in corpus() {
        strings += 1;
        let b = text.as_bytes();
        let old = oracle(&text);
        let new = spans(&text);
        // P5, no gain: every new span lies inside some old span
        for &(s, e) in &new {
            assert!(
                old.iter().any(|&(a, c)| a <= s && e <= c),
                "P5 gain {:?} in {text:?}",
                (s, e)
            );
            // P3: a kept match has exactly today's span
            if let Some(&o) = old.iter().find(|&&(a, _)| a == s) {
                assert_eq!(o, (s, e), "P3 in {text:?}");
                kept += 1;
            }
        }
        // P1: every real-shape substring today's rule covers is still covered
        for &(a, c) in &old {
            if !new.contains(&(a, c)) {
                dropped += 1;
            }
            for q in a..c {
                if let Some(end) = real_shape_end(b, q) {
                    if end <= c {
                        assert!(
                            new.iter().any(|&(s, e)| s <= q && end <= e),
                            "P1 loss at {q} in {text:?}"
                        );
                    }
                }
            }
        }
    }
    eprintln!(
        "r8_31d differential: {strings} strings, {kept} kept matches, {dropped} dropped matches"
    );
    assert!(strings > 10_000 && dropped > 0 && kept > 0);
}
