# Reproducing the results

This guide is for a reader who wants to check our published results
rather than take them on trust. Each step names the kind of check it is,
gives the commands, and says what you should see. None of the steps calls
a model or spends money. We run every command from a clean full clone
and record its output; the line below says when we last did.

*Last executed: 2026-12-09, at commit `bdd4ea0d`, from a clean full
clone; the [run record](build/reports/2026-12-09-r8.28-reproduce-run.md)
holds every command, its output and its timestamps. The
publication-record check and the dataset check now read the phase-2
record of 2026-12-30; their commands were last executed on 2026-12-31,
at commit `f784893e`, in a working checkout
([run record](build/runs/DOC9.1.md#reproduce-steps)).*

## What you can check, and what it costs

The steps use five kinds of check, the procedure classes of the project's
[note conventions](research/CONVENTIONS.md). Inspection reads a record.
Verification checks a hash or a rule. Recomputation derives a published
value again from the records behind it. Replay re-checks a recorded run.
Fresh execution runs the experiment again.

| Steps | Procedure class | What it needs | Cost |
|---|---|---|---|
| One to four | inspection and verification | a full clone, Python 3 and `shasum`; step four's last part reads the deployed site | none |
| Five | recomputation | the clone and Python 3 | none |
| Six and seven | verification and recomputation | network access to Hugging Face, read-only and without an account | none |
| Eight | replay | the Rust toolchain the repository pins; the build takes several minutes | none |
| — | fresh execution | cloud compute, model credit and an operator's authorization | out of scope here |

Run every command from the repository root. Python commands use only the
standard library.

## 1. Get a full checkout

Procedure class: inspection. Clone the whole history, not a shallow
copy: the results site names the commit it was built from, which may be
older than the newest one, and a shallow clone cannot check it out. The
build records under `docs/build/` hold the packets and records that the
later steps read.

```sh
git clone https://github.com/SteveVitali/HarnessHarness.git
cd HarnessHarness
git rev-parse HEAD
```

Pin the commit you check, and write it down. The results site prints
the commit it was built from as `source commit` in the receipt block of
every page. To check that build, check out the commit it names with
`git checkout --detach <commit>`.

## 2. Verify a packet

Procedure class: verification. A results [packet](glossary.md#g-packet)
is the record a fold computed from the run records. Each packet has a
`.sha256` sidecar that names it, so `shasum` can check it:

```sh
shasum -a 256 -c docs/build/reports/2026-11-20-fp-w4x-results-p2-fp-frozen.sha256
shasum -a 256 -c docs/build/reports/2026-11-28-fp-p4c-confirmation-completion.sha256
```

Each line ends in `OK`. The first file is the phase-2 packet behind the
three-harness comparison; the second is the phase-4 confirmation packet.
A changed byte in either file makes its line read `FAILED`.

## 3. Verify what the site was built from

Procedure class: verification. A
[publication record](glossary.md#g-publication-record) pins the exact
files that one part of the public site may show, each by path and
sha256. The publication checker validates every record and its chain of
supersession:

```sh
bash scripts/check-publication.sh
```

It ends with `check-publication: OK`. To see the pins for yourself, hash
each input of the current phase-2 record and compare it with the record:

```sh
python3 - <<'EOF'
import hashlib, json
rec = json.load(open("docs/results/publication/phase-2-2026-12-30.json"))
for i in rec["inputs"]:
    got = hashlib.sha256(open(i["path"], "rb").read()).hexdigest()
    print("ok  " if got == i["sha256"] else "BAD ", i["path"])
EOF
```

Every line starts with `ok`. The [results index](results/README.md#publication)
lists every publication record; replace the file name to check another.

## 4. Rebuild the site data and pages

Procedure class: verification. The site is generated from the committed
site data, and the site data from the pinned records. First check that
the committed site data equals a fresh build:

```sh
python3 scripts/site/build.py --check
```

It reports a clean drift check. Then build the public site twice and
compare the two trees:

```sh
python3 scripts/site/build.py --out target/site-a --profile public
python3 scripts/site/build.py --out target/site-b --profile public
```

Each build prints the number of pages and a `tree sha256`. The two
digests are equal: the build is deterministic.

Last, compare a build with the deployed site. Read the `source commit`
on any page of the [results site](https://stevevitali.github.io/HarnessHarness/),
then run the deploy check at that commit. It builds the public profile
in a scratch worktree of that commit, fetches every file of the
deployed site and compares them byte for byte:

```sh
python3 scripts/site/verify-deploy.py --commit <source commit> --out target/deploy-verify.json
```

It prints `verified` when every file is equal, and writes its record to
`target/deploy-verify.json`. A mismatch prints a refusal, never a pass.
The project commits the same check after each deploy; the record for
the v0.2.0 release commit is
[2026-12-09-deploy-verify-963dde57.json](build/reports/site/2026-12-09-deploy-verify-963dde57.json),
and its `remote_tree_sha256` equals the tree digest your check writes
for that commit. If the site was deployed from a later commit, your
check reads that commit's build instead; later deploys add their records
under [build/reports/site/](build/reports/site/), and the newest one is
the one to compare with.

## 5. Recompute a headline number

Procedure class: recomputation. The phase-2 sentence on the site states
mini-swe-agent's success rate. That rate comes from the packet's
`theta/ppm` value, which is a share in parts per million. The snippet
below recomputes it from the per-attempt outcome record that the packet
names as a source:

```sh
python3 - <<'EOF'
import json
out = json.load(open("docs/build/reports/2026-11-19-fp-w4-outcomes.json"))
mine = [s for s in out["slots"].values() if s["arm"] == "mini-swe-agent"]
passed = sum(1 for s in mine if s["pass"] is True)
pkt = json.load(open("docs/build/reports/2026-11-20-fp-w4x-results-p2-fp-frozen.json"))
ppm = pkt["harnesses"]["mini-swe-agent"]["theta"]["ppm"]
print(passed, "of", len(mine), "attempts passed;",
      "matches the packet" if passed * 1_000_000 == ppm * len(mine) else "DIFFERS",
      "(theta/ppm %d)" % ppm)
EOF
```

It prints the count of passing attempts, the number of attempts and
`matches the packet`. The site's
[phase-2 page](https://stevevitali.github.io/HarnessHarness/phase-2/#result-p2-fp)
shows the same value as a percentage.

## 6. Fetch the dataset at its pinned revision

Procedure class: verification. The sanitized run archive is a public
Hugging Face dataset. The latest publication records pin its revision,
and the dataset scan record lists the sha256 of every file at that
revision. Read both, then fetch one file and hash it:

```sh
python3 - <<'EOF'
import json
pub = json.load(open("docs/results/publication/phase-2-2026-12-30.json"))
scan = json.load(open(pub["dataset"]["secret_scan_ref"]))
want = {f["path"]: f["sha256"] for f in scan["files"]}
print(pub["dataset"]["revision"])
print(want["p4c/2026-11-26-fp-p4c-confirmation.json"])
EOF
curl -sSL "https://huggingface.co/datasets/SteveVitali/harnessharness-archive/resolve/e76a2a77895b32fd154cd3c53b7e24506ff81bfc/p4c/2026-11-26-fp-p4c-confirmation.json" | shasum -a 256
shasum -a 256 docs/build/reports/2026-11-26-fp-p4c-confirmation.json
```

The snippet prints the revision and the expected digest. The two
`shasum` lines print that same digest: the archived copy of the phase-4
confirmation packet equals the committed one. Any other file in the scan
record can be checked the same way; large files are stored with Git LFS
and take longer.

## 7. Recompute the external reference

Procedure class: recomputation. The Hugging Face harness leaderboard
enters the site as an
[external reference](glossary.md#g-external-reference), pinned to one
release by content hashes. Two checks cover it. The first recomputes
every aggregate of the record the site shows from its per-task counts,
offline. That record is a second version of an earlier one and takes its
per-task counts from it, so the second check downloads the board's
pinned files again, checks their hashes and recounts the earlier
record's counts:

```sh
python3 scripts/external/hf_reference_v2.py --check-offline
python3 scripts/external/hf_reference.py --check-online
```

The first ends clean. The second ends clean only while the board still
serves its pinned release. Once the board has moved on, it exits with
status three and prints `unavailable{pinned_bytes_not_served}` with the
newer release it found, rather than computing on other data. The
committed record keeps the pinned files' hashes, so the first check
still covers every aggregate. Our last run of this guide got that
answer: the board had moved to a newer release.
The [external reference page](https://stevevitali.github.io/HarnessHarness/external/)
shows the result, labelled as an external reference from a different
serving setup.

## 8. Replay a run

Procedure class: replay. The offline example EX-01 creates a scripted
run, exports it, verifies the export and admits it for replay in a
second, clean store. No real model is involved. Its test runs every leg:

```sh
cargo test -p hharness --test r5_29 ex01
```

The build takes several minutes the first time; see
[getting started](getting-started.md#how-long-the-first-build-takes) for
measured times. The run ends with `test result: ok`. The
[offline examples](examples.md#ex-01--setup-inspect-replay-verify) page
explains each check, and [inspect a run](inspect-a-run.md) walks through
a recorded trace. The test drives the same `hh-embed/1` calls that
`hh` makes for export, verify and replay, so it needs no installed
binary.

## What reproduction here does not mean

These steps check that the published numbers follow from the committed
records, that the site shows those records unchanged, and that the
archive matches them. They do not re-run the experiments. A fresh run
needs cloud compute, model credit and the operator's authorization, and
it would be a new experiment with its own pre-registration, not a check
of this one. The window setup and driver scripts under
[`scripts/gce-backend/`](../scripts/gce-backend/) and the window records
under `docs/build/reports/` show how each window was set up and run, and
the
[spend summary](build/reports/spend/2026-12-22-spend-summary.json)
records what it cost. A re-run on new hardware or a newer model version
can differ, and the records would not tell you which of the two runs is
right; they tell you exactly what each one did.
