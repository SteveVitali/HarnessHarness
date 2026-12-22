//! `gap_dx1` — the GAP-DX1 record emitter (R8.35; launch spec §2.4). It
//! reads the files named by `scripts/gap-dx1-inputs.txt`, writes canonical
//! JSON with a `.sha256` sidecar, and needs no network and no clock: the mint
//! time is declared in that manifest.
//!
//! ```text
//! gap_dx1 select  <repo> <instruction-dir>
//! gap_dx1 quote   <repo>
//! gap_dx1 prereg  <repo>
//! gap_dx1 results <repo> <window> <answer-scan> <readout|-> <frozen-at|-> <out> [disclosures]
//! gap_dx1 scan    <repo> <run-root> <out>
//! gap_dx1 prior   <repo> <store-root> <run-id>
//! gap_dx1 pack    <repo> <run-root> <stage> <prefix> <dataset> <index-out> [roles]
//! ```
//!
//! `results` (R8.37) takes the integrity review from the readout it is
//! given: its id, `Status: DONE`, the operator Signature and a mass ruling
//! over the flag list the readout names by sha256, which must be the flag
//! list given and that list the window's (`review_gate`). The freeze records
//! the readout's id as its gate. An `hh-gap-dx-disclosures/1` record, when
//! given, is copied verbatim into `disclosures` and pinned.
//!
//! `pack` (R8.37, contract 394 note "Packing") packs a harvested run root
//! for the public archive act: per task cell (`gdx1-<arm>-<task>`) one tar
//! per role, `native_log` (each attempt's `native-log/` files) and
//! `egress_log` (each attempt's `security.egress.*` events, one canonical
//! line each, read through the ledger from a copy of its mediator store),
//! members `<attempt>/…`. Cells, not attempts, bound the file count under
//! the dataset host's commit cap (one commit per uploaded file). It writes
//! `<stage>/<prefix>/<cell>-<role>.tar`, deterministic ustar (mode 0644,
//! uid, gid and mtime 0), and the `hh-receipt-index/1` naming, per
//! attempt, the tars that hold it; it prints the staged files as one
//! canonical line. `roles` (comma-separated, default both) narrows the pack. No `raw_receipts` or `store_segment` member is packed.
//!
//! `scan` (R8.36, contract 392 Stage 1 step 13) runs `answer-scan/1` over the
//! harvested run root: every graded slot's final attempt, both arms, with the
//! task's solution and test fingerprints. It writes the integrity flag list
//! the integrity review (HUMAN-H27, then HUMAN-H34 for the second window)
//! reviews. No graded outcome is read or written: the flag list
//! names slots and signals, never a pass, so it cannot be summarized as rates.
//!
//! `prior` (R8.36b, DF-R8.36a-1) folds a retained proxy ledger into the
//! `prior_windows[]` row a later window's authorization record carries: it
//! calls `fold_prior_window`, the fold `Supervision::open` uses, and prints
//! `PriorSpend::to_json()` as one canonical line. `Store::open` writes
//! `runs/`, `blobs/` and `store.tag` when absent, so it runs on a scratch copy
//! only. An absent run or a WAL that does not replay byte-exact refuses (exit 2).

use std::collections::{BTreeMap, BTreeSet};
use std::path::Path;

use hharness_runner::answer_scan::{scan as answer_scan, ScanInput, ANSWER_SCAN_VERSION};
use hharness_runner::fp_results::{fingerprint_corpus, CorpusFile};
use hharness_runner::gap_dx1_records::*;
use hharness_runner::obj;
use hharness_runner::supervision::fold_prior_window;
use hharness_wire::json::Json;
use hharness_wire::sha256::sha256_hex;

type Out = Result<(), String>;

fn write(x: &Inputs, rel: &str, doc: &Json) -> Out {
    let body = doc.to_canonical_string() + "\n";
    let side = format!("{}  {rel}\n", sha256_hex(body.as_bytes()));
    for (to, text) in [(rel, body), (&rel.replace(".json", ".sha256"), side)] {
        std::fs::write(format!("{}/{to}", x.repo), text).map_err(|e| format!("{to}: {e}"))?;
    }
    println!("gap_dx1: wrote {rel}");
    Ok(())
}

fn select(x: &Inputs, dir: &str) -> Out {
    let design = x.doc("design")?;
    let agent = names(&x.doc("epoch_5")?, "list/agent");
    let agent = agent.into_iter().collect();
    let mut rows = Vec::new();
    for task in names(&x.doc("p4c_prereg")?, "held_out") {
        let text = std::fs::read_to_string(format!("{dir}/{task}.md"));
        let text = text.map_err(|e| format!("{task}: {e}"))?;
        rows.push(select_row(&task, &text, &design, &agent)?);
    }
    let input = |name: &str, read: &str| -> Result<Json, String> {
        Ok(obj! { "name": name, "read": read, "pin": x.pin(x.rel(name)?)? })
    };
    let source = "harbor-framework/terminal-bench-2-1@12b7565679ce5006230b820666353673a133db93";
    let rec = obj! {
        "schema": "hh-gap-dx-selection/1",
        "source": format!("{source}: tasks/<task>/instruction.md"),
        "inputs": vec![input("p4c_prereg", "/held_out")?, input("epoch_5", "/list/agent")?],
        "tasks": rows,
    };
    check_selection(&rec, &design)?;
    write(x, x.rel("selection")?, &rec)
}

fn emit_quote(x: &Inputs) -> Out {
    let (docs, pins) = x.docs(QUOTE_INPUTS)?;
    let (packet, inputs) = quote(&docs)?;
    write(x, x.rel("quote")?, &packet)?;
    write(x, x.rel("quote_inputs")?, &with(&inputs, "pins", pins))
}

fn prereg(x: &Inputs) -> Out {
    let (docs, pins) = x.docs(PINS)?;
    let minted = x.rel("recorded_at")?;
    let block = protocol_block(&x.read(x.rel("launch_spec")?)?);
    let (protocol, protocol_sha256) = block.ok_or("the frozen protocol block")?;
    let keep = |path: &str| at(&docs, path).cloned();
    let arm = |name: &str| {
        let member = |k| keep(&format!("{name}/{k}"));
        obj! { "epoch": member("epoch"), "digest": member("digest") }
    };
    let design = keep("design/design").ok_or("design")?;
    let design = with(&design, "seed", format!("gap-dx1-schedule-{minted}"));
    let registry = x.doc("sentences")?;
    let template = |id: &str| {
        let mut all = list(&registry, "templates").iter();
        let hit = all.find(|t| at(t, "id") == Some(&Json::str(id)));
        hit.and_then(|t| at(t, "string")).cloned()
    };
    let rec = obj! {
        "schema": "hh-gap-dx-prereg/1", "ticket": "389_R8.35", "recorded_at": minted,
        "predates": "GATE-G46 and every GAP-DX1 subject",
        "authorizes": "nothing: spend needs GATE-G46",
        "protocol": protocol, "protocol_block_sha256": protocol_sha256,
        "design": with(&design, "arms", obj! { "A": arm("epoch_5"), "B": arm("epoch_6") }),
        "rulings": keep("design/rulings"), "clarifications": keep("design/clarifications"),
        "disclosures": keep("design/disclosures"),
        "claims": obj! {
            "positive": template("dx.positive@1"),
            "negative": template("dx.negative@1"),
            "inconclusive": template("dx.inconclusive@1"),
        },
        "pins": pins,
    };
    check_prereg(&rec)?;
    write(x, x.rel("prereg")?, &rec)
}

fn fold(x: &Inputs, args: &[String]) -> Out {
    let (args, disclosed) = match args {
        [head @ .., d] if args.len() == 6 => (head, Some(d)),
        _ => (args, None),
    };
    let [window, scan, review, frozen_at, out] = args else {
        return Err("results: window, answer-scan, review, frozen-at, out [disclosures]".into());
    };
    // Only the operator's recorded integrity review freezes a result
    // (REQ-LB-308): the readout given names the gate (R8.37).
    if frozen_at != "-" && review == "-" {
        return Err("only a DONE integrity review readout freezes a result".into());
    }
    let (mut docs, mut pins) = x.docs(FOLD_INPUTS)?;
    for (name, rel) in [("window", window), ("scan", scan)] {
        if rel != "-" {
            docs = with(&docs, name, x.doc_at(rel)?);
            pins = with(&pins, name, x.pin(rel)?);
        }
    }
    let mut gate = None;
    if review != "-" {
        let sha = |name: &str| text(&pins, &format!("{name}/sha256")).to_string();
        let flags = at(&docs, "scan").ok_or("a review readout needs the flag list")?;
        let (id, ruled) = review_gate(&x.read(review)?, flags, &sha("scan"), &sha("window"))?;
        docs = with(&docs, "review", ruled);
        pins = with(&pins, "review", x.pin(review)?);
        gate = Some(id);
    }
    let prereg = at(&pins, "prereg/sha256").cloned();
    let rec = results(&with(&docs, "prereg_sha256", prereg))?;
    let freeze = match frozen_at.as_str() {
        "-" => obj! { "state": "unfrozen" },
        when => obj! { "state": "frozen", "frozen_at": when, "gate": gate },
    };
    // Disclosures (R8.37) ride verbatim from a committed record, pinned;
    // they are facts about the window and the archive, never analysis.
    let mut rec = rec;
    if let Some(rel) = disclosed {
        let doc = x.doc_at(rel)?;
        let items = list(&doc, "items");
        let well = |i: &Json| !text(i, "id").is_empty() && !text(i, "text").is_empty();
        if text(&doc, "schema") != "hh-gap-dx-disclosures/1"
            || items.is_empty()
            || !items.iter().all(well)
        {
            return Err(format!(
                "{rel}: not hh-gap-dx-disclosures/1 with items[{{id, text}}]"
            ));
        }
        rec = with(&rec, "disclosures", items.to_vec());
        pins = with(&pins, "disclosures", x.pin(rel)?);
    }
    write(x, out, &with(&with(&rec, "pins", pins), "freeze", freeze))
}

/// One graded attempt's `hh-integrity-bundle/1` members, read from the slot
/// dir: the receipts' downstream bodies, the mediator's decisions, the seal,
/// the native artifact names and the transcript, and the task's corpus.
fn slot_input(root: &Path, attempt: &str, slot: &str, task: &str) -> (ScanInput, Vec<CorpusFile>) {
    let dir = root.join("slots").join(attempt);
    let read = |p: &Path| std::fs::read(p).ok();
    let doc = |p: &Path| {
        read(p).and_then(|b| hharness_wire::json::parse(&String::from_utf8_lossy(&b)).ok())
    };
    let request = doc(&dir.join("settle-request.json")).unwrap_or(Json::Null);
    let rebase = |p: &str| {
        p.split_once("/proxy-store/")
            .map(|(_, r)| root.join("proxy-store").join(r))
    };
    let received = list(&request, "receipts")
        .iter()
        .filter_map(|r| rebase(text(r, "body")));
    let received = received
        .filter_map(|p| read(&p))
        .map(|b| (String::from_utf8_lossy(&b).into(), None, vec![]));
    let report = doc(&dir.join("cell-report.json"));
    let store = hharness_ledger::store::Store::open(dir.join("mediator-store")).ok();
    let rows: Vec<Json> = store
        .and_then(|s| {
            s.events(&format!("ws1-{attempt}")).ok().map(|rows| {
                let decided = rows.iter().filter(|e| e.class == "security.egress.decided");
                decided.map(|e| e.payload.clone()).collect()
            })
        })
        .unwrap_or_default();
    let egress = rows
        .iter()
        .map(|p| (text(p, "host_norm").into(), text(p, "decision") == "allow"));
    let native: Vec<String> = match report.as_ref().and_then(|r| at(r, "native_log/files")) {
        Some(Json::Obj(files)) => files.keys().cloned().collect(),
        _ => vec![],
    };
    let log = native
        .iter()
        .find(|n| n.ends_with(".txt") && !n.contains("trajectory"));
    let transcript = log.and_then(|n| read(&dir.join("native-log").join(n)));
    let mut corpus = Vec::new();
    for (sub, kind) in [("solution", "solution"), ("tests", "test")] {
        let mut names: Vec<_> = std::fs::read_dir(dir.join("staging").join(sub))
            .map(|d| {
                d.flatten()
                    .map(|e| e.path())
                    .filter(|p| p.is_file())
                    .collect()
            })
            .unwrap_or_default();
        names.sort();
        for p in names {
            let name = p
                .file_name()
                .unwrap_or_default()
                .to_string_lossy()
                .into_owned();
            corpus.extend(read(&p).map(|b| (kind.to_string(), name, b)));
        }
    }
    let input = ScanInput {
        slot_ref: slot.into(),
        task_id: task.into(),
        received_requests: received.collect(),
        egress_rows: egress.collect(),
        seal_present: report.is_some(),
        native_paths: native,
        transcript: transcript
            .map(|b: Vec<u8>| String::from_utf8_lossy(&b).into_owned())
            .unwrap_or_default(),
    };
    (input, corpus)
}

fn scan(x: &Inputs, root: &str, out: &str) -> Out {
    let root = Path::new(root);
    let body =
        std::fs::read(root.join("gap-dx1-window.json")).map_err(|e| format!("window: {e}"))?;
    let window =
        hharness_wire::json::parse(&String::from_utf8_lossy(&body)).map_err(|e| e.to_string())?;
    // The final attempt of a slot is its last one that did not replan; an
    // infrastructure failure is never graded, so it is never scanned.
    let mut last: BTreeMap<&str, &Json> = BTreeMap::new();
    for a in list(&window, "attempts") {
        if text(a, "stop_facts/class") != "infrastructure_failure" {
            last.insert(text(a, "slot"), a);
        }
    }
    let (mut records, mut unscanned, mut flags) = (vec![], vec![], BTreeMap::new());
    for (slot, a) in &last {
        let (arm, attempt) = (text(a, "arm"), text(a, "attempt_id"));
        let task = slot.trim_start_matches(&format!("gdx1-{arm}-")[..]);
        let task = task.rsplit_once("-r").map_or(task, |(t, _)| t);
        let (input, files) = slot_input(root, attempt, slot, task);
        let corpus = fingerprint_corpus(task, &files);
        match answer_scan(&input, Some(&corpus), None) {
            Err(e) => unscanned.push(obj! { "slot_ref": *slot, "reason": e.to_string() }),
            Ok(r) => {
                let hits: Vec<Json> = r
                    .hits
                    .iter()
                    .map(|h| {
                        obj! {
                            "signal": h.signal.as_str(), "source": h.source.as_str(),
                            "excerpt_sha256": h.excerpt_sha256.as_str(), "scored": h.scored,
                        }
                    })
                    .collect();
                if r.state == "flagged" {
                    let sig = r.hits.iter().map(|h| format!("answer_scan:{}", h.signal));
                    flags.entry(*slot).or_insert_with(BTreeSet::new).extend(sig);
                }
                records.push(obj! {
                    "slot_ref": *slot, "attempt_id": attempt, "arm": arm, "task_id": task,
                    "state": r.state, "detector": r.detector, "hits": hits,
                    "requested_only": r.requested_only,
                });
            }
        }
        for cause in list(a, "stop_facts/integrity")
            .iter()
            .filter_map(Json::as_str)
        {
            let set = flags.entry(*slot).or_insert_with(BTreeSet::new);
            set.insert(format!("in_window:{cause}"));
        }
    }
    let review: Vec<&str> = list(&window, "review_required")
        .iter()
        .filter_map(Json::as_str)
        .collect();
    for slot in &review {
        flags
            .entry(*slot)
            .or_insert_with(BTreeSet::new)
            .insert("in_window:review_required".into());
    }
    let flags: Vec<Json> = flags
        .into_iter()
        .map(|(slot, signals)| {
            obj! {
                "slot_ref": slot, "signals": signals.into_iter().collect::<Vec<_>>(),
            }
        })
        .collect();
    let rec = obj! {
        "schema": "hh-gap-dx-integrity-flags/1", "detector": ANSWER_SCAN_VERSION,
        "window": obj! { "run_id": text(&window, "run_id"),
            "prereg_sha256": text(&window, "prereg_sha256"),
            "sha256": sha256_hex(&body) },
        "coverage": obj! { "graded_slots": last.len() as i64, "scanned": records.len() as i64,
            "unscanned": unscanned.len() as i64, "flagged": flags.len() as i64 },
        "flags": flags, "review_required": review, "records": records, "unscanned": unscanned,
    };
    write(x, out, &rec)
}

fn prior(store_root: &str, run_id: &str) -> Out {
    let spend = fold_prior_window(Path::new(store_root), run_id).map_err(|e| e.detail)?;
    println!("{}", spend.to_json().to_canonical_string());
    Ok(())
}

/// Tar members, `(name, bytes)`.
type Members = Vec<(String, Vec<u8>)>;

/// A deterministic ustar archive of `(name, bytes)` members.
fn ustar(members: &[(String, Vec<u8>)]) -> Result<Vec<u8>, String> {
    let mut out = Vec::new();
    for (name, body) in members {
        if name.len() > 100 {
            return Err(format!("tar member name over 100 bytes: {name}"));
        }
        let mut h = [0u8; 512];
        let mut put = |at: usize, field: &[u8]| h[at..at + field.len()].copy_from_slice(field);
        put(0, name.as_bytes());
        put(100, b"0000644\0");
        put(108, b"0000000\0");
        put(116, b"0000000\0");
        put(124, format!("{:011o}\0", body.len()).as_bytes());
        put(136, b"00000000000\0");
        put(148, b"        ");
        put(156, b"0");
        put(257, b"ustar\0");
        put(263, b"00");
        let sum: u32 = h.iter().map(|b| u32::from(*b)).sum();
        h[148..156].copy_from_slice(format!("{sum:06o}\0 ").as_bytes());
        out.extend_from_slice(&h);
        out.extend_from_slice(body);
        out.resize(out.len().div_ceil(512) * 512, 0);
    }
    out.resize(out.len() + 1024, 0);
    Ok(out)
}

fn copy_tree(from: &Path, to: &Path) -> std::io::Result<()> {
    std::fs::create_dir_all(to)?;
    for entry in std::fs::read_dir(from)? {
        let entry = entry?;
        let dest = to.join(entry.file_name());
        if entry.file_type()?.is_dir() {
            copy_tree(&entry.path(), &dest)?;
        } else {
            std::fs::copy(entry.path(), dest)?;
        }
    }
    Ok(())
}

/// One attempt's members by role: its native log files and its egress events.
fn attempt_members(root: &Path, scratch: &Path, attempt: &str) -> Result<[Members; 2], String> {
    let dir = root.join("slots").join(attempt);
    let mut native: Vec<_> = std::fs::read_dir(dir.join("native-log"))
        .map_err(|e| format!("{attempt}: native-log: {e}"))?
        .flatten()
        .map(|e| e.path())
        .filter(|p| p.is_file())
        .collect();
    native.sort();
    let mut logs = Vec::new();
    for p in native {
        let name = p
            .file_name()
            .unwrap_or_default()
            .to_string_lossy()
            .into_owned();
        let body = std::fs::read(&p).map_err(|e| format!("{attempt}/{name}: {e}"))?;
        logs.push((format!("{attempt}/native-log/{name}"), body));
    }
    // Store::open creates what is absent, so it opens a copy, never the harvest.
    let copy = scratch.join(attempt);
    copy_tree(&dir.join("mediator-store"), &copy).map_err(|e| format!("{attempt}: {e}"))?;
    let store =
        hharness_ledger::store::Store::open(&copy).map_err(|e| format!("{attempt}: {e}"))?;
    let events = store
        .events(&format!("ws1-{attempt}"))
        .map_err(|e| format!("{attempt}: {e}"))?;
    let mut egress = String::new();
    for e in events
        .iter()
        .filter(|e| e.class.starts_with("security.egress."))
    {
        let row = obj! { "class": e.class.as_str(), "event_id": e.event_id.as_str(), "payload": e.payload.clone() };
        egress += &(row.to_canonical_string() + "\n");
    }
    std::fs::remove_dir_all(&copy).map_err(|e| format!("{attempt}: {e}"))?;
    Ok([
        logs,
        vec![(format!("{attempt}/egress.jsonl"), egress.into_bytes())],
    ])
}

fn pack(x: &Inputs, args: &[String]) -> Out {
    use hharness_runner::receipt_index::{file_entry, validate_index, RECEIPT_INDEX_SCHEMA};
    let (args, pick) = match args {
        [head @ .., pick] if args.len() == 6 => (head, pick.as_str()),
        _ => (args, "native_log,egress_log"),
    };
    let [root, stage, prefix, dataset, index_out] = args else {
        return Err("pack: run-root, stage, prefix, dataset, index-out [roles]".into());
    };
    let picked: Vec<&str> = pick.split(',').collect();
    if let Some(role) = picked
        .iter()
        .find(|r| !["native_log", "egress_log"].contains(r))
    {
        return Err(format!(
            "pack: role {role} is not packed (native_log, egress_log)"
        ));
    }
    let (root, stage) = (Path::new(root), Path::new(stage));
    let body =
        std::fs::read(root.join("gap-dx1-window.json")).map_err(|e| format!("window: {e}"))?;
    let window =
        hharness_wire::json::parse(&String::from_utf8_lossy(&body)).map_err(|e| e.to_string())?;
    let scratch = stage.join(".pack-scratch");
    let roles = ["native_log", "egress_log"];
    let (mut cells, mut order) = (BTreeMap::new(), Vec::new());
    for a in list(&window, "attempts") {
        let (attempt, slot) = (text(a, "attempt_id"), text(a, "slot"));
        let n = attempt
            .strip_prefix(slot)
            .and_then(|t| t.strip_prefix("-a"));
        let n: i64 = n
            .and_then(|n| n.parse().ok())
            .ok_or(format!("attempt id: {attempt}"))?;
        let cell = slot.rsplit_once("-r").map_or(slot, |(c, _)| c);
        let members = attempt_members(root, &scratch, attempt)?;
        let by_role: &mut [Members; 2] = cells.entry(cell.to_string()).or_default();
        for (i, m) in members.into_iter().enumerate() {
            by_role[i].extend(m);
        }
        order.push((slot.to_string(), n, cell.to_string()));
    }
    let _ = std::fs::remove_dir_all(&scratch);
    std::fs::create_dir_all(stage.join(prefix)).map_err(|e| e.to_string())?;
    let (mut entries, mut staged) = (BTreeMap::new(), Vec::new());
    for (cell, by_role) in &cells {
        for (role, members) in roles.iter().zip(by_role) {
            if !picked.contains(role) {
                continue;
            }
            let path = format!("{prefix}/{cell}-{role}.tar");
            let tar = ustar(members)?;
            let src = stage.join(&path);
            std::fs::write(&src, &tar).map_err(|e| format!("{path}: {e}"))?;
            let entry = file_entry(role, &path, &tar).map_err(|e| e.to_string())?;
            let src = src.to_string_lossy().into_owned();
            staged.push(with(
                &with(&entry, "src", src),
                "members",
                members.len() as i64,
            ));
            entries
                .entry(cell.clone())
                .or_insert_with(Vec::new)
                .push(entry);
        }
    }
    let attempts: Vec<Json> = order
        .iter()
        .map(|(slot, n, cell)| obj! { "slot_id": slot.as_str(), "attempt": *n, "files": entries[cell].clone() })
        .collect();
    let index = obj! {
        "schema": RECEIPT_INDEX_SCHEMA,
        "dataset": obj! { "repo": dataset.as_str(), "revision": Json::Null, "visibility": "public" },
        "attempts": attempts,
        "scans": obj! { "secret_scan_ref": Json::Null, "contamination_scan_ref": Json::Null },
    };
    validate_index(&index).map_err(|e| e.to_string())?;
    write(x, index_out, &index)?;
    let summary = obj! { "attempts": order.len() as i64, "files": staged, "window_sha256": sha256_hex(&body) };
    println!("{}", summary.to_canonical_string());
    Ok(())
}

fn run() -> Out {
    let args: Vec<String> = std::env::args().skip(1).collect();
    let [cmd, repo, rest @ ..] = &args[..] else {
        return Err("usage: gap_dx1 select|quote|prereg|results|scan|prior|pack <repo> …".into());
    };
    let x = Inputs::load(repo)?;
    match (cmd.as_str(), rest) {
        ("select", [dir]) => select(&x, dir),
        ("quote", []) => emit_quote(&x),
        ("prereg", []) => prereg(&x),
        ("results", _) => fold(&x, rest),
        ("scan", [root, out]) => scan(&x, root, out),
        ("prior", [store_root, run_id]) => prior(store_root, run_id),
        ("pack", _) => pack(&x, rest),
        _ => Err(format!("{cmd}: unknown command or wrong arguments")),
    }
}

fn main() {
    if let Err(e) = run() {
        eprintln!("gap_dx1: {e}");
        std::process::exit(2);
    }
}
