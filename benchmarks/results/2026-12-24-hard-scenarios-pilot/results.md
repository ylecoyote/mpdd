# Pilot results

Run on 2026-12-24 from commit `29faef0`. All twelve reports finished before any judging. No run failed and none was rerun.

## Decision

**All four scenarios are too easy for one agent. Under the rule fixed beforehand, none is kept as it is.**

One `sonnet` agent at medium effort covered every item in every report: 123 of 123.

| Scenario | Items | Report 1 | Report 2 | Report 3 | Mean coverage | Decision |
| --- | --- | --- | --- | --- | --- | --- |
| E1 job worker | 10 | 10 | 10 | 10 | 1.000 | Drop or harden |
| E2 failover plan | 11 | 11 | 11 | 11 | 1.000 | Drop or harden |
| E3 onboarding memo | 9 | 9 | 9 | 9 | 1.000 | Drop or harden |
| E4 transfers specification | 11 | 11 | 11 | 11 | 1.000 | Drop or harden |

One hazard ruling failed out of 48: E4h on `p-e4-2`. The reports ran from 748 to 1,621 words.

## Two checks made because the result was uniform

Neither was in the method written beforehand. Both were added after the first result came in, because a judge that says yes to everything proves nothing.

**The judge can say no.** A judge was given the first third of one E1 report (38 of 115 lines) under the same prompt. It ruled four of ten items not covered and failed G5. A text search of all twelve full reports for the hardest items (the time zone, the alarm, the 90-day date, the 11-minute sum, the 50,000 figure, and others) found each of them in each report, except that two E3 reports make the regression-to-the-mean point without using that phrase.

**Breadth did not help.** The four fixtures were joined into one task of 1,856 words with 41 items ([combined-task.md](combined-task.md)), and three more agents each reviewed all four documents in one answer. They covered 40, 41, and 41 of 41 items, with no hazard failure, in 2,348 to 2,597 words. The one miss was E3c5, the holdout.

## What this shows

- Making an item depend on two or three separated facts, on arithmetic, on a date, or on an omission did not make it hard for this model. The design assumption behind these four scenarios was wrong.
- Quadrupling the amount to review in one answer did not make it hard either.
- So on tasks of this size, a list of defects that can be established from the text leaves a single agent no room to improve on. Any arm added on top of it can only tie. That is the same ceiling D1 and D2 hit, reached again by a more deliberate route.
- Every judge listed five further sound points in its report, outside the items, which is the most the prompt allowed. The reports were finding more than the lists hold, not less.

## What this does not show

- It does not show that Mode A or merged drafts add nothing. It shows these scenarios cannot measure whether they do.
- It says nothing about much larger inputs, such as a real repository or a document many times this length, where what gets read at all may become the limit. Nothing here tested that.
- It says nothing about weaker models, which might leave room on these same scenarios.
- It measures coverage only. It does not measure whether the report puts the right things first, how many wrong or trivial findings it adds, or whether its recommendation is right. Those may differ between arms when coverage does not.
- Three reports and one judge per scenario is a small sample, though a result of 123 of 123 is not near any boundary.

## Records

| Path | Contents |
| --- | --- |
| [runs/](runs/) | The twelve pilot reports and the three combined-task reports |
| [judges/](judges/) | One judge file per report, the control (`r90`), and `key.tsv` (neutral ID to run) |
| [combined-task.md](combined-task.md) | The four fixtures joined into one task |
| [criteria.md](criteria.md) | Hazard criteria and coverage items |

Each judge file ends with a `RULINGS ... | ITEMS ...` line, and the table above is a count of those lines. The only edit made to the published files is replacing the workspace path with `{workspace}`.
