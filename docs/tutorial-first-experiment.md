# Tutorial: your first experiment

This tutorial is for anyone who has run the quickstart and wants to see a
harness comparison end to end, on your own machine, offline and with no
spend. You will run a small two-task lesson, read the files that define
it, read the analysis it produces and watch it refuse an edited input. It
takes a few minutes, most of them spent on the first build.

Last executed: 2026-12-03 (running the lesson, reading the analysis and
watching it refuse), on the change that adds this page (Rust 1.94, macOS).

## What you will do

You will run a lesson that compares two arms of an experiment, called
`arm:a` (the control) and `arm:b` (the test), on two tasks, with five
repetitions of each arm on each task. That is twenty scored runs. The
lesson then analyses the twenty outcomes and checks the analysis from a
clean copy of its inputs.

One thing to know before you start: the outcomes are not real. Each task
and arm has a pinned sequence of pass and fail grades written into a
fixture file, so the lesson always produces the same numbers. The lesson
card labels it "teaching evidence, never study or efficacy evidence", and
that is all it is. It shows how an experiment is planned, run, analysed
and checked; it says nothing about which harness is more useful.

| | `arm:a` (control) | `arm:b` (test) |
|---|---|---|
| `task:t1` | five runs | five runs |
| `task:t2` | five runs | five runs |

Each cell of that table is a [cell](glossary.md#g-cell) in the
experiment's plan, and each of its five runs is a
[slot](glossary.md#g-slot-experiment).

## Before you start

You need:

- a source checkout of the repository; the code-only clone described in
  [getting started](getting-started.md) is enough;
- the Rust toolchain that `rust-toolchain.toml` pins (Rust 1.94);
- Python 3, for reading the report when you read the analysis;
- time for the first test build. Allow several minutes; the dated table in
  [getting started](getting-started.md#how-long-the-first-build-takes)
  shows measured times.

You need no network access after the build's dependencies are fetched,
no credentials and no model. Run every command from the repository root.

## 1. Run the lesson

Run the lesson's checked test:

<!-- examples:tutorial:begin -->
```sh
cargo test -p hharness --test r5_29 ex02
```
<!-- examples:tutorial:end -->

The first run compiles the project's test build, which takes most of the
time. When it finishes you should see six tests pass and two filtered
out:

```text
test result: ok. 6 passed; 0 failed; 0 ignored; 0 measured; 2 filtered out
```

The name filter `ex02` selects every test in the file whose name contains
it. One of them runs the lesson itself
(`ex02_card_runs_the_informative_lesson`). Four are negative controls that
feed the lesson deliberately broken inputs and expect it to fail or
refuse. The last checks the optional report output you will use when you
read the analysis.

## 2. Read the card and the fixture

Two files define the lesson. Open them side by side.

The card, `scripts/examples/ex-02.json`, is the lesson's contract. Its
members, in the order a reader needs them:

- `fixture_label` says what kind of evidence this is, in its own words.
- `pins` names the fixture file and the SHA-256 hash of its exact bytes.
  The lesson refuses to run if the file no longer has that hash, as you
  will see when you watch it refuse.
- `checks` lists the checks the lesson must pass, by name.
- `negative_controls` lists the broken inputs the other tests try, and
  what each must produce.
- `costs` and `limitations` say what running it takes and what it cannot
  show. Read the limitations before you draw any conclusion from the
  numbers.
- `run` is the command you ran to run the lesson. A checker keeps that
  command block identical to it.

The fixture, `scripts/examples/ex-02-fixture.json`, holds the
experiment's inputs:

- `tasks` and `arms`: the two tasks and the control and test arms;
- `replicates`: five repetitions per arm and task;
- `metric`: `task_success`, a pass or fail per run;
- `prior`: `beta{1,1}`, the flat prior the analysis starts from;
- `seed`: the random seed, so the analysis draws the same samples every
  time;
- `grades`: the pinned pass and fail sequences, one per task and arm;
- `expected`: the number of passes each sequence must add up to.

Compare `grades` with `expected` for one row. The lesson checks that the
outcomes it recorded add up to these counts.

## 3. What the run did

The lesson drives the Lab's experiment recipe, the same sequence of stages
a real experiment goes through, with a scripted stand-in where a real
harness and model would be. It creates one experiment per task, because an
experiment's grade map assigns each arm one sequence across its slots.

For each experiment the recipe moves through eight stages:

1. **register** the experiment definition;
2. **expand** it into its planned cells and slots;
3. **open** it for execution;
4. **next**: ask for the next planned slot;
5. **claim** that slot, taking a lease on it;
6. **launch** a scripted run for it;
7. **settle** the slot with its recorded outcome;
8. **close** the experiment once every slot is settled.

The next, claim, launch and settle steps repeat for each slot. Every run writes its own
[ledger](glossary.md#g-ledger), and every outcome is recorded before the
analysis reads it. The grades are pinned, so the lesson can check the
recorded counts against the fixture exactly: the `cells_pinned` check
fails if any one outcome differs.

The analysis is an exploratory finite-manifest contrast: it compares the
test arm with the control arm on exactly these two tasks, with each task
weighted equally. Finally a separate recompute starts from the recorded
inputs alone, reruns the analysis and compares the result with the
original, byte for byte.

## 4. Read the analysis

The test does not print the report. To see it, set the variable
`HH_EXAMPLE_REPORT` to a file path; the lesson then writes its report to
that file as JSON. Without the variable it writes nothing.

```sh
HH_EXAMPLE_REPORT=/tmp/ex02-report.json cargo test -p hharness --test r5_29 ex02
python3 -m json.tool /tmp/ex02-report.json
```

The report names the lesson (`runner`, `case` and `card_version`), then
holds `verdict` (`pass` when every check passed or refused as expected),
`checks`, `records` and `card` (the card's label, costs and limitations,
copied verbatim). Read `checks` in order:

| Check | What it shows |
|---|---|
| `subjects_20` | twenty slots were recorded and both experiments closed |
| `cells_pinned` | the recorded pass counts equal the fixture's `expected` counts |
| `report_identity` | the analysis report has a stable content identity |
| `informative_contrast` | the two arms differ on these grades, so the lesson has something to show; its `detail.cells` lists each task's passes (`c`) out of runs (`n`) per arm |
| `exploratory_label` | the report is labelled exploratory |
| `refusal_controls` | three bad requests were refused with typed errors, as expected |
| `recipient_recompute` | the clean recompute reproduced the report |

Then open `records.recompute.body.finite_manifest_contrast`. Its
`direction` is `test_minus_control`, its `prior` is the registered flat
prior, and its `interval` is a [credible
interval](glossary.md#g-credible-interval) for the test-minus-control
difference in success rate on these two tasks. The interval's endpoints
and level are in parts per million (`lo_ppm`, `hi_ppm`, `level_ppm`):
divide by ten thousand to read them as percentages.

Two words in that report matter. **Exploratory** means no rule was frozen
in advance about what would count as a difference, so the result supports
no claim; see [how experiments work](how-experiments-work.md) for what a
pre-registered test adds. **Finite-manifest** means the interval is about
these exact tasks and nothing wider
([glossary](glossary.md#g-finite-manifest)). With five runs per cell, the
interval is wide, which is the honest answer for twenty runs.

## 5. Watch it refuse

The card pins the fixture by hash, so the lesson refuses to run on a
fixture that has changed. Change one grade, the first run of `arm:a` on
`task:t1`, from fail to pass:

```sh
python3 -c "p='scripts/examples/ex-02-fixture.json'; t=open(p).read(); open(p,'w').write(t.replace('[false, false, false, false, true]', '[true, false, false, false, true]', 1))"
cargo test -p hharness --test r5_29 ex02
```

The lesson test now fails before it runs anything, and its message names
the refusal and both hashes:

```text
called `Result::unwrap()` on an `Err` value: Refused { code: "stale_pin", detail: "fixture: card pins sha256:…, scripts/examples/ex-02-fixture.json recomputes sha256:…" }
```

The other five tests still pass, because the negative controls use their
own scratch fixtures. A stale pin is refused before execution: no run
starts, so nothing is recorded from an input the card did not approve.
Restore the fixture and confirm the lesson passes again:

```sh
git checkout scripts/examples/ex-02-fixture.json
cargo test -p hharness --test r5_29 ex02
```

## What this lesson does not show

- **No real tasks and no model.** The runs are scripted and the grades are
  fixed, so nothing here measures a harness.
- **No claim.** The analysis is exploratory, and twenty runs on two tasks
  cannot separate two arms with any confidence.
- **Not the full command-line drive.** The `hh` command line has a
  command for each stage (`hh experiment register`, `expand`, `open`,
  `next`, `claim`, `launch`, `settle` and `close`), but it cannot adopt
  and drive the scripted run inside a launched slot or record that run's
  grade. Those steps run in process, so the lesson drives the whole
  recipe from a test.

## Next

- [How experiments work](how-experiments-work.md) explains the method the
  real experiments follow: pre-registration, the cost quote, the
  operator's decision, the execution window and the published packet.
- [Concepts](concepts.md) explains runs, ledgers, harness definitions and
  the Lab.
- The [example cards](examples.md) list the other offline lessons.

The real experiment windows ran harnesses against real models and
spent money under an operator's authorization. They are outside this
tutorial; their records are linked from the
[results index](results/README.md).
