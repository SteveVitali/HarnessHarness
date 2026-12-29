# ADR-0516: R9.6 test robustness — the per-crate shared request reader, the SSE-client reader that fails loudly, mediator readiness by its ready line, and a seeding lease that outlasts the seed

- **Status:** Accepted
- **Date:** 2026-12-29
- **Ticket:** R9.6 (manifest 408)
- **Requirement ids:** none owned. DF rows: DF-R8.21a-1, DF-R8.29-1, DF-R8.30-1.
- **Spec:** `docs/tickets/408_R9.6__rust-test-robustness.md` deliverables 1–4; ADR-0364 D1 (the shared HTTP codec); CC1; R8.21a's run ledger (the per-crate loopback fixture precedent, DF-R8.5-1).
- **Rung (ADR-0024 obligation):** an explicit non-contract note — test code under `crates/*/tests/` only; no product code, no `hh-embed/1` schema, kernel or default changes.

## Context

DF-R8.21a-1 names nine test files whose hand-rolled HTTP reader ended a request on a read error. Its exit asks for the shared codec `hharness_wire::http::read_request`, or one shared test fixture over it, that fails loudly on a read error or a short body. Three facts shaped how that was done. First, Rust test crates in different packages cannot share a module. Second, the batteries assert on the raw request text (header spelling included), while the codec lowercases header names. Third, one of the nine loops (`crates/hh-mcp-lab/tests/r2_19.rs` `read_until`) is not a request reader at all: it is the test client reading the server's live, close-delimited `text/event-stream` response.

The two load-sensitive families had test-side causes, both found under induced CPU load (run ledger `docs/build/runs/R9.6.md` § Root cause). `r6_45k` treated the mediator's socket file as readiness, but the file appears at `bind(2)`, before `listen(2)`. `r6_11` seeded its orphan under a 400 ms writer lease that a loaded host outlived.

## Decision

1. **One request reader per crate, over the codec.** `crates/hh-embed/tests/loopback_fixture/mod.rs` (R8.21a's module) and a new `crates/hh-gateway/tests/loopback_fixture/mod.rs` each carry `read_whole_request` and `must_read_request`. `read_whole_request` lets `read_request` decide the framing, while a recording adapter keeps the raw bytes; bytes read ahead are trimmed. A read error, a short body, or a connection that sends no complete request is an `Err`. `must_read_request` sets the stream blocking with a per-read bound that is never tighter than the old whole-request deadline (15 s in hh-embed, 10 s in hh-gateway) and panics with the cause. The second copy is the cost of the package boundary (R8.21a kept hh-env's and hh-embed's apart for the same reason). The codec itself stays single (CC1).
2. **`r2_19`'s `read_until` fails loudly, on the raw stream.** The response is raw SSE bytes delimited by close, with no framing for the codec to apply, so the request codec does not fit. The DF row's requirement that the reader fail loudly is met directly: any read error other than the poll's own timeout panics with its cause and the bytes read so far. This is the one item met differently from the row's wording "replaced by the shared codec".
3. **F-19 classification.** `crates/hh-embed/tests/r4_7e.rs` (a fake provider that read only the head) and `crates/hh-env/tests/r6_45.rs` (two loop-accept upstream fixtures) are request readers. Both move to the codec. `r6_45` skips a connection that closes before a complete head, so a raced early connection cannot consume the fixture, and panics on a read error or a short body.
4. **Mediator readiness is its `ready` line** (`crates/hh-env/tests/r6_45k.rs` `spawn_mediator`). The test now reads the mediator's `ready socket=…` stdout line, printed once the listener is bound and listening and the effect scope is open, as `r6_45.rs` already did. It then drains stdout. The mediator binary is unchanged.
5. **The seeding lease outlasts the seed** (`crates/hh-hosting/tests/r6_11.rs`). `SEED_LEASE_MS = 3_000` replaces 400 ms. The test then waits until that lease's own `expires_at_ms` has passed, by the store's wall clock, instead of sleeping a fixed 450 ms. The writer still dies holding its lease, the proxy's takeover is still the recorded fenced row, and every assertion is unchanged.

## Consequences

- A fixture can no longer answer a partial request as if it were complete. A malformed request now fails its battery with a named cause instead of slipping through.
- `crash_recovery_settles_orphans_bounded` takes about 3 s instead of about 0.5 s.
- The two loopback modules must stay in step. Each one's doc comment names the other.
- The product's readiness contract is unchanged: a caller that polls for the socket file can still race `listen(2)`. The in-tree callers that read the `ready` line (`r6_45`, now `r6_45k`) do not.

## Alternatives considered

- *A public reader in `hharness-wire` that returns the raw bytes.* Rejected: it adds product API (and an ADR-level contract) only to serve tests.
- *A `#[path]` include of one module across packages.* Rejected: there is no precedent in the tree, it breaks package isolation, and it ships broken test paths in published crates.
- *A connect retry in `r6_45k`.* Rejected: it hides the readiness defect and would read as a re-run counted as a pass.
- *Renewing the 400 ms seeding lease before each write.* Rejected: it narrows the race without removing it.

## Revisit trigger

Reopen this ADR if a third package needs the loopback request reader, if the mediator's `ready` line changes or a product caller starts relying on the socket file for readiness, or if `crash_recovery_settles_orphans_bounded` is fenced again under load.
