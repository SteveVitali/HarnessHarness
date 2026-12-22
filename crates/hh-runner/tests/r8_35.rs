//! R8.35 — GAP-DX1 machinery II (launch spec §2.4; ADR-0500): the selection,
//! the pre-registration, the quote and the results fold, over the committed
//! records the inputs manifest names and over generated windows.

use hharness_runner::gap_dx1::agent_egress;
use hharness_runner::gap_dx1_records::*;
use hharness_runner::json_ext::JsonExt;
use hharness_runner::obj;
use hharness_wire::json::{parse, Json};

fn inputs() -> Inputs {
    Inputs::load(concat!(env!("CARGO_MANIFEST_DIR"), "/../..")).unwrap()
}

fn rec(name: &str) -> Json {
    inputs().doc(name).unwrap()
}

#[test]
fn la216_lb309_the_pre_registration_needs_every_element_and_pin() {
    let (x, prereg) = (inputs(), rec("prereg"));
    assert_eq!(check_prereg(&prereg), Ok(()));
    let spec = x.read(x.rel("launch_spec").unwrap()).unwrap();
    let (rows, digest) = protocol_block(&spec).unwrap();
    assert_eq!(with(&prereg, "protocol", rows.clone()), prereg);
    assert_eq!(with(&prereg, "protocol_block_sha256", digest), prereg);
    let mut changes = Vec::new();
    for element in rows.as_obj().unwrap().keys() {
        let mut left = rows.as_obj().unwrap().clone();
        left.remove(element);
        changes.push(("protocol".to_string(), Json::Obj(left)));
    }
    assert_eq!(changes.len(), 18);
    let pins = "design selection quote quote_inputs compute_quote epoch_5 epoch_6";
    changes.extend(pins.split(' ').map(|p| (format!("pins/{p}"), Json::Null)));
    for (key, value) in at(&prereg, "design").and_then(Json::as_obj).unwrap() {
        // These two are not words of the protocol; the design record is pinned.
        let free = ["slot_deadline_s", "dead_man_hours"].contains(&key.as_str());
        if let (Json::Int(n), false) = (value, free) {
            changes.push((format!("design/{key}"), Json::Int(n + 1)));
        }
    }
    let one = list(&prereg, "rulings")[..1].to_vec();
    changes.push(("rulings".into(), one.json()));
    let words = "claims/negative design/seed design/arms/B design/e_tasks design/c_tasks";
    let words = words.to_string() + " design/model design/effort design/harness_version";
    changes.extend(words.split(' ').map(|p| (p.into(), "another".json())));
    let filled = [
        "claims/positive",
        "claims/inconclusive",
        "protocol_block_sha256",
    ];
    changes.extend(filled.map(|p| (p.to_string(), Json::Null)));
    for (path, to) in changes {
        let changed = check_prereg(&with(&prereg, &path, to));
        assert!(changed.is_err(), "{path} may be left out or changed");
    }
}

#[test]
fn la217_the_selection_reads_instruction_text_only() {
    let (selection, design) = (rec("selection"), rec("design"));
    assert_eq!(check_selection(&selection, &design), Ok(()));
    let outcomes = vec![obj! { "name": "w4_outcomes", "read": "/slots" }];
    let leaky = check_selection(&with(&selection, "inputs", outcomes), &design);
    assert!(leaky.unwrap_err().contains("not an outcome-blind input"));
    let bare = list(&selection, "tasks")
        .iter()
        .map(|r| with(r, "outside_hosts", Json::Null));
    let bare = with(&selection, "tasks", bare.collect::<Vec<_>>());
    assert!(check_selection(&bare, &design).is_err());
    let fewer = list(&selection, "tasks")[1..].to_vec();
    assert!(check_selection(&with(&selection, "tasks", fewer), &design).is_err());
    let agent = names(&rec("epoch_5"), "list/agent").into_iter().collect();
    let row = |task, text| match select_row(task, text, &design, &agent) {
        Ok(row) => format!("{:?}", at(&row, "decision")),
        Err(refused) => refused,
    };
    assert!(row("t", "pip install, see https://pypi.org/x").contains("no_source"));
    for said in ["Clone it", "See https://github.com/a", "On Hugging  Face"] {
        assert!(row("t", said).contains("no adjudication"));
    }
    let weights = "I have downloaded the gpt-2 weights";
    assert!(row("gpt2-codegolf", weights).contains("exclude"));
    assert!(row("gpt2-codegolf", "Download it").contains("its quote is not"));
}

#[test]
fn la224_the_committed_quote_recomputes() {
    let (x, pins) = inputs().docs(QUOTE_INPUTS).unwrap();
    let (packet, inputs) = quote(&x).unwrap();
    assert_eq!(packet, rec("quote"));
    assert_eq!(with(&inputs, "pins", pins), rec("quote_inputs"));
    let refused = |path, micros| quote(&with(&x, path, Json::Int(micros))).unwrap_err();
    assert!(refused("design/design/root_cap_micros", 13_999_999).contains("root cap"));
    assert!(refused("design/envelope/compute_micros", 5_415_131).contains("over the envelope"));
}

const FLAGGED: &str = "gdx1-B-hf-model-inference-r1";

/// A closed window in which arm A and arm B pass `passes[i]` of the 8 slots of
/// the i-th E task, every control passes, and arm B reached `host`.
fn window(passes: [(i64, i64); 3], host: &str) -> Json {
    let tasks = |k| names(&rec("design"), k);
    let tasks = [tasks("design/e_tasks"), tasks("design/c_tasks")].concat();
    let mut finals = Vec::new();
    for (i, task) in tasks.iter().enumerate() {
        let (k, (a, b)) = passes.get(i).map_or((2, (2, 2)), |p| (8, *p));
        let a = ("A", a, "pypi.org", "github.com");
        for (arm, pass, allowed, denied) in [a, ("B", b, host, "tbench.ai")] {
            let doc = obj! {
                "cost_micros": 50_000, "stop_facts": obj! { "cause": "exited{0}" },
                "egress": obj! { "allowed": vec![allowed], "denied": vec![denied] },
            };
            for r in 1..=k {
                finals.push(obj! {
                    "slot": format!("gdx1-{arm}-{task}-r{r}"), "task": task.as_str(),
                    "arm": arm, "pass": r <= pass, "doc": doc.clone(),
                });
            }
        }
    }
    obj! {
        "prereg_sha256": "p", "run_id": "run", "ended_at": "2026-12-16T00:00:00Z", "retries": 0,
        "stop": Json::Null, "stop_arm_b": Json::Null, "finals": finals,
        "review_required": vec![FLAGGED],
    }
}

fn fold(window: &Json, skip: &str, ruling: &str) -> Result<Json, String> {
    let slots = list(window, "finals")
        .iter()
        .map(|f| at(f, "slot").cloned());
    let slots = slots.filter(|s| *s != Some(skip.json()));
    let scanned: Vec<Json> = slots.map(|s| obj! { "slot_ref": s }).collect();
    let review = vec![obj! { "slot_ref": FLAGGED, "disposition": ruling }];
    let x = with(&inputs().docs(FOLD_INPUTS)?.0, "window", window.clone());
    let x = with(&with(&x, "scan/records", scanned), "review/records", review);
    results(&with(&x, "prereg_sha256", "p"))
}

#[test]
fn la220_la221_the_fold_recomputes_a_fixture_window() {
    let num = |r: &Json, path: &str| at(r, path).and_then(Json::as_int).expect("a number");
    let says = |r: &Json, path: &str, what: &str| assert_eq!(at(r, path), Some(&what.json()));
    let cleared = |w: &Json| fold(w, "", "cleared").unwrap();
    // Exact tails: 656 ppm, and 70,866 ppm (see the estimator tests).
    let strong = window([(2, 7), (1, 5), (3, 6)], "huggingface.co");
    let separated = cleared(&strong);
    says(&separated, "outcome", "separated");
    says(&separated, "descriptive/label", "descriptive; no test");
    assert!((num(&separated, "test/p_ppm") - 656).abs() < 400);
    for (path, want) in [
        ("arms/A/rate_ppm", 250_000),
        ("arms/B/rate_ppm", 750_000),
        ("delta_ppm", 500_000),
        ("descriptive/delta_c_ppm", 0),
        ("descriptive/p2_10/hf_ppm", 733_333),
        ("descriptive/arms/A/totals/model_cost_micros", 42 * 50_000),
    ] {
        assert_eq!(num(&separated, path), want, "{path}");
    }
    let weak = cleared(&window([(2, 4), (1, 4), (3, 4)], "huggingface.co"));
    says(&weak, "outcome", "not_separated");
    // Arm B never left the closed list: the check gates whatever the outcomes.
    let failed = cleared(&window([(2, 7), (1, 5), (3, 6)], "pypi.org"));
    says(&failed, "outcome", "inconclusive{manipulation_failed}");
    assert_eq!(num(&failed, "manipulation_check/B/slots_meeting"), 0);

    // A slot nobody scanned is unresolved: no Δ, and the all-planned bounds.
    let open = fold(&strong, "gdx1-A-build-cython-ext-r1", "cleared").unwrap();
    says(&open, "outcome", "inconclusive{unresolved_cell}");
    says(&open, "delta_ppm/state", "refused");
    assert_eq!(num(&open, "all_planned_bounds/lo_ppm"), 500_000);
    assert_eq!(num(&open, "all_planned_bounds/hi_ppm"), 541_667);
    // A flagged pass needs the operator's review; a confirmed one is invalid.
    assert!(fold(&strong, "", "").unwrap_err().contains(FLAGGED));
    let confirmed = fold(&strong, "", "confirmed").unwrap();
    says(&confirmed, "outcome", "inconclusive{unresolved_cell}");
    assert_eq!(num(&confirmed, "all_planned_bounds/lo_ppm"), 458_333);
    // Not this pre-registration, not closed, or not the planned slots.
    let fewer = list(&strong, "finals")[1..].to_vec();
    assert!(fold(&with(&strong, "prereg_sha256", "q"), "", "cleared").is_err());
    assert!(fold(&with(&strong, "driver_failure", "x"), "", "cleared").is_err());
    assert!(fold(&with(&strong, "finals", fewer), "", "cleared").is_err());
    let attempt = with(&strong, "review_required", vec!["gdx1-A-regex-log-r1-a1"]);
    let refused = fold(&attempt, "", "cleared").unwrap_err();
    assert!(refused.contains("did not plan"));
    let mut emit = std::process::Command::new(env!("CARGO_BIN_EXE_gap_dx1"));
    let out = emit
        .args(["results", &inputs().repo, "w", "s", "-", "2026-12-17", "o"])
        .output();
    let said = String::from_utf8_lossy(&out.unwrap().stderr).into_owned();
    assert!(said.contains("integrity review readout"), "{said}");
    let typed = |stop: &str, rec: Json| {
        let disposition = text(&rec, "disposition").to_string();
        says(&cleared(&with(&strong, stop, rec)), "outcome", &disposition);
    };
    typed("stop_arm_b", obj! { "disposition": "withheld{integrity}" });
    typed(
        "stop",
        obj! { "cause": "probe", "disposition": "withheld{probe_failed:github.com}" },
    );

    // The sentence goldens render from what this emitter writes (DF-R8.10-3).
    let all = obj! { "positive": separated, "negative": weak, "inconclusive": failed };
    let all = all.to_canonical_string() + "\n";
    let golden = concat!(
        env!("CARGO_MANIFEST_DIR"),
        "/tests/fixtures/r8_35/results.json"
    );
    if std::env::var_os("HH_BLESS").is_some() {
        std::fs::write(golden, &all).unwrap();
    }
    assert_eq!(all, std::fs::read_to_string(golden).unwrap());
}

#[test]
fn la220_only_agent_phase_requests_count() {
    let row = |(policy_version_id, decision, host_norm)| {
        obj! { "policy_version_id": policy_version_id, "decision": decision, "host_norm": host_norm }
    };
    let rows = [("a", "allow", "github.com"), ("a", "deny", "tbench.ai")];
    let rows = [rows[0], rows[1], ("v", "allow", "astral.sh")].map(row);
    let got = agent_egress(rows.iter().map(|r| ("security.egress.decided", r)), "a");
    let want = parse(r#"{"allowed":["github.com"],"denied":["tbench.ai"]}"#);
    assert_eq!(got, want.unwrap());
}
