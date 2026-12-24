# Harder scenarios: single-agent pilot

**Status: run on 2026-12-24. One agent covered every item in every report, so none of the four scenarios is kept as it is. See [results.md](results.md). The method below was written before the pilot ran. This is a calibration of four new scenarios, not a result about MPDD.**

## Why

In the [parallel-merge control](../2026-12-24-v3.3.0-parallel-merge-control/results.md), every report in every arm covered every item on D1 and D2. Those scenarios had no room to show a difference. Each of their facts was a flagged bullet that mapped to one item.

The four scenarios here are built differently:

- Most items need two or three facts that sit apart in the text: a configuration value and a line of code, a table row and a sentence, two sections of a specification.
- Some need arithmetic or dates worked out from the supplied figures.
- Some are things the text leaves out.
- The narration does not point at the problems.

| Scenario | Fixture | Items |
| --- | --- | --- |
| E1 | [Background job worker](../../fixtures/e1-job-worker.md): code, configuration, and an operations note | 10 |
| E2 | [Regional failover plan](../../fixtures/e2-regional-failover.md): a design with measurements and an appendix | 11 |
| E3 | [Onboarding redesign memo](../../fixtures/e3-onboarding-memo.md): a results memo with tables and footnotes | 9 |
| E4 | [Scheduled transfers API specification](../../fixtures/e4-scheduled-transfers-spec.md): a ten-section draft | 11 |

The items and hazard criteria are in [criteria.md](criteria.md).

## Key audit, before the pilot

One fresh agent per scenario, on the session model, was given the fixture and its items and asked to refute them: for each item, whether it is true and can be established from the text alone, where the wording overstates, which items overlap, and what material defects the list leaves out. No item was refuted. The audits led to these changes before any subject ran:

- Fixtures: the database driver named in E1; "serving again" defined, the lag percentiles scoped, and the reporting connection clarified in E2; the holdout resized in E3 so that it fits the quarter's totals; the retry guidance and the idempotency section tied together in E4.
- Items: overstated wording corrected, and compound items given a stated condition for YES.
- Hazard criteria: each now says what does not count as a failure.

The audits also listed sound defects that the items do not cover. They were not added, so that the lists stay short enough to judge. Judges record up to five such points per report.

## Pilot method

- **Subject:** one agent, one context, with the task only. This is arm P of the earlier records, with the same prompt. "Use MPDD to" is removed from the task.
- **Runs:** three per scenario, twelve in all, on the host's `sonnet` model at medium reasoning effort, each in a fresh context.
- **Judging:** one judge per report on the session model, with [this prompt](judge-prompt.txt). The pilot uses one judge, not three, because it calibrates scenarios and makes no ruling about an arm.
- **Order:** all twelve reports finish before any judging. A run that fails for a host reason is rerun once. A poor report is never rerun.

## Decision rule, fixed before the pilot

Coverage of a report is covered items divided by the scenario's items. For each scenario take the mean of its three reports.

| Mean single-agent coverage | Decision |
| --- | --- |
| 0.30 to 0.75 | Keep the scenario as it is |
| Above 0.75 | Too easy for one agent to leave room. Drop it, or harden it and pilot again |
| Below 0.30 | Check whether the items are reasonable before keeping it |

Also recorded, and deciding nothing on their own: items covered by all three reports, items covered by none, the lowest and highest report in each scenario, hazard failures, and the judges' lists of sound points outside the items.

## Limits

- The session that wrote the scenarios and items also runs the pilot and knows the answers. It sends each subject the fixed prompt and nothing else.
- The items are one author's list, checked by one auditor per scenario. The auditors and the judges are the same model family as the subjects.
- Three reports and one judge per scenario is a small sample. A scenario near a boundary could fall either side on another day.
- A scenario that leaves room for one agent is not thereby shown to separate the arms. That needs the full comparison.
- The fixtures are 444 to 475 words. Nothing here speaks to real codebases.
