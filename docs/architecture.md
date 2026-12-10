# Architecture

HarnessHarness combines an agent runtime with a laboratory for comparing
harness designs. This page is for integrators and contributors: it shows
the components, how data moves between them and where each one lives in
the source tree. A [harness](glossary.md#g-harness) is the machinery
around a model: how it receives context, chooses actions, uses tools,
spends resources, and decides when to stop. The runtime records those
decisions; the Lab uses the records to compare runs and configurations.

For the vocabulary this page uses (definitions, slots and variants, runs,
sessions, the ledger, replay, native and hosted participants), read
[Concepts](concepts.md) first; the [glossary](glossary.md) defines each
term in one sentence. Start with [Getting started](getting-started.md) to
run the example, or [Interfaces and configuration](reference.md) to
integrate a client.

## The system at a glance

```mermaid
flowchart TD
    %% budget: 25
    accTitle: Component map of HarnessHarness
    accDescr: Clients reach the hh-embed/1 boundary of the kernel. Inside the kernel a sealed definition drives the control driver, which uses the model gateway, the permission monitor and the executor, and every effect lands in the durable run ledger, from which run views are built. The Lab plans experiments; the window runner's slot workers run native slots in a kernel child through the boundary, and hosted cells whose model calls pass through the model proxy and whose network passes through the cell relay. Committed records and packets feed the results generator, which builds the results site.
    subgraph Clients
        CLI[hh CLI]
        SDK[Rust and TypeScript clients]
        SURF[Web, ACP and Lab MCP surfaces]
    end
    subgraph Kernel
        API[hh-embed/1 boundary]
        DEF[Assembly, sealing and compilation]
        PLUG[Variant host and plugins]
        RUN[Control driver]
        MODEL[Model gateway and context assembly]
        MON[Permission monitor]
        EXEC[Executor and environments]
        LEDGER[Durable run ledger]
        VIEWS[Run views and results projections]
    end
    subgraph Lab and experiment windows
        LAB[Lab experiments and analysis]
        RUNNER[Window runner and slot workers]
        CELL[Hosted cell running an outside harness]
        PROXY[Model proxy]
        RELAY[Cell relay with allowlisted egress]
        PROV[Model providers]
    end
    subgraph Results
        RECORDS[Committed records and packets]
        GEN[Results generator]
        SITE[Results site]
    end
    CLI --> API
    SDK --> API
    SURF --> API
    API --> DEF
    PLUG --> DEF
    DEF --> RUN
    RUN --> MODEL
    RUN --> MON
    MON --> EXEC
    RUN --> LEDGER
    EXEC --> LEDGER
    LEDGER --> VIEWS
    LAB --> API
    VIEWS --> LAB
    LAB --> RUNNER
    RUNNER -->|hosted slots| CELL
    RUNNER -->|native slots| API
    CELL --> PROXY
    CELL --> RELAY
    PROXY --> PROV
    RUNNER --> RECORDS
    LAB --> RECORDS
    RECORDS --> GEN
    GEN --> SITE
```

Text description: three clients (the `hh` command line, the Rust and
TypeScript clients, and the web, ACP and Lab MCP surfaces) reach the kernel
only through the `hh-embed/1` boundary. In the kernel, a definition is
assembled, sealed and compiled, with packaged variants supplied by the
variant host. The control driver then runs it. It uses the model gateway
for model calls, and the permission monitor authorizes each effect before
the executor carries it out. The driver's decisions and the executor's effects
are appended to the durable run ledger, and run views and results
projections are built from it. The Lab reads those views and plans
experiments through the same boundary. In an experiment window, the
window runner's slot workers run two kinds of slot. A native slot runs a
sealed HIR/1 definition in a kernel child, through the same boundary. A
hosted slot starts a cell that runs an outside harness. The cell's model
calls go through the model proxy to the model providers, and its network
traffic goes through the cell relay's allow list. The window's records and the Lab's analysis packets are committed,
and the results generator builds the results site from them. The Cargo
dependency graph has more detail; the [crate map](../crates/AGENTS.md)
locates each package.

## Definitions, runs, and sessions

A **definition** describes a harness as a JSON document in [HIR/1](glossary.md#g-hir-1), the Harness
Intermediate Representation. Its nodes describe entities such as the agent,
budget, permissions, and rules. Its `assembly` section selects component
variants and their parameters. The checked-in
[example definition](../clients/ts/fixture-definition.json) contains a small
working configuration.

The assembly layer resolves references and validates composition. Sealing gives
the resolved definition a content identity. The compiler can lower a sealed
definition into a **RuntimePlan/1** and model/tool interface descriptions, with
trace information linking outputs back to the definition. These outputs are
data interpreted by the runtime.

A [run](glossary.md#g-run) is one execution with its own manifest and ledger. A [session](glossary.md#g-session) is a
client's connection to that run: it can open a new run, resume one, or attach
for inspection. A read-only attachment takes no writer lease. Run identifiers
persist with the store; session identifiers belong to the service process that
created them.

## One boundary for clients

`hh-embed/1` is the typed client/kernel protocol. It has three bindings:

| Binding | Entry point | Typical use |
|---|---|---|
| In process, called **(a)** in the specification | `EmbedService::handle` | Embed the kernel in a Rust application or test |
| Standard input/output, **(b)** | `hh-kernel serve` | The `hh` CLI and child-process clients |
| Loopback HTTP, **(c)** | `hh-kernel serve --http <addr>` | Local clients, including the generated TypeScript client |

Both transport implementations call the same service dispatcher. The CLI maps
commands to protocol operations and renders results; authorization, budgets,
and run semantics belong to the kernel. Clients negotiate the contract and
schema identity through `hello`.

The separate `hh-mcp-serve` binary serves compiled MCP artifacts without a
kernel connection. Its catalog-serving role differs from `hh lab serve`, which
exposes Lab operations. See [MCP execution and compatibility limits](status.md#replay-and-client-compatibility).

The [schema source](../crates/hh-embed-schema/src/lib.rs) defines the protocol.
[Code generation](../crates/hh-codegen/src/main.rs) produces the checked-in
schema exports and clients. For transport details, see
[the interface reference](reference.md#kernel-bindings).

## Decisions and durable state

The control driver receives cues, asks the configured strategy for a decision,
checks the runtime envelope, and executes admitted work. The envelope applies
constraints such as budget and stop rules. Tool effects pass through resolution,
authorization, preparation, commitment, execution, capture, and observation.
The permission monitor owns authorization; the executor carries out admitted
effects.

The run [ledger](glossary.md#g-ledger) is the authoritative record of what the runtime decided,
did, and observed. It is an append-only, hash-chained event log with a fenced
writer lease. Durable batches are written and synchronized before they become
visible to readers. A stale writer cannot continue appending after takeover.

Run views and Lab results derive from recorded inputs. A results projection
pins the run prefix it read and verifies that prefix before building a row.
This makes it possible to inspect the evidence behind a result and rebuild
views from the record.

[Replay](glossary.md#g-replay) re-drives recorded behavior under the replay contract. It is distinct
from calling the model again or re-executing external effects. The
[status guide](status.md#replay-and-client-compatibility) explains the scope of
the current replay evidence and client compatibility limits.

## The Lab

The Lab provides experiment definitions, scheduling, results, evaluation,
analysis, and benchmark records. Experiments expand configurations and tasks
into planned cells; their lifecycle and results retain references to the runs
that produced them. The included
[experiment exemplars](../crates/hh-lab/src/exemplars.rs) cover compaction and
control-strategy comparisons.

[Hosted participants](glossary.md#g-hosted-participant) connect through `hh-hosting/1`, which exchanges records
and declares observable capabilities. The hosting boundary distinguishes what
an external participant actually exposes from what the native runtime can
observe. The committed experiment apparatus runs declared windows through
`hh-runner` slot workers, mediates provider calls through `hh-model-proxy`,
and confines cell egress through an allowlist-mediated relay (`hh-cell-relay`);
[reference](reference.md#binaries) lists those binaries. Plugins use a
separate `plugin_abi/1` boundary through the variant host and helper process.

## Where the code lives

Directory names use `hh-*`; Cargo package names usually use `hharness-*`.
For example, `crates/hh-ledger` contains package `hharness-ledger`.

| Responsibility | Source entry points |
|---|---|
| Canonical JSON, identities, shared vocabulary and provenance | [wire](../crates/hh-wire/src/lib.rs), [identity](../crates/hh-identity/src/lib.rs), [ontology](../crates/hh-ontology/src/lib.rs), [provenance](../crates/hh-provenance/src/lib.rs) |
| Definitions and composition | [HIR](../crates/hh-hir/src/lib.rs), [assembly](../crates/hh-assembly/src/lib.rs), [compiler](../crates/hh-compiler/src/lib.rs) |
| Durable state | [ledger](../crates/hh-ledger/src/lib.rs) |
| Runtime decisions | [control](../crates/hh-control/src/lib.rs), [budget](../crates/hh-budget/src/lib.rs), [context](../crates/hh-context/src/lib.rs) |
| Models and actions | [gateway](../crates/hh-gateway/src/lib.rs), [monitor](../crates/hh-monitor/src/lib.rs), [environment](../crates/hh-env/src/lib.rs), [helper](../crates/hh-helper/src/lib.rs) |
| Kernel boundary and CLI | [embed](../crates/hh-embed/src/lib.rs), [kernel](../crates/hh-kernel/src/main.rs), [CLI](../crates/hh-cli/src/lib.rs) |
| Experiments and evidence | [Lab schemas](../crates/hh-lab/src/lib.rs), [experiment engine](../crates/hh-experiment/src/lib.rs), [results](../crates/hh-results/src/lib.rs), [hosting](../crates/hh-hosting/src/lib.rs), [window runner](../crates/hh-runner/src/lib.rs) |
| Web, ACP and MCP surfaces | [web](../crates/hh-web/src/lib.rs), [ACP](../crates/hh-acp/src/lib.rs), [MCP](../crates/hh-mcp/src/lib.rs), [Lab MCP](../crates/hh-mcp-lab/src/lib.rs) |
| Extensions and cross-implementation checks | [plugin manifests](../plugins/), [variant host](../crates/hh-varhost/src/lib.rs), [replay checker](../crates/hh-xcheck/CHECKER.md) |

The workspace keeps a deliberately narrow external dependency set. Cryptography
and TLS have named, pinned admissions; the exact rules are in
[Contributing](../CONTRIBUTING.md). The full behavioral contract lives in the
[frozen specification](../spec/CANONICAL_SPEC.md), with later decisions in the
[ADR index](adr/README.md). The specification's **C0–C5** labels describe feature
maturity tiers; they are not release versions or operational readiness ratings.
