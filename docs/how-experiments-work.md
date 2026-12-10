# How experiments work

This page is for a skeptical evaluator: someone who has seen a
HarnessHarness result and wants to know why to believe it, or why not.
It walks through the eight steps every published number passes, names a
committed record for each step, and says plainly what the method cannot
tell you.

## The short version

An experiment is written down and frozen before any outcome exists. Its
expected cost is quoted, and a person decides whether to spend it. The
runs execute inside a bounded window that records every planned slot.
Outcomes stay sealed until the analysis is frozen. A deterministic fold
turns the committed records into a results packet. A person reviews
anything the integrity checks flagged. Finally, a publication record pins
the exact inputs the public results site may show. Exploration picks a
candidate on one set of tasks; confirmation tests it on tasks the choice
never saw.

```mermaid
flowchart LR
    %% budget: 12
    accTitle: How a number reaches the results site
    accDescr: Eight stages in order, Pre-register, Quote, Gate, Window, Seal, Fold, Review and Publish, with an exploration branch that selects a candidate on development tasks and passes it to a held-out confirmation, which runs through the same eight stages.
    P[Pre-register] --> Q[Quote] --> G[Gate] --> W[Window] --> S[Seal] --> F[Fold] --> R[Review] --> U[Publish]
    X[Exploration on development tasks] --> L[Selection of a candidate]
    L --> C[Held-out confirmation]
    C --> P
```

Text description: the pipeline runs left to right through eight stages:
Pre-register, Quote, Gate, Window, Seal, Fold, Review and Publish. Gate,
Review and Publish are decisions a person makes. A separate branch shows
exploration on development tasks leading to the selection of one
candidate, which then enters a held-out confirmation; the confirmation is
itself pre-registered and passes through all eight stages. The results
site's Method page draws the same eight stations with the same names.

The rest of this page takes each stage in turn. Six of the stages link a
committed record from the project's fourth phase, a configuration sweep
with a held-out confirmation, so you can open the file and check the
description against it. That phase has no seal or flagged-trial review
record of its own: its publication record pins the first pass's
integrity scans and reviews instead. The seal and review stages
therefore link first-pass records, and say so. The words used here, such as
[slot](glossary.md#g-slot-experiment) and [packet](glossary.md#g-packet),
are defined in the [glossary](glossary.md); the full method is the
[experiments specification](program/experiments/experiments-spec.md), a
frozen record.

## 1. Pre-register

The design, tasks and analysis are frozen in a committed record before
any outcome exists. A [pre-registration](glossary.md#g-pre-registration)
names the question, the arms being compared, the tasks, how many times
each task runs, the metric, the analysis and the stopping rule. The file
is hashed, and the hash is committed before the first slot runs. Nothing
learned later can change what the experiment set out to test.

Example: [the phase-4 confirmation pre-registration](build/reports/2026-11-24-fp-p4c-prereg.json).
Its `design` member fixes the contrast (each selected member against a
fresh re-run of the baseline, paired task by task), the number of tasks
and repetitions, the multiple-comparison rule and a seeded schedule. Its
`members` list names the baseline and the one selected candidate, and
its `predates` member states that the hash was committed before any
confirmation slot ran.

## 2. Quote

The expected cost is quoted against the spend envelope. A
[quote](glossary.md#g-quote) is computed from declared measurement
records before anything is spent. It gives an expected amount and a
ceiling for the model calls of each row of the plan, and a separate
ceiling for compute. A quote computes amounts; it authorizes nothing.

Example: [the phase-4 confirmation quote](build/reports/2026-11-24-fp-p4c-quote.json).
Its `rows` give one line per arm, each with the number of planned trials,
an expected and a ceiling model cost, and the declared measurement
references behind them. Its `metadata.assumptions` list says, in the
record's own words, that "the quote computes amounts; it authorizes
nothing".

## 3. Gate

The operator authorizes the run and its spend. A gate is a decision a
person makes and records, never a step an agent can take on its own.
The decision is copied verbatim into a readout, together with the
evidence the operator saw: the frozen pre-registration hash, the quote
and the hard cap on spend. No model call is paid for without one.

Example: [the readout for the confirmation spend decision](build/readouts/GATE-G36.md)
(the operator's gate for the phase-4 held-out confirmation, GATE-G36). It
quotes the requirements it was checked against, lists its evidence item
by item, and ends with the operator's signature block, which records
the `run` disposition verbatim.

## 4. Window

The run executes; its window record lists every slot. A
[window](glossary.md#g-window) is one bounded execution period. Inside it,
each slot runs in its own isolated environment, its
[cell](glossary.md#g-cell). A
[hosted participant](glossary.md#g-hosted-participant), an outside harness
such as a coding agent, makes its model calls through a mediating proxy
and reaches the network only through an allow list. Each slot ends with a
recorded disposition. A slot that did not resolve keeps a typed reason;
it is never dropped or filled in.

Example: [the phase-4 confirmation window record](build/reports/2026-11-28-fp-p4c-window-r5c.json).
Its `slot_results` member has one entry per planned slot, each with the
arm, the task, the repetition, its cost and the verifier's disposition.
The packet built from it lists two earlier attempts at the same window
that stopped early, on the budget and on a lane hold; their records stay
committed beside it
([the first attempt](build/reports/2026-11-26-fp-p4c-window.json) names
each slot it withheld and why).

## 5. Seal

Outcomes stay sealed until the fold is frozen. While a window runs and
its records are checked, no step may read an outcome field: who passed,
who failed, which arm led. The seal is opened by an explicit, recorded
act, and every record cited before that act must carry no outcome.
This keeps the analysis from being tuned to the answer.

Example: [the first pass's seal-open record](build/reports/2026-11-19-fp-seal-open.json).
It records the `seal_open` act, the class of record it opened, and a
precedence check: every record cited before the act is listed with the
reason it carries no unmasked outcome. Its `precedence` member states
that a record carrying an unmasked outcome would refuse the open.

## 6. Fold

A deterministic fold computes the packet from the committed records. The
[fold](glossary.md#g-fold) is a pure function: the same input files give
the same packet, byte for byte. The packet lists each input by path and
hash, so anyone can check which records it read. It holds the estimates,
their intervals, the multiple-comparison result and the two
pre-registered statements quoted later on this page.

Example: [the phase-4 confirmation packet](build/reports/2026-11-28-fp-p4c-confirmation-completion.json).
Its `input_manifest` lists the pre-registration, the selection record and
the window record with their hashes. Its `determinism` member reads
"pure function of the committed P4-C records — byte-identical recompute
(same inputs, same packet)". Its `family` member holds the comparison
family, its alpha and each member's adjusted p-value.

## 7. Review

The operator reviews flagged trials and the fold. Before a result can be
published, an integrity scan looks for signs that an agent saw or copied
the expected answer instead of solving the task. Every hit is traced to
its source and summarized in a review form. A person rules on the
flagged trials, and the ruling is recorded verbatim.

Example: [the first pass's flagged-trial review](build/reports/2026-11-20-fp-w4x-flagged-review.json),
built from [its flag analysis](build/reports/2026-11-20-fp-w4x-flag-analysis.json).
The phase-4 publication record lists both files among the scans it pins.
The review names its detector, how many trials were flagged, cleared and
confirmed, and the operator's readout that holds the ruling. Its label
reads "integrity panel — the confirmed count is a minimum": a scan can
miss things, so a clean review lowers the risk but does not remove it.

## 8. Publish

A publication record pins the exact input set the results site renders. The
[publication record](glossary.md#g-publication-record) lists each input
packet by path and hash, the pages it covers, the gate that approved it
and the record it supersedes. The public site renders only phases that
have one, and only the inputs it pins. A phase without a publication
record is simply absent from the public site.

Example: [the current phase-4 publication record](results/publication/phase-4-2026-12-07.json).
Its `inputs` pin ten records by hash (the three result packets and the
records behind them), its `pages` member names the
`/phase-4/` page, its `readout` links the operator's publication decision,
and its `supersedes` member names the record it replaced. The
[results index](results/README.md) lists every publication record.

## Exploration, selection and held-out confirmation

Exploration and confirmation answer different questions. Exploration
tries many configurations on a set of development tasks and picks the
one that looked strongest. Confirmation asks whether that pick holds up on
tasks it has never seen.

The estimate that picks a candidate is optimistic by construction. When you choose the highest of several noisy estimates, you
tend to choose one whose noise happened to point upward. This is
selection optimism, and the design expects it. So the exploratory
estimate is never reported as a result. It is labelled "selected from the
same data" and kept as a description of how the choice was made.

The confirmation is a fresh experiment with its own pre-registration. It
runs the selected candidate and a new run of the baseline on held-out
tasks, under the same eight stages. The confirmatory estimate is the only
one a claim may cite. The rules for this split are in
[the specification's held-out confirmation section](program/experiments/experiments-spec.md#86-held-out-confirmation-later-passes).

The phase-4 packet states its outcome as two pre-registered statements,
quoted here exactly. The confirmation did not confirm the candidate:

<!-- quote:docs/build/reports/2026-11-28-fp-p4c-confirmation-completion.json#/claims/statement_confirmatory:begin -->
> "Not confirmed on 37 held-out tasks: no selected member was
> confirmed different from the baseline at Holm α = .05 (family
> P4-C1). V1 — not confirmed; interval includes 0"
<!-- quote:end --> <!-- cl:NR-13 -->

<!-- quote:docs/build/reports/2026-11-28-fp-p4c-confirmation-completion.json#/claims/statement_exploratory:begin -->
> "In exploration on 11 development tasks, the level(s) with the
> highest estimated contrast vs the baseline were V1 (+0.0455,
> reasoning effort · declared lane parameter, proxy pin). These
> estimates are descriptive, selected from the same data, and
> expected to be optimistic (expected optimism ≈ +.03 to +.10 by
> design simulation)."
<!-- quote:end --> <!-- cl:NR-14 -->

The wording of both statements is fixed by
[the specification's claims-language rules](program/experiments/experiments-spec.md#88-claims-language-for-which-configurations-perform-best),
so a page can quote them but never paraphrase them.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/shrinkage-dark.svg">
  <img src="assets/generated/shrinkage-light.svg" alt="Chart from exploration to held-out confirmation for candidate V1: the exploratory estimate sits above zero with no interval, while the held-out estimate against the baseline sits near zero with an interval that crosses zero, and the all-planned bound also spans zero.">
</picture>

The figure shows the same candidate twice. The upper row is its
exploratory estimate, which has no interval in a pinned record. The lower
rows are its held-out estimate against the baseline, with an interval
that includes zero, and the all-planned bound described below, which
also spans zero. The drop from the first row to the others is the
selection optimism the design predicted. The figure is generated from
the committed site data by `python3 scripts/site/build.py --export-figures`,
never drawn by hand; the
[Phase 4 page](https://stevevitali.github.io/HarnessHarness/phase-4/) on
the results site shows it with its full caption.

## Many comparisons: Holm

When an experiment compares several candidates with the baseline, each
comparison is another chance for noise to look like an effect. The
comparisons that are tested together form a
[family](glossary.md#g-family), named in the pre-registration. The family
has one error level, its [alpha](glossary.md#g-alpha), chosen in advance.

We control the chance of any false claim across the family with
[Holm's step-down adjustment](glossary.md#g-holm) at the family's alpha.
Each comparison gets a raw p-value. Holm's method sorts them and raises
each one according to its rank, giving an adjusted p-value. A comparison
is "separated" from the baseline only when its adjusted p-value falls
below the family's alpha. A candidate that is not separated is reported
as not confirmed, with the same prominence as one that is.

A member whose result could not be computed stays in the family at the
worst case. It is never dropped to make the others easier to pass. The
phase-4 packet's `family` member records this rule in its `note`.

## The intervals we report

Every estimate on the site comes with an interval or a typed reason why
it has none. There are four kinds, and each says something different:

- A [finite-manifest interval](glossary.md#g-fm-interval) describes
  uncertainty about these exact tasks, the fixed list in the
  pre-registration. It makes no claim about tasks outside that list.
- A [credible interval](glossary.md#g-credible-interval) comes from a
  Bayesian model: given the model and the data, the true value lies
  inside it with the stated probability.
- A [task-bootstrap interval](glossary.md#g-task-bootstrap-interval)
  resamples tasks to show how much the estimate depends on which tasks
  happened to be in the set.
- An [all-planned bound](glossary.md#g-all-planned-bound) covers every
  planned slot by filling each unrecorded trial with the lowest and the
  highest possible outcome, so it holds whatever those trials would have
  shown. It is a bound, not an interval estimate.

A level, such as the interval's coverage, is shown only when the record
states it. The site never assumes a default level. The
[reporting contract](program/experiments/experiments-spec.md#611-reporting-contract)
lists what every result must carry.

## Typed absences

A missing number is named, never imputed. When a value cannot be shown,
the records and the site print a typed token that says what kind of
absence it is and why:

- [`withheld{…}`](glossary.md#g-withheld): the value exists in a record
  but is deliberately not shown, for a stated reason.
- [`unavailable{…}`](glossary.md#g-unavailable): the record could not
  produce the value; the brace names the cause.
- [`refused{…}`](glossary.md#g-refused): the computation declined to run
  because a stated precondition did not hold.
- [`inconclusive{…}`](glossary.md#g-inconclusive): the data cannot settle
  the question either way; the brace names what left it open.
- [`not_computed`](glossary.md#g-not-computed): the record declares no
  route to this value.
- [`w4x_unmetered`](glossary.md#g-w4x-unmetered): the provider did not
  meter this arm's model spend, so its cost is unknown and never shown as
  zero.

A blank cell would invite a reader to guess. A token tells you the value
is missing and points to the record that explains why. The first
attempt at the phase-4 window shows the pattern: each slot it did not
run carries a `withheld{…}` disposition naming the stop that caused it.

## Why negative and inconclusive results are first-class

An inconclusive or negative result is reported in the same place, with
the same prominence, as a positive one. The phase-4 confirmation is an
example: it did not confirm the candidate, and that is the headline of
its page, not a footnote.

This matters for two reasons. First, the pre-registration fixed what
would be reported before anyone knew the outcome, so dropping an
unwelcome result would break the record. Second, a reader cannot judge a
positive result without knowing how many attempts failed. Every
published claim traces back to a pre-registered statement, and every
pre-registered statement is published, whatever it says.

## What this method does not give you

The method makes some kinds of claim possible and rules others out. Read
any result with these limits in mind:

- **It is not a leaderboard.** The results compare configurations on the
  tasks and settings each record names. When a page mentions an outside
  benchmark board, the comparison is a separate measurement, not a re-run
  of that board, and its figures carry the
  [external reference](glossary.md#g-external-reference) label.
- **It is a small first pass.** The
  [first pass](glossary.md#g-first-pass) ran a few tasks a few times each,
  under a small fixed budget. It had near-zero power to detect modest
  effects, so "not confirmed" usually means "not enough data to tell", not
  "no effect". The [first-pass plan](program/experiments/experiments-spec.md#s10-1)
  states its scope.
- **It is an internal record.** Every result is an
  [internal record; not outside-verified](glossary.md#g-internal-record):
  produced and checked inside this project. No outside party has checked
  it yet.
- **It covers these tasks only.** A
  [finite-manifest](glossary.md#g-finite-manifest) result describes the
  listed tasks. It does not predict how a configuration behaves on other
  tasks, other models or other versions of the same agent.
- **It tests one change at a time.** A sweep varies one factor from a
  baseline. Effects are local to that baseline; interactions between
  factors are not estimated.

To check a published number yourself, start from its publication
record, follow the pinned packet to its input manifest, and open the
window and pre-registration records it names. The
[status page](status.md) says what is currently available, and the
[results index](results/README.md) lists every record by date.
