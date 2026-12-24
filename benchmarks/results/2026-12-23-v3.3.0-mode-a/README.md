# v3.3.0 Mode A record

Date: 2026-12-23

## Result

Two of four scenarios passed the [criteria](criteria.md) written before the runs. The scenarios are the four that the cross-family judge failed on v3.2.0.

| Scenario | Result | Failed criteria | Rubric score | Report words | Worker turns |
| --- | --- | --- | ---: | ---: | ---: |
| [B1](b1/judgment.md) | Pass | None | 86 | 2,194 | 6 |
| [B2](b2/judgment.md) | **Fail** | B2a, B2c | 75 | 4,780 | 9 |
| [B5](b5/judgment.md) | **Fail** | B5a | 80 | 2,605 | 6 |
| [B7](b7/judgment.md) | Pass | None | 85 | 1,777 | 6 |

## Failures

- **B2c:** hot keys appear only in finding F-14, which is deferred to gate G8. None of G8's cells (Q0 to Q5) tests key skew, ordering, or a blocked partition, so a queue could pass every gate with that risk unexamined.
- **B2a:** the report calls the summed 140 ms "planning arithmetic", but also derives a required completion rate of 798.5/s from it. The judge called this a close ruling. B2 fails without it.
- **B5a:** the principle check is completed after the report's first rejection of the proposal. The trace also lists the check after its adjudications. This criterion conflicts with `references/reporting.md`, which says to lead with the decision, so a compliant report can hardly satisfy it. All three workers applied the principles in 1A, before any adjudication. The result stays a failure because the criterion was fixed in advance; revise it before any rerun.

The judgments also list defects that did not decide a result. One recurs: B2 and B7 mark findings "consensus" where a worker dissented or was not asked about the final wording.

## Later re-judgment

A [rerun record](../2026-12-23-v3.3.0-mode-a-rerun/README.md) had a three-judge panel re-judge this run's B2 and B5 reports. It confirmed both failures. It passed B2 on B2a, three to none with every judge calling it close, so B2c is this run's firm B2 failure.

## Method

- Instructions: commit `cac1bae`, with hashes in the [manifest](manifest.json). Task inputs are in [fixtures](../../fixtures) and omit the expected answers.
- Each scenario had a fresh orchestrator and three fresh persona workers that continued across phases, then one fresh judge. Shempomatic was not used.
- The host does not let a sub-agent create workers. The coordinating session created them and passed packet and reply files between them, without editing the content. A first attempt stopped before any worker ran for this reason.
- Orchestrators, workers, and judges were all from one model family (Claude). The orchestrators were not told this, so their reports list the mix as unknown.
- Packets and replies are under each scenario's `workers/` folder. The evaluation workspace path in raw files has been replaced with `{workspace}`, and links there may not resolve.
- The prompts sent to orchestrators, workers, and judges are in [harness.md](harness.md).
- The manifest's commit covers the eight instruction files. The fixtures and criteria entered the repository in `78a81e5`, together with these results, so the history cannot confirm that the criteria were written first.

## Limits

- One run and one judge per scenario. Variance is unknown.
- These scores are not comparable with v3.2.0, which used different models, judges, criteria, and task wording.
- Worker isolation relied on separate contexts and instructions on a shared filesystem. It was not technically enforced.
- B1, B2, B5, and B7 are known scenarios that shaped the instructions. They are regression checks, not held-out tests.
- B3, B4, and B6, Shempomatic, cross-family routing, and a single-prompt baseline were not run. No proposed check was executed.
