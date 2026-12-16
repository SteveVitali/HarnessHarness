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
//! ```

use hharness_runner::gap_dx1_records::*;
use hharness_runner::obj;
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

fn run() -> Out {
    let args: Vec<String> = std::env::args().skip(1).collect();
    let [cmd, repo, rest @ ..] = &args[..] else {
        return Err("usage: gap_dx1 select|quote|prereg|results <repo> …".into());
    };
    let x = Inputs::load(repo)?;
    match (cmd.as_str(), rest) {
        ("select", [dir]) => select(&x, dir),
        ("quote", []) => emit_quote(&x),
        ("prereg", []) => prereg(&x),
        ("results", _) => fold(&x, rest),
        _ => Err(format!("{cmd}: unknown command or wrong arguments")),
    }
}

fn main() {
    if let Err(e) = run() {
        eprintln!("gap_dx1: {e}");
        std::process::exit(2);
    }
}
