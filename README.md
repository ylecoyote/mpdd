# MPDD

![MPDD, Multi-Perspective Deep Dive: three overlapping circles labeled Analytical, Lateral, and Skeptical. Three viewpoints challenge each other and produce one prioritized, evidence-backed report.](docs/assets/social-preview.png)

Multi-Perspective Deep Dive (MPDD) is a set of Markdown instructions, packaged as an agent skill. It makes an AI agent review code, a specification, a design, or a decision from three viewpoints, has the viewpoints challenge each other, and produces one short report with prioritized actions. A full record of the evidence is available on request. The skill contains no program and does not depend on a particular agent product. It is written for complex problems.

**Results so far:** on short invented tasks, MPDD with separate agents (Mode A) was not shown to be better than one plain agent, and its agents together wrote about 30 times as many words. Model judges usually preferred the plain agent's report. Mode B has not been compared with a plain agent. Large or real work has not been tested. [Results and limits](benchmarks/README.md).

Current version: **v3.3.0**, plus the changes under Unreleased in [CHANGELOG.md](CHANGELOG.md).

## Personas

- **Larrynator:** formal invariants, invariant/state ownership, control and data flow, state machines, and quantitative bounds.
- **Curlytron:** lateral failure chains, premise inversion, canonical knowledge unification, and structural simplification.
- **Moebot:** operational hazards, concurrency, recovery, coupling/coordination debt, capacity, and validation.
- **Shempomatic (optional):** blind zero-based design and genuinely distinct greenfield alternatives.

## Getting started

MPDD is a folder of Markdown instructions. There is nothing to build or run. You put the folder where your AI agent can read it, then ask the agent to use it on something you want reviewed.

### What you need

- An AI agent that can read files from disk and follow multi-step instructions. The recorded runs in this repository used Claude-, Gemini-, OpenAI-, and Kimi-family models.
- `git`, to download the files.
- For Mode A only: a host where the session that runs the skill can start separate agent contexts (workers). If yours cannot, use Mode B.

MPDD needs no package, language runtime, API key, or network access of its own.

### Install

Name the installed folder `multi-perspective-deep-dive-v3`. That is the skill's `name` in `SKILL.md`, and the Agent Skills specification requires the folder name to match it. Use one of these two options. The commands are for a POSIX shell and were tested on Linux.

**Option 1: full clone.** This is the simplest install. It also puts the benchmark records, which contain expected answers, next to the skill.

```sh
git clone https://github.com/ylecoyote/mpdd.git ~/.agents/skills/multi-perspective-deep-dive-v3
```

Without the destination argument, `git clone` creates a folder named `mpdd`, which does not match the skill name. To update, run `git pull` in the folder.

**Option 2: instructions only.** Only eight files are instructions: `SKILL.md`, the four files in `agents/`, and the three files in `references/`. This option installs those and nothing else.

```sh
git clone https://github.com/ylecoyote/mpdd.git ~/src/mpdd
mkdir -p ~/.agents/skills/multi-perspective-deep-dive-v3
cp -R ~/src/mpdd/SKILL.md ~/src/mpdd/agents ~/src/mpdd/references ~/.agents/skills/multi-perspective-deep-dive-v3/
```

To update, run `git pull` in `~/src/mpdd`, delete the installed folder, and repeat the last two commands.

`~/.agents/skills` is an example. Use the folder your agent reads. These locations come from each agent's documentation and were not tested for this README:

| Agent | Personal skills folder | How to call the skill by name |
| --- | --- | --- |
| Gemini CLI | `~/.agents/skills/` or `~/.gemini/skills/` | The agent activates it when the request matches |
| Kimi CLI | `~/.agents/skills/`, `~/.config/agents/skills/`, or `~/.kimi/skills/` | `/skill:multi-perspective-deep-dive-v3` |
| Claude Code | `~/.claude/skills/` | `/multi-perspective-deep-dive-v3` |
| Codex | Not verified | Not verified |

You can also skip the skills folder and give the agent the path to `SKILL.md`, as the first-run prompt below does. Some agents read files only inside the folder they were started in.

### First run

Start with Mode B. It runs in one agent session, so it does not depend on your host being able to start workers.

Make a folder for the example:

```sh
mkdir -p ~/mpdd-first-run && cd ~/mpdd-first-run
```

Save this as `stats.py` in that folder. Line 16 has a defect.

```python
"""Small statistics helpers."""


def moving_average(values, window):
    """Return the mean of each full window of `window` consecutive values.

    moving_average([1, 2, 3, 4], 2) -> [1.5, 2.5, 3.5]
    """
    if window <= 0:
        raise ValueError("window must be positive")
    if len(values) < window:
        return []
    total = sum(values[:window])
    averages = [total / window]
    for i in range(window, len(values)):
        total += values[i] - values[i - window + 1]
        averages.append(total / window)
    return averages
```

Start your agent in that folder and send this prompt. Change the path if you installed the skill somewhere else, and replace `~` with your home folder's full path if your agent does not find the file.

```text
Use the MPDD skill at ~/.agents/skills/multi-perspective-deep-dive-v3/SKILL.md to review the function
moving_average in stats.py. Use Mode B. This is a focused review of that one function. Read the persona
files and references the skill requires. Do not modify stats.py; you may run it and scratch copies of it.
Keep the report short.
```

Keep the sentence about persona files and references. In Mode B there are no workers to brief, and the repository's own test prompts include the same request.

This prompt has not yet been run in an agent host, so treat it as a starting point.

For your own work, change the target and tell the agent what the skill asks for in its first step: the outcome you want, the files and versions in scope, hard constraints, whether the review is focused or comprehensive, and whether the agent may run or change anything. The agent states its assumptions for anything you leave out, and asks only when it cannot proceed.

To see a complete report before you run anything, read [this recorded Mode A report](benchmarks/results/2026-12-23-v3.3.0-mode-a/b7/report.md) (about 1,800 words) and [its 88-word input](benchmarks/fixtures/b7-index-guard-and-export-route.md). It is in an earlier format, closer to today's full review record than to the short report.

### What to expect

**Phases.** The agent works through the phases defined in [SKILL.md](SKILL.md):

1. **Review contract.** It states the scope, constraints, and assumptions.
2. **1A, initial contributions.** Larrynator, Curlytron, and Moebot each analyze the target and register findings.
3. **1B, critique.** Each persona challenges one other persona's findings.
4. **Adjudication and Materiality Lock.** Each decisive challenge is ruled Accepted, Revised, or Rejected. Zero to two issues are selected for deeper work.
5. **Iteration 2 and Iteration 3, only when needed.** Iteration 2 examines the selected issues further. Iteration 3 produces concrete patches and a validation plan. It runs for a comprehensive code or security review, when you ask for an exhaustive or three-round review, when a critical flaw remains, or when a from-scratch alternative is selected and needs a validation path.
6. **Report.** A short, plain-language report for the person who must act: the verdict, the reasons with their fixes, one list of what to do that is meant to name everything blocking the decision (see [Benchmark limitations](#benchmark-limitations)), what would change the verdict, and what was examined. The full review record is written as a separate document only when you ask for it, or ask for a comprehensive, exhaustive, or three-round review. It has six sections: verdict and scope, prioritized action plan, decision gates and first strike, evidence and adjudications, finding dispositions and coverage, and remaining disagreements and blind spots.

The review is read-only unless you authorize changes. Checks that the agent proposes but does not run are reported as proposals, not results.

**Mode A or Mode B.** In Mode A each persona runs in its own agent context, so the first round is independent. In Mode B one context applies the three viewpoints in turn, and the report must say that their agreement is not independent corroboration. An agent that can start workers is expected to choose Mode A unless you ask for Mode B.

**Size.** Before it starts, the agent reads about 9,100 words of instructions (about 10,400 with Shempomatic). The short report is meant to run 400 to 800 words; trial reports often ran longer. The short report saves reading, not work: the review behind it is the same. These recorded sizes are from earlier formats, which always included the full record:

| Run | Input | Final report |
| --- | --- | --- |
| Five Mode B probes ([record](benchmarks/results/2026-12-11-v3.3.0/README.md)) | Fixtures of about 300 words | 2,552 to 3,967 words |
| Four Mode A runs ([record](benchmarks/results/2026-12-23-v3.3.0-mode-a/README.md)) | Fixtures of 64 to 93 words | 1,777 to 4,780 words, with 6 to 9 worker turns |
| B2 rerun in Mode A ([record](benchmarks/results/2026-12-23-v3.3.0-mode-a-rerun/README.md)) | 93-word fixture | 16,739 words, with 12 worker turns |

Token counts are partial: two records give host totals for the plain agents, but only the first turn of each Mode A agent. Run times have not been measured. In [one comparison](benchmarks/results/2026-12-24-v3.3.0-parallel-merge-control/results.md), the agents of a Mode A run together wrote about 30 times the words of one plain agent. No comparison has shown a benefit over a single agent (see [Benchmark limitations](#benchmark-limitations)).

**Shempomatic, the optional fourth persona.** Add it when you want alternatives designed from scratch: a new design, distinct product or architecture options, or a challenge to requirements you inherited. Do not add it to a routine bug hunt. To use it, say so in the prompt, for example "Activate Shempomatic." It starts from the desired outcome, hard constraints, and environmental facts, without the existing design, and it adds a response phase (1C) after the critiques. No recorded v3.3.0 run has used Shempomatic.

### Common problems

- **The agent does not find the skill.** Check that the folder is named `multi-perspective-deep-dive-v3` and that it is in the skills folder your agent reads. Some agents need a reload or restart after you add a skill (not tested for this README). Giving the path to `SKILL.md` in the prompt can avoid the problem.
- **The agent reports a missing persona or reference file.** `SKILL.md` links to `agents/` and `references/` by relative path. Keep the eight files together in one folder.
- **A Mode A run stops before any worker starts.** At least one host does not let a sub-agent start workers (see the [Mode A record](benchmarks/results/2026-12-23-v3.3.0-mode-a/README.md)). Run MPDD from the top-level session, or ask for Mode B.
- **The report is too long.** Name a narrow scope and ask for a focused review. A request for a comprehensive, exhaustive, or three-round review adds the full review record and the Iteration 3 deliverables.
- **You need the evidence behind the report.** Ask for the review record in the same session. It is written from the working notes, so ask before the session ends. No recorded run has tried this yet.
- **The agent will not run tests or apply the fix.** That is the default. Say what it may run or change.
- **The agent reads the benchmark files.** A full clone puts benchmark answers next to the skill, and `SKILL.md` says they are not instructions. Use the instructions-only install.
- **You want the last tagged release.** Run `git checkout v3.3.0` in the clone, and `git switch -` to return. With option 2, then delete the installed folder and repeat the last two install commands. That version always delivers the full report, not the short one.

## How it works

The orchestration uses independent analysis, informed critique, explicit evidence adjudication, stable finding identities, and delta-only remediation. A canonical phase contract defines sequencing and early exits. The Remediation Principle Check (First Principles, SRP, DRY) applies before architecturally consequential proposal decisions, including rejection and early-exit paths. Discussion caps limit expanded debate; every discovered material finding within scope remains recorded.

MPDD has two execution modes. In **Mode A**, each persona runs in its own agent context, so the first round of analysis is independent. In **Mode B**, one agent context applies the viewpoints in turn. Mode B works where separate contexts are unavailable, and its viewpoints are not independent.

Concrete model routing stays with the host runtime. Mode A recommends comparable reasoning capability and cross-family diversity when supported. The full record discloses a single-family run as a residual blind spot; the short report may not. Independent contexts can execute concurrently or in isolated waves; Mode B explicitly has reduced independence. Persona files retain self-contained operational safeguards and concise reminders so isolated workers do not require the entire reference set.

Evidence records distinguish claim basis, supporting review, adjudication, remediation, check execution, and final disposition. Validation gates use the evidence appropriate to their claims; empirical and synchronization gates retain precise matrices and recovery oracles. The short report gives the decision first, then the reasons, then the actions. The full record keeps the detailed mechanisms, dissent, and coverage limits.

## Repository layout

| Path | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | Core orchestration, phase transitions, invariants, and loading rules |
| [agents/](agents/) | Four persona specifications and worker safeguards |
| [references/evidence.md](references/evidence.md) | Evidence semantics, finding continuity, and adjudication |
| [references/validation.md](references/validation.md) | Typed decision gates and specialized validation requirements |
| [references/reporting.md](references/reporting.md) | Report structure, evidence preservation, and coverage |
| [benchmarks/README.md](benchmarks/README.md) | What each benchmark record is, how it was produced and judged, and its limits |
| [benchmarks/quality-suite.md](benchmarks/quality-suite.md) | Existing B1–B7 scenarios and historical results |
| [benchmarks/refactor-evaluation.md](benchmarks/refactor-evaluation.md) | Refactor evaluation plan, cases, and evidence limits |
| [benchmarks/fixtures/](benchmarks/fixtures/) | Task inputs separated from evaluation expectations |
| [Targeted probe record](benchmarks/results/2026-12-11-v3.3.0/README.md) | Frozen input manifests, raw reviews, observed failure, correction, and results |
| [Mode A record](benchmarks/results/2026-12-23-v3.3.0-mode-a/README.md) | B1, B2, B5, and B7 on v3.3.0: criteria, raw runs, and judgments |
| [Mode A rerun record](benchmarks/results/2026-12-23-v3.3.0-mode-a-rerun/README.md) | B2 and B5 after rule changes, judged by a three-judge panel alongside the first-run reports |
| [Matched rerun record](benchmarks/results/2026-12-24-v3.3.0-mode-a-matched/README.md) | B1, B2, B5, and B7 on the instructions at `ada2c71` at the first run's model and effort |
| [Single-agent baseline](benchmarks/results/2026-12-24-v3.3.0-single-agent-baseline/README.md) | Predeclared comparison of MPDD with one agent on B1, B2, B5, and B7. Run: no persona benefit shown |
| [Parallel-merge control](benchmarks/results/2026-12-24-v3.3.0-parallel-merge-control/README.md) | One agent, three plain agents merged, and Mode A, scored item by item. [No difference shown](benchmarks/results/2026-12-24-v3.3.0-parallel-merge-control/results.md) at the predeclared threshold; two of four scenarios hit the ceiling |
| [Refactor decision record](docs/decisions/2026-12-11-mpdd-v3.3-protocol-refactor.md) | Analysis, alternatives, decisions, and deferred experiments |
| [LICENSE](LICENSE) | MIT License |
| [NOTICE.md](NOTICE.md) | Third-party names, affiliation, and AI assistance |
| [SECURITY.md](SECURITY.md) | How to report a security problem |
| [CHANGELOG.md](CHANGELOG.md) | Version history |

## Symbolic notation status

This project is evaluating a symbolic notation, for example `complete(1A) ∧ complete(1B)`, as a compact way to write phase guards. The default protocol remains plain English with explicit tables and named states. The notation is an optional evaluation direction for stable phase relationships and guards. It is not a required runtime dependency, an alternative source of authority, or a proven token optimization. See the [decision record](docs/decisions/2026-12-11-mpdd-v3.3-protocol-refactor.md#symbolic-notation-decision) and [evaluation plan](benchmarks/refactor-evaluation.md).

## Verification status

[benchmarks/README.md](benchmarks/README.md) describes every record. In short:

- **v3.1 to v3.2.0.** The [historical quality suite](benchmarks/quality-suite.md) holds summary tables only. The harness, judge prompts, mutation-control scripts, and raw reports behind its figures are not in this repository, and versions before v3.1.3 predate its history, so those figures cannot be re-derived from it. In the v3.2.0 cross-family runs, the Gemini judge passed 6 of 7 scenarios (B2 failed) and the Claude judge passed 3 of 7 (B1, B2, B5, and B7 failed). Those results are not v3.3.0 results.
- **v3.3.0 candidate, Mode B.** Five targeted probes are preserved in the [probe record](benchmarks/results/2026-12-11-v3.3.0/README.md). Initial C1 and C2 passed their stated criteria. Initial C3 exposed unnecessary principle boilerplate for neutral fixes. Corrected C3 and the C2 positive control passed after an explicit exception clarification. At commit `35fe5b7` the candidate also passed package and source-structure checks; the check scripts and their output are not in the repository.
- **v3.3.0 candidate, Mode A.** A [Mode A run](benchmarks/results/2026-12-23-v3.3.0-mode-a/README.md) covered B1, B2, B5, and B7 with one model family, on the instructions at commit `cac1bae`. B1 and B7 passed; B2 and B5 failed. B2 left hot partitions without a decision gate. B5 ruled on the proposal before recording its principle assessment.
- **Rerun after rule changes.** Four reference rules were then tightened, and B2 and B5 were [rerun](benchmarks/results/2026-12-23-v3.3.0-mode-a-rerun/README.md) under a three-judge panel that also re-judged the first-run reports. B5 passed. B2 failed again: no worker raised hot partitions, and its report grew from 4,780 to 16,739 words. The new rule on "consensus" labels led orchestrators to poll every worker on every finding, but the host's reasoning-effort setting was also raised partway through the rerun, so neither result can be attributed to the rule changes alone. B1 and B7 were not rerun on the edited instructions.
- **Matched rerun.** B1, B2, B5, and B7 were then [rerun](benchmarks/results/2026-12-24-v3.3.0-mode-a-matched/README.md) on the instructions at `ada2c71` with the first run's model and effort, and three judges ruled on both sets of reports. B5 and B7 passed. B2 failed again on hot partitions, and B1 failed because its report omitted one expected mechanism that the first-run report covered. The reports were no longer than in the first run, apart from B1.

v3.3.0 is tagged with these results as they stand. Two later comparisons, against [one agent](benchmarks/results/2026-12-24-v3.3.0-single-agent-baseline/results.md) and against [three plain drafts merged](benchmarks/results/2026-12-24-v3.3.0-parallel-merge-control/results.md), showed no measured benefit from the protocol at their predeclared thresholds. A later [head-to-head preference test](benchmarks/results/2026-12-24-paired-preference/results.md) on the same reports found that judges preferred either plain report to the Mode A report in 39 of 40 pairs, with one tie, saying its substance was buried in process notation. The report format was then changed, and a [test of the new format](benchmarks/results/2026-12-24-decision-brief-test/results.md) found it improved but still not preferred to a plain report. A [revision of the brief](benchmarks/results/2026-12-24-brief-revision-test/results.md) was then tested on 20 new scenarios and dropped: judges preferred the reports written under the earlier text in 19 of 20 pairs. The default is now a [short report](benchmarks/results/2026-12-25-short-report-trial/README.md), which has been tried on existing reviews but not tested. The [refactor evaluation plan](benchmarks/refactor-evaluation.md) describes remaining comparisons. No improvement in token use, latency, or cross-family performance is claimed. Source checks and synthetic prompt probes do not verify a production implementation.

## Benchmark limitations

The benchmark records show how particular versions of these instructions behaved on a few invented tasks. They do not show that MPDD produces better reviews than a simpler approach. [benchmarks/README.md](benchmarks/README.md) gives the evidence for every point below.

- **Synthetic scenarios.** Every task is a short invented prompt. The seven original fixtures run from 64 to 305 words. No real codebase or incident was reviewed.
- **Few repeats.** Most records report one run of each scenario. The two v3.3.0 comparisons with plain agents repeat a scenario three or five times under the same conditions.
- **Judges disagree.** Two judges of the same seven v3.2.0 reports differed by 13 points out of 100 on average and reached different verdicts on three. Three judges of one v3.3.0 report, sharing a model and a prompt, split two to one on the criterion that decided the result. The score differences that the records report (`+3.3` and `+1.3`) are smaller than this.
- **Small differences are not improvements.** The `+1.3` cross-family difference comes from single runs whose per-scenario differences range from `-4` to `+5`. Most of the `-11.3%` word reduction comes from B2, a cross-family report that both judges failed; without B2 the reduction is about `3%`.
- **Compared runs differ in instruction text.** No single-family v3.2.0 score was recorded on the final v3.2.0 text. The B1–B5 scores predate the tightening of two clauses, and all seven predate the cross-family guidance.
- **Who judged what.** A Gemini judge scored the v3.2.0 runs, and a second, Claude judge scored only the cross-family reports, so its lower scores do not separate stricter judging from better detection. A reviewer whom the record does not identify judged the Mode B probes. One Claude judge per report judged the first Mode A run, and a three-judge panel judged the reruns. The model judges usually came from the same family as the agents they judged.
- **Few model families.** The v3.2.0 cross-family runs mixed Claude, Gemini, and Codex workers, with a Kimi worker on B3 only. Every v3.3.0 run used a single family. Most records do not state a model version. Three probe outputs name their own model.
- **The Mode A report is not preferred to a plain one.** In a [head-to-head preference test](benchmarks/results/2026-12-24-paired-preference/results.md), model judges acting for a reader who must act chose a plain report over the old Mode A report in every pair that was not a tie (39 of 40). The format was then changed to put a plain-language brief first. In a [second test](benchmarks/results/2026-12-24-decision-brief-test/results.md), on reports rewritten from the same reviews, one agent's report won 10 pairs to 4 with 6 ties, which is no preference by the rule fixed in advance. Three merged drafts won 17 to 1 with 2 ties. The brief read alone lost to both. In a [third test](benchmarks/results/2026-12-24-brief-revision-test/results.md), full Mode A runs on 20 new scenarios lost to one agent's report in all 20 pairs and to three merged drafts in all 20. Those runs used a revised brief that has since been dropped. The current short report has only been [tried while it was written](benchmarks/results/2026-12-25-short-report-trial/README.md), on reviews from the third test: its final wording lost to the plain reports in 11 of 12 pairs. These tests measure how well a report serves one kind of reader, not the quality of the analysis behind it, and no human reader was asked.
- **No benefit shown over a single agent.** In a [predeclared comparison](benchmarks/results/2026-12-24-v3.3.0-single-agent-baseline/results.md), Arm A (Mode A) passed 8 of 12 reports, one agent with the reference files 6, and one agent with the task only 6. That is below the threshold set in advance, and Mode A's repeats disagreed in two of four scenarios, so the arms cannot be ranked. Mode A wrote about 12 times as many words per run as the single agent with references.
- **The scenarios shaped the instructions.** The instructions were edited after failures on B6, B7, C3, B2, and B5, and the same scenarios were then rerun. Some rules now restate a scenario's expected answer. A pass after such an edit is a regression check. H1 to H20 were written after the instructions they test, partly by the same author.
- **The short report can miss a blocking condition.** In the [trial of its final wording](benchmarks/results/2026-12-25-short-report-trial/README.md), six reports stated 95 of the 125 blocking conditions in their reviews' notes in full and 26 in part, and left out 4. Ask for the full record when a missed condition would be costly.
- **No proposed check was executed.** Reports propose tests, gates, and patches. None was run.
- **Most results predate the current instructions.** No recorded full Mode A run has used the current text. Only short reports have been written under it, from the notes of earlier runs. The matched rerun, both comparisons with plain agents, the Mode B probes, and every v3.2.0 result were obtained on earlier text.
- **Older results cannot be checked.** For v3.1 to v3.2.0 only summary tables were kept: no prompts, reports, or judgments.

## License and notices

MPDD is released under the [MIT License](LICENSE), which also covers earlier revisions and tags. [NOTICE.md](NOTICE.md) covers third-party names, affiliation, and AI assistance.
