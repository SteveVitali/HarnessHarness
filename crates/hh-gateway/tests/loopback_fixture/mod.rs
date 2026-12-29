//! The loopback HTTP request reader shared by the hh-gateway batteries
//! `r4_5b_transport.rs`, `r4_5d.rs` and `r6_7.rs` (R9.6, DF-R8.21a-1): one
//! reader over the repository's HTTP codec instead of a hand-rolled loop in
//! each one-shot upstream. The hh-embed batteries carry the same reader in
//! `crates/hh-embed/tests/loopback_fixture/mod.rs` (R8.21a's per-crate
//! precedent: test crates cannot share a module). Not a test target itself
//! — Cargo builds only `tests/*.rs` (and `tests/*/main.rs`) as targets.
#![allow(dead_code)]

use std::io::{BufReader, Read};
use std::net::TcpStream;
use std::time::Duration;

/// The body bound for a fixture read — far above any request the batteries
/// send; a larger declared body is a fixture failure, never a truncation.
const MAX_BODY: usize = 16 << 20;

/// The per-read idle bound for an accepted upstream stream: the 10 s
/// whole-request deadline the hand-rolled readers carried, now applied to
/// each read, so it is never tighter than before.
const UPSTREAM_IDLE: Duration = Duration::from_secs(10);

/// Keeps every byte the codec consumes, so a test asserts on the request
/// exactly as it crossed the wire (header spelling included).
struct Recording<'a, S: Read> {
    inner: &'a mut S,
    seen: Vec<u8>,
}

impl<S: Read> Read for Recording<'_, S> {
    fn read(&mut self, buf: &mut [u8]) -> std::io::Result<usize> {
        let n = self.inner.read(buf)?;
        self.seen.extend_from_slice(&buf[..n]);
        Ok(n)
    }
}

/// Read one whole request (head and declared body) from `s` through
/// `hharness_wire::http::read_request` (CC1, ADR-0364 D1) and return its raw
/// bytes exactly as they crossed the wire. A read error, a short body or a
/// connection that sends no complete request is an `Err` — never a partial
/// request returned as if it were complete. The codec decides the framing;
/// the recording only keeps the raw text.
pub fn read_whole_request<S: Read>(s: &mut S) -> Result<Vec<u8>, String> {
    let mut rec = Recording {
        inner: s,
        seen: Vec::new(),
    };
    let mut r = BufReader::new(&mut rec);
    let parsed = hharness_wire::http::read_request(&mut r, MAX_BODY);
    // Bytes the buffer read ahead are not part of this request.
    let unread = r.buffer().len();
    drop(r);
    let mut raw = rec.seen;
    raw.truncate(raw.len() - unread);
    let shown = String::from_utf8_lossy(&raw);
    match parsed {
        Ok(Some(_)) => Ok(raw),
        Ok(None) => Err(format!(
            "fixture: the connection closed before a complete request head after {shown:?}"
        )),
        Err(e) => Err(format!(
            "fixture: incomplete request ({e:?}) after {shown:?}"
        )),
    }
}

/// An upstream's read of one accepted connection: the stream is set
/// blocking with an [`UPSTREAM_IDLE`] read bound, then
/// [`read_whole_request`] reads the request. Any failure panics the fixture
/// thread with its cause, so the battery's `join` reports it — never a
/// partial request answered as if complete.
pub fn must_read_request(s: &mut TcpStream) -> Vec<u8> {
    s.set_nonblocking(false)
        .and_then(|()| s.set_read_timeout(Some(UPSTREAM_IDLE)))
        .unwrap_or_else(|e| panic!("fixture: set the accepted stream blocking: {e}"));
    read_whole_request(s).unwrap_or_else(|e| panic!("{e}"))
}

/// The head/body boundary of a raw request read by [`read_whole_request`]:
/// the index just past the head's blank line.
pub fn head_end(raw: &[u8]) -> usize {
    raw.windows(4)
        .position(|w| w == b"\r\n\r\n")
        .map(|p| p + 4)
        .expect("a request read by the codec has a complete head")
}
