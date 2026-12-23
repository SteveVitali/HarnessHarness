# Answer notes

Thirteen questions are likely in the first days after the posts. Each row
gives the facts and sources the operator answers from, the claim ids that
bind any result it touches, the FAQ answer to link, and what not to say.
The rows are not replies: the operator writes every reply in their own
words, and agents never post.

The [FAQ](../faq.md) is the long form and the page to link. A note
carries no claim that its FAQ answer does not carry; if a reply needs a
fact the FAQ lacks, the FAQ is changed first. A number in a reply is a
claim from the [fact sheet's claim table](hn-brief.md#claim-table), quoted
in its registered form with its caveat, or a non-result fact from a row
of the [claims register](../../scripts/claims/register.json) whose record
is committed.

## Notes

| # | Question | Facts and sources | Claims | FAQ answer | Do not say |
|---|---|---|---|---|---|
| A1 | Why are your numbers lower than the HF board's? | HarnessHarness success rates on the matched tasks are lower than the board's. The [gap-analysis record](../build/reports/2026-12-02-gap-analysis.json) lists candidate causes in its own order, descriptive; not causal: our agents reached only package registries; a harness process ran out of memory and was scored as a failure; small-sample uncertainty; the agent time limit was reached more often; for the phase 4 tasks, an HH-native port whose agent had no network; the serving route; harness versions. It rules out verifier timeouts and the number of attempts. The network diagnostic that would test the first cause has not been run. The board's figures appear only as the [external reference page](https://stevevitali.github.io/HarnessHarness/external/) labels them | K5, K6, K7 | [Why are your numbers lower](../faq.md#why-are-your-numbers-lower-than-the-hf-boards) | that the board is wrong; that a cause explains or closes the difference; the verifier time limit, timeouts or the provider's speed as a cause; a subtraction of the board's rate from ours presented as a test |
| A2 | Is this a leaderboard? | Not a leaderboard: HarnessHarness is a measuring instrument that holds the model and tasks fixed and changes one part of the harness; each experiment is pre-registered and reports what its plan allows; no ranks. The phase 2 comparison was planned with near-zero power, so it shows the pipeline working at a small scale, not which harness is stronger | K1, K4 | [Is this a leaderboard?](../faq.md#is-this-a-leaderboard) | any ranking word or order; describing the phase 2 outcome as a draw or as equal performance |
| A3 | Why Rust? | A recorded decision procedure compared ecosystems against weighted criteria and chose a compiled, memory-safe systems language for the kernel ([ADR-0050](../../research/decisions/ADR-0050.md)); the contracts stay language-neutral: a generated TypeScript client speaks `hh-embed/1`, and independent Python and TypeScript implementations replay the conformance corpus | none | [Why Rust](../faq.md#why-rust-and-why-so-much-code-and-so-many-records) | speed or safety claims without a measurement |
| A4 | Why so much code? | Built through many small, gated and recorded tickets, each with its contract, tests and evidence; coding agents carried out the tickets, and the maintainer set each one's scope and passed or held it at its gate; the record is kept so readers can audit how each part was built. The FAQ quotes no line count | none | [Why so much code](../faq.md#why-rust-and-why-so-much-code-and-so-many-records) | a line count (the FAQ carries none: add it there first, from register row NR-01's committed census); that the code was written by hand |
| A5 | Why Ollama Cloud and glm-5.3-flash? | One open model held constant so only the harness changes; the operator funded the runs with Ollama Cloud credit; the HF board also evaluates the model; every call went through the HarnessHarness model proxy, which recorded it; the identity is the provider catalogue's name, not fingerprinted | none | [Why Ollama Cloud](../faq.md#why-ollama-cloud-and-glm-53-flash) | anything about the served weights, quantization or prompt template |
| A6 | What do `withheld{…}` and `unavailable{…}` mean? | Typed absences: `withheld{…}` means the value exists but is not shown here, `unavailable{…}` that the record could not produce it, `refused{…}` that a generator declined because a precondition did not hold; the braces name the reason; the [glossary](../glossary.md#g-withheld) defines each | none | [Refusals and typed absences](../faq.md#why-are-there-so-many-refusals-and-withheld-or-unavailable-tokens) | "missing data"; a guessed value for an absent one |
| A7 | Can I use my own model? | Yes, through a local server implementing the OpenAI-compatible Chat Completions API (`HH_LOCAL_BASE_URL`, `HH_LOCAL_MODEL`); a model that does not produce the expected tool-call shape can end with `format_failure`, an honest outcome recorded in the ledger | none | [Can I use my own model?](../faq.md#can-i-use-my-own-model) | that any model works |
| A8 | Can I add a harness or a variant? | Packaged variants in `plugins/` fill a harness's slots; hosted-participant adapters run the three admitted external harnesses in isolated cells; a new external harness needs an admission record and adapter; the packaged-component route is not open yet ([contributing guide](../../CONTRIBUTING.md#two-routes-that-are-not-open-yet)); open an issue first | none | [Can I add a harness?](../faq.md#can-i-add-a-harness-or-a-variant) | "drop-in"; a date for the closed route |
| A9 | You ran Claude Code on a non-Claude model: is that allowed or endorsed? | Claude Code was run unmodified as published, against a non-Claude model through the model proxy, a use Anthropic does not support; the admission record quotes Anthropic: "Anthropic doesn't support routing Claude Code to non-Claude models through any gateway"; HarnessHarness is not affiliated with or endorsed by Anthropic or the other named projects; names in plain text only; HarnessHarness neither ships nor hosts Claude Code; the [about page](https://stevevitali.github.io/HarnessHarness/about/#claude-code) carries the full disclosure; Pi and Claude Code were not metered | K12 | [Claude Code on a non-Claude model](../faq.md#you-ran-claude-code-on-a-non-claude-model--is-that-allowed-or-endorsed) | a legal conclusion; any suggestion of endorsement or partnership; plans for future use of Claude Code |
| A10 | What did it cost? | Trying it costs nothing beyond your own machine (the offline example and tutorial need no model, key or GPU). The experiments' recorded spend is on the [spend page](https://stevevitali.github.io/HarnessHarness/spend/) from the committed spend summary: model spend from billing, compute as a rate-card estimate, each labelled; Pi and Claude Code were not metered, never shown as zero | K11, K12, K13 | [What did it cost?](../faq.md#what-did-the-experiments-cost-and-what-does-trying-it-cost) | a program total or any spend figure outside the site's pages and the registered forms; a zero for the unmetered harnesses |
| A11 | The live leaderboard shows different numbers | The external reference is pinned to one release of the board, with its date and commit in the [external-reference record](../build/reports/2026-12-05-hf-external-reference.json); the board can re-run trials and correct settings after a release; a later release is shown only when a new record pins it | K6 | [The live leaderboard](../faq.md#the-live-leaderboard-shows-different-numbers-why) | what the board's numbers changed to; that the board changed them to agree or disagree with ours |
| A12 | Was a credential leaked? | Not a credential: the Hugging Face-style token string in some archived trial files is a planted Terminal-Bench 2.1 fixture token defined on purpose by the upstream `sanitize-git-repo` task; nothing was rotated or purged; the dated correction in the build ledger and the [R8.2 run record](../build/runs/R8.2.md) show the check | none | [Was a credential leaked?](../faq.md#was-a-credential-leaked) | "credential" or "secret" for the fixture; that anything was rotated |
| A13 | Does it run on Windows, and is it ready for production use? | Windows is not a release target: the archives cover macOS and Linux because the helper's containment is seatbelt or podman ([ADR-0380](../adr/ADR-0380-l4.5-publish-set-rust-version-v0.1.0-targets-and-docsrs-readiness.md) (c)); WSL is untested; [status and limitations](../status.md) says what is supported and checked | none | [Does it run on Windows?](../faq.md#does-it-run-on-windows) | any production-readiness or staging claim |

## Sources outside the FAQ

The [write-up](../results/2026-12-16-first-results.md) and the
[reproduce guide](../reproduce-results.md) are the longer reading the
notes may link after the FAQ answer. Neither adds a claim that the claim
table does not hold.

## Addenda

Corrections after the launch signature are dated addenda here; the text
above them stays as it was.

### 2026-12-23: row A1, the network diagnostic

Row A1's sentence "The network diagnostic that would test the first cause
has not been run." is out of date: the diagnostic has been run since. Read
it as follows. The pre-registered network-access diagnostic (GAP-DX1) was
run and was inconclusive
([`inconclusive{unresolved_cell}`](../glossary.md#g-inconclusive)). It
compares agents on a restricted network with agents on a wider one. In the
arm with the restricted network, none of the trials of one task could be
graded, so the pre-registered rule refuses to compute the comparison
between the two arms, and the diagnostic establishes no cause. The result is on the
[external reference page](https://stevevitali.github.io/HarnessHarness/external/)
from its frozen
[results record](../build/reports/2026-12-22-gap-dx1-g49-results-disclosed.json),
and the [FAQ answer](../faq.md#why-are-your-numbers-lower-than-the-hf-boards)
carries the same facts. Add to A1's do-not-say list: that the diagnostic
confirmed or ruled out the network restriction as a cause; and the
all-planned bounds stated as an effect, or without the label the site
gives them.
