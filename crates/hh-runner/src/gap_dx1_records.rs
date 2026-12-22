//! GAP-DX1 records (R8.35; launch spec §2.4): the outcome-blind task
//! selection (REQ-LA-217), the pre-registration and its validator
//! (REQ-LA-216, REQ-LB-309) and the results fold with the manipulation check
//! (REQ-LA-220, REQ-LA-221). Pure folds over the parsed records that
//! [`Inputs`] reads; the `gap_dx1` binary writes the results.

use std::collections::{BTreeMap, BTreeSet};

use hharness_env::egress_allowlist::scan_hosts_in_text;
use hharness_eval::comparative_quote::{
    build_quote, ArmMeasure, ComparativeQuoteDecl, ComputeLine, Envelope, MenuRowDecl,
};
use hharness_eval::stats::{
    newcombe, ratio_ppm, stratified_bootstrap, stratified_permutation_p, task_bootstrap, Interval,
    PPM,
};
use hharness_wire::json::{parse, parse_provider, Json};
use hharness_wire::sha256::sha256_hex;

use crate::fp_w4x::w4x_review_dispositions;
use crate::json_ext::JsonExt;

/// A value as JSON, so that [`crate::obj!`] can take plain Rust values.
pub trait ToJson {
    /// The JSON form.
    fn json(self) -> Json;
}
macro_rules! to_json {
    ($(<$($g:ident)?> $t:ty => $f:expr),*) => {$(impl<$($g: ToJson)?> ToJson for $t { fn json(self) -> Json { $f(self) } })*};
}
to_json!(<> Json => |j| j, <> i64 => Json::Int, <> bool => Json::Bool, <> &str => Json::str,
    <> String => Json::str, <T> Option<T> => |o: Option<T>| o.map_or(Json::Null, T::json),
    <T> Vec<T> => |v: Vec<T>| Json::Arr(v.into_iter().map(T::json).collect()));

impl<K: ToString, T: ToJson> ToJson for BTreeMap<K, T> {
    fn json(self) -> Json {
        let members = self.into_iter().map(|(k, v)| (k.to_string(), v.json()));
        Json::Obj(members.collect())
    }
}

/// `{key: value, …}` over [`ToJson`] values.
#[macro_export]
macro_rules! obj {
    ($($k:literal: $v:expr),* $(,)?) => {
        hharness_wire::json::Json::obj([$(($k, $crate::gap_dx1_records::ToJson::json($v))),*])
    };
}

/// A nested member by `/`-separated path.
pub fn at<'a>(j: &'a Json, path: &str) -> Option<&'a Json> {
    path.split('/').try_fold(j, |j, k| j.get(k))
}

/// A string member, or "".
pub fn text<'a>(j: &'a Json, path: &str) -> &'a str {
    at(j, path).and_then(Json::as_str).unwrap_or("")
}

fn int(j: &Json, path: &str) -> i64 {
    at(j, path).and_then(Json::as_int).unwrap_or(-1)
}

/// The items of an array member, or none.
pub fn list<'a>(j: &'a Json, path: &str) -> &'a [Json] {
    at(j, path).and_then(Json::as_arr).map_or(&[], |v| v)
}

/// `doc` with the member at `path` set.
pub fn with(doc: &Json, path: &str, value: impl ToJson) -> Json {
    let mut m = doc.as_obj().cloned().unwrap_or_default();
    let (key, value) = match path.split_once('/') {
        None => (path, value.json()),
        Some((key, rest)) => (key, with(m.get(key).unwrap_or(&Json::Null), rest, value)),
    };
    m.insert(key.to_string(), value);
    Json::Obj(m)
}

/// The repository's records by the names of `scripts/gap-dx1-inputs.txt`.
pub struct Inputs {
    /// The repository root.
    pub repo: String,
    paths: BTreeMap<String, String>,
}

impl Inputs {
    /// Read the manifest of `repo`.
    pub fn load(repo: &str) -> Result<Inputs, String> {
        let (repo, paths) = (repo.to_string(), BTreeMap::new());
        let mut x = Inputs { repo, paths };
        let manifest = x.read("scripts/gap-dx1-inputs.txt")?;
        let pairs = manifest.lines().filter_map(|l| l.split_once('='));
        x.paths = pairs.map(|(k, v)| (k.to_string(), v.to_string())).collect();
        Ok(x)
    }

    /// The value of `name`.
    pub fn rel(&self, name: &str) -> Result<&str, String> {
        let rel = self.paths.get(name).map(String::as_str);
        rel.ok_or_else(|| format!("the inputs manifest has no {name}"))
    }

    /// A file of the repository.
    pub fn read(&self, rel: &str) -> Result<String, String> {
        std::fs::read_to_string(format!("{}/{rel}", self.repo)).map_err(|e| format!("{rel}: {e}"))
    }

    /// A record of the repository.
    pub fn doc_at(&self, rel: &str) -> Result<Json, String> {
        let text = self.read(rel)?;
        let doc = parse(&text).or_else(|_| parse_provider(&text));
        doc.map_err(|e| format!("{rel}: {e}"))
    }

    /// The named record.
    pub fn doc(&self, name: &str) -> Result<Json, String> {
        self.doc_at(self.rel(name)?)
    }

    /// `{path, sha256}` of a file.
    pub fn pin(&self, rel: &str) -> Result<Json, String> {
        Ok(obj! { "path": rel, "sha256": sha256_hex(self.read(rel)?.as_bytes()) })
    }

    /// The named records as one object and their pins as another.
    pub fn docs(&self, names: &str) -> Result<(Json, Json), String> {
        let (mut docs, mut pins) = (BTreeMap::new(), BTreeMap::new());
        for name in names.split(' ') {
            docs.insert(name, self.doc(name)?);
            pins.insert(name, self.pin(self.rel(name)?)?);
        }
        Ok((docs.json(), pins.json()))
    }
}

/// The strings of an array member.
pub fn names(j: &Json, path: &str) -> Vec<String> {
    let items = list(j, path).iter().filter_map(Json::as_str);
    items.map(str::to_string).collect()
}

// ── outcome-blind selection (REQ-LA-217) ────────────────────────────────

/// One task's selection row from its instruction text alone: hosts outside the
/// closed agent list, download words and the recorded adjudication, which a
/// named source or download word needs, quoting the text.
pub fn select_row(
    task: &str,
    instruction: &str,
    design: &Json,
    agent: &BTreeSet<String>,
) -> Result<Json, String> {
    let words = |s: &str| s.split_whitespace().collect::<Vec<_>>().join(" ");
    let lower = words(&instruction.to_lowercase());
    let mut hosts = scan_hosts_in_text(instruction);
    let hubs = at(design, "hub_names").and_then(Json::as_obj);
    let hubs = hubs.into_iter().flatten();
    let named = hubs.filter(|(name, _)| lower.contains(name.as_str()));
    hosts.extend(named.filter_map(|(_, host)| host.as_str().map(str::to_string)));
    hosts.retain(|h| !agent.contains(h));
    let said = names(design, "download_words");
    let said: Vec<&String> = said.iter().filter(|w| lower.contains(w.as_str())).collect();
    let row = obj! {
        "task": task, "instruction_sha256": sha256_hex(instruction.as_bytes()),
        "outside_hosts": hosts.iter().cloned().collect::<Vec<_>>(),
        "download_words": said.iter().map(|w| w.to_string()).collect::<Vec<_>>(),
        "decision": "no_source",
    };
    match at(design, "adjudications").and_then(|a| a.get(task)) {
        Some(r) if words(instruction).contains(text(r, "quote")) => {
            let ruled = r.as_obj().into_iter().flatten();
            Ok(ruled.fold(row, |row, (k, v)| with(&row, k, v.clone())))
        }
        Some(_) => Err(format!("{task}: its quote is not in the instruction")),
        None if hosts.is_empty() && said.is_empty() => Ok(row),
        None => Err(format!("{task}: names a source and has no adjudication")),
    }
}

/// Refuse a selection that read anything but the held-out list and the closed
/// agent list, that skipped a held-out task, or whose included tasks are not
/// the design's E set.
pub fn check_selection(rec: &Json, design: &Json) -> Result<(), String> {
    for i in list(rec, "inputs") {
        let read = format!("{}:{}", text(i, "name"), text(i, "read"));
        if !["p4c_prereg:/held_out", "epoch_5:/list/agent"].contains(&read.as_str()) {
            return Err(format!("{read} is not an outcome-blind input"));
        }
    }
    let rows = list(rec, "tasks");
    let sourced = |r: &&Json| !list(r, "outside_hosts").is_empty();
    let ruled_in = |r: &&Json| sourced(r) && text(r, "decision") == "include";
    let included = rows.iter().filter(ruled_in);
    let included: BTreeSet<&str> = included.map(|r| text(r, "task")).collect();
    let same = names(design, "design/e_tasks").into_iter().eq(included);
    match same && rows.len() == 37 {
        true => Ok(()),
        false => Err("the rows are not the 37 held-out tasks and the E set".into()),
    }
}

// ── the pre-registration (REQ-LA-216, REQ-LB-309) ───────────────────────

/// The elements of the frozen protocol table, as the spec spells them.
const ELEMENTS: &str = "Question|Claim class|Harness|Model / route|Tasks|Arms|Replication / \
assignment|Grading|Pre-subject probes ($0 model)|Primary estimand and test|Practical threshold|\
Uncertainty|Manipulation check (gates interpretation)|Secondary (descriptive, no test)|\
Missingness|Stopping|Validity limits|Provisional until pilot";

/// Each typed number of the design beside the words that fix it. The last
/// three are named there without a value: launch spec §2.4.2 gives the model
/// line, ADR-0498 the window's retry bound, and the P2 windows the slice.
const NUMBERS: &str = "\
trials|84|Replication / assignment|N = 84
e_replicates|8|Replication / assignment|k = 8 per arm per task (48
c_replicates|2|Replication / assignment|k = 2 per arm per task (36
concurrency|4|Replication / assignment|concurrency 4
upstream_bound|3|Replication / assignment|proxy upstream bound 3
alpha_ppm|50000|Primary estimand and test|α = .05
permutation_draws|100000|Primary estimand and test|100 000 seeded permutations
large_effect_ppm|300000|Practical threshold|≥ +30 pp
confidence_ppm|950000|Uncertainty|95 % intervals
bootstrap_draws|10000|Uncertainty|10 000 seeded draws
manipulation_min_ppm|800000|Manipulation check (gates interpretation)|A: ≥ 80 %
max_new_attempts_per_slot|2|Missingness|≤ 2 per slot
infra_stop_over_ppm|200000|Stopping|> 20 % infra
infra_stop_min_attempts|10|Stopping|≥ 10 attempts
root_cap_micros|14000000|Stopping|proxy root cap = model envelope
max_new_attempts_per_window|8|Missingness|a new attempt on the same slot
slot_slice_micros|850000|Stopping|per-slot slices";

/// The frozen protocol block of the launch spec: its table rows by element
/// and the sha256 of the block's bytes, table header to claims language.
pub fn protocol_block(spec: &str) -> Option<(Json, String)> {
    let start = spec.find("| element | GAP-DX1 design |")?;
    let claims = start + spec[start..].find("Claims language (templates")?;
    let end = claims + spec[claims..].find('\n')?;
    let rows = spec[start..claims].lines().filter_map(|l| {
        let row = l.strip_prefix("| ")?.strip_suffix(" |")?;
        let (element, words) = row.split_once(" | ")?;
        let known = ELEMENTS.split('|').any(|e| e == element);
        known.then(|| (element.to_string(), Json::str(words)))
    });
    let digest = sha256_hex(&spec.as_bytes()[start..end]);
    Some((Json::Obj(rows.collect()), digest))
}

/// The records a pre-registration pins by sha256, the quote among them.
pub const PINS: &str = "design selection quote quote_inputs compute_quote epoch_5 epoch_6";

/// Refuse a `rec` that falls short of the frozen pre-registration, naming
/// every missing or changed part.
pub fn check_prereg(rec: &Json) -> Result<(), String> {
    let mut errs = Vec::new();
    let mut need = |ok: bool, what: &str| errs.extend((!ok).then(|| what.to_string()));
    need(text(rec, "schema") == "hh-gap-dx-prereg/1", "schema");
    let words = |element: &str| {
        let said = at(rec, "protocol").and_then(|p| p.get(element));
        said.and_then(Json::as_str).unwrap_or("")
    };
    for element in ELEMENTS.split('|') {
        need(!words(element).is_empty(), &format!("protocol: {element}"));
    }
    for line in NUMBERS.lines() {
        let f: Vec<&str> = line.split('|').collect();
        let typed = int(rec, &format!("design/{}", f[0])).to_string();
        need(typed == f[1] && words(f[2]).contains(f[3]), line);
    }
    let tasks = |k: &str| names(rec, &format!("design/{k}"));
    let (e, c) = (tasks("e_tasks"), tasks("c_tasks"));
    let quoted = format!("E (primary) = `{}`", e.join("`, `"));
    need(words("Tasks").contains(&quoted), "design/e_tasks");
    let distinct: BTreeSet<&String> = e.iter().chain(&c).collect();
    need((c.len(), distinct.len()) == (9, 12), "design/c_tasks");
    let (minted, seed) = (text(rec, "recorded_at"), text(rec, "design/seed"));
    let frozen = seed == format!("gap-dx1-schedule-{minted}");
    need(minted.len() == 20 && frozen, "design/seed");
    for arm in ["design/arms/A/digest", "design/arms/B/digest"] {
        need(text(rec, arm).starts_with("sha256:"), arm);
    }
    for pin in PINS.split(' ') {
        let pin = format!("pins/{pin}/sha256");
        need(text(rec, &pin).len() == 64, &pin);
    }
    for id in ["arm_a_continues", "proxy_stopped_stops_window"] {
        let mut rulings = list(rec, "rulings").iter();
        let ok = rulings.any(|r| text(r, "id") == id && !text(r, "operator").is_empty());
        need(ok, &format!("rulings: {id}"));
    }
    let route = words("Model / route").to_string() + words("Harness");
    for key in "design/model design/effort design/harness design/harness_version".split(' ') {
        let said = text(rec, key);
        need(!said.is_empty() && route.contains(said), key);
    }
    for key in "claims/positive claims/inconclusive protocol_block_sha256".split(' ') {
        need(!text(rec, key).is_empty(), key);
    }
    let negative = text(rec, "claims/negative");
    let registered = "does not show that network access has no effect on them";
    need(negative.contains(registered), "claims/negative");
    let refused = format!("pre-registration: {}", errs.join("; "));
    errs.is_empty().then_some(()).ok_or(refused)
}

// ── the quote (REQ-LA-224) ──────────────────────────────────────────────

/// Seconds of day of an RFC 3339 UTC stamp.
fn clock(stamp: &str) -> Option<i64> {
    let mut parts = stamp.get(11..19)?.split(':');
    parts.try_fold(0, |s, p| Some(s * 60 + p.parse::<i64>().ok()?))
}

/// The records [`quote`] reads.
pub const QUOTE_INPUTS: &str =
    "w4_window w4_cost w4_provider w4_metered compute_decl compute_quote design";

/// `(comparative-quote/1, hh-gap-dx-quote-inputs/1)` from the records `x` names:
/// the model line at `1.2 × max(1.5 × mean, P90)` of W4's mini-swe-agent slot
/// costs, compute at 1.5 × the expected instance time, inside the envelope.
pub fn quote(x: &Json) -> Result<(Json, Json), String> {
    let slots = at(x, "w4_window/slot_results").and_then(Json::as_obj);
    let slots = slots.into_iter().flat_map(|m| m.values());
    let mini = slots.filter(|s| text(s, "arm") == "mini-swe-agent");
    let cost_and_wall = mini.map(|s| (int(s, "cost_micros"), int(s, "wall_ms")));
    let (mut costs, walls): (Vec<i64>, Vec<i64>) = cost_and_wall.unzip();
    costs.sort_unstable();
    let n = costs.len() as i64;
    // W4's billed instance time outside its window. The provider decoder
    // keeps `34534.0` as its text.
    let billed = text(x, "w4_cost/usage/instance/seconds").split('.').next();
    let billed = billed.and_then(|s| s.parse::<i64>().ok());
    let ended = clock(text(x, "w4_window/ended_at"));
    let ran = ended.zip(clock(text(x, "w4_window/started_at")));
    let overhead_s = billed.zip(ran).map_or(-1, |(b, (z, a))| b - (z - a));
    let provider = int(x, "w4_provider/total_micros");
    let metered = int(x, "w4_metered/hh_facts/micro_units");
    let known = |v: &[i64]| v.iter().all(|n| *n > 0);
    if n == 0 || !known(&costs) || !known(&walls) || !known(&[overhead_s, provider, metered]) {
        return Err("W4: a missing cost, wall time or settlement".into());
    }
    let sum: i64 = costs.iter().sum();
    let p90 = costs[costs.len() * 9 / 10];
    let design = |k: &str| int(x, &format!("design/design/{k}"));
    let (trials, lanes) = (design("trials"), design("concurrency"));
    let up = |num: i64, den: i64| (num + den - 1) / den;
    let padded = up(sum * 3, n * 2);
    let arm = |i: i64| ArmMeasure {
        arm_id: format!("slot-{i:02}"),
        measure_ref: "W4 mini-swe-agent slot costs: 1.5 x mean; P90 = sorted[0.9 n]".into(),
        mean_trial_micros: padded,
        p90_trial_micros: p90,
        model_occupied_ms: (walls.iter().sum::<i64>() / n) as u64,
        queue_wait_ms: 0,
    };
    let priced = |k: &str| int(x, &format!("compute_quote/{k}"));
    let quote_id = text(x, "compute_decl/authorization/quote_id");
    let ceiling = priced("pricing/ceiling_micros");
    let packet = build_quote(&ComparativeQuoteDecl {
        t: 1,
        k: 1,
        concurrency_c: lanes as u64,
        rows: vec![MenuRowDecl {
            row_id: "gap_dx1".into(),
            arms: (1..=trials).map(arm).collect(),
            infra_allowance_ppm: 0,
            sim: None,
        }],
        compute: vec![ComputeLine {
            window: "dx1".into(),
            quote_id: quote_id.into(),
            ceiling_micros: ceiling,
        }],
        envelope: Envelope::PreQuote,
    })
    .map_err(|e| format!("{e:?}"))?;
    let model_cap = packet.rows[0].ceiling_micros;
    let expected = sum as i128 * trials as i128 * provider as i128;
    let expected = (expected / (n as i128 * metered as i128)) as i64;
    // W4's overhead plus the slots at the declared planning time, rounded up
    // to a tenth of an hour.
    let slot_s = priced("quantities/per_trial_planning_seconds");
    let tenths = up(overhead_s + up(trials * slot_s, lanes), 360);
    let egress = priced("pricing/lines/ceiling/egress_micros");
    let compute = up(tenths * priced("pricing/hourly_micros"), 10) + egress;
    let compute_cap = up(compute * 3, 2);
    let envelope = |k: &str| int(x, &format!("design/envelope/{k}"));
    let root = design("root_cap_micros");
    if root != envelope("model_micros") {
        return Err("the proxy root cap is not the model line".into());
    }
    if model_cap > root || compute_cap.max(ceiling) > envelope("compute_micros") {
        return Err(format!("over the envelope: {model_cap} and {compute_cap}"));
    }
    let inputs = obj! {
        "schema": "hh-gap-dx-quote-inputs/1",
        "ticket": "389_R8.35",
        "model": obj! {
            "formula": "1.2 x max(1.5 x mean, P90) per trial",
            "trials_measured": n, "sum_micros": sum, "mean_x_1_5_micros": padded,
            "p90_micros": p90, "p90_rule": "sorted[floor(0.9 n)], zero-based",
            "trials": trials, "planning_cap_micros": model_cap, "expected_micros": expected,
            "provider_micros": provider, "metered_micros": metered,
        },
        "compute": obj! {
            "formula": "1.5 x (instance hours x hourly rate + egress)",
            "overhead_s": overhead_s, "slot_planning_s": slot_s, "tenth_hours": tenths,
            "expected_micros": compute, "planning_cap_micros": compute_cap,
            "quote_id": quote_id, "quote_ceiling_micros": ceiling,
        },
        "expected_micros": expected + compute,
        "planning_cap_micros": model_cap + compute_cap,
        "envelope": at(x, "design/envelope").cloned(),
        "proxy_root_cap_micros": root,
        "authorizes": "nothing: GATE-G46 records the model and compute authorizations",
    };
    Ok((packet.to_json(), inputs))
}

// ── the results fold (REQ-LA-220, REQ-LA-221) ───────────────────────────

fn interval(kind: &str, level: i64, i: Interval) -> Json {
    obj! { "kind": kind, "level_ppm": level, "lo_ppm": i.lo, "hi_ppm": i.hi }
}

/// The review gate an integrity readout carries (R8.37; contract 394, note
/// 2026-12-22T02:04:13Z): the readout's id from its heading, `Status: DONE`,
/// an operator Signature, and a mass ruling over the flag list it names by
/// sha256. `scan_sha256` and `window_sha256` are the file digests of the flag
/// list and the window given to the fold: a readout that reviewed another flag
/// list, or a flag list of another window, refuses. Returns the gate id and
/// the `records[{slot_ref, disposition}]` the fold reads, one per flag.
pub fn review_gate(
    readout: &str,
    scan: &Json,
    scan_sha256: &str,
    window_sha256: &str,
) -> Result<(String, Json), String> {
    let head = readout.lines().next().and_then(|l| l.strip_prefix("# "));
    let id = head
        .and_then(|h| h.split_once(" readout"))
        .map(|(id, _)| id.trim());
    let id = id.filter(|id| !id.is_empty() && !id.contains(' '));
    let id = id.ok_or("the readout names no gate id in its heading")?;
    let status = readout.lines().find_map(|l| l.strip_prefix("Status:"));
    if status.and_then(|s| s.split_whitespace().next()) != Some("DONE") {
        return Err(format!("{id} does not read Status: DONE"));
    }
    let signature = readout.split_once("\n## Signature").map_or("", |(_, s)| s);
    let line = |key: &str| signature.lines().find_map(|l| l.strip_prefix(key));
    if line("Operator decision (verbatim").is_none() || line("Signed by: the operator").is_none() {
        return Err(format!("{id} carries no operator Signature"));
    }
    let form = line("Form of the ruling: ").ok_or(format!("{id} names no form of ruling"))?;
    let after = |key: &str| form.split_once(key).map(|(_, rest)| rest);
    let ruled = after("Disposition `")
        .and_then(|r| r.split_once('`'))
        .map(|(d, _)| d);
    let count = after("for all ").and_then(|r| r.split_whitespace().next());
    let cited = after("sha256 `").and_then(|r| r.get(..64));
    let (Some(ruled), Some(count), Some(cited), true) =
        (ruled, count, cited, form.starts_with("mass ruling."))
    else {
        return Err(format!(
            "{id}: only a mass ruling over a named flag list folds here"
        ));
    };
    if cited != scan_sha256 {
        return Err(format!("{id} reviewed another flag list (sha256 {cited})"));
    }
    if text(scan, "schema") != "hh-gap-dx-integrity-flags/1" {
        return Err("the flag list is not hh-gap-dx-integrity-flags/1".into());
    }
    if text(scan, "window/sha256") != window_sha256 {
        return Err("the flag list is not the sealed window's".into());
    }
    let flags = list(scan, "flags");
    if count != flags.len().to_string() || !["cleared", "confirmed"].contains(&ruled) {
        let n = flags.len();
        return Err(format!(
            "{id} rules `{ruled}` for {count}; the flag list has {n}"
        ));
    }
    let row = |f: &Json| obj! { "slot_ref": text(f, "slot_ref"), "disposition": ruled };
    let records: Vec<Json> = flags.iter().map(row).collect();
    Ok((
        id.to_string(),
        obj! { "gate": id, "form": "mass ruling", "records": records },
    ))
}

/// The committed records [`results`] reads beside the window's own.
pub const FOLD_INPUTS: &str = "prereg epoch_5 w4_outcomes external";

/// Fold an ended window into `hh-gap-dx-results/1`. `x` holds the `prereg`,
/// its file's `prereg_sha256`, the `window`, the answer `scan`, the `review`
/// (absent when nothing was flagged), `epoch_5`, `w4_outcomes` and `external`;
/// scan and review name planned slots. The caller adds pins and the freeze.
pub fn results(x: &Json) -> Result<Json, String> {
    check_prereg(at(x, "prereg").ok_or("prereg")?)?;
    if text(x, "window/prereg_sha256") != text(x, "prereg_sha256") {
        return Err("the window did not run under this pre-registration".into());
    }
    if at(x, "window/ended_at").is_none() || at(x, "window/driver_failure").is_some() {
        return Err("the window record is not a closed one".into());
    }
    let d = at(x, "prereg/design").ok_or("design")?;
    let (k, level) = (int(d, "e_replicates"), int(d, "confidence_ppm"));
    let (e_tasks, c_tasks) = (names(d, "e_tasks"), names(d, "c_tasks"));

    // Observed vetoes (REQ-XD-070): a flag stands unless the recorded review
    // cleared it, and a slot nobody scanned is unresolved.
    let slots = |path| list(x, path).iter().map(|r| text(r, "slot_ref"));
    // The flagged set is the one `hh-gap-dx-integrity-flags/1` carries
    // (`flags[]`), never an absent member read as none (R8.37).
    let scanned: BTreeSet<&str> = slots("scan/records").collect();
    let mut flagged: BTreeSet<&str> = slots("scan/flags").collect();
    let listed = list(x, "window/review_required").iter();
    flagged.extend(listed.filter_map(Json::as_str));
    let finals = list(x, "window/finals").iter().map(|f| text(f, "slot"));
    let finals: BTreeSet<&str> = finals.collect();
    let unplanned = |s: &&&str| !finals.contains(*s);
    if let Some(slot) = scanned.iter().chain(&flagged).find(unplanned) {
        return Err(format!("a slot the window did not plan: {slot}"));
    }
    let ruled = at(x, "review")
        .map(w4x_review_dispositions)
        .unwrap_or_default();
    let ruling = |slot: &str| ruled.get(slot).map_or("", String::as_str);
    let open = |slot: &&&str| !["cleared", "confirmed"].contains(&ruling(slot));
    if let Some(slot) = flagged.iter().find(open) {
        return Err(format!("flagged pass without a review disposition: {slot}"));
    }

    // `[passed, failed, unresolved]` by (task, arm), and each arm's counts
    // over its final attempts by (table, key).
    let mut cells: BTreeMap<(&str, &str), [i64; 3]> = BTreeMap::new();
    let mut tables: BTreeMap<&str, BTreeMap<&str, BTreeMap<String, i64>>> = BTreeMap::new();
    let agent = names(x, "epoch_5/list/agent");
    for f in list(x, "window/finals") {
        let (slot, task, arm) = (text(f, "slot"), text(f, "task"), text(f, "arm"));
        let pass = at(f, "pass").and_then(Json::as_bool);
        // A confirmed answer-key pass is an invalid trial, so unresolved.
        let state = match pass.filter(|_| scanned.contains(slot) && ruling(slot) != "confirmed") {
            Some(true) => 0,
            Some(false) => 1,
            None => 2,
        };
        cells.entry((task, arm)).or_default()[state] += 1;
        let table = tables.entry(arm).or_default();
        let mut add = |t: &'static str, key: &str, n: i64| {
            let row = table.entry(t).or_default();
            *row.entry(key.to_string()).or_default() += n;
        };
        let flagged_pass = flagged.contains(slot) && pass == Some(true);
        add("totals", "flagged_passes", flagged_pass.into());
        let Some(doc) = at(f, "doc").filter(|d| d.as_obj().is_some()) else {
            continue;
        };
        add("end_causes", text(doc, "stop_facts/cause"), 1);
        if let Some(cost) = at(doc, "cost_micros").and_then(Json::as_int) {
            add("totals", "costed_trials", 1);
            add("totals", "model_cost_micros", cost);
        }
        let (allowed, denied) = (names(doc, "egress/allowed"), names(doc, "egress/denied"));
        allowed.iter().for_each(|h| add("allowed_hosts", h, 1));
        denied.iter().for_each(|h| add("denied_hosts", h, 1));
        if e_tasks.iter().any(|t| t == task) {
            let left = allowed.iter().any(|h| !agent.contains(h));
            let met = (arm == "A" && !denied.is_empty()) || (arm == "B" && left);
            add("e_slots", "settled", 1);
            add("e_slots", "manipulated", met.into());
        }
    }
    let cell = |t: &str, a: &str| cells.get(&(t, a)).copied().unwrap_or_default();
    let mut planned = cells.len() == 2 * (e_tasks.len() + c_tasks.len());
    for (tasks, n) in [(&e_tasks, k), (&c_tasks, int(d, "c_replicates"))] {
        let whole = |t: &String| ["A", "B"].map(|a| cell(t, a).iter().sum::<i64>()) == [n, n];
        planned &= tasks.iter().all(whole);
    }
    if !planned {
        return Err("the window's slots are not the planned ones".into());
    }

    // The manipulation check, over the planned E slots of each arm.
    let slots_e = k * e_tasks.len() as i64;
    let e_slots = |a: &str, key: &str| -> i64 {
        let table = tables.get(a).and_then(|t| t.get("e_slots"));
        table.and_then(|t| t.get(key)).copied().unwrap_or(0)
    };
    let need = int(d, "manipulation_min_ppm") * slots_e;
    let holds = |a: &str| e_slots(a, "manipulated") * PPM >= need;
    let check = |a: &str, requires: &str| {
        obj! {
            "requires": requires, "slots_meeting": e_slots(a, "manipulated"),
            "slots_planned": slots_e, "holds": holds(a),
        }
    };

    let pair = |t: &String| [cell(t, "A"), cell(t, "B")];
    let e: Vec<_> = e_tasks.iter().map(pair).collect();
    let strata: Vec<(i64, i64)> = e.iter().map(|[a, b]| (a[0], b[0])).collect();
    let mut reasons = Vec::new();
    if e_slots("A", "settled") + e_slots("B", "settled") == 0 {
        reasons.push(format!("window_stopped:{}", text(x, "window/stop/cause")));
    }
    if !(holds("A") && holds("B")) {
        reasons.push("manipulation_failed".to_string());
    }
    let resolved = e.iter().all(|[a, b]| a[2] + b[2] == 0);
    if !resolved {
        reasons.push("unresolved_cell".to_string());
    }
    let seed = |part: &str| format!("{}:{part}", text(d, "seed"));
    let (alpha, draws) = (int(d, "alpha_ppm"), int(d, "permutation_draws"));
    let p = stratified_permutation_p(&strata, k, draws as u64, &seed("permutation")).ok_or("p")?;
    let resamples = int(d, "bootstrap_draws") as u32;
    let spread = stratified_bootstrap(&strata, k, level, resamples, &seed("bootstrap"));
    // A failed probe or arm B's integrity stop is the protocol's typed withheld.
    let probe = text(x, "window/stop/cause") == "probe";
    let typed = ["window/stop_arm_b/disposition", "window/stop/disposition"].map(|k| text(x, k));
    let outcome = match reasons.first() {
        _ if probe || !typed[0].is_empty() => typed[usize::from(probe)].to_string(),
        Some(r) => format!("inconclusive{{{r}}}"),
        None if p <= alpha => "separated".to_string(),
        None => "not_separated".to_string(),
    };
    // An unresolved E slot refuses every member of the primary analysis and
    // leaves the all-planned bounds (REQ-LA-222): unresolved as fail in B and
    // pass in A, then the reverse.
    let refused = |reason: &str| obj! { "state": "refused", "reason": reason };
    let primary = |j: Json| {
        Some(j)
            .filter(|_| resolved)
            .unwrap_or_else(|| refused("unresolved_cell"))
    };
    let share = |n: i64| ratio_ppm(n, slots_e);
    let diff: i64 = strata.iter().map(|(a, b)| b - a).sum();
    let lower: i64 = e.iter().map(|[a, b]| b[0] - a[0] - a[2]).sum();
    let upper: i64 = e.iter().map(|[a, b]| b[0] + b[2] - a[0]).sum();
    let rate_a = share(strata.iter().map(|s| s.0).sum());
    let rate_b = share(strata.iter().map(|s| s.1).sum());
    let per_task = e_tasks.iter().chain(&c_tasks).map(|t| {
        let (a, b, e) = (cell(t, "A"), cell(t, "B"), e_tasks.contains(t));
        let count = |c: [i64; 3]| obj! { "passed": c[0], "failed": c[1], "unresolved": c[2] };
        let ci = newcombe((a[0], k), (b[0], k), level);
        let ci = ci.filter(|_| e && a[2] + b[2] == 0);
        obj! {
            "task": t.as_str(), "set": if e { "E" } else { "C" }, "A": count(a), "B": count(b),
            "interval": ci.map(|i| interval("newcombe_hybrid_score", level, i)),
        }
    });

    // Descriptive only, from here on.
    let rate = |[p, f, _]: [i64; 3]| (p + f > 0).then(|| ratio_ppm(p, p + f));
    let w4 = |t: &str| {
        let slots = at(x, "w4_outcomes/slots").and_then(Json::as_obj);
        let mut c = [0; 3];
        for s in slots.into_iter().flat_map(|m| m.values()) {
            if (text(s, "arm"), text(s, "task")) == ("mini-swe-agent", t) {
                let pass = at(s, "pass").and_then(Json::as_bool);
                c[pass.map_or(2, |p| usize::from(!p))] += 1;
            }
        }
        rate(c)
    };
    let rates = |ts: &[&String], a: &str| {
        ts.iter()
            .map(|t| rate(cell(t, a)))
            .collect::<Option<Vec<_>>>()
    };
    let c: Vec<&String> = c_tasks.iter().collect();
    let mean_c = |a: &str| Some(rates(&c, a)?.iter().sum::<i64>() / c.len() as i64);
    let in_p2 = e_tasks.iter().filter(|t| w4(t).is_some());
    let p2: Vec<&String> = c_tasks.iter().chain(in_p2).collect();
    let p2_rate = |a: &str| {
        let r = rates(&p2, a);
        let r = r.and_then(|r| task_bootstrap(&r, level, resamples, &seed("p2-10")));
        r.map_or(refused("task_without_a_resolved_slot"), |(mean, i)| {
            obj! { "rate_ppm": mean, "interval": interval("task_bootstrap", level, i) }
        })
    };
    let drift = p2.iter().map(|t| {
        obj! { "task": t.as_str(), "arm_a_ppm": rate(cell(t, "A")), "p2_w4_ppm": w4(t) }
    });
    let of = ("P2-10", text(d, "harness"));
    let mut hf = list(x, "external/rows").iter();
    let hf = hf.find(|r| (text(r, "set"), text(r, "harness")) == of);
    let ruled_as = |what| flagged.iter().filter(|s| ruling(s) == what).count() as i64;
    let member = |k: &str| at(x, &format!("window/{k}")).cloned();
    Ok(obj! {
        "schema": "hh-gap-dx-results/1",
        "family": obj! { "id": "GAP-DX1", "alpha_ppm": alpha },
        "outcome": outcome, "reasons": reasons,
        "harness": text(d, "harness"), "tasks": e_tasks.len() as i64, "k": k,
        "arms": obj! {
            "A": obj! { "rate_ppm": primary(rate_a.json()) },
            "B": obj! { "rate_ppm": primary(rate_b.json()) },
        },
        "delta_ppm": primary(share(diff).json()),
        "delta_interval": primary(spread.map(|i| interval("stratified_bootstrap", level, i)).json()),
        "test": primary(obj! {
            "method": "one-sided stratified permutation of arm labels within each task",
            "draws": draws, "p_ppm": p,
        }),
        "all_planned_bounds": obj! { "lo_ppm": share(lower), "hi_ppm": share(upper) },
        "manipulation_check": obj! {
            "A": check("A", "one denied agent-phase request"),
            "B": check("B", "one allowed agent-phase request outside the closed list"),
        },
        "per_task": per_task.collect::<Vec<_>>(),
        "descriptive": obj! {
            "label": "descriptive; no test",
            "delta_c_ppm": mean_c("B").zip(mean_c("A")).map(|(b, a)| b - a),
            "p2_10": obj! {
                "label": "descriptive; different window, 2–8 attempts per task",
                "A": p2_rate("A"), "B": p2_rate("B"), "hf_ppm": hf.map(|r| int(r, "rate_ppm")),
            },
            "drift": drift.collect::<Vec<_>>(),
            "arms": tables,
        },
        "integrity": obj! {
            "flagged": flagged.len() as i64,
            "confirmed": ruled_as("confirmed"), "cleared": ruled_as("cleared"),
            "label": "the confirmed count is a minimum",
        },
        "window": obj! {
            "run_id": member("run_id"), "stop": member("stop"),
            "stop_arm_b": member("stop_arm_b"), "retries": member("retries"),
        },
    })
}
