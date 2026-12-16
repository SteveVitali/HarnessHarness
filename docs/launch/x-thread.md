# X thread skeleton

This is the plan of the operator's launch-day X thread, not its text. Each
slot names what its post is for, which claims it may carry, the registered
sentence to quote if it states a result, and the one site chart it attaches.
An agent drafted the thread from this plan; the operator approved it and
posts it ([who writes the posts](README.md)). No slot holds a sentence to
paste.

## Constraints

- The thread has `8` to `10` posts; this skeleton plans nine.
- Each post is at most `280` weighted characters as X counts them (a link
  counts `23`, an attached image nothing). The claims trace counts them:
  `bash scripts/check-claims-trace.sh --surface x=<file>`, posts separated
  by lines holding only `---`; `--render x=<file>` prints each post's
  character and weighted counts.
- Each post attaches exactly one image from the slot's image record, with
  that record's alt text, unedited. The alt text is the chart's own text
  alternative on the site, where the claims trace already reads it, so it
  carries the chart's figures; X does not count it. Its figures are not
  post text: a post states only what its slot's claims allow, and the S4
  post carries the external-reference label for the board's rows its
  image shows.
- The first post says the project is not a leaderboard. The relationship
  to the Hugging Face harness leaderboard is stated by the fourth post.
  The links close the thread.
- A result is quoted in its registered full or short form (see the
  [fact sheet](hn-brief.md#registered-forms)) with its caveat in the same
  post. Claims come only from the fact sheet's
  [claim table](hn-brief.md#claim-table).
- No account of any vendor or project is mentioned with an @; names are
  plain text. At most one project hashtag, at the operator's choice.
- A post that names Claude Code with a result links the
  [disclosure](https://stevevitali.github.io/HarnessHarness/about/#claude-code).

## Slots

Slots are numbered S1 to S9 in posting order. The image column names the
slot's entry (its `slot` number) in the
[kit image record](../build/reports/launch/2026-12-09-kit-images.json):
page URL, selector, commit, deploy record, sha256 and alt text. That record
is the first capture, of 2026-12-09; the record of the images to post (see
[Images](#images)) has the same slots, pages and alt texts.

| Slot | Purpose | Claims | Registered sentence | Site chart | Image record |
|---|---|---|---|---|---|
| S1 | What HarnessHarness is; not a leaderboard; it can be tried offline | K1 | none | (g) pipeline, `/method/` `#fig-pipeline` | S1 |
| S2 | The phase 2 setup | K2 | `cmp.headline.none_separated@1` | (a) dot-and-whisker, `/phase-2/` `#fig-dw-p2` | S2 |
| S3 | The phase 2 result and its power caveat | K3, K4 | `cmp.headline.none_separated@1` (short form) | (c) reliability, `/phase-2/fp/noise/` `#fig-rel-p2` | S3 |
| S4 | How the runs relate to the Hugging Face board; our absolute level is lower | K5, K6 | none (K6 only as the chart shows it, with its label) | (a) with external markers, `/external/` `#fig-ext-p2-10` | S4 |
| S5 | Candidate causes of the lower level, as the record ranks them | K7 | none (descriptive; not causal) | (i) measured shares, `/external/` `#fig-gap-shares` | S5 |
| S6 | The exploration estimate and the held-out result that did not confirm it | K8, K9, K10 | `p4c.exploration@1`, `p4c.not_confirmed@1` (short form) | (d) shrinkage, `/phase-4/` `#fig-sh-p4c` | S6 |
| S7 | The cost observation | K11, K12 | `p4c.cost@1` (short form) | (e) paired readout, `/phase-4/` `#fig-ca-p4c` | S7 |
| S8 | A limit, stated without a number, from the fact sheet's never-stateable list: verdict-level parity of the HIR port is untested, so none is claimed | none | none | (j) parity ladder, `/phase-3/` `#fig-ladder-p3` | S8 |
| S9 | Try it and check us: links | none | none | (b) per-task grid, `/phase-2/fp/tasks/` | S9 |

Slot S9's links: the [repository](https://github.com/SteveVitali/HarnessHarness),
the [results site](https://stevevitali.github.io/HarnessHarness/), the
[write-up](https://github.com/SteveVitali/HarnessHarness/blob/main/docs/results/2026-12-16-first-results.md),
the [reproduce guide](https://github.com/SteveVitali/HarnessHarness/blob/main/docs/reproduce-results.md)
and the [FAQ](https://github.com/SteveVitali/HarnessHarness/blob/main/docs/faq.md).
The write-up link names the undated draft until the launch signature, when
`scripts/launch/date-writeup.sh` rewrites it to the dated file.

## Images

The images are captured from the deployed site after a
`scripts/site/verify-deploy.py` record shows that the deployment is
byte-equal to the site built at a commit; they are not edited and carry no
vendor logo. To make them, and to confirm that a new capture reproduces
the recorded hashes:

```sh
python3 scripts/launch/kit-images.py capture --deploy-verify docs/build/reports/site/<deploy record> --png-dir <dir>
python3 scripts/launch/kit-images.py check docs/build/reports/launch/<kit image record> --png-dir <dir>
```

The images to post are those of the record the launch-gate readout cites,
captured from the deployment of the launch commit. A later deployment needs
no new record while its charts are unchanged.
