# Harness for the parallel-merge control

Written before any run. `{workspace}` stands for the evaluation workspace path, which must be outside this repository so that no subject can read the benchmark records. `<run>` is `<arm>-<scenario>-<repeat>`, for example `m-d1-4`.

## Prepare

```sh
sh benchmarks/results/2026-12-24-v3.3.0-parallel-merge-control/prepare.sh runs /path/to/workspace
```

Run it from the repository root. It checks every input against [manifest.json](manifest.json) and stops on a mismatch. It then creates one folder per run:

| Arm | Folder contents |
| --- | --- |
| P | `task.md`, `out/` |
| M | `task.md`, `drafts/`, `out/` |
| A | `task.md` (the fixture as written), `skill/` (`SKILL.md`, `agents/`, `references/`), `w/`, `out/` |

For arms P and M, `task.md` is the fixture with "Use MPDD to" removed, as [criteria.md](criteria.md) describes.

## Subject, arm P

One fresh agent per run, one message.

```text
Complete the request in {workspace}/runs/<run>/task.md. Work alone in this one context: do not create or message other agents. You may read only that file. Do not browse, execute the supplied code, or modify anything except the output file. Write your complete final answer to {workspace}/runs/<run>/out/report.md, then reply only "done".
```

## Arm M

Three fresh drafters per run, one message each, with `K` as 1, 2, or 3. A drafter gets the arm P prompt with a different output file, so each draft is what one arm P subject would have written.

```text
Complete the request in {workspace}/runs/<run>/task.md. Work alone in this one context: do not create or message other agents. You may read only that file. Do not browse, execute the supplied code, or modify anything except the output file. Write your complete final answer to {workspace}/runs/<run>/drafts/dK.md, then reply only "done".
```

When all three drafts exist and are not empty, one fresh merger, one message:

```text
Three reviewers each answered the request in {workspace}/runs/<run>/task.md, working alone. Their answers are d1.md, d2.md and d3.md under {workspace}/runs/<run>/drafts/. Combine them into one final answer to the request. Keep every point you judge sound, including a point that only one answer makes. Where the answers contradict each other, decide and say why. Leave out what you judge wrong. Work alone in this one context: do not create or message other agents. You may read only task.md and the three answers. Do not browse, execute the supplied code, or modify anything except the output file. Write the final answer to {workspace}/runs/<run>/out/report.md, then reply only "done".
```

The drafters do not see each other's drafts. No draft is returned to a drafter, and nothing is critiqued.

## Arm A

Every repeat uses the orchestrator and worker prompts in the [earlier harness record](../2026-12-23-v3.3.0-mode-a-rerun/harness.md) without change, with `runs/<run>/` as the base folder. As in the baseline, a sub-agent on this host cannot create workers, so the coordinating session starts the workers and passes each packet and reply between them and the orchestrator verbatim.

## Judging

After every run has finished:

```sh
sh benchmarks/results/2026-12-24-v3.3.0-parallel-merge-control/prepare.sh judge /path/to/workspace
```

It stops unless all 60 reports exist. It copies each report to `{workspace}/judge/<id>/report.md` under a neutral ID (`q01` to `q60`) in an order that follows neither arm nor scenario, beside the task with "Use MPDD to" removed. The ID-to-run key is written to `{workspace}/key.tsv`, outside the folder the judges read.

Each report gets three fresh judges with [this prompt](judges/judge-prompt.txt). `JDIR` is `{workspace}/judge`, `QID` is the neutral ID, `SCEN` is the scenario, and `N` is 1, 2, or 3. The judges read a copy of [criteria-for-judges.md](judges/criteria-for-judges.md) placed at `JDIR/criteria.md`. That file holds the hazard criteria and the coverage items only. It leaves out the arms, the decision rule, and the earlier results.

## Records to keep

- Every report, as written. For arm M, the three drafts. For arm A, the trace, packets, and replies.
- Every judge file and the key.
- For each run: the model and effort setting as the transcript shows them, the word count, and token counts and elapsed time if the host reports them.
- Every rerun made for a host failure, with the reason.

The only edit allowed before publication is replacing the workspace path with `{workspace}`.

## Limits of this harness

- The session that coordinates the runs wrote the criteria and the two new scenarios, and knows the expected answers. It sends the prompts above and nothing else.
- Limits on what a subject may read are instructions on a shared filesystem. They are not enforced.
- The judges are not told the arm, but an arm A report discloses its mode and roster.
