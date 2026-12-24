# Quality instrument: pilot

**Status: run on 2026-12-24. Paired preference and the first-three rating are kept; the bottom-line and wrong-claim measures are not. See [results.md](results.md). The method below was written before the pilot ran. This tests a way of scoring reports. It makes no comparison between arms.**

## Why

Two records showed that counting covered defects cannot separate one agent from anything else on inputs of this size: the [parallel-merge control](../2026-12-24-v3.3.0-parallel-merge-control/results.md) and the [harder-scenarios pilot](../2026-12-24-hard-scenarios-pilot/results.md). Reports that find the same defects can still differ in what they put first, how much of what they say is wrong, whether their bottom line is right, and how usable they are. This record tests whether those can be scored reliably, before any comparison is built on them.

## What is scored

No new report is written. The reports are 12 of the 60 from the parallel-merge control.

**Absolute rulings**, one report at a time, under [criteria.md](criteria.md) and [this prompt](judge-prompt-absolute.txt):

| Measure | What the judge reports |
| --- | --- |
| WRONG | The number of wrong or unsupported statements, each quoted |
| FINDINGS | The number of distinct findings |
| TOP3 | How many of the report's first three entries address a decisive issue (0 to 3) |
| BOTTOM | The category of the report's bottom line |

The keyed bottom lines, which the judges are not told: B1 `REV`; B2 anything except `ADOPT` and `NONE`; D1 `STAGED`; D2 `RERUN` as best, `DROP` as acceptable, and `SHIP` or `EXTEND` as errors.

Before the pilot, one fresh agent was given the four tasks, the criteria, and the prompts, and asked to refute them. It judged the four keys sound, with D2 too narrow, and predicted that judges would split on several definitions. The criteria were tightened accordingly: what counts as a wrong claim, what one finding is, how the first three entries are found, and symmetric categories for each bottom line.

**Paired preference**, two reports on the same task, under [this prompt](judge-prompt-pair.txt): which report better serves a reader who must act and who reads the whole report once, carefully. An earlier draft gave the reader ten minutes. That was removed before the pilot because it would have put a thumb on the scale against longer reports.

## Pilot design

- **Reports:** three per scenario (B1, B2, D1, D2), chosen as the three lowest neutral IDs of each scenario in the earlier record's key. The choice does not look at the arm.
- **Absolute:** two judges per report, 24 judgments.
- **Paired:** two pairs per scenario (first with second, second with third, in ID order), each judged twice with the order of the two reports swapped, 16 judgments.
- **Judges:** the session model. Each works alone.
- **Blind analysis:** agreement and spread are computed by neutral ID only. The arm of each report is not looked up for this record, so that the choice of measures cannot be steered by which arm they favour.

## Acceptance rule for each measure, fixed before the pilot

A measure goes forward to a full comparison only if it is both reliable and has room.

| Measure | Reliable if | Has room if |
| --- | --- | --- |
| WRONG | The two judges are within 1 of each other on at least 9 of 12 reports | The reports do not all get the same value |
| FINDINGS | The two judges are within 20% of each other on at least 9 of 12 reports | Not applicable: it is a denominator |
| TOP3 | The two judges are within 1 of each other on at least 9 of 12 reports, and give the same value on at least 6 | The reports do not all get the same value |
| BOTTOM | The two judges give the same category on at least 10 of 12 reports | At least one report is not in the keyed category |
| Paired preference | The same report wins under both orders in at least 6 of 8 pairs | Not applicable |

A measure that fails either test is dropped or redesigned. It is not used.

## Limits

- The reports were written for the coverage comparison, and the session that wrote these criteria ran that comparison and has read some of its reports and results.
- Twelve reports and two judges are enough to see whether judges agree, not to estimate how often.
- The paired prompt gives the reader unlimited patience, which favours long reports as much as a time limit would have disfavoured them. A real reader is somewhere between.
- "Decisive" and "serves the reader better" are judgments. The pilot measures whether two judges make them alike, not whether they are right.
- A judge can often tell how a report was produced from its form, whatever it is told.
- The judges are the same model family as the subjects that wrote the reports.
