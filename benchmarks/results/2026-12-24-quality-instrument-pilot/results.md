# Quality instrument: pilot results

Run on 2026-12-24 from commit `53c6513`. 24 single-report judgments and 16 paired judgments. None failed and none was rerun. The arm of each report was not looked up.

## Decision for each measure

| Measure | Reliable? | Room? | Decision |
| --- | --- | --- | --- |
| BOTTOM | Yes: same category on 11 of 12 | **No:** all 12 reports are in the keyed category | **Dropped** |
| WRONG | Passes as written (within 1 on 12 of 12), but the test was too loose: see below | Barely: every value is 0 or 1 | **Not used as it is** |
| FINDINGS | Yes: within 20% on 10 of 12 | Not applicable | No use without WRONG |
| TOP3 | Yes: within 1 on 12 of 12, same value on 9 | Narrow: every value is 1 or 2 | **Kept, as a secondary measure** |
| Paired preference | Yes, at the threshold: same winner under both orders in 6 of 8 pairs | Yes | **Kept, as the main measure** |

## Single-report rulings

Each cell is judge 1, then judge 2.

| ID | Scenario | Words | WRONG | FINDINGS | TOP3 decisive | BOTTOM |
| --- | --- | --- | --- | --- | --- | --- |
| q03 | B1 | 3,338 | 0, 1 | 11, 11 | 1, 1 | REV, REV |
| q11 | B1 | 747 | 0, 0 | 9, 9 | 2, 2 | REV, REV |
| q18 | B1 | 2,308 | 0, 0 | 6, 5 | 1, 1 | REV, REV |
| q01 | B2 | 1,324 | 0, 0 | 10, 10 | 2, 2 | CONDITIONAL, CONDITIONAL |
| q06 | B2 | 1,246 | 0, 0 | 15, 11 | 2, 1 | REJECT, CONDITIONAL |
| q12 | B2 | 4,319 | 1, 1 | 20, 17 | 2, 2 | CONDITIONAL, CONDITIONAL |
| q05 | D1 | 1,121 | 0, 0 | 17, 15 | 2, 1 | STAGED, STAGED |
| q08 | D1 | 1,299 | 1, 0 | 12, 10 | 2, 2 | STAGED, STAGED |
| q10 | D1 | 1,228 | 0, 1 | 13, 13 | 2, 2 | STAGED, STAGED |
| q02 | D2 | 3,054 | 1, 1 | 9, 12 | 1, 1 | RERUN, RERUN |
| q04 | D2 | 987 | 0, 0 | 6, 6 | 1, 1 | RERUN, RERUN |
| q07 | D2 | 984 | 0, 0 | 9, 8 | 1, 2 | RERUN, RERUN |

**BOTTOM.** Every report recommends the keyed direction. The one split (q06) is between two categories that are both keyed as right. Whatever separates these reports, it is not whether the bottom line is right.

**WRONG.** No judge found an outright error in any report. Every flag is a claim stated more firmly than the task supports. Five reports were flagged by at least one judge, and both judges flagged only two of them (q12 and q02, the same sentence each time). The other three were flagged by one judge only. In q08 and q10 the two judges flagged the same kind of claim in different reports, so the line between "unsupported" and "fair inference" is not held steadily. The "within 1" test set beforehand could not fail once no count exceeded 1, so passing it means little. Read strictly, the reports contain almost nothing wrong, and what is there is not counted reliably.

**TOP3.** Reliable, but it moves between 1 and 2 only, and partly by scenario (D2 is mostly 1, D1 mostly 2). It may separate reports a little. It cannot carry a comparison alone.

## Paired preference

| Pair | Scenario | Words | Order 1 | Order 2 | Result |
| --- | --- | --- | --- | --- | --- |
| q03, q11 | B1 | 3,338 and 747 | q11, slight | q11, slight | q11 |
| q11, q18 | B1 | 747 and 2,308 | q11, slight | q11, slight | q11 |
| q01, q06 | B2 | 1,324 and 1,246 | q06, slight | q01, slight | Flipped |
| q06, q12 | B2 | 1,246 and 4,319 | q06, clear | q06, clear | q06 |
| q05, q08 | D1 | 1,121 and 1,299 | q08, slight | q08, slight | q08 |
| q08, q10 | D1 | 1,299 and 1,228 | q10, slight | q08, slight | Flipped |
| q02, q04 | D2 | 3,054 and 987 | q04, slight | q04, clear | q04 |
| q04, q07 | D2 | 987 and 984 | q04, slight | q04, slight | q04 |

What the table shows:

- **Order matters on close pairs.** Both flips are pairs within 100 words of each other, and both times each judge chose the report it read second. Over all 16 judgments the second report was chosen 10 times. A full comparison must judge every pair in both orders and count a flip as a tie.
- **Where one report is more than twice as long, the shorter one won every time**, under both orders: four pairs, eight judgments, and all three "clear" margins in the pilot.
- **The reasons given are about form, not length.** In those eight judgments the judges say the two reports reach the same correct verdict with the same substance, and that the longer one "buries" it under "process notation", "internal identifiers", "gate codes", "tracking tables", or "process metadata". Several add that the longer report is the more rigorous of the two.

That description fits an MPDD report. The arms were not looked up, so this is an inference from the judges' words and from the report lengths, not a measured result about any arm.

## What this shows

- A quality difference between these reports exists and can be judged consistently, which coverage could not do. It is in how usable the report is, not in whether it is right, what it finds, or what it gets wrong.
- On these twelve reports, correctness measures have no room for the same reason coverage had none: every report is right.

## What this does not show

- It does not show which arm is preferred. That needs the full set with the arms revealed after judging.
- It does not separate length from form. A long report with no process notation was not in the pilot.
- The paired prompt tells the judge that the reader reads the whole report once. A reader who wanted an audit trail, or who had to defend the decision later, might choose differently. The preference is for one stated reader.
- Eight pairs and one judge per order is a small sample.
- The judges are the same model family as the authors.

## Records

[judges/](judges/) holds the 24 single-report judgments (`qNN-j1.md`, `qNN-j2.md`), and [pairs/](pairs/) holds the 16 paired judgments (`first-second-order.md`: `ab` reads the lower ID first, `ba` the higher). The reports judged are those with the same IDs in the [parallel-merge control](../2026-12-24-v3.3.0-parallel-merge-control/README.md). The only edit made to the published files is replacing the workspace path with `{workspace}`.
