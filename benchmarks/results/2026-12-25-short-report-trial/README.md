# Trial of a short default report

This trial shaped the text. It is not evidence that the text is better: the writer of the instructions read the results after each round and changed the wording. A test needs new scenarios, because H1 to H20 have now been used to write these instructions.

## Why

In the [last test](../2026-12-24-brief-revision-test/results.md), every Mode A report lost to a plain report, and judges said the substance was buried under process and long lists of steps. This change makes a short report the default. The review record becomes a separate document, written only on request. That test gave mixed support: it favored a short list of actions that names what blocks the decision, but found "little support for moving the record to a separate file". The move is a design choice, not a tested improvement.

## What was done

A fresh agent wrote the short report again from the notes of a finished Mode A run (19 of the 20 H scenarios, not H2). Four texts were tried, on six reviews each. The reviews are the same Mode A runs as in the last test, so only the report differs.

For each short report, one judge compared it with one agent's plain report, one with three merged drafts, and one with the decision brief written under the text this change replaces. Judges saw neutral file names, in an order drawn at random. Each pair was judged once. Another agent marked each blocking condition on the last test's fixed lists. For texts 3 and 4, a further agent looked for statements stronger than the review supports.

| Text | What it changed |
| --- | --- |
| [1](texts/text-1/reporting.md) | Short report by default, with a separate list of blocking conditions |
| [2](texts/text-2/reporting.md) | One list of actions, headed by what each step blocks. Each fix beside its fault. No gate for what the supplied facts already state |
| [3](texts/text-3/reporting.md) | Full detail only for the decision asked about; later steps in a few words |
| [4](https://github.com/ylecoyote/mpdd/blob/f87751c/references/reporting.md) | Name every condition of a later step, say whether a fallback meets the condition it replaces, give the strongest fact against the verdict, mark unobserved effects. This is the text committed in `f87751c` |

## What was seen

| | Text 1 | Text 2 | Text 3 | Text 4 |
| --- | --- | --- | --- | --- |
| Reviews | H1, H5, H10, H16, H17, H19 | H4, H7, H8, H13, H14, H20 | H3, H6, H9, H11, H15, H18 | H3, H5, H6, H9, H12, H17 |
| Median words (range) | 942 (709 to 1,189) | 955 (780 to 1,105) | 732 (596 to 941) | 956 (461 to 1,210) |
| Preferred to the earlier brief | 4 of 6 | 4 of 6 | 4 of 6 | 5 of 6 |
| Preferred to one agent's report | 0 of 6 | 1 of 6 | 2 of 6 | 0 of 6 |
| Preferred to three merged drafts | 0 of 6 | 1 of 6 | 2 of 6 | 1 of 6 |
| Blocking conditions stated, short report | 110 of 133 (83%) | 88 of 104 (85%) | 51 of 67 (76%) | 95 of 125 (76%) |
| Blocking conditions stated, earlier brief | 99 (74%) | 75 (72%) | 52 (78%) | 90 (72%) |
| Not stated at all, short report and earlier brief | 5 and 8 | 1 and 8 | 3 and 2 | 4 and 7 |
| Statements that could mislead, short report and earlier brief | not checked | not checked | 4 and 5 | 3 and 2 |

Over the four rounds the short report was preferred to the earlier brief in 17 of 24 pairs, to one agent's report in 3 of 24, and to three merged drafts in 4 of 24. The margin was slight in 68 of the 72 pairs. These totals pool four different texts. Text 4, the one adopted, was preferred to the earlier brief in 5 of 6 pairs and to a plain report in 1 of 12. Five of its six reviews had been used for an earlier text, so its results are not a fresh check.

## What it suggests

- No preference over the earlier brief is established. 17 of 24 misses the 0.05 level the earlier tests used (sign test, p = 0.064). Each pair was judged once, although the [pilot](../2026-12-24-quality-instrument-pilot/results.md) says close pairs need both reading orders. Read second, the short report won 13 of 16; read first, 4 of 8. That split does not show an order effect either.
- Over the four rounds the short report left out 13 of 429 marked conditions, against 25 for the earlier brief (five reviews were used twice, so 124 conditions are counted twice), but with text 3 it left out one more. It replaces a two-part report with a median of 3,090 words.
- It is still not preferred to a plain report. The columns differ in their reviews, so they do not show a trend from one text to the next. On H3, text 3 won against both plain reports and text 4 lost to both.
- The remaining complaint is about content more than layout. Judges mostly agreed with the verdict, and said that the many conditions a Mode A review collects make the main steps harder to find.
- Faults seen in text 4: it left out 4 of 125 blocking conditions and stated 26 only in part, although its rule is never to drop one. The checker also found three statements that could mislead. In H17, the report gave the cost of its own recommended limit as shutting out new or wiped browsers, when the review had noted that on launch day this is everyone. In H5, it let an executive proceed on a missed contract notice, which the review did not allow, and a proposed customer notice implied that a replacement feature would be named. Four of the six reports also run past the 800-word guide.

## Limits

One writer for each report, one judge for each pair, and one checker for each list. All agents belong to one model family. No human reader was asked. No full review with this text is recorded here, and no recorded run has asked for the record after a short report.

## Files

In these files "current brief" means the earlier brief, and `{workspace}` replaces a local path.

- `reports/`: the 24 short reports
- `judgments/` and `pairs.tsv`: the 72 judgments and their results
- `marks/`: the marks for each blocking condition. The conditions and the earlier brief's marks are in the [last test](../2026-12-24-brief-revision-test/fidelity/)
- `overstatements/`: statements stronger than the review supports, for texts 3 and 4
- `texts/`: the earlier texts
