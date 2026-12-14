//! The registered `pattern` detector set (§5g.3 §2 `redact`'s detector family;
//! ADR-0057 D5): a small, closed, deterministic list of provider-credential
//! shapes. Each pattern reports match **spans**, never captures — the matched
//! bytes are replaced before they can travel.
//!
//! The set is deliberately Stage-1-shaped: fixed prefix + character-class +
//! minimum-length matchers (no regex engine — the workspace is std-only).
//! Encoded-variant detection (base64/rot13/…) is the Stage-3 canary row
//! (ADR-0059; DF-S1.13-*) — a pattern only matches the *spelling* it declares.

/// A credential-shape detector — `find` returns every `(start, end)` byte span
/// in `text` matching the shape.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct SecretPattern {
    /// The registered pattern name (the `Hit.detector` detail and the
    /// tombstone label).
    pub name: &'static str,
    /// The literal prefix that anchors a candidate match.
    pub prefix: &'static str,
    /// The character class the token body must satisfy.
    pub charset: CharClass,
    /// The minimum body length after the prefix.
    pub min_len: usize,
    /// The left-boundary rule a match must satisfy before its prefix.
    pub boundary: Boundary,
    /// What the start of the body must look like, beyond `charset` and
    /// `min_len` ([`BodyShape::Any`] for every row but `hf_token`).
    pub shape: BodyShape,
}

/// The body-shape rule — what a candidate's body must start with. A shape
/// never changes a kept match's span (the whole `charset` run) and never
/// matches text the shape-free rule leaves unmatched.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum BodyShape {
    /// No rule beyond `charset` and `min_len`.
    Any,
    /// The Hugging Face spellings (2026-12-14 amendment): the body starts
    /// with at least `min_len` `[A-Za-z0-9]` (the user-token shape), or
    /// with `oauth_` (HF's documented OAuth spelling, kept on the shape-free
    /// rule), or with one segment of 1–16 `[a-z]`, `_`, then at least
    /// `min_len` `[A-Za-z0-9]` (an undocumented `hf_<word>_<token>`
    /// spelling). Identifier-shaped bodies (`hf_reference-check-offline`)
    /// fail all three.
    HfToken,
}

/// The left-boundary rule — what may precede a pattern's prefix.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Boundary {
    /// The prefix must not continue an identifier: the byte before it is
    /// absent or not `[A-Za-z0-9_]` (`Xsk-…` is not a token).
    Identifier,
    /// [`Boundary::Identifier`], **or** the byte before the prefix ends a
    /// JSON string escape — a single-letter escape `\b \f \n \r \t`, or
    /// the last hex digit of a `\uXXXX` escape — so a token that starts a
    /// line inside an escaped JSON string (`"…\nhf_…"`) still matches.
    /// Any backslash run before the escape letter counts (double-encoded
    /// JSON writes `\\n`): a scanner prefers the false positive to the miss.
    IdentifierOrJsonEscape,
}

/// The byte-class a token body must satisfy.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum CharClass {
    /// `[A-Za-z0-9]` plus `_` and `-`.
    Token,
    /// `[0-9A-Z]` only (e.g. AWS access-key bodies).
    UpperAlnum,
    /// Any non-whitespace, non-delimiter run (for `-----BEGIN … PRIVATE
    /// KEY-----`-style blocks the matcher is literal-block, handled specially).
    Literal,
}

impl SecretPattern {
    /// Every match span of this pattern in `text` (deterministic, leftmost).
    pub fn find_all(&self, text: &str) -> Vec<(usize, usize)> {
        let mut spans = Vec::new();
        let bytes = text.as_bytes();
        let mut from = 0;
        let mut excluded_until = 0;
        while let Some(rel) = text[from..].find(self.prefix) {
            let start = from + rel;
            if self.charset == CharClass::Literal {
                spans.push((start, start + self.prefix.len()));
                from = start + self.prefix.len();
                continue;
            }
            let body_start = start + self.prefix.len();
            let mut end = body_start;
            while end < bytes.len() && self.charset.admits(bytes[end]) {
                end += 1;
            }
            // A prefix inside the run of a candidate the shape-free rule
            // matches and the shape excludes is evaluated as if its boundary
            // held (recursively, only there): a real-shape token glued after
            // an excluded identifier stays caught.
            let on_boundary = self.boundary.admits(bytes, start) || start < excluded_until;
            if end - body_start >= self.min_len && on_boundary {
                if self.shape.admits(&bytes[body_start..end], self.min_len) {
                    spans.push((start, end));
                } else {
                    excluded_until = end;
                }
            }
            from = body_start.max(start + 1);
        }
        spans
    }
}

impl CharClass {
    fn admits(self, b: u8) -> bool {
        match self {
            CharClass::Token => b.is_ascii_alphanumeric() || b == b'_' || b == b'-',
            CharClass::UpperAlnum => b.is_ascii_uppercase() || b.is_ascii_digit(),
            CharClass::Literal => false,
        }
    }
}

impl BodyShape {
    /// Whether a body (the whole `charset` run after the prefix) has this
    /// shape; `min` is the row's `min_len`.
    fn admits(self, body: &[u8], min: usize) -> bool {
        let alnum_run = |b: &[u8]| b.iter().take_while(|c| c.is_ascii_alphanumeric()).count();
        match self {
            BodyShape::Any => true,
            BodyShape::HfToken => {
                if alnum_run(body) >= min || body.starts_with(b"oauth_") {
                    return true;
                }
                let word = body.iter().take_while(|c| c.is_ascii_lowercase()).count();
                (1..=16).contains(&word)
                    && body.get(word) == Some(&b'_')
                    && alnum_run(&body[word + 1..]) >= min
            }
        }
    }
}

impl Boundary {
    /// Whether a prefix starting at byte `start` of `bytes` sits on this
    /// boundary.
    fn admits(self, bytes: &[u8], start: usize) -> bool {
        if start == 0 || !is_ident_char(bytes[start - 1]) {
            return true;
        }
        match self {
            Boundary::Identifier => false,
            Boundary::IdentifierOrJsonEscape => ends_json_escape(bytes, start),
        }
    }
}

/// Whether the bytes just before `start` end a JSON string escape:
/// `\\[bfnrt]`, or `\\u` + four hex digits.
fn ends_json_escape(bytes: &[u8], start: usize) -> bool {
    let before = &bytes[..start];
    if let [.., b'\\', b'b' | b'f' | b'n' | b'r' | b't'] = before {
        return true;
    }
    if let [.., b'\\', b'u', h0, h1, h2, h3] = before {
        return [h0, h1, h2, h3].iter().all(|h| h.is_ascii_hexdigit());
    }
    false
}

fn is_ident_char(b: u8) -> bool {
    b.is_ascii_alphanumeric() || b == b'_'
}

/// The Stage-1 registered pattern set — the provider-token shapes `redact`'s
/// `pattern` detector sweeps. Ordered by name; the set is closed (growth is a
/// new registered row, not a caller-supplied pattern).
pub const REGISTERED_PATTERNS: &[SecretPattern] = &[
    SecretPattern {
        name: "google_api_key",
        prefix: "AIza",
        charset: CharClass::Token,
        min_len: 35,
        boundary: Boundary::Identifier,
        shape: BodyShape::Any,
    },
    SecretPattern {
        name: "aws_access_key",
        prefix: "AKIA",
        charset: CharClass::UpperAlnum,
        min_len: 16,
        boundary: Boundary::Identifier,
        shape: BodyShape::Any,
    },
    SecretPattern {
        name: "github_token",
        prefix: "ghp_",
        charset: CharClass::Token,
        min_len: 20,
        boundary: Boundary::Identifier,
        shape: BodyShape::Any,
    },
    SecretPattern {
        name: "github_oauth",
        prefix: "gho_",
        charset: CharClass::Token,
        min_len: 20,
        boundary: Boundary::Identifier,
        shape: BodyShape::Any,
    },
    SecretPattern {
        name: "github_pat",
        prefix: "github_pat_",
        charset: CharClass::Token,
        min_len: 20,
        boundary: Boundary::Identifier,
        shape: BodyShape::Any,
    },
    // hf_token — registered 2026-11-28 (the p4c archive repair; R7.10).
    // Amended 2026-11-30 (R8.3; REQ-LE-006; ADR-0457): the left boundary
    // also admits the end of a JSON string escape. Note 55 F2: 5 of the 34
    // `hf_` occurrences in an escaped JSON record followed `\n` and were
    // missed. Pin: `json_escape_before_hf_prefix_pin_2026_11_30`.
    // Amended 2026-12-14 (R8.31d; ADR-0494): the body needs a real token
    // shape (`BodyShape::HfToken`); prefix, boundary, minimum and kept spans
    // are unchanged and no match is gained. CI step labels such as
    // `hf_reference-check-offline` no longer match. Pins: `tests/r8_31d.rs`.
    SecretPattern {
        name: "hf_token",
        prefix: "hf_",
        charset: CharClass::Token,
        min_len: 20,
        boundary: Boundary::IdentifierOrJsonEscape,
        shape: BodyShape::HfToken,
    },
    SecretPattern {
        name: "openai_key",
        prefix: "sk-",
        charset: CharClass::Token,
        min_len: 20,
        boundary: Boundary::Identifier,
        shape: BodyShape::Any,
    },
    SecretPattern {
        name: "pem_private_key",
        prefix: "-----BEGIN ",
        charset: CharClass::Literal,
        min_len: 0,
        boundary: Boundary::Identifier,
        shape: BodyShape::Any,
    },
    SecretPattern {
        name: "slack_token",
        prefix: "xox",
        charset: CharClass::Token,
        min_len: 12,
        boundary: Boundary::Identifier,
        shape: BodyShape::Any,
    },
];

/// Whether a `-----BEGIN <…> PRIVATE KEY-----` block actually follows a
/// `pem_private_key` prefix hit — the literal pattern's second-stage check.
/// `find_all` for `Literal` returns the prefix span; callers that want the
/// *semantic* "private key block" check this tail. `redact` treats a bare
/// `-----BEGIN ` as a hit regardless — a PEM header alone is already a
/// credential-shaped string.
pub fn pem_block_is_private_key(text_after_prefix: &str) -> bool {
    text_after_prefix.contains("PRIVATE KEY-----")
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn hf_token_shape_registers_and_matches() {
        // 2026-11-28 regression pin: a task-baked `hf_…` credential in
        // sanitize-git-repo store-blobs escaped the p4c archive prescan
        // (the pattern set lacked the HF spelling) and reached the public
        // dataset — GitHub push protection caught the same value in the
        // window record. The hf_token row closes the gap.
        let pat = REGISTERED_PATTERNS
            .iter()
            .find(|p| p.name == "hf_token")
            .expect("hf_token row registered");
        let hits = pat.find_all("echo 'hf_abcdefghij0123456789abcdefghijklmnopqrst' > t");
        assert_eq!(hits.len(), 1);
        // too short / glued to an identifier → no hit
        assert!(pat.find_all("hf_short").is_empty());
        assert!(pat
            .find_all("xhf_abcdefghij0123456789abcdefghijklmnopqrst")
            .is_empty());
    }

    /// A synthetic `hf_` token body (built at run time — never a literal
    /// token in the source; RI-10).
    fn synthetic_hf() -> String {
        format!("hf_{}", "Synth0Fixture1Value2For3Pin4Only5")
    }

    #[test]
    fn json_escape_before_hf_prefix_pin_2026_11_30() {
        // 2026-11-30 regression pin (REQ-LE-006; note 55 F2): inside an
        // escaped JSON string a token that starts a line follows `\n`, an
        // identifier byte, so the identifier boundary missed 5 of the 34
        // `hf_` occurrences in the p4c record. Synthetic value, same shape.
        let pat = REGISTERED_PATTERNS
            .iter()
            .find(|p| p.name == "hf_token")
            .expect("hf_token row registered");
        let tok = synthetic_hf();
        // The last case (`\\"`) is a control: `"` was already a boundary.
        for esc in [
            "\\n", "\\t", "\\r", "\\b", "\\f", "\\u000a", "\\\\n", "\\\"",
        ] {
            let text = format!("{{\"stdout\": \"line one{esc}{tok} tail\"}}");
            let hits = pat.find_all(&text);
            assert_eq!(hits.len(), 1, "escape {esc:?} must leave a boundary");
            let (s, e) = hits[0];
            assert_eq!(
                &text[s..e],
                tok,
                "escape {esc:?}: the span is the token only"
            );
        }
        // The identifier boundary still holds where no escape ends:
        // `xhf_…`, `nhf_…` (a bare `n`), `\uZZZZhf_…` (not hex), and a
        // prefix glued to a word.
        for glued in ["x", "n", "\\uZZZZ", "word"] {
            assert!(
                pat.find_all(&format!("a {glued}{tok} b")).is_empty(),
                "{glued:?} glued to the prefix is not a boundary"
            );
        }
    }

    #[test]
    fn json_escape_boundary_is_scoped_to_its_dated_rows() {
        // Every other row keeps the identifier boundary until its own dated
        // amendment (ADR-0457): `\n` + a GitHub-token shape stays unmatched.
        for p in REGISTERED_PATTERNS {
            let want = if p.name == "hf_token" {
                Boundary::IdentifierOrJsonEscape
            } else {
                Boundary::Identifier
            };
            assert_eq!(p.boundary, want, "{}", p.name);
        }
        let gh = REGISTERED_PATTERNS
            .iter()
            .find(|p| p.name == "github_token")
            .unwrap();
        let text = format!("a\\n{}{} b", "ghp_", "Synth0Fixture1Value2For3");
        assert!(gh.find_all(&text).is_empty());
    }
}
