# Decision brief test: results

Run on 2026-12-24. The method was committed first, and amended three times in [README.md](README.md) as the run met problems. The third form below is a follow-up, not part of the predeclared test.

**The new two-part report does better than the old one, but it is still not preferred to a plain report.** Read whole, it is no longer shown to be worse than one agent's report. The merged report is still clearly preferred to it. The brief on its own loses to both.

## Rulings

Pairs won, 20 pairs in each cell.

| Mode A report | Against one agent (P) | Against three merged (M) |
| --- | --- | --- |
| Old format ([earlier test](../2026-12-24-paired-preference/results.md)) | P 19, A 0, 1 tie: preference for P | M 20, A 0: preference for M |
| **New, whole** | P 10, A 4, 6 ties, p = 0.18: **no preference shown** | M 17, A 1, 2 ties, p < 0.001: **preference for M** |
| New, brief as cut (flawed, see below) | P 14, A 2, 4 ties, p = 0.004: preference for P | M 18, A 1, 1 tie, p < 0.001: preference for M |
| New, standalone brief (follow-up) | P 16, A 0, 4 ties, p < 0.001: preference for P | M 20, A 0, p < 0.001: preference for M |

"No preference shown" does not mean the two are equal. One agent still won 10 of the 14 untied pairs.

Whole report by scenario:

| Comparison | B1 | B2 | D1 | D2 |
| --- | --- | --- | --- | --- |
| P v A | A 3, 2 ties | P 4, 1 tie | P 2, A 1, 2 ties | P 4, 1 tie |
| M v A | M 3, A 1, 1 tie | M 5 | M 5 | M 4, 1 tie |

The gain is mostly in B1, the security review.

## How strong each preference is

| Mode A report | Single judgments that chose it | Judgments against it that were clear |
| --- | --- | --- |
| Old format | 1 of 80 | 37 of 79 |
| New, whole | 18 of 80 | 1 of 62 |
| New, brief as cut | 11 of 80 | 1 of 69 |
| New, standalone brief | 4 of 80 | 4 of 76 |

## Why the whole report still loses

Several judgments call the brief in front as good as the plain report. Their complaint is the record behind it, which a judge reading to the end must work through. The new report is also longer than the old one: a median of 4,160 words, against 3,410.

When the whole report won, the reasons were mostly about substance: an unconditional release decision, a check of the database before the cache is removed, or a reconciliation against a source independent of the one that filled the column.

## Why the brief loses

The first brief form was cut badly. It kept sentences pointing to a record the judge did not have, and 57 of the 69 judgments against it mention that. The standalone form removed those pointers. **It did no better, so the missing record does not explain the losses.**

A word search of the 76 judgments against the standalone brief finds:

| What the judgment mentions | Judgments |
| --- | --- |
| Dense, packed, or buried steps | 60 |
| A table, gates, checklist, or rollback for each stage | 56 |
| Remarks about how the reviewers worked or agreed | 35 |
| A leftover "lower-priority items" sentence | 25 |

The search is rough. It does not check which report a phrase refers to. The reasons that were read follow a pattern: the brief folds several actions into each step, marks nearly every step as blocking, sometimes puts sign-offs ahead of the fix, and closes with remarks a reader cannot act on. The plain reports more often give ranked findings and a table of stages or outcomes.

Some of the leftover-sentence complaints are about fragments that the pointer removal left behind, such as "two lower-priority items: …". That is a fault of the test, not of the format. The search finds such a complaint in the stated main reason of 2 of the 76.

## Checks on the result

- **Judge model, predeclared forms.** Claude Fable 5.2 judged 74 of the 80 pairs and Claude Opus 5.6 the last 6. On the 74 alone, all four rulings are the same.
- **Judge model, standalone form.** Opus 5.6 served 66 judgments and Opus 5.5 served 14, although 5.6 was requested. The rulings are the same with the first judgments, with the 14 reruns in their place (P 15, A 0, 5 ties; M 20, A 0), and on the 27 pairs served only by 5.6 (P 13, A 0, 1 tie; M 13, A 0). The 14 reruns made the same choice as the first judgments in 13 cases.
- **Agreement with Fable** on the overlap sample: Opus 5.5 made the same choice in 28 of 34 judgments, Opus 5.6 in 7 of 10. These counts include repeats of the same judgments.
- **Reading order.** The report read second was chosen in 36, 41, and 38 of 80 judgments for the whole, cut, and standalone forms.
- **Length.** The standalone brief has a median of 1,029 words, against 948 for P and 1,205 for M. The shorter report won 15 of the 36 untied pairs, so length does not explain the losses.
- **Scoring.** `score.py` was tried on made-up sets first: one report always winning, the second report always chosen, and missing files (exit 1). A separate count of the final lines gives the same totals. Every score file was reproduced from the published record.

## Format check of the 20 new reports

All 20 have both parts. No brief contains a finding ID, persona name, gate code, or evidence label. Briefs run from 819 to 1,265 words, and one is over the 1,200-word guide.

## What this shows

- Putting a plain-language brief first helps. With the same analysis behind it, the report went from no wins and often clear losses to some wins and almost only slight losses.
- It does not make Mode A the better choice for this reader. Three plain drafts merged are still preferred, at far lower cost.
- The brief's own writing is now a weak point: its steps are too dense, and it says too much about the review.

## What this does not show

- **It is not an end-to-end run.** Fresh agents wrote these reports from existing records.
- **The whole and standalone forms were judged by different models**, so the gap between them cannot be put down to the record alone.
- **No test was made of the change from the old format.** The counts are set side by side, as declared.
- One kind of reader, model judges of the same family as the authors, four scenarios where every arm finds nearly everything, and no human reader.
- Changing the brief to answer these complaints and testing it on the same four scenarios would partly test how well it fits these judges.

## Records

| Path | Contents |
| --- | --- |
| [reports/](reports/) | The 20 new reports: `whole`, `brief` (as cut), and `standalone` |
| [judgments/](judgments/) | The 160 predeclared judgments |
| [judgments-standalone/](judgments-standalone/), [judgments-standalone-rerun/](judgments-standalone-rerun/) | The 80 counted follow-up judgments, and the 14 reruns |
| [overlap/](overlap/), [overlap-repeat/](overlap-repeat/) | The 24 overlap judgments, and the 20 repeats |
| [judge-models.tsv](judge-models.tsv) | The model that served each judgment |
| [keys/](keys/), [scores/](scores/) | Pair numbers to runs, and the script's output, for each form and check |
| [score.py](score.py), [strip_pointers.py](strip_pointers.py) | The scoring script, and the script that made the standalone briefs |

To reproduce a score, copy the `p-*` and `m-*` folders from `runs/` in the [parallel-merge control](../2026-12-24-v3.3.0-parallel-merge-control/README.md) and the `a-*` folders of one form from `reports/` into one folder, then run `score.py` with the matching key, the judgment folder, and that folder. The only edit made to the published files is replacing the workspace path with `{workspace}`.
