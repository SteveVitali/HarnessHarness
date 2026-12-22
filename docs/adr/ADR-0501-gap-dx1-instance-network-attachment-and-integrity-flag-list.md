# ADR-0501: The window VM attaches to the declared network; the GAP-DX1 integrity flag list names no outcome (R8.36)

- **Status:** Accepted for the build (R8.36's deviations found before provisioning and its owned step-13 decision; HUMAN-H27 reads both).
- **Date:** 2026-12-21
- **Ticket:** R8.36 (manifest 392, the GAP-DX1 window)
- **Requirement ids:** REQ-LH-043; REQ-XB-203 (IAP-only ingress), REQ-XD-070 (the answer scan), REQ-LA-228 (integrity). Cited: ADR-0431 (the recipe), ADR-0498 (the in-window scan), ADR-0500 decision 5.
- **Spec:** `docs/program/experiments/experiments-spec.md` §3.9 to §3.11 (lifecycle and posture), §6.9 (answer scan); `docs/program/launch/launch-spec.md` §2.4.1.
- **Rung (ADR-0024 obligation):** an explicit non-contract note. A compute-recipe fix (`scripts/gce-backend.sh`, `receipt_lib.py describe`), a staging script and an offline experiment-record emitter subcommand in `hharness-runner`. No `hh-embed/1`, kernel, schema-generator or event-class change.

## Context

1. **The network.** `gce-backend.sh provision` creates the `hh-net` network and its one IAP rule (`tcp:22` from `35.235.240.0/20`), but its `instances create` named no network, so `gcloud` attached the instance to the project's `default` network. Every earlier window project had one: each teardown inventory from W1 to the P4-C completion lists `default-allow-icmp`, `default-allow-internal`, `default-allow-rdp` and `default-allow-ssh` beside `hh-iap-ssh`, and `default-allow-ssh` admits `0.0.0.0/0`. `verify` read only the rules filtered to `hh-net`, so it passed. A read-only check of `hh-dx1-5e7a09` before provisioning (2026-12-21) found `constraints/compute.skipDefaultNetworkCreation` enforced: enabling the Compute API there creates no `default` network, so the unchanged recipe's create call would have refused after the network and firewall rule existed.
2. **The flag list.** Contract 392 step 13 asks for `answer-scan/1` over every scored trial in both arms plus the driver's `review_required` list, as the flag list HUMAN-H27 reviews, and forbids reading or reporting any graded outcome. The existing scan reports (`fp_results::scan_report`) carry each record's `pass`, which would put outcomes in a committed record before HUMAN-H27, and no GAP-DX1 scan over a harvest existed.

## Decision

1. `instances create` names `--network hh-net` (the declared network). `receipt_lib.py describe` reports the attached networks, and `verify` refuses `Unsupported{backend.network:…}` unless the instance's only network is `hh-net`. Two `check-gce-backend.sh` legs fail without each half. The declaration, quote and authorization are unchanged.
2. `gap_dx1 scan <repo> <run-root> <out>` scans the final, non-infrastructure attempt of every slot (both arms) with its task's solution and test fingerprints, its receipts' downstream bodies, the mediator's decisions, the seal and the transcript. A bundle with neither receipts nor seal is listed `unscanned`, never clean; an infrastructure attempt is never scanned. The output, `hh-gap-dx-integrity-flags/1`, lists the flagged slots as the union of scan hits, in-window integrity causes and the window's `review_required`, with the signals only. It carries no `pass` member, so it cannot be summarized as rates. R8.37 joins it with the outcomes to build the fold's scan input after HUMAN-H27.

## Consequences

- The GAP-DX1 VM's only ingress is the IAP rule, as declared. Earlier windows' VMs were reachable on `tcp:22` from any address (key-only SSH); this record discloses that and changes none of their receipts.
- A recipe change between the provision receipt of an earlier window and this one: receipts pin the recipe by sha256, so the change is visible in every receipt this window writes.
- The flag list may name slots that failed (a flag is reviewed whatever the grade), which costs HUMAN-H27 some extra reading and keeps outcomes sealed.

## Alternatives considered

- **Stop before provisioning and ask.** The fix is two lines, does not change any record, spend or posture value, and makes the recipe do what the declaration already says; stopping would only defer the same fix.
- **Create a `default` network, or delete `default-allow-ssh` after provisioning.** Both mutate the project outside the contract's listed production mutations and keep the wrong attachment.
- **Reuse `fp_results::scan_report`.** It writes `pass` per record and a flagged-pass list, both outcomes.

## Revisit trigger

Reopen this ADR if a window project needs more than one network, if `verify` must accept a shared VPC, or if HUMAN-H27 asks for the flag list in another shape.
