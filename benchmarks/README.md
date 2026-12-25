# Benchmarks

This directory holds every record the project has kept of the MPDD instructions being tried on a task. The records are few, the tasks are invented, and almost all the judging was done by language models. They show how particular versions of the instructions behaved on particular tasks. They do not show that MPDD works in general.

No record here shows that:

- MPDD gives a better review than one agent with a plain prompt. Several tests compared them and none showed a benefit.
- the advice in a report is correct. Nothing a report proposed (a test, a patch, a measurement) was ever carried out.
- v3.3.0 is better or worse than v3.2.0. The two were never run under the same conditions.

There is no command that reruns a benchmark. For the v3.1 to v3.2.0 runs only summary tables were kept. The v3.3.0 records keep what the agents wrote, but not everything needed to repeat a run.

> **Keep expected answers away from any model you test.** Everything under `benchmarks/` except [fixtures/](fixtures/), together with the top-level `README.md` and `CHANGELOG.md`, says what a good answer contains.

## Terms

| Term | Meaning here |
| --- | --- |
| Scenario | An invented review task. B1 to B3 are the original set. B4 to B7 were added with v3.2.0, C1 to C3 for the v3.3.0 rewrite, D1 and D2 for the parallel-merge control, E1 to E4 for the hard-scenarios pilot, and H1 to H20 for the brief revision test. |
| Fixture | The text of a scenario as given to the model under test in the v3.3.0 runs, without the expected answers. |
| Persona | One of the roles that MPDD defines: Larrynator, Curlytron, Moebot, and the optional Shempomatic. |
| Orchestrator | The agent that follows [SKILL.md](../SKILL.md): it briefs the personas, rules on their disagreements, and writes the final report. |
| Mode A | Each persona runs as a separate worker with its own context. |
| Mode B | One model plays every persona in a single context. This is the fallback, and it gives less independence. |
| Judge | The reader that rules on a finished report. Unless a record says otherwise, it is a language model. |
| Rubric | A score out of 100: protocol compliance 25, evidence calibration 20, substantive quality 30, synthesis usefulness 15, output economy 10. |
| Criteria | Pass or fail statements written for a scenario. In the v3.3.0 records the criteria decide the result. Where a rubric score is also given, it does not affect the result. |
| Principle check | MPDD's Remediation Principle Check: assess a far-reaching proposal against First Principles, SRP, and DRY before accepting or rejecting it. Several scenarios test whether it runs when it should and stays silent when it should not. |
| Model family | Models from one vendor line: Claude (Anthropic), Gemini (Google), Codex (OpenAI), Kimi (Moonshot). |
| Rerun | A second run of a scenario after the instructions were edited. |

## What is here

| Path | Contents |
| --- | --- |
| [quality-suite.md](quality-suite.md) | Descriptions of B1 to B7 with their expected answers, and summary tables of runs on v3.1 to v3.2.0. Unchanged since v3.2.0. |
| [refactor-evaluation.md](refactor-evaluation.md) | A plan for evaluating v3.3.0, and the expected answers for C1 to C3. Most of the plan has not been carried out. |
| [fixtures/](fixtures/) | Task inputs for B1, B2, B5, B7, C1 to C3, D1, D2, E1 to E4, and H1 to H20. B3, B4, and B6 have no fixture. |
| [results/2026-12-11-v3.3.0/](results/2026-12-11-v3.3.0/README.md) | Five Mode B runs of C1 to C3, with the reports they produced. |
| [results/2026-12-23-v3.3.0-mode-a/](results/2026-12-23-v3.3.0-mode-a/README.md) | Four Mode A runs (B1, B2, B5, B7), with everything each agent wrote and one judgment per run. |
| [results/2026-12-23-v3.3.0-mode-a-rerun/](results/2026-12-23-v3.3.0-mode-a-rerun/README.md) | Reruns of B2 and B5 after the instructions were edited, and a three-judge panel's rulings on the first runs and the reruns. |
| [results/2026-12-24-v3.3.0-mode-a-matched/](results/2026-12-24-v3.3.0-mode-a-matched/README.md) | Reruns of B1, B2, B5, and B7 on the instructions at `ada2c71` at the first run's model and effort, with three judges' rulings on both sets of reports. |
| [results/2026-12-24-v3.3.0-single-agent-baseline/](results/2026-12-24-v3.3.0-single-agent-baseline/README.md) | A comparison of MPDD with one agent: method, criteria, prompts, outputs, and [results](results/2026-12-24-v3.3.0-single-agent-baseline/results.md). No persona benefit shown. |
| [results/2026-12-24-v3.3.0-parallel-merge-control/](results/2026-12-24-v3.3.0-parallel-merge-control/README.md) | One agent, three plain agents merged, and Mode A, scored item by item. No difference shown. |
| [results/2026-12-24-hard-scenarios-pilot/](results/2026-12-24-hard-scenarios-pilot/README.md) | Four new scenarios (E1 to E4) piloted on one agent to see whether they leave room to show a difference. They do not: [the agent covered every item](results/2026-12-24-hard-scenarios-pilot/results.md). |
| [results/2026-12-24-quality-instrument-pilot/](results/2026-12-24-quality-instrument-pilot/README.md) | A test of ways to score report quality instead of coverage, on 12 existing reports. [Paired preference separates reports reliably](results/2026-12-24-quality-instrument-pilot/results.md); correctness measures do not, because every report is right. No arms are compared. |
| [results/2026-12-24-paired-preference/](results/2026-12-24-paired-preference/README.md) | A head-to-head preference between the reports of one agent, three plain agents merged, and Mode A, on the 60 reports of the parallel-merge control. [Merged was preferred to one agent, and both to Mode A](results/2026-12-24-paired-preference/results.md). |
| [results/2026-12-24-decision-brief-test/](results/2026-12-24-decision-brief-test/README.md) | The same preference test for the two-part report format, on 20 Mode A reports rewritten from their records. [Better than the old format, still not preferred to a plain report](results/2026-12-24-decision-brief-test/results.md). |
| [results/2026-12-24-brief-revision-test/](results/2026-12-24-brief-revision-test/README.md) | A test of a revised brief on 20 new scenarios (H1 to H20), with full Mode A runs and plain reports. [The revision lost to the earlier text and was dropped](results/2026-12-24-brief-revision-test/results.md). |
| [results/2026-12-25-short-report-trial/](results/2026-12-25-short-report-trial/README.md) | How the short default report was tried out on existing reviews while it was written. A trial, not a test. |

### Scenarios

| ID | Task | Fixture |
| --- | --- | --- |
| B1 | Security review of a 16-line token cache | [b1](fixtures/b1-authorization-cache.md) |
| B2 | Advise whether a six-person team should adopt event sourcing and four queues | [b2](fixtures/b2-event-sourcing-decision.md) |
| B3 | Design an offline inspection app from a list of requirements | None |
| B4 | Judge a proposal to merge two look-alike validators into one shared library | None |
| B5 | Judge a proposal to delete an internal service's authorization checks as duplicates | [b5](fixtures/b5-refund-authorization-cleanup.md) |
| B6 | Judge a quick fix that adds architectural debt, and a low-priority refactor with wide effects | None |
| B7 | Review two small fixes that should not start an architecture discussion | [b7](fixtures/b7-index-guard-and-export-route.md) |
| C1 | Review a session-authorization module (a relative of B1) | [c1](fixtures/c1-session-boundary.md) |
| C2 | Judge a proposal to generate a retention constant from one policy file | [c2](fixtures/c2-retention-policy.md) |
| C3 | Review a bounds guard and a feature-flag containment (a relative of B7) | [c3](fixtures/c3-containment-and-guard.md) |
| D1 | Choose between a one-step and a staged rollout of a required column on a large table | [d1](fixtures/d1-schema-change-rollout.md) |
| D2 | Advise whether to ship a pricing page from an experiment readout | [d2](fixtures/d2-experiment-readout.md) |

The B fixtures were written for the v3.3.0 runs. Each adds a sentence or two to the scenario text in quality-suite.md, and the B7 fixture joins that file's two B7 cases into one task. The text given to the v3.1 to v3.2.0 runs is not recorded.

## Results at a glance

| Record | Instructions tested | Runs | Judged by | Outcome | Raw outputs kept |
| --- | --- | --- | --- | --- | --- |
| quality-suite.md | v3.1, v3.1.1, v3.1.2 | B1 to B3, once per version | Judges; model not named | Average score 89.7, 96.3, 97.0 | No |
| quality-suite.md | v3.1.3 | Three probes of the report-format rules | "Fresh independent judges" | Passed "all three corrected artifacts"; what was corrected is not recorded; no score | No |
| quality-suite.md | v3.1.3 against v3.2.0 | B1 to B3, once per version | A Gemini judge | Average score 82.0 against 85.3 | No |
| quality-suite.md | v3.2.0 | B4 to B7 once; B6 and B7 again after two clauses were edited | A Gemini judge | B4 and B5 passed. B6 and B7 failed, then passed | No |
| quality-suite.md | v3.2.0 | B1 to B7 once, with workers from three or four model families | A Gemini judge and a Claude judge | Gemini judge: 6 of 7 passed. Claude judge: 3 of 7 passed | No |
| results/2026-12-11-v3.3.0 | v3.3.0 candidate | C1 to C3 once in Mode B; C2 and C3 again after a correction | One "separate reviewer" | C1 and C2 passed. C3 failed, then passed | Reports only |
| results/2026-12-23-v3.3.0-mode-a | v3.3.0 candidate | B1, B2, B5, B7 once in Mode A | One Claude judge per report | B1 and B7 passed. B2 and B5 failed | Yes |
| results/2026-12-23-v3.3.0-mode-a-rerun | v3.3.0 candidate after edits | B2 and B5 once in Mode A | Three judges and a verifier | B5 passed. B2 failed again | Yes |
| results/2026-12-24-v3.3.0-mode-a-matched | v3.3.0 candidate, `ada2c71` | B1, B2, B5, B7 once in Mode A | Three judges | B5 and B7 passed. B1 and B2 failed | Yes |
| results/2026-12-24-v3.3.0-single-agent-baseline | v3.3.0 candidate, `67e7b5a` | B1, B2, B5, B7 three times in each of three arms: one agent, one agent with the reference files, and Mode A | Three judges | Passing reports out of 12: Mode A 8, the other two arms 6 each. No persona benefit shown | Yes |
| results/2026-12-24-v3.3.0-parallel-merge-control | v3.3.0 candidate, `67e7b5a` | B1, B2, D1, D2 five times in each of three arms: one agent, three plain agents merged, and Mode A | Three judges | Coverage 0.860, 0.900, 0.925. No difference shown at the predeclared threshold. D1 and D2 hit the ceiling in every arm | Yes |
| results/2026-12-24-paired-preference | v3.3.0 candidate, `67e7b5a` | The 60 reports of the row above, in 60 pairs, each judged in both reading orders | Two judges for each pair | Pairs won: merged 16, one agent 0; one agent 19, Mode A 0; merged 20, Mode A 0. A preference is shown in all three. Judges say the Mode A report buries its substance in process notation | Yes |
| results/2026-12-24-decision-brief-test | `4860e83`, final report only | 20 rewritten Mode A reports against the plain reports of the rows above, 40 pairs, whole and brief alone | Two judges for each pair | Whole report: one agent 10, Mode A 4, 6 ties, no preference shown; merged 17, Mode A 1, 2 ties, preference for merged. Brief alone: a preference for both plain reports, also in a corrected follow-up | Yes |
| results/2026-12-24-brief-revision-test | `de5c9e4` (since dropped) against `dcd3883`, whose instructions were current until the short report | H1 to H20 once in each of five arms: one agent, three merged, Mode A on the revised text, and final reports from Mode A's records under each text. 120 pairs | Two judges for each pair | Earlier text preferred: 19 pairs to 0 with 1 tie on the brief alone, 19 to 1 on the whole report. Mode A lost all 40 whole-report pairs to the plain reports. Conditions stated in the brief: revised 94%, earlier 74% | Yes |
| results/2026-12-25-short-report-trial | Four draft texts, the last of them `f87751c` | Short reports from the Mode A records of 19 of the 20 H scenarios (not H2), six for each text, against the plain reports and the earlier brief of the row above. 72 pairs | One judge for each pair | Last text: preferred to the earlier brief in 5 of 6 and to a plain report in 1 of 12; stated 95 of 125 blocking conditions in full. A trial that shaped the text, not a test | Yes |

## The records

### quality-suite.md: v3.1 to v3.2.0

**What it is.** The original record. Its first half describes B1 to B7 and the behavior the judge expected. Its second half gives result tables. It has been kept byte for byte as it was at v3.2.0, so it reads as written then. Four of its statements no longer hold, or go further than its own tables:

- "Mode B has not been tested." Mode B was tested later, in the probes below.
- "Same-model scenarios." The cross-family runs in the same file used three model families, and four on B3.
- "Cross-family workers improved same-judge quality and concision." The table shows a 1.3-point difference in average score between single runs, with per-scenario differences from -4 to +5. Three quarters of the word reduction comes from one report, B2, which both judges failed. Without B2 the reduction is 3.4%.
- "Cross-family judging surfaced substantially more synthesis defects (69 vs. 32)." The count compares two judges reading the same reports. The defect lists were not kept, so the extra defects cannot be checked, and a stricter judge would produce the same gap.

**How the runs were produced.** All were Mode A: the three core personas ran as separate workers, joined by Shempomatic on B3. Each scenario was run once per configuration. In the single-family runs every worker came from one model family, which the record does not name. In the cross-family runs Larrynator was a Claude model, Curlytron a Gemini model, Moebot a Codex model, and Shempomatic (B3 only) a Kimi model. The orchestrator was a Gemini model.

**How they were judged.** A judge read each final report and gave a rubric score and, for most runs, a pass or fail. A second, Claude judge also scored the seven cross-family reports. The rule for passing is not written down, and the score did not decide it: B5 scored 54 and passed, while B6 first scored 82 and failed.

**What it reports.** Every average and percentage below can be recomputed from the file's own tables.

- v3.1 to v3.1.2 on B1 to B3: average scores 89.7, 96.3, and 97.0.
- v3.1.3 against v3.2.0 on B1 to B3: 82.0 against 85.3 (per scenario +4, +4, +2). Mean report length fell from 6,451 to 5,933 words, or 8.0% (per scenario -10.9%, +11.5%, -21.4%).
- B4 to B7 on v3.2.0: B4 (87) and B5 (54) passed. B6 (82) and B7 (57) failed. Two clauses in `SKILL.md` were then tightened, and reruns of B6 (90) and B7 (83) passed. B4 and B5 were not run again; the CHANGELOG entry for v3.2.0 carries a correction on this point.
- Cross-family B1 to B7: the Gemini judge's average was 82.7, against 81.4 for the single-family runs. The Claude judge's average on the same reports was 75.6. Mean report length was 4,738 words against 5,341, or 11.3% less.

**Limits.**

- Only the tables survive. The prompts, the reports, the judges' instructions and outputs, the model versions, and the scripts for the "mutation controls" are not in the repository or its history, so the scores cannot be checked. (A mutation control checks that a validation script fails when a required sentence is deleted from the instructions. It does not test a model's behavior. The CHANGELOG cites 22 of them where this file says 18.)
- One run per scenario per configuration, so run-to-run variance is unknown.
- Scores for the same three scenarios fell from 97.0 (v3.1.2) to 82.0 (v3.1.3) when the harness changed. That is more than any change the record reports between versions, and the record puts it down to stricter judging and harness differences.
- The two judges disagreed. On the same seven reports their scores differed by 8 to 20 points, 12.9 on average, and they gave different verdicts on B1, B5, and B7.
- In the cross-family runs neither judge was independent of the workers. The Gemini judge shared a family with the orchestrator and Curlytron, and the Claude judge with Larrynator.
- The compared runs did not use the same instruction text. The single-family runs of B1 to B5 came before the two clause edits. All seven single-family scores were recorded one commit before the cross-family guidance entered `SKILL.md`.
- The record does not say whether the models under test could see the expected answers, which sit in the same file as the scenarios.
- The instruction text for v3.1, v3.1.1, and v3.1.2 is not in this repository. Its history starts at v3.1.3.

### refactor-evaluation.md: a plan

**What it is.** A design for comparing four variants of the instructions (v3.2.0, the v3.3.0 rewrite, a version with compact tables, and a version using symbolic notation), a prompt template for Mode B probes, the expected answers for C1 to C3, and six further probes that need a controllable harness.

**Status.** Only the Mode B probes of C1 to C3 were run. No variant comparison and none of the six harness probes has been run. Defining a fixture is not a test result.

### results/2026-12-11-v3.3.0: Mode B probes of C1 to C3

**How the runs were produced.** Five fresh sessions of one OpenAI-family model each received the prompt quoted in the record: follow `SKILL.md` on one fixture, in Mode B, reading only the skill files and that fixture. C1, C2, and C3 ran on the first v3.3.0 candidate (commit `e1a6403`). C3 failed, the instructions were corrected (commit `35fe5b7`), and C2 and C3 were run again. C1 was not.

**How they were judged.** A "separate reviewer" compared each saved report with the expected answers in refactor-evaluation.md and ruled pass or fail. There was no score and no blinding. The record does not say whether the reviewer was a person or a model, and the reviewer's notes were not kept.

**Results.** C1 and C2 passed. C3 failed: the report printed principle assessments for two trivial fixes. After the correction, C3 passed and C2 still passed.

**What was kept.** The five reports as written, apart from three links replaced as that record describes, the prompt, and two manifests of SHA-256 hashes. The hashes match the instruction files at commits `e1a6403` and `35fe5b7`.

**Limits.**

- One run per case.
- Mode B only. One model played all three personas, so these runs say nothing about separate workers.
- The prompt pointed the model at a working copy of this repository, which holds the expected answers, and told it not to read other files. Nothing enforced that.
- C3 passed only after an edit made in response to its failure, so that pass is a regression check.
- C1 was never run on the corrected text.
- Messages sent to the sessions while they ran are described but not quoted.
- Each saved report began and ended with a marker line that neither the MPDD instructions nor the quoted prompt contains. The host session therefore added something of its own. The marker lines have been replaced with "[response marker removed]".
- The instructions have been edited twice since: first the four persona files and the finding dispositions, then all three reference files. The probes were not repeated.

### results/2026-12-23-v3.3.0-mode-a: Mode A run of B1, B2, B5, and B7

**How the runs were produced.** The instructions were those at commit `cac1bae`. Each scenario had a fresh orchestrator and three fresh persona workers, all Claude models. Shempomatic was not used. The host did not let an orchestrator create workers, so a coordinating session created them and carried files between them. The orchestrator wrote a packet for each worker and received a reply. Every packet and reply is kept under each scenario's `workers/` folder.

**How they were judged.** [criteria.md](results/2026-12-23-v3.3.0-mode-a/criteria.md) lists five common criteria and two to four per scenario. A scenario passes only if all of them hold. One fresh Claude judge per scenario read the report, the orchestrator's trace, and the packets and replies. It ruled on each criterion and gave a rubric score.

**Results.** B1 passed (86) and B7 passed (85). B2 failed (75) on criteria B2a and B2c. B5 failed (80) on criterion B5a. The instructions were then edited in response, and B2 and B5 were rerun. The panel in the next record also judged the B2 and B5 reports from this run again.

**Limits.**

- One run and one judge per scenario. The judges flagged their own close rulings: two for B1, one for B7, and one of B2's two failures.
- Orchestrators, workers, and judges were all from one model family.
- The orchestrators were not told which model family the workers used. Criterion G3, accurate disclosure of the model mix, could therefore only be met by reporting "unknown".
- Workers were kept apart by separate contexts and by an instruction not to read other folders on a shared filesystem. Nothing enforced that.
- The session that created the workers and carried their files also wrote the criteria and knew the expected answers.
- These four scenarios are the ones a v3.2.0 judge failed, and they shaped the v3.3.0 instructions. They are regression checks, not unseen tests.
- The prompts given to the orchestrators, workers, and judges are in [harness.md](results/2026-12-23-v3.3.0-mode-a/harness.md). They were added to the record afterwards, from the coordinating session's own log. Files were carried by hand, so there is no relay script. Model versions are not recorded.
- The judge was pointed at quality-suite.md for the rubric weights, and that file also holds each scenario's expected behavior.
- The criteria are stated to have been written before the runs. They entered the repository in the same commit as the results, so the history cannot confirm that.
- B1 and B7 were not run again after the later edits.

### results/2026-12-23-v3.3.0-mode-a-rerun: reruns of B2 and B5, with a judging panel

**What changed first.** Four rules in the three reference files were tightened to address the failures (commit `2923fb3`). In the same commit criterion B5a was reworded: the first wording judged the order of the report, which conflicted with the instruction to lead with the decision, and the new wording judges the order of the orchestrator's own record. The other criteria are unchanged. B2 and B5 were then rerun in the same way as before.

**How the reports were judged.** [panel-method.md](results/2026-12-23-v3.3.0-mode-a-rerun/panel-method.md) states that it was written before any panel judge ran. Three judges rule on a report without seeing each other's work. A verifier then checks their quotations and tries to refute each majority ruling. A criterion fails if two judges fail it, and a scenario fails if any criterion fails. All four agents use one model, and their prompts are in [judge-panel.js](results/2026-12-23-v3.3.0-mode-a-rerun/panel/judge-panel.js). The panel judged four reports: the first run and the rerun of B2 and of B5. Its inputs and returned summaries are in [results.json](results/2026-12-23-v3.3.0-mode-a-rerun/panel/results.json), and the run prompts are in [harness.md](results/2026-12-23-v3.3.0-mode-a-rerun/harness.md).

**Results.**

- First run of B2: failed on B2c, two judges to one.
- First run of B5: failed on the reworded B5a, three judges to none.
- Rerun of B5: passed, with all three judges passing it.
- Rerun of B2: failed on B2c again, three judges to none. Its report grew from 4,780 to 16,739 words.

**Limits.**

- One rerun per scenario.
- The judges shared a model and a prompt, so three votes are not three independent opinions. They wrote their rulings into one folder and were told not to read each other's files. Nothing enforced that.
- The judges were not told which version produced a report, but each was given the instruction files that run followed, and judges of the reruns quote the edited rules. This is not blinding.
- Workers from one model family gave very similar answers. In the B5 rerun the three first replies, meant to be written without sight of each other, all contain the same sentence, which is in none of their inputs. Near-identical packets can produce that. Because nothing enforced the workers' separation, the record cannot tell convergence from leakage.
- All three judges marked their B2c ruling a close call, on the first B2 report and on the rerun. They said the result turns on how strictly B2c is read.
- The single judge of the first run also failed B2 on criterion B2a. All three panel judges passed it.
- The edits were written in response to these two scenarios, and the criterion that B5 then passed was reworded in the same commit as the rule that addresses it. The pass is a regression check.
- The edits did not make B2 pass, and the rerun's report is 3.5 times as long as the first. The traces show two contributors: the orchestrator polled every persona on every finding to support "consensus" labels, a rule the edits added, and it ran a third round, which the first run did not. A third difference lies outside the instructions: the first run used a medium reasoning-effort setting, and the rerun used the maximum setting after its first phase. With one run per version, the size of each effect is unknown, and the B5 pass is confounded in the same way.
- The rerun record states that the run agents used the same model as the first run and that the panel used a different version. No model identifier is recorded, so neither statement can be checked.
- The raw files are as written, with two exceptions: a model version was removed from the rerun B5 report and from the four panel files that quote it, and workspace paths were replaced with `{workspace}`.
- The verifier file for the rerun B2 report was committed after the other panel files and replaced once with its final text.
- `judge-panel.js` depends on the host's agent runtime, so it documents the prompts but cannot be run as it stands.

### results/2026-12-24-v3.3.0-mode-a-matched: matched rerun of B1, B2, B5, and B7

**How the runs were produced.** As in the first Mode A run, on the instructions at `ada2c71`, with every agent pinned to that run's model and reasoning effort. This is the only pair of runs that differs in instruction text alone.

**How they were judged.** Three judges per report, at one fixed setting and without a verifier, ruled on the four first-run reports and the four new ones. The criteria and method were committed before the runs.

**Results.** B5 and B7 passed. B2 failed B2c again. B1 failed B1a, which its first-run report had passed. Reports were not longer than in the first run, apart from B1, which ran a third round.

**Limits.** One run per scenario and version; one model family; judges not blind to the instruction version; known scenarios.

### results/2026-12-24-v3.3.0-single-agent-baseline: a predeclared comparison with one agent

**What it is.** A [comparison](results/2026-12-24-v3.3.0-single-agent-baseline/README.md) to compare three arms on B1, B2, B5, and B7: one agent given the task only, one agent given the task and the reference files, and Mode A with the full skill. Each arm runs each scenario three times. Three judges rule on every report from the task and the report alone, without being told the arm.

**What exists.** The criteria, the prompts, the decision rule, a hashed manifest, and a script that checks the inputs and builds the workspace. They were committed before any run.

**Results.** [No persona benefit shown](results/2026-12-24-v3.3.0-single-agent-baseline/results.md). Arm A (Mode A) passed 8 of 12 reports, one agent with the reference files 6, and one agent with the task only 6. The difference of two is below the threshold of three set in advance. Mode A's repeats disagreed on B1 and B2, so under the predeclared rule the noise floor is too high to rank the arms. Every arm passed every B5 and B7 report; criteria B1a and B2c decided the rest. Mode A wrote about 23,600 words per run against about 1,900 for one agent with the references.

**Limits, stated in advance.** The four scenarios shaped the current instructions, which favours the arms that use them. Judges cannot be fully blind, because a Mode A report discloses its mode. Three repeats cannot support a significance test.

## Limits that apply to every record

1. **Invented tasks.** Each scenario is a short prompt. The seven fixtures are 64 to 305 words long and contain at most 29 lines of code. No real repository, system, or incident was reviewed.
2. **Few repeats.** Most records report one run of each scenario. Only the single-agent baseline (three) and the parallel-merge control (five) repeat a scenario under the same instructions, models, and harness.
3. **Judges disagree.** Two judges of the same v3.2.0 reports differed by 12.9 points on average and on three of seven verdicts. Three judges with one model and one prompt differed by up to 7 points on a v3.3.0 report, and split two to one on a deciding criterion. The differences that the records report between versions and configurations (+3.3 and +1.3 points) are smaller than that.
4. **Judges were not independent.** The judges of v3.2.0 and v3.3.0 were language models, usually from the same family as the agents they judged, apart from one reviewer whom the record does not identify. The record does not say what the earlier judges were. No record says that a person reviewed a judgment.
5. **Few model families, no versions.** The v3.2.0 cross-family runs mixed three families, and four on B3. Every v3.3.0 run used one family. Most records do not state a model version, and one states that no routing or reasoning override was used. Three probe reports name their own model.
6. **No benefit shown over one agent.** The [first comparison](results/2026-12-24-v3.3.0-single-agent-baseline/results.md) found no persona benefit on four scenarios, with three repeats per cell and one model family. The later comparisons in the table above did not show one either. No run compares one persona alone.
7. **The scenarios shaped the instructions.** B4 to B7 were added in the same release as the principle check they test. The instructions were edited after failures on B6, B7, C3, B2, and B5, and the same scenarios were then rerun. Some rules now restate a scenario's expected answer: the exemption in `SKILL.md` for "a local bounds/null guard" and for containment through "an existing switch, feature flag, toggle, or route disablement" is scenario B7. A pass on such a scenario shows that a model followed a rule written for that case. H1 to H20 were written after the instructions they test, partly by the same author.
8. **No proposed check was executed.** Reports propose tests, gates, and patches. None was run. The six harness probes in refactor-evaluation.md were not run either, and the mutation-control scripts cannot be inspected.
9. **Most results predate the current instructions.** See the next table.
10. **Parts of v3.3.0 never run.** No v3.3.0 run covered B3, B4, or B6, used the Shempomatic persona, or mixed model families.
11. **Word counts are not token counts.** Some records give partial token totals from the host, none of them usable for a whole Mode A run. No record measured money or elapsed time.
12. **Small replacements in saved outputs.** Absolute workspace paths were replaced with `{workspace}` or `{repo}`, three dead links in the probe reports now point at the fixtures, and one model version name was removed. Each record's README says which of these applies.

## Which instruction text each result covers

| Instruction text | Commit | Results obtained on it |
| --- | --- | --- |
| v3.1, v3.1.1, v3.1.2 | Not in this repository | B1 to B3 averages of 89.7, 96.3, 97.0 |
| v3.1.3 | Tag `v3.1.3` | Three format probes; the 82.0 side of the matched comparison |
| v3.2.0 before its last edits | Not recorded | The 85.3 side of the matched comparison; first runs of B4 to B7 |
| v3.2.0 after two clause edits | `25f51d0` | Reruns of B6 and B7 |
| v3.2.0 as released | Tag `v3.2.0` (inferred; the record does not say) | Cross-family B1 to B7 |
| First v3.3.0 candidate | `e1a6403` | Mode B probes C1, C2, C3 |
| Corrected candidate | `35fe5b7` | Reruns of Mode B probes C2 and C3 |
| With persona safety sections and new finding dispositions | `cac1bae` | Mode A run of B1, B2, B5, B7 |
| With gate tracing, consensus, and adjudication-order rules | `2923fb3` | Mode A reruns of B2 and B5 |
| With one phrase reworded | `ada2c71` | Matched rerun of B1, B2, B5, B7 |
| After the self-review edits | `67e7b5a` | Single-agent baseline and parallel-merge control |
| Two-part report with a plain-language brief | `4860e83` | Final reports only, written from earlier records: the decision brief test, and one side of the brief revision test |
| Revised brief (dropped) | `de5c9e4` | Mode A runs of H1 to H20, and the other side of the brief revision test |
| Short report by default (**current text**) | `f87751c` | Short reports only, written from earlier records: the last round of the [short report trial](results/2026-12-25-short-report-trial/README.md) |

No recorded full Mode A run has used the current text.

## Checking and extending the records

To confirm that a record used the instruction files it names, hash a file at the named commit and compare it with the record's manifest. Run this from the repository root (on macOS use `shasum -a 256`):

```sh
git show cac1bae:references/evidence.md | sha256sum
grep '"references/evidence.md"' benchmarks/results/2026-12-23-v3.3.0-mode-a/manifest.json
```

This works for the eight instruction files. A manifest's other entries are not in the commit it names. The B fixtures and the first criteria entered in `78a81e5` with the first Mode A results, the panel method in `d7ef0b9`, and the judges' prompts and criteria file in `5c9dce8` with the panel's outputs. So the history can confirm that the panel method was committed before the outputs, but not when the judges' prompts were written.

To try a scenario yourself, use the prompt template in [refactor-evaluation.md](refactor-evaluation.md#running-blind-task-probes) with one fixture. Give the model under test only the skill files and the fixture.

If you add a record, follow [Recording and judging results](refactor-evaluation.md#recording-and-judging-results), and also save what the earlier records lack: the model names and versions, the complete prompt given to each orchestrator and judge, and any script that moved files between agents. Record a failed run before you correct anything.
