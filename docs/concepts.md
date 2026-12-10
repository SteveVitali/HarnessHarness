# Concepts

This page is for newcomers deciding whether HarnessHarness fits their
problem, and for integrators who want the vocabulary before they read the
interface reference. It explains the handful of ideas the rest of the
documentation assumes: what a harness is, how one is written down and run,
what the record of a run proves, and how experiments compare runs. It
carries no measured results; the results site and the results index do.

## The harness, and why make it a variable

A model on its own only maps text to text. A
[**harness**](glossary.md#g-harness) is the code around a model that gives
it context, picks its actions, runs its tools, spends its budget and decides
when to stop. Two agents built on the same model can behave very
differently because their harnesses differ.

HarnessHarness treats the harness as the thing under study. You describe a
harness as data, change one part of it, run both versions on the same tasks
and compare what happened. "Swap one part" is meant literally: a harness is
assembled from named parts, and an experiment changes exactly the part it
names while keeping the rest fixed. Everything else on this page exists to
make that comparison checkable after the fact.

```mermaid
flowchart LR
    %% budget: 8
    accTitle: The HarnessHarness mental model
    accDescr: A harness definition in HIR/1 is assembled from slots and variants and sealed with a content identity. The kernel runs it and writes a hash-chained ledger, which can be exported as a receipt. The Lab compares runs and folds their outcomes into a results packet.
    DEF[Harness definition in HIR/1] --> SEAL[Assembled and sealed definition]
    SEAL --> KERNEL[Kernel runs it]
    KERNEL --> LEDGER[Hash-chained run ledger]
    LEDGER --> RECEIPT[Exported receipt]
    LAB[Lab experiment] --> KERNEL
    LEDGER --> PACKET[Results packet]
    LAB --> PACKET
```

Text description: a harness definition written in HIR/1 is assembled from
slots and variants, then sealed, which gives it a content identity. The
kernel runs the sealed definition and writes every decision to a
hash-chained run ledger. A run's ledger can be exported as a receipt that
anyone can verify. A Lab experiment asks the kernel for many runs and folds
their recorded outcomes into a results packet.

## A harness as a document (HIR/1)

A harness definition is a JSON document in
[**HIR/1**](glossary.md#g-hir-1), the Harness Intermediate Representation:
it describes a harness as nodes, edges and a root. Nodes are typed entities
such as the agent process, its budget, its permissions and its rules. Edges
relate them. The root names the entry point.

The checked-in [fixture definition](../clients/ts/fixture-definition.json)
is the smallest complete example and the one the quickstart runs. It has
four nodes, of kinds `AgentProcess`, `Budget`, `HarnessRule` and
`Permission`; no edges; and the root `test:agent`. Its `assembly` section
fills two slots: `context_policy` with the variant `hh/full_window` and
`control_strategy` with `hh/round_robin`. Reading those two lines tells you
how this harness builds its context and how it chooses its next action.

Because the definition is data, it can be checked, compared and stored
like any other record. Once two definitions are sealed (see below),
`hh definition diff` shows what changed between them.

## Assembly: slots and variants

[**Assembly**](glossary.md#g-assembly) is the part of a harness definition
that fills each slot with a variant and its parameters, and checks that the
parts fit together.

A [**slot (assembly)**](glossary.md#g-slot-assembly) is a named place in the
definition, such as the context policy, that exactly one chosen variant
fills. A [**variant**](glossary.md#g-variant) is one implementation that
can fill a slot. It is named by three fields: its `class_id` (which kind of
slot it fits), its `variant_id` (which implementation) and a
`version_selector` (which release of it, such as `latest`). A variant may
also take parameters, given beside it in the slot.

The local-model example in the [README](../README.md#connect-a-local-model)
shows assembly at work. It runs the same fixture definition with one
override that adds a `model_port` slot, filled by the `hh/gateway_http`
variant with parameters naming your server's dialect, endpoint and model.
Nothing else in the definition changes, which is exactly the kind of
single-part change an experiment makes.

Some variants ship as packaged plugins under [plugins/](../plugins/), such
as an eviction-based compaction strategy and a memory store. They run
through the variant host and its helper process, behind their own plugin
interface.

## Sealing and content identity

Before a definition runs, it is resolved, validated and sealed.
[**Sealing**](glossary.md#g-sealing) resolves every reference, validates
the composition, then fixes the definition's content identity so that later
records can cite it. A sealed definition can then be lowered into a
runtime plan that the kernel interprets.

A [**content identity**](glossary.md#g-content-identity) is an identifier
computed from a record's canonical bytes. The same content always gets the
same identity, and any change to the content gives a different one.
`hh definition identity` reports the identity of a sealed definition.

This is why results cite identities rather than names. A name like "the
round-robin harness" can drift as the code changes. An identity pins the
exact definition, so a reader can check that a result names precisely the
definition and inputs it used.

## Runs and sessions

A [**run**](glossary.md#g-run) is one durable execution of a harness, with
its own manifest and its own ledger. Its identifier persists with the store,
so you can inspect it again tomorrow.

A [**session**](glossary.md#g-session) is a client's connection to a run.
A session can open a new run, resume one or attach to read it; a read-only
attachment takes no writer lease. Session identifiers belong to the service
process that created them.

The quickstart shows the difference. Its requests use the session handle
`sess-1`, which only means "the first session in this fresh kernel
process". The `open_session` response also returns a `run_id`, and that is
the identifier to keep: `hh run status`, `hh run events` and
`hh run inspect` all take the run ID, as
[getting started](getting-started.md#2-inspect-the-recorded-run) shows.

Clients reach runs through
[**hh-embed/1**](glossary.md#g-hh-embed-1), the typed protocol between
clients and the kernel. It is offered in process, over standard input and
output, and over loopback HTTP. The [**kernel**](glossary.md#g-kernel) is
the Rust runtime that executes runs, enforces permissions and budgets, and
owns the ledger. The `hh` command line is one client: it turns commands
into protocol requests and renders the answers, while the rules live in
the kernel.

## The ledger and receipts

Everything a run decides, does and observes is written to its
[**ledger**](glossary.md#g-ledger): an append-only, hash-chained event log
that only the writer holding the current lease can append to.

Each event records four fields that make the chain checkable:

- `seq`, its position in the run;
- `prev_hash`, the hash of the event before it;
- `hash`, its own hash, which the next event will name;
- `lease_generation`, the generation of the writer lease it was written
  under.

Because each event names the hash of the one before it, changing or
removing any earlier event breaks every link after it. The lease adds a
second protection. A run has one writer at a time, and taking over a run
starts a new lease generation. A writer still holding an older generation
cannot append any more: its write is refused rather than interleaved.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/ledger-chain-dark.svg">
  <img src="assets/ledger-chain-light.svg" alt="Three ledger events, each with seq, prev_hash, hash and lease_generation. Each prev_hash equals the hash of the event before it. The third event is written under a newer lease generation, and a stale writer's attempt to append a fourth event under the old generation is refused.">
</picture>

The figure shows three events. The earlier events were written under the
run's original lease generation. The first event's `prev_hash` is the
genesis value, and each later `prev_hash` equals the previous event's
`hash`. The last event was written under a newer generation, after a new
writer took over the run. A stale writer that still holds the original
generation then tries to append another event, and the ledger refuses the
append because its generation is older than the current one.

Writes are also durable before they are visible: a batch of events is
written and synchronized to storage before any reader can see it. Run
views, results rows and reports are projections built from this durable
record; they never become a second source of truth.

A [**receipt**](glossary.md#g-receipt) is an exported, checkable copy of a
run's record. `hh run export` writes one, and the first offline example
card exports and verifies one as part of its checks. Verifying a receipt
shows that the record is intact and self-consistent. It does not show that
the run did the right thing: a perfectly recorded run can still have
failed its task.

## One run, step by step

The sequence below follows one turn of the offline quickstart. Every label
is an event class that the run writes to its ledger, shown in the order a
recorded run emits them; a real run also records other classes in between.

```mermaid
sequenceDiagram
    accTitle: One run, step by step
    accDescr: The command-line client submits work to the hh-kernel boundary. The kernel takes the writer lease and declares the environment. The control driver assembles context and decides, the gateway calls the model and returns a proposed tool call, the monitor decides the permission, the executor commits and observes the effect, completion is verified, and the turn and run finish, each step recorded as a ledger event.
    participant U as hh
    participant K as hh-kernel (boundary)
    participant CD as control driver
    participant GW as gateway
    participant MON as monitor
    participant EX as executor
    participant L as ledger
    U->>K: submit
    K->>L: lifecycle.lease.acquired
    K->>L: action.environment.declared
    CD->>L: context.assembled
    CD->>L: control.decision
    CD->>GW: model.call.requested
    GW-->>CD: action.tool.proposed
    GW-->>CD: model.call.completed
    CD->>MON: action.effect.intended
    MON-->>CD: security.permission.decided
    MON->>EX: action.effect.authorized
    EX->>L: action.effect.prepared
    EX->>L: action.effect.committed
    EX-->>CD: action.effect.observed
    CD->>L: verification.completion.proposed
    CD->>L: verification.completion.decided
    CD->>L: lifecycle.turn.finished
    K->>L: lifecycle.run.finished
    K-->>U: run status
```

Text description, step by step:

1. The command-line client submits work across the `hh-kernel` boundary.
2. The kernel acquires the writer lease (`lifecycle.lease.acquired`) and
   declares the environment (`action.environment.declared`).
3. The control driver assembles the context (`context.assembled`) and
   records its decision (`control.decision`).
4. It asks the gateway for a model call (`model.call.requested`); the
   gateway returns a proposed tool call (`action.tool.proposed`) and the
   completed call (`model.call.completed`).
5. The intended effect (`action.effect.intended`) goes to the permission
   monitor, which decides it (`security.permission.decided`) and
   authorizes it (`action.effect.authorized`).
6. The executor prepares, commits and observes the effect
   (`action.effect.prepared`, `action.effect.committed`,
   `action.effect.observed`).
7. Completion is proposed and decided
   (`verification.completion.proposed`, `verification.completion.decided`),
   the turn finishes (`lifecycle.turn.finished`) and the run finishes
   (`lifecycle.run.finished`).
8. The client reads the run's status back.

The control driver never acts on its own authority. The monitor decides
what is permitted and the executor carries out only admitted effects, and
each of those steps leaves an event that a reader can inspect afterwards.
[Inspect a run](inspect-a-run.md) shows how to read them.

## Replay

[**Replay**](glossary.md#g-replay) re-drives a run's recorded behaviour
under the replay contract, without calling the model again. It answers
"does the recorded run still play out the same way?", not "would the model
answer the same way today?". Replay is also distinct from re-executing
external effects. The status page states the scope of the current replay
evidence and the client limits in
[replay and client compatibility](status.md#replay-and-client-compatibility).

## The Lab: experiments, cells and slots

The [**Lab**](glossary.md#g-lab) is the experiment side of HarnessHarness:
experiment definitions, scheduling, results, analysis and benchmark
records. An experiment states a question, its arms (the harness versions
being compared), its tasks and how many times each pairing runs. Its plan
expands those into concrete work.

A [**cell**](glossary.md#g-cell) is one planned pairing of an arm with a
task. The word also names the isolated environment an execution window
runs each slot in. A [**slot (experiment)**](glossary.md#g-slot-experiment) is
one planned execution in a window: one task, one arm and one repetition.
A [**window**](glossary.md#g-window) is one bounded execution period,
authorized in advance, that runs the planned slots and records every one of
them, including the slots that did not resolve.

The word "slot" therefore has two senses. In a harness definition, a slot
is a place a variant fills. In an experiment, a slot is one planned
execution. The context always makes clear which one is meant, and the
glossary keeps them as two separate entries.

After a window, a [**fold**](glossary.md#g-fold) turns the committed outcome
records into a results [**packet**](glossary.md#g-packet): the committed
record that holds the estimates, their intervals and the pre-registered
statements. The fold is deterministic, so running it again over the same
records gives the same packet. The full path from question to published
number, with the reasons for each step, is in
[how experiments work](how-experiments-work.md). The
[first-experiment tutorial](tutorial-first-experiment.md) runs a small,
offline lesson of this kind on synthetic data.

## Native and hosted participants

An experiment can compare two kinds of participant.

A [**native participant**](glossary.md#g-native-participant) is a harness
that runs inside the HarnessHarness kernel, so every decision it makes lands
in the ledger. Its context, its choices and its tool calls are all events
you can read.

A [**hosted participant**](glossary.md#g-hosted-participant) is an outside
harness run in a cell, with its model calls mediated and its network
limited to an allow list. It connects through the `hh-hosting/1` boundary,
which declares what the participant can expose. Its model calls go through
a mediating proxy, `hh-model-proxy`, and its network traffic goes through a
relay that admits only allowlisted destinations, `hh-cell-relay`.

The difference matters for what a result can say. For a native
participant, HarnessHarness sees every decision. For a hosted one, it sees
what crosses the cell's boundary, such as its mediated model calls, the records it
exchanges and the task outcome, but not the harness's internal reasoning. Results keep
that distinction visible rather than treating both as the same kind of
observation.

## Evidence classes and readiness states

Every capability claim in the documentation names an evidence class: how
far the claim has been exercised. The ladder runs upward:

- [**engineered**](glossary.md#g-engineered): the code exists and its own
  tests pass, but nothing has exercised it end to end;
- [**fixture-verified**](glossary.md#g-fixture-verified): exercised end to
  end against fixtures, never against a live service;
- [**staging-verified**](glossary.md#g-staging-verified): exercised against
  a staging deployment of the real service;
- [**live-executed**](glossary.md#g-live-executed): the check ran against
  the real external service, and its evidence record is committed;
- [**public**](glossary.md#g-public): available to outside users, as shown
  by a recorded check of the public surface.

Two classes sit outside the ladder.
[**Human-completed**](glossary.md#g-human-completed) marks a step that only
a person could do, and a person did.
[**Foreign-run-verified**](glossary.md#g-foreign-run-verified) is another
toolchain's recorded replay of the committed cross-implementation bundle. It
is a distinct class below the in-tree ceiling, never counted as either
fixture-verified or live-executed. A check that
did not run is recorded as [skipped](glossary.md#g-skipped) with its reason,
or as [environment-pending](glossary.md#g-environment-pending), and never
as a pass. The exact rules are in
[MAINTAINING](../MAINTAINING.md#evidence-classes).

Results carry one more label. Every result on the results site is an
[internal record; not outside-verified](glossary.md#g-internal-record): it
was produced and checked inside this project, and no outside party has
checked it yet. A figure from another source appears only as an
[external reference](glossary.md#g-external-reference), as context and never
as a HarnessHarness measurement.

Finally, the readiness cards on [evidence and readiness](evidence.md) give
each user goal one of four states:
[Available](glossary.md#g-state-available),
[Not yet available](glossary.md#g-state-not-yet-available),
[Restricted](glossary.md#g-state-restricted) or
[Unsupported](glossary.md#g-state-unsupported). Each card names the
evidence behind its state, so you can check the claim rather than take it
on trust.

## Where to go next

- [Architecture](architecture.md): the components and how they connect.
- [How experiments work](how-experiments-work.md): from pre-registration to
  a published number, and why to trust it or not.
- [Your first experiment](tutorial-first-experiment.md): an offline
  two-arm lesson you can run in a few minutes.
- [Glossary](glossary.md): every term on this page, in one place.
- [Interfaces and configuration](reference.md): the protocol, binaries and
  settings for integrators.
