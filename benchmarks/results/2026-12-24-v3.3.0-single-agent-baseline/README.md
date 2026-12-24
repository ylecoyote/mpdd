# v3.3.0 single-agent baseline

Date: 2026-12-24 (UTC)

## Status

**Predeclared. No run has been made, and there are no results.** This folder fixes the question, the method, and the decision rule before any output exists.

## Question

Does MPDD's persona protocol produce better reviews than one agent given the same task? Every earlier record ran the full protocol, so none can answer this.

## Design

| Arm | Subject | Runs |
| --- | --- | --- |
| P (plain) | One agent, the task only | 12 new |
| R (references) | One agent, the task and `references/` | 12 new |
| A (Mode A) | Orchestrator and three persona workers, the full skill | 4 from the [matched rerun](../2026-12-24-v3.3.0-mode-a-matched/README.md), 8 new |

Each arm covers B1, B2, B5, and B7 three times. Three judges rule on each of the 36 reports from the task and the report alone, without being told the arm.

## Files

| File | Purpose |
| --- | --- |
| [criteria.md](criteria.md) | Arms, runs, criteria, measures, decision rule, and limits. Judge-only |
| [harness.md](harness.md) | The exact prompts and the steps to prepare runs and judging |
| [judges/judge-prompt.txt](judges/judge-prompt.txt) | The judge prompt |
| [judges/criteria-for-judges.md](judges/criteria-for-judges.md) | The criteria as the judges see them |
| [prepare.sh](prepare.sh) | Checks the inputs against the manifest and builds the workspace |
| [manifest.json](manifest.json) | SHA-256 of every input, and of each task with "Use MPDD to" removed |

## What still has to happen

1. Run arms P and R: 24 single-agent runs.
2. Run arm A repeats 2 and 3: 8 Mode A runs. Without them the record reports arm A from one repeat and draws no "benefit shown" ruling.
3. Judge all 36 reports: 108 judge runs.
4. Publish the outputs, the judge files, the key, and the results under the predeclared rule.

## Checks made on this setup

`prepare.sh` was run on macOS under `sh`, `dash`, and `bash`, and on Debian with GNU tools. It was also run against each condition it guards, and it stopped every time: an existing workspace, a workspace inside the repository, a relative path, an input whose hash had changed, and a judging step with reports missing. With placeholder reports, the judging layout held 36 reports whose IDs followed neither arm nor scenario, and nothing in the judges' folder named an arm or a run.

These checks cover the script. They do not show that the prompts work in an agent host, that a host keeps a subject to its permitted files, or that the judges apply the criteria consistently.
