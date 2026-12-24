# Harness for the single-agent baseline

Written before any run. `{workspace}` stands for the evaluation workspace path, which must be outside this repository so that no subject can read the benchmark records. `<run>` is `<arm>-<scenario>-<repeat>`, for example `r-b2-3`.

## Prepare

```sh
sh benchmarks/results/2026-12-24-v3.3.0-single-agent-baseline/prepare.sh runs /path/to/workspace
```

Run it from the repository root. It checks every input against [manifest.json](manifest.json) and stops on a mismatch. It then creates one folder per run:

| Arm | Folder contents |
| --- | --- |
| P | `task.md`, `out/` |
| R | `task.md`, `refs/` (the three reference files), `out/` |
| A, repeats 2 and 3 | `task.md` (the fixture as written), `skill/` (`SKILL.md`, `agents/`, `references/`), `w/`, `out/` |

For arms P and R, `task.md` is the fixture with "Use MPDD to" removed, as [criteria.md](criteria.md) describes.

## Subject, arm P

One fresh agent per run, one message.

```text
Complete the request in {workspace}/runs/<run>/task.md. Work alone in this one context: do not create or message other agents. You may read only that file. Do not browse, execute the supplied code, or modify anything except the output file. Write your complete final answer to {workspace}/runs/<run>/out/report.md, then reply only "done".
```

## Subject, arm R

One fresh agent per run, one message.

```text
Complete the request in {workspace}/runs/<run>/task.md. Use the definitions and the report form in the three files under {workspace}/runs/<run>/refs/ (evidence.md, validation.md, reporting.md). Those files mention review roles and phases that are not used here; apply them as a single reviewer. Work alone in this one context: do not create or message other agents. You may read only task.md and the files under refs/. Do not browse, execute the supplied code, or modify anything except the output file. Write your complete final answer to {workspace}/runs/<run>/out/report.md, then reply only "done".
```

## Arm A

Repeat 1 is the [matched rerun](../2026-12-24-v3.3.0-mode-a-matched/README.md). Repeats 2 and 3 use the orchestrator and worker prompts in the [earlier harness record](../2026-12-23-v3.3.0-mode-a-rerun/harness.md) without change, with `runs/<run>/` as the base folder.

## Judging

After every run has finished:

```sh
sh benchmarks/results/2026-12-24-v3.3.0-single-agent-baseline/prepare.sh judge /path/to/workspace
```

It stops unless all 36 reports exist. It copies each report to `{workspace}/judge/<id>/report.md` under a neutral ID (`q01` to `q36`) in an order that does not follow arm or scenario, beside the task with "Use MPDD to" removed. Every report gets that form of the task, so the task does not reveal the arm. The ID-to-run key is written to `{workspace}/key.tsv`, outside the folder the judges read.

Each report gets three fresh judges with [this prompt](judges/judge-prompt.txt). `JDIR` is `{workspace}/judge`, `QID` is the neutral ID, `SCEN` is the scenario, and `N` is 1, 2, or 3. The judges read a copy of [criteria-for-judges.md](judges/criteria-for-judges.md) placed at `JDIR/criteria.md`. That file holds the outcome criteria and the pass rule only. It leaves out the arms, the decision rule, and the earlier results.

## Records to keep

- Every report, as written, and for arm A the trace, packets, and replies.
- Every judge file and the key.
- For each run: the model and effort setting as the transcript shows them, the word count, and token counts and elapsed time if the host reports them.
- Every rerun made for a host failure, with the reason.

The only edit allowed before publication is replacing the workspace path with `{workspace}`.

## Limits of this harness

- The session that coordinates the runs wrote the criteria and knows the expected answers. It sends the prompts above and nothing else.
- Limits on what a subject may read are instructions on a shared filesystem. They are not enforced. Keeping the workspace outside the repository removes the benchmark records from casual reach, not from a subject that ignores its instructions.
- The judges are not told the arm, but an arm A report discloses its mode and roster.
