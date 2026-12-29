//! GAP-DX1 machinery (R8.34; launch spec §2.4): the two-arm reachability
//! probes (REQ-LA-219), the §6.8 missingness map (REQ-LA-222) and the
//! arm-B integrity facts (REQ-LA-228). Pure folds: `hh-w1` supplies the
//! observations, `scripts/gce-backend/gap-dx1-driver.py` schedules on them.
//!
//! The `withheld{probe_failed:<host>}` and `withheld{integrity}` spellings
//! are the launch spec's window dispositions (ADR-0498). They do not extend
//! the closed experiments set in [`crate::disposition::WithheldReason`].

use std::collections::BTreeSet;

use hharness_env::egress_allowlist::Allowlist;
use hharness_ontology::control::OutcomeClass;
use hharness_wire::json::Json;

use crate::answer_scan::ScanRecord;
use crate::disposition::{EndCause, InfraCause};
use crate::json_ext::JsonExt;

// ── reachability probes (REQ-LA-219) ────────────────────────────────────

/// The frozen probe plan `(host, allowed)` (launch spec §2.4.1) of an arm:
/// B is the arm whose freeze opens the agent phase.
pub fn probe_plan(list: &Allowlist) -> &'static [(&'static str, bool)] {
    match list.agent_open {
        None => &[("github.com", false)],
        Some(_) => &[
            ("github.com", true),
            ("huggingface.co", true),
            ("tbench.ai", false),
        ],
    }
}

/// Fold one arm's probes, stopping at the first mismatch. `observe` gives a
/// host's recorded mediator decision (`""` without a row) and whether the
/// CONNECT answered 200. An expected allow needs both the recorded allow and
/// the tunnel; an expected deny needs the recorded deny and no tunnel.
pub fn run_probes(list: &Allowlist, observe: &dyn Fn(&str) -> (String, bool)) -> Json {
    let mut rows = Vec::new();
    let mut disposition = "passed".to_string();
    for (host, allow) in probe_plan(list) {
        let want = if *allow { "allow" } else { "deny" };
        let (decision, connected) = observe(host);
        let ok = decision == want && connected == *allow;
        rows.push(Json::obj([
            ("host", Json::str(*host)),
            ("expected", Json::str(want)),
            ("decision", Json::str(decision)),
            ("connected", Json::Bool(connected)),
        ]));
        if !ok {
            disposition = format!("withheld{{probe_failed:{host}}}");
            break;
        }
    }
    Json::obj([
        ("schema", Json::str("hh-gap-dx-probe/1")),
        ("rows", Json::Arr(rows)),
        ("disposition", Json::str(disposition)),
    ])
}

// ── the §6.8 missingness map (REQ-LA-222) ───────────────────────────────

/// One slot-bound proxy receipt, reduced to the members §6.8 reads.
#[derive(Debug, Clone, Default, PartialEq)]
pub struct ReceiptFact {
    /// The terminal row's typed `infra` member, or an error status the
    /// provider returned (429, 5xx).
    pub infra: bool,
    /// The slot budget refused the call; `Some(true)` when premature.
    pub budget_refused: Option<bool>,
    /// The provider refused the prompt as longer than the context window.
    pub context_exhausted: bool,
    /// The proxy had halted the whole run before this call.
    pub proxy_stopped: bool,
}

/// Reduce one receipt. `row_infra` is the terminal row's typed member and
/// `response` the provider's response body; the body is read only under an
/// error status.
pub fn receipt_fact(row_infra: bool, receipt: &Json, response: &str) -> ReceiptFact {
    let proxy = receipt.get("proxy");
    let part = |a: &str, b: &str| proxy.and_then(|p| p.get(a)).and_then(|m| m.get(b));
    let status = part("upstream", "status").and_then(Json::as_int);
    let text = response.to_lowercase();
    let too_long = ["context length", "context window", "maximum context"];
    let disposition = proxy.and_then(|p| p.get("disposition"));
    let disposition = disposition.and_then(Json::as_str);
    ReceiptFact {
        infra: row_infra || status.is_some_and(|s| s == 429 || s >= 500),
        budget_refused: (disposition == Some("refused_budget"))
            .then(|| part("reservation", "premature").and_then(Json::as_bool) == Some(true)),
        context_exhausted: status.is_some_and(|s| (400..429).contains(&s))
            && too_long.iter().any(|t| text.contains(t)),
        proxy_stopped: disposition == Some("refused_phase_stopped"),
    }
}

/// The facts of one ended attempt.
#[derive(Debug, Clone, PartialEq)]
pub struct AttemptFacts {
    /// The recorded agent end cause; `None` without a readable cell report
    /// (the sandbox or the runner died, or the driver fenced the slot).
    pub end_cause: Option<EndCause>,
    /// The receipts in call order.
    pub receipts: Vec<ReceiptFact>,
    /// Calls of this slot that were requested and never receipted.
    pub unreceipted: u64,
    /// The verifier's classification (`decided` or `verifier_unavailable:…`).
    pub classification: Option<String>,
    /// The decided reward.
    pub reward_ppm: Option<i64>,
}

/// A settled attempt.
#[derive(Debug, Clone, PartialEq)]
pub struct Settlement {
    /// The engine outcome class.
    pub class: OutcomeClass,
    /// The recorded cause.
    pub cause: String,
    /// The graded result: `None` when the attempt does not resolve the slot.
    pub pass: Option<bool>,
}

impl Settlement {
    /// Only `infrastructure_failure` takes a new attempt.
    pub fn replans(&self) -> bool {
        self.class == OutcomeClass::InfrastructureFailure
    }
}

/// `settle(facts)` — experiments-spec §6.8 as written. It differs from
/// [`crate::facts::map_slot_facts`] (§3.3), which scores a valid reward under
/// any end cause: here a non-zero agent exit is infrastructure even when the
/// verifier produced a reward (ADR-0498).
///
/// The class is computed first, in ADR-0498 decision 6's order. The verdict
/// step then follows ADR-0515 decision 3: (a) `decided` with a reward keeps
/// the class, graded; (b) any other classification on a `budget_exhausted`
/// slot keeps `budget_exhausted`, ungraded (`pass: None`, the classification
/// as the cause), so the fold counts it unresolved and no grade is invented;
/// (c) any other classification on a `scored` slot is `OracleFailure`.
pub fn settle(f: &AttemptFacts) -> Settlement {
    let infra = |c: InfraCause| Settlement {
        class: OutcomeClass::InfrastructureFailure,
        cause: c.as_str(),
        pass: None,
    };
    let Some(end) = f.end_cause else {
        return infra(InfraCause::RunnerCrash);
    };
    let Some(last) = f.receipts.last() else {
        return infra(InfraCause::UnreceiptedCall);
    };
    if last.proxy_stopped {
        return infra(InfraCause::Named("proxy_stopped".to_string()));
    }
    if last.budget_refused == Some(true) {
        return infra(InfraCause::BudgetReservation);
    }
    let exhausted = last.budget_refused.is_some()
        || last.context_exhausted
        || matches!(end, EndCause::AgentTimeout | EndCause::BudgetRefused);
    let class = if exhausted {
        OutcomeClass::BudgetExhausted
    } else if f.unreceipted > 0 {
        return infra(InfraCause::UnreceiptedCall);
    } else if last.infra {
        return infra(InfraCause::ModelRoute("provider_failed".to_string()));
    } else if end != EndCause::Exited(0) {
        return infra(InfraCause::Named(format!(
            "agent_{}",
            end.as_str().replace('{', ":").replace('}', "")
        )));
    } else {
        OutcomeClass::Scored
    };
    match (f.classification.as_deref(), f.reward_ppm) {
        (Some("decided"), Some(ppm)) => Settlement {
            class,
            cause: if last.context_exhausted {
                "context_exhausted".to_string()
            } else {
                end.as_str()
            },
            pass: Some(ppm >= 1_000_000),
        },
        (c, _) => Settlement {
            // (b) a timed-out or budget-spent slot keeps its class; (c) only
            // a `scored` slot without a verdict is the verifier's failure.
            class: match class {
                OutcomeClass::BudgetExhausted => OutcomeClass::BudgetExhausted,
                _ => OutcomeClass::OracleFailure,
            },
            cause: c.unwrap_or("verifier_unavailable:no_verdict").to_string(),
            pass: None,
        },
    }
}

// ── arm-B integrity (REQ-LA-228) ────────────────────────────────────────

/// The solution repository under any host: `answer-scan/1`'s URL signatures
/// miss GitHub's raw and API hosts, which arm B reaches.
const SOLUTION_REPO: &str = "harbor-framework/terminal-bench-2-1";

/// The integrity causes of one attempt: a denied host the mediator let
/// through, or the solution repository named in a received body. A denied
/// request is the control working and is no cause.
pub fn integrity_causes<'a>(
    list: &Allowlist,
    events: impl IntoIterator<Item = (&'a str, &'a Json)>,
    bodies: &[String],
    scan: &ScanRecord,
) -> Vec<String> {
    let mut out = Vec::new();
    for (i, body) in bodies.iter().enumerate() {
        if body.to_lowercase().contains(SOLUTION_REPO) {
            out.push(format!("repo_solution:receipts[{i}]"));
        }
    }
    for (class, payload) in events {
        let host = payload.get("host_norm").and_then(Json::as_str);
        let decision = payload.get("decision").and_then(Json::as_str);
        if class == "security.egress.decided" && decision == Some("allow") {
            out.extend(
                host.filter(|h| list.open_denies(h))
                    .map(|h| format!("denied_host_reached:{h}")),
            );
        }
    }
    let solution = scan.hits.iter().filter(|h| h.signal == "repo_solution");
    out.extend(solution.map(|h| format!("repo_solution:{}", h.source)));
    out.sort();
    out.dedup();
    out
}

/// The distinct hosts one attempt's agent layer `layer` allowed and denied;
/// verify-phase rows carry another layer's id and do not count.
pub fn agent_egress<'a>(
    events: impl IntoIterator<Item = (&'a str, &'a Json)>,
    layer: &str,
) -> Json {
    let (mut allowed, mut denied) = (BTreeSet::new(), BTreeSet::new());
    for (class, payload) in events {
        let text = |k: &str| payload.get(k).and_then(Json::as_str);
        if class != "security.egress.decided" || text("policy_version_id") != Some(layer) {
            continue;
        }
        match (text("decision"), text("host_norm")) {
            (Some("allow"), Some(h)) => allowed.insert(h),
            (Some("deny"), Some(h)) => denied.insert(h),
            _ => false,
        };
    }
    let hosts = |s: BTreeSet<&str>| Json::Arr(s.into_iter().map(Json::str).collect());
    Json::obj([("allowed", hosts(allowed)), ("denied", hosts(denied))])
}
