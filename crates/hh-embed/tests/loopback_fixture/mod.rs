//! The loopback HTTP fixture shared by `r2_14.rs` and `r4_7c.rs` (R8.21a,
//! DF-R8.5-1): one copy of the per-connection handler instead of a
//! hand-rolled reader in each battery. Not a test target itself — Cargo
//! builds only `tests/*.rs` (and `tests/*/main.rs`) as targets.

use std::io::{BufReader, Read, Write};
use std::net::{TcpListener, TcpStream};
use std::sync::{Arc, Mutex};
use std::thread;
use std::time::{Duration, Instant};

/// Keeps every byte the codec consumes, so a test asserts on the request
/// exactly as it crossed the wire (header spelling included).
struct Recording<'a> {
    inner: &'a mut TcpStream,
    seen: Vec<u8>,
}

impl Read for Recording<'_> {
    fn read(&mut self, buf: &mut [u8]) -> std::io::Result<usize> {
        let n = self.inner.read(buf)?;
        self.seen.extend_from_slice(&buf[..n]);
        Ok(n)
    }
}

/// Serve one accepted connection: read the whole request (head + declared
/// body) through the repository's one HTTP codec (CC1, ADR-0364 D1),
/// capture its raw bytes, then answer `response`.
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
    let mut rec = Recording {
        inner: &mut s,
        seen: Vec::new(),
    };
    let parsed = hharness_wire::http::read_request(&mut BufReader::new(&mut rec), 1 << 20);
    let raw = String::from_utf8_lossy(&rec.seen).into_owned();
    match parsed {
        Ok(Some(_)) => {}
        Ok(None) => {
            return Err(format!(
                "fixture: the connection closed before a complete request head after {raw:?}"
            ))
        }
        Err(e) => return Err(format!("fixture: incomplete request ({e:?}) after {raw:?}")),
    }
    captured.lock().unwrap().push(raw);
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
