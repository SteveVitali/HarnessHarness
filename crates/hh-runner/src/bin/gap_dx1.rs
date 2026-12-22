//! `gap_dx1` — the GAP-DX1 record emitter (R8.35; launch spec §2.4). It
//! reads the files named by `scripts/gap-dx1-inputs.txt`, writes canonical
//! JSON with a `.sha256` sidecar, and needs no network and no clock: the mint
//! time is declared in that manifest.
//!
//! ```text
//! gap_dx1 select  <repo> <instruction-dir>
//! gap_dx1 quote   <repo>
//! gap_dx1 prereg  <repo>
//! gap_dx1 results <repo> <window> <answer-scan> <review|-> <frozen-at|-> <out>
//! gap_dx1 scan    <repo> <run-root> <out>
//! gap_dx1 prior   <repo> <store-root> <run-id>
//! ```
//!
//! `scan` (R8.36, contract 392 Stage 1 step 13) runs `answer-scan/1` over the
//! harvested run root: every graded slot's final attempt, both arms, with the
//! task's solution and test fingerprints. It writes the integrity flag list
//! HUMAN-H27 reviews. No graded outcome is read or written: the flag list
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
    let [window, scan, review, frozen_at, out] = args else {
        return Err("results: window, answer-scan, review, frozen-at and out".into());
    };
    // Only the operator's recorded review freezes a result (REQ-LB-308).
    if frozen_at != "-" && review == "-" {
        return Err("only HUMAN-H27's recorded review freezes a result".into());
    }
    let (mut docs, mut pins) = x.docs(FOLD_INPUTS)?;
    for (name, rel) in [("window", window), ("scan", scan), ("review", review)] {
        if rel != "-" {
            docs = with(&docs, name, x.doc_at(rel)?);
            pins = with(&pins, name, x.pin(rel)?);
        }
    }
    let prereg = at(&pins, "prereg/sha256").cloned();
    let rec = results(&with(&docs, "prereg_sha256", prereg))?;
    let freeze = match frozen_at.as_str() {
        "-" => obj! { "state": "unfrozen" },
        when => obj! { "state": "frozen", "frozen_at": when, "gate": "HUMAN-H27" },
    };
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

fn run() -> Out {
    let args: Vec<String> = std::env::args().skip(1).collect();
    let [cmd, repo, rest @ ..] = &args[..] else {
        return Err("usage: gap_dx1 select|quote|prereg|results|scan|prior <repo> …".into());
    };
    let x = Inputs::load(repo)?;
    match (cmd.as_str(), rest) {
        ("select", [dir]) => select(&x, dir),
        ("quote", []) => emit_quote(&x),
        ("prereg", []) => prereg(&x),
        ("results", _) => fold(&x, rest),
        ("scan", [root, out]) => scan(&x, root, out),
        ("prior", [store_root, run_id]) => prior(store_root, run_id),
        _ => Err(format!("{cmd}: unknown command or wrong arguments")),
    }
}

fn main() {
    if let Err(e) = run() {
        eprintln!("gap_dx1: {e}");
        std::process::exit(2);
    }
}
