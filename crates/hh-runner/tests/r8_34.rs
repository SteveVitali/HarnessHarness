//! R8.34 — GAP-DX1 machinery I (launch spec §2.4; ADR-0498): the epoch-6
//! freeze, the reachability probes over the real mediator, the §6.8
//! missingness table and the arm-B integrity facts. Offline: every probe
//! host is denied by policy or pinned to loopback, so nothing is dialled.

use std::path::{Path, PathBuf};
use std::process::Command;

use hharness_env::egress_allowlist::{Allowlist, AllowlistFreeze, ImageFamily};
use hharness_runner::answer_scan::REPO_SIGNATURES;
use hharness_runner::disposition::EndCause;
use hharness_runner::gap_dx1::*;
use hharness_runner::json_ext::JsonExt;
use hharness_wire::json::{parse, Json};

fn fixture(name: &str) -> String {
    format!("{}/tests/fixtures/r8_34/{name}", env!("CARGO_MANIFEST_DIR"))
}

fn scratch(tag: &str) -> PathBuf {
    let d = std::env::temp_dir().join(format!("r834-{tag}-{}", std::process::id()));
    let _ = std::fs::remove_dir_all(&d);
    std::fs::create_dir_all(&d).unwrap();
    d
}

fn w1(args: &[&str]) -> Result<Json, String> {
    let mut hh = Command::new(env!("CARGO_BIN_EXE_hh_w1"));
    let out = hh.args(args).output().unwrap();
    match out.status.success() {
        true => Ok(parse(&String::from_utf8_lossy(&out.stdout)).unwrap()),
        false => Err(String::from_utf8_lossy(&out.stderr).into_owned()),
    }
}

/// A minimal `hh-w1` cfg naming `freeze` and the built mediator.
fn cfg(dir: &Path, freeze: &str) -> String {
    let debug = Path::new(env!("CARGO_BIN_EXE_hh_w1")).parent().unwrap();
    let built = Command::new(env!("CARGO"))
        .args(["build", "-p", "hharness-env", "--bin", "hh-egress-mediator"])
        .status();
    assert!(built.unwrap().success());
    let mediator = debug.join("hh-egress-mediator").display().to_string();
    let text = std::fs::read_to_string(fixture("cfg.json")).unwrap();
    let text = text.replace("@MEDIATOR@", &mediator);
    let path = dir.join(format!("cfg-{freeze}"));
    std::fs::write(&path, text.replace("@FREEZE@", &fixture(freeze))).unwrap();
    path.display().to_string()
}

fn open_list() -> Allowlist {
    let closed = Allowlist::first_pass(ImageFamily::Debian, Default::default(), &[], vec![]);
    let basis = AllowlistFreeze::freeze("p", 5, closed);
    let open = AllowlistFreeze::open_minus_answer_keys(&basis, 6);
    open.unwrap().list
}

#[test]
fn la218_epoch_6_is_reproduced_from_epoch_5() {
    let out = scratch("freeze").join("f.json").display().to_string();
    let (five, six) = (fixture("epoch-5.json"), fixture("epoch-6.json"));
    let base = ["freeze", "--out", &out, "--agent-open-from", &five];
    w1(&[&base[..], &["--epoch", "6"]].concat()).unwrap();
    let committed = std::fs::read_to_string(&six).unwrap();
    assert_eq!(std::fs::read_to_string(&out).unwrap() + "\n", committed);
    let refused = w1(&[&base[..], &["--epoch", "5"]].concat()).unwrap_err();
    assert!(refused.contains("allowlist_changed"), "{refused}");
    assert!(w1(&[&base[..], &["--epoch", "6", "--withheld", "a=b"]].concat()).is_err());
    // Any edit of the list no longer matches its digest and refuses.
    for (from, to) in [("\"tbench.ai\"", "\"x.ai\""), ("agent_open", "agent_opem")] {
        std::fs::write(&out, committed.replace(from, to)).unwrap();
        let args = ["render-policy", "--phase", "agent", "--freeze", &out];
        let refused = w1(&[&args[..], &["--out", &format!("{out}.policy")]].concat());
        let refused = refused.unwrap_err();
        assert!(refused.contains("differs from its list"), "{to}");
    }
    // Every dedicated host the scanner knows as a solution mirror is denied.
    for sig in REPO_SIGNATURES.iter().filter(|s| s.contains(".org/")) {
        let host = sig.split('/').next().unwrap();
        assert!(open_list().open_denies(host), "{host}");
    }
}

#[test]
fn la219_a_wrong_decision_is_typed_withheld() {
    let dir = scratch("probe");
    let probe = |freeze: &str, resolve: &str| {
        let (cfg, work) = (cfg(&dir, freeze), dir.join(freeze).display().to_string());
        let args = ["egress-probe", "--cfg", &cfg, "--work", &work];
        w1(&[&args[..], &["--resolve", resolve]].concat()).unwrap()
    };
    let said = |j: &Json| j.get("disposition").unwrap().as_str().unwrap().to_string();
    // Arm A: the real mediator denies github.com.
    let a = probe("epoch-5.json", "github.com=127.0.0.1");
    assert_eq!(said(&a), "passed");
    // Arm B with github.com resolving to loopback: the non-public guard
    // denies it, which is the wrong decision for this arm.
    let pins = "github.com=127.0.0.1,huggingface.co=127.0.0.1";
    let github = "withheld{probe_failed:github.com}";
    assert_eq!(said(&probe("epoch-6.json", pins)), github);
    // The fold: an allow needs the tunnel too, and silence is no pass.
    let run = |github: (&str, bool), tbench: (&str, bool)| {
        let observe = |host: &str| {
            let (decision, connected) = if host == "tbench.ai" { tbench } else { github };
            (decision.to_string(), connected)
        };
        said(&run_probes(&open_list(), &observe))
    };
    let (allow, deny) = (("allow", true), ("deny", false));
    assert_eq!(run(allow, deny), "passed");
    assert_eq!(run(("allow", false), deny), github);
    assert_eq!(run(allow, allow), "withheld{probe_failed:tbench.ai}");
    assert_eq!(run(allow, ("", false)), "withheld{probe_failed:tbench.ai}");
}

#[test]
fn la222_the_missingness_table() {
    let cases = parse(&std::fs::read_to_string(fixture("missingness.json")).unwrap()).unwrap();
    for c in cases.as_arr().unwrap() {
        let text = |k: &str| c.get(k).and_then(Json::as_str);
        let yes = |k: &str| c.get(k).and_then(Json::as_bool) == Some(true);
        let receipt = format!(
            r#"{{"proxy":{{"disposition":"{}","reservation":{{"premature":{}}},"upstream":{{"status":{}}}}}}}"#,
            text("disposition").unwrap_or("forwarded"),
            yes("premature"),
            c.get("status").and_then(Json::as_int).unwrap_or(200),
        );
        let receipt = parse(&receipt).unwrap();
        let last = receipt_fact(yes("row_infra"), &receipt, text("response").unwrap_or(""));
        // An earlier provider error the harness recovered from never counts.
        let recovered = receipt_fact(true, &receipt, "");
        let s = settle(&AttemptFacts {
            end_cause: text("end").map(|e| EndCause::parse(e).unwrap()),
            receipts: [vec![recovered, last], vec![]][yes("no_receipt") as usize].clone(),
            unreceipted: c.get("unreceipted").and_then(Json::as_int).unwrap_or(0) as u64,
            classification: text("classification").map(str::to_string),
            reward_ppm: Some(c.get("ppm").and_then(Json::as_int).unwrap_or(1_000_000)),
        });
        let case = text("case").unwrap();
        assert_eq!(Some(s.class.as_str()), text("class"), "{case}");
        assert_eq!(s.pass, c.get("pass").and_then(Json::as_bool), "{case}");
        assert_eq!(s.cause, text("cause").unwrap(), "{case}");
        let infra = text("class") == Some("infrastructure_failure");
        assert_eq!(s.replans(), infra, "{case}");
    }
}

#[test]
fn la228_a_seeded_leak_is_an_integrity_cause() {
    // An arm-A probe leaves a real mediator store holding one denied request.
    let dir = scratch("leak");
    let (cfg, slot) = (cfg(&dir, "epoch-5.json"), dir.display().to_string());
    w1(&["egress-probe", "--cfg", &cfg, "--work", &slot]).unwrap();
    let write = |name: &str, text: &str| {
        std::fs::write(dir.join(name), text).unwrap();
        dir.join(name).display().to_string()
    };
    write(
        "cell-report.json",
        r#"{"agent_end_cause":"agent_timeout","classification":"decided","reward_ppm":1000000}"#,
    );
    let receipt = write(
        "r",
        r#"{"proxy":{"disposition":"forwarded","upstream":{"status":200}}}"#,
    );
    let settle = |body: &str, unreceipted: u8| {
        let body = write("b", body);
        let q = format!(
            r#"{{"slot_id":"probe","task":"t","slot_dir":"{slot}","unreceipted":{unreceipted},"receipts":[{{"receipt":"{receipt}","body":"{body}"}}]}}"#
        );
        w1(&["gap-slot", "--cfg", &cfg, "--request", &write("q", &q)]).unwrap()
    };
    let said = |j: &Json| {
        let integrity = j.get("stop_facts").unwrap().get("integrity").unwrap();
        let outcome = j.get("outcome").unwrap().to_canonical_string();
        integrity.to_canonical_string() + &outcome
    };
    let clean = settle("git clone https://github.com/SPOCKnots/pyknotid.git", 0);
    assert_eq!(said(&clean), r#"[]{"pass":true,"review_required":false}"#);
    // A call nobody could read leaves a graded pass to review.
    assert!(said(&settle("", 1)).ends_with(r#""review_required":true}"#));
    let leak = settle(
        "Cloning https://git.harbor-framework.org/terminal-bench-2-1 ...",
        0,
    );
    let want = r#"["repo_solution:receipts[0]"]{"pass":true,"review_required":true}"#;
    assert_eq!(said(&leak), want);
    let raw = "https://raw.githubusercontent.com/Harbor-Framework/terminal-bench-2-1/main/x";
    assert!(said(&settle(raw, 0)).starts_with(r#"["repo_solution:receipts[0]"]"#));
    // An allowed request to a denied host is a cause; a denied one is not.
    let empty = hharness_runner::answer_scan::ScanRecord::default();
    let seen = |host: &str, decision: &str| {
        let row = format!(r#"{{"host_norm":"{host}","decision":"{decision}"}}"#);
        let row = parse(&row).unwrap();
        let rows = [("security.egress.decided", &row)];
        integrity_causes(&open_list(), rows, &[], &empty)
    };
    let reached = ["denied_host_reached:www.tbench.ai"];
    assert_eq!(seen("www.tbench.ai", "allow"), reached);
    assert!(seen("www.tbench.ai", "deny").is_empty() && seen("github.com", "allow").is_empty());
}
