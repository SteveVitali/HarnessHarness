//! The loopback HTTP fixture shared by the hh-embed batteries: `r2_14.rs`
//! and `r4_7c.rs` (R8.21a, DF-R8.5-1) serve through `spawn` /
//! `serve_connection`; the fake providers of `r4_5b.rs`, `r4_5d.rs`,
//! `r4_7b.rs`, `r4_7e.rs`, `r5_20.rs` and `r6_34.rs` read each request
//! through `must_read_request` / `read_whole_request` (R9.6, DF-R8.21a-1).
//! One copy of the request reader instead of a hand-rolled loop in each
//! battery. Not a test target itself — Cargo builds only `tests/*.rs` (and
//! `tests/*/main.rs`) as targets; a battery that uses only part of the
//! module allows the rest as dead code.
#![allow(dead_code)]

use std::io::{BufReader, Read, Write};
use std::net::{TcpListener, TcpStream};
use std::sync::{Arc, Mutex};
use std::thread;
use std::time::{Duration, Instant};

/// The body bound for a fixture read — far above any request the batteries
/// send; a larger declared body is a fixture failure, never a truncation.
const MAX_BODY: usize = 16 << 20;

/// The per-read idle bound for a fake provider's accepted stream: the 15 s
/// whole-request deadline the hand-rolled readers carried, now applied to
/// each read, so it is never tighter than before.
const PROVIDER_IDLE: Duration = Duration::from_secs(15);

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

/// Read one whole request (head and declared body) from `s` through the
/// repository's one HTTP codec (CC1, ADR-0364 D1) and return its raw bytes
/// exactly as they crossed the wire. A read error, a short body or a
/// connection that sends no complete request is an `Err` — never a partial
/// request returned as if it were complete (DF-R8.5-1, DF-R8.21a-1). The
/// codec decides the framing; the recording only keeps the raw text.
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

/// A fake provider's read of one accepted connection: the stream is set
/// blocking (a BSD/macOS `accept` can hand over an inherited `O_NONBLOCK`,
/// DF-R8.5-1) with a [`PROVIDER_IDLE`] read bound, then
/// [`read_whole_request`] reads the request. Any failure panics the fixture
/// thread with its cause: the panic message names it on stderr, the client
/// sees no answer, and the test fails on that — never a partial request
/// answered as if complete.
pub fn must_read_request(s: &mut TcpStream) -> Vec<u8> {
    s.set_nonblocking(false)
        .and_then(|()| s.set_read_timeout(Some(PROVIDER_IDLE)))
        .unwrap_or_else(|e| panic!("fixture: set the accepted stream blocking: {e}"));
    read_whole_request(s).unwrap_or_else(|e| panic!("{e}"))
}

/// Serve one accepted connection: read the whole request (head + declared
/// body) through [`read_whole_request`], capture its raw bytes, then answer
/// `response`.
///
/// A non-blocking listener's `accept` returns a socket that inherits
/// `O_NONBLOCK` on BSD/macOS (not on Linux), and a read timeout does not
/// govern a non-blocking socket: a read that outran the client's next
/// segment returned `WouldBlock`, the old reader took that as end of
/// request, answered and dropped the socket, and the client's next write
/// failed `Broken pipe` (DF-R8.5-1). So the stream is set blocking before
/// its read timeout, and a read error, a short body or a connection that
/// sends no request is an `Err` — never a partial request answered as if
/// complete (the R3.1 rule: consume the request before answering).
pub fn serve_connection(
    mut s: TcpStream,
    response: &[u8],
    captured: &Mutex<Vec<String>>,
) -> Result<(), String> {
    s.set_nonblocking(false)
        .and_then(|()| s.set_read_timeout(Some(Duration::from_secs(5))))
        .map_err(|e| format!("fixture: set the accepted stream blocking: {e}"))?;
    let raw = read_whole_request(&mut s)?;
    captured
        .lock()
        .unwrap()
        .push(String::from_utf8_lossy(&raw).into_owned());
    s.write_all(response)
        .map_err(|e| format!("fixture: write the response: {e}"))
}

/// A loopback HTTP fixture on an ephemeral port: serves up to 8 connections
/// within 15 s, capturing each raw request and answering `response`.
/// Returns (port, captured). A fixture failure panics the fixture thread:
/// nothing joins it, so the panic message names the cause on stderr, the
/// client sees no answer (the test fails on that), and the fixture serves no
/// later connection.
pub fn spawn(response: Vec<u8>) -> (u16, Arc<Mutex<Vec<String>>>) {
    let listener = TcpListener::bind(("127.0.0.1", 0)).unwrap();
    let port = listener.local_addr().unwrap().port();
    let captured = Arc::new(Mutex::new(Vec::new()));
    let cap = Arc::clone(&captured);
    thread::spawn(move || {
        listener.set_nonblocking(true).ok();
        let deadline = Instant::now() + Duration::from_secs(15);
        let mut served = 0;
        while served < 8 && Instant::now() < deadline {
            let Ok((s, _)) = listener.accept() else {
                thread::sleep(Duration::from_millis(5));
                continue;
            };
            served += 1;
            if let Err(e) = serve_connection(s, &response, &cap) {
                panic!("{e}");
            }
        }
    });
    (port, captured)
}
