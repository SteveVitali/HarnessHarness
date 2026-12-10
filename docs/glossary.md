# Glossary

This page defines the terms, labels and identifiers used across the
HarnessHarness documentation and the results site. Use it when a word on
another page is unfamiliar: the concepts page links each term it defines
here, other pages link a term where it first needs explaining, and each
entry below has the same anchor as its entry on the site's glossary page.

## How to read this page

Entries are grouped by kind: concepts first, then the typed tokens that
stand in for missing numbers, units, interval kinds, methods, identifier
prefixes, evidence classes and labels. Each entry gives a short
definition, then a line of context. The definitions are plain on purpose;
the pages that link here explain the ideas at length, starting with
[concepts](concepts.md).

## Identifiers

The build records use short identifiers with a prefix and a number. The
prefix says what kind of record it is, and the identifier prefixes section
below lists each one. On reader pages an identifier appears only with its
plain meaning beside it, for example "the operator's publication gate
(GATE-G43)". You never need to know an identifier to use the project;
follow it only when you want the record behind a statement.

## Typed tokens

When a value is missing, the site and the records do not leave a blank or
fill in a guess. They print a typed token instead: a name, then the reason
in braces, such as `withheld{dataset_private}` or
`inconclusive{unresolved_cell}`. The name says what kind of absence it is
and the brace says why. Tokens are written verbatim in code style, and each
token family has an entry below. A few tokens have no brace, such as
`not_computed`, because their name is the whole reason.

## Where the definitions come from

Every entry is generated from one source file,
`scripts/glossary.json`, which also builds the site's glossary page, so
the two never disagree. To change a definition, edit that file and run:

```sh
python3 scripts/site/build.py --glossary-md
```

`python3 scripts/site/build.py --check` fails if the block below drifts
from the source, and the reader-docs check fails if any link to an entry
here does not resolve. Edit the text above the block by hand; never edit
inside it.

## Entries

<!-- glossary:begin -->
<!-- generated from scripts/glossary.json by python3 scripts/site/build.py --glossary-md; do not edit -->

### Concepts

<a id="g-harness"></a>
**harness** — Harness: the code around a model that gives it context, picks its actions, runs its tools, spends its budget and decides when to stop.

HarnessHarness makes the harness the variable: change one part of it and compare the runs.

<a id="g-hir-1"></a>
**HIR/1** — HIR/1: the Harness Intermediate Representation, a JSON document that describes a harness as nodes, edges and a root.

Its assembly section picks a variant for each slot. The fixture definition in clients/ts is a small worked example.

<a id="g-assembly"></a>
**assembly** — Assembly: the part of a harness definition that fills each slot with a variant and its parameters, and checks that the parts fit together.

Packaged variants live under plugins/ and run through the variant host.

<a id="g-slot-assembly"></a>
**slot (assembly)** — Slot (assembly): a named place in a harness definition, such as the context policy, that exactly one chosen variant fills.

Not the same as a slot in an experiment window.

<a id="g-slot-experiment"></a>
**slot (experiment)** — Slot (experiment): one planned execution in an experiment window: one task, one arm and one repetition.

A window record lists every slot. A slot that does not resolve is named with its reason and never filled in. Not the same as a slot in a harness definition.

<a id="g-variant"></a>
**variant** — Variant: one implementation that can fill a slot, named by its class, its variant id and a version selector.

Swapping one variant for another is the smallest change an experiment compares.

<a id="g-sealing"></a>
**sealing** — Sealing: resolving and validating a harness definition, then fixing its content identity so that later records can cite it.

A sealed definition can be lowered into a runtime plan; the same content always seals to the same identity.

<a id="g-content-identity"></a>
**content identity** — Content identity: an identifier computed from a record's canonical bytes. The same content always gets the same identity.

Results cite identities, so a reader can check that a result names exactly the definition and inputs it used.

<a id="g-run"></a>
**run** — Run: one durable execution of a harness, with its own manifest and its own ledger.

Run identifiers persist with the store.

<a id="g-session"></a>
**session** — Session: a client's connection to a run. It can open a new run, resume one or attach to read it.

Session identifiers belong to the service process that created them; run identifiers outlive it.

<a id="g-ledger"></a>
**ledger** — Ledger: a run's append-only, hash-chained event log. Only the writer holding the current lease can append to it.

Each event carries its sequence number, the previous event's hash, its own hash and the writer's lease generation. Events are durable before readers see them.

<a id="g-receipt"></a>
**receipt** — Receipt: an exported, checkable copy of a run's record. Verifying it shows the record is intact, not that the run did the right thing.

The first offline example card (EX-01) exports and verifies one.

<a id="g-replay"></a>
**replay** — Replay: re-driving a run's recorded behaviour under the replay contract, without calling the model again.

Replay is distinct from re-running external effects; the status page states the scope of the current replay evidence.

<a id="g-lab"></a>
**Lab** — Lab: the experiment side of HarnessHarness: experiment definitions, scheduling, results, analysis and benchmark records.

Lab results keep references to the runs that produced them.

<a id="g-cell"></a>
**cell** — Cell: one planned pairing of an arm with a task in an experiment. The word also names the isolated environment a window runs each slot in.

A cell's repetitions are its slots.

<a id="g-window"></a>
**window** — Window: one bounded execution period, authorized in advance, that runs the planned slots and records every one of them.

A window record lists each slot and its outcome, including the ones that did not resolve.

<a id="g-fold"></a>
**fold** — Fold: the deterministic computation that turns committed outcome records into a results packet.

Running a fold again over the same records gives the same packet.

<a id="g-packet"></a>
**packet** — Packet: the committed record a fold produces. It holds the estimates, their intervals and the pre-registered statements.

The results site renders packets; it never computes a result of its own.

<a id="g-quote"></a>
**quote** — Quote: the expected cost of a planned window, recorded before any spend.

A quote is checked against the spend envelope before the operator decides.

<a id="g-pre-registration"></a>
**pre-registration** — Pre-registration: the question, arms, tasks, metric, analysis and stopping rule, frozen and hashed before any outcome exists.

A pre-registered statement is quoted exactly as written.

<a id="g-publication-record"></a>
**publication record** — Publication record: the committed record that pins the exact set of inputs the public site may render for one phase.

A phase with no publication record is absent from the public site.

<a id="g-native-participant"></a>
**native participant** — Native participant: a harness that runs inside the HarnessHarness kernel, so every decision it makes lands in the ledger.

Compare a hosted participant, which HarnessHarness can only observe at its boundary.

<a id="g-hosted-participant"></a>
**hosted participant** — Hosted participant: an outside harness run in a cell, with its model calls mediated and its network limited to an allow list.

HarnessHarness records what crosses the cell's boundary, not the harness's internal decisions.

<a id="g-kernel"></a>
**kernel** — Kernel: the Rust runtime that executes runs, enforces permissions and budgets, and owns the ledger.

Clients reach it only through the hh-embed/1 boundary.

<a id="g-hh-embed-1"></a>
**hh-embed/1** — hh-embed/1: the typed protocol between clients and the kernel, offered in process, over standard input and output, and over loopback HTTP.

The hh command line is one client of it.

### Typed tokens

<a id="g-withheld"></a>
**withheld{…}** — Withheld: the value exists in a record but is not shown here. The brace names why, for example a private dataset.

A withheld value is recorded but deliberately not displayed; the brace carries the reason, such as `withheld{dataset_private}`.

<a id="g-unavailable"></a>
**unavailable{…}** — Unavailable: the record could not produce this value. The brace names the cause; the value is never filled in with a guess.

An unavailable value has no recorded source; the brace names the cause, such as `unavailable{h_side_verdicts_absent}`. The site never imputes it.

<a id="g-refused"></a>
**refused{…}** — Refused: the generator declined to compute this value because a stated precondition did not hold. The reason follows the token.

A refusal is a typed outcome: the computation's precondition failed, and the record says which one.

<a id="g-inconclusive"></a>
**inconclusive{…}** — Inconclusive: the recorded data cannot settle the question either way. The brace names the cell or condition.

An inconclusive outcome is reported with the same prominence as any other; the brace names what left it open.

<a id="g-not-computed"></a>
**not_computed** — Not computed: the record declares no route to this value, so the site shows none.

The packet carries no computation for this quantity; the site prints the token instead of a number.

<a id="g-not-yet-available"></a>
**not_yet_available** — Not yet available: the record or publication this value needs has not landed yet.

The value waits on a record or a publication gate; nothing is shown until it lands.

<a id="g-undefined"></a>
**undefined** — Undefined: the quantity has no value here by definition, for example a cost per solve when nothing was solved.

An undefined quantity is not missing data: its formula has no value on these inputs.

<a id="g-estimator-undefined"></a>
**estimator_undefined** — Estimator undefined: the declared estimator has no value on these inputs, so none is shown.

The pre-declared estimator cannot be evaluated on the recorded inputs; the site shows the token.

<a id="g-candidate"></a>
**candidate{…}** — Candidate cause: consistent with the recorded difference, not tested. The brace names the kind of evidence behind it.

The gap analysis orders candidate causes by evidence class, such as `candidate{mechanism_observed}`; only a diagnostic run can turn one into a diagnosed cause.

<a id="g-ruled-out"></a>
**ruled_out{…}** — Ruled out: the committed records exclude this cause. The brace names the level of the evidence.

A ruled-out cause, such as `ruled_out{record_level}`, is excluded by what the records show; it is kept on the page so the exclusion stays visible.

<a id="g-post-hoc"></a>
**post_hoc{…}** — Post hoc: a flag defined after the data were seen. It generates hypotheses and is never an effect estimate.

A post-hoc flag, such as `post_hoc{p4c_net_failure_flag}`, is outcome-correlated by construction; its counts describe, never test.

<a id="g-external-token"></a>
**external{hf_corrections}** — External corrections: the external reference mixes original and re-run trials under changed settings; the direction of the effect is unknown.

This token names a fact about the other source; its direction is unknown to HarnessHarness.

<a id="g-not-recorded"></a>
**not_recorded{…}** — Not recorded: no committed record carries this field. The brace names the field.

A not-recorded value, such as `not_recorded{p2_verifier_deadline}`, was never captured by the run; it is a typed absence, never a zero.

<a id="g-unmetered-token"></a>
**unmetered{pi,claude-code:tokens}** — Unmetered: the run did not meter this quantity for the named arms. It is never shown as zero.

The Pi and Claude Code arms' streaming responses carried no usage object, so their tokens stay a typed absence, never a zero count.

<a id="g-untested"></a>
**untested{…}** — Untested: a recorded difference between the two setups that no run has tested. The brace names it.

An untested factor, such as `untested{serving_route}`, is recorded as a difference only; nothing on the site estimates its effect.

<a id="g-unrecorded"></a>
**unrecorded{…}** — Unrecorded: no record captured this value. The brace names the gap, for example a field that predates its schema.

An unrecorded value was never captured; the brace says why, such as `unrecorded{pre_schema}`.

<a id="g-w4x-unmetered"></a>
**w4x_unmetered** — Unmetered: the provider did not meter this arm's model spend, so its cost is unknown. It is never shown as zero.

The arm's model spend was not metered per arm; the cost is a typed absence, never a zero amount.

<a id="g-pending"></a>
**pending{…}** — Pending: the act that produces this value is scheduled but not done. The brace names what it waits for.

A pending value waits on a named act or gate.

<a id="g-not-applicable"></a>
**not_applicable{…}** — Not applicable: the quantity does not apply to this result. The brace says why.

The quantity has no meaning for this result, for example a context-window label when no member sweeps one.

<a id="g-unmeasured"></a>
**unmeasured{…}** — Unmeasured: the run did not measure this quantity. The brace names what was missing.

The run carried no instrument for this quantity.

<a id="g-executed"></a>
**executed{…}** — Executed: the step ran and its record is committed. The brace cites the decision that authorized it.

An executed disposition marks a completed, recorded step; the brace cites its authorizing decision record.

<a id="g-admitted"></a>
**admitted{…}** — Admitted: the item passed its entry check and joined the set. The brace cites the check.

An admitted item met its recorded entry criterion.

<a id="g-selected"></a>
**selected{…}** — Selected: the item was picked from the same data it is shown with, so its estimate is exploratory.

A selection-labelled estimate is exploratory: the data that chose it also measured it.

<a id="g-declined"></a>
**declined{…}** — Declined: the operator chose not to run this step, and the record keeps that decision.

A declined step is an operator decision recorded in the build ledger.

<a id="g-unmet"></a>
**unmet{…}** — Unmet: a stated condition was not met. The brace names which one.

An unmet condition is shown as a typed outcome, never hidden.

<a id="g-discordant"></a>
**discordant{…}** — Discordant: two records of the same item disagree. The brace names the side.

A discordant item is reported with both records, never reconciled silently.

<a id="g-below-target"></a>
**below_target{…}** — Below target: the measured precision did not reach the declared target. The brace names the measure.

The quote stays below its declared precision target.

<a id="g-recorded-token"></a>
**recorded{…}** — Recorded: the outcome was captured with the qualifier in the brace, for example a missing reward file.

A recorded token keeps the record's own qualifier verbatim.

<a id="g-stop"></a>
**stop{…}** — Stop: the run stopped on the rule named in the brace, for example its budget.

A stop token names the stopping rule the window hit.

<a id="g-verifier-unavailable"></a>
**verifier_unavailable{…}** — Verifier unavailable: the task's checker did not return a verdict. The brace names why, for example a timeout.

No verdict was recorded, so the trial is not scored.

### Units

<a id="g-ppm"></a>
**ppm** — Parts per million: a rate stored as a whole number of these parts, never a fraction. Records store rates this way to keep integers exact.

Rates and probabilities are stored as integer parts per million; the site converts them to percent at display time.

<a id="g-micro-usd"></a>
**µ$** — Micro-dollars: one millionth of a US dollar. Records store spend this way to keep integers exact.

Spend is stored as integer micro-dollars and converted to dollars at display time.

### Interval kinds

<a id="g-fm-interval"></a>
**finite-manifest (fm) interval** — An interval for the success rate on this fixed task list only. It describes no task outside the list.

The finite-manifest interval is conditional on the listed tasks.

<a id="g-credible-interval"></a>
**credible interval** — A Bayesian interval: given the model and the data, the true value lies inside it with the stated probability.

A credible interval comes from a posterior distribution; its level is read from the record, never assumed.

<a id="g-task-bootstrap-interval"></a>
**task-bootstrap interval** — An interval from resampling tasks with replacement. It shows how much the estimate moves with the task mix.

The task bootstrap resamples whole tasks, so per-task correlation is kept.

<a id="g-all-planned-bound"></a>
**all-planned bound** — A bound that fills every unrecorded trial with the lowest and the highest possible outcome, so it holds whatever those trials would have shown.

The all-planned bound is not an interval estimate; when nothing is unrecorded it collapses to the point.

### Methods

<a id="g-holm"></a>
**Holm** — Holm's step-down correction for several comparisons in one family. It keeps the chance of any false call at or below α.

Holm's procedure adjusts each p-value in a family so the family-wise error rate stays at α.

<a id="g-family"></a>
**family** — A family is the set of comparisons that share one error budget α under one correction.

Comparisons in one family are corrected together.

<a id="g-alpha"></a>
**α** — α is a family's error budget: the highest accepted chance of calling any comparison separated by luck.

The pre-registered α, here .05, bounds the family-wise error rate. <!-- cl:NR-15 -->

<a id="g-pass-hat-k"></a>
**pass^k** — pass^k: the share of tasks solved on all k attempts.

pass^k rewards consistency across repeated attempts.

<a id="g-pass-at-k"></a>
**pass@k** — pass@k: the share of tasks solved on at least one of k attempts.

pass@k rewards any success across repeated attempts.

<a id="g-finite-manifest"></a>
**finite-manifest** — Finite-manifest: results describe exactly the listed tasks, never a larger task set.

Every rate is conditional on the frozen task list.

<a id="g-first-pass"></a>
**first pass** — First pass: a small capability demonstration with too few tasks for the declared precision target. Read it as a scale check.

A first pass runs the full pipeline on a small task set; it is below the declared precision target and is never leaderboard-comparable.

<a id="g-pipeline-demonstration"></a>
**pipeline demonstration** — Pipeline demonstration: the run shows the pipeline works end to end. Its confirmatory test was stated in advance to have near-zero power.

A pipeline demonstration exercises every stage; its confirmatory test was pre-stated as near-zero power.

<a id="g-ofat"></a>
**one-factor-at-a-time** — One-factor-at-a-time: each setting is changed alone from the baseline, so effects hold near that baseline and interactions are not estimated.

Each level varies one factor from the baseline configuration.

<a id="g-post-hoc-completion"></a>
**post-hoc completion** — Post-hoc completion: unresolved trials were re-executed after the first fold was recorded. The earlier fold stays as history.

A post-hoc completion fold is labelled as such and never rewrites the executed fold it amends.

### Identifier prefixes

<a id="g-id-gate"></a>
**GATE-** — GATE-: an operator review point in the build; its number orders the gates.

Gate readouts record the operator's decision verbatim.

<a id="g-id-human"></a>
**HUMAN-** — HUMAN-: a step only a person can do, such as a sign-off.

Human steps are never done by an agent on the operator's behalf.

<a id="g-id-adr"></a>
**ADR-** — ADR-: an architecture decision record.

ADRs record a decision, its context and its consequences.

<a id="g-id-req"></a>
**REQ-** — REQ-: a numbered requirement in a specification.

Requirement ids are stamped on the work that meets them.

<a id="g-id-df"></a>
**DF-** — DF-: a deferral row: owed work, with its reason and how to check it later.

Deferral rows live in the build's deferrals register.

<a id="g-id-bl"></a>
**BL-** — BL-: a backlog row.

Backlog rows normalize owed work across rounds.

<a id="g-id-qx"></a>
**Q-X** — Q-X: a numbered operator question from the experiments program, with its recorded answer.

Operator answers are quoted verbatim in the gate records.

<a id="g-id-ql"></a>
**Q-L** — Q-L: a numbered operator question from the launch program, with its recorded answer.

Operator answers are quoted verbatim in the gate records.

<a id="g-id-ol"></a>
**OL-** — OL-: an outline row of a design brief, used to trace each part of the brief to the requirements that cover it.

Outline rows appear in specification coverage tables.

<a id="g-id-cc"></a>
**CC** — CC: a cross-cutting constraint of the canonical specification that every change must keep, such as one home for each kind of record.

The constraints are numbered CC1 to CC10.

<a id="g-id-k"></a>
**K-n** — K-n: a numbered kernel invariant of the canonical specification, such as keeping kernel rules out of the command line.

Cited by number, for example K-2.

<a id="g-id-tiers"></a>
**C0–C5** — C0 to C5: the specification's contract maturity tiers. They are not release versions or readiness ratings.

Cargo features named tier-c1 and tier-c4 gate some tiers.

### Evidence classes

<a id="g-internal-record"></a>
**internal record; not outside-verified** — Internal record: produced and checked inside this project. No outside party has checked it yet.

Every result on the site carries this class until a graduation record says otherwise.

<a id="g-fixture"></a>
**fixture** — Fixture: hand-made test data used to exercise the site. It is not a recorded run.

Fixture content is internal only and never appears in the public profile.

<a id="g-live-executed"></a>
**live-executed** — Live-executed: the check ran against the real external service, and its evidence record is committed.

The class needs a committed live-evidence record (ADR-0363).

<a id="g-external-reference"></a>
**external reference** — External reference: a figure from another source with a different serving setup. It is context, never an HH measurement.

External figures carry a fixed label and come only from a committed external-reference record.

<a id="g-engineered"></a>
**engineered** — Engineered: the code exists and its own tests pass. Nothing has exercised it end to end yet.

The first rung of the evidence ladder.

<a id="g-fixture-verified"></a>
**fixture-verified** — Fixture-verified: exercised end to end against fixtures, never against a live service.

The default ceiling for a capability claim's evidence class.

<a id="g-staging-verified"></a>
**staging-verified** — Staging-verified: exercised against a staging deployment of the real service.

Not claimable until its recorded legs earn it.

<a id="g-public"></a>
**public** — Public: available to outside users, as shown by a recorded check of the public surface.

The top rung of the ladder.

<a id="g-human-completed"></a>
**human-completed** — Human-completed: a step that only a person could do, and a person did.

An agent never records this class on a person's behalf.

<a id="g-foreign-run-verified"></a>
**foreign-run-verified** — Foreign-run-verified: another toolchain's recorded replay of the committed cross-implementation bundle.

A distinct class, never counted as fixture-verified or live-executed.

<a id="g-skipped"></a>
**skipped(…)** — Skipped: the check did not run. The parentheses name why, and a skip is never counted as a pass.

For example skipped(chrome_absent) on a machine without a browser.

<a id="g-environment-pending"></a>
**environment-pending** — Environment-pending: the check needs an environment that is not available yet, so it has not run.

Recorded instead of a pass, and replaced by a real outcome when the environment exists.

### Labels

<a id="g-state-available"></a>
**Available** — Available: you can run or inspect this now, with the scoped evidence the card cites.

A readiness card state.

<a id="g-state-not-yet-available"></a>
**Not yet available** — Not yet available: the surface does not exist or its evidence has not landed. The card names the reason.

A readiness card state.

<a id="g-state-restricted"></a>
**Restricted** — Restricted: reachable only under the access or authorization conditions the card states.

A readiness card state.

<a id="g-state-unsupported"></a>
**Unsupported** — Unsupported: refused or absent by design, with a typed reason.

A readiness card state.

<!-- glossary:end -->
