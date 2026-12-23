# Courtesy note to the Hugging Face harness leaderboard's author

Before any public post, the operator sends, or decides not to send, a
private note to the author of
the [HF harness leaderboard](https://huggingface.co/spaces/joelniklaus/harness-leaderboard),
Joel Niklaus, telling him how HarnessHarness uses the board's public data
and inviting corrections. This file lists what the note must say, with the
facts to say it from, and what it must not do. The operator writes the
note in their own words.

## Channel and timing

- A private email or direct message from the operator, sent at least `72`
  hours before the first public post, so the author is not surprised by
  it. A public discussion on the board's Space is the fallback if no
  private route works.
- The operator may decline to send it. Either way, HUMAN-H24 records the
  send (date and channel, nothing more) or the decision not to send.
- If the author's reply identifies an error in our record, the posts wait:
  the claims trace and the record are checked again, and the correction
  follows the [triage runbook's correction protocol](triage.md#correcting-a-published-number-or-wording).

## What the note must contain

1. **The board, the release and the files.** The board, by name and URL;
   release v0.1.12 of 2026-11-28 (Space commit `ea66bea761dd`); and the six
   `trials.csv` files read from its results bucket, each pinned by sha256
   in our [external-reference record](../build/reports/2026-12-05-hf-external-reference.json):

   | File | sha256 |
   |---|---|
   | `results/mini-swe-agent/GLM-5.3-Flash_high/terminal-bench-2.1/trials.csv` | `e98689741f075417b0960762545a0162d402aabe67461c7e995c06cf6e8dfeaf` |
   | `results/mini-swe-agent/GLM-5.3-Flash_low/terminal-bench-2.1/trials.csv` | `f93f6fab8d8318eb4b42f2c1056cad36e84dbaada8eb446a632fe723daaed476` |
   | `results/pi/GLM-5.3-Flash_high/terminal-bench-2.1/trials.csv` | `256324b0986b455e07bbef1b398153270e55ea4a6b15a47d2e760c953c559a5e` |
   | `results/pi/GLM-5.3-Flash_low/terminal-bench-2.1/trials.csv` | `3d4c6117b43711f17fca8e3dbfe0352664f4803cb1d4a64906224a0f4b562ddb` |
   | `results/claude-code/GLM-5.3-Flash_high/terminal-bench-2.1/trials.csv` | `64456ca65350400db16c84fe9c8c2edc55ac71b279fb0a848d7c5ffecb211315` |
   | `results/claude-code/GLM-5.3-Flash_low/terminal-bench-2.1/trials.csv` | `b088bd32b6d27c84f9c317ccdc50a88c3501823df81d8a5ce2fac83b86d03e8f` |

2. **Derived use only, with attribution.** HarnessHarness commits only
   derived per-task counts and rates computed from those files, never the
   raw rows, and every page that shows them carries the attribution line
   the record holds: the board's name, its author, the release, its date
   and the board's URL. The bucket's data states no licence, so we keep to
   derived values; ask about a data licence only if the operator decides
   to commit raw rows (the default is not to ask).
3. **Phase 2 is not a re-run of the board.** Phase 2 ran three harnesses
   that the board also evaluates (mini-swe-agent, Pi and Claude Code), with
   the same model, on ten of the same Terminal-Bench 2.1 tasks, inside
   HarnessHarness: a different serving setup, a restricted network, five
   attempts per task rather than three, and our own harness versions. It
   is a separate measurement shown beside the board's figures, each
   labelled as external.
4. **Our levels are lower, and what we know about why.** Our success rates
   on the matched tasks are lower than the board's. Link the site's
   [external reference page](https://stevevitali.github.io/HarnessHarness/external/)
   and the [gap-analysis record](../build/reports/2026-12-02-gap-analysis.json):
   its candidate causes are ranked and labelled descriptive; not causal,
   and the network diagnostic that would test the first cause has not
   been run.
5. **An invitation to correct us, and how a correction lands.** Ask the
   author to tell us anything the record gets wrong about release v0.1.12
   or the board's method. A correction lands as a new dated record that
   names the one it supersedes; the old record is never edited, and the
   site and write-up say what changed.

The note may also carry the optional word to the Terminal-Bench
maintainers about the `sanitize-git-repo` task's planted fixture token
appearing in our public trial archive (an optional item of HUMAN-H24), framed as the
[FAQ](../faq.md#was-a-credential-leaked) frames it: a deliberate fixture
in the upstream task, not anyone's secret.

## What the note must not do

- Ask for an endorsement, a link, a mention or any joint promotion.
- Rank harnesses, judge the board's quality or method, or suggest that the
  board should change.
- State any result figure (a success rate, a difference, an interval or a
  spend) outside the [fact sheet's claim table](hn-brief.md#claim-table)
  and its caveats; the board's own figures are cited only as the site shows
  them. The release, its date, the file hashes and the setup facts above
  (task and attempt counts) are facts of the record, not results.
- Describe our runs as checking, testing or reproducing the board's
  results.

Before sending, the operator can run the claims trace over their text as a
generic post (`bash scripts/check-claims-trace.sh --surface post=<file>`).

## Addenda

Corrections after the launch signature are dated addenda here; the text
above them stays as it was.

### 2026-12-23: the fourth item, the network diagnostic

The note was not sent: the operator declined it at HUMAN-H24 on
2026-12-15. The last clause of the fourth item, that the network
diagnostic that would test the first cause has not been run, is out of
date. If a note is ever sent, the fourth item ends instead as follows. The
pre-registered network-access diagnostic (GAP-DX1) has been run and was
inconclusive
([`inconclusive{unresolved_cell}`](../glossary.md#g-inconclusive)): in the
arm with the restricted network, none of the trials of one task could be
graded, so the pre-registered rule refuses to compute the comparison
between the two arms. It establishes no cause, and its result is on the
[external reference page](https://stevevitali.github.io/HarnessHarness/external/),
from its frozen
[results record](../build/reports/2026-12-22-gap-dx1-g49-results-disclosed.json).
