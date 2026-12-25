# Brief revision test

**Status: fixed before the first run.** Everything under "Fixed before the first run" was committed before any report was written. Results, once there are any, go in `results.md`, and this file does not change.

## Question

In the [decision brief test](../2026-12-24-decision-brief-test/results.md), judges preferred both plain reports to the Mode A brief read alone. They named dense steps that pack in several actions, blocking marks on nearly everything, no table of findings or stages, and remarks about how the reviewers worked. The instructions for the brief were then changed to answer those complaints. [trial.md](trial.md) says how the new text was tried out first.

1. Do judges prefer a brief written under the new instructions to one written under the old?
2. How does a complete Mode A report under the new instructions compare with the plain reports?

## Scenarios

Twenty new ones in [fixtures](../../fixtures/), each run once. The four scenarios of the last test were used to try out the change, so they cannot also test it. One run each on twenty scenarios costs the same as two runs on ten, and keeps the pairs independent, which the scoring needs.

| ID | Task | ID | Task |
| --- | --- | --- | --- |
| H1 | [Payment webhook handler](../../fixtures/h1-payment-webhook.md) | H11 | [Rate limiter for a public lookup endpoint](../../fixtures/h11-rate-limiter.md) |
| H2 | [Proration patch](../../fixtures/h2-proration-patch.md) | H12 | [Patch for the order history page](../../fixtures/h12-slow-query-patch.md) |
| H3 | [Image delivery rollout](../../fixtures/h3-image-delivery-rollout.md) | H13 | [Database restore drill readout](../../fixtures/h13-restore-drill.md) |
| H4 | [Keeping customers' data apart](../../fixtures/h4-tenant-isolation.md) | H14 | [Framework upgrade plan](../../fixtures/h14-framework-upgrade.md) |
| H5 | [Retiring version 1 of the API](../../fixtures/h5-api-retirement.md) | H15 | [On-call change memo](../../fixtures/h15-on-call-change.md) |
| H6 | [Fraud model readout](../../fixtures/h6-fraud-model-readout.md) | H16 | [Short sign-up form readout](../../fixtures/h16-signup-form-test.md) |
| H7 | [Checkout outage review](../../fixtures/h7-checkout-postmortem.md) | H17 | [Password reset specification](../../fixtures/h17-password-reset.md) |
| H8 | [Compute commitment](../../fixtures/h8-compute-commitment.md) | H18 | [Email provider choice](../../fixtures/h18-email-provider.md) |
| H9 | [Support access to customer data](../../fixtures/h9-support-data-access.md) | H19 | [Late usage events](../../fixtures/h19-late-events.md) |
| H10 | [Ending the on-premise edition](../../fixtures/h10-on-premise-edition.md) | H20 | [Log retention proposal](../../fixtures/h20-log-retention.md) |

- **H1 to H10** were written by the session that wrote the new instructions, after the first of the texts in [trial.md](trial.md) and before the later ones. That session knew these scenarios when it made its later changes, so H11 to H20 are the cleaner half.
- **H11 to H20** were written by agents that were not shown the instructions, the change, or the earlier results. They were given a subject and the answer the text should support. The session read them before its last change to the instructions.

[key.md](key.md) says what a sound answer to each looks like. Fresh agents solved every scenario without the key and reached the same verdicts, and the wording was then corrected. The key is not used for scoring.

## Reports

Subjects are `sonnet` at medium effort, as in the earlier records.

| Arm | Report | Count |
| --- | --- | --- |
| P | One agent with the task | 20 |
| M | Three plain drafts merged by a fourth agent | 20 |
| A | A complete Mode A run under the new instructions, report written by its orchestrator | 20 |
| N | From the record of each A run, a fresh agent writes the final report under the **new** instructions | 20 |
| O | From the same record, another fresh agent writes it under the **old** instructions, commit `dcd3883` | 20 |

P and M use the prompts of the [parallel-merge control](../2026-12-24-v3.3.0-parallel-merge-control/harness.md), word for word. N and O use the writing prompt of the [decision brief test](../2026-12-24-decision-brief-test/README.md), word for word.

**The relay for A is new.** In the control, the coordinating session passed each packet and reply by hand. Here a script does it, [relay.sh](tools/relay.sh): the orchestrator and four workers (one for each persona, with Shempomatic there only if the orchestrator calls on it) start together, stay the same agents for the whole run, and wait for each other's files. The script says which file is ready. It moves and changes no content. The [orchestrator](prompts/orchestrator.txt) and [worker](prompts/worker.txt) prompts differ from the control's only in how a file is handed over, and in keeping working files inside the run's folder. If a run stands still for 50 minutes, it is stopped and counts as having no report. The folders for N and O hold the A run's trace, notes, and worker packets and replies, without its report. A file in the A run's `out/` folder is taken as the report or a draft of it, and left out, if its name contains "report" or it has a heading that ends a brief. N and O get the same record and different instructions. Each is still one draft by one agent, so a single pair can differ by chance.

A run is repeated only if it produces no report. A judgment, a list of conditions, or a checker's marks are repeated only if the output is missing or lacks the required form, with the same prompt and files. If a judgment is still missing after one repeat, its pair is a tie. Every repeat is listed.

## Comparisons

| | Pair | What the judge reads | Pairs |
| --- | --- | --- | --- |
| **Primary** | N v O | The brief alone | 20 |
| Guard | N v O | The whole report | 20 |
| Secondary | A v P, A v M | The whole report | 40 |
| Secondary | A v P, A v M | A's brief alone, against the whole plain report | 40 |

"The brief alone" is everything before the first heading that starts with "Part 2" or "Review Record", with nothing removed. A title that only contains those words does not count. If a report has no such heading, its brief-alone pair counts as a tie and is listed.

Each pair is judged in both reading orders by separate judges, 240 judgments in all, with the [paired prompt](../2026-12-24-quality-instrument-pilot/judge-prompt-pair.txt) of the earlier tests. For brief-alone pairs, one sentence of that prompt changes. "They will read the whole report once, carefully, with no other document." becomes "They will read each report once, carefully. A report may point to a record or a second part. The reader can ask for that, so its absence here does not count against the report."

Pair folders carry neutral numbers in a shuffled order from a fixed seed.

## Scoring

- A pair is a win only if both judges choose the same report. Otherwise it is a tie.
- A preference is shown if a two-sided exact sign test over the untied pairs gives p below 0.05. With 20 pairs that takes, for example, 15 wins to 5, or 13 to 3. There is no correction for having six comparisons.
- The host may serve a judge with another model than the one asked for. That judgment counts and is listed, and the counts are also given for the pairs where both judges were the model asked for. A judge is the model asked for only if every reply in its transcript came from that model.
- The N v O counts are also given for H1 to H10 and H11 to H20 apart, and without H2, H3, H12, H14, and H16, whose answer is to go ahead.
- The number of N v O judgments that give a missing record as their main reason is reported. A word search finds the candidates, and they are then read.

## Fidelity check

A brief could win by leaving out what is awkward.

1. Before any N or O report is written, a fresh agent for each A run lists the conditions that its trace, notes, and worker replies hold as blocking. A second fresh agent strikes any that the record does not hold as blocking, or that repeat another entry. The list is then fixed. Part 2 of a report is not the reference, because a condition could be missing from both parts.
2. For each N and O brief, a fresh checker marks every listed condition as stated, partly stated, or not stated. It can stand anywhere in the brief, in any form. If either report of a run has no heading that ends its brief, that run is left out of this check for both, and is listed. The checker is not told which instructions the brief followed.
3. **N is worse if the share of conditions marked "stated" over all its briefs is more than 5 percentage points below O's.**

For each run, one more fresh agent reads the record and both briefs under neutral names, and lists statements that are stronger than the record supports. Those are reported and carry no ruling, because judges did not hold that line steadily in the [pilot](../2026-12-24-quality-instrument-pilot/README.md).

The fidelity results are committed before any judgment is opened.

## What the result leads to

**Keep the new text only if all four hold. Otherwise go back to the old text.**

1. N is preferred when the brief is read alone.
2. O is not preferred when the whole report is read.
3. N is not worse in the fidelity check.
4. On the brief-alone pairs where both judges were the model asked for, N won at least as many as O.

The secondary comparisons change no instruction by themselves. If A's brief alone does better against the plain reports than A's whole report does, that supports giving the record as a separate file, which would need its own test.

Once the items under "Fixed before the first run" are committed, no rule here changes. Anything added later is a follow-up and does not alter the decision.

## Reported but not used

For each brief: word count, number of steps, whether it has a table, and any finding ID, persona name, gate code, or mention of the reviewers or the record before the last line.

## Fixed before the first run

- **Hashes:** [manifest.json](manifest.json) covers the fixtures, both instruction versions, this file, the key, the prompts, and the scripts. `build.py` checks it before every step and stops on a mismatch.
- **Scripts:** in [tools/](tools/). `build.py` makes the folders and the agent jobs, `relay.sh` connects a Mode A run, `models.py` reads the serving model from the transcripts, `audit.py` lists what an agent opened outside its own files, and `fidelity.py` and `score.py` apply the rules above. `selftest.py` tries them on made-up data, including data that must fail or must lead back to the old text. It passed before this was committed.
- **Prompts:** in [prompts/](prompts/), one file for each kind of agent.
- **Models:** `sonnet` at medium effort for P, M, A, N, and O. `claude-opus-5-6` for the agents that list, strike, check, and judge.
- **Seed:** 20261224 for the pairs, 20261225 for the fidelity check.
- **Trial of the new parts:** the relay carried two complete Mode A runs on B1 and D2, with 9 and 12 worker turns. One orchestrator had kept a working file in a folder that parallel runs share, so its prompt now forbids that. The strike prompt was given two lists from the [trial](trial.md) with two planted false entries each. It struck those four and kept the 57 real ones. The overstatement prompt was given two briefs with one planted claim. It found that claim and no other. These runs are not included here.

## Limits

- One session wrote the instruction change, half of the scenarios, and this method, after reading the earlier judges' complaints. A win shows that judges of that kind prefer the new text, not that a human reader would.
- Twenty pairs detect only a strong preference. A change that helps a little will probably be dropped.
- The 5-point fidelity limit is a judgment, not a measured threshold. In the trial the new text was 19 and 15 points ahead.
- The scenarios differ from those of the last test. The A v P and A v M counts cannot be set beside the earlier ones to say that a gap grew or shrank.
- Judges, subjects, and authors are one model family.
- The scenarios are invented, short, and made of text alone.
- N and O are written by fresh agents, not by the orchestrator that ran the review.
