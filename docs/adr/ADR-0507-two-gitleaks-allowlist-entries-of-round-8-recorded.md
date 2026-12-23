# ADR-0507: The two `.gitleaks.toml` allowlist entries of Round 8 are recorded (retro-fitted record, GATE-G48)

- **Status:** Accepted. GATE-G48 item 2 (GATE DECISIONS 2026-12-23T21:23:07Z, received 2026-12-23T21:08:48Z: "Accept and record them (Recommended)") asks that both entries be recorded here. An agent wrote this record and does not sign.
- **Date:** 2026-12-23 (records entries of 2026-12-04 and 2026-12-07)
- **Ticket:** GATE-G48 (manifest 400); row DF-CAP8.1-4
- **Requirement ids:** REQ-LE-015 (its "SHALL cite an ADR" clause, expected ADR-0457).
- **Spec:** `docs/program/launch/launch-spec.md` §6.1 (REQ-LE-015; Q-L55). ADR-0457. Commits `2eaef500` (R8.21) and `ad5811d0` (R8.22a).
- **Rung (ADR-0024 obligation):** an explicit non-contract note. A retro-fitted record; `.gitleaks.toml` is not changed by this ADR.

## Context

REQ-LE-015: any change to `.gitleaks.toml` during the launch program "SHALL only narrow allowlists (adding commit, regex or field scope) and SHALL cite an ADR". CAP8.1 found two `[[allowlists]]` entries added in Round 8 that no ADR names (finding 11):

1. **`2eaef500` (R8.21, 2026-12-04).** Rule `private-key`, path `scripts/site/tests/test_dataset_scan.py`, commits `95310b5a` and `f15f33cd` only. The hits were two synthetic PEM test literals (a bare header, and a header with 70 `Q` bytes and a footer), not keys; the source now splits them (`docs/build/runs/R8.21.md`). No operator words about this entry were found in GATE DECISIONS or the GATE-G42 readout. The operator's acceptance is GATE-G48 item 2.
2. **`ad5811d0` (R8.22a, 2026-12-07).** Rule `generic-api-key`, path `docs/build/readouts/GATE-G42.md`, commit `85181bd0` only, a 40-lowercase-hex value: the public Hugging Face dataset revision id in an append-only act line. The operator's recorded words, LEDGER GATE DECISIONS row "R8.22a gitleaks allowlist (ad5811d0)", received 2026-12-07T20:28:05Z: "Keep it (Recommended)".

## Decision

1. **Both entries are accepted as recorded.** Each is scoped by commit, path and rule (and, for the second, a value shape), so a hit in any other commit, path or rule still reports.
2. **They narrow only in the sense REQ-LE-015 requires.** Each adds a commit-scoped exception; no existing allowlist widens.
3. **REQ-LE-015 reads MET** at GATE-G48, on ADR-0457 and this ADR.

## Consequences

- The full-history gitleaks scan stays rc 0 with both entries.
- The first entry's acceptance rests on GATE-G48 alone; this ADR says so rather than citing words that do not exist.

## Alternatives considered

- **An ADR-0457 dated addendum** (DF-CAP8.1-4's suggestion). The operator's GATE-G48 instruction named a short ADR.
- **Remove the entries.** Rejected: both commits are pushed and the scanned literals are not secrets.

## Revisit trigger

Reopen this ADR if either entry is widened or removed, or if a new `.gitleaks.toml` entry is added without an ADR.
