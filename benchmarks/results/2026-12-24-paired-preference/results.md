# Paired preference: results

Run on 2026-12-24 from commit `25ea206`. All 120 judgments finished with a valid final line. None was rerun. The key was read only after all 120 were written.

## Rulings

| Comparison | Wins | Ties | Sign test | Ruling |
| --- | --- | --- | --- | --- |
| One agent (P) v three merged (M) | P 0, M 16 | 4 | p < 0.001 | **Preference shown for M** |
| One agent (P) v Mode A (A) | P 19, A 0 | 1 | p < 0.001 | **Preference shown for P** |
| Three merged (M) v Mode A (A) | M 20, A 0 | 0 | p < 0.001 | **Preference shown for M** |

The order is the same in every scenario: merged first, one agent second, Mode A last.

**The Mode A report did not win one pair of 40.** Of the 80 single judgments that included a Mode A report, one chose it.

| Comparison | B1 | B2 | D1 | D2 |
| --- | --- | --- | --- | --- |
| P v M | M 3, 2 ties | M 5 | M 4, 1 tie | M 4, 1 tie |
| P v A | P 5 | P 5 | P 4, 1 tie | P 5 |
| M v A | M 5 | M 5 | M 5 | M 5 |

## How strong each preference is

| Comparison | Single judgments | Margins given |
| --- | --- | --- |
| M over P | 36 of 40 | All 36 slight |
| P over A | 39 of 40 | 16 clear, 23 slight |
| M over A | 40 of 40 | 21 clear, 19 slight |

The preference for merged over one agent is consistent but small: no judge called it clear. The preference against Mode A is larger.

## Length does not explain it

| Arm | Median words | Range |
| --- | --- | --- |
| P | 948 | 747 to 1,258 |
| M | 1,205 | 938 to 1,469 |
| A | 3,410 | 2,137 to 4,319 |

In every pair the reports are in that order of length. The longer report won all 16 untied pairs of P with M, and lost all 39 untied pairs that included A. So judges did not simply prefer short reports. The Mode A report is also about three times as long as either other kind, so this cannot separate its length from its form.

Reading order had little effect here: the report read second was chosen in 63 of 120 judgments.

## Why, in the judges' words

- **Against Mode A.** A word search of the 79 judgments against a Mode A report finds language about buried content, identifiers, notation, or process detail in 76. Typical: the report "buries the same substance under finding codes, gate matrices and bookkeeping tables that the reader must decode before acting". Many of the same judgments say the Mode A report is the more rigorous one (words of that kind appear in 49 of the 79, by a rough search that does not check which report they refer to), and name specific things only it has.
- **For merged over one agent.** The reasons are about substance: a containment step, a rollback sequence, pass conditions, or claims better marked as untested.

## What this shows

- For a reader who must act and reads the report once, the Mode A report as now written serves worse than either plain report, by the judgment of this model. The cause the judges give is the report's form.
- Merging three plain drafts gives a report that is slightly but consistently preferred to one agent's. That is the first measured benefit of any multi-agent arm in these records. It costs about four times the words of one agent ([parallel-merge control](../2026-12-24-v3.3.0-parallel-merge-control/results.md)).
- Taken with the earlier records: Mode A's process does not find more (coverage is level), costs about thirty times as much, and its report is harder to use. The judges' remarks suggest its substance may be at least as good. The loss is in presentation.

## What this does not show

- **It does not show that Mode A's analysis is worse.** No measure here compares substance apart from presentation.
- **It tests one reader.** Someone who must audit or defend the decision later may want the trail that this reader finds in the way.
- **It does not test a different report format.** Whether Mode A with a short decision-first report would be preferred is the obvious next question, and is open.
- Judges are the same model family as the authors, and could tell which reports were Mode A. Human readers were not asked.
- These scenarios are ones where every arm finds nearly everything.

## Check on the scoring

`score.py` was run on three made-up sets before the real one: one where a fixed arm always wins (60 wins, no ties), one where the first report is always chosen (60 ties), and one with a missing and a malformed judgment (exit 1). A separate count of the 120 final lines, written independently of the script, gives the same totals.

## Records

| Path | Contents |
| --- | --- |
| [judgments/](judgments/) | The 120 judgments, as written |
| [key.tsv](key.tsv) | Pair number and order to the two runs |
| [score.py](score.py), [score.txt](score.txt) | The scoring script and its output, with every pair listed |

The reports are in the [parallel-merge control](../2026-12-24-v3.3.0-parallel-merge-control/README.md) under `runs/`. The only edit made to the published files is replacing the workspace path with `{workspace}`.
