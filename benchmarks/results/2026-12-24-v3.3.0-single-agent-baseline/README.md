# v3.3.0 single-agent baseline

Date: 2026-12-24 (UTC)

## Status

**Run. No persona benefit shown, and the noise floor is too high to rank the arms.** Arm A passed 8 of 12 reports, arm R 6, and arm P 6. See [results.md](results.md). The question, the method, and the decision rule were fixed before any output existed.

## Question

Does MPDD's persona protocol produce better reviews than one agent given the same task? Every earlier record ran the full protocol, so none can answer this.

## Design

| Arm | Subject | Runs |
| --- | --- | --- |
| P (plain) | One agent, the task only | 12 new |
| R (references) | One agent, the task and `references/` | 12 new |
| A (Mode A) | Orchestrator and three persona workers, the full skill | 12 new |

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
| [results.md](results.md) | The ruling, per-arm tables, noise floor, cost, settings, and deviations |
| `runs/`, `judges/out/`, [judges/key.tsv](judges/key.tsv) | Every report, the arm A traces, packets, and replies, every judge file, and the key |

## What was run

1. Arms P and R: 24 single-agent runs.
2. Arm A: 12 Mode A runs. The [matched rerun](../2026-12-24-v3.3.0-mode-a-matched/README.md) was not reused, because it ran on earlier instruction text.
3. Judging: 108 judge runs on the 36 reports.
4. The outputs, the judge files, the key, and the [results](results.md) are in this folder.

## Checks made on this setup

`prepare.sh` was run on macOS under `sh`, `dash`, and `bash`, and on Debian with GNU tools. It was also run against each condition it guards, and it stopped every time: an existing workspace, a workspace inside the repository, a relative path, an input whose hash had changed, and a judging step with reports missing. With placeholder reports, the judging layout held 36 reports whose IDs followed neither arm nor scenario, and nothing in the judges' folder named an arm or a run.

These checks cover the script. They do not show that the prompts work in an agent host, that a host keeps a subject to its permitted files, or that the judges apply the criteria consistently.
